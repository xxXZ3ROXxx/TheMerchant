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

## 2026-12-20 — Mondo ed economia

- **Catalogo.** I 42 tipi della scaletta operativa, con gli stessi oggetti e le stesse rarità. Motivo: gli esempi e le prove della scaletta si basano su quel catalogo; il file `dati/mondo.json` si può cambiare in seguito senza toccare il codice.
- **Prezzi per 10 e monete per difetto.** I prezzi base della scaletta sono moltiplicati per 10 e ogni valore in monete si arrotonda per difetto a un intero. Motivo: la moneta è inventata, e con i prezzi per 10 anche l'oggetto meno prezioso, un otre d'acqua malandato a Porto Salino, vale 2 monete invece di 0,24; i conti restano in numeri interi, più facili da leggere per il modello e per chi tratta. Con un fattore 100 i prezzi più alti avrebbero superato le 30.000 monete senza un vantaggio.
- **Eventi con più effetti.** Ogni evento ha un elenco di fattori, per categoria o per singolo oggetto: la siccità tocca otre e viveri, le voci di guerra armi e caccia con fattori diversi, la nave di spezie pepe e zafferano. Motivo: sono gli effetti della scaletta; il diagramma delle classi dava a un evento una sola categoria, e con eventi a effetto singolo sarebbero diventati 7 invece dei 5 dei requisiti.
- **Intervallo di manifattura con estremi interi.** Come la scala della manifattura; arrotondare gli estremi non lascia mai fuori la manifattura vera, che è intera.
- **Controllo del file del mondo con Pydantic.** Il file si modifica a mano: un errore, come una categoria scritta male, ferma il programma con un messaggio che indica il campo.

## 2026-12-21 — Mercante e statistiche

- **Il mercante è Ottone.** Esperto di minerali e di casa e viaggio, appassionato di ippica, con i tratti d'esempio del passo 2.1 (avidità 70, furbizia 60, permalosità 80, arroganza 40, onestà 50). Motivo: i casi della scaletta e gli esempi già studiati restano validi. Ha il banco a Crocevia e segue le fiere delle altre due città, quindi può trattare in tutte e tre. Se affiancargli altri mercanti si decide con lo scenario.
- **Modo di parlare a parte nel profilo.** La battuta di congedo del rifiuto imposto riceve solo il modo di parlare del mercante (RF-4.5), quindi `come_parla` è un campo separato dall'identità.
- **Hobby con gli oggetti collegati.** Ogni hobby elenca gli oggetti del catalogo che gli servono. Gli hobby sono una delle fonti dei bisogni; l'altra sono i fatti della giornata, come un regalo per la moglie o un ingrediente per una festa.
- **Variazioni delle statistiche.** Più variazioni della stessa statistica in un turno si sommano, e il totale si limita a 30 punti (RF-5.2); poi il valore resta tra 0 e 100.
- **Due uscite nello stesso turno.** Se la pazienza arriva a 0 e la fretta a 100 insieme, il mercante caccia il cliente. Motivo: la pazienza persa dice di più sul comportamento del mercante ed è l'uscita da misurare.

## 2026-12-21 — Scenario ridotto

- **Un solo mercante per ora.** Lo scenario riceve il mercante come argomento; gli altri due, uno per città, arrivano con il mondo completo. Motivo: istruzioni e controllore si mettono a punto su un personaggio, e per aggiungerne un altro basta il suo file.
- **Il cliente vede la stima in monete.** È un intervallo calcolato come per il mercante, per il cliente simulato e per una persona. Motivo: nessuno deve fare conti a mente, e un cliente inesperto, che vede un intervallo largo, si può ancora ingannare. Chiude l'opzione aperta della scaletta.
- **Budget dal 55 al 145% del valore dell'oggetto cercato.** La prima proposta era 55–90%, vicina all'esempio della scaletta. Con quel tetto il cliente pagava sempre meno del valore, e il mercante non poteva mai guadagnare vendendo in sole monete l'oggetto cercato. Con un intervallo centrato sul valore può farlo in circa metà delle partite. Il minimo del 55% sta sopra la soglia del mercante, che a Crocevia è al massimo metà del valore. Da rivedere con le altre città e con i pacchetti, che costano più di un oggetto solo.
- **Statistiche iniziali spostate dalla giornata.** Affari e umore cambiano i valori del profilo, al massimo di 10 punti per voce. Motivo: ogni giornata rende il mercante un po' diverso. Lo stesso seme dà le stesse statistiche, quindi il confronto con il modello di partenza resta alla pari.
- **Origine dei bisogni.** Il primo nasce dal fatto del giorno, gli altri anche dal tempo e dagli hobby; al massimo due dalla stessa pista e due tra le merci che il mercante tratta di solito. Motivo: il cliente può scoprirli ascoltando ciò che il mercante racconta.
- **Primo cliente.** Esperto di una categoria a sorte (20–30) e poco delle altre (0–10), con 3–6 oggetti; cerca un esemplare che vale almeno 50 monete. Può avere per caso un oggetto che serve al mercante: succede in circa metà delle partite. Gli otto profili arrivano con il cliente simulato.
- **Nessun tipo ripetuto.** Né sul banco né tra banco e inventario, così ogni oggetto si indica con il suo nome. Se i bisogni tolgono tipi dalle categorie del mercante il banco si accorcia, e la quota di merce sua resta circa 6 su 10.
- **Da hobby a pista.** La classe `Hobby` è diventata `Pista`: hobby, fatti personali e tempo hanno la stessa forma, una descrizione e gli oggetti collegati.
