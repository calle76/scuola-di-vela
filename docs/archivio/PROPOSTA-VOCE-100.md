# Proposta: la regola 17 nella giuria (voce 100, riaperta)

*Fermata 1, 4 dicembre 2026 (Opus, gioco alla 1.4.0). Riaperta dall'oss. 159 (regata di Ale del 4/12 alle 19:50, `registrazioni/regata-20261204-1950-intera.txt`). Nessun codice nel gioco finché non c'è il via. La proposta di prima (28 nov, voce 98) è in `archivio/PROPOSTA-REGOLA-17.md`.*

## 1. Il caso e perché si riapre

**Oss. 159, M2 (6:14):** Ale gira la boa per primo; la Verde è **staccata dietro** (4,9 m fra i centri), poi si affianca **sottovento a 6,9 m** (entro due lunghezze), e fra 369,5 e 371 s **orza di 49°** verso Ale mentre la sua guida dice «cede: Tu». Contatto sulla poppa di Ale, **colpa ad Ale per la 11** (con la prova dello spazio della 16: «spazio lasciato»). Con la **regola 17** la colpa sarebbe della Verde.

**Regola 17 (F15, parafrasata):** chi da staccata dietro si affianca sottovento a un'altra barca con le stesse mure, entro due lunghezze, non può andare più all'orza della sua **rotta propria** finché restano affiancate entro quella distanza e con le stesse mure, salvo passarle subito di poppa. **Rotta propria (definizione F15, parafrasata):** quella che la barca sceglierebbe per finire il lato al più presto se l'altra non ci fosse; prima dello sparo non esiste.

**Casi del Case Book (F177):** 7 (la sottovento venuta da dietro può orzare fino alla sua rotta propria, conta la sua e non quella della sopravento), 13 (prima del via nessuna rotta propria, niente 17), 14 (le rotte proprie di due barche vicine possono essere diverse: nel dubbio la sopravento si tiene lontana), 46 (la sottovento può orzare fino alla rotta propria anche se si è affiancata da dietro entro due lunghezze), 134 (la rotta propria dipende da vento, raffiche, onde, barca). Le scene dei casi 7, 13, 14 e 46 sono già nel banco dei casi (`tests/banco_casi_scene.py`).

**Perché il 28 novembre era chiusa:** nelle 900 regate col pilota la 17 cambiava 1 colpa, mai al pilota; nel banco (F3s) 31 contatti col giocatore superato da sottovento, nessuna colpa che la 17 toglierebbe. Ma il pilota non si fa superare così e il banco non orzava di 49°. L'oss. 159 è **il primo caso vero** in cui la 17 cambia la colpa al giocatore.

## 2. Com'è oggi (letto in `js/regate.js`, 1.4.0)

- `chiCede` dà la precedenza di base (10-13); sopra, `chiCede1516` aggiunge 15 e 16, la prova dello spazio (140 A), la 18 alla boa (140 B), gli esoneri della 43.1(a) (138, 140 C). **La 17 non c'è da nessuna parte.**
- La guida dei rivali (`cedeAvv1b`) prende come «rotta voluta» `desired`, calcolata prima di guardare le altre barche: è già la loro **rotta propria** nel senso della definizione. Il giocatore invece non ha una rotta voluta che il gioco conosca.
- **Perché la Verde «cedendo» orza verso Ale: non si capisce dal file.** Nel codice chi cede prova scarti di 15, 28, 45 e 60° partendo da «via dall'altra»; se nessuno passa a due lunghezze prende quello che passa più lontano secondo la previsione a velocità costante, che può essere verso l'altra. Va rifatto (passo A).
- **Terzo contatto dell'oss. 159** (Rossa staccata dietro la Viola dopo una strambata): colpa giusta, ma il testo dice «regola 15» invece di «12». Probabile causa: il cambio di mure della Rossa è registrato come «manovra propria» nella memoria della 15, e la 15 passa davanti alla 12. Da verificare (passo A).

## 3. Il modello più semplice plausibile

Tre parti, ognuna con il suo interruttore (spenti = gioco identico al bit).

**A. Prima le cause (nessun cambio nel gioco):**
- la scena dell'oss. 159 nel banco dei casi (`c159`, come `c158`: dal file della regata, da 364 s al contatto), e la guida della Verde rifatta passo per passo per vedere quale ramo di `cedeAvv1b` sceglie l'orzata;
- il terzo contatto nel banco (`c159b`) per vedere perché la regola scritta è la 15.

**B. Giuria, regola 17 (`V17`):**
- *Quando vale:* dopo lo sparo, per ogni coppia con le stesse mure. Il **vincolo** nasce quando una barca (L) che nel passo prima era staccata dietro l'altra (W, `dietroA`) diventa affiancata sottovento con gli scafi entro 2 lunghezze; cade se cambiano mure, se non sono più affiancate o se gli scafi si allontanano oltre 2 lunghezze. Si ricorda nella memoria delle coppie che c'è già per la 15 (`R.r16`).
- *Rotta propria, uguale per tutti (anche per il giocatore):* dalla posizione di L verso la sua prossima boa (o l'arrivo): se la boa è più stretta della bolina, la bolina sulle mure di adesso (45° dal vento, angolo degli esperti); se è più larga dell'angolo di poppa migliore della polare (`vmgPoppa`), quell'angolo; altrimenti dritta verso la boa. **Semplificazione dichiarata:** la rotta propria vera dipende da raffiche, onde e scelte tattiche (casi 14 e 134); per questo serve il margine G17, e nel dubbio vale la 11 come oggi (caso 14).
- *Colpa:* al contatto fra L e W col vincolo acceso, se negli ultimi T15 s (5,2 s) L è stata **più all'orza della sua rotta propria di più di G17 gradi**, la colpa è di L «per la regola 17» (e W è esonerata, 43.1(a)). Non vale se L è nella zona della boa che sta per girare (3 lunghezze): lì la rotta propria comprende la girata e la regola che decide è la 18. Dopo aver girato, la prossima boa è lontana e la 17 vale (è il caso dell'oss. 159).
- Posizione nella catena di `chiCede1516`: dopo la prova dello spazio (140 A), prima degli esoneri della 138.

**C. Guida dei rivali (`V17G`), solo se B entra:** un rivale col vincolo della 17 (lui sottovento, venuto da dietro) non sceglie rotte più all'orza della sua rotta propria di più di G17/2, neanche quando cede; se lo scarto che vorrebbe è più all'orza, prende quello che passa più lontano fra quelli permessi, o rallenta. Così i rivali non prendono penalità nuove per la 17. **Se il passo A trova un'altra causa per l'orzata della Verde**, la correzione si scrive qui prima del codice.

**D. Testo della regola (difetto piccolo):** se il passo A conferma la causa, chi tocca da staccata dietro con le stesse mure viene citato con la 12, non la 15. Solo il testo del verdetto, non la colpa.

### Costanti

| Costante | Valore | Da dove |
| --- | --- | --- |
| 2 lunghezze | 8,4 m fra gli scafi | regolamento (F15) |
| G17 | 10° | ipotesi nostra: uguale a G16 (Ale, 16 nov: 95° percentile delle correzioni di rotta, 8,5-9,3°, arrotondato); la proposta del 28 nov diceva 5°, ma la rotta propria ora è stimata e non letta dalla guida, quindi serve più margine |
| angolo di bolina della rotta propria | 45° dal vento | ipotesi nostra: l'angolo degli esperti (`aiParams`), il più stretto che il gioco usa |
| zona della boa | 3 lunghezze | regolamento (F15, definizione di zona) |
| T15 | 5,2 s | già nel gioco (misurato, `tests/fisica/finestra.js`) |

## 4. Criteri (soglie scritte ora, attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | `V17` spento: `impronta1b.js`, `polare.js`, `raffiche_e_virate.js` e confronti al bit dei collaudi | identici (la Scuola non ha `R.r1516`: identica anche ad acceso) |
| T1 | Lo strumento vede: una scena costruita `c17v` (L venuta da dietro a 1,5 lunghezze sottovento orza di 30° oltre la sua rotta propria e tocca W) | con `V17` acceso colpa a L in almeno 14 prove su 16; spento a W in almeno 14 su 16 (se no la scena non distingue e si rifà, dichiarandolo) |
| K1 | Scena dell'oss. 159 (`c159`) | colpa alla Verde in almeno 14 prove su 16 (oggi attesa ad Ale) |
| K2 | Casi 7, 13, 14, 46 nel banco | verdetti uguali a oggi o migliori (nessuno che concordava smette di concordare) |
| K3 | Le altre scene del banco dei casi | verdetti identici |
| K4 | Registrazioni di Ale (`tests/rigiudica_registrazioni.py`, 127 contatti) | elenco dei verdetti cambiati; ognuno riletto sul file e riportato (giusto, sbagliato, incerto); **nessun cambio sbagliato** |
| K5 | 450 regate del giro «Misura» con B acceso e C spento | riportati i contatti con colpa «17» (attesa: pochi, sotto 10); colpa del pilota non in aumento |
| K6 | 450 regate con B e C accesi | colpe «17» dei rivali al massimo la metà di K5; contatti in tutto ±2%; arrivo mediano dei rivali al massimo +2 s |
| K7 | Parte D | il terzo contatto dell'oss. 159 citato con la 12; nessun altro verdetto del banco cambia colpevole |

Le soglie non si cambiano dopo aver visto i numeri senza dirlo; un numero fuori fascia si riporta com'è. Semi delle 450 regate: quelli della voce 109 per il confronto con la 1.4.0; se una soglia si sceglie, conferma su semi mai guardati (regola dei semi).

## 5. Rischi

- **Rotta propria stimata male:** nelle raffiche e dopo una boa la barca può orzare per buone ragioni; G17 e la regola «nel dubbio la 11» (caso 14) limitano gli errori; K4 li cerca sui contatti veri.
- **Il giocatore può prendere colpe nuove** quando è lui a superare da sottovento e orza: è giusto per il regolamento, ma va detto nel verdetto («regola 17: venuto da dietro, eri più all'orza della tua rotta verso la boa») e in una lezione o nel glossario (testo da verificare, principio 4).
- **La guida (C) può rendere i rivali più lenti** quando superano da sottovento: K6 guarda l'arrivo.
- **Cambiano i confronti al bit** delle regate quando C si accende (non con la sola B, se i rivali non toccano): riferimenti nuovi per `regole_15_16`, `regola18`, `coach`, `storico_rivali`, `freccia`.
- **Con la 114 A:** la 17 vale solo dopo lo sparo, quindi non tocca la guida prima del via.

## 6. Costo e ordine

Opus. Passo A (solo banco, il gioco non cambia), poi B con le sue misure (un giro mirato: banco dei casi, registrazioni, 450 regate), poi C e D; giro completo a fine lavoro. Collaudi da toccare: `collaudo_casi.py` (riferimento nuovo con le scene `c159`, `c159b`, `c17v`), i confronti al bit se C entra.

**Da Ale serve:** il via (anche solo al passo A, che non tocca il gioco).

## Fonti

F15 (World Sailing, RRS 2025-2028): regola 17, definizioni di rotta propria e di zona, 43.1(a), lette nella copia locale il 4 dicembre 2026. F177 (Case Book 2025-2028): casi 7, 13, 14, 46, 134, letti nella copia locale lo stesso giorno.

## Esito del passo A (4 dicembre 2026, Opus; via di Ale «Via 100 A»; il gioco non cambia)

Letto il file della regata (`registrazioni/regata-20261204-1950-intera.txt`, righe S e B a 10 al secondo) e il codice (`js/regate.js`, 1.4.0). Le scene `c159` e `c159b` nel banco **non le ho fatte**: le cause sono venute fuori dal file e dal codice, e la `c159b` serve solo come collaudo della parte D, se partirà.

**1. Il contatto di Ale (M2): la regola 17 non cambierebbe il verdetto.** L'oss. 159 partiva da un dato sbagliato: la Verde **non aveva girato la boa**. Il file la dà sul lato 1 (bolina) fino a 399,3 s, 34 s dopo Ale (365,4 s). Al contatto (371,9 s) la Verde è a circa 19 m dalla boa, a est e sottovento: per arrivarci deve orzare e virare. La sua rotta propria quindi è **più all'orza** della rotta che teneva. L'orzata da 129° a 81° dal vento (369-371 s) andava verso la rotta propria, non oltre: con la 17 la colpa resterebbe ad Ale. Il verdetto di oggi (11, con la 16.1 «spazio lasciato») resta.
- Da correggere anche un numero dell'oss. 159: Ale poggia di **28°** (da 122° a 150° dal vento) fra 368,6 e 370,3 s, verso la Verde, e comincia a orzare (barra −78) a 370,4 s. L'osservazione diceva 20° fra 369,0 e 369,5 s.

**2. Perché la Verde «cedendo» orza verso Ale (dal codice, confermato dai numeri del file).** In `cedeAvv1b` chi deve cedere prova gli scarti (15, 28, 45, 60°) **partendo dalla rotta che vuole**, che per la Verde era la bolina mure a dritta, perché la boa è sopravento. Gli scarti possibili vanno quindi da circa 64° a 114° dal vento (bolina dei principianti 49-54° più lo scarto). La Verde però era più poggiata, a 122-141°, dopo aver lasciato spazio ad Ale alla boa. Qualunque scarto scelga è un'orzata, cioè un giro verso Ale. I numeri del file tornano: 109° a 370,0 s (bolina + 60) e 81° a 371,0 s (bolina + 28). Non ho capito, invece, perché la Verde fosse scesa a 129° proprio fra 368 e 369 s: probabilmente un altro pezzo della guida (lo spazio alla boa, regola 18), che dal file non si vede. **È un difetto della guida dei rivali, non della giuria**: va con la 105 o con la 114 (macchina a stati: «cedo a X» non deve mai girare verso X).

**3. Il terzo contatto (Rossa-Viola, −29,4 s): causa trovata.** La Rossa **vira** (non stramba) da mure a sinistra a mure a dritta fra −36 e −34 s e finisce dietro la Viola, più veloce (2,3 contro 1,1 nodi), quasi nella sua scia (0,4 m di lato). Al contatto la prua della Rossa ha appena passato la linea della poppa della Viola: per un istante sono «affiancate». La memoria delle precedenze (`aggiornaPrecedenze`) segna allora un cambio di precedenza per la regola 11, con autore la barca più veloce, cioè la Rossa, e la 15 dà la colpa a lei. **Colpevole giusto, regola sbagliata nel testo:** chi tocca da dietro perché è più veloce dovrebbe essere citata con la 12. La correzione D (solo testo) resta piccola.

**Cosa ne segue per la voce 100 (consiglio di Claude, decide Ale):**
- **B e C non hanno più un caso vero.** La 17 col giocatore resta a zero casi su tutte le misure (900 regate, banco F3s, e ora l'oss. 159 riletta). Consiglio: **richiudere la 100 senza la B e la C**, come il 28 novembre, e riaprirla solo con un caso vero riletto sul file.
- **D (testo della 12):** consiglio di farla. È una correzione piccola, il colpevole non cambia; collaudo con la scena `c159b` nel banco.
- **Il difetto della guida (punto 2)** va nella 114 (fase 5), come esempio da rifare nel banco: «chi cede non gira verso l'altra».

**Decisione di Ale (4 dic): voce 100 richiusa** senza B e C; la D (testo della 12) resta come voce piccola in `DA-FARE.md` («Idee per dopo»); il difetto della guida va nella 114.

## Esito della D (4 dicembre 2026, Opus; via di Ale «chiudi e fai la D»): non entrata

- **Scena nuova `c159b`** nel banco dei casi (`tests/banco_casi_scene.py`): la Rossa staccata dietro la Viola, stesse mure, più veloce, 0,2-0,6 m sottovento. Il gioco riproduce il caso: in 7 varianti su 8 colpa alla Rossa con la 15 (una con la 11).
- **Correzione provata** (`sperimentale/voce-100/d.patch`): se l'affiancamento è nato da meno di 0,5 s e prima valeva la 12, il verdetto cita la 12. Solo il testo, la colpa non cambia. Banco intero su GitHub (giro 47418777065): `c159b` da 15 a 12 in 7 varianti su 8 come voluto, le altre 37 scene identiche **tranne `c53c`**.
- **`c53c` è il caso ufficiale 53 del Case Book** (F177): L arriva da dietro sottovento, si sovrappone e tocca W subito dopo; la decisione dice che L infrange la **15**. La correzione lo faceva diventare 12, quindi **contraddice la fonte**. Il terzo contatto dell'oss. 159 è lo stesso schema: **la 15 citata dal gioco è giusta**, e la lettura del passo A («dovrebbe essere la 12») era sbagliata.
- **Il gioco non cambia.** La scena `c159b` resta nel banco con la 15 attesa, come controllo.
