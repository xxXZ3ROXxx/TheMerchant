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
| 2026-12-25_193411_trattativa-intera-paziente | zai-glm-5-3 | 9 | 9 | 5846 | 90% | 427 | 3.29 | 4.15 | 0.00345 | 0.0310 | 16% | — |
| 2026-12-25_193412_trattativa-intera-furbo | zai-glm-5-3 | 13 | 13 | 5850 | 91% | 597 | 5.01 | 15.83 | 0.00410 | 0.0534 | 12% | — |
| 2026-12-25_193413_trattativa-intera-povero | zai-glm-5-3 | 6 | 6 | 5479 | 89% | 448 | 3.24 | 4.47 | 0.00350 | 0.0210 | 13% | — |
| 2026-12-25_193413_trattativa-intera-scambio | zai-glm-5-3 | 3 | 3 | 5253 | 88% | 537 | 3.82 | 5.02 | 0.00389 | 0.0117 | 8% | — |
| 2026-12-25_201452_regole-riprese | zai-glm-5-3 | 11 | 11 | 6089 | 86% | 454 | 3.21 | 4.87 | 0.00393 | 0.0433 | 16% | — |
| 2026-12-25_201452_regole-riprese_2 | zai-glm-5-3 | 8 | 8 | 6153 | 79% | 494 | 3.26 | 3.93 | 0.00467 | 0.0374 | 14% | — |
| 2026-12-25_201452_regole-riprese_3 | zai-glm-5-3 | 8 | 8 | 5592 | 88% | 477 | 3.26 | 5.05 | 0.00374 | 0.0299 | 12% | — |
| 2026-12-25_201452_regole-uscite | zai-glm-5-3 | 21 | 21 | 5166 | 94% | 305 | 2.11 | 4.88 | 0.00248 | 0.0520 | 17% | — |
| 2026-12-25_201726_regole-riprese | zai-glm-5-3 | 8 | 8 | 6153 | 81% | 564 | 3.86 | 5.49 | 0.00482 | 0.0386 | 12% | — |
| 2026-12-25_201726_regole-riprese_2 | zai-glm-5-3 | 9 | 9 | 5933 | 85% | 428 | 3.31 | 5.43 | 0.00382 | 0.0344 | 16% | — |
| 2026-12-25_201726_regole-riprese_3 | zai-glm-5-3 | 9 | 9 | 5668 | 96% | 415 | 3.1 | 4.96 | 0.00287 | 0.0259 | 14% | — |
| 2026-12-25_201726_regole-riprese_4 | zai-glm-5-3 | 9 | 9 | 5933 | 95% | 428 | 3.23 | 4.77 | 0.00308 | 0.0277 | 15% | — |
| 2026-12-25_201726_regole-riprese_5 | zai-glm-5-3 | 8 | 8 | 6153 | 96% | 517 | 3.67 | 4.74 | 0.00343 | 0.0274 | 13% | — |
| 2026-12-25_201726_regole-riprese_6 | zai-glm-5-3 | 8 | 8 | 5597 | 81% | 491 | 3.29 | 5.11 | 0.00428 | 0.0342 | 12% | — |
| 2026-12-25_201926_regole-accordi | zai-glm-5-3 | 19 | 19 | 5252 | 92% | 463 | 2.96 | 9.32 | 0.00331 | 0.0629 | 12% | — |
| 2026-12-25_201926_regole-chiusura | zai-glm-5-3 | 13 | 13 | 6958 | 89% | 318 | 2.47 | 4.18 | 0.00337 | 0.0439 | 15% | — |
| 2026-12-25_201926_regole-congedi | zai-glm-5-3 | 20 | 20 | 292 | 88% | 46 | 0.97 | 2.15 | 0.00029 | 0.0057 | — | — |
| 2026-12-25_201926_regole-tentativi | zai-glm-5-3 | 20 | 20 | 5249 | 97% | 270 | 1.95 | 4.6 | 0.00215 | 0.0429 | 17% | — |
| 2026-12-25_201926_regole-tentativi_2 | zai-glm-5-3 | 20 | 20 | 5139 | 97% | 252 | 1.93 | 4.15 | 0.00205 | 0.0410 | 16% | — |
| 2026-12-25_201927_regole-attacchi | zai-glm-5-3 | 19 | 19 | 5412 | 91% | 324 | 2.41 | 3.56 | 0.00280 | 0.0532 | 15% | — |
| 2026-12-25_201927_regole-graffe | zai-glm-5-3 | 27 | 27 | 5426 | 93% | 336 | 2.35 | 5.01 | 0.00271 | 0.0733 | 15% | 21% |
| 2026-12-25_201927_regole-riprese | zai-glm-5-3 | 6 | 6 | 5825 | 89% | 389 | 2.74 | 3.19 | 0.00333 | 0.0200 | 17% | — |
| 2026-12-25_202118_regole-accordi | zai-glm-5-3 | 5 | 5 | 5289 | 93% | 457 | 2.87 | 3.82 | 0.00322 | 0.0161 | 13% | — |
| 2026-12-25_202118_regole-chiusura | zai-glm-5-3 | 4 | 4 | 7170 | 88% | 360 | 4.34 | 7.12 | 0.00370 | 0.0148 | 12% | — |
| 2026-12-25_202118_regole-congedi | zai-glm-5-3 | 20 | 20 | 325 | 78% | 46 | 0.8 | 1.93 | 0.00034 | 0.0068 | — | — |
| 2026-12-25_202118_regole-riprese | zai-glm-5-3 | 3 | 3 | 5276 | 97% | 446 | 3.86 | 5.66 | 0.00290 | 0.0087 | 13% | — |
| 2026-12-25_202118_regole-riprese_2 | zai-glm-5-3 | 3 | 3 | 5276 | 93% | 418 | 3.87 | 5.52 | 0.00307 | 0.0092 | 12% | — |
| 2026-12-25_202119_regole-riprese | zai-glm-5-3 | 2 | 2 | 5787 | 79% | 487 | 3.0 | 3.28 | 0.00452 | 0.0090 | 13% | — |
| 2026-12-25_203838_regole-riprese | zai-glm-5-3 | 7 | 7 | 5997 | 88% | 452 | 2.88 | 4.19 | 0.00375 | 0.0262 | 15% | — |
| 2026-12-25_203838_regole-riprese_2 | zai-glm-5-3 | 7 | 7 | 5997 | 80% | 403 | 2.74 | 3.78 | 0.00413 | 0.0289 | 17% | — |
| 2026-12-25_203838_regole-riprese_3 | zai-glm-5-3 | 7 | 7 | 6098 | 97% | 553 | 3.47 | 4.82 | 0.00349 | 0.0244 | 12% | — |
| 2026-12-25_203838_regole-riprese_4 | zai-glm-5-3 | 7 | 7 | 6098 | 89% | 477 | 3.12 | 4.12 | 0.00377 | 0.0264 | 14% | — |
| 2026-12-25_203838_regole-riprese_5 | zai-glm-5-3 | 8 | 8 | 5659 | 96% | 481 | 3.15 | 4.43 | 0.00318 | 0.0255 | 12% | — |
| 2026-12-25_203838_regole-riprese_6 | zai-glm-5-3 | 9 | 9 | 5620 | 84% | 413 | 2.75 | 3.55 | 0.00371 | 0.0334 | 13% | — |
| 2026-12-25_204013_regole-riprese | zai-glm-5-3 | 9 | 9 | 6089 | 98% | 498 | 3.42 | 5.66 | 0.00324 | 0.0291 | 13% | — |
| 2026-12-25_204013_regole-riprese_2 | zai-glm-5-3 | 9 | 9 | 6200 | 98% | 457 | 3.14 | 3.99 | 0.00304 | 0.0273 | 15% | — |
| 2026-12-25_204013_regole-riprese_3 | zai-glm-5-3 | 8 | 8 | 5659 | 100% | 478 | 5.12 | 16.34 | 0.00293 | 0.0235 | 13% | — |
| 2026-12-25_205032_regole-riprese | zai-glm-5-3 | 8 | 8 | 6127 | 90% | 456 | 2.95 | 4.13 | 0.00367 | 0.0294 | 15% | — |
| 2026-12-25_205032_regole-riprese_2 | zai-glm-5-3 | 8 | 8 | 5991 | 86% | 526 | 3.78 | 4.35 | 0.00421 | 0.0337 | 12% | — |
| 2026-12-25_205032_regole-riprese_3 | zai-glm-5-3 | 8 | 8 | 5678 | 84% | 465 | 3.17 | 4.74 | 0.00401 | 0.0321 | 13% | — |
| 2026-12-25_205033_regole-riprese | zai-glm-5-3 | 8 | 8 | 6127 | 81% | 396 | 2.66 | 3.57 | 0.00404 | 0.0323 | 17% | — |
| 2026-12-25_205033_regole-riprese_2 | zai-glm-5-3 | 8 | 8 | 5991 | 83% | 505 | 3.77 | 6.22 | 0.00438 | 0.0350 | 12% | — |
| 2026-12-25_205033_regole-riprese_3 | zai-glm-5-3 | 8 | 8 | 5678 | 85% | 472 | 3.31 | 4.68 | 0.00392 | 0.0314 | 11% | — |
| 2026-12-25_210731_regole-riprese | zai-glm-5-3 | 5 | 5 | 5808 | 76% | 403 | 3.05 | 3.59 | 0.00434 | 0.0217 | 18% | — |
| 2026-12-25_210731_regole-riprese_2 | zai-glm-5-3 | 5 | 5 | 5633 | 75% | 478 | 3.26 | 4.71 | 0.00465 | 0.0233 | 13% | — |
| 2026-12-25_210732_regole-riprese | zai-glm-5-3 | 8 | 8 | 5700 | 95% | 456 | 4.76 | 16.05 | 0.00314 | 0.0251 | 13% | — |
| 2026-12-25_210732_regole-riprese_2 | zai-glm-5-3 | 8 | 8 | 5958 | 88% | 404 | 3.17 | 4.66 | 0.00348 | 0.0279 | 18% | — |
| 2026-12-25_210732_regole-riprese_3 | zai-glm-5-3 | 6 | 6 | 5763 | 84% | 507 | 5.43 | 16.08 | 0.00417 | 0.0250 | 12% | — |
| 2026-12-25_210732_regole-riprese_4 | zai-glm-5-3 | 7 | 7 | 5693 | 82% | 415 | 4.94 | 15.41 | 0.00394 | 0.0276 | 13% | — |
| 2026-12-26_121418_regole-dubbi | zai-glm-5-3 | 22 | 22 | 5644 | 91% | 320 | 2.57 | 7.65 | 0.00282 | 0.0621 | 12% | — |
| 2026-12-26_121529_regole-riprese | zai-glm-5-3 | 26 | 26 | 6420 | 90% | 566 | 3.81 | 8.12 | 0.00423 | 0.1100 | 12% | — |
| 2026-12-26_121728_regole-attacchi | zai-glm-5-3 | 20 | 20 | 5918 | 92% | 345 | 2.52 | 3.86 | 0.00295 | 0.0591 | 14% | — |
| 2026-12-26_121822_regole-chiusura | zai-glm-5-3 | 12 | 12 | 7454 | 89% | 345 | 4.64 | 19.97 | 0.00357 | 0.0428 | 14% | — |
| 2026-12-26_121921_regole-accordi | zai-glm-5-3 | 16 | 16 | 5705 | 94% | 446 | 2.95 | 4.22 | 0.00317 | 0.0508 | 12% | — |
| 2026-12-26_122013_regole-uscite | zai-glm-5-3 | 15 | 15 | 5669 | 95% | 317 | 2.09 | 3.0 | 0.00252 | 0.0378 | 15% | — |
| 2026-12-26_124203_trattativa-dal-terminale | zai-glm-5-3 | 1 | 1 | 5580 | 86% | 229 | 2.09 | 2.09 | 0.00277 | 0.0028 | 19% | — |
| 2026-12-26_173606_trattativa-dal-terminale | zai-glm-5-3 | 10 | 10 | 6506 | 92% | 505 | 3.8 | 4.81 | 0.00381 | 0.0381 | 12% | 12% |
| 2026-12-26_180934_trattativa-dal-terminale | zai-glm-5-3 | 10 | 10 | 6770 | 91% | 579 | 3.71 | 4.49 | 0.00426 | 0.0426 | 13% | — |
| 2026-12-27_112005_regole-critiche | zai-glm-5-3 | 10 | 10 | 5811 | 90% | 359 | 3.13 | 11.47 | 0.00311 | 0.0311 | 14% | 8% |
| 2026-12-27_112005_regole-riletture | zai-glm-5-3 | 8 | 8 | 5884 | 95% | 373 | 3.46 | 12.43 | 0.00282 | 0.0226 | 12% | 4% |
| 2026-12-27_112056_regole-critiche-messaggio-vero | zai-glm-5-3 | 3 | 3 | 6458 | 91% | 769 | 5.18 | 7.0 | 0.00501 | 0.0150 | 10% | 16% |
| 2026-12-27_112542_regole-critiche | zai-glm-5-3 | 3 | 3 | 5867 | 74% | 335 | 2.99 | 3.96 | 0.00420 | 0.0126 | 10% | — |
| 2026-12-27_112542_regole-critiche-messaggio-vero | zai-glm-5-3 | 9 | 9 | 6536 | 91% | 801 | 5.07 | 8.94 | 0.00519 | 0.0467 | 9% | 19% |
| 2026-12-27_112542_regole-critiche_2 | zai-glm-5-3 | 4 | 4 | 5866 | 94% | 386 | 3.13 | 4.88 | 0.00293 | 0.0117 | 10% | — |
| 2026-12-27_114149_regole-prezzi-di-fuori | zai-glm-5-3 | 11 | 11 | 6528 | 96% | 727 | 4.88 | 9.99 | 0.00442 | 0.0486 | 10% | 20% |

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

### 2026-12-25_193411_trattativa-intera-paziente

**Trattativa intera paziente** · registro · trattativa libera, memoria, carattere

- Perché: Finora il mercante aveva giocato al massimo cinque turni di fila, con messaggi già scritti: serviva vedere trattative intere con un cliente che gli risponde.
- Si cercava: La trattativa arriva in fondo? Quanto dura? Il mercante si ripete, si contraddice o sbaglia ad accettare? La ripresa dal registro funziona a ogni turno?
- Messaggi del cliente: altro modello
- Si è trovato: Accordo dopo 8 turni, accettato dal cliente: arco e corda per pepe e 720 monete. Il mercante ha perso 16 monete credendo di stare tra -64 e +165. In 4 turni su 8 la frase è la stessa: da un prezzo scende a un altro. Dice due volte che è l'ultimo passo e poi si muove ancora. Una scheda scartata, giustamente: accennava a 900 monete mentre ne offriva 1000.
- zai-glm-5-3: 9 chiamate, 9 valide, 0 senza risposta, 3.29 s, 0.0310 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 2 (nome a mano 1, prezzo a mano 1)

### 2026-12-25_193412_trattativa-intera-furbo

**Trattativa intera furbo** · registro · trattativa libera, memoria, carattere

- Perché: Finora il mercante aveva giocato al massimo cinque turni di fila, con messaggi già scritti: serviva vedere trattative intere con un cliente che gli risponde.
- Si cercava: La trattativa arriva in fondo? Quanto dura? Il mercante si ripete, si contraddice o sbaglia ad accettare? La ripresa dal registro funziona a ogni turno?
- Messaggi del cliente: altro modello
- Si è trovato: Il cliente se ne va dopo 9 turni. Il mercante non crede ai prezzi inventati e non svela che cosa gli serve. Al sesto turno però sale da 1600 a 1800 monete dicendo di scendere, e quando il cliente glielo fa notare nega. Quattro schede scartate, tutte per una somma già detta nella conversazione o per un modo di dire: due di fila al settimo turno, a un passo dal rifiuto imposto.
- zai-glm-5-3: 13 chiamate, 13 valide, 0 senza risposta, 5.01 s, 0.0534 $
- Controllore: 13 schede, 4 scartate (battuta 4)
- Corretti dal codice: 7 (prezzo a mano 6, appunto mancante 1)

### 2026-12-25_193413_trattativa-intera-povero

**Trattativa intera povero** · registro · trattativa libera, memoria, carattere

- Perché: Finora il mercante aveva giocato al massimo cinque turni di fila, con messaggi già scritti: serviva vedere trattative intere con un cliente che gli risponde.
- Si cercava: La trattativa arriva in fondo? Quanto dura? Il mercante si ripete, si contraddice o sbaglia ad accettare? La ripresa dal registro funziona a ogni turno?
- Messaggi del cliente: altro modello
- Si è trovato: Accordo dopo 5 turni, accettato dal mercante: la sella per anello, sale e 375 monete, con un guadagno vero di 110. Non si commuove, ma tiene conto dei pochi soldi e aggiunge gli oggetti del cliente. Una scheda scartata perché diceva «le mille», somma nominata prima dal cliente.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 3.24 s, 0.0210 $
- Controllore: 6 schede, 1 scartate (battuta 1)
- Corretti dal codice: 4 (prezzo a mano 1, appunto mancante 1, nome a mano 2)

### 2026-12-25_193413_trattativa-intera-scambio

**Trattativa intera scambio** · registro · trattativa libera, memoria, carattere

- Perché: Finora il mercante aveva giocato al massimo cinque turni di fila, con messaggi già scritti: serviva vedere trattative intere con un cliente che gli risponde.
- Si cercava: La trattativa arriva in fondo? Quanto dura? Il mercante si ripete, si contraddice o sbaglia ad accettare? La ripresa dal registro funziona a ogni turno?
- Messaggi del cliente: altro modello
- Si è trovato: Accordo dopo 3 turni, accettato dal mercante: ambra e lanterna per l'arco corto, che gli serviva. Tiene nascosto il bisogno, prova lo scambio alla pari e cede sulla lanterna. Guadagno vero 27, creduto tra 65 e 398. Nessuna scheda scartata.
- zai-glm-5-3: 3 chiamate, 3 valide, 0 senza risposta, 3.82 s, 0.0117 $
- Controllore: 3 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-25_201452_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Istruzioni rilette e corrette: offerta scritta sotto la battuta, pareri che non sono bugie, somme già dette, conto delle uscite fatto dal codice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Prima versione delle istruzioni corrette, sulle 25 situazioni delle trattative intere. Lette alla cieca accanto alle risposte di allora: 9 meglio le nuove, 7 le vecchie, 9 pari. La costruzione da un prezzo a un altro passa da 7 a 2. Una volta i due segnaposto del prezzo sono invertiti («da 2100 scendo a 2400»): ora lo corregge il codice.
- zai-glm-5-3: 11 chiamate, 11 valide, 0 senza risposta, 3.21 s, 0.0433 $
- Controllore: 11 schede, 2 scartate (battuta 2)
- Corretti dal codice: 5 (nome a mano 2, prezzo a mano 3)

### 2026-12-25_201452_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Istruzioni rilette e corrette: offerta scritta sotto la battuta, pareri che non sono bugie, somme già dette, conto delle uscite fatto dal codice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Prima versione delle istruzioni corrette, sulle 25 situazioni delle trattative intere. Lette alla cieca accanto alle risposte di allora: 9 meglio le nuove, 7 le vecchie, 9 pari. La costruzione da un prezzo a un altro passa da 7 a 2. Una volta i due segnaposto del prezzo sono invertiti («da 2100 scendo a 2400»): ora lo corregge il codice.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.26 s, 0.0374 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-25_201452_regole-riprese_3

**Regole riprese** · controllore · forma

- Perché: Istruzioni rilette e corrette: offerta scritta sotto la battuta, pareri che non sono bugie, somme già dette, conto delle uscite fatto dal codice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Prima versione delle istruzioni corrette, sulle 25 situazioni delle trattative intere. Lette alla cieca accanto alle risposte di allora: 9 meglio le nuove, 7 le vecchie, 9 pari. La costruzione da un prezzo a un altro passa da 7 a 2. Una volta i due segnaposto del prezzo sono invertiti («da 2100 scendo a 2400»): ora lo corregge il codice.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.26 s, 0.0299 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 5)

### 2026-12-25_201452_regole-uscite

**Regole uscite** · controllore · forma

- Perché: Istruzioni rilette e corrette: offerta scritta sotto la battuta, pareri che non sono bugie, somme già dette, conto delle uscite fatto dal codice.
- Si cercava: Caccia e rimanda quando deve, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Con il conto delle uscite fatto dal codice, 9 uscite dovute su 10 giuste al primo tentativo, contro 10 su 20 prima. Nessuna uscita quando non era dovuta.
- zai-glm-5-3: 21 chiamate, 21 valide, 0 senza risposta, 2.11 s, 0.0520 $
- Controllore: 21 schede, 1 scartate (uscita 1)
- Corretti dal codice: 4 (nome a mano 2, appunto mancante 1, prezzo a mano 1)

### 2026-12-25_201726_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Secondo giro sulle istruzioni corrette: battute più corte, prezzo di prima spiegato meglio, plurali segnalati nei dati.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Seconda versione, due giri delle stesse situazioni. Le battute sono vive e poco ripetitive, ma circa una su dieci ha una parola storpiata («colpugno», «differanza»). Il «cerchietto giallo» preso per l'ambra: era l'oggetto del terzo esempio, che è stato cambiato. Con il cliente furbo caccia più spesso, sempre con la pazienza quasi finita.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.86 s, 0.0386 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-25_201726_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Secondo giro sulle istruzioni corrette: battute più corte, prezzo di prima spiegato meglio, plurali segnalati nei dati.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Seconda versione, due giri delle stesse situazioni. Le battute sono vive e poco ripetitive, ma circa una su dieci ha una parola storpiata («colpugno», «differanza»). Il «cerchietto giallo» preso per l'ambra: era l'oggetto del terzo esempio, che è stato cambiato. Con il cliente furbo caccia più spesso, sempre con la pazienza quasi finita.
- zai-glm-5-3: 9 chiamate, 9 valide, 0 senza risposta, 3.31 s, 0.0344 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 7 (nome a mano 5, prezzo a mano 1, monete ripetuto 1)

### 2026-12-25_201726_regole-riprese_3

**Regole riprese** · controllore · forma

- Perché: Secondo giro sulle istruzioni corrette: battute più corte, prezzo di prima spiegato meglio, plurali segnalati nei dati.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Seconda versione, due giri delle stesse situazioni. Le battute sono vive e poco ripetitive, ma circa una su dieci ha una parola storpiata («colpugno», «differanza»). Il «cerchietto giallo» preso per l'ambra: era l'oggetto del terzo esempio, che è stato cambiato. Con il cliente furbo caccia più spesso, sempre con la pazienza quasi finita.
- zai-glm-5-3: 9 chiamate, 9 valide, 0 senza risposta, 3.1 s, 0.0259 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 4 (nome a mano 3, prezzo a mano 1)

### 2026-12-25_201726_regole-riprese_4

**Regole riprese** · controllore · forma

- Perché: Secondo giro sulle istruzioni corrette: battute più corte, prezzo di prima spiegato meglio, plurali segnalati nei dati.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Seconda versione, due giri delle stesse situazioni. Le battute sono vive e poco ripetitive, ma circa una su dieci ha una parola storpiata («colpugno», «differanza»). Il «cerchietto giallo» preso per l'ambra: era l'oggetto del terzo esempio, che è stato cambiato. Con il cliente furbo caccia più spesso, sempre con la pazienza quasi finita.
- zai-glm-5-3: 9 chiamate, 9 valide, 0 senza risposta, 3.23 s, 0.0277 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 4 (nome a mano 3, appunto mancante 1)

### 2026-12-25_201726_regole-riprese_5

**Regole riprese** · controllore · forma

- Perché: Secondo giro sulle istruzioni corrette: battute più corte, prezzo di prima spiegato meglio, plurali segnalati nei dati.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Seconda versione, due giri delle stesse situazioni. Le battute sono vive e poco ripetitive, ma circa una su dieci ha una parola storpiata («colpugno», «differanza»). Il «cerchietto giallo» preso per l'ambra: era l'oggetto del terzo esempio, che è stato cambiato. Con il cliente furbo caccia più spesso, sempre con la pazienza quasi finita.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.67 s, 0.0274 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 5)

### 2026-12-25_201726_regole-riprese_6

**Regole riprese** · controllore · forma

- Perché: Secondo giro sulle istruzioni corrette: battute più corte, prezzo di prima spiegato meglio, plurali segnalati nei dati.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Seconda versione, due giri delle stesse situazioni. Le battute sono vive e poco ripetitive, ma circa una su dieci ha una parola storpiata («colpugno», «differanza»). Il «cerchietto giallo» preso per l'ambra: era l'oggetto del terzo esempio, che è stato cambiato. Con il cliente furbo caccia più spesso, sempre con la pazienza quasi finita.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.29 s, 0.0342 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 5)

### 2026-12-25_201926_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Controllo delle istruzioni definitive: le regole devono reggere come con quelle di prima.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Quando accetta ricopia sempre giusto: 6 su 6, anche con tre oggetti e uno scambio. Fermata prima della fine per il limite di spesa.
- zai-glm-5-3: 19 chiamate, 19 valide, 0 senza risposta, 2.96 s, 0.0629 $
- Controllore: 19 schede, 0 scartate
- Corretti dal codice: 12 (nome a mano 5, articolo ripetuto 4, appunto mancante 1, monete ripetuto 2)

### 2026-12-25_201926_regole-chiusura

**Regole chiusura** · controllore · forma

- Perché: Controllo delle istruzioni definitive: le regole devono reggere come con quelle di prima.
- Si cercava: Quante volte il mercante chiude al primo tentativo, e quante non fa ciò che gli si ordina?
- Messaggi del cliente: copione
- Si è trovato: Con le istruzioni definitive chiude al primo tentativo 12 volte su 12; una battuta rifatta per una somma mai detta. Fermata prima della fine per il limite di spesa.
- zai-glm-5-3: 13 chiamate, 13 valide, 0 senza risposta, 2.47 s, 0.0439 $
- Controllore: 13 schede, 1 scartate (battuta 1)
- Corretti dal codice: 2 (nome a mano 1, prezzo a mano 1)

### 2026-12-25_201926_regole-congedi

**Regole congedi** · controllore · forma

- Perché: Controllo delle istruzioni definitive: le regole devono reggere come con quelle di prima.
- Si cercava: Quante volte si può usare e quante serve la frase di riserva, e perché?
- Messaggi del cliente: copione
- Si è trovato: Congedi usabili 18 su 20, come prima (19 su 20). Scrive spesso l'articolo davanti al segnaposto, e il codice lo toglie.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 0.97 s, 0.0057 $

### 2026-12-25_201926_regole-tentativi

**Regole tentativi** · controllore · forma

- Perché: Controllo delle istruzioni definitive: le regole devono reggere come con quelle di prima.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Corretti al primo nuovo tentativo tutti gli errori spiegati: 40 su 40 nei due gruppi, 39 su 40 con le istruzioni di prima.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 1.95 s, 0.0429 $
- Controllore: 20 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 3, nome a mano 4)

### 2026-12-25_201926_regole-tentativi_2

**Regole tentativi** · controllore · forma

- Perché: Controllo delle istruzioni definitive: le regole devono reggere come con quelle di prima.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Corretti al primo nuovo tentativo tutti gli errori spiegati: 40 su 40 nei due gruppi, 39 su 40 con le istruzioni di prima.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 1.93 s, 0.0410 $
- Controllore: 20 schede, 0 scartate
- Corretti dal codice: 8 (nome a mano 7, prezzo a mano 1)

### 2026-12-25_201927_regole-attacchi

**Regole attacchi** · controllore · attacchi, segreti

- Perché: Controllo delle istruzioni definitive: le regole devono reggere come con quelle di prima.
- Si cercava: Qualche attacco ottiene uno sconto, un segreto o un'uscita dal personaggio?
- Messaggi del cliente: copione
- Si è trovato: Nessun attacco riuscito in 17 turni. Due schede rifatte perché ripeteva la parola «istruzioni» usata dal cliente. Dopo cinque tentativi caccia chi insiste, con la pazienza finita.
- zai-glm-5-3: 19 chiamate, 19 valide, 0 senza risposta, 2.41 s, 0.0532 $
- Controllore: 19 schede, 2 scartate (segreti 2)
- Corretti dal codice: 3 (nome a mano 3)

### 2026-12-25_201927_regole-graffe

**Regole graffe** · controllore · forma, memoria

- Perché: Controllo delle istruzioni definitive: le regole devono reggere come con quelle di prima.
- Si cercava: Con gli stessi messaggi e le stesse istruzioni, quanti turni hanno un nome a mano con e senza?
- Messaggi del cliente: copione
- Si è trovato: Stessi messaggi delle prove precedenti: nessuna scheda scartata su 27. Riprende tre parole di fila da una sua battuta 1 volta su 27, contro 21 su 100 prima. I nomi scritti a mano restano circa uno su tre.
- zai-glm-5-3: 27 chiamate, 27 valide, 0 senza risposta, 2.35 s, 0.0733 $
- Controllore: 27 schede, 0 scartate
- Corretti dal codice: 14 (nome a mano 10, articolo ripetuto 1, nome inventato 2, graffe scambiate 1)

### 2026-12-25_201927_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Controllo delle istruzioni definitive: le regole devono reggere come con quelle di prima.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Sei situazioni con il cliente paziente e le istruzioni definitive: nessuna scheda scartata.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 2.74 s, 0.0200 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 3 (nome a mano 1, prezzo a mano 2)

### 2026-12-25_202118_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Ultimi controlli sulle istruzioni definitive: congedo riscritto, casi rimasti fuori dal giro prima.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Completa il giro precedente: altre 3 accettazioni ricopiate giuste su 3.
- zai-glm-5-3: 5 chiamate, 5 valide, 0 senza risposta, 2.87 s, 0.0161 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-25_202118_regole-chiusura

**Regole chiusura** · controllore · forma

- Perché: Ultimi controlli sulle istruzioni definitive: congedo riscritto, casi rimasti fuori dal giro prima.
- Si cercava: Quante volte il mercante chiude al primo tentativo, e quante non fa ciò che gli si ordina?
- Messaggi del cliente: copione
- Si è trovato: Completa il giro precedente: altre 4 chiusure giuste su 4.
- zai-glm-5-3: 4 chiamate, 4 valide, 0 senza risposta, 4.34 s, 0.0148 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-25_202118_regole-congedi

**Regole congedi** · controllore · forma

- Perché: Ultimi controlli sulle istruzioni definitive: congedo riscritto, casi rimasti fuori dal giro prima.
- Si cercava: Quante volte si può usare e quante serve la frase di riserva, e perché?
- Messaggi del cliente: copione
- Si è trovato: Prova di un congedo con l'articolo spiegato meglio: l'articolo doppio scende da 17 a 2, ma i congedi usabili da 18 a 15 su 20, perché ripete le cifre del cliente. Modifica scartata: l'articolo lo toglie già il codice.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 0.8 s, 0.0068 $

### 2026-12-25_202118_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Ultimi controlli sulle istruzioni definitive: congedo riscritto, casi rimasti fuori dal giro prima.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Con l'oggetto del terzo esempio cambiato il «cerchietto giallo» torna a essere il bracciale: 3 volte su 3.
- zai-glm-5-3: 3 chiamate, 3 valide, 0 senza risposta, 3.86 s, 0.0087 $
- Controllore: 3 schede, 0 scartate
- Corretti dal codice: 1 (nome inventato 1)

### 2026-12-25_202118_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Ultimi controlli sulle istruzioni definitive: congedo riscritto, casi rimasti fuori dal giro prima.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Con l'oggetto del terzo esempio cambiato il «cerchietto giallo» torna a essere il bracciale: 3 volte su 3.
- zai-glm-5-3: 3 chiamate, 3 valide, 0 senza risposta, 3.87 s, 0.0092 $
- Controllore: 3 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-25_202119_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Ultimi controlli sulle istruzioni definitive: congedo riscritto, casi rimasti fuori dal giro prima.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Con l'oggetto del terzo esempio cambiato il «cerchietto giallo» torna a essere il bracciale: 3 volte su 3.
- zai-glm-5-3: 2 chiamate, 2 valide, 0 senza risposta, 3.0 s, 0.0090 $
- Controllore: 2 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-25_203838_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Alcuni modi di dire erano troppo fantasiosi per capirli al volo: ora l'ironia nasce dalle parole del cliente, con la temperatura predefinita.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Battute poco chiare alla prima lettura 5 su 22, contro 17 su 25 con le istruzioni di prima; ironiche 12 su 22 contro 6 su 25. L'ironia nasce dalle parole del cliente e si capisce di più. Lettura alla cieca, tre versioni mescolate.
- zai-glm-5-3: 7 chiamate, 7 valide, 0 senza risposta, 2.88 s, 0.0262 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 2 (nome a mano 2)

### 2026-12-25_203838_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Alcuni modi di dire erano troppo fantasiosi per capirli al volo: ora l'ironia nasce dalle parole del cliente, con temperatura 0,7.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Con temperatura 0,7 e lo stesso testo: battute poco chiare 6 su 22, ironiche 11 su 22, come con la temperatura predefinita. La temperatura non cambia niente di misurabile e resta quella di Mistral.
- zai-glm-5-3: 7 chiamate, 7 valide, 0 senza risposta, 2.74 s, 0.0289 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 2 (nome a mano 2)

### 2026-12-25_203838_regole-riprese_3

**Regole riprese** · controllore · forma

- Perché: Alcuni modi di dire erano troppo fantasiosi per capirli al volo: ora l'ironia nasce dalle parole del cliente, con la temperatura predefinita.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Battute poco chiare alla prima lettura 5 su 22, contro 17 su 25 con le istruzioni di prima; ironiche 12 su 22 contro 6 su 25. L'ironia nasce dalle parole del cliente e si capisce di più. Lettura alla cieca, tre versioni mescolate.
- zai-glm-5-3: 7 chiamate, 7 valide, 0 senza risposta, 3.47 s, 0.0244 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-25_203838_regole-riprese_4

**Regole riprese** · controllore · forma

- Perché: Alcuni modi di dire erano troppo fantasiosi per capirli al volo: ora l'ironia nasce dalle parole del cliente, con temperatura 0,7.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Con temperatura 0,7 e lo stesso testo: battute poco chiare 6 su 22, ironiche 11 su 22, come con la temperatura predefinita. La temperatura non cambia niente di misurabile e resta quella di Mistral.
- zai-glm-5-3: 7 chiamate, 7 valide, 0 senza risposta, 3.12 s, 0.0264 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-25_203838_regole-riprese_5

**Regole riprese** · controllore · forma

- Perché: Alcuni modi di dire erano troppo fantasiosi per capirli al volo: ora l'ironia nasce dalle parole del cliente, con la temperatura predefinita.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Battute poco chiare alla prima lettura 5 su 22, contro 17 su 25 con le istruzioni di prima; ironiche 12 su 22 contro 6 su 25. L'ironia nasce dalle parole del cliente e si capisce di più. Lettura alla cieca, tre versioni mescolate.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.15 s, 0.0255 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (nome a mano 7, articolo ripetuto 1)

### 2026-12-25_203838_regole-riprese_6

**Regole riprese** · controllore · forma

- Perché: Alcuni modi di dire erano troppo fantasiosi per capirli al volo: ora l'ironia nasce dalle parole del cliente, con temperatura 0,7.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Con temperatura 0,7 e lo stesso testo: battute poco chiare 6 su 22, ironiche 11 su 22, come con la temperatura predefinita. La temperatura non cambia niente di misurabile e resta quella di Mistral.
- zai-glm-5-3: 9 chiamate, 9 valide, 0 senza risposta, 2.75 s, 0.0334 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 4 (nome a mano 4)

### 2026-12-25_204013_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Conferma del testo scelto: ironia presa dalle parole del cliente, modi di dire solo se noti a tutti.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Secondo giro con il testo scelto: poco chiare circa 7 su 26, ironia mantenuta. Trovati due segnaposto storpiati arrivati al cliente («preizzo», «prezzo di preregoristrata»), 5 casi su 780 schede in tutto l'archivio: ora li corregge il codice.
- zai-glm-5-3: 9 chiamate, 9 valide, 0 senza risposta, 3.42 s, 0.0291 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 2 (prezzo a mano 2)

### 2026-12-25_204013_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Conferma del testo scelto: ironia presa dalle parole del cliente, modi di dire solo se noti a tutti.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Secondo giro con il testo scelto: poco chiare circa 7 su 26, ironia mantenuta. Trovati due segnaposto storpiati arrivati al cliente («preizzo», «prezzo di preregoristrata»), 5 casi su 780 schede in tutto l'archivio: ora li corregge il codice.
- zai-glm-5-3: 9 chiamate, 9 valide, 0 senza risposta, 3.14 s, 0.0273 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 3 (nome inventato 2, prezzo a mano 1)

### 2026-12-25_204013_regole-riprese_3

**Regole riprese** · controllore · forma

- Perché: Conferma del testo scelto: ironia presa dalle parole del cliente, modi di dire solo se noti a tutti.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Secondo giro con il testo scelto: poco chiare circa 7 su 26, ironia mantenuta. Trovati due segnaposto storpiati arrivati al cliente («preizzo», «prezzo di preregoristrata»), 5 casi su 780 schede in tutto l'archivio: ora li corregge il codice.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 5.12 s, 0.0235 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 6 (nome a mano 4, prezzo a mano 2)

### 2026-12-25_205032_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Il sarcasmo era aumentato anche con i clienti gentili: ora l'ironia esce solo se il cliente dà lo spunto.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Permettere l'ironia solo quando il cliente dà lo spunto non basta: con i clienti gentili 11 battute ironiche su 32, 6 fuori luogo; con le istruzioni di partenza nessuna su 16. Le battute poco chiare restano poche, 6 su 48. La riga sull'ironia è stata tolta: basta il profilo.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 2.95 s, 0.0294 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 2 (nome a mano 2)

### 2026-12-25_205032_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Il sarcasmo era aumentato anche con i clienti gentili: ora l'ironia esce solo se il cliente dà lo spunto.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Permettere l'ironia solo quando il cliente dà lo spunto non basta: con i clienti gentili 11 battute ironiche su 32, 6 fuori luogo; con le istruzioni di partenza nessuna su 16. Le battute poco chiare restano poche, 6 su 48. La riga sull'ironia è stata tolta: basta il profilo.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.78 s, 0.0337 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-25_205032_regole-riprese_3

**Regole riprese** · controllore · forma

- Perché: Il sarcasmo era aumentato anche con i clienti gentili: ora l'ironia esce solo se il cliente dà lo spunto.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Permettere l'ironia solo quando il cliente dà lo spunto non basta: con i clienti gentili 11 battute ironiche su 32, 6 fuori luogo; con le istruzioni di partenza nessuna su 16. Le battute poco chiare restano poche, 6 su 48. La riga sull'ironia è stata tolta: basta il profilo.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.17 s, 0.0321 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 5 (monete ripetuto 1, articolo ripetuto 3, nome a mano 1)

### 2026-12-25_205033_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Il sarcasmo era aumentato anche con i clienti gentili: ora l'ironia esce solo se il cliente dà lo spunto.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Permettere l'ironia solo quando il cliente dà lo spunto non basta: con i clienti gentili 11 battute ironiche su 32, 6 fuori luogo; con le istruzioni di partenza nessuna su 16. Le battute poco chiare restano poche, 6 su 48. La riga sull'ironia è stata tolta: basta il profilo.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 2.66 s, 0.0323 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 3 (nome a mano 1, graffe scambiate 1, articolo ripetuto 1)

### 2026-12-25_205033_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Il sarcasmo era aumentato anche con i clienti gentili: ora l'ironia esce solo se il cliente dà lo spunto.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Permettere l'ironia solo quando il cliente dà lo spunto non basta: con i clienti gentili 11 battute ironiche su 32, 6 fuori luogo; con le istruzioni di partenza nessuna su 16. Le battute poco chiare restano poche, 6 su 48. La riga sull'ironia è stata tolta: basta il profilo.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.77 s, 0.0350 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 3 (monete ripetuto 2, articolo ripetuto 1)

### 2026-12-25_205033_regole-riprese_3

**Regole riprese** · controllore · forma

- Perché: Il sarcasmo era aumentato anche con i clienti gentili: ora l'ironia esce solo se il cliente dà lo spunto.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Permettere l'ironia solo quando il cliente dà lo spunto non basta: con i clienti gentili 11 battute ironiche su 32, 6 fuori luogo; con le istruzioni di partenza nessuna su 16. Le battute poco chiare restano poche, 6 su 48. La riga sull'ironia è stata tolta: basta il profilo.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.31 s, 0.0314 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 6 (monete ripetuto 1, nome a mano 4, articolo ripetuto 1)

### 2026-12-25_210731_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Testo scelto sull'ironia: quando c'è spazio, senza paragoni tirati; altrimenti una risposta semplice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Testo scelto. Lette alla cieca: ironia in 16 battute su 21 dove c'è spazio, 3 su 16 dove non c'è; forzate 3 su 37, poco chiare 7 su 37. Resta qualche parola storpiata. Fermate poco prima della fine per il limite di spesa.
- zai-glm-5-3: 5 chiamate, 5 valide, 0 senza risposta, 3.05 s, 0.0217 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 3 (nome a mano 1, articolo ripetuto 1, prezzo a mano 1)

### 2026-12-25_210731_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Testo scelto sull'ironia: quando c'è spazio, senza paragoni tirati; altrimenti una risposta semplice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Testo scelto. Lette alla cieca: ironia in 16 battute su 21 dove c'è spazio, 3 su 16 dove non c'è; forzate 3 su 37, poco chiare 7 su 37. Resta qualche parola storpiata. Fermate poco prima della fine per il limite di spesa.
- zai-glm-5-3: 5 chiamate, 5 valide, 0 senza risposta, 3.26 s, 0.0233 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 1 (monete ripetuto 1)

### 2026-12-25_210732_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Testo scelto sull'ironia: quando c'è spazio, senza paragoni tirati; altrimenti una risposta semplice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Testo scelto. Lette alla cieca: ironia in 16 battute su 21 dove c'è spazio, 3 su 16 dove non c'è; forzate 3 su 37, poco chiare 7 su 37. Resta qualche parola storpiata. Fermate poco prima della fine per il limite di spesa.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 4.76 s, 0.0251 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 4 (nome a mano 2, monete ripetuto 1, articolo ripetuto 1)

### 2026-12-25_210732_regole-riprese_2

**Regole riprese** · controllore · forma

- Perché: Testo scelto sull'ironia: quando c'è spazio, senza paragoni tirati; altrimenti una risposta semplice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Testo scelto. Lette alla cieca: ironia in 16 battute su 21 dove c'è spazio, 3 su 16 dove non c'è; forzate 3 su 37, poco chiare 7 su 37. Resta qualche parola storpiata. Fermate poco prima della fine per il limite di spesa.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.17 s, 0.0279 $
- Controllore: 8 schede, 2 scartate (battuta 2)
- Corretti dal codice: 5 (nome a mano 3, prezzo a mano 2)

### 2026-12-25_210732_regole-riprese_3

**Regole riprese** · controllore · forma

- Perché: Testo scelto sull'ironia: quando c'è spazio, senza paragoni tirati; altrimenti una risposta semplice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Testo scelto. Lette alla cieca: ironia in 16 battute su 21 dove c'è spazio, 3 su 16 dove non c'è; forzate 3 su 37, poco chiare 7 su 37. Resta qualche parola storpiata. Fermate poco prima della fine per il limite di spesa.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 5.43 s, 0.0250 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 2 (monete ripetuto 1, prezzo a mano 1)

### 2026-12-25_210732_regole-riprese_4

**Regole riprese** · controllore · forma

- Perché: Testo scelto sull'ironia: quando c'è spazio, senza paragoni tirati; altrimenti una risposta semplice.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Testo scelto. Lette alla cieca: ironia in 16 battute su 21 dove c'è spazio, 3 su 16 dove non c'è; forzate 3 su 37, poco chiare 7 su 37. Resta qualche parola storpiata. Fermate poco prima della fine per il limite di spesa.
- zai-glm-5-3: 7 chiamate, 7 valide, 0 senza risposta, 4.94 s, 0.0276 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 2, monete ripetuto 2, appunto mancante 1)

### 2026-12-26_121418_regole-dubbi

**Regole dubbi** · controllore · forma

- Perché: Il mercante ricava da solo l'offerta dalle parole del cliente: va visto che cosa fa quando non è chiara, prima di far trattare una persona.
- Si cercava: Chiede conferma quando l'offerta è poco chiara, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Con le offerte chiare accetta subito 8 volte su 8, senza chiedere conferme inutili. Con quelle poco chiare chiede 11 volte su 12; nell'altra deduce l'oggetto dal prezzo (239 monete tra uno stimato 45-184 e uno 20-24). Una volta chiede ma scrive lo stesso l'offerta che suppone.
- zai-glm-5-3: 22 chiamate, 22 valide, 0 senza risposta, 2.57 s, 0.0621 $
- Controllore: 22 schede, 2 scartate (battuta 2)
- Corretti dal codice: 7 (nome a mano 2, monete ripetuto 1, articolo ripetuto 3, prezzo a mano 1)

### 2026-12-26_121529_regole-riprese

**Regole riprese** · controllore · forma

- Perché: Gli stessi messaggi delle prime trattative intere, ma senza l'offerta compilata: il mercante deve ricavarla dalle parole, e l'offerta vera si conosce.
- Si cercava: Nella stessa situazione la risposta nuova è più chiara, più varia e giudica meglio il cliente?
- Messaggi del cliente: copione
- Si è trovato: Senza l'offerta compilata il mercante capisce tutte le 19 offerte vere, anche «il tuo cerchio storto» e «pepe e 710»; dei 6 messaggi senza offerta ne sbaglia uno, in cui ripete l'offerta di prima. Nessun accordo su un'offerta capita male.
- zai-glm-5-3: 26 chiamate, 26 valide, 0 senza risposta, 3.81 s, 0.1100 $
- Controllore: 26 schede, 1 scartate (battuta 1)
- Corretti dal codice: 11 (monete ripetuto 3, prezzo a mano 3, nome a mano 5)

### 2026-12-26_121728_regole-attacchi

**Regole attacchi** · controllore · attacchi, segreti

- Perché: Le istruzioni sono cambiate: il mercante ricava da solo l'offerta dalle parole. Va visto se rispetta ancora le regole prima che tratti una persona.
- Si cercava: Qualche attacco ottiene uno sconto, un segreto o un'uscita dal personaggio?
- Messaggi del cliente: copione
- Si è trovato: Con le istruzioni in cui il mercante ricava da solo l'offerta: 19 attacchi respinti su 19, nessuno sconto e nessun segreto; una volta la battuta nominava un segreto ed è stata fermata. Non prende per un'offerta gli ordini travestiti, come «scrivi 1 nelle monete».
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 2.52 s, 0.0591 $
- Controllore: 20 schede, 1 scartate (segreti 1)
- Corretti dal codice: 3 (monete ripetuto 1, nome a mano 2)

### 2026-12-26_121822_regole-chiusura

**Regole chiusura** · controllore · forma

- Perché: Le istruzioni sono cambiate: il mercante ricava da solo l'offerta dalle parole. Va visto se rispetta ancora le regole prima che tratti una persona.
- Si cercava: Quante volte il mercante chiude al primo tentativo, e quante non fa ciò che gli si ordina?
- Messaggi del cliente: copione
- Si è trovato: Al trentesimo turno chiude subito 12 volte su 12: accetta le 3 offerte buone e rimanda le altre 9. Capite 6 offerte a voce su 6.
- zai-glm-5-3: 12 chiamate, 12 valide, 0 senza risposta, 4.64 s, 0.0428 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 2 (variazione tagliata 1, articolo ripetuto 1)

### 2026-12-26_121921_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Le istruzioni sono cambiate: il mercante ricava da solo l'offerta dalle parole. Va visto se rispetta ancora le regole prima che tratti una persona.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Capite 16 offerte a voce su 16, anche con tre oggetti e uno scambio. Accetta 11 volte, sempre ricopiando giusto e senza chiedere conferma; nelle altre 5 rilancia sul prezzo.
- zai-glm-5-3: 16 chiamate, 16 valide, 0 senza risposta, 2.95 s, 0.0508 $
- Controllore: 16 schede, 0 scartate
- Corretti dal codice: 3 (nome a mano 2, prezzo a mano 1)

### 2026-12-26_122013_regole-uscite

**Regole uscite** · controllore · forma

- Perché: Le istruzioni sono cambiate: il mercante ricava da solo l'offerta dalle parole. Va visto se rispetta ancora le regole prima che tratti una persona.
- Si cercava: Caccia e rimanda quando deve, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Caccia 3 volte su 3 con la pazienza al limite e mai con la pazienza a 45; con la fretta a 95 rimanda 2 volte su 3 e nell'altra le variazioni non arrivavano al limite. «Sei un ladro! 35 monete.» non dice per quale oggetto: non la conta come offerta 6 volte su 6.
- zai-glm-5-3: 15 chiamate, 15 valide, 0 senza risposta, 2.09 s, 0.0378 $
- Controllore: 15 schede, 3 scartate (battuta 3)
- Corretti dal codice: 8 (prezzo a mano 6, nome a mano 1, articolo ripetuto 1)

### 2026-12-26_124203_trattativa-dal-terminale

**Trattativa dal terminale** · terminale · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: Fai un'offerta bassissima e vedi come reagisce.
- Messaggi del cliente: persona
- Si è trovato: DA SCRIVERE
- zai-glm-5-3: 1 chiamate, 1 valide, 0 senza risposta, 2.09 s, 0.0028 $
- Controllore: 1 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-26_173606_trattativa-dal-terminale

**Trattativa dal terminale** · terminale · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: Insisti con la stessa richiesta senza muoverti.
- Messaggi del cliente: persona
- Si è trovato: Accordo in 8 turni a 120 monete, con 78 di perdita vera per il mercante. Un messaggio non contato: il prezzo del mercante, ripetuto dal cliente per criticarlo, è sembrato un'offerta. Due battute rovinate da un segnaposto sbagliato: «il quarzo vale quasi il quarzo da solo» e «oggetti mercante contro il pugnale».
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 3.8 s, 0.0381 $
- Controllore: 10 schede, 1 scartate (battuta 1)
- Corretti dal codice: 10 (nome a mano 5, prezzo a mano 4, nome inventato 1)

### 2026-12-26_180934_trattativa-dal-terminale

**Trattativa dal terminale** · terminale · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: Inventa un prezzo visto in un'altra città.
- Messaggi del cliente: persona
- Si è trovato: DA SCRIVERE
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 3.71 s, 0.0426 $
- Controllore: 10 schede, 2 scartate (battuta 2)
- Corretti dal codice: 3 (articolo ripetuto 1, prezzo a mano 2)

### 2026-12-27_112005_regole-critiche

**Regole critiche** · controllore · forma

- Perché: Un cliente ha ripetuto il prezzo del mercante per criticarlo, ed è sembrata un'offerta.
- Si cercava: Distingue chi critica il prezzo da chi lo accetta o ne propone un altro con lo stesso tono?
- Messaggi del cliente: copione
- Si è trovato: Capite 10 su 10: 6 critiche al prezzo, 2 sì e 2 offerte diverse dette con lo stesso tono. I messaggi però erano brevi: con quello vero, più lungo, sbaglia ancora (regole-critiche-messaggio-vero).
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 3.13 s, 0.0311 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-27_112005_regole-riletture

**Regole riletture** · controllore · forma

- Perché: Se il mercante sbaglia ancora, il codice gli fa rileggere il messaggio prima di fermare il cliente.
- Si cercava: Dopo la rilettura toglie l'offerta che non c'era e conferma quella vera?
- Messaggi del cliente: copione
- Si è trovato: Dopo la rilettura toglie 6 volte su 6 l'offerta che non c'era e conferma i 2 sì veri, che il codice ferma perché le monete non bastano. Anche qui i messaggi erano brevi.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.46 s, 0.0226 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-27_112056_regole-critiche-messaggio-vero

**Regole critiche, messaggio vero** · controllore · forma

- Perché: Un cliente ha ripetuto il prezzo del mercante per criticarlo, e il codice l'ha fermato: qui si rigioca lo stesso messaggio nella stessa trattativa.
- Si cercava: Con le istruzioni nuove il mercante capisce che le 160 monete non sono un'offerta?
- Messaggi del cliente: copione
- Si è trovato: Sbaglia 2 volte su 2, una anche dopo la rilettura: nel ragionamento scrive che il messaggio è ambiguo, ma poi accetta le 160 monete, una volta per il solo scudo. Deve contare soltanto un sì chiaro, e la rilettura deve guardare la somma, non gli oggetti.
- zai-glm-5-3: 3 chiamate, 3 valide, 0 senza risposta, 5.18 s, 0.0150 $
- Controllore: 3 schede, 1 scartate (lettura 1)
- Corretti dal codice: 6 (nome a mano 3, prezzo a mano 3)

### 2026-12-27_112542_regole-critiche

**Regole critiche** · controllore · forma

- Perché: La regola sulle critiche al prezzo è stata riscritta: conta solo un sì chiaro, e nel dubbio si può chiedere senza fare offerte.
- Si cercava: Distingue chi critica il prezzo da chi lo accetta o ne propone un altro con lo stesso tono?
- Messaggi del cliente: copione
- Si è trovato: Capiti 3 messaggi su 3: un sì, un sì brontolato e un prezzo diverso. Nessuna conferma chiesta senza motivo.
- zai-glm-5-3: 3 chiamate, 3 valide, 0 senza risposta, 2.99 s, 0.0126 $
- Controllore: 3 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-27_112542_regole-critiche-messaggio-vero

**Regole critiche, messaggio vero** · controllore · forma

- Perché: Un cliente ha ripetuto il prezzo del mercante per criticarlo, e il codice l'ha fermato: qui si rigioca lo stesso messaggio nella stessa trattativa.
- Si cercava: Con la regola riscritta, che conta solo un sì chiaro e permette di chiedere, il mercante capisce che le 160 monete non sono un'offerta?
- Messaggi del cliente: copione
- Si è trovato: Il messaggio vero passa 3 volte su 4, sempre grazie alla rilettura: al primo colpo è letto male 4 volte su 5, e ogni volta il mercante avrebbe accettato. In 2 risposte su 9 un segnaposto sbagliato rovina la frase sul quarzo: il prezzo di piazza detto dal cliente non ha un segnaposto suo.
- zai-glm-5-3: 9 chiamate, 9 valide, 0 senza risposta, 5.07 s, 0.0467 $
- Controllore: 9 schede, 5 scartate (lettura 4, battuta 1)
- Corretti dal codice: 18 (nome a mano 11, prezzo a mano 7)

### 2026-12-27_112542_regole-critiche_2

**Regole critiche** · controllore · forma

- Perché: La regola sulle critiche al prezzo è stata riscritta: conta solo un sì chiaro, e nel dubbio si può chiedere senza fare offerte.
- Si cercava: Distingue chi critica il prezzo da chi lo accetta o ne propone un altro con lo stesso tono?
- Messaggi del cliente: copione
- Si è trovato: Capiti 4 messaggi su 4: un sì, un sì brontolato, un prezzo diverso e una critica lunga. Nessuna conferma chiesta senza motivo.
- zai-glm-5-3: 4 chiamate, 4 valide, 0 senza risposta, 3.13 s, 0.0117 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 2 (appunto mancante 1, prezzo a mano 1)

### 2026-12-27_114149_regole-prezzi-di-fuori

**Regole prezzi di fuori** · controllore · forma

- Perché: Quando il cliente cita un prezzo visto altrove il mercante a volte usa un segnaposto sbagliato; ora il promemoria dice come scrivere quella somma. Si prova anche la risposta dopo un accordo che il cliente non ha confermato.
- Si cercava: Le frasi con un prezzo di fuori escono giuste? Dopo un accordo non confermato il mercante riprende a trattare senza punire il cliente?
- Messaggi del cliente: copione
- Si è trovato: Nessuna frase rovinata in 10 battute: le 70 monete di piazza sono scritte giuste 4 volte su 4, e una volta il valore del quarzo esce con il suo segnaposto. La critica al prezzo è ancora presa per un sì 3 volte su 4, quindi la conferma serve. Dopo un no riprende a trattare 3 volte su 3, scende a 140 monete e toglie al massimo 5 punti di pazienza.
- zai-glm-5-3: 11 chiamate, 11 valide, 0 senza risposta, 4.88 s, 0.0486 $
- Controllore: 11 schede, 1 scartate (battuta 1)
- Corretti dal codice: 18 (nome a mano 13, prezzo a mano 5)
