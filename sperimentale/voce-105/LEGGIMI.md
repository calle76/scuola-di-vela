# Voce 105 (docs/PROPOSTA-VOCE-105.md): misure

`v105.patch` (sopra la 1.3.83): correzioni (A) guida, chi ha la precedenza scansa all'ultimo solo se l'altra non si tiene lontana (regola 14), e (B) giuria, regola 43.1(a) sulla 16; `__sv.v105(A, B, margine)` per le misure, `--v105 A,B,margine` nel banco.

Precisazione dichiarata prima di misurare (29 nov): per la 43.1(a) conta l'**ultimo** campione in cui chi ha la precedenza era ancora sulla sua rotta (la proposta diceva «un istante»): è il momento in cui decide di muoversi, regola 14. Uno scarto cominciato per la (A) si finisce (non si ricontrolla a ogni passo, per non fare zig-zag).

## Gruppo di guardia con `v105.patch` (29 nov; giri 46223410512, 46223413172 margine 0,5; 46223415646, 46223418037 margine 1)

Margine 1 m: K1 130 su 130, K2 12 -> 0, K3 27 -> 27, K4 1, K6 0 su 55; **K5 F5 alla boa 53 -> 75 (+42%), non passa** (regola 11 da 19 a 33: chi ha la precedenza vicino alla boa non scansa più); K7 c2 1 fallito su 228, c4 4 su 207 (nel gioco com'è 4 su 197). Margine 0,5: F5 53 -> 85, K3 27 -> 29. Si sceglie 1 m.
**Cambio dichiarato dopo aver visto la guardia:** `v105-b.patch`, la (A) solo lontano da boa e linea (`lontano98`, 40 m, come la voce 98). Si rifà la guardia con la (A)+(B) e con la sola (B), poi la conferma su semi mai visti.

**Secondo cambio dichiarato (29 nov, da `collaudo_regole_15_16`, caso 16b, non dal banco):** con l'ultimo campione entro G16/2 da h0 si prendeva un istante già dentro l'orzata (la sottovento che orza di 30° verso la sopravento affiancata veniva esonerata). `v105-c.patch`: conta il primo campione della finestra di T15 s, quello della prua h0 con cui si giudica la 16. I giri della guardia con `v105-b.patch` (46225329953, 46225332516, 46225334734) servono solo per la (A) vicino alla boa; la guardia si rifà con `v105-c.patch`.

## Guardia e conferma con `v105-c.patch` (29 nov)

Guardia (46225602641 tappa 1 2001-3000, 46225605155 tappa 2 12401-13600; sola (B): 46225607378): K1 130 su 130, K2 12 -> 3, K3 27 -> 26, K4 1 -> 1, K5 sì (F5 53 -> 57; boa (1) 99 -> 104, (2) 141 -> 132, (3) 24 -> 26, (4) 138 -> 134, girate 395 -> 390), K6 0 su 55, K7 c2 0 su 205, c4 1 su 195: **tutti sì**.
Conferma (46228062219 tappa 1 3001-4000, 46228064684 tappa 2 13601-14800): K1 124 su 124, **K2 15 -> 9: NO**, **K3 37 -> 38: NO**, K4 0, K5 sì (F5 57 -> 58), K6 0 su 55, K7 c2 0 su 203, **c4 2 su 185 (1,1%): NO** (nel gioco com'è 1 su 183).
Regate intere K8 (`misura_r17.py --conf m4 --lungo`, 46228067078 semi 5001-5150, 46228069467 semi 5151-5300; 450 regate ciascuno): contatti +2,0% e +4,8%, colpa del pilota 131 -> 129 e 169 -> 168, coppie dopo il via 34 -> 31 e 28 -> 25, non arrivati 513 -> 511 e 458 -> 474, arrivo mediano +1,0 e -3,0 s: sì.
I 9 contatti con la 16 rimasti nella conferma sono tutti nei primi 3,4 s di scene che partono a 6-15 m (8 c'erano già nel gioco): seme 3271, la Verde cede ma tardi, la Rossa scansa (la (A) glielo lascia fare: la previsione dice che l'altra non passa) e poggia verso di lei; la 16 è giusta. Il difetto è la direzione dello scarto all'ultimo, non la giuria.
**Come scritto nella proposta («se K1 passa e K2 no, (B) da sola e (A) torna in proposta»):** `v105-d.patch`, V105A spenta. Si misura la sola (B) su tappa 1 guardia e conferma, tappa 2 conferma (la guardia è 46225607378) e regate intere.

## Sola (B), `v105-d.patch` (29 nov)

- Banco: tappa 1 guardia 46229843518 (F1 16: 12 -> 4, F1 contatti 27 -> 26), tappa 1 conferma 46229846194 (15 -> 9; **K3 37 -> 38: NO**); tappa 2 guardia 46225607378 (con c, solo (B) accesa: tutto sì), tappa 2 conferma 46231639010 (il giro 46229848347 è da buttare: argomento «--tappa 2» spezzato dal mio comando): K1 124 su 124, K4 0, K5 sì (F5 57 -> 60; boa (1) 82 -> 90, (2) 117 -> 110, (3) 15 -> 14, (4) 133 -> 130, girate 420 -> 412), K6 0 su 55, K7 c2 0 su 175, **c4 2 su 184: NO** (gioco 1 su 183).
- Regate intere K8: 46229850586 (contatti 488 -> 503, +3,1%; pilota 131 -> 129; coppie 34 -> 29; non arrivati 513 -> 520; arrivo +0,4 s) e 46229852684 (483 -> 473; 169 -> 162; 28 -> 29; 458 -> 456; -0,8 s): sì.
- Collaudi sul PC (con c, (A) accesa): `regole_15_16` OK (23 su 23, dopo la correzione di 16b), `semaforo`, `regola17`, `regola18`, `regola21`, `avversari_deriva` OK. **`collaudo_giri` K1 NO** con d: 4 regate su 30 con giri riconosciuti senza volerlo (soglia 3; tutti giri veri), gioco di oggi 1 su 30; su 90 regate (solo per capire, non è il criterio): 5 contro 2, tutti veri.

## Giro completo della 1.3.84 (46240980279)

Rossi: `collaudo_coach` K1 (Firefox, regata 2604-0: una penalità passa dal pilota a un rivale) e `collaudo_storico_rivali` R3 (Chromium e Firefox, 19 regate su 20 identiche): confronti al bit con la 1.3.82; **con la 105 spenta tutti e due verdi sul PC**, quindi li cambia la giuria nuova: riferimento portato alla v1.3.84. `collaudo_coach_regata` P2 (Chromium, 1 commento su 64 col posto sbagliato: «sei 2°» da 3°) e `collaudo_triangolo` T2b (Firefox, distacco stimato 15 regate su 17 entro 3 s, soglia 90%): con la 105 spenta verdi sul PC; sono imprecisioni di quelle stime che una regata diversa fa uscire, non errori della giuria: restano da guardare (voce 105 in DA-FARE). `collaudo_avversari1b` scenario 5 in Firefox (8 su 10) e `collaudo_registrazioni_ricche` H2 in Firefox (una regata senza rinvii): già noti (voce 92; 1.3.83).

