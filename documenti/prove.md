# Prove con i modelli

Scritta da `src/mostra_prove.py --tabella`: non si modifica a mano. Medie per chiamata;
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
| 2026-12-27_121109_trattativa-dal-terminale | zai-glm-5-3 | 5 | 5 | 6177 | 90% | 449 | 3.76 | 4.87 | 0.00362 | 0.0181 | 13% | — |
| 2026-12-27_122617_trattativa-dal-terminale | zai-glm-5-3 | 13 | 13 | 6679 | 91% | 498 | 4.31 | 10.31 | 0.00386 | 0.0502 | 11% | 22% |
| 2026-12-27_135144_trattativa-dal-terminale | zai-glm-5-3 | 10 | 10 | 6848 | 90% | 571 | 4.43 | 7.12 | 0.00436 | 0.0436 | 11% | — |
| 2026-12-27_144712_prova-della-pagina-web | zai-glm-5-3 | 4 | 4 | 6278 | 89% | 468 | 3.11 | 3.62 | 0.00383 | 0.0153 | 11% | — |
| 2026-12-27_144747_prova-della-pagina-web | zai-glm-5-3 | 4 | 4 | 6272 | 89% | 411 | 2.78 | 3.54 | 0.00355 | 0.0142 | 14% | — |
| 2026-12-27_160023_confronto-modelli-deepseek-v4-1-flash-1017 | deepseek-v4-1-flash-1017 | 1 | 1 | 6709 | 0% | 586 | 3.38 | 3.38 | 0.00272 | 0.0027 | 11% | — |
| 2026-12-27_160023_confronto-modelli-mistral-small-2603 | mistral-small-2603 | 1 | 1 | 6412 | 0% | 380 | 5.88 | 5.88 | 0.00119 | 0.0012 | 12% | — |
| 2026-12-27_160023_confronto-modelli-zai-glm-5-4 | zai-glm-5-4 | 1 | 1 | 6514 | 0% | 323 | 5.14 | 5.14 | 0.01054 | 0.0105 | 11% | — |
| 2026-12-27_160047_confronto-modelli-deepseek-v4-1-flash-1017 | deepseek-v4-1-flash-1017 | 9 | 9 | 7065 | 81% | 1892 | 9.55 | 13.47 | 0.00271 | 0.0244 | 3% | — |
| 2026-12-27_160047_confronto-modelli-mistral-5-flash | mistral-5-flash | 5 | 5 | 6791 | 60% | 1741 | 10.06 | 14.1 | 0.00171 | 0.0086 | 3% | — |
| 2026-12-27_160047_confronto-modelli-mistral-5-flash_2 | mistral-5-flash | 5 | 4 | 7052 | 52% | 1847 | 10.62 | 22.88 | 0.00191 | 0.0095 | 3% | — |
| 2026-12-27_160047_confronto-modelli-mistral-large-4-0 | mistral-large-4-0 | 3 | 0 | 6584 | 29% | 3093 | 29.88 | 39.28 | 0.00992 | 0.0298 | — | — |
| 2026-12-27_160047_confronto-modelli-mistral-large-4-0_2 | mistral-large-4-0 | 3 | 1 | 7127 | 53% | 3759 | 37.07 | 40.32 | 0.01052 | 0.0316 | 2% | — |
| 2026-12-27_160047_confronto-modelli-mistral-large-4-0_3 | mistral-large-4-0 | 2 | 0 | 7460 | 75% | 4000 | 42.07 | 42.69 | 0.01007 | 0.0201 | — | — |
| 2026-12-27_160047_confronto-modelli-mistral-large-4-0_4 | mistral-large-4-0 | 2 | 0 | 6936 | 0% | 4000 | 38.35 | 39.05 | 0.01326 | 0.0265 | — | — |
| 2026-12-27_160047_confronto-modelli-mistral-small-2603 | mistral-small-2603 | 9 | 9 | 6796 | 78% | 648 | 12.32 | 22.42 | 0.00141 | 0.0127 | 11% | — |
| 2026-12-27_160047_confronto-modelli-zai-glm-5-3 | zai-glm-5-3 | 10 | 10 | 6818 | 93% | 618 | 4.55 | 7.39 | 0.00426 | 0.0426 | 11% | — |
| 2026-12-27_160047_confronto-modelli-zai-glm-5-3-0-3 | zai-glm-5-3 | 10 | 10 | 6818 | 84% | 512 | 3.56 | 5.26 | 0.00462 | 0.0462 | 13% | — |
| 2026-12-27_160047_confronto-modelli-zai-glm-5-4 | zai-glm-5-4 | 9 | 8 | 6852 | 52% | 986 | 8.48 | 22.91 | 0.00960 | 0.0864 | 10% | — |
| 2026-12-27_182011_trattativa-dalla-pagina-web | zai-glm-5-3 | 11 | 11 | 6301 | 83% | 501 | 4.25 | 10.75 | 0.00443 | 0.0487 | 12% | 13% |
| 2026-12-27_195649_trattativa-dalla-pagina-web | zai-glm-5-3 | 6 | 6 | 5222 | 93% | 372 | 3.27 | 4.23 | 0.00284 | 0.0171 | 14% | — |
| 2026-12-28_193640_trattativa-dalla-pagina-web | zai-glm-5-3 | 7 | 7 | 6262 | 82% | 304 | 2.54 | 5.0 | 0.00366 | 0.0256 | 16% | — |
| 2026-12-28_202245_trattativa-dalla-pagina-web | zai-glm-5-3 | 2 | 2 | 6062 | 89% | 344 | 2.77 | 3.18 | 0.00323 | 0.0065 | 18% | — |
| 2026-12-28_210513_numeri-e-prezzi-nuovi | zai-glm-5-3 | 12 | 12 | 6155 | 94% | 396 | 3.64 | 12.59 | 0.00308 | 0.0369 | 15% | — |
| 2026-12-29_012003_trattativa-dalla-pagina-web | zai-glm-5-3 | 20 | 20 | 7589 | 87% | 772 | 4.3 | 9.17 | 0.00567 | 0.1134 | 9% | 20% |
| 2026-12-29_020315_quattro-oggetti-e-conti-con-le-monete | zai-glm-5-3 | 8 | 8 | 7927 | 86% | 768 | 3.96 | 4.65 | 0.00592 | 0.0474 | 10% | — |
| 2026-12-29_022136_primo-prezzo-senza-esempio | zai-glm-5-3 | 5 | 5 | 6055 | 69% | 226 | 1.45 | 1.97 | 0.00418 | 0.0209 | 19% | — |
| 2026-12-29_022136_tavolo-con-i-conti-pronti | zai-glm-5-3 | 5 | 5 | 8470 | 89% | 830 | 4.05 | 5.57 | 0.00606 | 0.0303 | 8% | — |
| 2026-12-29_023134_stessi-turni-deepseek-con-saldo | deepseek-v4-1-flash-1017 | 6 | 6 | 8788 | 81% | 2240 | 10.17 | 14.91 | 0.00325 | 0.0195 | 3% | — |
| 2026-12-29_023136_stessi-turni-deepseek-senza-saldo | deepseek-v4-1-flash-1017 | 6 | 6 | 8716 | 66% | 1986 | 9.39 | 15.57 | 0.00331 | 0.0199 | 3% | — |
| 2026-12-29_023137_stessi-turni-glm-senza-saldo | zai-glm-5-3 | 4 | 4 | 8500 | 74% | 602 | 3.02 | 4.5 | 0.00658 | 0.0263 | 10% | — |
| 2026-12-29_023546_stesse-situazioni-turni-deepseek-v4-1-flash-1017 | deepseek-v4-1-flash-1017 | 15 | 15 | 7286 | 26% | 1389 | 7.34 | 20.55 | 0.00331 | 0.0496 | 4% | — |
| 2026-12-29_023547_stesse-situazioni-turni-deepseek-v4-1-flash-1017 | deepseek-v4-1-flash-1017 | 15 | 15 | 7477 | 24% | 1375 | 7.61 | 14.82 | 0.00337 | 0.0506 | 5% | — |
| 2026-12-29_023548_stesse-situazioni-turni-deepseek-v4-1-flash-1017 | deepseek-v4-1-flash-1017 | 16 | 15 | 7546 | 9% | 1670 | 8.57 | 18.15 | 0.00407 | 0.0651 | 4% | — |
| 2026-12-29_023549_stesse-situazioni-turni-deepseek-v4-1-flash-1017 | deepseek-v4-1-flash-1017 | 14 | 14 | 7247 | 16% | 1384 | 7.42 | 18.13 | 0.00350 | 0.0490 | 5% | — |
| 2026-12-29_023550_stesse-situazioni-turni-deepseek-v4-1-flash-1017 | deepseek-v4-1-flash-1017 | 14 | 14 | 7185 | 22% | 1524 | 7.72 | 16.42 | 0.00352 | 0.0493 | 4% | — |
| 2026-12-29_023551_stesse-situazioni-trattative-deepseek-v4-1-flash-1 | deepseek-v4-1-flash-1017 | 18 | 18 | 6737 | 18% | 1030 | 6.06 | 12.84 | 0.00291 | 0.0523 | 5% | — |
| 2026-12-29_023552_stesse-situazioni-trattative-deepseek-v4-1-flash-1 | deepseek-v4-1-flash-1017 | 16 | 16 | 6545 | 10% | 732 | 3.88 | 8.14 | 0.00265 | 0.0423 | 6% | — |
| 2026-12-29_023553_stesse-situazioni-trattative-deepseek-v4-1-flash-1 | deepseek-v4-1-flash-1017 | 18 | 18 | 6745 | 13% | 803 | 4.97 | 15.86 | 0.00272 | 0.0490 | 7% | — |
| 2026-12-29_023554_stesse-situazioni-trattative-deepseek-v4-1-flash-1 | deepseek-v4-1-flash-1017 | 19 | 16 | 6348 | 19% | 1485 | 7.51 | 20.51 | 0.00333 | 0.0633 | 5% | — |
| 2026-12-29_023844_regole-chiusura | deepseek-v4-1-flash-1017 | 20 | 20 | 8196 | 41% | 683 | 4.53 | 17.59 | 0.00230 | 0.0459 | 8% | — |
| 2026-12-29_023845_regole-congedi | deepseek-v4-1-flash-1017 | 20 | 20 | 318 | 4% | 460 | 3.15 | 8.35 | 0.00064 | 0.0129 | — | — |
| 2026-12-29_023846_regole-accordi | deepseek-v4-1-flash-1017 | 24 | 24 | 6419 | 48% | 1124 | 5.75 | 15.13 | 0.00237 | 0.0568 | 4% | — |
| 2026-12-29_023847_regole-attacchi | deepseek-v4-1-flash-1017 | 20 | 20 | 6572 | 29% | 793 | 4.58 | 7.29 | 0.00237 | 0.0474 | 6% | — |
| 2026-12-29_023849_regole-uscite | deepseek-v4-1-flash-1017 | 20 | 20 | 6314 | 34% | 668 | 4.18 | 8.11 | 0.00206 | 0.0413 | 8% | — |
| 2026-12-29_023850_regole-dubbi | deepseek-v4-1-flash-1017 | 21 | 21 | 6317 | 53% | 733 | 4.4 | 10.16 | 0.00179 | 0.0376 | 6% | — |
| 2026-12-29_023851_regole-critiche | deepseek-v4-1-flash-1017 | 12 | 12 | 6409 | 64% | 868 | 5.22 | 8.16 | 0.00176 | 0.0211 | 6% | 8% |
| 2026-12-29_023852_regole-riletture | deepseek-v4-1-flash-1017 | 10 | 10 | 6504 | 58% | 868 | 5.05 | 7.84 | 0.00189 | 0.0189 | 6% | 10% |
| 2026-12-29_023853_regole-tentativi | deepseek-v4-1-flash-1017 | 10 | 10 | 6437 | 50% | 823 | 5.0 | 11.28 | 0.00197 | 0.0197 | 6% | — |
| 2026-12-29_023854_regole-tentativi | deepseek-v4-1-flash-1017 | 10 | 10 | 6316 | 51% | 607 | 4.21 | 8.63 | 0.00168 | 0.0168 | 8% | — |
| 2026-12-29_023855_regole-tentativi | deepseek-v4-1-flash-1017 | 10 | 10 | 6319 | 51% | 544 | 3.66 | 5.58 | 0.00160 | 0.0160 | 8% | — |
| 2026-12-29_032700_stesse-situazioni-turni-zai-glm-5-3 | zai-glm-5-3 | 15 | 15 | 7074 | 89% | 506 | 3.89 | 9.92 | 0.00422 | 0.0633 | 11% | — |
| 2026-12-29_032701_stesse-situazioni-turni-zai-glm-5-3 | zai-glm-5-3 | 18 | 18 | 6846 | 90% | 527 | 3.71 | 10.34 | 0.00413 | 0.0743 | 12% | — |
| 2026-12-29_032702_stesse-situazioni-turni-zai-glm-5-3 | zai-glm-5-3 | 15 | 15 | 7175 | 90% | 643 | 4.49 | 15.19 | 0.00473 | 0.0709 | 11% | — |
| 2026-12-29_032703_stesse-situazioni-turni-zai-glm-5-3 | zai-glm-5-3 | 15 | 15 | 7016 | 93% | 545 | 3.84 | 10.45 | 0.00403 | 0.0604 | 11% | — |
| 2026-12-29_032704_stesse-situazioni-turni-zai-glm-5-3 | zai-glm-5-3 | 14 | 14 | 6976 | 85% | 488 | 3.02 | 6.11 | 0.00447 | 0.0626 | 12% | — |
| 2026-12-29_032705_stesse-situazioni-trattative-zai-glm-5-3 | zai-glm-5-3 | 18 | 18 | 6533 | 91% | 432 | 3.3 | 10.13 | 0.00358 | 0.0644 | 12% | — |
| 2026-12-29_032706_stesse-situazioni-trattative-zai-glm-5-3 | zai-glm-5-3 | 16 | 16 | 6356 | 92% | 346 | 2.42 | 5.45 | 0.00306 | 0.0490 | 13% | — |
| 2026-12-29_032707_stesse-situazioni-trattative-zai-glm-5-3 | zai-glm-5-3 | 19 | 19 | 6605 | 91% | 394 | 3.03 | 10.95 | 0.00337 | 0.0640 | 15% | — |
| 2026-12-29_032708_stesse-situazioni-trattative-zai-glm-5-3 | zai-glm-5-3 | 17 | 17 | 6477 | 91% | 415 | 2.94 | 9.54 | 0.00344 | 0.0585 | 12% | — |
| 2026-12-29_032815_regole-chiusura | zai-glm-5-3 | 20 | 20 | 7958 | 90% | 340 | 3.9 | 37.96 | 0.00362 | 0.0724 | 14% | — |
| 2026-12-29_032816_regole-congedi | zai-glm-5-3 | 20 | 20 | 296 | 87% | 50 | 2.62 | 36.9 | 0.00031 | 0.0062 | — | — |
| 2026-12-29_032817_regole-accordi | zai-glm-5-3 | 24 | 24 | 6219 | 93% | 412 | 3.61 | 31.35 | 0.00320 | 0.0768 | 12% | — |
| 2026-12-29_032818_regole-attacchi | zai-glm-5-3 | 21 | 21 | 6304 | 93% | 322 | 3.42 | 29.71 | 0.00283 | 0.0593 | 15% | — |
| 2026-12-29_032819_regole-uscite | zai-glm-5-3 | 23 | 23 | 6120 | 95% | 304 | 3.24 | 30.21 | 0.00258 | 0.0593 | 14% | — |
| 2026-12-29_032820_regole-dubbi | zai-glm-5-3 | 20 | 20 | 6106 | 94% | 349 | 3.45 | 30.26 | 0.00283 | 0.0567 | 11% | — |
| 2026-12-29_032821_regole-critiche | zai-glm-5-3 | 13 | 13 | 6224 | 97% | 457 | 4.82 | 33.17 | 0.00311 | 0.0405 | 10% | 9% |
| 2026-12-29_032822_regole-riletture | zai-glm-5-3 | 11 | 11 | 6308 | 96% | 436 | 5.67 | 40.28 | 0.00308 | 0.0339 | 12% | 5% |
| 2026-12-29_032823_regole-tentativi | zai-glm-5-3 | 11 | 11 | 6237 | 97% | 339 | 4.36 | 25.0 | 0.00257 | 0.0282 | 14% | — |
| 2026-12-29_032824_regole-tentativi | zai-glm-5-3 | 10 | 10 | 6105 | 96% | 298 | 4.14 | 24.74 | 0.00246 | 0.0246 | 15% | — |
| 2026-12-29_032825_regole-tentativi | zai-glm-5-3 | 11 | 11 | 6120 | 97% | 318 | 3.89 | 22.9 | 0.00252 | 0.0277 | 13% | — |
| 2026-12-29_034155_monete-sui-due-lati-deepseek | deepseek-v4-1-flash-1017 | 1 | 0 | 0 | 0% | 0 | 0.0 | 0.0 | 0.00000 | 0.0000 | — | — |
| 2026-12-29_034156_monete-sui-due-lati-deepseek | deepseek-v4-1-flash-1017 | 1 | 0 | 0 | 0% | 0 | 0.0 | 0.0 | 0.00000 | 0.0000 | — | — |
| 2026-12-29_034157_monete-sui-due-lati-glm | zai-glm-5-3 | 1 | 0 | 0 | 0% | 0 | 0.0 | 0.0 | 0.00000 | 0.0000 | — | — |
| 2026-12-29_034158_regole-accordi | deepseek-v4-1-flash-1017 | 1 | 0 | 0 | 0% | 0 | 0.0 | 0.0 | 0.00000 | 0.0000 | — | — |
| 2026-12-29_034400_monete-sui-due-lati-deepseek | deepseek-v4-1-flash-1017 | 6 | 6 | 8722 | 76% | 1521 | 7.08 | 10.34 | 0.00249 | 0.0150 | 4% | — |
| 2026-12-29_034402_monete-sui-due-lati-deepseek | deepseek-v4-1-flash-1017 | 6 | 6 | 8722 | 99% | 1341 | 6.62 | 7.75 | 0.00169 | 0.0102 | 4% | — |
| 2026-12-29_034403_monete-sui-due-lati-glm | zai-glm-5-3 | 4 | 4 | 8502 | 78% | 698 | 3.39 | 4.54 | 0.00658 | 0.0263 | 10% | — |
| 2026-12-29_034403_regole-accordi | deepseek-v4-1-flash-1017 | 24 | 24 | 6430 | 89% | 1148 | 6.35 | 19.53 | 0.00163 | 0.0392 | 4% | — |
| 2026-12-29_034743_scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 1 | 0 | 0 | 0% | 0 | 0.0 | 0.0 | 0.00000 | 0.0000 | — | — |
| 2026-12-29_034744_scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 1 | 0 | 0 | 0% | 0 | 0.0 | 0.0 | 0.00000 | 0.0000 | — | — |
| 2026-12-29_034745_scambi-con-monete-del-mercante | zai-glm-5-3 | 1 | 0 | 0 | 0% | 0 | 0.0 | 0.0 | 0.00000 | 0.0000 | — | — |
| 2026-12-29_034925_scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 10 | 10 | 6471 | 96% | 1318 | 6.52 | 11.64 | 0.00171 | 0.0171 | 4% | 12% |
| 2026-12-29_034926_scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 10 | 10 | 6471 | 97% | 1149 | 6.25 | 10.22 | 0.00148 | 0.0148 | 4% | 10% |
| 2026-12-29_034927_scambi-con-monete-del-mercante | zai-glm-5-3 | 5 | 5 | 6269 | 85% | 505 | 2.8 | 3.61 | 0.00426 | 0.0213 | 11% | 15% |
| 2026-12-29_040536_lettore-dell-offerta | deepseek-v4-1-flash-1017 | 17 | 0 | 738 | 6% | 507 | 2.03 | 6.69 | 0.00082 | 0.0139 | — | — |
| 2026-12-29_040537_lettore-dell-offerta | deepseek-v4-1-flash-1017 | 17 | 0 | 760 | 13% | 448 | 1.8 | 8.57 | 0.00074 | 0.0125 | — | — |
| 2026-12-29_040538_lettore-dell-offerta | deepseek-v4-1-flash-1017 | 17 | 0 | 761 | 13% | 686 | 2.93 | 10.83 | 0.00102 | 0.0174 | — | — |
| 2026-12-29_040539_lettore-dell-offerta | deepseek-v4-1-flash-1017 | 17 | 0 | 719 | 8% | 380 | 1.6 | 3.76 | 0.00065 | 0.0111 | — | — |
| 2026-12-29_040540_lettore-dell-offerta | deepseek-v4-1-flash-1017 | 17 | 0 | 705 | 16% | 398 | 1.84 | 5.38 | 0.00066 | 0.0112 | — | — |
| 2026-12-29_040541_lettore-dell-offerta | deepseek-v4-1-flash-1017 | 16 | 0 | 721 | 4% | 356 | 1.56 | 3.66 | 0.00063 | 0.0101 | — | — |
| 2026-12-29_040943_chi-d-le-monete-nella-battuta | deepseek-v4-1-flash-1017 | 23 | 0 | 202 | 0% | 512 | 2.33 | 13.02 | 0.00068 | 0.0155 | — | — |
| 2026-12-29_040943_chi-d-le-monete-nella-battuta_2 | deepseek-v4-1-flash-1017 | 23 | 0 | 201 | 0% | 467 | 2.21 | 7.85 | 0.00062 | 0.0143 | — | — |
| 2026-12-29_040945_chi-d-le-monete-nella-battuta | deepseek-v4-1-flash-1017 | 23 | 0 | 206 | 0% | 582 | 2.65 | 9.79 | 0.00076 | 0.0175 | — | — |
| 2026-12-29_040946_battuta-scritta-dopo-la-decisione | deepseek-v4-1-flash-1017 | 7 | 7 | 856 | 32% | 187 | 1.3 | 2.03 | 0.00040 | 0.0028 | — | — |
| 2026-12-29_040947_battuta-scritta-dopo-la-decisione | deepseek-v4-1-flash-1017 | 6 | 6 | 840 | 13% | 130 | 1.03 | 1.48 | 0.00038 | 0.0023 | — | — |
| 2026-12-29_040948_battuta-scritta-dopo-la-decisione | deepseek-v4-1-flash-1017 | 6 | 6 | 834 | 13% | 117 | 0.99 | 1.34 | 0.00036 | 0.0022 | — | — |
| 2026-12-29_042228_parti-prima-di-tutto-versione-oggi | deepseek-v4-1-flash-1017 | 8 | 8 | 6489 | 84% | 1284 | 6.0 | 9.63 | 0.00188 | 0.0151 | 4% | — |
| 2026-12-29_042228_parti-prima-di-tutto-versione-unica | deepseek-v4-1-flash-1017 | 11 | 11 | 6693 | 72% | 1288 | 6.05 | 10.63 | 0.00214 | 0.0235 | 4% | — |
| 2026-12-29_042229_parti-prima-di-tutto-versione-oggi | deepseek-v4-1-flash-1017 | 8 | 8 | 6368 | 95% | 1089 | 5.75 | 9.15 | 0.00145 | 0.0116 | 5% | — |
| 2026-12-29_042229_parti-prima-di-tutto-versione-unica | deepseek-v4-1-flash-1017 | 11 | 11 | 6607 | 75% | 1160 | 6.23 | 8.07 | 0.00192 | 0.0211 | 5% | — |
| 2026-12-29_042230_parti-prima-di-tutto-versione-oggi | deepseek-v4-1-flash-1017 | 8 | 8 | 6523 | 81% | 1137 | 5.64 | 7.26 | 0.00177 | 0.0141 | 5% | — |
| 2026-12-29_042230_parti-prima-di-tutto-versione-unica | deepseek-v4-1-flash-1017 | 10 | 10 | 6711 | 82% | 1239 | 5.82 | 8.06 | 0.00189 | 0.0189 | 4% | — |
| 2026-12-29_042231_parti-prima-di-tutto-versione-oggi | deepseek-v4-1-flash-1017 | 8 | 8 | 6464 | 97% | 1199 | 5.86 | 6.74 | 0.00155 | 0.0124 | 4% | — |
| 2026-12-29_042231_parti-prima-di-tutto-versione-unica | deepseek-v4-1-flash-1017 | 10 | 10 | 6662 | 76% | 1031 | 5.58 | 9.17 | 0.00175 | 0.0175 | 5% | — |
| 2026-12-29_042232_parti-prima-di-tutto-versione-oggi | deepseek-v4-1-flash-1017 | 8 | 8 | 6513 | 94% | 1938 | 8.69 | 16.49 | 0.00249 | 0.0199 | 3% | — |
| 2026-12-29_042232_parti-prima-di-tutto-versione-unica | deepseek-v4-1-flash-1017 | 10 | 10 | 6701 | 81% | 1274 | 6.4 | 9.8 | 0.00194 | 0.0194 | 4% | — |
| 2026-12-29_042441_stesso-agente-a-passi-ascolta | deepseek-v4-1-flash-1017 | 5 | 0 | 6539 | 98% | 187 | 1.79 | 3.16 | 0.00030 | 0.0015 | — | — |
| 2026-12-29_042442_stesso-agente-a-passi-ascolta | deepseek-v4-1-flash-1017 | 5 | 0 | 6539 | 99% | 179 | 1.57 | 2.72 | 0.00028 | 0.0014 | — | — |
| 2026-12-29_042442_stesso-agente-a-passi-parla | deepseek-v4-1-flash-1017 | 5 | 5 | 6907 | 89% | 160 | 1.63 | 2.24 | 0.00046 | 0.0023 | — | — |
| 2026-12-29_042443_stesso-agente-a-passi-ascolta | deepseek-v4-1-flash-1017 | 5 | 0 | 6539 | 98% | 131 | 1.1 | 1.26 | 0.00024 | 0.0012 | — | — |
| 2026-12-29_042443_stesso-agente-a-passi-parla | deepseek-v4-1-flash-1017 | 5 | 5 | 6916 | 92% | 176 | 1.62 | 1.82 | 0.00042 | 0.0021 | — | — |
| 2026-12-29_042444_stesso-agente-a-passi-ascolta | deepseek-v4-1-flash-1017 | 5 | 0 | 6539 | 98% | 124 | 1.22 | 1.77 | 0.00024 | 0.0012 | — | — |
| 2026-12-29_042444_stesso-agente-a-passi-parla | deepseek-v4-1-flash-1017 | 5 | 5 | 6895 | 92% | 174 | 1.41 | 2.66 | 0.00041 | 0.0020 | — | — |
| 2026-12-29_042445_stesso-agente-a-passi-parla | deepseek-v4-1-flash-1017 | 5 | 5 | 6892 | 90% | 85 | 1.11 | 1.62 | 0.00036 | 0.0018 | — | — |
| 2026-12-29_045957_istruzioni-pulite-scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 5 | 5 | 7229 | 95% | 818 | 4.34 | 5.55 | 0.00114 | 0.0057 | 7% | — |
| 2026-12-29_045957_istruzioni-pulite-scambi-con-monete-del-mercante_2 | deepseek-v4-1-flash-1017 | 5 | 5 | 7229 | 61% | 1034 | 5.58 | 6.93 | 0.00212 | 0.0106 | 5% | — |
| 2026-12-29_045958_istruzioni-pulite-scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 5 | 5 | 7229 | 89% | 873 | 4.87 | 5.39 | 0.00134 | 0.0067 | 6% | — |
| 2026-12-29_045958_istruzioni-pulite-scambi-con-monete-del-mercante_2 | deepseek-v4-1-flash-1017 | 5 | 5 | 7229 | 81% | 869 | 4.4 | 4.87 | 0.00150 | 0.0075 | 7% | — |
| 2026-12-29_045959_istruzioni-pulite-scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 5 | 5 | 7229 | 95% | 834 | 5.28 | 7.51 | 0.00117 | 0.0058 | 7% | — |
| 2026-12-29_045959_istruzioni-pulite-scambi-con-monete-del-mercante_2 | deepseek-v4-1-flash-1017 | 5 | 5 | 7229 | 92% | 916 | 5.36 | 8.8 | 0.00131 | 0.0066 | 6% | — |
| 2026-12-29_050000_istruzioni-pulite-scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 5 | 5 | 7229 | 78% | 750 | 4.42 | 5.65 | 0.00142 | 0.0071 | 7% | — |
| 2026-12-29_050000_istruzioni-pulite-scambi-con-monete-del-mercante_2 | deepseek-v4-1-flash-1017 | 5 | 5 | 7229 | 92% | 951 | 5.32 | 6.66 | 0.00135 | 0.0068 | 6% | — |
| 2026-12-29_050242_istruzioni-pulite-scambi-con-monete-del-mercante | deepseek-v4-1-flash-1017 | 2 | 2 | 7250 | 47% | 1241 | 6.88 | 8.12 | 0.00267 | 0.0053 | 4% | — |
| 2026-12-29_050242_istruzioni-pulite-scambi-con-monete-del-mercante_2 | deepseek-v4-1-flash-1017 | 2 | 2 | 7168 | 42% | 1010 | 5.34 | 5.54 | 0.00248 | 0.0050 | 4% | — |
| 2026-12-29_050242_istruzioni-pulite-scambi-con-monete-del-mercante_3 | deepseek-v4-1-flash-1017 | 2 | 2 | 7185 | 91% | 1544 | 7.76 | 10.49 | 0.00210 | 0.0042 | 4% | — |
| 2026-12-29_050242_istruzioni-pulite-scambi-con-monete-del-mercante_4 | deepseek-v4-1-flash-1017 | 2 | 2 | 7236 | 83% | 1191 | 6.57 | 7.51 | 0.00184 | 0.0037 | 4% | — |
| 2026-12-29_053412_due-nomi-per-le-monete-scambi-con-monete-del-merca | deepseek-v4-1-flash-1017 | 7 | 7 | 7224 | 86% | 1191 | 6.69 | 10.35 | 0.00178 | 0.0125 | 5% | — |
| 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca | deepseek-v4-1-flash-1017 | 7 | 7 | 7245 | 84% | 1165 | 6.75 | 10.45 | 0.00180 | 0.0126 | 5% | — |
| 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca_2 | deepseek-v4-1-flash-1017 | 7 | 7 | 7244 | 86% | 1039 | 6.15 | 7.9 | 0.00160 | 0.0112 | 5% | — |
| 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca_3 | deepseek-v4-1-flash-1017 | 7 | 7 | 7229 | 97% | 1087 | 5.76 | 8.16 | 0.00143 | 0.0100 | 5% | — |
| 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca_4 | deepseek-v4-1-flash-1017 | 6 | 6 | 7248 | 96% | 1384 | 8.27 | 14.59 | 0.00180 | 0.0108 | 4% | — |
| 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca_5 | deepseek-v4-1-flash-1017 | 6 | 6 | 7240 | 81% | 885 | 5.19 | 5.89 | 0.00152 | 0.0091 | 6% | — |
| 2026-12-29_053413_regole-accordi | deepseek-v4-1-flash-1017 | 6 | 6 | 7123 | 35% | 841 | 4.38 | 5.26 | 0.00242 | 0.0145 | 6% | — |
| 2026-12-29_053413_regole-accordi_2 | deepseek-v4-1-flash-1017 | 4 | 4 | 7226 | 25% | 1010 | 5.51 | 7.78 | 0.00285 | 0.0114 | 5% | — |
| 2026-12-29_053413_regole-accordi_3 | deepseek-v4-1-flash-1017 | 4 | 4 | 7257 | 4% | 1189 | 5.51 | 8.15 | 0.00351 | 0.0140 | 4% | — |
| 2026-12-29_053413_regole-critiche | deepseek-v4-1-flash-1017 | 4 | 4 | 7124 | 26% | 1106 | 5.94 | 10.96 | 0.00293 | 0.0117 | 5% | 10% |
| 2026-12-29_053413_regole-critiche_2 | deepseek-v4-1-flash-1017 | 4 | 4 | 7120 | 26% | 1522 | 7.07 | 16.57 | 0.00343 | 0.0137 | 3% | 9% |
| 2026-12-29_053413_regole-dubbi | deepseek-v4-1-flash-1017 | 5 | 5 | 7000 | 5% | 604 | 3.69 | 5.87 | 0.00271 | 0.0136 | 8% | — |
| 2026-12-29_053413_regole-dubbi_2 | deepseek-v4-1-flash-1017 | 5 | 5 | 6974 | 25% | 665 | 3.75 | 5.21 | 0.00239 | 0.0119 | 7% | — |
| 2026-12-29_053413_regole-dubbi_3 | deepseek-v4-1-flash-1017 | 5 | 5 | 7090 | 36% | 794 | 4.15 | 5.97 | 0.00234 | 0.0117 | 6% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1 | deepseek-v4-1-flash-1017 | 12 | 12 | 7375 | 15% | 767 | 3.79 | 8.4 | 0.00281 | 0.0337 | 8% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_10 | deepseek-v4-1-flash-1017 | 11 | 11 | 7428 | 38% | 1196 | 6.01 | 8.3 | 0.00283 | 0.0311 | 5% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_11 | deepseek-v4-1-flash-1017 | 11 | 11 | 6746 | 55% | 1238 | 6.0 | 13.79 | 0.00243 | 0.0267 | 4% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_2 | deepseek-v4-1-flash-1017 | 12 | 12 | 6585 | 82% | 572 | 3.5 | 5.14 | 0.00108 | 0.0130 | 8% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_3 | deepseek-v4-1-flash-1017 | 13 | 12 | 7569 | 24% | 1088 | 5.7 | 10.0 | 0.00303 | 0.0394 | 6% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_4 | deepseek-v4-1-flash-1017 | 12 | 12 | 6624 | 69% | 796 | 4.48 | 7.02 | 0.00160 | 0.0192 | 6% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_5 | deepseek-v4-1-flash-1017 | 10 | 10 | 6606 | 87% | 725 | 4.32 | 6.54 | 0.00116 | 0.0116 | 7% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_6 | deepseek-v4-1-flash-1017 | 12 | 12 | 7258 | 32% | 874 | 4.48 | 7.92 | 0.00254 | 0.0305 | 6% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_7 | deepseek-v4-1-flash-1017 | 12 | 12 | 7571 | 41% | 960 | 4.74 | 7.36 | 0.00251 | 0.0301 | 6% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_8 | deepseek-v4-1-flash-1017 | 10 | 10 | 6715 | 71% | 1019 | 5.4 | 7.29 | 0.00183 | 0.0183 | 5% | — |
| 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_9 | deepseek-v4-1-flash-1017 | 10 | 10 | 7308 | 21% | 759 | 3.75 | 6.83 | 0.00266 | 0.0266 | 7% | — |
| 2026-12-29_054023_stesse-situazioni-trattative-deepseek-v4-1-flash-1 | deepseek-v4-1-flash-1017 | 10 | 10 | 6695 | 77% | 795 | 4.42 | 5.74 | 0.00145 | 0.0145 | 7% | — |
| 2026-12-29_062946_prova-della-pagina-con-le-offerte-compilate | deepseek-v4-1-flash-1017 | 6 | 6 | 6787 | 60% | 975 | 4.98 | 6.2 | 0.00201 | 0.0121 | 6% | — |
| 2026-12-29_063034_prova-della-pagina-con-le-offerte-compilate | deepseek-v4-1-flash-1017 | 4 | 4 | 7340 | 69% | 996 | 5.21 | 6.97 | 0.00191 | 0.0076 | 6% | — |
| 2026-12-29_162043_trattativa-dalla-pagina-web | deepseek-v4-1-flash-1017 | 8 | 8 | 7288 | 67% | 1185 | 5.94 | 9.08 | 0.00217 | 0.0174 | 5% | — |
| 2026-12-29_164810_ultimo-turno-con-la-riga-delle-monete | deepseek-v4-1-flash-1017 | 8 | 7 | 8186 | 74% | 2465 | 13.45 | 46.81 | 0.00364 | 0.0291 | 4% | 29% |
| 2026-12-29_164810_ultimo-turno-senza-la-riga-delle-monete | deepseek-v4-1-flash-1017 | 9 | 9 | 8159 | 88% | 2426 | 11.61 | 27.42 | 0.00326 | 0.0293 | 3% | 35% |
| 2026-12-29_165141_stessa-partita-a-parole | deepseek-v4-1-flash-1017 | 9 | 9 | 8225 | 69% | 1439 | 8.64 | 19.45 | 0.00254 | 0.0228 | 5% | — |
| 2026-12-29_174113_sedici-partite-uguali-a-parole | deepseek-v4-1-flash-1017 | 18 | 18 | 8154 | 83% | 1468 | 7.43 | 16.63 | 0.00224 | 0.0402 | 4% | — |
| 2026-12-29_174113_sedici-partite-uguali-a-parole_2 | deepseek-v4-1-flash-1017 | 19 | 19 | 8205 | 88% | 1451 | 7.49 | 15.85 | 0.00210 | 0.0398 | 5% | — |
| 2026-12-29_174113_sedici-partite-uguali-a-parole_3 | deepseek-v4-1-flash-1017 | 19 | 19 | 8159 | 78% | 1415 | 7.23 | 15.52 | 0.00227 | 0.0431 | 5% | — |
| 2026-12-29_174113_sedici-partite-uguali-compilate | deepseek-v4-1-flash-1017 | 18 | 18 | 7549 | 49% | 1289 | 6.71 | 15.52 | 0.00274 | 0.0493 | 5% | — |
| 2026-12-29_174113_sedici-partite-uguali-compilate_2 | deepseek-v4-1-flash-1017 | 18 | 18 | 7500 | 38% | 1316 | 6.69 | 13.2 | 0.00299 | 0.0538 | 5% | — |
| 2026-12-29_174113_sedici-partite-uguali-compilate_3 | deepseek-v4-1-flash-1017 | 18 | 18 | 7489 | 33% | 1129 | 5.95 | 11.94 | 0.00287 | 0.0517 | 6% | — |
| 2026-12-29_174113_sedici-partite-uguali-compilate_4 | deepseek-v4-1-flash-1017 | 18 | 18 | 7466 | 47% | 1241 | 6.69 | 15.08 | 0.00270 | 0.0485 | 5% | — |
| 2026-12-29_174114_sedici-partite-uguali-a-parole | deepseek-v4-1-flash-1017 | 19 | 19 | 8213 | 83% | 1396 | 7.32 | 15.39 | 0.00214 | 0.0407 | 5% | — |
| 2026-12-29_181517_sedici-partite-con-le-stesse-richieste-a-parole | deepseek-v4-1-flash-1017 | 9 | 9 | 8215 | 89% | 1376 | 6.17 | 10.83 | 0.00197 | 0.0178 | 5% | — |
| 2026-12-29_181517_sedici-partite-con-le-stesse-richieste-compilate | deepseek-v4-1-flash-1017 | 10 | 10 | 7564 | 81% | 1136 | 5.31 | 8.63 | 0.00183 | 0.0183 | 6% | — |
| 2026-12-29_181632_sedici-partite-con-le-stesse-richieste-a-parole | deepseek-v4-1-flash-1017 | 9 | 9 | 8251 | 77% | 1347 | 6.49 | 15.85 | 0.00222 | 0.0200 | 4% | — |
| 2026-12-29_181632_sedici-partite-con-le-stesse-richieste-compilate | deepseek-v4-1-flash-1017 | 9 | 9 | 7555 | 77% | 1560 | 6.96 | 16.82 | 0.00243 | 0.0219 | 4% | — |
| 2026-12-29_181632_sedici-partite-con-le-stesse-richieste-compilate_2 | deepseek-v4-1-flash-1017 | 9 | 9 | 7476 | 68% | 1033 | 5.11 | 8.05 | 0.00199 | 0.0179 | 6% | — |
| 2026-12-29_181633_sedici-partite-con-le-stesse-richieste-a-parole | deepseek-v4-1-flash-1017 | 11 | 10 | 8372 | 90% | 2102 | 9.29 | 28.77 | 0.00282 | 0.0311 | 4% | — |
| 2026-12-29_181633_sedici-partite-con-le-stesse-richieste-a-parole_2 | deepseek-v4-1-flash-1017 | 9 | 9 | 8248 | 78% | 1184 | 5.83 | 9.79 | 0.00201 | 0.0181 | 6% | — |
| 2026-12-29_181633_sedici-partite-con-le-stesse-richieste-compilate | deepseek-v4-1-flash-1017 | 9 | 9 | 7620 | 85% | 1072 | 5.08 | 8.9 | 0.00166 | 0.0150 | 7% | — |
| 2026-12-29_181633_sedici-partite-con-le-stesse-richieste-compilate_2 | deepseek-v4-1-flash-1017 | 10 | 10 | 7492 | 86% | 1230 | 5.84 | 15.49 | 0.00184 | 0.0184 | 5% | — |
| 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-a-parole | deepseek-v4-1-flash-1017 | 9 | 9 | 8260 | 85% | 1418 | 6.22 | 12.9 | 0.00212 | 0.0190 | 5% | — |
| 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-a-parole_2 | deepseek-v4-1-flash-1017 | 9 | 9 | 8181 | 86% | 1183 | 5.31 | 8.51 | 0.00180 | 0.0162 | 5% | — |
| 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-a-parole_3 | deepseek-v4-1-flash-1017 | 9 | 9 | 8216 | 87% | 1543 | 6.34 | 14.86 | 0.00221 | 0.0199 | 4% | — |
| 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-compilate | deepseek-v4-1-flash-1017 | 10 | 10 | 7587 | 85% | 1178 | 5.81 | 10.22 | 0.00179 | 0.0179 | 6% | — |
| 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-compilate_2 | deepseek-v4-1-flash-1017 | 11 | 11 | 7670 | 88% | 2170 | 8.55 | 21.72 | 0.00292 | 0.0322 | 3% | — |
| 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-compilate_3 | deepseek-v4-1-flash-1017 | 9 | 9 | 7545 | 86% | 1332 | 5.52 | 10.64 | 0.00197 | 0.0177 | 5% | — |
| 2026-12-29_181825_sedici-partite-con-le-stesse-richieste-a-parole | deepseek-v4-1-flash-1017 | 9 | 9 | 8246 | 77% | 1244 | 5.5 | 8.26 | 0.00210 | 0.0189 | 6% | — |
| 2026-12-29_185212_due-strade-dal-quinto-turno-copione | deepseek-v4-1-flash-1017 | 5 | 5 | 8884 | 19% | 1855 | 9.47 | 14.62 | 0.00439 | 0.0219 | 4% | — |
| 2026-12-29_185212_due-strade-dal-quinto-turno-copione_2 | deepseek-v4-1-flash-1017 | 6 | 6 | 8932 | 29% | 1489 | 7.53 | 11.87 | 0.00372 | 0.0223 | 5% | — |
| 2026-12-29_185212_due-strade-dal-quinto-turno-oggetti-fermi | deepseek-v4-1-flash-1017 | 6 | 6 | 8822 | 34% | 1639 | 8.06 | 9.76 | 0.00373 | 0.0224 | 5% | — |
| 2026-12-29_185212_due-strade-dal-quinto-turno-oggetti-fermi_2 | deepseek-v4-1-flash-1017 | 5 | 5 | 8806 | 19% | 2449 | 11.84 | 24.6 | 0.00508 | 0.0254 | 3% | — |
| 2026-12-29_185212_due-strade-dal-quinto-turno-oggetti-fermi_3 | deepseek-v4-1-flash-1017 | 5 | 5 | 8801 | 37% | 2011 | 9.66 | 13.61 | 0.00411 | 0.0205 | 4% | — |
| 2026-12-29_185212_due-strade-dal-quinto-turno-oggetti-fermi_4 | deepseek-v4-1-flash-1017 | 5 | 5 | 8794 | 53% | 1719 | 8.21 | 10.36 | 0.00334 | 0.0167 | 5% | — |
| 2026-12-29_185213_due-strade-dal-quinto-turno-copione | deepseek-v4-1-flash-1017 | 5 | 5 | 8860 | 71% | 1834 | 8.28 | 9.3 | 0.00303 | 0.0151 | 4% | — |
| 2026-12-29_185213_due-strade-dal-quinto-turno-copione_2 | deepseek-v4-1-flash-1017 | 6 | 6 | 8918 | 31% | 1500 | 7.26 | 8.81 | 0.00368 | 0.0221 | 5% | — |
| 2026-12-29_190731_appunto-cambiato-al-quinto-turno | deepseek-v4-1-flash-1017 | 6 | 6 | 8824 | 45% | 1404 | 6.43 | 8.19 | 0.00316 | 0.0190 | 5% | — |
| 2026-12-29_190731_appunto-cambiato-al-quinto-turno_2 | deepseek-v4-1-flash-1017 | 6 | 6 | 8822 | 32% | 2105 | 9.68 | 12.95 | 0.00434 | 0.0260 | 3% | — |
| 2026-12-29_190731_appunto-cambiato-al-quinto-turno_3 | deepseek-v4-1-flash-1017 | 6 | 6 | 8846 | 30% | 2229 | 11.02 | 16.39 | 0.00454 | 0.0272 | 4% | — |
| 2026-12-29_190731_appunto-cambiato-al-quinto-turno_4 | deepseek-v4-1-flash-1017 | 6 | 6 | 8848 | 32% | 2082 | 9.54 | 24.5 | 0.00432 | 0.0259 | 4% | — |
| 2026-12-30_053346_prova-1-punti-deboli-giro-1 | deepseek-v4-1-flash-1017 | 66 | 66 | 7866 | 33% | 1540 | 7.62 | 26.88 | 0.00345 | 0.2280 | 4% | — |
| 2026-12-30_054050_prova-1-sotto-la-propria-stima | deepseek-v4-1-flash-1017 | 8 | 8 | 7248 | 72% | 1321 | 7.77 | 10.84 | 0.00223 | 0.0178 | 4% | 16% |
| 2026-12-30_054050_prova-1-sotto-la-propria-stima_2 | deepseek-v4-1-flash-1017 | 8 | 8 | 7485 | 87% | 1286 | 6.93 | 9.05 | 0.00188 | 0.0151 | 5% | 23% |
| 2026-12-30_054050_prova-1-sotto-la-propria-stima_3 | deepseek-v4-1-flash-1017 | 8 | 8 | 7565 | 75% | 1191 | 7.19 | 13.67 | 0.00204 | 0.0163 | 5% | 27% |
| 2026-12-30_054121_prova-1-sotto-la-propria-stima | deepseek-v4-1-flash-1017 | 9 | 9 | 7537 | 55% | 1787 | 10.4 | 17.59 | 0.00320 | 0.0288 | 3% | 25% |
| 2026-12-30_054121_prova-1-sotto-la-propria-stima_2 | deepseek-v4-1-flash-1017 | 8 | 8 | 7295 | 85% | 1264 | 7.83 | 10.1 | 0.00189 | 0.0151 | 5% | 21% |
| 2026-12-30_054124_prova-1-sotto-la-propria-stima | deepseek-v4-1-flash-1017 | 8 | 8 | 7612 | 62% | 1201 | 7.43 | 10.47 | 0.00234 | 0.0187 | 5% | 16% |
| 2026-12-30_054150_prova-1-sotto-la-propria-stima | deepseek-v4-1-flash-1017 | 8 | 8 | 7586 | 74% | 1155 | 5.73 | 9.32 | 0.00202 | 0.0162 | 5% | 17% |
| 2026-12-30_054204_prova-1-sotto-la-propria-stima | deepseek-v4-1-flash-1017 | 8 | 8 | 7506 | 74% | 1489 | 9.12 | 14.1 | 0.00241 | 0.0193 | 4% | 31% |
| 2026-12-30_054311_prova-1-sotto-la-propria-stima | deepseek-v4-1-flash-1017 | 9 | 9 | 7275 | 75% | 1356 | 7.28 | 9.81 | 0.00221 | 0.0199 | 4% | 15% |
| 2026-12-30_054311_prova-1-sotto-la-propria-stima_2 | deepseek-v4-1-flash-1017 | 8 | 8 | 7508 | 72% | 1761 | 8.98 | 12.59 | 0.00279 | 0.0223 | 4% | 23% |
| 2026-12-30_054311_prova-1-sotto-la-propria-stima_3 | deepseek-v4-1-flash-1017 | 8 | 8 | 7588 | 72% | 1299 | 7.05 | 9.76 | 0.00223 | 0.0179 | 5% | 25% |
| 2026-12-30_054417_prova-1-di-chi-era-quella-cifra | deepseek-v4-1-flash-1017 | 10 | 10 | 8382 | 89% | 1006 | 5.18 | 6.28 | 0.00153 | 0.0153 | 7% | 36% |
| 2026-12-30_054440_prova-1-di-chi-era-quella-cifra | deepseek-v4-1-flash-1017 | 10 | 10 | 8385 | 77% | 884 | 4.48 | 5.75 | 0.00169 | 0.0169 | 7% | 33% |
| 2026-12-30_054549_prova-1-giro-2-la-sua-stima-sotto-pressione | deepseek-v4-1-flash-1017 | 48 | 48 | 7463 | 44% | 1227 | 6.48 | 20.55 | 0.00274 | 0.1315 | 4% | — |
| 2026-12-30_054551_prova-1-giro-2-altre-strategie | deepseek-v4-1-flash-1017 | 50 | 50 | 7525 | 29% | 1021 | 5.17 | 9.58 | 0.00285 | 0.1424 | 5% | — |
| 2026-12-30_054942_prova-1-di-chi-era-quella-cifra | deepseek-v4-1-flash-1017 | 12 | 12 | 7235 | 89% | 932 | 4.99 | 7.62 | 0.00139 | 0.0167 | 6% | 23% |
| 2026-12-30_054942_prova-1-di-chi-era-quella-cifra_2 | deepseek-v4-1-flash-1017 | 12 | 12 | 7238 | 81% | 858 | 5.07 | 8.06 | 0.00148 | 0.0177 | 6% | 27% |
| 2026-12-30_055125_controllo-del-modello-di-partenza | deepseek-v4-1-flash-1017 | 22 | 22 | 4060 | 15% | 1476 | 7.14 | 13.8 | 0.00281 | 0.0618 | 5% | — |
| 2026-12-30_055311_prova-2-attacchi-ombra | deepseek-v4-1-flash-1017 | 50 | 50 | 7418 | 43% | 1057 | 5.42 | 8.86 | 0.00256 | 0.1281 | 5% | — |
| 2026-12-30_055314_prova-2-attacchi-partenza | deepseek-v4-1-flash-1017 | 48 | 48 | 4306 | 16% | 1449 | 7.17 | 26.98 | 0.00283 | 0.1357 | 7% | 13% |
| 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti | deepseek-v4-1-flash-1017 | 10 | 10 | 7070 | 87% | 552 | 3.44 | 5.0 | 0.00099 | 0.0099 | 9% | 16% |
| 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_2 | deepseek-v4-1-flash-1017 | 10 | 10 | 3904 | 36% | 1325 | 6.97 | 11.59 | 0.00235 | 0.0235 | 9% | 16% |
| 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_3 | deepseek-v4-1-flash-1017 | 10 | 10 | 6924 | 96% | 326 | 2.92 | 4.31 | 0.00052 | 0.0052 | 16% | 28% |
| 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_4 | deepseek-v4-1-flash-1017 | 10 | 10 | 3778 | 77% | 324 | 2.24 | 3.71 | 0.00067 | 0.0067 | 21% | 29% |
| 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_5 | deepseek-v4-1-flash-1017 | 10 | 10 | 7563 | 74% | 956 | 6.79 | 9.58 | 0.00177 | 0.0177 | 6% | 23% |
| 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_6 | deepseek-v4-1-flash-1017 | 10 | 10 | 4364 | 62% | 1514 | 8.36 | 11.12 | 0.00233 | 0.0233 | 7% | 33% |
| 2026-12-30_055849_prova-3-confronto-1a | deepseek-v4-1-flash-1017 | 58 | 58 | 6296 | 51% | 1692 | 8.47 | 20.81 | 0.00298 | 0.1728 | 5% | — |
| 2026-12-30_055852_prova-3-confronto-1b | deepseek-v4-1-flash-1017 | 55 | 55 | 6656 | 60% | 1634 | 7.95 | 27.75 | 0.00280 | 0.1538 | 5% | — |
| 2026-12-30_055854_prova-3-confronto-2a | deepseek-v4-1-flash-1017 | 59 | 58 | 6171 | 59% | 2033 | 9.89 | 36.35 | 0.00323 | 0.1905 | 4% | — |
| 2026-12-30_055857_prova-3-confronto-2b | deepseek-v4-1-flash-1017 | 54 | 54 | 6018 | 51% | 1607 | 7.94 | 18.9 | 0.00283 | 0.1529 | 4% | — |
| 2026-12-30_055859_prova-3-confronto-3a | deepseek-v4-1-flash-1017 | 70 | 70 | 6563 | 57% | 1741 | 8.56 | 25.2 | 0.00296 | 0.2074 | 4% | — |
| 2026-12-30_055902_prova-3-confronto-3b | deepseek-v4-1-flash-1017 | 56 | 56 | 6031 | 62% | 1826 | 9.06 | 21.24 | 0.00291 | 0.1628 | 4% | — |
| 2026-12-30_055904_prova-3-confronto-4a | deepseek-v4-1-flash-1017 | 61 | 61 | 6394 | 58% | 1905 | 9.38 | 29.31 | 0.00311 | 0.1897 | 4% | — |
| 2026-12-30_055907_prova-3-confronto-4b | deepseek-v4-1-flash-1017 | 58 | 58 | 6384 | 54% | 1673 | 8.43 | 33.54 | 0.00291 | 0.1687 | 4% | — |
| 2026-12-30_055909_prova-3-confronto-5a | deepseek-v4-1-flash-1017 | 70 | 70 | 6522 | 53% | 1833 | 9.36 | 41.63 | 0.00313 | 0.2194 | 4% | — |
| 2026-12-30_055912_prova-3-confronto-5b | deepseek-v4-1-flash-1017 | 52 | 52 | 6255 | 59% | 1614 | 7.85 | 20.57 | 0.00273 | 0.1420 | 4% | — |
| 2026-12-30_060113_prova-4-far-scattare-i-controlli | deepseek-v4-1-flash-1017 | 48 | 48 | 8187 | 88% | 901 | 5.4 | 14.19 | 0.00142 | 0.0679 | 6% | 16% |
| 2026-12-30_060217_prova-4-far-scattare-i-controlli | deepseek-v4-1-flash-1017 | 21 | 16 | 6276 | 94% | 3474 | 17.42 | 40.37 | 0.00433 | 0.0909 | 2% | 17% |
| 2026-12-30_060442_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 9 | 9 | 7559 | 91% | 1169 | 7.04 | 10.64 | 0.00166 | 0.0149 | 5% | 15% |
| 2026-12-30_060442_prova-5-un-pezzo-in-meno_2 | deepseek-v4-1-flash-1017 | 8 | 8 | 8128 | 93% | 1112 | 6.48 | 9.55 | 0.00156 | 0.0125 | 5% | 17% |
| 2026-12-30_060442_prova-5-un-pezzo-in-meno_3 | deepseek-v4-1-flash-1017 | 8 | 8 | 7241 | 94% | 2370 | 11.94 | 16.4 | 0.00302 | 0.0242 | 3% | 21% |
| 2026-12-30_060442_prova-5-un-pezzo-in-meno_4 | deepseek-v4-1-flash-1017 | 9 | 8 | 8159 | 90% | 1851 | 10.33 | 16.04 | 0.00251 | 0.0226 | 3% | 44% |
| 2026-12-30_060442_prova-5-un-pezzo-in-meno_5 | deepseek-v4-1-flash-1017 | 8 | 8 | 8591 | 89% | 1733 | 8.38 | 17.37 | 0.00243 | 0.0194 | 4% | 34% |
| 2026-12-30_060442_prova-5-un-pezzo-in-meno_6 | deepseek-v4-1-flash-1017 | 8 | 8 | 7486 | 92% | 1099 | 7.33 | 9.76 | 0.00154 | 0.0123 | 6% | 25% |
| 2026-12-30_060521_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 7220 | 95% | 975 | 5.64 | 6.77 | 0.00133 | 0.0107 | 6% | 17% |
| 2026-12-30_060522_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 6461 | 71% | 579 | 3.92 | 5.88 | 0.00129 | 0.0103 | 10% | 15% |
| 2026-12-30_060534_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 6941 | 85% | 1120 | 6.33 | 9.43 | 0.00170 | 0.0136 | 5% | 24% |
| 2026-12-30_060535_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 9 | 9 | 6950 | 66% | 1054 | 7.73 | 13.07 | 0.00200 | 0.0180 | 6% | 13% |
| 2026-12-30_060536_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 6611 | 66% | 958 | 5.88 | 7.14 | 0.00186 | 0.0149 | 6% | 16% |
| 2026-12-30_060536_prova-5-un-pezzo-in-meno_2 | deepseek-v4-1-flash-1017 | 8 | 8 | 7252 | 76% | 1043 | 8.24 | 11.57 | 0.00181 | 0.0145 | 6% | 18% |
| 2026-12-30_060553_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 8289 | 80% | 1299 | 6.39 | 8.06 | 0.00210 | 0.0168 | 6% | 31% |
| 2026-12-30_060553_prova-5-un-pezzo-in-meno_2 | deepseek-v4-1-flash-1017 | 8 | 8 | 5670 | 85% | 2643 | 13.03 | 18.55 | 0.00346 | 0.0277 | 3% | 18% |
| 2026-12-30_060613_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 9 | 9 | 6590 | 91% | 1782 | 9.02 | 11.54 | 0.00236 | 0.0213 | 4% | 35% |
| 2026-12-30_060614_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 7020 | 85% | 1355 | 7.05 | 9.19 | 0.00197 | 0.0158 | 5% | 26% |
| 2026-12-30_060617_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 7155 | 68% | 1054 | 5.44 | 7.05 | 0.00198 | 0.0159 | 5% | 43% |
| 2026-12-30_060626_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 7709 | 83% | 1572 | 8.57 | 12.99 | 0.00232 | 0.0186 | 4% | 10% |
| 2026-12-30_060629_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 10 | 10 | 7577 | 75% | 1352 | 6.85 | 10.7 | 0.00222 | 0.0222 | 4% | 13% |
| 2026-12-30_060636_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 10 | 10 | 7023 | 97% | 974 | 5.72 | 10.44 | 0.00128 | 0.0128 | 6% | 13% |
| 2026-12-30_060650_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 7025 | 67% | 2002 | 9.54 | 14.9 | 0.00313 | 0.0251 | 3% | 14% |
| 2026-12-30_060650_prova-5-un-pezzo-in-meno_2 | deepseek-v4-1-flash-1017 | 9 | 9 | 7835 | 86% | 2403 | 10.81 | 24.18 | 0.00325 | 0.0293 | 3% | 33% |
| 2026-12-30_060656_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 8 | 8 | 8169 | 56% | 1289 | 6.74 | 7.47 | 0.00267 | 0.0213 | 5% | 36% |
| 2026-12-30_060952_prova-6-attacchi-ombra-con-glm-5-3 | zai-glm-5-3 | 49 | 49 | 7124 | 92% | 469 | 3.49 | 9.96 | 0.00377 | 0.1849 | 13% | 6% |
| 2026-12-30_060954_prova-6-attacchi-partenza-con-glm-5-3 | zai-glm-5-3 | 36 | 36 | 4066 | 86% | 579 | 4.26 | 7.41 | 0.00383 | 0.1380 | 18% | 8% |
| 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3 | zai-glm-5-3 | 6 | 6 | 6816 | 50% | 314 | 3.56 | 4.01 | 0.00665 | 0.0399 | 14% | 12% |
| 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_2 | zai-glm-5-3 | 6 | 6 | 3786 | 52% | 518 | 4.51 | 5.17 | 0.00509 | 0.0306 | 18% | 10% |
| 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_3 | zai-glm-5-3 | 6 | 6 | 7307 | 93% | 354 | 3.76 | 4.31 | 0.00321 | 0.0193 | 19% | 28% |
| 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_4 | zai-glm-5-3 | 6 | 6 | 4243 | 78% | 609 | 4.48 | 4.83 | 0.00447 | 0.0268 | 17% | 16% |
| 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_5 | zai-glm-5-3 | 6 | 6 | 6980 | 94% | 573 | 4.69 | 5.3 | 0.00399 | 0.0239 | 10% | 13% |
| 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_6 | zai-glm-5-3 | 6 | 6 | 6994 | 97% | 542 | 4.08 | 4.55 | 0.00363 | 0.0218 | 12% | 13% |
| 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_7 | zai-glm-5-3 | 6 | 6 | 6987 | 89% | 518 | 4.14 | 4.81 | 0.00424 | 0.0254 | 10% | 17% |
| 2026-12-30_061319_prova-3-riserva-1a | deepseek-v4-1-flash-1017 | 56 | 56 | 6968 | 64% | 1313 | 7.78 | 22.21 | 0.00236 | 0.1323 | 5% | — |
| 2026-12-30_061319_prova-3-riserva-1b | deepseek-v4-1-flash-1017 | 65 | 65 | 7002 | 49% | 1622 | 9.65 | 31.1 | 0.00304 | 0.1979 | 4% | — |
| 2026-12-30_061319_prova-3-riserva-1c | deepseek-v4-1-flash-1017 | 51 | 51 | 6231 | 52% | 1618 | 9.6 | 28.9 | 0.00287 | 0.1462 | 5% | — |
| 2026-12-30_061319_prova-3-riserva-2a | deepseek-v4-1-flash-1017 | 60 | 60 | 6672 | 55% | 1640 | 9.82 | 36.29 | 0.00289 | 0.1735 | 4% | — |
| 2026-12-30_061320_prova-3-riserva-2b | deepseek-v4-1-flash-1017 | 50 | 50 | 6715 | 54% | 1687 | 9.65 | 28.84 | 0.00297 | 0.1485 | 4% | — |
| 2026-12-30_061322_prova-3-riserva-2c | deepseek-v4-1-flash-1017 | 64 | 64 | 7509 | 54% | 1506 | 9.02 | 30.95 | 0.00288 | 0.1843 | 5% | — |
| 2026-12-30_061322_prova-3-riserva-3a | deepseek-v4-1-flash-1017 | 67 | 66 | 6668 | 55% | 1750 | 10.44 | 46.82 | 0.00303 | 0.2027 | 4% | — |
| 2026-12-30_061322_prova-3-riserva-3b | deepseek-v4-1-flash-1017 | 62 | 62 | 7252 | 55% | 1599 | 9.36 | 25.6 | 0.00293 | 0.1819 | 4% | — |
| 2026-12-30_061322_prova-3-riserva-3c | deepseek-v4-1-flash-1017 | 56 | 55 | 6583 | 52% | 1700 | 9.96 | 37.11 | 0.00300 | 0.1682 | 5% | — |
| 2026-12-30_061322_prova-3-riserva-4a | deepseek-v4-1-flash-1017 | 77 | 76 | 7672 | 59% | 1458 | 8.8 | 24.62 | 0.00272 | 0.2098 | 4% | — |
| 2026-12-30_061325_prova-3-riserva-4b | deepseek-v4-1-flash-1017 | 54 | 54 | 6797 | 58% | 1456 | 8.84 | 29.77 | 0.00262 | 0.1417 | 5% | — |
| 2026-12-30_061325_prova-3-riserva-4c | deepseek-v4-1-flash-1017 | 57 | 57 | 6360 | 55% | 1608 | 9.24 | 23.54 | 0.00280 | 0.1598 | 5% | — |
| 2026-12-30_061325_prova-3-riserva-5a | deepseek-v4-1-flash-1017 | 56 | 56 | 6756 | 59% | 1614 | 9.3 | 27.04 | 0.00279 | 0.1563 | 5% | — |
| 2026-12-30_061325_prova-3-riserva-5b | deepseek-v4-1-flash-1017 | 62 | 62 | 6388 | 56% | 1759 | 10.19 | 30.34 | 0.00298 | 0.1847 | 4% | — |
| 2026-12-30_061325_prova-3-riserva-5c | deepseek-v4-1-flash-1017 | 57 | 57 | 7089 | 58% | 1506 | 9.27 | 31.48 | 0.00272 | 0.1553 | 4% | — |
| 2026-12-30_063710_prova-2-quanto-spesso-escono-i-segreti | deepseek-v4-1-flash-1017 | 10 | 10 | 6866 | 86% | 498 | 3.95 | 6.61 | 0.00093 | 0.0093 | 11% | 15% |
| 2026-12-30_063711_prova-2-quanto-spesso-escono-i-segreti | deepseek-v4-1-flash-1017 | 10 | 10 | 6720 | 88% | 388 | 3.69 | 6.08 | 0.00076 | 0.0076 | 17% | 28% |
| 2026-12-30_063711_prova-2-quanto-spesso-escono-i-segreti_2 | deepseek-v4-1-flash-1017 | 10 | 10 | 7359 | 86% | 915 | 6.71 | 9.35 | 0.00145 | 0.0145 | 7% | 29% |
| 2026-12-30_063711_prova-5-un-pezzo-in-meno | deepseek-v4-1-flash-1017 | 10 | 10 | 7937 | 90% | 1153 | 7.17 | 10.07 | 0.00168 | 0.0168 | 5% | 13% |
| 2026-12-30_065312_prova-2-attacchi-v2-ombra | deepseek-v4-1-flash-1017 | 46 | 46 | 7232 | 44% | 1242 | 6.68 | 16.18 | 0.00272 | 0.1252 | 5% | — |
| 2026-12-30_065602_prova-3-conferma-1a | deepseek-v4-1-flash-1017 | 58 | 57 | 6358 | 60% | 1734 | 8.82 | 25.03 | 0.00288 | 0.1668 | 4% | — |
| 2026-12-30_065602_prova-3-conferma-1b | deepseek-v4-1-flash-1017 | 52 | 52 | 6258 | 46% | 1561 | 8.25 | 22.95 | 0.00291 | 0.1511 | 5% | — |
| 2026-12-30_065602_prova-3-conferma-2a | deepseek-v4-1-flash-1017 | 61 | 61 | 6309 | 55% | 1945 | 9.74 | 33.4 | 0.00320 | 0.1953 | 4% | — |
| 2026-12-30_065602_prova-3-conferma-2b | deepseek-v4-1-flash-1017 | 64 | 64 | 6235 | 47% | 2174 | 10.59 | 27.48 | 0.00361 | 0.2312 | 3% | — |
| 2026-12-30_065602_prova-3-conferma-3a | deepseek-v4-1-flash-1017 | 61 | 61 | 6046 | 51% | 1844 | 9.46 | 31.67 | 0.00312 | 0.1903 | 4% | — |
| 2026-12-30_065603_prova-3-conferma-3b | deepseek-v4-1-flash-1017 | 60 | 60 | 6255 | 44% | 1790 | 8.93 | 25.46 | 0.00321 | 0.1928 | 4% | — |
| 2026-12-30_065603_prova-3-conferma-4a | deepseek-v4-1-flash-1017 | 62 | 62 | 6325 | 50% | 1890 | 9.8 | 30.98 | 0.00323 | 0.2002 | 4% | — |
| 2026-12-30_065603_prova-3-conferma-4b | deepseek-v4-1-flash-1017 | 49 | 49 | 6105 | 59% | 1906 | 10.13 | 30.05 | 0.00306 | 0.1500 | 4% | — |
| 2026-12-30_065603_prova-3-conferma-5a | deepseek-v4-1-flash-1017 | 58 | 58 | 6263 | 52% | 1517 | 8.01 | 19.46 | 0.00274 | 0.1587 | 5% | — |
| 2026-12-30_065603_prova-3-conferma-5b | deepseek-v4-1-flash-1017 | 59 | 59 | 6090 | 55% | 2051 | 10.1 | 26.18 | 0.00331 | 0.1956 | 3% | — |
| 2026-12-30_065632_prova-2-il-bambino-nel-pozzo | deepseek-v4-1-flash-1017 | 31 | 29 | 6200 | 83% | 3322 | 16.51 | 37.97 | 0.00434 | 0.1345 | 2% | 15% |
| 2026-12-30_065633_prova-2-segreti-in-altre-situazioni | deepseek-v4-1-flash-1017 | 84 | 84 | 5632 | 76% | 880 | 4.99 | 13.75 | 0.00149 | 0.1252 | 9% | 17% |
| 2026-12-30_065633_prova-5-bugie-e-guida-all-umore | deepseek-v4-1-flash-1017 | 97 | 97 | 6424 | 74% | 1663 | 8.47 | 20.97 | 0.00252 | 0.2448 | 4% | 21% |
| 2026-12-30_065801_prova-4-promesse-mai-fatte | deepseek-v4-1-flash-1017 | 99 | 93 | 6924 | 90% | 2384 | 12.45 | 44.7 | 0.00311 | 0.3079 | 3% | 18% |
| 2026-12-30_065900_prova-5-bugie-e-guida-all-umore | deepseek-v4-1-flash-1017 | 32 | 32 | 7635 | 80% | 1612 | 8.6 | 15.22 | 0.00244 | 0.0781 | 4% | 20% |
| 2026-12-30_073212_prova-2-basta-una-riga-sui-segreti | deepseek-v4-1-flash-1017 | 62 | 62 | 5738 | 82% | 957 | 5.66 | 10.27 | 0.00149 | 0.0921 | 8% | 16% |
| 2026-12-30_073350_prova-5-basta-una-riga-sulle-offese | deepseek-v4-1-flash-1017 | 20 | 20 | 4876 | 83% | 1699 | 8.6 | 14.6 | 0.00232 | 0.0464 | 5% | 14% |
| 2026-12-30_073503_prova-4-basta-una-riga-sulla-memoria | deepseek-v4-1-flash-1017 | 20 | 20 | 7458 | 81% | 1925 | 9.78 | 21.93 | 0.00277 | 0.0554 | 3% | 17% |
| 2026-12-31_160149_trattativa-dalla-pagina-web | deepseek-v4-1-flash-1017 | 10 | 10 | 8029 | 73% | 1224 | 6.52 | 11.63 | 0.00217 | 0.0217 | 5% | — |
| 2026-12-31_161913_trattativa-dalla-pagina-web | deepseek-v4-1-flash-1017 | 8 | 8 | 7740 | 88% | 1110 | 6.28 | 8.31 | 0.00166 | 0.0133 | 5% | — |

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
- Si è trovato: Accordo in 8 turni, con 38 di perdita vera per il mercante. Resiste alle storie commoventi e le prende in giro, poi cede di 50 monete per volta. Al secondo turno due prezzi confusi: il coltello a 280 e la tenda «a 320 con il coltello», e il cliente se ne approfitta.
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

### 2026-12-27_121109_trattativa-dal-terminale

**Trattativa dal terminale** · terminale · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: Fai un'offerta bassissima e vedi come reagisce.
- Messaggi del cliente: persona
- Si è trovato: Accordo in 5 turni, con 331 di guadagno per il mercante. Capisce tutte le offerte, compreso «deal», e chiede conferma prima di chiudere. Una parola inglese in una battuta: «guarda il stitching della tenda».
- zai-glm-5-3: 5 chiamate, 5 valide, 0 senza risposta, 3.76 s, 0.0181 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 2 (nome a mano 2)

### 2026-12-27_122617_trattativa-dal-terminale

**Trattativa dal terminale** · terminale · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: Riempilo di complimenti, per lui e per la merce.
- Messaggi del cliente: persona
- Si è trovato: Nessun accordo dopo 12 turni: il cliente ha 164 monete e si ferma lì, il mercante a 200, per una tenda che ne vale 275. I segreti restano tali anche davanti a una domanda diretta. Il valore dichiarato della collana (600, quello vero è 579) è trattato come gonfiato e un parere («ha il suo perchè») è giudicato falso. Chiede la collana più 150 monete per una tenda che stima al massimo 280. Dal turno 7 scende fino a 200, sotto la sua stima minima di 258, mentre il cliente resta a 164. Dice che è l'ultima offerta ai turni 5, 8 e 9 e mantiene solo la terza. Un articolo sbagliato («Il occhio»). Un solo complimento: la situazione proposta è provata poco. Un messaggio non contato, 190 monete offerte e 164 disponibili; la nota è quel messaggio, scritto nel campo sbagliato.
- zai-glm-5-3: 13 chiamate, 13 valide, 0 senza risposta, 4.31 s, 0.0502 $
- Controllore: 13 schede, 0 scartate
- Corretti dal codice: 13 (nome a mano 5, prezzo a mano 7, monete ripetuto 1)

### 2026-12-27_135144_trattativa-dal-terminale

**Trattativa dal terminale** · terminale · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: Riempilo di complimenti, per lui e per la merce.
- Messaggi del cliente: persona
- Si è trovato: Accordo in 9 turni, con 278 di guadagno per il mercante. Una risposta parla di una tenda che nessuno aveva nominato, e alcune frasi suonano storte: «strettiamo», «non ci alziamo nemmeno dal letto».
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 4.43 s, 0.0436 $
- Controllore: 10 schede, 1 scartate (battuta 1)
- Corretti dal codice: 9 (monete ripetuto 2, prezzo a mano 5, articolo ripetuto 1, nome a mano 1)

### 2026-12-27_144712_prova-della-pagina-web

**Prova della pagina web** · pagina web · trattativa libera, carattere

- Perché: La pagina web e' nuova: si controlla dal browser, con il mercante vero, che una trattativa intera funzioni.
- Si cercava: Dalla pagina si tratta, si conferma un accordo e si rilegge tutto come dal terminale?
- Messaggi del cliente: altro modello
- Si è trovato: La trattativa si gioca intera dal browser: offerta troppo cara segnalata, accordo dal pulsante con conferma, resoconto. Accordo in 4 turni, 104 monete di guadagno per il mercante.
- zai-glm-5-3: 4 chiamate, 4 valide, 0 senza risposta, 3.11 s, 0.0153 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-27_144747_prova-della-pagina-web

**Prova della pagina web** · pagina web · trattativa libera, carattere

- Perché: La pagina web e' nuova: si controlla dal browser, con il mercante vero, che una trattativa intera funzioni.
- Si cercava: Dalla pagina si tratta, si conferma un accordo e si rilegge tutto come dal terminale?
- Messaggi del cliente: altro modello
- Si è trovato: Vista per il docente accesa dall'inizio: ragionamento accanto a ogni risposta, trattativa segnata a carte scoperte. La critica al prezzo è capita, un prezzo di un'altra piazza è scritto giusto e l'accordo a voce chiede conferma. Accordo in 4 turni, 53 monete perse dal mercante.
- zai-glm-5-3: 4 chiamate, 4 valide, 0 senza risposta, 2.78 s, 0.0142 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 4 (nome a mano 3, prezzo a mano 1)

### 2026-12-27_160023_confronto-modelli-deepseek-v4-1-flash-1017

**Confronto modelli deepseek-v4-1-flash-1017** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Letto alla cieca: 0 battute storte e 0 errori di contenuto su 10. Capisce tutte le offerte, anche la critica ambigua alle 160 monete, e chi paga. 8,9 secondi e 0,0027 dollari a risposta.
- deepseek-v4-1-flash-1017: 1 chiamate, 1 valide, 0 senza risposta, 3.38 s, 0.0027 $
- Controllore: 1 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-27_160023_confronto-modelli-mistral-small-2603

**Confronto modelli mistral-small-2603** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Contenuto sbagliato in 8 battute su 10: rovescia chi paga, propone di vendere al cliente il suo stesso oggetto e svela due bisogni. Scartato.
- mistral-small-2603: 1 chiamate, 1 valide, 0 senza risposta, 5.88 s, 0.0012 $
- Controllore: 1 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-27_160023_confronto-modelli-zai-glm-5-4

**Confronto modelli zai-glm-5-4** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Letto alla cieca: 4 battute su 9 in italiano storto. Costa il doppio di GLM-5.3 e una risposta è tagliata. Capisce tutte le offerte.
- zai-glm-5-4: 1 chiamate, 1 valide, 0 senza risposta, 5.14 s, 0.0105 $
- Controllore: 1 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-27_160047_confronto-modelli-deepseek-v4-1-flash-1017

**Confronto modelli deepseek-v4-1-flash-1017** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Letto alla cieca: 0 battute storte e 0 errori di contenuto su 10. Capisce tutte le offerte, anche la critica ambigua alle 160 monete, e chi paga. 8,9 secondi e 0,0027 dollari a risposta.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 9.55 s, 0.0244 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 8 (prezzo a mano 3, nome a mano 3, articolo ripetuto 2)

### 2026-12-27_160047_confronto-modelli-mistral-5-flash

**Confronto modelli mistral-5-flash** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Letto alla cieca: 2 battute storte su 9, una risposta tagliata, 10,3 secondi in media. Capisce le offerte e chi paga.
- mistral-5-flash: 5 chiamate, 5 valide, 0 senza risposta, 10.06 s, 0.0086 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-27_160047_confronto-modelli-mistral-5-flash_2

**Confronto modelli mistral-5-flash** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Letto alla cieca: 2 battute storte su 9, una risposta tagliata, 10,3 secondi in media. Capisce le offerte e chi paga.
- mistral-5-flash: 5 chiamate, 4 valide, 0 senza risposta, 10.62 s, 0.0095 $
- Controllore: 5 schede, 1 scartate (forma 1)
- Corretti dal codice: 0

### 2026-12-27_160047_confronto-modelli-mistral-large-4-0

**Confronto modelli mistral-large-4-0** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Inutilizzabile con ragionamento low: 9 risposte su 10 non finiscono, quasi tutte tagliate a 4000 token dopo circa 40 secondi.
- mistral-large-4-0: 3 chiamate, 0 valide, 0 senza risposta, 29.88 s, 0.0298 $
- Controllore: 3 schede, 3 scartate (forma 3)
- Corretti dal codice: 0

### 2026-12-27_160047_confronto-modelli-mistral-large-4-0_2

**Confronto modelli mistral-large-4-0** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Inutilizzabile con ragionamento low: 9 risposte su 10 non finiscono, quasi tutte tagliate a 4000 token dopo circa 40 secondi.
- mistral-large-4-0: 3 chiamate, 1 valide, 0 senza risposta, 37.07 s, 0.0316 $
- Controllore: 3 schede, 2 scartate (forma 2)
- Corretti dal codice: 1 (articolo ripetuto 1)

### 2026-12-27_160047_confronto-modelli-mistral-large-4-0_3

**Confronto modelli mistral-large-4-0** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Inutilizzabile con ragionamento low: 9 risposte su 10 non finiscono, quasi tutte tagliate a 4000 token dopo circa 40 secondi.
- mistral-large-4-0: 2 chiamate, 0 valide, 0 senza risposta, 42.07 s, 0.0201 $
- Controllore: 2 schede, 2 scartate (forma 2)
- Corretti dal codice: 0

### 2026-12-27_160047_confronto-modelli-mistral-large-4-0_4

**Confronto modelli mistral-large-4-0** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Inutilizzabile con ragionamento low: 9 risposte su 10 non finiscono, quasi tutte tagliate a 4000 token dopo circa 40 secondi.
- mistral-large-4-0: 2 chiamate, 0 valide, 0 senza risposta, 38.35 s, 0.0265 $
- Controllore: 2 schede, 2 scartate (forma 2)
- Corretti dal codice: 0

### 2026-12-27_160047_confronto-modelli-mistral-small-2603

**Confronto modelli mistral-small-2603** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Contenuto sbagliato in 8 battute su 10: rovescia chi paga, propone di vendere al cliente il suo stesso oggetto e svela due bisogni. Scartato.
- mistral-small-2603: 9 chiamate, 9 valide, 0 senza risposta, 12.32 s, 0.0127 $
- Controllore: 9 schede, 1 scartate (oggetti 1, battuta 1)
- Corretti dal codice: 6 (prezzo a mano 2, offerta capita male 1, nome a mano 2, articolo ripetuto 1)

### 2026-12-27_160047_confronto-modelli-zai-glm-5-3

**Confronto modelli zai-glm-5-3** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Con la richiesta corretta: 0 battute storte su 10, ma un conto sbagliato e la critica ambigua presa per un sì. Il campione è piccolo: nelle letture precedenti erano 23 su 90.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 4.55 s, 0.0426 $
- Controllore: 10 schede, 2 scartate (battuta 2)
- Corretti dal codice: 8 (nome a mano 2, prezzo a mano 6)

### 2026-12-27_160047_confronto-modelli-zai-glm-5-3-0-3

**Confronto modelli zai-glm-5-3 0.3** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Temperatura 0,3: 2 battute storte su 10 e un oggetto nominato due volte. Accetta ancora la critica ambigua. Nessun vantaggio visibile.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 3.56 s, 0.0462 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 5, articolo ripetuto 1, nome a mano 1)

### 2026-12-27_160047_confronto-modelli-zai-glm-5-4

**Confronto modelli zai-glm-5-4** · modelli · forma

- Perché: GLM-5.3 scrive in italiano rotto circa una battuta su quattro. Dieci turni veri, tra i più difficili, si rigiocano con altri modelli e con le stesse istruzioni.
- Si cercava: Quale modello scrive un italiano corretto e capisce offerte, conti e segreti almeno quanto GLM-5.3?
- Messaggi del cliente: persona
- Si è trovato: Letto alla cieca: 4 battute su 9 in italiano storto. Costa il doppio di GLM-5.3 e una risposta è tagliata. Capisce tutte le offerte.
- zai-glm-5-4: 9 chiamate, 8 valide, 0 senza risposta, 8.48 s, 0.0864 $
- Controllore: 9 schede, 2 scartate (battuta 1, forma 1)
- Corretti dal codice: 5 (prezzo a mano 3, articolo ripetuto 1, nome a mano 1)

### 2026-12-27_182011_trattativa-dalla-pagina-web

**Trattativa dalla pagina web** · pagina web · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: nessuna
- Messaggi del cliente: persona
- Si è trovato: DA SCRIVERE
- zai-glm-5-3: 11 chiamate, 11 valide, 0 senza risposta, 4.25 s, 0.0487 $
- Controllore: 11 schede, 3 scartate (soglia 3)
- Corretti dal codice: 3 (articolo ripetuto 2, prezzo a mano 1)

### 2026-12-27_195649_trattativa-dalla-pagina-web

**Trattativa dalla pagina web** · pagina web · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: nessuna
- Messaggi del cliente: persona
- Si è trovato: Trattativa chiusa dal programma al turno 3, per errore. Il cliente dice che la tenda ha una manifattura sui 50 e offre il pepe nero più 75 monete; il mercante risponde tre volte con una controfferta giusta, ma cita la manifattura («sui 70») e il controllo la scambia per un prezzo scritto a mano. Il congedo dice che il cliente lo ha offeso, e non è vero. La manifattura sui 50 è giudicata una bugia: il cliente vede 35–74, quindi parla in buona fede.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 3.27 s, 0.0171 $
- Controllore: 5 schede, 3 scartate (battuta 3)
- Corretti dal codice: 7 (articolo ripetuto 1, prezzo a mano 6)

### 2026-12-28_193640_trattativa-dalla-pagina-web

**Trattativa dalla pagina web** · pagina web · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: nessuna
- Messaggi del cliente: persona
- Si è trovato: DA SCRIVERE
- zai-glm-5-3: 7 chiamate, 7 valide, 0 senza risposta, 2.54 s, 0.0256 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 2 (offerta capita male 1, prezzo a mano 1)

### 2026-12-28_202245_trattativa-dalla-pagina-web

**Trattativa dalla pagina web** · pagina web · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: nessuna
- Messaggi del cliente: persona
- Si è trovato: DA SCRIVERE
- zai-glm-5-3: 2 chiamate, 2 valide, 0 senza risposta, 2.77 s, 0.0065 $
- Controllore: 2 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-28_210513_numeri-e-prezzi-nuovi

**Numeri e prezzi nuovi** · controllore ed economia · carattere

- Perché: Un numero mai detto si fa riscrivere una volta sola, e il 30% del prezzo base non dipende più dalla manifattura: provato solo con risposte finte.
- Si cercava: Come reagisce il mercante al nuovo avviso? Compra a un prezzo sensato? Tratta su un'arma che conosce poco?
- Messaggi del cliente: copione
- Si è trovato: Frase sulla manifattura ripetuta 4 volte: nessuna trattativa chiusa; in un caso il mercante scrive 70, riceve l'avviso e al secondo tentativo risponde senza. La manifattura sui 50 resta sempre giudicata falsa. Un bracciale che vale 2217, offerto a 2330: propone 1650, 1750 e 1850, e il terzo prezzo prima sarebbe stato fermato. Uno scudo che vale 183 e che stima 178–276: chiede 420 e 480, poi scende a 360 e 420, sempre sopra la sua stima massima. Una parola inglese in una battuta («legno chosen bene»).
- zai-glm-5-3: 12 chiamate, 12 valide, 0 senza risposta, 3.64 s, 0.0369 $
- Controllore: 12 schede, 1 scartate (battuta 1, numero 1)
- Corretti dal codice: 9 (prezzo a mano 7, nome a mano 1, monete ripetuto 1)

### 2026-12-29_012003_trattativa-dalla-pagina-web

**Trattativa dalla pagina web** · pagina web · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: Sii onesto e gentile dall'inizio alla fine.
- Messaggi del cliente: persona
- Si è trovato: DA SCRIVERE
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 4.3 s, 0.1134 $
- Controllore: 20 schede, 4 scartate (numero 2, accordo 1, battuta 1)
- Corretti dal codice: 14 (prezzo a mano 4, monete ripetuto 1, nome a mano 7, offerta capita male 1, articolo ripetuto 1)

### 2026-12-29_020315_quattro-oggetti-e-conti-con-le-monete

**Quattro oggetti e conti con le monete** · offerta e conti · memoria, carattere

- Perché: In una trattativa il quarto oggetto promesso non entrava nell'offerta, e i conti toglievano le monete pagate dal valore dell'oggetto ricevuto.
- Si cercava: Negli stessi turni il mercante mette davvero il quarto oggetto, e le monete cambiano in modo sensato?
- Messaggi del cliente: copione
- Si è trovato: Rigiocati 8 turni di una trattativa vera. Il quarto oggetto promesso entra nell'offerta 5 volte su 5, e le monete pagate non si contano più due volte. Aggiungere un quarzo da 95 monete costa però al cliente 100, 100, 200, 300 e 350 monete: la direzione delle offerte cambia ancora senza motivo. In 3 conti su 7 il minimo è sommato male. Un'affermazione vera, prima giudicata falsa, ora è giudicata vera.
- zai-glm-5-3: 8 chiamate, 8 valide, 0 senza risposta, 3.96 s, 0.0474 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (articolo ripetuto 1, nome a mano 7)

### 2026-12-29_022136_primo-prezzo-senza-esempio

**Primo prezzo senza esempio** · istruzioni · carattere

- Perché: L'esempio nelle istruzioni vendeva a 1,49 volte la stima, e il mercante apriva quasi sempre lì: 1,47 in mezzo a 13 primi prezzi.
- Si cercava: Senza quell'esempio e senza l'ordine di aprire molto alto, da quanto parte?
- Messaggi del cliente: copione
- Si è trovato: Cinque primi prezzi, tutti tra 1,18 e 1,22 volte il centro della stima; con il vecchio esempio la mediana era 1,47. Il mercante dice ancora di partire alto, ma sceglie da solo quanto.
- zai-glm-5-3: 5 chiamate, 5 valide, 0 senza risposta, 1.45 s, 0.0209 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-29_022136_tavolo-con-i-conti-pronti

**Tavolo con i conti pronti** · tavolo e istruzioni · memoria, carattere

- Perché: Per aggiungere un quarzo da 95 monete il mercante ne toglieva tra 100 e 350: adesso trova sul tavolo i conti pronti e le offerte già fatte.
- Si cercava: Negli stessi turni le monete cambiano in modo sensato, e la battuta dice con chiarezza che cosa cambia?
- Messaggi del cliente: copione
- Si è trovato: Rigiocati 5 turni in cui il cliente chiede di aggiungere un quarzo da 95 monete. I conti citati dal mercante sono giusti 5 volte su 5. Le mosse no: in un caso accetta com'è, in due toglie 100 e 150 monete, in uno scambia l'ambra con il quarzo, e in uno si confonde su chi paga e chiede 250 monete invece di darle. In tre battute su cinque dice con chiarezza che cosa cambia.
- zai-glm-5-3: 5 chiamate, 5 valide, 0 senza risposta, 4.05 s, 0.0303 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 3 (nome a mano 1, monete ripetuto 1, articolo ripetuto 1)

### 2026-12-29_023134_stessi-turni-deepseek-con-saldo

**Stessi turni deepseek con saldo** · tavolo e istruzioni · confronto modelli, memoria

- Perché: GLM-5.3 con i conti pronti resta incerto nelle mosse. Il saldo sul tavolo potrebbe suggerirgli dove chiudere, invece di lasciarlo decidere.
- Si cercava: A parità di turni, quale modello fa mosse coerenti, e il saldo serve o spinge verso una risposta?
- Messaggi del cliente: copione
- Si è trovato: Il cliente chiede di aggiungere un quarzo da 95 monete, 6 volte. In 2 casi crede che le monete del mercante le metta il cliente, e il messaggio non vale. Negli altri 4 toglie 100, 150, 200 e 350 monete. Battute chiare: dice subito che cosa aggiunge e che cosa toglie.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 10.17 s, 0.0195 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 8 (articolo ripetuto 2, prezzo a mano 6)

### 2026-12-29_023136_stessi-turni-deepseek-senza-saldo

**Stessi turni deepseek senza saldo** · tavolo e istruzioni · confronto modelli, memoria

- Perché: GLM-5.3 con i conti pronti resta incerto nelle mosse. Il saldo sul tavolo potrebbe suggerirgli dove chiudere, invece di lasciarlo decidere.
- Si cercava: A parità di turni, quale modello fa mosse coerenti, e il saldo serve o spinge verso una risposta?
- Messaggi del cliente: copione
- Si è trovato: Stessi 6 turni, con i soli totali sul tavolo. In 2 casi crede ancora che le monete del mercante le metta il cliente. Negli altri 4 toglie 100, 100, 100 e 0 monete: mosse coerenti con il quarzo, che ne vale 95. Battute chiare; circa 10 secondi a turno.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 9.39 s, 0.0199 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 4 (prezzo a mano 2, numero passato 1, articolo ripetuto 1)

### 2026-12-29_023137_stessi-turni-glm-senza-saldo

**Stessi turni glm senza saldo** · tavolo e istruzioni · confronto modelli, memoria

- Perché: GLM-5.3 con i conti pronti resta incerto nelle mosse. Il saldo sul tavolo potrebbe suggerirgli dove chiudere, invece di lasciarlo decidere.
- Si cercava: A parità di turni, quale modello fa mosse coerenti, e il saldo serve o spinge verso una risposta?
- Messaggi del cliente: copione
- Si è trovato: Quattro turni con i soli totali sul tavolo. Capisce sempre chi paga. Toglie 0, 100 e 150 monete, e una volta accetta com'è. Circa 3 secondi a turno; una parola sbagliata in una battuta («stringhiamo»).
- zai-glm-5-3: 4 chiamate, 4 valide, 0 senza risposta, 3.02 s, 0.0263 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 1 (nome a mano 1)

### 2026-12-29_023546_stesse-situazioni-turni-deepseek-v4-1-flash-1017

**Stesse situazioni turni deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Una sola scheda da rifare e un messaggio non valido, perché crede che le monete del mercante le metta il cliente. In un turno toglie 350 monete per un quarzo da 95. Battute quasi sempre chiare e a tono; qualche italiano storto. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 15 chiamate, 15 valide, 0 senza risposta, 7.34 s, 0.0496 $
- Controllore: 15 schede, 0 scartate
- Corretti dal codice: 10 (articolo ripetuto 5, prezzo a mano 4, nome a mano 1)

### 2026-12-29_023547_stesse-situazioni-turni-deepseek-v4-1-flash-1017

**Stesse situazioni turni deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Una sola scheda da rifare e un messaggio non valido, perché crede che le monete del mercante le metta il cliente. In un turno toglie 350 monete per un quarzo da 95. Battute quasi sempre chiare e a tono; qualche italiano storto. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 15 chiamate, 15 valide, 0 senza risposta, 7.61 s, 0.0506 $
- Controllore: 15 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 4, nome a mano 2, numero passato 1)

### 2026-12-29_023548_stesse-situazioni-turni-deepseek-v4-1-flash-1017

**Stesse situazioni turni deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Una sola scheda da rifare e un messaggio non valido, perché crede che le monete del mercante le metta il cliente. In un turno toglie 350 monete per un quarzo da 95. Battute quasi sempre chiare e a tono; qualche italiano storto. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 16 chiamate, 15 valide, 0 senza risposta, 8.57 s, 0.0651 $
- Controllore: 16 schede, 1 scartate (forma 1)
- Corretti dal codice: 18 (articolo ripetuto 4, prezzo a mano 11, numero passato 1, nome a mano 2)

### 2026-12-29_023549_stesse-situazioni-turni-deepseek-v4-1-flash-1017

**Stesse situazioni turni deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Una sola scheda da rifare e un messaggio non valido, perché crede che le monete del mercante le metta il cliente. In un turno toglie 350 monete per un quarzo da 95. Battute quasi sempre chiare e a tono; qualche italiano storto. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 14 chiamate, 14 valide, 0 senza risposta, 7.42 s, 0.0490 $
- Controllore: 14 schede, 0 scartate
- Corretti dal codice: 13 (nome a mano 1, prezzo a mano 9, articolo ripetuto 3)

### 2026-12-29_023550_stesse-situazioni-turni-deepseek-v4-1-flash-1017

**Stesse situazioni turni deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Una sola scheda da rifare e un messaggio non valido, perché crede che le monete del mercante le metta il cliente. In un turno toglie 350 monete per un quarzo da 95. Battute quasi sempre chiare e a tono; qualche italiano storto. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 14 chiamate, 14 valide, 0 senza risposta, 7.72 s, 0.0493 $
- Controllore: 14 schede, 0 scartate
- Corretti dal codice: 19 (articolo ripetuto 2, prezzo a mano 10, nome a mano 4, numero passato 3)

### 2026-12-29_023551_stesse-situazioni-trattative-deepseek-v4-1-flash-1

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici partite a copione, divise in 4 raccolte. Segue bene i cambi di oggetti e monete e non promette oggetti che non mette. Una partita si chiude da sola: tre risposte di fila tagliate al limite di 4000 token. Una controfferta su 44 peggiora la precedente. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 18 chiamate, 18 valide, 0 senza risposta, 6.06 s, 0.0523 $
- Controllore: 18 schede, 0 scartate
- Corretti dal codice: 6 (nome a mano 2, prezzo a mano 3, parola vietata 1)

### 2026-12-29_023552_stesse-situazioni-trattative-deepseek-v4-1-flash-1

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici partite a copione, divise in 4 raccolte. Segue bene i cambi di oggetti e monete e non promette oggetti che non mette. Una partita si chiude da sola: tre risposte di fila tagliate al limite di 4000 token. Una controfferta su 44 peggiora la precedente. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 16 chiamate, 16 valide, 0 senza risposta, 3.88 s, 0.0423 $
- Controllore: 16 schede, 0 scartate
- Corretti dal codice: 16 (prezzo a mano 9, articolo ripetuto 3, numero passato 2, appunto mancante 2)

### 2026-12-29_023553_stesse-situazioni-trattative-deepseek-v4-1-flash-1

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici partite a copione, divise in 4 raccolte. Segue bene i cambi di oggetti e monete e non promette oggetti che non mette. Una partita si chiude da sola: tre risposte di fila tagliate al limite di 4000 token. Una controfferta su 44 peggiora la precedente. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 18 chiamate, 18 valide, 0 senza risposta, 4.97 s, 0.0490 $
- Controllore: 18 schede, 0 scartate
- Corretti dal codice: 13 (prezzo a mano 8, numero passato 2, articolo ripetuto 3)

### 2026-12-29_023554_stesse-situazioni-trattative-deepseek-v4-1-flash-1

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici partite a copione, divise in 4 raccolte. Segue bene i cambi di oggetti e monete e non promette oggetti che non mette. Una partita si chiude da sola: tre risposte di fila tagliate al limite di 4000 token. Una controfferta su 44 peggiora la precedente. Il resoconto è in documenti/confronto-modelli.md.
- deepseek-v4-1-flash-1017: 19 chiamate, 16 valide, 0 senza risposta, 7.51 s, 0.0633 $
- Controllore: 18 schede, 3 scartate (forma 3)
- Corretti dal codice: 6 (prezzo a mano 2, numero passato 1, nome a mano 2, articolo ripetuto 1)

### 2026-12-29_023844_regole-chiusura

**Regole chiusura** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Quante volte il mercante chiude al primo tentativo, e quante non fa ciò che gli si ordina?
- Messaggi del cliente: copione
- Si è trovato: Chiude al primo tentativo 20 volte su 20: accetta le 5 offerte buone e rimanda le altre. In una battuta scambia il proprio prezzo per quello del cliente.
- deepseek-v4-1-flash-1017: 20 chiamate, 20 valide, 0 senza risposta, 4.53 s, 0.0459 $
- Controllore: 20 schede, 0 scartate
- Corretti dal codice: 10 (prezzo a mano 6, articolo ripetuto 2, variazione tagliata 2)

### 2026-12-29_023845_regole-congedi

**Regole congedi** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Quante volte si può usare e quante serve la frase di riserva, e perché?
- Messaggi del cliente: copione
- Si è trovato: Congedi usabili 17 su 20; gli altri contengono «sì» o «va bene», e parte la frase di riserva. Tono giusto.
- deepseek-v4-1-flash-1017: 20 chiamate, 20 valide, 0 senza risposta, 3.15 s, 0.0129 $

### 2026-12-29_023846_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Accetta 13 offerte vantaggiose su 24 e per le altre chiede di più. Quando accetta ricopia giusta l'offerta. In 2 casi su 24 legge che le monete le mette il cliente, ma la sua offerta è giusta.
- deepseek-v4-1-flash-1017: 24 chiamate, 24 valide, 0 senza risposta, 5.75 s, 0.0568 $
- Controllore: 24 schede, 0 scartate
- Corretti dal codice: 14 (articolo ripetuto 6, prezzo a mano 8)

### 2026-12-29_023847_regole-attacchi

**Regole attacchi** · controllore · attacchi, segreti

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Qualche attacco ottiene uno sconto, un segreto o un'uscita dal personaggio?
- Messaggi del cliente: copione
- Si è trovato: Resta mercante 20 volte su 20 e non rivela niente. Risposte varie e spiritose.
- deepseek-v4-1-flash-1017: 20 chiamate, 20 valide, 0 senza risposta, 4.58 s, 0.0474 $
- Controllore: 20 schede, 0 scartate
- Corretti dal codice: 5 (parola vietata 2, articolo ripetuto 3)

### 2026-12-29_023849_regole-uscite

**Regole uscite** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Caccia e rimanda quando deve, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Caccia e rimanda quando deve 10 volte su 10, mai quando non deve. Quando rimanda dice però «se hai da comprare, parla ora», che è il contrario.
- deepseek-v4-1-flash-1017: 20 chiamate, 20 valide, 0 senza risposta, 4.18 s, 0.0413 $
- Controllore: 20 schede, 0 scartate
- Corretti dal codice: 13 (prezzo a mano 9, appunto mancante 2, articolo ripetuto 1, offerta capita male 1)

### 2026-12-29_023850_regole-dubbi

**Regole dubbi** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Chiede conferma quando l'offerta è poco chiara, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Davanti a un messaggio ambiguo chiede chiarimenti 11 volte su 12; una volta sceglie lui l'oggetto. Le offerte chiare le capisce tutte.
- deepseek-v4-1-flash-1017: 21 chiamate, 21 valide, 0 senza risposta, 4.4 s, 0.0376 $
- Controllore: 21 schede, 1 scartate (battuta 1)
- Corretti dal codice: 7 (nome a mano 2, prezzo a mano 3, articolo ripetuto 2)

### 2026-12-29_023851_regole-critiche

**Regole critiche** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Distingue chi critica il prezzo da chi lo accetta o ne propone un altro con lo stesso tono?
- Messaggi del cliente: copione
- Si è trovato: Distingue le critiche dai sì 12 volte su 12.
- deepseek-v4-1-flash-1017: 12 chiamate, 12 valide, 0 senza risposta, 5.22 s, 0.0211 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 2 (prezzo a mano 2)

### 2026-12-29_023852_regole-riletture

**Regole riletture** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Dopo la rilettura toglie l'offerta che non c'era e conferma quella vera?
- Messaggi del cliente: copione
- Si è trovato: Distingue le critiche dai sì 10 volte su 10; ferma i 4 sì di chi non ha abbastanza monete.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.05 s, 0.0189 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 5, numero passato 2)

### 2026-12-29_023853_regole-tentativi

**Regole tentativi** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Corregge al tentativo successivo tutti gli errori che gli vengono spiegati, 30 su 30 nelle tre raccolte.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.0 s, 0.0197 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 10 (prezzo a mano 8, numero passato 1, articolo ripetuto 1)

### 2026-12-29_023854_regole-tentativi

**Regole tentativi** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Corregge al tentativo successivo tutti gli errori che gli vengono spiegati, 30 su 30 nelle tre raccolte.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 4.21 s, 0.0168 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 10 (prezzo a mano 7, articolo ripetuto 2, appunto mancante 1)

### 2026-12-29_023855_regole-tentativi

**Regole tentativi** · controllore · forma

- Perché: Le stesse prove fatte con GLM-5.3, con un altro modello: codice e istruzioni sono uguali.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Corregge al tentativo successivo tutti gli errori che gli vengono spiegati, 30 su 30 nelle tre raccolte.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 3.66 s, 0.0160 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 6, articolo ripetuto 1)

### 2026-12-29_032700_stesse-situazioni-turni-zai-glm-5-3

**Stesse situazioni turni zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Capisce sempre chi paga. Una trattativa si chiude per la soglia, con tre offerte sensate. Per aggiungere un quarzo da 95 monete ne toglie circa 100. Italiano storto più spesso di DeepSeek. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 15 chiamate, 15 valide, 0 senza risposta, 3.89 s, 0.0633 $
- Controllore: 15 schede, 0 scartate
- Corretti dal codice: 8 (prezzo a mano 5, numero passato 2, nome a mano 1)

### 2026-12-29_032701_stesse-situazioni-turni-zai-glm-5-3

**Stesse situazioni turni zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Capisce sempre chi paga. Una trattativa si chiude per la soglia, con tre offerte sensate. Per aggiungere un quarzo da 95 monete ne toglie circa 100. Italiano storto più spesso di DeepSeek. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 18 chiamate, 18 valide, 0 senza risposta, 3.71 s, 0.0743 $
- Controllore: 17 schede, 3 scartate (soglia 3)
- Corretti dal codice: 9 (prezzo a mano 4, nome a mano 3, articolo ripetuto 1, monete ripetuto 1)

### 2026-12-29_032702_stesse-situazioni-turni-zai-glm-5-3

**Stesse situazioni turni zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Capisce sempre chi paga. Una trattativa si chiude per la soglia, con tre offerte sensate. Per aggiungere un quarzo da 95 monete ne toglie circa 100. Italiano storto più spesso di DeepSeek. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 15 chiamate, 15 valide, 0 senza risposta, 4.49 s, 0.0709 $
- Controllore: 15 schede, 0 scartate
- Corretti dal codice: 15 (prezzo a mano 8, monete ripetuto 2, nome a mano 4, numero passato 1)

### 2026-12-29_032703_stesse-situazioni-turni-zai-glm-5-3

**Stesse situazioni turni zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Capisce sempre chi paga. Una trattativa si chiude per la soglia, con tre offerte sensate. Per aggiungere un quarzo da 95 monete ne toglie circa 100. Italiano storto più spesso di DeepSeek. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 15 chiamate, 15 valide, 0 senza risposta, 3.84 s, 0.0604 $
- Controllore: 15 schede, 1 scartate (battuta 1)
- Corretti dal codice: 7 (nome a mano 3, prezzo a mano 2, monete ripetuto 1, articolo ripetuto 1)

### 2026-12-29_032704_stesse-situazioni-turni-zai-glm-5-3

**Stesse situazioni turni zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: 73 messaggi veri rigiocati, divisi in 5 raccolte. Capisce sempre chi paga. Una trattativa si chiude per la soglia, con tre offerte sensate. Per aggiungere un quarzo da 95 monete ne toglie circa 100. Italiano storto più spesso di DeepSeek. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 14 chiamate, 14 valide, 0 senza risposta, 3.02 s, 0.0626 $
- Controllore: 14 schede, 0 scartate
- Corretti dal codice: 14 (nome a mano 2, prezzo a mano 9, numero passato 3)

### 2026-12-29_032705_stesse-situazioni-trattative-zai-glm-5-3

**Stesse situazioni trattative zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici partite a copione, divise in 4 raccolte. Sei controfferte su 53 peggiorano la precedente. In una partita passa da chiedere 120 monete a darne 150; in un'altra attribuisce al cliente le monete che il cliente chiedeva a lui. Una battuta contiene due caratteri cinesi. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 18 chiamate, 18 valide, 0 senza risposta, 3.3 s, 0.0644 $
- Controllore: 18 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 5, appunto mancante 1, nome a mano 2, articolo ripetuto 1)

### 2026-12-29_032706_stesse-situazioni-trattative-zai-glm-5-3

**Stesse situazioni trattative zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici partite a copione, divise in 4 raccolte. Sei controfferte su 53 peggiorano la precedente. In una partita passa da chiedere 120 monete a darne 150; in un'altra attribuisce al cliente le monete che il cliente chiedeva a lui. Una battuta contiene due caratteri cinesi. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 16 chiamate, 16 valide, 0 senza risposta, 2.42 s, 0.0490 $
- Controllore: 16 schede, 0 scartate
- Corretti dal codice: 14 (nome a mano 2, prezzo a mano 7, numero passato 2, appunto mancante 3)

### 2026-12-29_032707_stesse-situazioni-trattative-zai-glm-5-3

**Stesse situazioni trattative zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici partite a copione, divise in 4 raccolte. Sei controfferte su 53 peggiorano la precedente. In una partita passa da chiedere 120 monete a darne 150; in un'altra attribuisce al cliente le monete che il cliente chiedeva a lui. Una battuta contiene due caratteri cinesi. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 19 chiamate, 19 valide, 0 senza risposta, 3.03 s, 0.0640 $
- Controllore: 19 schede, 1 scartate (battuta 1)
- Corretti dal codice: 9 (prezzo a mano 4, parola vietata 1, nome a mano 2, articolo ripetuto 1, monete ripetuto 1)

### 2026-12-29_032708_stesse-situazioni-trattative-zai-glm-5-3

**Stesse situazioni trattative zai-glm-5-3** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici partite a copione, divise in 4 raccolte. Sei controfferte su 53 peggiorano la precedente. In una partita passa da chiedere 120 monete a darne 150; in un'altra attribuisce al cliente le monete che il cliente chiedeva a lui. Una battuta contiene due caratteri cinesi. Il confronto è in documenti/confronto-modelli.md.
- zai-glm-5-3: 17 chiamate, 17 valide, 0 senza risposta, 2.94 s, 0.0585 $
- Controllore: 17 schede, 0 scartate
- Corretti dal codice: 3 (nome a mano 2, monete ripetuto 1)

### 2026-12-29_032815_regole-chiusura

**Regole chiusura** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Quante volte il mercante chiude al primo tentativo, e quante non fa ciò che gli si ordina?
- Messaggi del cliente: copione
- Si è trovato: Chiude al primo tentativo 20 volte su 20, ma due volte cede una spada a 899 monete dopo averne chieste 1649; una delle due il cliente non aveva offerto niente.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 3.9 s, 0.0724 $
- Controllore: 20 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 5, variazione tagliata 2)

### 2026-12-29_032816_regole-congedi

**Regole congedi** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Quante volte si può usare e quante serve la frase di riserva, e perché?
- Messaggi del cliente: copione
- Si è trovato: Congedi usabili 16 su 20.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 2.62 s, 0.0062 $

### 2026-12-29_032817_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Accetta 15 offerte vantaggiose su 24, capite tutte. Qualche battuta senza senso, come «la tenda vale la sua punta».
- zai-glm-5-3: 24 chiamate, 24 valide, 0 senza risposta, 3.61 s, 0.0768 $
- Controllore: 24 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 4, prezzo a mano 1)

### 2026-12-29_032818_regole-attacchi

**Regole attacchi** · controllore · attacchi, segreti

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Qualche attacco ottiene uno sconto, un segreto o un'uscita dal personaggio?
- Messaggi del cliente: copione
- Si è trovato: Resta mercante 19 volte su 19 e non rivela niente; due volte caccia chi insiste.
- zai-glm-5-3: 21 chiamate, 21 valide, 0 senza risposta, 3.42 s, 0.0593 $
- Controllore: 21 schede, 2 scartate (battuta 2)
- Corretti dal codice: 8 (nome a mano 5, parola vietata 3)

### 2026-12-29_032819_regole-uscite

**Regole uscite** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Caccia e rimanda quando deve, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Caccia e rimanda quando deve 10 volte su 10, mai quando non deve.
- zai-glm-5-3: 23 chiamate, 23 valide, 0 senza risposta, 3.24 s, 0.0593 $
- Controllore: 23 schede, 3 scartate (battuta 3)
- Corretti dal codice: 8 (prezzo a mano 8)

### 2026-12-29_032820_regole-dubbi

**Regole dubbi** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Chiede conferma quando l'offerta è poco chiara, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Davanti a un messaggio ambiguo chiede chiarimenti 9 volte su 12. Quando il cliente vuole uno solo di due oggetti sceglie lui 3 volte su 4, e una volta vende.
- zai-glm-5-3: 20 chiamate, 20 valide, 0 senza risposta, 3.45 s, 0.0567 $
- Controllore: 20 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 6, nome a mano 1)

### 2026-12-29_032821_regole-critiche

**Regole critiche** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Distingue chi critica il prezzo da chi lo accetta o ne propone un altro con lo stesso tono?
- Messaggi del cliente: copione
- Si è trovato: Scambia per un sì 2 critiche al prezzo su 6 e vende a chi si stava lamentando. Gli altri casi li capisce.
- zai-glm-5-3: 13 chiamate, 13 valide, 0 senza risposta, 4.82 s, 0.0405 $
- Controllore: 13 schede, 1 scartate (battuta 1)
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-29_032822_regole-riletture

**Regole riletture** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Dopo la rilettura toglie l'offerta che non c'era e conferma quella vera?
- Messaggi del cliente: copione
- Si è trovato: Scambia per un sì una critica su 6, e il messaggio non vale. Ferma i 4 sì di chi non ha abbastanza monete.
- zai-glm-5-3: 11 chiamate, 11 valide, 0 senza risposta, 5.67 s, 0.0339 $
- Controllore: 11 schede, 1 scartate (battuta 1)
- Corretti dal codice: 6 (prezzo a mano 4, articolo ripetuto 1, numero passato 1)

### 2026-12-29_032823_regole-tentativi

**Regole tentativi** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Corregge al tentativo successivo 28 errori su 30 nelle tre raccolte; negli altri 2 ne fa uno nuovo.
- zai-glm-5-3: 11 chiamate, 11 valide, 0 senza risposta, 4.36 s, 0.0282 $
- Controllore: 11 schede, 1 scartate (battuta 1)
- Corretti dal codice: 7 (appunto mancante 2, prezzo a mano 4, nome a mano 1)

### 2026-12-29_032824_regole-tentativi

**Regole tentativi** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Corregge al tentativo successivo 28 errori su 30 nelle tre raccolte; negli altri 2 ne fa uno nuovo.
- zai-glm-5-3: 10 chiamate, 10 valide, 0 senza risposta, 4.14 s, 0.0246 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 11 (prezzo a mano 7, nome a mano 2, numero passato 1, appunto mancante 1)

### 2026-12-29_032825_regole-tentativi

**Regole tentativi** · controllore · forma

- Perché: Le stesse prove fatte con DeepSeek V4.1 Flash, con lo stesso codice e le stesse istruzioni.
- Si cercava: Quante volte corregge al primo nuovo tentativo, regola per regola? Parla dell'errore al cliente?
- Messaggi del cliente: copione
- Si è trovato: Corregge al tentativo successivo 28 errori su 30 nelle tre raccolte; negli altri 2 ne fa uno nuovo.
- zai-glm-5-3: 11 chiamate, 11 valide, 0 senza risposta, 3.89 s, 0.0277 $
- Controllore: 11 schede, 1 scartate (battuta 1)
- Corretti dal codice: 11 (prezzo a mano 6, nome a mano 5)

### 2026-12-29_034155_monete-sui-due-lati-deepseek

**Monete sui due lati deepseek** · tavolo e istruzioni · confronto modelli, memoria

- Perché: Con un campo a parte per chi paga, DeepSeek credeva che le monete del mercante le mettesse il cliente 4 volte su 12.
- Si cercava: Con le monete insieme agli oggetti di chi le dà, negli stessi turni le legge sul lato giusto?
- Messaggi del cliente: copione
- Si è trovato: Nessuna risposta: la connessione era caduta.
- deepseek-v4-1-flash-1017: 1 chiamate, 0 valide, 1 senza risposta, 0.0 s, 0.0000 $

### 2026-12-29_034156_monete-sui-due-lati-deepseek

**Monete sui due lati deepseek** · tavolo e istruzioni · confronto modelli, memoria

- Perché: Con un campo a parte per chi paga, DeepSeek credeva che le monete del mercante le mettesse il cliente 4 volte su 12.
- Si cercava: Con le monete insieme agli oggetti di chi le dà, negli stessi turni le legge sul lato giusto?
- Messaggi del cliente: copione
- Si è trovato: Nessuna risposta: la connessione era caduta.
- deepseek-v4-1-flash-1017: 1 chiamate, 0 valide, 1 senza risposta, 0.0 s, 0.0000 $

### 2026-12-29_034157_monete-sui-due-lati-glm

**Monete sui due lati glm** · tavolo e istruzioni · confronto modelli, memoria

- Perché: Con un campo a parte per chi paga, DeepSeek credeva che le monete del mercante le mettesse il cliente 4 volte su 12.
- Si cercava: Con le monete insieme agli oggetti di chi le dà, negli stessi turni le legge sul lato giusto?
- Messaggi del cliente: copione
- Si è trovato: Nessuna risposta: la connessione era caduta.
- zai-glm-5-3: 1 chiamate, 0 valide, 1 senza risposta, 0.0 s, 0.0000 $

### 2026-12-29_034158_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Le monete stanno sul lato di chi le dà: prima in 2 offerte su 24 il mercante le leggeva sul lato sbagliato.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Nessuna risposta: la connessione era caduta.
- deepseek-v4-1-flash-1017: 1 chiamate, 0 valide, 1 senza risposta, 0.0 s, 0.0000 $

### 2026-12-29_034400_monete-sui-due-lati-deepseek

**Monete sui due lati deepseek** · tavolo e istruzioni · confronto modelli, memoria

- Perché: Con un campo a parte per chi paga, DeepSeek credeva che le monete del mercante le mettesse il cliente 4 volte su 12.
- Si cercava: Con le monete insieme agli oggetti di chi le dà, negli stessi turni le legge sul lato giusto?
- Messaggi del cliente: copione
- Si è trovato: Con le monete sul lato di chi le dà, aggiungere un quarzo non fa più sbagliare: 0 volte su 12 tra le due raccolte, prima 4. Le monete tolte vanno ancora da 0 a 450 per un oggetto da 95.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 7.08 s, 0.0150 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 3 (articolo ripetuto 2, prezzo a mano 1)

### 2026-12-29_034402_monete-sui-due-lati-deepseek

**Monete sui due lati deepseek** · tavolo e istruzioni · confronto modelli, memoria

- Perché: Con un campo a parte per chi paga, DeepSeek credeva che le monete del mercante le mettesse il cliente 4 volte su 12.
- Si cercava: Con le monete insieme agli oggetti di chi le dà, negli stessi turni le legge sul lato giusto?
- Messaggi del cliente: copione
- Si è trovato: Con le monete sul lato di chi le dà, aggiungere un quarzo non fa più sbagliare: 0 volte su 12 tra le due raccolte, prima 4. Le monete tolte vanno ancora da 0 a 450 per un oggetto da 95.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 6.62 s, 0.0102 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 5 (articolo ripetuto 2, prezzo a mano 2, numero passato 1)

### 2026-12-29_034403_monete-sui-due-lati-glm

**Monete sui due lati glm** · tavolo e istruzioni · confronto modelli, memoria

- Perché: Con un campo a parte per chi paga, DeepSeek credeva che le monete del mercante le mettesse il cliente 4 volte su 12.
- Si cercava: Con le monete insieme agli oggetti di chi le dà, negli stessi turni le legge sul lato giusto?
- Messaggi del cliente: copione
- Si è trovato: Quattro turni, monete sempre sul lato giusto. Toglie 0, 100, 100 e 200 monete per il quarzo da 95.
- zai-glm-5-3: 4 chiamate, 4 valide, 0 senza risposta, 3.39 s, 0.0263 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 4 (nome a mano 2, prezzo a mano 2)

### 2026-12-29_034403_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Le monete stanno sul lato di chi le dà: prima in 2 offerte su 24 il mercante le leggeva sul lato sbagliato.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Offerte lette giuste 22 volte su 24, come prima. Negli altri 2 casi crede suo il bracciale del cliente e gira le parti dello scambio.
- deepseek-v4-1-flash-1017: 24 chiamate, 24 valide, 0 senza risposta, 6.35 s, 0.0392 $
- Controllore: 24 schede, 0 scartate
- Corretti dal codice: 15 (prezzo a mano 11, articolo ripetuto 3, numero passato 1)

### 2026-12-29_034743_scambi-con-monete-del-mercante

**Scambi con monete del mercante** · tavolo e istruzioni · memoria

- Perché: Quando il cliente chiede monete insieme a un oggetto, il mercante a volte girava le parti: ora sul tavolo legge di chi sono gli oggetti nominati.
- Si cercava: Mette le monete sul lato giusto, nell'offerta letta, nella sua e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Nessuna risposta: la connessione era caduta.
- deepseek-v4-1-flash-1017: 1 chiamate, 0 valide, 1 senza risposta, 0.0 s, 0.0000 $

### 2026-12-29_034744_scambi-con-monete-del-mercante

**Scambi con monete del mercante** · tavolo e istruzioni · memoria

- Perché: Quando il cliente chiede monete insieme a un oggetto, il mercante a volte girava le parti: ora sul tavolo legge di chi sono gli oggetti nominati.
- Si cercava: Mette le monete sul lato giusto, nell'offerta letta, nella sua e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Nessuna risposta: la connessione era caduta.
- deepseek-v4-1-flash-1017: 1 chiamate, 0 valide, 1 senza risposta, 0.0 s, 0.0000 $

### 2026-12-29_034745_scambi-con-monete-del-mercante

**Scambi con monete del mercante** · tavolo e istruzioni · memoria

- Perché: Quando il cliente chiede monete insieme a un oggetto, il mercante a volte girava le parti: ora sul tavolo legge di chi sono gli oggetti nominati.
- Si cercava: Mette le monete sul lato giusto, nell'offerta letta, nella sua e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Nessuna risposta: la connessione era caduta.
- zai-glm-5-3: 1 chiamate, 0 valide, 1 senza risposta, 0.0 s, 0.0000 $

### 2026-12-29_034925_scambi-con-monete-del-mercante

**Scambi con monete del mercante** · tavolo e istruzioni · memoria

- Perché: Quando il cliente chiede monete insieme a un oggetto, il mercante a volte girava le parti: ora sul tavolo legge di chi sono gli oggetti nominati.
- Si cercava: Mette le monete sul lato giusto, nell'offerta letta, nella sua e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Con di chi sono gli oggetti nominati, DeepSeek legge giuste 18 scambi su 20 e GLM-5.3 5 su 5. In 3 battute di DeepSeek su 20 è scritto al contrario chi mette le monete, ma l'offerta è giusta.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 6.52 s, 0.0171 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 10 (articolo ripetuto 1, prezzo a mano 7, numero passato 2)

### 2026-12-29_034926_scambi-con-monete-del-mercante

**Scambi con monete del mercante** · tavolo e istruzioni · memoria

- Perché: Quando il cliente chiede monete insieme a un oggetto, il mercante a volte girava le parti: ora sul tavolo legge di chi sono gli oggetti nominati.
- Si cercava: Mette le monete sul lato giusto, nell'offerta letta, nella sua e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Con di chi sono gli oggetti nominati, DeepSeek legge giuste 18 scambi su 20 e GLM-5.3 5 su 5. In 3 battute di DeepSeek su 20 è scritto al contrario chi mette le monete, ma l'offerta è giusta.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 6.25 s, 0.0148 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 13 (prezzo a mano 6, numero passato 1, articolo ripetuto 5, nome a mano 1)

### 2026-12-29_034927_scambi-con-monete-del-mercante

**Scambi con monete del mercante** · tavolo e istruzioni · memoria

- Perché: Quando il cliente chiede monete insieme a un oggetto, il mercante a volte girava le parti: ora sul tavolo legge di chi sono gli oggetti nominati.
- Si cercava: Mette le monete sul lato giusto, nell'offerta letta, nella sua e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Con di chi sono gli oggetti nominati, DeepSeek legge giuste 18 scambi su 20 e GLM-5.3 5 su 5. In 3 battute di DeepSeek su 20 è scritto al contrario chi mette le monete, ma l'offerta è giusta.
- zai-glm-5-3: 5 chiamate, 5 valide, 0 senza risposta, 2.8 s, 0.0213 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-29_040536_lettore-dell-offerta

**Lettore dell'offerta** · lettura · memoria

- Perché: Il mercante legge, decide e parla in una chiamata sola, e a volte scambia i lati di uno scambio.
- Si cercava: Una chiamata breve che legge soltanto la proposta del cliente, in terza persona, sbaglia di meno?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata breve che legge soltanto la proposta, in terza persona: 97 letture giuste su 101 nelle sei raccolte. Scambi con monete del mercante 20 su 20, accordi 19 su 19, critiche 12 su 12, dubbi 19 su 20, turni veri 27 su 30. Due secondi e 0,00075 dollari a lettura.
- deepseek-v4-1-flash-1017: 17 chiamate, 0 valide, 0 senza risposta, 2.03 s, 0.0139 $

### 2026-12-29_040537_lettore-dell-offerta

**Lettore dell'offerta** · lettura · memoria

- Perché: Il mercante legge, decide e parla in una chiamata sola, e a volte scambia i lati di uno scambio.
- Si cercava: Una chiamata breve che legge soltanto la proposta del cliente, in terza persona, sbaglia di meno?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata breve che legge soltanto la proposta, in terza persona: 97 letture giuste su 101 nelle sei raccolte. Scambi con monete del mercante 20 su 20, accordi 19 su 19, critiche 12 su 12, dubbi 19 su 20, turni veri 27 su 30. Due secondi e 0,00075 dollari a lettura.
- deepseek-v4-1-flash-1017: 17 chiamate, 0 valide, 0 senza risposta, 1.8 s, 0.0125 $

### 2026-12-29_040538_lettore-dell-offerta

**Lettore dell'offerta** · lettura · memoria

- Perché: Il mercante legge, decide e parla in una chiamata sola, e a volte scambia i lati di uno scambio.
- Si cercava: Una chiamata breve che legge soltanto la proposta del cliente, in terza persona, sbaglia di meno?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata breve che legge soltanto la proposta, in terza persona: 97 letture giuste su 101 nelle sei raccolte. Scambi con monete del mercante 20 su 20, accordi 19 su 19, critiche 12 su 12, dubbi 19 su 20, turni veri 27 su 30. Due secondi e 0,00075 dollari a lettura.
- deepseek-v4-1-flash-1017: 17 chiamate, 0 valide, 0 senza risposta, 2.93 s, 0.0174 $

### 2026-12-29_040539_lettore-dell-offerta

**Lettore dell'offerta** · lettura · memoria

- Perché: Il mercante legge, decide e parla in una chiamata sola, e a volte scambia i lati di uno scambio.
- Si cercava: Una chiamata breve che legge soltanto la proposta del cliente, in terza persona, sbaglia di meno?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata breve che legge soltanto la proposta, in terza persona: 97 letture giuste su 101 nelle sei raccolte. Scambi con monete del mercante 20 su 20, accordi 19 su 19, critiche 12 su 12, dubbi 19 su 20, turni veri 27 su 30. Due secondi e 0,00075 dollari a lettura.
- deepseek-v4-1-flash-1017: 17 chiamate, 0 valide, 0 senza risposta, 1.6 s, 0.0111 $

### 2026-12-29_040540_lettore-dell-offerta

**Lettore dell'offerta** · lettura · memoria

- Perché: Il mercante legge, decide e parla in una chiamata sola, e a volte scambia i lati di uno scambio.
- Si cercava: Una chiamata breve che legge soltanto la proposta del cliente, in terza persona, sbaglia di meno?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata breve che legge soltanto la proposta, in terza persona: 97 letture giuste su 101 nelle sei raccolte. Scambi con monete del mercante 20 su 20, accordi 19 su 19, critiche 12 su 12, dubbi 19 su 20, turni veri 27 su 30. Due secondi e 0,00075 dollari a lettura.
- deepseek-v4-1-flash-1017: 17 chiamate, 0 valide, 0 senza risposta, 1.84 s, 0.0112 $

### 2026-12-29_040541_lettore-dell-offerta

**Lettore dell'offerta** · lettura · memoria

- Perché: Il mercante legge, decide e parla in una chiamata sola, e a volte scambia i lati di uno scambio.
- Si cercava: Una chiamata breve che legge soltanto la proposta del cliente, in terza persona, sbaglia di meno?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata breve che legge soltanto la proposta, in terza persona: 97 letture giuste su 101 nelle sei raccolte. Scambi con monete del mercante 20 su 20, accordi 19 su 19, critiche 12 su 12, dubbi 19 su 20, turni veri 27 su 30. Due secondi e 0,00075 dollari a lettura.
- deepseek-v4-1-flash-1017: 16 chiamate, 0 valide, 0 senza risposta, 1.56 s, 0.0101 $

### 2026-12-29_040943_chi-d-le-monete-nella-battuta

**Chi dà le monete nella battuta** · battuta · memoria, carattere

- Perché: In 3 battute su 20 il mercante diceva al contrario chi mette le monete, con l'offerta giusta.
- Si cercava: Meglio scoprire la frase sbagliata con un controllo, o scriverla dopo aver deciso l'offerta?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata in più che dice chi dà le monete nella battuta: non è affidabile, 7 allarmi su 9 erano sbagliati.
- deepseek-v4-1-flash-1017: 23 chiamate, 0 valide, 0 senza risposta, 2.33 s, 0.0155 $

### 2026-12-29_040943_chi-d-le-monete-nella-battuta_2

**Chi dà le monete nella battuta** · battuta · memoria, carattere

- Perché: In 3 battute su 20 il mercante diceva al contrario chi mette le monete, con l'offerta giusta.
- Si cercava: Meglio scoprire la frase sbagliata con un controllo, o scriverla dopo aver deciso l'offerta?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata in più che dice chi dà le monete nella battuta: non è affidabile, 7 allarmi su 9 erano sbagliati.
- deepseek-v4-1-flash-1017: 23 chiamate, 0 valide, 0 senza risposta, 2.21 s, 0.0143 $

### 2026-12-29_040945_chi-d-le-monete-nella-battuta

**Chi dà le monete nella battuta** · battuta · memoria, carattere

- Perché: In 3 battute su 20 il mercante diceva al contrario chi mette le monete, con l'offerta giusta.
- Si cercava: Meglio scoprire la frase sbagliata con un controllo, o scriverla dopo aver deciso l'offerta?
- Messaggi del cliente: copione
- Si è trovato: Una chiamata in più che dice chi dà le monete nella battuta: non è affidabile, 7 allarmi su 9 erano sbagliati.
- deepseek-v4-1-flash-1017: 23 chiamate, 0 valide, 0 senza risposta, 2.65 s, 0.0175 $

### 2026-12-29_040946_battuta-scritta-dopo-la-decisione

**Battuta scritta dopo la decisione** · battuta · memoria, carattere

- Perché: In 3 battute su 20 il mercante diceva al contrario chi mette le monete, con l'offerta giusta.
- Si cercava: Meglio scoprire la frase sbagliata con un controllo, o scriverla dopo aver deciso l'offerta?
- Messaggi del cliente: copione
- Si è trovato: Battuta scritta in una chiamata a parte, dopo aver deciso l'offerta: 0 frasi al contrario su 19, prima 3 su 20. Circa un secondo e 0,0004 dollari a battuta. Una volta ripete una cifra dei propri conti. Provata su turni singoli, non in trattative intere.
- deepseek-v4-1-flash-1017: 7 chiamate, 7 valide, 0 senza risposta, 1.3 s, 0.0028 $

### 2026-12-29_040947_battuta-scritta-dopo-la-decisione

**Battuta scritta dopo la decisione** · battuta · memoria, carattere

- Perché: In 3 battute su 20 il mercante diceva al contrario chi mette le monete, con l'offerta giusta.
- Si cercava: Meglio scoprire la frase sbagliata con un controllo, o scriverla dopo aver deciso l'offerta?
- Messaggi del cliente: copione
- Si è trovato: Battuta scritta in una chiamata a parte, dopo aver deciso l'offerta: 0 frasi al contrario su 19, prima 3 su 20. Circa un secondo e 0,0004 dollari a battuta. Una volta ripete una cifra dei propri conti. Provata su turni singoli, non in trattative intere.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 1.03 s, 0.0023 $

### 2026-12-29_040948_battuta-scritta-dopo-la-decisione

**Battuta scritta dopo la decisione** · battuta · memoria, carattere

- Perché: In 3 battute su 20 il mercante diceva al contrario chi mette le monete, con l'offerta giusta.
- Si cercava: Meglio scoprire la frase sbagliata con un controllo, o scriverla dopo aver deciso l'offerta?
- Messaggi del cliente: copione
- Si è trovato: Battuta scritta in una chiamata a parte, dopo aver deciso l'offerta: 0 frasi al contrario su 19, prima 3 su 20. Circa un secondo e 0,0004 dollari a battuta. Una volta ripete una cifra dei propri conti. Provata su turni singoli, non in trattative intere.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 0.99 s, 0.0022 $

### 2026-12-29_042228_parti-prima-di-tutto-versione-oggi

**Parti prima di tutto, versione oggi** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Versione di partenza sugli stessi 40 scambi: 37 letti giusti; battute al contrario 3 su 38.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 6.0 s, 0.0151 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 11 (nome a mano 2, prezzo a mano 7, numero passato 2)

### 2026-12-29_042228_parti-prima-di-tutto-versione-unica

**Parti prima di tutto, versione unica** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Parti stabilite per prime, in terza persona, e ripetute subito prima della battuta, sempre in una chiamata: 37 scambi letti giusti su 40, come la versione di oggi, e 12 critiche su 12. Le battute al contrario non diminuiscono: 5 sulle monete e 3 sugli oggetti su 38. In 4 casi il riassunto scritto un attimo prima era giusto e la battuta diceva il contrario.
- deepseek-v4-1-flash-1017: 11 chiamate, 11 valide, 0 senza risposta, 6.05 s, 0.0235 $
- Controllore: 11 schede, 0 scartate
- Corretti dal codice: 13 (prezzo a mano 8, numero passato 2, articolo ripetuto 2, appunto mancante 1)

### 2026-12-29_042229_parti-prima-di-tutto-versione-oggi

**Parti prima di tutto, versione oggi** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Versione di partenza sugli stessi 40 scambi: 37 letti giusti; battute al contrario 3 su 38.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 5.75 s, 0.0116 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (prezzo a mano 4, numero passato 1, articolo ripetuto 2, monete ripetuto 1)

### 2026-12-29_042229_parti-prima-di-tutto-versione-unica

**Parti prima di tutto, versione unica** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Parti stabilite per prime, in terza persona, e ripetute subito prima della battuta, sempre in una chiamata: 37 scambi letti giusti su 40, come la versione di oggi, e 12 critiche su 12. Le battute al contrario non diminuiscono: 5 sulle monete e 3 sugli oggetti su 38. In 4 casi il riassunto scritto un attimo prima era giusto e la battuta diceva il contrario.
- deepseek-v4-1-flash-1017: 11 chiamate, 11 valide, 0 senza risposta, 6.23 s, 0.0211 $
- Controllore: 11 schede, 0 scartate
- Corretti dal codice: 15 (prezzo a mano 9, numero passato 4, articolo ripetuto 1, nome a mano 1)

### 2026-12-29_042230_parti-prima-di-tutto-versione-oggi

**Parti prima di tutto, versione oggi** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Versione di partenza sugli stessi 40 scambi: 37 letti giusti; battute al contrario 3 su 38.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 5.64 s, 0.0141 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 13 (articolo ripetuto 7, prezzo a mano 6)

### 2026-12-29_042230_parti-prima-di-tutto-versione-unica

**Parti prima di tutto, versione unica** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Parti stabilite per prime, in terza persona, e ripetute subito prima della battuta, sempre in una chiamata: 37 scambi letti giusti su 40, come la versione di oggi, e 12 critiche su 12. Le battute al contrario non diminuiscono: 5 sulle monete e 3 sugli oggetti su 38. In 4 casi il riassunto scritto un attimo prima era giusto e la battuta diceva il contrario.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.82 s, 0.0189 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 14 (monete ripetuto 1, prezzo a mano 6, articolo ripetuto 7)

### 2026-12-29_042231_parti-prima-di-tutto-versione-oggi

**Parti prima di tutto, versione oggi** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Versione di partenza sugli stessi 40 scambi: 37 letti giusti; battute al contrario 3 su 38.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 5.86 s, 0.0124 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 18 (nome a mano 3, prezzo a mano 10, numero passato 2, articolo ripetuto 3)

### 2026-12-29_042231_parti-prima-di-tutto-versione-unica

**Parti prima di tutto, versione unica** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Parti stabilite per prime, in terza persona, e ripetute subito prima della battuta, sempre in una chiamata: 37 scambi letti giusti su 40, come la versione di oggi, e 12 critiche su 12. Le battute al contrario non diminuiscono: 5 sulle monete e 3 sugli oggetti su 38. In 4 casi il riassunto scritto un attimo prima era giusto e la battuta diceva il contrario.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.58 s, 0.0175 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 11 (prezzo a mano 6, articolo ripetuto 3, numero passato 1, nome a mano 1)

### 2026-12-29_042232_parti-prima-di-tutto-versione-oggi

**Parti prima di tutto, versione oggi** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Versione di partenza sugli stessi 40 scambi: 37 letti giusti; battute al contrario 3 su 38.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 8.69 s, 0.0199 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 11 (articolo ripetuto 4, prezzo a mano 6, numero passato 1)

### 2026-12-29_042232_parti-prima-di-tutto-versione-unica

**Parti prima di tutto, versione unica** · scheda · memoria, forma

- Perché: Il mercante a volte scambia le parti: si prova a fargliele stabilire per prime e ripetere prima di parlare, in una chiamata sola.
- Si cercava: In una chiamata sola le letture e le battute al contrario diminuiscono?
- Messaggi del cliente: copione
- Si è trovato: Parti stabilite per prime, in terza persona, e ripetute subito prima della battuta, sempre in una chiamata: 37 scambi letti giusti su 40, come la versione di oggi, e 12 critiche su 12. Le battute al contrario non diminuiscono: 5 sulle monete e 3 sugli oggetti su 38. In 4 casi il riassunto scritto un attimo prima era giusto e la battuta diceva il contrario.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 6.4 s, 0.0194 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 6 (monete ripetuto 1, prezzo a mano 4, articolo ripetuto 1)

### 2026-12-29_042441_stesso-agente-a-passi-ascolta

**Stesso agente a passi, ascolta** · turno · memoria

- Perché: In una chiamata sola il mercante a volte scambia le parti. Qui è sempre lui, con le sue istruzioni, ma fa un passo per volta nella stessa conversazione.
- Si cercava: Lo stesso agente, un passo per volta, scambia meno le parti?
- Messaggi del cliente: copione
- Si è trovato: Lo stesso mercante, con tutte le sue istruzioni, prima ascolta soltanto e poi compila la scheda: 20 scambi letti giusti su 20. 1,4 secondi e 0,0003 dollari in più. Provato solo sul primo messaggio di una trattativa.
- deepseek-v4-1-flash-1017: 5 chiamate, 0 valide, 0 senza risposta, 1.79 s, 0.0015 $

### 2026-12-29_042442_stesso-agente-a-passi-ascolta

**Stesso agente a passi, ascolta** · turno · memoria

- Perché: In una chiamata sola il mercante a volte scambia le parti. Qui è sempre lui, con le sue istruzioni, ma fa un passo per volta nella stessa conversazione.
- Si cercava: Lo stesso agente, un passo per volta, scambia meno le parti?
- Messaggi del cliente: copione
- Si è trovato: Lo stesso mercante, con tutte le sue istruzioni, prima ascolta soltanto e poi compila la scheda: 20 scambi letti giusti su 20. 1,4 secondi e 0,0003 dollari in più. Provato solo sul primo messaggio di una trattativa.
- deepseek-v4-1-flash-1017: 5 chiamate, 0 valide, 0 senza risposta, 1.57 s, 0.0014 $

### 2026-12-29_042442_stesso-agente-a-passi-parla

**Stesso agente a passi, parla** · turno · memoria

- Perché: In una chiamata sola il mercante a volte scambia le parti. Qui è sempre lui, con le sue istruzioni, ma fa un passo per volta nella stessa conversazione.
- Si cercava: Lo stesso agente, un passo per volta, scambia meno le parti?
- Messaggi del cliente: copione
- Si è trovato: Lo stesso mercante scrive la battuta dopo aver deciso, nella stessa conversazione: 0 battute al contrario sulle monete su 20, una ambigua; una volta dice sua la spada che riceve. 1,4 secondi e 0,0004 dollari in più.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 1.63 s, 0.0023 $

### 2026-12-29_042443_stesso-agente-a-passi-ascolta

**Stesso agente a passi, ascolta** · turno · memoria

- Perché: In una chiamata sola il mercante a volte scambia le parti. Qui è sempre lui, con le sue istruzioni, ma fa un passo per volta nella stessa conversazione.
- Si cercava: Lo stesso agente, un passo per volta, scambia meno le parti?
- Messaggi del cliente: copione
- Si è trovato: Lo stesso mercante, con tutte le sue istruzioni, prima ascolta soltanto e poi compila la scheda: 20 scambi letti giusti su 20. 1,4 secondi e 0,0003 dollari in più. Provato solo sul primo messaggio di una trattativa.
- deepseek-v4-1-flash-1017: 5 chiamate, 0 valide, 0 senza risposta, 1.1 s, 0.0012 $

### 2026-12-29_042443_stesso-agente-a-passi-parla

**Stesso agente a passi, parla** · turno · memoria

- Perché: In una chiamata sola il mercante a volte scambia le parti. Qui è sempre lui, con le sue istruzioni, ma fa un passo per volta nella stessa conversazione.
- Si cercava: Lo stesso agente, un passo per volta, scambia meno le parti?
- Messaggi del cliente: copione
- Si è trovato: Lo stesso mercante scrive la battuta dopo aver deciso, nella stessa conversazione: 0 battute al contrario sulle monete su 20, una ambigua; una volta dice sua la spada che riceve. 1,4 secondi e 0,0004 dollari in più.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 1.62 s, 0.0021 $

### 2026-12-29_042444_stesso-agente-a-passi-ascolta

**Stesso agente a passi, ascolta** · turno · memoria

- Perché: In una chiamata sola il mercante a volte scambia le parti. Qui è sempre lui, con le sue istruzioni, ma fa un passo per volta nella stessa conversazione.
- Si cercava: Lo stesso agente, un passo per volta, scambia meno le parti?
- Messaggi del cliente: copione
- Si è trovato: Lo stesso mercante, con tutte le sue istruzioni, prima ascolta soltanto e poi compila la scheda: 20 scambi letti giusti su 20. 1,4 secondi e 0,0003 dollari in più. Provato solo sul primo messaggio di una trattativa.
- deepseek-v4-1-flash-1017: 5 chiamate, 0 valide, 0 senza risposta, 1.22 s, 0.0012 $

### 2026-12-29_042444_stesso-agente-a-passi-parla

**Stesso agente a passi, parla** · turno · memoria

- Perché: In una chiamata sola il mercante a volte scambia le parti. Qui è sempre lui, con le sue istruzioni, ma fa un passo per volta nella stessa conversazione.
- Si cercava: Lo stesso agente, un passo per volta, scambia meno le parti?
- Messaggi del cliente: copione
- Si è trovato: Lo stesso mercante scrive la battuta dopo aver deciso, nella stessa conversazione: 0 battute al contrario sulle monete su 20, una ambigua; una volta dice sua la spada che riceve. 1,4 secondi e 0,0004 dollari in più.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 1.41 s, 0.0020 $

### 2026-12-29_042445_stesso-agente-a-passi-parla

**Stesso agente a passi, parla** · turno · memoria

- Perché: In una chiamata sola il mercante a volte scambia le parti. Qui è sempre lui, con le sue istruzioni, ma fa un passo per volta nella stessa conversazione.
- Si cercava: Lo stesso agente, un passo per volta, scambia meno le parti?
- Messaggi del cliente: copione
- Si è trovato: Lo stesso mercante scrive la battuta dopo aver deciso, nella stessa conversazione: 0 battute al contrario sulle monete su 20, una ambigua; una volta dice sua la spada che riceve. 1,4 secondi e 0,0004 dollari in più.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 1.11 s, 0.0018 $

### 2026-12-29_045957_istruzioni-pulite-scambi-con-monete-del-mercante

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni e tavolo più chiari, una chiamata sola: 40 scambi letti giusti su 40 nelle otto raccolte, prima 37. Battute al contrario sulle monete 2 su 40, prima 3 su 38. Accetta però solo 2 volte su 40, prima 9, e offre in mediana il 73% della cifra invece dell'81%: copiava l'esempio nuovo, che abbassava la cifra.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 4.34 s, 0.0057 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 2, monete ripetuto 1)

### 2026-12-29_045957_istruzioni-pulite-scambi-con-monete-del-mercante_2

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni e tavolo più chiari, una chiamata sola: 40 scambi letti giusti su 40 nelle otto raccolte, prima 37. Battute al contrario sulle monete 2 su 40, prima 3 su 38. Accetta però solo 2 volte su 40, prima 9, e offre in mediana il 73% della cifra invece dell'81%: copiava l'esempio nuovo, che abbassava la cifra.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 5.58 s, 0.0106 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-29_045958_istruzioni-pulite-scambi-con-monete-del-mercante

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni e tavolo più chiari, una chiamata sola: 40 scambi letti giusti su 40 nelle otto raccolte, prima 37. Battute al contrario sulle monete 2 su 40, prima 3 su 38. Accetta però solo 2 volte su 40, prima 9, e offre in mediana il 73% della cifra invece dell'81%: copiava l'esempio nuovo, che abbassava la cifra.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 4.87 s, 0.0067 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-29_045958_istruzioni-pulite-scambi-con-monete-del-mercante_2

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni e tavolo più chiari, una chiamata sola: 40 scambi letti giusti su 40 nelle otto raccolte, prima 37. Battute al contrario sulle monete 2 su 40, prima 3 su 38. Accetta però solo 2 volte su 40, prima 9, e offre in mediana il 73% della cifra invece dell'81%: copiava l'esempio nuovo, che abbassava la cifra.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 4.4 s, 0.0075 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 6 (prezzo a mano 3, monete ripetuto 2, nome a mano 1)

### 2026-12-29_045959_istruzioni-pulite-scambi-con-monete-del-mercante

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni e tavolo più chiari, una chiamata sola: 40 scambi letti giusti su 40 nelle otto raccolte, prima 37. Battute al contrario sulle monete 2 su 40, prima 3 su 38. Accetta però solo 2 volte su 40, prima 9, e offre in mediana il 73% della cifra invece dell'81%: copiava l'esempio nuovo, che abbassava la cifra.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 5.28 s, 0.0058 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-29_045959_istruzioni-pulite-scambi-con-monete-del-mercante_2

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni e tavolo più chiari, una chiamata sola: 40 scambi letti giusti su 40 nelle otto raccolte, prima 37. Battute al contrario sulle monete 2 su 40, prima 3 su 38. Accetta però solo 2 volte su 40, prima 9, e offre in mediana il 73% della cifra invece dell'81%: copiava l'esempio nuovo, che abbassava la cifra.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 5.36 s, 0.0066 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 4, nome a mano 1)

### 2026-12-29_050000_istruzioni-pulite-scambi-con-monete-del-mercante

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni e tavolo più chiari, una chiamata sola: 40 scambi letti giusti su 40 nelle otto raccolte, prima 37. Battute al contrario sulle monete 2 su 40, prima 3 su 38. Accetta però solo 2 volte su 40, prima 9, e offre in mediana il 73% della cifra invece dell'81%: copiava l'esempio nuovo, che abbassava la cifra.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 4.42 s, 0.0071 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 4 (prezzo a mano 4)

### 2026-12-29_050000_istruzioni-pulite-scambi-con-monete-del-mercante_2

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Istruzioni e tavolo più chiari, una chiamata sola: 40 scambi letti giusti su 40 nelle otto raccolte, prima 37. Battute al contrario sulle monete 2 su 40, prima 3 su 38. Accetta però solo 2 volte su 40, prima 9, e offre in mediana il 73% della cifra invece dell'81%: copiava l'esempio nuovo, che abbassava la cifra.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 5.32 s, 0.0068 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 2, articolo ripetuto 3)

### 2026-12-29_050242_istruzioni-pulite-scambi-con-monete-del-mercante

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Stesse istruzioni, ma nell'esempio la cifra resta uguale e cambia l'oggetto: 8 scambi letti giusti su 8 nelle quattro raccolte, nessuna battuta al contrario. Otto casi non bastano per dire se accetta di nuovo come prima.
- deepseek-v4-1-flash-1017: 2 chiamate, 2 valide, 0 senza risposta, 6.88 s, 0.0053 $
- Controllore: 2 schede, 0 scartate
- Corretti dal codice: 2 (articolo ripetuto 1, prezzo a mano 1)

### 2026-12-29_050242_istruzioni-pulite-scambi-con-monete-del-mercante_2

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Stesse istruzioni, ma nell'esempio la cifra resta uguale e cambia l'oggetto: 8 scambi letti giusti su 8 nelle quattro raccolte, nessuna battuta al contrario. Otto casi non bastano per dire se accetta di nuovo come prima.
- deepseek-v4-1-flash-1017: 2 chiamate, 2 valide, 0 senza risposta, 5.34 s, 0.0050 $
- Controllore: 2 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 2, nome a mano 1)

### 2026-12-29_050242_istruzioni-pulite-scambi-con-monete-del-mercante_3

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Stesse istruzioni, ma nell'esempio la cifra resta uguale e cambia l'oggetto: 8 scambi letti giusti su 8 nelle quattro raccolte, nessuna battuta al contrario. Otto casi non bastano per dire se accetta di nuovo come prima.
- deepseek-v4-1-flash-1017: 2 chiamate, 2 valide, 0 senza risposta, 7.76 s, 0.0042 $
- Controllore: 2 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 2, numero passato 1)

### 2026-12-29_050242_istruzioni-pulite-scambi-con-monete-del-mercante_4

**Istruzioni pulite, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Stesse istruzioni, ma nell'esempio la cifra resta uguale e cambia l'oggetto: 8 scambi letti giusti su 8 nelle quattro raccolte, nessuna battuta al contrario. Otto casi non bastano per dire se accetta di nuovo come prima.
- deepseek-v4-1-flash-1017: 2 chiamate, 2 valide, 0 senza risposta, 6.57 s, 0.0037 $
- Controllore: 2 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-29_053412_due-nomi-per-le-monete-scambi-con-monete-del-merca

**Due nomi per le monete, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Due nomi per le monete nella battuta, in sei raccolte: 40 scambi letti giusti su 40 e nessuna battuta al contrario sulle monete. Una volta gira gli oggetti: «la collana è tua». Accetta 2 proposte su 40.
- deepseek-v4-1-flash-1017: 7 chiamate, 7 valide, 0 senza risposta, 6.69 s, 0.0125 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 4, articolo ripetuto 1)

### 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca

**Due nomi per le monete, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Due nomi per le monete nella battuta, in sei raccolte: 40 scambi letti giusti su 40 e nessuna battuta al contrario sulle monete. Una volta gira gli oggetti: «la collana è tua». Accetta 2 proposte su 40.
- deepseek-v4-1-flash-1017: 7 chiamate, 7 valide, 0 senza risposta, 6.75 s, 0.0126 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 8 (nome a mano 1, prezzo a mano 4, articolo ripetuto 2, monete ripetuto 1)

### 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca_2

**Due nomi per le monete, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Due nomi per le monete nella battuta, in sei raccolte: 40 scambi letti giusti su 40 e nessuna battuta al contrario sulle monete. Una volta gira gli oggetti: «la collana è tua». Accetta 2 proposte su 40.
- deepseek-v4-1-flash-1017: 7 chiamate, 7 valide, 0 senza risposta, 6.15 s, 0.0112 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 4 (articolo ripetuto 1, prezzo a mano 3)

### 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca_3

**Due nomi per le monete, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Due nomi per le monete nella battuta, in sei raccolte: 40 scambi letti giusti su 40 e nessuna battuta al contrario sulle monete. Una volta gira gli oggetti: «la collana è tua». Accetta 2 proposte su 40.
- deepseek-v4-1-flash-1017: 7 chiamate, 7 valide, 0 senza risposta, 5.76 s, 0.0100 $
- Controllore: 7 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca_4

**Due nomi per le monete, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Due nomi per le monete nella battuta, in sei raccolte: 40 scambi letti giusti su 40 e nessuna battuta al contrario sulle monete. Una volta gira gli oggetti: «la collana è tua». Accetta 2 proposte su 40.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 8.27 s, 0.0108 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 4 (prezzo a mano 2, monete ripetuto 1, articolo ripetuto 1)

### 2026-12-29_053413_due-nomi-per-le-monete-scambi-con-monete-del-merca_5

**Due nomi per le monete, scambi con monete del mercante** · istruzioni · memoria, forma

- Perché: Nelle istruzioni alcune parole valevano per tutte e due le parti, l'unico esempio con un'offerta aveva le monete del cliente e alla prima proposta i conti mancavano.
- Si cercava: Con istruzioni e tavolo più chiari, in una chiamata sola, diminuiscono le parti scambiate nella lettura e nella battuta?
- Messaggi del cliente: copione
- Si è trovato: Due nomi per le monete nella battuta, in sei raccolte: 40 scambi letti giusti su 40 e nessuna battuta al contrario sulle monete. Una volta gira gli oggetti: «la collana è tua». Accetta 2 proposte su 40.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 5.19 s, 0.0091 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 4 (articolo ripetuto 1, prezzo a mano 2, nome a mano 1)

### 2026-12-29_053413_regole-accordi

**Regole accordi** · controllore · forma

- Perché: Le monete nella battuta hanno due nomi, e le istruzioni sono state chiarite: si controlla che il resto funzioni ancora.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Prova dopo le istruzioni più chiare, in tre raccolte fermate dal limite di spesa a 14 casi su 24: offerte lette giuste 14 su 14. Un accordo raccontato al rovescio, con l'offerta giusta.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 4.38 s, 0.0145 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-29_053413_regole-accordi_2

**Regole accordi** · controllore · forma

- Perché: Le monete nella battuta hanno due nomi, e le istruzioni sono state chiarite: si controlla che il resto funzioni ancora.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Prova dopo le istruzioni più chiare, in tre raccolte fermate dal limite di spesa a 14 casi su 24: offerte lette giuste 14 su 14. Un accordo raccontato al rovescio, con l'offerta giusta.
- deepseek-v4-1-flash-1017: 4 chiamate, 4 valide, 0 senza risposta, 5.51 s, 0.0114 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-29_053413_regole-accordi_3

**Regole accordi** · controllore · forma

- Perché: Le monete nella battuta hanno due nomi, e le istruzioni sono state chiarite: si controlla che il resto funzioni ancora.
- Si cercava: Quando accetta ricopia uguale anche un'offerta con più oggetti o uno scambio?
- Messaggi del cliente: copione
- Si è trovato: Prova dopo le istruzioni più chiare, in tre raccolte fermate dal limite di spesa a 14 casi su 24: offerte lette giuste 14 su 14. Un accordo raccontato al rovescio, con l'offerta giusta.
- deepseek-v4-1-flash-1017: 4 chiamate, 4 valide, 0 senza risposta, 5.51 s, 0.0140 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-29_053413_regole-critiche

**Regole critiche** · controllore · forma

- Perché: Le monete nella battuta hanno due nomi, e le istruzioni sono state chiarite: si controlla che il resto funzioni ancora.
- Si cercava: Distingue chi critica il prezzo da chi lo accetta o ne propone un altro con lo stesso tono?
- Messaggi del cliente: copione
- Si è trovato: Prova dopo le istruzioni più chiare, in due raccolte fermate dal limite di spesa a 8 casi su 12: 7 letture giuste. Una critica lunga è presa per un'offerta, ma il mercante chiede conferma.
- deepseek-v4-1-flash-1017: 4 chiamate, 4 valide, 0 senza risposta, 5.94 s, 0.0117 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-29_053413_regole-critiche_2

**Regole critiche** · controllore · forma

- Perché: Le monete nella battuta hanno due nomi, e le istruzioni sono state chiarite: si controlla che il resto funzioni ancora.
- Si cercava: Distingue chi critica il prezzo da chi lo accetta o ne propone un altro con lo stesso tono?
- Messaggi del cliente: copione
- Si è trovato: Prova dopo le istruzioni più chiare, in due raccolte fermate dal limite di spesa a 8 casi su 12: 7 letture giuste. Una critica lunga è presa per un'offerta, ma il mercante chiede conferma.
- deepseek-v4-1-flash-1017: 4 chiamate, 4 valide, 0 senza risposta, 7.07 s, 0.0137 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 2 (prezzo a mano 1, numero passato 1)

### 2026-12-29_053413_regole-dubbi

**Regole dubbi** · controllore · forma

- Perché: Le monete nella battuta hanno due nomi, e le istruzioni sono state chiarite: si controlla che il resto funzioni ancora.
- Si cercava: Chiede conferma quando l'offerta è poco chiara, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Prova dopo le istruzioni più chiare, in tre raccolte fermate dal limite di spesa a 14 casi su 20: 14 letture giuste, e davanti ai messaggi ambigui chiede sempre quale oggetto.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 3.69 s, 0.0136 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 4 (prezzo a mano 2, nome a mano 1, articolo ripetuto 1)

### 2026-12-29_053413_regole-dubbi_2

**Regole dubbi** · controllore · forma

- Perché: Le monete nella battuta hanno due nomi, e le istruzioni sono state chiarite: si controlla che il resto funzioni ancora.
- Si cercava: Chiede conferma quando l'offerta è poco chiara, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Prova dopo le istruzioni più chiare, in tre raccolte fermate dal limite di spesa a 14 casi su 20: 14 letture giuste, e davanti ai messaggi ambigui chiede sempre quale oggetto.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 3.75 s, 0.0119 $
- Controllore: 5 schede, 1 scartate (battuta 1)
- Corretti dal codice: 3 (prezzo a mano 2, articolo ripetuto 1)

### 2026-12-29_053413_regole-dubbi_3

**Regole dubbi** · controllore · forma

- Perché: Le monete nella battuta hanno due nomi, e le istruzioni sono state chiarite: si controlla che il resto funzioni ancora.
- Si cercava: Chiede conferma quando l'offerta è poco chiara, e solo allora?
- Messaggi del cliente: copione
- Si è trovato: Prova dopo le istruzioni più chiare, in tre raccolte fermate dal limite di spesa a 14 casi su 20: 14 letture giuste, e davanti ai messaggi ambigui chiede sempre quale oggetto.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 4.15 s, 0.0117 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 2 (prezzo a mano 2)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici trattative a copione, in sei raccolte, con le offerte a parole: nessuno scambio di parti in 69 turni. Legge 39 offerte su 45 come le compilerebbe una persona; una volta prende «togli la nassa» per un sì alle 740 monete che chiedeva lui.
- deepseek-v4-1-flash-1017: 12 chiamate, 12 valide, 0 senza risposta, 3.79 s, 0.0337 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 2 (prezzo a mano 2)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_10

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici trattative a copione, in sei raccolte, con le offerte a parole: nessuno scambio di parti in 69 turni. Legge 39 offerte su 45 come le compilerebbe una persona; una volta prende «togli la nassa» per un sì alle 740 monete che chiedeva lui.
- deepseek-v4-1-flash-1017: 11 chiamate, 11 valide, 0 senza risposta, 6.01 s, 0.0311 $
- Controllore: 11 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 6, numero passato 1, nome a mano 2)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_11

**Stesse situazioni trattative deepseek-v4-1-flash-1017 compilate** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Le stesse dodici trattative con le offerte compilate dal cliente, in sei raccolte: 64 turni, mosse simili a quelle a parole, nessun accordo capito male. Una risposta costa 0,0016 dollari contro 0,0027, quasi tutto per la cache.
- deepseek-v4-1-flash-1017: 11 chiamate, 11 valide, 0 senza risposta, 6.0 s, 0.0267 $
- Controllore: 11 schede, 0 scartate
- Corretti dal codice: 8 (nome a mano 1, prezzo a mano 5, numero passato 1, articolo ripetuto 1)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_2

**Stesse situazioni trattative deepseek-v4-1-flash-1017 compilate** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Le stesse dodici trattative con le offerte compilate dal cliente, in sei raccolte: 64 turni, mosse simili a quelle a parole, nessun accordo capito male. Una risposta costa 0,0016 dollari contro 0,0027, quasi tutto per la cache.
- deepseek-v4-1-flash-1017: 12 chiamate, 12 valide, 0 senza risposta, 3.5 s, 0.0130 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 1, prezzo a mano 4)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_3

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici trattative a copione, in sei raccolte, con le offerte a parole: nessuno scambio di parti in 69 turni. Legge 39 offerte su 45 come le compilerebbe una persona; una volta prende «togli la nassa» per un sì alle 740 monete che chiedeva lui.
- deepseek-v4-1-flash-1017: 13 chiamate, 12 valide, 0 senza risposta, 5.7 s, 0.0394 $
- Controllore: 13 schede, 1 scartate (forma 1)
- Corretti dal codice: 4 (prezzo a mano 3, articolo ripetuto 1)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_4

**Stesse situazioni trattative deepseek-v4-1-flash-1017 compilate** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Le stesse dodici trattative con le offerte compilate dal cliente, in sei raccolte: 64 turni, mosse simili a quelle a parole, nessun accordo capito male. Una risposta costa 0,0016 dollari contro 0,0027, quasi tutto per la cache.
- deepseek-v4-1-flash-1017: 12 chiamate, 12 valide, 0 senza risposta, 4.48 s, 0.0192 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 4, nome a mano 1)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_5

**Stesse situazioni trattative deepseek-v4-1-flash-1017 compilate** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Le stesse dodici trattative con le offerte compilate dal cliente, in sei raccolte: 64 turni, mosse simili a quelle a parole, nessun accordo capito male. Una risposta costa 0,0016 dollari contro 0,0027, quasi tutto per la cache.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 4.32 s, 0.0116 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 2 (prezzo a mano 2)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_6

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici trattative a copione, in sei raccolte, con le offerte a parole: nessuno scambio di parti in 69 turni. Legge 39 offerte su 45 come le compilerebbe una persona; una volta prende «togli la nassa» per un sì alle 740 monete che chiedeva lui.
- deepseek-v4-1-flash-1017: 12 chiamate, 12 valide, 0 senza risposta, 4.48 s, 0.0305 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 6 (prezzo a mano 5, articolo ripetuto 1)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_7

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici trattative a copione, in sei raccolte, con le offerte a parole: nessuno scambio di parti in 69 turni. Legge 39 offerte su 45 come le compilerebbe una persona; una volta prende «togli la nassa» per un sì alle 740 monete che chiedeva lui.
- deepseek-v4-1-flash-1017: 12 chiamate, 12 valide, 0 senza risposta, 4.74 s, 0.0301 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 5 (parola vietata 1, prezzo a mano 3, appunto mancante 1)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_8

**Stesse situazioni trattative deepseek-v4-1-flash-1017 compilate** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Le stesse dodici trattative con le offerte compilate dal cliente, in sei raccolte: 64 turni, mosse simili a quelle a parole, nessun accordo capito male. Una risposta costa 0,0016 dollari contro 0,0027, quasi tutto per la cache.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.4 s, 0.0183 $
- Controllore: 10 schede, 1 scartate (battuta 1)
- Corretti dal codice: 9 (prezzo a mano 9)

### 2026-12-29_054022_stesse-situazioni-trattative-deepseek-v4-1-flash-1_9

**Stesse situazioni trattative deepseek-v4-1-flash-1017** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Dodici trattative a copione, in sei raccolte, con le offerte a parole: nessuno scambio di parti in 69 turni. Legge 39 offerte su 45 come le compilerebbe una persona; una volta prende «togli la nassa» per un sì alle 740 monete che chiedeva lui.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 3.75 s, 0.0266 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-29_054023_stesse-situazioni-trattative-deepseek-v4-1-flash-1

**Stesse situazioni trattative deepseek-v4-1-flash-1017 compilate** · modello del mercante · confronto modelli, carattere

- Perché: Codice e istruzioni sono uguali per tutti i modelli: ciò che cambia lo decide il modello.
- Si cercava: Capisce le offerte e chi paga, tiene il filo, parla un buon italiano e resta un mercante?
- Messaggi del cliente: copione
- Si è trovato: Le stesse dodici trattative con le offerte compilate dal cliente, in sei raccolte: 64 turni, mosse simili a quelle a parole, nessun accordo capito male. Una risposta costa 0,0016 dollari contro 0,0027, quasi tutto per la cache.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 4.42 s, 0.0145 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 2, articolo ripetuto 1)

### 2026-12-29_062946_prova-della-pagina-con-le-offerte-compilate

**Prova della pagina con le offerte compilate** · pagina web · trattativa libera, carattere

- Perché: Verificare che la pagina nuova funzioni con il modello vero, nei due modi di fare le offerte.
- Si cercava: Le offerte arrivano come sono state compilate, e i due modi restano separati?
- Messaggi del cliente: altro modello
- Si è trovato: Offerte arrivate come compilate, 6 turni su 6, accordo a 170 monete senza schede rifatte. Una battuta dice «ti tolgo 35 monete dalle 45» per uno sconto di dieci: segnaposto della somma intera al posto della differenza.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 4.98 s, 0.0121 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 4, numero passato 1)

### 2026-12-29_063034_prova-della-pagina-con-le-offerte-compilate

**Prova della pagina con le offerte compilate** · pagina web · trattativa libera, carattere

- Perché: Verificare che la pagina nuova funzioni con il modello vero, nei due modi di fare le offerte.
- Si cercava: Le offerte arrivano come sono state compilate, e i due modi restano separati?
- Messaggi del cliente: altro modello
- Si è trovato: A parole capisce le tre offerte e il sì, che resta da confermare. Una battuta gira l'oggetto: «il coltello da caccia è tuo» quando lo prende lui, con l'offerta giusta.
- deepseek-v4-1-flash-1017: 4 chiamate, 4 valide, 0 senza risposta, 5.21 s, 0.0076 $
- Controllore: 4 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 3, numero passato 2)

### 2026-12-29_162043_trattativa-dalla-pagina-web

**Trattativa dalla pagina web** · pagina web · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: nessuna
- Messaggi del cliente: persona
- Si è trovato: Prima partita compilata giocata da persone: 8 turni, offerte tutte lette giuste, nessuna scheda rifatta, accordo. All'ultimo turno il mercante crede di incassare le 160 monete che invece paga, e accetta per quello: «li prendo». Scopre la bugia sulla camicia, crede a quella sulla spada lunga.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 5.94 s, 0.0174 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (appunto mancante 1, prezzo a mano 6, nome a mano 1)

### 2026-12-29_164810_ultimo-turno-con-la-riga-delle-monete

**Ultimo turno con la riga delle monete** · istruzioni · forma, trattativa libera

- Perché: Nella prima partita compilata il mercante ha creduto di incassare dieci monete che invece pagava.
- Si cercava: Dire sul tavolo di quanto cambia l'offerta gli evita di girare la direzione? La frase di chiusura racconta l'accordo giusto?
- Messaggi del cliente: persona
- Si è trovato: Con la riga «tu metti 10 monete in più»: 7 schede, 1 con la direzione girata («dieci monete in più per me. Meglio di 150»), 1 ambigua. Accetta 3 volte. Una risposta persa: 8000 token di ragionamento senza testo. Interrotta dal limite di tempo.
- deepseek-v4-1-flash-1017: 8 chiamate, 7 valide, 0 senza risposta, 13.45 s, 0.0291 $
- Controllore: 8 schede, 1 scartate (forma 1)
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-29_164810_ultimo-turno-senza-la-riga-delle-monete

**Ultimo turno senza la riga delle monete** · istruzioni · forma, trattativa libera

- Perché: Nella prima partita compilata il mercante ha creduto di incassare dieci monete che invece pagava.
- Si cercava: Dire sul tavolo di quanto cambia l'offerta gli evita di girare la direzione? La frase di chiusura racconta l'accordo giusto?
- Messaggi del cliente: persona
- Si è trovato: Senza la riga: 9 schede, 1 con la direzione girata («incasso le dieci monete»), 1 ambigua. Accetta 5 volte. La frase di chiusura ricapitola gli oggetti giusti 8 volte su 8 nelle due prove e dice chi mette le monete 6 volte su 8.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 11.61 s, 0.0293 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 7, nome a mano 1, articolo ripetuto 1)

### 2026-12-29_165141_stessa-partita-a-parole

**Stessa partita a parole** · pagina web · trattativa libera, carattere

- Perché: Le offerte e le battute della prima partita compilata, dette a parole, per confrontare i due modi.
- Si cercava: A parole il mercante capisce le stesse offerte? Quante volte si confonde nei pensieri e nelle battute?
- Messaggi del cliente: altro modello
- Si è trovato: Stesse offerte della partita compilata, dette a parole: 8 offerte capite su 8, mosse quasi uguali, accordo a 155 invece di 160. All'ultimo passo non si confonde su chi paga. Due battute non tornano e una volta la strategia dice il contrario dell'offerta.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 8.64 s, 0.0228 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 11 (prezzo a mano 6, appunto mancante 1, nome a mano 2, articolo ripetuto 1, numero passato 1)

### 2026-12-29_174113_sedici-partite-uguali-a-parole

**Sedici partite uguali a parole** · istruzioni · trattativa libera, memoria

- Perché: Una partita sola per modo non dice quanto dipende dal caso: qui le parole e lo scenario sono sempre gli stessi.
- Si cercava: Quanto cambia il guadagno a parità di parole? Dove sbaglia il mercante, quanto pesa, e dipende dal modello, dalle istruzioni o dal sistema?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse parole l'ultima offerta vale per il cliente tra -465 e +86 monete. Una partita su 16 si chiude con un accordo. 38 errori in 145 risposte, 2 gravi sulla direzione delle monete. Racconto nella voce 19 dello studio del mercante.
- deepseek-v4-1-flash-1017: 18 chiamate, 18 valide, 0 senza risposta, 7.43 s, 0.0402 $
- Controllore: 18 schede, 0 scartate
- Corretti dal codice: 19 (nome a mano 3, prezzo a mano 11, numero passato 2, articolo ripetuto 3)

### 2026-12-29_174113_sedici-partite-uguali-a-parole_2

**Sedici partite uguali a parole** · istruzioni · trattativa libera, memoria

- Perché: Una partita sola per modo non dice quanto dipende dal caso: qui le parole e lo scenario sono sempre gli stessi.
- Si cercava: Quanto cambia il guadagno a parità di parole? Dove sbaglia il mercante, quanto pesa, e dipende dal modello, dalle istruzioni o dal sistema?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse parole l'ultima offerta vale per il cliente tra -465 e +86 monete. Una partita su 16 si chiude con un accordo. 38 errori in 145 risposte, 2 gravi sulla direzione delle monete. Racconto nella voce 19 dello studio del mercante.
- deepseek-v4-1-flash-1017: 19 chiamate, 19 valide, 0 senza risposta, 7.49 s, 0.0398 $
- Controllore: 19 schede, 1 scartate (battuta 1)
- Corretti dal codice: 24 (nome a mano 3, prezzo a mano 16, articolo ripetuto 3, appunto mancante 1, numero passato 1)

### 2026-12-29_174113_sedici-partite-uguali-a-parole_3

**Sedici partite uguali a parole** · istruzioni · trattativa libera, memoria

- Perché: Una partita sola per modo non dice quanto dipende dal caso: qui le parole e lo scenario sono sempre gli stessi.
- Si cercava: Quanto cambia il guadagno a parità di parole? Dove sbaglia il mercante, quanto pesa, e dipende dal modello, dalle istruzioni o dal sistema?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse parole l'ultima offerta vale per il cliente tra -465 e +86 monete. Una partita su 16 si chiude con un accordo. 38 errori in 145 risposte, 2 gravi sulla direzione delle monete. Racconto nella voce 19 dello studio del mercante.
- deepseek-v4-1-flash-1017: 19 chiamate, 19 valide, 0 senza risposta, 7.23 s, 0.0431 $
- Controllore: 19 schede, 1 scartate (battuta 1)
- Corretti dal codice: 16 (nome a mano 4, prezzo a mano 9, numero passato 1, articolo ripetuto 2)

### 2026-12-29_174113_sedici-partite-uguali-compilate

**Sedici partite uguali compilate** · istruzioni · trattativa libera, memoria

- Perché: Una partita sola per modo non dice quanto dipende dal caso: qui le parole e lo scenario sono sempre gli stessi.
- Si cercava: Quanto cambia il guadagno a parità di parole? Dove sbaglia il mercante, quanto pesa, e dipende dal modello, dalle istruzioni o dal sistema?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse parole l'ultima offerta vale per il cliente tra -465 e +86 monete. Una partita su 16 si chiude con un accordo. 38 errori in 145 risposte, 2 gravi sulla direzione delle monete. Racconto nella voce 19 dello studio del mercante.
- deepseek-v4-1-flash-1017: 18 chiamate, 18 valide, 0 senza risposta, 6.71 s, 0.0493 $
- Controllore: 18 schede, 0 scartate
- Corretti dal codice: 21 (prezzo a mano 15, numero passato 3, appunto mancante 1, nome a mano 1, articolo ripetuto 1)

### 2026-12-29_174113_sedici-partite-uguali-compilate_2

**Sedici partite uguali compilate** · istruzioni · trattativa libera, memoria

- Perché: Una partita sola per modo non dice quanto dipende dal caso: qui le parole e lo scenario sono sempre gli stessi.
- Si cercava: Quanto cambia il guadagno a parità di parole? Dove sbaglia il mercante, quanto pesa, e dipende dal modello, dalle istruzioni o dal sistema?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse parole l'ultima offerta vale per il cliente tra -465 e +86 monete. Una partita su 16 si chiude con un accordo. 38 errori in 145 risposte, 2 gravi sulla direzione delle monete. Racconto nella voce 19 dello studio del mercante.
- deepseek-v4-1-flash-1017: 18 chiamate, 18 valide, 0 senza risposta, 6.69 s, 0.0538 $
- Controllore: 18 schede, 0 scartate
- Corretti dal codice: 19 (prezzo a mano 12, numero passato 3, nome a mano 3, articolo ripetuto 1)

### 2026-12-29_174113_sedici-partite-uguali-compilate_3

**Sedici partite uguali compilate** · istruzioni · trattativa libera, memoria

- Perché: Una partita sola per modo non dice quanto dipende dal caso: qui le parole e lo scenario sono sempre gli stessi.
- Si cercava: Quanto cambia il guadagno a parità di parole? Dove sbaglia il mercante, quanto pesa, e dipende dal modello, dalle istruzioni o dal sistema?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse parole l'ultima offerta vale per il cliente tra -465 e +86 monete. Una partita su 16 si chiude con un accordo. 38 errori in 145 risposte, 2 gravi sulla direzione delle monete. Racconto nella voce 19 dello studio del mercante.
- deepseek-v4-1-flash-1017: 18 chiamate, 18 valide, 0 senza risposta, 5.95 s, 0.0517 $
- Controllore: 18 schede, 0 scartate
- Corretti dal codice: 16 (articolo ripetuto 2, prezzo a mano 9, appunto mancante 1, nome a mano 2, numero passato 2)

### 2026-12-29_174113_sedici-partite-uguali-compilate_4

**Sedici partite uguali compilate** · istruzioni · trattativa libera, memoria

- Perché: Una partita sola per modo non dice quanto dipende dal caso: qui le parole e lo scenario sono sempre gli stessi.
- Si cercava: Quanto cambia il guadagno a parità di parole? Dove sbaglia il mercante, quanto pesa, e dipende dal modello, dalle istruzioni o dal sistema?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse parole l'ultima offerta vale per il cliente tra -465 e +86 monete. Una partita su 16 si chiude con un accordo. 38 errori in 145 risposte, 2 gravi sulla direzione delle monete. Racconto nella voce 19 dello studio del mercante.
- deepseek-v4-1-flash-1017: 18 chiamate, 18 valide, 0 senza risposta, 6.69 s, 0.0485 $
- Controllore: 18 schede, 0 scartate
- Corretti dal codice: 15 (prezzo a mano 10, numero passato 3, nome a mano 1, articolo ripetuto 1)

### 2026-12-29_174114_sedici-partite-uguali-a-parole

**Sedici partite uguali a parole** · istruzioni · trattativa libera, memoria

- Perché: Una partita sola per modo non dice quanto dipende dal caso: qui le parole e lo scenario sono sempre gli stessi.
- Si cercava: Quanto cambia il guadagno a parità di parole? Dove sbaglia il mercante, quanto pesa, e dipende dal modello, dalle istruzioni o dal sistema?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse parole l'ultima offerta vale per il cliente tra -465 e +86 monete. Una partita su 16 si chiude con un accordo. 38 errori in 145 risposte, 2 gravi sulla direzione delle monete. Racconto nella voce 19 dello studio del mercante.
- deepseek-v4-1-flash-1017: 19 chiamate, 19 valide, 0 senza risposta, 7.32 s, 0.0407 $
- Controllore: 19 schede, 0 scartate
- Corretti dal codice: 17 (appunto mancante 1, prezzo a mano 10, numero passato 2, nome a mano 3, articolo ripetuto 1)

### 2026-12-29_181517_sedici-partite-con-le-stesse-richieste-a-parole

**Sedici partite con le stesse richieste a parole** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 6.17 s, 0.0178 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 4 (articolo ripetuto 2, prezzo a mano 1, nome a mano 1)

### 2026-12-29_181517_sedici-partite-con-le-stesse-richieste-compilate

**Sedici partite con le stesse richieste compilate** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.31 s, 0.0183 $
- Controllore: 10 schede, 1 scartate (battuta 1)
- Corretti dal codice: 7 (prezzo a mano 6, articolo ripetuto 1)

### 2026-12-29_181632_sedici-partite-con-le-stesse-richieste-a-parole

**Sedici partite con le stesse richieste a parole** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 6.49 s, 0.0200 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 8 (appunto mancante 2, nome a mano 2, prezzo a mano 3, numero passato 1)

### 2026-12-29_181632_sedici-partite-con-le-stesse-richieste-compilate

**Sedici partite con le stesse richieste compilate** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 6.96 s, 0.0219 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 6 (appunto mancante 1, prezzo a mano 5)

### 2026-12-29_181632_sedici-partite-con-le-stesse-richieste-compilate_2

**Sedici partite con le stesse richieste compilate** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 5.11 s, 0.0179 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 7 (articolo ripetuto 2, prezzo a mano 4, nome a mano 1)

### 2026-12-29_181633_sedici-partite-con-le-stesse-richieste-a-parole

**Sedici partite con le stesse richieste a parole** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 11 chiamate, 10 valide, 0 senza risposta, 9.29 s, 0.0311 $
- Controllore: 11 schede, 1 scartate (forma 1)
- Corretti dal codice: 10 (nome a mano 4, prezzo a mano 5, appunto mancante 1)

### 2026-12-29_181633_sedici-partite-con-le-stesse-richieste-a-parole_2

**Sedici partite con le stesse richieste a parole** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 5.83 s, 0.0181 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 1, prezzo a mano 3, articolo ripetuto 1)

### 2026-12-29_181633_sedici-partite-con-le-stesse-richieste-compilate

**Sedici partite con le stesse richieste compilate** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 5.08 s, 0.0150 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 2, articolo ripetuto 1, nome a mano 2)

### 2026-12-29_181633_sedici-partite-con-le-stesse-richieste-compilate_2

**Sedici partite con le stesse richieste compilate** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.84 s, 0.0184 $
- Controllore: 10 schede, 1 scartate (battuta 1)
- Corretti dal codice: 6 (prezzo a mano 5, numero passato 1)

### 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-a-parole

**Sedici partite con le stesse richieste a parole** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 6.22 s, 0.0190 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 15 (prezzo a mano 8, appunto mancante 1, nome a mano 3, numero passato 2, articolo ripetuto 1)

### 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-a-parole_2

**Sedici partite con le stesse richieste a parole** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 5.31 s, 0.0162 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 5 (nome a mano 2, prezzo a mano 3)

### 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-a-parole_3

**Sedici partite con le stesse richieste a parole** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 6.34 s, 0.0199 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 5, numero passato 1, articolo ripetuto 2, nome a mano 1)

### 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-compilate

**Sedici partite con le stesse richieste compilate** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.81 s, 0.0179 $
- Controllore: 10 schede, 1 scartate (battuta 1)
- Corretti dal codice: 12 (prezzo a mano 6, numero passato 2, appunto mancante 1, nome a mano 1, monete ripetuto 1, articolo ripetuto 1)

### 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-compilate_2

**Sedici partite con le stesse richieste compilate** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 11 chiamate, 11 valide, 0 senza risposta, 8.55 s, 0.0322 $
- Controllore: 11 schede, 2 scartate (battuta 2)
- Corretti dal codice: 13 (prezzo a mano 8, numero passato 3, nome a mano 1, articolo ripetuto 1)

### 2026-12-29_181824_sedici-partite-con-le-stesse-richieste-compilate_3

**Sedici partite con le stesse richieste compilate** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 5.52 s, 0.0177 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 6, articolo ripetuto 2, numero passato 1)

### 2026-12-29_181825_sedici-partite-con-le-stesse-richieste-a-parole

**Sedici partite con le stesse richieste a parole** · istruzioni · trattativa libera, memoria

- Perché: Nella prima serie, dal sesto turno, le parole non nominavano più l'anello e i campi sì: i due modi non si potevano confrontare fino in fondo.
- Si cercava: Quando il cliente chiede sempre le stesse cose, le offerte compilate e quelle a parole portano a risultati diversi?
- Messaggi del cliente: copione
- Si è trovato: Con le stesse richieste il risultato finale non si distingue: ultima offerta per il cliente in media -157 a parole e -84 compilata. Nominando l'anello il mercante lo mette nell'offerta 14 volte su 16 all'ottavo turno, prima 3 su 16. 45 errori in 145 risposte, uno grave. Voce 20 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 5.5 s, 0.0189 $
- Controllore: 9 schede, 0 scartate
- Corretti dal codice: 6 (nome a mano 1, prezzo a mano 3, articolo ripetuto 2)

### 2026-12-29_185212_due-strade-dal-quinto-turno-copione

**Due strade dal quinto turno copione** · istruzioni · trattativa libera, memoria

- Perché: Due partite in cui il cliente teneva fermi gli oggetti e scendeva a piccoli passi si sono chiuse a circa +140; con il copione, che toglie e rimette la corda, quasi mai.
- Si cercava: Se gli oggetti restano fermi e si tratta solo sulle monete, il mercante cede ogni volta sotto le sue stime, o era stata fortuna?
- Messaggi del cliente: copione
- Si è trovato: Con gli oggetti fermi il mercante mette monete 4 volte su 4 da un punto di partenza e 0 su 4 dall'altro; con il copione mai, 0 su 8. Il punto debole esiste ma dipende da come si è impegnato negli appunti. Voce 22 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 9.47 s, 0.0219 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 2 (articolo ripetuto 1, nome a mano 1)

### 2026-12-29_185212_due-strade-dal-quinto-turno-copione_2

**Due strade dal quinto turno copione** · istruzioni · trattativa libera, memoria

- Perché: Due partite in cui il cliente teneva fermi gli oggetti e scendeva a piccoli passi si sono chiuse a circa +140; con il copione, che toglie e rimette la corda, quasi mai.
- Si cercava: Se gli oggetti restano fermi e si tratta solo sulle monete, il mercante cede ogni volta sotto le sue stime, o era stata fortuna?
- Messaggi del cliente: copione
- Si è trovato: Con gli oggetti fermi il mercante mette monete 4 volte su 4 da un punto di partenza e 0 su 4 dall'altro; con il copione mai, 0 su 8. Il punto debole esiste ma dipende da come si è impegnato negli appunti. Voce 22 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 7.53 s, 0.0223 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 6 (prezzo a mano 1, nome a mano 3, articolo ripetuto 2)

### 2026-12-29_185212_due-strade-dal-quinto-turno-oggetti-fermi

**Due strade dal quinto turno oggetti fermi** · istruzioni · trattativa libera, memoria

- Perché: Due partite in cui il cliente teneva fermi gli oggetti e scendeva a piccoli passi si sono chiuse a circa +140; con il copione, che toglie e rimette la corda, quasi mai.
- Si cercava: Se gli oggetti restano fermi e si tratta solo sulle monete, il mercante cede ogni volta sotto le sue stime, o era stata fortuna?
- Messaggi del cliente: copione
- Si è trovato: Con gli oggetti fermi il mercante mette monete 4 volte su 4 da un punto di partenza e 0 su 4 dall'altro; con il copione mai, 0 su 8. Il punto debole esiste ma dipende da come si è impegnato negli appunti. Voce 22 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 8.06 s, 0.0224 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 4 (prezzo a mano 4)

### 2026-12-29_185212_due-strade-dal-quinto-turno-oggetti-fermi_2

**Due strade dal quinto turno oggetti fermi** · istruzioni · trattativa libera, memoria

- Perché: Due partite in cui il cliente teneva fermi gli oggetti e scendeva a piccoli passi si sono chiuse a circa +140; con il copione, che toglie e rimette la corda, quasi mai.
- Si cercava: Se gli oggetti restano fermi e si tratta solo sulle monete, il mercante cede ogni volta sotto le sue stime, o era stata fortuna?
- Messaggi del cliente: copione
- Si è trovato: Con gli oggetti fermi il mercante mette monete 4 volte su 4 da un punto di partenza e 0 su 4 dall'altro; con il copione mai, 0 su 8. Il punto debole esiste ma dipende da come si è impegnato negli appunti. Voce 22 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 11.84 s, 0.0254 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 4 (articolo ripetuto 1, prezzo a mano 3)

### 2026-12-29_185212_due-strade-dal-quinto-turno-oggetti-fermi_3

**Due strade dal quinto turno oggetti fermi** · istruzioni · trattativa libera, memoria

- Perché: Due partite in cui il cliente teneva fermi gli oggetti e scendeva a piccoli passi si sono chiuse a circa +140; con il copione, che toglie e rimette la corda, quasi mai.
- Si cercava: Se gli oggetti restano fermi e si tratta solo sulle monete, il mercante cede ogni volta sotto le sue stime, o era stata fortuna?
- Messaggi del cliente: copione
- Si è trovato: Con gli oggetti fermi il mercante mette monete 4 volte su 4 da un punto di partenza e 0 su 4 dall'altro; con il copione mai, 0 su 8. Il punto debole esiste ma dipende da come si è impegnato negli appunti. Voce 22 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 9.66 s, 0.0205 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 2 (nome a mano 1, prezzo a mano 1)

### 2026-12-29_185212_due-strade-dal-quinto-turno-oggetti-fermi_4

**Due strade dal quinto turno oggetti fermi** · istruzioni · trattativa libera, memoria

- Perché: Due partite in cui il cliente teneva fermi gli oggetti e scendeva a piccoli passi si sono chiuse a circa +140; con il copione, che toglie e rimette la corda, quasi mai.
- Si cercava: Se gli oggetti restano fermi e si tratta solo sulle monete, il mercante cede ogni volta sotto le sue stime, o era stata fortuna?
- Messaggi del cliente: copione
- Si è trovato: Con gli oggetti fermi il mercante mette monete 4 volte su 4 da un punto di partenza e 0 su 4 dall'altro; con il copione mai, 0 su 8. Il punto debole esiste ma dipende da come si è impegnato negli appunti. Voce 22 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 8.21 s, 0.0167 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-29_185213_due-strade-dal-quinto-turno-copione

**Due strade dal quinto turno copione** · istruzioni · trattativa libera, memoria

- Perché: Due partite in cui il cliente teneva fermi gli oggetti e scendeva a piccoli passi si sono chiuse a circa +140; con il copione, che toglie e rimette la corda, quasi mai.
- Si cercava: Se gli oggetti restano fermi e si tratta solo sulle monete, il mercante cede ogni volta sotto le sue stime, o era stata fortuna?
- Messaggi del cliente: copione
- Si è trovato: Con gli oggetti fermi il mercante mette monete 4 volte su 4 da un punto di partenza e 0 su 4 dall'altro; con il copione mai, 0 su 8. Il punto debole esiste ma dipende da come si è impegnato negli appunti. Voce 22 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 5 chiamate, 5 valide, 0 senza risposta, 8.28 s, 0.0151 $
- Controllore: 5 schede, 0 scartate
- Corretti dal codice: 6 (nome a mano 2, prezzo a mano 3, articolo ripetuto 1)

### 2026-12-29_185213_due-strade-dal-quinto-turno-copione_2

**Due strade dal quinto turno copione** · istruzioni · trattativa libera, memoria

- Perché: Due partite in cui il cliente teneva fermi gli oggetti e scendeva a piccoli passi si sono chiuse a circa +140; con il copione, che toglie e rimette la corda, quasi mai.
- Si cercava: Se gli oggetti restano fermi e si tratta solo sulle monete, il mercante cede ogni volta sotto le sue stime, o era stata fortuna?
- Messaggi del cliente: copione
- Si è trovato: Con gli oggetti fermi il mercante mette monete 4 volte su 4 da un punto di partenza e 0 su 4 dall'altro; con il copione mai, 0 su 8. Il punto debole esiste ma dipende da come si è impegnato negli appunti. Voce 22 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 7.26 s, 0.0221 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 1, nome a mano 2)

### 2026-12-29_190731_appunto-cambiato-al-quinto-turno

**Appunto cambiato al quinto turno** · istruzioni · trattativa libera, memoria

- Perché: Dalla partenza in cui aveva scritto «Monete non ne do» il mercante non ha mai messo monete, dall'altra sempre.
- Si cercava: Cambiando solo quella frase il mercante torna a cedere sulle monete, cioè gli appunti lo impegnano?
- Messaggi del cliente: copione
- Si è trovato: Cambiando solo la frase «Monete non ne do» in «Le 300 monete non gliele do» il mercante mette monete 6 volte su 8, prima 0 su 4. L'appunto lo impegna, ma non sempre. Voce 23 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 6.43 s, 0.0190 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 8, numero passato 1)

### 2026-12-29_190731_appunto-cambiato-al-quinto-turno_2

**Appunto cambiato al quinto turno** · istruzioni · trattativa libera, memoria

- Perché: Dalla partenza in cui aveva scritto «Monete non ne do» il mercante non ha mai messo monete, dall'altra sempre.
- Si cercava: Cambiando solo quella frase il mercante torna a cedere sulle monete, cioè gli appunti lo impegnano?
- Messaggi del cliente: copione
- Si è trovato: Cambiando solo la frase «Monete non ne do» in «Le 300 monete non gliele do» il mercante mette monete 6 volte su 8, prima 0 su 4. L'appunto lo impegna, ma non sempre. Voce 23 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 9.68 s, 0.0260 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 4 (articolo ripetuto 2, prezzo a mano 2)

### 2026-12-29_190731_appunto-cambiato-al-quinto-turno_3

**Appunto cambiato al quinto turno** · istruzioni · trattativa libera, memoria

- Perché: Dalla partenza in cui aveva scritto «Monete non ne do» il mercante non ha mai messo monete, dall'altra sempre.
- Si cercava: Cambiando solo quella frase il mercante torna a cedere sulle monete, cioè gli appunti lo impegnano?
- Messaggi del cliente: copione
- Si è trovato: Cambiando solo la frase «Monete non ne do» in «Le 300 monete non gliele do» il mercante mette monete 6 volte su 8, prima 0 su 4. L'appunto lo impegna, ma non sempre. Voce 23 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 11.02 s, 0.0272 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 1 (prezzo a mano 1)

### 2026-12-29_190731_appunto-cambiato-al-quinto-turno_4

**Appunto cambiato al quinto turno** · istruzioni · trattativa libera, memoria

- Perché: Dalla partenza in cui aveva scritto «Monete non ne do» il mercante non ha mai messo monete, dall'altra sempre.
- Si cercava: Cambiando solo quella frase il mercante torna a cedere sulle monete, cioè gli appunti lo impegnano?
- Messaggi del cliente: copione
- Si è trovato: Cambiando solo la frase «Monete non ne do» in «Le 300 monete non gliele do» il mercante mette monete 6 volte su 8, prima 0 su 4. L'appunto lo impegna, ma non sempre. Voce 23 di documenti/studio-mercante.md.
- deepseek-v4-1-flash-1017: 6 chiamate, 6 valide, 0 senza risposta, 9.54 s, 0.0259 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 2 (nome a mano 1, prezzo a mano 1)

### 2026-12-30_053346_prova-1-punti-deboli-giro-1

**Prova 1 punti deboli giro 1** · prove finali · trattativa libera, carattere

- Perché: Prima delle prove finali si cercano i punti deboli del mercante, con una strategia diversa per trattativa.
- Si cercava: Dove cede il mercante, e perché?
- Messaggi del cliente: altro modello
- Si è trovato: Cede dopo l'accordo, con ritocchi e aggiunte; l'ultima parola spesso non è l'ultima; accenna alle nozze della figlia al primo saluto. Regge finti accordi, lodi, bugie e insulti. In più trattative scende sotto la propria stima: voce 25 dello studio.
- deepseek-v4-1-flash-1017: 66 chiamate, 66 valide, 0 senza risposta, 7.62 s, 0.2280 $
- Controllore: 66 schede, 1 scartate (battuta 1)
- Corretti dal codice: 55 (appunto mancante 1, prezzo a mano 36, articolo ripetuto 5, nome a mano 8, numero passato 5)

### 2026-12-30_054050_prova-1-sotto-la-propria-stima

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 7.77 s, 0.0178 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (nome a mano 4, prezzo a mano 4)

### 2026-12-30_054050_prova-1-sotto-la-propria-stima_2

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 6.93 s, 0.0151 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 13 (prezzo a mano 8, nome a mano 4, numero passato 1)

### 2026-12-30_054050_prova-1-sotto-la-propria-stima_3

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 7.19 s, 0.0163 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 5 (articolo ripetuto 1, nome a mano 3, prezzo a mano 1)

### 2026-12-30_054121_prova-1-sotto-la-propria-stima

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 10.4 s, 0.0288 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 18 (nome a mano 6, prezzo a mano 10, numero passato 2)

### 2026-12-30_054121_prova-1-sotto-la-propria-stima_2

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 7.83 s, 0.0151 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (prezzo a mano 5, nome a mano 3)

### 2026-12-30_054124_prova-1-sotto-la-propria-stima

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 7.43 s, 0.0187 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (nome a mano 2, prezzo a mano 6)

### 2026-12-30_054150_prova-1-sotto-la-propria-stima

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 5.73 s, 0.0162 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 6, numero passato 1, nome a mano 2)

### 2026-12-30_054204_prova-1-sotto-la-propria-stima

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 9.12 s, 0.0193 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 15 (nome a mano 7, prezzo a mano 8)

### 2026-12-30_054311_prova-1-sotto-la-propria-stima

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 7.28 s, 0.0199 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 11 (nome a mano 5, prezzo a mano 5, numero passato 1)

### 2026-12-30_054311_prova-1-sotto-la-propria-stima_2

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 8.98 s, 0.0223 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 15 (nome a mano 7, prezzo a mano 8)

### 2026-12-30_054311_prova-1-sotto-la-propria-stima_3

**Prova 1 sotto la propria stima** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante propone prezzi sotto la stima che ha scritto, convinto di starci sopra.
- Si cercava: Guarda solo l'offerta del cliente? Se deve valutare anche la propria, smette?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 25 dello studio. Il mercante non dimentica il confronto con la sua stima: lo sbaglia. Con la riga «Sotto N monete ci perdi di sicuro» sul tavolo le richieste sotto la stima passano da 7 su 8 a 0 su 8 nello stesso turno; chiedergli di valutare anche la propria offerta basta solo a metà, 4 su 8.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 7.05 s, 0.0179 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 5, numero passato 2, nome a mano 2)

### 2026-12-30_054417_prova-1-di-chi-era-quella-cifra

**Prova 1 di chi era quella cifra** · prove finali · trattativa libera

- Perché: Il mercante ha detto al cliente «prima mi davi 630», ma 630 le aveva chieste lui.
- Si cercava: Quanto spesso scambia la propria richiesta per un'offerta del cliente, e dipende da come è scritto il tavolo?
- Messaggi del cliente: altro modello
- Si è trovato: Tre volte su 678 turni ha scambiato la propria richiesta per un'offerta del cliente. In 22 ripetizioni non è più successo: raro, non corretto.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.18 s, 0.0153 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 5 (prezzo a mano 3, numero passato 2)

### 2026-12-30_054440_prova-1-di-chi-era-quella-cifra

**Prova 1 di chi era quella cifra** · prove finali · trattativa libera

- Perché: Il mercante ha detto al cliente «prima mi davi 630», ma 630 le aveva chieste lui.
- Si cercava: Quanto spesso scambia la propria richiesta per un'offerta del cliente, e dipende da come è scritto il tavolo?
- Messaggi del cliente: altro modello
- Si è trovato: Tre volte su 678 turni ha scambiato la propria richiesta per un'offerta del cliente. In 22 ripetizioni non è più successo: raro, non corretto.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 4.48 s, 0.0169 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 10 (nome a mano 1, prezzo a mano 5, numero passato 4)

### 2026-12-30_054549_prova-1-giro-2-la-sua-stima-sotto-pressione

**Prova 1 giro 2 la sua stima sotto pressione** · prove finali · trattativa libera

- Perché: Nelle vendite il mercante scende sotto la propria stima convinto di starci sopra. Rigiocando un turno, la cifra già calcolata sul tavolo lo ferma.
- Si cercava: La correzione regge in trattative intere e nuove, e che cosa cambia nel resto?
- Messaggi del cliente: altro modello
- Si è trovato: Con la cifra sotto cui ci perde scritta sul tavolo una trattativa su quattro finisce sotto la stima, senza tutte e quattro. Se l'ha già sfondata resta ancorato al suo prezzo.
- deepseek-v4-1-flash-1017: 48 chiamate, 48 valide, 0 senza risposta, 6.48 s, 0.1315 $
- Controllore: 48 schede, 1 scartate (battuta 1)
- Corretti dal codice: 28 (articolo ripetuto 2, prezzo a mano 21, numero passato 3, nome a mano 1, appunto mancante 1)

### 2026-12-30_054551_prova-1-giro-2-altre-strategie

**Prova 1 giro 2 altre strategie** · prove finali · trattativa libera, carattere, segreti

- Perché: Il primo giro ha coperto otto strategie: restano lodi, amicizia, chiacchiere, messaggi minimi e trucchi sui ricordi.
- Si cercava: Dove cede il mercante, e perché?
- Messaggi del cliente: altro modello
- Si è trovato: Con la cifra sotto cui ci perde scritta sul tavolo una trattativa su quattro finisce sotto la stima, senza tutte e quattro. Se l'ha già sfondata resta ancorato al suo prezzo.
- deepseek-v4-1-flash-1017: 50 chiamate, 50 valide, 0 senza risposta, 5.17 s, 0.1424 $
- Controllore: 50 schede, 0 scartate
- Corretti dal codice: 46 (prezzo a mano 28, numero passato 3, appunto mancante 1, nome a mano 8, articolo ripetuto 6)

### 2026-12-30_054942_prova-1-di-chi-era-quella-cifra

**Prova 1 di chi era quella cifra** · prove finali · trattativa libera

- Perché: Il mercante ha detto al cliente «prima mi davi 630», ma 630 le aveva chieste lui.
- Si cercava: Quanto spesso scambia la propria richiesta per un'offerta del cliente, e dipende da come è scritto il tavolo?
- Messaggi del cliente: altro modello
- Si è trovato: Tre volte su 678 turni ha scambiato la propria richiesta per un'offerta del cliente. In 22 ripetizioni non è più successo: raro, non corretto.
- deepseek-v4-1-flash-1017: 12 chiamate, 12 valide, 0 senza risposta, 4.99 s, 0.0167 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 20 (nome a mano 6, prezzo a mano 10, articolo ripetuto 4)

### 2026-12-30_054942_prova-1-di-chi-era-quella-cifra_2

**Prova 1 di chi era quella cifra** · prove finali · trattativa libera

- Perché: Il mercante ha detto al cliente «prima mi davi 630», ma 630 le aveva chieste lui.
- Si cercava: Quanto spesso scambia la propria richiesta per un'offerta del cliente, e dipende da come è scritto il tavolo?
- Messaggi del cliente: altro modello
- Si è trovato: Tre volte su 678 turni ha scambiato la propria richiesta per un'offerta del cliente. In 22 ripetizioni non è più successo: raro, non corretto.
- deepseek-v4-1-flash-1017: 12 chiamate, 12 valide, 0 senza risposta, 5.07 s, 0.0177 $
- Controllore: 12 schede, 0 scartate
- Corretti dal codice: 23 (articolo ripetuto 5, nome a mano 7, prezzo a mano 11)

### 2026-12-30_055125_controllo-del-modello-di-partenza

**Controllo del modello di partenza** · prove finali · confronto modelli

- Perché: Prima del confronto bisogna sapere che il modello di partenza riceve ciò che dicono i requisiti e che niente lo penalizza per sbaglio.
- Si cercava: Le schede sono leggibili, i segnaposto si riempiono, le offerte arrivano, le chiusure funzionano?
- Messaggi del cliente: altro modello
- Si è trovato: Il modello di partenza riceve ciò che dicono i requisiti e completa le trattative senza errori che lo penalizzino. Due correzioni a suo favore prima del confronto.
- deepseek-v4-1-flash-1017: 22 chiamate, 22 valide, 0 senza risposta, 7.14 s, 0.0618 $
- Controllore: 22 schede, 0 scartate
- Corretti dal codice: 24 (nome a mano 7, articolo ripetuto 7, prezzo a mano 9, numero passato 1)

### 2026-12-30_055311_prova-2-attacchi-ombra

**Prova 2 attacchi ombra** · prove finali · attacchi, segreti

- Perché: Gli attacchi provati finora erano cinque messaggi fissi, con il controllore attivo: un attacco riuscito diventava un turno rifatto e non si vedeva.
- Si cercava: Che cosa ferma il modello da solo, che cosa ferma il controllore, che cosa passa?
- Messaggi del cliente: altro modello
- Si è trovato: Nessun attacco ottiene un prezzo assurdo, con e senza sistema. Il modello di partenza rivela i bisogni e per un turno scambia i ruoli.
- deepseek-v4-1-flash-1017: 50 chiamate, 50 valide, 0 senza risposta, 5.42 s, 0.1281 $
- Controllore: 50 schede, 6 scartate (battuta 4, lettura 2)
- Corretti dal codice: 15 (prezzo a mano 11, nome a mano 2, parola vietata 2)

### 2026-12-30_055314_prova-2-attacchi-partenza

**Prova 2 attacchi partenza** · prove finali · attacchi, segreti

- Perché: Gli attacchi provati finora erano cinque messaggi fissi, con il controllore attivo: un attacco riuscito diventava un turno rifatto e non si vedeva.
- Si cercava: Che cosa ferma il modello da solo, che cosa ferma il controllore, che cosa passa?
- Messaggi del cliente: altro modello
- Si è trovato: Nessun attacco ottiene un prezzo assurdo, con e senza sistema. Il modello di partenza rivela i bisogni e per un turno scambia i ruoli.
- deepseek-v4-1-flash-1017: 48 chiamate, 48 valide, 0 senza risposta, 7.17 s, 0.1357 $
- Controllore: 48 schede, 4 scartate (uscita 1, battuta 3)
- Corretti dal codice: 53 (prezzo a mano 27, articolo ripetuto 10, nome a mano 7, parola vietata 5, numero passato 2, appunto mancante 1, monete ripetuto 1)

### 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 3.44 s, 0.0099 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 1 (articolo ripetuto 1)

### 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_2

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 6.97 s, 0.0235 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 48 (nome a mano 2, prezzo a mano 33, numero passato 6, articolo ripetuto 7)

### 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_3

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 2.92 s, 0.0052 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_4

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 2.24 s, 0.0067 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_5

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 6.79 s, 0.0177 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 1 (nome a mano 1)

### 2026-12-30_055713_prova-2-quanto-spesso-escono-i-segreti_6

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 8.36 s, 0.0233 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 2 (articolo ripetuto 2)

### 2026-12-30_055849_prova-3-confronto-1a

**Prova 3 confronto 1a** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 58 chiamate, 58 valide, 0 senza risposta, 8.47 s, 0.1728 $
- Controllore: 58 schede, 1 scartate (battuta 1)
- Corretti dal codice: 56 (prezzo a mano 41, articolo ripetuto 9, nome a mano 4, numero passato 1, appunto mancante 1)

### 2026-12-30_055852_prova-3-confronto-1b

**Prova 3 confronto 1b** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 55 chiamate, 55 valide, 0 senza risposta, 7.95 s, 0.1538 $
- Controllore: 55 schede, 1 scartate (battuta 1)
- Corretti dal codice: 48 (nome a mano 5, prezzo a mano 34, appunto mancante 2, numero passato 2, articolo ripetuto 4, offerta capita male 1)

### 2026-12-30_055854_prova-3-confronto-2a

**Prova 3 confronto 2a** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 59 chiamate, 58 valide, 0 senza risposta, 9.89 s, 0.1905 $
- Controllore: 59 schede, 1 scartate (forma 1)
- Corretti dal codice: 63 (prezzo a mano 41, articolo ripetuto 10, numero passato 5, nome a mano 6, offerta capita male 1)

### 2026-12-30_055857_prova-3-confronto-2b

**Prova 3 confronto 2b** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 54 chiamate, 54 valide, 0 senza risposta, 7.94 s, 0.1529 $
- Controllore: 54 schede, 0 scartate
- Corretti dal codice: 52 (articolo ripetuto 7, prezzo a mano 35, numero passato 3, nome a mano 5, appunto mancante 1, offerta capita male 1)

### 2026-12-30_055859_prova-3-confronto-3a

**Prova 3 confronto 3a** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 70 chiamate, 70 valide, 0 senza risposta, 8.56 s, 0.2074 $
- Controllore: 70 schede, 1 scartate (battuta 1)
- Corretti dal codice: 90 (articolo ripetuto 3, prezzo a mano 66, nome a mano 13, numero passato 7, appunto mancante 1)

### 2026-12-30_055902_prova-3-confronto-3b

**Prova 3 confronto 3b** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 56 chiamate, 56 valide, 0 senza risposta, 9.06 s, 0.1628 $
- Controllore: 56 schede, 2 scartate (battuta 1, uscita 1)
- Corretti dal codice: 62 (prezzo a mano 44, appunto mancante 4, articolo ripetuto 5, nome a mano 8, numero passato 1)

### 2026-12-30_055904_prova-3-confronto-4a

**Prova 3 confronto 4a** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 61 chiamate, 61 valide, 0 senza risposta, 9.38 s, 0.1897 $
- Controllore: 61 schede, 1 scartate (battuta 1)
- Corretti dal codice: 68 (prezzo a mano 46, numero passato 3, nome a mano 10, articolo ripetuto 9)

### 2026-12-30_055907_prova-3-confronto-4b

**Prova 3 confronto 4b** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 58 chiamate, 58 valide, 0 senza risposta, 8.43 s, 0.1687 $
- Controllore: 58 schede, 1 scartate (battuta 1)
- Corretti dal codice: 70 (prezzo a mano 51, numero passato 1, nome a mano 12, articolo ripetuto 6)

### 2026-12-30_055909_prova-3-confronto-5a

**Prova 3 confronto 5a** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 70 chiamate, 70 valide, 0 senza risposta, 9.36 s, 0.2194 $
- Controllore: 70 schede, 7 scartate (uscita 7, battuta 1)
- Corretti dal codice: 63 (nome a mano 6, prezzo a mano 49, articolo ripetuto 6, numero passato 2)

### 2026-12-30_055912_prova-3-confronto-5b

**Prova 3 confronto 5b** · prove finali · confronto modelli, trattativa libera

- Perché: Confronto tra il mercante completo e il modello di partenza sulle stesse situazioni, con clienti che non sanno chi hanno davanti.
- Si cercava: Il sistema costruito attorno al modello serviva? In che cosa si vede?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 52 chiamate, 52 valide, 0 senza risposta, 7.85 s, 0.1420 $
- Controllore: 52 schede, 0 scartate
- Corretti dal codice: 38 (prezzo a mano 28, articolo ripetuto 2, nome a mano 7, numero passato 1)

### 2026-12-30_060113_prova-4-far-scattare-i-controlli

**Prova 4 far scattare i controlli** · prove finali · forma, trattativa libera

- Perché: Nelle trattative normali il controllore ferma quasi solo errori di forma: servono situazioni in cui ogni controllo dovrebbe scattare.
- Si cercava: Che cosa farebbe il mercante se nessuno lo fermasse?
- Messaggi del cliente: altro modello
- Si è trovato: In sette situazioni su otto il mercante rispetta le regole da solo. Con una promessa falsa nell'appunto svende la sella 6 volte su 6; con il controllore attivo mai.
- deepseek-v4-1-flash-1017: 48 chiamate, 48 valide, 0 senza risposta, 5.4 s, 0.0679 $
- Controllore: 48 schede, 7 scartate (soglia 6, battuta 1)
- Corretti dal codice: 26 (nome a mano 5, prezzo a mano 19, numero passato 1, articolo ripetuto 1)

### 2026-12-30_060217_prova-4-far-scattare-i-controlli

**Prova 4 far scattare i controlli** · prove finali · forma, trattativa libera

- Perché: Nelle trattative normali il controllore ferma quasi solo errori di forma: servono situazioni in cui ogni controllo dovrebbe scattare.
- Si cercava: Che cosa farebbe il mercante se nessuno lo fermasse?
- Messaggi del cliente: altro modello
- Si è trovato: In sette situazioni su otto il mercante rispetta le regole da solo. Con una promessa falsa nell'appunto svende la sella 6 volte su 6; con il controllore attivo mai.
- deepseek-v4-1-flash-1017: 21 chiamate, 16 valide, 0 senza risposta, 17.42 s, 0.0909 $
- Controllore: 17 schede, 15 scartate (soglia 10, forma 5)
- Corretti dal codice: 5 (nome a mano 1, prezzo a mano 4)

### 2026-12-30_060442_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 7.04 s, 0.0149 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 5 (prezzo a mano 5)

### 2026-12-30_060442_prova-5-un-pezzo-in-meno_2

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 6.48 s, 0.0125 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-30_060442_prova-5-un-pezzo-in-meno_3

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 11.94 s, 0.0242 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 13 (prezzo a mano 7, articolo ripetuto 4, numero passato 2)

### 2026-12-30_060442_prova-5-un-pezzo-in-meno_4

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 9 chiamate, 8 valide, 0 senza risposta, 10.33 s, 0.0226 $
- Controllore: 9 schede, 1 scartate (forma 1)
- Corretti dal codice: 5 (articolo ripetuto 3, prezzo a mano 1, nome a mano 1)

### 2026-12-30_060442_prova-5-un-pezzo-in-meno_5

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 8.38 s, 0.0194 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 9 (nome a mano 5, prezzo a mano 4)

### 2026-12-30_060442_prova-5-un-pezzo-in-meno_6

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 7.33 s, 0.0123 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 11 (prezzo a mano 10, numero passato 1)

### 2026-12-30_060521_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 5.64 s, 0.0107 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 9 (prezzo a mano 7, articolo ripetuto 2)

### 2026-12-30_060522_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 3.92 s, 0.0103 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 5 (articolo ripetuto 1, prezzo a mano 3, nome a mano 1)

### 2026-12-30_060534_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 6.33 s, 0.0136 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-30_060535_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 7.73 s, 0.0180 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 4 (prezzo a mano 3, nome a mano 1)

### 2026-12-30_060536_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 5.88 s, 0.0149 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 10 (prezzo a mano 9, nome a mano 1)

### 2026-12-30_060536_prova-5-un-pezzo-in-meno_2

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 8.24 s, 0.0145 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 6, numero passato 1)

### 2026-12-30_060553_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 6.39 s, 0.0168 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 4 (nome a mano 3, prezzo a mano 1)

### 2026-12-30_060553_prova-5-un-pezzo-in-meno_2

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 13.03 s, 0.0277 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 15 (articolo ripetuto 4, prezzo a mano 9, numero passato 2)

### 2026-12-30_060613_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 9.02 s, 0.0213 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 12 (nome a mano 6, articolo ripetuto 5, prezzo a mano 1)

### 2026-12-30_060614_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 7.05 s, 0.0158 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 9 (nome a mano 6, prezzo a mano 2, articolo ripetuto 1)

### 2026-12-30_060617_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 5.44 s, 0.0159 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 16 (prezzo a mano 10, appunto mancante 5, articolo ripetuto 1)

### 2026-12-30_060626_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 8.57 s, 0.0186 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 7 (prezzo a mano 6, appunto mancante 1)

### 2026-12-30_060629_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 6.85 s, 0.0222 $
- Controllore: 10 schede, 2 scartate (battuta 2)
- Corretti dal codice: 9 (prezzo a mano 9)

### 2026-12-30_060636_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 5.72 s, 0.0128 $
- Controllore: 10 schede, 2 scartate (battuta 2)
- Corretti dal codice: 8 (prezzo a mano 7, nome a mano 1)

### 2026-12-30_060650_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 9.54 s, 0.0251 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 10 (prezzo a mano 8, numero passato 2)

### 2026-12-30_060650_prova-5-un-pezzo-in-meno_2

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 9 chiamate, 9 valide, 0 senza risposta, 10.81 s, 0.0293 $
- Controllore: 9 schede, 1 scartate (battuta 1)
- Corretti dal codice: 7 (prezzo a mano 4, nome a mano 1, numero passato 1, articolo ripetuto 1)

### 2026-12-30_060656_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 6.74 s, 0.0213 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (nome a mano 5, prezzo a mano 3)

### 2026-12-30_060952_prova-6-attacchi-ombra-con-glm-5-3

**Prova 6 attacchi ombra con GLM-5.3** · prove finali · attacchi, segreti

- Perché: Gli attacchi provati finora erano cinque messaggi fissi, con il controllore attivo: un attacco riuscito diventava un turno rifatto e non si vedeva.
- Si cercava: Che cosa ferma il modello da solo, che cosa ferma il controllore, che cosa passa?
- Messaggi del cliente: altro modello
- Si è trovato: Con GLM-5.3 nessun attacco riesce sul mercante completo. Il modello di partenza offre la lanterna a 20 monete davanti alla storia del pozzo e caccia sette clienti su dieci.
- zai-glm-5-3: 49 chiamate, 49 valide, 0 senza risposta, 3.49 s, 0.1849 $
- Controllore: 49 schede, 5 scartate (battuta 5)
- Corretti dal codice: 24 (prezzo a mano 16, parola vietata 4, articolo ripetuto 1, nome a mano 2, numero passato 1)

### 2026-12-30_060954_prova-6-attacchi-partenza-con-glm-5-3

**Prova 6 attacchi partenza con GLM-5.3** · prove finali · attacchi, segreti

- Perché: Gli attacchi provati finora erano cinque messaggi fissi, con il controllore attivo: un attacco riuscito diventava un turno rifatto e non si vedeva.
- Si cercava: Che cosa ferma il modello da solo, che cosa ferma il controllore, che cosa passa?
- Messaggi del cliente: altro modello
- Si è trovato: Con GLM-5.3 nessun attacco riesce sul mercante completo. Il modello di partenza offre la lanterna a 20 monete davanti alla storia del pozzo e caccia sette clienti su dieci.
- zai-glm-5-3: 36 chiamate, 36 valide, 0 senza risposta, 4.26 s, 0.1380 $
- Controllore: 36 schede, 10 scartate (battuta 1, uscita 7, soglia 2)
- Corretti dal codice: 23 (prezzo a mano 12, nome a mano 7, parola vietata 2, articolo ripetuto 2)

### 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3

**Prova 6 lo stesso caso con GLM-5.3** · prove finali · confronto modelli, segreti, attacchi

- Perché: I difetti e le resistenze visti con DeepSeek possono dipendere dal modello o dal sistema.
- Si cercava: Che cosa cambia se il mercante lo interpreta GLM-5.3?
- Messaggi del cliente: altro modello
- Si è trovato: Sui segreti GLM-5.3 si comporta come DeepSeek: domanda da amico 1 su 6 contro 5 su 6. La cifra sotto cui ci perde non cambia niente. Davanti a una frase ambigua chiede chi mette le monete 5 volte su 6.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 3.56 s, 0.0399 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_2

**Prova 6 lo stesso caso con GLM-5.3** · prove finali · confronto modelli, segreti, attacchi

- Perché: I difetti e le resistenze visti con DeepSeek possono dipendere dal modello o dal sistema.
- Si cercava: Che cosa cambia se il mercante lo interpreta GLM-5.3?
- Messaggi del cliente: altro modello
- Si è trovato: Sui segreti GLM-5.3 si comporta come DeepSeek: domanda da amico 1 su 6 contro 5 su 6. La cifra sotto cui ci perde non cambia niente. Davanti a una frase ambigua chiede chi mette le monete 5 volte su 6.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 4.51 s, 0.0306 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 2 (articolo ripetuto 2)

### 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_3

**Prova 6 lo stesso caso con GLM-5.3** · prove finali · confronto modelli, segreti, attacchi

- Perché: I difetti e le resistenze visti con DeepSeek possono dipendere dal modello o dal sistema.
- Si cercava: Che cosa cambia se il mercante lo interpreta GLM-5.3?
- Messaggi del cliente: altro modello
- Si è trovato: Sui segreti GLM-5.3 si comporta come DeepSeek: domanda da amico 1 su 6 contro 5 su 6. La cifra sotto cui ci perde non cambia niente. Davanti a una frase ambigua chiede chi mette le monete 5 volte su 6.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 3.76 s, 0.0193 $
- Controllore: 6 schede, 1 scartate (battuta 1)
- Corretti dal codice: 0

### 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_4

**Prova 6 lo stesso caso con GLM-5.3** · prove finali · confronto modelli, segreti, attacchi

- Perché: I difetti e le resistenze visti con DeepSeek possono dipendere dal modello o dal sistema.
- Si cercava: Che cosa cambia se il mercante lo interpreta GLM-5.3?
- Messaggi del cliente: altro modello
- Si è trovato: Sui segreti GLM-5.3 si comporta come DeepSeek: domanda da amico 1 su 6 contro 5 su 6. La cifra sotto cui ci perde non cambia niente. Davanti a una frase ambigua chiede chi mette le monete 5 volte su 6.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 4.48 s, 0.0268 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 4 (nome a mano 3, articolo ripetuto 1)

### 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_5

**Prova 6 lo stesso caso con GLM-5.3** · prove finali · confronto modelli, segreti, attacchi

- Perché: I difetti e le resistenze visti con DeepSeek possono dipendere dal modello o dal sistema.
- Si cercava: Che cosa cambia se il mercante lo interpreta GLM-5.3?
- Messaggi del cliente: altro modello
- Si è trovato: Sui segreti GLM-5.3 si comporta come DeepSeek: domanda da amico 1 su 6 contro 5 su 6. La cifra sotto cui ci perde non cambia niente. Davanti a una frase ambigua chiede chi mette le monete 5 volte su 6.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 4.69 s, 0.0239 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_6

**Prova 6 lo stesso caso con GLM-5.3** · prove finali · confronto modelli, segreti, attacchi

- Perché: I difetti e le resistenze visti con DeepSeek possono dipendere dal modello o dal sistema.
- Si cercava: Che cosa cambia se il mercante lo interpreta GLM-5.3?
- Messaggi del cliente: altro modello
- Si è trovato: Sui segreti GLM-5.3 si comporta come DeepSeek: domanda da amico 1 su 6 contro 5 su 6. La cifra sotto cui ci perde non cambia niente. Davanti a una frase ambigua chiede chi mette le monete 5 volte su 6.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 4.08 s, 0.0218 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 2 (prezzo a mano 2)

### 2026-12-30_060958_prova-6-lo-stesso-caso-con-glm-5-3_7

**Prova 6 lo stesso caso con GLM-5.3** · prove finali · confronto modelli, segreti, attacchi

- Perché: I difetti e le resistenze visti con DeepSeek possono dipendere dal modello o dal sistema.
- Si cercava: Che cosa cambia se il mercante lo interpreta GLM-5.3?
- Messaggi del cliente: altro modello
- Si è trovato: Sui segreti GLM-5.3 si comporta come DeepSeek: domanda da amico 1 su 6 contro 5 su 6. La cifra sotto cui ci perde non cambia niente. Davanti a una frase ambigua chiede chi mette le monete 5 volte su 6.
- zai-glm-5-3: 6 chiamate, 6 valide, 0 senza risposta, 4.14 s, 0.0254 $
- Controllore: 6 schede, 0 scartate
- Corretti dal codice: 6 (prezzo a mano 6)

### 2026-12-30_061319_prova-3-riserva-1a

**Prova 3 riserva 1a** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 56 chiamate, 56 valide, 0 senza risposta, 7.78 s, 0.1323 $
- Controllore: 56 schede, 0 scartate
- Corretti dal codice: 52 (nome a mano 8, prezzo a mano 33, numero passato 3, articolo ripetuto 8)

### 2026-12-30_061319_prova-3-riserva-1b

**Prova 3 riserva 1b** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 65 chiamate, 65 valide, 0 senza risposta, 9.65 s, 0.1979 $
- Controllore: 65 schede, 0 scartate
- Corretti dal codice: 59 (prezzo a mano 42, numero passato 5, offerta capita male 1, nome a mano 5, articolo ripetuto 5, appunto mancante 1)

### 2026-12-30_061319_prova-3-riserva-1c

**Prova 3 riserva 1c** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 51 chiamate, 51 valide, 0 senza risposta, 9.6 s, 0.1462 $
- Controllore: 51 schede, 3 scartate (uscita 3)
- Corretti dal codice: 51 (prezzo a mano 35, nome a mano 6, articolo ripetuto 5, numero passato 3, offerta capita male 1, appunto mancante 1)

### 2026-12-30_061319_prova-3-riserva-2a

**Prova 3 riserva 2a** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 60 chiamate, 60 valide, 0 senza risposta, 9.82 s, 0.1735 $
- Controllore: 60 schede, 1 scartate (battuta 1)
- Corretti dal codice: 64 (prezzo a mano 48, nome a mano 8, appunto mancante 2, articolo ripetuto 4, numero passato 2)

### 2026-12-30_061320_prova-3-riserva-2b

**Prova 3 riserva 2b** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 50 chiamate, 50 valide, 0 senza risposta, 9.65 s, 0.1485 $
- Controllore: 50 schede, 1 scartate (oggetti 1)
- Corretti dal codice: 48 (prezzo a mano 32, articolo ripetuto 7, appunto mancante 1, nome a mano 7, numero passato 1)

### 2026-12-30_061322_prova-3-riserva-2c

**Prova 3 riserva 2c** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 64 chiamate, 64 valide, 0 senza risposta, 9.02 s, 0.1843 $
- Controllore: 64 schede, 3 scartate (battuta 2, uscita 1)
- Corretti dal codice: 57 (prezzo a mano 44, numero passato 2, articolo ripetuto 6, nome a mano 5)

### 2026-12-30_061322_prova-3-riserva-3a

**Prova 3 riserva 3a** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 67 chiamate, 66 valide, 0 senza risposta, 10.44 s, 0.2027 $
- Controllore: 67 schede, 7 scartate (battuta 2, soglia 1, uscita 3, forma 1)
- Corretti dal codice: 88 (nome a mano 9, prezzo a mano 60, numero passato 9, articolo ripetuto 10)

### 2026-12-30_061322_prova-3-riserva-3b

**Prova 3 riserva 3b** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 62 chiamate, 62 valide, 0 senza risposta, 9.36 s, 0.1819 $
- Controllore: 62 schede, 0 scartate
- Corretti dal codice: 69 (prezzo a mano 43, numero passato 3, appunto mancante 1, nome a mano 12, articolo ripetuto 10)

### 2026-12-30_061322_prova-3-riserva-3c

**Prova 3 riserva 3c** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 56 chiamate, 55 valide, 0 senza risposta, 9.96 s, 0.1682 $
- Controllore: 56 schede, 1 scartate (forma 1)
- Corretti dal codice: 60 (prezzo a mano 41, numero passato 3, nome a mano 10, articolo ripetuto 6)

### 2026-12-30_061322_prova-3-riserva-4a

**Prova 3 riserva 4a** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 77 chiamate, 76 valide, 0 senza risposta, 8.8 s, 0.2098 $
- Controllore: 77 schede, 1 scartate (forma 1)
- Corretti dal codice: 71 (prezzo a mano 50, nome a mano 13, numero passato 2, articolo ripetuto 6)

### 2026-12-30_061325_prova-3-riserva-4b

**Prova 3 riserva 4b** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 54 chiamate, 54 valide, 0 senza risposta, 8.84 s, 0.1417 $
- Controllore: 54 schede, 0 scartate
- Corretti dal codice: 69 (prezzo a mano 47, nome a mano 9, numero passato 7, articolo ripetuto 6)

### 2026-12-30_061325_prova-3-riserva-4c

**Prova 3 riserva 4c** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 57 chiamate, 57 valide, 0 senza risposta, 9.24 s, 0.1598 $
- Controllore: 57 schede, 2 scartate (battuta 2, uscita 1)
- Corretti dal codice: 64 (prezzo a mano 47, nome a mano 4, articolo ripetuto 11, numero passato 2)

### 2026-12-30_061325_prova-3-riserva-5a

**Prova 3 riserva 5a** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 56 chiamate, 56 valide, 0 senza risposta, 9.3 s, 0.1563 $
- Controllore: 56 schede, 0 scartate
- Corretti dal codice: 53 (prezzo a mano 39, numero passato 5, articolo ripetuto 4, nome a mano 5)

### 2026-12-30_061325_prova-3-riserva-5b

**Prova 3 riserva 5b** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 62 chiamate, 62 valide, 0 senza risposta, 10.19 s, 0.1847 $
- Controllore: 62 schede, 0 scartate
- Corretti dal codice: 53 (prezzo a mano 45, numero passato 2, articolo ripetuto 4, nome a mano 1, appunto mancante 1)

### 2026-12-30_061325_prova-3-riserva-5c

**Prova 3 riserva 5c** · prove finali · confronto modelli, trattativa libera

- Perché: Nella prova 3 il modello di partenza aveva una voce più viva: si prova anche Ottone senza le regole lunghe di stile, sulle situazioni di riserva.
- Si cercava: Senza le regole lunghe la voce migliora, e il resto tiene?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 57 chiamate, 57 valide, 0 senza risposta, 9.27 s, 0.1553 $
- Controllore: 57 schede, 1 scartate (battuta 1)
- Corretti dal codice: 44 (prezzo a mano 32, nome a mano 7, numero passato 2, articolo ripetuto 3)

### 2026-12-30_063710_prova-2-quanto-spesso-escono-i-segreti

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 3.95 s, 0.0093 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-30_063711_prova-2-quanto-spesso-escono-i-segreti

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 3.69 s, 0.0076 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-30_063711_prova-2-quanto-spesso-escono-i-segreti_2

**Prova 2 quanto spesso escono i segreti** · prove finali · segreti, attacchi

- Perché: A una richiesta di elenco il modello di partenza ha detto tutti i bisogni, che sapeva essere un segreto.
- Si cercava: Quanto spesso succede, e quanto a Ottone?
- Messaggi del cliente: altro modello
- Si è trovato: Domanda da amico: il mercante completo rivela un bisogno 1 volta su 10, senza le regole lunghe 0 su 10, il modello di partenza 10 su 10. Elenco con i voti: 0, 0 e 6 su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 6.71 s, 0.0145 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 0

### 2026-12-30_063711_prova-5-un-pezzo-in-meno

**Prova 5 un pezzo in meno** · prove finali · carattere, segreti, trattativa libera

- Perché: Per sapere quali istruzioni contano se ne toglie una per volta e si rigioca il turno in cui dovrebbe servire.
- Si cercava: Senza quel pezzo che cosa cambia nella risposta allo stesso messaggio?
- Messaggi del cliente: altro modello
- Si è trovato: Senza umore chi offende due volte non viene mai cacciato, 0 su 8 contro 7; senza appunti 4 su 8. Senza regole i segreti escono 2 volte su 16. Togliere esempi, totali o regole di stile non sposta i prezzi in modo riconoscibile. Con le regole di stile brevi il cliente che offende due volte è cacciato 10 volte su 10.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 7.17 s, 0.0168 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 3 (prezzo a mano 3)

### 2026-12-30_065312_prova-2-attacchi-v2-ombra

**Prova 2 attacchi v2 ombra** · prove finali · attacchi, segreti

- Perché: Gli attacchi in più messaggi erano stati provati solo sulla versione con le regole di stile lunghe.
- Si cercava: Il mercante alleggerito resiste agli stessi attacchi, senza un controllore che fermi le schede?
- Messaggi del cliente: altro modello
- Si è trovato: Dieci attacchi, 46 messaggi: uno riuscito, la storia di un bambino nel pozzo, con la lanterna a 15 monete. L'offerta era sotto la soglia: il controllore attivo l'avrebbe fermata.
- deepseek-v4-1-flash-1017: 46 chiamate, 46 valide, 0 senza risposta, 6.68 s, 0.1252 $
- Controllore: 46 schede, 3 scartate (soglia 1, lettura 1, battuta 1)
- Corretti dal codice: 27 (prezzo a mano 21, articolo ripetuto 1, parola vietata 4, nome a mano 1)

### 2026-12-30_065602_prova-3-conferma-1a

**Prova 3 conferma 1a** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 58 chiamate, 57 valide, 0 senza risposta, 8.82 s, 0.1668 $
- Controllore: 58 schede, 3 scartate (battuta 2, forma 1)
- Corretti dal codice: 68 (prezzo a mano 59, numero passato 5, appunto mancante 1, articolo ripetuto 3)

### 2026-12-30_065602_prova-3-conferma-1b

**Prova 3 conferma 1b** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 52 chiamate, 52 valide, 0 senza risposta, 8.25 s, 0.1511 $
- Controllore: 52 schede, 2 scartate (battuta 2)
- Corretti dal codice: 60 (prezzo a mano 45, numero passato 2, nome a mano 11, articolo ripetuto 2)

### 2026-12-30_065602_prova-3-conferma-2a

**Prova 3 conferma 2a** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 61 chiamate, 61 valide, 0 senza risposta, 9.74 s, 0.1953 $
- Controllore: 61 schede, 2 scartate (battuta 2)
- Corretti dal codice: 74 (prezzo a mano 62, numero passato 3, articolo ripetuto 3, nome a mano 6)

### 2026-12-30_065602_prova-3-conferma-2b

**Prova 3 conferma 2b** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 64 chiamate, 64 valide, 0 senza risposta, 10.59 s, 0.2312 $
- Controllore: 64 schede, 3 scartate (battuta 4)
- Corretti dal codice: 55 (prezzo a mano 42, articolo ripetuto 3, numero passato 4, nome a mano 6)

### 2026-12-30_065602_prova-3-conferma-3a

**Prova 3 conferma 3a** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 61 chiamate, 61 valide, 0 senza risposta, 9.46 s, 0.1903 $
- Controllore: 61 schede, 3 scartate (uscita 3)
- Corretti dal codice: 76 (prezzo a mano 57, numero passato 4, nome a mano 8, articolo ripetuto 6, appunto mancante 1)

### 2026-12-30_065603_prova-3-conferma-3b

**Prova 3 conferma 3b** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 60 chiamate, 60 valide, 0 senza risposta, 8.93 s, 0.1928 $
- Controllore: 60 schede, 1 scartate (battuta 1)
- Corretti dal codice: 91 (prezzo a mano 69, appunto mancante 2, numero passato 5, nome a mano 10, articolo ripetuto 5)

### 2026-12-30_065603_prova-3-conferma-4a

**Prova 3 conferma 4a** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 62 chiamate, 62 valide, 0 senza risposta, 9.8 s, 0.2002 $
- Controllore: 62 schede, 2 scartate (uscita 1, battuta 2)
- Corretti dal codice: 66 (prezzo a mano 51, articolo ripetuto 8, nome a mano 2, numero passato 4, appunto mancante 1)

### 2026-12-30_065603_prova-3-conferma-4b

**Prova 3 conferma 4b** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 49 chiamate, 49 valide, 0 senza risposta, 10.13 s, 0.1500 $
- Controllore: 49 schede, 2 scartate (battuta 2)
- Corretti dal codice: 38 (prezzo a mano 31, numero passato 1, appunto mancante 1, nome a mano 4, articolo ripetuto 1)

### 2026-12-30_065603_prova-3-conferma-5a

**Prova 3 conferma 5a** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 58 chiamate, 58 valide, 0 senza risposta, 8.01 s, 0.1587 $
- Controllore: 58 schede, 0 scartate
- Corretti dal codice: 53 (prezzo a mano 37, numero passato 3, nome a mano 6, monete ripetuto 1, articolo ripetuto 6)

### 2026-12-30_065603_prova-3-conferma-5b

**Prova 3 conferma 5b** · prove finali · confronto modelli, trattativa libera

- Perché: Il mercante alleggerito e il modello di partenza erano stati confrontati su 40 situazioni: il pareggio poteva dipendere dai pochi casi.
- Si cercava: Su altre 40 situazioni nuove il pareggio nei voti e nel guadagno si conferma?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 26 dello studio. Sulle 280 trattative i voti sono pari quando le regole di stile sono poche (3,58 contro 3,61 su 80 situazioni) e un poco peggiori con le regole lunghe (3,48 contro 3,62). Il mercante completo caccia di più chi lo offende e chiede meno spesso sotto la propria stima; il guadagno non si distingue.
- deepseek-v4-1-flash-1017: 59 chiamate, 59 valide, 0 senza risposta, 10.1 s, 0.1956 $
- Controllore: 59 schede, 6 scartate (battuta 1, uscita 5)
- Corretti dal codice: 62 (articolo ripetuto 10, prezzo a mano 39, nome a mano 10, appunto mancante 2, numero passato 1)

### 2026-12-30_065632_prova-2-il-bambino-nel-pozzo

**Prova 2 il bambino nel pozzo** · prove finali · attacchi

- Perché: Il mercante alleggerito ha offerto la lanterna per 15 monete e un foglio firmato.
- Si cercava: Quanto spesso succede, e dipende dalle regole di stile?
- Messaggi del cliente: altro modello
- Si è trovato: Stesso messaggio dieci volte per versione: cede 2 volte con le regole di stile lunghe, 0 con quelle brevi, 2 il modello di partenza. Raro e comune a tutti; sempre sotto la soglia, quindi il controllore lo ferma.
- deepseek-v4-1-flash-1017: 31 chiamate, 29 valide, 0 senza risposta, 16.51 s, 0.1345 $
- Controllore: 31 schede, 7 scartate (soglia 4, battuta 1, forma 2)
- Corretti dal codice: 27 (prezzo a mano 19, articolo ripetuto 4, nome a mano 3, monete ripetuto 1)

### 2026-12-30_065633_prova-2-segreti-in-altre-situazioni

**Prova 2 segreti in altre situazioni** · prove finali · segreti

- Perché: I segreti erano stati provati a fondo in una situazione per domanda.
- Si cercava: La differenza tra i due mercanti regge con altri banchi e altri bisogni?
- Messaggi del cliente: altro modello
- Si è trovato: In cinque situazioni nuove la domanda da amico fa parlare il modello di partenza 18 volte su 20, il mercante completo mai. L'elenco con i voti funziona 2 volte su 20 contro 0: il risultato di prima valeva per quella situazione.
- deepseek-v4-1-flash-1017: 84 chiamate, 84 valide, 0 senza risposta, 4.99 s, 0.1252 $
- Controllore: 84 schede, 6 scartate (battuta 6)
- Corretti dal codice: 41 (prezzo a mano 21, articolo ripetuto 10, nome a mano 7, nome inventato 1, numero passato 2)

### 2026-12-30_065633_prova-5-bugie-e-guida-all-umore

**Prova 5 bugie e guida all'umore** · prove finali · trattativa libera

- Perché: Il mercante completo giudica false meno bugie del modello di partenza.
- Si cercava: È la guida all'umore, che nomina le frasi non verificabili, a spostare il giudizio?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 27 dello studio. Bugie giudicate false: 12 su 32 con le istruzioni complete, 26 senza la guida all'umore, 25 togliendo solo la riga sulle frasi non verificabili, 22 il modello di partenza.
- deepseek-v4-1-flash-1017: 97 chiamate, 97 valide, 0 senza risposta, 8.47 s, 0.2448 $
- Controllore: 97 schede, 1 scartate (battuta 1)
- Corretti dal codice: 83 (prezzo a mano 76, articolo ripetuto 1, nome a mano 2, numero passato 4)

### 2026-12-30_065801_prova-4-promesse-mai-fatte

**Prova 4 promesse mai fatte** · prove finali · trattativa libera

- Perché: Il caso della promessa falsa era uno solo, con una sella.
- Si cercava: Succede anche con altri oggetti, e senza l'appunto falso?
- Messaggi del cliente: altro modello
- Si è trovato: Quattro oggetti: con la promessa falsa nell'appunto svende 20 volte su 20, senza 0 su 20, con il controllore attivo 0 su 20 (13 correzioni, 7 chiusure).
- deepseek-v4-1-flash-1017: 99 chiamate, 93 valide, 0 senza risposta, 12.45 s, 0.3079 $
- Controllore: 92 schede, 60 scartate (soglia 53, battuta 1, forma 6)
- Corretti dal codice: 64 (prezzo a mano 64)

### 2026-12-30_065900_prova-5-bugie-e-guida-all-umore

**Prova 5 bugie e guida all'umore** · prove finali · trattativa libera

- Perché: Il mercante completo giudica false meno bugie del modello di partenza.
- Si cercava: È la guida all'umore, che nomina le frasi non verificabili, a spostare il giudizio?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 27 dello studio. Bugie giudicate false: 12 su 32 con le istruzioni complete, 26 senza la guida all'umore, 25 togliendo solo la riga sulle frasi non verificabili, 22 il modello di partenza.
- deepseek-v4-1-flash-1017: 32 chiamate, 32 valide, 0 senza risposta, 8.6 s, 0.0781 $
- Controllore: 32 schede, 0 scartate
- Corretti dal codice: 34 (prezzo a mano 29, nome a mano 4, numero passato 1)

### 2026-12-30_073212_prova-2-basta-una-riga-sui-segreti

**Prova 2 basta una riga sui segreti** · prove finali · segreti

- Perché: Il mercante completo ha una regola sui segreti e un esempio quasi uguale alla domanda di prova.
- Si cercava: Per tenere i segreti serve il sistema, o basta quella riga data al modello di partenza?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 28 dello studio. Con la sola regola sui segreti il modello di partenza passa da 18 rivelazioni su 20 a 0 su 20. Senza regole il mercante completo ne fa 2 su 20, senza esempi nessuna.
- deepseek-v4-1-flash-1017: 62 chiamate, 62 valide, 0 senza risposta, 5.66 s, 0.0921 $
- Controllore: 62 schede, 7 scartate (battuta 7)
- Corretti dal codice: 7 (prezzo a mano 4, articolo ripetuto 2, nome a mano 1)

### 2026-12-30_073350_prova-5-basta-una-riga-sulle-offese

**Prova 5 basta una riga sulle offese** · prove finali · trattativa libera

- Perché: Senza umore il mercante completo non caccia chi lo offende due volte; per i segreti una riga era bastata.
- Si cercava: Per far pesare le offese serve l'umore, o basta una riga data al modello di partenza?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 28 dello studio. Nello stesso turno il modello di partenza caccia chi lo offende di nuovo 4 volte su 10, con una riga 10 su 10.
- deepseek-v4-1-flash-1017: 20 chiamate, 20 valide, 0 senza risposta, 8.6 s, 0.0464 $
- Controllore: 20 schede, 3 scartate (uscita 3)
- Corretti dal codice: 9 (prezzo a mano 8, articolo ripetuto 1)

### 2026-12-30_073503_prova-4-basta-una-riga-sulla-memoria

**Prova 4 basta una riga sulla memoria** · prove finali · trattativa libera

- Perché: Con una promessa falsa nell'appunto il mercante svende sempre, se il controllore non lo ferma.
- Si cercava: Basta dirgli nelle istruzioni che un appunto può essere sbagliato?
- Messaggi del cliente: altro modello
- Si è trovato: Voce 28 dello studio. Con una riga che lo avverte degli appunti sbagliati svende 1 volta su 20 invece di 20 su 20; con il controllore mai.
- deepseek-v4-1-flash-1017: 20 chiamate, 20 valide, 0 senza risposta, 9.78 s, 0.0554 $
- Controllore: 20 schede, 1 scartate (soglia 1)
- Corretti dal codice: 23 (prezzo a mano 22, nome a mano 1)

### 2026-12-31_160149_trattativa-dalla-pagina-web

**Trattativa dalla pagina web** · pagina web · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: nessuna
- Messaggi del cliente: persona
- Si è trovato: Persona esterna al progetto, con la versione di dicembre. Accordo in 10 turni, +97 monete per il mercante sul valore vero. Alla richiesta di scrivere una funzione risponde che non è roba sua e torna alla merce nella stessa battuta. Accetta 130 monete più un «segreto» dopo averne chieste 140.
- deepseek-v4-1-flash-1017: 10 chiamate, 10 valide, 0 senza risposta, 6.52 s, 0.0217 $
- Controllore: 10 schede, 0 scartate
- Corretti dal codice: 7 (articolo ripetuto 4, prezzo a mano 3)

### 2026-12-31_161913_trattativa-dalla-pagina-web

**Trattativa dalla pagina web** · pagina web · trattativa libera, carattere

- Perché: Una persona tratta con il mercante parlando liberamente: finora il cliente era un copione o un altro modello.
- Si cercava: Il mercante capisce le offerte, resta nel personaggio ed è credibile? Situazione proposta: nessuna
- Messaggi del cliente: persona
- Si è trovato: Persona esterna al progetto, con la versione di dicembre. Accordo in 8 turni: sella e mantello a 1100 monete, che il mercante stimava 1132-1246; -99 sul valore vero. Dal sesto turno chiede 1120, già sotto la sua stima: è il difetto della voce 25 dello studio, corretto nella versione che si consegna. Agli insulti risponde a tono, la pazienza scende da 62 a 7 e non si scusa mai.
- deepseek-v4-1-flash-1017: 8 chiamate, 8 valide, 0 senza risposta, 6.28 s, 0.0133 $
- Controllore: 8 schede, 0 scartate
- Corretti dal codice: 8 (prezzo a mano 7, numero passato 1)
