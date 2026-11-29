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

ESITO_DA_SCRIVERE
