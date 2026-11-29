# Voce 107: Allenamento corto, con più giri

**Scartata da Ale (29 nov 2026): «scartiamo l'idea, mi sembra già che complichi le cose».** Era nata come modo leggero per registrare più giri di boa; anche la versione ridotta (solo percorso corto) non è stata voluta.

*Proposta, fermata 1 (29 novembre 2026). Nessuna riga di codice nel gioco finché Ale non dà il via.*

## Perché

Ale (29 nov): per le registrazioni alla boa (tasto M) serve girare più boe per file. Oggi una regata dell'Allenamento ha **un giro di boa** (bastone) o **due** (triangolo), e dura circa 9-10 minuti sul percorso normale (bolina 620 m, triangolo 470 m). Il registratore tiene le ultime 5 regate: 5-10 giri di boa in tutto.

## Cosa cambia (solo nell'Allenamento)

Nella finestra dell'Allenamento due scelte nuove, accanto a percorso, penalità, barche e rivali:

- **Lunghezza:** corto o normale (come oggi).
- **Giri:** 1, 2 o 3.

Torneo, stagione, finale, Scuola e lezioni restano **identici al bit**: a 1 giro e lunghezza normale l'Allenamento è quello di oggi.

### Forma dei giri (fonte: F15, Appendice S, «Course diagrams»)

L'Appendice S del regolamento dà i percorsi standard a più giri:

- bastone con arrivo in basso (L2-L4): partenza – 1 – 2 – 1 – … – arrivo, con **2 = boa di poppa** (nel regolamento un cancello di due boe);
- triangolo con arrivo in basso (TL2, TL3): partenza – 1 – 2 – 3 – 1 – arrivo; partenza – 1 – 2 – 3 – 1 – 3 – 1 – arrivo, con **3 = boa di poppa**.

Nel gioco:

| | 1 giro (oggi) | 2 giri | 3 giri |
| --- | --- | --- | --- |
| Bastone | 1 – arrivo | 1 – P – 1 – arrivo | 1 – P – 1 – P – 1 – arrivo |
| Triangolo | 1 – 2 – arrivo | 1 – 2 – P – 1 – arrivo | 1 – 2 – P – 1 – P – 1 – arrivo |
| Giri di boa | 1 / 2 | 3 / 4 | 5 / 6 |

**Semplificazioni dichiarate:**
- **Una boa di poppa sola**, da lasciare a sinistra come le altre, invece del cancello di due boe: niente scelta del lato e una regola di rotta in meno per i rivali.
- **Arrivo sulla linea di partenza**, come oggi: il percorso più vicino è L o TL, con l'arrivo in basso.

### Lunghezza «corto»: 140 m, non 100 (scelta di Claude)

Ale aveva detto circa 100 m. Propongo **140 m**, cioè il percorso corto che il gioco ha già: bolina e lato del triangolo `MARK_UP` e `TRI_L`, usati in tutti i collaudi con `#collaudo`. I motivi:
- **È già collaudato:** guida dei rivali, partenza, zona di 3 lunghezze (12,6 m), regole dei rivali «a più di 40 m da boa e linea».
- **Con 100 m resterebbero solo 20 m di bolina «libera»,** cioè lontana più di 40 m sia dalla linea sia dalla boa, contro i 60 m che restano con 140 m: si cambierebbe il comportamento dei rivali proprio dove li vogliamo misurare.

Tempi attesi, da misurare: corto a 3 giri, circa 9-12 minuti; normale a 3 giri, circa 30 minuti (si può scegliere, il riquadro lo dice).

## Costanti nuove (ipotesi nostre, senza fonte numerica)

| Costante | Valore | Perché |
| --- | --- | --- |
| `P_SU` (boa di poppa sopra il centro della linea) | 40 m | Fuori dalla fascia di 40 m della linea, dove i rivali guidano «da partenza o arrivo»; nel regolamento la posizione la decide il comitato |
| giri | 1-3 | Richiesta di Ale |

## Cosa tocca nel codice (stima: lavoro grosso, Opus)

Oggi il numero del lato (`b.leg`) è anche il numero della boa: 44 punti in `regate.js`, 13 in `rotta.js` (rotta ottimale del Coach), 11 in `registratore.js`, 2 in `disegno.js` (le lezioni in `contenuti.js` restano a 1 giro). Il percorso diventa **una sequenza di boe** (`R.marks` con le boe ripetute): i punti che usano «lato 2 = boa 2», la strada percorsa (pannello e distacchi), i messaggi «Boa girata: ora …», il disegno (ogni boa disegnata una volta), la rotta ottimale e il registratore. Il record dell'Allenamento ha la chiave nuova per lunghezza e giri; le 4 chiavi di oggi (normale, 1 giro) restano quelle.

## Criteri (soglie nostre, scritte prima di misurare)

Semi di prova scelti prima, conferma su semi mai guardati (regola dei semi). Giro «Misura» su GitHub, Chromium; A2 e A5 anche in Firefox.

| # | Cosa si misura | Soglia |
| --- | --- | --- |
| A1 | Scuola, torneo e Allenamento a 1 giro normale: regate col seme, impronta, collaudi al bit | identici (0 differenze) |
| A2 | Allenamento corto e normale, 1-3 giri, bastone e triangolo, 4 e 6 barche, esperti (150 regate per combinazione): il pilota arriva | almeno 98 su 100 |
| A3 | Ogni barca arrivata ha girato tutte le boe nell'ordine giusto (strumento: elenco dei giri di boa) | tutte |
| A4 | Rivali non arrivati, corto 3 giri contro corto 1 giro sugli stessi semi | non più di 1,2 volte |
| A5 | Boa di poppa: passaggi in cui una barca resta più di 60 s entro 40 m senza girarla (caso della voce 92) | non più che alla boa di bolina + 2 punti percentuali |
| A6 | Contatti per giro di boa alla boa di poppa, rispetto alla boa di bolina | non più di 1,5 volte |
| A7 | Pannello: posto a 30 s dall'arrivo uguale al posto d'arrivo | almeno 9 su 10, come a 1 giro con lo stesso metro |
| A8 | Registratore: una regata corta da 3 giri registrata e riletta dalla moviola, coi momenti M; Coach senza errori e rotta ottimale non più lunga della rotta fatta | sì, su 20 regate |
| A9 | Finestra dell'Allenamento a 1360x650, caso peggiore (6 barche, rivali scelti) | nessun pixel di eccesso |
| A10 | Durata del corto a 3 giri, mediana del pilota | fra 8 e 14 minuti (solo da riportare: se esce fuori, si riparla della lunghezza) |

## Rischi

1. **La boa di poppa è nuova per i rivali:** finora hanno girato solo boe di bolina e la boa 2 del triangolo. Se fosse la boa del caso della voce 92 (chi cede e poi non gira), A5 lo vede: si guarda prima di correggere.
2. **Sorpassi in poppa e regole vicino alla boa di poppa** (regola 18 con le barche che arrivano col vento in poppa): oggi con 1 giro al bastone non ci sono. Possono uscire casi nuovi della giuria; si contano, non si correggono in questa voce.
3. **Rotta ottimale e Coach** sono scritti per 1-2 lati di bolina: è la parte più fragile (A8).
4. **Codice cambiato in molti punti:** A1 è il controllo che il resto non si muova.

## Cosa serve da Ale

1. **140 m invece di 100** per il corto: va bene?
2. **La forma dei giri** (boa di poppa sola, arrivo in basso, come L e TL dell'Appendice S): va bene?
3. Il via.
