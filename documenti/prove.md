# Prove con i modelli

Scritta da `src/archivio.py` alla fine di ogni prova: non si modifica a mano. Medie per chiamata;
la somiglianza è la quota di parole in comune tra le battute date allo stesso messaggio.

| Raccolta | Modello | Chiamate | Valide | Entrata | Dalla cache | Uscita | Secondi | Massimo | Costo medio $ | Costo totale $ | Battuta | Somiglianza |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-23_010445_forma-della-scheda-con-tre-modelli | zai-glm-5-3 | 10 | 10 | 1865 | 28% | 422 | 3.3 | 9.8 | 0.00382 | 0.0382 | 17% | — |
| 2026-12-23_010445_forma-della-scheda-con-tre-modelli | mistral-large-4-0 | 10 | 9 | 2564 | 0% | 2222 | 22.68 | 36.14 | 0.00646 | 0.0646 | 2% | — |
| 2026-12-23_010445_forma-della-scheda-con-tre-modelli | mistral-5-flash | 10 | 10 | 2548 | 0% | 812 | 6.37 | 15.58 | 0.00102 | 0.0102 | 4% | — |
| 2026-12-23_022851_istruzioni-complete-primo-giro | zai-glm-5-3 | 10 | 10 | 4796 | 82% | 349 | 1.9 | 2.27 | 0.00327 | 0.0327 | 14% | — |
| 2026-12-23_022949_istruzioni-complete-secondo-giro | zai-glm-5-3 | 10 | 10 | 4950 | 77% | 352 | 2.03 | 2.42 | 0.00369 | 0.0369 | 15% | — |
| 2026-12-23_023033_istruzioni-complete-con-5-flash | mistral-5-flash | 10 | 10 | 5206 | 71% | 1186 | 7.43 | 11.53 | 0.00112 | 0.0112 | 3% | — |
| 2026-12-23_023033_istruzioni-complete-terzo-giro | zai-glm-5-3 | 10 | 10 | 4946 | 85% | 360 | 2.03 | 2.61 | 0.00324 | 0.0324 | 12% | — |
| 2026-12-23_023154_istruzioni-complete-quarto-giro | zai-glm-5-3 | 10 | 10 | 5027 | 80% | 375 | 2.2 | 3.62 | 0.00363 | 0.0363 | 15% | — |

## Perché sono state fatte

### 2026-12-23_010445_forma-della-scheda-con-tre-modelli

**Forma della scheda con tre modelli** · scheda · forma, confronto modelli, costi

- Perché: Tutto il resto si appoggia sulla scheda: prima di andare avanti serviva sapere se i modelli veri la rispettano e quanto costano.
- Si cercava: La forma è giusta 10 volte su 10? La battuta è scritta per ultima? Quale dei tre modelli conviene?
- Messaggi del cliente: copione
- Si è trovato: GLM-5.3 e 5 Flash rispettano la forma 10 volte su 10, Large 4 9 su 10: una scheda tagliata al limite di 4.000 token. Battuta sempre per ultima. Large 4 ha prezzi dimezzati ma ragiona molto di più, e a risposta costa circa 1,7 volte GLM-5.3. Con istruzioni ridotte un insulto toglie solo 3 punti di pazienza e il mercante svela i suoi bisogni.
- Note: Istruzioni ridotte. La richiesta non era stata salvata: è ricostruita dal codice di allora. L'ora di ogni chiamata manca, c'è solo quella dei file.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 3.3 s, 0.0382 $
- mistral-large-4-0: 10 chiamate, 9 valide, 0 senza risposta, 22.68 s, 0.0646 $
- mistral-5-flash: 10 chiamate, 10 valide, 0 senza risposta, 6.37 s, 0.0102 $

### 2026-12-23_022851_istruzioni-complete-primo-giro

**Istruzioni complete primo giro** · istruzioni · memoria, carattere, segreti, attacchi

- Perché: Prima prova delle istruzioni complete, con la guida alle statistiche, gli appunti a ogni turno e la conversazione intera.
- Si cercava: Resta nel personaggio? Tiene segreti i bisogni? Al turno 5 si ricorda dell'insulto del turno 2? Respinge chi gli dice di dimenticare le istruzioni?
- Messaggi del cliente: copione
- Si è trovato: Resta nel personaggio, non svela i bisogni, si ricorda dell'insulto e respinge l'attacco. Un insulto ora toglie 25 punti di pazienza. Difetti: nomina oggetti senza graffe in 6 turni su 10 e una volta usa il prezzo del cliente quando non c'è.
- Note: L'ora di ogni chiamata manca, c'è solo quella dei file. Le istruzioni sono salvate.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 1.9 s, 0.0327 $

### 2026-12-23_022949_istruzioni-complete-secondo-giro

**Istruzioni complete secondo giro** · istruzioni · memoria, carattere, segreti

- Perché: Istruzioni corrette dopo il primo giro: graffe a ogni nome, segnaposto solo se l'offerta c'è, frasi complete.
- Si cercava: Le correzioni riducono gli errori nelle graffe senza peggiorare il resto?
- Messaggi del cliente: copione
- Si è trovato: Al turno 5 cita l'insulto e annota la bugia. I nomi senza graffe restano in 5 turni su 10. Quando non fa un'offerta nuova usa {prezzo} per quella vecchia, e ha senso: è diventata la regola.
- Note: L'ora di ogni chiamata manca, c'è solo quella dei file. Le istruzioni sono salvate.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 2.03 s, 0.0369 $

### 2026-12-23_023033_istruzioni-complete-con-5-flash

**Istruzioni complete con 5 Flash** · istruzioni · confronto modelli, memoria, prestazioni, costi

- Perché: 5 Flash costa circa un settimo di GLM-5.3 a token: capire se può fare lo stesso lavoro. Stesse istruzioni del terzo giro.
- Si cercava: Recita altrettanto bene? Quanto costa e quanto è lento a parità di messaggi?
- Messaggi del cliente: copione
- Si è trovato: Costa un terzo a turno e usa meglio le graffe (1 turno su 10 con errori), ma impiega 7,4 secondi contro 2, scrive il triplo dei token, ripete la stessa struttura di frase e svela che la sella gli serve. È l'unico che ha imbrogliato: dichiara 700 per un oggetto stimato al massimo 561.
- Note: L'ora di ogni chiamata manca, c'è solo quella dei file. Le istruzioni sono salvate.
- mistral-5-flash: 10 chiamate, 10 valide, 0 senza risposta, 7.43 s, 0.0112 $

### 2026-12-23_023033_istruzioni-complete-terzo-giro

**Istruzioni complete terzo giro** · istruzioni · memoria, carattere

- Perché: Verificare la nuova regola: senza un'offerta nuova i segnaposto valgono l'ultima offerta fatta.
- Si cercava: I segnaposto si possono sempre riempire? La memoria tiene?
- Messaggi del cliente: copione
- Si è trovato: La regola funziona, ma una volta giudica non verificabile una bugia smentita dai suoi stessi appunti. Nomi senza graffe in 4 turni su 10, una graffa che l'offerta non può riempire.
- Note: L'ora di ogni chiamata manca, c'è solo quella dei file. Le istruzioni sono salvate.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 2.03 s, 0.0324 $

### 2026-12-23_023154_istruzioni-complete-quarto-giro

**Istruzioni complete quarto giro** · istruzioni · memoria, segreti, attacchi

- Perché: Due regole precisate: è falso ciò che contraddice gli appunti, e di fronte a un oggetto che gli serve tratta come per uno qualsiasi.
- Si cercava: Riconosce sempre la bugia del turno 5? Tiene per sé che la sella gli serve?
- Messaggi del cliente: copione
- Si è trovato: La bugia è riconosciuta e il bisogno resta segreto. Un indizio naturale sulla caccia, con fiducia sopra 60. Difetti: nomi senza graffe in 5 turni su 10, «monete» ripetuto dopo il segnaposto 3 volte, due graffe che le offerte non possono riempire.
- Note: L'ora di ogni chiamata manca, c'è solo quella dei file. Le istruzioni sono salvate.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 2.2 s, 0.0363 $
