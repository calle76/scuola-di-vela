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
