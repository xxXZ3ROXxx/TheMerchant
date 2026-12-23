# Le chiamate ai modelli di Mistral: manda la richiesta, ripete gli errori passeggeri, legge la scheda
# e conta token e costo (RI-7, RF-6.2). Una scheda scritta male non ferma il programma: torna
# con il suo testo, perché è già pagata e se rifarla lo decide il controllore (RNF-9).

import os
import random
import time
from typing import NamedTuple

import httpx2
from mistralai.client import Mistral, errors
from mistralai.client.models import AssistantMessage, ChatCompletionResponse, UsageInfo
from mistralai.extra import response_format_from_pydantic_model
from pydantic import BaseModel, ValidationError

from scheda import Scheda

MODELLO_MERCANTE = "zai-glm-5-3"

# Va scritto sempre: se manca, ogni modello usa il suo livello, e Large 4 parte da quello alto,
# che scrive più token e costa di più.
RAGIONAMENTO = "low"
# Una protezione contro le risposte senza fine: un turno tipico ne scrive circa 750.
TOKEN_MASSIMI = 4000
SECONDI_MASSIMI = 60

INVII_MASSIMI = 5
ATTESA_MASSIMA = 60
# Troppe richieste o servizio in difficoltà: la stessa richiesta può riuscire poco dopo.
CODICI_DA_RIPETERE = (429, 500, 502, 503, 504)
# Con gli altri codici ripetere non serve: ecco che cosa vogliono dire.
SPIEGAZIONI = {
    400: "la richiesta è scritta male",
    401: "la chiave manca o è sbagliata",
    402: "i crediti sono finiti o il tetto di spesa è raggiunto",
    403: "il modello non è compreso nel piano",
    404: "il modello non esiste",
    422: "la richiesta ha un campo non valido",
}


class Prezzo(NamedTuple):
    """Dollari per un milione di token: in entrata, in entrata ripresi dalla cache, in uscita."""

    entrata: float
    cache: float
    uscita: float


# Letti nella documentazione di Mistral il 23 dicembre 2026. 5 Flash è in anteprima: può cambiare.
PREZZI = {
    "zai-glm-5-3": Prezzo(1.40, 0.14, 4.40),
    "mistral-large-4-0": Prezzo(0.70, 0.07, 2.10),
    "mistral-5-flash": Prezzo(0.21, 0.025, 0.60),
}


class ModelloNonDisponibile(Exception):
    """Mistral non dà una risposta: è un guasto, non un errore del mercante, e non conta tra i tentativi."""


class Token(BaseModel):
    """I token di una risposta; quelli dalla cache sono già compresi nell'entrata."""

    entrata: int
    cache: int
    uscita: int


class RispostaModello(BaseModel):
    """Una risposta già pagata, con tutto ciò che il registro deve salvare."""

    # La scheda, oppure che cosa non va nella sua forma. La battuta di congedo non ha una scheda.
    scheda: Scheda | None
    errore_di_forma: str | None
    testo: str
    # Il ragionamento interno si salva a parte: quello del mercante è la scheda (RD-3).
    ragionamento: str
    token: Token
    costo: float
    secondi: float
    # Il tempo perso prima dell'invio riuscito, tra invii falliti e attese.
    secondi_attesa: float
    invii: int
    modello: str
    parametri: dict[str, str | int]


class Consegna(NamedTuple):
    """La risposta come arriva da Mistral, con quanto è costata in tempo e in invii."""

    risposta: ChatCompletionResponse
    secondi: float
    secondi_attesa: float
    invii: int


def costo_in_dollari(modello: str, token: Token) -> float:
    """Il costo di una risposta; i token ripresi dalla cache si pagano un decimo o poco più."""
    prezzo = PREZZI[modello]
    nuovi = token.entrata - token.cache
    totale = nuovi * prezzo.entrata + token.cache * prezzo.cache + token.uscita * prezzo.uscita
    return totale / 1_000_000


def conta_token(uso: UsageInfo) -> Token:
    """I token contati da Mistral; il dettaglio della cache può mancare."""
    dettagli = uso.prompt_tokens_details
    return Token(
        entrata=uso.prompt_tokens or 0,
        cache=(dettagli.cached_tokens or 0) if dettagli else 0,
        uscita=uso.completion_tokens or 0,
    )


def separa_testi(messaggio: AssistantMessage | None) -> tuple[str, str]:
    """Il testo della risposta e, a parte, il ragionamento interno; vuoti se il messaggio manca."""
    contenuto = messaggio.content if messaggio else None
    # Un modello che non ragiona risponde con una stringa sola, gli altri con un elenco di blocchi.
    if isinstance(contenuto, str):
        return contenuto, ""
    testo = ""
    ragionamento = ""
    for blocco in contenuto or []:
        if blocco.type == "text":
            testo += blocco.text
        elif blocco.type == "thinking":
            ragionamento += "".join(pezzo.text for pezzo in blocco.thinking if pezzo.type == "text")
    return testo, ragionamento


def senza_descrizioni(schema: dict | list) -> dict | list:
    """Una copia dello schema senza le voci «description», a ogni livello."""
    if isinstance(schema, list):
        return [senza_descrizioni(voce) if isinstance(voce, dict | list) else voce for voce in schema]
    return {
        nome: senza_descrizioni(voce) if isinstance(voce, dict | list) else voce
        for nome, voce in schema.items()
        if nome != "description"
    }


def formato_scheda() -> dict:
    """La forma che Mistral impone alla risposta, ricavata dalla classe Scheda.

    Pydantic ci copia le docstring delle classi: sono note per chi legge il codice, e il modello
    ne trarrebbe indicazioni che nessuno ha deciso, per esempio che le truffe si contano.
    """
    return senza_descrizioni(response_format_from_pydantic_model(Scheda))


def leggi_scheda(testo: str) -> tuple[Scheda | None, str | None]:
    """La scheda scritta dal modello, oppure l'elenco di ciò che non va nella sua forma."""
    try:
        return Scheda.model_validate_json(testo), None
    except ValidationError as errore:
        problemi = []
        for problema in errore.errors():
            campo = ".".join(str(passo) for passo in problema["loc"])
            problemi.append(f"{campo}: {problema['msg']}" if campo else problema["msg"])
        return None, "; ".join(problemi)


def secondi_da_aspettare(invio: int, indicazione: str) -> float:
    """Quanto aspettare dopo un invio fallito: ciò che chiede Mistral, oppure 1, 2, 4 e 8 secondi."""
    if indicazione.isdigit():
        return min(int(indicazione), ATTESA_MASSIMA)
    # La parte a caso evita che più richieste fallite insieme ripartano tutte nello stesso istante.
    # Usa il generatore comune di Python: quello dello scenario, che ha il suo seme, non cambia.
    return 2 ** (invio - 1) + random.uniform(0, 1)


class ClientModelli:
    """Il collegamento con un modello di Mistral; per cambiare modello basta il nome."""

    def __init__(self, modello: str = MODELLO_MERCANTE, client: Mistral | None = None) -> None:
        """Senza un client già pronto ne crea uno con la chiave della variabile d'ambiente (RNF-11)."""
        # Meglio fermarsi ora che scoprire dopo la chiamata di non saperne calcolare il costo.
        if modello not in PREZZI:
            raise ValueError(f"di {modello} manca il prezzo in PREZZI")
        self.modello = modello
        self._client = client or self._crea_client()

    @staticmethod
    def _crea_client() -> Mistral:
        """Il client vero di Mistral, con la chiave presa dall'ambiente e mai stampata."""
        chiave = os.environ.get("MISTRAL_API_KEY", "").strip()
        if not chiave:
            raise ModelloNonDisponibile("manca la chiave: il comando va lanciato con uv run --env-file .env")
        return Mistral(api_key=chiave, timeout_ms=SECONDI_MASSIMI * 1000)

    def compila_scheda(
        self, messaggi: list[dict[str, str]], etichetta_cache: str | None = None
    ) -> RispostaModello:
        """Chiede al mercante la scheda del turno. Se la forma è sbagliata non ripete la chiamata.

        L'etichetta, uguale per le richieste con le stesse istruzioni, aiuta Mistral a riprendere
        dalla cache l'inizio già visto, che così si paga un decimo.
        """
        # chat.parse farebbe da sola la lettura, ma davanti a una scheda scritta male solleva un errore
        # e perde testo e token, che sono già pagati.
        risposta = self._chiedi(messaggi, formato_scheda(), etichetta_cache)
        if risposta.errore_di_forma is None:
            risposta.scheda, risposta.errore_di_forma = leggi_scheda(risposta.testo)
        return risposta

    def scrivi_congedo(self, messaggi: list[dict[str, str]]) -> RispostaModello:
        """Chiede la sola battuta di congedo del rifiuto imposto (RF-4.5): è nel testo della risposta."""
        return self._chiedi(messaggi, None)

    def _chiedi(
        self, messaggi: list[dict[str, str]], formato: dict | None, etichetta_cache: str | None = None
    ) -> RispostaModello:
        """Manda la richiesta e raccoglie testo, token, costo e tempi, senza ancora leggere la scheda."""
        parametri = {"reasoning_effort": RAGIONAMENTO, "max_tokens": TOKEN_MASSIMI}
        if etichetta_cache:
            parametri["prompt_cache_key"] = etichetta_cache
        consegna = self._invia(messaggi, formato, parametri)
        scelta = consegna.risposta.choices[0]
        testo, ragionamento = separa_testi(scelta.message)
        token = conta_token(consegna.risposta.usage)
        errore = None
        if scelta.finish_reason == "length":
            errore = f"risposta tagliata al limite di {TOKEN_MASSIMI} token"
        elif scelta.finish_reason != "stop":
            errore = f"risposta interrotta: {scelta.finish_reason}"
        elif not testo.strip():
            errore = "nessun testo nella risposta"
        return RispostaModello(
            scheda=None,
            errore_di_forma=errore,
            testo=testo,
            ragionamento=ragionamento,
            token=token,
            costo=costo_in_dollari(self.modello, token),
            secondi=consegna.secondi,
            secondi_attesa=consegna.secondi_attesa,
            invii=consegna.invii,
            modello=self.modello,
            parametri=parametri,
        )

    def _invia(self, messaggi: list[dict[str, str]], formato: dict | None, parametri: dict) -> Consegna:
        """Manda la richiesta fino a 5 volte, finché l'errore è passeggero."""
        inizio = time.perf_counter()
        scaduta = False
        for invio in range(1, INVII_MASSIMI + 1):
            partenza = time.perf_counter()
            indicazione = ""
            try:
                risposta = self._client.chat.complete(
                    model=self.modello, messages=messaggi, response_format=formato, **parametri
                )
                return Consegna(risposta, time.perf_counter() - partenza, partenza - inizio, invio)
            except errors.MistralError as errore:
                codice = errore.status_code
                if codice not in CODICI_DA_RIPETERE:
                    spiegazione = SPIEGAZIONI.get(codice, "risposta non prevista")
                    raise ModelloNonDisponibile(
                        f"{self.modello}: {spiegazione} (codice {codice})"
                    ) from errore
                problema = f"codice {codice}"
                indicazione = errore.headers.get("retry-after", "")
            except httpx2.TimeoutException as errore:
                # La richiesta scaduta può essere stata pagata lo stesso: si riprova una volta sola.
                if scaduta:
                    raise ModelloNonDisponibile(
                        f"{self.modello}: due volte nessuna risposta entro {SECONDI_MASSIMI} secondi"
                    ) from errore
                scaduta = True
                problema = "tempo scaduto"
            except (httpx2.TransportError, errors.NoResponseError):
                problema = "errore di rete"
            if invio < INVII_MASSIMI:
                time.sleep(secondi_da_aspettare(invio, indicazione))
        raise ModelloNonDisponibile(
            f"{self.modello}: {INVII_MASSIMI} invii senza risposta, l'ultimo per {problema}"
        )
