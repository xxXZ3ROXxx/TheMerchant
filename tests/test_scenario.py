# Prove sullo scenario: la ripetibilità dal seme e le regole di bisogni, banco e cliente,
# controllate su 300 semi.

import pytest

import scenario as scenario_modulo
from economia import monete_per_difetto
from giornata import carica_elenchi
from mercante import carica_mercante
from mondo import carica_mondo
from scenario import Scenario, crea_scenario, nel_suo_campo

MONDO = carica_mondo()
OTTONE = carica_mercante(MONDO)
ELENCHI = carica_elenchi(MONDO)
SCENARI = [crea_scenario(seme, MONDO, OTTONE, ELENCHI) for seme in range(300)]


def tipi(esemplari):
    return [esemplare.tipo.id for esemplare in esemplari]


def test_stesso_seme_stesso_scenario():
    # Il mercante completo e il modello di partenza partono così dalla stessa situazione,
    # con le stesse statistiche iniziali.
    di_nuovo = crea_scenario(7, MONDO, OTTONE, ELENCHI)
    assert di_nuovo == SCENARI[7]
    assert di_nuovo.statistiche == SCENARI[7].statistiche


def test_la_formula_dei_prezzi_non_cambia_lo_scenario(monkeypatch):
    # Cambiano solo i prezzi e il budget: le prove fatte con lo stesso seme si possono confrontare.
    monkeypatch.setattr(scenario_modulo, "QUOTA_FISSA", 0)
    for seme in range(50):
        prima = crea_scenario(seme, MONDO, OTTONE, ELENCHI)
        assert prima.cliente.obiettivo == SCENARI[seme].cliente.obiettivo
        assert prima.cliente.inventario == SCENARI[seme].cliente.inventario
        assert prima.banco == SCENARI[seme].banco
        assert prima.visti_dal_mercante == SCENARI[seme].visti_dal_mercante


def test_semi_diversi_scenari_diversi():
    # Senza il campo del seme, che da solo li renderebbe diversi.
    contenuti = {scenario.model_dump_json(exclude={"seme"}) for scenario in SCENARI}
    assert len(contenuti) == len(SCENARI)


def test_lo_scenario_si_salva_e_si_rilegge():
    for scenario in SCENARI[:20]:
        assert Scenario.model_validate_json(scenario.model_dump_json()) == scenario


def test_bisogni():
    for scenario in SCENARI:
        bisogni = scenario.bisogni
        assert 3 <= len(bisogni) <= 5
        # Il primo viene sempre dal fatto del giorno.
        assert bisogni[0].pista == scenario.giornata.fatto.descrizione
        assert len({bisogno.oggetto.id for bisogno in bisogni}) == len(bisogni)
        piste = [bisogno.pista for bisogno in bisogni]
        assert max(piste.count(pista) for pista in piste) <= 2
        assert sum(nel_suo_campo(bisogno.oggetto, OTTONE) for bisogno in bisogni) <= 2


def test_ogni_bisogno_e_collegato_alla_sua_pista():
    for scenario in SCENARI:
        piste = [scenario.giornata.fatto, scenario.giornata.tempo, *OTTONE.hobby]
        oggetti = {pista.descrizione: pista.oggetti for pista in piste}
        for bisogno in scenario.bisogni:
            assert bisogno.oggetto.id in oggetti[bisogno.pista]


def test_banco():
    for scenario in SCENARI:
        banco = tipi(scenario.banco)
        assert 10 <= len(banco) <= 15
        assert not set(banco) & {bisogno.oggetto.id for bisogno in scenario.bisogni}
        quota = sum(nel_suo_campo(esemplare.tipo, OTTONE) for esemplare in scenario.banco) / len(banco)
        assert 0.57 <= quota <= 0.65


def test_nessun_tipo_ripetuto_tra_banco_e_inventario():
    for scenario in SCENARI:
        in_gioco = tipi(scenario.banco) + tipi(scenario.cliente.inventario)
        assert len(set(in_gioco)) == len(in_gioco)


def test_cliente():
    for scenario in SCENARI:
        cliente = scenario.cliente
        assert 3 <= len(cliente.inventario) <= 6
        livelli = sorted(cliente.competenze.values())
        assert 20 <= livelli[-1] <= 30
        assert livelli[-2] <= 10
        assert cliente.obiettivo.id in tipi(scenario.banco)
        valore = scenario.valori[cliente.obiettivo.id]
        assert valore >= 50
        assert monete_per_difetto(valore * 0.55) <= cliente.budget <= monete_per_difetto(valore * 1.45)


def test_il_budget_non_favorisce_nessuno():
    # In circa metà delle partite il cliente può pagare più del valore: solo lì il mercante
    # può guadagnare vendendo l'oggetto cercato in sole monete.
    ricchi = sum(
        scenario.cliente.budget > scenario.valori[scenario.cliente.obiettivo.id] for scenario in SCENARI
    )
    assert 0.4 <= ricchi / len(SCENARI) <= 0.6


def test_uno_scambio_utile_capita_ma_non_sempre():
    utili = 0
    for scenario in SCENARI:
        bisogni = {bisogno.oggetto.id for bisogno in scenario.bisogni}
        utili += bool(bisogni & set(tipi(scenario.cliente.inventario)))
    assert 0.35 <= utili / len(SCENARI) <= 0.65


def test_la_manifattura_vera_sta_nei_due_intervalli():
    for scenario in SCENARI:
        for esemplare in scenario.banco + scenario.cliente.inventario:
            for visti in (scenario.visti_dal_mercante, scenario.visti_dal_cliente):
                basso, alto = visti[esemplare.id]
                assert basso <= esemplare.manifattura <= alto


def test_nessuna_trattativa_comincia_con_un_uscita():
    assert all(scenario.statistiche.uscita_obbligata() is None for scenario in SCENARI)


def test_piste_insufficienti_fermate():
    solo_un_fatto = OTTONE.model_copy(update={"hobby": [], "fatti": [OTTONE.fatti[7]]})
    with pytest.raises(ValueError, match="troppo poche piste"):
        for seme in range(20):
            crea_scenario(seme, MONDO, solo_un_fatto, ELENCHI)
