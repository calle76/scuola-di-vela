# Proposta: Coach, sfida e campo dentro la stagione (voce 224)

**30 dicembre 2026. Via di Ale («Ok si») al pezzo 1, la sfida, con l'eccezione sui migliori: è nella 1.5.1, esiti in fondo. I pezzi 2 e 3 li sostituisce `PROPOSTA-TELAIO-CARRIERA.md`, stesso giorno.** Deciso da Ale lo stesso giorno: prima le scelte nella stagione di oggi, poi le 24 barche (221). Nasce da `REVISIONE-AVVENIMENTI.md` §8, punti 1 e 2. Solo `?prova`, solo Deriva.

## Il problema

Nella stagione vera arrivano 1,15 scelte a stagione, e una stagione su tre non ne ha (misurato col pilota, 26 carriere). Coach, sfida e campo ci sono, ma in una tappa a parte: quando finisce, la stagione non ne sa niente. Così nessun effetto può arrivare più avanti (regola 5 di `TRAMA.md`).

## Cosa vede chi gioca

**La prima novità arriva dopo una regata**, o al massimo dopo tre tappe. Sempre una proposta sola, sì o no, e **al massimo una per tappa**.

| | Quando può arrivare | Quanto spesso | Se dici sì | Cosa può venirne dopo |
| --- | --- | --- | --- | --- |
| **La sfida** | tappe 1, 2 e 3, fra la regata 1 e la 2 | una a stagione al massimo; metà delle volte che può | inseguimento a due contro il migliore di un altro circolo **che hai in acqua con te** | **una o due tappe dopo** ti fanno provare il loro Fiocco: una regata da correre. **A fine stagione,** se sei il primo del Faro, può darsi che mandino un altro alla regata dei migliori |
| **Il campo** | tutte le tappe, fra la regata 1 e la 2, solo se quel giorno il vento gira davvero | una a stagione al massimo | «Risalire il vento», due tentativi, poi il Maestro dice il lato | giusto o sbagliato si vede nella regata 2, come oggi |
| **Il Coach** | prima delle tappe 3 e 4 | una a stagione al massimo, solo se c'è un difetto vero: almeno 2 delle ultime 3 regate | una prova o un ripasso su quel difetto | dopo la tappa te lo dice coi numeri, **solo se è andata meglio**; se no tace |

- **Il no:** per la sfida e il campo il gioco tace, come oggi. È contro la regola 4, ma sono piccole proposte che tornano: per me va bene così.
- **La riga che dice da dove viene** si legge quando l'effetto arriva: «Alla tappa 1 hai preso Chiara Benedetti. Il Molo Lungo se lo ricorda: ti fanno provare il loro Fiocco.»
- **I difetti che il Coach conta** sono quelli che il gioco registra già: penalità, partenze in ritardo, strambate violente, scuffie. Il giro di boa no.

## Come funziona sotto

1. **I conti aperti.** Una lista nel salvataggio, `progress.diario.conti`: quale scelta, con chi, quando è nata, quando scade, com'è finita. L'esito si sorteggia una volta e si salva: ricaricando la pagina non cambia. Serve anche per tutte le scelte future.
2. **Le probabilità** restano in `js/avvenimenti.js`, le stesse di oggi. Cambia solo quando arrivano gli effetti.
3. **Il vento non cambia per la tua risposta** (regola 10). Oggi la giornata si sorteggia al via; nella stagione si sorteggia **prima** della domanda, con le stesse probabilità, e il campo si propone solo se è uscita «gira» (una regata su quattro).
4. **La sfida e la prova usano il codice della tappa di prova**, che resta dov'è finché non arrivano le 24 barche.
5. **Le stagioni già cominciate** continuano: la sfida può arrivare già fra le due regate della tappa in corso (scritto prima «dalla tappa dopo»: cambiato costruendo, 30 dicembre).

**Insieme si corregge** il difetto trovato stanotte: il Coach ti dava la colpa anche quando era l'altro a toccarti. Nella storia dei contatti conteranno solo quelli per colpa tua.

## In tre pezzi, ognuno si gioca da solo

| Pezzo | Cosa | Quanto si gioca per vederlo |
| --- | --- | --- |
| 1 | conti aperti, **sfida** con la regata col Fiocco dopo, colpa nei contatti | da una regata a tre tappe |
| 2 | **campo** | quando il vento gira |
| 3 | **Coach** sul difetto vero | dalla tappa 3 |

## Criteri, scritti prima (soglie di Claude)

Col pilota, `gioca_vero.py`, 24 carriere da 4 stagioni su semi mai usati, metà in Firefox.

| | Cosa | Soglia |
| --- | --- | --- |
| C1 | scelte a stagione, coi tre pezzi | in media da 2 a 4 (oggi 1,15) |
| C2 | stagioni senza nessuna scelta | al massimo 5 su 100 (oggi 34 su 106) |
| C3 | proposte nella stessa tappa | mai più di una |
| C4 | effetti della sfida che arrivano almeno una tappa dopo | tutti; e almeno 20 casi, se no non ha misurato |
| C5 | pagina ricaricata in ogni momento, e chiusa a metà sfida | stessa finestra, stesso esito, 0 errori |
| C6 | senza `?prova` | gioco identico al bit |
| C7 | con `?prova`, le regate della stagione in cui non hai scelto niente | identiche al bit con la 1.5.0, a pari giornata di vento |
| C8 | giornate di vento sorteggiate prima | stesse quote di oggi (25 / 30 / 30 / 15) entro 3 punti, 2000 sorteggi |
| C9 | finestre a 1360x650, Chromium e Firefox | 0 pixel di troppo, compresa quella della tappa che stanotte ne aveva 14 |
| C10 | contatto per colpa dell'altro | non nasce la storia e non ti dà la colpa; per colpa tua sì |
| C11 | sapere il lato, con 6 barche | almeno mezzo posto di mediana, 200 coppie (a 24 barche erano 2,5) |

Se piace, lo dici tu giocando.

## Ipotesi mie, senza fonte

Metà delle volte per la sfida; una a stagione per tipo; il difetto a 2 regate su 3. Dal conto a mano verrebbero circa 3 scelte a stagione: è una stima, la misura è C1.

La sfida a inseguimento, col più lento davanti, ha già la sua fonte (F256); qui non entra niente di nautico di nuovo.

## Rischi

- **Si ripetono.** Tornano ogni stagione e nella simulazione erano già metà delle proposte. Cambiano l'avversario e il difetto, non la forma. La cura vera sono le storie nuove, dopo.
- **La sfida allunga la tappa** di qualche minuto, la regata col Fiocco di altrettanti. Si può sempre dire no.
- **Il Fiocco in regata ha ancora difetti noti** (voce 218): si vede per una regata sola.
- **Con le 24 barche** vanno rifatte le probabilità legate al posto (C1, C2, C11).

## Cosa resta fuori

Il rancore del Faro negli anni dopo (oggi non ci sarebbe modo di rimediare), l'invito a cambiare circolo, l'Affidabilità, la parola data.

## La domanda per Ale

Il 29 dicembre hai deciso che alla regata dei migliori ci va il primo in classifica. Nella tappa di prova c'è un'eccezione, a cui avevi detto «Ok»: se il Faro ha saputo della sfida, può mandare un altro. **Vale anche nella stagione?** Claude consiglia di sì: è l'unico vero rischio della sfida, senza quello dire sì conviene sempre.

## Esiti del pezzo 1 (1.5.1, 30 dicembre 2026)

24 carriere nel gioco vero, semi 5101-5124, metà in Firefox: 98 stagioni, 1022 regate, 253 ricariche tutte uguali, 0 errori (giri 52686561724 e 52686565946). C1 e C2 valgono coi tre pezzi: qui sono parziali.

| | Misurato | |
| --- | --- | --- |
| C1 | 2,10 scelte a stagione (erano 1,15) | dentro 2-4 già con un pezzo |
| C2 | 5 stagioni vuote su 98 (erano 34 su 106) | 5,1%, un filo sopra il 5 |
| C3 | mai più di una, su 125 tappe con una proposta | passa |
| C4 | 23 regate col Fiocco, tutte almeno una tappa dopo; un altro ai migliori 3 volte su 7 | passa |
| C5, C6, C7, C10 | `collaudo_conti.py`, `collaudo_nuovo.py` U1 | passano |
| C8, C11 | riguardano il campo | non misurati |
| C9 | 0 px in Chromium, **8 px in Firefox nella finestra della finale** | **non passa**; c'era già prima |

- Sfide corse 36, vinte 24: 11 su 18 il pilota forte, 13 su 18 il debole. Pochi casi: non dice che la forza non conti, ma vincere non è difficile.
- **C7 non vale dopo una sfida corsa:** a pari seme una regata cambia se prima se ne corre un'altra. Succedeva già nella 1.5.0.
