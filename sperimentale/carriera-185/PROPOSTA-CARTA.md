# Prototipo di carta della carriera (voce 185, `CARRIERA.md` §10 punto 0)

Proposta scritta il 13 dicembre 2026 (fermata 1). Nessun codice prima del via di Ale. Non tocca `index.html` né `js/`.

## A cosa serve

Ale e Lucio **giocano dieci anni di carriera in un quarto d'ora**, senza regate, per capire se le scelte sono interessanti prima di scrivere il codice vero. La simulazione misura le regole, ma usa robot che non imparano (§23 punto 1): qui al posto del profilo sceglie una persona.

## Com'è fatta

Una pagina `sperimentale/carriera-185/carta.html`, che si apre col doppio clic, anche in Firefox. Testo e pulsanti, niente disegni.

1. **All'avvio:** il talento (bravo, medio, scarso; [proposta]: lo sceglie il giocatore, perché senza regate la bravura non si vede) e il **numero del mondo** (il seme). Con lo stesso numero Ale e Lucio hanno gli stessi rivali, le stesse fortune e le stesse offerte possibili, e possono confrontare dove li hanno portati le scelte.
2. **Inizio anno:** le offerte di stagione, ognuna con **la causa detta**. Esempi:
   - circolo: «il circolo ti iscrive sempre»;
   - la tua barca: «sei della barca del Fiocco: ti richiamano da prodiere, dove sei più forte»;
   - squadra o sponsor: «ti hanno visto nella finale della Deriva»;
   - notato: «hai vinto il titolo della Deriva: ti chiamano al timone del Fiocco»;
   - fortuna: «un timoniere del Gennaker si è ritirato: chiamano te»;
   - sfortuna, prima delle offerte: «la squadra ha chiuso: non dipende da te».

   Si sceglie con un clic. Se ce n'è una sola, si legge e si va avanti.
3. **Durante l'anno**, finestra per finestra: le tappe danno i posti nella batteria e la classifica; le regate singole arrivano quando arrivano (prova, prestito, trofeo, rimedio), con il motivo. Se una cade sul giorno di una tappa, la pagina lo dice: «salti la 3ª tappa; sulla tua barca vuol dire **mollare**, e se ne ricordano per circa due anni». La finale arriva se sei fra i primi 6.
4. **Fine anno:** un riassunto di 4-5 righe: dove sei arrivato, le barche tue, chi è salito o ha smesso, e il curriculum a fasce (scarsa, discreta, buona, ottima). Solo i due valori che il modello calcola: **risultati** e **affidabilità**. Correttezza, costanza, preparazione e il Coach non ci sono, e la pagina lo scrive.
5. **Dopo dieci anni:** la carriera in una tabella (anno, barca, ruolo, posto, finali, titoli), e il pulsante «rigioca lo stesso mondo».

Un interruttore «mostra i numeri», spento all'inizio, fa vedere reputazione, visibilità e bravura: serve ad Ale per capire una causa che non lo convince.

## Il motore

**I numeri sono quelli di `corto.js`, che non si tocca.** Accanto c'è `carta.js`: la stessa simulazione divisa in passi (inizio anno, finestra, fine anno) che si fermano dove c'è da scegliere. Le scelte arrivano da fuori: dal giocatore nella pagina, dalle regole dei profili nel controllo. τ 12 e le altre costanti come in `MODELLO-CORTO.md`; **nessuna costante nuova**, solo testi.

I rivali sono «Rivale 1…16» per barca: i nomi aspettano le liste di Ale (`CARRIERA.md` §10 punto 4).

## Criteri (soglie scritte prima, attese nostre)

| | Criterio | Soglia |
|---|---|---|
| P1 | **stessi numeri di `corto.js`:** `carta.js`, guidato dalle regole degli 8 profili, dà carriere identiche (confronto del JSON intero) a `corto.js` | 200 semi × 3 talenti × 8 profili = 4800 carriere, **tutte** uguali; controprova: con un cambio voluto in `carta.js` il confronto deve fallire |
| P2 | **ogni offerta e ogni colpo ha la sua causa:** nessun testo vuoto o «undefined» | 0 su 4800 carriere, e il controllo conta quante cause ha letto (devono essere più di 0 per ogni tipo: circolo, barca, squadra, sponsor, notato, fortuna, sfortuna, prova, prestito, trofeo, rimedio, mollata, barca persa) |
| P3 | **dieci anni stanno in un quarto d'ora:** clic per anno, contati sulle carriere col profilo «caso» | mediana ≤ 4, 90° percentile ≤ 7 |
| P4 | **ci sono scelte vere:** anni con almeno due strade (2 o più offerte di stagione, oppure una regata singola sul giorno di una tappa) | bravo ≥ 50% degli anni, medio ≥ 30%; scarso solo informazione (si sa già che ha quasi solo il circolo) |
| P5 | **la pagina gira come la apre Ale:** un collaudo in Chromium e Firefox gioca 10 anni con clic a caso su 20 semi | nessun errore in console, nessuna schermata bloccata, niente fuori dalla finestra a 1360×650 |

P1-P4 sono controlli in Node, veloci. P5 col freno, uno per browser.

**Il criterio vero lo dà Ale giocando**, e non si misura qui. Domande per dopo, da scrivere in fondo a questo file:
1. Quanto ci hai messo?
2. Quante volte hai esitato davvero fra due offerte?
3. Hai capito sempre perché arrivava un'offerta o un colpo? Quale no?
4. Cosa hai saltato senza leggere?
5. Ti è venuta voglia di rigiocare lo stesso mondo con altre scelte?
6. Cosa mancava (nomi, Coach, regate vere)?

Lucio fa lo stesso in Firefox, con lo stesso numero del mondo.

## Rischi

- **Le regate come numeri sono piatte:** «2° e 3° in batteria» non emoziona. È voluto: si giudicano le scelte, non le regate.
- **Il rimedio è frequente** (circa 5 per carriera, §23): giocando potrebbe stancare. Se succede si annota, senza cambiare il modello qui.
- **Lo scarso ha quasi solo il circolo:** da scarso il prototipo sarà noioso. È il comportamento deciso (chi non vince resta in Deriva), ma potrebbe dire che serve qualcosa anche lì.
- **Il titolo del Gennaker è raro** (7-10% dei bravi che salgono): in una partita di prova quasi nessuno lo vedrà. K2 è chiuso da Ale.
- Dividere `corto.js` in passi senza cambiare un numero non è banale (i flussi di numeri a caso devono restare uguali). P1 serve a questo: se non passa al bit, la pagina non si consegna.

## File

- `carta.js`: il motore a passi.
- `carta.html`: la pagina.
- `controllo_carta.js`: P1-P4 (`node controllo_carta.js`).
- `collaudo_carta.py`: P5.

Lavoro: una sessione. Opus per `carta.js` e P1, Sonnet basta per la pagina.

## Due scelte di gusto per Ale

1. ~~Il talento lo sceglie il giocatore oppure è nascosto?~~ **Ale (13 dic): «sono medio, si vede dalle registrazioni».** Controllato sulle sue regate (cartella `registrazioni/`, 104 con il suo posto finale):
   - contro gli **esperti**, flotta da 6: arrivato 6 volte, posti 5, 4, 3, 3, 6, 4 (media 4,2 su 6), più 6 regate senza arrivo, tutte chiuse fra 73 e 164 s, prima che arrivasse qualunque barca (partenze provate e lasciate: non contano);
   - contro i **principianti**: media 3,3 su 6 (8 regate) e 2,4 su 4 (51 regate), cioè a metà flotta.

   In `corto.js` la prima stagione in Deriva finisce in media al 5,6° posto su 16 per il bravo, all'11,3° per il medio, al 14,7° per lo scarso. Messi sulla stessa scala (0 = primo, 1 = ultimo): bravo 0,31, medio 0,69, scarso 0,91, **Ale contro gli esperti 0,63**. È vicino al medio. Limiti: gli esperti del gioco non sono per forza i rivali del campionato del modello; sono solo 6 regate, fra il 25 novembre e l'8 dicembre. **Il prototipo parte da medio**; la scelta resta per chi vuole provare un altro talento (Lucio, o una seconda partita).
2. ~~Numeri nascosti o a vista?~~ **Ale (13 dic): «Nascosti»**, con l'interruttore «mostra i numeri».

## Esito (13 dicembre 2026, dopo il via di Ale)

Fatto: `carta.js`, `carta.html`, `controllo_carta.js`, `collaudo_carta.py`. `index.html` e `js/` non toccati.

| | Misurato | Soglia | |
|---|---|---|---|
| P1 | 4800/4800 carriere uguali al bit a `corto.js` (semi 1-200), e 4800/4800 sui 201-400; il mutante (peso delle singole 0,16) cambia 243 e 197 carriere | tutte uguali, mutante trovato | passa |
| P2 | 626 447 testi letti (627 934 sui 201-400), 0 vuoti o rotti; tutti i 13 tipi visti più volte (il più raro: sfortuna, 796) | 0 vuoti, tutti i tipi visti | passa |
| P3 | clic per anno col profilo «caso»: mediana 3, 90° percentile 5, massimo 8 | ≤ 4 e ≤ 7 | passa |
| P4 | anni con una scelta vera: bravo 87,5%, medio 76,4% (76,8%), scarso 53,2% (55,2%) | ≥ 50% e ≥ 30% | passa |
| P5 | 20 mondi, 10 anni ciascuno, metà col mouse e metà coi tasti: 200 anni su 200, 0 errori, 0 schermate fuori da 1360×650, in Chromium e in Firefox (col freno: picco 37 °C) | come detto | passa |

Cosa non convince:
- **P4 si misura coi profili robot**, non con una persona: dice che le strade ci sono, non che la scelta sia interessante. Quello lo dice Ale giocando.
- Lo scarso ha una «scelta vera» nel 53% degli anni, più di quanto pensassi: quasi sempre è una regata singola nel giorno di una tappa, non un'offerta di stagione.
- **Il rimedio è frequente:** nelle prove a mano un anno sul Fiocco andato male ne ha portati 3. È il modello (`corto.js`), non la pagina: si annota e si guarda giocando.
- Le fotografie hanno trovato un difetto che il collaudo segnava solo come informazione: il riassunto di fine anno ripeteva tutto il diario e scorreva, nascondendo il titolo. Corretto: al centro solo le righe importanti, le tappe nel diario. Dopo la correzione nessuna schermata scorre.
- Il «numero del mondo» dà lo stesso mondo solo **con lo stesso talento** (in `corto.js` il talento entra nel seme). Ale e Lucio confrontano solo se giocano tutti e due da medio. La pagina lo dice.
- I risultati sono a fasce che ho scelto io (dichiarate): la reputazione migliore sotto 30 scarsa, sotto 55 discreta, sotto 80 buona; l'affidabilità 100 ottima, da 85 buona, da 70 discreta. Si vedono soltanto, non cambiano niente.

## Risposte di Ale dopo aver giocato

**Prima partita (13 dic sera), medio:** 5 minuti. 89 regate, 1 finale (2° sul Fiocco al 5° anno), nessun titolo; dal 6° anno prodiere sul Gennaker fra l'11° e il 15° posto; nessuna mollata.
- «A volte capivo le offerte, a volte no»: non capiva perché mollare una tappa, già sul Gennaker, per una regata singola (coppa? più facile? prova per uno sponsor?). Le ha sempre rifiutate, pensando che gli avrebbero solo ridotto la reputazione. **Era giusto:** sul Gennaker gli inviti arrivano solo da barche sotto, e saltare la tappa non conviene quasi mai; la pagina non diceva cosa si guadagna e cosa si perde.
- «Corro contro 8 avversari? non si capisce» e «non abbiamo regate da 8 barche».

**Corretto subito:**
- ogni invito dice a cosa serve (solo la reputazione su quella barca, metà di una tappa, e se va male la abbassa; non è più facile; il trofeo non dà titoli) e cosa costa saltare la tappa (vale come un 5° posto in una batteria da 4);
- quante barche ci sono, ovunque: batteria da 4 (tu e 3 rivali), campionato 16, finale 6, regata singola 6;
- **la regata singola passa da 8 a 6 barche anche in `corto.js`** (`RIVALI_SINGOLA = 5`), come torneo e Allenamento del gioco. Rimisurato (`corto3-conferma-…`): sempre 7 su 10, nessun criterio cambia esito; numeri spostati al più di 0,3 punti (K3 46,8→47,1% e 45,4→45,3%; K7 57,6→57,4%). P1-P5 rilanciati: passano.

**Resta per la proposta del gioco:** inviti che non hanno senso (una barca sotto nel giorno di una tappa, quando si è già in alto) vanno tolti o devono dare qualcosa di vero? Da decidere con Ale.

**Seconda partita (13 dic sera), medio:** Ale ha incollato il diario, senza commenti. Riletto:
- **Difetto della pagina, corretto:** la classifica dopo ogni tappa si scriveva a metà tappa, prima che corressero le altre batterie. Per questo diceva «16° su 16» dopo l'ultima tappa e poi «Campionato: 12°». Sbagliava in 1760 anni su 3000 (100 semi, i 3 talenti, profilo «caso»); dopo la correzione 0 su 3000. I numeri non c'entravano: P1 è sempre 4800 su 4800.
- **Regate per farsi notare:** fino a 4 in un anno (anno 9), quasi sempre 5° o 6° su 6 da medio in Deriva al primo anno. È il modello (dopo ogni tappa fra gli ultimi 4, con probabilità 0,5): è il rischio già scritto sopra, da guardare con Ale.
- Il resto torna: salita al Gennaker al 7° anno (fortuna), sponsor perso per sfortuna all'8°, tappa saltata per il trofeo (dall'8° al 14° posto).

**Ale dopo la seconda partita:** «non avevo capito di andare in finale, l'ho visto dopo; non ho la percezione che sto facendo una stagione e che sta arrivando qualcos'altro… si confonde». **Corretto (scelta di Claude):**
- calendario della stagione sempre in vista al centro: 4 tappe col posto in batteria e la classifica, la finale, la classifica di adesso con «in finale vanno i primi 6 (ti mancano N posti)»;
- gli inviti dicono quando arrivano («fra la 2ª e la 3ª tappa», «nel giorno della 4ª tappa»);
- una fermata nuova, «Sei in finale!», prima delle 3 regate: il titolo lo vince chi vince la finale, non il primo in classifica;
- «Campionato» diventa «classifica delle 4 tappe», per non confonderla con la finale.

Misure dopo: P1 4800/4800; P3 clic per anno, mediana **4** (era 3: la fermata della finale), 90° percentile 5, soglia ≤ 4 e ≤ 7; P5 in Chromium e Firefox con 71 schermate «sei in finale» viste, 0 errori, 0 pixel fuori.
