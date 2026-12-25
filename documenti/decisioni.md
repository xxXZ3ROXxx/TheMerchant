# Decisioni

Le scelte fatte durante la scrittura del codice, con data e motivo (RNF-16), dalla più vecchia alla più recente. Quelle precedenti stanno nei requisiti e nei diagrammi UML.

## 2026-12-20 — Impostazione del codice

- **Prima una versione ridotta.** Funziona dall'inizio alla fine con una città, nessun evento, pochi oggetti e offerte semplici, ma ha già scheda, controllore, registro e trattativa nel terminale. Poi vengono il mondo completo e la pagina web, per ultimi gli esperimenti e la valutazione. Motivo: i problemi del turno si vedono presto, su un caso semplice.
- **Dal diagramma delle classi al codice.** Le classi che tengono dati diventano classi Python; quelle che fanno solo calcoli o coordinano il turno (Economia, GestoreTurno, CostruttoreRichiesta, Controllore) diventano moduli di funzioni, con i nomi in snake_case. Motivo: è la forma abituale in Python; la corrispondenza tra classi e moduli è descritta nella relazione.
- **Convenzioni di scrittura.** Docstring sotto ogni funzione e classe, nomi italiani dal glossario, annotazioni di tipo nel codice di `src`; il resto in `stile.md`. Motivo: una regola sola per tutti i file.
- **Prove senza chiamare il modello.** Le prove automatiche usano risposte finte salvate in file, al posto delle chiamate a Mistral. Motivo: nessuna spesa e prove ripetibili. Le prove con i modelli veri hanno programmi a parte, che si lanciano a mano.
- **Strumenti di sviluppo.** pytest per le prove e Ruff per formattazione e controllo, con le versioni fissate in `uv.lock`, così ogni computer usa le stesse.
- **Appunti personali.** Nella cartella `appunti/`, esclusa da Git: restano sul computer di chi li scrive e Ruff non li controlla.

## 2026-12-20 — Mondo ed economia

- **Catalogo.** 42 tipi in 8 categorie, come chiede RF-1.1. Stanno in `dati/mondo.json`, che si può cambiare senza toccare il codice.
- **Prezzi per 10 e monete per difetto.** I prezzi base pensati all'inizio sono moltiplicati per 10 e ogni valore in monete si arrotonda per difetto a un intero. Motivo: la moneta è inventata, e con i prezzi per 10 anche l'oggetto meno prezioso, un otre d'acqua malandato a Porto Salino, vale 2 monete invece di 0,24; i conti restano in numeri interi, più facili da leggere per il modello e per chi tratta. Con un fattore 100 i prezzi più alti avrebbero superato le 30.000 monete senza un vantaggio.
- **Eventi con più effetti.** Ogni evento ha un elenco di fattori, per categoria o per singolo oggetto: la siccità tocca otre e viveri, le voci di guerra armi e caccia con fattori diversi, la nave di spezie pepe e zafferano. Motivo: il diagramma delle classi dava a un evento una sola categoria, ma con eventi a effetto singolo sarebbero diventati 7 invece dei 5 dei requisiti.
- **Intervallo di manifattura con estremi interi.** Come la scala della manifattura; arrotondare gli estremi non lascia mai fuori la manifattura vera, che è intera.
- **Controllo del file del mondo con Pydantic.** Il file si modifica a mano: un errore, come una categoria scritta male, ferma il programma con un messaggio che indica il campo.

## 2026-12-21 — Mercante e statistiche

- **Il mercante è Ottone.** Esperto di minerali e di casa e viaggio, appassionato di ippica, con avidità 70, furbizia 60, permalosità 80, arroganza 40 e onestà 50. Motivo: su questo profilo si basano i casi d'esempio delle prove. Ha il banco a Crocevia e segue le fiere delle altre due città, quindi può trattare in tutte e tre.
- **Modo di parlare a parte nel profilo.** La battuta di congedo del rifiuto imposto riceve solo il modo di parlare del mercante (RF-4.5), quindi `come_parla` è un campo separato dall'identità.
- **Hobby con gli oggetti collegati.** Ogni hobby elenca gli oggetti del catalogo che gli servono. Gli hobby sono una delle fonti dei bisogni; l'altra sono i fatti della giornata, come un regalo per la moglie o un ingrediente per una festa.
- **Variazioni delle statistiche.** Più variazioni della stessa statistica in un turno si sommano, e il totale si limita a 30 punti (RF-5.2); poi il valore resta tra 0 e 100.
- **Due uscite nello stesso turno.** Se la pazienza arriva a 0 e la fretta a 100 insieme, il mercante caccia il cliente. Motivo: la pazienza persa dice di più sul comportamento del mercante ed è l'uscita da misurare.

## 2026-12-21 — Scenario ridotto

- **Un solo mercante per ora.** Lo scenario riceve il mercante come argomento; gli altri due, uno per città, arrivano con il mondo completo. Motivo: istruzioni e controllore si mettono a punto su un personaggio, e per aggiungerne un altro basta il suo file.
- **Il cliente vede la stima in monete.** È un intervallo calcolato come per il mercante, per il cliente simulato e per una persona. Motivo: nessuno deve fare conti a mente, e un cliente inesperto, che vede un intervallo largo, si può ancora ingannare.
- **Budget dal 55 al 145% del valore dell'oggetto cercato.** La prima versione era 55–90%. Con quel tetto il cliente pagava sempre meno del valore, e il mercante non poteva mai guadagnare vendendo in sole monete l'oggetto cercato. Con un intervallo centrato sul valore può farlo in circa metà delle partite. Il minimo del 55% sta sopra la soglia del mercante, che a Crocevia è al massimo metà del valore. Da rivedere con le altre città e con i pacchetti, che costano più di un oggetto solo.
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
- **`chat.complete` al posto di `chat.parse`.** Davanti a una scheda scritta male `chat.parse` solleva un errore e perde testo e token, già pagati e necessari al registro.
- **Le note del codice fuori dallo schema.** Pydantic copia le docstring delle classi nello schema mandato al modello. Si tolgono: il mercante avrebbe letto, per esempio, che le truffe si contano.
- **Errori di Mistral.** Quelli passeggeri si ripetono fino a 5 volte, con attese di 1, 2, 4 e 8 secondi; una richiesta scaduta una volta sola, perché può essere stata pagata; crediti finiti, chiave sbagliata e simili fermano subito. Non contano tra i tre tentativi del mercante. Se il guasto arriva durante il rifiuto imposto, la trattativa si chiude con la frase di riserva (RNF-10).
- **Il mercante resta GLM-5.3.** In 10 chiamate per modello, con istruzioni ridotte: GLM-5.3 ha rispettato la forma 10 volte su 10, con 422 token in uscita, 3,3 secondi e 0,0038 dollari a risposta; Large 4 9 volte su 10, con 2.222 token, 22,7 secondi e 0,0065 dollari; 5 Flash 10 volte su 10, con 812 token, 6,4 secondi e 0,0010 dollari. Large 4 ha prezzi dimezzati ma ragiona molto di più, e alla fine costa di più. Chi interpreta meglio il mercante si valuta con le istruzioni complete.
- **Ordine dei campi.** GLM-5.3 li ha scritti nell'ordine della scheda in 10 risposte su 10, con la battuta per ultima. Si è controllato sul testo della risposta, perché la documentazione di Mistral non lo garantisce.
- **`httpx2` tra le librerie.** Era già installata con `mistralai`; ora è dichiarata, perché il codice la usa per riconoscere gli errori di rete.

## 2026-12-23 — Istruzioni e richiesta

- **Gli appunti del mercante.** A ogni turno il mercante scrive nella scheda un appunto per sé: che cosa ha capito e come sta andando. È l'undicesimo campo; i requisiti ne prevedevano dieci. Motivo: ogni chiamata al modello parte da zero, e chi legge la conversazione dieci turni dopo può non riconoscere più una bugia già scoperta. Con l'appunto il giudizio passa da una chiamata all'altra, e le vecchie battute si rileggono solo se servono.
- **Gli appunti non si possono cancellare.** Il modello scrive solo la nota nuova; l'elenco si ricava dalle schede salvate. L'alternativa era fargli riscrivere tutto l'elenco e confrontarlo con quello di prima: più token in uscita e un controllo in più, con lo stesso risultato.
- **Appunto solo quando serve.** All'inizio era chiesto a ogni turno: nelle prove il mercante lo ha scritto 50 volte su 50, spesso ripetendo prezzi che ritrova comunque nella richiesta. Ora può lasciarlo vuoto; resta d'obbligo in sette casi: una bugia scoperta, un insulto, una promessa, un imbroglio, il cliente che svela qualcosa di sé, il mercante che lascia capire che cosa gli serve, un'idea cambiata su un appunto vecchio. Gli ultimi tre vengono dalla rilettura delle prove: un mercante aveva detto «mi serve» senza annotarlo. L'appunto si scrive prima della battuta, quindi ciò che sfugge senza volerlo si annota al turno dopo. Motivo: con meno note le cose importanti si trovano. Non ancora provato con i modelli.
- **Tutta la conversazione nella richiesta.** I requisiti chiedono gli ultimi scambi (RF-3.1): qui ci sono tutti. Nelle prove ogni turno aggiunge circa 150 token, appunti compresi, e una trattativa ha al massimo 30 turni. Siccome la conversazione si allunga solo in fondo, quasi tutta si riprende dalla cache.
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

## 2026-12-25 — Controllore e turno

- **Si corregge con il codice, quando si può.** I requisiti chiedono di rifare il turno per ogni oggetto o numero fuori dalle graffe (RF-4.3). Nei 40 turni di prova con GLM-5.3 sarebbero stati 23. Ora il codice mette le graffe da solo, se la frase letta dal cliente resta identica, e conta l'errore. Il turno si rifà solo se il cliente leggerebbe un prezzo sbagliato o se manca un dato: sulle stesse risposte, 3 turni su 40.
- **L'offerta vera sotto la battuta.** La scrive il codice dalla scheda, per esempio «Offerta: la tenda per 320 monete». Se la scheda non contiene un'offerta si legge «Nessuna offerta nuova», seguito da quella di prima se vale ancora: «resta la tenda per 850 monete». Motivo: il cliente deve sapere che cosa accetta, qualunque cosa dica la battuta. In una prova il mercante, rifiutando, ha detto «con quella somma ti do la lanterna» senza offrirla davvero.
- **Oggetti nominati per modo di dire.** Mentre offre la tenda, il mercante può dire «la vuoi per il prezzo di una lanterna»: il turno non si rifà. Motivo: è successo 7 volte su 359 schede e in nessuna cercava di vendere altro; il cliente legge comunque l'offerta vera. Nel congedo invece si nominano solo gli oggetti della trattativa (RF-4.6).
- **Prezzi a mano.** Una somma scritta fuori dalle graffe si conta sempre come errore. Passa se è uguale a una di quelle sul tavolo o a un'offerta passata del cliente, altrimenti il turno si rifà.
- **Il prezzo di prima.** `{prezzo_di_prima}` è la somma dell'offerta precedente del mercante. Motivo: senza, scriveva «da {prezzo} scendo a {prezzo}» e il cliente leggeva due volte lo stesso prezzo.
- **Accettare senza cambiare.** Se il mercante accetta con un'offerta diversa da quella del cliente, l'errore si salva e il turno si rifà, per vedere se voleva davvero accettare. Il codice può anche correggere da solo e far valere l'offerta del cliente (`correggi_accordi`): per ora è spento. In 24 accettazioni ce n'è stata una sbagliata, e il mercante voleva davvero accettare; si decide quando i casi saranno almeno 5. La correzione non scavalca la soglia.
- **Che cosa si può chiedere al cliente.** Solo oggetti che ha nominato o offerto, e che possiede. Il messaggio d'errore è lo stesso nei due casi. Motivo: con messaggi diversi il mercante scoprirebbe l'inventario del cliente provando a caso.
- **Uscite solo quando sono dovute.** Il mercante caccia o rimanda quando la pazienza arriva a 0 o la fretta a 100, e allora deve farlo. Motivo: nelle prime prove due modelli su tre cacciavano il cliente al primo insulto.
- **Trentesimo turno.** La richiesta contiene l'ordine di chiudere, e il mercante può solo accettare o rimandare. Motivo: la chiusura resta una sua battuta, e si misura quante volte obbedisce subito. Se dopo tre tentativi non chiude, si applica il rifiuto imposto.
- **Statistiche oltre i 30 punti.** Si tagliano senza rifare il turno, e il taglio si conta.
- **Ogni scheda scartata si salva.** Nell'archivio, accanto alla chiamata, ci sono la regola violata e le correzioni. La chiamata contiene già tutta la situazione di quel momento, quindi si può rigiocare.
- **Appunto dimenticato.** Dopo una bugia scoperta o un suo imbroglio, se il mercante non annota niente l'appunto lo scrive il codice, con ciò che è già nella scheda. Motivo: la memoria non si perde e non si paga un nuovo tentativo.
- **Promemoria in fondo alla richiesta.** Ripete la regola delle graffe con i nomi degli oggetti di cui si parla. Motivo: il modello se ne dimenticava proprio per quelli appena nominati. Il confronto alla pari non dimostra che riduca i nomi a mano (32 turni su 120 contro 28 su 84); sembra ridurre i prezzi (3 su 120 contro 9 su 84). Resta perché costa pochi token.
- **Gli oggetti già offerti restano in vista.** La richiesta mostra la stima di tutti gli oggetti che il cliente ha messo sul tavolo, anche in un'offerta passata. Motivo: nelle prove il mercante continuava a chiedere una sella senza più vedere quanto la stimava.
- **Frase di riserva nel profilo.** Ogni mercante ha la sua (RNF-15). Si usa quando il congedo del modello non passa i controlli o non arriva.

## 2026-12-25 — Archivio su più computer

- **Raccolte uguali su tutti i computer.** Dopo ogni prova, e con `mostra_prove.py --sincronizza`, ogni computer riceve anche le raccolte degli altri. Prima un computer che non aveva mai lanciato una prova non poteva scrivere le conclusioni di quelle altrui: mancava la cartella, e il programma si fermava prima di aggiornare l'indice.
- **Più prove insieme.** Due programmi possono finire nello stesso momento senza rovinarsi le copie: ognuno usa un nome provvisorio suo, e una copia rimasta a metà si completa.
- **Prove mirate.** `prova_regole.py` ripete molte volte situazioni rare, come il trentesimo turno o un errore da correggere. Motivo: nelle trattative normali capitano troppo poco per contarle.
- **Una prova in corso non si copia.** Arriva nella cartella condivisa solo quando è finita, altrimenti gli altri ne vedrebbero una metà.

## 2026-12-25 — Registro e trattative intere

- **Un file per trattativa.** La prima riga è la situazione di partenza, poi una riga per turno, l'ultima dice come è finita (RF-6.1). Sta nella cartella della raccolta, accanto alle chiamate, e la segue nella cartella condivisa.
- **La richiesta non si copia.** RF-6.2 la vuole nel registro: qui ogni turno ha i numeri delle sue chiamate, e da lì si risale al testo esatto. Motivo: l'archivio salva già ogni chiamata per intero, circa 6.000 caratteri; una seconda copia raddoppierebbe tutto e potrebbe diventare diversa dalla prima.
- **Lo scenario c'è intero, segreti compresi.** Non basta il seme: se cambia il codice, lo stesso seme dà un altro scenario.
- **Una trattativa interrotta si riprende.** Si ricostruisce dal file, senza chiamate, e il mercante riceve la stessa richiesta che avrebbe ricevuto senza fermarsi. Un turno scritto a metà si rigioca. Il piano era cancellarla e rifarla, ma quelle risposte sono già pagate.
- **Quando non si riprende.** Se sono cambiate le istruzioni o il modello, perché non si saprebbe più quale mercante si sta misurando, e su un computer diverso da quello che l'ha cominciata. Non si cancella: resta senza l'ultima riga, è segnata come interrotta e non conta nei risultati.
- **Un turno per volta.** Mentre un programma gioca, un file accanto al registro impedisce a un altro di giocare la stessa trattativa.
- **Che cosa può offrire il cliente.** Solo oggetti che ha, in cambio di oggetti del banco, e monete fino al suo budget; vale anche quando accetta. Se sbaglia lo dice il programma, il turno non parte e il mercante non lo sa. A parole può dire tutto. Motivo: senza limite una persona comprerebbe tutto, e i guadagni non direbbero più niente.
- **Il cliente può chiudere.** Dicendo di sì all'ultima offerta o andandosene: la trattativa finisce subito, senza un'altra battuta, come nel diagramma di sequenza.
- **Due guadagni.** Quello vero usa i valori di mercato e dice chi ha vinto. Quello creduto usa le stime del mercante, è un intervallo e conta quanto gli serve ciò che riceve: dice se ha perso sapendolo o perché aveva stimato male. Vendendo il 5% sopra la metà della sua stima, in 66 scenari su 400 il mercante ci perde.
- **Rilettura.** `rivedi.py` elenca le trattative con esito e guadagni e ne mostra il dialogo com'è stato letto dal cliente; ragionamento, statistiche, segreti e schede scartate compaiono solo a richiesta.
- **Un altro modello come cliente.** Nelle prime trattative intere il cliente è interpretato da un modello linguistico diverso dal mercante, che vede solo ciò che vede un cliente. Motivo: un cliente a regole parla sempre allo stesso modo, e se il mercante si ripetesse non si saprebbe di chi è la colpa. Queste trattative servono solo alle prove e non vanno in un addestramento.
- **Una raccolta per trattativa, una spesa per tutte.** Così più clienti giocano insieme senza scrivere negli stessi file. Prima di ogni turno si sommano la spesa di tutte e il caso peggiore dei turni già cominciati: il tetto non si supera nemmeno se ogni risposta è lunga quanto il massimo.
- **Le somme già dette si possono citare.** Una somma scritta a mano passa se l'ha già detta una delle due parti, in un'offerta o a parole; una mai sentita fa ancora rifare il turno, perché può sembrare un'offerta. Prima passavano solo le offerte sul tavolo e quelle passate del cliente. Motivo: nelle prime quattro trattative intere 4 schede scartate su 6 citavano soltanto il cliente o un prezzo precedente («quello da 350 sarà oro tirato»), e due di fila avevano portato il mercante a un passo dal rifiuto imposto.
- **I difetti di stile si misurano, non si vietano.** Una volta su 25 il mercante ha detto «da 1600 monete scendo a 1800». Il turno non si rifà: l'errore resta e `osserva.py` ne conta la frequenza, insieme a rincari, ultime offerte non mantenute e frasi ripetute. Motivo: prima si studia come si comporta; troppe regole gli toglierebbero naturalezza.
- **Indicazioni sulla qualità, non frasi pronte.** In 7 turni su 25 tornava la costruzione «da un prezzo a un altro»: era l'esempio scritto nelle istruzioni per citare il prezzo precedente. L'esempio è stato tolto; al suo posto c'è un'indicazione generale sulla varietà delle battute.

## 2026-12-25 — Istruzioni rilette

Le istruzioni sono state rilette per intero dopo il controllore e il registro, perché alcune parti descrivevano un sistema che nel frattempo era cambiato. Ogni modifica è stata provata sulle situazioni delle prime trattative intere e con le prove mirate; quelle che peggioravano qualcosa sono state tolte.

- **Il cliente legge anche l'offerta.** Le istruzioni dicevano che legge solo la battuta. Ora il mercante sa che sotto compare la sua offerta e che un'offerta fatta solo a voce non vale.
- **Rileggere per non ripetersi.** Si chiedeva di non ripetere le frasi ma anche di rileggere la conversazione solo se serviva. Ora serve a rispondere a tono e a non ripetersi.
- **Un parere non è una bugia.** «Sta lì a prendere polvere» finiva tra le affermazioni false, e da lì negli appunti. Il giudizio resta interno, quindi è onesto anche quando la battuta non lo è; è falso solo ciò che contraddice dati, conversazione o appunti.
- **Le due somme spiegate.** `{prezzo}` è quanto chiede adesso, `{prezzo_di_prima}` quanto chiedeva prima. Senza la frase d'esempio una volta li ha invertiti: ora il codice li rimette in ordine in «da … a …».
- **Vicino al limite il conto lo fa il codice.** Quando pazienza o fretta possono arrivare al limite nel turno, la richiesta dice quanti punti mancano. Le uscite dovute giuste al primo tentativo passano da 10 su 20 a 9 su 10.
- **Plurali.** Nei dati si vede «gli ami»: dal nome «Ami (scatola)» il mercante lo credeva singolare.
- **Un altro oggetto nel terzo esempio.** Era l'ambra, un «sasso giallo»: un «cerchietto giallo», cioè il bracciale, veniva scambiato per ambra.
- **Modi di dire che si capiscono al volo.** Il profilo chiedeva modi di dire di campagna e le istruzioni di non ripeterli: per variare il mercante li inventava («non latta del tuo paiolo», «quattro chicchi e una fava»). Ora usa parole di tutti i giorni e solo modi di dire che conoscono tutti. Lette alla cieca sulle stesse situazioni, le battute poco chiare passano da 17 su 25 a 5 su 22.
- **Ironia quando c'è spazio.** Un'offerta troppo bassa, una frottola, una provocazione o una scena buffa la permettono, chiunque sia il cliente; se non viene naturale, il mercante risponde in modo semplice. Due versioni precedenti sono state scartate: quella che chiedeva sempre di rigirare le parole del cliente era ironica anche dove non c'era spazio, 4 volte su 10, e quella che aspettava uno spunto del cliente 6 su 22; con le istruzioni di partenza 0 su 11. Le battute forzate erano quasi tutte paragoni tirati («basso come i conigli»), e le istruzioni ora lo dicono. Con il testo scelto l'ironia compare in 16 battute su 21 dove c'è spazio e in 3 su 16 dove non c'è; quelle forzate sono 3 su 37.
- **Temperatura lasciata a 1,0.** Con 0,7 e le stesse istruzioni le battute poco chiare sono 6 su 22: nessuna differenza. Si può cambiare in `ClientModelli` e in `prova_regole.py --temperatura`.
- **Segnaposto storpiati.** `{preizzo}` o `{prezzo_di_primo}` arrivavano al cliente come parole senza senso, 5 volte su 780 schede. Il codice riconosce il segnaposto più vicino e lo mette al suo posto.
- **Congedo lasciato com'era.** Una versione che spiegava meglio l'articolo ha dato meno congedi usabili, 15 su 20 contro 18.
- **`prova_regole.py riprese`.** Rigioca ogni turno delle trattative salvate con lo stesso messaggio del cliente, per confrontare due versioni delle istruzioni sulle stesse situazioni.
