# Voce 232 — Il rivale del Fiocco che non riesce a virare con poco vento (proposta, 31 dicembre 2026)

**Fermata 1: il gioco non è toccato, aspetta il via di Ale.**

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
