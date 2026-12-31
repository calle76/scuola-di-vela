# Proposta: rigiudicare i contatti in poppa col vento vero del file (9 dic 2026, fermata 1)

Solo `tests/`, gioco invariato. Nasce da due contatti del 9 dic dove il gioco e `tests/rigiudica_registrazioni.py` non coincidono (`OSSERVAZIONI-GIOCANDO.md`): 14:32 a 16,7 s (Rossa-Blu: gioco Rossa r.10, rigiudicato Blu r.16) e 17:56 a 456,6 s (Rossa-Verde: gioco Verde r.16, rigiudicato Rossa r.10).

## Il fatto

La giuria del gioco guarda già la storia dei secondi prima del contatto (5,2 s, 10,4 s per la precedenza, `js/regate.js` `storiaH`/`storiaS`, 1.3.98). Il rigiudicatore rifà la scena da un file con **vento costante** (media di prua + twa delle due barche) e ruota la scena. In poppa quasi piena (twa ±164°) le mure cambiano con pochi gradi: il disaccordo può venire dal metro e non dal gioco. Oggi non si sa quale.

## Proposta

1. Il rigiudicatore legge dal file il **vento vero a ogni istante**: direzione e intensità sono nelle righe S (twa e prua del giocatore danno la direzione vera: prua − twa) e nei B dei rivali (prua − twa); si usa quella della barca più vicina al punto, per ogni campione, invece della media.
2. Si rifanno i due casi e, per il confronto, tutti i contatti già rigiudicati del 4 dic (55) e del 9 dic (14) con il metro nuovo.
3. Si riporta quanti dei contatti cambiano verdetto passando dal vento costante al vero.

## Criteri (scritti prima, attese nostre)

- **V1 (il metro non peggiora):** sui contatti già concordi con vento costante, almeno il 95% resta concorde col vento vero.
- **V2 (i due casi):** si riporta il verdetto di ciascuno; se con il vento vero concordano col gioco, la causa era il metro; se no, è un difetto della giuria in poppa e si scrive una proposta a parte.
- **V3 (il metro misura):** un mutante del rigiudicatore (vento ruotato di 15°) deve cambiare almeno 5 verdetti su 69, altrimenti il confronto non misura niente.
- Un solo giro è poco: 69 contatti sono tutti i veri che abbiamo, non un campione; dichiarato.

## Rischi

Il vento letto dalle prue è più rumoroso (le barche oscillano): si media su 1 s. Il disaccordo può restare perché la scena è ricostruita da campioni di 0,1-1 s.

## Cosa serve da Ale

Il via. Mod.: Sonnet (solo `tests/`).

## Esito (9 dic 2026, Sonnet; fermata 2, via di Ale: «vento vero»)

**Cosa si è fatto (solo `tests/rigiudica_registrazioni.py`):** opzione `--vento-vero`: per ogni passo di 0,1 s il vento è la media circolare di prua + twa delle due barche nei campioni entro ±0,5 s (invece della media di 8-14 s); nel gioco di prova la direzione di ogni passo è imposta con `shiftSt`/`shiftDeg`, a prue assolute. Opzioni di servizio: `--file TESTO` (solo i file che lo contengono), `--elenco` (i contatti dove la giuria di oggi non concorda col registrato), `--sposta N` (gradi aggiunti al vento, per V3). Contatori nuovi: «giuria di oggi = registrato».

**Misure (214 contatti distinti, 153 rigiudicabili; un solo giro per modo, le scene non hanno numeri a caso):**

| Metro | Giuria di oggi uguale al registrato | Base uguale al registrato |
| --- | --- | --- |
| vento costante (media) | 120 su 153 (78%) | 121 |
| **vento vero** | **120 su 153** | **121** |
| vento vero + 15° (mutante) | 98 su 153 | 100 |

- **V1 (≥95% dei concordi restano concordi): passato, 118 su 120 (98,3%).** Cambiano 4 verdetti in tutto, 2 per parte: migliorano `20261205-1524 Blu-Viola t=3,08` e `20261208-0850 Rossa-Viola t=-27,44`; peggiorano `20261209-1756 Rossa-Verde t=492,35` e `20261127-1048 Verde-Blu t=-31,99`; `20261202-1321 Tu-Verde t=-156,31` cambia regola (15 → 13) senza cambiare colpevole.
- **V3 (il metro misura): passato**, il vento spinto di 15° fa scendere i concordi da 120 a 98: il vento arriva davvero alla giuria.
- **V2 (i due casi): il vento vero non spiega il disaccordo.**
  - **14:32 a 16,7 s Rossa-Blu:** la giuria di oggi (colonna 1.3.98) dava già la colpa alla Rossa con la 10 («16.1 spazio»), **cioè quella del gioco**: il disaccordo di prima era la *base* (la giuria della 1.3.95, vecchia), non la giuria di oggi. Quindi nessun disaccordo vero. **Correzione di quanto riportato il 9 dic**.
  - **17:56 a 456,6 s Rossa-Verde:** resta in disaccordo con il vento vero: registrato Verde 16, rigiudicato Rossa 10. Nel file la Verde (mure a dritta, prua 94° fino a 455,0 s) gira di 18° in 1 s (94 → 112° fra 455,0 e 456,0 s) verso la Rossa che a 8 m ha appena fatto una grande orzata (62 → 2° → 46°): il gioco ha applicato la 16 (la Verde ha girato ≥10°), il rigiudicatore no. Cosa differisce non è il vento. Ipotesi, **non misurate**: lo stato della precedenza prima dei 14 s ricostruiti (`R.prec` parte da zero nel rigiudicatore); le 10 righe al secondo contro i passi di 1/60 s del gioco.
- **Il metro ha un limite più grande del vento:** anche con vento vero il rigiudicatore non riproduce 33 verdetti su 153 (22%) che il gioco ha dato davvero. Un disaccordo isolato non prova un errore della giuria.

**Cosa non si fa:** nessuna correzione della giuria (non c'è un difetto dimostrato). **Da decidere (Ale):** se vale la pena far partire il rigiudicatore da una scena più lunga o con `R.prec` ricostruito, per scendere sotto i 33 disaccordi; il caso 17:56 a 456,6 s resta aperto e va ripreso solo con questo strumento migliorato.
