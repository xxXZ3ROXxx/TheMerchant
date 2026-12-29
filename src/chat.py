# Trattare con il mercante dal terminale (RI-1). Si parla e basta: l'offerta la capisce lui dalle parole.
# Dopo ogni sua risposta si può lasciare una nota, che lui non legge; alla fine si scoprono le carte.
# Ogni turno si salva appena finisce: ci si può fermare e riprendere un altro giorno. I turni si pagano.
#   uv run --env-file .env python src/chat.py
#   uv run --env-file .env python src/chat.py --riprendi

import argparse
import os
import signal
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import NamedTuple

from archivio import ARCHIVIO, Archivio, Raccolta, leggi_chiamate
from battuta import in_vista
from cliente_regole import MossaNonValida, controlla_accettazione
from modelli import MERCANTI, MODELLO_MERCANTE, ClientModelli, ModelloNonDisponibile
from mondo import Mondo, carica_mondo
from partita import (
    SPESA_MASSIMA,
    OggettoScoperto,
    Partita,
    Resoconto,
    carica_situazioni,
    interrotte,
    prepara_scenario,
    prossima,
    resoconto,
    riprendi,
)
from registro import RipresaImpossibile, TrattativaOccupata, leggi
from richiesta import in_monete, intervallo
from rivedi import con_segno, detto_dal_mercante, dialogo, finale, ragionamento, scarti
from trattativa import MessaggioCliente, Trattativa
from vista_cliente import che_cosa_sai, dove_sei, elenchi, nome_e_categoria
from viste import vista_cliente

# Valgono solo da sole sulla riga: dentro una frase sono parole come le altre.
COMANDI = ("accetta", "vattene", "pausa", "banco")
COME_SI_GIOCA = (
    "COME SI GIOCA\n  Parla come al mercato: se fai un'offerta, dilla a parole.\n"
    "  Da sole su una riga: «accetta» prende l'ultima offerta del mercante, «vattene» chiude senza accordo,\n"
    "  «pausa» salva per un altro giorno, «banco» mostra di nuovo gli oggetti."
)


class Schermo(NamedTuple):
    """Da dove arriva ciò che si scrive e dove va ciò che si legge: le prove usano due elenchi."""

    chiedi: Callable[[str], str]
    scrivi: Callable[[str], None]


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


def manda(partita: Partita, messaggio: MessaggioCliente, schermo: Schermo) -> bool:
    """Un messaggio e la risposta del mercante. Restituisce vero se intanto è stato premuto Ctrl+C."""
    nome, catalogo = partita.trattativa.scenario.mercante.nome, partita.mondo.catalogo
    schermo.scrivi(f"         {nome} ci pensa…")
    with senza_interrompere() as premuto:
        riga = partita.manda(messaggio)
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
        partita.accetta()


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
        partita.accetta()
        return
    partita.rifiuta_accordo()
    if not trattativa.esito:
        schermo.scrivi(f"Nessun accordo, la trattativa continua: rispondi a {nome}.")


def scopri_le_carte(fine: Resoconto, nome: str) -> str:
    """I valori veri di ciò che si è scambiato, i bisogni del mercante, le bugie e chi ci ha guadagnato."""
    righe = ["LE CARTE SCOPERTE"]
    for oggetto in fine.banco + fine.del_cliente:
        if oggetto.scambiato:
            stima = intervallo(oggetto.stima)
            righe.append(f"  {oggetto.nome}: valeva {in_monete(oggetto.valore)}, {nome} stimava {stima}")
    righe.append(f"  A {nome} oggi servivano:")
    righe += [f"    {oggetto}: {pista}" for oggetto, pista in fine.bisogni]
    righe += [
        f"  Al turno {bugia.turno} ha imbrogliato: per {bugia.oggetto} diceva {bugia.monete} monete, "
        f"ma ne stimava al massimo {bugia.massimo}"
        for bugia in fine.bugie
    ]
    if fine.accordo:
        vero = fine.guadagno_vero
        chi = "Alla pari" if vero == 0 else f"Ci ha guadagnato {nome}" if vero > 0 else "Ci hai guadagnato tu"
        righe.append(f"  {chi}{f': {in_monete(abs(vero))}' if vero else ''}")
        righe.append(f"  {nome} credeva di guadagnare {con_segno(fine.guadagno_creduto)}")
    return "\n".join(righe)


def scopri_il_banco(banco: list[OggettoScoperto], nome: str) -> str:
    """Tutto il banco del mercante, con la sua stima accanto al prezzo di mercato."""
    righe = []
    for oggetto in banco:
        inizio = nome_e_categoria(oggetto.nome, oggetto.categoria)
        stima = f"{intervallo(oggetto.stima)} monete"
        righe.append(
            f"  {inizio} {nome} lo stimava {stima:<17} prezzo di mercato {in_monete(oggetto.valore)}"
            f"{'  (ora è tuo)' if oggetto.scambiato else ''}"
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
            partita.lascia()
        elif scritto:
            partita.apri()
            messaggio = partita.messaggio(scritto)
            if not partita.bastano_i_soldi(messaggio):
                schermo.scrivi(
                    f"Spesa massima raggiunta ({partita.massimo:.2f} $): la trattativa si ferma qui."
                )
                return
            try:
                fermati = manda(partita, messaggio, schermo)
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
    fine, nome = resoconto(registrata), registrata.partenza.scenario.mercante.nome
    schermo.scrivi("\n" + scopri_le_carte(fine, nome))
    schermo.scrivi("\n" + scopri_il_banco(fine.banco, nome))
    giudizio = schermo.chiedi("\nUn giudizio in una riga (Invio per saltarlo): ").strip()
    if giudizio:
        partita.registro.aggiungi_nota(giudizio)


def scegli_partita(scelte: argparse.Namespace, mondo: Mondo, archivio: Archivio) -> Partita:
    """Una partita nuova, oppure l'ultima in pausa."""

    def crea_client(raccolta: Raccolta, modello: str) -> ClientModelli:
        return ClientModelli(modello, raccolta)

    if scelte.riprendi:
        # Per compilare un'offerta servono i campi della pagina: qui si riprende solo ciò che si fa a parole.
        in_pausa = [file for file in interrotte(archivio) if not leggi(file).partenza.compilate]
        if not in_pausa:
            raise SystemExit("Su questo computer non ci sono trattative a parole da riprendere.")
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
        modello=scelte.modello,
        carte_scoperte=scelte.professore,
        massimo=scelte.massimo,
    )


if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description="Tratta con il mercante. I suoi turni si pagano.")
    argomenti.add_argument(
        "--modello", default=MODELLO_MERCANTE, choices=MERCANTI, help="chi interpreta il mercante"
    )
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
