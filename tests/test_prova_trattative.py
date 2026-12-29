# Prove sul comando con cui si giocano le trattative vere: qui il modello è finto e l'archivio temporaneo.

import json
from argparse import Namespace

import pytest

import prova_trattative
from archivio import LUCCHETTO, leggi_chiamate, leggi_contesto
from cliente_regole import MossaNonValida
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE
from offerta import Offerta
from prova_trattative import (
    CLIENTI,
    Ambiente,
    aspetta_i_soldi,
    che_cosa_non_torna,
    esegui,
    file_in_corso,
    file_registro,
    leggi_in_corso,
)
from registro import leggi, ricostruisci
from test_archivio import archivio, client, comune  # noqa: F401
from test_modelli import TURNO_ESEMPIO, ReteFinta, risposta_ok
from test_turno import MONDO
from viste import aumenti_del_mercante


@pytest.fixture
def ambiente(archivio):  # noqa: F811
    # Qui il cliente compila le offerte: nella scheda manca il campo in cui il mercante le ricaverebbe.
    scheda = {nome: valore for nome, valore in TURNO_ESEMPIO.items() if nome != "offerta_del_cliente"}
    rete = ReteFinta(*[risposta_ok(testo=json.dumps(scheda), cache=5000)] * 10)
    return Ambiente(MONDO, archivio, lambda raccolta: client(rete, raccolta, MODELLO_MERCANTE))


@pytest.fixture
def pronte(ambiente):
    esegui(Namespace(comando="prepara", interprete="prove", massimo=0.40), ambiente)
    return ambiente


def turno(testo="Buongiorno!", voglio=(), do=(), monete=0, nome="paziente", confermo=False):
    return Namespace(
        comando="turno",
        nome=nome,
        testo=testo,
        voglio=list(voglio),
        do=list(do),
        monete=monete,
        confermo=confermo,
    )


def registro_di(ambiente, nome="paziente"):
    return file_registro(ambiente.archivio, leggi_in_corso(ambiente.archivio), nome)


def test_ogni_trattativa_ha_i_suoi_file(pronte):
    file = {registro_di(pronte, nome) for nome in CLIENTI}
    assert len({registro.parent.parent for registro in file}) == len(CLIENTI)
    with pytest.raises(SystemExit, match="già trattative in corso"):
        esegui(Namespace(comando="prepara", interprete="prove", massimo=0.40), pronte)


def test_gli_scenari_sono_quelli_dei_ritratti(pronte):
    scenari = {nome: leggi(registro_di(pronte, nome)).partenza.scenario for nome in CLIENTI}
    quota = {
        nome: scenario.cliente.budget / scenario.valori[scenario.cliente.obiettivo.id]
        for nome, scenario in scenari.items()
    }
    assert quota["paziente"] > 1.2
    assert quota["furbo"] > 1.2
    assert quota["povero"] < 0.7
    # Il cliente dello scambio ha qualcosa che al mercante serve, ma non lo sa.
    assert aumenti_del_mercante(scenari["scambio"])


def test_il_cliente_non_vede_i_segreti(pronte):
    testo = esegui(Namespace(comando="vista", nome="scambio"), pronte)
    scenario = leggi(registro_di(pronte, "scambio")).partenza.scenario
    assert str(scenario.cliente.budget) in testo
    for bisogno in scenario.bisogni:
        assert bisogno.pista not in testo
    for esemplare in scenario.banco:
        assert f"manifattura {esemplare.manifattura} " not in testo
    for segreto in ("pazienza", "sospetto", "soglia", str(pronte.archivio.cartella)):
        assert segreto not in testo


def test_un_turno_poi_l_uscita(pronte):
    risposta = esegui(turno(), pronte)
    assert risposta.startswith(carica_mercante(MONDO).nome.upper())
    assert "messaggi mandati: 1" in risposta
    raccolta = registro_di(pronte).parent.parent
    # Finché si gioca la raccolta resta aperta; alla fine si chiude e va nella cartella comune.
    assert leggi_contesto(raccolta).fine is None
    esegui(Namespace(comando="vattene", nome="paziente", testo="Addio."), pronte)
    assert leggi_contesto(raccolta).fine
    assert leggi_contesto(raccolta).riepilogo[MODELLO_MERCANTE].chiamate == 1
    assert leggi(registro_di(pronte)).fine.esito == "uscita del cliente"
    assert leggi(registro_di(pronte)).partenza.compilate
    assert not registro_di(pronte).with_suffix(LUCCHETTO).exists()


def test_accettare_senza_un_offerta(pronte):
    with pytest.raises(MossaNonValida, match="non ha ancora fatto"):
        esegui(Namespace(comando="accetta", nome="paziente", testo=""), pronte)
    assert not registro_di(pronte).with_suffix(LUCCHETTO).exists()


@pytest.mark.parametrize(
    ("testo", "monete", "sbagliato"),
    [
        ("Buongiorno!", None, False),
        ("Ti do 300 monete.", None, True),
        ("Ti do 300 monete.", 300, False),
        ("Ti do 1.200 monete.", 1200, False),
        ("Ti do 300 monete.", 350, True),
        ("Ti do quanto vedi.", 350, False),
        ("Costa 200 altrove: te ne do 350.", 350, False),
    ],
)
def test_una_somma_che_non_torna(testo, monete, sbagliato):
    offerta = monete and Offerta(oggetti_mercante=["tenda"], oggetti_cliente=[], monete=monete)
    assert bool(che_cosa_non_torna(testo, offerta)) is sbagliato


def test_una_distrazione_non_si_paga(pronte):
    assert "NON MANDATO" in esegui(turno("Ti do 300 monete."), pronte)
    assert leggi_chiamate(registro_di(pronte).parent.parent) == []
    # Se è voluto, per esempio per una bugia, si può mandare lo stesso.
    assert "messaggi mandati: 1" in esegui(turno("Altrove costa 300 monete.", confermo=True), pronte)
    with pytest.raises(MossaNonValida, match="al massimo 6"):
        esegui(turno("Voglio tutto.", voglio=list("abcdefg"), monete=1), pronte)


def test_la_spesa_massima_vale_per_tutte_insieme(pronte, monkeypatch):
    attese = []
    monkeypatch.setattr(prova_trattative.time, "sleep", attese.append)
    in_corso = leggi_in_corso(pronte.archivio)

    def posto(nome, peggiore):
        return aspetta_i_soldi(pronte.archivio, in_corso, nome, peggiore)

    registro_di(pronte, "furbo").with_suffix(LUCCHETTO).touch()
    registro_di(pronte, "paziente").with_suffix(LUCCHETTO).touch()
    # Due turni insieme ci stanno solo se ci stanno i loro due casi peggiori.
    assert posto("paziente", 0.20)
    assert not posto("paziente", 0.21)
    assert attese
    # Chi è arrivato prima non aspetta chi è arrivato dopo: altrimenti si fermerebbero a vicenda.
    assert posto("furbo", 0.21)
    registro_di(pronte, "furbo").with_suffix(LUCCHETTO).unlink()
    assert posto("paziente", 0.40)
    esegui(turno(nome="povero"), pronte)
    assert not posto("paziente", 0.40)


def test_ferma_segna_le_interrotte(pronte, capsys):
    esegui(turno(), pronte)
    file = registro_di(pronte)
    esegui(Namespace(comando="ferma"), pronte)
    assert "paziente: interrotta" in capsys.readouterr().out
    assert leggi(file).fine is None
    assert len(ricostruisci(leggi(file)).scambi) == 1
    assert leggi_contesto(file.parent.parent).fine
    assert not file_in_corso(pronte.archivio).exists()
