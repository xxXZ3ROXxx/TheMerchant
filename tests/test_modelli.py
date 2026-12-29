# Prove sulle chiamate a Mistral. Il client è quello vero, ma le risposte le dà una funzione di prova
# al posto della rete: nessuna chiamata parte davvero e nessuna si paga.

import json

import httpx2
import pytest
from mistralai.client import Mistral

import modelli
from modelli import (
    MERCANTI,
    MODELLO_MERCANTE,
    PREZZI,
    ClientModelli,
    ModelloNonDisponibile,
    Token,
    costo_in_dollari,
    costo_previsto,
    formato_scheda,
    token_massimi,
)
from modello_finto import ClientModelliFinto
from scheda import Scheda

MESSAGGI = [{"role": "user", "content": "C'è qualche hobby che ti piace?"}]
# La scheda di un turno d'esempio, come testo e come dizionario.
TESTO_ESEMPIO = ClientModelliFinto("turno_esempio").compila_scheda(MESSAGGI).testo
TURNO_ESEMPIO = json.loads(TESTO_ESEMPIO)
CHIAVE_FINTA = "chiave-di-prova"


def risposta_ok(testo=TESTO_ESEMPIO, fine="stop", cache=None, contenuto=None):
    """Una risposta di Mistral con ragionamento e testo, nella forma in cui arriva dalla rete."""
    blocchi = [
        {"type": "thinking", "thinking": [{"type": "text", "text": "Parla di cavalli."}]},
        {"type": "text", "text": testo},
    ]
    uso = {"prompt_tokens": 6400, "completion_tokens": 750, "total_tokens": 7150}
    if cache is not None:
        uso["prompt_tokens_details"] = {"cached_tokens": cache}
    messaggio = {"role": "assistant", "content": blocchi if contenuto is None else contenuto}
    corpo = {
        "id": "prova",
        "object": "chat.completion",
        "created": 0,
        "model": "zai-glm-5-3",
        "choices": [{"index": 0, "finish_reason": fine, "message": messaggio}],
        "usage": uso,
    }
    return httpx2.Response(200, json=corpo)


def risposta_errore(codice, **intestazioni):
    """Un rifiuto di Mistral."""
    return httpx2.Response(codice, json={"message": "errore di prova"}, headers=intestazioni)


class ReteFinta:
    """Dà una risposta alla volta e ricorda le richieste arrivate; un'eccezione in elenco viene sollevata."""

    def __init__(self, *risposte):
        self.risposte = list(risposte)
        self.richieste = []

    def __call__(self, richiesta):
        self.richieste.append(json.loads(richiesta.content))
        risposta = self.risposte.pop(0)
        if isinstance(risposta, Exception):
            raise risposta
        return risposta

    def client(self):
        trasporto = httpx2.Client(transport=httpx2.MockTransport(self))
        return ClientModelli("zai-glm-5-3", client=Mistral(api_key=CHIAVE_FINTA, client=trasporto))


@pytest.fixture
def attese(monkeypatch):
    """Le attese chieste dal codice, annotate senza aspettare davvero."""
    secondi = []
    monkeypatch.setattr(modelli.time, "sleep", secondi.append)
    return secondi


def test_schema_mandato_al_modello():
    schema = formato_scheda()["json_schema"]
    campi = [
        "detto_dal_cliente",
        "offerta_del_cliente",
        "affermazioni",
        "cosa_vuole_davvero",
        "valutazione",
        "variazioni_stato",
        "strategia",
        "azione",
        "offerta",
        "valori_dichiarati",
        "appunto",
        "battuta",
    ]
    assert schema["strict"] is True
    assert list(schema["schema"]["properties"]) == campi
    # Tutti obbligatori e nessuno in più, nella scheda e in ogni sua parte.
    for parte in [schema["schema"], *schema["schema"]["$defs"].values()]:
        assert parte["required"] == list(parte["properties"])
        assert parte["additionalProperties"] is False


def test_le_note_del_codice_non_arrivano_al_modello():
    # Le docstring parlano di bugie e truffe contate: il mercante non deve saperlo.
    testo = json.dumps(formato_scheda(), ensure_ascii=False)
    assert "description" not in testo
    assert "truffa" not in testo


def test_scheda_letta_con_token_e_costo():
    rete = ReteFinta(risposta_ok(cache=4992))
    risposta = rete.client().compila_scheda(MESSAGGI)
    assert risposta.scheda == Scheda.model_validate(TURNO_ESEMPIO)
    assert risposta.errore_di_forma is None
    assert risposta.testo == TESTO_ESEMPIO
    assert risposta.ragionamento == "Parla di cavalli."
    assert risposta.token == Token(entrata=6400, cache=4992, uscita=750)
    assert risposta.costo == pytest.approx(0.00597, abs=0.00001)
    assert risposta.invii == 1


def test_richiesta_mandata():
    rete = ReteFinta(risposta_ok())
    risposta = rete.client().compila_scheda(MESSAGGI)
    richiesta = rete.richieste[0]
    assert richiesta["model"] == "zai-glm-5-3"
    assert richiesta["messages"] == MESSAGGI
    assert richiesta["response_format"]["type"] == "json_schema"
    assert richiesta["reasoning_effort"] == "low"
    assert richiesta["max_tokens"] == 4000
    # La temperatura resta quella predefinita di Mistral finché non ci sono dati per sceglierne un'altra.
    assert "temperature" not in richiesta
    assert risposta.parametri == {"reasoning_effort": "low", "max_tokens": 4000}


def test_etichetta_della_cache():
    rete = ReteFinta(risposta_ok(), risposta_ok())
    client = rete.client()
    con_etichetta = client.compila_scheda(MESSAGGI, "ottone-prova")
    client.compila_scheda(MESSAGGI)
    assert rete.richieste[0]["prompt_cache_key"] == "ottone-prova"
    # Salvata con la risposta, dice quale versione delle istruzioni l'ha prodotta.
    assert con_etichetta.parametri["prompt_cache_key"] == "ottone-prova"
    assert "prompt_cache_key" not in rete.richieste[1]


def test_risposta_di_un_modello_che_non_ragiona():
    risposta = ReteFinta(risposta_ok(contenuto=TESTO_ESEMPIO)).client().compila_scheda(MESSAGGI)
    assert risposta.scheda.azione == "conversa"
    assert risposta.ragionamento == ""


def test_risposta_tagliata_conserva_testo_e_costo():
    rete = ReteFinta(risposta_ok(testo='{"detto_dal_cliente": "Mi chi', fine="length"))
    risposta = rete.client().compila_scheda(MESSAGGI)
    assert risposta.scheda is None
    assert risposta.errore_di_forma == "risposta tagliata al limite di 4000 token"
    assert risposta.testo == '{"detto_dal_cliente": "Mi chi'
    assert risposta.token.uscita == 750
    assert risposta.costo > 0


@pytest.mark.parametrize(
    ("testo", "errore"),
    [
        (json.dumps({**TURNO_ESEMPIO, "azione": "chiude"}), "azione"),
        (json.dumps({**TURNO_ESEMPIO, "azione": "accetta"}), "richiede un'offerta"),
        ("Non saprei.", "JSON"),
        ("  ", "nessun testo"),
    ],
)
def test_forma_sbagliata_senza_ripetere_la_chiamata(testo, errore):
    # Rifare il turno spetta al controllore: qui la chiamata resta una sola.
    rete = ReteFinta(risposta_ok(testo=testo))
    risposta = rete.client().compila_scheda(MESSAGGI)
    assert risposta.scheda is None
    assert errore in risposta.errore_di_forma
    assert len(rete.richieste) == 1


def test_congedo_senza_scheda():
    rete = ReteFinta(risposta_ok(testo="Buona strada."))
    risposta = rete.client().scrivi_congedo(MESSAGGI)
    assert risposta.testo == "Buona strada."
    assert risposta.scheda is None
    assert risposta.errore_di_forma is None
    assert "response_format" not in rete.richieste[0]


@pytest.mark.parametrize(
    ("modello", "cache", "atteso"),
    [
        # Un turno tipico: 6400 token in entrata e 750 in uscita.
        ("zai-glm-5-3", 0, 0.01226),
        ("zai-glm-5-3", 4992, 0.00597),
        ("mistral-large-4-0", 0, 0.00606),
        ("mistral-5-flash", 0, 0.00179),
    ],
)
def test_costo_del_turno_tipico(modello, cache, atteso):
    costo = costo_in_dollari(modello, Token(entrata=6400, cache=cache, uscita=750))
    assert costo == pytest.approx(atteso, abs=0.00001)


def test_la_spesa_si_stima_per_eccesso():
    # Un messaggio di 3000 caratteri sono circa mille token; lo schema della scheda si aggiunge.
    richiesta = [{"role": "user", "content": "x" * 3000}]
    previsto = costo_previsto(MODELLO_MERCANTE, [richiesta], 750)
    assert previsto > costo_in_dollari(MODELLO_MERCANTE, Token(entrata=1000, cache=0, uscita=750))
    assert costo_previsto(MODELLO_MERCANTE, [richiesta] * 3, 750) == pytest.approx(3 * previsto)


def test_errori_passeggeri_ripetuti(attese):
    rete = ReteFinta(risposta_errore(429), risposta_errore(503), httpx2.ConnectError("rete"), risposta_ok())
    risposta = rete.client().compila_scheda(MESSAGGI)
    assert risposta.scheda.azione == "conversa"
    assert risposta.invii == 4
    # 1, 2 e 4 secondi, ognuno con una parte a caso fino a un secondo.
    assert [int(secondi) for secondi in attese] == [1, 2, 4]


def test_attesa_indicata_da_mistral(attese):
    indicate = [risposta_errore(429, **{"retry-after": valore}) for valore in ("7", "300")]
    ReteFinta(*indicate, risposta_ok()).client().compila_scheda(MESSAGGI)
    assert attese == [7, 60]


def test_dopo_cinque_invii_si_ferma(attese):
    rete = ReteFinta(*[risposta_errore(503)] * 5)
    with pytest.raises(ModelloNonDisponibile, match="5 invii senza risposta, l'ultimo per codice 503"):
        rete.client().compila_scheda(MESSAGGI)
    assert len(rete.richieste) == 5
    assert len(attese) == 4


def test_tempo_scaduto_ripetuto_una_volta_sola(attese):
    # La richiesta scaduta può essere stata pagata: due bastano.
    rete = ReteFinta(httpx2.ReadTimeout("scaduta"), httpx2.ReadTimeout("scaduta"), risposta_ok())
    with pytest.raises(ModelloNonDisponibile, match="60 secondi"):
        rete.client().compila_scheda(MESSAGGI)
    assert len(rete.richieste) == 2


@pytest.mark.parametrize(
    ("codice", "spiegazione"),
    [
        (400, "scritta male"),
        (401, "chiave"),
        (402, "crediti"),
        (403, "piano"),
        (404, "non esiste"),
        (422, "campo non valido"),
    ],
)
def test_errori_definitivi_non_ripetuti(attese, codice, spiegazione):
    rete = ReteFinta(risposta_errore(codice))
    with pytest.raises(ModelloNonDisponibile, match=spiegazione) as errore:
        rete.client().compila_scheda(MESSAGGI)
    assert len(rete.richieste) == 1
    assert attese == []
    assert CHIAVE_FINTA not in str(errore.value)


def test_senza_chiave(monkeypatch):
    monkeypatch.delenv("MISTRAL_API_KEY", raising=False)
    # Basta un segnaposto: senza chiave ci si ferma prima di usare la raccolta.
    with pytest.raises(ModelloNonDisponibile, match="manca la chiave"):
        ClientModelli(raccolta=object())


def test_modello_senza_prezzo():
    with pytest.raises(ValueError, match="manca il prezzo"):
        ClientModelli("modello-sconosciuto")


def test_modello_finto():
    finto = ClientModelliFinto("forma_sbagliata")
    tagliata = finto.compila_scheda(MESSAGGI)
    assert tagliata.scheda is None
    assert "JSON" in tagliata.errore_di_forma
    corretta = finto.compila_scheda(MESSAGGI)
    assert corretta.scheda.offerta.monete == 240
    assert corretta.token.cache == 4992
    assert finto.scrivi_congedo(MESSAGGI).testo == "Con te non tratto più. Buona strada."
    with pytest.raises(AssertionError, match="ha solo 3 risposte"):
        finto.compila_scheda(MESSAGGI)


def test_temperatura_solo_se_richiesta():
    rete = ReteFinta(risposta_ok(), risposta_ok())
    finto = rete.client()
    finto.compila_scheda(MESSAGGI)
    finto.temperatura = 0.7
    assert finto.compila_scheda(MESSAGGI).parametri["temperature"] == 0.7
    assert "temperature" not in rete.richieste[0]
    assert rete.richieste[1]["temperature"] == 0.7


def test_ogni_modello_proposto_ha_un_prezzo_e_il_suo_limite():
    assert set(MERCANTI) <= set(PREZZI)
    # Chi ragiona di più ha bisogno di più spazio per finire la scheda.
    assert token_massimi("deepseek-v4-1-flash-1017") > token_massimi("zai-glm-5-3") == 4000
