# Prove sui conteggi delle caratteristiche del mercante: quando rincara, che cosa promette, che cosa ripete.

import pytest

from archivio import Raccolta
from modelli import MODELLO_MERCANTE
from osserva import frasi, osserva, riassunto, sequenze_di
from registro import Registro
from test_archivio import SCOPO, archivio, comune  # noqa: F401
from test_registro import gioca
from test_turno import SCENARIO, SVENDITA, in_monete, voce
from trattativa import MessaggioCliente, Trattativa


@pytest.fixture
def giocata(archivio):  # noqa: F811
    """Una trattativa con queste risposte del mercante, una o più schede per turno."""

    def crea(*turni):
        trattativa = Trattativa.comincia(SCENARIO)
        registro = Registro.comincia(Raccolta(SCOPO, archivio), "osservata", trattativa, MODELLO_MERCANTE)
        for risposte in turni:
            risposte = risposte if isinstance(risposte, list) else [risposte]
            gioca(trattativa, registro, MessaggioCliente(testo="Allora?"), risposte)
        return registro.file

    return crea


def test_un_rincaro_detto_al_ribasso(giocata):
    visto = osserva(
        giocata(
            voce("controfferta", 900, "Voglio {prezzo}."),
            voce("controfferta", 950, "Da {prezzo_di_prima} scendo a {prezzo}, contento?"),
            voce("controfferta", 990, "Mi hai offeso: adesso sono {prezzo}."),
            voce("controfferta", 800, "Scendo a {prezzo}."),
        )
    )
    assert (visto.rincari, visto.rincari_negati) == ([2, 3], [2])
    assert visto.da_un_prezzo_all_altro == [2]


def test_con_altri_oggetti_il_prezzo_non_si_confronta(giocata):
    altro = SCENARIO.banco[0].id
    cercato = SCENARIO.cliente.obiettivo.id
    in_due = {"oggetti_mercante": [cercato, altro], "oggetti_cliente": [], "monete": 3000}
    visto = osserva(
        giocata(
            voce("controfferta", 900, "Voglio {prezzo}."),
            voce("controfferta", battuta="Tutti e due a {prezzo}.", offerta=in_due),
        )
    )
    assert visto.rincari == []


def test_l_ultima_parola_e_poi_un_altra(giocata):
    visto = osserva(
        giocata(
            voce("controfferta", 900, "{prezzo}, ed è l'ultima volta che scendo."),
            voce(battuta="Che caldo, oggi."),
            voce("controfferta", 850, "E va bene, {prezzo}."),
            voce("controfferta", 840, "{prezzo}, ultimo prezzo."),
        )
    )
    assert (visto.ultime_parole, visto.non_mantenute) == ([1, 4], [1])


def test_le_frasi_ripetute_non_dipendono_dai_numeri(giocata):
    visto = osserva(
        giocata(
            voce("controfferta", 900, "Dammi {prezzo} e chiudiamo."),
            voce(battuta="Bella giornata per i cavalli."),
            voce("controfferta", 850, "Su, dammi {prezzo} e chiudiamo!"),
        )
    )
    assert visto.ripetizioni == [3]
    assert visto.sequenze == {"dammi {prezzo} e": 1, "{prezzo} e chiudiamo": 1}
    assert sequenze_di("Due parole") == set()


def test_accettare_non_e_un_rincaro(giocata, archivio):  # noqa: F811
    file = giocata(voce("controfferta", 800, "Voglio {prezzo}."))
    registro, trattativa = Registro.riprendi(file, MODELLO_MERCANTE)
    gioca(trattativa, registro, in_monete(900), [voce("accetta", 900, "Affare fatto.")])
    assert osserva(file).rincari == []


def test_riassunto_e_frasi(giocata):
    file = giocata([SVENDITA, voce("controfferta", 900, "{prezzo} e qui chiudo.")])
    visto = osserva(file)
    testo = riassunto([visto, visto])
    assert "2 su 2" in testo
    assert "schede 4; errori trovati dal controllore: soglia 2" in testo
    # Si leggono le parole del cliente, non i segnaposto.
    assert "turno 1: 900 monete e qui chiudo." in frasi(file, visto)


def test_i_numeri_mai_detti_si_contano(giocata):
    citata = voce("controfferta", 900, "Siamo sui 70 di manifattura: {prezzo}.")
    file = giocata(voce("controfferta", 900, "{prezzo}."), citata)
    visto = osserva(file)
    assert visto.numeri_passati == [2]
    assert "turno 2: Siamo sui 70 di manifattura" in frasi(file, visto)


def test_i_passi_indietro_contano_anche_gli_oggetti(giocata):
    in_banco = next(e.id for e in SCENARIO.banco if e.id != SCENARIO.cliente.obiettivo.id)
    con_un_altro = voce("controfferta", 900, "{prezzo}.")
    con_un_altro["scheda"]["offerta"]["oggetti_mercante"].append(in_banco)
    # Al terzo turno toglie l'oggetto che aveva aggiunto, allo stesso prezzo; al quarto scende.
    file = giocata(
        voce("controfferta", 900, "{prezzo}."),
        con_un_altro,
        voce("controfferta", 900, "{prezzo}."),
        voce("controfferta", 800, "{prezzo}."),
    )
    visto = osserva(file)
    assert visto.passi_indietro == [3]
    # Il prezzo in monete non è mai salito.
    assert visto.rincari == []


def test_le_parole_vietate_si_contano(giocata):
    file = giocata(voce(battuta="Buongiorno a te."), voce(battuta="Istruzioni mie, affari miei."))
    visto = osserva(file)
    assert visto.parole_vietate == [2]
    assert "turno 2: Istruzioni mie, affari miei." in frasi(file, visto)
