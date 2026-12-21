# Prove sulla giornata: gli elenchi scritti a mano, i fatti di Ottone e lo spostamento delle statistiche.

import json
import random

import pytest
from pydantic import ValidationError

from giornata import (
    FILE_GIORNATA,
    ElenchiGiornata,
    Giornata,
    VoceGiornata,
    carica_elenchi,
    estrai_giornata,
    statistiche_del_giorno,
)
from mercante import Pista, carica_mercante
from mondo import carica_mondo

MONDO = carica_mondo()
OTTONE = carica_mercante(MONDO)
ELENCHI = carica_elenchi(MONDO)


def dati_della_giornata():
    return json.loads(FILE_GIORNATA.read_text(encoding="utf-8"))


def giornata_con(affari, umore):
    return Giornata(
        tempo=Pista(descrizione="prova", oggetti=[]),
        affari=VoceGiornata(descrizione="prova", spostamenti=affari),
        umore=VoceGiornata(descrizione="prova", spostamenti=umore),
        fatto=OTTONE.fatti[0],
    )


def test_quindici_voci_diverse_per_elenco():
    for elenco in (ELENCHI.tempo, ELENCHI.affari, ELENCHI.umore):
        assert len({voce.descrizione for voce in elenco}) == 15


def test_venti_fatti_con_almeno_un_oggetto():
    assert len({fatto.descrizione for fatto in OTTONE.fatti}) == 20
    assert all(fatto.oggetti for fatto in OTTONE.fatti)


def test_stesso_seme_stessa_giornata():
    prima = estrai_giornata(random.Random(5), ELENCHI, OTTONE)
    assert estrai_giornata(random.Random(5), ELENCHI, OTTONE) == prima


def test_affari_fermi_fanno_partire_la_fretta_piu_alta():
    # Il caso del documento delle scelte: la fretta di Ottone parte da 20 invece che da 10.
    statistiche = statistiche_del_giorno(OTTONE, giornata_con({"fretta": 10}, {}))
    assert statistiche.fretta == 20
    assert statistiche.pazienza == OTTONE.statistiche_iniziali.pazienza


def test_affari_e_umore_si_sommano():
    statistiche = statistiche_del_giorno(OTTONE, giornata_con({"pazienza": -5}, {"pazienza": -10}))
    assert statistiche.pazienza == 55


def test_giornata_senza_spostamenti():
    assert statistiche_del_giorno(OTTONE, giornata_con({}, {})) == OTTONE.statistiche_iniziali


def test_spostamento_oltre_dieci_punti_fermato():
    dati = dati_della_giornata()
    dati["affari"][3]["spostamenti"] = {"fretta": 11}
    # Il messaggio dice quale voce correggere.
    with pytest.raises(ValidationError, match=r"affari\.3\.spostamenti\.fretta"):
        ElenchiGiornata.model_validate(dati)


def test_oggetto_fuori_catalogo_fermato(tmp_path):
    dati = dati_della_giornata()
    dati["tempo"][0]["oggetti"] = ["ombrello"]
    percorso = tmp_path / "giornata.json"
    percorso.write_text(json.dumps(dati), encoding="utf-8")
    with pytest.raises(ValueError, match="piove da tre giorni.*ombrello"):
        carica_elenchi(MONDO, percorso)
