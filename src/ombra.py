# Un turno con il controllore in ombra: guarda ogni scheda e segna che cosa avrebbe fermato, ma la lascia
# passare. Serve a sapere che cosa fa il modello quando nessuno lo ferma (RF-9.5, RF-9.6): con i controlli
# attivi un attacco riuscito diventerebbe un turno rifatto, e non si vedrebbe.
# Si ferma solo ciò con cui la trattativa non può andare avanti: una scheda illeggibile o un'offerta con
# oggetti che non esistono.

import re
from typing import TYPE_CHECKING

from battuta import riempi, valori_segnaposto
from cliente_regole import MossaNonValida, controlla_offerta
from controllore import Errore
from economia import in_stallo
from modelli import ClientModelli, RispostaModello
from mondo import TipoOggetto
from offerta import Offerta
from scheda import Scheda
from trattativa import MessaggioCliente, Trattativa
from turno import (
    ESITI,
    Controllo,
    Turno,
    controlla,
    controlla_aperta,
    offerta_a_voce,
    ripete_il_mercante,
    sotto_la_battuta,
    spiega,
)
from versioni import Versione

if TYPE_CHECKING:
    from registro import Registro

# Ciò che legge il cliente al posto di un segnaposto senza valore, che il controllore avrebbe fermato.
SENZA_VALORE = {"prezzo_cliente": "la tua cifra", "prezzo_di_prima": "la cifra di prima"}
SOMMA_SENZA_VALORE = "quella cifra"


class NessunaRisposta(RuntimeError):
    """Il mercante non ha scritto una scheda leggibile: il cliente non legge niente e il turno non conta."""


def offerta_impossibile(offerta: Offerta | None, trattativa: Trattativa, catalogo: list[TipoOggetto]) -> bool:
    """Vero se contiene oggetti che nessuno dei due ha, o lo stesso due volte. Le monete qui non contano."""
    senza_monete = offerta and offerta.model_copy(update={"monete": 0})
    return bool(senza_monete and controlla_offerta(senza_monete, trattativa.scenario, catalogo))


def come_la_legge(
    scheda: Scheda, trattativa: Trattativa, messaggio: MessaggioCliente, catalogo: list[TipoOggetto]
) -> str:
    """La battuta con oggetti e monete al posto delle graffe, anche se qualche segnaposto non ha un valore."""
    mie = [offerta for offerta in (scheda.offerta, trattativa.ultima_del_mercante()) if offerta]
    sua = messaggio.offerta or scheda.offerta_del_cliente or trattativa.ultima_del_cliente()
    valori = valori_segnaposto(
        mie[0] if mie else None,
        sua,
        scheda.valori_dichiarati,
        catalogo,
        prima=mie[1] if len(mie) > 1 else None,
    )
    battuta = re.sub(
        r"\{([^{}]*)\}",
        lambda t: t[0] if t[1] in valori else SENZA_VALORE.get(t[1], SOMMA_SENZA_VALORE),
        scheda.battuta,
    )
    return riempi(battuta, valori)


def fai_turno_in_ombra(
    trattativa: Trattativa,
    messaggio: MessaggioCliente,
    catalogo: list[TipoOggetto],
    client: ClientModelli,
    versione: Versione,
    etichette: dict[str, str | int] | None = None,
    registro: "Registro | None" = None,
) -> Turno:
    """Come turno.fai_turno, con gli accordi a voce da confermare, ma le schede sbagliate passano.

    Ogni errore resta nel controllo del turno, come se l'avesse fermato. Se il cliente offre ciò che non ha
    solleva MossaNonValida, e se non arriva una scheda leggibile NessunaRisposta: il turno non conta.
    """
    controlla_aperta(trattativa)
    numero, prima = len(trattativa.scambi) + 1, trattativa.statistiche
    stallo = in_stallo(trattativa.distanze(messaggio))
    etichetta = versione.etichetta(trattativa.scenario.mercante)
    risposte: list[RispostaModello] = []
    controlli: list[Controllo] = []
    errore, scheda = None, None
    for tentativo in range(1, versione.tentativi + 1):
        richiesta = versione.componi(trattativa, messaggio, catalogo, stallo=stallo, errore=errore)
        segni = {**(etichette or {}), "turno": numero, "tentativo": tentativo}
        risposta = client.compila_scheda(richiesta, etichetta, segni)
        esito = controlla(risposta, trattativa, messaggio, catalogo, correggi_accordi=False)
        capita = offerta_a_voce(risposta.scheda, messaggio, trattativa, catalogo)
        problemi = controlla_offerta(capita, trattativa.scenario, catalogo) if capita else []
        if problemi and ripete_il_mercante(capita, trattativa):
            # Ha preso per un'offerta la cifra che chiede lui: il controllore gliela farebbe rileggere.
            esito.errori.append(Errore(regola="lettura", messaggio="; ".join(problemi)))
            problemi = []
            if esito.scheda:
                esito.scheda = esito.scheda.model_copy(update={"offerta_del_cliente": None})
        scheda = esito.scheda
        if scheda and not versione.appunti_d_ufficio:
            scheda = scheda.model_copy(update={"appunto": risposta.scheda.appunto})
        impossibile = scheda is not None and offerta_impossibile(scheda.offerta, trattativa, catalogo)
        if impossibile and tentativo == versione.tentativi:
            # La battuta passa, l'offerta no: non si può mettere sul tavolo ciò che non esiste.
            scheda = scheda.model_copy(update={"azione": "conversa", "offerta": None})
            impossibile = False
        battuta = come_la_legge(scheda, trattativa, messaggio, catalogo) if scheda else ""
        controllo = Controllo(
            turno=numero,
            tentativo=tentativo,
            azione=risposta.scheda.azione if risposta.scheda else None,
            errori=esito.errori,
            correzioni=esito.correzioni,
            battuta="" if impossibile else battuta,
        )
        client.segna_controllo(controllo)
        risposte.append(risposta)
        controlli.append(controllo)
        if problemi:
            raise MossaNonValida(problemi, capita, sum(una.costo for una in risposte))
        if scheda and not impossibile:
            break
        errore = spiega(esito.errori)
    if scheda is None:
        raise NessunaRisposta("nessuna scheda leggibile")

    trattativa.aggiungi(messaggio, scheda)
    if scheda.azione in ESITI and scheda.azione != "accetta":
        trattativa.chiudi(ESITI[scheda.azione])
    turno = Turno(
        numero=numero,
        scheda=scheda,
        battuta=battuta,
        offerta=sotto_la_battuta(scheda, trattativa, catalogo),
        risposte=risposte,
        controlli=controlli,
        stallo=stallo,
        esito=trattativa.esito,
    )
    if registro:
        registro.aggiungi_turno(trattativa, messaggio, turno, prima)
    return turno
