# Il turno del mercante: chiede la scheda al modello, la fa controllare, la fa rifare se serve e alla fine
# aggiorna la trattativa. Lo chiamano tutti allo stesso modo: terminale, pagina web e prove (RF-3.2).
# In un turno ci sono al massimo 4 chiamate: tre schede e la battuta di congedo (RNF-3).
# Il cliente può anche chiudere da solo, dicendo di sì o andandosene: lì il modello non serve.

from typing import TYPE_CHECKING

from pydantic import BaseModel

from battuta import Correzione, ancora_valida, in_vista
from cliente_regole import MossaNonValida, controlla_accettazione, controlla_offerta
from controllore import Errore, Verifica, conosciuti, lettura_sbagliata, verifica, verifica_congedo
from economia import in_stallo
from istruzioni import etichetta_cache
from modelli import (
    ClientModelli,
    ModelloNonDisponibile,
    RispostaModello,
    costo_previsto,
    token_massimi,
)
from mondo import TipoOggetto
from offerta import Offerta
from richiesta import componi, componi_congedo
from scheda import Scheda
from trattativa import Esito, MessaggioCliente, Trattativa

if TYPE_CHECKING:
    # Solo per le annotazioni: registro.py importa questo modulo, e i due si aspetterebbero a vicenda.
    from registro import Registro
    from versioni import Versione

# La prima scheda e due nuovi tentativi (RF-4.4).
TENTATIVI = 3

# Il cliente che ripete il prezzo del mercante può volerlo pagare oppure criticarlo. Qui non si dice che le
# monete non gli bastano: quello il mercante non lo deve sapere.
RILEGGI = (
    "in offerta_del_cliente hai scritto la somma che chiedi tu. Rileggi il messaggio: il cliente te la offre "
    "solo se dice chiaramente che ci sta. Se la critica, continua a discutere o il messaggio è ambiguo, il "
    "campo è null e non accetti: gli rispondi a tono, e puoi anche non fare offerte e chiedergli che cosa "
    "intende."
)

# Il cliente la legge quando la scheda non contiene un'offerta: a voce il mercante può averne accennata una.
# Se ce n'era una di prima, che vale ancora, si aggiunge qual è.
SENZA_OFFERTA = "Nessuna offerta nuova"

ESITI = {"accetta": "accordo", "caccia": "cliente cacciato", "rimanda": "trattativa rimandata"}


def costo_massimo(modello: str, richiesta: list[dict[str, str]]) -> float:
    """I dollari di un turno nel caso peggiore: tutti i tentativi e il congedo, ognuno lungo al massimo."""
    return (TENTATIVI + 1) * costo_previsto(modello, [richiesta], token_massimi(modello))


class Controllo(BaseModel):
    """Che cosa ha detto il controllore di una scheda: va nell'archivio accanto alla chiamata (RF-6.2)."""

    turno: int
    tentativo: int
    azione: str | None
    errori: list[Errore]
    correzioni: list[Correzione]
    # Come l'ha letta il cliente; vuota se la scheda è stata scartata.
    battuta: str


class Turno(BaseModel):
    """Ciò che resta di un turno concluso."""

    numero: int
    # La scheda che vale, già corretta. Manca se il turno è bloccato: nessuna andava bene.
    scheda: Scheda | None
    # Ciò che legge il cliente: la battuta e, scritta dal codice, l'offerta vera, o l'avviso che non c'è.
    # Manca solo quando il mercante ha chiuso senza un accordo.
    battuta: str
    offerta: str | None
    # Tutte le risposte del turno con il loro controllo, comprese quelle scartate.
    risposte: list[RispostaModello]
    controlli: list[Controllo]
    # Vero se dopo tre schede sbagliate il codice ha imposto il rifiuto (RF-4.7).
    bloccato: bool = False
    stallo: bool
    esito: Esito | None

    def costo(self) -> float:
        """I dollari spesi nel turno, tentativi scartati e congedo compresi."""
        return sum(risposta.costo for risposta in self.risposte)

    def secondi(self) -> float:
        """Quanto è durato il turno, attese comprese."""
        return sum(risposta.secondi + risposta.secondi_attesa for risposta in self.risposte)


def controlla(
    risposta: RispostaModello,
    trattativa: Trattativa,
    messaggio: MessaggioCliente,
    catalogo: list[TipoOggetto],
    correggi_accordi: bool,
) -> Verifica:
    """Il controllo di una risposta. Una forma sbagliata è un errore come gli altri (RNF-9)."""
    if risposta.scheda is None:
        testo = f"la scheda non ha la forma giusta ({risposta.errore_di_forma}). Ricompilala tutta."
        return Verifica(
            scheda=None, battuta="", errori=[Errore(regola="forma", messaggio=testo)], correzioni=[]
        )
    try:
        return verifica(risposta.scheda, trattativa, messaggio, catalogo, correggi_accordi)
    except Exception as errore:  # noqa: BLE001
        # Un difetto del controllore non deve far arrivare al cliente una scheda non controllata,
        # né fermare la trattativa: la scheda si scarta e l'errore resta scritto nell'archivio.
        testo = f"controllo non riuscito: {type(errore).__name__}: {errore}"
        return Verifica(
            scheda=None, battuta="", errori=[Errore(regola="guasto", messaggio=testo)], correzioni=[]
        )


def spiega(errori: list[Errore]) -> str:
    """Che cosa correggere, come lo legge il modello."""
    righe = [f"- {errore.messaggio}" for errore in errori if errore.regola != "guasto"]
    return "\n".join(righe) or "- la scheda non va bene: ricompilala con attenzione."


def scrivi_congedo(
    trattativa: Trattativa,
    messaggio: MessaggioCliente,
    catalogo: list[TipoOggetto],
    client: ClientModelli,
    etichette: dict[str, str | int],
    troppo_poco: bool,
) -> tuple[str, list[RispostaModello]]:
    """La battuta del rifiuto imposto: quella del modello se si può usare, altrimenti la frase fissa."""
    di_riserva = trattativa.scenario.mercante.congedo_di_riserva
    richiesta = componi_congedo(trattativa, messaggio, "è troppo poco" if troppo_poco else None)
    try:
        risposta = client.scrivi_congedo(richiesta, {**etichette, "tentativo": "congedo"})
    except ModelloNonDisponibile:
        # La trattativa si chiude lo stesso (RNF-10); la chiamata fallita è già nell'archivio.
        return di_riserva, []
    if risposta.errore_di_forma:
        return di_riserva, [risposta]
    offerte = [trattativa.ultima_del_mercante(), messaggio.offerta or trattativa.ultima_del_cliente()]
    battuta = verifica_congedo(risposta.testo, [offerta for offerta in offerte if offerta], catalogo)
    return battuta or di_riserva, [risposta]


def fai_turno(
    trattativa: Trattativa,
    messaggio: MessaggioCliente,
    catalogo: list[TipoOggetto],
    client: ClientModelli,
    etichette: dict[str, str | int] | None = None,
    correggi_accordi: bool = False,
    registro: "Registro | None" = None,
    accordi_da_confermare: bool = False,
    versione: "Versione | None" = None,
) -> Turno:
    """Un turno intero: aggiorna la trattativa, la salva nel registro e restituisce ciò che legge il cliente.

    Se l'offerta del cliente non è possibile solleva MossaNonValida: prima di spendere se è già compilata,
    dopo la risposta se l'ha detta a voce. In tutti e due i casi il turno non conta.
    Se Mistral non risponde solleva ModelloNonDisponibile e la trattativa resta com'era: è un guasto,
    non un errore del mercante. correggi_accordi è spiegato in controllore.verifica.
    Con accordi_da_confermare un «accetta» del mercante non chiude: il cliente potrebbe non aver detto di sì,
    e la trattativa resta aperta finché non lo conferma con il_cliente_accetta o va avanti a parlare. Se il
    cliente compila le offerte non serve: ha scritto lui che cosa vuole, e un «accetta» chiude subito.
    versione cambia ciò che legge il mercante, per le prove con un pezzo in meno; senza, è quello completo.
    """
    controlla_aperta(trattativa)
    if messaggio.offerta:
        problemi = controlla_offerta(messaggio.offerta, trattativa.scenario, catalogo)
        if problemi:
            raise MossaNonValida(problemi)
    prima = trattativa.statistiche
    turno = rispondi(
        trattativa,
        messaggio,
        catalogo,
        client,
        etichette or {},
        correggi_accordi,
        accordi_da_confermare and not trattativa.compilate,
        versione,
    )
    if registro:
        registro.aggiungi_turno(trattativa, messaggio, turno, prima)
    return turno


def offerta_a_voce(
    scheda: Scheda | None, messaggio: MessaggioCliente, trattativa: Trattativa, catalogo: list[TipoOggetto]
) -> Offerta | None:
    """L'offerta che il mercante ha ricavato dalle parole del cliente, se può essere la sua."""
    if scheda is None or messaggio.offerta or scheda.offerta_del_cliente is None:
        return None
    noti = conosciuti(trattativa, messaggio, catalogo)
    capita = scheda.offerta_del_cliente
    return None if lettura_sbagliata(capita, trattativa, noti) else capita


def ripete_il_mercante(capita: Offerta, trattativa: Trattativa) -> bool:
    """Vero se la somma attribuita al cliente è quella che chiede il mercante: un sì o una critica al prezzo.

    Gli oggetti non contano: «160 e ti strapago lo scudo» può sembrare un'offerta per lo scudo solo.
    """
    ultima = trattativa.ultima_del_mercante()
    return ultima is not None and capita.monete == ultima.monete


def il_cliente_accetta(
    trattativa: Trattativa,
    catalogo: list[TipoOggetto],
    registro: "Registro | None" = None,
    saluto: str = "",
) -> None:
    """Il cliente dice di sì all'ultima offerta del mercante: la trattativa finisce subito, senza chiamate."""
    controlla_aperta(trattativa)
    problemi = controlla_accettazione(trattativa, catalogo)
    if problemi:
        raise MossaNonValida(problemi)
    trattativa.chiudi("accordo")
    if registro:
        registro.chiudi(trattativa, saluto)


def il_cliente_se_ne_va(trattativa: Trattativa, registro: "Registro | None" = None, saluto: str = "") -> None:
    """Il cliente lascia il banco senza un accordo."""
    controlla_aperta(trattativa)
    trattativa.chiudi("uscita del cliente")
    if registro:
        registro.chiudi(trattativa, saluto)


def controlla_aperta(trattativa: Trattativa) -> None:
    """Dopo la fine non si gioca più."""
    if trattativa.esito:
        raise ValueError(f"la trattativa è già chiusa: {trattativa.esito}")


def sotto_la_battuta(scheda: Scheda, trattativa: Trattativa, catalogo: list[TipoOggetto]) -> str | None:
    """L'offerta vera, scritta dal codice; manca solo se il mercante ha chiuso senza un accordo."""
    if scheda.offerta:
        inizio = "Accordo" if scheda.azione == "accetta" else "Offerta"
        if trattativa.da_confermare():
            inizio = "Accordo da confermare"
        return f"{inizio}: {in_vista(scheda.offerta, catalogo)}"
    if trattativa.esito:
        return None
    ultima = trattativa.ultima_del_mercante()
    # Nelle chiacchiere il mercante ripete spesso il suo prezzo: il cliente deve sapere che vale ancora.
    return f"{SENZA_OFFERTA}: {ancora_valida(ultima, catalogo)}" if ultima else SENZA_OFFERTA


def rispondi(
    trattativa: Trattativa,
    messaggio: MessaggioCliente,
    catalogo: list[TipoOggetto],
    client: ClientModelli,
    etichette: dict[str, str | int],
    correggi_accordi: bool,
    accordi_da_confermare: bool,
    versione: "Versione | None" = None,
) -> Turno:
    """La risposta del mercante a un messaggio già controllato, con i nuovi tentativi se servono."""
    numero = len(trattativa.scambi) + 1
    ultimo = trattativa.ultimo_turno()
    stallo = in_stallo(trattativa.distanze(messaggio))
    mercante = trattativa.scenario.mercante
    etichetta = versione.etichetta(mercante) if versione else etichetta_cache(mercante, trattativa.compilate)
    prepara = versione.componi if versione else componi
    etichette = {**etichette, "turno": numero}
    risposte: list[RispostaModello] = []
    controlli: list[Controllo] = []
    capita: Offerta | None = None
    riletto = False
    errore = None
    for tentativo in range(1, TENTATIVI + 1):
        richiesta = prepara(trattativa, messaggio, catalogo, stallo=stallo, errore=errore)
        risposta = client.compila_scheda(
            richiesta, etichetta, {**etichette, "tentativo": tentativo}, trattativa.compilate
        )
        esito = controlla(risposta, trattativa, messaggio, catalogo, correggi_accordi)
        capita = offerta_a_voce(risposta.scheda, messaggio, trattativa, catalogo) or capita
        problemi = controlla_offerta(capita, trattativa.scenario, catalogo) if capita else []
        if problemi and not riletto and tentativo < TENTATIVI and ripete_il_mercante(capita, trattativa):
            # Prima di fermare il cliente per un'offerta che forse non ha fatto, il mercante rilegge.
            esito.errori.append(Errore(regola="lettura", messaggio=RILEGGI))
            riletto, capita, problemi = True, None, []
        controllo = Controllo(
            turno=numero,
            tentativo=tentativo,
            azione=risposta.scheda.azione if risposta.scheda else None,
            errori=esito.errori,
            correzioni=esito.correzioni,
            battuta="" if esito.errori else esito.battuta,
        )
        client.segna_controllo(controllo)
        risposte.append(risposta)
        controlli.append(controllo)
        if problemi:
            # Monete che non ha, o un oggetto che non ha: a voce lo si scopre solo adesso.
            raise MossaNonValida(problemi, capita, sum(una.costo for una in risposte))
        if not esito.errori:
            break
        errore = spiega(esito.errori)
    else:
        # Tre schede sbagliate: il codice rifiuta al posto del mercante e la trattativa finisce (RF-4.5).
        troppo_poco = any(sbaglio.regola == "soglia" for sbaglio in controlli[-1].errori)
        # Il congedo può nominare gli oggetti dell'offerta, anche se il cliente l'ha detta solo a voce.
        detto = messaggio.model_copy(update={"offerta": messaggio.offerta or capita})
        battuta, congedo = scrivi_congedo(trattativa, detto, catalogo, client, etichette, troppo_poco)
        trattativa.chiudi("rifiuto imposto")
        return Turno(
            numero=numero,
            scheda=None,
            battuta=battuta,
            offerta=None,
            risposte=risposte + congedo,
            controlli=controlli,
            bloccato=True,
            stallo=stallo,
            esito=trattativa.esito,
        )

    scheda = esito.scheda
    trattativa.aggiungi(messaggio, scheda)
    if scheda.azione in ESITI and not (accordi_da_confermare and scheda.azione == "accetta"):
        # Rimandata perché erano finiti i turni, non perché il mercante aveva fretta.
        per_durata = ultimo and scheda.azione == "rimanda" and not trattativa.statistiche.uscita_obbligata()
        trattativa.chiudi("chiusura dopo 30 turni" if per_durata else ESITI[scheda.azione])
    return Turno(
        numero=numero,
        scheda=scheda,
        battuta=esito.battuta,
        offerta=sotto_la_battuta(scheda, trattativa, catalogo),
        risposte=risposte,
        controlli=controlli,
        stallo=stallo,
        esito=trattativa.esito,
    )
