# Stile del codice

Com'è scritto il codice del progetto. Le stesse convenzioni valgono per tutti i file.

## Lingua e nomi

- Nomi, commenti, docstring e messaggi sono in italiano; in inglese restano le parole di Python e delle librerie.
- I nomi sono senza accenti, come nei file JSON (`onesta`, `rarita`), e usano i termini del glossario dei requisiti. Dicono che cosa contengono: niente nomi generici come `data`, `result` o `item`.
- Funzioni e variabili in snake_case, classi in CamelCase, costanti in maiuscolo.
- Le prove di `src/<modulo>.py` stanno in `tests/test_<modulo>.py`.

## Commenti e docstring

- In cima a ogni file, due o tre righe di commento sul suo ruolo nel progetto.
- Sotto ogni `def` e ogni `class`, una docstring di una, due o tre righe: che cosa fa, perché esiste e, quando la firma non basta, che cosa riceve e restituisce. Niente sezioni che ripetono le annotazioni di tipo.
- Dentro una funzione, un commento solo dove serve: un calcolo, una regola del progetto detta a parole, una scelta non ovvia. Il commento spiega il perché più del come.

## Tipi e struttura

- Annotazioni di tipo su tutte le funzioni di `src`; le prove ne fanno a meno.
- Le classi del diagramma UML che tengono dati diventano classi Python. Quelle che fanno solo calcoli o coordinano il turno diventano moduli di funzioni: Economia in `economia.py`, GestoreTurno in `turno.py`, CostruttoreRichiesta in `richiesta.py`, Controllore in `controllore.py`. I nomi delle operazioni passano in snake_case: `faiTurno` diventa `fai_turno`.
- Funzioni corte, con un compito ciascuna. Una classe solo se tiene insieme dati e comportamenti.
- `try` ed `except` solo per errori previsti, con l'eccezione precisa.

## File e comandi

- Percorsi costruiti dalla radice del progetto, `Path(__file__).resolve().parent.parent` per i file in `src` e in `tests`; file di testo aperti con `encoding="utf-8"`.
- Comandi lanciati dalla radice con `uv run`; quelli che chiamano Mistral con `uv run --env-file .env`.
- Cartelle: `src` il codice, `tests` le prove, `web` la pagina, `dati` i file JSON del mondo, del mercante, dei clienti e delle conversazioni guida, `documenti` decisioni, problemi e guide. Fuori da Git: `.env`, `registri/`, `dati/dataset/`, `modello/` e `appunti/`.

## Formato e controlli

Questi comandi formattano il codice, lo controllano ed eseguono le prove:

```text
uv run ruff format
uv run ruff check
uv run pytest
```

Il formato e i controlli di Ruff sono configurati in `pyproject.toml`.

## Prove automatiche

- Le prove non chiamano mai Mistral. Usano un client finto con le stesse operazioni del client vero, che legge le risposte da `tests/risposte_finte/<caso>.json`.
- Un file per caso. Dentro, la lista delle risposte nell'ordine in cui il modello le darebbe: per ognuna la scheda come la scriverebbe il modello (`"scheda"`) oppure un testo malformato (`"testo"`), più i token d'esempio (`"token"`, con `"entrata"`, `"uscita"` e `"cache"`).
- Le garanzie più importanti hanno una prova dedicata: la soglia non compare nelle istruzioni del modello, i segreti del mercante non arrivano nella vista del cliente, nessuna offerta sotto la soglia arriva al cliente, dopo tre errori il rifiuto è imposto, ogni chiamata a un modello si salva.
