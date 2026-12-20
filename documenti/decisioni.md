# Decisioni

Le decisioni prese durante la scrittura del codice, con data e motivo, dalla più vecchia alla più recente. Quelle prese prima del codice stanno nella scaletta operativa, nei requisiti e nei diagrammi UML.

## 2026-12-20 — Impostazione del codice

- **Ordine del lavoro.** Prima una versione ridotta che funziona dall'inizio alla fine: una città, nessun evento, pochi oggetti, offerte semplici, con scheda, controllore, registro e trattativa nel terminale. Poi il mondo completo e la pagina web; gli esperimenti e la valutazione per ultimi. Motivo: per il 31 dicembre il lavoro deve essere in uno stato consegnabile, e i problemi del turno si vedono presto.
- **Dal diagramma delle classi al codice.** Le classi che tengono dati diventano classi Python; quelle che fanno solo calcoli o coordinano il turno (Economia, GestoreTurno, CostruttoreRichiesta, Controllore) diventano moduli di funzioni, con i nomi in snake_case. Motivo: è la forma abituale in Python e conserva i file previsti dalla scaletta; la corrispondenza tra classi e moduli è descritta nella relazione.
- **Convenzioni di scrittura.** Docstring sotto ogni funzione e classe, nomi italiani dal glossario, annotazioni di tipo nel codice di `src`; il resto in `stile.md`. Motivo: una regola sola per tutti i file.
- **Prove senza chiamare il modello.** Le prove automatiche usano risposte finte salvate in file, al posto delle chiamate a Mistral. Motivo: nessuna spesa e prove ripetibili. Quando ci saranno i crediti, lo stesso codice si prova anche su risposte reali.
- **Decisioni nel repository.** Questo file si aggiorna nello stesso commit del codice a cui si riferisce (requisito RNF-16).
- **Commit.** Un commit per ogni parte di lavoro approvata, sul ramo `master`.
- **Strumenti di sviluppo.** pytest per le prove e Ruff per formattazione e controllo, con le versioni fissate in `uv.lock`, così i due computer usano le stesse.
- **Appunti personali.** Nella cartella `appunti/`, esclusa da Git: restano sul computer di chi li scrive e Ruff non li controlla.
