# Che cosa vede ciascuna delle due parti (RF-1.2, RF-1.4, RF-1.6). Lo scenario contiene
# anche i segreti: le viste si riempiono campo per campo, mai copiandolo, così un campo nuovo
# non arriva a un modello senza che qualcuno l'abbia deciso.

from pydantic import BaseModel

from economia import Intervallo, stima
from mondo import Citta, Esemplare, TipoOggetto
from scenario import Bisogno, Scenario


class EsemplareVisto(BaseModel):
    """Un esemplare per chi lo guarda: la manifattura e il prezzo sono intervalli, mai i valori veri."""

    id: str
    # Nome, prezzo base, rarità e statistica del tipo li conoscono tutti.
    tipo: TipoOggetto
    manifattura: Intervallo
    stima: Intervallo


class VistaMercante(BaseModel):
    """Ciò che il mercante sa all'inizio. Budget e inventario del cliente non ci sono."""

    citta: str
    # Solo le frasi: quanto la giornata sposta le statistiche riguarda il codice.
    giornata: list[str]
    bisogni: list[Bisogno]
    banco: list[EsemplareVisto]


class VistaCliente(BaseModel):
    """Ciò che il cliente sa all'inizio. Bisogni, giornata e statistiche del mercante non ci sono."""

    citta: str
    obiettivo: TipoOggetto
    budget: int
    competenze: dict[str, int]
    banco: list[EsemplareVisto]
    inventario: list[EsemplareVisto]


def guarda(
    esemplare: Esemplare,
    visti: dict[str, Intervallo],
    competenze: dict[str, int],
    citta: Citta,
    quota_fissa: float,
) -> EsemplareVisto:
    """L'esemplare come appare a chi ha queste competenze, con l'intervallo già estratto nello scenario."""
    manifattura = visti[esemplare.id]
    competenza = competenze[esemplare.tipo.categoria]
    return EsemplareVisto(
        id=esemplare.id,
        tipo=esemplare.tipo,
        manifattura=manifattura,
        # Nessun evento da conoscere: nello scenario non ce ne sono ancora.
        stima=stima(esemplare.tipo, manifattura, citta, competenza, [], quota_fissa),
    )


def come_vede_il_mercante(scenario: Scenario, esemplare: Esemplare) -> EsemplareVisto:
    """Un esemplare, suo o del cliente, con le competenze del mercante."""
    competenze = scenario.mercante.competenze
    return guarda(esemplare, scenario.visti_dal_mercante, competenze, scenario.citta, scenario.quota_fissa)


def come_vede_il_cliente(scenario: Scenario, esemplare: Esemplare) -> EsemplareVisto:
    """Un esemplare, suo o del mercante, con le competenze del cliente."""
    competenze = scenario.cliente.competenze
    return guarda(esemplare, scenario.visti_dal_cliente, competenze, scenario.citta, scenario.quota_fissa)


def vista_mercante(scenario: Scenario) -> VistaMercante:
    """Ciò che riceve il modello che interpreta il mercante."""
    giornata = scenario.giornata
    return VistaMercante(
        citta=scenario.citta.nome,
        giornata=[
            giornata.tempo.descrizione,
            giornata.affari.descrizione,
            giornata.umore.descrizione,
            giornata.fatto.descrizione,
        ],
        bisogni=scenario.bisogni,
        banco=[come_vede_il_mercante(scenario, esemplare) for esemplare in scenario.banco],
    )


def vista_cliente(scenario: Scenario) -> VistaCliente:
    """Ciò che riceve il cliente simulato e ciò che legge una persona che tratta."""
    cliente = scenario.cliente
    return VistaCliente(
        citta=scenario.citta.nome,
        obiettivo=cliente.obiettivo,
        budget=cliente.budget,
        competenze=cliente.competenze,
        banco=[come_vede_il_cliente(scenario, esemplare) for esemplare in scenario.banco],
        inventario=[come_vede_il_cliente(scenario, esemplare) for esemplare in cliente.inventario],
    )


def esemplare_per_mercante(scenario: Scenario, id_esemplare: str) -> EsemplareVisto:
    """Un oggetto del cliente come lo vede il mercante, quando il cliente glielo offre."""
    for esemplare in scenario.cliente.inventario:
        if esemplare.id == id_esemplare:
            return come_vede_il_mercante(scenario, esemplare)
    raise KeyError(f"nell'inventario del cliente non c'è {id_esemplare}")


def stime_del_mercante(scenario: Scenario) -> dict[str, Intervallo]:
    """La stima del mercante per ogni esemplare in gioco, suo e del cliente.

    Serve ai conti del codice. Comprende oggetti che il cliente non ha ancora mostrato,
    quindi non va mai copiata intera in una richiesta.
    """
    esemplari = scenario.banco + scenario.cliente.inventario
    return {esemplare.id: come_vede_il_mercante(scenario, esemplare).stima for esemplare in esemplari}


def aumenti_del_mercante(scenario: Scenario) -> dict[str, float]:
    """Quanto valgono in più per il mercante gli esemplari del cliente di cui ha bisogno."""
    maggiorazioni = {bisogno.oggetto.id: bisogno.maggiorazione for bisogno in scenario.bisogni}
    return {
        esemplare.id: maggiorazioni[esemplare.tipo.id]
        for esemplare in scenario.cliente.inventario
        if esemplare.tipo.id in maggiorazioni
    }
