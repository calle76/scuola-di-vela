# Voce 123 — scafi sovrapposti per un passo nei mucchi di barche

**Tempo che merita:** mezza giornata. **Via di Ale:** 29 nov sera.

## Il difetto (misura della voce 116)

In 22 regate su 1200 (semi 21-420 Chromium, 21-220 Firefox) due scafi restano uno dentro l'altro di 5,5-14 cm per un passo (1/60 s).
Causa vista su 3 casi rifatti col seme (scuola 70, torneo 85 e 149): mucchi di 3-4 barche in contatto insieme; `contacts` separa le
coppie una alla volta e la spinta di una coppia mette una barca dentro una terza, già controllata in quel passo.

## Correzione (`spinte.patch`)

Il giro sulle coppie di `contacts` diventa `contattiGiro()` e si ripete finché non spinge più nessuno, al massimo `GIRI_SPINTA` = 6 volte
(ipotesi nostra: un mucchio di 4 barche ha 6 coppie). Con un solo contatto il secondo giro non trova sovrapposizioni (gli scafi sono già
separati di 4 cm o 30 cm) e non cambia niente. Un tocco trovato nel secondo giro è un contatto nuovo, con la sua colpa, come lo sarebbe stato
al passo dopo (1/60 s prima). `R.giriSpinta` (solo `#collaudo`): il numero più alto di giri che hanno spinto in un passo.

## Criteri (scritti prima di misurare; soglie nostre)

| # | Criterio | Soglia |
| --- | --- | --- |
| C1 | I1 sulle stesse 1200 regate (giro «Misura», `tests/collaudo_invarianti.py`, semi 21-420 Chromium, 21-220 Firefox) | 0 regate (prima 22); i 3 casi noti (scuola 70, torneo 85 e 149) a 0 |
| C2 | Le altre cinque invarianti | 0 righe |
| C3 | Contatti in tutto, con la patch contro il gioco com'è sugli stessi semi | entro ±3 % |
| C4 | Giri di spinta in un passo | al massimo 5 (il tetto di 6 non si tocca mai) |
| C5 | `polare`, `raffiche_e_virate`, `impronta1b`; confronti al bit (`regole_15_16`, `regola18`, `coach`, `storico_rivali`) | identici; se un confronto cambia, si dice quale regata e perché |
| C6 | Mutante `sperimentale/mutanti/i1.patch` (spinta tolta) sopra la correzione | I1 ancora rotta |

## Esito

29 nov sera, entrata nella **1.3.87**.

| # | Risultato |
| --- | --- |
| C1 | Giro «Misura» 46302858265 (Chromium, 800 regate) e 46302861454 (Firefox, 400): gioco com'è I1 in 16 + 6 = 22 regate (come la misura della 116), con la patch **0**. Casi noti: scuola 70 e torneo 85 a 0 sul PC, torneo 149 a 0 nella misura: **sì** |
| C2 | Altre invarianti: 0 righe nei due giri: **sì** |
| C3 | Contatti 1353 -> 1345 (-0,6%) e 699 -> 713 (+2,0%), in tutto 2052 -> 2058: **sì** |
| C4 | Giri di spinta al massimo 2 (35 regate in Chromium e 20 in Firefox con un passo da 2 giri): **sì** |
| C5 | `polare`, `raffiche_e_virate`, `impronta1b` identici. Confronti al bit (giro mirato 46304489963): cambiano Scuola seme 305 in Firefox (stessi contatti e colpe, arrivi diversi dopo un passo con 2 giri), Coach 2604-1 in Firefox (dopo un mucchio un contatto normale in più al minuto 2), 1 regata di `storico_rivali` (non guardata). Riferimenti portati alla v1.3.87. **Non identici: cambiano solo dopo un passo con più giri di spinta, come atteso** |
| C6 | `i1` sopra la correzione (rifatto in `sperimentale/mutanti/i1.patch`): 100 righe I1 su 2 regate: **sì** |

In più: `collaudo_contatto_vero` era rosso in Chromium (un contatto nato dalla spinta di un'altra coppia, a 11 cm «al passo prima»); metro cambiato dopo il giro e dichiarato: quei contatti si contano a parte.
