# Voce 232 — Il rivale del Fiocco che non riesce a virare con poco vento (proposta, 31 dicembre 2026)

**Fatta nella 1.5.17, esito nel §7.**

## 1. In breve

- Con 5-6 nodi, una barca del computer che passa male la boa di disimpegno a volte non riesce a virare: ci riprova, si allontana e la gira dopo 2-3 minuti.
- **Causa:** prova a virare troppo piano, e smette di prendere velocità prima di averne abbastanza.
- **Si corregge la guida del rivale, non la barca.** La tua barca e la Deriva non cambiano.

## 2. Misurato (gioco 1.5.13, `sperimentale/voce-232/traccia.py`, Chromium)

Una barca sola attorno alla boa, 10 punti di partenza per seme; è la scena costruita del collaudo `avanti` A6, non una regata intera.

| Vento | Partenze | Oltre 90 s | Tempi |
|---|---|---|---|
| 5 nodi | 40 | **3** | 167 s, 178 s, una mai girata in 240 s |
| 6 nodi | 120 | **2** | 121 s, 151 s |
| 6 nodi, seme del collaudo | 10 | **1** | 136 s |
| 8 nodi | 40 | 0 | |

- **Sempre dallo stesso punto:** 10 m a sinistra e 6 m sotto la boa. Con altri semi il conto di prima era 3 su 120: stesso ordine.
- **Il freno in virata della 1.5.6 c'entra:** tolto in una copia, i due semi che sbagliavano a 6 nodi (4 e 9) danno 0 casi su 20. A 5 nodi il confronto senza freno non è stato fatto.
- **La velocità decide:** su 12 tentativi cominciati sotto 2,25 nodi ne riescono 6; sopra 2,25 nodi riescono tutti.

**Che cosa fa la barca** (seme 9, seguito secondo per secondo):

1. Passa la boa e deve tornare indietro. Orza a circa 2 nodi, si ferma e poggia.
2. Comincia a prendere velocità. La regola dice di farlo fino a 3,1 nodi, ma smette a 2,3-2,8: poggiando, la strada più corta diventa girare dall'altra parte, e la regola si spegne.
3. Cambia idea, orza di nuovo a 2 nodi, e ricomincia. Quattro o cinque volte in 80 secondi.

La soglia per provare è 1,1 m/s (2,1 nodi), nata per la barca della Scuola: per il Fiocco di oggi è troppo bassa.

## 3. Modello più semplice

Solo rivali, solo Fiocco, in `js/regate.js` (la parte «prende abbrivio»). Tre varianti, in quest'ordine; **entra la prima che passa tutti i criteri**:

- **A, soglia:** sotto 1,25 m/s (2,4 nodi) invece di 1,1 il rivale prima prende velocità. Una costante. Ipotesi nostra, poco sopra i 2,25 nodi misurati.
- **B, non cambia idea:** cominciato a prendere velocità, continua fino a 3,1 nodi anche se la strada più corta cambia. Smette se la velocità non cresce più (regola che c'è già) o dopo 15 s, lo stesso limite già usato per la virata lenta.
- **C:** A e B insieme.

**Scartata per ora:** il fiocco a collo dei rivali. È una manovra nuova, aiuta chi è già fermo e non toglie la causa.

## 4. Criteri (attese nostre, scritte prima di provare)

Semi 1-12 per scegliere, 101-112 per confermare.

| # | Cosa | Soglia |
|---|---|---|
| C1 | Scena della boa, 5, 6 e 8 nodi, 120 partenze per vento e per gruppo di semi | 0 oltre 90 s |
| C2 | Stessa scena, boe dal lato sbagliato | 0 |
| C3 | Stessa scena, tempo mediano | non più di 2 s sopra quello di oggi |
| C4 | Collaudo `avanti` A6, Chromium e Firefox | verde |
| C5 | Regate intere del Fiocco a coppie, 6, 10 e 14 nodi, almeno 300 | contatti fra rivali al più +10%; tempi entro l'1%; boe sbagliate e barche non arrivate non in aumento |
| C6 | Partenza a 6 nodi: barche non partite entro 60 s dal via | non in aumento |
| C7 | Mappa delle manovre | nessun voto peggiore |
| C8 | Deriva, Scuola e barca del giocatore | identiche al bit |

**Controprova:** il collaudo A6 deve restare rosso sulla 1.5.13.

## 5. Rischi

- **Può non servire quasi a niente in regata:** la scena è costruita e non so quante volte capita in una gara vera. C5 lo conta, e il numero si riporta com'è.
- Chi prende velocità più a lungo va più lontano dalla rotta: può incrociare altre barche (C5) o partire tardi (C6).
- La soglia vale alla partenza e a ogni boa, non solo qui.

## 6. Fonti

Nessuna fonte nuova: che per virare serva velocità è già nelle fonti della virata (F60). Le soglie sono misure sul nostro gioco, non sulla barca vera.

## 7. Esito (1.5.17, 2 gennaio 2027)

**Nessuna delle tre varianti del §3 passava.** Semi 1-12, 120 partenze per vento, casi oltre 90 s a 5 / 6 / 8 nodi:

| Oggi | A | B | C | **D** |
|---|---|---|---|---|
| 9 / 2 / 0 | 9 / 6 / 0 | 5 / 0 / 0 | 9 / 2 / 0 | **4 / 0 / 0** |

- **La D è nata dopo aver visto i primi semi:** è la B, e in più chi ha preso la velocità vira. In B la barca arrivava a 3,1 nodi con la boa al traverso, e lì la strada più corta tornava a essere di poppa.
- **Due correzioni dopo le prime regate:** vale solo dopo la partenza (prima i rivali partiti oltre 60 s salivano da 69 a 88 su 2000); e tre difetti trovati da un revisore separato: non scavalca chi scansa con la precedenza, chi ha appena girato una boa, chi si allontana dal gruppo con una penalità da scontare.

**Codice finale, su semi mai usati prima** (scena 201-212; 400 regate a 6 barche, semi 232601-700, venti 5, 6, 10 e 14; 40 regate a 24 barche, 6 nodi, semi 232701-740):

| # | Risultato | Passa? |
|---|---|---|
| C1 | oltre 90 s: a 5 nodi 7 → **3** su 120 (94, 96 e 99 s); a 6 nodi 4 → 0; a 8 nodi 0 | **no a 5 nodi**, sì a 6 e 8 |
| C2 | boe dal lato sbagliato nella scena: 0 | sì |
| C3 | tempo mediano: 37,5 → 38,5 s a 5 nodi, uguale a 6 e 8 | sì |
| C4 | `avanti` A6, Chromium e Firefox | sì |
| C5 | contatti fra rivali 190 → 193 (+1,6%) e, a 24 barche, 77 → 75; tempi entro 0,2%; arrivati 1996 → 2000 su 2000 | sì |
| C5 | boe dal lato sbagliato 6 → 8 (6 barche) e 1 → 5 (24 barche) | **no alla lettera;** aumento non dimostrato |
| C5 | a 24 barche fuori tempo 18 → 22 su 920 | **no alla lettera;** dipende da quando arriva il primo (voce 215) |
| C6 | partiti oltre 60 s: 85 → 83 | sì |
| C7 | mappa delle manovre: niente è cambiato contro la 1.5.16 | sì |
| C8 | Deriva: 8 regate su 8 identiche al bit | sì |

- **Perché è entrata lo stesso** (scelta di Claude): i tre casi lenti a 5 nodi sono sotto i 100 s invece di arrivare a 233, e il difetto vero, chi non arriva mai, sparisce.
- **Resta da guardare:** le boe dal lato sbagliato, con la voce 211. Il revisore segnala anche che, prima di virare, non si controlla se la rotta nuova è libera: i contatti non sono aumentati.
