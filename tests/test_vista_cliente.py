# Prove su ciò che legge chi tratta: tutto quello che serve per giocare e nessun segreto.

from test_turno import MONDO, SCENARIO
from vista_cliente import che_cosa_sai, dove_sei, elenchi, oggetti
from viste import vista_cliente

VISTA = vista_cliente(SCENARIO)


def tutto():
    return "\n".join([dove_sei(VISTA, "Ottone"), che_cosa_sai(VISTA), elenchi(VISTA)])


def test_c_e_tutto_per_giocare():
    testo = tutto()
    # L'oggetto cercato è uno spunto, non un obbligo: si deve capire leggendo.
    assert "Sei venuto per lo zafferano, ma puoi trattare su qualsiasi cosa" in testo
    assert f"con {SCENARIO.cliente.budget} monete in tutto" in testo
    for esemplare in SCENARIO.banco + SCENARIO.cliente.inventario:
        assert esemplare.tipo.nome in testo


def test_ogni_oggetto_ha_la_categoria_e_lo_scarto():
    for visto in VISTA.banco:
        basso, alto = visto.manifattura
        riga = oggetti("BANCO", [visto]).splitlines()[1]
        assert visto.tipo.categoria in riga
        assert f"({alto - basso})" in riga
    # Una riga vuota tra un oggetto e l'altro.
    assert oggetti("BANCO", VISTA.banco).count("\n\n") == len(VISTA.banco) - 1


def test_nessun_segreto():
    testo = tutto()
    for bisogno in SCENARIO.bisogni:
        assert bisogno.pista not in testo
    for segreto in ("pazienza", "fiducia", "soglia", "ti serve"):
        assert segreto not in testo


def test_il_codice_solo_a_chi_scrive_comandi():
    riga = next(visto for visto in VISTA.banco if visto.tipo.id != visto.tipo.nome.lower())
    assert riga.tipo.id not in oggetti("BANCO", [riga])
    assert riga.tipo.id in oggetti("BANCO", [riga], con_codice=True)
    assert MONDO.trova_tipo(riga.tipo.id).nome in oggetti("BANCO", [riga])
