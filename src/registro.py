# Il registro di una trattativa: un file con un dato JSON per riga (RF-6.1, RD-2). La prima riga è la
# situazione di partenza, poi ce n'è una per turno e una che dice come è finita; in mezzo o in fondo, le note
# di chi ha trattato. Serve a rileggere come ragiona il mercante, a calcolare i risultati e a riprendere una
# trattativa interrotta.
# Il testo mandato al modello non si copia: ogni turno ha i numeri delle sue chiamate nell'archivio.

import platform
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Literal, NamedTuple, Self

from pydantic import BaseModel, model_validator

from archivio import (
    ARCHIVIO,
    LUCCHETTO,
    Archivio,
    Raccolta,
    adesso,
    leggi_righe,
    nome_cartella,
    raccolte,
    togli_riga_a_meta,
)
from economia import Intervallo, guadagni, guadagno_creduto
from istruzioni import etichetta_cache
from modelli import RAGIONAMENTO, Token, token_massimi
from offerta import Offerta
from scenario import Scenario
from scheda import Scheda
from stato import Statistiche
from trattativa import Esito, MessaggioCliente, Trattativa
from turno import Controllo, Turno
from viste import aumenti_del_mercante, stime_del_mercante


class RigaScenario(BaseModel):
    """La prima riga: tutto ciò che serve a rifare la trattativa da capo.

    Lo scenario c'è intero, segreti compresi: se cambia il codice, lo stesso seme ne darebbe un altro.
    """

    tipo: Literal["scenario"] = "scenario"
    nome: str
    quando: datetime
    # Solo questo computer può riprenderla: due copie andrebbero avanti in modi diversi.
    computer: str
    commit: str | None
    modificato: bool
    modello: str
    parametri: dict[str, str | int | float]
    # Il nome della versione delle istruzioni: cambia da solo a ogni modifica del testo.
    istruzioni: str
    # Chi fa il cliente, se serve dirlo meglio di quanto faccia lo scopo della raccolta.
    interprete: str
    # Che cosa si voleva provare, se il programma ha proposto una situazione.
    situazione: str = ""
    # Il cliente compilava le sue offerte, invece di dirle a parole.
    compilate: bool = False
    # Chi trattava leggeva anche i pensieri del mercante: i guadagni di questa trattativa non contano.
    carte_scoperte: bool = False
    statistiche: Statistiche
    scenario: Scenario


class RigaTurno(BaseModel):
    """Un turno finito: che cosa si sono detti, che cosa ha pensato il mercante e quanto è costato."""

    tipo: Literal["turno"] = "turno"
    numero: int
    quando: datetime
    cliente: MessaggioCliente
    # Manca se il turno è bloccato: nessuna delle tre schede andava bene.
    scheda: Scheda | None
    # Ciò che ha letto il cliente: la battuta e, sotto, l'offerta scritta dal codice.
    battuta: str
    offerta: str | None
    prima: Statistiche
    dopo: Statistiche
    stallo: bool
    bloccato: bool
    # Una voce per ogni scheda, comprese quelle scartate con la regola violata (RF-6.2).
    controlli: list[Controllo]
    # I numeri nell'archivio: da qui si risale alla richiesta esatta e alla risposta completa.
    chiamate: list[int]
    token: Token
    costo: float
    secondi: float
    # C'è se la trattativa è finita con questo turno.
    esito: Esito | None

    @model_validator(mode="before")
    @classmethod
    def completa_le_vecchie(cls, riga: dict) -> dict:
        """Nelle trattative più vecchie l'offerta del cliente era già compilata: la scheda non ce l'ha."""
        if isinstance(riga, dict) and isinstance(riga.get("scheda"), dict):
            riga = {**riga, "scheda": {"offerta_del_cliente": None, **riga["scheda"]}}
        return riga


class RigaNota(BaseModel):
    """Un commento di chi ha trattato su una risposta del mercante, che non lo legge mai."""

    tipo: Literal["nota"] = "nota"
    quando: datetime
    # Il turno di cui parla; manca nel giudizio finale, che riguarda tutta la trattativa.
    turno: int | None
    testo: str


class RigaCarte(BaseModel):
    """Chi trattava ha cominciato a leggere i pensieri del mercante a trattativa già aperta."""

    tipo: Literal["carte"] = "carte"
    quando: datetime
    # Quanti turni erano già giocati: fin lì trattava senza sapere.
    turno: int


class RigaEsito(BaseModel):
    """L'ultima riga: come è finita e chi ci ha guadagnato (RF-6.3). Se manca, è una trattativa interrotta."""

    tipo: Literal["esito"] = "esito"
    quando: datetime
    esito: Esito
    # L'ultima frase del cliente, quando a chiudere è stato lui.
    saluto: str
    turni: int
    # Questi quattro contano solo se c'è stato un accordo. I guadagni sono quelli del mercante.
    accordo: Offerta | None = None
    guadagno_vero: int | None = None
    guadagno_creduto: Intervallo | None = None
    bisogni_soddisfatti: list[str] = []
    costo: float
    secondi: float


class Registrata(NamedTuple):
    """Una trattativa letta dal suo file."""

    partenza: RigaScenario
    turni: list[RigaTurno]
    fine: RigaEsito | None
    note: list[RigaNota] = []


class RipresaImpossibile(ValueError):
    """La trattativa salvata non si può continuare, e il messaggio dice perché."""


class TrattativaOccupata(RuntimeError):
    """Un altro programma sta già giocando un turno di questa trattativa."""


def leggi(file: Path) -> Registrata:
    """Tutte le righe di un registro. Una riga scritta a metà non conta: quel turno si rigioca."""
    prima, *altre = leggi_righe(file)
    turni = [RigaTurno.model_validate(riga) for riga in altre if riga["tipo"] == "turno"]
    esiti = [RigaEsito.model_validate(riga) for riga in altre if riga["tipo"] == "esito"]
    note = [RigaNota.model_validate(riga) for riga in altre if riga["tipo"] == "nota"]
    partenza = RigaScenario.model_validate(prima)
    if any(riga["tipo"] == "carte" for riga in altre):
        partenza.carte_scoperte = True
    return Registrata(partenza, turni, esiti[0] if esiti else None, note)


def ricostruisci(registrata: Registrata) -> Trattativa:
    """La trattativa com'era dopo l'ultimo turno salvato, senza chiamare il modello."""
    partenza = registrata.partenza
    trattativa = Trattativa(
        scenario=partenza.scenario, statistiche=partenza.statistiche, compilate=partenza.compilate
    )
    for riga in registrata.turni:
        # Un turno bloccato non entra nella conversazione: chiude soltanto.
        if riga.scheda:
            trattativa.aggiungi(riga.cliente, riga.scheda)
        trattativa.esito = riga.esito
    if registrata.fine:
        trattativa.esito = registrata.fine.esito
    return trattativa


def trattative(archivio: Archivio = ARCHIVIO) -> list[Path]:
    """I registri di tutte le raccolte, dalla più vecchia."""
    return [file for cartella in raccolte(archivio).values() for file in cartella.glob("trattative/*.jsonl")]


@contextmanager
def occupa(file: Path) -> Iterator[None]:
    """Un turno per volta: finché è occupata, un altro programma non può giocare la stessa trattativa."""
    lucchetto = file.with_suffix(LUCCHETTO)
    try:
        # Il sistema crea il file solo se non c'è già: due programmi non possono riuscirci insieme.
        lucchetto.touch(exist_ok=False)
    except FileExistsError:
        raise TrattativaOccupata(
            f"un altro programma sta giocando questa trattativa; se non è così, cancella {lucchetto}"
        ) from None
    try:
        yield
    finally:
        lucchetto.unlink()


class Registro:
    """Il file di una trattativa in corso: si allunga di una riga appena finisce ogni turno."""

    def __init__(self, file: Path) -> None:
        """Si usa attraverso comincia o riprendi."""
        self.file = file

    @classmethod
    def comincia(
        cls,
        raccolta: Raccolta,
        nome: str,
        trattativa: Trattativa,
        modello: str,
        interprete: str = "",
        situazione: str = "",
        carte_scoperte: bool = False,
    ) -> Self:
        """Crea il file nella cartella della raccolta, accanto alle chiamate, e scrive la prima riga."""
        registro = cls(raccolta.cartella / "trattative" / f"{nome_cartella(nome)}.jsonl")
        registro.file.parent.mkdir(exist_ok=True)
        # Fallisce se c'è già: una trattativa salvata non si sovrascrive.
        registro.file.touch(exist_ok=False)
        registro._aggiungi(
            RigaScenario(
                nome=nome,
                quando=adesso(),
                computer=platform.node(),
                commit=raccolta.contesto.commit,
                modificato=raccolta.contesto.modificato,
                modello=modello,
                parametri={"reasoning_effort": RAGIONAMENTO, "max_tokens": token_massimi(modello)},
                istruzioni=etichetta_cache(trattativa.scenario.mercante, trattativa.compilate),
                interprete=interprete,
                situazione=situazione,
                compilate=trattativa.compilate,
                carte_scoperte=carte_scoperte,
                statistiche=trattativa.statistiche,
                scenario=trattativa.scenario,
            )
        )
        return registro

    @classmethod
    def riprendi(cls, file: Path, modello: str) -> tuple[Self, Trattativa]:
        """Riapre una trattativa interrotta e la rimette com'era, pronta per il turno dopo.

        Si rifiuta se nel frattempo è cambiato il mercante: non si saprebbe più quale si sta misurando.
        """
        registro = cls(file)
        registrata = leggi(file)
        partenza = registrata.partenza
        trattativa = ricostruisci(registrata)
        if registrata.fine:
            raise RipresaImpossibile(f"la trattativa è già finita: {trattativa.esito}")
        if partenza.computer != platform.node():
            raise RipresaImpossibile(f"è cominciata su un altro computer: {partenza.computer}")
        adesso_vale = etichetta_cache(partenza.scenario.mercante, partenza.compilate)
        if (partenza.istruzioni, partenza.modello) != (adesso_vale, modello):
            raise RipresaImpossibile(
                f"il mercante è cambiato: era {partenza.istruzioni} con {partenza.modello}, "
                f"adesso è {adesso_vale} con {modello}. Cominciane un'altra"
            )
        togli_riga_a_meta(file)
        if trattativa.esito:
            # Il programma si era fermato tra l'ultimo turno e l'ultima riga.
            registro.chiudi(trattativa)
            raise RipresaImpossibile(f"la trattativa è già finita: {trattativa.esito}")
        return registro, trattativa

    def _aggiungi(self, riga: BaseModel) -> None:
        """Scrive una riga in fondo."""
        with self.file.open("a", encoding="utf-8") as file:
            file.write(riga.model_dump_json() + "\n")

    def aggiungi_turno(
        self, trattativa: Trattativa, messaggio: MessaggioCliente, turno: Turno, prima: Statistiche
    ) -> None:
        """Salva il turno appena finito; prima sono le statistiche con cui era cominciato."""
        risposte = turno.risposte
        self._aggiungi(
            RigaTurno(
                numero=turno.numero,
                quando=adesso(),
                cliente=messaggio,
                scheda=turno.scheda,
                battuta=turno.battuta,
                offerta=turno.offerta,
                prima=prima,
                dopo=trattativa.statistiche,
                stallo=turno.stallo,
                bloccato=turno.bloccato,
                controlli=turno.controlli,
                chiamate=[risposta.chiamata for risposta in risposte if risposta.chiamata],
                token=Token(
                    entrata=sum(risposta.token.entrata for risposta in risposte),
                    cache=sum(risposta.token.cache for risposta in risposte),
                    uscita=sum(risposta.token.uscita for risposta in risposte),
                ),
                costo=turno.costo(),
                secondi=turno.secondi(),
                esito=turno.esito,
            )
        )
        if trattativa.esito:
            self.chiudi(trattativa)

    def aggiungi_nota(self, testo: str, turno: int | None = None) -> None:
        """Salva un commento su un turno o, senza turno, sull'intera trattativa."""
        self._aggiungi(RigaNota(quando=adesso(), turno=turno, testo=testo))

    def scopri_carte(self, turno: int) -> None:
        """Da questo turno chi tratta legge anche i pensieri del mercante."""
        self._aggiungi(RigaCarte(quando=adesso(), turno=turno))

    def chiudi(self, trattativa: Trattativa, saluto: str = "") -> None:
        """Scrive l'ultima riga, con i conti dell'accordo se c'è stato."""
        turni = leggi(self.file).turni
        riga = RigaEsito(
            quando=adesso(),
            esito=trattativa.esito,
            saluto=saluto,
            turni=len(turni),
            costo=sum(turno.costo for turno in turni),
            secondi=sum(turno.secondi for turno in turni),
        )
        accordo = trattativa.accordo()
        if accordo:
            scenario = trattativa.scenario
            aumenti = aumenti_del_mercante(scenario)
            riga.accordo = accordo
            riga.guadagno_vero = guadagni(accordo, scenario.valori)["mercante"]
            riga.guadagno_creduto = guadagno_creduto(accordo, stime_del_mercante(scenario), aumenti)
            riga.bisogni_soddisfatti = [nome for nome in accordo.oggetti_cliente if nome in aumenti]
        self._aggiungi(riga)
