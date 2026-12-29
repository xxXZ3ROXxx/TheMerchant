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
- **Quanto è solido:** poco. Un turno solo, 7 schede contro 9: una differenza piccola non si vedrebbe.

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
- **Quanto è solido:** poco, una partita per modo. Che le mosse siano così simili però conferma la voce 13.

## Domande aperte

- Se anche con l'offerta compilata il mercante deve scrivere chi dà che cosa, smette di girare la direzione delle monete?
- Con persone vere, che scrivono frasi incomplete, quanto si allarga la differenza tra a parole e compilata?
- A parole, togliere o aggiungere un oggetto non vuol dire accettare le monete chieste dal mercante: come dirglielo senza appesantire le istruzioni?
- Perché negli scambi accetta meno di prima, se non è l'esempio?
- Le battute che girano gli oggetti: hanno il nome giusto, ma «tuo» e «mio» invertiti.
- GLM-5.3 con le istruzioni nuove.
- Perché per lo stesso oggetto toglie cifre così diverse?
