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
- **Allora:** V1, V2, V3 e V6 erano del passo 2. Fino ad allora la fedeltà la guarda `controllo.js` (13 numeri della sfida, del nuovo e del campo). Al primo lancio ha trovato un errore mio, corretto.

## Passo 2: fatto il 29 dicembre, versione 1.4.99 (via di Ale: «Va bene certo»)

L'elenco è `js/avvenimenti.js`; `controllo.js` non serve più (non ci sono più due copie da confrontare). Strumento: `sperimentale/trama/confronto.py`; collaudo fisso: `tests/collaudo_avvenimenti.py`.

| | Esito |
| --- | --- |
| V1 | **passa:** 11 bottoni di scelta nel gioco, gli stessi 11 nell'elenco; 0 probabilità scritte a mano nei file delle scelte. Ne mancavano due, aggiunte: la regata dei migliori e «per un punto» (34 schede) |
| V2 | **passa:** 1000 su 1000 per il nuovo, per la sfida e per il campo, tutti gli esiti visti |
| V3 | **com'è scritta non regge:** in tre lanci da 400 persone, ogni volta 12 seguiti su 13 dentro e uno fuori di pochissimo (scarti 5,3 · 5,1 · 5,3), non sempre lo stesso. Due cause, errori miei nella soglia: con 130-142 casi il solo caso sposta 4 punti (rifatto con circa 600 casi: scarto massimo 3,3); e offerta e «manda un altro» dipendono dal posto e dal distacco, che nei due programmi non sono gli stessi. **V3b, aggiunta dopo:** a parità di situazione gli scarti stanno entro 3 punti in tutti i gruppi con più di 130 casi; fuori resta un gruppo da 101 casi (55 contro 63) |
| V6 | **passa:** 2200 persone, 33.067 passi su 33.067 identici alla 1.4.98; tre copie alterate apposta, tutte scoperte |

**Trovate mettendo insieme gioco e strumento, corrette nello strumento:** Lunardi nel gioco arriva sempre alla prima tappa, nello strumento solo a volte; offerta e circolo si decidono a tappa finita, con la classifica vera; «il circolo manda un altro» si dice solo se il posto era tuo (questa l'ha trovata la revisione separata, che nel gioco non ha trovato differenze: 52.412 casi).

**Limite:** `collaudo_avvenimenti.py` prova che gioco e strumento leggono la stessa cosa, non che i numeri siano quelli di prima: quello lo dice `confronto.py`, da lanciare quando si tocca una probabilità del gioco.

**Cosa il gioco non legge ancora dall'elenco:** il momento in cui una scelta compare (Lunardi alla tappa 1, sfida e campo a turno nella tappa di prova, i migliori dopo la quarta tappa), scritto in parole nella scheda e in codice nel gioco. Le due storie d'inverno nel gioco le decidono i risultati della stagione dopo, nello strumento un sorteggio: V3 lì non è misurato.

## Passo 3: da qui in avanti

Ogni scelta nuova: scheda nell'elenco (stato «idea» o «decisa»), `node sperimentale/trama/carriere.js 1001 1300`, si legge cosa cambia; poi finestra e regata, e la scheda diventa «gioco».

## Dove non sarà fedele

- **Le regate sono sorteggiate.** I posti d'arrivo si possono tarare su quelli veri, ma i giocatori «scarso, medio, forte» restano un'ipotesi.
- **Le probabilità delle scelte non costruite sono ipotesi** finché Ale non le prova in acqua.
- Non dice se una storia piace.
