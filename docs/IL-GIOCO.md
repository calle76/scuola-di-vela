# Il gioco, in una pagina

**Scritto il 6 novembre 2026. Se un altro documento dice una cosa diversa, vale questo** (è il passo 7 di `PROPOSTA-RIORGANIZZAZIONE.md`). **Sulla carriera (stagioni, sponsor, trofei, curriculum, rivali) vale `CARRIERA.md` (28 nov 2026), anche dove questa pagina dice altro.** Il dettaglio delle decisioni sta in `DECISIONI.md`, lo stato delle versioni in `CHANGELOG.md`.

Accanto a ogni cosa: **[fatto]** è nel gioco; **[deciso]** l'ha deciso Ale, ma non è ancora nel gioco; **[proposta]** aspetta il via; **[da misurare]** è un'ipotesi nostra.

## 1. Cos'è

Un simulatore didattico di vela in una pagina, da giocare sul computer con la tastiera. Prima simulatore, poi gioco. Progetto personale, non commerciale, nessun valore legale. I principi stanno in `PROGETTO.md`.

**Gioco libero e carriera.** Nel gioco libero è sempre tutto aperto, a ogni livello. In carriera i livelli si aprono uno dopo l'altro. **[fatto per la Scuola]**

## 2. I livelli

Ogni livello ha una sola novità grande.

| Livello | Barca | Novità | Stato |
| --- | --- | --- | --- |
| **La scuola** | deriva in singolo | tutta la teoria, le regole, le prove | **[fatto]**, chiusa come contenuti (Ale, 13 novembre 2026): niente da aggiungere, solo cose da sistemare rigiocando |
| **Deriva** | la stessa, senza fiocco | gareggiare e rivedersi | **[deciso, in costruzione]**, `PROPOSTA-DERIVA-CIRCUITI.md` (via del 15 novembre). Dalla 1.3.0 **[fatto]** il menu a due livelli nel gioco libero, con le regate dei salti e dei giri e il torneo; dalla 1.3.1 **[fatto]** le lezioni 21-23 (torneo, rivedere, layline) con ripassi; dalla 1.3.2 **[fatto]** la prova dei giri di penalità con le medaglie; dalla 1.3.3 **[fatto]** il Coach nella moviola, al posto del momento clou; dalla 1.3.7 **[fatto]** la finale coi primi 6 del nazionale; dalla 1.3.9 **[fatto]** gli sponsor a contratto in carriera (il nazionale con uno sponsor nazionale); dalla 1.3.28 **[fatto]** il Coach durante le regate di Deriva (suggerimenti di tattica, spegnibile); dalla 1.3.26 **[fatto]** le regate lunghe del torneo, della stagione e della finale (circa 10 minuti, bolina di 560 m, triangolo di 440 m, tre regate per torneo, raffiche come zone sull'acqua); dalla 1.3.23 **[fatto]** il benvenuto in Deriva col Coach e le prime due offerte di sponsor all'entrata, la carriera e l'attestato in un file («Riparti da un attestato» ricomincia dall'inizio di Deriva); dalla 1.3.10 **[fatto]** le regole 15 e 16 nelle regate di Deriva, col semaforo giallo e la lezione 24; dalla 1.3.49 **[fatto]** la regola 18 (spazio alla boa) nelle regate di Deriva, versione A (colpa e semaforo; i rivali non la usano ancora), con la zona disegnata e la lezione 25; dalla 1.3.89-1.3.90 **[fatto]** nazionale con un amico e finale con l'amico come fantasma (anche dal «Codice per la finale», che dalla 1.3.93 si apre con «Con un amico» nella finestra della finale del gioco libero); dalla 1.3.92 **[fatto]** la bacheca dei trofei e il momento decisivo nella moviola; dalla 1.3.83 **[fatto]** tornei, tappe e finale di 4 regate lunghe con lo scarto, finale in carriera coi primi 6 del nazionale subito a fine stagione e offerte degli sponsor dopo (`CARRIERA.md`, `PROPOSTA-CARRIERA-TAPPA-A.md`); dalla 1.3.5 **[fatto]** punti di Deriva e «Deriva superata», e Deriva visibile in carriera dopo l'attestato (quota del merito provvisoria, 19 su 21); in carriera nascosta fino alla 1.3.3 |
| **Fiocco** | deriva a due, randa e fiocco | il fiocco | prototipo in `sperimentale/`, non nel gioco |
| **Gennaker**, poi **Tattica** | gennaker; equipaggio da tre (barca da scegliere) | una per volta, con lezioni mirate per la barca | **[deciso]** (Ale, 30 nov): stessa struttura di Deriva (circuiti, sponsor, finale, Coach); prima la fisica in un prototipo. Voce 129 |

## 3. Come si passa al livello dopo

| | La scuola | Da Deriva in poi |
| --- | --- | --- |
| **Cosa serve** | punti (totale e minimo in ogni area), poi l'esame | **lo sponsor del livello dopo** (`CARRIERA.md`); fino al codice nuovo, nel gioco valgono le due strade sotto |
| **Esame** | sì | no |
| **Riconoscimento** | l'attestato, uno solo | nessuno: il gioco lo dice e si apre il livello dopo |
| **Punti** | restano nella Scuola | ogni livello ha i suoi, non si portano dietro |

**Le due strade (Ale, 6 novembre 2026)** — **Superato dal 28 nov 2026 sera: vale `CARRIERA.md`** (niente strada del merito; curriculum a quattro valori; si sale con lo sponsor). Restano nel gioco finché non c'è il codice nuovo:

- **Del piazzamento:** arrivare fra i primi tre nel torneo. **[da misurare]**
- **Del merito:** finire il torneo senza ritirarsi **e** avere quasi tutti i punti del livello. **[da misurare]**

Senza finire il torneo non si passa mai. Ripetere una cosa senza migliorare non dà punti, quindi non si passa solo insistendo. I numeri si fissano dopo aver corretto gli avversari, col pilota, su gruppi di semi diversi.

**Le quattro aree, da Deriva in poi [deciso]:**

| Area | Da cosa |
| --- | --- |
| Esperienza | lezioni del livello, regate finite, il momento clou rivisto la prima volta |
| Conoscenza | quiz del livello; dal Fiocco anche le domande del coach |
| Competizione | piazzamenti nelle regate e nel torneo |
| Abilità | prove con medaglie del livello; dal Fiocco anche le manovre da rifare riuscite |

**Il cono d'ombra (1.2.25) [deciso]:** nel torneo, e poi in Deriva, le vele si tolgono il vento (`PROPOSTA-CONO-D-OMBRA.md`); il cono disegnato sul mare è un aiuto disattivabile, la fisica no. Scuola, prove e lezioni restano senza. Dalla 1.4.16 un rivale coperto di bolina, dopo qualche secondo (prima l'esperto), vira o poggia per tornare al vento libero (`PROPOSTA-VOCE-167.md` §10).

**Rivali (1.3.56) [fatto]:** in Deriva guardano prima di virare e di partire: con una barca sulla strada aspettano, al massimo 4 s per la virata e mai oltre lo sparo.

**L'allenamento (1.3.51) [fatto]:** in Deriva, al posto delle regate dei salti e dei giri (che restano nel codice per gli esercizi delle lezioni), una regata singola come quelle del torneo, con scelta di percorso, penalità, barche (4 o 6) e livello dei rivali; dalla 1.3.55 i rivali si possono scegliere dalla lista dei 20 (i posti liberi si sorteggiano); salva solo il record del tempo per percorso e numero di barche. `PROPOSTA-ALLENAMENTO.md`. Dalla 1.4.42 (voce 186) i rivali sono **misti**: ogni rivale è esperto o principiante a sorte, metà e metà, e non si sceglie più.

**I cali di vento (1.4.2 allenamento, 1.4.7 torneo) [fatto]:** nelle regate lunghe, oltre alle raffiche, ci sono zone di vento più debole (chiazze chiare, dal 10 al 20% in meno nel mezzo, stima nostra). Dalla 1.4.7 anche nel torneo: i rivali li attraversano senza regole per evitarli, perché nessuna regola provata li faceva andare più forte (voce 137, `PROPOSTA-VENTO-SUL-CAMPO.md` §17).

**La regata leggera (1.4.29) [fatto]:** in ogni torneo lungo (anche nelle tappe, nell'allenamento non c'è il torneo) una regata su quattro, sorteggiata, si corre a 6, 7 o 8 nodi invece di 10 o 12 (Ale, 12 dic, voce 179); circa tre su dieci di queste pescano la giornata «vento leggero e ballerino» (1.4.27). Nella stagione corta della prova (`?prova`) le tappe hanno due regate, quindi quella leggera è una ogni due tappe (1.4.93). Le regate leggere durano circa un terzo in più.

**La boa di disimpegno (1.4.31) [fatto]:** nelle regate lunghe a bastone (torneo e allenamento) dopo la boa di bolina si gira una seconda boa, 50 m più a sinistra guardando il vento, poi si scende all'arrivo; tutte e due a sinistra. Serve al realismo del percorso (Ale, 12 dic, voce 176 A): nel gioco gli scontri alla boa erano già rari. Il triangolo e le regate brevi non cambiano.

**Il lato con più vento (1.4.30) [fatto]:** nelle regate con 8,5 nodi o meno un lato del campo, sorteggiato, ha fino al 15% di vento in più (voce 178, Ale, 12 dic). I rivali al primo bordo di bolina provano a indovinarlo (55% principianti, 75% esperti). Niente scritte: lo si scopre dalla velocità della barca.

**La marcatura nell'ultima regata (1.3.50) [fatto]:** nell'ultima regata di ogni torneo il rivale a cui il duello con te decide la classifica ti marca di bolina (vira quando viri tu, da davanti e vicino); lo dicono il testo della regata e il Coach. Lecita perché gli serve per la classifica (regola 2, Caso 78). `PROPOSTA-MARCATURA.md`.

**La stagione del circuito zonale (1.2.36) [deciso]:** 4 tappe; ogni tappa è un torneo contro i 3 rivali della tua batteria. Le altre due batterie corrono a numeri, con un ordine estratto dalle doti dei rivali. Classifica del circuito di 11, punti uguali al posto; al massimo 3 frasi su fatti contati; i primi 3 hanno diritto al nazionale, che non c'è ancora. Cambiano solo classifica e racconto, non la guida (`PROPOSTA-STAGIONE-ZONALE.md`). Dalla 1.2.37 si gioca anche con un amico: un codice comune dà la stessa stagione a tutti e due; ognuno corre nella sua batteria e dopo ogni tappa ci si scambia un file. Dalla 1.3.16 i file valgono anche fra versioni diverse del gioco (finché non cambia la «forma della stagione») e chi perde i dati del browser riprende la stagione dal proprio file. Dalla 1.2.38 il torneo del gioco libero si può correre anche a 6 barche, di prova: è il primo passo del circuito nazionale.

**Il coach (Ale, 6 novembre 2026) [deciso]** (domanda e manovra a fine regata anticipate a Deriva e senza tetto di punti: `CARRIERA.md` §6): in Deriva registratore, moviola e momento clou da rivedere, mai obbligatorio; dalla 1.2.22, fuori dalla Scuola, la **rotta ottimale** a regata finita con le layline e «dove hai perso» (`PROPOSTA-ROTTA-OTTIMALE.md`). Dal Fiocco domande e manovre da rifare, con un tetto di punti: nascono dagli errori, quindi non possono essere obbligatorie, e nel torneo una penalità deve costare più di quanto si recupera col coach.

## 4. Deriva non è un doppione della Scuola (Ale, 6 novembre 2026) [deciso]

- **Niente esame, niente attestato, nessuna regola di passaggio uguale.** Nella Scuola bastano punti ed esame; in Deriva senza il torneo non si passa.
- **Solo contenuti nuovi.** Lezioni: come funziona il torneo e come rivedere la regata; le regole già insegnate non si ripetono.
- **Una sola prova con medaglie, i giri di penalità, diversa dall'esercizio della Scuola:** lì si tocca una boa e si fa un giro, senza tempo e senza salvare niente; qui si fa un percorso a tempo con i giri da scontare. Dettagli in `PROPOSTA-LIVELLO-DERIVA.md` §3.
- **Punti propri.** I punti della Scuola non contano in Deriva.

## 5. Regole fisse del lavoro

Stanno in `CLAUDE.md` e `METODO.md`: due fermate, soglie scritte prima, commit a collaudi verdi, push di Ale, nessuna persona esperta da consultare (valgono fonti scritte e video). Deriva resta nascosta o su un ramo a parte, e chi apre il gioco non la vede.
