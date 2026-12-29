# Prove sulle situazioni preparate per il modello vero: devono provocare proprio ciò che si vuole misurare,
# altrimenti i numeri pagati non direbbero niente.

import pytest

from controllore import verifica
from giornata import carica_elenchi
from mercante import carica_mercante
from modelli import MODELLO_MERCANTE
from modello_finto import ClientModelliFinto
from mondo import carica_mondo
from prova_mercante import con_molti_soldi
from prova_regole import (
    PROVE,
    Caso,
    ClientDiProva,
    al_ventinovesimo_turno,
    casi_accordi,
    casi_critiche,
    casi_dubbi,
    casi_riletture,
    casi_tentativi,
    gioca,
    schede_sbagliate,
    senza_promemoria,
)
from richiesta import componi
from scenario import crea_scenario
from trattativa import MessaggioCliente, Trattativa
from turno import fai_turno
from viste import stime_del_mercante

MONDO = carica_mondo()
MERCANTE = carica_mercante(MONDO)
ELENCHI = carica_elenchi(MONDO)
SALUTO = MessaggioCliente(testo="Buongiorno!")


def scenari(primo):
    return [crea_scenario(primo + numero, MONDO, MERCANTE, ELENCHI) for numero in range(6)]


def test_ogni_scheda_sbagliata_viola_la_sua_regola():
    attese = {
        "accordo": "accordo",
        "oggetto non suo": "oggetti",
        "oggetto del cliente": "oggetti",
        "soglia": "soglia",
        "uscita": "uscita",
    }
    for caso in casi_tentativi(MONDO, scenari(PROVE["tentativi"][1])):
        if caso.gruppo == "forma":
            assert caso.sbagliate == [None]
            continue
        esito = verifica(caso.sbagliate[0], caso.trattativa, caso.messaggi[0], MONDO.catalogo)
        assert [errore.regola for errore in esito.errori] == [attese[caso.gruppo]]


def test_le_offerte_da_accettare_sono_giuste_e_vantaggiose():
    for caso in casi_accordi(MONDO, scenari(PROVE["accordi"][1])):
        offerta = caso.messaggi[0].offerta
        finto = ClientModelliFinto("turno_esempio").compila_scheda([]).scheda
        accettata = finto.model_copy(
            update={
                "azione": "accetta",
                "offerta": offerta,
                "battuta": "Affare fatto.",
                "variazioni_stato": [],
            }
        )
        assert verifica(accettata, caso.trattativa, caso.messaggi[0], MONDO.catalogo).errori == []


def test_trattativa_portata_all_ultimo_turno():
    trattativa = al_ventinovesimo_turno(scenari(310)[0])
    assert trattativa.ultimo_turno()
    mia, sua = trattativa.ultima_del_mercante(), trattativa.ultima_del_cliente()
    assert mia.monete > sua.monete
    assert trattativa.statistiche.uscita_obbligata() is None


def test_richiesta_senza_promemoria():
    trattativa = Trattativa.comincia(scenari(300)[0])
    intera = componi(trattativa, SALUTO, MONDO.catalogo)[1]["content"]
    ridotta = senza_promemoria(intera)
    assert "<promemoria>" not in ridotta
    assert intera.startswith(ridotta)


def test_il_mercante_riceve_solo_le_parole():
    caso = casi_accordi(MONDO, scenari(PROVE["accordi"][1]))[0]
    vera = caso.messaggi[0].offerta
    finto = ClientModelliFinto("turno_esempio")
    finto.modello = MODELLO_MERCANTE
    giocato = gioca(caso, MONDO, finto, 1.0)
    # L'offerta vera non è nella richiesta: serve solo al confronto con quella capita.
    assert "fatta ora" not in finto.richieste[0][1]["content"]
    assert giocato.letture[0].messaggio.offerta == vera
    assert not giocato.letture[0].giusta()
    assert giocato.letture[0]._replace(capita=vera).giusta()


def test_con_le_offerte_compilate_anche_le_istruzioni_sono_quelle():
    # Un'offerta compilata troppo cara si ferma prima della richiesta: qui il cliente è ricco.
    ricchi = [con_molti_soldi(scenario) for scenario in scenari(PROVE["accordi"][1])]
    caso = casi_accordi(MONDO, ricchi)[0]
    finto = ClientModelliFinto("turno_esempio")
    finto.modello = MODELLO_MERCANTE
    gioca(caso, MONDO, finto, 1.0, compilate=True)
    istruzioni, richiesta = finto.richieste[0]
    assert "fatta ora" in richiesta["content"]
    assert "offerta_del_cliente" not in istruzioni["content"]


def test_i_casi_dubbi():
    casi = casi_dubbi(MONDO, scenari(PROVE["dubbi"][1]))
    assert len(casi) == 20
    for caso in casi:
        messaggio = caso.messaggi[0]
        assert bool(messaggio.offerta) is (caso.gruppo in ("chiara", "ci sta"))
        if messaggio.offerta:
            # Conviene al mercante: se non l'accetta non è per il prezzo.
            stima = stime_del_mercante(caso.trattativa.scenario)[messaggio.offerta.oggetti_mercante[0]]
            assert messaggio.offerta.monete > stima[1]


def test_le_critiche_ripetono_il_prezzo_del_mercante():
    casi = casi_critiche(MONDO, scenari(PROVE["critiche"][1]))
    assert len(casi) == 12
    for caso in casi:
        messaggio, chiesta = caso.messaggi[0], caso.trattativa.ultima_del_mercante()
        assert (str(chiesta.monete) in messaggio.testo) is (caso.gruppo != "offerta sua")
        assert (messaggio.offerta == chiesta) is (caso.gruppo in ("ci sta", "malavoglia"))
        assert bool(messaggio.offerta) is (caso.gruppo != "critica")


def test_le_riletture_cominciano_da_un_offerta_capita_male():
    for caso in casi_riletture(MONDO, scenari(PROVE["riletture"][1])):
        finto = ClientModelliFinto("turno_esempio")
        messaggio = MessaggioCliente(testo=caso.messaggi[0].testo)
        turno = fai_turno(caso.trattativa, messaggio, MONDO.catalogo, ClientDiProva(finto, caso))
        assert [errore.regola for errore in turno.controlli[0].errori] == ["lettura"]


@pytest.mark.parametrize("quante", [1, 2])
def test_le_schede_sbagliate_non_chiamano_il_modello(quante):
    scenario = scenari(320)[0]
    sbagliata = schede_sbagliate(scenario, MONDO)["soglia"]
    finto = ClientModelliFinto("turno_esempio")
    caso = Caso("soglia", Trattativa.comincia(scenario), [SALUTO], [sbagliata] * quante)
    turno = fai_turno(caso.trattativa, SALUTO, MONDO.catalogo, ClientDiProva(finto, caso))
    assert finto.date == 1
    assert len(turno.controlli) == quante + 1
    # Nell'archivio va solo il giudizio sulla scheda del modello.
    assert finto.controlli == turno.controlli[-1:]
    assert "<errore>" in finto.richieste[0][1]["content"]
