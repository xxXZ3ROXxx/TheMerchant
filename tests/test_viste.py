# Prove sulle viste: ognuno vede solo ciò che gli spetta, e i segreti del mercante
# non arrivano al cliente (RF-1.6).

import pytest

from giornata import carica_elenchi
from mercante import carica_mercante
from mondo import carica_mondo
from scenario import Scenario, crea_scenario
from viste import (
    EsemplareVisto,
    VistaCliente,
    VistaMercante,
    aumenti_del_mercante,
    esemplare_per_mercante,
    stime_del_mercante,
    vista_cliente,
    vista_mercante,
)

MONDO = carica_mondo()
OTTONE = carica_mercante(MONDO)
ELENCHI = carica_elenchi(MONDO)
SCENARI = [crea_scenario(seme, MONDO, OTTONE, ELENCHI) for seme in range(300)]


def test_campi_delle_viste():
    # Un campo aggiunto a una vista fa fallire questa prova: va deciso, non può capitare per caso.
    assert set(VistaCliente.model_fields) == {
        "citta",
        "obiettivo",
        "budget",
        "competenze",
        "banco",
        "inventario",
    }
    assert set(VistaMercante.model_fields) == {"citta", "giornata", "bisogni", "banco"}
    assert set(EsemplareVisto.model_fields) == {"id", "tipo", "manifattura", "stima"}


def test_nessun_segreto_nella_vista_del_cliente():
    for scenario in SCENARI:
        testo = vista_cliente(scenario).model_dump_json()
        giornata = scenario.giornata
        frasi = [
            voce.descrizione for voce in (giornata.tempo, giornata.affari, giornata.umore, giornata.fatto)
        ]
        frasi += [bisogno.pista for bisogno in scenario.bisogni]
        assert not any(frase in testo for frase in frasi)
        assert "maggiorazione" not in testo
        assert OTTONE.nome not in testo


def test_niente_del_cliente_nella_vista_del_mercante():
    for scenario in SCENARI:
        vista = vista_mercante(scenario)
        inventario = {esemplare.id for esemplare in scenario.cliente.inventario}
        assert not inventario & {visto.id for visto in vista.banco}
        assert "budget" not in vista.model_dump_json()


def test_il_cliente_vede_gli_intervalli_estratti_per_lui():
    for scenario in SCENARI:
        vista = vista_cliente(scenario)
        for visto in vista.banco + vista.inventario:
            assert visto.manifattura == scenario.visti_dal_cliente[visto.id]


def test_chi_e_esperto_vede_un_intervallo_piu_stretto():
    scenario = SCENARI[0]
    for visto in vista_mercante(scenario).banco:
        larghezza = visto.manifattura[1] - visto.manifattura[0]
        # Competenza 30: al massimo 4 punti, più uno di arrotondamento.
        if OTTONE.competenze[visto.tipo.categoria] == 30:
            assert larghezza <= 5


def test_a_crocevia_la_stima_contiene_il_valore():
    # Lì i fattori della città valgono 1, quindi l'errore di chi guarda è solo nell'intervallo.
    for scenario in SCENARI:
        for visto in vista_mercante(scenario).banco + vista_cliente(scenario).banco:
            basso, alto = visto.stima
            assert basso <= scenario.valori[visto.id] <= alto


def test_oggetto_offerto_visto_sempre_allo_stesso_modo():
    scenario = SCENARI[3]
    offerto = scenario.cliente.inventario[0].id
    assert esemplare_per_mercante(scenario, offerto) == esemplare_per_mercante(scenario, offerto)
    assert esemplare_per_mercante(scenario, offerto).manifattura == scenario.visti_dal_mercante[offerto]


def test_il_mercante_non_puo_guardare_un_oggetto_che_il_cliente_non_ha():
    scenario = SCENARI[3]
    with pytest.raises(KeyError, match="inventario del cliente"):
        esemplare_per_mercante(scenario, scenario.banco[0].id)


def test_stime_e_aumenti_per_i_conti():
    for scenario in SCENARI:
        stime = stime_del_mercante(scenario)
        assert set(stime) == {esemplare.id for esemplare in scenario.banco + scenario.cliente.inventario}
        for visto in vista_mercante(scenario).banco:
            assert stime[visto.id] == visto.stima
        # Gli aumenti riguardano solo ciò che il cliente può dare e al mercante serve.
        bisogni = {bisogno.oggetto.id: bisogno.maggiorazione for bisogno in scenario.bisogni}
        inventario = {esemplare.id for esemplare in scenario.cliente.inventario}
        assert aumenti_del_mercante(scenario) == {
            nome: aumento for nome, aumento in bisogni.items() if nome in inventario
        }


def test_una_trattativa_vecchia_si_rilegge_con_le_stime_di_allora():
    scenario = SCENARI[0]
    # Le prime trattative non salvavano la quota fissa: tutto il prezzo dipendeva dalla manifattura.
    salvato = scenario.model_dump(exclude={"quota_fissa"})
    visto = vista_mercante(Scenario.model_validate(salvato)).banco[0]
    assert visto.stima[0] < stime_del_mercante(scenario)[visto.id][0]
    if OTTONE.competenze[visto.tipo.categoria] < 30:
        assert visto.stima[0] == int(visto.tipo.prezzo_base * visto.manifattura[0] / 100)
