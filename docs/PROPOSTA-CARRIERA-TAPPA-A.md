# Proposta: carriera, tappa (a) — 4 regate con lo scarto e finale nuova

**Voce 103, tappa (a) di `archivio/CARRIERA-28nov.md` §11 (punto 0, variante di Ale del 28 nov 2026). Fermata 1, scritta il 28 novembre 2026 (Opus). Nessuna riga di codice ancora.**

## 1. Cosa si chiede (`archivio/CARRIERA-28nov.md` §2)

- **Tappe, trofei e finale: 4 regate con lo scarto** (oggi le regate lunghe sono 3, senza scarto). I trofei non esistono ancora (tappa c): oggi vale per il torneo singolo, che diventerà il trofeo.
- **Finale nuova:** ci vanno **i primi 6 del nazionale**, te compreso se ci sei; **subito a fine stagione, prima delle offerte degli sponsor**. Se non ci sei la corrono i rivali «a numeri» e ti arriva il campione.

Fuori da questa tappa (restano com'è oggi): sponsor a scala e gradino 4 «titolo in finale» (tappa b), trofei (c), curriculum e fine della strada del merito (d), zonale da 12 (b).

## 2. Cosa c'è già nel codice (`js/regate.js`)

- Il torneo di **4 regate con lo scarto c'è già** (`TOR_N = 4`, scarto della peggiore dalla quarta, parità A8): lo usano le regate corte (con `#collaudo`). Le regate lunghe usano `TOR_N_LUNGO = 3`. Ogni torneo si ricorda quante regate ha (`T.n`).
- Formati per numero di regata, già scritti per 4: 1 bastone e 2 triangolo con la penalità sul punteggio, 3 bastone e 4 triangolo coi giri di penalità.
- La marcatura scatta nell'ultima regata (`T.ris.length === torN(T) - 1`) e calcola il duello con `torSerie`, che conta già lo scarto.
- La finale: torneo a 6 barche, 5 rivali = i meglio piazzati del nazionale (`progress.finaleRivali`, già «primi 6, tu compreso»), ma **il diritto è solo per i primi 3** e si corre quando si vuole; le offerte degli sponsor escono **alla chiusura dell'ultima tappa** (`stChiudiTappa` → `spFineStagione`). L'albo d'oro segna solo le finali corse da te.

## 3. Il modello (il più semplice plausibile)

**A. Quattro regate lunghe.** `TOR_N_LUNGO` da 3 a 4: un torneo lungo nuovo ha 4 regate e lo scarto. Tutto il resto (punti, scarto, formati, marcatura, salvataggio dopo ogni regata) è il codice che c'è. Un torneo **già cominciato** con 3 regate finisce con 3 (come oggi per i tornei corti nati prima della 1.3.26); una stagione già cominciata ha le tappe nuove a 4 regate (la classifica del circuito conta i posti, non i punti: le tappe miste non la falsano).

**B. Finale ai primi 6, subito.** Alla chiusura dell'ultima tappa del nazionale (solo carriera):
- **sei fra i primi 6:** si apre la finale (pulsante «Corri la finale» nella schermata di fine stagione, e nel riquadro del torneo); le offerte degli sponsor **non escono ancora** e «Inizia la stagione» resta spento con la scritta «prima la finale». Il riquadro dello sponsor dice «le offerte arrivano dopo la finale». La finale si salva dopo ogni regata come oggi; si può chiudere il gioco e riprenderla.
- **finita la finale** (o **ritirandoti**: sei 6°, come il ritiro da una tappa ti fa ultimo): albo d'oro aggiornato, poi `spFineStagione` con i dati della stagione (gli obiettivi di oggi non guardano la finale: lo farà la tappa b).
- **non sei fra i primi 6:** la finale la corrono i 6 primi «a numeri», con un'estrazione sola nello stesso modo delle batterie che non corri (`stEstrai`, peso e^(ST_B·forza), ST_B già tarato nella 1.2.36); il vincitore entra nell'albo (con «non c'eri» al posto del tuo posto) e il gioco lo dice nella schermata di fine stagione («Finale: ha vinto X»). Poi subito le offerte.
- Il **gioco libero** resta com'è (principio 2): la finale si apre quando si vuole, coi 5 meglio piazzati o i 5 con più doti; cambiano solo i testi («primi 6»).

**C. Salvataggi vecchi.** Chi ha già il diritto della 1.3.82 (`progress.finale = true`, offerte già uscite) lo tiene com'è: la finale si corre ancora e le offerte non si rifanno. Il segno «sponsor in attesa della finale» è una chiave nuova del salvataggio, che i salvataggi vecchi non hanno. La stagione con un amico (solo zonale) non cambia forma: il torneo di ognuno è solo nella sua batteria, quindi `ST_FORMA` resta 1.

**D. Testi.** Tutte le scritte «tre regate» / «con tre regate niente scarto» del gioco: riquadro del torneo, menu di Deriva, benvenuto, lezione 21 e il suo ripasso, glossario («Scarto»), testi della finale e della fine del nazionale («fra i primi 6: si corre subito la finale»). La lezione 21 cambia solo dove parla di numero di regate e scarto (senza numeri di versione nei testi); il resto della lezione si rifà, se serve, con la tappa (b).

**Costanti nuove:** nessuna. Cambia `TOR_N_LUNGO` (3 → 4, scelta di Ale) e il posto per la finale (3 → 6, scelta di Ale). **Semplificazione dichiarata:** la finale senza di te è un'estrazione sola, non 4 regate simulate (come le batterie a numeri).

## 4. Criteri e soglie (scritti prima; sono attese nostre)

| # | Cosa | Come si misura | Soglia |
| --- | --- | --- | --- |
| A1 | Torneo lungo nuovo (pagina senza `#collaudo`) | `torNuovo()` | `n = 4`, 4 regate, formati 1-4 come §2 |
| A2 | Torneo lungo intero col pilota | `collaudo_percorso_lungo.py` P2, **3 tornei, semi fissi**, Chromium e Firefox | 3 su 3 finiscono dopo la 4ª regata; ogni barca ha uno scarto; totale = somma − peggiore, ricalcolato a mano |
| A3 | Tornei già cominciati | torneo salvato con `n = 3`; torneo salvato senza `n` | il primo finisce a 3 senza scarto; il secondo resta a 4 corte con scarto |
| A4 | Marcatura solo all'ultima | nei tornei di A2 e in 20 tornei corti di `collaudo_finale` | 0 marcature nelle regate 1-3; **almeno 1** caso di marcatura nella 4ª (se 0, il controllo non ha misurato: si costruisce un caso) |
| B1 | Diritto alla finale | `collaudo_nazionale.py` Z3n, 20 stagioni | diritto ⇔ posto ≤ 6, 20 su 20; **almeno 1 stagione con posto 4-6 e 1 oltre il 6** (se mancano, si aggiungono stagioni costruite) |
| B2 | Subito, prima degli sponsor | 10 stagioni nazionali in carriera chiuse fra i primi 6 (costruite) | prima della finale: 0 offerte, «Inizia la stagione» spento, finale apribile, 10 su 10; dopo la finale: offerte uscite (almeno 2, almeno una zonale, regola di oggi), 10 su 10 |
| B3 | Ritiro dalla finale | 5 delle 10 di B2 | sei 6°, albo + 1, offerte uscite, 5 su 5 |
| B4 | Finale a numeri | 10 stagioni chiuse oltre il 6° posto; più 1000 estrazioni a semi fissi | offerte subito e albo + 1, 10 su 10; vincitore sempre fra i primi 6 della classifica, 1000 su 1000 |
| B5 | Finale corsa davvero | `collaudo_finale.py` (10 finali) e `--lungo` (10 finali da 4 regate lunghe) | 10 su 10 finiscono, posto salvato = classifica, diritto consumato |
| C1 | Salvataggio della 1.3.82 col diritto e le offerte già uscite | salvataggio costruito | finale apribile, offerte non duplicate, «Inizia la stagione» come oggi |
| C2 | Stagione con un amico | `collaudo_stagione_amico.py` | verde come oggi |
| D1 | Testi | `grep` su `js/` di «tre regate», «niente scarto», «primi 3» riferiti a finale e torneo | 0 rimasti (fuori dai commenti) |
| D2 | Pannello | riquadro del torneo della finale a 6 barche con R1-R4 e la scritta dello scarto, e schermata di fine stagione con «Corri la finale», a 1360x650 | nessun pixel di eccesso |
| N | Non-regressione | `polare.js`, `raffiche_e_virate.js`, `impronta1b.js`, `collaudo_versione.py`, `controllo_commenti.py` | identici / verdi (il motore non si tocca) |

Più, come sempre, una prova in pagina caricata come la carica un giocatore (senza `#collaudo`): una tappa lunga che parte da 4 regate. Collaudi collegati da aggiornare: `collaudo_percorso_lungo` (P1-P2 dicevano 3), `collaudo_finale` (`--lungo` a 4), `collaudo_nazionale` (Z3n a 6), `collaudo_sponsor` (offerte dopo la finale), `collaudo_carriera_intera` (se passa dal nazionale). Giro completo su GitHub a fine lavoro.

Nessuna taratura, quindi niente regola dei due gruppi di semi: sono controlli di logica, con risultati esatti.

## 5. Fonti

- F15 (regolamento di regata), appendice A: punti bassi, scarto, parità (A2, A8); già usata nel codice dalla 1.0.34. Quante regate servono per lo scarto lo decidono le istruzioni di regata: «dalla quarta» è la scelta del gioco, già dichiarata.
- F117-F118: campionato annuale delle classi giovanili (già in `CARRIERA.md`). La finale coi primi 6 è una scelta di gioco, non una copia di un formato reale: si dichiara come semplificazione, nessun titolo che sembri ufficiale (principio 5; il posto resta inventato, «Baia delle Sette Vele»).

## 6. Rischi

1. **Durata.** Una tappa passa da circa 30 a circa 40 minuti; a fine nazionale, se sei fra i primi 6, altri 40 minuti di finale prima di vedere gli sponsor (si può interrompere fra una regata e l'altra). Ale lo sa (`archivio/CARRIERA-28nov.md` §2).
2. **Lo scarto rende più leggeri un ritiro o una squalifica** in una regata: è il motivo per cui esiste. Gli obiettivi di sponsor che contano le tappe lasciate non cambiano (si lascia una tappa intera, non una regata).
3. **Marcatura più rara:** con lo scarto il duello che decide la classifica all'ultima regata può esserci meno spesso. Si conta (A4) e si riporta il numero, senza correggere qui.
4. **Collaudi lunghi più lenti** (`collaudo_finale --lungo`: 40 regate lunghe invece di 30): vanno su GitHub.
5. **Stagione a cavallo della versione:** tappe già fatte a 3 regate e tappe nuove a 4 nella stessa stagione. Dichiarato nel `CHANGELOG.md`.
6. **Finale «obbligatoria» prima degli sponsor:** chi non vuole correrla deve ritirarsi (6°). È la regola chiesta; il ritiro lo dice con una conferma.

## 7. Dopo il via (fermata 2)

Una versione (1.3.83): A, B, C, D; collaudi collegati uno per volta col freno, poi giro completo su GitHub; `IL-GIOCO.md`, `CARRIERA.md` (§9: «fatto» sulle due righe), `CHANGELOG.md`, `STATO.md`. Modello: Opus per B (stagione e sponsor), i testi possono andare con Sonnet.
