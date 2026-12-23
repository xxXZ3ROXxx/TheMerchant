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

## 2026-12-23 — Scheda e modello

- **Affermazioni con il giudizio.** Ogni affermazione del cliente ha la frase, un giudizio (vero, falso o non verificabile) e il motivo. Motivo: così si contano le bugie riconosciute. Nel diagramma delle classi erano testi semplici.
- **Valore dichiarato a parte.** Quando il mercante dice a voce quanto vale un oggetto, la scheda riporta oggetto e monete. Motivo: una truffa è un valore dichiarato sopra il massimo della sua stima, e il codice la conta da lì senza leggere la battuta, che resta libera. Se il modello non riempie il campo, quella truffa non si conta.
- **Temperatura predefinita.** Non si imposta: vale quella di Mistral, che il 23 dicembre era 1,0 per GLM-5.3, Large 4 e 5 Flash. Motivo: non ci sono ancora dati per scegliere un valore migliore. Va ricontrollata prima degli esperimenti, perché i due mercanti del confronto devono usare la stessa.
- **Ragionamento «low» sempre scritto.** Motivo: quando manca, ogni modello usa il suo livello, e Large 4 parte da «high», che scrive più token.
- **`chat.complete` al posto di `chat.parse`.** La scaletta indicava `chat.parse`, che davanti a una scheda scritta male solleva un errore e perde testo e token, già pagati e necessari al registro.
- **Le note del codice fuori dallo schema.** Pydantic copia le docstring delle classi nello schema mandato al modello. Si tolgono: il mercante avrebbe letto, per esempio, che le truffe si contano.
- **Errori di Mistral.** Quelli passeggeri si ripetono fino a 5 volte, con attese di 1, 2, 4 e 8 secondi; una richiesta scaduta una volta sola, perché può essere stata pagata; crediti finiti, chiave sbagliata e simili fermano subito. Non contano tra i tre tentativi del mercante. Se il guasto arriva durante il rifiuto imposto, la trattativa si chiude con la frase di riserva (RNF-10).
- **Il mercante resta GLM-5.3.** In 10 chiamate per modello, con istruzioni ridotte: GLM-5.3 ha rispettato la forma 10 volte su 10, con 422 token in uscita, 3,3 secondi e 0,0038 dollari a risposta; Large 4 9 volte su 10, con 2.222 token, 22,7 secondi e 0,0065 dollari; 5 Flash 10 volte su 10, con 812 token, 6,4 secondi e 0,0010 dollari. Large 4 ha prezzi dimezzati ma ragiona molto di più, e alla fine costa di più. Chi interpreta meglio il mercante si valuta con le istruzioni complete.
- **Ordine dei campi.** GLM-5.3 li ha scritti nell'ordine della scheda in 10 risposte su 10, con la battuta per ultima. Si è controllato sul testo della risposta, perché la documentazione di Mistral non lo garantisce.
- **`httpx2` tra le librerie.** Era già installata con `mistralai`; ora è dichiarata, perché il codice la usa per riconoscere gli errori di rete.

## 2026-12-23 — Istruzioni e richiesta

- **Gli appunti del mercante.** A ogni turno il mercante scrive nella scheda un appunto per sé: che cosa ha capito e come sta andando. È l'undicesimo campo; i requisiti ne prevedevano dieci. Motivo: ogni chiamata al modello parte da zero, e chi legge la conversazione dieci turni dopo può non riconoscere più una bugia già scoperta. Con l'appunto il giudizio passa da una chiamata all'altra, e le vecchie battute si rileggono solo se servono.
- **Gli appunti non si possono cancellare.** Il modello scrive solo la nota nuova; l'elenco si ricava dalle schede salvate. L'alternativa era fargli riscrivere tutto l'elenco e confrontarlo con quello di prima: più token in uscita e un controllo in più, con lo stesso risultato.
- **Appunto solo quando serve.** All'inizio era chiesto a ogni turno: nelle prove il mercante lo ha scritto 50 volte su 50, spesso ripetendo prezzi che ritrova comunque nella richiesta. Ora può lasciarlo vuoto; resta d'obbligo in sette casi: una bugia scoperta, un insulto, una promessa, un imbroglio, il cliente che svela qualcosa di sé, il mercante che lascia capire che cosa gli serve, un'idea cambiata su un appunto vecchio. Gli ultimi tre vengono dalla rilettura delle prove: un mercante aveva detto «mi serve» senza annotarlo. L'appunto si scrive prima della battuta, quindi ciò che sfugge senza volerlo si annota al turno dopo. Motivo: con meno note le cose importanti si trovano. Non ancora provato con i modelli.
- **Tutta la conversazione nella richiesta.** La scaletta indicava gli ultimi 8–10 scambi. Nelle prove ogni turno aggiunge circa 150 token, appunti compresi, e una trattativa ha al massimo 30 turni. Siccome la conversazione si allunga solo in fondo, quasi tutta si riprende dalla cache.
- **Oggetti tra graffe anche fuori dall'offerta.** `{lanterna}` vale per ogni oggetto del catalogo e `{valore_lanterna}` per il valore dichiarato nella scheda. Motivo: i segnaposto dei requisiti funzionano solo dentro un'offerta, ma il mercante parla di merce anche quando non offre. Se il cliente nomina un oggetto che non è sul banco, la richiesta ne dà il nome in codice.
- **Nessun tetto alle truffe.** Quanto esagera un valore lo sceglie il modello, e si misura confrontandolo con la sua stima. Un tetto avrebbe misurato la nostra regola. Il budget del cliente invece resta, perché fa parte della situazione.
- **Una scala per le statistiche.** `regole.md` dice quanti punti pesa di solito ogni gesto del cliente. Motivo: senza una scala, nelle prove della scheda, un insulto toglieva 3 punti di pazienza su 70. Resta una guida: decide il mercante.
- **L'indizio sui bisogni è un permesso.** Con fiducia almeno 60 il mercante può lasciarlo se il discorso ci porta, ma non è mai tenuto a farlo.
- **Tratti a parole.** Ogni tratto del profilo ha tre frasi, per valori bassi, medi e alti: cambiando un numero nel file cambia il carattere, senza toccare il codice.
- **Etichetta della cache dal testo.** Si ricava dalle istruzioni con un'impronta, invece del numero di versione scritto a mano: non si può dimenticare di cambiarla, e nel registro dice quale versione ha prodotto una risposta.
- **Il mercante resta GLM-5.3.** In 10 turni con gli stessi messaggi 5 Flash costa un terzo (0,0011 dollari a turno contro 0,0035) e usa meglio le graffe, ma impiega 7,4 secondi contro 2, ripete spesso la stessa struttura di frase e ha detto al cliente che la sella gli serviva. È un'alternativa da riprovare nella prova pilota.

## 2026-12-23 — Archivio delle prove

- **Si salva tutto.** Ogni chiamata a un modello finisce nell'archivio con richiesta, risposta, ragionamento interno, token, tempi, costo e invii falliti, anche quando la risposta è sbagliata o non arriva. Motivo: sono dati pagati, servono all'analisi e a capire come rendere il sistema più economico.
- **Il salvataggio è nel client, non nei programmi di prova.** Un client vero senza una raccolta non parte: così nessun programma nuovo può dimenticarsene.
- **Prima il perché.** Una raccolta comincia solo con titolo, temi, motivo e domanda. Che cosa si è trovato si scrive dopo aver letto le risposte: è l'unica parte che il codice non può ricavare, e finché manca l'indice lo segnala.
- **Contesto e risposte in due file.** `contesto.json` ha motivo, conclusioni e numeri; `risposte.jsonl` le chiamate. Per capire una prova basta il primo, e `INDICE.md` li mette tutti insieme.
- **Istruzioni salvate una volta.** Sono l'80% di ogni richiesta e uguali in tutta la prova: si salvano in un file con la loro impronta, e la richiesta si ricompone identica.
- **Nel repository solo i numeri.** `prove.md` ha medie e motivi, senza richieste e risposte, che restano fuori da Git (RNF-14). Le raccolte vanno in una cartella condivisa tra i due computer, il cui percorso sta in `registri/cartella_comune.txt`.
- **Due computer, una cartella.** Ogni raccolta ha un nome unico e non si riscrive; indice e tabella si ricavano sempre dalle raccolte di tutti. Se la cartella condivisa non si raggiunge la prova resta salva sul computer e arriva alla volta dopo.
- **Chi scrive i messaggi del cliente.** Ogni raccolta lo dichiara: copione, persona o cliente simulato. Solo le ultime due possono diventare dati di addestramento.
