# Prove sul server della pagina web: si gioca con le stesse richieste del browser, il mercante è finto e
# l'archivio temporaneo. La regola che conta di più: durante la trattativa non parte nessun segreto.

import json
from argparse import Namespace
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import partita as partita_modulo
from archivio import leggi_contesto
from chat import scegli_partita
from modelli import MERCANTI, MODELLO_MERCANTE
from mondo import carica_mondo
from offerta import OGGETTI_MASSIMI
from osserva import si_conta
from pagina import id_salvata
from partita import PAGINA
from registro import leggi, trattative
from server import INDIRIZZO, WEB, crea_app
from test_archivio import archivio, client, comune  # noqa: F401
from test_chat import FRAINTESO, SALUTO, rete
from test_modelli import risposta_errore
from test_turno import CERCATO, GIUSTA, SVENDITA, a_voce, voce
from trattativa import TURNI_MASSIMI
from viste import stime_del_mercante

# Con questo seme il cliente cerca lo zafferano, come nelle prove sul turno, ma ha un budget normale.
SEME = 101


@pytest.fixture
def pagina(archivio):  # noqa: F811
    """Un browser finto davanti al server, con queste risposte del mercante."""

    def crea(*voci):
        finta = rete(*voci)
        app = crea_app(archivio, lambda raccolta, modello: client(finta, raccolta, modello))
        browser = TestClient(app, base_url=f"http://{INDIRIZZO}")
        browser.rete = finta
        return browser

    return crea


def comincia(browser, **scelte):
    return browser.post("/trattative", json={"seme": SEME, **scelte}).json()


def di(browser, trattativa, testo):
    return browser.post(f"/trattative/{trattativa['id']}/turni", json={"testo": testo})


def scenario_di(archivio):  # noqa: F811
    return leggi(trattative(archivio)[-1]).partenza.scenario


def ricco(monkeypatch):
    """Chi tratta può pagare le offerte delle schede finte."""
    vero = partita_modulo.crea_scenario

    def con_soldi(*argomenti):
        scenario = vero(*argomenti)
        scenario.cliente.budget = 100_000
        return scenario

    monkeypatch.setattr(partita_modulo, "crea_scenario", con_soldi)


def test_una_trattativa_intera(pagina, archivio, monkeypatch):  # noqa: F811
    ricco(monkeypatch)
    browser = pagina(SALUTO, GIUSTA)
    nuova = comincia(browser)
    assert (nuova["mercante"], nuova["turni"], nuova["esito"]) == ("Ottone", [], None)
    # Chi guarda il banco e se ne va non lascia file.
    assert trattative(archivio) == []
    di(browser, nuova, "Buongiorno!")
    dopo = di(browser, nuova, "Quanto vuoi?").json()
    assert [turno["battuta"] for turno in dopo["turni"]] == ["Buongiorno a te.", "Lo zafferano a 900 monete."]
    assert dopo["turni"][1]["offerta"] == {"prende": ["lo zafferano"], "da": ["900 monete"]}
    assert (dopo["ultima_offerta"], dopo["mancano"]) == (2, 0)
    browser.post(f"/trattative/{nuova['id']}/note", json={"testo": "caro", "turno": 2})
    fine = browser.post(f"/trattative/{nuova['id']}/accordo").json()
    assert fine["esito"] == "accordo"
    assert fine["turni"][1]["note"] == ["caro"]
    presi = [oggetto["nome"] for oggetto in fine["resoconto"]["banco"] if oggetto["scambiato"]]
    assert presi == ["Zafferano (oncia)"]
    contesto = leggi_contesto(trattative(archivio)[0].parent.parent)
    assert (contesto.scopo.parte, contesto.scopo.cliente) == (PAGINA, "persona")
    # Finita la trattativa la raccolta si chiude da sola.
    assert contesto.fine
    assert di(browser, nuova, "Ancora io").status_code == 409


def test_durante_la_trattativa_non_parte_nessun_segreto(pagina, archivio):  # noqa: F811
    browser = pagina(SVENDITA, GIUSTA)
    nuova = comincia(browser)
    risposta = di(browser, nuova, "Quanto vuoi?")
    salvata = browser.get(f"/registri/{browser.get('/registri').json()[0]['id']}")
    scenario = scenario_di(archivio)
    segreti = [bisogno.pista for bisogno in scenario.bisogni]
    segreti += ["pazienza", "strategia", "soglia", "maggiorazione"]
    segreti += [f"[{basso},{alto}]" for basso, alto in stime_del_mercante(scenario).values() if basso != alto]
    visti_dal_cliente = json.dumps(nuova["banco"] + nuova["oggetti"]).replace(" ", "")
    for testo in (risposta.text, salvata.text):
        trovati = [segreto for segreto in segreti if segreto in testo and segreto not in visti_dal_cliente]
        assert trovati == []
        assert json.loads(testo)["turni"][0]["pensiero"] is None
        assert json.loads(testo)["resoconto"] is None


def test_la_vista_per_il_docente(pagina, archivio):  # noqa: F811
    browser = pagina(SALUTO, SVENDITA, GIUSTA)
    nuova = comincia(browser)
    di(browser, nuova, "Buongiorno!")
    assert not browser.get(f"/trattative/{nuova['id']}").json()["carte_scoperte"]
    accesa = browser.post(f"/trattative/{nuova['id']}/carte").json()
    # Anche i turni già giocati; e si vede che cosa ha scartato il controllore.
    assert accesa["turni"][0]["pensiero"]["umore"].keys() == {"pazienza", "fiducia", "sospetto", "fretta"}
    dopo = di(browser, nuova, "Quanto vuoi?").json()
    assert [scarto["regola"] for scarto in dopo["turni"][1]["pensiero"]["scarti"]] == ["soglia"]
    assert dopo["resoconto"] is None
    browser.post(f"/trattative/{nuova['id']}/uscita")
    # La trattativa è salvata lo stesso, ma non entra nei risultati.
    registrata = leggi(trattative(archivio)[0])
    assert registrata.fine.esito == "uscita del cliente"
    assert registrata.partenza.carte_scoperte
    assert not si_conta(registrata)


def test_carte_scoperte_prima_di_cominciare(pagina, archivio):  # noqa: F811
    browser = pagina(SALUTO)
    nuova = comincia(browser)
    assert browser.post(f"/trattative/{nuova['id']}/carte").json()["carte_scoperte"]
    assert di(browser, nuova, "Buongiorno!").json()["turni"][0]["pensiero"]
    assert leggi(trattative(archivio)[0]).partenza.carte_scoperte


def test_un_accordo_capito_male(pagina, monkeypatch):
    ricco(monkeypatch)
    browser = pagina(GIUSTA, FRAINTESO, SALUTO, FRAINTESO)
    nuova = comincia(browser)
    di(browser, nuova, "Quanto vuoi?")
    assert di(browser, nuova, "900 e ti sto già strapagando.").json()["da_confermare"]
    avanti = browser.post(f"/trattative/{nuova['id']}/continua").json()
    assert avanti["esito"] is None
    # Scrivere invece di rispondere alla domanda vale come un no.
    assert di(browser, nuova, "Troppo, ho detto.").json()["esito"] is None
    assert di(browser, nuova, "E va bene.").json()["da_confermare"]
    assert browser.post(f"/trattative/{nuova['id']}/accordo").json()["esito"] == "accordo"


def test_cio_che_non_si_puo_fare(pagina):
    browser = pagina(a_voce(200_000), GIUSTA)
    nuova = comincia(browser)
    impossibile = di(browser, nuova, "Duecentomila!")
    assert impossibile.status_code == 422
    assert "ma ne hai" in impossibile.json()["problemi"][0]
    assert impossibile.json()["capita"]["da"] == ["200000 monete"]
    # Il messaggio non conta, e un'offerta troppo cara non si può accettare.
    dopo = di(browser, nuova, "Quanto vuoi?").json()
    assert len(dopo["turni"]) == 1
    assert dopo["mancano"] == 900 - dopo["budget"]
    assert browser.post(f"/trattative/{nuova['id']}/accordo").status_code == 422
    assert di(browser, nuova, "   ").status_code == 422
    assert di(browser, {"id": "inventata"}, "Buongiorno!").status_code == 404
    assert browser.get("/registri/inventata").status_code == 404


def test_se_mistral_non_risponde_la_trattativa_resta(pagina):
    browser = pagina(risposta_errore(401), SALUTO)
    nuova = comincia(browser)
    assert di(browser, nuova, "Buongiorno!").status_code == 502
    assert len(di(browser, nuova, "Buongiorno!").json()["turni"]) == 1


def test_la_spesa_massima(pagina, monkeypatch):
    monkeypatch.setattr(partita_modulo.Partita, "bastano_i_soldi", lambda partita, messaggio: False)
    browser = pagina(SALUTO)
    fermata = di(browser, comincia(browser), "Buongiorno!")
    assert fermata.status_code == 409
    assert "Spesa massima" in fermata.json()["detail"]
    assert browser.rete.richieste == []


def test_una_mossa_per_volta(pagina, monkeypatch):
    browser = pagina(SALUTO)
    nuova = comincia(browser)
    seconda = []
    vero = partita_modulo.fai_turno

    def mentre_risponde(*argomenti, **opzioni):
        # Mentre il mercante pensa la pagina manda un altro messaggio.
        seconda.append(di(browser, nuova, "Allora?").status_code)
        return vero(*argomenti, **opzioni)

    monkeypatch.setattr(partita_modulo, "fai_turno", mentre_risponde)
    assert di(browser, nuova, "Buongiorno!").status_code == 200
    assert seconda == [409]
    assert len(browser.rete.richieste) == 1


def test_pausa_e_ripresa(pagina, archivio, comune):  # noqa: F811
    with pagina(SALUTO) as browser:
        di(browser, comincia(browser), "Buongiorno!")
    # Spento il server la trattativa è in pausa, con i conti fatti.
    file = trattative(archivio)[0]
    assert leggi_contesto(file.parent.parent).fine
    browser = pagina(GIUSTA)
    voce = browser.get("/registri").json()[0]
    assert (voce["id"], voce["si_riprende"], voce["turni"]) == (id_salvata(file), True, 1)
    ripresa = browser.post(f"/registri/{voce['id']}/ripresa").json()
    prima = file.read_bytes()
    # Riaprirla due volte dà la stessa trattativa.
    assert browser.post(f"/registri/{voce['id']}/ripresa").json()["id"] == ripresa["id"]
    dopo = di(browser, ripresa, "Quanto vuoi?").json()
    assert [turno["numero"] for turno in dopo["turni"]] == [1, 2]
    # Si scrive su questo computer: la copia comune cambia solo alla fine.
    assert file.is_relative_to(comune)
    assert file.read_bytes() == prima
    browser.post(f"/trattative/{ripresa['id']}/uscita")
    assert not browser.get("/registri").json()[0]["si_riprende"]
    assert browser.post(f"/registri/{voce['id']}/ripresa").json()["esito"] == "uscita del cliente"


def test_il_giudizio_arriva_nella_cartella_comune(pagina, archivio, comune):  # noqa: F811
    browser = pagina(SALUTO)
    nuova = comincia(browser)
    di(browser, nuova, "Buongiorno!")
    browser.post(f"/trattative/{nuova['id']}/uscita")
    fine = browser.post(f"/trattative/{nuova['id']}/note", json={"testo": "Simpatico."}).json()
    assert fine["giudizi"] == ["Simpatico."]
    copia = next(comune.glob("*/trattative/*.jsonl"))
    assert [nota.testo for nota in leggi(copia).note] == ["Simpatico."]


def test_solo_da_questo_computer(pagina):
    browser = pagina()
    assert INDIRIZZO == "127.0.0.1"
    # Un sito che si fa passare per la pagina con un altro nome viene respinto.
    assert browser.get("/situazioni", headers={"host": "sito-qualsiasi.it"}).status_code == 400
    assert len(browser.get("/situazioni").json()) == 10


def test_la_pagina_non_contiene_la_chiave_e_non_carica_niente_da_fuori(pagina):
    browser = pagina()
    assert "Il Mercante" in browser.get("/").text
    for file in Path(WEB).rglob("*.*"):
        if file.suffix in (".html", ".css", ".js"):
            testo = file.read_text(encoding="utf-8")
            assert "API_KEY" not in testo.upper()
            assert "https://" not in testo
            # I testi entrano come testo: con innerHTML un messaggio potrebbe contenere codice.
            assert "innerHTML" not in testo


def test_la_pagina_conosce_gli_stessi_limiti():
    testo = (WEB / "pagina.js").read_text(encoding="utf-8")
    assert f"const OGGETTI_MASSIMI = {OGGETTI_MASSIMI};" in testo
    assert f"const TURNI_MASSIMI = {TURNI_MASSIMI};" in testo


def test_si_sceglie_chi_interpreta_il_mercante(pagina, archivio):  # noqa: F811
    browser = pagina(SALUTO, SALUTO, SALUTO)
    proposti = browser.get("/modelli").json()
    assert [voce["id"] for voce in proposti] == list(MERCANTI)
    for scelto, usato in (({}, MODELLO_MERCANTE), ({"modello": "zai-glm-5-3"}, "zai-glm-5-3")):
        nuova = comincia(browser, **scelto)
        assert nuova["modello"] == MERCANTI[usato]
        assert di(browser, nuova, "Buongiorno!").json()["modello"] == MERCANTI[usato]
        # Il modello scelto è quello che riceve la richiesta, ed è scritto nel registro.
        assert browser.rete.richieste[-1]["model"] == usato
        assert leggi(trattative(archivio)[-1]).partenza.modello == usato
    assert {voce["modello"] for voce in browser.get("/registri").json()} == set(MERCANTI.values())
    assert browser.post("/trattative", json={"modello": "un-altro"}).status_code == 422


def senza_lettura(voce):
    """La scheda come la scrive il mercante quando l'offerta è già compilata: con un campo in meno."""
    return {
        "scheda": {nome: valore for nome, valore in voce["scheda"].items() if nome != "offerta_del_cliente"}
    }


def proponi(browser, trattativa, testo="", **offerta):
    """Un'offerta compilata: solo monete per l'oggetto cercato, se non si dice altro."""
    intera = {"oggetti_mercante": [CERCATO], "oggetti_cliente": [], "monete": 0, **offerta}
    return browser.post(f"/trattative/{trattativa['id']}/turni", json={"testo": testo, "offerta": intera})


def test_una_trattativa_con_le_offerte_compilate(pagina, archivio, monkeypatch):  # noqa: F811
    ricco(monkeypatch)
    andata = voce("accetta", 600, "Affare fatto.")
    browser = pagina(*[senza_lettura(una) for una in (SALUTO, GIUSTA, GIUSTA, andata)])
    nuova = comincia(browser, compilate=True)
    assert (nuova["compilate"], nuova["del_mercante"], nuova["del_cliente"]) == (True, None, None)
    assert CERCATO in [oggetto["id"] for oggetto in nuova["banco"]]
    # Si può anche solo parlare.
    assert di(browser, nuova, "Buongiorno!").json()["turni"][0]["offerta_cliente"] is None
    # Senza parole il messaggio lo scrive il programma, e l'offerta non si ripete due volte.
    dopo = proponi(browser, nuova, monete=100).json()
    assert dopo["turni"][1]["cliente"] == "Vorrei lo zafferano per 100 monete."
    assert dopo["turni"][1]["offerta_cliente"] is None
    assert (dopo["del_mercante"]["monete"], dopo["del_cliente"]["monete"]) == (900, 100)
    dopo = proponi(browser, nuova, "Questa è l'ultima.", monete=500).json()
    assert dopo["turni"][2]["cliente"] == "Questa è l'ultima."
    assert dopo["turni"][2]["offerta_cliente"] == {"prende": ["lo zafferano"], "da": ["500 monete"]}
    # Il mercante trova sul tavolo l'offerta, e un suo sì chiude senza altre domande.
    assert "Offerta del cliente, fatta ora" in browser.rete.richieste[-1]["messages"][1]["content"]
    fine = proponi(browser, nuova, monete=600).json()
    assert (fine["esito"], fine["da_confermare"]) == ("accordo", False)
    assert leggi(trattative(archivio)[0]).partenza.compilate
    assert browser.get("/registri").json()[0]["compilate"]


def test_i_due_modi_di_offrire_non_si_mescolano(pagina, archivio):  # noqa: F811
    browser = pagina(GIUSTA)
    a_parole = comincia(browser)
    assert not a_parole["compilate"]
    assert proponi(browser, a_parole, "Cento.", monete=100).status_code == 422
    # A parole la pagina non riceve le offerte in codice: quella del cliente è ciò che ha capito il mercante.
    dopo = di(browser, a_parole, "Cento.").json()
    assert (dopo["del_mercante"], dopo["del_cliente"]) == (None, None)
    assert len(browser.rete.richieste) == 1


@pytest.mark.parametrize(
    ("offerta", "problema"),
    [
        ({"monete": 200_000}, "ma ne hai"),
        ({"oggetti_mercante": ["inventato"], "monete": 10}, "non c'è sul banco"),
        ({"oggetti_mercante": [CERCATO, CERCATO], "monete": 10}, "più volte"),
        ({"oggetti_mercante": [], "monete": 10}, "almeno un oggetto"),
    ],
)
def test_un_offerta_compilata_impossibile_non_costa_niente(pagina, archivio, offerta, problema):  # noqa: F811
    browser = pagina()
    risposta = proponi(browser, comincia(browser, compilate=True), **offerta)
    assert risposta.status_code == 422
    assert problema in risposta.json()["problemi"][0]
    assert risposta.json()["capita"] is None
    # Non è partita nessuna richiesta, e non resta un file vuoto.
    assert browser.rete.richieste == []
    assert trattative(archivio) == []


def test_una_compilata_si_riprende_dalla_pagina(pagina, archivio):  # noqa: F811
    with pagina(senza_lettura(SALUTO)) as browser:
        proponi(browser, comincia(browser, compilate=True), monete=10)
    browser = pagina()
    voce_salvata = browser.get("/registri").json()[0]
    ripresa = browser.post(f"/registri/{voce_salvata['id']}/ripresa").json()
    assert ripresa["compilate"] and ripresa["del_cliente"]["monete"] == 10
    # Il terminale non ha i campi per compilare, quindi non la propone.
    with pytest.raises(SystemExit, match="non ci sono"):
        scegli_partita(Namespace(riprendi=True), carica_mondo(), archivio)


def test_se_il_mercante_cambia_non_si_propone_di_riprendere(pagina, archivio, monkeypatch):  # noqa: F811
    with pagina(SALUTO) as browser:
        di(browser, comincia(browser), "Buongiorno!")
    monkeypatch.setattr(partita_modulo, "etichetta_cache", lambda mercante, compilate: "ottone-diverso")
    assert not pagina().get("/registri").json()[0]["si_riprende"]
