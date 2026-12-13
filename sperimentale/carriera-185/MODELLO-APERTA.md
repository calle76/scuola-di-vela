# Simulazione della carriera aperta (voce 185, seconda forma)

**Scritto il 13 dicembre 2026, sera (Opus), prima di lanciare.** Script: `aperta.js`. Criteri C1-C9 e soglie: `docs/PROPOSTA-CARRIERA-APERTA.md` §6, **non si cambiano qui**; qui si precisa solo come si contano. Per le decisioni ancora aperte valgono i consigli di §9 come scelte provvisorie (Ale, 13 dic: «rifai le simulazioni»):
- prodiere giocabile;
- compagno che viene con l'offerta;
- costosa solo il Gennaker (lo sponsor ci sta sopra);
- carriera senza fine (se ne simulano 10 anni);
- obiettivi scelti dal giocatore.

Tattica sta dentro il Gennaker (decisione 4).

## Il mondo

- Le barche sono tre: 0 Deriva (solo timoniere), 1 Fiocco e 2 Gennaker (prodiere o timoniere). Ognuna ha uno zonale da 12 (batterie 4-4-4) e un nazionale da 12 (6-6), con tappe di 4 regate con lo scarto e la finale fra i primi 6 del nazionale. Rivali come nella prima simulazione: bravura iniziale N(55 + 5k, 7) nel nazionale e N(40 + 5k, 7) nello zonale, +1 all'anno, smettono dopo 5-10 anni, i nuovi entrano con N(35 + 5k, 6). Il rumore di una regata è N(0, 8).
- **I rivali cambiano barca (N7):** a fine anno il primo del nazionale della barca k passa allo zonale della k+1 con probabilità 0,5. Lì prende il posto del più debole dello zonale, che smette.
- **Calendario a 12 finestre** (ipotesi):

| Barca | Tappe | Finale |
|---|---|---|
| Deriva | 1, 3, 6, 9 | 11 |
| Fiocco | 2, 4, 7, 9 | 12 |
| Gennaker | 2, 5, 8, 10 | 12 |

Si scontrano la 2 (Fiocco e Gennaker), la 9 (Deriva e Fiocco) e la 12 (le due finali). La finestra 0, prima della stagione, serve per iscriversi e allenarsi.

## Il giocatore

- **Bravura** su (barca, ruolo) = talento + 15·(1 − e^(−E/40)). E conta le regate in quel ruolo su quella barca, più 0,5 per quelle nell'altro ruolo sulla stessa barca, più 0,5 per quelle sulle altre barche. Talento: bravo 50, medio 40, scarso 30.
- **Da prodiere** la barca vale la media fra la bravura del timoniere (un rivale) e quella del giocatore come prodiere.
- **Reputazione** per (barca, ruolo), da 0 a 100, che parte da 0. Dopo ogni torneo si aggiorna così: rep += 0,3·(prestazione − rep). La prestazione vale da 0 a 50 nello zonale (dal posto in batteria), da 40 a 90 nel nazionale e nei trofei, 100 per il titolo in finale. Così andare male su una barca grande abbassa la reputazione lì.
- **Visibilità** per un'offerta su (k, r): il massimo fra la reputazione su (k, r), 0,8 × quella sull'altro ruolo della stessa barca e 0,7 × la migliore sulla barca sotto (0,6 se l'offerta è da timoniere).
- **Allenamento (N2):** prima della prima regata su una barca nuova serve una finestra libera. La finestra 0 lo è sempre; per un'offerta a stagione in corso, la finestra in cui arriva deve essere libera, altrimenti l'offerta non si può accettare.
- **Il posto nel circuito** si conserva per un anno di assenza, poi si riparte dallo zonale.

## Le offerte (tutte con la causa scritta)

| Offerta | Quando | Condizione | Cosa dà |
|---|---|---|---|
| **Circolo** | finestra 0 | sempre | iscrizione al circuito della Deriva da timoniere |
| **Squadra** (Fiocco o Gennaker) | finestra 0 | visibilità + N(0, 8) ≥ `soglia_squadra` (prodiere) o `soglia_squadra` + 10 (timoniere) | iscrizione al circuito per un anno |
| **Sponsor** (solo Gennaker, timoniere) | finestra 0 | visibilità + N(0, 8) ≥ `soglia_sponsor` | iscrizione per un anno |
| **Bisogno** | ogni finestra prima di una tappa di Fiocco o Gennaker | con probabilità `p_bisogno` una squadra resta senza prodiere; visibilità come prodiere ≥ `soglia_squadra` − 25 | quella tappa da prodiere |
| **Trofeo** | ogni finestra | probabilità 0,2, sulla barca dove la reputazione è più alta (almeno 25) | 4 regate contro 3 rivali del nazionale |

Un'offerta che si scontra con un impegno già preso o con un'altra offerta della stessa finestra è uno **scontro** (C6).

## I profili (come scelgono)

| Profilo | Come sceglie |
|---|---|
| **ambizioso** | tiene tutto, ma negli scontri vince la barca più costosa; il timoniere vale più del prodiere |
| **completista** | accetta solo ciò che non si scontra con gli impegni presi; non salta mai una tappa; a inizio anno sceglie dalla barca più alta |
| **derivista** | la Deriva sempre; il resto solo se non si scontra con la Deriva |
| **curioso** | accetta per prima cosa una barca o un ruolo mai provati, anche saltando un impegno; il resto come il completista |
| **caso** | accetta al 50%; negli scontri sceglie a caso |
| **tutto** | accetta ogni offerta che il calendario permette, senza mai saltare niente (serve per C7) |
| **furbo-costoso** | sempre la barca più costosa: appena ha il Gennaker o il Fiocco molla le barche sotto |
| **furbo-sicuro** | accetta solo dove la sua bravura supera di almeno 5 la media del circuito |

## Come si contano i criteri

- **Profili normali:** ambizioso, completista, derivista, curioso e caso. Dove non è detto altro, i criteri si contano su questi cinque insieme. **C4** usa tutti gli otto profili. **C7** usa «tutto».
- **C1:** si confrontano le coppie di semi (s, s+1) per tipo e profilo. Il sentiero è la sequenza, finestra per finestra nei primi 3 anni, di (barca, ruolo, circuito) corsi. Si riporta anche, solo come informazione, la quota di coppie con un insieme diverso di (barca, ruolo) provati entro il terzo anno: è una misura più severa, perché il sentiero cambia anche solo per i sorteggi.
- **C2:** offerte all'anno del bravo diviso quelle dello scarso, con soglia 2. Poi la quota di anni, dal terzo in poi, in cui il bravo riceve almeno un'offerta sul Gennaker, con soglia 80%.
- **C4:** per il bravo si guardano tre misure: titoli vinti, (barca, ruolo) provati con almeno 4 regate, e obiettivi completati su 6 (titolo in Deriva, titolo sul Fiocco, titolo sul Gennaker, nazionale del Fiocco da timoniere, nazionale del Gennaker da timoniere, un anno intero senza tappe saltate). Passa se il profilo con la media più alta non è lo stesso in tutte e tre.
- **C5:** la prima regata su una (barca, ruolo) diversa dalla Deriva da timoniere, contata in regate dall'inizio. Le carriere che non ci arrivano contano come «mai».
- **C7:** il 90° percentile delle regate all'anno, con profilo «tutto» e giocatore bravo.
- **C9:** offerte sul Gennaker diviso tutte le offerte dello scarso.
- **La carriera di oggi** (lezione del 13 dic in `METODO.md`), con i numeri della prima simulazione: anni di 16-20 regate; per il bravo prima regata sul Fiocco dopo il contratto, cioè non prima della 52ª regata in mediana con «oggi»; nessuna offerta e nessuno scontro.

## La griglia (scelta sui semi 1-200, conferma sui 201-400)

| Parametro | Valori | Consiglio |
|---|---|---|
| `p_bisogno` | 0,15, 0,30 | 0,15 |
| `soglia_squadra` | 40, 55 | 55 |
| `soglia_sponsor` | 60, 75 | 75 |

Su 1-200 si sceglie la combinazione con più criteri passati; a parità, quella con meno cambi rispetto ai consigli, poi l'ordine della griglia. Sui 201-400 si conferma senza cambiare niente.

## Esito (13 dicembre 2026, sera)

**Correzioni prima della griglia**, che non cambiano nessuna regola del modello:
- una riga sbagliata nel passaggio dei rivali da una barca all'altra;
- nel sentiero di C1 «tappa» e «trofeo» avevano la stessa lettera.

**Griglia sui semi 1-200** (`aperta-griglia-1-200.txt`): la scelta cade sui valori del consiglio (6 criteri su 9, nessun cambio). Con `soglia_squadra` 40, C1 e C2 migliorano un po', ma C7 cade (90° percentile 44 regate).

**Conferma sui semi 201-400** (`aperta-conferma-201-400.txt`):

| | Criterio | Misurato | Soglia | |
|---|---|---|---|---|
| C1 | sentieri diversi | 86,9% (barche e ruoli diversi entro il 3° anno: solo 16,3%) | ≥ 90% | **no** |
| C2 | la bravura dà scelta | rapporto 1,52; Gennaker al bravo nel 19,1% degli anni | ≥ 2; ≥ 80% | **no** |
| C3 | nessuno senza offerte | 100% | ≥ 95% | sì, **ma è vero per costruzione** (il circolo offre sempre la Deriva): non misura niente |
| C4 | nessuna strategia vince su tutto | migliori: ambizioso (titoli, obiettivi), curioso (barche provate) | non lo stesso in tutte e tre | sì, **per poco** (l'ambizioso è terzo nelle barche provate, a 0,2) |
| C5 | una novità presto | bravo 4,8%, medio 0,2%, scarso 1,0% (mediane 84, 148, mai) | 80%, 80%, 50% | **no, molto lontano** |
| C6 | le scelte sono vere | 72,3% | ≥ 50% | sì |
| C7 | tempo | 90° percentile 32 regate | ≤ 32 | sì, al limite |
| C8 | causa scritta | 158 273 su 158 273 | 100% | sì |
| C9 | lo scarso resta in basso | 0,0% di offerte sul Gennaker | ≤ 10% | sì |

**Cause (diagnosi dopo la conferma, sui semi 1-200):**
- **C5:** due cause insieme. La reputazione parte da zero, e per la prima offerta sul Fiocco servono 3-6 anni di Deriva. In più la regola dell'allenamento (una finestra libera prima della prima regata su una barca nuova) **blocca 9651 offerte**: nel calendario le tappe della Deriva cadono proprio nelle finestre prima di quelle del Fiocco.
- **C2:** le offerte che arrivano a tutti (circolo ogni anno, trofei) pesano più di quelle legate alla bravura.
- **C4:** l'ambizioso vince perché corre di più (32 regate all'anno contro 25): più regate, più esperienza, più titoli. Far costare reputazione alle tappe saltate (variante ve) non cambia quasi niente.

**Varianti esplorative** (`aperta-varianti-1-200.txt`, **non adottate**):

| Variante | Effetto |
|---|---|
| va: bisogno aperto a tutti | C5 sale (mediane 32, 28, 28) e C1 pure (barche diverse 64%), ma **C2 scende a 1,24 e C9 cade** (anche lo scarso riceve offerte sul Gennaker) |
| vb: l'allenamento non occupa una finestra | C5 bravo 16%, medio sempre quasi 0; **C4 cade**: l'ambizioso vince tutte e tre le misure |
| ve: saltare una tappa costa 10 di reputazione | effetto quasi nullo |
| va + vb + ve | C5 passa (84%, 86%, 98%), C1 100%; **C2, C7 (36 regate) e C9 cadono** |

**La criticità vera:** tre principi di Ale tirano in direzioni opposte. Il primo è «una novità presto per tutti» (C5). Il secondo è «la bravura dà scelta» (C2). Il terzo è «chi non vince resta in deriva» (C9). Aprire le offerte per dare novità presto toglie peso alla bravura e porta lo scarso in alto; chiuderle lascia tutti in Deriva per anni.

## Seconda prova: strade b + c + d (Ale, 13 dic sera: «Si»), scritta prima di lanciare

Criteri e soglie C1-C9 invariati. Cambiano tre regole del modello:
- **b:** «serve un prodiere» sul **Fiocco** è aperto a tutti (visibilità ≥ 0); sul Gennaker resta `soglia_squadra` − 25.
- **c:** l'allenamento sulla barca nuova non occupa una finestra: le offerte non sono più bloccate per l'allenamento.
- **d:** c'è un **tetto di regate impegnate nell'anno**, `tetto`. Un circuito conta 16 regate, un trofeo o un «bisogno» 4; le finali non contano, perché sono un merito. A inizio anno, se le iscrizioni scelte superano il tetto, si tolgono le meno preziose secondo il profilo (valore; per il curioso prima le già provate; per il caso a caso). Un evento che sfora il tetto non si può accettare.

Ogni regola che filtra conta quante volte blocca (lezione di `METODO.md`). La griglia sui semi 1-200 è `p_bisogno` {0,15, 0,30} × `soglia_squadra` {40, 55} × `soglia_sponsor` {60, 75} × `tetto` {28, 36}. Con 28 si fa un solo circuito più al massimo 3 eventi; con 36 due circuiti più un evento. La regola di scelta è la stessa, con il consiglio a `tetto` 28; la conferma va sui semi 201-400.

### Correzioni dopo la revisione indipendente (13 dic sera, prima dei risultati della seconda prova)

Un revisore (un agente a parte, che ha letto solo codice e specifica) non ha trovato errori grossi di calcolo. Corretti:
- **I numeri a caso del mondo** ora hanno un flusso proprio per ogni sorteggio (anno, finestra, barca, batteria). Prima le scelte del giocatore spostavano i sorteggi dei rivali, e i profili non correvano nello stesso mondo (rumore su C4).
- **Le finali** entrano nel calendario prima che si decidano le offerte per la loro finestra. Prima a w = 11 si poteva accettare un trofeo per la 12 che poi cedeva alla finale.
- **Gli obiettivi** sono 6 come da specifica: il nazionale della Deriva da timoniere contava come settimo.
- **Il sentiero di C1** scrive anche il circuito (z/n).
- **Il taglio per il tetto del profilo «caso»** è un sorteggio vero.

Dichiarati: **C7 con tetto 28 è vero per costruzione** (tetto + una finale = 32), e **C8 controlla solo il codice** (ogni offerta nasce con la causa). C3 era già dichiarato. La prima prova (senza b, c, d) si rilancia con il codice corretto. Gli esiti sopra restano come storia: i file `aperta-griglia-1-200.txt`, `aperta-conferma-201-400.txt` e `aperta-varianti-1-200.txt` sono del codice di prima.

### Esito col codice corretto (13 dic, notte)

**Prima prova, rilanciata** (`aperta2-griglia-1-200.txt`, `aperta2-conferma-201-400.txt`): la scelta è ancora il consiglio. Nella conferma passano C3 (per costruzione), C4, C6, C7, C8 (codice) e C9; non passano C1 (86,9%), C2 (rapporto 1,47) e C5 (mediane 80, 144, mai). I numeri sono quasi uguali a prima: le correzioni non cambiano il quadro.

**Seconda prova, b + c + d** (`aperta2-bcd-griglia-1-200.txt`, `aperta2-bcd-conferma-201-400.txt`). Sui semi 1-200 viene scelto `p_bisogno` 0,30 con `soglia_squadra` 55, `soglia_sponsor` 75 e tetto 28 (8 su 9, un cambio). Conferma sui semi 201-400:

| | Criterio | Misurato | Soglia | |
|---|---|---|---|---|
| C1 | sentieri diversi | 99,7% (ma barche e ruoli diversi entro il 3° anno: solo 13,7%) | ≥ 90% | sì, **ma la differenza viene quasi tutta dai sorteggi delle offerte, non da strade diverse** |
| C2 | la bravura dà scelta | rapporto 1,29; Gennaker al bravo nel 32,7% degli anni | ≥ 2; ≥ 80% | **no** |
| C3 | nessuno senza offerte | 100% | ≥ 95% | per costruzione |
| C4 | nessuna strategia vince su tutto | titoli: derivista; barche provate e obiettivi: curioso | non lo stesso | sì |
| C5 | una novità presto | 83,3%, 84,6%, 98,9% (mediane 8, 12, 12 regate) | 80%, 80%, 50% | sì |
| C6 | le scelte sono vere | 80,4% | ≥ 50% | sì |
| C7 | tempo | 90° percentile 32, massimo 32 | ≤ 32 | **per costruzione** (tetto 28) |
| C8 | causa scritta | 199 519 su 199 519 | 100% | controlla solo il codice |
| C9 | lo scarso resta in basso | 0,2% di offerte sul Gennaker | ≤ 10% | sì |

**Cosa si vede:**
- **Il tetto toglie il vantaggio di chi corre di più.** L'ambizioso scende da 5,2 a 1,3 titoli, e a vincere i titoli è il derivista (4,6), che resta dove è forte. Le altre strade si equivalgono (1,3-1,4 titoli, 3,4 barche provate).
- **La novità arriva subito**, già nel primo anno, anche per lo scarso (il bisogno sul Fiocco è aperto a tutti). Il Gennaker resta lontano dallo scarso.
- **C2 resta lontano:** il circolo e il bisogno arrivano a tutti, quindi la bravura sposta poco il numero di offerte. Al bravo il Gennaker viene offerto solo un anno su tre.
- **Obiettivi completati:** 2-2,5 su 6 per tutti i profili in 10 anni. Il titolo sul Gennaker non lo prende quasi nessuno.
- **Blocchi delle regole:** il tetto blocca 9516 offerte, l'allenamento nessuna.

## Terza prova: strada a, «il bravo si fa notare» (Ale, 13 dic notte: «Si si»), scritta prima di lanciare

La diagnosi (mille carriere del bravo seguite anno per anno, su una copia del programma) ha trovato tre cause. Con la Deriva a 90 il posto da timoniere sul Fiocco non arriva mai (servirebbe 108 su 100). Da prodiere la reputazione sale piano, perché il risultato è la media con un timoniere qualunque. E lo sponsor del Gennaker non arriva mai (0% degli anni). Si cambiano tre regole, sopra la seconda prova (b + c + d restano):
- **a1:** un titolo vinto sulla barca k − 1, o una reputazione ≥ 80 lì (miglior ruolo), fa arrivare a inizio anno l'offerta da **timoniere** sulla barca k. Sul Gennaker la porta lo sponsor; sul Fiocco una squadra.
- **a2:** da prodiere, la reputazione si aggiorna sul posto che la barca avrebbe preso **con la bravura del giocatore** al posto della media. È la stessa regata, con gli stessi numeri a caso: cambia solo chi la porta.
- **a3:** lo sconto della visibilità fra una barca e quella sopra passa da 0,6 (timoniere) e 0,7 (prodiere) a **0,8 per tutti e due**.

Criteri e soglie restano gli stessi. La griglia sui semi 1-200 è quella della seconda prova (16 combinazioni) con a1-a3 accese; il riferimento per i «cambi» è la scelta della seconda prova (`p_bisogno` 0,30, 55, 75, tetto 28). La conferma va sui semi 201-400. Si riportano anche le offerte al bravo e il Gennaker al bravo, anno per anno.

### Esito della terza prova (13 dic, notte)

**Griglia sui semi 1-200** (`aperta3-a-griglia-1-200.txt`): viene scelta la stessa combinazione della seconda prova (8 su 9, nessun cambio). **Conferma sui semi 201-400** (`aperta3-a-conferma-201-400.txt`): 8 su 9, **resta fuori C2**. Il rapporto fra le offerte del bravo e quelle dello scarso è 1,52 (era 1,29); il bravo ha un'offerta sul Gennaker nel 58,1% degli anni dal terzo in poi (era 32,7%). Gli altri criteri sono come nella seconda prova; C9 è allo 0,6%.

**Il bravo anno per anno** (diagnosi su una copia del programma: profili ambizioso, completista e curioso, semi 1-200):

| Anno | In Deriva | Fiocco timoniere | Gennaker (timoniere / prodiere) | Nel nazionale | Offerta sul Gennaker |
|---|---|---|---|---|---|
| 2 | 99% | 0% | 0% / 0% | 77% | 1% |
| 3 | 57% | 17% | 0% / 0% | 51% | 11% |
| 5 | 14% | 54% | 1% / 5% | 63% | 66% |
| 8 | 3% | 37% | 18% / 36% | 64% | 89% |
| 10 | 0% | 17% | 40% / 40% | 80% | 96% |

**Cosa si vede:**
- **Ora il bravo sale davvero:** timoniere sul Fiocco dal terzo-quarto anno, offerte sul Gennaker quasi ogni anno dal sesto. La seconda metà di C2 manca solo perché la soglia parte dal terzo anno, e il Gennaker arriva dal quinto.
- **Chi sale sempre vince poco:** 0,7 titoli in 10 anni contro i 4,6 del derivista. Ogni barca nuova riparte dallo zonale, e salire appena si può non lascia il tempo di vincere. Il gioco ha la scelta che voleva Ale («completare vuol dire rifiutare»), ma nessun profilo prova la strada intermedia: salire, fermarsi a vincere, poi salire ancora.
- **La prima metà di C2** (offerte, rapporto 2) va contro C5: circolo, bisogno sul Fiocco e trofei arrivano anche allo scarso (3,7 offerte all'anno).

### Seconda revisione (13 dic, notte) e correzioni

Un revisore indipendente ha controllato le modifiche della terza prova. Ha trovato a posto a1, a2, a3, i numeri a caso e i conteggi di C2 e C5. Ha segnalato due cose, corrette prima di rifare griglia e conferme:
- **a1 durava per sempre:** un titolo o una reputazione di 80 portavano l'offerta da timoniere ogni anno, anche anni dopo aver lasciato la barca (16% delle offerte a1 sui semi 1-20). Ora contano solo per chi su quella barca **ha corso l'anno prima**, e il titolo deve essere **dell'anno prima**.
- **a2 mancava nelle finali:** ora anche in finale la reputazione del prodiere segue la regata rifatta con la sua bravura. Il titolo resta quello della regata vera. Prima in finale la reputazione di 100 arrivava a chiunque vincesse il titolo; ora a un prodiere arriva se ha vinto la regata rifatta.

Le prove precedenti con a1 e a2 (`aperta3-a-…`, compresa quella sui semi 401-600) sono del codice di prima. Si rifanno la griglia sui semi 1-200, la conferma sui 201-400 e una seconda conferma sui 401-600.

## Quarta prova: il posto (Ale, 13 dic notte: «appartengo a quel tipo di barca finché me lo merito»; «Si si certo»), scritta prima di lanciare

**Perché.** Senza il posto, per restare sul Fiocco l'offerta deve arrivare di nuovo ogni anno, con un sorteggio. Misura (copia del programma, terza prova): dopo un anno da timoniere sul Fiocco il bravo resta senza posto sopra la Deriva nel 15% dei casi, il medio nel 37%. Un quarto di quei bravi aveva una reputazione di 58 o più: l'hanno perso per sfortuna.

**Le regole nuove (`cfg.vposto`, sopra la terza prova corretta):**
- **Il posto:** quando il giocatore accetta un'offerta di squadra o di sponsor (anche quella di a1), quella barca e quel ruolo diventano **il suo posto**. Al massimo un posto per barca.
- **Si entra conosciuti:** chi prende un posto parte, su quella barca e in quel ruolo, con la reputazione pari alla visibilità che gli ha portato l'offerta (prima partiva da zero).
- **Rinnovo:** a fine anno il posto resta se la reputazione su quella barca e in quel ruolo è **almeno 45** (`soglia_resta`). Si entra da 55-65 e si esce sotto 45: una stagione storta non basta per uscire, perché la reputazione si muove del 30% a torneo.
- **L'anno dopo** chi ha il posto riceve a inizio anno l'offerta «posto» (causa: rinnovo e reputazione), senza sorteggio. Se il profilo non la sceglie, il posto si perde («lasciato»). Le offerte di squadra per quella barca e quel ruolo non servono più, ma possono arrivare quelle per l'altro ruolo o per le altre barche.
- **I prestiti:** bisogno, trofei e prove non toccano il posto. Saltare una tappa della propria barca costa come prima (iscritti + 1).
- **La rete sotto:** il circolo della Deriva resta per tutti, ogni anno.

**Criteri nuovi** (soglie scritte prima; C1-C9 si riportano come sempre, e C2 resta fuori soglia per decisione di Ale):

| | Criterio | Soglia |
|---|---|---|
| C10 | **Chi merita resta:** posti con reputazione ≥ 45 a fine anno rinnovati, tolti quelli lasciati per scelta | 100%. **Per costruzione: controlla solo il codice** |
| C11 | **Si resta davvero:** bravo, con un posto da timoniere su Fiocco o Gennaker, anni di fila su quella barca e in quel ruolo; una salita di barca chiude il conto senza essere una perdita | mediana ≥ 3 anni |
| C12 | **Non è un posto a vita:** posti di chi finisce negli ultimi 3 del suo circuito per 2 anni di fila, perduti entro la fine del secondo anno | ≥ 80%, contando almeno 30 casi |
| C13 | **La sfortuna non butta fuori:** posti perduti con una reputazione ≥ 58 all'inizio dell'anno della perdita (il valore che senza il posto faceva perdere un quarto dei bravi) | ≤ 5% dei posti perduti |

Griglia sui semi 1-200: la scelta della terza prova corretta, con `soglia_resta` 40 o 45 (consiglio 45). Conferme sui semi 201-400 e 401-600.

### Esito delle correzioni della seconda revisione (`aperta4-…`)
La scelta resta la stessa (8 su 9). Nelle conferme C2 vale 1,51 su tutti e due i gruppi (Gennaker al bravo 58,0% e 56,8%); gli altri criteri restano come prima.

### Esito della quarta prova, il posto (`aperta5-posto-…`)
Griglia sui semi 1-200: `soglia_resta` 40 e 45 passano gli stessi 10 criteri su 13, quindi resta il consiglio, 45. Conferme sui semi 201-400 e 401-600 (i numeri tra parentesi sono del secondo gruppo):

| | Criterio | Misurato | Soglia | |
|---|---|---|---|---|
| C10 | chi merita resta | 6600 su 6600 (6741 su 6741) | 100% | per costruzione |
| C11 | anni di fila del bravo al timone | mediana **2** (25%: 1, 75%: 3) | ≥ 3 | **no** |
| C12 | non è un posto a vita | 99,3% su 149 casi (100% su 132) | ≥ 80% | sì |
| C13 | la sfortuna non butta fuori | **15,0%** dei posti perduti (16,3%) partivano da 58 o più | ≤ 5% | **no** |

C1-C9 come nella terza prova; C2 vale 1,54 e il Gennaker arriva al bravo nel 66% degli anni (era il 58%).

**Perché C11 e C13 non passano:**
- **C11:** dei 947 posti da timoniere del bravo, 542 finiscono perché il giocatore **sale** di barca, 280 arrivano a fine carriera, 87 sono lasciati e solo 38 **perduti** (4%). Il bravo il posto lo tiene, ma lo lascia per salire, perché tutti i profili salgono appena possono: nessuno prova a restare finché vince.
- **C13:** l'errore è nelle regole scritte da Claude. La reputazione si sposta del 30% a ogni torneo, e in un anno ci sono 4-5 tornei: una sola stagione la porta circa tre quarti della strada verso il nuovo valore. Chi entra a 65 e fa una stagione mediocre nello zonale (prestazione massima 50) esce già dopo un anno. La frase «una stagione storta non basta» era falsa, e lo si poteva calcolare prima: 1 − 0,7⁴ ≈ 0,76.

## Quinta prova: la barca come casa, e il circuito nell'offerta (Ale, 13 dic notte), scritta prima di lanciare

Ale: «appartenere a quel tipo di barca», non a uno sponsor o a una squadra. Poi: «mi interessa il nazionale… no non sono pronto… rifiuto lo zonale… mi merito solo lo zonale»; «se ho già fatto un nazionale è sbloccato, la primissima volta è zonale»; «la finale è sempre la finale». Le regole sostituiscono quelle della quarta prova (`cfg.vbarca`, sopra la terza corretta).

**Regole:**
- **La barca come casa:** accettando un'offerta di squadra o di sponsor su una barca, in qualunque ruolo, quella diventa una tua barca. Ogni anno ti arriva un'offerta «la tua barca» nel ruolo dove la tua reputazione è più alta, senza sorteggio. Le offerte per l'altro ruolo arrivano come prima, col sorteggio. Cambiare ruolo sulla stessa barca non toglie niente.
- **Perdere la barca:** solo dopo **due stagioni di fila negli ultimi 3 dello zonale** di quella barca. Chi non la corre per un anno perché ha scelto altro la **lascia**. Le salite e le discese fra zonale e nazionale restano quelle della classifica, uguali per i rivali (CARRIERA.md §3): una stagione negli ultimi 3 del nazionale fa scendere nello zonale della stessa barca, ma la barca resta.
- **Il circuito nell'offerta:** su ogni barca la prima volta si corre lo zonale. Il nazionale si **sblocca** per quella barca quando ci arrivi con la classifica, e da lì resta sbloccato. Con il nazionale sbloccato, l'offerta «la tua barca» è nel circuito dove sei. Le offerte di squadra e di sponsor sono per il nazionale se visibilità + sorteggio ≥ soglia + `extra_naz`, altrimenti per lo zonale.
- **La finale è sempre la finale:** si conquista solo con la classifica del nazionale, non si offre e non si rifiuta (tranne quando due finali cadono nella stessa finestra).
- **Prestiti** (bisogno, trofei) e **rete sotto** (il circolo della Deriva): come prima.

**Profili nuovi:**
- **stabile:** sale a una barca nuova solo dopo aver vinto un titolo su quella dove è; i prestiti li prende se non si scontrano.
- **prudente:** con un'offerta per il nazionale la prende solo se la sua bravura supera la media di quel nazionale; altrimenti chiede lo zonale e se lo fa bastare.
- **audace:** prende sempre il nazionale se c'è; con il nazionale sbloccato **rifiuta lo zonale** di quella barca e intanto resta dove è.
- Gli altri profili prendono il nazionale se gli viene offerto; il «caso» sceglie a caso.

I profili normali diventano otto: ambizioso, completista, derivista, curioso, caso, stabile, prudente, audace. Per costruzione C1-C9 cambiano un po' anche per questo.

**Criteri** (C1-C9 come sempre; C2 resta fuori per decisione di Ale):

| | Criterio | Soglia |
|---|---|---|
| C10 | chi non fa due stagioni di fila negli ultimi 3 dello zonale tiene la barca (lasciate escluse) | 100%, **per costruzione: controlla il codice** |
| C11 | si resta davvero: bravo, anni di fila sulla stessa barca (Fiocco o Gennaker); la salita chiude il conto | mediana ≥ 3 |
| C12 | non è a vita: chi fa due stagioni negli ultimi 3 dello zonale perde la barca | 100%, **per costruzione: controlla il codice** |
| C13 | la sfortuna non butta fuori: barche perse con reputazione ≥ 58 a inizio anno | ≤ 5% delle perse, contandone almeno 30 |
| C14 | la scelta pesa: (a) il medio audace perde una barca almeno 1,5 volte più spesso del medio prudente (perdite per carriera); (b) il bravo audace vince il primo titolo su Fiocco o Gennaker almeno un anno prima del prudente (mediana, «mai» = 11) | tutte e due |

**Conto prima di lanciare** (lezione di `METODO.md`): la barca si perde solo con due stagioni negli ultimi 3 dello zonale. Un giocatore che in batteria vale la media ci finisce con circa 1 probabilità su 4 all'anno (3 su 12), quindi due di fila circa 1 volta su 16. Per lo scarso, che sta in fondo, molto più spesso. C13 dovrebbe quindi passare largamente; se non passa, è un errore da cercare.

**Griglia sui semi 1-200:** `extra_naz` {5, 10} (consiglio 10), con il resto fermo alla scelta della terza prova. Poi conferme sui semi 201-400 e 401-600, e un revisore indipendente sul codice nuovo prima di fidarsi dei numeri.

### Revisione della quinta prova (13 dic, notte) e correzioni prima del lancio definitivo

Un revisore indipendente non ha trovato errori che falsino C1-C14. Con `vbarca` spento le prove vecchie restano identiche byte per byte. Corretti:
- un errore di stampa che bloccava i lanci vecchi;
- **prudente e caso** non trasformano più in zonale l'offerta «la tua barca» nel nazionale conquistato con la classifica;
- **audace** non rifiuta più la propria barca nello zonale dopo una discesa: prima la lasciava, e così non poteva più perderla (pesava su C14a);
- **dentro la stessa barca** prima il nazionale, poi il ruolo: prima si scendeva nello zonale per fare il timoniere;
- **stabile** sale di una barca alla volta e solo dopo un titolo dove è, anche dalla Deriva (prima il Fiocco era sempre permesso, e un titolo in Deriva apriva anche il Gennaker).

Dichiarati: una stagione nel nazionale azzera il conto delle stagioni storte; chi lascia la barca e la riprende riparte da zero; il titolo che fa salire lo stabile vale per tutta la carriera; in C11 circa metà dei periodi finisce per «fine» carriera, e questo abbassa la mediana.

**Stima sbagliata (di Claude), scritta prima del lancio:** «chi vale la media finisce negli ultimi 3 dello zonale una volta su 4». Falso. Il giocatore entra al posto del rivale più debole e cresce con l'esperienza. Su 30 semi negli ultimi 3 dello zonale: bravo 1 anno su 597, medio 17 su 476, scarso 19 su 199. Perciò **C12, C13 e C14(a) non hanno casi da misurare**. Anche **C14(b) non può distinguere niente**: con «mai = 11» e la mediana servirebbe che più di metà dei bravi vinca un titolo su Fiocco o Gennaker, e oggi il bravo fa circa 0,5 titoli in tutta la carriera.

I file `aperta6-barca-…` sono del codice di prima di queste correzioni; si rifanno come `aperta7-barca-…`.

### Esito della quinta prova, codice corretto (`aperta7-barca-…`)
Griglia 1-200: `extra_naz` 5 e 10 passano gli stessi 11 su 14, resta il consiglio (10). Conferme (201-400; 401-600):

| | Criterio | Misurato | Soglia | |
|---|---|---|---|---|
| C10 | chi non va male tiene la barca | 14831 su 14831 (14940 su 14940) | 100% | per costruzione |
| C11 | anni di fila del bravo sulla stessa barca | mediana **3** (25%: 2, 75%: 4), tutti e due | ≥ 3 | sì, sulla soglia; metà dei periodi finisce per «fine» carriera |
| C12 | chi va male due anni la perde | 14 su 14 (2 su 2) | 100% | per costruzione, **pochissimi casi** |
| C13 | la sfortuna non butta fuori | 0 su 14 (0 su 2) | ≤ 5% su almeno 30 | **no: non ci sono abbastanza casi** |
| C14 | la scelta nazionale/zonale pesa | audace 0,01-0,00 barche perse, prudente 0,00; primo titolo alto: mai per tutti e due | tutte e due | **no: non misura niente** |

C1-C9 come prima (C2 1,52, fuori per decisione di Ale). Profilo stabile primo per obiettivi e per cose provate.

**Lettura:** la barca come casa regge: si resta, si cambia ruolo, si sale. Ma la barca **non si perde quasi mai**, perché il giocatore entra al posto del rivale più debole e migliora con l'esperienza, mentre i rivali restano fermi. Il filtro vero sta all'ingresso: lo scarso ha 0,4-0,6 barche per carriera. Per questo il rischio del nazionale non ha un prezzo (C14), e C13 non si può misurare.

## Sesta prova: il mondo si muove (Ale, 13 dic notte: «A»), scritta prima di lanciare

Regole della quinta prova più `cfg.vmondo`. Chi arriva nello zonale di Fiocco e Gennaker, a sostituire chi smette, chi sale o il posto lasciato dal giocatore, arriva dalla barca sotto ed è più forte: media 35 + 5k + `delta_arrivi` invece di 35 + 5k (deviazione 6, come prima). La Deriva resta com'era. I rivali continuano a crescere di 1 all'anno. `delta_arrivi` è un'ipotesi di Claude, senza fonte.

**Frequenze di base contate prima** (lezione di `METODO.md`; 30 semi, tutti i profili normali): quota di stagioni negli ultimi 3 dello zonale fra gli anni con una barca, e barche perse.

| delta | bravo | medio | scarso |
|---|---|---|---|
| 0 (oggi) | 0,1%, 0 perse | 0,7%, 0 perse | 8,7%, 0 perse |
| 5 | 0,2%, 0 | 1,2%, 0 | 38,8%, 4 |
| 10 | 0,7%, 0 | 7,6%, 11 | 61,4%, 29 |
| 15 | 2,4%, 2 | 21,7%, 29 | 81,6%, 36 |

Sotto 10 le barche perse non bastano per C13 (almeno 30 sui 200 semi). **Griglia sui semi 1-200:** `delta_arrivi` {10, 15}, consiglio 10 (il bravo non deve perdere quasi mai). Poi conferme sui semi 201-400 e 401-600.

**C14(b) cambia, e lo si dichiara:** nella quinta prova la mediana del primo titolo alto valeva «mai» per tutti e due i profili. Il criterio non poteva distinguere niente perché meno di metà dei bravi vince un titolo su Fiocco o Gennaker. Nuovo (b): **quota di carriere del bravo con un titolo su Fiocco o Gennaker: audace almeno 5 punti sopra il prudente**. La vecchia forma si stampa ancora, come informazione. Gli altri criteri restano come nella quinta prova.

Informazione in più, senza soglia: barche perse per carriera per tipo (bravo, medio, scarso).

### Esito della sesta prova (`aperta8-mondo-…`)
Con `vmondo` spento le uscite della quinta prova restano identiche (20 carriere per profilo e tipo; cambia solo la riga di C14, che stampa due informazioni in più). Griglia 1-200: `delta_arrivi` 10 e 15 passano gli stessi 12 su 14, resta il consiglio (10). Conferme (201-400; 401-600): **12 su 14**, su tutti e due i gruppi.
- **C13 passa:** 226 (206) barche perse, nessuna con reputazione ≥ 58 a inizio anno. C12: 226 su 226 (206 su 206).
- **C11 passa:** mediana 3 anni di fila (25%: 2, 75%: 5).
- **C14 non passa.** (a) Il medio perde pochissime barche: audace 0,01 (0,04) per carriera, prudente 0,01 (0,03). (b) Ha un titolo su Fiocco o Gennaker il 15,5% (12,0%) dei bravi audaci e il 17,0% (17,0%) dei prudenti: l'audace vince **meno**, non di più.
- Barche perse per carriera: bravo 0,00, medio 0,01-0,02, scarso 0,10-0,13. Gennaker allo scarso: 0,0% delle offerte (C9).

**Perché C14(a) non può passare:** con le regole a due piani una stagione storta nel nazionale fa scendere nello zonale, ma la barca resta. Il rischio del nazionale è la discesa, non la perdita, e C14(a) misurava la perdita: un errore di Claude nello scrivere il criterio. Il motivo per cui l'audace vince meno non è stato cercato.

## Settima prova: fortuna, sfortuna, ingiustizia (Ale, 13 dic notte: «non tutto deve essere giusto… si amplia il mondo»), scritta prima di lanciare

Regole della sesta prova (`delta_arrivi` 10) più `cfg.vcaso`. Il caso sta nel mondo intorno, non nelle regate.
- **Sfortuna:** a inizio anno, per ogni barca del giocatore, con probabilità `p_sfortuna` la barca gli viene tolta. La causa è una di tre: la squadra chiude per i soldi, lo sponsor taglia il budget, il posto va a uno che conosce le persone giuste. Viene sempre detta, con «non dipende da te». La reputazione resta, e le offerte per merito su quella barca possono tornare già l'anno stesso.
- **Fortuna:** a inizio anno, con probabilità `p_fortuna`, arriva un'offerta che non dipende dal merito. È per lo zonale della barca sopra la più alta mai provata (o il Gennaker, se si è già lì), in un ruolo a caso, con la causa detta: un timoniere ritirato a stagione iniziata, un prodiere infortunato, uno sponsor che ti ha visto in una regata. Se la si accetta, la barca diventa tua come le altre.
- Due flussi di sorteggio separati: le scelte del giocatore non spostano la fortuna.

**Frequenze di base contate prima** (30 semi): con 0,05 e 0,15 la sfortuna colpisce 41 volte i bravi e 69 i medi su 240 carriere ciascuno. Ha almeno un colpo di fortuna circa metà delle carriere.

Le barche perse con reputazione ≥ 58 sono solo 7 su 346, perché lo zonale tiene la reputazione sotto 50: la soglia 58 indica chi va bene solo nel nazionale. Il C13 annunciato ad Ale (5-20% delle barche perse a chi andava bene, con «andava bene» = reputazione ≥ 58) fallirebbe quindi per costruzione. **Cambiato prima del lancio, e dichiarato:**

| | Criterio | Soglia |
|---|---|---|
| C13 | la sfortuna esiste ma è rara: carriere di bravi e medi con almeno una barca tolta dalla sfortuna | tra 10% e 40% |
| C15 | la fortuna esiste: carriere del medio con almeno un colpo di fortuna accettato | ≥ 25% |
| C16 | un colpo solo non chiude la strada: barche di bravi e medi tolte dalla sfortuna (finite entro 3 anni dalla fine carriera esclusi) con un'offerta per merito sulla stessa barca o sopra nei 2 anni dopo | ≥ 70%, contandone almeno 30 |

C9 (il Gennaker non arriva allo scarso, ≤ 10%) va ricontrollato: la fortuna può portarcelo. C1-C12 e C14 restano come nella sesta prova.

**Griglia sui semi 1-200:** `p_sfortuna` {0,05; 0,10} × `p_fortuna` {0,15; 0,25}, consiglio 0,05 e 0,15 (il più raro). Poi conferme sui semi 201-400 e 401-600.

### Revisione della settima prova e correzioni (13 dic, notte)
Un revisore indipendente ha trovato due errori (i file `aperta9-caso-…` sono del codice di prima):
- **C16 era vero grazie alla fortuna:** contava come «offerta per merito» anche l'offerta «la tua barca» arrivata dopo aver riavuto il Gennaker con la fortuna. Ora contano solo le offerte di squadra e di sponsor che non vengono dalla fortuna. Sui semi 1-30 il revisore misura 37%, non 68,5%.
- **Fortuna su una barca già tua** (5% delle fortune): non dava niente ma contava per C15. Ora quella fortuna non arriva.

Dichiarati: stabile e derivista non accettano mai la fortuna; una barca tolta e ripresa nello stesso anno conta come due periodi in C11; ogni sorteggio di sfortuna vale per tutti gli 8 profili dello stesso seme, quindi le unità indipendenti sono circa 400 per gruppo e C13 varia di ±4 punti fra un gruppo e l'altro. Si rifà tutto come `aperta10-caso-…`.

### Esito della settima prova, codice corretto (`aperta10-caso-…`)
Griglia 1-200: con `p_sfortuna` 0,05 passano 13 su 16, con 0,10 ne passano 12 (cade anche C11). Resta il consiglio: 0,05 e 0,15. Conferme (201-400; 401-600): **13 su 16**, su tutti e due i gruppi.
- **C13 sì:** 20,2% (13,0%) delle carriere di bravi e medi perde una barca per sfortuna.
- **C15 sì:** 56,9% (55,3%) delle carriere del medio ha un colpo di fortuna accettato. Fortune accettate per carriera: bravo 0,5-0,6, medio 0,7-0,8, scarso 0,9.
- **C16 no:** dopo una barca tolta dalla sfortuna arriva un'offerta per merito sulla stessa barca o sopra nei 2 anni dopo nel **51,4%** (53,2%) dei casi, contro il 70% atteso. Secondo il revisore pesa soprattutto il Gennaker: chi lo perde riceve poche offerte per merito, perché lo zonale tiene la reputazione sotto 50.
- C9 sì: Gennaker allo scarso 4,9-5,1% delle sue offerte (era 0%, ora c'è la fortuna). C11 sì (mediana 3). C14 no, come nella sesta prova. Lo scarso perde 0,7 barche per carriera: la fortuna gliele dà, e il merito gliele toglie.

### Ottava misura: C16 diviso fra merito e fortuna (Ale, 13 dic notte: «A»), cambio dichiarato dopo aver visto i numeri
Ale ha scelto (a): dopo la sfortuna, il mondo si ricorda di te. Nel modello questo **c'è già**: la reputazione cambia solo correndo, quindi non cala negli anni in cui non si corre su quella barca. Codice nuovo: nessuno, solo il conteggio.

Dividendo i casi di C16 (30 semi), le barche avute per merito e tolte dalla sfortuna sono state riprese in 9 casi su 9. Le barche del Gennaker avute per fortuna invece: bravo 44%, medio 0%, con reputazione mediana 19-41. Quindi C16 non passava perché mescolava chi sul Gennaker c'era arrivato senza il livello.

**C16 diventa:** barche avute **per merito** e tolte dalla sfortuna, offerta per merito sulla stessa barca o sopra nei 2 anni dopo ≥ 70%, contandone almeno 30. Stampati come informazione: le barche avute per fortuna, «un'offerta qualsiasi sopra la Deriva» (domanda di Ale: dopo il Gennaker «potrebbe essere di tutto») e la vecchia forma.

**Cambio dichiarato:** la soglia resta 70%, ma cambia l'insieme dei casi, ed è stato scelto dopo aver visto i numeri. Rifatte griglia e conferme (`aperta11-caso-…`).
**Esito:** griglia come prima (0,05 e 0,15). Conferme (201-400; 401-600): **14 su 16**. C16 sì: 86,8% su 227 casi (88,8% su 125). Le barche avute per fortuna si riprendono nel 21,6% (24,5%) dei casi. Un'offerta qualsiasi sopra la Deriva arriva al 92% di chi aveva la barca per merito e al 55-73% di chi l'aveva per fortuna. Restano fuori C2 (accettato da Ale) e C14.

## Nona prova: sul Fiocco conta la presenza (Ale, 13 dic notte: «Ok misura»), scritta prima di lanciare

Regole della settima prova (sfortuna 0,05, fortuna 0,15) più `cfg.vpresenza`. Sul Fiocco chi ti ha preso chiede di esserci: se in un anno salti più di `max_saltate` tappe del Fiocco, a fine anno **non ti rinnova**. L'anno dopo non arriva l'offerta «la tua barca». Se però accetti un'offerta di un'altra squadra del Fiocco, resti uno del Fiocco: cambi squadra, non barca. Altrimenti il Fiocco finisce, con la causa «assenze» (o «salito», se sei andato sul Gennaker). Il Gennaker no: lì contano i risultati, e le richieste dello sponsor vengono quando il Gennaker entra nel gioco. I profili non conoscono la regola, cioè non evitano i prestiti per proteggere il Fiocco: è una semplificazione.

**Frequenze di base contate prima** (30 semi, tutti i profili normali):
- `max_saltate` 1 («più di una», la proposta ad Ale): 2 mancati rinnovi su 1261 anni sul Fiocco (0,2%).
- `max_saltate` 0 (anche una sola): 63 su 1236 (5,1%). Di questi, 15 restano sul Fiocco con un'altra squadra e 24 lo perdono. Succede ad ambizioso, audace, caso e curioso, mai a completista, prudente e stabile.

**Criteri:**

| | Criterio | Soglia |
|---|---|---|
| C17 | la presenza pesa ma non è un muro: anni sul Fiocco senza rinnovo per assenze | tra 2% e 20%, contandone almeno 30 |
| C18 | cambi squadra, non barca: quota dei non rinnovati che resta sul Fiocco con un'altra squadra | solo informazione: il valore (24%) è già stato visto |
| C1-C16 | come nella settima prova | non devono scendere sotto 14 su 16 |

**Griglia sui semi 1-200:** `max_saltate` {1, 0}, consiglio 1 (la proposta). Poi conferme sui semi 201-400 e 401-600.

### Esito della nona prova (`aperta12-presenza-…`)
Con `vpresenza` spento le uscite della settima prova restano identiche (10 semi). Codice di poche righe, non rivisto da un revisore indipendente. Griglia 1-200: con `max_saltate` 1 C17 non passa (0,1%, 12 casi), con 0 passa (4,9%): **la griglia sceglie 0, cioè non il consiglio**. Conferme (201-400; 401-600): **15 su 17**, restano fuori C2 e C14 come prima.
- C17 sì: 4,9% (4,8%) degli anni sul Fiocco senza rinnovo. Tocca ad ambizioso, audace e caso (circa 120-140 casi ciascuno) e al curioso (35-38), mai a completista, prudente e stabile.
- C18 (informazione): il 32,4% (40,4%) dei non rinnovati resta sul Fiocco con un'altra squadra; 110 (87) perdono il Fiocco per assenze.
- C11 resta 3 anni di fila; le altre misure non cambiano.

## Decima prova: l'affidabilità, «se molli non se lo dimenticano» (Ale, 13 dic notte: «Si si»), scritta prima di lanciare

Sostituisce la regola della presenza (`vpresenza` spento). Ale: saltare per impegni migliori ha senso, e perdere quel posto è una scelta, non una punizione. Il costo vero di mollare è il nome che ti fai, su tutte le barche. Regole (`cfg.vaffid`, senza fonte, regola del gioco):
- **Affidabilità** da 0 a 100, separata dalla reputazione; si parte da 100.
- **Mollare** = saltare a metà stagione una tappa di una barca che è tua (Fiocco o Gennaker). Non è mollare lasciare a fine anno o rifiutare un'offerta. Saltare la Deriva del circolo non conta: semplificazione.
- Ogni mollata toglie `colpo`; ogni anno senza mollate ridà `recupero` = 10, fino a 100.
- **Effetto su tutte le barche:** le offerte di squadra e di sponsor chiedono (100 − affidabilità) × 0,5 punti di visibilità in più. Sotto 70 non arrivano più né «la tua barca» né la chiamata per un titolo vinto; la barca persa così finisce come «mollato». Prestiti, trofei e fortuna non cambiano.

**Frequenze contate prima** (30 semi). Le mollate sono rare: per carriera 0,2 per ambizioso e audace, 0,4 per il caso, 0,1 per il curioso, 0 per gli altri. Calo delle offerte di posto nei 2 anni dopo una mollata, rispetto alla stessa carriera senza affidabilità: −18% con `colpo` 15, −37% con 25, −78% con 40. **Attenzione:** questo è lo stesso numero misurato da C17, ed è stato visto sui semi 1-30 prima di fissare la soglia. Qui la soglia è una scelta di gusto, «la cosa più negativa che può capitare», e la conferma si fa sui semi 201-600 mai visti.

| | Criterio | Soglia |
|---|---|---|
| C17 | mollare si sente: calo delle offerte di posto nei 2 anni dopo una mollata, rispetto alla stessa carriera senza affidabilità | tra 25% e 60%, contando almeno 30 mollate |
| C18 | non è un muro: carriere con 3 o più anni di fila sotto 70 | ≤ 10% |
| C1-C16 | come nella settima prova | almeno 14 su 16 |

**Griglia sui semi 1-200:** `colpo` {25, 40}, consiglio 25. Poi conferme sui semi 201-400 e 401-600.

### Esito della decima prova (`aperta13-affid-…`)
Con `vaffid` spento la settima prova resta identica (10 semi). Il confronto di C17 è pulito: la carriera con l'affidabilità e quella senza sono identiche fino alla prima mollata, perché con 100 il costo è zero. Codice di poche righe, non rivisto da un revisore indipendente. Griglia 1-200: `colpo` 25 passa 16 su 18 (calo 34,8%), 40 passa 15 (calo 75,2%, troppo): resta il consiglio, 25. Conferme (201-400; 401-600): **16 su 18**, fuori solo C2 e C14 come prima.
- C17 sì: dopo una mollata le offerte di posto nei 2 anni dopo calano del **39,9%** (37,2%), su 329 (354) mollate.
- C18 sì: carriere con 3 o più anni di fila sotto 70: 0,2% (0,1%).
- Mollano solo ambizioso e audace (0,23-0,24 volte per carriera), il caso (0,29-0,32) e il curioso (0,06-0,07). Barche finite «mollato»: 53 (55) fra quelle del bravo.
- C11-C16 come nella settima prova.
