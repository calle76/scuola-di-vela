# Voci 122 e 108 — misure della fermata 2 (29-30 nov 2026)

Proposta e criteri: `docs/PROPOSTA-VOCE-122-108.md`. Patch: `ab.patch` (A+B), `solo-a.patch`, `solo-b.patch`. Lettore: `leggi.py`. Caso di Ale: `riproduci122.py`.

## Regate intere (giro «Misura», `sperimentale/voce-106/misura_separazione.py --conf m4 --lungo`, semi 5301-5600, 900 regate, Chromium, nessun errore)

Giri 46310931810 (A+B), 46317303616 (solo A), 46317306927 (solo B).

| | gioco 1.3.87 | solo A | solo B | A+B | soglia |
| --- | --- | --- | --- | --- | --- |
| S2 incollate prima del via | 145 su 603 | 50 | 153 | 52 su 604 | al massimo 15: **NO** |
| S3 distacco di 0,5 m, 90% | 16,8 s | 5,7 s | 16,8 s | 5,9 s | 8 s: sì |
| S4 contatti | 1008 | 1032 | 1058 (+5,0%) | 1054 (+4,6%) | +10%: sì |
| S4 colpa del pilota | 301 | 319 | 313 (+4,0%) | 328 (+9,0%) | +10%: sì |
| S5 due contatti a meno di 10 s, stessa regola e colpa | 1 | 3 | 7 | 6 | al massimo 4: **NO** |
| S10 rivale in colpa che tocca una terza barca entro 10 s | 43 | 52 | 43 | 54 | non di più: **NO** |
| fuori linea alla partenza (non era un criterio) | 433 | 509 | 433 | 509 | — |

- S2: delle 52 coppie rimaste, 45 hanno la colpa del pilota (il «giocatore», che la parte A non guida per scelta); fra rivali o con un rivale in colpa da 103 a 7. Semi di guardia 5301-5450: 78 -> 24; conferma 5451-5600: 67 -> 28.
- S5: i 6 casi sono ritocchi 4,0-8,9 s dopo un distacco vero, quello che la B conta apposta; in 4 il rivale in colpa torna a toccare pur staccandosi.
- S10 e fuori linea vengono dalla parte A (con la sola B restano 43 e 433).

## Altre misure

- S9 invarianti (46310934959, semi 21-220, 400 regate, A+B): 0 righe; contatti 686 -> 704.
- S8 Scuola (12 regate, PC): Chromium contatti 27 -> 28, colpa al pilota 6 -> 9, arrivo mediano del pilota 169,0 -> 174,2 s; Firefox 29 -> 25, 6 -> 9, 175,5 -> 171,5 s. Soglia (contatti non di più, arrivi entro 1 s): **NO** in Chromium.
- S1 caso di Ale (oss. 157): ripassando il file in `contacts()` M3 e M4 diventano contatti nuovi; M1 e M2 non si rifanno (nel file il ritocco di M1 non ha scafi sovrapposti, il contatto di M2 a -2:26 non compare). Con il lettore delle regate (S11) tutti e quattro i M risultano contatti nuovi (M1 «forse solo sfiorato», a 5 cm).
- S11 regate vere (`tests/leggi_regate.py --dettaglio`, 86 regate): 20 tocchi senza contatto diventerebbero contatti nuovi (11 col giocatore, 9 fra rivali); circa metà hanno distacchi oltre 2 m (regate di prima della 1.3.85).
- S6 (banco F7) e S7 (banco delle precedenze): non lanciati.

## Decisione e chiusura (30 nov)

Ale: «metti B nel gioco». **1.3.88 con la sola B** (`V122 = true`, `V108 = false`). Giro mirato 46352056527 (Chromium e Firefox): verdi tutti i collaudi dei contatti; rossi solo i confronti al bit, che cambiano apposta (Coach 2604-0 e 2604-1: una penalità in più per un contatto nuovo); riferimenti portati alla v1.3.88. Ale: la Scuola passa in secondo piano, S8 non ferma più. La parte A resta da rifare (voce 108).

