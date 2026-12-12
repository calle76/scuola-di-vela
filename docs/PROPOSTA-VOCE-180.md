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

**Parte 1 (12 dic, giri 48976411762, 48976421498, 48976429280, 48976436511; gioco 1.4.30; nessun errore della pagina).** Il conto vecchio rifatto dà **esattamente** i numeri di allora (277 → 315, 887 → 906, 285 e 282): lo strumento nuovo è identico al vecchio fino all'arrivo del pilota. Controprova: 2 regate su 2 con `dnfVeri` = `dietro` (3 e 2); su un seme della 176 (9001) il metro ha visto un rivale davvero fuori tempo, quindi lo zero sotto non è un metro cieco.

| Voce | Criterio | Conto vecchio (dietro al pilota) | **Rivali davvero fuori dalla finestra** | Verdetto col conto giusto |
| --- | --- | --- | --- | --- |
| 176 A | A3 ≤ +5% | 277 → 315 (+13,7%) | **0 → 0** (300 + 300 regate) | **passa** (allora: non passa) |
| giornate | G3 ≤ +5% | 887 → 906 (con giornate) | **0 → 0** (900 + 900) | passa (come allora) |
| 179 | L2 ≤ +10% | guardia 285 → 361, conferma 282 → 346 (col lato della 1.4.30) | **0 e 0 → 0 e 0** | passa (come allora) |
| 92 | C4 non in aumento | 507 → 514, 466 → 470 | non rimisurato: la patch è della 1.3.81 | **il metro di allora era il conto vecchio** (`misura_r100.py` si ferma all'arrivo del pilota): il «non passa» non era una misura dei non arrivati |
| 114 boe | BZ8, CR5 | — | — | non cambia: bocciate da BZ1 e BZ7 |

**Cosa dice:** nel gioco di oggi un rivale fuori dalla finestra d'arrivo è rarissimo (0 su 3600 regate con 3 rivali ciascuna). Il «non arrivati» dei criteri W3, A3, G3, L2, C4 misurava in realtà quanti rivali stanno **dietro al pilota dei collaudi**, cioè quanto il pilota va forte rispetto ai rivali: un numero che cambia appena la regata cambia. Due verdetti erano sbagliati: la 178 (già corretta, entrata nella 1.4.30) e la **176 A**, che col conto giusto passa A3; gli altri criteri della 176 A erano passati (A2 3 contro 4 contatti, cioè il problema quasi non c'è). La **92** va rifatta sul gioco di oggi se Ale vuole riprenderla.

**Regola nuova** (in `METODO.md`): «non arrivati» si misura solo con `chiusa.py` (o chiudendo la regata con `torChiudi`); il conto dei rivali dietro al pilota, se serve, si chiama così.

**Altre misure col conto vecchio (12 dic):** riletti gli esiti di `misura_manovre`, `misura_giuria`, `misura_boe`, `misura_r16`/`misura_r17`, `misura_bolina_coppie`, `misura_114`, `misura_boe_114` (proposte 114 boe e partenza, 138, regola 17, avversari di bolina, marcatura, 105, regola 18 B). In nessuna il «non arrivati» ha deciso un «non entra»: dove c'era una soglia è passata o la proposta è stata fermata da altri criteri. Gli unici verdetti decisi dal conto vecchio erano W3 (178), A3 (176 A) e C4 (92), già rifatti.
