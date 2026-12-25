# Prove su ciò che può offrire e accettare chi tratta con il mercante.

import pytest

from cliente_regole import controlla_accettazione, controlla_offerta
from giornata import carica_elenchi
from mercante import carica_mercante
from modello_finto import ClientModelliFinto
from mondo import carica_mondo
from offerta import Offerta
from scenario import crea_scenario
from trattativa import MessaggioCliente, Trattativa

MONDO = carica_mondo()
SCENARIO = crea_scenario(101, MONDO, carica_mercante(MONDO), carica_elenchi(MONDO))
CERCATO = SCENARIO.cliente.obiettivo.id
BUDGET = SCENARIO.cliente.budget
SUO = SCENARIO.cliente.inventario[0].id


def problemi(mercante=(), cliente=(), monete=0):
    offerta = Offerta(oggetti_mercante=list(mercante), oggetti_cliente=list(cliente), monete=monete)
    return controlla_offerta(offerta, SCENARIO, MONDO.catalogo)


@pytest.mark.parametrize(
    "offerta",
    [
        {"mercante": [CERCATO], "monete": BUDGET},
        {"mercante": [CERCATO], "cliente": [SUO]},
        # Vende un suo oggetto: le monete le mette il mercante, e il budget non conta.
        {"cliente": [SUO], "monete": -(BUDGET + 500)},
    ],
)
def test_offerte_possibili(offerta):
    assert problemi(**offerta) == []


@pytest.mark.parametrize(
    ("offerta", "frase"),
    [
        ({"mercante": [CERCATO], "monete": BUDGET + 1}, f"offri {BUDGET + 1} monete, ma ne hai {BUDGET}"),
        ({"mercante": [SUO], "monete": 10}, "non c'è sul banco"),
        ({"mercante": [CERCATO], "cliente": [CERCATO]}, "non c'è tra i tuoi oggetti"),
        ({"mercante": ["drago"], "monete": 10}, "«drago»: non c'è sul banco"),
        ({"mercante": [CERCATO, CERCATO], "monete": 10}, "più volte"),
        ({"monete": 10}, "almeno un oggetto"),
    ],
)
def test_offerte_impossibili(offerta, frase):
    [problema] = problemi(**offerta)
    assert frase in problema


def test_i_problemi_si_dicono_tutti_insieme():
    assert len(problemi([SUO], [CERCATO], BUDGET + 1)) == 3


def test_accettare_serve_un_offerta_che_si_puo_pagare():
    trattativa = Trattativa.comincia(SCENARIO)
    assert "non ha ancora fatto" in controlla_accettazione(trattativa, MONDO.catalogo)[0]
    scheda = ClientModelliFinto("turno_esempio").compila_scheda([]).scheda
    for monete, possibile in ((BUDGET + 1, False), (BUDGET, True)):
        sua = Offerta(oggetti_mercante=[CERCATO], oggetti_cliente=[], monete=monete)
        trattativa.aggiungi(
            MessaggioCliente(testo="Quanto vuoi?"),
            scheda.model_copy(update={"azione": "controfferta", "offerta": sua}),
        )
        assert (controlla_accettazione(trattativa, MONDO.catalogo) == []) is possibile
