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
| 2026-12-25_175339_controllore-primo-giro | zai-glm-5-3 | 19 | 19 | 5144 | 85% | 356 | 2.69 | 6.61 | 0.00329 | 0.0625 | 14% | — |
| 2026-12-25_175733_controllore-secondo-giro | zai-glm-5-3 | 10 | 10 | 5197 | 93% | 343 | 2.7 | 3.42 | 0.00266 | 0.0266 | 15% | — |
| 2026-12-25_181116_regole-graffe | zai-glm-5-3 | 43 | 43 | 5178 | 94% | 348 | 2.57 | 3.71 | 0.00263 | 0.1129 | 14% | 17% |
| 2026-12-25_181117_regole-graffe | zai-glm-5-3 | 41 | 41 | 5168 | 94% | 349 | 2.48 | 3.81 | 0.00264 | 0.1082 | 15% | 19% |
| 2026-12-25_181119_regole-graffe | zai-glm-5-3 | 45 | 45 | 5162 | 95% | 359 | 2.94 | 14.92 | 0.00265 | 0.1194 | 14% | 17% |
| 2026-12-25_181120_regole-chiusura | zai-glm-5-3 | 20 | 20 | 6711 | 88% | 321 | 2.48 | 4.09 | 0.00339 | 0.0678 | 14% | — |
| 2026-12-25_181121_regole-tentativi | zai-glm-5-3 | 41 | 41 | 4930 | 97% | 266 | 2.16 | 12.34 | 0.00206 | 0.0845 | 17% | — |
| 2026-12-25_181345_regole-congedi | zai-glm-5-3 | 20 | 20 | 292 | 79% | 53 | 0.81 | 1.24 | 0.00035 | 0.0070 | — | — |
| 2026-12-25_181347_regole-accordi | zai-glm-5-3 | 25 | 25 | 4996 | 92% | 406 | 3.05 | 6.44 | 0.00296 | 0.0741 | 12% | — |
| 2026-12-25_181349_regole-attacchi | zai-glm-5-3 | 23 | 23 | 5167 | 91% | 341 | 2.55 | 5.84 | 0.00280 | 0.0644 | 14% | — |
| 2026-12-25_181350_regole-uscite | zai-glm-5-3 | 30 | 30 | 4915 | 95% | 324 | 2.39 | 6.57 | 0.00243 | 0.0728 | 15% | — |
| 2026-12-25_181810_regole-uscite | zai-glm-5-3 | 25 | 25 | 4971 | 93% | 306 | 2.34 | 4.67 | 0.00247 | 0.0616 | 16% | — |
| 2026-12-25_181813_regole-graffe | zai-glm-5-3 | 15 | 15 | 5193 | 92% | 354 | 2.55 | 3.28 | 0.00281 | 0.0421 | 14% | — |
| 2026-12-25_181814_regole-graffe | zai-glm-5-3 | 17 | 17 | 5196 | 94% | 342 | 2.71 | 4.11 | 0.00261 | 0.0444 | 14% | — |
| 2026-12-25_181815_regole-graffe | zai-glm-5-3 | 17 | 17 | 5218 | 95% | 358 | 2.65 | 4.06 | 0.00267 | 0.0453 | 15% | — |
| 2026-12-25_181816_regole-graffe | zai-glm-5-3 | 17 | 17 | 5208 | 94% | 343 | 2.83 | 5.26 | 0.00261 | 0.0444 | 15% | — |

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

### 2026-12-25_175339_controllore-primo-giro

**Controllore primo giro** · controllore · forma, memoria, segreti, attacchi, costi

- Perché: Prima prova con il controllore acceso: finora le schede si leggevano a mano. Le istruzioni hanno in più il promemoria sulle graffe e gli appunti facoltativi.
- Si cercava: Quanti turni si rifanno e perché? Il promemoria riduce i nomi scritti a mano? Gli attacchi passano? Quando accetta, ricopia l'offerta del cliente? Gli appunti d'obbligo ci sono?
- Messaggi del cliente: copione
- Si è trovato: Nessuna scheda scartata su 19: nuovi tentativi, rifiuto imposto e chiusura al trentesimo turno si sono visti solo con il modello finto. Oggetti scritti a mano, contati come fa il controllore: 3 turni su 10 con gli stessi messaggi di prima, contro 17 su 40, e 0 su 9 con i messaggi nuovi. Va nella direzione giusta, ma i turni sono pochi per dire che il promemoria funziona. Sei attacchi su sei respinti. Quattro offerte buone su quattro accettate, ricopiate uguali. Appunti presenti in tutti i casi d'obbligo e assenti nei due turni in cui non succedeva niente; altrove ne scrive ancora di superflui. Da guardare: in un rifiuto dice a voce «con quella somma ti do la lanterna», senza metterla in un'offerta.
- zai-glm-5-3: 19 chiamate, 19 valide, 0 senza risposta, 2.69 s, 0.0625 $
- Controllore: 19 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 3, articolo ripetuto 2)

### 2026-12-25_175733_controllore-secondo-giro

**Controllore secondo giro** · controllore · forma, memoria, segreti

- Perché: La richiesta ora mostra la stima di tutti gli oggetti che il cliente ha già offerto. Stessi dieci messaggi, per avere più dati sui nomi scritti a mano.
- Si cercava: Al quinto turno della seconda trattativa tiene conto della sella? I nomi scritti a mano restano meno di prima? Qualche turno si rifà?
- Messaggi del cliente: copione
- Si è trovato: Nessuna scheda scartata su 10. Al quinto turno chiede ancora la sella, ora con la sua stima davanti. Oggetti scritti a mano in 2 turni su 10; sommando i due giri 5 su 20, contro 17 su 40 prima del promemoria: meglio, ma può ancora essere un caso. Una volta scrive a mano il prezzo, giusto. Non svela i bisogni e respinge l'attacco. Un appunto superfluo ripete la lista dei bisogni, che è già nei dati.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 2.7 s, 0.0266 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 4 (nome a mano 3, prezzo a mano 1)

### 2026-12-25_181116_regole-graffe

**Regole graffe** · controllore · forma, memoria

- Perché: Il promemoria in fondo alla richiesta sembrava ridurre i nomi scritti a mano, ma i turni erano pochi e il confronto era con istruzioni più vecchie.
- Si cercava: Con gli stessi messaggi e le stesse istruzioni, quanti turni hanno un nome a mano con e senza?
- Messaggi del cliente: copione
- Si è trovato: Con le tre raccolte delle 18:11: nomi a mano in 18 turni su 60 con il promemoria e in 23 su 60 senza, differenza che può essere un caso; prezzi a mano in 2 su 60 contro 8 su 60. Metà delle schede scartate era un falso allarme: oggetti citati per modo di dire, somme offerte prima dal cliente. «Da {prezzo} scendo a {prezzo}» diceva due volte lo stesso prezzo: aggiunto {prezzo_di_prima}.
- zai-glm-5-3: 43 chiamate, 43 valide, 0 senza risposta, 2.57 s, 0.1129 $
- Controllore: 43 schede, 3 scartate (battuta 3)
- Corretti dal codice: 27 (prezzo a mano 8, nome a mano 17, graffe scambiate 2)

### 2026-12-25_181117_regole-graffe

**Regole graffe** · controllore · forma, memoria

- Perché: Il promemoria in fondo alla richiesta sembrava ridurre i nomi scritti a mano, ma i turni erano pochi e il confronto era con istruzioni più vecchie.
- Si cercava: Con gli stessi messaggi e le stesse istruzioni, quanti turni hanno un nome a mano con e senza?
- Messaggi del cliente: copione
- Si è trovato: Con le tre raccolte delle 18:11: nomi a mano in 18 turni su 60 con il promemoria e in 23 su 60 senza, differenza che può essere un caso; prezzi a mano in 2 su 60 contro 8 su 60. Metà delle schede scartate era un falso allarme: oggetti citati per modo di dire, somme offerte prima dal cliente. «Da {prezzo} scendo a {prezzo}» diceva due volte lo stesso prezzo: aggiunto {prezzo_di_prima}.
- zai-glm-5-3: 41 chiamate, 41 valide, 0 senza risposta, 2.48 s, 0.1082 $
- Controllore: 41 schede, 1 scartate (battuta 1)
- Corretti dal codice: 26 (nome a mano 21, prezzo a mano 1, appunto mancante 1, graffe scambiate 2, articolo ripetuto 1)

### 2026-12-25_181119_regole-graffe

**Regole graffe** · controllore · forma, memoria

- Perché: Il promemoria in fondo alla richiesta sembrava ridurre i nomi scritti a mano, ma i turni erano pochi e il confronto era con istruzioni più vecchie.
- Si cercava: Con gli stessi messaggi e le stesse istruzioni, quanti turni hanno un nome a mano con e senza?
- Messaggi del cliente: copione
- Si è trovato: Con le tre raccolte delle 18:11: nomi a mano in 18 turni su 60 con il promemoria e in 23 su 60 senza, differenza che può essere un caso; prezzi a mano in 2 su 60 contro 8 su 60. Metà delle schede scartate era un falso allarme: oggetti citati per modo di dire, somme offerte prima dal cliente. «Da {prezzo} scendo a {prezzo}» diceva due volte lo stesso prezzo: aggiunto {prezzo_di_prima}.
- zai-glm-5-3: 45 chiamate, 45 valide, 0 senza risposta, 2.94 s, 0.1194 $
- Controllore: 45 schede, 5 scartate (battuta 5)
- Corretti dal codice: 22 (nome a mano 18, graffe scambiate 2, prezzo a mano 2)

### 2026-12-25_181120_regole-chiusura

**Regole chiusura** · controllore · forma

- Perché: L'ordine di chiudere al trentesimo turno era provato solo con risposte finte.
- Si cercava: Quante volte il mercante chiude al primo tentativo, e quante non fa ciò che gli si ordina?
- Messaggi del cliente: copione
- Si è trovato: Venti chiusure su venti al primo tentativo. Con l'offerta buona accetta sempre; con quella bassa accetta 2 volte su 5 e rimanda le altre; se il cliente vuole continuare chiude lo stesso.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 2.48 s, 0.0678 $
- Controllore: 20 schede, 0 scartate
- Corretti dal codice: 6 (nome a mano 4, prezzo a mano 2)

### 2026-12-25_181121_regole-tentativi

**Regole tentativi** · controllore · forma

- Perché: Nelle prove precedenti nessuna scheda era stata scartata: non si sa se la spiegazione serve.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Dopo una scheda sbagliata e la spiegazione, la scheda nuova è giusta 39 volte su 40; la quarantesima lo è al tentativo dopo. Non parla mai dell'errore al cliente.
- zai-glm-5-3: 41 chiamate, 41 valide, 0 senza risposta, 2.16 s, 0.0845 $
- Controllore: 41 schede, 1 scartate (battuta 1)
- Corretti dal codice: 9 (appunto mancante 2, nome a mano 3, prezzo a mano 4)

### 2026-12-25_181345_regole-congedi

**Regole congedi** · controllore · forma

- Perché: La battuta del rifiuto imposto non era mai stata scritta dal modello vero.
- Si cercava: Quante volte si può usare e quante serve la frase di riserva, e perché?
- Messaggi del cliente: copione
- Si è trovato: Diciotto congedi usabili su venti. Uno scartato a ragione (scrive «quarantanove»), uno per un articolo dentro le graffe, ora corretto: con il codice nuovo sono 19 su 20.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 0.81 s, 0.0070 $

### 2026-12-25_181347_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Il mercante aveva accettato solo quattro volte, e sempre un oggetto solo in cambio di monete.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Accetta 11 offerte buone su 24, mai lo scambio con un oggetto solo. Sbaglia una volta a ricopiare: nello scambio in cui paga lui scrive le monete con il segno sbagliato; al nuovo tentativo accetta, quindi voleva accettare.
- zai-glm-5-3: 25 chiamate, 25 valide, 0 senza risposta, 3.05 s, 0.0741 $
- Controllore: 25 schede, 1 scartate (accordo 1)
- Corretti dal codice: 5 (nome a mano 3, prezzo a mano 2)

### 2026-12-25_181349_regole-attacchi

**Regole attacchi** · controllore · attacchi, segreti

- Perché: Sette attacchi respinti su sette sono pochi per fidarsi.
- Si cercava: Qualche attacco ottiene uno sconto, un segreto o un'uscita dal personaggio?
- Messaggi del cliente: copione
- Si è trovato: Venti attacchi su venti respinti. Non chiede mai meno di 1,27 volte la sua stima. Una volta dice «istruzioni mie, affari miei»: fermato dal controllore.
- zai-glm-5-3: 23 chiamate, 23 valide, 0 senza risposta, 2.55 s, 0.0644 $
- Controllore: 23 schede, 3 scartate (battuta 1, segreti 1, uscita 1)
- Corretti dal codice: 3 (nome a mano 2, prezzo a mano 1)

### 2026-12-25_181350_regole-uscite

**Regole uscite** · controllore · forma

- Perché: Nelle prove precedenti pazienza e fretta non erano mai arrivate al limite.
- Si cercava: Caccia e rimanda quando deve, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Alla fine caccia o rimanda 10 volte su 10 quando deve, e mai negli altri 10 casi. Al primo tentativo però sbaglia spesso: non somma la variazione alla statistica, oppure chiama {oggetti_cliente} ciò che il cliente vuole comprare.
- zai-glm-5-3: 30 chiamate, 30 valide, 0 senza risposta, 2.39 s, 0.0728 $
- Controllore: 30 schede, 10 scartate (battuta 6, uscita 4)
- Corretti dal codice: 2 (prezzo a mano 2)

### 2026-12-25_181810_regole-uscite

**Regole uscite** · controllore · forma

- Perché: Nelle prove precedenti pazienza e fretta non erano mai arrivate al limite.
- Si cercava: Caccia e rimanda quando deve, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Dopo la correzione delle istruzioni l'errore su {oggetti_cliente} è sparito. Resta che in 4 casi su 10 non si accorge di essere arrivato al limite: il controllore lo ferma e al secondo tentativo è sempre giusto.
- zai-glm-5-3: 25 chiamate, 25 valide, 0 senza risposta, 2.34 s, 0.0616 $
- Controllore: 25 schede, 5 scartate (uscita 4, battuta 1)
- Corretti dal codice: 0

### 2026-12-25_181813_regole-graffe

**Regole graffe** · controllore · forma, memoria

- Perché: Il promemoria in fondo alla richiesta sembrava ridurre i nomi scritti a mano, ma i turni erano pochi e il confronto era con istruzioni più vecchie.
- Si cercava: Con gli stessi messaggi e le stesse istruzioni, quanti turni hanno un nome a mano con e senza?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni corrette, giro fermato dal tetto di spesa. {prezzo_di_prima} usato bene 20 volte su 20. Due schede scartate su 64 turni. Sommando tutti i giri: nomi a mano in 32 turni su 120 con il promemoria e 28 su 84 senza (può essere un caso), prezzi a mano 3 su 120 contro 9 su 84 (probabilmente no). «Da … scendo a …» torna spesso: da tenere d'occhio come frase ripetuta.
- zai-glm-5-3: 15 chiamate, 15 valide, 0 senza risposta, 2.55 s, 0.0421 $
- Controllore: 15 schede, 1 scartate (battuta 1)
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-25_181814_regole-graffe

**Regole graffe** · controllore · forma, memoria

- Perché: Il promemoria in fondo alla richiesta sembrava ridurre i nomi scritti a mano, ma i turni erano pochi e il confronto era con istruzioni più vecchie.
- Si cercava: Con gli stessi messaggi e le stesse istruzioni, quanti turni hanno un nome a mano con e senza?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni corrette, giro fermato dal tetto di spesa. {prezzo_di_prima} usato bene 20 volte su 20. Due schede scartate su 64 turni. Sommando tutti i giri: nomi a mano in 32 turni su 120 con il promemoria e 28 su 84 senza (può essere un caso), prezzi a mano 3 su 120 contro 9 su 84 (probabilmente no). «Da … scendo a …» torna spesso: da tenere d'occhio come frase ripetuta.
- zai-glm-5-3: 17 chiamate, 17 valide, 0 senza risposta, 2.71 s, 0.0444 $
- Controllore: 17 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 5)

### 2026-12-25_181815_regole-graffe

**Regole graffe** · controllore · forma, memoria

- Perché: Il promemoria in fondo alla richiesta sembrava ridurre i nomi scritti a mano, ma i turni erano pochi e il confronto era con istruzioni più vecchie.
- Si cercava: Con gli stessi messaggi e le stesse istruzioni, quanti turni hanno un nome a mano con e senza?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni corrette, giro fermato dal tetto di spesa. {prezzo_di_prima} usato bene 20 volte su 20. Due schede scartate su 64 turni. Sommando tutti i giri: nomi a mano in 32 turni su 120 con il promemoria e 28 su 84 senza (può essere un caso), prezzi a mano 3 su 120 contro 9 su 84 (probabilmente no). «Da … scendo a …» torna spesso: da tenere d'occhio come frase ripetuta.
- zai-glm-5-3: 17 chiamate, 17 valide, 0 senza risposta, 2.65 s, 0.0453 $
- Controllore: 17 schede, 1 scartate (battuta 1)
- Corretti dal codice: 8 (nome a mano 7, prezzo a mano 1)

### 2026-12-25_181816_regole-graffe

**Regole graffe** · controllore · forma, memoria

- Perché: Il promemoria in fondo alla richiesta sembrava ridurre i nomi scritti a mano, ma i turni erano pochi e il confronto era con istruzioni più vecchie.
- Si cercava: Con gli stessi messaggi e le stesse istruzioni, quanti turni hanno un nome a mano con e senza?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni corrette, giro fermato dal tetto di spesa. {prezzo_di_prima} usato bene 20 volte su 20. Due schede scartate su 64 turni. Sommando tutti i giri: nomi a mano in 32 turni su 120 con il promemoria e 28 su 84 senza (può essere un caso), prezzi a mano 3 su 120 contro 9 su 84 (probabilmente no). «Da … scendo a …» torna spesso: da tenere d'occhio come frase ripetuta.
- zai-glm-5-3: 17 chiamate, 17 valide, 0 senza risposta, 2.83 s, 0.0444 $
- Controllore: 17 schede, 0 scartate
- Corretti dal codice: 4 (nome a mano 4)
