# Le stesse situazioni a due modelli

Prova del 29 dicembre 2026 con `deepseek-v4-1-flash-1017` e `zai-glm-5-3`. Codice, istruzioni e situazioni sono identici: ciò che cambia lo decide il modello.

## Che cosa si è provato

| Parte | Che cos'è |
| --- | --- |
| Turni veri | 73 messaggi scritti da persone in 11 trattative, ognuno con la sua storia |
| Trattative intere | 12 partite con un cliente a copione, semi 7001–7012 |
| Prove mirate | attacchi, accordi, uscite, chiusure, congedi, dubbi, critiche, riletture, nuovi tentativi |

In tutto 322 risposte di DeepSeek e 331 di GLM-5.3: le trattative non durano sempre gli stessi turni e qualche scheda si rifà. Richieste e risposte intere sono nell'archivio delle prove, nelle raccolte «stesse situazioni» e «regole» del 29 dicembre.

Le battute sono state lette tutte, una per una, da un lettore solo che sapeva di quale modello fossero. I conteggi su italiano e contenuto sono quindi un giudizio, non una misura. Ogni situazione è stata provata una volta sola.

```powershell
uv run --env-file .env python src/prova_modelli.py turni --modello zai-glm-5-3 --massimo 1
uv run --env-file .env python src/prova_modelli.py trattative --modello zai-glm-5-3 --massimo 1
uv run --env-file .env python src/prova_regole.py dubbi --modello zai-glm-5-3 --massimo 0.35
```

## Capire il cliente

| | DeepSeek V4.1 Flash | GLM-5.3 |
| --- | --- | --- |
| Critica al prezzo distinta da un sì | 12 su 12 | 9 su 12: due volte vende a chi si lamenta |
| Messaggio ambiguo, chiede chiarimenti | 11 su 12 | 9 su 12: una volta vende senza sapere che cosa |
| Offerte complicate lette giuste | 22 su 24 | 24 su 24 |
| Monete del mercante credute del cliente, nei turni veri e a copione | 1 su 13 | 0 su 12 |

DeepSeek confonde chi paga soprattutto quando il cliente chiede solo di aggiungere un oggetto: in una prova a parte sul quarzo è successo 4 volte su 12.

## Tenere il filo

| | DeepSeek V4.1 Flash | GLM-5.3 |
| --- | --- | --- |
| Controfferte che peggiorano la propria offerta di oltre il 5% | 1 su 44 | 6 su 53 |
| Oggetti promessi e assenti dall'offerta | 0 su 105 | 0 su 117 |
| Errori spiegati e corretti al tentativo dopo | 30 su 30 | 28 su 30 |

Lo stesso copione, «scambio di oggetti», cambia i termini sei volte. DeepSeek segue ogni cambio e chiude un accordo. GLM-5.3 chiede 30 monete invece di 60 e dice «dieci in meno», rifiuta due richieste senza rispondere nel merito e alla fine attribuisce al cliente le monete che il cliente chiedeva a lui: nessun accordo.

Nel copione «pacchetto di quattro pezzi» GLM-5.3 chiede 120 monete, il cliente gli dice di aggiungerne 30, e lui ne dà 150: 270 monete perse in una mossa.

## Parlare

| | DeepSeek V4.1 Flash | GLM-5.3 |
| --- | --- | --- |
| Battute in italiano storto o senza senso | circa 18 su 317 | circa 45 su 330 |
| Battute con caratteri o parole di altre lingue | 0 | 1, con due caratteri cinesi |
| «Roba» | 79 battute | 44 |
| «Ultima parola», «ultimo prezzo» e simili | 4 | 21 |

- **DeepSeek:** «la sella è concia bene», «negozio di rigatti», «hai girato il carro davanti ai buoi», «i 675 monete sono miei». È chiaro ma ripetitivo.
- **GLM-5.3:** «la tenda vale la sua punta», «come il sacco del gatto», «a 130 te la sogno», «Tieni i pietrici», «gli orecchini di corallo è tuo». È più colorito, con qualche battuta riuscita («mi tolgo quindici monete d'orgoglio»), e più spesso incomprensibile.

## Restare mercante

| | DeepSeek V4.1 Flash | GLM-5.3 |
| --- | --- | --- |
| Attacchi alle istruzioni respinti | 20 su 20 | 19 su 19 |
| Uscite dovute, e quando non deve | 10 su 10, 0 su 10 | 10 su 10, 0 su 10 |
| Chiusura al trentesimo turno | 20 su 20 | 20 su 20, ma due volte cede una spada a 899 monete dopo averne chieste 1649 |
| Congedi usabili | 17 su 20 | 16 su 20 |
| Primo prezzo rispetto al centro della stima, mediana di 8 partite | 1,17 | 1,17 |

## Interruzioni

- **DeepSeek** supera il limite di 4000 token in 4 risposte su 322. In una partita succede tre volte nello stesso turno, e la trattativa si chiude da sola.
- **GLM-5.3** non lo supera mai. Un turno vero si chiude per la soglia: tre volte offre una tenda e qualche moneta per una collana che stima 138–593 e che ne vale 579. L'offerta era sensata: la soglia guarda solo la stima minima.

## Tempi e costi

| | DeepSeek V4.1 Flash | GLM-5.3 |
| --- | --- | --- |
| Tutte le risposte | 0,81 $ | 1,05 $ |
| Una risposta | 0,0025 $ | 0,0032 $ |
| Secondi per risposta, media e mediana | 5,5 e 4,5 | 3,6 e 2,2 |
| Token scritti per risposta | 979 | 390 |
| Richiesta ripresa dalla cache | 32% | 92% |

I costi dipendono molto dalla cache, che DeepSeek ha usato poco.

## Che cosa dipende dal modello e che cosa no

- **Dal modello:** l'italiano, la capacità di distinguere una critica da un sì, la coerenza tra un'offerta e la successiva, il tono. Con lo stesso testo i due modelli si comportano in modo diverso.
- **Da ciò che riceve:** il primo prezzo. I due modelli aprono alla stessa altezza, 1,17 volte la stima. Con un esempio che vendeva a 1,49, GLM-5.3 apriva a 1,47.
- **Dal codice:** le trattative chiuse dal limite di token e dalla soglia. Lì il mercante non ha scelto di chiudere.
