# Portare la carriera aperta nel gioco (voce 185, `CARRIERA.md` §10 punto 1)

Proposta del 14 dicembre 2026, notte (fermata 1). **Nessun codice in `js/` prima del via.** È il conto del codice e l'ordine dei lavori; ogni passo avrà poi la sua proposta corta con le due fermate.

## 1. Il fatto che decide tutto

Nel gioco c'è **una barca sola, la Deriva**. Quasi tutto quello che rende «aperta» la carriera ha bisogno di **almeno due barche**: le offerte del circolo e delle squadre, la barca come casa, la porta (regata di prova sulla barca sopra), la fortuna (una regata sulla barca sopra), l'affidabilità (mollare una tappa per una porta), l'albo nell'altro ruolo, il prodiere. Con la Deriva sola resta: **l'anno corto, la finale da 3, il riassunto dell'anno, il curriculum, il Coach del circolo, i rivali che cambiano.**

Detto chiaro: **il primo passo nel gioco sarà una Deriva «più ordinata», non ancora la carriera aperta.** La carriera aperta si sente quando entra il Fiocco. Va bene farlo in quest'ordine (serve comunque, e toglie il codice di novembre che sparirà), ma Ale non deve aspettarsi le scelte della carta finché non c'è la seconda barca.

## 2. Il conto del codice (letto il 14 dic, mappe dei file e righe contate)

| Parte del gioco di oggi | Dove | Righe circa | Cosa succede |
|---|---|---|---|
| Stagione zonale e nazionale (batterie, «a numeri», amico, file) | `regate.js` 2638-2893 | 255 | **si riscrive**: un campionato da 16, 4 batterie da 4, tappe da 2 regate senza scarto; `ST_B` (forza delle batterie «a numeri») va ritarato perché la tappa è di 2 regate e non di 4 |
| Sponsor a contratto (gradini, obiettivi, offerta del Fiocco scritta) | `regate.js` 2893-3006 | 113 | **esce dalla Deriva** (sponsor solo sul Gennaker). Si toglie; resta nella storia di git per quando arriverà il Gennaker, con regole diverse |
| Finale (6 barche, 4 regate, diritto, offerte dopo la finale) | `regate.js` 2148-2444 | 296 | **si adatta**: 3 regate, primi 6 del campionato; il legame con gli sponsor (`finaleSp`) sparisce |
| Torneo (4 regate, scarto, regata leggera) | `regate.js` 2112-2148 | 36 | in carriera la tappa diventa da 2 regate; **nel gioco libero il torneo da 4 resta com'è** (scelta di Claude: meno cambi, principio 2) |
| Allenamento (una regata sola) | `regate.js` 2444-2509 | 65 | **si riusa** per la regata singola dell'albo |
| Punti di Deriva, «Deriva superata», attestato, file della carriera | `gioco.js` 251-346 | 95 | «Deriva superata» **tolta nella 1.4.94**; punti, attestato e file restano |
| Menu e salvataggi | `gioco.js` 346-493, `index.html` | circa 30 righe toccate | nuove schermate: calendario dell'anno, riassunto, curriculum |
| Collaudi | `tests/` | 16 file leggono stagione o sponsor | `stagione`, `stagione_amico`, `finale` (×3), `carriera` (×3), `bacheca`, `torneo` da adattare; `nazionale`, `nazionale_amico`, `sponsor` da togliere (vanno in `archivio/`) |

**In tutto:** circa 400 righe riscritte o tolte su 3142 di `regate.js`, un centinaio in `gioco.js`, 3 collaudi tolti e una decina adattati. È un lavoro grosso quanto la stagione zonale e il nazionale insieme (1.2.36-1.2.39), cioè 4-5 versioni. Il motore, la guida dei rivali e la giuria **non si toccano**: i controlli al bit (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js`) devono restare uguali.

## 3. L'ordine proposto (Deriva, passo D)

Ogni pezzo è una versione con le sue due fermate. In parentesi quanto pesa.

1. **D1 — L'anno corto in carriera** (grosso). Campionato unico da 16, 4 tappe da 2 regate senza scarto, finale dei primi 6 da 3 regate; zonale, nazionale e sponsor fuori dalla carriera; salvataggi vecchi convertiti (§4). Con un amico: stessa cosa, `ST_FORMA` da 1 a 2 (i file vecchi rifiutati con un messaggio chiaro).
2. **D2 — L'anno si vede** (medio). Calendario dell'anno (tappe, finale in vista, giorni liberi), riassunto di fine anno con il Coach, anni contati; dal 10° anno «ritirati» con il curriculum nell'albo.
3. **D3 — Il curriculum** (medio). I valori a fasce; all'inizio **solo 3 a schermo** (risultati, correttezza, preparazione: riflessione 23.5), gli altri due quando c'è il Fiocco.
4. **D4 — La regata singola della Deriva** (piccolo, riusa l'allenamento). Una regata da 6 in un giorno libero, con un perché detto (§5, domanda 2).
5. **D5 — Il Coach del circolo** (piccolo, testi). Il Maestro del circolo al posto dell'Esigente in Deriva (voce 141).
6. **Dopo, con la Fase 5 dei rivali:** il mondo che si muove (voce 82: crescono, smettono, arrivano giovani).
7. **Il Fiocco** (passo F): barca nel gioco dal prototipo, prodiere, e solo allora offerte, porte, fortuna, affidabilità, barca come casa, albo nell'altro ruolo. È lì che arriva la carriera della carta.

## 4. Salvataggi vecchi (proposta di Claude)

Le carriere salvate hanno stagioni zonali o nazionali a metà, contratti, finali in attesa. Proposta: **si tengono la Scuola, il brevetto, le lezioni e le medaglie di Deriva; la carriera di Deriva riparte dall'anno 1** con una riga che lo spiega. Tenere il codice vecchio solo per finire una stagione di prima vorrebbe dire tenere zonale, nazionale e sponsor vivi per mesi. I record di Ale si azzerano senza chiedere; **Lucio** va avvisato (o gli si lascia il file della carriera di prima, scaricabile, come ricordo).

## 5. Domande per Ale (una per volta)

1. **Cosa vuol dire «Deriva superata» quando il Fiocco non c'è?** Oggi: primi 3 dello zonale, o per merito. Proposta: **una finale del campionato fra i primi 3** dà la porta del Fiocco «scritta» (come oggi l'offerta scritta dello sponsor), che diventerà vera quando entra il Fiocco; il merito sparisce. **Chiusa il 14 dicembre: si toglie. Tolta nella 1.4.94.**
2. **La regata singola in Deriva:** in Deriva c'è un ruolo solo, quindi l'albo «nell'altro ruolo» non esiste. Proposta: **un trofeo da 6 in un giorno libero**, che vale solo per l'albo e il curriculum (nessuna porta, nessuna promessa). Oppure niente singole finché non c'è il Fiocco.
3. Va bene **D1 per primo**, sapendo che è il pezzo più grosso e che cambia tappe e finale che Ale e Lucio conoscono?

## 6. Criteri per D1 (attese nostre, scritte prima)

| | Criterio | Soglia |
|---|---|---|
| G1 | un anno intero in carriera col pilota (4 tappe da 2 + finale da 3) finisce senza errori della pagina | 20 anni su 20, semi fissi, Chromium e Firefox |
| G2 | il gioco e la simulazione dicono la stessa cosa: quota di finali del pilota «a numeri» nel campionato da 16, contro la stessa forza in `corto.js` | scarto entro 10 punti percentuali, su 200 stagioni (giro «Misura» su GitHub) |
| G3 | `ST_B` ritarato sui semi 1-10 e confermato su 11-20 (regola dei semi) | come per la 1.2.36 |
| G4 | salvataggi vecchi: 3 file di prova (zonale a metà, nazionale con contratto, finale in attesa) si caricano senza errori e tengono Scuola e brevetto | 3 su 3 |
| G5 | gioco libero invariato: torneo da 4, regate lunghe, allenamento | identici al bit con lo stesso seme (`collaudo_torneo`, confronto con la 1.4.38) |
| G6 | con un amico: due pagine con lo stesso codice danno la stessa classifica del campionato | 10 codici su 10 |
| G7 | pannello e schermate a 1360x650 senza eccesso | 0 pixel |
| G8 | motore, rivali e giuria non toccati | `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` al bit |

## 7. Rischi

- **Tappe da 2 regate senza scarto e rivali non ancora sistemati (Fase 5):** una regata storta per un contatto della guida dei rivali pesa il doppio di oggi. Da guardare nelle prime regate di Ale e Lucio.
- **Costanti nuove senza fonte:** dimensione del campionato e tappe sono decise da Ale; `ST_B` si ritara; tutto il resto (affidabilità, porte) non entra in D1.
- **Ordine rispetto al piano:** `DA-FARE.md` mette la carriera (Fase 7) dopo i rivali (Fase 5). D1 tocca solo calendario e classifiche, non la guida, quindi si può fare prima; il mondo che si muove (82) invece aspetta la Fase 5.
- **Lavoro buttato:** zonale, nazionale e sponsor (circa 370 righe e 3 collaudi, fatti a metà novembre) escono dalla carriera. È il costo già indicato nella riflessione 23.4 della proposta della carriera aperta.

## Aggiornamento del 14 dicembre 2026 (decisione di Ale)

La carriera nuova si sviluppa in parallelo nella versione di prova (`?prova`, dalla 1.4.39, salvataggi a parte) e diventa pubblica solo quando i tre livelli sono giocabili; poi la si dà a Lucio e Massimo. Cambia la domanda 3: partire dalla stagione nuova non tocca più chi gioca la versione pubblica, e i salvataggi della prova si possono ricominciare senza danni. Nel codice: le parti della carriera nuova sono dietro `PROVA`; le cose in comune (coach, schermate) per tutti.

**Rivali misti (Ale, 14 dic):** nel campionato esperti e principianti corrono insieme. Oggi il livello è uno per regata (`T.liv`, `R.liv`: guida dei rivali, lato forte visto o no); con la flotta mista diventa di ciascun rivale. Da misurare in D1 che con un solo livello la regata resti identica al bit. Da decidere: tappe da 4 barche (16 in 4 batterie) o da 6 (18 in 3 batterie).
