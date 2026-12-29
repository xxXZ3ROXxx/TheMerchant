# Il Mercante

Un modello linguistico interpreta un mercante avido e testardo, in un mercato simulato con una sua economia. Il mercante compila una scheda con il suo ragionamento; un controllore in codice la verifica prima che la battuta arrivi al cliente. Merce e monete sono finte.

## Che cosa serve

- Windows con [uv](https://docs.astral.sh/uv/), che installa da solo Python 3.13 e le librerie.
- Una chiave di [Mistral](https://console.mistral.ai) con il pagamento a consumo attivo. Una trattativa costa in media qualche centesimo di dollaro; il programma si ferma prima di superare 0,25.

## Installazione

Dalla cartella del progetto:

```powershell
uv sync
```

Poi si crea un file di nome `.env`, nella stessa cartella, con una riga sola. Il file resta su questo computer: Git non lo pubblica.

```text
MISTRAL_API_KEY=la-tua-chiave
```

## La pagina web

```powershell
uv run --env-file .env python src/server.py
```

Il browser si apre su http://127.0.0.1:8000. La pagina funziona solo dal computer su cui è acceso il server; per spegnerlo si preme Ctrl+C.

- **Nuova trattativa** prepara un banco a caso, oppure lo scenario con il numero indicato nelle opzioni. Si sceglie come fare le offerte, a parole oppure compilandole, e il modello che interpreta il mercante: DeepSeek V4.1 Flash, quello proposto, o GLM-5.3.
- **Trattative salvate** riprende quelle in pausa e rilegge le altre turno per turno, senza chiamare il modello.
- **Vista docente** mostra il ragionamento del mercante accanto a ogni risposta. Una trattativa giocata così si salva, ma non entra nei risultati.

## Dal terminale

```powershell
uv run --env-file .env python src/chat.py
```

Qui le offerte si fanno solo a parole. Con `--modello zai-glm-5-3` il mercante è interpretato da GLM-5.3 invece che da DeepSeek V4.1 Flash. Con `--riprendi` continua l'ultima trattativa in pausa, con `--help` elenca le altre opzioni. Per rileggere le trattative salvate:

```powershell
uv run python src/rivedi.py
```

## Prove automatiche

Non chiamano il modello e non costano nulla.

```powershell
uv run pytest
uv run ruff check
```

## Dove sono le cose

| Cartella | Contenuto |
| --- | --- |
| `src` | il programma; in cima a ogni file c'è scritto a che cosa serve |
| `web` | la pagina |
| `dati` | catalogo, città e profilo del mercante |
| `tests` | le prove automatiche |
| `documenti` | decisioni con il loro motivo, risultati delle prove, regole e problemi |
| `registri` | trattative e risposte del modello; resta fuori da Git |
