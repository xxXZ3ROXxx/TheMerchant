# Prove sul file del mondo: il catalogo della scaletta e i controlli sui dati scritti a mano.

import json

import pytest
from pydantic import ValidationError

from mondo import FILE_MONDO, Esemplare, Mondo, carica_mondo

# I tipi di ogni categoria nella sezione «Il mondo» della scaletta operativa.
TIPI_PER_CATEGORIA = {
    "Gioielli": 5,
    "Armi": 6,
    "Minerali": 5,
    "Spezie e viveri": 5,
    "Vestiti": 5,
    "Pesca": 5,
    "Caccia": 6,
    "Casa e viaggio": 5,
}


def dati_del_file():
    return json.loads(FILE_MONDO.read_text(encoding="utf-8"))


def test_catalogo_della_scaletta():
    mondo = carica_mondo()
    assert len(mondo.catalogo) == 42
    for categoria, quanti in TIPI_PER_CATEGORIA.items():
        assert sum(1 for tipo in mondo.catalogo if tipo.categoria == categoria) == quanti


def test_citta_ed_eventi():
    mondo = carica_mondo()
    assert len(mondo.citta) == 3
    assert len(mondo.eventi) == 5
    assert sum(1 for evento in mondo.eventi if evento.tipo == "notizia") == 2
    # Crocevia è il mercato di riferimento, con tutti i fattori a 1.
    assert set(mondo.trova_citta("crocevia").fattori.values()) == {1.0}
    assert mondo.trova_citta("porto_salino").fattore("Pesca") == 0.85
    assert mondo.trova_citta("montefreddo").fattore("Pesca") == 1.2


def test_categoria_scritta_male_fermata():
    dati = dati_del_file()
    dati["catalogo"][0]["categoria"] = "Gioiell"
    with pytest.raises(ValidationError, match="categoria sconosciuta"):
        Mondo.model_validate(dati)


def test_prezzo_negativo_fermato():
    dati = dati_del_file()
    dati["catalogo"][0]["prezzo_base"] = -5
    with pytest.raises(ValidationError):
        Mondo.model_validate(dati)


def test_citta_senza_una_categoria_fermata():
    dati = dati_del_file()
    del dati["citta"][1]["fattori"]["Pesca"]
    with pytest.raises(ValidationError, match="porto_salino"):
        Mondo.model_validate(dati)


def test_evento_su_oggetto_inesistente_fermato():
    dati = dati_del_file()
    dati["eventi"][0]["fattori"] = {"otre_vino": 1.6}
    with pytest.raises(ValidationError, match="otre_vino"):
        Mondo.model_validate(dati)


def test_manifattura_fuori_scala_fermata():
    lanterna = carica_mondo().trova_tipo("lanterna")
    with pytest.raises(ValidationError):
        Esemplare(id="e1", tipo=lanterna, manifattura=5)
