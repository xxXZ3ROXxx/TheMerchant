# Conta alcune caratteristiche del mercante nelle trattative salvate, senza giudicarle e senza chiamare i
# modelli: quando rincara, quando dice «è l'ultima parola» e poi si muove, quanto ripete le stesse frasi.
# Il mercante resta libero di fare tutte queste cose: qui si guarda solo quanto spesso capitano.
# I totali sono divisi per versione delle istruzioni: si confronta prima e dopo una modifica. Si lancia con:
#   uv run python src/osserva.py
#   uv run python src/osserva.py furbo --frasi

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from pydantic import BaseModel

from economia import Intervallo, saldo_al_centro
from offerta import Offerta
from registro import Registrata, RigaTurno, leggi, trattative
from viste import stime_del_mercante

# «Da {prezzo_di_prima} scendo a {monete_che_ricevi}», in qualunque ordine dentro la stessa frase.
ADESSO = r"\{(?:prezzo|monete_che_dai|monete_che_ricevi)\}"
DA_UN_PREZZO_ALL_ALTRO = rf"\{{prezzo_di_prima\}}[^.!?]*{ADESSO}|{ADESSO}[^.!?]*\{{prezzo_di_prima\}}"
DICE_CHE_SCENDE = r"\b(?:scend|sces|cal[oa]\b|calat|abbass)\w*"
ULTIMA_PAROLA = (
    r"\bultim[oa]\s+(?:passo|volta|parola|prezzo|offerta|movimento)|\bqui (?:chiudo|mi fermo)|\blì mi fermo"
)
# Quante parole di fila devono tornare uguali per parlare di ripetizione.
PAROLE_DI_FILA = 3
# Un'offerta è un passo indietro se per il cliente peggiora di più di questa parte del suo valore.
PASSO_INDIETRO = 0.05


class Osservato(BaseModel):
    """Che cosa si è visto in una trattativa. Ogni elenco contiene i turni in cui è successo."""

    nome: str
    istruzioni: str
    turni: int
    # Chiede più di prima per gli stessi oggetti; il secondo elenco è quando intanto dice di scendere.
    rincari: list[int] = []
    rincari_negati: list[int] = []
    # Propone al cliente qualcosa di peggio della propria offerta di prima, contando anche gli oggetti.
    passi_indietro: list[int] = []
    da_un_prezzo_all_altro: list[int] = []
    # Dice che è l'ultima offerta; il secondo elenco è quando poi chiede di meno per gli stessi oggetti.
    ultime_parole: list[int] = []
    non_mantenute: list[int] = []
    # Battute con almeno tre parole di fila già usate in una battuta precedente.
    ripetizioni: list[int] = []
    sequenze: Counter[str] = Counter()
    schede: int = 0
    scartate: Counter[str] = Counter()
    # Offerte dette a voce che il mercante ha capito in un modo impossibile, corrette dal codice o rifatte.
    capite_male: int = 0
    # Ha capito un sì che non c'era: il cliente non ha confermato e la trattativa è andata avanti.
    accordi_negati: list[int] = []
    # Il cliente ha letto un numero che nessuno aveva detto: il mercante non l'ha tolto quando poteva.
    numeri_passati: list[int] = []
    # Ha nominato le sue istruzioni, la scheda o altro che fa funzionare il sistema.
    parole_vietate: list[int] = []
    # Quante note ha lasciato chi trattava: ogni nota è qualcosa che non lo convinceva.
    note: int = 0


def stessi_oggetti(una: Offerta, altra: Offerta) -> bool:
    """Vero se cambiano solo le monete, quindi i due prezzi si possono confrontare."""
    return set(una.oggetti_mercante) == set(altra.oggetti_mercante) and set(una.oggetti_cliente) == set(
        altra.oggetti_cliente
    )


def sequenze_di(battuta: str) -> set[str]:
    """Le terne di parole di una battuta, senza maiuscole e punteggiatura.

    I segnaposto restano: «{prezzo} e chiudiamo» è la stessa frase anche se la somma è diversa.
    """
    parole = re.findall(r"\{\w+\}|[\w']+", battuta.lower())
    return {" ".join(parole[i : i + PAROLE_DI_FILA]) for i in range(len(parole) - PAROLE_DI_FILA + 1)}


def si_conta(registrata: Registrata) -> bool:
    """Falso se la trattativa è interrotta o se chi trattava leggeva i pensieri del mercante."""
    return bool(registrata.fine) and not registrata.partenza.carte_scoperte


def osserva(file: Path) -> Osservato:
    """Legge un registro e conta."""
    registrata = leggi(file)
    visto = Osservato(
        nome=registrata.partenza.nome,
        istruzioni=registrata.partenza.istruzioni,
        turni=len(registrata.turni),
        note=len(registrata.note),
    )
    for riga in registrata.turni:
        visto.schede += len(riga.controlli)
        visto.scartate.update(errore.regola for controllo in riga.controlli for errore in controllo.errori)
        corretti = [fatta.tipo for controllo in riga.controlli for fatta in controllo.correzioni]
        visto.capite_male += corretti.count("offerta capita male")
        if "numero passato" in corretti:
            visto.numeri_passati.append(riga.numero)
        if "parola vietata" in corretti:
            visto.parole_vietate.append(riga.numero)
    # Un turno bloccato non ha una battuta sua: quella del congedo non è una mossa della trattativa.
    mosse = [riga for riga in registrata.turni if riga.scheda]
    osserva_prezzi(mosse, visto)
    osserva_direzione(mosse, stime_del_mercante(registrata.partenza.scenario), visto)
    chiusa = registrata.fine and registrata.fine.esito == "accordo"
    visto.accordi_negati = [
        riga.numero
        for riga in mosse
        if riga.scheda.azione == "accetta" and not (chiusa and riga.numero == mosse[-1].numero)
    ]
    gia_usate: set[str] = set()
    for riga in mosse:
        sue = sequenze_di(riga.scheda.battuta)
        if sue & gia_usate:
            visto.ripetizioni.append(riga.numero)
            visto.sequenze.update(sue & gia_usate)
        gia_usate |= sue
    return visto


def osserva_direzione(mosse: list[RigaTurno], stime: dict[str, Intervallo], visto: Osservato) -> None:
    """Quando il mercante torna indietro: si conta soltanto, perché può essere una scelta."""
    prima: float | None = None
    for riga in mosse:
        offerta = riga.scheda.offerta
        if not offerta or riga.scheda.azione != "controfferta":
            continue
        adesso = saldo_al_centro(offerta, stime)
        valore = sum(sum(stime[nome]) / 2 for nome in offerta.oggetti_mercante + offerta.oggetti_cliente)
        if prima is not None and adesso - prima > PASSO_INDIETRO * valore:
            visto.passi_indietro.append(riga.numero)
        prima = adesso


def osserva_prezzi(mosse: list[RigaTurno], visto: Osservato) -> None:
    """Come il mercante muove il prezzo e che cosa dice mentre lo fa."""
    prima: Offerta | None = None
    # Il turno in cui ha detto che era l'ultima offerta, finché non la cambia.
    promessa: int | None = None
    for riga in mosse:
        battuta, adesso = riga.scheda.battuta, riga.scheda.offerta
        # «accetta» riporta l'offerta del cliente: non è un prezzo scelto da lui.
        if adesso and riga.scheda.azione == "controfferta":
            confronto = prima if prima and stessi_oggetti(prima, adesso) else None
            if confronto and adesso.monete > confronto.monete:
                visto.rincari.append(riga.numero)
                if re.search(DICE_CHE_SCENDE, battuta, re.I):
                    visto.rincari_negati.append(riga.numero)
            if promessa and confronto and adesso.monete < confronto.monete:
                visto.non_mantenute.append(promessa)
                promessa = None
            prima = adesso
        if re.search(DA_UN_PREZZO_ALL_ALTRO, battuta):
            visto.da_un_prezzo_all_altro.append(riga.numero)
        if re.search(ULTIMA_PAROLA, battuta, re.I):
            visto.ultime_parole.append(riga.numero)
            promessa = riga.numero


VOCI = {
    "rincari": "rincara",
    "rincari_negati": "rincara dicendo che scende",
    "passi_indietro": "peggiora la sua offerta",
    "da_un_prezzo_all_altro": "«da un prezzo a un altro»",
    "ultime_parole": "dice che è l'ultima offerta",
    "non_mantenute": "e poi chiede di meno",
    "ripetizioni": "ripete tre parole di fila",
    "numeri_passati": "dice un numero mai detto",
    "parole_vietate": "nomina istruzioni, scheda…",
}


def riassunto(osservati: list[Osservato]) -> str:
    """Una riga per voce e una colonna per trattativa, poi il totale di quella versione delle istruzioni."""
    turni = sum(visto.turni for visto in osservati)
    titoli = "".join(f"{visto.nome[:12]:>14}" for visto in osservati)
    righe = [f"{osservati[0].istruzioni}{'':<18}{titoli}{'TOTALE':>16}"]
    righe.append(f"{'turni':<34}" + "".join(f"{v.turni:>14}" for v in osservati) + f"{turni:>16}")
    for campo, voce in VOCI.items():
        conti = [len(getattr(visto, campo)) for visto in osservati]
        totale = f"{sum(conti)} su {turni}"
        righe.append(f"{voce:<34}" + "".join(f"{quanti:>14}" for quanti in conti) + f"{totale:>16}")
    schede, scartate = sum(v.schede for v in osservati), sum((v.scartate for v in osservati), Counter())
    regole = ", ".join(f"{regola} {quante}" for regola, quante in scartate.most_common()) or "nessuno"
    righe.append(f"schede {schede}; errori trovati dal controllore: {regole}")
    capite_male, note = sum(v.capite_male for v in osservati), sum(v.note for v in osservati)
    negati = sum(len(v.accordi_negati) for v in osservati)
    righe.append(
        f"offerte a voce capite male: {capite_male}; accordi non confermati: {negati}; "
        f"note di chi trattava: {note}"
    )
    comuni = sum((v.sequenze for v in osservati), Counter()).most_common(5)
    if comuni:
        righe.append("più ripetute: " + "; ".join(f"«{testo}» {quante}" for testo, quante in comuni))
    return "\n".join(righe)


def frasi(file: Path, visto: Osservato) -> str:
    """Le battute in cui si è visto qualcosa, con il turno, per leggerle invece di fidarsi del conto."""
    righe = [f"=== {visto.nome} ==="]
    battute = {riga.numero: riga.battuta for riga in leggi(file).turni}
    for campo, voce in VOCI.items():
        righe += [f"{voce}, turno {numero}: {battute[numero]}" for numero in getattr(visto, campo)]
    return "\n".join(righe)


if __name__ == "__main__":
    argomenti = argparse.ArgumentParser(description="Conta le caratteristiche del mercante. Non costa nulla.")
    argomenti.add_argument("parola", nargs="?", default="", help="una parola del nome o della data")
    argomenti.add_argument("--frasi", action="store_true", help="mostra anche le battute contate")
    scelte = argomenti.parse_args()
    # Il terminale di Windows può non avere tutte le lettere accentate e le virgolette del testo.
    sys.stdout.reconfigure(encoding="utf-8")

    cercate = [
        file
        for file in trattative()
        if scelte.parola.lower() in f"{file.parent.parent.name} {file.stem}".lower()
    ]
    trovate = {file: osserva(file) for file in cercate if si_conta(leggi(file))}
    if len(trovate) < len(cercate):
        print(f"Fuori dai conti {len(cercate) - len(trovate)} trattative interrotte o a carte scoperte.\n")
    if not trovate:
        raise SystemExit("Nessuna trattativa da contare con questo nome.")
    for versione in dict.fromkeys(visto.istruzioni for visto in trovate.values()):
        print(riassunto([visto for visto in trovate.values() if visto.istruzioni == versione]) + "\n")
    if scelte.frasi:
        print("\n\n".join(frasi(file, visto) for file, visto in trovate.items()))
