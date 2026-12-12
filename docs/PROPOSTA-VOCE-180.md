# Voce 180: revisione all'indietro (12 dicembre 2026, Opus; via di Ale del 12 dic)

## Parte 1 — il «non arrivati» delle regate intere

**Il difetto (§27 di `PROPOSTA-VENTO-SUL-CAMPO.md`).** Gli strumenti costruiti sulla corsa di `tests/collaudo_rotta_assoluta.py` fermano la regata all'arrivo del pilota: il loro «non arrivati» conta i rivali **dietro al pilota**, non quelli fuori dalla finestra d'arrivo del gioco (primo arrivato × 1,5, `torChiudi`).

**Strumento unico:** `sperimentale/voce-180/chiusa.py --da STRUMENTO`. Prende la corsa dello strumento vecchio così com'è e, all'arrivo del pilota, chiude la regata come il gioco. Il risultato vecchio resta identico (contatti compresi, presi prima della chiusura); in più `dnfVeri` (rivali davvero fuori dalla finestra) e `dietro` (il conto vecchio). **Controprova:** `--controprova` sposta di 3 km, all'arrivo del pilota, tutti i rivali ancora in acqua: deve dare `dnfVeri` = `dietro`.

**Regola (scritta prima di misurare):** si rifà ogni misura con gli **stessi semi** e la **stessa soglia** di allora, applicata a `dnfVeri` invece che al conto vecchio. Gioco di oggi (1.4.30); le patch vecchie riportate sulla 1.4.30 senza cambiare il codice. Se il verdetto cambia, si scrive qui e si porta ad Ale; il gioco non cambia in questa parte.

| Voce | Criterio di allora | Soglia | Semi | Strumento, patch |
| --- | --- | --- | --- | --- |
| 176 A | A3 non arrivati | ≤ +5% | 177001-177300 | `misura_disimpegno.py`, `voce-180/v176a_1430.patch` |
| giornate (171) | G3 non arrivati | ≤ +5% (gioco con giornate contro senza) | 85001-85900 | `misura_intere.py`, `voce-180/giornate_spente.patch` (patch = senza giornate) |
| 179 | L2 non arrivati, leggere contro 10-12 | ≤ +10% | 9001-9300 guardia, 9301-9600 conferma | `misura_intere_leggero.py` e `misura_intere.py`, nessuna patch |
| 92 | C4 non arrivati | non in aumento | da rileggere | patch da riportare (`voce-99/v99-e-92.patch`) |
| 114 boe | BZ8, CR5 | — | — | non si rifà: le patch sono state bocciate da altri criteri (BZ1, BZ7), il verdetto non può cambiare. Lo strumento `misura_114.py` va corretto prima di riusarlo |

Altri strumenti con lo stesso conto (`misura_manovre.py`, `misura_giuria.py`, `misura_boe.py`, `misura_r16/r17/r100.py`, `misura_bolina_coppie.py`): si guarda, uno per uno, se il loro «non arrivati» ha deciso qualcosa.

## Parte 2 — il revisore sugli esiti entrati

Una decina di esiti che hanno fatto entrare qualcosa nel gioco (prima barca, poi giuria e rivali), ognuno a un revisore a contesto pulito (`REVISORE.md`). Elenco dopo la parte 1.

## Esito
