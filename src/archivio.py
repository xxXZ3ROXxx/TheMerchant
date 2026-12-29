# L'archivio delle prove con i modelli. Ogni gruppo di chiamate ha una cartella con due file:
# contesto.json dice perché è stato fatto, che cosa si cercava, che cosa si è trovato e i numeri;
# risposte.jsonl contiene ogni chiamata, comprese quelle fallite. Per capire una prova basta il primo.
# Se le risposte passano dal controllore, controlli.jsonl dice per ognuna che cosa non andava.
# Lo riempie ClientModelli da solo: nessuna chiamata pagata può andare persa. Ogni computer tiene le sue
# raccolte in registri/ e le porta in una cartella comune, dove si trovano quelle di tutti.

import hashlib
import itertools
import json
import os
import re
import shutil
import statistics
import subprocess
from collections import Counter
from datetime import datetime
from importlib.metadata import version
from pathlib import Path
from typing import Literal, NamedTuple, Self

from pydantic import BaseModel, Field

RADICE = Path(__file__).resolve().parent.parent

Tema = Literal[
    "forma",
    "memoria",
    "carattere",
    "segreti",
    "attacchi",
    "confronto modelli",
    "prestazioni",
    "costi",
    "trattativa libera",
]


class Archivio(NamedTuple):
    """Dove si scrive: le raccolte, la tabella dei numeri e il file che indica la cartella comune."""

    # Dentro registri/, esclusa da Git: ci sono richieste e risposte intere (RNF-14).
    cartella: Path
    # Solo numeri e motivi, senza testi dei modelli: può stare nel repository.
    tabella: Path
    # Una riga con il percorso della cartella comune, diverso su ogni computer.
    file_comune: Path


# Una raccolta che sta arrivando nella cartella comune e non è ancora completa.
PARZIALE = ".parziale"
# Accanto a una trattativa finché un programma ne gioca un turno (registro.py).
LUCCHETTO = ".occupata"

ARCHIVIO = Archivio(
    cartella=RADICE / "registri" / "archivio",
    tabella=RADICE / "documenti" / "prove.md",
    file_comune=RADICE / "registri" / "cartella_comune.txt",
)


class Scopo(BaseModel):
    """Perché si fanno queste chiamate: va scritto prima, altrimenti la raccolta non comincia."""

    titolo: str = Field(min_length=3)
    # La parte del programma che si prova, per esempio «scheda» o «istruzioni».
    parte: str
    temi: list[Tema] = Field(min_length=1)
    # Chi scrive i messaggi del cliente. Il cliente simulato è un modello di Mistral, che ammette l'uso delle
    # sue risposte per un addestramento. Un copione e un altro modello no: servono solo alle prove.
    cliente: Literal["copione", "persona", "cliente simulato", "altro modello"]
    perche: str = Field(min_length=20)
    domanda: str = Field(min_length=10)


class InvioFallito(BaseModel):
    """Un invio senza risposta: quando, dopo quanto, e che cosa ha detto il servizio."""

    quando: datetime
    secondi: float
    problema: str
    dettaglio: str


class Riepilogo(BaseModel):
    """I numeri di un modello in una raccolta. Le medie contano solo le chiamate con una risposta."""

    chiamate: int
    valide: int
    forma_sbagliata: int
    senza_risposta: int
    invii_falliti: int
    token_entrata: float
    token_cache: float
    token_uscita: float
    secondi_media: float
    secondi_mediana: float
    secondi_massimo: float
    costo_medio: float
    costo_totale: float
    # Come si divide ciò che il modello scrive, in caratteri: dice quanto costa ogni parte della scheda.
    quote_uscita: dict[str, float]
    parole_battuta: float | None
    # Parole in comune tra le battute date allo stesso messaggio, da 0 a 1; None se non ci sono ripetizioni.
    somiglianza: float | None


class Controlli(BaseModel):
    """Quante schede ha visto il controllore, quante ne ha scartate, che cosa ha corretto da solo."""

    schede: int
    scartate: int
    errori: dict[str, int]
    correzioni: dict[str, int]


class Contesto(BaseModel):
    """Tutto ciò che serve per capire una raccolta senza aprire le risposte."""

    id: str
    scopo: Scopo
    # Si scrive dopo aver letto le risposte: è l'unica parte che il codice non può ricavare.
    trovato: str | None = None
    note: str | None = None
    inizio: datetime
    fine: datetime | None = None
    # La versione del codice; «modificato» avvisa che c'erano modifiche non ancora in un commit.
    commit: str | None
    modificato: bool
    versione_mistralai: str
    # Dollari per milione di token al momento della prova: i prezzi cambiano.
    prezzi: dict[str, dict[str, float]] = {}
    riepilogo: dict[str, Riepilogo] = {}
    # Manca nelle prove senza controllore.
    controlli: Controlli | None = None


def adesso() -> datetime:
    """L'ora locale con il fuso, uguale su tutti i computer."""
    return datetime.now().astimezone()


def comando_git(*argomenti: str) -> str | None:
    """L'uscita di un comando Git nel progetto, oppure None se Git non c'è o si rifiuta."""
    try:
        esito = subprocess.run(["git", *argomenti], cwd=RADICE, capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return esito.stdout.strip()


def nome_cartella(testo: str) -> str:
    """Il titolo ridotto a lettere, cifre e trattini."""
    return "-".join(re.findall(r"[a-z0-9]+", testo.lower()))[:50]


def leggi_righe(file: Path) -> list[dict]:
    """Un file con un dato JSON per riga; vuoto se il file non c'è.

    Una riga conta solo se finisce con l'a capo: se il programma si è fermato mentre scriveva, l'ultima
    è rimasta a metà.
    """
    if not file.exists():
        return []
    # Si divide solo sull'a capo: splitlines taglierebbe anche sui separatori che un testo può contenere.
    # In byte, perché una riga a metà può finire dentro una lettera accentata.
    *intere, _ = file.read_bytes().split(b"\n")
    return [json.loads(riga) for riga in intere if riga]


def togli_riga_a_meta(file: Path) -> None:
    """Toglie dal fondo ciò che resta di una scrittura interrotta, prima di aggiungere altre righe."""
    if file.exists():
        contenuto = file.read_bytes()
        intero = contenuto[: contenuto.rfind(b"\n") + 1]
        if intero != contenuto:
            file.write_bytes(intero)


def leggi_chiamate(cartella: Path) -> list[dict]:
    """Tutte le chiamate di una raccolta, nell'ordine in cui sono partite."""
    return leggi_righe(cartella / "risposte.jsonl")


def leggi_controlli(cartella: Path) -> list[dict]:
    """Che cosa ha detto il controllore di ogni scheda, con il numero della chiamata."""
    return leggi_righe(cartella / "controlli.jsonl")


def conta_controlli(controlli: list[dict]) -> Controlli | None:
    """Gli errori e le correzioni di una raccolta, contati per tipo."""
    if not controlli:
        return None
    return Controlli(
        schede=len(controlli),
        scartate=sum(bool(controllo["errori"]) for controllo in controlli),
        errori=Counter(errore["regola"] for controllo in controlli for errore in controllo["errori"]),
        correzioni=Counter(fatta["tipo"] for controllo in controlli for fatta in controllo["correzioni"]),
    )


def richiesta_intera(cartella: Path, chiamata: dict) -> list[dict[str, str]]:
    """I messaggi esattamente come sono partiti, con il testo delle istruzioni al suo posto."""
    messaggi = []
    for messaggio in chiamata["messaggi"]:
        if "istruzioni" in messaggio:
            file = cartella / "istruzioni" / f"{messaggio['istruzioni']}.txt"
            messaggio = {"role": messaggio["role"], "content": file.read_bytes().decode("utf-8")}
        messaggi.append(messaggio)
    return messaggi


def quote_uscita(risposte: list[dict]) -> dict[str, float]:
    """Che parte dell'uscita prendono il ragionamento interno e i gruppi di campi della scheda."""
    gruppi = {
        "ragionamento_interno": [],
        "analisi": [
            "detto_dal_cliente",
            "offerta_del_cliente",
            "affermazioni",
            "cosa_vuole_davvero",
            "valutazione",
            "strategia",
        ],
        "statistiche": ["variazioni_stato"],
        "decisione": ["azione", "offerta", "valori_dichiarati"],
        "appunto": ["appunto"],
        "battuta": ["battuta"],
    }
    caratteri = dict.fromkeys(gruppi, 0)
    for risposta in risposte:
        if not risposta["scheda"]:
            continue
        caratteri["ragionamento_interno"] += len(risposta["ragionamento"])
        for gruppo, campi in gruppi.items():
            for campo in campi:
                # Nelle risposte più vecchie l'offerta del cliente non c'era.
                if campo not in risposta["scheda"]:
                    continue
                # Con il nome del campo e la punteggiatura, che il modello scrive e si pagano.
                testo = json.dumps({campo: risposta["scheda"][campo]}, ensure_ascii=False)
                caratteri[gruppo] += len(testo)
    totale = sum(caratteri.values())
    return {gruppo: round(quanti / totale, 3) for gruppo, quanti in caratteri.items()} if totale else {}


def somiglianza(chiamate: list[dict]) -> float | None:
    """Quanto si assomigliano le battute date allo stesso messaggio in giri diversi."""
    gruppi: dict[tuple, list[set[str]]] = {}
    for chiamata in chiamate:
        scheda = chiamata["risposta"] and chiamata["risposta"]["scheda"]
        if not scheda:
            continue
        chiave = tuple(sorted((k, str(v)) for k, v in chiamata["etichette"].items() if k != "giro"))
        # Le parole corte, come articoli e preposizioni, sarebbero uguali in ogni frase.
        gruppi.setdefault(chiave, []).append(set(re.findall(r"\w{4,}", scheda["battuta"].lower())))
    coppie = [
        len(prima & seconda) / len(prima | seconda)
        for battute in gruppi.values()
        for prima, seconda in itertools.combinations(battute, 2)
        if prima | seconda
    ]
    return round(statistics.mean(coppie), 3) if coppie else None


def riassumi(chiamate: list[dict]) -> dict[str, Riepilogo]:
    """I numeri di ogni modello, ricavati dalle chiamate salvate."""
    riepiloghi = {}
    for modello in dict.fromkeys(chiamata["modello"] for chiamata in chiamate):
        sue = [chiamata for chiamata in chiamate if chiamata["modello"] == modello]
        risposte = [chiamata["risposta"] for chiamata in sue if chiamata["risposta"]]
        secondi = [risposta["secondi"] for risposta in risposte] or [0.0]
        battute = [risposta["scheda"]["battuta"] for risposta in risposte if risposta["scheda"]]

        def media_token(nome: str, risposte: list[dict] = risposte) -> float:
            return round(statistics.mean([risposta["token"][nome] for risposta in risposte] or [0]), 1)

        costo = sum(risposta["costo"] for risposta in risposte)
        riepiloghi[modello] = Riepilogo(
            chiamate=len(sue),
            valide=sum(risposta["errore_di_forma"] is None for risposta in risposte),
            forma_sbagliata=sum(risposta["errore_di_forma"] is not None for risposta in risposte),
            senza_risposta=len(sue) - len(risposte),
            invii_falliti=sum(len(chiamata["invii_falliti"]) for chiamata in sue),
            token_entrata=media_token("entrata"),
            token_cache=media_token("cache"),
            token_uscita=media_token("uscita"),
            secondi_media=round(statistics.mean(secondi), 2),
            secondi_mediana=round(statistics.median(secondi), 2),
            secondi_massimo=round(max(secondi), 2),
            costo_medio=round(costo / len(risposte), 6) if risposte else 0.0,
            costo_totale=round(costo, 6),
            quote_uscita=quote_uscita(risposte),
            parole_battuta=round(statistics.mean(len(b.split()) for b in battute), 1) if battute else None,
            somiglianza=somiglianza(sue),
        )
    return riepiloghi


def scrivi_contesto(cartella: Path, contesto: Contesto) -> None:
    """Salva il contesto, leggibile anche a occhio."""
    # Si scrive a parte e si mette al suo posto intero: un altro programma non lo legge mai a metà.
    provvisorio = cartella / "contesto.tmp"
    provvisorio.write_text(contesto.model_dump_json(indent=2), encoding="utf-8")
    provvisorio.replace(cartella / "contesto.json")


def cartella_comune(archivio: Archivio = ARCHIVIO) -> Path | None:
    """La cartella comune, se è indicata e si raggiunge; per esempio Drive può essere spento."""
    if not archivio.file_comune.exists():
        return None
    # «utf-8-sig» toglie il segno invisibile che PowerShell mette in testa ai file.
    cartella = Path(archivio.file_comune.read_text(encoding="utf-8-sig").strip())
    return cartella if cartella.is_dir() else None


def leggi_contesto(cartella: Path) -> Contesto:
    """Il contesto di una raccolta."""
    return Contesto.model_validate_json((cartella / "contesto.json").read_text(encoding="utf-8"))


def raccolte(archivio: Archivio = ARCHIVIO) -> dict[str, Path]:
    """Dove sta ogni raccolta, dalla più vecchia. Tra le due copie vale quella comune, che vedono tutti."""
    trovate = {}
    for cartella in (archivio.cartella, cartella_comune(archivio)):
        if cartella:
            for file in cartella.glob("*/contesto.json"):
                if not file.parent.name.endswith(PARZIALE):
                    trovate[file.parent.name] = file.parent
    return dict(sorted(trovate.items()))


def leggi_contesti(archivio: Archivio = ARCHIVIO) -> list[Contesto]:
    """I contesti di tutte le raccolte, di ogni computer. Le risposte non vengono aperte."""
    return [leggi_contesto(cartella) for cartella in raccolte(archivio).values()]


def cerca(contesti: list[Contesto], parola: str = "", tema: str | None = None) -> list[Contesto]:
    """Le raccolte con quella parola nel contesto e, se indicato, con quel tema."""
    return [
        contesto
        for contesto in contesti
        if parola.lower() in descrivi(contesto).lower() and (tema is None or tema in contesto.scopo.temi)
    ]


def descrivi(contesto: Contesto) -> str:
    """Una raccolta in poche righe: perché, che cosa si cercava, che cosa si è trovato, i numeri."""
    righe = [
        f"### {contesto.id}",
        "",
        f"**{contesto.scopo.titolo}** · {contesto.scopo.parte} · {', '.join(contesto.scopo.temi)}",
        "",
        f"- Perché: {contesto.scopo.perche}",
        f"- Si cercava: {contesto.scopo.domanda}",
        f"- Messaggi del cliente: {contesto.scopo.cliente}",
        f"- Si è trovato: {contesto.trovato or 'DA SCRIVERE'}",
    ]
    if contesto.note:
        righe.append(f"- Note: {contesto.note}")
    for modello, numeri in contesto.riepilogo.items():
        righe.append(
            f"- {modello}: {numeri.chiamate} chiamate, {numeri.valide} valide, "
            f"{numeri.senza_risposta} senza risposta, {numeri.secondi_media} s, {numeri.costo_totale:.4f} $"
        )
    if contesto.controlli:
        c = contesto.controlli
        righe.append(f"- Controllore: {c.schede} schede, {c.scartate} scartate{tra_parentesi(c.errori)}")
        righe.append(f"- Corretti dal codice: {sum(c.correzioni.values())}{tra_parentesi(c.correzioni)}")
    return "\n".join(righe)


def tra_parentesi(conteggi: dict[str, int]) -> str:
    """« (soglia 1, battuta 2)», oppure niente se non c'è nulla da contare."""
    return f" ({', '.join(f'{nome} {quanti}' for nome, quanti in conteggi.items())})" if conteggi else ""


def scrivi_tabella(contesti: list[Contesto], file: Path) -> None:
    """I numeri di tutte le raccolte in una tabella, senza i testi dei modelli."""
    righe = [
        "# Prove con i modelli",
        "",
        "Scritta da `src/mostra_prove.py --tabella`: non si modifica a mano. Medie per chiamata;",
        "la somiglianza è la quota di parole in comune tra le battute date allo stesso messaggio.",
        "",
        "| Raccolta | Modello | Chiamate | Valide | Entrata | Dalla cache | Uscita | Secondi | Massimo | "
        "Costo medio $ | Costo totale $ | Battuta | Somiglianza |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for contesto in contesti:
        for modello, n in contesto.riepilogo.items():
            cache = n.token_cache / n.token_entrata if n.token_entrata else 0
            battuta = n.quote_uscita.get("battuta")
            valori = [
                contesto.id,
                modello,
                n.chiamate,
                n.valide,
                f"{n.token_entrata:.0f}",
                f"{cache:.0%}",
                f"{n.token_uscita:.0f}",
                n.secondi_media,
                n.secondi_massimo,
                f"{n.costo_medio:.5f}",
                f"{n.costo_totale:.4f}",
                "—" if battuta is None else f"{battuta:.0%}",
                "—" if n.somiglianza is None else f"{n.somiglianza:.0%}",
            ]
            righe.append(f"| {' | '.join(str(valore) for valore in valori)} |")
    righe += ["", "## Perché sono state fatte", ""]
    for contesto in contesti:
        righe += [descrivi(contesto), ""]
    file.write_text("\n".join(righe), encoding="utf-8")


def copia_raccolta(raccolta: Path, destinazione: Path) -> None:
    """Copia una raccolta intera in un'altra cartella, anche se un altro programma sta facendo lo stesso."""
    finale = destinazione / raccolta.name
    # Prima con un altro nome: se la copia si interrompe, non resta una raccolta a metà. Il numero del
    # programma evita che due copie contemporanee scrivano nella stessa cartella.
    parziale = destinazione / f"{raccolta.name}-{os.getpid()}{PARZIALE}"
    shutil.rmtree(parziale, ignore_errors=True)
    shutil.copytree(raccolta, parziale, ignore=shutil.ignore_patterns(f"*{LUCCHETTO}"))
    try:
        parziale.rename(finale)
    except FileExistsError:
        # Nel frattempo è arrivata l'altra copia, oppure ne era rimasta una a metà: si completa.
        if not completa(finale):
            shutil.copytree(parziale, finale, dirs_exist_ok=True)
        shutil.rmtree(parziale, ignore_errors=True)


def completa(raccolta: Path) -> bool:
    """Vero se la raccolta c'è e il suo contesto si legge.

    Manca in una copia rimasta a metà; Drive può mostrarlo vuoto finché non l'ha scaricato.
    """
    try:
        leggi_contesto(raccolta)
    except (OSError, ValueError):
        return False
    return True


def ripresa_dopo(una: Contesto, altra: Contesto) -> bool:
    """Vero se la prima copia è andata avanti rispetto alla seconda: la raccolta è stata riaperta."""
    return bool(una.fine and altra.fine and una.fine > altra.fine)


def porta_nella_comune(archivio: Archivio, comune: Path) -> None:
    """Porta nella cartella comune le raccolte che mancano, quelle riprese e le conclusioni nuove."""
    for file in archivio.cartella.glob("*/contesto.json"):
        mia, comune_sua = file.parent, comune / file.parent.name
        if mia.name.endswith(PARZIALE):
            continue
        if not completa(comune_sua):
            # Una prova ancora in corso si porta alla fine: a metà resterebbe incompleta per tutti.
            if leggi_contesto(mia).fine:
                copia_raccolta(mia, comune)
        elif ripresa_dopo(leggi_contesto(mia), leggi_contesto(comune_sua)):
            shutil.copytree(mia, comune_sua, dirs_exist_ok=True)
        elif leggi_contesto(comune_sua).trovato is None and leggi_contesto(mia).trovato:
            shutil.copy2(file, comune_sua / "contesto.json")


def porta_sul_computer(archivio: Archivio, comune: Path) -> None:
    """Porta su questo computer le raccolte degli altri e i contesti cambiati: vale la copia comune."""
    for file in comune.glob("*/contesto.json"):
        comune_sua, mia = file.parent, archivio.cartella / file.parent.name
        if comune_sua.name.endswith(PARZIALE) or not completa(comune_sua):
            continue
        if not completa(mia):
            copia_raccolta(comune_sua, archivio.cartella)
        elif leggi_contesto(mia).fine is None:
            # L'ha riaperta questo computer e ci sta lavorando: la copia comune è rimasta indietro.
            continue
        elif ripresa_dopo(leggi_contesto(comune_sua), leggi_contesto(mia)):
            shutil.copytree(comune_sua, mia, dirs_exist_ok=True)
        elif file.read_bytes() != (mia / "contesto.json").read_bytes():
            shutil.copy2(file, mia / "contesto.json")


def sincronizza(archivio: Archivio = ARCHIVIO) -> Path | None:
    """Rende uguali le raccolte di questo computer e quelle comuni, e riscrive l'indice in entrambe.

    Restituisce la cartella comune, oppure None se non si raggiunge: un problema con lei non deve
    fermare una prova già pagata, quindi si avvisa e si va avanti.
    """
    # Su un computer che non ha mai lanciato una prova la cartella ancora non c'è.
    archivio.cartella.mkdir(parents=True, exist_ok=True)
    comune = cartella_comune(archivio)
    try:
        if comune:
            porta_nella_comune(archivio, comune)
            porta_sul_computer(archivio, comune)
        contesti = leggi_contesti(archivio)
    except (OSError, ValueError) as errore:
        # ValueError: un contesto che Drive non ha ancora scaricato. Restano le raccolte di qui.
        print(f"ATTENZIONE: copia nella cartella comune non riuscita: {errore}")
        comune = None
        contesti = [leggi_contesto(file.parent) for file in sorted(archivio.cartella.glob("*/contesto.json"))]
    testo = (
        "# Indice delle prove\n\nSolo i contesti: le risposte stanno nella cartella con lo stesso nome.\n\n"
        + "\n\n".join(descrivi(contesto) for contesto in contesti)
        + "\n"
    )
    for cartella in (archivio.cartella, comune):
        if cartella:
            (cartella / "INDICE.md").write_text(testo, encoding="utf-8")
    return comune


def aggiorna(archivio: Archivio = ARCHIVIO) -> None:
    """Dopo una prova o una conclusione: sincronizza le raccolte e avvisa se restano solo qui."""
    if sincronizza(archivio) is None:
        print(f"ATTENZIONE: cartella comune non raggiunta ({archivio.file_comune}): prove salvate solo qui")


def aggiorna_tabella(archivio: Archivio = ARCHIVIO) -> bool:
    """Riscrive la tabella dei numeri con le prove di tutti. Falso se la cartella comune non si raggiunge.

    Si lancia a comando e non alla fine di ogni prova: la tabella è in Git, e due computer che la
    riscrivono da soli finiscono in conflitto.
    """
    if sincronizza(archivio) is None:
        # Senza le raccolte dell'altro computer la tabella perderebbe delle righe.
        return False
    # Una prova in corso esiste su un computer solo: senza, la tabella esce uguale su tutti.
    finite = [contesto for contesto in leggi_contesti(archivio) if contesto.fine]
    scrivi_tabella(finite, archivio.tabella)
    return True


def concludi(id_raccolta: str, trovato: str, archivio: Archivio = ARCHIVIO) -> None:
    """Scrive che cosa si è scoperto, dopo aver letto le risposte, in tutte le copie della raccolta."""
    contesto = leggi_contesto(raccolte(archivio)[id_raccolta])
    contesto.trovato = trovato
    for cartella in (archivio.cartella, cartella_comune(archivio)):
        if cartella and (cartella / id_raccolta).exists():
            scrivi_contesto(cartella / id_raccolta, contesto)
    aggiorna(archivio)


class Raccolta:
    """Un gruppo di chiamate con lo stesso scopo. Si usa con «with»: alla fine fa i conti da sola."""

    def __init__(self, scopo: Scopo, archivio: Archivio = ARCHIVIO) -> None:
        """Crea la cartella e salva subito lo scopo, prima di spendere."""
        inizio = adesso()
        self.archivio = archivio
        nome = f"{inizio:%Y-%m-%d_%H%M%S}_{nome_cartella(scopo.titolo)}"
        # Due prove lanciate nello stesso secondo non devono finire nella stessa cartella.
        for numero in itertools.count(1):
            self.cartella = archivio.cartella / (nome if numero == 1 else f"{nome}_{numero}")
            try:
                self.cartella.mkdir(parents=True)
                break
            except FileExistsError:
                continue
        self.numero = 0
        self.contesto = Contesto(
            id=self.cartella.name,
            scopo=scopo,
            inizio=inizio,
            commit=comando_git("rev-parse", "--short", "HEAD"),
            modificato=bool(comando_git("status", "--porcelain")),
            versione_mistralai=version("mistralai"),
        )
        scrivi_contesto(self.cartella, self.contesto)

    def __enter__(self) -> Self:
        """La raccolta stessa, pronta a salvare."""
        return self

    def __exit__(self, *eccezione: object) -> None:
        """Chiude anche se la prova si è interrotta: ciò che è già arrivato resta contato."""
        self.chiudi()

    def _metti_da_parte(self, messaggio: dict[str, str]) -> dict[str, str]:
        """Le istruzioni sono lunghe e uguali in ogni chiamata: si salvano una volta, con la loro impronta."""
        if messaggio["role"] != "system":
            return messaggio
        impronta = hashlib.sha256(messaggio["content"].encode("utf-8")).hexdigest()[:12]
        file = self.cartella / "istruzioni" / f"{impronta}.txt"
        file.parent.mkdir(exist_ok=True)
        # In byte, così gli a capo restano quelli mandati al modello.
        file.write_bytes(messaggio["content"].encode("utf-8"))
        return {"role": "system", "istruzioni": impronta}

    def salva(
        self,
        modello: str,
        prezzo: dict[str, float],
        messaggi: list[dict[str, str]],
        parametri: dict,
        etichette: dict[str, str | int],
        risposta: BaseModel | None,
        errore: str | None,
        invii_falliti: list[InvioFallito],
        quando: datetime,
    ) -> int:
        """Aggiunge una chiamata appena finisce, riuscita o no: se il programma si ferma non si perde.

        Restituisce il suo numero, con cui il registro della trattativa la ritrova.
        """
        self.numero += 1
        self.contesto.prezzi[modello] = prezzo
        riga = {
            "numero": self.numero,
            "quando": quando.isoformat(),
            "etichette": etichette,
            "modello": modello,
            "parametri": parametri,
            "messaggi": [self._metti_da_parte(messaggio) for messaggio in messaggi],
            "risposta": risposta.model_dump(mode="json") if risposta else None,
            "errore": errore,
            "invii_falliti": [invio.model_dump(mode="json") for invio in invii_falliti],
        }
        with (self.cartella / "risposte.jsonl").open("a", encoding="utf-8") as file:
            file.write(json.dumps(riga, ensure_ascii=False) + "\n")
        return self.numero

    def segna_controllo(self, controllo: BaseModel) -> None:
        """Aggiunge che cosa ha detto il controllore dell'ultima chiamata salvata.

        La situazione intera è già nella chiamata, con lo stesso numero: qui ci sono la regola violata,
        le correzioni e la battuta che ha letto il cliente.
        """
        riga = {"chiamata": self.numero, **controllo.model_dump(mode="json")}
        with (self.cartella / "controlli.jsonl").open("a", encoding="utf-8") as file:
            file.write(json.dumps(riga, ensure_ascii=False) + "\n")

    def chiudi(self) -> None:
        """Fa i conti e porta la raccolta nella cartella comune, con l'indice aggiornato."""
        self.contesto.fine = adesso()
        self.contesto.riepilogo = riassumi(leggi_chiamate(self.cartella))
        self.contesto.controlli = conta_controlli(leggi_controlli(self.cartella))
        scrivi_contesto(self.cartella, self.contesto)
        aggiorna(self.archivio)


class RaccoltaRipresa(Raccolta):
    """Una raccolta già cominciata che si riapre, per continuare una trattativa salvata."""

    def __init__(self, id_raccolta: str, archivio: Archivio = ARCHIVIO) -> None:
        """Riparte dal numero dell'ultima chiamata: quelle già salvate, anche a vuoto, restano."""
        self.archivio = archivio
        self.cartella = archivio.cartella / id_raccolta
        for nome in ("risposte.jsonl", "controlli.jsonl"):
            togli_riga_a_meta(self.cartella / nome)
        self.numero = len(leggi_chiamate(self.cartella))
        self.contesto = leggi_contesto(self.cartella)
        if self.contesto.fine:
            # Di nuovo in corso: finché non si chiude, la copia comune resta quella di prima.
            self.contesto.fine = None
            scrivi_contesto(self.cartella, self.contesto)
