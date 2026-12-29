# Proposta: la mappa degli avvenimenti (voce 226)

**Ale, 29 dicembre 2026:** «Vorrei creare questo strumento in modo molto fedele a ciò che avrà il gioco. In modo da verificare anche velocemente aggiunte o cambiamenti. Una mappa intera dell'algoritmo di tutti gli avvenimenti.»

## Il problema di oggi

Le regole stanno in **tre posti scritti a mano:** `docs/TRAMA.md`, il gioco (`js/nuovo.js`, `js/tappa.js`, `js/inverno.js`) e lo strumento (`sperimentale/trama/`). Chi ne cambia uno deve ricordarsi degli altri due. Lo strumento di oggi somiglia al gioco, ma non è garantito.

## L'idea: un elenco solo

Un file, `js/avvenimenti.js`: una scheda per avvenimento, senza finestre e senza barche. Ogni scheda dice:

| | Esempio: il nuovo che ti segue |
| --- | --- |
| stato | nel gioco / decisa / idea |
| dove e quando può nascere | Deriva, prima della tappa 1, una volta per carriera |
| chi c'entra | uno nuovo del tuo circolo |
| cosa si gioca, se si gioca | uscita in due: ti ha seguito, sì o no |
| cosa ne viene, per ogni risposta | 68 su 100 va forte e resta · 17 lo prende il Molo · 15 niente |
| quando arriva | la stagione dopo, tappa 1 |
| se chi c'entra non c'è più | si tace, si aspetta, oppure non può smettere |

Lo leggono in tre:

1. **il gioco,** che ci mette finestre, testi e regate vere, e usa solo le schede «nel gioco»;
2. **lo strumento,** che gioca centinaia di carriere in pochi secondi con le regate sorteggiate, con tutte le schede o solo con quelle del gioco;
3. **la mappa,** una pagina che si disegna da sola: ogni avvenimento, le frecce verso quello che può venirne, quanto spesso è successo davvero nelle carriere giocate.

Provare un'aggiunta diventa: scrivere una scheda, lanciare lo strumento, leggere cosa è cambiato rispetto a prima. Solo dopo si costruiscono finestra e regata.

## Tre passi

1. **Elenco, strumento e mappa, senza toccare il gioco.** Le 32 scelte di oggi diventano schede.
2. **Il gioco legge le stesse schede.** Le scelte che si giocano oggi si spostano lì; chi gioca non deve notare niente. *Tocca il codice del gioco.*
3. **Da lì in poi ogni scelta nuova passa prima dall'elenco.**

## Criteri, scritti prima

| | Cosa | Soglia |
| --- | --- | --- |
| V1 | avvenimenti del gioco fuori dall'elenco, dopo il passo 2 | 0 |
| V2 | stessa situazione e stessi sorteggi: gioco e strumento danno lo stesso esito | 1000 su 1000 |
| V3 | il gioco vero, comandato da un programma con risultati sorteggiati (almeno 200 stagioni): quanto spesso esce ogni seguito | entro 5 punti dallo strumento; con meno di 100 casi si riporta e non si giudica |
| V4 | 900 persone, 2700 carriere | meno di un minuto |
| V5 | la mappa ha tutte le schede e tutte le frecce dell'elenco, e nessuna in più | uguali |
| V6 | passo 2: il gioco prima e dopo, stessi semi | identico |

## Passo 1: fatto il 29 dicembre

In `sperimentale/trama/`: `avvenimenti.js` (32 schede), `carriere.js`, `mappa.js`, `controllo.js`. Pagina per Ale: https://claude.ai/artifact/RTKf8BDNZQ67tK1Zpp2jb3

- **V4 passa:** 900 persone, 2700 carriere, circa 3 secondi per la mappa e meno di un minuto per tutti i conti.
- **V5 passa:** 32 avvenimenti e 94 seguiti nell'elenco, gli stessi cliccando ogni avvenimento nella pagina.
- **Non ancora:** V1, V2, V3 e V6 sono del passo 2. Fino ad allora la fedeltà la guarda `controllo.js` (13 numeri della sfida, del nuovo e del campo). Al primo lancio ha trovato un errore mio, corretto.

**Il passo 2 aspetta il via di Ale:** tocca il codice del gioco.

## Dove non sarà fedele

- **Le regate sono sorteggiate.** I posti d'arrivo si possono tarare su quelli veri, ma i giocatori «scarso, medio, forte» restano un'ipotesi.
- **Le probabilità delle scelte non costruite sono ipotesi** finché Ale non le prova in acqua.
- Non dice se una storia piace.
