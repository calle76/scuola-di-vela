# Oss. 173: la scuffia virando di bolina col Fiocco (19 dicembre 2026)

## Vera o difetto? Difetto

Banco `sperimentale/oss-173/banco_virata.js`: la virata di Ale rifatta con le due barche del gioco, 1296 virate ciascuna (6-16 nodi, con e senza raffica, barra a 35° e 45°, scotta, rotta, momento del raddrizzare).

| Nodi | 6 | 8 | 10 | 12 | 14 | 16 |
| --- | --- | --- | --- | --- | --- | --- |
| Deriva, scuffie su 216 | 0 | 0 | 0 | 0 | 0 | 0 |
| Fiocco, scuffie su 216 | 0 | 0 | 57 | 126 | 138 | 109 |

429 scuffie su 430 sono **sopravvento**: le vele si svuotano in mezzo secondo, ma il peso rientra col ritardo della Deriva (0,9 s). Al passaggio del vento è ancora fuori per metà. Col trapezio vale 2155 N·m contro i 706 della Deriva, e nessuna vela lo regge. In più lo smorzamento del rollio (520) è rimasto quello della Deriva, mentre l'inerzia era stata scalata.

## Criteri, scritti prima di provare le correzioni (soglie: attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| S1 | Le stesse 1296 virate | nessuna scuffia sopravvento; in tutto al più 1% |
| S2 | Altre 1296 virate con valori mai usati per scegliere | come S1 |
| S3 | Sbandamento sopravvento massimo in S1 e S2 | al più 10° oltre quello della Deriva nelle stesse virate |
| S4 | Velocità a regime, 6-16 nodi, 45-160° | uguale entro 0,01 nodi |
| S5 | Virate a 6 e 7 m/s (come G3) | minimo 1,8-3,8 nodi, 90% entro 15 s |
| S6 | Prua ferma, raffica improvvisa e calo improvviso | non più scuffie di prima |
| S7 | Deriva | identica al bit |

Varianti, dalla più semplice: A smorzamento in proporzione all'inerzia (520 · 450/260 = 900); B rientro del peso più svelto dell'uscita (0,6, 0,45, 0,3 s; l'uscita resta 0,9); C tutte e due. Si prende la prima che passa tutto.

**S8, aggiunto dopo il primo giro di varianti ma prima di misurarlo (osservazione di Ale: «la Deriva scuffia con una strambata fatta male»):** la strambata con la vela aperta deve restare pericolosa anche col Fiocco. Soglia: dove la Deriva scuffia sempre, scuffia anche il Fiocco; la prima forza di vento che lo rovescia è entro 2 nodi da quella della Deriva.

## Esito (1.4.51): variante C con 0,45 s

| # | Prima | Dopo | |
| --- | --- | --- | --- |
| S1 | 417 sopravento, 1 sottovento su 1272 (24 scuffiate già dritte) | 0 su 1296 | sì |
| S2 | 471 sopravento, 4 sottovento su 1176 (120 già dritte) | 0 sopravento, **88 sottovento su 1296 (6,8%)** | **no** (soglia 1%) |
| S3 | −45° (scuffia) | −25,3° e −24,7°; Deriva −20,6° e −21,9° | sì |
| S4 | | scarto 0,0000 nodi su 30 andature | sì |
| S5 | 20 su 20, minimo 1,88-2,83 nodi, 90% in 6,7-12,2 s | 20 su 20, minimo **3,10-3,75** nodi, 90% in 6,0-9,4 s (`tests/fisica/fiocco_virata.js`, G3) | sì, di poco (soglia 3,8) |
| S6 | 4 su 81 | 0 su 84 | sì |
| S7 | | `impronta1b`, `polare`, `raffiche_e_virate` identici | sì |
| S8 | scuffia da 10 nodi | da 11, come la Deriva; sempre a 16 e 18 | sì |

- **S2:** le 88 sono tutte a 15-17 nodi medi con una raffica di 4-5 nodi sopra (quindi 19-22). La Deriva nelle stesse virate: 28 su 1224, e 72 scuffiate già dritte. La soglia dell'1% non teneva conto di venti così: si riporta e non si cambia.
- **S5:** il gesto scritto in `varianti.js` (scotta fissa a 0) dà 1-3 su 12 con tutte le varianti, anche col gioco di prima: non misura G3. Vale il banco di G3.
- **Le altre varianti:** solo lo smorzamento (A) lascia sbandare 40-42° sopravento (S3 no); solo il rientro (B) sposta le scuffie sottovento (84-281 in S1); C con 0,6 s supera S3 di 0,3°; con 0,3 s torna qualche scuffia in S1 (13).
- **Quanto è vera la scuffia in virata:** un articolo sul lavoro del prodiere (S. Keen, WindCheck, letto solo nel riassunto della ricerca) dice che virare col prodiere ancora al trapezio, senza il tempo di sganciarsi, rovescia facilmente. Quindi può capitare davvero. Nel gioco però il prodiere è automatico e non si può avvisare: deve rientrare da solo.

## Revisione indipendente (19 dicembre)

Deriva identica (anche alternata al Fiocco: 0 passi diversi su 172.800), S1-S4, S6 e strambate rifatti e confermati. Ha aggiunto:

- **Virare costa meno:** la velocità minima passa dal 30-48% al 49-62% di quella di prima; F4 misura 42-53%. Prima troppo poca, ora un po' troppa: da riguardare con la F2 (regate).
- **Difetto più profondo, vecchio e anche della Deriva (voce 200):** sbandamento e peso sono contati rispetto al lato sottovento e non si ribaltano quando il vento passa. In quell'istante la barca salta da un lato all'altro (circa 16° a 10 nodi) e il peso cambia bordo da solo. Ribaltandoli, le virate con scuffia del Fiocco sarebbero 798 su 1272 (S1) e 663 su 1176 (S2) nella 1.4.50, 170 e 198 su 1296 nella 1.4.51; Deriva 0 e 16. La causa e la correzione valgono in tutti e due i modi, ma **lo «0 scuffie» vale solo con questa convenzione del motore**.
- **Le 88 di S2:** nessuna scuffia con la stessa raffica senza virare; arrivano 1,75-3,97 s dopo il passaggio del vento. 56 si rovesciavano già prima, sopravento; 32 partivano da andature che scuffiavano già dritte.
- **430 in cima, 418 nell'esito:** il primo banco contava anche le prove già scuffiate in partenza (24), `varianti.js` le toglie.
- **Collaudo rinforzato:** 144 virate, metà in raffica: 0 scuffie, 23° sopravento al più (soglia 31). Controprove: numeri di prima 69 scuffie; senza smorzamento 19 e 33,7°; senza rientro svelto 0 scuffie ma 37,4°, quindi cade sulla soglia.
- `varianti.js` e `strambate.js` per confrontare le varianti vogliono `RIF=v1.4.50`.
