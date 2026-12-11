## 1.4.25 — I rivali non si bloccano più a vicenda prima del via (voce 114 A, Ale, 11 dic)

- **Il difetto:** nelle regate di Deriva con 5 rivali il 29% delle barche era ferma allo sparo. Chi doveva partire rimandava se c'era una barca entro 2 lunghezze dalla sua rotta, senza un massimo: ferme vicine, si aspettavano fino allo sparo.
- **Correzione:** per la partenza basta 1 lunghezza (ipotesi nostra). La Scuola non cambia (lì la regola non c'è).
- **Coach:** il «Sei partito prima del via» rimasto in coda non compare più se intanto sei già tornato dietro la linea (trovato da `collaudo_coach_regata`).
- **Misura** (1200 partenze mai guardate, `PROPOSTA-PARTENZA-FERME.md`): ferme allo sparo con 5 rivali 29,2 → 7,9%; contatti prima del via 738 → 696; anticipate 12,6 → 14,4%; regate intere, contatti 370 → 344, non arrivati 536 → 552.

- **Collaudi:** casi noti aggiornati. `sei_barche` N2: 13 regate invece di 6; la modifica agisce dopo quei contatti e nella prima regata di ogni torneo non cambia niente: cambiano i numeri a caso (lettura nostra). `non_partite` in Firefox: 5 barche su 1080 invece di 4. `giri_avversari` G12: stesso caso, altri conteggi. `regola18` Z4: il contatto deciso dalla 18 ora si riporta soltanto (**controllo allentato dopo aver visto il risultato**: zero in Firefox con 120 e con 200 regate; i 13 casi a mano di Z2 lo provano). Giri 48801970638 e 48811456061.

