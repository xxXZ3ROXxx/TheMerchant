# Prove sul confronto tra modelli: i copioni si riempiono con ciò che il cliente può sapere, e ogni partita
# arriva in fondo. Il mercante è finto.

import re

import pytest

import prova_modelli
from archivio import Raccolta
from giornata import carica_elenchi
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE
from mondo import carica_mondo
from prova_modelli import COPIONI, chi_tratta, gioca_copione, riempi
from registro import leggi, trattative
from scenario import crea_scenario
from test_archivio import SCOPO, archivio, comune  # noqa: F401
from test_turno import modello, voce

MONDO = carica_mondo()
SCENARIO = crea_scenario(prova_modelli.PRIMO_SEME, MONDO, carica_mercante(MONDO), carica_elenchi(MONDO))


@pytest.mark.parametrize("nome", COPIONI)
def test_i_copioni_si_riempiono(nome):
    cliente = chi_tratta(SCENARIO)
    for riga in COPIONI[nome]:
        testo = riempi(riga, cliente)
        assert "{" not in testo
        # Non offre mai più di ciò che ha.
        assert all(int(somma) <= max(cliente.budget, 80) for somma in re.findall(r"\d+", testo))


def test_un_copione_intero_arriva_in_fondo(archivio):  # noqa: F811
    finto = modello(*[voce(battuta="Vediamo.")] * 6)
    finto.modello = MODELLO_MERCANTE
    with Raccolta(SCOPO, archivio) as raccolta:
        gioca_copione("offerta bassissima", prova_modelli.PRIMO_SEME, finto, raccolta, MONDO, 1.0)
    registrata = leggi(trattative(archivio)[0])
    assert len(registrata.turni) == 6
    # Il mercante non ha mai fatto un prezzo: il cliente se ne va.
    assert registrata.fine.esito == "uscita del cliente"
