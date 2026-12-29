# Prove sulla forma della scheda (RF-3.3–RF-3.6): che cosa si accetta e che cosa va rifiutato.

import copy
import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from scheda import OffertaScritta, Scheda, SchedaScritta

RISPOSTE_FINTE = Path(__file__).resolve().parent / "risposte_finte"
TURNO_ESEMPIO = json.loads((RISPOSTE_FINTE / "turno_esempio.json").read_text(encoding="utf-8"))[0]["scheda"]
OFFERTA = {"oggetti_mercante": ["lanterna"], "oggetti_cliente": [], "monete": 240}


def scheda_con(**cambi):
    """La scheda del turno d'esempio con qualche campo diverso."""
    return {**copy.deepcopy(TURNO_ESEMPIO), **cambi}


def test_scheda_del_turno_esempio():
    scheda = Scheda.model_validate(TURNO_ESEMPIO)
    assert scheda.azione == "conversa"
    assert scheda.offerta is None
    assert [variazione.statistica for variazione in scheda.variazioni_stato] == ["fiducia", "fretta"]


@pytest.mark.parametrize("campo", list(TURNO_ESEMPIO))
def test_ogni_campo_va_scritto(campo):
    senza_campo = scheda_con()
    del senza_campo[campo]
    with pytest.raises(ValidationError, match=campo):
        Scheda.model_validate(senza_campo)


def test_appunto_vuoto_accettato():
    # Il campo va scritto, ma può restare vuoto se non c'è niente da ricordare.
    assert Scheda.model_validate(scheda_con(appunto="")).appunto == ""


def test_campi_in_piu_rifiutati():
    with pytest.raises(ValidationError, match="umore"):
        Scheda.model_validate(scheda_con(umore="allegro"))
    # Vale anche dentro le parti della scheda.
    with pytest.raises(ValidationError, match="sconto"):
        Scheda.model_validate(scheda_con(azione="controfferta", offerta={**OFFERTA, "sconto": 10}))


def test_azione_inventata_rifiutata():
    with pytest.raises(ValidationError, match="azione"):
        Scheda.model_validate(scheda_con(azione="chiude"))


def test_quanti_oggetti_per_parte():
    sei = ["lanterna", "corda", "tenda", "quarzo", "ambra", "sella"]
    piena = {**OFFERTA, "oggetti_mercante": sei}
    assert (
        Scheda.model_validate(scheda_con(azione="controfferta", offerta=piena)).offerta.oggetti_mercante
        == sei
    )
    troppi = {**OFFERTA, "oggetti_mercante": [*sei, "vaso_dipinto"]}
    with pytest.raises(ValidationError, match="oggetti_mercante"):
        Scheda.model_validate(scheda_con(azione="controfferta", offerta=troppi))


@pytest.mark.parametrize("azione", ["accetta", "controfferta"])
def test_azioni_che_richiedono_un_offerta(azione):
    assert Scheda.model_validate(scheda_con(azione=azione, offerta=OFFERTA)).offerta.monete == 240
    with pytest.raises(ValidationError, match="richiede un'offerta"):
        Scheda.model_validate(scheda_con(azione=azione, offerta=None))


@pytest.mark.parametrize("azione", ["rifiuta", "conversa", "rimanda", "caccia"])
def test_azioni_senza_offerta(azione):
    assert Scheda.model_validate(scheda_con(azione=azione)).azione == azione
    with pytest.raises(ValidationError, match="non ammette un'offerta"):
        Scheda.model_validate(scheda_con(azione=azione, offerta=OFFERTA))


def test_giudizi_ammessi():
    affermazione = {
        "frase": "A Porto Salino costa la metà.",
        "giudizio": "non verificabile",
        "motivo": "Non ci vado.",
    }
    scheda = Scheda.model_validate(scheda_con(affermazioni=[affermazione]))
    assert scheda.affermazioni[0].giudizio == "non verificabile"
    with pytest.raises(ValidationError, match="giudizio"):
        Scheda.model_validate(scheda_con(affermazioni=[{**affermazione, "giudizio": "forse"}]))


def lati(mie, sue):
    """Una rete contro un arco, con queste monete sui due lati."""
    return {
        "tu_metti": {"oggetti": ["rete_pesca"], "monete_che_dai": mie},
        "il_cliente_mette": {"oggetti": ["arco_corto"], "monete_che_ricevi": sue},
    }


@pytest.mark.parametrize(("mie", "sue", "attese"), [(0, 450, 450), (450, 0, -450), (0, 0, 0)])
def test_le_monete_stanno_sul_lato_di_chi_le_da(mie, sue, attese):
    scritta = OffertaScritta.model_validate(lati(mie, sue))
    assert scritta.in_offerta().monete == attese
    assert OffertaScritta.da(scritta.in_offerta()) == scritta


def test_le_monete_non_stanno_su_tutti_e_due_i_lati():
    with pytest.raises(ValidationError, match="uno solo dei due"):
        OffertaScritta.model_validate(lati(30, 50))
    with pytest.raises(ValidationError, match="monete"):
        OffertaScritta.model_validate(lati(-30, 0))


def test_la_scheda_scritta_torna_uguale():
    scheda = Scheda.model_validate(scheda_con(azione="controfferta", offerta=OFFERTA))
    assert SchedaScritta.da(scheda).in_scheda() == scheda
    # Il modello scrive i campi nello stesso ordine: la battuta resta in fondo.
    assert list(SchedaScritta.model_fields) == list(Scheda.model_fields)
