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
    Archivio,
    Raccolta,
    Scopo,
    cerca,
    concludi,
    leggi_chiamate,
    leggi_contesti,
    richiesta_intera,
)
from modelli import ClientModelli, ModelloNonDisponibile
from test_modelli import CHIAVE_FINTA, TESTO_ESEMPIO, ReteFinta, risposta_errore, risposta_ok

MESSAGGI = [
    {"role": "system", "content": "Sei un mercante.\nParli poco."},
    {"role": "user", "content": "Quanto costa la tenda?"},
]
SCOPO = Scopo(
    titolo="Memoria degli appunti",
    blocco="B-007",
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


def client(rete, raccolta):
    trasporto = httpx2.Client(transport=httpx2.MockTransport(rete))
    return ClientModelli(raccolta=raccolta, client=Mistral(api_key=CHIAVE_FINTA, client=trasporto))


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
    # Regola che non deve mai saltare: nessuna chiamata pagata senza salvarla.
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
    # Chi scrive per ultimo non deve cancellare dall'indice e dalla tabella le prove dell'altro.
    for file in (comune / "INDICE.md", altro.tabella):
        testo = file.read_text(encoding="utf-8")
        assert mia in testo
        assert sua in testo
    # La conclusione la può scrivere anche chi non ha lanciato la prova, e resta.
    concludi(mia, "Le bugie si annotano sempre.", altro)
    prova_breve(archivio)
    assert next(c for c in leggi_contesti(archivio) if c.id == mia).trovato == "Le bugie si annotano sempre."


def test_senza_cartella_comune_la_prova_resta_salva(archivio, comune, capsys):
    comune.rmdir()
    id_raccolta = prova_breve(archivio)
    assert "cartella comune non raggiunta" in capsys.readouterr().out
    # La tabella non si riscrive: mancherebbero le prove dell'altro computer.
    assert not archivio.tabella.exists()
    concludi(id_raccolta, "Le bugie si annotano sempre.", archivio)
    # Appena la cartella torna, arriva anche ciò che era rimasto indietro.
    comune.mkdir()
    prova_breve(archivio)
    assert leggi_chiamate(comune / id_raccolta)
    assert leggi_contesti(archivio)[0].trovato == "Le bugie si annotano sempre."


def test_una_copia_interrotta_si_rifa(archivio, comune, monkeypatch, capsys):
    copia_vera = archivio_modulo.shutil.copytree

    def copia_a_meta(origine, destinazione):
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
