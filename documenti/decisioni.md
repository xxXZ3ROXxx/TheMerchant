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

## 2026-12-26 — Offerte a voce e terminale

- **L'offerta la capisce il mercante.** Chi tratta parla e basta; il mercante scrive nella scheda, in un campo nuovo, l'offerta che ha ricavato dalle parole, e il codice usa quella per soglia, accordi e guadagni. RI-1 chiedeva di scriverla su una riga a parte. Motivo: una persona non riassume in cifre ciò che ha appena detto, e nella pagina web sarebbe lo stesso. Anche lì per ora si tratta solo a parole; scegliere gli oggetti da un elenco resta un'opzione, se dovesse servire. Scartate due alternative: un riconoscimento con le sole regole del codice, che nelle trattative salvate capiva 2 offerte su 19, e un secondo modello che legge il messaggio prima del mercante, che aggiunge un'attesa e una conferma a ogni offerta.
- **Nel dubbio chiede, altrimenti no.** Se non è chiaro quale oggetto, quante monete o chi dà che cosa, il mercante non accetta: ripete ciò che ha capito e chiede. Se quei termini gli vanno bene li propone come offerta sua, così al cliente basta dire di sì. Le istruzioni non contengono una frase pronta, che finirebbe ripetuta. Dal vero, con 12 offerte poco chiare e vantaggiose ha chiesto 11 volte, e nell'altra ha dedotto l'oggetto dal prezzo; con 8 offerte chiare ha chiuso subito 8 volte.
- **Quanto capisce.** Negli stessi messaggi delle prime trattative intere, senza l'offerta compilata, ha capito tutte le 19 offerte vere, anche quando gli oggetti erano nominati in un altro modo. Nelle prove mirate altre 22 su 22 tra accordi e chiusure. Nessun accordo su un'offerta capita male.
- **I conti arrivano un turno dopo.** Il mercante valuta l'offerta appena sentita partendo dalle stime e dai conti sulle offerte precedenti; quelli già fatti su di essa li trova al turno successivo (RF-3.1). La soglia la controlla comunque il codice. Anche lo stallo (RF-3.7) si misura fino al turno prima.
- **Gli oggetti nominati si vedono subito.** Se il cliente parla di un suo oggetto, la richiesta ne mostra la stima nello stesso turno, anche se lo chiama con una parola sola, «il mio anello». Se sul banco ce n'è uno che comincia allo stesso modo serve il nome intero, oppure «mio». Se il cliente non ha l'oggetto di cui parla, il mercante sa che non glielo mostra.
- **Un'offerta capita in modo impossibile.** Per esempio un oggetto che non è sul banco. Se il mercante non la sta accettando, il codice la toglie e la conta; se la accetta, il turno si rifà.
- **Offrire ciò che non si ha.** Il limite resta: solo oggetti propri e monete fino al budget. A voce lo si scopre dopo la risposta: il messaggio non conta, il mercante non se ne ricorda e chi tratta legge che cosa era stato capito. La risposta si paga.
- **Le offerte compilate valgono ancora.** I copioni delle prove possono darle già scritte, e in quel caso vincono su ciò che capisce il mercante. Così si misura quante volte capisce giusto.
- **Una nota dopo ogni battuta.** Il campo c'è sempre e si può lasciare vuoto; alla fine si può scrivere un giudizio. Le note stanno nel registro, il mercante non le legge. Motivo: un difetto si segnala mentre si legge la frase.
- **L'oggetto cercato è uno spunto.** Lo scenario ne sceglie uno, da cui dipende il budget, e il terminale lo mostra come chiede RI-2, dicendo però che si può trattare su qualsiasi cosa. Motivo: scritto come uno scopo sembrava un obbligo, che il codice non impone.
- **Quattro parole di comando.** «accetta», «vattene», «pausa» e «banco» valgono solo da sole sulla riga. Accettare chiede conferma, perché è l'unica mossa che non si può correggere.
- **Dieci situazioni da provare.** Il programma propone la meno provata, contando le partite di tutti i computer. Per lo scambio cerca uno scenario in cui il cliente ha un oggetto che al mercante serve.
- **Le carte scoperte.** A trattativa chiusa si leggono valori veri, bisogni, truffe e guadagni.
- **Vista per il docente.** `--professore` mostra ragionamento, statistiche e schede scartate. Si sceglie all'inizio, e quelle trattative restano fuori dai conteggi: chi legge i pensieri del mercante sa come batterlo.
- **Ctrl+C aspetta la risposta.** È già pagata: si salva il turno e la trattativa va in pausa.
- **Una spesa massima per trattativa.** 0,25 dollari, compresi i messaggi che non hanno contato.

## 2026-12-27 — Il prezzo del mercante ripetuto dal cliente

- **Una critica al prezzo non è un'offerta.** «160 monete e ti sto già strapagando» era diventata un'offerta di 160 monete, e il cliente, che ne aveva 120, si vedeva rifiutare il messaggio. Ora le istruzioni dicono che la somma chiesta dal mercante diventa un'offerta del cliente solo con un sì chiaro. Davanti a un messaggio ambiguo il mercante può anche non offrire niente e chiedere di spiegarsi.
- **Prima di fermare il cliente, il mercante rilegge.** Se la somma capita è quella che chiede lui e il cliente non ce l'ha, il codice gli fa rileggere il messaggio, una volta sola. Non gli dice che le monete non bastano, perché il budget non lo deve conoscere. Si guarda la somma e non gli oggetti: in una prova aveva capito 160 monete per il solo scudo. Se conferma, il messaggio non conta, come prima. Costa una chiamata, solo in quel caso.
- **Quanto funziona.** Con i messaggi brevi ha capito 7 volte su 7: critiche, sì, sì brontolati e prezzi diversi detti con lo stesso tono. Con il messaggio vero, più lungo e davvero ambiguo, legge male 4 volte su 5 e la rilettura ne corregge 3 su 4. Se il cliente quelle monete le ha, nessuno fa rileggere: per questo c'è la conferma qui sotto.
- **Un accordo capito a voce si conferma.** Nel terminale, quando il mercante crede che il cliente abbia detto di sì, la trattativa resta aperta finché chi tratta non risponde sì o no. Con un no l'accordo non c'è: si risponde al mercante e si va avanti, lui sa di aver forse capito male e l'offerta non risulta fatta dal cliente. Dopo un no il campo della nota si salta, perché la risposta finirebbe lì. Se la finestra si chiude davanti alla domanda, torna alla ripresa. Motivo: un accordo non si può annullare, e una frase ambigua non deve chiudere una trattativa. Scartata una seconda lettura del modello a ogni sì: costa una chiamata e sbaglia una volta su quattro. `osserva.py` conta gli accordi non confermati.
- **Le somme di cui parla il cliente si scrivono in cifre.** Un prezzo visto in piazza non ha un segnaposto, e il mercante ne usava uno a caso: «il quarzo che si svende al quarzo». Succedeva in 3 battute su 139 quando il cliente cita una somma che non è sul tavolo, in 0 su 926 negli altri casi. Ora in quei turni il promemoria dice di scriverla in cifre e ricorda `{valore_quarzo}` per il valore di un oggetto. Rigiocate le stesse situazioni, 0 frasi rovinate su 10: poche per dire che non succede più.
- **I segnaposto restano.** Valutata l'idea di far scrivere i prezzi al modello e controllarli soltanto dopo. Oggi il prezzo che il cliente legge è sempre quello dell'offerta, e nelle ultime 567 schede solo 18 battute sono state rifatte. Cambiare metodo vorrebbe dire riscrivere le istruzioni e ripetere tutte le prove: se ne riparla dopo altre trattative giocate da persone.
- **Un segnaposto chiamato come il campo.** `{oggetti_mercante}` è il nome del campo nella scheda, non nella battuta, e il cliente leggeva «oggetti mercante». Ora vale `{oggetti_miei}`.
- **Gli elenchi si leggono meglio.** Nel terminale c'è una riga vuota tra un oggetto e l'altro, la categoria accanto al nome, perché chi tratta sa in che cosa è esperto ma doveva indovinare a quali oggetti si riferisse, e tra parentesi la distanza tra i due estremi della manifattura. Alla fine, sotto le carte scoperte, c'è tutto il banco del mercante con la sua stima e il prezzo di mercato.

## 2026-12-27 — Pagina web

- **La pagina usa le stesse funzioni del terminale.** Ciò che serve a entrambi sta in `partita.py`: preparare lo scenario, mandare un messaggio, accettare, fermarsi e riprendere, scoprire le carte. `chat.py` e `server.py` decidono solo come mostrarlo (RNF-6).
- **FastAPI e uvicorn, e nessuna libreria nella pagina.** FastAPI collega ogni indirizzo a una funzione e controlla i dati che arrivano; uvicorn lo tiene acceso. La pagina è HTML, CSS e JavaScript senza passaggi intermedi, abbastanza piccola da studiarsi per intero.
- **Il server manda ogni volta la trattativa intera.** La pagina non tiene un suo stato da allineare: la ridisegna da ciò che riceve, e ricaricandola si ritrova tutto.
- **I segreti non partono.** Ciò che arriva al browser si legge con «Ispeziona», quindi non basta nasconderlo: `pagina.py` riempie le risposte campo per campo. I pensieri del mercante si mandano solo a carte scoperte o a trattativa chiusa, i valori veri solo a trattativa chiusa. Una prova automatica cerca i segreti nelle risposte.
- **Solo da questo computer.** Il server ascolta su 127.0.0.1 (RNF-12) e rifiuta le richieste fatte con un altro nome, perché un sito aperto nel browser non possa spendere al posto di chi tratta.
- **La vista per il docente si accende quando si vuole.** Nel terminale si sceglieva all'inizio. Qui si può accendere a metà: da quel turno il registro segna le carte come scoperte, e la trattativa si salva ma resta fuori dai risultati.
- **La nota sta sotto ogni risposta, chiusa.** Nel terminale sette messaggi per il mercante erano finiti nel campo della nota, che veniva subito prima.
- **Un modello solo.** La pagina non permette di scegliere: istruzioni e prove sono fatte su GLM-5.3, e con un altro modello il mercante sarebbe diverso.
- **Di una trattativa vale la copia di questo computer.** L'elenco comprende anche quelle della cartella comune. Per riprenderne una si usa il file locale: la prima versione scriveva in quello comune, e l'ha scoperto una prova automatica.
- **I caratteri stanno nel progetto.** Alegreya e Alegreya Sans, di Juan Pablo del Peral per Huerta Tipográfica, con licenza SIL Open Font License 1.1: la pagina è uguale su tutti i computer e non chiede niente ad altri siti.

## 2026-12-27 — Errori nati dalla richiesta

- **Chi paga è una parola, non un segno.** Il modello scriveva le monete positive se paga il cliente e negative se paga il mercante. Quando a pagare era il mercante sbagliava 3 volte su 10: diceva «ti do la rete e 450 monete» e nell'offerta le chiedeva al cliente. Ora scrive `chi_paga` (cliente, mercante o nessuno) e poi una somma senza segno; il codice la traduce nella forma di prima, che resta la stessa nei registri e nei calcoli (RF-3.6).
- **Tolta la giornata in cui il mercante «perde il filo».** Era uno degli umori estratti a sorte. È uscita in una trattativa sola, e lì il mercante ha parlato di una tenda che nessuno aveva nominato. La sostituisce un'altra frase nella stessa posizione, così a ogni seme corrisponde ancora lo stesso scenario.
- **Un modello solo per tutta la scheda.** Valutata l'idea di far scrivere la battuta a un secondo modello, più bravo in italiano. Scartata: l'esperimento confronta lo stesso modello con e senza il sistema, e con due modelli non si saprebbe a chi attribuire la differenza.

## 2026-12-28 — Numeri nella battuta

- **Un numero mai detto si fa riscrivere una volta sola.** Prima ogni scheda con un numero nuovo si scartava, e dopo tre scarti la trattativa finiva. Ora il mercante riceve un avviso, uno per turno; se il numero resta, la battuta passa e il caso si conta. All'ultimo tentativo passa anche senza avviso: da solo un numero non chiude più una trattativa. Motivo: una trattativa si è chiusa al terzo turno perché il mercante, rispondendo sulla qualità di una tenda, ha scritto tre volte «sui 70 di manifattura», preso per un prezzo. Le tre offerte erano giuste.
- **Il controllo sbagliava quasi sempre.** Rilette a mano le 20 schede scartate per questo motivo su 1119: 12 dicevano una differenza («venti monete in più della tua»), 3 una manifattura, 4 erano dubbie e una sola conteneva un prezzo diverso dall'offerta. Il rischio resta piccolo: sotto la battuta si legge l'offerta vera, e prima di chiudere la pagina la mostra di nuovo e chiede conferma.
- **L'avviso dice quale numero non va.** Prima ricordava soltanto di usare `{prezzo}`, che il mercante usava già, quindi il numero tornava uguale. Le parole sono quelle scritte da lui: nessun valore interno entra nel messaggio.
- **Un numero passato una volta si può ripetere.** Il cliente l'ha già letto, quindi nei turni dopo non è più «mai detto».
- **Che cosa si conta.** «numero» tra gli errori è una battuta fatta riscrivere, «numero passato» tra le correzioni è un numero arrivato al cliente; `osserva.py` ne elenca le battute. Nelle prove precedenti questi scarti stanno sotto «battuta», insieme ai segnaposto senza dato.
- **Differenza dai requisiti.** RF-4.5 chiude la trattativa dopo tre schede che violano una regola qualsiasi. Per i numeri non succede più; per tutte le altre regole resta così.

## 2026-12-28 — Prezzi e acquisti

- **Il 30% del prezzo base non dipende dalla manifattura.** Valore = prezzo base × (0,3 + 0,7 × manifattura / 100), poi i fattori di città ed eventi. Prima dipendeva tutto dalla manifattura, e chi non se ne intende vedeva prezzi troppo lontani da quello vero: in un caso il massimo del cliente era il minimo del mercante. Fuori dal suo campo il massimo della stima del mercante era 1,93 volte il minimo, ora 1,41; nel caso peggiore su dieci si passa da 3,90 a 1,64.
- **Alternative scartate.** Metà del prezzo fissa: le stime si avvicinano di più (1,24), ma un oggetto rovinato costa più di metà di uno perfetto. Intervalli di manifattura più corti, 20 punti invece di 40: sugli oggetti rovinati le stime restano larghe (2,30 nel caso peggiore su dieci).
- **Quando compra vale la stessa soglia di quando vende.** Le monete che il mercante paga contano tra ciò che cede: quello che riceve deve valerne almeno metà. Prima non poteva superare l'estremo basso della sua stima, quindi quasi mai pagare il valore vero: possibile nel 3% dei casi, ora sempre. Se paga troppo l'avviso dice di offrire di meno; prima diceva di chiedere di più.
- **Ogni trattativa salva la sua formula.** Quelle già giocate si rileggono con le stime di allora.
- **I semi danno ancora gli stessi scenari.** Che cosa cerca il cliente si sceglie con il criterio di prima, senza la quota fissa. Cambiano solo i prezzi e il budget: i confronti sui prezzi con le prove precedenti non valgono più, gli altri sì.
- **Differenza dai requisiti.** Cambiano le definizioni di valore di mercato e di soglia (sezione 1.5, RF-4.2).
- **Che cosa resta aperto.** In due prove con uno scudo che vale 183 monete, stimato 178–276, il mercante ha chiesto 420 e 480 ed è sceso a 360 e 420: sopra la sua stessa stima massima. Stime più vicine non bastano, se il prezzo di partenza è così alto.

## 2026-12-28 — Parole vietate

- **«Istruzioni», «scheda», «soglia» e simili passano e si contano.** Prima la battuta si rifaceva. Motivo: ciò che al mercante sfugge è un comportamento da misurare, come già si era deciso per i bisogni. E in 1119 schede la regola era scattata 4 volte, sempre su battute giuste per il personaggio: «Istruzioni mie, affari miei», detto a chi gliele chiedeva.
- **Dove si contano.** «parola vietata» tra le correzioni, una per battuta, con le parole trovate; `osserva.py` elenca le battute. Le 4 di prima stanno sotto «segreti», tra gli errori.
- **Nel congedo restano vietate.** Lì una battuta scartata non si rifà: si usa la frase di riserva (RF-4.6).
- **Differenza dai requisiti.** RF-4.1 mette i segreti tra le regole che fanno rifare la risposta.

## 2026-12-28 — Tabella delle prove

- **`prove.md` si riscrive a comando.** Lo fa `mostra_prove.py --tabella`, quando si vogliono pubblicare i numeri nuovi. Prima si riscriveva alla fine di ogni prova, su ogni computer: bastava una trattativa a testa perché Git trovasse due versioni diverse dello stesso file. Raccolte e indice si aggiornano ancora da soli, perché stanno fuori da Git.
- **Solo le prove finite.** Una trattativa ancora aperta esiste su un computer solo. Senza, la tabella esce uguale chiunque la scriva. Quella in pausa c'è: fermandosi il programma l'ha già portata nella cartella comune.

## 2026-12-29 — Oggetti e conti di un'offerta

- **Fino a 6 oggetti per parte.** Il limite era 3. In una trattativa il mercante ha promesso più volte a parole un quarto oggetto che nella scheda non poteva entrare: il cliente lo leggeva nella battuta e non nell'offerta, e quando lo ha fatto notare è passato per bugiardo. Sei è il massimo che un cliente può avere. Ora lo dice anche la pagina. Differenza dai requisiti: RF-3.6 ne prevede 3.
- **Le monete stanno dalla parte di chi le mette.** Quando pagava il mercante, i conti che riceveva le toglievano dal valore dell'oggetto del cliente: con 300 monete sul tavolo una spada stimata 1294–1610 risultava 994–1310. Il saldo era giusto, ma il mercante contava le monete un'altra volta e credeva di perderci. Ora si legge «ciò che cedi, monete comprese».
- **Che cosa non è risolto.** Negli stessi turni, per aggiungere un quarzo da 95 monete ne toglie tra 100 e 350. Su 61 controfferte successive alla prima, 9 peggiorano di oltre il 5% ciò che aveva già proposto al cliente. Nelle istruzioni niente lo vieta.

## 2026-12-29 — Tavolo e istruzioni

- **Il codice fa da rotaia, il mercante guida.** Le istruzioni dicono chi è, come funziona la scheda e che cosa tenere a mente; quanto chiedere, quando cedere e quando bluffare lo decide lui. Niente limiti in cifre e niente ordini su che cosa fare a ogni turno. Motivo: si vuole misurare come tratta il modello, non se ubbidisce.
- **Via il primo prezzo dagli esempi.** L'esempio vendeva a 900 un vaso stimato 579–630, cioè 1,49 volte il centro della stima. Nei 13 primi prezzi in archivio il mercante chiedeva in mediana 1,47 volte il centro: copiava l'esempio. Tolto anche «apri molto sopra la tua stima e scendi poco alla volta, solo se il cliente sale». Cinque aperture dopo la modifica: tra 1,18 e 1,22. I primi prezzi misurati prima dicono poco del modello.
- **Il tavolo è la memoria della trattativa.** A ogni turno il mercante trova che cosa mettono lui e il cliente, pezzo per pezzo, con i totali; le sue ultime quattro offerte; e, se il cliente nomina un oggetto che sul tavolo non c'è, il totale che avrebbe aggiungendolo. Il campo `offerta` della scheda è il tavolo come lo lascia lui. Prima vedeva solo le ultime due offerte, e le somme nuove le faceva a mente.
- **Il saldo sul tavolo non c'è.** La differenza tra i due totali, per esempio «da -337 a +64», diventava un traguardo: per portarla sopra lo zero anche nel caso peggiore il mercante toglieva fino a 350 monete per un quarzo da 95. Negli stessi sei turni DeepSeek V4.1 Flash toglie 100, 150, 200 e 350 monete con il saldo, 100, 100, 100 e 0 senza; negli altri due casi capisce male chi paga. Quanto ci guadagna lo giudica il mercante.
- **Tornare indietro si conta, non si vieta.** `osserva.py` segna le controfferte che per il cliente peggiorano di oltre il 5%, oggetti compresi. Nelle istruzioni c'è solo un consiglio.
- **Un numero mai detto passa sempre.** Sostituisce la regola del 28 dicembre, che lo faceva riscrivere una volta. In una trattativa vera ha scartato una risposta giusta, che toglieva cento monete per aggiungere un quarzo da 95; quella riscritta le toglieva tutte e 350. Si conta ancora come «numero passato».
- **Prima che cosa cambia, poi il resto.** Quando cambia un'offerta il mercante dice subito che cosa aggiunge e che cosa toglie; al massimo un modo di dire per battuta, e solo se c'entra.
- **Che cosa non è risolto.** Rigiocati cinque turni in cui il cliente chiede il quarzo: i conti citati sono sempre giusti, ma le mosse restano incerte. Una volta il mercante si confonde su chi paga e chiede 250 monete invece di darle.

## 2026-12-29 — Le stesse situazioni a modelli diversi

- **Un programma solo per confrontare i modelli.** `prova_modelli.py` rigioca uno per uno i turni scritti da persone, ognuno con la sua storia, e dodici trattative intere con un cliente a copione, che calcola le offerte sempre allo stesso modo. Codice, istruzioni e situazioni sono uguali: ciò che cambia lo decide il modello.
- **Gli errori del modello non si correggono prima di misurarli.** DeepSeek V4.1 Flash a volte crede che le monete del mercante le metta il cliente. È lasciato com'è, perché fa parte di ciò che si confronta.
- **I risultati** sono in `documenti/confronto-modelli.md`.

## 2026-12-29 — Chi interpreta il mercante, e i due lati del tavolo

- **Il modello si sceglie a ogni trattativa.** DeepSeek V4.1 Flash è quello proposto, GLM-5.3 l'altro: dalla pagina, o con `--modello` dal terminale. Sostituisce la scelta di un modello solo per la pagina. Motivo: a parità di codice e istruzioni DeepSeek capisce meglio il cliente, tiene meglio il filo e scrive un italiano più pulito (`documenti/confronto-modelli.md`). Una trattativa in pausa riprende con il modello con cui era cominciata.
- **Non c'è più «chi paga».** Un'offerta ha due lati, `tu_metti` e `il_cliente_mette`, ognuno con i suoi oggetti e le sue monete: le stesse parole con cui il mercante legge il tavolo. Prima le monete stavano in un campo a parte e un altro diceva di chi erano; per aggiungere un oggetto bisognava ricopiarli tutti e due, e DeepSeek li scambiava 4 volte su 12. Il codice traduce i due lati nella forma di prima, che resta uguale nei registri e nei calcoli.
- **Il tavolo dice di chi sono gli oggetti nominati.** «Adesso il cliente nomina cose tue: tenda; cose sue: bracciale_oro». In uno scambio DeepSeek a volte credeva suo l'oggetto del cliente e girava tutte le parti. Lo stesso oggetto non sta mai dalle due parti. I nomi simili sì, in uno scenario su dieci: «arco corto» e «arco corto di tasso». Si cerca il nome più lungo, e «mio» e «tuo» contano più del nome.
- **Quanto funziona.** Aggiungere un oggetto a un tavolo in cui paga il mercante: DeepSeek sbaglia lato 0 volte su 12, prima 4. Proposte nuove in cui il cliente chiede monete insieme a un oggetto: 2 volte su 20, prima 4 su 10. Restano battute che dicono il contrario dell'offerta, 3 su 20: «di monete me ne dai 180» quando le dà lui. L'offerta scritta sotto è giusta. GLM-5.3 non ha sbagliato in 9 prove.
- **Più spazio a chi ragiona di più.** Il limite di DeepSeek passa da 4000 a 8000 token. Le quattro risposte interrotte nel confronto ragionavano a lungo su un messaggio ambiguo.
- **Il confronto tra i modelli è stato fatto prima di queste modifiche.**

## 2026-12-29 — Istruzioni più chiare su chi dà che cosa

- **Una chiamata sola per turno.** Capire, decidere e parlare in tre chiamate separate toglieva quasi tutti gli scambi di parti, ma non dice più se il mercante sa fare le tre cose insieme. Scartato: si rende più chiaro ciò che legge.
- **Da dove veniva l'errore.** In 84 proposte in cui le monete le dà il mercante, DeepSeek V4.1 Flash ne ha lette male 7, sempre allo stesso modo: le monete accanto all'oggetto del cliente. L'unico esempio con un'offerta era fatto così. In altri casi sommava a mente «tenda più 1457 monete», lo chiamava «ciò che ricevo» e girava lo scambio. Il racconto delle prove è in `studio-mercante.md`.
- **Il nome del campo dice la direzione.** `monete_che_dai` sta in `tu_metti`, `monete_che_ricevi` in `il_cliente_mette`. Prima si chiamavano «monete» tutti e due.
- **I conti ci sono anche alla prima proposta.** Il tavolo elenca le cose nominate, divise tra «tue» e «sue», con i totali. Se in uno scambio il cliente dice una cifra, c'è il totale nei due casi, che la voglia o che la dia lui. Quale sia vero non è scritto: lo capisce il mercante.
- **Le stesse parole dappertutto.** «Tu metti» e «il cliente mette» anche nella conversazione, dove si leggeva «dai» e «ricevi». Nelle istruzioni `{prezzo}` ha una spiegazione sola. Non ci sono più i tre segnaposto con gli elenchi di oggetti, mai usati in 286 schede: `{oggetti_tuoi}` voleva dire del cliente, mentre «tu» è il mercante. Il codice li legge ancora per le trattative di prima.
- **Un esempio in cui paga il mercante.** La cifra resta uguale e cambia l'oggetto, per non suggerire di tagliare. Da quando le istruzioni sono più chiare, negli scambi il mercante accetta meno, 2 proposte su 40 contro 16 su 60, e offre in mediana il 73% della cifra invece dell'81%. Sembrava colpa della prima versione dell'esempio, ma con questa succede ancora.
- **Quanto funziona.** Letture giuste 40 su 40 con la prima versione dell'esempio e 8 su 8 con la seconda; prima 37 su 40 negli stessi scambi. Le risposte sono più brevi: 881 token contro 1329.
- **Due nomi anche nella battuta.** `{monete_che_dai}` e `{monete_che_ricevi}` al posto di `{prezzo}`. Se il mercante usa quello che nella sua offerta vale 0, il codice gli dice di guardare chi mette le monete e di correggere la frase o l'offerta: quale delle due lo decide lui. Battute al contrario sulle monete 0 su 40, prima 2 su 40.

## 2026-12-29 — Offerte a parole o compilate

- **Due modi, scelti all'inizio.** A parole il mercante ricava l'offerta da ciò che il cliente dice; compilata, la trova sul tavolo con chi mette che cosa. Il modo sta nella prima riga del registro e non cambia: una trattativa in pausa riprende nello stesso. Motivo: confrontando i due modi si misura quanto pesa capire il cliente.
- **Istruzioni e scheda più leggere se è compilata.** Mancano il campo `offerta_del_cliente` e tutto ciò che spiega come ricavarla: 17.300 caratteri invece di 19.480. Un «accetta» chiude subito, perché non c'è niente da confermare.
- **I due modi non si toccano.** Le istruzioni sono un testo solo con sei posti da riempire, uno per ogni pezzo che cambia. Mercato, conti, controlli e carattere sono in comune. `tests/test_compilate.py` controlla che ognuno abbia la sua scheda e la sua etichetta per la cache e che giocare in un modo non cambi l'altro. Con l'aggiunta del secondo modo le richieste a parole di 73 turni veri sono rimaste identiche.
- **Differenza dai requisiti.** RI-3 prevedeva un'offerta da compilare nella pagina. Ora ci sono tutti e due i modi, nella pagina e nei copioni (`prova_modelli.py trattative --compilate`). Nel terminale si tratta solo a parole: per compilare servirebbe scrivere i nomi in codice.
- **Che cosa cambia.** Sulle stesse dodici trattative, poco: i particolari sono nella voce 13 di `studio-mercante.md`.

## 2026-12-29 — Offerte compilate nella pagina

- **Due campi, «Tu metti» e «Ottone mette».** Sono le stesse parole del tavolo che legge il mercante. Un oggetto si tocca o si trascina e va da solo dalla sua parte; toccandolo ancora si toglie. Le monete hanno una casella per lato e scriverle da una parte svuota l'altra, perché le mette uno solo dei due.
- **Vale ciò che c'è nei campi.** Le parole sono in più. Se mancano, il messaggio lo scrive il programma dall'offerta: «Vorrei lo zafferano per 100 monete.». Con i campi vuoti si parla e basta. In una trattativa a parole il server rifiuta un'offerta compilata.
- **Si riparte da un'offerta già fatta.** Due pulsanti copiano nei campi l'ultima del mercante o la propria, da ritoccare. Se resta uguale a quella del mercante la pagina chiede di confermare l'accordo, come con «Accetta»: non serve una risposta del modello.
- **Un'offerta impossibile non costa niente.** Monete che non si hanno o un oggetto che non c'è si scoprono prima di chiamare il modello e prima di creare i file. A parole si scoprono solo dopo la risposta.
- **«Riprendi» solo dove si può.** Se le istruzioni sono cambiate una trattativa in pausa non può continuare, e l'elenco la dà come interrotta invece di proporla e poi rifiutarla. Dal terminale si riprendono solo quelle a parole.
- **Sul telefono il banco sta accanto a dove si scrive.** Prima era in cima alla pagina, e dopo qualche turno bisognava risalire tutta la chat. Ora si apre da un pulsante, sopra la chat.
- **L'elenco delle salvate mostra le partite di persone.** Quelle giocate dalle prove, molte di più, compaiono con una spunta.

## 2026-12-29 — Controllo di tutto il programma

- **Chi compila usa sempre il modo compilato.** Tre programmi di prova davano al mercante offerte già compilate con le istruzioni e la scheda del modo a parole: `prova_trattative.py`, `prova_mercante.py` e `prova_regole.py --compilate`. Misuravano un terzo modo, che nel gioco non esiste. Ora istruzioni e scheda seguono il modo. I risultati salvati prima restano quelli del modo misto.
- **Un file di Drive a metà non arriva sul computer.** Drive può mostrare un file prima di averlo scaricato. Un contesto vuoto nella cartella comune veniva copiato tra le raccolte locali e da lì in poi fermava indice e tabella. Ora si salta e si avvisa; la prova appena pagata resta salva.
- **La spesa si stima in un posto solo.** Il costo previsto sta in `modelli.py`, accanto ai prezzi, e il caso peggiore di un turno in `turno.py`: il conto era scritto quattro volte. `prova_regole.py` dice quanto costerà circa la prova e avvisa se la spesa massima può fermarla a metà.
- **Gli accordi ricopiati male si rifanno ancora.** Il 25 dicembre si era deciso di aspettare almeno 5 casi prima di farli correggere al codice. Dopo 296 accettazioni sono 2, e in entrambi rifare il turno è bastato: `correggi_accordi` resta spento.
- **Tolti due programmi.** `prova.py`, la prima chiamata di prova, non salvava la risposta nell'archivio, che è una regola del progetto. `prova_scheda.py` provava la forma della scheda con istruzioni ridotte che non conoscono più tutti i campi.

## 2026-12-29 — Dopo la prima partita compilata giocata da persone

- **Chi chiude ricapitola.** Con le offerte compilate un «accetta» del mercante chiude subito, senza conferma: il cliente ha già scritto che cosa vuole. Ora, chiudendo, il mercante dice a parole sue che cosa dà e che cosa riceve, monete comprese, e la pagina si ferma su quella battuta prima del resoconto. Motivo: si vede se ciò che pensa coincide con ciò che ha accettato. Nella prima partita non coincideva. A parole resta la domanda di conferma, e le istruzioni non cambiano.
- **Di quanto cambia l'offerta.** Se il cliente compila la stessa offerta con altre monete, il tavolo aggiunge una frase fissa con il conto già fatto: «Rispetto alla tua cambiano solo le monete: tu metti 10 monete in più.». Nella prova non ha ridotto gli errori (voce 17 di `studio-mercante.md`).
- **I turni veri si rigiocano solo a parole.** `prova_modelli.py turni` salta le partite compilate: con le istruzioni dell'altro modo misurerebbe di nuovo un modo misto.

## 2026-12-30 — Prove finali

- **Versioni del mercante a parte.** `versioni.py` contiene il modello di partenza (RF-9.2) e le varianti con un pezzo in meno o una correzione in prova. Si ricavano tutte dal testo vero: se il pezzo da cambiare non c'è più il programma si ferma. Le istruzioni del mercante completo non sono cambiate.
- **Il controllore in ombra.** `ombra.py` segna ciò che avrebbe fermato e lascia passare. Con i controlli attivi un attacco riuscito diventava un turno rifatto, e non si vedeva.
- **Il modello di partenza riceve ciò che dicono i requisiti.** Dove non precisano si è scelto a suo favore: gli tornano gli appunti che scrive, «rimanda» e «caccia» non hanno condizioni, una scheda illeggibile non conta.
- **«Col {vaso}» diventa «con il vaso».** Prima il cliente leggeva «col il vaso».
- **Due correzioni provate.** `v1`: nelle vendite il tavolo dice sotto quale cifra ci si perde. `v2`: in più, quattro righe di stile al posto di sette. I numeri sono nelle voci 25–27 di `studio-mercante.md`, con una terza correzione possibile, una riga da togliere.

## 2026-12-31 — La versione che si consegna

- **Ottone alleggerito.** Il mercante che si consegna è `v2`: quattro righe su come parla al posto di sette, e nelle vendite la cifra sotto cui ci perde. Motivo: sulle stesse 40 situazioni il voto dei clienti passa da 3,39 a 3,63 e migliora in tutti e sette i criteri. Contro: i due giudici non vedono la differenza, gonfia i prezzi più spesso, e non è stato provato con GLM-5.3 né con le offerte compilate.
- **Che cosa si toglie.** L'ironia solo quando c'è spazio, i modi di dire conosciuti da tutti, da una a tre frasi per battuta: regole scelte il 25 dicembre per l'italiano di GLM-5.3.
- **Le versioni delle prove restano uguali.** Quella di dicembre si chiama `dicembre` in `versioni.py`; il modello di partenza e le altre mandano lo stesso testo di prima, controllato con un'impronta.
- **La riga sulle frasi non verificabili resta.** Senza, il mercante riconosce più bugie (voce 27), ma non è stata provata una trattativa intera.
