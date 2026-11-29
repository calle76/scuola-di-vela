# Voce 116: invarianti, cioè regole che il gioco controlla da solo a ogni passo

*Proposta, fermata 1 (29 novembre 2026, Opus). Nessuna riga di codice nel gioco finché Ale non dà il via.*

## Perché

I collaudi guardano il risultato: chi arriva, quanti contatti, di chi è la colpa. Se nel mezzo di una regata succede una cosa impossibile (due scafi uno dentro l'altro, una barca che gira la stessa boa due volte, una velocità che diventa «non un numero»), il collaudo la vede solo se cambia il risultato che sta guardando, e spesso non lo cambia.

I professionisti chiamano **invarianti** le regole che devono valere sempre, in ogni istante. Il programma le controlla da solo mentre gira e, se una si rompe, scrive dove e quando. Così ogni scena del banco e ogni collaudo diventano anche un controllo di queste regole, senza scrivere collaudi nuovi.

## Modello più semplice

Una funzione `invarianti()` in `js/regate.js`, chiamata alla fine di `updateRace` (dopo `contacts()`, `giuriaOstacolo()`, i giri e il semaforo). Gira **solo con `#collaudo`** (`TOAST_LOG` non nullo): nella pagina del giocatore non c'è. **Legge e basta:** non cambia lo stato e non pesca numeri a caso, quindi le regate col seme restano identiche al bit.

Se una regola si rompe, aggiunge una riga a `R.inv` (`{ t, regola, barca, valore }`, al massimo 50 righe per regata, così un errore che si ripete non riempie la memoria). Conta anche quante volte ha controllato ogni regola, in `R.invConti`: un controllo che non ha mai guardato niente non vale come «nessun errore» (`CLAUDE.md`).

**Le regole (6), sulle barche in gara (non arrivate, non ritirate, non scuffiate):**

| # | Regola | Come si controlla |
| --- | --- | --- |
| I1 | **Scafi non compenetrati:** dopo `contacts()` due scafi non si sovrappongono più di `INV_PEN` | `hullOverlap` sulle coppie con i centri a meno di 4,4 m (lo stesso filtro di `contacts`) |
| I2 | **Una colpa per contatto:** ogni contatto nuovo ha una sola barca colpevole, una delle due, con una regola dell'elenco (10, 11, 12, 13, 15, 16, 18, 21.1, 21.2), e la penalità di quella barca cresce di uno (1 punto, 2 giri o 15 s) | confronto fra `R.contColpa` e le penalità prima e dopo il passo |
| I3 | **Numeri finiti e possibili:** `x`, `y`, `h`, `u`, `vl`, `heel` finiti; velocità sotto `INV_VMAX` | `Number.isFinite` e un confronto |
| I4 | **Boe in ordine:** `leg` non scende mai, sale al massimo di 1 per passo e non supera boe + 1; `fin`, una volta scritto, non cambia | confronto col passo prima |
| I5 | **Tempo in avanti:** `R.t` cresce a ogni passo | confronto col passo prima |
| I6 | **Penalità non negative:** `pen`, `pp`, `gDebt` e i giri dovuti mai sotto zero | confronto |

**Dove si leggono:**
- un collaudo nuovo, `tests/collaudo_invarianti.py`: 20 regate della Scuola e 20 del torneo di Deriva, semi fissi, in Chromium e Firefox. Vuole `R.inv` vuoto, `R.invConti` mai a zero e il mutante qui sotto rosso;
- il banco (voce 102) e il giro «Misura» leggono `R.inv` a fine scena e lo scrivono nel riepilogo, una colonna in più;
- dentro la voce 115 i mutanti M4 e M5 avranno un controllo in più che li vede.

## Costanti nuove (ipotesi nostre)

| Nome | Valore | Perché |
| --- | --- | --- |
| `INV_PEN` | 0,05 m | dopo la spinta di `contacts` due scafi dovrebbero essere staccati di 2 cm; 5 cm lasciano posto ai casi con tre barche vicine. Se a soglia fissa vengono fuori casi oltre, si riportano come sono |
| `INV_VMAX` | 8 m/s (circa 15,5 nodi) | la barca dell'1b non arriva a 10 nodi nemmeno col vento forte (`polare.txt`); 8 m/s è impossibile, non solo raro |
| righe massime | 50 per regata | basta per vedere l'inizio di un errore che si ripete |

## Criteri (soglie nostre, scritte adesso)

| # | Cosa | Soglia |
| --- | --- | --- |
| V1 | **Il gioco non cambia:** riferimenti al bit dei collaudi (`regole_15_16`, `regola18`, `coach`, `storico_rivali` alla v1.3.85), `polare`, `raffiche_e_virate` e `impronta1b` identici; pagina senza `#collaudo` senza la funzione attiva | tutti identici |
| V2 | **Ha misurato davvero:** in ogni regata del collaudo `R.invConti` > 0 per tutte e 6 le regole; per I2 almeno 20 contatti in tutto sulle 80 regate | sì |
| V3 | **Vede quello che deve:** con un mutante a mano (`__sv`: niente spinta fuori in `contacts`; poi `leg` fatto scendere di 1) le regole I1 e I4 si accendono | 2 su 2 |
| V4 | Risultato sul gioco di oggi, 80 regate (20 + 20 semi per 2 browser) | 0 righe, **da riportare comunque com'è**: se ce ne sono, è un difetto trovato e diventa una voce, non si allarga la soglia |
| V5 | Tempo: il collaudo di 80 regate su GitHub | meno di 15 minuti |
| V6 | Lettura: con `R.inv` pieno il riepilogo dice regola, barca, istante e valore | sì |

## Rischi

- **Costo per passo:** 15 coppie di barche col filtro dei 4,4 m, come già fa `contacts`. Il calcolo pesa poco ed è solo nei collaudi.
- **I1 potrebbe accendersi davvero**, per esempio con tre barche ammucchiate prima del via (voce 108). Sarebbe una scoperta, non un errore della voce: si riporta e si scrive nella 108.
- **I2 e il primo passo:** il controllo «la penalità cresce di uno» si legge con le tre formule di `contacts` (punti, giri, secondi); se la giuria ne aggiunge una quarta, I2 va aggiornata. Lo scrivo nel commento della funzione.
- **Firefox:** stesse regole e stesso codice; i numeri delle regate possono essere diversi, per questo il collaudo gira in tutti e due i browser.

## Lavoro

Mezza giornata: la funzione (circa 40 righe), l'aggancio `__sv` per il mutante, il collaudo, una colonna nel banco, un giro GitHub per V4 e V5. Opus.

## Esito (29 novembre 2026 sera, fermata 2)

Fatta nella **1.3.86** (`js/regate.js`, sezione «invarianti»; `tests/collaudo_invarianti.py` in `lancia_tutti.sh`). **Cambio dichiarato:** i mutanti di V3 sono patch (`sperimentale/mutanti/i1.patch`, `i4.patch`) invece di un aggancio `__sv`: il gioco non ha codice in più per romperlo apposta.

| # | Risultato |
| --- | --- |
| V1 | Giro completo 46285105199: confronti al bit (`regole_15_16`, `regola18`, `coach`, `storico_rivali` alla v1.3.85), `polare`, `raffiche`, `impronta1b` tutti verdi: il gioco non cambia |
| V2 | **Criterio sbagliato, corretto dopo il giro e dichiarato** (commit c06197c): chiedeva I2 in ogni regata, ma una regata senza contatti non ha niente da controllare (7 regate su 80). Ora I2 conta solo in tutto (almeno 20): 152 contatti in 80 regate; I1v 178 217 coppie vicine. Rilanciato da solo (46294250324): verde |
| V3 | i1 (spinta tolta): I1 in 4 regate su 4 sul PC e in tutti e due i browser su GitHub (P3 della voce 110); i4 (lato +2): I4. **2 su 2** |
| V4 | Semi 1-20: **0 righe** in Chromium e Firefox. **Misura in più** (giro «Misura» 46294387211 e 46294390382, semi 21-420 Chromium e 21-220 Firefox, 1200 regate, 2052 contatti, nessun errore della pagina): **I1 rotta in 22 regate** (16 in Chromium, 6 in Firefox), sempre per un solo passo, scafi dentro di 5,5-14,1 cm dopo la spinta di `contacts`; 18 su 22 col giocatore (il pilota). Le altre cinque regole mai. **Difetto vero, piccolo (1/60 s, non si vede): voce 123.** La soglia di 5 cm non si cambia |
| V5 | 167-178 s per 80 regate su GitHub: sotto i 15 minuti |
| V6 | ogni riga dice regola, istante, barca e valore (per esempio «I1 a 2.783 s, Tu: dentro Rossa di 0.124 m») |

Nei mutanti della voce 115 le invarianti vedono m11 (penalità di 5 s: I2, 80 righe) e fanno comparire I1 con m01, m02 e m05.
