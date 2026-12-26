# Prove sullo stato della trattativa: gli appunti che si accumulano, le ultime offerte e le distanze.

import pytest

from giornata import carica_elenchi
from mercante import carica_mercante
from modello_finto import ClientModelliFinto
from mondo import carica_mondo
from offerta import Offerta
from scenario import crea_scenario
from trattativa import MessaggioCliente, Trattativa

MONDO = carica_mondo()
SCENARIO = crea_scenario(74, MONDO, carica_mercante(MONDO), carica_elenchi(MONDO))
OGGETTO = SCENARIO.cliente.obiettivo.id
SCHEDA = ClientModelliFinto("turno_esempio").compila_scheda([]).scheda


def in_monete(monete):
    return Offerta(oggetti_mercante=[OGGETTO], oggetti_cliente=[], monete=monete)


def scheda(monete=None, appunto="Niente di nuovo."):
    """Una scheda valida, con un'offerta in monete oppure senza."""
    offerta = None if monete is None else in_monete(monete)
    azione = "conversa" if offerta is None else "controfferta"
    return SCHEDA.model_copy(update={"azione": azione, "offerta": offerta, "appunto": appunto})


def messaggio(monete=None):
    return MessaggioCliente(testo="Allora?", offerta=None if monete is None else in_monete(monete))


@pytest.fixture
def trattativa():
    return Trattativa.comincia(SCENARIO)


def test_gli_appunti_si_accumulano(trattativa):
    trattativa.aggiungi(messaggio(), scheda(appunto="Mente sui prezzi di Porto Salino."))
    # Il modello scrive solo la nota nuova: anche se tace o la cambia, quella vecchia resta.
    trattativa.aggiungi(messaggio(), scheda(appunto=""))
    trattativa.aggiungi(messaggio(), scheda(appunto="Adesso va meglio."))
    assert trattativa.appunti() == ["Mente sui prezzi di Porto Salino.", "", "Adesso va meglio."]


def test_le_statistiche_cambiano_a_ogni_turno(trattativa):
    prima = trattativa.statistiche
    trattativa.aggiungi(messaggio(), scheda())
    # La scheda d'esempio dà 5 punti di fiducia e 5 di fretta.
    assert trattativa.statistiche.fiducia == prima.fiducia + 5
    assert trattativa.statistiche.fretta == prima.fretta + 5
    assert SCENARIO.statistiche == prima


def test_lo_scenario_non_cambia(trattativa):
    # Lo stesso scenario serve anche al modello di partenza: una trattativa non deve toccarlo.
    trattativa.statistiche.fiducia = 99
    assert SCENARIO.statistiche.fiducia != 99


def test_ultime_offerte(trattativa):
    assert trattativa.ultima_del_mercante() is None
    assert trattativa.ultima_del_cliente() is None
    trattativa.aggiungi(messaggio(100), scheda(800))
    trattativa.aggiungi(messaggio(), scheda())
    assert trattativa.ultima_del_mercante() == in_monete(800)
    assert trattativa.ultima_del_cliente() == in_monete(100)


def test_distanze_turno_per_turno(trattativa):
    # Nel primo turno il mercante non ha ancora fatto offerte: non c'è una distanza.
    trattativa.aggiungi(messaggio(100), scheda(800))
    trattativa.aggiungi(messaggio(200), scheda(700))
    # Un turno senza offerte ripete la distanza che c'era.
    trattativa.aggiungi(messaggio(), scheda())
    assert trattativa.distanze(messaggio(650)) == [None, 600, 500, 50]


def test_un_offerta_a_voce_vale_come_una_compilata(trattativa):
    capita = scheda(800).model_copy(update={"offerta_del_cliente": in_monete(100)})
    trattativa.aggiungi(messaggio(), capita)
    assert trattativa.ultima_del_cliente() == in_monete(100)
    # Se il cliente l'aveva già compilata, vale la sua e non ciò che ha capito il mercante.
    trattativa.aggiungi(messaggio(150), capita)
    assert trattativa.ultima_del_cliente() == in_monete(150)
    # Quella del turno che comincia ancora non si conosce: la distanza si ferma al turno prima.
    assert trattativa.distanze(messaggio()) == [None, 650]
