# Voce 195: quello che resta della 192 (proposta, 18 dicembre 2026; fermata 1, nessun codice)

Viene dalla 192, che non è entrata (`PROPOSTA-VOCE-192.md`, «Esito»): due difetti veri della giuria, che valgono anche per il giocatore.

## A. Chi è sopravento, con prue molto diverse

**Il difetto:** `chiCede(A, B)` guarda da che lato sta B rispetto alla prua di A, e A è sempre la barca col numero più basso. Con prue lontane più di 40° le due viste possono non concordare (27 contatti su 93 affiancati con le stesse mure, 23 su 81 verdetti di regola 11). La media delle prue (192 A) rendeva il verdetto indipendente dal numero, ma faceva cadere 15g e 15h: in 15g decideva per 2 cm.

**Proposta:** quando le due viste non concordano (solo allora: dove concordano non cambia niente), si sceglie con una regola che non dipende dal numero. Tre candidate, **misurate tutte e tre sugli stessi casi prima di sceglierne una**:
1. **la vista della barca più vicina al vento** (prua a meno gradi dal vento vero): è quella per cui «sopravento» ha il senso più chiaro;
2. **la posizione lungo il vento:** è sopravento chi sta più a monte del vento, misurato fra i centri;
3. **la vista di chi sta davanti** (la barca che l'altra ha più a prua): chi sta dietro ha più tempo per vedere e tenersi lontano.
Prima di misurare si cerca nel Case Book (F177) un caso con prue molto diverse; se uno dei tre lo contraddice, è scartato senza misurarlo.
**Scelta:** quella che passa tutti i criteri; se più d'una, quella che cambia meno verdetti di oggi. Se nessuna, A resta com'è e lo si scrive.

## B. L'esonero di chi scansa, stabile per tutta l'accostata

**Il difetto (192 B):** guardare l'esonero all'inizio vero dell'accostata è giusto, ma l'inizio si trovava solo quando la barca aveva già girato abbastanza; prima valeva il controllo dei 5,2 s, e a metà accostata il verdetto si rovesciava (semaforo giallo, poi colpa all'altra, seme 5 esperti).

**Proposta:** l'inizio dell'accostata si cerca **all'indietro** nella storia della barca: il primo istante del tratto continuo in cui gira a più di 1 °/s (ipotesi nostra), al più 5,2 s prima. Mentre l'accostata continua, quell'istante non cambia più, quindi il verdetto non si rovescia. Se la barca non sta girando, come oggi.

## Criteri (attese nostre, scritte prima)

| # | Cosa | Soglia |
| --- | --- | --- |
| N1 | A: stesso verdetto scambiando l'ordine delle barche, sui contatti rigiudicati | 100% per la regola 11, con almeno 20 casi in cui oggi è diverso |
| N2 | Banco dei casi ufficiali (`collaudo_casi.py`) | nessuna scena che oggi concorda smette di concordare |
| N3 | `collaudo_regole_15_16.py` (15g, 15h, 16b compresi) **e `collaudo_semaforo.py`**, Chromium e Firefox | verdi |
| N4 | B: il caso del 9/12 a 456,59 s | colpa alla Rossa |
| N5 | Contatti per regata dei rivali, 450 regate su semi nuovi (GitHub) | non oltre +10% |
| N6 | Interruttori spenti | regate identiche al bit alla 1.4.45 |
| N7 | B: il verdetto non si rovescia mai durante un'accostata | 0 rovesci contati a ogni fotogramma in `collaudo_semaforo.py` e su 450 regate; **controprova:** con la B del 15 dicembre almeno 1 (il seme 5 esperti) |
| N8 | La Scuola | non peggiora (Ale, 17 nov): regate della Scuola identiche, o le differenze guardate una per una |

A e B si provano separate. Rischio principale: A cambia anche la guida dei rivali (usa la stessa regola); se N5 non passa, si prova solo nella giuria al contatto, e lo si dice.

**Modello:** Opus. **Aspetta il via di Ale.**
