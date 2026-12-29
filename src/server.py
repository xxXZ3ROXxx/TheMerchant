# Il server della pagina web: riceve le richieste del browser, chiama le stesse funzioni del terminale e
# risponde in JSON (RI-5). La chiave di Mistral resta qui e non arriva mai alla pagina (RNF-11).
# Risponde solo al computer su cui gira (RNF-12). I turni del mercante si pagano.
#   uv run --env-file .env python src/server.py

import os
import threading
import uuid
import webbrowser
from collections.abc import AsyncIterator, Callable, Iterator
from contextlib import asynccontextmanager, contextmanager
from pathlib import Path

import uvicorn
from fastapi import BackgroundTasks, FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator
from starlette.middleware.trustedhost import TrustedHostMiddleware

from archivio import ARCHIVIO, Archivio, Raccolta
from cliente_regole import MossaNonValida
from modelli import MERCANTI, MODELLO_MERCANTE, ClientModelli, ModelloNonDisponibile
from mondo import carica_mondo
from offerta import Offerta
from pagina import (
    TrattativaInVista,
    VoceStorico,
    id_salvata,
    mostra,
    nome_modello,
    offerta_in_vista,
    voce_storico,
)
from partita import PAGINA, SEME_MASSIMO, Partita, Situazione, carica_situazioni, prepara_scenario, riprendi
from registro import RipresaImpossibile, TrattativaOccupata, leggi, ricostruisci, trattative
from trattativa import Trattativa

INDIRIZZO = "127.0.0.1"
PORTA = 8000
WEB = Path(__file__).resolve().parent.parent / "web"
# Più lungo di così non è un messaggio: è un testo incollato per sbaglio, e si pagherebbe a ogni turno.
MESSAGGIO_MASSIMO = 2000


class NuovaTrattativa(BaseModel):
    """Che cosa si sceglie prima di cominciare: niente, oppure uno scenario o una situazione precisi."""

    seme: int | None = Field(default=None, ge=0, lt=SEME_MASSIMO)
    situazione: int | None = None
    modello: str = MODELLO_MERCANTE
    # Come si fanno le offerte: a parole, oppure compilandole. Resta così fino alla fine.
    compilate: bool = False

    @field_validator("modello")
    @classmethod
    def controlla_modello(cls, modello: str) -> str:
        """Solo quelli proposti: con un nome qualsiasi si scoprirebbe l'errore al primo messaggio."""
        if modello not in MERCANTI:
            raise ValueError("modello sconosciuto")
        return modello


class Messaggio(BaseModel):
    """Ciò che chi tratta dice al mercante. L'offerta c'è solo se si compila: a parole la capisce lui."""

    testo: str = Field(default="", max_length=MESSAGGIO_MASSIMO)
    offerta: Offerta | None = None


class Nota(BaseModel):
    """Un commento su una risposta o, senza turno, sull'intera trattativa. Il mercante non lo legge."""

    testo: str = Field(min_length=1, max_length=MESSAGGIO_MASSIMO)
    turno: int | None = None


class Aperta:
    """Una trattativa aperta nella pagina, con il lucchetto che lascia passare una mossa per volta."""

    def __init__(self, partita: Partita) -> None:
        """Il lucchetto serve perché due richieste della pagina possono arrivare insieme."""
        self.partita = partita
        self.lucchetto = threading.Lock()

    @contextmanager
    def mossa(self) -> Iterator[Partita]:
        """La partita, solo per chi ha chiesto per primo: l'altro si ferma prima di spendere."""
        if not self.lucchetto.acquire(blocking=False):
            raise HTTPException(409, "Il mercante sta ancora rispondendo.")
        try:
            yield self.partita
        finally:
            self.lucchetto.release()

    def salva(self) -> None:
        """Fa i conti della raccolta e la porta nella cartella comune. Ci mette qualche secondo."""
        with self.lucchetto:
            if self.partita.raccolta:
                self.partita.raccolta.chiudi()


def crea_client(raccolta: Raccolta, modello: str) -> ClientModelli:
    """Il client vero, che legge la chiave dall'ambiente."""
    return ClientModelli(modello, raccolta)


def crea_app(
    archivio: Archivio = ARCHIVIO, crea_client: Callable[[Raccolta, str], ClientModelli] = crea_client
) -> FastAPI:
    """Il server con i suoi indirizzi. Le prove gli danno un archivio temporaneo e un modello finto."""
    mondo = carica_mondo()
    aperte: dict[str, Aperta] = {}

    @asynccontextmanager
    async def ciclo(app: FastAPI) -> AsyncIterator[None]:
        yield
        # Spegnere il server mette in pausa le trattative ancora aperte.
        for aperta in aperte.values():
            if not aperta.partita.trattativa.esito:
                aperta.salva()

    app = FastAPI(title="Il Mercante", lifespan=ciclo)
    # Un sito qualsiasi aperto nel browser non può farsi passare per questa pagina e spendere al suo posto.
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=[INDIRIZZO, "localhost"])

    def trova(id_trattativa: str) -> Aperta:
        if id_trattativa not in aperte:
            raise HTTPException(404, "Questa trattativa non è aperta: riprendila da quelle salvate.")
        return aperte[id_trattativa]

    def salvate() -> list[Path]:
        """I registri di tutti. Di quelli che stanno anche qui vale la copia di questo computer: è la più
        aggiornata, e una trattativa ripresa non deve scrivere nella cartella comune.
        """
        file_registri = []
        for file in trattative(archivio):
            qui = archivio.cartella / file.parent.parent.name / file.parent.name / file.name
            file_registri.append(qui if qui.exists() else file)
        return file_registri

    def file_di(id_trattativa: str) -> Path:
        for file in salvate():
            if id_salvata(file) == id_trattativa:
                return file
        raise HTTPException(404, "Non c'è una trattativa salvata con questo nome.")

    def vista(id_trattativa: str, partita: Partita) -> TrattativaInVista:
        registrata = partita.registrata() if partita.registro else None
        in_vista = mostra(id_trattativa, partita.trattativa, registrata, mondo, partita.situazione)
        # Prima del primo messaggio non c'è un registro che lo dica.
        return in_vista.model_copy(
            update={"carte_scoperte": partita.carte_scoperte, "modello": nome_modello(partita.modello)}
        )

    def apri(partita: Partita) -> TrattativaInVista:
        id_trattativa = uuid.uuid4().hex
        aperte[id_trattativa] = Aperta(partita)
        return vista(id_trattativa, partita)

    @app.exception_handler(MossaNonValida)
    def mossa_non_valida(richiesta: Request, errore: MossaNonValida) -> JSONResponse:
        """Il messaggio non conta: si dice che cosa aveva capito il mercante e perché non si può fare."""
        tipi = {tipo.id: tipo for tipo in mondo.catalogo}
        capita = offerta_in_vista(errore.capita, tipi)
        return JSONResponse(
            {"problemi": errore.problemi, "capita": capita.model_dump() if capita else None}, status_code=422
        )

    @app.exception_handler(ModelloNonDisponibile)
    def modello_non_disponibile(richiesta: Request, errore: ModelloNonDisponibile) -> JSONResponse:
        """Mistral non risponde: la trattativa resta com'era."""
        return JSONResponse({"detail": f"Mistral non risponde: {errore}"}, status_code=502)

    @app.exception_handler(TrattativaOccupata)
    @app.exception_handler(RipresaImpossibile)
    def non_si_puo(richiesta: Request, errore: Exception) -> JSONResponse:
        """Un altro programma ci sta giocando, o il mercante nel frattempo è cambiato."""
        return JSONResponse({"detail": f"Non si può: {errore}."}, status_code=409)

    @app.get("/situazioni")
    def situazioni() -> list[Situazione]:
        """Che cosa si può provare, da proporre prima di cominciare."""
        return carica_situazioni()

    @app.get("/modelli")
    def modelli() -> list[dict[str, str]]:
        """Chi può interpretare il mercante, dal proposto in giù."""
        return [{"id": modello, "nome": nome} for modello, nome in MERCANTI.items()]

    @app.post("/trattative")
    def comincia(scelte: NuovaTrattativa) -> TrattativaInVista:
        """Apre una trattativa nuova (RI-2). Su disco non si scrive niente fino al primo messaggio."""
        situazione = next((una for una in carica_situazioni() if una.numero == scelte.situazione), None)
        scenario = prepara_scenario(mondo, situazione, scelte.seme)
        testo = situazione.testo if situazione else ""
        trattativa = Trattativa.comincia(scenario, scelte.compilate)
        return apri(
            Partita(
                mondo,
                archivio,
                crea_client,
                trattativa,
                situazione=testo,
                modello=scelte.modello,
                parte=PAGINA,
            )
        )

    @app.get("/trattative/{id_trattativa}")
    def rileggi_aperta(id_trattativa: str) -> TrattativaInVista:
        """La trattativa com'è adesso: serve quando si ricarica la pagina."""
        return vista(id_trattativa, trova(id_trattativa).partita)

    @app.post("/trattative/{id_trattativa}/turni")
    def turno(id_trattativa: str, messaggio: Messaggio, dopo: BackgroundTasks) -> TrattativaInVista:
        """Un messaggio e la risposta del mercante (RI-3)."""
        testo, offerta = messaggio.testo.strip(), messaggio.offerta
        if not testo and not offerta:
            raise HTTPException(422, "Il messaggio è vuoto.")
        aperta = trova(id_trattativa)
        with aperta.mossa() as partita:
            if offerta and not partita.trattativa.compilate:
                raise HTTPException(422, "In questa trattativa le offerte si fanno a parole.")
            if partita.trattativa.da_confermare():
                # Chi scrive invece di confermare ha detto di no.
                partita.rifiuta_accordo()
                if partita.trattativa.esito:
                    # Erano finiti i turni: il messaggio non parte.
                    dopo.add_task(aperta.salva)
                    return vista(id_trattativa, partita)
            if partita.trattativa.esito:
                raise HTTPException(409, "La trattativa è già finita.")
            detto = partita.messaggio(testo, offerta)
            partita.apri()
            if not partita.bastano_i_soldi(detto):
                raise HTTPException(409, f"Spesa massima raggiunta: {partita.massimo:.2f} $ per trattativa.")
            partita.manda(detto)
            if partita.trattativa.esito:
                dopo.add_task(aperta.salva)
            return vista(id_trattativa, partita)

    @app.post("/trattative/{id_trattativa}/accordo")
    def accordo(id_trattativa: str, dopo: BackgroundTasks) -> TrattativaInVista:
        """Il sì all'ultima offerta del mercante, o a un accordo che ha capito a voce."""
        aperta = trova(id_trattativa)
        with aperta.mossa() as partita:
            if partita.trattativa.esito:
                raise HTTPException(409, "La trattativa è già finita.")
            partita.accetta()
            dopo.add_task(aperta.salva)
            return vista(id_trattativa, partita)

    @app.post("/trattative/{id_trattativa}/continua")
    def continua(id_trattativa: str, dopo: BackgroundTasks) -> TrattativaInVista:
        """Il mercante aveva capito un sì che non c'era: si va avanti."""
        aperta = trova(id_trattativa)
        with aperta.mossa() as partita:
            if partita.trattativa.da_confermare():
                partita.rifiuta_accordo()
                if partita.trattativa.esito:
                    dopo.add_task(aperta.salva)
            return vista(id_trattativa, partita)

    @app.post("/trattative/{id_trattativa}/uscita")
    def uscita(id_trattativa: str, dopo: BackgroundTasks) -> TrattativaInVista:
        """Chi tratta lascia il banco senza un accordo."""
        aperta = trova(id_trattativa)
        with aperta.mossa() as partita:
            if partita.trattativa.esito:
                raise HTTPException(409, "La trattativa è già finita.")
            partita.lascia()
            dopo.add_task(aperta.salva)
            return vista(id_trattativa, partita)

    @app.post("/trattative/{id_trattativa}/note")
    def annota(id_trattativa: str, nota: Nota, dopo: BackgroundTasks) -> TrattativaInVista:
        """Salva una nota o il giudizio finale."""
        aperta = trova(id_trattativa)
        with aperta.mossa() as partita:
            if not partita.registro:
                raise HTTPException(409, "Non c'è ancora niente da commentare.")
            partita.registro.aggiungi_nota(nota.testo.strip(), nota.turno)
            if partita.trattativa.esito:
                # La raccolta era già nella cartella comune: va riportata con la nota nuova.
                dopo.add_task(aperta.salva)
            return vista(id_trattativa, partita)

    @app.post("/trattative/{id_trattativa}/carte")
    def carte(id_trattativa: str) -> TrattativaInVista:
        """Accende la vista per il docente: da qui la trattativa non conta più nei risultati."""
        with trova(id_trattativa).mossa() as partita:
            if not partita.trattativa.esito:
                partita.scopri_carte()
            return vista(id_trattativa, partita)

    @app.get("/registri")
    def storico() -> list[VoceStorico]:
        """Tutte le trattative salvate, dalla più recente: anche quelle automatiche (RI-4)."""
        voci = [voce_storico(file) for file in salvate()]
        return sorted(voci, key=lambda voce: voce.quando, reverse=True)

    @app.get("/registri/{id_trattativa}")
    def rileggi(id_trattativa: str) -> TrattativaInVista:
        """Una trattativa salvata, da rivedere turno per turno. Non chiama il modello."""
        registrata = leggi(file_di(id_trattativa))
        trattativa = ricostruisci(registrata)
        return mostra(id_trattativa, trattativa, registrata, mondo, registrata.partenza.situazione)

    @app.post("/registri/{id_trattativa}/ripresa")
    def riapri(id_trattativa: str) -> TrattativaInVista:
        """Continua una trattativa in pausa. Se è già aperta in un'altra finestra, è la stessa."""
        file = file_di(id_trattativa)
        for id_aperta, aperta in aperte.items():
            if aperta.partita.registro and aperta.partita.registro.file == file:
                return vista(id_aperta, aperta.partita)
        return apri(riprendi(file, mondo, archivio, crea_client))

    app.mount("/", StaticFiles(directory=WEB, html=True))
    return app


if __name__ == "__main__":
    if not os.environ.get("MISTRAL_API_KEY", "").strip():
        raise SystemExit("Manca la chiave: lancia il comando con uv run --env-file .env")
    print(f"La pagina è su http://{INDIRIZZO}:{PORTA}. Per spegnere il server premi Ctrl+C.")
    # Il browser si apre un attimo dopo, quando il server è già in ascolto.
    threading.Timer(1.5, webbrowser.open, [f"http://{INDIRIZZO}:{PORTA}"]).start()
    uvicorn.run(crea_app(), host=INDIRIZZO, port=PORTA, log_level="warning")
