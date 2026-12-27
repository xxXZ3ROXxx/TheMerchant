# Prove sulla rilettura: di base mostra solo ciò che ha letto il cliente, a richiesta anche il resto.


import pytest

from archivio import Raccolta
from modelli import MODELLO_MERCANTE
from modello_finto import come_la_scrive
from registro import Registro
from rivedi import AVVISO, elenco, racconta
from test_archivio import SCOPO, archivio, client, comune  # noqa: F401
from test_modelli import ReteFinta, risposta_ok
from test_turno import GIUSTA, MONDO, SCENARIO, SVENDITA, in_monete
from trattativa import Trattativa
from turno import fai_turno, il_cliente_accetta


@pytest.fixture
def salvata(archivio):  # noqa: F811
    """Due turni, il secondo con una scheda scartata, poi il cliente accetta."""
    raccolta = Raccolta(SCOPO, archivio)
    trattativa = Trattativa.comincia(SCENARIO)
    registro = Registro.comincia(raccolta, "rilettura", trattativa, MODELLO_MERCANTE)
    testi = [come_la_scrive(voce["scheda"]) for voce in (GIUSTA, SVENDITA, GIUSTA)]
    finto = client(ReteFinta(*[risposta_ok(testo=testo) for testo in testi]), raccolta)
    for messaggio in (in_monete(200, "Buongiorno!"), in_monete(300)):
        fai_turno(trattativa, messaggio, MONDO.catalogo, finto, registro=registro)
    il_cliente_accetta(trattativa, MONDO.catalogo, registro, "E va bene.")
    raccolta.chiudi()
    return registro.file


def test_di_base_solo_cio_che_ha_visto_il_cliente(salvata):
    testo = racconta(salvata, MONDO.catalogo)
    for letto in (
        "CLIENTE  Buongiorno!",
        "Offerta: 200 monete in cambio dello zafferano",
        "OTTONE   Lo zafferano a 900 monete.",
        "Offerta: lo zafferano per 900 monete",
        "CLIENTE  E va bene.",
        "accordo, dopo 2 turni",
    ):
        assert letto in testo
    # Niente valori veri, bisogni, budget, statistiche, scarti o guadagni.
    for segreto in ("budget", "pazienza", "strategia", "SCARTATA", "guadagnato", "valori veri", AVVISO):
        assert segreto not in testo
    assert not any(bisogno.pista in testo for bisogno in SCENARIO.bisogni)


def test_a_richiesta_anche_il_ragionamento(salvata):
    testo = racconta(salvata, MONDO.catalogo, con_ragionamento=True)
    assert testo.index(AVVISO) < testo.index("CLIENTE")
    assert f"budget {SCENARIO.cliente.budget}" in testo
    for voce in ("umore prima", "strategia", "azione         controfferta", "guadagnato"):
        assert voce in testo


def test_a_richiesta_le_schede_scartate(salvata):
    testo = racconta(salvata, MONDO.catalogo, con_scarti=True)
    assert "SCARTATA 1, soglia: l'offerta è troppo bassa" in testo
    # La battuta respinta arriva dall'archivio, con le graffe com'erano.
    assert "diceva: {oggetti_miei} a {prezzo}." in testo
    assert "strategia" not in testo


def test_una_trattativa_interrotta_si_riconosce(salvata):
    righe = salvata.read_text(encoding="utf-8").splitlines(keepends=True)
    salvata.write_text("".join(righe[:-1]), encoding="utf-8")
    assert "INTERROTTA" in racconta(salvata, MONDO.catalogo, con_ragionamento=True)
    assert "interrotta" in elenco([salvata])


def test_elenco(salvata):
    titolo, riga = elenco([salvata]).splitlines()
    vero = 900 - SCENARIO.valori[SCENARIO.cliente.obiettivo.id]
    for voce in ("rilettura", "copione", "accordo", f"{vero:+d}"):
        assert voce in riga
    assert "Guadagno" in titolo
