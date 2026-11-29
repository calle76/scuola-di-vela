# Voce 124 — un controllo mirato per la regola 43.1(a)

**Tempo che merita:** un'ora. **Via di Ale:** 29 nov sera. Gioco invariato.

Il mutante m03 della voce 115 (giuria della 43.1(a) spenta) lo vedevano solo i confronti al bit, che vedono qualunque cambio e non dicono cosa è rotto.
**Controllo nuovo:** `tests/collaudo_431a.py`, nel giro veloce. Usa le scene G2 del banco delle precedenze (`tests/banco_precedenze.py --tappa 2 --fam G2`,
filtro `--fam` nuovo): tu mure a sinistra non cedi, il rivale mure a dritta scansa all'ultimo; la colpa va a te per la 10.

## Criteri (scritti prima di misurare; soglie nostre)

| # | Criterio | Soglia |
| --- | --- | --- |
| Q1 | Contatti nelle scene G2 dei semi 1-180 (30 scene), primo secondo escluso | almeno 10, se no la misura non vale |
| Q2 | Colpa a te per la 10 | almeno 9 su 10 |
| Q3 | Mutante `sperimentale/mutanti/m03-431a-spenta.patch` | il collaudo diventa rosso in Chromium e Firefox |
| Q4 | Tempo | sotto i 3 minuti per browser |

## Esito

ESITO_DA_SCRIVERE
