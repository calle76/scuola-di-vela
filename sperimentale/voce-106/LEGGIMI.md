# Voce 106 (docs/PROPOSTA-VOCE-106.md): misure

`v106.patch` (sopra la 1.3.84): un contatto finisce anche dopo `T_NUOVO` s senza che gli scafi si tocchino (prima solo oltre 8 m fra i centri); `v106-t2.patch` e `v106-t5.patch` uguali con `T_NUOVO` 2 e 5 s (per le regate intere, che non hanno l'opzione). `__sv.v106(on, T)`; `R.tocchi` (solo `#collaudo`) per il banco.

- N1 (`riproduci106.py`, scena di Ale del 29/11 09:30 ripassata in `contacts()`): spenta un contatto (-150,45); accesa con 2, 3 e 5 s due (-150,45 e -137,97): **sì**.
- Banco F7 (`tests/banco_tocchi.py`, lettore `tests/banco_leggi106.py`): tutte e due le barche con prua e velocità fisse (con il rivale guidato i ritocchi erano rari), il giocatore sempre sottovento (sopravento lo scarroccio lo portava via), episodi = tocchi a meno di 1 s l'uno dall'altro: scelte dello strumento fatte su 12 semi di prova, prima delle misure.

## Prima guardia (29 nov; banco semi 1-600: 46244366597 spenta, 46244368815 T 2, 46244371371 T 3, 46244373824 T 5; regate 5001-5150: 46244376324 T 2, 46244379092 T 3, 46244382563 T 5)

- Banco: N2 e N3 sì con tutti e tre (T 3: 770 episodi lontani su 770 contati; struscio 150 scene, 0 contatti in più; 587 episodi a meno di 3 s, 0 contati).
- Regate intere (450): contatti 503 -> 625, 585, 555 (+24%, +16%, +10,3%); colpa del pilota 129 -> 176, 159, 150; coppie con due contatti a meno di 10 s 2 -> 88, 52, 14 (soglia 4). **N4 e N5 non passano con nessuno dei tre.** I secondi contatti nuovi arrivano soprattutto dopo 10-25 s (come il caso di Ale, 14 s): il gioco di prima ne perdeva molti.
- **Cambio dichiarato dopo aver visto la guardia (Ale, «ok procedi»):** si provano 8 e 10 s (`v106-t8.patch`, `v106-t10.patch`) sugli stessi semi di guardia, poi la conferma su semi mai visti (banco 601-1200, regate 5151-5300). Con T 10 la N5 (due contatti a meno di 10 s) è quasi vera per costruzione: conta soprattutto la N4.

## Separazione dopo i contatti (29 nov, domanda di Ale sui tempi di reazione; `misura_separazione.py`, giro 46253112961, gioco com'è, semi 5301-5600, 900 regate)

987 contatti. Scafi separati di almeno 0,5 m: mediana 2,3 s; entro 2 s 44%, 3 s 61%, 5 s 77%, 8 s 83%, 10 s 85%; 90% entro 17 s, massimo 44 s. **Ritocchi dopo una separazione vera: 11 in 900 regate** (1,9, 6,0, 12,0, 12,5, 13,1, 22,9 ... s dalla separazione). I 50 contatti in più di T_NUOVO 5 erano quindi quasi tutti barche rimaste incollate (sempre sotto 0,5 m). Le 145 separazioni oltre 10 s sono tutte prima del via (145 su 598 contatti prima del via, 0 su 389 dopo), quasi tutte con le stesse mure: voce 108.
**Cambio di modello dichiarato (Ale, «si»):** il contatto finisce quando gli scafi si separano di almeno `D_STACCO` = 0,5 m (non dopo un tempo): un tocco dopo è un contatto nuovo. 0,5 m è più della spinta del gioco dopo un tocco (0,3 m fra gli scafi). Si rimisura tutto da capo (N1, banco, regate) con N2 riletta così: tocchi dopo una separazione di almeno 0,5 m.
**Ale (29 nov): «mezzo metro è pochissimo nella realtà».** Si provano anche 1 e 2 m (`v106-d1.patch`, `v106-d2.patch`) su banco 1-600 e regate 5001-5150; si sceglie il più grande che conta il caso di Ale (N1) e passa N2-N5, poi conferma su 601-1200 e 5151-5300.
**Ale (29 nov): «non ti accanire sul mio caso».** N1 (la scena di Ale) non decide più la scelta: si riporta soltanto. Si sceglie il margine più grande fra 0,5, 1 e 2 m che passa N2-N5 (più grande = più vicino a «staccate davvero»).

## Giri lanciati il 29 nov a mezzogiorno (da leggere; `gh run download ID -n misura-tutto -D /tmp/gh/v106d/ID`, fuori dalla sandbox)

Con `v106-d.patch` (0,5 m): banco F7 spenta 46254788096 (1-600) e 46254790632 (601-1200); accesa 46254793505 (1-600) e 46254796369 (601-1200); regate 46254799213 (5001-5150) e 46254802057 (5151-5300); N6 banco tappa 1 46254804528 (2001-3000) e tappa 2 46254807035 (12401-13600), gioco contro patch con `tests/banco_voce105.py` (contatti per famiglia). Con 1 m: banco 46254953036 (1-600, `--v106 1,1`), regate 46254956114 (5001-5150, `v106-d1.patch`); con 2 m: banco 46254958640, regate 46254961415 (`v106-d2.patch`).
Letture: `python3 -I tests/banco_leggi106.py --banco SPENTA/patch.txt ACCESA/patch.txt` (nel banco si usa solo `patch.txt`: il gioco di `main` non ha `R.tocchi`); `sperimentale/regola-17/leggi.py gioco.txt patch.txt` (N4: contatti e colpa del pilota al massimo +10%); `tests/banco_leggi106.py --regate gioco.txt patch.txt` (N5: al massimo 4 coppie su 450 regate). Poi: il più grande che passa, conferma sui semi 601-1200 e 5151-5300 (per 1 e 2 m da lanciare), Scuola, collaudi dei contatti (sul PC, uscite in `$TMPDIR/c106_*.txt`, da riportare qui), versione 1.3.85.

### Esito con 0,5 m (letti il 29 nov)

- Banco: N2 446 su 446 (guardia) e 423 su 423 (conferma); N3 0 contati su 737 e 797 episodi senza stacco, struscio 0 in più su 150 e 150: **sì**. Contatti in tutto 600 -> 1046 e 600 -> 1023.
- Regate: contatti 503 -> 541 (+7,6%) e 473 -> 512 (+8,2%); colpa del pilota 129 -> 144 (**+11,6%: NO**) e 162 -> 171 (+5,6%); coppie con due contatti a meno di 10 s 2 -> 13 e 2 -> 14 (**N5 NO**, soglia 4); arrivo mediano -0,3 s.
- N6 (banco delle precedenze, semi della voce 105): contatti per famiglia uguali tranne **F5 alla boa 58 -> 66 (+14%: NO**, soglia 10%); 5 scene diverse.
- Con 0,5 m non passa. Restano da leggere 1 e 2 m.

### Esito con 1 e 2 m (guardia: banco 1-600, regate 5001-5150)

- Regate: 1 m contatti 503 -> 527 (+4,8%), colpa del pilota 129 -> 139 (+7,8%), coppie a meno di 10 s 11; 2 m 503 -> 521 (+3,6%), 129 -> 137 (+6,2%), coppie 8. **N4 sì per tutti e due, N5 no (soglia 4).** Con la separazione di 1-2 m richiesta, due contatti a meno di 10 s sono due urti veri: la N5 era pensata per il modello a tempo (da dire ad Ale, non cambiata).
- Banco: **N2 non valida per 1 e 2 m**: `banco_tocchi.py` segna lo «stacco» solo a 0,5 m (116 e 2 contati su 445 «stacchi» da 0,5 m: giusto, la regola chiede di più). Da rifare con lo stacco alla stessa distanza della regola (opzione da aggiungere al banco).
- N6 e Scuola per 1 e 2 m: da misurare.

### Giri per 1 e 2 m lanciati il 29 nov (banco con `--stacco` uguale a `D_STACCO`, commit 5795dc7)

- 1 m: banco 46259641275 (1-600) e 46259646426 (601-1200, conferma); regate conferma 46259651790 (5151-5300, `v106-d1.patch`); N6 tappa 1 46259657329 (2001-3000), tappa 2 46259662593 (12401-13600).
- 2 m: banco 46259667782 (1-600) e 46259673279 (601-1200); regate conferma 46259678370; N6 tappa 1 46259683674, tappa 2 46259688907.
- Spenta per N3 (struscio): si riusano 46254788096 (1-600) e 46254790632 (601-1200).

### Collaudi dei contatti sul PC con 0,5 m (`js/` = `v106-d.patch`, col freno, uscite in `/tmp/claude-1000/c106_*.txt`)

- OK: `contatto_vero`, `semaforo`, `regola21`, `registratore_barche`. `giri` K1 4 su 30 (difetto noto accettato nella 1.3.84, tutti giri veri).
- Rossi dei confronti al bit (il conteggio dei contatti cambia, quindi cambiano le regate): `regole_15_16` R3 e `regola18` Z1 «regate della Scuola: 9 su 12 identiche a v1.3.82» (con la sola 105 erano verdi: li cambia la 106); `coach` K1 regata 2604-3 (arrivi diversi dal riferimento v1.3.84).
- Valgono per 0,5 m, che non passa: **da rifare col margine scelto (1 o 2 m)**, e se la 106 entra i riferimenti al bit passano alla 1.3.85, controllando prima che la Scuola non peggiori (le 3 regate della Scuola diverse vanno guardate una per una).

### Esito per 1 e 2 m (letti il 29 nov pomeriggio; spenta del banco: 46254788096 e 46254790632)

| | 1 m | 2 m |
| --- | --- | --- |
| N2 banco (ritocchi dopo uno stacco vero, contati) | 116 su 116, 119 su 119 | 2 su 2, 4 su 4 (**pochi casi**: nel banco gli scafi arrivano di rado a 2 m) |
| N3 banco (senza stacco: contatti in più; struscio) | 0 su 1067 e 1099; 0 | 0 su 1181 e 1215; 0 |
| N4 regate, contatti (guardia, conferma) | +4,8%, +6,1% | +3,6%, +3,4% |
| N4 regate, colpa del pilota | +7,8% (129 -> 139), +1,9% (162 -> 165) | +6,2% (129 -> 137), +3,7% (162 -> 168) |
| N5 coppie a meno di 10 s (soglia 4) | 11, 13: NO | 8, 7: NO |
| N5 riletta (stessa regola e stessa barca in colpa; proposta, NON approvata da Ale) | 3, 2 | 0, 0 |
| N6 banco precedenze, F5 alla boa (soglia +10%) | 58 -> 66 (+14%): NO | 58 -> 64 (+10,3%): NO di poco |

Le altre famiglie del banco delle precedenze sono uguali (F1-F4, G1-G3); 5 e 4 scene diverse su 2200. Le righe K1-K7 di `banco_voce105.py` sono i criteri della 105, qui non contano.

## Chiusura: 1.3.85 con 2 m (Ale, «ok», 29 nov pomeriggio)

- Collaudi sul PC con 2 m (uscite in `/tmp/claude-1000/c106b_*.txt`): `contatto_vero`, `semaforo`, `regola21`, `registratore_barche` OK; `giri` K1 4 su 30 (noto); `regole_15_16` R3 e `regola18` Z1 10 regate della Scuola su 12 identiche; `coach` K1 regata 2604-3 (pilota 199,47 -> 199,85 s).
- Le 2 regate della Scuola diverse (semi 302 e 305, confronto 106 accesa e spenta sullo stesso codice): un secondo contatto vero fra il pilota e la Rossa 35 e 50 s dopo il primo (prima del via il primo, dopo il via il secondo), prima non contato. Riferimenti al bit portati alla v1.3.85.
