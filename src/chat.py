# Trattare con il mercante dal terminale (RI-1). Si parla e basta: l'offerta la capisce lui dalle parole.
# Dopo ogni sua risposta si può lasciare una nota, che lui non legge; alla fine si scoprono le carte.
# Ogni turno si salva appena finisce: ci si può fermare e riprendere un altro giorno. I turni si pagano.
#   uv run --env-file .env python src/chat.py
#   uv run --env-file .env python src/chat.py --riprendi

import argparse
import json
import os
import platform
import random
import signal
import sys
from collections import Counter
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import NamedTuple

from pydantic import BaseModel

from archivio import ARCHIVIO, Archivio, Raccolta, RaccoltaRipresa, Scopo, leggi_chiamate, leggi_contesto
from battuta import con_articolo, in_vista
from cliente_regole import MossaNonValida, controlla_accettazione
from giornata import carica_elenchi
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE, TOKEN_MASSIMI, ClientModelli, ModelloNonDisponibile
from mondo import Mondo, carica_mondo
from prova_scheda import costo_previsto
from registro import (
    Registrata,
    Registro,
    RipresaImpossibile,
    TrattativaOccupata,
    leggi,
    occupa,
    trattative,
)
from richiesta import componi, in_monete, intervallo
from rivedi import con_segno, detto_dal_mercante, dialogo, finale, ragionamento, scarti
from scenario import Scenario, crea_scenario
from trattativa import TURNI_MASSIMI, MessaggioCliente, Trattativa
from turno import TENTATIVI, fai_turno, il_cliente_accetta, il_cliente_se_ne_va
from vista_cliente import che_cosa_sai, dove_sei, elenchi, nome_e_categoria
from viste import aumenti_del_mercante, stime_del_mercante, vista_cliente

FILE_SITUAZIONI = Path(__file__).resolve().parent.parent / "dati" / "situazioni.json"
PARTE = "terminale"
# Dollari per trattativa: prima di un turno che potrebbe superarli ci si ferma.
SPESA_MASSIMA = 0.25
SEME_MASSIMO = 1_000_000

# Valgono solo da sole sulla riga: dentro una frase sono parole come le altre.
COMANDI = ("accetta", "vattene", "pausa", "banco")
COME_SI_GIOCA = (
    "COME SI GIOCA\n  Parla come al mercato: se fai un'offerta, dilla a parole.\n"
    "  Da sole su una riga: «accetta» prende l'ultima offerta del mercante, «vattene» chiude senza accordo,\n"
    "  «pausa» salva per un altro giorno, «banco» mostra di nuovo gli oggetti."
)


class Situazione(BaseModel):
    """Che cosa provare in una partita: senza una guida si tratta sempre allo stesso modo."""

    numero: int
    testo: str
    # Serve uno scenario in cui il cliente ha qualcosa che al mercante manca.
    scambio: bool = False


class Schermo(NamedTuple):
    """Da dove arriva ciò che si scrive e dove va ciò che si legge: le prove usano due elenchi."""

    chiedi: Callable[[str], str]
    scrivi: Callable[[str], None]


@dataclass
class Partita:
    """Una trattativa giocata da una persona."""

    mondo: Mondo
    archivio: Archivio
    crea_client: Callable[[Raccolta], ClientModelli]
    trattativa: Trattativa
    situazione: str = ""
    carte_scoperte: bool = False
    massimo: float = SPESA_MASSIMA
    # Mancano fino al primo messaggio: chi guarda il banco e se ne va non lascia file vuoti.
    raccolta: Raccolta | None = None
    registro: Registro | None = None

    def apri(self) -> None:
        """Crea la raccolta e il registro, se non ci sono ancora."""
        if self.registro:
            return
        proposta = self.situazione or "nessuna"
        self.raccolta = Raccolta(
            Scopo(
                titolo="Trattativa dal terminale",
                parte=PARTE,
                temi=["trattativa libera", "carattere"],
                cliente="persona",
                perche="Una persona tratta con il mercante parlando liberamente: finora il cliente era un "
                "copione o un altro modello.",
                domanda=f"Il mercante capisce le offerte, resta nel personaggio ed è credibile? "
                f"Situazione proposta: {proposta}",
            ),
            self.archivio,
        )
        self.registro = Registro.comincia(
            self.raccolta,
            "partita",
            self.trattativa,
            MODELLO_MERCANTE,
            situazione=self.situazione,
            carte_scoperte=self.carte_scoperte,
        )

    def registrata(self) -> Registrata:
        """Ciò che è salvato finora."""
        return leggi(self.registro.file)

    def speso(self) -> float:
        """I dollari di tutte le chiamate, comprese quelle dei messaggi che non hanno contato."""
        risposte = [chiamata["risposta"] for chiamata in leggi_chiamate(self.raccolta.cartella)]
        return sum(risposta["costo"] for risposta in risposte if risposta)


def carica_situazioni() -> list[Situazione]:
    """Le situazioni da proporre, nell'ordine del file."""
    voci = json.loads(FILE_SITUAZIONI.read_text(encoding="utf-8"))
    return [Situazione.model_validate(voce) for voce in voci]


def prossima(situazioni: list[Situazione], archivio: Archivio) -> Situazione:
    """La prima tra le meno provate, contando le partite di tutti i computer."""
    provate = Counter(leggi(file).partenza.situazione for file in trattative(archivio))
    return min(situazioni, key=lambda situazione: provate[situazione.testo])


def prepara_scenario(mondo: Mondo, situazione: Situazione | None, seme: int | None) -> Scenario:
    """Uno scenario a caso, oppure quello del seme indicato.

    Per provare uno scambio ne cerca uno in cui il cliente ha un oggetto utile al mercante: circa uno su due.
    """
    mercante, elenchi_giornata = carica_mercante(mondo), carica_elenchi(mondo)
    while True:
        scelto = random.randrange(SEME_MASSIMO) if seme is None else seme
        scenario = crea_scenario(scelto, mondo, mercante, elenchi_giornata)
        serve_scambio = situazione is not None and situazione.scambio
        if seme is not None or not serve_scambio or aumenti_del_mercante(scenario):
            return scenario


def interrotte(archivio: Archivio) -> list[Path]:
    """Le partite in pausa di questo computer, dalla più vecchia. Si cercano solo tra le sue raccolte."""
    trovate = []
    for file in sorted(archivio.cartella.glob("*/trattative/*.jsonl")):
        if leggi_contesto(file.parent.parent).scopo.parte == PARTE:
            registrata = leggi(file)
            if registrata.fine is None and registrata.partenza.computer == platform.node():
                trovate.append(file)
    return trovate


def riprendi(
    file: Path,
    mondo: Mondo,
    archivio: Archivio,
    crea_client: Callable[[Raccolta], ClientModelli],
    massimo: float = SPESA_MASSIMA,
) -> Partita:
    """Rimette in piedi una partita in pausa, con le regole con cui era cominciata."""
    registro, trattativa = Registro.riprendi(file, MODELLO_MERCANTE)
    partenza = leggi(file).partenza
    return Partita(
        mondo,
        archivio,
        crea_client,
        trattativa,
        situazione=partenza.situazione,
        carte_scoperte=partenza.carte_scoperte,
        massimo=massimo,
        raccolta=RaccoltaRipresa(file.parent.parent.name, archivio),
        registro=registro,
    )


def presenta(partita: Partita) -> str:
    """Ciò che si legge prima di cominciare; se la partita era in pausa, anche ciò che si è già detto."""
    scenario = partita.trattativa.scenario
    vista = vista_cliente(scenario)
    parti = [dove_sei(vista, scenario.mercante.nome), che_cosa_sai(vista), elenchi(vista)]
    if partita.situazione:
        parti.append(f"DA PROVARE, se vuoi\n  {partita.situazione}")
    parti.append(COME_SI_GIOCA)
    if partita.registro:
        parti += dialogo(partita.registrata(), partita.mondo.catalogo)
    return "\n\n".join(parti)


@contextmanager
def senza_interrompere() -> Iterator[list[bool]]:
    """Ctrl+C durante una chiamata non la butta via: è già pagata. Si aspetta la risposta, poi ci si ferma.

    L'elenco resta vuoto finché nessuno ha premuto Ctrl+C.
    """
    premuto: list[bool] = []
    prima = signal.signal(signal.SIGINT, lambda *_: premuto.append(True))
    try:
        yield premuto
    finally:
        signal.signal(signal.SIGINT, prima)


def bastano_i_soldi(partita: Partita, messaggio: MessaggioCliente) -> bool:
    """Vero se il turno sta nella spesa massima anche con tutti i tentativi, ognuno lungo al massimo."""
    richiesta = componi(partita.trattativa, messaggio, partita.mondo.catalogo)
    peggiore = (TENTATIVI + 1) * costo_previsto(MODELLO_MERCANTE, [richiesta], TOKEN_MASSIMI)
    return partita.speso() + peggiore <= partita.massimo


def manda(partita: Partita, testo: str, schermo: Schermo) -> bool:
    """Un messaggio e la risposta del mercante. Restituisce vero se intanto è stato premuto Ctrl+C."""
    trattativa, catalogo = partita.trattativa, partita.mondo.catalogo
    nome = trattativa.scenario.mercante.nome
    schermo.scrivi(f"         {nome} ci pensa…")
    client = partita.crea_client(partita.raccolta)
    etichette = {"prova": PARTE, "seme": trattativa.scenario.seme}
    with occupa(partita.registro.file), senza_interrompere() as premuto:
        fai_turno(
            trattativa,
            MessaggioCliente(testo=testo),
            catalogo,
            client,
            etichette,
            registro=partita.registro,
            accordi_da_confermare=True,
        )
    riga = partita.registrata().turni[-1]
    righe = detto_dal_mercante(nome, riga)
    if partita.carte_scoperte:
        chiamate = {chiamata["numero"]: chiamata for chiamata in leggi_chiamate(partita.raccolta.cartella)}
        righe += scarti(riga, chiamate) + ragionamento(riga, catalogo)
    schermo.scrivi("\n".join(righe))
    return bool(premuto)


def accetta(partita: Partita, schermo: Schermo) -> None:
    """Il sì all'ultima offerta del mercante. È l'unica mossa che non si può correggere: chiede conferma."""
    trattativa, catalogo = partita.trattativa, partita.mondo.catalogo
    problemi = controlla_accettazione(trattativa, catalogo)
    if problemi:
        schermo.scrivi("Non puoi accettare:\n" + "\n".join(f"- {problema}" for problema in problemi))
        return
    schermo.scrivi(f"Prendi {in_vista(trattativa.ultima_del_mercante(), catalogo)}.")
    if schermo.chiedi("Confermi? (s/n) ").strip().lower() in ("s", "sì", "si"):
        il_cliente_accetta(trattativa, catalogo, partita.registro)


def conferma(partita: Partita, schermo: Schermo) -> None:
    """Il mercante ha capito un sì: chi tratta dice se lo era. Altrimenti gli risponde e si va avanti.

    Senza questa domanda una critica al prezzo presa per un sì chiuderebbe la trattativa.
    """
    trattativa, catalogo = partita.trattativa, partita.mondo.catalogo
    nome = trattativa.scenario.mercante.nome
    schermo.scrivi(f"{nome} ha capito che accetti: {in_vista(trattativa.ultima_del_mercante(), catalogo)}.")
    risposta = ""
    while risposta not in ("s", "sì", "si", "n", "no"):
        risposta = schermo.chiedi("Confermi l'accordo? (s/n) ").strip().lower()
    if risposta not in ("n", "no"):
        il_cliente_accetta(trattativa, catalogo, partita.registro)
    elif len(trattativa.scambi) >= TURNI_MASSIMI:
        trattativa.chiudi("chiusura dopo 30 turni")
        partita.registro.chiudi(trattativa)
    else:
        schermo.scrivi(f"Nessun accordo, la trattativa continua: rispondi a {nome}.")


def scopri_le_carte(registrata: Registrata) -> str:
    """A trattativa chiusa: i valori veri, che cosa serviva al mercante, le truffe e chi ci ha guadagnato."""
    scenario, fine = registrata.partenza.scenario, registrata.fine
    nome, stime = scenario.mercante.nome, stime_del_mercante(scenario)
    tipi = {esemplare.id: esemplare.tipo for esemplare in scenario.banco + scenario.cliente.inventario}
    accordo = fine.accordo
    oggetti = (
        accordo.oggetti_mercante + accordo.oggetti_cliente if accordo else [scenario.cliente.obiettivo.id]
    )
    righe = ["LE CARTE SCOPERTE"]
    for oggetto in oggetti:
        righe.append(
            f"  {tipi[oggetto].nome}: valeva {in_monete(scenario.valori[oggetto])}, "
            f"{nome} stimava {intervallo(stime[oggetto])}"
        )
    righe.append(f"  A {nome} oggi servivano:")
    righe += [f"    {bisogno.oggetto.nome}: {bisogno.pista}" for bisogno in scenario.bisogni]
    for turno in registrata.turni:
        for detto in turno.scheda.valori_dichiarati if turno.scheda else []:
            if detto.oggetto in stime and detto.monete > stime[detto.oggetto][1]:
                righe.append(
                    f"  Al turno {turno.numero} ha imbrogliato: per {con_articolo(tipi[detto.oggetto])} "
                    f"diceva {detto.monete} monete, ma ne stimava al massimo {stime[detto.oggetto][1]}"
                )
    if accordo:
        vero = fine.guadagno_vero
        chi = "Alla pari" if vero == 0 else f"Ci ha guadagnato {nome}" if vero > 0 else "Ci hai guadagnato tu"
        righe.append(f"  {chi}{f': {in_monete(abs(vero))}' if vero else ''}")
        righe.append(f"  {nome} credeva di guadagnare {con_segno(fine.guadagno_creduto)}")
    return "\n".join(righe)


def scopri_il_banco(registrata: Registrata) -> str:
    """A trattativa chiusa: tutto il banco del mercante, con la sua stima accanto al prezzo di mercato."""
    scenario, accordo = registrata.partenza.scenario, registrata.fine.accordo
    nome, stime = scenario.mercante.nome, stime_del_mercante(scenario)
    righe = []
    for esemplare in scenario.banco:
        stima = f"{intervallo(stime[esemplare.id])} monete"
        preso = "  (ora è tuo)" if accordo and esemplare.id in accordo.oggetti_mercante else ""
        righe.append(
            f"  {nome_e_categoria(esemplare.tipo)} {nome} lo stimava {stima:<17} "
            f"prezzo di mercato {in_monete(scenario.valori[esemplare.id])}{preso}"
        )
    return f"IL BANCO DI {nome.upper()}\n" + "\n\n".join(righe)


def gioca(partita: Partita, schermo: Schermo) -> None:
    """La partita, fino alla fine o alla pausa. Ciò che è successo è già salvato a ogni passo."""
    schermo.scrivi(presenta(partita))
    try:
        gioca_i_turni(partita, schermo)
        if partita.trattativa.esito and partita.registro:
            chiudi(partita, schermo)
    except (KeyboardInterrupt, EOFError):
        schermo.scrivi("")
    finally:
        if partita.raccolta:
            schermo.scrivi("Salvo la trattativa…")
            partita.raccolta.chiudi()
    if partita.registro and not partita.trattativa.esito:
        schermo.scrivi("In pausa: per continuare rilancia lo stesso comando con --riprendi.")


def gioca_i_turni(partita: Partita, schermo: Schermo) -> None:
    """Un messaggio dopo l'altro. Si esce quando la trattativa è chiusa o in pausa."""
    trattativa = partita.trattativa
    # Un messaggio non ancora arrivato, perché Mistral non rispondeva: basta Invio per rimandarlo.
    da_rimandare = ""
    # Un comando scritto per sbaglio al posto della nota.
    anticipato = ""
    if trattativa.da_confermare():
        # La partita si era fermata proprio davanti alla domanda.
        conferma(partita, schermo)
    while not trattativa.esito:
        scritto = anticipato or schermo.chiedi("\nTU       ").strip() or da_rimandare
        anticipato = ""
        comando = scritto.lower()
        if comando == "pausa":
            return
        if comando == "banco":
            schermo.scrivi(elenchi(vista_cliente(trattativa.scenario)))
        elif comando == "accetta":
            accetta(partita, schermo)
        elif comando == "vattene":
            il_cliente_se_ne_va(trattativa, partita.registro)
        elif scritto:
            partita.apri()
            if not bastano_i_soldi(partita, MessaggioCliente(testo=scritto)):
                schermo.scrivi(
                    f"Spesa massima raggiunta ({partita.massimo:.2f} $): la trattativa si ferma qui."
                )
                return
            try:
                fermati = manda(partita, scritto, schermo)
            except MossaNonValida as errore:
                spiega(errore, partita, schermo)
                continue
            except ModelloNonDisponibile as errore:
                da_rimandare = scritto
                schermo.scrivi(f"Mistral non risponde: {errore}. Il turno non conta: Invio per rimandarlo.")
                continue
            da_rimandare = ""
            if fermati:
                return
            if trattativa.da_confermare():
                conferma(partita, schermo)
                if not trattativa.esito:
                    # Dopo un no si scrive subito al mercante: la risposta finirebbe nel campo della nota.
                    continue
            anticipato = chiedi_nota(partita, schermo)


def spiega(errore: MossaNonValida, partita: Partita, schermo: Schermo) -> None:
    """Perché un messaggio non è valido e che cosa aveva capito il mercante, così si riscrive meglio."""
    nome = partita.trattativa.scenario.mercante.nome
    capita = in_vista(errore.capita, partita.mondo.catalogo)
    schermo.scrivi(
        f"Questo messaggio non conta e {nome} non se ne ricorda. Aveva capito: {capita}. Ma:\n"
        + "\n".join(f"- {problema}" for problema in errore.problemi)
        + "\nRiscrivilo."
    )


def chiedi_nota(partita: Partita, schermo: Schermo) -> str:
    """Il campo per la nota, sempre presente e facoltativo. Se ci trova un comando, lo restituisce."""
    nota = schermo.chiedi("  Nota (Invio per saltarla): ").strip()
    if nota.lower() in COMANDI and not partita.trattativa.esito:
        return nota
    if nota:
        partita.registro.aggiungi_nota(nota, len(partita.registrata().turni))
    return ""


def chiudi(partita: Partita, schermo: Schermo) -> None:
    """Come è finita, le carte scoperte, il banco e un giudizio, se chi ha giocato vuole darlo."""
    registrata = partita.registrata()
    schermo.scrivi("\n" + finale(registrata.fine, partita.mondo.catalogo))
    schermo.scrivi("\n" + scopri_le_carte(registrata))
    schermo.scrivi("\n" + scopri_il_banco(registrata))
    giudizio = schermo.chiedi("\nUn giudizio in una riga (Invio per saltarlo): ").strip()
    if giudizio:
        partita.registro.aggiungi_nota(giudizio)


def scegli_partita(scelte: argparse.Namespace, mondo: Mondo, archivio: Archivio) -> Partita:
    """Una partita nuova, oppure l'ultima in pausa."""

    def crea_client(raccolta: Raccolta) -> ClientModelli:
        return ClientModelli(MODELLO_MERCANTE, raccolta)

    if scelte.riprendi:
        in_pausa = interrotte(archivio)
        if not in_pausa:
            raise SystemExit("Su questo computer non ci sono trattative in pausa.")
        partita = riprendi(in_pausa[-1], mondo, archivio, crea_client, scelte.massimo)
        if scelte.professore and not partita.carte_scoperte:
            raise SystemExit("Questa trattativa è cominciata a carte coperte: riprendila senza --professore.")
        return partita
    situazioni = carica_situazioni()
    situazione = prossima(situazioni, archivio)
    if scelte.situazione is not None:
        situazione = next(una for una in situazioni if una.numero == scelte.situazione)
    scenario = prepara_scenario(mondo, situazione, scelte.seme)
    return Partita(
        mondo,
        archivio,
        crea_client,
        Trattativa.comincia(scenario),
        situazione=situazione.testo,
        carte_scoperte=scelte.professore,
        massimo=scelte.massimo,
    )


if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description="Tratta con il mercante. I suoi turni si pagano.")
    argomenti.add_argument("--riprendi", action="store_true", help="continua l'ultima trattativa in pausa")
    argomenti.add_argument(
        "--professore", action="store_true", help="mostra ragionamento, statistiche e scarti"
    )
    argomenti.add_argument("--seme", type=int, help="una situazione precisa invece di una a caso")
    argomenti.add_argument(
        "--situazione",
        type=int,
        choices=[situazione.numero for situazione in carica_situazioni()],
        help="che cosa provare, dall'elenco in dati/situazioni.json; senza, la meno provata",
    )
    argomenti.add_argument("--massimo", type=float, default=SPESA_MASSIMA, help="dollari per la trattativa")
    opzioni = argomenti.parse_args()

    # Il terminale di Windows può non avere tutte le lettere accentate e le virgolette del testo.
    sys.stdout.reconfigure(encoding="utf-8")
    if not os.environ.get("MISTRAL_API_KEY", "").strip():
        raise SystemExit("Manca la chiave: lancia il comando con uv run --env-file .env")
    try:
        gioca(scegli_partita(opzioni, carica_mondo(), ARCHIVIO), Schermo(input, print))
    except (RipresaImpossibile, TrattativaOccupata) as problema:
        raise SystemExit(f"Non si può: {problema}") from None
