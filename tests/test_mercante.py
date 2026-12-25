# Prove sul profilo del mercante: il file di Ottone e i controlli sui profili scritti male.

import json

import pytest
from pydantic import ValidationError

from mercante import CARTELLA_MERCANTI, Mercante, carica_mercante, controlla_profilo
from mondo import carica_mondo

MONDO = carica_mondo()


def dati_di_ottone():
    return json.loads((CARTELLA_MERCANTI / "ottone.json").read_text(encoding="utf-8"))


def test_profilo_di_ottone():
    ottone = carica_mercante(MONDO)
    assert ottone.nome == "Ottone"
    assert set(ottone.competenze) == set(MONDO.categorie)
    # Esperto solo in due categorie: nelle altre stima con meno precisione.
    esperto_in = [categoria for categoria, valore in ottone.competenze.items() if valore == 30]
    assert esperto_in == ["Minerali", "Casa e viaggio"]
    assert ottone.statistiche_iniziali.pazienza == 70


def test_tratto_fuori_scala_fermato():
    dati = dati_di_ottone()
    dati["tratti"]["avidita"] = 120
    with pytest.raises(ValidationError):
        Mercante.model_validate(dati)


def test_competenza_fuori_scala_fermata():
    dati = dati_di_ottone()
    dati["competenze"]["Minerali"] = 31
    with pytest.raises(ValidationError):
        Mercante.model_validate(dati)


def test_categoria_mancante_fermata():
    dati = dati_di_ottone()
    del dati["competenze"]["Pesca"]
    with pytest.raises(ValueError, match="una competenza per ogni categoria"):
        controlla_profilo(Mercante.model_validate(dati), MONDO)


def test_hobby_con_oggetto_fuori_catalogo_fermato():
    dati = dati_di_ottone()
    dati["hobby"][0]["oggetti"].append("carrozza")
    with pytest.raises(ValueError, match="carrozza"):
        controlla_profilo(Mercante.model_validate(dati), MONDO)


def test_fatto_senza_oggetti_fermato():
    dati = dati_di_ottone()
    dati["fatti"][2]["oggetti"] = []
    with pytest.raises(ValueError, match="compleanno di Berta.*almeno un oggetto"):
        controlla_profilo(Mercante.model_validate(dati), MONDO)
