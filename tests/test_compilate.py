# Prove sulle offerte compilate dal cliente: il mercante le trova già scritte, e la versione in cui le ricava
# dalle parole non se ne accorge. I due modi hanno istruzioni e scheda proprie, il resto è in comune.

import json

import pytest
from pydantic import ValidationError

import prova_modelli
from archivio import Raccolta
from cliente_regole import controlla_offerta
from giornata import carica_elenchi
from istruzioni import A_PAROLE, COMPILATE, componi_istruzioni, etichetta_cache
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE, formato_scheda, leggi_scheda
from modello_finto import come_la_scrive
from mondo import carica_mondo
from offerta import Offerta
from prova_modelli import COPIONI, PRIMO_SEME, PROPOSTE, chi_tratta, compila, gioca_copione, riempi
from registro import Registro, leggi, ricostruisci, trattative
from richiesta import componi
from scenario import crea_scenario
from scheda import SchedaSenzaLettura
from test_archivio import SCOPO, archivio, comune  # noqa: F401
from test_turno import CERCATO, SCENARIO, gioca, in_monete, modello, voce
from trattativa import MessaggioCliente, Trattativa

MONDO = carica_mondo()
OTTONE = carica_mercante(MONDO)
SCAMBIO = Offerta(oggetti_mercante=[CERCATO], oggetti_cliente=["sella"], monete=-100)
PROPOSTA = MessaggioCliente(testo="Ti do la sella, e tu mi dai 100 monete.", offerta=SCAMBIO)


def utente(trattativa, messaggio):
    return componi(trattativa, messaggio, MONDO.catalogo)[1]["content"]


def test_ogni_modo_riempie_tutti_i_suoi_posti():
    for compilate in (False, True):
        assert "<<" not in componi_istruzioni(OTTONE, compilate)
    # Un pezzo uguale nei due modi non dovrebbe avere un posto suo.
    assert all(suo != altro for suo, altro in zip(A_PAROLE, COMPILATE, strict=True))


def test_chi_compila_non_chiede_al_mercante_di_leggere():
    istruzioni = componi_istruzioni(OTTONE, compilate=True)
    assert "offerta_del_cliente" not in istruzioni
    assert "ambiguo" not in istruzioni
    assert "fatta ora" in istruzioni
    assert len(istruzioni) < len(componi_istruzioni(OTTONE))
    # A parole invece niente parla di offerte compilate.
    assert "compila la sua offerta" not in componi_istruzioni(OTTONE)


def test_i_due_modi_non_dividono_la_cache():
    assert etichetta_cache(OTTONE) != etichetta_cache(OTTONE, compilate=True)
    assert etichetta_cache(OTTONE) == etichetta_cache(OTTONE, compilate=False)


def test_la_scheda_ha_un_campo_in_meno():
    chiesti = [
        list(formato_scheda(compilate)["json_schema"]["schema"]["properties"]) for compilate in (False, True)
    ]
    assert "offerta_del_cliente" in chiesti[0]
    assert chiesti[1] == [nome for nome in chiesti[0] if nome != "offerta_del_cliente"]


def test_ogni_modo_legge_solo_la_sua_scheda():
    intera = come_la_scrive(voce()["scheda"])
    senza = json.dumps({k: v for k, v in json.loads(intera).items() if k != "offerta_del_cliente"})
    assert leggi_scheda(intera)[0] and leggi_scheda(senza, compilate=True)[0].offerta_del_cliente is None
    assert leggi_scheda(senza)[0] is None
    assert leggi_scheda(intera, compilate=True)[0] is None
    with pytest.raises(ValidationError):
        SchedaSenzaLettura.model_validate_json(intera)


def test_il_mercante_trova_l_offerta_e_non_deve_indovinare():
    compilata = utente(Trattativa.comincia(SCENARIO, compilate=True), PROPOSTA)
    assert "Offerta del cliente, fatta ora:\n- tu metti" in compilata
    assert "la cifra 100" not in compilata
    # A parole trova i due conti, e quale sia vero lo capisce lui.
    a_parole = utente(Trattativa.comincia(SCENARIO), MessaggioCliente(testo=PROPOSTA.testo))
    assert "fatta ora" not in a_parole


def test_un_offerta_uguale_alla_sua_si_vede():
    trattativa = Trattativa.comincia(SCENARIO, compilate=True)
    gioca(trattativa, modello(voce("controfferta", 900, "Sono {monete_che_ricevi}.")))
    assert "fatta ora: uguale alla tua" in utente(trattativa, in_monete(900))


def test_un_accordo_su_un_offerta_compilata_chiude_subito():
    si = voce("accetta", 900, "Affare fatto.")
    compilata = Trattativa.comincia(SCENARIO, compilate=True)
    gioca(compilata, modello(si), in_monete(900), accordi_da_confermare=True)
    assert compilata.esito == "accordo"
    # A parole il cliente deve ancora dire se era un sì.
    a_parole = Trattativa.comincia(SCENARIO)
    gioca(a_parole, modello(si), in_monete(900), accordi_da_confermare=True)
    assert a_parole.esito is None and a_parole.da_confermare()


def test_una_partita_compilata_non_cambia_quella_a_parole():
    saluto = MessaggioCliente(testo="Buongiorno! Quanto vuoi?")
    prima = componi(Trattativa.comincia(SCENARIO), saluto, MONDO.catalogo), formato_scheda()
    trattativa = Trattativa.comincia(SCENARIO, compilate=True)
    gioca(trattativa, modello(voce(battuta="Vediamo.")), in_monete(100))
    assert (componi(Trattativa.comincia(SCENARIO), saluto, MONDO.catalogo), formato_scheda()) == prima


def test_il_modo_resta_quello_dell_inizio(archivio):  # noqa: F811
    with Raccolta(SCOPO, archivio) as raccolta:
        for nome, compilate in (("a-parole", False), ("compilata", True)):
            trattativa = Trattativa.comincia(SCENARIO, compilate)
            Registro.comincia(raccolta, nome, trattativa, MODELLO_MERCANTE)
    lette = {leggi(file).partenza.nome: leggi(file) for file in trattative(archivio)}
    assert ricostruisci(lette["compilata"]).compilate
    assert not ricostruisci(lette["a-parole"]).compilate
    assert lette["compilata"].partenza.istruzioni != lette["a-parole"].partenza.istruzioni
    _, ripresa = Registro.riprendi(
        next(file for file in trattative(archivio) if "compilata" in file.name), MODELLO_MERCANTE
    )
    assert ripresa.compilate


@pytest.mark.parametrize(("posizione", "nome"), list(enumerate(COPIONI)))
def test_le_proposte_dei_copioni_si_possono_fare(posizione, nome):
    scenario = crea_scenario(PRIMO_SEME + posizione, MONDO, OTTONE, carica_elenchi(MONDO))
    cliente = chi_tratta(scenario)
    assert len(PROPOSTE[nome]) == len(COPIONI[nome])
    for riga, proposta in zip(COPIONI[nome], PROPOSTE[nome], strict=True):
        if proposta:
            offerta = compila(proposta, cliente)
            assert controlla_offerta(offerta, scenario, MONDO.catalogo) == []
            # Se nella riga c'è una somma, è quella compilata: le due versioni dicono la stessa cosa.
            if offerta.monete and any(cifra.isdigit() for cifra in riga):
                assert str(abs(offerta.monete)) in riempi(riga, cliente) or "come prima" in riga


def test_un_copione_compilato_salva_le_offerte(archivio):  # noqa: F811
    finto = modello(*[voce(battuta="Vediamo.")] * 6)
    finto.modello = MODELLO_MERCANTE
    with Raccolta(SCOPO, archivio) as raccolta:
        gioca_copione(
            "offerta bassissima", prova_modelli.PRIMO_SEME, finto, raccolta, MONDO, 1.0, compilate=True
        )
    registrata = leggi(trattative(archivio)[0])
    assert registrata.partenza.compilate
    assert all(riga.cliente.offerta for riga in registrata.turni)
