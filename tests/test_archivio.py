# Prove sull'archivio: ogni chiamata a un modello si salva, anche quando fallisce, e il perché di una
# prova si legge senza aprire le risposte. Si scrive in cartelle temporanee e la rete è finta.

import json

import httpx2
import pytest
from mistralai.client import Mistral
from pydantic import ValidationError

import archivio as archivio_modulo
import modelli
from archivio import (
    PARZIALE,
    Archivio,
    Raccolta,
    Scopo,
    aggiorna_tabella,
    cerca,
    comando_git,
    concludi,
    leggi_chiamate,
    leggi_contesti,
    leggi_contesto,
    leggi_controlli,
    richiesta_intera,
    sincronizza,
)
from battuta import Correzione
from controllore import Errore
from modelli import ClientModelli, ModelloNonDisponibile
from test_modelli import CHIAVE_FINTA, TESTO_ESEMPIO, ReteFinta, risposta_errore, risposta_ok
from turno import Controllo

MESSAGGI = [
    {"role": "system", "content": "Sei un mercante.\nParli poco."},
    {"role": "user", "content": "Quanto costa la tenda?"},
]
SCOPO = Scopo(
    titolo="Memoria degli appunti",
    parte="istruzioni",
    temi=["memoria"],
    cliente="copione",
    perche="Gli appunti sono diventati facoltativi e non sono mai stati provati.",
    domanda="Il mercante annota ancora le bugie?",
)


def archivio_di(computer, comune):
    """L'archivio di un computer, con la sua cartella e quella comune."""
    computer.mkdir(exist_ok=True)
    file = computer / "cartella_comune.txt"
    file.write_text(f"{comune}\n", encoding="utf-8")
    return Archivio(cartella=computer / "archivio", tabella=computer / "prove.md", file_comune=file)


@pytest.fixture
def comune(tmp_path):
    cartella = tmp_path / "comune"
    cartella.mkdir()
    return cartella


@pytest.fixture
def archivio(tmp_path, comune):
    return archivio_di(tmp_path / "primo", comune)


@pytest.fixture(autouse=True)
def niente_attese(monkeypatch):
    monkeypatch.setattr(modelli.time, "sleep", lambda secondi: None)


def client(rete, raccolta, modello="zai-glm-5-3"):
    trasporto = httpx2.Client(transport=httpx2.MockTransport(rete))
    return ClientModelli(modello, raccolta, Mistral(api_key=CHIAVE_FINTA, client=trasporto))


def test_ogni_risposta_si_salva_intera(archivio):
    with Raccolta(SCOPO, archivio) as raccolta:
        risposta = client(ReteFinta(risposta_ok(cache=4992)), raccolta).compila_scheda(
            MESSAGGI, "ottone-prova", {"prova": "gentile", "turno": 3}
        )
    [chiamata] = leggi_chiamate(raccolta.cartella)
    assert chiamata["risposta"] == risposta.model_dump(mode="json")
    assert chiamata["etichette"] == {"prova": "gentile", "turno": 3}
    assert chiamata["parametri"]["prompt_cache_key"] == "ottone-prova"
    assert chiamata["quando"]
    assert richiesta_intera(raccolta.cartella, chiamata) == MESSAGGI


def test_si_salvano_anche_le_risposte_sbagliate(archivio):
    rete = ReteFinta(risposta_ok(testo="Non saprei."), risposta_ok(testo='{"detto', fine="length"))
    with Raccolta(SCOPO, archivio) as raccolta:
        finto = client(rete, raccolta)
        finto.compila_scheda(MESSAGGI)
        finto.compila_scheda(MESSAGGI)
    prima, seconda = leggi_chiamate(raccolta.cartella)
    assert prima["risposta"]["testo"] == "Non saprei."
    assert "JSON" in prima["risposta"]["errore_di_forma"]
    assert "tagliata" in seconda["risposta"]["errore_di_forma"]


def test_si_salvano_anche_le_chiamate_senza_risposta(archivio):
    rete = ReteFinta(risposta_errore(402), *[risposta_errore(503)] * 5)
    with Raccolta(SCOPO, archivio) as raccolta:
        finto = client(rete, raccolta)
        for _ in range(2):
            with pytest.raises(ModelloNonDisponibile):
                finto.compila_scheda(MESSAGGI)
    crediti, servizio = leggi_chiamate(raccolta.cartella)
    assert crediti["risposta"] is None
    assert "crediti" in crediti["errore"]
    assert len(crediti["invii_falliti"]) == 1
    assert [invio["problema"] for invio in servizio["invii_falliti"]] == ["codice 503"] * 5
    numeri = raccolta.contesto.riepilogo["zai-glm-5-3"]
    assert (numeri.chiamate, numeri.valide, numeri.senza_risposta, numeri.invii_falliti) == (2, 0, 2, 6)


def test_gli_invii_falliti_restano_anche_se_poi_riesce(archivio):
    rete = ReteFinta(risposta_errore(429), httpx2.ConnectError("rete"), risposta_ok())
    with Raccolta(SCOPO, archivio) as raccolta:
        client(rete, raccolta).compila_scheda(MESSAGGI)
    [chiamata] = leggi_chiamate(raccolta.cartella)
    assert [invio["problema"] for invio in chiamata["invii_falliti"]] == ["codice 429", "errore di rete"]
    assert chiamata["risposta"]["scheda"]


def test_il_congedo_si_salva(archivio):
    with Raccolta(SCOPO, archivio) as raccolta:
        client(ReteFinta(risposta_ok(testo="Buona strada.")), raccolta).scrivi_congedo(MESSAGGI)
    assert leggi_chiamate(raccolta.cartella)[0]["risposta"]["testo"] == "Buona strada."
    assert raccolta.contesto.riepilogo["zai-glm-5-3"].valide == 1


def test_senza_raccolta_il_client_vero_non_parte(monkeypatch):
    # Le risposte si pagano: nessuna chiamata deve andare persa.
    monkeypatch.setenv("MISTRAL_API_KEY", CHIAVE_FINTA)
    with pytest.raises(ValueError, match="va salvata"):
        ClientModelli()


@pytest.mark.parametrize("campo", ["perche", "domanda", "temi", "cliente"])
def test_senza_motivo_la_raccolta_non_comincia(campo):
    vuoto = [] if campo == "temi" else ""
    with pytest.raises(ValidationError, match=campo):
        Scopo(**{**SCOPO.model_dump(), campo: vuoto})


def test_una_prova_interrotta_resta_contata(archivio):
    with pytest.raises(KeyboardInterrupt), Raccolta(SCOPO, archivio) as raccolta:
        client(ReteFinta(risposta_ok()), raccolta).compila_scheda(MESSAGGI)
        raise KeyboardInterrupt
    [contesto] = leggi_contesti(archivio)
    assert contesto.fine is not None
    assert contesto.riepilogo["zai-glm-5-3"].chiamate == 1


def test_il_contesto_si_legge_senza_le_risposte(archivio):
    with Raccolta(SCOPO, archivio) as raccolta:
        client(ReteFinta(risposta_ok()), raccolta).compila_scheda(MESSAGGI)
    (raccolta.cartella / "risposte.jsonl").unlink()
    [contesto] = leggi_contesti(archivio)
    assert contesto.scopo == SCOPO
    assert contesto.prezzi["zai-glm-5-3"] == {"entrata": 1.4, "cache": 0.14, "uscita": 4.4}
    indice = (archivio.cartella / "INDICE.md").read_text(encoding="utf-8")
    assert SCOPO.perche in indice
    assert "DA SCRIVERE" in indice
    assert json.loads(TESTO_ESEMPIO)["battuta"] not in indice


def test_conclusioni_e_ricerca(archivio):
    with Raccolta(SCOPO, archivio) as raccolta:
        client(ReteFinta(risposta_ok()), raccolta).compila_scheda(MESSAGGI)
    concludi(raccolta.contesto.id, "Le bugie si annotano sempre.", archivio)
    contesti = leggi_contesti(archivio)
    assert contesti[0].trovato == "Le bugie si annotano sempre."
    assert cerca(contesti, "BUGIE") == contesti
    assert cerca(contesti, tema="memoria") == contesti
    assert cerca(contesti, tema="attacchi") == []
    aggiorna_tabella(archivio)
    assert "Le bugie si annotano sempre." in archivio.tabella.read_text(encoding="utf-8")


def test_numeri_del_riepilogo(archivio):
    with Raccolta(SCOPO, archivio) as raccolta:
        finto = client(ReteFinta(risposta_ok(cache=4992), risposta_ok(cache=0)), raccolta)
        for giro in (1, 2):
            finto.compila_scheda(MESSAGGI, etichette={"turno": 1, "giro": giro})
    numeri = raccolta.contesto.riepilogo["zai-glm-5-3"]
    assert (numeri.token_entrata, numeri.token_cache, numeri.token_uscita) == (6400, 2496, 750)
    assert numeri.costo_totale == pytest.approx(0.01226 + 0.00597, abs=0.00002)
    assert sum(numeri.quote_uscita.values()) == pytest.approx(1, abs=0.01)
    # Due risposte uguali allo stesso messaggio, in due giri diversi.
    assert numeri.somiglianza == 1


def test_le_istruzioni_si_salvano_una_volta(archivio):
    with Raccolta(SCOPO, archivio) as raccolta:
        finto = client(ReteFinta(risposta_ok(), risposta_ok()), raccolta)
        finto.compila_scheda(MESSAGGI)
        finto.compila_scheda(MESSAGGI)
    assert len(list((raccolta.cartella / "istruzioni").iterdir())) == 1
    assert "Parli poco" not in (raccolta.cartella / "risposte.jsonl").read_text(encoding="utf-8")


def test_la_chiave_non_finisce_nell_archivio(archivio):
    rete = ReteFinta(risposta_ok(), risposta_errore(401))
    with Raccolta(SCOPO, archivio) as raccolta:
        finto = client(rete, raccolta)
        finto.compila_scheda(MESSAGGI)
        with pytest.raises(ModelloNonDisponibile):
            finto.compila_scheda(MESSAGGI)
    for file in archivio.cartella.rglob("*.*"):
        assert CHIAVE_FINTA not in file.read_text(encoding="utf-8")


def prova_breve(archivio):
    """Una raccolta con una sola risposta; restituisce il suo id."""
    with Raccolta(SCOPO, archivio) as raccolta:
        client(ReteFinta(risposta_ok()), raccolta).compila_scheda(MESSAGGI)
    return raccolta.contesto.id


def test_ogni_raccolta_arriva_nella_cartella_comune(archivio, comune):
    id_raccolta = prova_breve(archivio)
    assert leggi_chiamate(comune / id_raccolta) == leggi_chiamate(archivio.cartella / id_raccolta)
    assert (comune / "INDICE.md").exists()


def test_percorso_scritto_da_powershell(archivio, comune):
    archivio.file_comune.write_text(f"{comune}\r\n", encoding="utf-8-sig")
    assert (comune / prova_breve(archivio)).exists()


def test_due_computer_vedono_le_stesse_prove(archivio, comune, tmp_path):
    altro = archivio_di(tmp_path / "secondo", comune)
    mia, sua = prova_breve(archivio), prova_breve(altro)
    aggiorna_tabella(altro)
    # Chi scrive per ultimo non deve cancellare dall'indice e dalla tabella le prove dell'altro.
    for file in (comune / "INDICE.md", altro.tabella):
        testo = file.read_text(encoding="utf-8")
        assert mia in testo
        assert sua in testo
    # La conclusione la può scrivere anche chi non ha lanciato la prova, e resta.
    concludi(mia, "Le bugie si annotano sempre.", altro)
    prova_breve(archivio)
    assert next(c for c in leggi_contesti(archivio) if c.id == mia).trovato == "Le bugie si annotano sempre."


def test_la_tabella_si_riscrive_solo_a_comando(archivio):
    concludi(prova_breve(archivio), "Le bugie si annotano sempre.", archivio)
    assert not archivio.tabella.exists()
    assert aggiorna_tabella(archivio)
    assert archivio.tabella.exists()


def test_la_tabella_esce_uguale_su_ogni_computer(archivio, comune, tmp_path):
    altro = archivio_di(tmp_path / "secondo", comune)
    prova_breve(archivio)
    prova_breve(altro)
    # Quella in corso la vede solo il computer che la sta facendo: non deve cambiare la sua tabella.
    with Raccolta(SCOPO.model_copy(update={"titolo": "Trattativa in pausa"}), archivio):
        aggiorna_tabella(archivio)
        aggiorna_tabella(altro)
        assert "Trattativa in pausa" not in archivio.tabella.read_text(encoding="utf-8")
        assert archivio.tabella.read_bytes() == altro.tabella.read_bytes()


def test_senza_cartella_comune_la_prova_resta_salva(archivio, comune, capsys):
    comune.rmdir()
    id_raccolta = prova_breve(archivio)
    assert "cartella comune non raggiunta" in capsys.readouterr().out
    # La tabella non si riscrive nemmeno a comando: mancherebbero le prove dell'altro computer.
    assert not aggiorna_tabella(archivio)
    assert not archivio.tabella.exists()
    concludi(id_raccolta, "Le bugie si annotano sempre.", archivio)
    # Appena la cartella torna, arriva anche ciò che era rimasto indietro.
    comune.mkdir()
    prova_breve(archivio)
    assert leggi_chiamate(comune / id_raccolta)
    assert leggi_contesti(archivio)[0].trovato == "Le bugie si annotano sempre."


@pytest.mark.parametrize("scaricato", ["", '{"id": "di-un-al'])
def test_un_contesto_a_meta_nella_comune_non_ferma_la_prova(archivio, comune, capsys, scaricato):
    # Drive può mostrare un file prima di averne scaricato il contenuto.
    (comune / "di-un-altro").mkdir()
    (comune / "di-un-altro" / "contesto.json").write_text(scaricato, encoding="utf-8")
    with Raccolta(SCOPO, archivio) as raccolta:
        client(ReteFinta(risposta_ok()), raccolta).compila_scheda(MESSAGGI)
    assert "non riuscita" in capsys.readouterr().out
    assert leggi_contesto(raccolta.cartella).fine
    # Il file a metà non arriva qui: rovinerebbe l'indice anche dopo.
    assert not (archivio.cartella / "di-un-altro").exists()
    assert raccolta.contesto.id in (archivio.cartella / "INDICE.md").read_text(encoding="utf-8")


def test_una_copia_interrotta_si_rifa(archivio, comune, monkeypatch, capsys):
    copia_vera = archivio_modulo.shutil.copytree

    def copia_a_meta(origine, destinazione, **opzioni):
        destinazione.mkdir()
        (destinazione / "contesto.json").write_bytes((origine / "contesto.json").read_bytes())
        raise OSError("Drive si è fermato")

    monkeypatch.setattr(archivio_modulo.shutil, "copytree", copia_a_meta)
    id_raccolta = prova_breve(archivio)
    assert "Drive si è fermato" in capsys.readouterr().out
    assert not (comune / id_raccolta).exists()
    monkeypatch.setattr(archivio_modulo.shutil, "copytree", copia_vera)
    prova_breve(archivio)
    assert leggi_chiamate(comune / id_raccolta)
    assert not list(comune.glob("*.parziale"))


def test_i_controlli_si_salvano_e_si_contano(archivio):
    scartata = Controllo(
        turno=1,
        tentativo=1,
        azione="controfferta",
        errori=[Errore(regola="soglia", messaggio="l'offerta è troppo bassa per te.")],
        correzioni=[Correzione(tipo="nome a mano", testo="la tenda")],
        battuta="",
    )
    buona = scartata.model_copy(update={"tentativo": 2, "errori": [], "battuta": "La tenda è tua."})
    with Raccolta(SCOPO, archivio) as raccolta:
        finto = client(ReteFinta(risposta_ok(), risposta_ok()), raccolta)
        for controllo in (scartata, buona):
            finto.compila_scheda(MESSAGGI)
            finto.segna_controllo(controllo)
    prima, seconda = leggi_controlli(raccolta.cartella)
    # Con il numero si risale alla chiamata, che contiene tutta la situazione di quel momento.
    assert [prima["chiamata"], seconda["chiamata"]] == [1, 2]
    assert prima["errori"][0]["regola"] == "soglia"
    assert richiesta_intera(raccolta.cartella, leggi_chiamate(raccolta.cartella)[0]) == MESSAGGI
    numeri = leggi_contesti(archivio)[0].controlli
    assert (numeri.schede, numeri.scartate) == (2, 1)
    assert (numeri.errori, numeri.correzioni) == ({"soglia": 1}, {"nome a mano": 2})
    aggiorna_tabella(archivio)
    assert "2 schede, 1 scartate (soglia 1)" in archivio.tabella.read_text(encoding="utf-8")


def test_un_comando_git_che_non_riesce_non_ferma_niente():
    assert comando_git("comando-inventato") is None


def test_senza_controllore_i_conteggi_mancano(archivio):
    prova_breve(archivio)
    aggiorna_tabella(archivio)
    assert leggi_contesti(archivio)[0].controlli is None
    assert "Controllore" not in archivio.tabella.read_text(encoding="utf-8")


def test_un_computer_senza_prove_scrive_le_conclusioni_degli_altri(archivio, comune, tmp_path):
    id_raccolta = prova_breve(archivio)
    altro = archivio_di(tmp_path / "secondo", comune)
    assert not altro.cartella.exists()
    concludi(id_raccolta, "Le bugie si annotano sempre.", altro)
    assert "Le bugie si annotano sempre." in (comune / "INDICE.md").read_text(encoding="utf-8")


def test_sincronizzare_porta_le_prove_degli_altri(archivio, comune, tmp_path):
    id_raccolta = prova_breve(archivio)
    altro = archivio_di(tmp_path / "secondo", comune)
    assert sincronizza(altro) == comune
    assert leggi_chiamate(altro.cartella / id_raccolta) == leggi_chiamate(archivio.cartella / id_raccolta)
    # Una conclusione scritta altrove arriva alla volta dopo; la tabella del repository non si tocca.
    concludi(id_raccolta, "Le bugie si annotano sempre.", archivio)
    sincronizza(altro)
    comune.rename(comune.with_name("spenta"))
    assert leggi_contesti(altro)[0].trovato == "Le bugie si annotano sempre."
    assert sincronizza(altro) is None
    assert not altro.tabella.exists()


def test_una_prova_in_corso_non_si_copia(archivio, comune):
    with Raccolta(SCOPO, archivio) as raccolta:
        client(ReteFinta(risposta_ok()), raccolta).compila_scheda(MESSAGGI)
        sincronizza(archivio)
        assert not (comune / raccolta.contesto.id).exists()
    assert leggi_chiamate(comune / raccolta.contesto.id)
    assert not list(comune.glob(f"*{PARZIALE}"))


def test_una_copia_rimasta_a_meta_si_completa(archivio, comune):
    id_raccolta = prova_breve(archivio)
    (comune / id_raccolta / "contesto.json").unlink()
    sincronizza(archivio)
    assert leggi_chiamate(comune / id_raccolta)
    assert (comune / id_raccolta / "contesto.json").exists()
    assert not list(comune.glob(f"*{PARZIALE}"))


def test_due_programmi_copiano_la_stessa_raccolta(archivio, comune, monkeypatch):
    copia_vera = archivio_modulo.shutil.copytree

    def arriva_prima_l_altro(origine, destinazione, *altri, **opzioni):
        # Solo per la raccolta intera: copytree richiama sé stessa per ogni sottocartella.
        if str(destinazione).endswith(PARZIALE) and not (comune / origine.name).exists():
            copia_vera(origine, comune / origine.name)
        return copia_vera(origine, destinazione, *altri, **opzioni)

    monkeypatch.setattr(archivio_modulo.shutil, "copytree", arriva_prima_l_altro)
    id_raccolta = prova_breve(archivio)
    assert leggi_chiamate(comune / id_raccolta) == leggi_chiamate(archivio.cartella / id_raccolta)
    assert not list(comune.glob(f"*{PARZIALE}"))
