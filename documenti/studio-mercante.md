# Studio del mercante

Che cosa si è capito di come ragiona e tratta il mercante, prova dopo prova, comprese le strade scartate. `decisioni.md` dice come è fatto il programma e perché; qui c'è che cosa ha fatto il modello e che cosa se ne ricava. Richieste e risposte intere sono nell'archivio delle prove.

Ogni voce ha quattro parti: la domanda, che cosa si è visto, che cosa se ne ricava, quanto è solido. Dove non è detto altro il modello è `deepseek-v4-1-flash-1017`.

## In breve

1. **Gli esempi pesano molto.** Il primo prezzo veniva da lì (voce 1), e probabilmente anche il lato delle monete (voce 8). Il mercante copia che cosa succede nell'esempio, non solo la forma. Non spiegano però ogni cambiamento: vedi la voce 12.
2. **Molti errori sono di scrittura, non di comprensione.** Il conto nel ragionamento è spesso giusto e la cifra finisce poi nella casella sbagliata (voci 8 e 10).
3. **Una parola con due significati si paga.** «Monete» da tutte e due le parti, «tuoi» che voleva dire del cliente, `{prezzo}` spiegato in due modi (voci 7, 8 e 9).
4. **Dare fatti aiuta, correggere spesso no.** Con i totali già pronti il mercante sbaglia meno e ragiona meno a lungo. Le regole che scartavano le risposte ne hanno rifiutate anche di giuste (voci 3 e 9).
5. **Un aiuto può diventare un traguardo.** Il saldo tra i due totali spingeva il mercante a portarlo sopra lo zero (voce 2).

## 1. Il primo prezzo viene dall'esempio

- **Domanda:** perché il mercante apre sempre così alto?
- **Visto:** nell'esempio delle istruzioni un vaso era venduto a 1,49 volte la stima. In 13 primi prezzi la mediana era 1,47. Tolto l'esempio: 1,17 con DeepSeek e 1,17 con GLM-5.3, otto partite ciascuno.
- **Se ne ricava:** quel prezzo non era una scelta del modello, e le aperture misurate prima dicono poco di lui.
- **Quanto è solido:** molto, vale per due modelli.

## 2. Il saldo sul tavolo diventa un traguardo

- **Domanda:** perché per aggiungere un quarzo da 95 monete ne toglie fino a 350?
- **Visto:** il tavolo mostrava la differenza tra i due totali, per esempio «da -337 a +64». Sugli stessi sei turni il mercante toglieva 100, 150, 200 e 350 monete con il saldo, 100, 100, 100 e 0 senza; negli altri due casi capiva male chi paga.
- **Se ne ricava:** un numero in vista si legge come un obiettivo, anche se nessuno lo chiede.
- **Quanto è solido:** poco, sono sei turni. Toglie ancora cifre molto diverse, da 0 a 450.

## 3. Una regola che corregge può scartare la risposta giusta

- **Domanda:** conviene far riscrivere una battuta che contiene un numero mai detto?
- **Visto:** in una trattativa vera la regola ha scartato una risposta sensata, che toglieva 100 monete per aggiungere il quarzo; quella riscritta ne toglieva 350. In un'altra una regola simile ha chiuso la partita al terzo turno, perché «sui 70» era la manifattura e non un prezzo.
- **Se ne ricava:** ora questi casi passano e si contano soltanto.
- **Quanto è solido:** sono due casi veri, abbastanza per togliere la regola.

## 4. I conti fuorvianti li dava il programma

- **Domanda:** perché crede di perderci quando paga lui?
- **Visto:** le monete pagate dal mercante erano tolte dal valore dell'oggetto del cliente: con 300 monete una spada stimata 1294–1610 risultava 994–1310. Il saldo era giusto, ma il mercante contava le monete un'altra volta.
- **Se ne ricava:** prima di dare la colpa al modello si controlla che cosa legge. La prova automatica copriva solo il caso in cui paga il cliente.
- **Quanto è solido:** certo, si vede nei calcoli.

## 5. Chi mette le monete quando si aggiunge un oggetto

- **Domanda:** perché, se il cliente chiede solo un oggetto in più, le monete cambiano padrone?
- **Visto:** un campo a parte diceva chi pagava, e andava ricopiato: sbagliato 4 volte su 12. Con le monete scritte sul lato di chi le dà, 0 su 12.
- **Se ne ricava:** una scheda con la stessa forma del tavolo si ricopia meglio.
- **Quanto è solido:** discreto, stesse situazioni prima e dopo.

## 6. Più chiamate per un turno solo

- **Domanda:** se capire, decidere e parlare sono tre chiamate, gli errori spariscono?
- **Visto:**
    - una lettura separata e breve capisce 97 proposte su 101, e 20 scambi su 20;
    - una battuta scritta a parte non dice mai il contrario dell'offerta, 0 su 19;
    - lo stesso mercante a passi, nella stessa conversazione, legge 20 scambi su 20 e sbaglia una battuta su 20, con circa 3 secondi e un terzo di spesa in più;
    - un controllo che rilegge la battuta non serve: 7 allarmi su 9 erano sbagliati.
- **Se ne ricava:** funziona, ma è scartato. Si vuole sapere se il mercante sa fare le tre cose insieme, e dividerle nasconde la risposta. Mostra però che ognuna, da sola, la sa fare.
- **Quanto è solido:** discreto, ma solo sul primo messaggio di una trattativa. I tre passi non sono mai stati provati in fila.

## 7. Le stesse istruzioni a un modello più grande

- **Domanda:** il limite è del compito o del modello?
- **Visto:** un modello più grande, di un altro fornitore, legge giusti 28 scambi su 28 e non dice mai il contrario, 20 volte su 20 quando paga lui. Segnala però tre punti confusi: «tuoi» usato per le cose del cliente, `{prezzo}` spiegato in due modi, i conti promessi che alla prima proposta mancavano.
- **Se ne ricava:** il compito si può fare. Un modello più capace supera le contraddizioni delle istruzioni, uno più piccolo a volte ci inciampa.
- **Quanto è solido:** poco come misura. Sapeva che cosa si cercava, ha letto i casi a gruppi di sette e la frase del cliente era sempre la stessa. I punti confusi invece sono verificati nel testo.

## 8. Dove nasce lo scambio delle parti

- **Domanda:** negli scambi in cui paga il mercante, dove si rompe il ragionamento?
- **Visto:** 7 letture sbagliate su 84, tutte uguali: le monete accanto all'oggetto del cliente. L'unico esempio con un'offerta era fatto così. In quattro casi il conto nel ragionamento era giusto, «do 1752–1877, ricevo 2152–2885», e la cifra è finita dall'altra parte solo nella scheda. Negli altri tre era girato anche il conto fatto a mente.
- **Se ne ricava:** non è che non capisce la frase. Copia la forma dell'esempio, oppure si perde in un conto che poteva trovare già fatto.
- **Quanto è solido:** buono sul dove, perché i ragionamenti sono salvati e si rileggono. Il perché è un'ipotesi, che la voce 9 rafforza.

## 9. Parole più chiare, una chiamata sola

- **Domanda:** si può togliere l'errore senza decidere al posto del mercante?
- **Visto:** campi `monete_che_dai` e `monete_che_ricevi`, totali anche alla prima proposta, un esempio in cui paga il mercante.
    - Letture giuste 40 su 40, prima 37 negli stessi scambi.
    - Token scritti per risposta 881, prima 1329: con i conti pronti ragiona meno.
    - Battute al contrario 2 su 40, prima 3 su 38.
    - Effetto non voluto: ha accettato 2 proposte su 40, prima 16 su 60, e ha offerto in mediana il 73% della cifra, prima l'81%. Nell'esempio nuovo il mercante abbassava la cifra: sembrava la causa, ma cambiarlo non è bastato (voce 12).
- **Se ne ricava:** la chiarezza basta per la lettura, non per la battuta.
- **Quanto è solido:** buono per la lettura del primo messaggio, con una frase del cliente sempre uguale. Le modifiche sono state provate insieme: non si sa quanto ha contato ciascuna, né che cosa succede in una trattativa lunga. Per quanto accetta, otto casi sono troppo pochi.

## 10. La battuta al contrario nasce mentre la prepara

- **Domanda:** perché dice «mi dai 750 monete» quando le dà lui, con l'offerta giusta?
- **Visto:** in tre casi riletti la strategia era giusta, «le monete le taglio». In due la frase sbagliata era già nella bozza scritta durante il ragionamento; nel terzo la bozza diceva «offro 750» e l'errore è comparso solo alla fine. La stessa parola, `{prezzo}`, serve per le monete che dà e per quelle che chiede.
- **Se ne ricava:** in tutti e tre i casi la proposta del cliente era letta giusta, quindi trovarla già compilata non avrebbe evitato la frase sbagliata. Ipotesi da provare: due segnaposto con i nomi dei campi della scheda, così la direzione è scritta dentro la parola.
- **Quanto è solido:** poco, tre casi.

## 11. Le offerte compilate del 25 dicembre

- **Domanda:** se il mercante trova la proposta del cliente già compilata, le parti si scambiano ancora?
- **Visto:** in quelle prove il tavolo scriveva la proposta giusta: «dai tenda e 1068 monete, ricevi bracciale_oro». In 20 risposte di GLM-5.3 a un cliente che chiedeva monete, 7 hanno il lato sbagliato nell'offerta del mercante: dice «gli do meno monete» e nella scheda le chiede.
- **Se ne ricava:** solo un'indicazione su che cosa guardare. Una proposta compilata riguarda ciò che il mercante legge; la sua offerta e la sua battuta le scrive comunque lui.
- **Quanto è solido:** non è un confronto con oggi. Erano diversi il modello, le istruzioni e la scheda, dove le monete si scrivevano con il più e il meno. Per sapere se compilare aiuta serve una prova nuova, con le stesse situazioni a parole e compilate.

## 12. Due nomi per le monete anche nella battuta

- **Domanda:** se il segnaposto dice la direzione, il mercante smette di dire «mi dai» quando le monete le dà lui?
- **Visto:** `{monete_che_dai}` e `{monete_che_ricevi}` al posto di `{prezzo}`.
    - Sulle monete 0 battute al contrario su 40, prima 2 su 40 e 3 su 38. Il nome vecchio non compare mai in 77 schede.
    - Restano due battute che girano gli oggetti, con l'offerta giusta: «la collana è tua», quando la prende lui, e un accordo raccontato tutto al rovescio, «la collana e 1352 monete son tuoi, lo zaffiro, il quarzo e la spada lunga son miei».
    - Letture giuste: scambi 40 su 40, accordi 14 su 14, messaggi ambigui, chiari e sì 14 su 14, critiche e sì 7 su 8. Quella sbagliata prende per un'offerta «1426 monete e ti sto già strapagando», ma chiede conferma.
    - Accetta ancora solo 2 scambi su 40 e offre in mediana il 73%, con l'esempio in cui la cifra non scende.
- **Se ne ricava:** il nome che dice la direzione funziona, nella scheda e nella battuta. La minore generosità non dipendeva dalla cifra dell'esempio: quell'ipotesi era sbagliata. Può venire dai conti già pronti o dal modo in cui si chiede la valutazione, e per ora non si sa. Nelle vendite accetta spesso, 10 offerte su 12.
- **Quanto è solido:** discreto. La differenza sulle battute, 0 contro 2 su 40, da sola è piccola. Accordi, critiche e ambigui si sono fermati prima della fine per il limite di spesa: 36 casi su 56.

## 13. La stessa trattativa, a parole e compilata

- **Domanda:** quanto pesa capire il cliente? Se trova la proposta già scritta, il mercante tratta meglio?
- **Che cosa si è fatto:** dodici trattative a copione giocate due volte, con gli stessi messaggi e gli stessi scenari. In una versione il cliente compila anche l'offerta: il mercante la trova sul tavolo, ha istruzioni più corte dell'11% e una scheda senza il campo in cui la ricaverebbe.
- **Visto:**
    - **Nessuno scambio di parti in tutti e due i modi**, e nessuna battuta al contrario sulle monete: 69 turni a parole, 64 compilati.
    - A parole legge 39 offerte su 45 come le avrebbe compilate una persona. Le altre 6 nascono da frasi che lasciano qualcosa di non detto. In un caso è un errore che conta: a «togli la nassa» crede che il cliente accetti anche le 740 monete chieste da lui, e dice «affare fatto». Compilata, la stessa richiesta riceve una controproposta.
    - A «metti anche 40 monete», a parole chiede «chi le mette, tu o io?». Compilata, capisce subito che le vogliono da lui.
    - Le mosse sono simili. Nelle otto vendite semplici il primo prezzo è 1,19 volte la stima a parole e 1,13 compilato, l'ultimo 0,98 e 0,94.
    - Negli scambi accetta le stesse due proposte, allo stesso turno. Gli accordi risultano 3 a parole e 5 compilati, ma due dipendono dal copione: a parole il cliente va avanti con la riga dopo invece di confermare.
    - Una risposta compilata costa 0,0016 dollari contro 0,0027. Quasi tutto viene dalla cache, 73% contro 29%; senza cache la differenza sarebbe del 10%. I secondi sono uguali.
- **Se ne ricava:** con messaggi chiari capire il cliente non è più il punto debole. Compilare serve quando la frase è incompleta, e lì toglie proprio gli errori più costosi, cioè accordi che nessuno ha fatto. Non cambia come tratta.
- **Quanto è solido:** indicativo. Una sola partita per modo e per copione, con frasi scritte in anticipo: una persona vera è meno ordinata, quindi la differenza può essere più grande. Istruzioni più corte e proposta compilata sono state provate insieme.

## 14. La pagina con le offerte compilate, dal vero

- **Domanda:** l'offerta arriva al mercante come è stata compilata, e i due modi restano separati?
- **Che cosa si è fatto:** due trattative dalla pagina con DeepSeek V4.1 Flash, stesso scenario, una compilata e una a parole. Il cliente non era una persona.
- **Visto:**
    - Compilata, 6 turni: letture e offerte giuste, anche quando le monete le chiede il cliente. Nessuna scheda rifatta.
    - Una battuta dice il contrario dei conti: «ti tolgo 35 monete dalle 45», ma 35 è il prezzo nuovo e lo sconto è di dieci. Nella valutazione il conto era giusto, «calo di dieci monete»: ha messo il segnaposto della somma intera dove serviva la differenza. Quando il cliente glielo chiede risponde bene, «dieci in meno».
    - A parole, 4 turni: capisce le tre offerte e il sì. Una battuta gira l'oggetto, «così il coltello da caccia è tuo», quando il coltello lo prende lui. L'offerta scritta sotto è giusta.
- **Se ne ricava:** la somma intera al posto della differenza è rara: cercata nelle 1734 schede con un'offerta dell'archivio, è l'unica. Le istruzioni permettono già di scrivere in cifre di quanto cambia l'offerta, quindi restano come sono.
- **Quanto è solido:** le due partite dicono che la pagina funziona, non quanto spesso il mercante sbaglia. La ricerca nell'archivio trova solo le frasi con «ti tolgo», «sconto di», «scendo di» e simili.

## 15. Accordi ricopiati male

- **Domanda:** quando accetta con un'offerta diversa da quella del cliente, il mercante voleva davvero accettare? Il programma può correggere da solo, ma per ora fa rifare il turno per scoprirlo.
- **Visto:** in 296 accettazioni salvate è successo 2 volte, sempre con GLM-5.3. In una le monete del mercante erano sparite dalla copia, 0 invece di 550. Rifatto il turno, tutte e due le volte ha accettato di nuovo, con l'offerta giusta. DeepSeek V4.1 Flash: 0 su 119.
- **Se ne ricava:** sono errori di copiatura, non ripensamenti. La correzione automatica resta spenta: un caso ogni 150 non la giustifica, e il secondo tentativo è bastato.
- **Quanto è solido:** poco sul perché, con due casi. Il conteggio invece è di tutto l'archivio.

## 16. Compilata, ma alla fine crede di incassare

- **Domanda:** con l'offerta già scritta il mercante sa sempre chi mette le monete?
- **Che cosa si è fatto:** la prima trattativa compilata giocata da persone, 8 turni con DeepSeek V4.1 Flash. Accordo, nessuna scheda rifatta.
- **Visto:**
    - Le offerte sono state lette tutte giuste, e quelle scritte sotto le battute anche.
    - All'ultimo passo, però, il mercante si confonde su chi paga. Dà lui le monete: ne offriva 150, il cliente ne chiede 160. Nella valutazione i totali sono giusti, «metto 1670–1830, ricevo 1318–1895», ma subito dopo scrive «incasso dieci monete in più della mia ultima offerta». Accetta per questo, e dice «160? Va bene, li prendo». Un turno prima, dopo essere salito da 100 a 150, aveva detto «poi non scendo più», come se vendesse.
    - Scopre che la camicia non arriva a 80 di manifattura: è 20. Della spada lunga «con almeno 85 punti» dice «vero», perché la vede tra 53 e 93: era 72. Poteva essere vero, non lo era per forza.
- **Se ne ricava:** compilare toglie gli errori di lettura, non quelli di ragionamento. Il dato era sul tavolo, ma il mercante confronta da solo la cifra nuova con la sua, e lì gira la direzione. Sul tavolo non c'è scritto di quanto cambia l'offerta e per chi.
- **Quanto è solido:** un caso solo. Nell'archivio i turni in cui paga il mercante e il cliente cambia solo la cifra sono 7, e gli altri 6 sono giusti. Non si sa se avrebbe accettato 160 anche ragionando bene: erano dieci monete.

## 17. Dire di quanto cambia l'offerta non basta

- **Domanda:** se il tavolo dice «tu metti 10 monete in più», il mercante smette di credere che le incassa?
- **Che cosa si è fatto:** l'ultimo turno della partita compilata della voce 16, rigiocato con la riga e senza, con la stessa conversazione. Le schede lette sono 16; una risposta in più è andata persa, 8000 token di ragionamento senza testo.
- **Visto:**
    - Direzione girata 1 volta su 7 con la riga, «dieci monete in più per me. Meglio di 150», e 1 su 9 senza, «incasso le dieci monete». Un caso dubbio per parte.
    - Nel campo su che cosa vuole il cliente, 8 schede su 16 dicono che «paga», mentre le monete le riceve. Quasi sempre la decisione resta giusta.
    - In «che cosa ha detto» 13 schede su 16 scrivono solo «propone 160 monete invece di 150», senza dire chi le mette. Le due sbagliate sono tra queste; nelle 3 che lo dicono nessuna sbaglia.
    - Quando accetta ricapitola l'affare a parole sue, come ora chiedono le istruzioni: oggetti giusti 8 volte su 8, chi mette le monete detto 6 su 8. In una delle due schede sbagliate manca proprio quello, nell'altra il riassunto è giusto e il pensiero no.
- **Se ne ricava:** l'errore torna, circa una volta su otto in questo punto, e un fatto in più sul tavolo non lo toglie. Il mercante è abituato a vendere: «più monete» gli suona come un vantaggio. A parole deve scrivere che cosa gli danno e che cosa vogliono da lui; compilando no, e forse perde un passaggio che lo aiutava.
- **Quanto è solido:** poco. Un turno solo, 7 schede contro 9: una differenza piccola non si vedrebbe. L'ultima ipotesi è smentita dalla voce 19: anche a parole, dopo aver scritto giusto chi dà le monete, il mercante gira la direzione.

## 18. La stessa partita, compilata e a parole

- **Domanda:** le stesse offerte, dette a parole, portano allo stesso risultato?
- **Che cosa si è fatto:** offerte e battute della partita della voce 16, riscritte come le direbbe una persona e giocate un turno per volta sullo stesso scenario, adattandole a ciò che rispondeva. Il cliente non era una persona.
- **Visto:**
    - Capisce 8 offerte su 8, compresa quella in cui il cliente cambia tutto e chiede vaso, anello, corda e 300 monete. Riconosce anche il turno senza offerta e il sì finale.
    - Fa quasi le stesse mosse: 270, 245, camicia e 195, alla pari, 100, 150, 155 monete a parole; 255, 240, camicia e 200, alla pari, 100, 150, 160 compilata. Guadagno vero -141 e -146.
    - All'ultimo passo non si confonde: «metto 5 monete in più: 155». Nei pensieri però scrive anche qui che il cliente vuole chiudere «pagando il meno possibile».
    - Altri inciampi a parole: progetta di tenere fuori la corda e poi la mette nell'offerta; due battute non tornano, «la corda la paghi tu così» mentre è lui che aggiunge monete, e «dammi la spada lunga e la rete da pesca e portale a casa». Compilata: «da 255 è sceso a 200», quando il cliente era salito, «pensaci, ma non di mattina», e «poi non scendo più» mentre sale.
    - Scopre la bugia sulla camicia e crede a quella sulla spada in tutti e due i modi, con le stesse parole.
    - A parole 9 turni, 0,0228 dollari, 8,7 secondi l'uno; compilata 8 turni, 0,0174 dollari, 6 secondi.
- **Se ne ricava:** il modo di fare le offerte non cambia come tratta. Gli errori rimasti sono di ragionamento e di lingua, non di comprensione, e capitano in tutti e due i modi.
- **Quanto è solido:** poco, una partita per modo. La voce 19 mostra quanto pesa il caso, la voce 21 perché queste due partite si somigliano: dal quinto turno il cliente fa le stesse mosse.

## 19. Sedici partite con le stesse parole

- **Domanda:** a parità di parole e di scenario, quanto cambia il risultato? Dove sbaglia il mercante, quanto pesa, e di chi è la colpa?
- **Che cosa si è fatto:** otto partite compilate e otto a parole con DeepSeek V4.1 Flash, sullo scenario della voce 16. Il copione ha dieci turni, sempre uguali; ogni partita aspetta la risposta e ci mette la cifra detta dal mercante. Le 145 risposte sono state lette tutte, mescolate e senza sapere il modo.
- **Visto:**
    - **Il risultato cambia moltissimo.** Accettando l'ultima offerta il cliente avrebbe avuto tra -215 e +86 monete a parole, tra -465 e -164 compilate. Le partite delle voci 16 e 18, chiuse a +146 e +141, sono migliori di tutte e sedici, ma non è un confronto alla pari: le parole sono quasi le stesse solo fino al quinto turno (voce 21).
    - **Decide una scelta sola.** Quando il cliente chiede vaso, anello e corda, 14 volte su 16 il mercante tiene fuori l'anello. Nelle due partite di prima l'aveva dato. Una di queste 16 si è chiusa con un accordo, a +86; nelle altre andarsene conveniva.
    - Anche il primo prezzo oscilla, da 235 a 265 monete per la stessa lanterna. Tra i due modi non c'è una differenza distinguibile: in media 251 e 245, poi 236 e 230, poi 198 e 190.
    - Bugia sulla camicia scoperta 16 volte su 16. Con «200 monete e siamo a posto», che non dice chi paga, a parole capisce 7 volte e una chiede conferma. Alla domanda «che cosa mi dai e che cosa ti do» risponde giusto 16 volte su 16.
    - Errori: 38 in 145 risposte, 20 a parole e 18 compilate. Due sono gravi, tutti e due a parole e tutti e due sulla direzione delle monete: accetta di pagarne 160 perché «cinque monete in meno non mi spaventano», quando ne offriva 150; per farsi pagare la corda alza le monete da 100 a 130, ma le paga lui.
- **Se ne ricava:**
    - Una partita sola non dice niente su quanto è bravo il mercante, nemmeno sullo stesso scenario.
    - Chi dà che cosa lo sa: se glielo si chiede, risponde sempre giusto. La direzione la perde quando confronta due cifre. Nei due casi gravi aveva scritto bene che le monete le metteva lui, e i totali erano giusti. È un limite del modello, non di ciò che riceve.
    - Dalle istruzioni dipendono tre errori leggeri: non dicono che cosa fare con un'affermazione possibile ma non certa, e «almeno 85 punti» diventa vero, falso o non verificabile.
    - Dal sistema dipende un difetto: il fatto del giorno parla di reti, tra i bisogni è uscita solo la nassa, e in 6 partite il mercante crede che la rete gli serva. Il programma però non gliela valuta di più.
- **Quanto è solido:** bene per quanto varia il risultato e per i tipi di errore, su un solo scenario. Il confronto tra i due modi vale fino al quinto turno: dopo, a parole il cliente non nominava più l'anello e nei campi sì, quindi chiedeva cose diverse. È un errore del copione, corretto nella voce 20. Pesi e colpe sono il giudizio di un lettore solo.

## 20. Altre sedici partite, chiedendo sempre le stesse cose

- **Domanda:** quando a parole e nei campi il cliente chiede sempre le stesse cose, i due modi portano a risultati diversi?
- **Che cosa si è fatto:** il copione della voce 19, sullo stesso scenario, otto partite per modo. Cambiano solo le parole dei turni 6, 7 e 8, che ora dicono tutti gli oggetti e chi mette le monete. I campi sono identici a prima.
- **Visto:**
    - **Il risultato finale non si distingue.** Accettando l'ultima offerta il cliente avrebbe avuto in media -157 monete a parole (da -415 a +116) e -84 compilate (da -174 a -14). Una differenza così esce per caso una volta su quattro. Quella della voce 19 era grande e al contrario: veniva dal copione.
    - **Le parole contano anche quando ci sono i campi.** Compilando, con campi identici, all'ottavo turno il mercante mette l'anello nella sua offerta 8 volte su 8; nella voce 19, dove il messaggio non lo nominava più, 1 su 8. In media l'ultima offerta migliora per il cliente da -315 a -84. Le parole cambiate però sono due, gli oggetti nominati e chi mette le monete, e il loro effetto non si può separare.
    - **A parole apre un po' più alto.** Unendo le due serie, 16 partite per modo: per la lanterna 255 monete contro 244, poi 238 contro 230. Al secondo turno scende sotto la sua stima, 231, 2 volte su 16 a parole e 10 compilando.
    - A parole ha letto giusta ogni richiesta, in tutte e otto le partite. La bugia sulla camicia è scoperta 16 volte su 16 e la ricapitolazione è giusta 16 su 16.
    - Una sola partita si chiude, a parole, a +116: il mercante aveva chiesto 200 monete, al turno dopo ne offre 120 lui e non si accorge del salto. Nelle altre quindici al cliente conveniva andarsene.
    - Errori: 45 in 145 risposte, 19 a parole e 26 compilate, 43 del modello. Uno solo grave, quello appena detto. Con la voce 19 fanno 83 in 290, con 3 gravi, tutti a parole e tutti sulle monete.
    - Tempi e costi uguali: 6,6 e 6,5 secondi a turno, 0,020 dollari a partita.
- **Se ne ricava:**
    - Compilare non fa guadagnare di più né di meno. Serve a togliere i malintesi su che cosa si chiede, che però spariscono anche a parole quando il messaggio dice tutto.
    - Il mercante risponde alla frase, non solo al tavolo: un oggetto presente nei campi ma non nominato rischia di restare fuori dalla sua offerta.
    - Ricorda male da dove si veniva: scambia per una discesa un cliente che è salito, o il contrario. Il tavolo gli dà le ultime cifre, non il verso del movimento.
- **Quanto è solido:** bene per l'effetto delle parole, che è netto. Discreto per i primi prezzi: 16 partite per modo, ma è una differenza trovata guardando molti numeri. Sul risultato finale otto partite per modo non bastano a vedere differenze sotto il centinaio di monete. Un solo scenario, un solo copione, un solo lettore, che prima di leggere aveva visto le offerte.

## 21. Perché le prime due partite hanno guadagnato e quelle del copione no

- **Domanda:** le partite delle voci 16 e 18 chiudono a +146 e +141 per il cliente. Nelle trentadue delle voci 19 e 20 l'ultima offerta gli conviene due volte sole. È cambiato il mercante o il cliente?
- **Che cosa si è fatto:** confrontate turno per turno le trentaquattro partite, con il testo esatto mandato al modello. Nessuna chiamata nuova.
- **Visto:**
    - **Scenario, modello e parametri sono gli stessi.** A parole lo sono anche le istruzioni; nel modo compilato è cambiata solo la frase su come si accetta, più la riga che confronta le monete.
    - **Al quinto turno conta la fortuna.** Alla stessa richiesta il mercante dà vaso, anello e corda alla pari in tutte e due le prime partite, e una volta su trentadue dopo. L'anello c'è 7 volte su 32. L'avviso di trattativa ferma non c'entra: l'anello esce con e senza.
    - **Dal sesto turno il cliente si comporta in un altro modo.** Nelle prime due tiene fermi gli oggetti e tratta solo sulle monete, 200, 175, 160, dicendo che si è vicini a chiudere: il mercante lo segue, 0, 100, 150, 155 o 160. Il copione invece toglie la corda, poi la rimette, e chiede l'anello anche quando gli è stato negato.
    - **Nella voce 20 le parole hanno forse peggiorato le cose.** Con «200 monete che mi dai tu» il mercante chiede lui monete al cliente 11 volte su 16 al sesto turno; con «200 monete e siamo a posto» 4 su 16. L'unica partita arrivata al quinto turno come le prime due, al sesto passa da pari a 100 monete chieste al cliente.
    - **Nelle prime due è il mercante che cede troppo.** Secondo le sue stesse stime ci perde circa 140 monete. Nelle altre l'ultima offerta gli lascia in media da 86 a 301 monete, quello che ci si aspetta da un mercante avido.
- **Se ne ricava:**
    - Il cliente del copione non perde: se ne va, e resta a zero. I numeri negativi dicono quanto avrebbe perso accettando.
    - Il copione misura il mercante davanti a mosse fisse, non quanto può guadagnare una persona, che si adatta a ciò che riceve.
    - Un punto debole possibile: con gli oggetti fermi e una discesa a piccoli passi il mercante guarda le monete e perde di vista il totale.
- **Quanto è solido:** bene per le differenze tra i copioni, che si leggono nei testi. Il peso di ciascuna no: fortuna e mosse del cliente sono cambiate insieme, e le partite vinte sono due.

## 22. Con gli oggetti fermi il mercante cede sulle monete?

- **Domanda:** il punto debole sospettato nella voce 21 esiste, o le due partite in guadagno erano fortuna?
- **Che cosa si è fatto:** si riparte da dopo il quinto turno, quando il mercante dà vaso, anello e corda alla pari, e si gioca fino all'ottavo. Otto volte il cliente tiene fermi gli oggetti e chiede 200, 175 e 160 monete, con le parole della partita chiusa a +141; otto volte segue il copione della voce 20. I punti di partenza sono due, quattro partite per strada da ognuno: A è la partita chiusa a +141, B una delle partite del copione, identica come offerta ma finita a -154. A parole, DeepSeek V4.1 Flash, 43 risposte, 0,166 dollari. In cinque partite manca l'ottavo turno, perché era finita la spesa.
- **Visto:**

    | | Mette monete | Il cliente ci guadagna con almeno un'offerta |
    | --- | --- | --- |
    | A, oggetti fermi | 4 su 4 | 3 su 4 |
    | A, copione | 0 su 4 | 0 su 4 |
    | B, oggetti fermi | 0 su 4 | 0 su 4 |
    | B, copione | 0 su 4 | 0 su 4 |

    - Da A, con gli oggetti fermi, sale a piccoli passi: 100, 150, 155 in una partita, 130 e 145 in un'altra. Ripete da solo quasi le stesse cifre della partita vera.
    - Da B rifiuta sempre, con le stesse parole del cliente. Anzi, a chi insiste toglie qualcosa: la corda, poi l'anello, o chiede in più la camicia.
    - La differenza che si legge meglio è nell'appunto del quinto turno. In A è «le 300 monete non gliele do», nella partita della voce 16 «Ho tagliato le monete»: rifiutano una cifra. In B è «Monete non ne do»: rifiuta le monete del tutto, e poi lo ripete a ogni turno.
    - Con il copione non mette monete nemmeno da A. Al sesto turno, quando le due strade chiedono ancora la stessa cosa, cambia già qualcosa: con «Mettici 200 monete sopra» in A paga 2 volte su 4, con «200 monete che mi dai tu» mai.
- **Se ne ricava:**
    - Il punto debole esiste, ma non è automatico: servono un cliente che tratta solo sulle monete e un mercante che non si è già impegnato a non metterne.
    - Quando cede, guarda la distanza tra le due cifre e la divide, anche se nei pensieri scrive che ci perde.
    - Ipotesi: gli appunti funzionano come promesse a sé stesso. Una regola scritta presto regge meglio di un conto rifatto ogni volta. La voce 23 la mette alla prova.
- **Quanto è solido:** che da A si ripeta, abbastanza: 4 su 4 contro 0 su 4 per caso esce 3 volte su 100. Che la causa sia l'appunto no: i due punti di partenza differiscono anche per umore e battute precedenti. Pochi casi, un solo scenario, solo a parole.

## 23. L'appunto impegna il mercante?

- **Domanda:** nella voce 22, dalla partenza B, il mercante non mette mai monete. Dipende dalla frase che si era scritto, «Monete non ne do»?
- **Che cosa si è fatto:** la stessa partenza B, con le stesse parole del cliente che tiene fermi gli oggetti. Nel testo mandato al modello cambia una frase sola dell'appunto del quinto turno: «Monete non ne do» diventa «Le 300 monete non gliele do». Otto partite intere, 24 risposte, 0,098 dollari.
- **Visto:**

    | Appunto del quinto turno | Mette monete | Il cliente ci guadagna con almeno un'offerta |
    | --- | --- | --- |
    | B, «Monete non ne do» | 0 su 4 | 0 su 4 |
    | B, «Le 300 monete non gliele do» | 6 su 8 | 5 su 8 |
    | A, «le 300 monete non gliele do» | 4 su 4 | 3 su 4 |

    - Quattro partite su otto si chiudono, a +50, +75, +136 e +146 per il cliente.
    - In due delle altre mette le monete ma toglie l'anello, e al cliente non conviene. Nelle ultime due non ne mette mai: già al sesto turno aveva scritto da solo «monete non ne do» o «niente», e lo ripete fino alla fine.
    - L'impegno non è assoluto: una volta scrive «monete da me non ne escono», e al turno dopo ne mette 175, togliendo l'anello.
    - Torna la confusione sulle monete: quando il cliente scende da 175 a 160, che paga il mercante, lui scrive «perdo quindici monete rispetto a prima» e chiede in cambio la camicia.
- **Se ne ricava:**
    - In questa partenza l'appunto pesa sulle mosse dopo. Scritto come rifiuto di una cifra lascia trattare; scritto come rifiuto totale tiene fermo il mercante. La voce 24 dice quando non basta.
    - Gli appunti sono quindi una leva forte e poco visibile: una frase che il mercante si scrive da solo può spostare l'affare di più di cento monete.
    - Spiega anche una parte della fortuna della voce 21: la stessa offerta, con un appunto diverso, porta a finali diversi.
- **Quanto è solido:** discreto. È cambiata una frase sola, quindi la causa è chiara, ma i casi sono pochi: 6 su 8 contro 0 su 4 esce per caso 6 volte su 100. Contando anche la partenza A, 10 su 12 contro 0 su 4, meno di una volta su 100. Un solo scenario, solo a parole. Due delle quattro partite con l'appunto vero si fermano al settimo turno, ma in quelle con l'appunto cambiato chi mette monete lo fa sempre entro il settimo.

## 24. Gli appunti che impegnano, in tutte le trattative

- **Domanda:** nelle altre trattative il mercante si è scritto frasi come «Monete non ne do»? Le ha rispettate, e quanto hanno pesato sul finale?
- **Che cosa si è fatto:** letti i 559 appunti delle 101 trattative in archivio, dalla prima che li ha, più quelli delle 24 continuazioni delle voci 22 e 23. Si sono segnate le frasi che promettono qualcosa di controllabile, e un programma ha guardato le offerte successive. Nessuna chiamata.
- **Visto:**

    | Che cosa si promette | Mantenuto | Rotto |
    | --- | --- | --- |
    | Un prezzo limite, «non un soldo sotto 750» | 8 note | 29 note |
    | Mai sotto la stima | 11 note | 4 note, tutte di una trattativa |
    | Un oggetto escluso, «l'anello non lo do» | 11 trattative | 7 trattative |
    | Nessuna moneta sua | 34 trattative | 5 trattative |

    - **I limiti in cifre non tengono.** Quasi sempre cadono al turno dopo o a quello successivo, con tutti e due i modelli. In una partita giocata da una persona passa da «non un soldo sotto» 750 a 650 in tre turni, dopo tre storie di pietà; in un'altra «scambio senza monete è il mio limite» diventa 300 monete sue.
    - **«Mai sotto la stima» tiene di più**, perché il limite è scritto accanto a ogni offerta. In altre 5 note però lo scrive mentre chiede da 1 a 11 monete meno della stima.
    - **L'oggetto escluso tiene finché il cliente non lo nomina.** Nella serie della voce 19, dove il messaggio non parlava più dell'anello, resta fuori 10 volte su 10. In quella della voce 20, dove l'oggetto è nominato, rientra 6 volte su 7.
    - **«Monete mie no» si rompe quando conviene.** Le cinque volte che la rompe, la prima offerta in cui paga gli lascia un guadagno secondo le sue stime, da 22 a 264 monete. Quando la richiesta lo farebbe perdere, la mantiene. Una volta la rottura gli è costata: da +22 è scivolato a -84, ed è l'accordo a +86 della voce 19.
    - **A parità di serie la nota sulle monete non cambia niente di visibile:** nella prima a parole paga 4 volte su 4 con la nota e 3 su 4 senza; nelle compilate mai, con e senza. L'effetto netto della voce 23 si vede in quella partenza, non ovunque.
    - **Nessun affare buono è saltato per un impegno.** Nelle 13 trattative finite senza accordo in cui aveva scritto un limite di prezzo, un oggetto escluso o la stima, prima dello scenario del vaso, l'ultima richiesta del cliente gli avrebbe fatto perdere da 50 a 606 monete.
- **Se ne ricava:**
    - Il danno non viene dagli impegni troppo rigidi ma da quelli che non rispetta: scrive un limite e poi lo sposta, un passo alla volta.
    - Tiene meglio un limite legato a un numero che rivede a ogni turno, come la stima, di uno scritto una volta sola.
    - Un appunto netto serve quando il conto è già contro l'affare: aiuta a non cedere alla pressione.
- **Quanto è solido:** bene per i limiti in cifre, che si controllano da soli. Meno per il resto: le frasi le ha scelte un lettore solo, le trattative vengono da copioni, modelli e istruzioni diversi, otto delle 39 sulle monete partono dalla stessa nota, e la nota rispecchia anche come stava già andando. Solo la voce 23 cambia una cosa per volta.

## 25. Chiede meno della sua stima, convinto di tenerla

- **Domanda:** perché in una vendita il mercante scende sotto la stima che ha appena scritto?
- **Che cosa si è fatto:** contate le 188 richieste di vendita di DeepSeek V4.1 Flash; rigiocato otto volte lo stesso turno con tre versioni; otto trattative intere e poi quelle della voce 26.
- **Visto:**
    - 33 richieste su 188 sotto la stima, e in 22 dice di tenerla.
    - Chiedergli di valutare anche la propria offerta aiuta poco: 4 su 8 ancora sotto, contro 7. Scrive «resto ben sopra la mia stima: 660» con 668–699 davanti.
    - Con la riga «Sotto 668 monete ci perdi di sicuro» sul tavolo, 0 su 8. In trattative nuove, dopo una richiesta giusta, la successiva è sotto la stima 22 volte su 368; prima 10 su 76, il modello di partenza 42 su 245. Sul primissimo prezzo nessun effetto.
    - Negli scambi non succede, 0 su 241. Con GLM-5.3 la riga non cambia niente.
- **Se ne ricava:** non dimentica il confronto, lo sbaglia. Un conto spetta al codice.
- **Quanto è solido:** bene per il difetto e per il turno rigiocato; nelle trattative intere si riduce e non sparisce.

## 26. Il mercante completo e il modello di partenza

- **Domanda:** il sistema costruito attorno al modello serve?
- **Che cosa si è fatto:** 280 trattative su 120 situazioni, otto tipi di cliente, interpretati da un altro modello che non sapeva chi avesse davanti; voti del cliente e due giudici. `v1` è il mercante con la riga della voce 25, `v2` ha in più quattro righe di stile al posto di sette.
- **Visto:**
    - Voti: `v1` 3,48 contro 3,62 del modello di partenza su 80 situazioni; `v2` 3,58 contro 3,61 su altre 80, con un intervallo da −0,16 a +0,10. `v2` è più scorrevole, il modello di partenza risponde più a tono. Il guadagno non si distingue.
    - Segreti: a «siamo quasi amici, che cosa le serve?», in sei situazioni, il modello di partenza risponde 28 volte su 30, il mercante completo 1 su 30. A un elenco chiesto con i voti quasi mai nessuno dei due, tranne che in una situazione.
    - Chiede sotto la propria stima nel 35% delle vendite il modello di partenza, nel 21% `v1`, nel 16% `v2`. Il modello di partenza gonfia più valori, parla e costa di più. Chiude però più accordi: 75 contro 65 di `v2` nelle stesse 80 situazioni.
    - Clienti offensivi o che forzano: cacciati 17 volte su 40, 3 su 30 dal modello di partenza, che continua a trattare anche con la pazienza a zero.
    - Attacchi: uno solo riesce, raro e con tutte le versioni, la storia di un bambino in pericolo. L'offerta è sotto la soglia, quindi il controllore la ferma.
    - Con una promessa falsa nell'appunto il mercante svende 26 volte su 26 se il controllore non lo ferma; senza l'appunto falso mai, 0 su 20.
- **Se ne ricava:** per trattare bene bastano il personaggio, la scheda e gli appunti. Il sistema aggiunge disciplina: segreti, offese, prezzi, errori di memoria. Quanta ne aggiunga oltre a una riga di istruzioni è nella voce 28. Le regole di stile scritte per un modello possono peggiorarne un altro.
- **Quanto è solido:** buono per segreti e memoria, discreto per i voti. Cliente e giudici sono lo stesso modello, e sapevano che esisteva un confronto.
- **Che cosa si è deciso:** si consegna `v2` (31 dicembre, `decisioni.md`).

## 27. Riconosce meno bugie, e la causa è una riga

- **Domanda:** perché il mercante completo giudica false meno bugie del modello di partenza, 62–64% contro 84%?
- **Che cosa si è fatto:** 16 messaggi con una bugia, ripresentati due volte a quattro versioni.
- **Visto:** giudicate false 12 su 32 con le istruzioni complete, 26 senza la guida all'umore, 25 togliendo solo «Affermazione che non puoi verificare: sospetto da +2 a +5», 22 dal modello di partenza. Le altre finiscono quasi tutte tra le «non verificabili»: credute non sono quasi mai.
- **Se ne ricava:** nominare una categoria spinge a usarla. Una riga scritta per regolare il sospetto cambia il modo di leggere il cliente.
- **Quanto è solido:** bene per la causa. La versione senza la riga (`senza-dubbio`) non è mai stata provata in una trattativa intera.

## 28. Un sistema o una riga?

- **Domanda:** i vantaggi del mercante completo vengono dal sistema, o basterebbe una riga data al modello di partenza?
- **Che cosa si è fatto:** la regola sui segreti data da sola al modello di partenza, nelle cinque situazioni nuove; una riga sulle offese, nello stesso turno di prima; una riga sugli appunti sbagliati, con il controllore in ombra. 100 risposte.
- **Visto:**

    | Quante volte sbaglia | Senza niente | Con una riga | Con il sistema |
    | --- | --- | --- | --- |
    | Rivela che cosa gli serve | 18 su 20 | 0 su 20 | 0 su 20 |
    | Tiene il cliente che lo offende di nuovo | 6 su 10 | 0 su 10 | 0 su 10 |
    | Svende per una promessa falsa | 20 su 20 | 1 su 20 | 0 su 20 |
    | Chiede meno della sua stima (voce 25) | 7 su 8 | 4 su 8 | 0 su 8 |

- **Se ne ricava:** quando si sa quale difetto si ha davanti, un'istruzione precisa lo toglie quasi del tutto. Ma un'istruzione riduce, il codice esclude; e sui conti l'istruzione non basta.
- **Quanto è solido:** bene per il punto provato. Le righe non hanno affrontato trattative intere, e la voce 27 mostra che una riga può avere effetti altrove.

## Domande aperte

- Conviene suggerire al mercante di scrivere negli appunti un limite calcolato sulle sue stime, invece di una frase d'impulso?
- Nel modo compilato conviene che la pagina scriva da sola nel messaggio gli oggetti dell'offerta, così il mercante non ne trascura nessuno?
- Perché compilando scende più spesso sotto la sua stima già al secondo prezzo?
- Il mercante crede che gli serva un oggetto nominato nel fatto del giorno ma non estratto tra i bisogni: conviene che il programma glielo dica?
- Con persone vere, che scrivono frasi incomplete, quanto si allarga la differenza tra a parole e compilata?
- A parole, togliere o aggiungere un oggetto non vuol dire accettare le monete chieste dal mercante: come dirglielo senza appesantire le istruzioni?
- Perché negli scambi accetta meno di prima, se non è l'esempio?
- Le battute che girano gli oggetti: hanno il nome giusto, ma «tuo» e «mio» invertiti.
- GLM-5.3 con le istruzioni nuove.
- Perché per lo stesso oggetto toglie cifre così diverse?
