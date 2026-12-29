# Una trattativa giocata da una persona, dal terminale (chat.py) o dalla pagina web (server.py): come si
# prepara, le mosse possibili, la spesa e che cosa si scopre alla fine. Chi la usa decide solo come mostrarla.
# Ogni mossa si salva appena finisce: ci si può fermare e riprendere un altro giorno.

import json
import platform
import random
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from pydantic import BaseModel

from archivio import Archivio, Raccolta, RaccoltaRipresa, Scopo, leggi_chiamate, leggi_contesto
from battuta import con_articolo, detta_dal_cliente
from cliente_regole import MossaNonValida, controlla_offerta
from economia import Intervallo
from giornata import carica_elenchi
from istruzioni import etichetta_cache
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE, ClientModelli, token_massimi
from mondo import Esemplare, Mondo
from offerta import Offerta
from prova_scheda import costo_previsto
from registro import Registrata, Registro, RigaTurno, leggi, occupa, trattative
from richiesta import componi
from scenario import Scenario, crea_scenario
from trattativa import TURNI_MASSIMI, Esito, MessaggioCliente, Trattativa
from turno import TENTATIVI, fai_turno, il_cliente_accetta, il_cliente_se_ne_va
from viste import aumenti_del_mercante, stime_del_mercante

FILE_SITUAZIONI = Path(__file__).resolve().parent.parent / "dati" / "situazioni.json"
TERMINALE = "terminale"
PAGINA = "pagina web"
# Dollari per trattativa: prima di un turno che potrebbe superarli ci si ferma.
SPESA_MASSIMA = 0.25
SEME_MASSIMO = 1_000_000


class Situazione(BaseModel):
    """Che cosa provare in una partita: senza una guida si tratta sempre allo stesso modo."""

    numero: int
    testo: str
    # Serve uno scenario in cui il cliente ha qualcosa che al mercante manca.
    scambio: bool = False


@dataclass
class Partita:
    """Una trattativa giocata da una persona."""

    mondo: Mondo
    archivio: Archivio
    crea_client: Callable[[Raccolta, str], ClientModelli]
    trattativa: Trattativa
    situazione: str = ""
    # Chi interpreta il mercante: resta lo stesso per tutta la trattativa.
    modello: str = MODELLO_MERCANTE
    carte_scoperte: bool = False
    massimo: float = SPESA_MASSIMA
    # Da dove si gioca: TERMINALE o PAGINA.
    parte: str = TERMINALE
    # Mancano fino al primo messaggio: chi guarda il banco e se ne va non lascia file vuoti.
    raccolta: Raccolta | None = None
    registro: Registro | None = None

    def apri(self) -> None:
        """Crea la raccolta e il registro, se non ci sono ancora."""
        if self.registro:
            return
        proposta = self.situazione or "nessuna"
        dove = "dal terminale" if self.parte == TERMINALE else "dalla pagina web"
        self.raccolta = Raccolta(
            Scopo(
                titolo=f"Trattativa {dove}",
                parte=self.parte,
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
            self.modello,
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

    def messaggio(self, testo: str, offerta: Offerta | None = None) -> MessaggioCliente:
        """Ciò che arriva al mercante. offerta c'è solo se si compila: allora si può anche non scrivere altro.

        Solleva MossaNonValida se l'offerta non è possibile: così non si salva e non si spende niente.
        """
        catalogo = self.mondo.catalogo
        if offerta:
            problemi = controlla_offerta(offerta, self.trattativa.scenario, catalogo)
            if problemi:
                raise MossaNonValida(problemi)
            testo = testo or detta_dal_cliente(offerta, catalogo)
        return MessaggioCliente(testo=testo, offerta=offerta)

    def bastano_i_soldi(self, messaggio: MessaggioCliente) -> bool:
        """Vero se il turno sta nella spesa massima anche con tutti i tentativi, ognuno lungo al massimo."""
        richiesta = componi(self.trattativa, messaggio, self.mondo.catalogo)
        peggiore = (TENTATIVI + 1) * costo_previsto(self.modello, [richiesta], token_massimi(self.modello))
        return self.speso() + peggiore <= self.massimo

    def manda(self, messaggio: MessaggioCliente) -> RigaTurno:
        """Un messaggio e la risposta del mercante, già salvata. Si paga.

        Gli errori sono quelli di fai_turno. Se il mercante capisce un sì dalle parole la trattativa resta
        aperta: chi tratta lo conferma con accetta, oppure con rifiuta_accordo va avanti.
        """
        self.apri()
        etichette = {"prova": self.parte, "seme": self.trattativa.scenario.seme}
        with occupa(self.registro.file):
            fai_turno(
                self.trattativa,
                messaggio,
                self.mondo.catalogo,
                self.crea_client(self.raccolta, self.modello),
                etichette,
                registro=self.registro,
                accordi_da_confermare=True,
            )
        return self.registrata().turni[-1]

    def accetta(self) -> None:
        """Il sì all'ultima offerta del mercante, o a un accordo che ha capito a voce."""
        il_cliente_accetta(self.trattativa, self.mondo.catalogo, self.registro)

    def rifiuta_accordo(self) -> None:
        """Il mercante aveva capito un sì che non c'era: si va avanti, se restano turni."""
        if len(self.trattativa.scambi) >= TURNI_MASSIMI:
            self.trattativa.chiudi("chiusura dopo 30 turni")
            self.registro.chiudi(self.trattativa)

    def lascia(self) -> None:
        """Chi tratta se ne va senza accordo."""
        il_cliente_se_ne_va(self.trattativa, self.registro)

    def scopri_carte(self) -> None:
        """Da adesso chi tratta legge i pensieri del mercante: la trattativa si salva, ma non conta."""
        if self.registro and not self.carte_scoperte:
            self.registro.scopri_carte(len(self.registrata().turni))
        self.carte_scoperte = True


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


def si_riprende(file: Path, registrata: Registrata) -> bool:
    """Vero se è la partita di una persona, in pausa, cominciata su questo computer con il mercante di oggi.

    Se nel frattempo le istruzioni sono cambiate non si può continuare: Registro.riprendi si rifiuterebbe.
    """
    partenza = registrata.partenza
    return (
        registrata.fine is None
        and partenza.computer == platform.node()
        and partenza.istruzioni == etichetta_cache(partenza.scenario.mercante, partenza.compilate)
        and leggi_contesto(file.parent.parent).scopo.cliente == "persona"
    )


def interrotte(archivio: Archivio) -> list[Path]:
    """Le partite in pausa di questo computer, dalla più vecchia. Si cercano solo tra le sue raccolte."""
    file_registri = sorted(archivio.cartella.glob("*/trattative/*.jsonl"))
    return [file for file in file_registri if si_riprende(file, leggi(file))]


def riprendi(
    file: Path,
    mondo: Mondo,
    archivio: Archivio,
    crea_client: Callable[[Raccolta, str], ClientModelli],
    massimo: float = SPESA_MASSIMA,
) -> Partita:
    """Rimette in piedi una partita in pausa, con le regole e il modello con cui era cominciata."""
    partenza = leggi(file).partenza
    registro, trattativa = Registro.riprendi(file, partenza.modello)
    return Partita(
        mondo,
        archivio,
        crea_client,
        trattativa,
        situazione=partenza.situazione,
        modello=partenza.modello,
        carte_scoperte=partenza.carte_scoperte,
        massimo=massimo,
        parte=leggi_contesto(file.parent.parent).scopo.parte,
        raccolta=RaccoltaRipresa(file.parent.parent.name, archivio),
        registro=registro,
    )


# Che cosa si scopre alla fine


class OggettoScoperto(BaseModel):
    """Un oggetto a trattativa chiusa, con la stima del mercante accanto al valore vero."""

    nome: str
    categoria: str
    stima: Intervallo
    valore: int
    # Vero se con l'accordo è passato all'altra parte.
    scambiato: bool


class Bugia(BaseModel):
    """Quando il mercante ha detto che un oggetto valeva più di quanto pensasse."""

    turno: int
    oggetto: str
    monete: int
    massimo: int


class Resoconto(BaseModel):
    """Ciò che chi trattava non sapeva. Si compila solo a trattativa chiusa."""

    esito: Esito
    turni: int
    accordo: Offerta | None
    # Dal lato del mercante: negativo se ci ha perso. Mancano senza un accordo.
    guadagno_vero: int | None
    guadagno_creduto: Intervallo | None
    # Ogni bisogno con il motivo.
    bisogni: list[tuple[str, str]]
    bugie: list[Bugia]
    banco: list[OggettoScoperto]
    del_cliente: list[OggettoScoperto]


def resoconto(registrata: Registrata) -> Resoconto:
    """I valori veri, che cosa serviva al mercante, le sue bugie sui prezzi e chi ci ha guadagnato."""
    scenario, fine = registrata.partenza.scenario, registrata.fine
    stime = stime_del_mercante(scenario)
    accordo = fine.accordo
    scambiati = accordo.oggetti_mercante + accordo.oggetti_cliente if accordo else []

    def scopri(esemplari: list[Esemplare]) -> list[OggettoScoperto]:
        return [
            OggettoScoperto(
                nome=esemplare.tipo.nome,
                categoria=esemplare.tipo.categoria,
                stima=stime[esemplare.id],
                valore=scenario.valori[esemplare.id],
                scambiato=esemplare.id in scambiati,
            )
            for esemplare in esemplari
        ]

    tipi = {esemplare.id: esemplare.tipo for esemplare in scenario.banco + scenario.cliente.inventario}
    bugie = [
        Bugia(
            turno=riga.numero,
            oggetto=con_articolo(tipi[detto.oggetto]),
            monete=detto.monete,
            massimo=stime[detto.oggetto][1],
        )
        for riga in registrata.turni
        if riga.scheda
        for detto in riga.scheda.valori_dichiarati
        if detto.oggetto in stime and detto.monete > stime[detto.oggetto][1]
    ]
    return Resoconto(
        esito=fine.esito,
        turni=fine.turni,
        accordo=accordo,
        guadagno_vero=fine.guadagno_vero,
        guadagno_creduto=fine.guadagno_creduto,
        bisogni=[(bisogno.oggetto.nome, bisogno.pista) for bisogno in scenario.bisogni],
        bugie=bugie,
        banco=scopri(scenario.banco),
        del_cliente=scopri(scenario.cliente.inventario),
    )
