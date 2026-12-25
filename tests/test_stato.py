# Prove sulle statistiche del mercante: i limiti che il codice tiene e le uscite obbligate (RF-5.1–RF-5.3).

import pytest
from pydantic import ValidationError

from stato import Statistiche, Variazione

INIZIALI = Statistiche(pazienza=70, fiducia=40, sospetto=30, fretta=10)


def variazione(statistica, punti):
    return Variazione(statistica=statistica, variazione=punti, motivo="prova")


def test_variazione_normale():
    dopo = INIZIALI.applica([variazione("pazienza", -10), variazione("fretta", 5)])
    assert dopo == Statistiche(pazienza=60, fiducia=40, sospetto=30, fretta=15)


def test_variazione_limitata_a_trenta_punti():
    # Un insulto che il modello pesa 45 punti ne toglie al massimo 30 (RF-5.2).
    assert INIZIALI.applica([variazione("pazienza", -45)]).pazienza == 40
    assert INIZIALI.applica([variazione("sospetto", 45)]).sospetto == 60


def test_variazioni_della_stessa_statistica_sommate_prima_del_limite():
    # -20 e -20 fanno -40, che diventa -30: il limite vale per il turno, non per la singola variazione.
    dopo = INIZIALI.applica([variazione("fiducia", -20), variazione("fiducia", -20)])
    assert dopo.fiducia == 10


def test_valori_tenuti_tra_zero_e_cento():
    quasi_esaurite = Statistiche(pazienza=10, fiducia=95, sospetto=0, fretta=90)
    dopo = quasi_esaurite.applica(
        [
            variazione("pazienza", -25),
            variazione("fiducia", 20),
            variazione("sospetto", -5),
            variazione("fretta", 30),
        ]
    )
    assert dopo == Statistiche(pazienza=0, fiducia=100, sospetto=0, fretta=100)


def test_statistiche_di_prima_restano_uguali():
    INIZIALI.applica([variazione("pazienza", -30)])
    assert INIZIALI.pazienza == 70


@pytest.mark.parametrize(
    ("statistiche", "uscita"),
    [
        (Statistiche(pazienza=0, fiducia=40, sospetto=30, fretta=50), "caccia"),
        (Statistiche(pazienza=40, fiducia=40, sospetto=30, fretta=100), "rimanda"),
        # Se arrivano insieme prevale la pazienza persa.
        (Statistiche(pazienza=0, fiducia=40, sospetto=30, fretta=100), "caccia"),
        (Statistiche(pazienza=1, fiducia=40, sospetto=30, fretta=99), None),
    ],
)
def test_uscite_obbligate(statistiche, uscita):
    assert statistiche.uscita_obbligata() == uscita


def test_statistica_inesistente_rifiutata():
    with pytest.raises(ValidationError):
        variazione("allegria", 10)


def test_valore_fuori_scala_rifiutato():
    with pytest.raises(ValidationError):
        Statistiche(pazienza=120, fiducia=40, sospetto=30, fretta=10)
