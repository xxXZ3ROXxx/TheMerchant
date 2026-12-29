# Prove sui calcoli in monete, su casi d'esempio con il risultato già noto: valore di mercato,
# stime, soglia, distanza tra le offerte e guadagni. Le monete si arrotondano per difetto.

import random

import pytest

from economia import (
    ampiezza_intervallo,
    distanza,
    guadagni,
    guadagno_creduto,
    in_stallo,
    manifattura_vista,
    monete_per_difetto,
    soglia_rispettata,
    stima,
    valore_di_mercato,
    valore_offerta,
    valore_per_lui,
)
from mondo import Esemplare, carica_mondo
from offerta import Offerta

MONDO = carica_mondo()
CROCEVIA = MONDO.trova_citta("crocevia")
PORTO_SALINO = MONDO.trova_citta("porto_salino")
MONTEFREDDO = MONDO.trova_citta("montefreddo")
GUERRA = MONDO.trova_evento("voci_guerra")
SICCITA = MONDO.trova_evento("siccita")
NAVE_SPEZIE = MONDO.trova_evento("nave_spezie")

# Le stime del mercante nei casi d'esempio, con numeri scelti per fare conti semplici: stretta per la
# lanterna, del suo campo, larga per la canna; pelle di lupo e sella servono per acquisti e scambi.
STIME_MERCANTE = {
    "lanterna": (120, 129),
    "canna_pesca": (360, 660),
    "pelle_lupo": (300, 500),
    "sella": (748, 792),
}


def esemplare(id_tipo, manifattura):
    return Esemplare(id=id_tipo, tipo=MONDO.trova_tipo(id_tipo), manifattura=manifattura)


def offerta(mercante=(), cliente=(), monete=0):
    """Un'offerta con le sole parti che contano nella prova; le altre restano vuote."""
    return Offerta(oggetti_mercante=list(mercante), oggetti_cliente=list(cliente), monete=monete)


@pytest.mark.parametrize(
    ("id_tipo", "manifattura", "citta", "eventi", "atteso"),
    [
        # Lanterna, prezzo base 240: 72 sono fissi, degli altri 168 la manifattura 50 ne dà metà.
        ("lanterna", 50, CROCEVIA, [], 156),
        # Perfetta, vale il prezzo base.
        ("lanterna", 100, CROCEVIA, [], 240),
        # Canna da pesca, manifattura 83: 660,75 per difetto a Crocevia, poi i fattori delle città.
        ("canna_pesca", 83, CROCEVIA, [], 660),
        ("canna_pesca", 83, PORTO_SALINO, [], 561),
        ("canna_pesca", 83, MONTEFREDDO, [], 792),
        # Spada lunga «bilanciata», manifattura 70: 1990,8, che le voci di guerra portano a 2787,12.
        ("spada_lunga_bilanciata", 70, CROCEVIA, [GUERRA], 2787),
        # La siccità porta l'otre d'acqua da 11,1 a 17,76; una notizia non cambia il valore di oggi.
        ("otre_acqua", 10, CROCEVIA, [SICCITA], 17),
        ("pepe_nero", 50, CROCEVIA, [NAVE_SPEZIE], 117),
        # Il valore più basso del mercato: un otre malandato a Porto Salino.
        ("otre_acqua", 10, PORTO_SALINO, [], 8),
    ],
)
def test_valore_di_mercato(id_tipo, manifattura, citta, eventi, atteso):
    assert valore_di_mercato(esemplare(id_tipo, manifattura), citta, eventi) == atteso


def test_senza_quota_fissa_vale_la_formula_delle_prime_trattative():
    # Tutto il prezzo dipende dalla manifattura: a 50 la lanterna vale metà del prezzo base.
    assert valore_di_mercato(esemplare("lanterna", 50), CROCEVIA, [], quota_fissa=0) == 120
    assert stima(MONDO.trova_tipo("canna_pesca"), (48, 88), CROCEVIA, 0, [], quota_fissa=0) == (360, 660)


def test_arrotondamento_per_difetto_senza_errori_della_virgola():
    assert monete_per_difetto(1000 * 1.15) == 1150
    assert monete_per_difetto(622.5) == 622


@pytest.mark.parametrize(("competenza", "ampiezza"), [(0, 40), (10, 28), (15, 22), (20, 16), (30, 4)])
def test_ampiezza_intervallo(competenza, ampiezza):
    assert ampiezza_intervallo(competenza) == pytest.approx(ampiezza)


@pytest.mark.parametrize("competenza", [0, 7, 15, 30])
def test_manifattura_vista_contiene_quella_vera(competenza):
    larghezza = ampiezza_intervallo(competenza)
    for seme in range(200):
        vera = random.Random(seme).randint(10, 100)
        basso, alto = manifattura_vista(vera, competenza, random.Random(seme + 1000))
        assert 10 <= basso <= vera <= alto <= 100
        # Gli estremi interi possono allargare o stringere l'intervallo di un punto; il taglio lo accorcia.
        if basso > 10 and alto < 100:
            assert larghezza - 1 <= alto - basso <= larghezza + 1


def test_stesso_seme_stesso_intervallo():
    assert manifattura_vista(83, 0, random.Random(42)) == manifattura_vista(83, 0, random.Random(42))


def test_intervallo_tagliato_ai_limiti_della_scala():
    # Con competenza 0 l'intervallo è largo 40: ai due estremi della scala la parte fuori si taglia.
    for seme in range(50):
        assert manifattura_vista(10, 0, random.Random(seme))[0] == 10
        assert manifattura_vista(100, 0, random.Random(seme))[1] == 100


def test_stima_della_canna_fuori_dal_suo_campo():
    # Competenza 0 in pesca: vista tra 48 e 88, stimata tra 477 e 687.
    canna = MONDO.trova_tipo("canna_pesca")
    assert stima(canna, (48, 88), CROCEVIA, 0, []) == (477, 687)


def test_con_competenza_massima_conta_la_citta():
    canna = MONDO.trova_tipo("canna_pesca")
    # A Montefreddo la canna con manifattura 83 vale 792: con competenza 30 la stima la contiene,
    # ma resta un intervallo.
    assert stima(canna, (82, 86), MONTEFREDDO, 30, []) == (786, 811)
    # Con competenza 29 il fattore della città non lo conosce: stima dal solo prezzo base.
    assert stima(canna, (82, 86), MONTEFREDDO, 29, []) == (655, 676)


def test_eventi_nella_stima_solo_se_noti():
    spada = MONDO.trova_tipo("spada_lunga_bilanciata")
    assert stima(spada, (68, 72), CROCEVIA, 30, [GUERRA]) == (2737, 2836)
    assert stima(spada, (68, 72), CROCEVIA, 30, []) == (1955, 2026)


def test_un_bisogno_alza_il_valore_per_lui():
    # La sella stimata tra 748 e 792, con il 40% in più, vale per lui tra 1047 e 1108.
    assert valore_per_lui((748, 792), 0.4) == (1047, 1108)
    assert valore_per_lui((748, 792), 0.0) == (748, 792)


def test_valore_di_un_pacchetto():
    pacchetto = offerta(mercante=["lanterna", "canna_pesca"], monete=600)
    assert valore_offerta(pacchetto, STIME_MERCANTE, {}) == ((480, 789), (600, 600))


def test_le_monete_stanno_dalla_parte_di_chi_le_mette():
    # Paga 300 monete per la pelle, stimata 300–500: la pelle non vale di meno perché lui paga.
    acquisto = offerta(mercante=["lanterna"], cliente=["pelle_lupo"], monete=-300)
    assert valore_offerta(acquisto, STIME_MERCANTE, {}) == ((420, 429), (300, 500))


def test_soglia_del_pacchetto_lanterna_e_canna():
    # Metà degli estremi bassi: (120 + 360) / 2 = 240 monete.
    assert soglia_rispettata(offerta(mercante=["lanterna", "canna_pesca"], monete=240), STIME_MERCANTE, {})
    assert not soglia_rispettata(
        offerta(mercante=["lanterna", "canna_pesca"], monete=239), STIME_MERCANTE, {}
    )


def test_soglia_quando_il_mercante_compra_soltanto():
    # Cede solo monete: la pelle, che stima almeno 300, deve valerne almeno metà.
    assert soglia_rispettata(offerta(cliente=["pelle_lupo"], monete=-600), STIME_MERCANTE, {})
    assert not soglia_rispettata(offerta(cliente=["pelle_lupo"], monete=-601), STIME_MERCANTE, {})


def test_scambio_con_un_oggetto_che_gli_serve():
    # Cede la canna (360) e 1200 monete per la sella: deve valere almeno 780, e ci arriva solo se gli serve.
    scambio = offerta(mercante=["canna_pesca"], cliente=["sella"], monete=-1200)
    assert soglia_rispettata(scambio, STIME_MERCANTE, {"sella": 0.4})
    assert not soglia_rispettata(scambio, STIME_MERCANTE, {})


def test_distanza_tra_le_offerte():
    mercante = offerta(mercante=["lanterna"], monete=240)
    cliente = offerta(mercante=["lanterna"], monete=120)
    assert distanza(mercante, cliente, STIME_MERCANTE) == 120
    # Con un pacchetto, gli esemplari si contano al centro dei loro intervalli di prezzo.
    pacchetto = offerta(mercante=["lanterna", "canna_pesca"], monete=600)
    assert distanza(pacchetto, cliente, STIME_MERCANTE) == 30


def test_guadagni_nel_caso_della_perdita():
    # Lanterna (156) e canna (660) cedute per 600: il mercante perde 216.
    lanterna = esemplare("lanterna", 50)
    canna = esemplare("canna_pesca", 83)
    valori = {pezzo.id: valore_di_mercato(pezzo, CROCEVIA, []) for pezzo in (lanterna, canna)}
    accordo = offerta(mercante=["lanterna", "canna_pesca"], monete=600)
    assert guadagni(accordo, valori) == {"mercante": -216, "cliente": 216}


def test_guadagno_vero_e_creduto():
    # Una pelle di lupo che vale 580 monete, stimata tra 435 e 580, venduta per 532.
    accordo = offerta(mercante=["pelle_lupo"], monete=532)
    assert guadagni(accordo, {"pelle_lupo": 580}) == {"mercante": -48, "cliente": 48}
    assert guadagno_creduto(accordo, {"pelle_lupo": (435, 580)}, {}) == (-48, 97)


def test_nel_guadagno_creduto_conta_quanto_gli_serve():
    scambio = offerta(mercante=["lanterna"], cliente=["sella"], monete=0)
    stime = {"lanterna": (100, 120), "sella": (200, 300)}
    assert guadagno_creduto(scambio, stime, {}) == (80, 200)
    assert guadagno_creduto(scambio, stime, {"sella": 0.5}) == (180, 350)


@pytest.mark.parametrize(
    ("distanze", "fermo"),
    [
        ([15, 15, 15], True),
        # Esattamente il 95% di quella di due turni prima: per il requisito è un avvicinamento.
        ([20, 20, 19], False),
        ([20, 20, 19.5], True),
        # Con una distanza di partenza nulla il controllo non si applica.
        ([0, 4, 4], False),
        ([15, 15], False),
        ([None, 15, 15], False),
        ([15, None, None], False),
        # Conta solo il confronto con due turni prima, non tutta la storia.
        ([100, 40, 30, 39], True),
    ],
)
def test_stallo(distanze, fermo):
    assert in_stallo(distanze) is fermo
