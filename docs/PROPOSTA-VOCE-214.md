# Voce 214: rivali che guardano tutte le barche insieme (fermata 1, 21 dicembre 2026; nessun codice)

**Da dove nasce.** Voce 210: con 24 barche e una partenza sola i contatti per barca sono più del doppio di oggi anche col giro largo, la coda e il rallentare in acqua libera (`PROPOSTA-VOCE-210.md`, risultati del 21 dicembre). Restano soprattutto incroci fra mure diverse nella prima bolina e nella poppa. Ale, 21 dicembre: «Si con revisore», dopo la ricerca su come si risolve nei giochi e nella robotica (F224-F226).

## Cosa fa oggi un rivale che deve evitare un'altra barca (`cedeAvv1b`, `js/regate.js`)

1. Sceglie **una** barca, la più vicina nel tempo, e decide con la giuria se cede o tiene la rotta.
2. Se cede, prova **quattro scarti fissi** (15, 28, 45, 60 gradi, da una parte o dall'altra). Il primo che lascia 2 lunghezze da tutte le barche vicine va bene; se nessuno, prende il meno peggio.
3. **Cambia solo la prua**: la velocità non è una scelta (rallenta solo in casi a parte: attesa del via, stacco dopo un urto).
4. La decisione si rifà a ogni passo; per tenerla ci sono memorie aggiunte una alla volta (1.4.10, 1.4.11, voce 207).

Con 6 barche basta; con 12-24 il «meno peggio» diventa frequente e porta addosso a una terza barca.

## Cosa dicono le fonti

- **F224** (Kuwata e altri, 2011, barche autonome con le regole di precedenza in mare): ogni barca vicina toglie le velocità che portano all'urto, e lo fanno **tutte insieme**. Le regole diventano divieti in più: chi deve cedere non può passare dal lato sbagliato; chi ha la precedenza non ha divieti, ma evita comunque l'urto se l'altra non cede. Si sceglie **prua e velocità** su una griglia, col costo più basso fra «tempo al contatto» e «distanza dalla rotta voluta». Prima si guarda se il massimo avvicinamento è vicino e presto; una regola scattata resta per qualche passo. Limite dichiarato: provato con due o tre barche; un pianificatore locale può restare chiuso.
- **F225** (ORCA): fra agenti uguali ciascuno fa metà della manovra. **Da noi non vale**: le regole di regata dicono chi si muove, e chi ha la precedenza tiene la rotta (regole 14-16).
- **F226** (giochi di corse): evitamento a due distanze, da lontano (pianificare un passaggio) e da vicino (piccole correzioni); un margine perché l'avversario non cambi comportamento di continuo.

## Cosa ha insegnato la 114 (dieci varianti alla boa, nessuna passata)

- Cambiare idea a ogni passo produce zig-zag; tenere una decisione troppo a lungo, anche dopo una virata, produce urti.
- Chi rallenta fino a piantarsi viene urtato (non sotto 1,2 m/s).
- La previsione in linea retta sbaglia vicino alla boa, dove l'altra barca sta per girare.

## Il modello più semplice plausibile

**Una cosa sola cambia: come sceglie la rotta (e ora anche la velocità) chi deve evitare.** Chi cede resta quello che dice la giuria; la partenza fino al via, i punti del giro di boa (`targetOf`), le penalità e i giri restano come oggi.

1. **Quando.** Dopo il via, per ogni rivale non in virata, non nei giri di penalità e non nello stacco. Prima si guarda se c'è bisogno (come F224): qualche barca entro 30 m (`D_CEDE`) con massimo avvicinamento fra i centri sotto 2 lunghezze entro 15 s (`T_CEDE`). Se no, rotta di oggi.
2. **Le scelte.** Prue ogni 5 gradi entro ±90 dalla rotta voluta, **sulle stesse mure** (niente virate né abbattute: come oggi, il filtro `lato`), tolte quelle già vietate oggi (angolo morto, oltre 172 gradi, chi scende non torna verso la bolina, vicino alla boa non si taglia dalla parte interna, voce 207 «non girare addosso»). Per ogni prua due andature, **piena** e **frenata**, ma la frenata esiste solo dove il passo 0 dice che frena davvero (vedi il punto 7).
3. **La previsione.** La propria barca accosta a 25 gradi al secondo (`ACCOSTA`, misurato) e poi va dritta, alla velocità della **polare** per quella prua e quel vento (`rotRiga`, `js/rotta.js`), non a quella di adesso: dalla bolina al traverso la velocità cambia molto. Frenata: la velocità misurata al passo 0, mai sotto 1,2 m/s. Le altre barche vanno dritte alla loro velocità; chi sta già evitando pubblica la prua **e la velocità** scelte (`ndCede` e una velocità nuova), e gli altri prevedono quelle. Distanza fra gli **scafi** (`passaggioScafi`). **Contatto previsto** = scafi a meno di 1 m (ipotesi nostra, margine sulla giuria); **τ** = fra quanti secondi; se nessun contatto entro 15 s, τ = 15. Per il calcolo: prima un conto veloce fra i centri per tutte le scelte, poi quello fra gli scafi per le 6 migliori, fermandosi appena una scelta risulta vietata.
4. **Le regole come divieti** (adattato da F224 alle regole di regata, F15). Per sapere chi cede con le barche vicine si usa la giuria **senza scrivere niente** (una copia di `chiCede1516` che non tocca `R.r16`, o salvandolo e rimettendolo: oggi la funzione scrive la memoria della regola 16 che la giuria poi legge, e chiamarla per dieci barche cambierebbe la giuria). **Entro la zona della boa si usa anche la regola 18 come la vede la giuria** (`debito18`), che oggi la guida salta.
   - Verso ogni barca a cui **deve cedere**: vietate le scelte che passano a meno di 2 lunghezze fra gli scafi; con mure diverse vietato anche **passarle davanti**: al momento del massimo avvicinamento il proprio centro sta avanti alla prua dell'altra (proiezione positiva sulla sua direzione) a meno di 3 lunghezze.
   - Verso le barche a cui **non deve cedere**: nessun divieto finché il contatto previsto è oltre 3 s e lo scafo più vicino oltre 1,5 lunghezze (`ULTIMO`); dentro, diventano ostacoli (regola 14).
   - **Chi ha la precedenza** non può scegliere una prua che avvicina il passaggio con una barca che deve tenersi lontana da lui (regola 16.1), né, se l'ha appena acquistata, una che la stringe (regola 15), salvo che serva a evitare un contatto entro 3 s.
   - Chi ha la precedenza e non deve evitare nessuno tiene la rotta, come oggi.
5. **Il costo**, fra le scelte permesse: 1/τ, più lo scarto dalla rotta voluta (1 ogni 90 gradi), più 0,2 se frenata. Con questi pesi un contatto previsto fra 15 s costa quanto 6 gradi di scarto, uno fra 3 s quanto 30 gradi: ipotesi nostra, si prova anche il peso 0,5 per la frenata. Se nessuna scelta è permessa: quella col τ più lungo, frenata se esiste.
6. **Tenere la decisione** (F224, F226, lezione della 114): prua e andatura scelte restano 2 s, salvo che diventino un contatto entro 2 s **o che una delle due barche viri**; il «cedo a quella barca» resta finché quella barca è entro 30 m o una delle due vira.
7. **Come si frena.** Oggi il rivale rallenta solo lascando tutta la vela, che di poppa e al lasco non toglie quasi niente. Il passo 0 misura sul motore, per bolina, traverso, lasco e poppa, quanto perde in 3 s una barca a 2, 3 e 4 m/s **lascando tutto e cazzando tutto**. Dove nessuna delle due toglie almeno 0,5 m/s in 3 s (ipotesi nostra), la scelta frenata non c'è.
8. **Che cosa si spegne con `v`:** dentro la guida nuova le memorie 1.4.10 (`hp114`) e 1.4.11 (`cm`) non servono (le sostituisce il punto 6) e si spengono; `V105A` è già spenta nel gioco e resta così; la condizione `vic` della voce 98 (stesse mure, quasi parallele) resta come uno dei casi in cui c'è bisogno.

**Da lontano (F226): non in questa prova.** Se la parte da vicino non basta, la prova dopo è l'arrivo alla layline della prima boa: virare sulla layline solo dove c'è un buco di almeno 3 lunghezze fra le barche mure a dritta, se no allungare il bordo. Si scrive solo dopo i risultati di questa.

## Costanti nuove (ipotesi nostre)

Prue ogni 5 gradi, ±90; contatto previsto sotto 1 m fra gli scafi; τ al più 15 s; 6 scelte verificate fra gli scafi; 3 lunghezze davanti con mure diverse; 3 s per chi ha la precedenza; decisione tenuta 2 s; pesi del costo 1/τ, 1 ogni 90 gradi, 0,2 (e 0,5) per la frenata; frenata utile solo se toglie 0,5 m/s in 3 s; velocità frenata misurata al passo 0, mai sotto 1,2 m/s.

## Passi

- **Passo 0 (sul PC, col freno):** misura della frenata sul motore (punto 7); nella copia della 210 una lettera nuova, `v`, combinabile con `w`, `k` e `a`. **Controprove:** (1) senza `v` regate identiche a `q`; (2) con `v` acceso ma soglia di bisogno impossibile, identiche a `q`; (3) **una scena costruita**: due barche verso la layline con mure diverse, chi ha le mure a sinistra deve passare di poppa con `v` (e la giuria non deve dare colpe); (4) la stessa con una terza barca sottovento a chi ha la precedenza: chi ha la precedenza non deve accostare verso di lei.
- **Passo 1 (GitHub, un giro):** semi mai usati 214001-214040, venti 6, 10 e 14, Deriva e Fiocco, casi 6q, 6v, 12q, 12v, 24q, 24v, 24wkav e (dal giro della 210) 24wka sugli stessi semi: 120 regate per caso. Il lettore riporta per caso: contatti per barca (partenza, entro 40 m dalle boe, acqua libera, tutti), **zig-zag** (`R.zzR`, come nella 114), arrivo mediano dei rivali, ferme oltre 10 s, boe dal lato sbagliato (anche come regate con almeno una), scuffie prima dell'arrivo, colpe della giuria per regola (10, 11, 15, 16, 18). **Incroci ravvicinati** misurati dalle tracce e non dalla guida: ogni mezzo secondo, coppie con mure diverse i cui scafi passano a meno di 1 lunghezza, con chi passa davanti. **Il passo 1 non giudica le 6 barche:** con 120 regate i contatti a 6 sono troppo pochi; 6v serve solo a vedere un peggioramento grosso.
- **Passo 2 (PC):** tempo di calcolo per fotogramma con 24 barche, Chromium e Firefox, **il caso peggiore** (il gruppo alla prima boa), non solo la media.
- **Passo 3, conferma:** parte se nel passo 1, per tutte e due le barche, 24v ha almeno il 20% di contatti per barca in meno di 24q e 6v non ne ha più del 20% in più di 6q (attese nostre, scritte ora). Semi mai guardati 214101-214300: 200 semi per 3 venti, **600 regate per barca** (1200 in tutto), casi 6q, 6v, 12v, 24v; poi, se si pensa al gioco, i collaudi della giuria e dei rivali.

## Come si leggono i risultati

**Per 12 e 24 barche (decisione di Ale del 21 dicembre): si guardano i numeri, senza promuovere né bocciare.** La mia attesa, scritta prima: 24v contro 24q −50% di contatti per barca in tutto; 12v vicino alle 6 barche di oggi.

**Perché un giorno entri nel gioco (6 barche) servono soglie, scritte ora, da leggere sulle 600 regate del passo 3** (errore sui contatti in tutto circa 10%):

| # | Cosa, 6v contro 6q | Soglia |
| --- | --- | --- |
| G1 | Contatti per barca in tutto | stima non sopra 0%, fascia al 95% sotto +10% |
| G2 | Zig-zag | non oltre +10% |
| G3 | Arrivo mediano dei rivali | entro ±1% |
| G4 | Ferme oltre 10 s; boe dal lato sbagliato (regate con almeno una) | non di più |
| G5 | Tempo di calcolo con 6 barche, uno su venti, Firefox | non oltre +2 ms |
| G6 | Collaudi della giuria e dei rivali (`avversari_deriva`, `avversari1b`, regole 15-16 e 18) | verdi come oggi |

## Rischi

- **Treni di barche lente:** se tutte frenano, la bolina diventa una fila ferma (lo vedono «ferme» e l'arrivo).
- **Zig-zag fra due scelte vicine nel costo:** la decisione tenuta 2 s serve a questo; se non basta, lo dice lo zig-zag.
- **Chi ha la precedenza agisce tardi:** se l'altra non cede (il giocatore, o un rivale che sbaglia la previsione) a 3 s può essere tardi; è la regola 14 di oggi, con meno margine.
- **Calcolo:** a 24 barche, senza fermarsi alle scelte vietate, circa 13.000 distanze fra segmenti per rivale per fotogramma (conto del revisore): va misurato nel caso peggiore (passo 2) e, se serve, distribuito a turni come i conti della partenza.
- **Vicino alla boa** la previsione in linea retta resta quella che ha fatto fallire la 114: lì il passo 1 dirà se basta guardare tutte le barche insieme.
- **Il pilota** che fa da giocatore nelle misure guida come un rivale: un giocatore vero può comportarsi diversamente.

## Revisione indipendente (21 dicembre, prima del via)

Il revisore ha trovato cinque punti che cambiavano l'esito, tutti corretti sopra: la frenata in poppa che non frena (punto 7); la giuria chiamata per tutte le barche vicine, che avrebbe scritto la memoria della regola 16 (punto 4); la regola 18 assente nella guida (punto 4); chi ha la precedenza che poteva accostare verso una terza barca (punto 4); le memorie di oggi accese o spente senza dirlo (punto 8). Chiariti anche: velocità dalla polare e non quella di adesso, cosa vuol dire «passare davanti», contatto e τ, niente virate fra le scelte, decisione che si lascia se una delle due vira, condizione per la conferma e conto delle regate, il passo 1 che non giudica le 6 barche, calcolo nel caso peggiore, scene costruite per vedere che i divieti funzionano, il caso 24wkav alla pari con 24wka. Il metro degli incroci ravvicinati ora viene dalle tracce, non dalla guida (prima sarebbe stato zero per costruzione).

**Ricerca in più (21 dicembre):** F227 (Qi e altri, 2019): barche a vela autonome che si evitano con le regole di regata, letto solo il riassunto. Non abbiamo trovato lavori che uniscano i «coni» di velocità all'angolo morto di una barca a vela: da noi l'angolo morto è già un filtro sulle scelte. Le varianti di ORCA con responsabilità diversa per ogni agente (chi non reagisce lascia tutta la manovra all'altro, come chi tiene la rotta da noi) sono in `LIBRERIA.md`, non lette.

**Modello:** Opus. **Aspetta il via di Ale.**

## Passo 0, fatto (21 dicembre, sul PC col freno; gioco non toccato)

**Strumenti** (`sperimentale/voce-214/`): `cede214.js` (la guida nuova, che `sperimentale/voce-210/copia.py` inserisce nella copia con la lettera `v`; `misura_210.py` accetta `v`), `frenata.js` e `taglio.js` (banco della frenata), `scene_214.py` e `leggi_scene.py` (scene costruite). Uscite: `frenata.txt`, `taglio.txt`, `scene_finale.txt`.

**Frenata (punto 7).** Lascare tutto toglie almeno 0,5 m/s in 3 s dalla bolina fino a circa 105-115 gradi dal vento (dal 21 al 52% della velocità), al lasco e in poppa quasi niente (0,00-0,04 m/s; a 125-130 gradi 0,01-0,37). Cazzare tutto frena meno di lascare ovunque, e in bolina fa accelerare. **La frenata c'è solo dove la tabella del banco dà almeno 0,5 m/s** (`FR_TAB`, interpolata su angolo e vento): per esempio Fiocco a 6 nodi solo fra 50 e 95 gradi. Nella previsione la barca che frena rallenta come misurato, u(t) = u0·exp(−t/5,9 s) (il 40% in 3 s), mai sotto 1,2 m/s; vale per sé e per le barche che frenano (lo pubblicano).

**Controprove.** (1) Senza `v` la copia è quella della 210: nessuna riga cambia. (2) `v` acceso con la soglia di bisogno a zero: **12 coppie di regate su 12 identiche a `q`** (semi 214901-214903, venti 6 e 14, Deriva e Fiocco; 13 contatti nelle regate, quindi il confronto ha misurato qualcosa). (3) e (4): scene di 25 s, 30 per tipo, semi 214501-214530, `6q` contro `6v`:

| Scena | Cosa conta | Oggi (`q`) | `v` |
| --- | --- | --- | --- |
| 3: B mure a sinistra, A mure a dritta | B attraversa la rotta di A dietro la poppa | 30 su 30 | 29 su 30 |
| | contatti | 1 (colpa di B) | 0 |
| 5: come la 3, più C sottovento ad A e libera dietro (deve tenersi lontana da A) | A poggia oltre 5 gradi (verso C) | 13 su 30, al più 18 | 3 su 30, al più 62 |
| | contatti; B dietro la poppa di A | 0; 30 su 30 | 0; 27 su 30 |
| 4: come la 3, più C sottovento e sovrapposta ad A (C ha la precedenza su A, regola 11) | B dietro la poppa di A | 29 su 30 | **18 su 30** |
| | contatti; A poggia oltre 5 gradi | 2; 19 su 30 | 1; 17 su 30 |

**La scena 5 è stata aggiunta dopo i primi risultati, e lo dico:** la scena 4, come l'avevo costruita, non era quella della proposta (C ha la precedenza su A per la regola 11, quindi A non è «chi ha la precedenza» verso di lei; l'ha notato il revisore). La 5 è quella del testo. La 4 resta, coi suoi numeri.

**Come leggerle.** Scena 3: passa. Scena 5: A accosta verso C in 3 scene su 30 contro 13 di oggi; le 3 sono le partenze più strette (B a 10-13 m dall'incrocio), dove A scansa B entro 3 s, come la proposta permette; in quelle 3 B finisce davanti ad A senza contatto (oggi passa di poppa a 2 m). **Scena 4: peggio di oggi** (B davanti ad A 12 volte contro 1). Causa vista nelle tracce: A, sopravento a C a meno di 2 lunghezze e un po' convergente, deve tenersi lontana da lei; non può poggiare né orzare molto, e frena o poggia forte quando arriva B, così B si trova davanti ad A. Nella scena 4 la guida nuova trova **tutte le scelte vietate nel 57% delle decisioni** (797 su 1410; scena 3: 26%, scena 5: 32%). Le 2 lunghezze da chi va lasciata passare, quando si è già vicini e paralleli, sono strette.

**Correzioni fatte durante il passo 0** (prima nelle scene, poi rimisurate): (a) le 6 scelte controllate fra gli scafi si cercavano fra le più vicine alla rotta, tutte vietate (passavano davanti): ora il conto veloce conosce anche il «passare davanti» e si scorre la lista finché ci sono 6 scelte permesse; (b) nel ripiego, a pari τ, vince la scelta che lascia più spazio a chi va lasciata passare, poi la frenata (prima vinceva la rotta voluta); (c) la frenata nella previsione era istantanea (0,7 della velocità subito) e B tornava su credendo di passare dietro: ora rallenta come misurato. Dal revisore: chi cede a chi si rifà a ogni decisione nuova (resta fermo solo «cedo a quella barca» della decisione tenuta, e si lascia se si apre un debito della 18); la giuria non viene toccata nemmeno in `R.prec[…].acc`; con i giri la regola 21 sopra la 18; la decisione tenuta si lascia cambiando lato; niente frenata sotto 1,2 m/s; «dietro la poppa» misurato dove B attraversa la rotta dell'altra, non al centro. **Da sapere leggendo il passo 1:** oggi la guida scrive la memoria della regola 16 che la giuria poi legge, con `v` no (salvo nel ripiego sulla guida di oggi): le colpe per la 16 fra `q` e `v` cambiano anche per questo.

**Revisione indipendente del codice (21 dicembre):** tre punti gravi e sei minori, tutti corretti sopra (il terzo, i τ del ripiego calcolati a metà, è sparito con la correzione (a): il conto fra gli scafi non si ferma più al primo divieto).

**Prossimo: passo 1** (giro su GitHub, 120 regate per caso), come scritto sopra, senza cambiare la guida: la scena 4 non era una controprova della proposta, e se il peggioramento conta nelle regate lo diranno i contatti e gli incroci ravvicinati del passo 1. Variante già pensata, solo se serve: verso chi va lasciata passare con le stesse mure, quasi paralleli, vietare le scelte che avvicinano invece di quelle che finiscono sotto 2 lunghezze in 15 s. Al misuratore mancano ancora le misure nuove del passo 1 (zig-zag, colpe per regola, incroci ravvicinati dalle tracce, ferme, arrivo mediano).

## Passo 2, fatto (21 dicembre, sul PC col freno)

`sperimentale/voce-210/tempi_210.py --casi 24q,24v,6q,6v --semi 1 --fino 600` (opzione `--fino` aggiunta: si corre fino a 600 s per avere il gruppo alla prima boa; «prima boa» = passi con almeno 5 barche entro 40 m dalla prima boa). Fiocco, vento 10 nodi, un seme, solo simulazione. Il freno ha fatto 6 pause (picco 64 °C): **i massimi non valgono** (1046 e 2053 ms nelle ripetizioni di 24q sono le pause); medie e «uno su venti» sì. Uscita: `sperimentale/voce-214/tempi.txt`.

| ms per passo dopo il via, media / uno su venti | Chromium | Firefox |
| --- | --- | --- |
| 6q | 0,59 / 1,40 | 0,73 / 2,0 |
| 6v | 0,51 / 0,70 | 0,74 / 1,0 |
| 24q | 5,06 / 12,2 | 5,63 / 11 |
| 24v | 2,88 / 4,4 | 4,37 / 7 |
| 24q, gruppo alla prima boa | 8,74 / 16,3 | 8,97 / 14 |
| 24v, gruppo alla prima boa | 3,48 / 6,9 | 4,80 / 8 |

**La guida nuova costa meno di quella di oggi, non di più.** G5 (6 barche, uno su venti, Firefox, non oltre +2 ms): 1,0 contro 2,0, dentro. Il conto del revisore (13.000 distanze a rivale) non si vede, perché la guida nuova lavora solo quando serve e tiene la decisione 2 s. Da notare: con `v` i passi col gruppo alla prima boa sono di più (9928 contro 7132 in Chromium): le barche ci restano più a lungo. Lo dirà il passo 1.

## Passo 1, fatto (21 dicembre; giri 50730788296 Deriva e 50730791522 Fiocco, semi 214001-214040, venti 6, 10 e 14, 3 minuti di preparazione, 120 regate per caso, 0 errori di pagina)

Lettore `sperimentale/voce-214/leggi_214.py`, uscite in `sperimentale/voce-214/giro1/`. Per 12 e 24 barche si guardano i numeri, senza promuovere né bocciare (Ale, 21 dicembre).

**Contatti per barca a regata, in tutto**, Deriva / Fiocco (fra parentesi la fascia al 95%):

| Confronto | Deriva | Fiocco |
| --- | --- | --- |
| 6v contro 6q | −21% [−29, −13] | −6% [−17, +6] |
| 12v contro 12q | −31% [−36, −26] | −29% [−36, −23] |
| 24v contro 24q | −45% [−48, −42] | −48% [−52, −43] |
| 24wkav contro 24wka | −41% [−44, −37] | −38% [−41, −35] |
| 12v contro le 6 di oggi (6q) | −11% [−24, +5] | +18% [+1, +41] |
| 24v contro le 6 di oggi (6q) | +9% [−2, +24] | +58% [+31, +86] |

Alle boe (entro 40 m) il calo è il più grande: −73/−80% a 24 barche, −74/−75% a 12. In acqua libera −33/−44% a 24. Alla partenza (fino a 30 s) −10/−18%. **La mia attesa (24v −50%) è quasi presa; 12v è vicino alle 6 barche di oggi nella Deriva, non nel Fiocco.**

**Quello che peggiora:**
- **Zig-zag** per barca: 6v +14% [+1, +30] Deriva, +11% [0, +23] Fiocco; 24v +19% / +10%; 24wkav +27% / +12%. G2 (non oltre +10% a 6 barche) rischia di non passare alla conferma.
- **Boe dal lato sbagliato**, ogni 100 barche, oggi → `v`: Deriva 12 barche 0,45 → 1,06, 24 barche 1,88 → 4,24 (regate con almeno una: 25 → 31); Fiocco 12 barche 1,21 → 7,73 (14 → 21 regate), 24 barche 3,33 → 4,86 (35 → 48). A 6 barche no (Deriva 1 regata su 120 in tutti e due i casi, Fiocco 4 → 2).
- **Arrivo mediano dei rivali** a 24 barche: +3,1% Deriva, +1,7% Fiocco; a 6 e 12 barche entro ±1% (G3 a 6 barche: +0,8% e +0,5%).
- **Arrivati** a 24: 99,6% Deriva, 99,3% Fiocco (oggi 100% e 99,9%).
- Incroci ravvicinati con mure diverse: −12/−16% a 12 e 24 barche; la parte in cui chi ha le mure a sinistra passa davanti resta circa uguale (60-70%).

Scelte della guida nuova con tutte le prue vietate: 37-46% delle decisioni; frenate 18-23%. Ferme oltre 10 s: zero o quasi in tutti i casi.

**Condizione per il passo 3: presa**, per tutte e due le barche (24v −45% e −48%, serve −20% o meno; 6v −21% e −6%, serve non oltre +20%). Il passo 3 parte col codice di questo giro, senza ritocchi. Zig-zag e boe dal lato sbagliato si guardano lì (G2, G4); se una variante servirà, si scrive dopo.

## Passo 3, conferma (21 dicembre; giri 50751257886 Deriva e 50751262684 Fiocco, semi mai guardati 214101-214300, venti 6, 10 e 14, 600 regate per caso, 0 errori di pagina)

Nel Fiocco un pezzo (semi 214151-214160) si è interrotto a metà senza uscita né registro (macchina di GitHub caduta, non il codice): rilanciato da solo, verde, il giro letto per intero. Uscite in `sperimentale/voce-214/conferma/`. Codice uguale a quello del passo 1.

**6 barche, `6v` contro `6q`, soglie scritte prima:**

| # | Cosa | Deriva | Fiocco | Esito |
| --- | --- | --- | --- | --- |
| G1 | Contatti per barca in tutto (stima non sopra 0%, fascia sotto +10%) | −17% [−20, −14] | −17% [−21, −13] | passa tutte e due |
| G2 | Zig-zag (non oltre +10%) | +14,1% [+8, +20] | +10,1% [+4, +17] | **non passa** tutte e due (il Fiocco di 0,1 punti) |
| G3 | Arrivo mediano dei rivali (entro ±1%) | +0,3% | +0,1% | passa |
| G4 | Ferme oltre 10 s (non di più) | 0,03 contro 0,03 ogni 100 barche | 0 contro 0 | passa |
| G4 | Regate con almeno una boa dal lato sbagliato (non di più) | 9 contro 13 | **25 contro 14** | Deriva passa, **Fiocco no** |
| G5 | Tempo di calcolo, 6 barche, Firefox, uno su venti (non oltre +2 ms) | — | 1,0 contro 2,0 ms (passo 2) | passa |
| G6 | Collaudi della giuria e dei rivali | — | — | non lanciati: prima G2 e G4 |

Boe dal lato sbagliato in tutto, a 6 barche: Deriva 13 → 32, Fiocco 71 → 78 (G4 conta le regate, come scritto; il totale della Deriva cresce lo stesso, e lo dico). Alle boe i contatti calano molto (−53% Deriva, −58% Fiocco), in partenza −14/−15%, in acqua libera −17% Deriva e +6% Fiocco (fasce larghe).

**12 e 24 barche contro le 6 di oggi (si guardano i numeri):** Deriva 12v −8% [−14, −2], 24v +4% [−2, +11]; Fiocco 12v +8% [+1, +16], 24v +29% [+21, +39]. Boe dal lato sbagliato ogni 100 barche: Deriva 3,15 e 6,91, Fiocco 6,27 e 6,35 (oggi a 6 barche 0,43 e 2,37). Arrivo dei rivali +3,3/+3,6% a 12 barche, +8,8/+9,7% a 24.

**Esito: la guida nuova non entra nel gioco così.** Toglie un sesto dei contatti con 6 barche, ma fa più zig-zag (tutte e due le barche) e, nel Fiocco, più regate con una boa dal lato sbagliato. **Prossimo:** cercare la causa dei due difetti nelle regate dove succedono (prima di scrivere qualunque variante), poi varianti dichiarate come scritte dopo questi risultati, provate su semi nuovi.

## Cause degli zig-zag, primo sguardo (21 dicembre, `sperimentale/voce-214/diag_zz.py`, gioco 1.4.64 con la guida scelta nel menù)

12 semi nuovi (214401-214412), 10 nodi, 6 barche, la stessa regata con la guida di oggi e con quella nuova. A ogni zig-zag (metro della voce 114) si guardano le chiamate a `cede214` dei 12 s prima.

- **Su questi semi gli zig-zag con la guida nuova sono meno, non di più:** Deriva 148 → 113, Fiocco 176 → 140. Da un seme all'altro si va da 31 a 6 (seme 214403) e da 7 a 19 (214404): 12 regate sono troppo poche per contraddire la conferma (600 regate, +14% e +10%), e il gioco della 1.4.64 non è uguale alla copia della conferma (niente lettere `w`, `k`, `a`), 10 nodi soli. Si riporta, non decide.
- **Da dove vengono, con la guida nuova** (Deriva / Fiocco): **entra ed esce più volte** dallo stato «devo evitare» 71 / 93 su 113 / 140 (63% / 66%); la scelta nuova cambia lato 17 / 16; cambia barca da evitare 6 / 9; altro con decisioni nuove 15 / 17; senza nessuna decisione nuova 4 / 5.
- Quindi il primo indiziato non è la decisione tenuta solo 2 s, ma **l'entrata e l'uscita**: il bisogno (`bisogno214`) si accende e si spegne attorno alla soglia di 2 lunghezze, e ogni volta la barca passa dalla prua scelta alla rotta voluta e ritorno. **Variante da provare** (scritta dopo aver visto i risultati): isteresi, cioè si esce solo quando il passaggio previsto supera 3 lunghezze (non 2) o dopo 3 s senza bisogno.

## Variante con isteresi (21 dicembre, scritta dopo la conferma: lettere `h` e `s` della copia)

Chi è nello stato «devo evitare» non ne esce appena il bisogno (passaggio previsto sotto 2 lunghezze entro 15 s) si spegne. Tre varianti, nel codice `ISH214` e `ISS214` di `cede214.js`: **`vh`** si resta finché il passaggio previsto è sotto **3 lunghezze**; **`vs`** si resta per **3 s** dall'ultimo istante con bisogno; **`vhs`** si esce solo quando lo dicono tutte e due. Mentre si resta, la scelta è la stessa di prima (prue, divieti, costo). Una virata azzera lo stato. 3 lunghezze e 3 s: ipotesi nostre. Non provata la combinazione più debole («esce appena una delle due lo dice»): sta fra `vs` e `vh`. **Controprova:** `6v` col codice nuovo dà la regata identica alla conferma (seme 214101, Fiocco, 6 nodi, tutti i campi).

**Giro di scelta** (giri 50848439577 Deriva e 50848447051 Fiocco; i primi due, 50845561349 e 50845569198, caduti tutti: su GitHub mancava il tag del gioco 1.4.63, corretto in `copia.py`; semi nuovi 214601-214700, venti 6, 10 e 14, 3 minuti di preparazione, 300 regate per caso; casi 6q, 6v, 6vh, 6vs, 6vhs). **Come si sceglie, scritto prima dei risultati:** fra le tre, le varianti con zig-zag non oltre +10% su `6q` per tutte e due le barche e contatti per barca non oltre +5% su `6v`; fra queste, quella con meno zig-zag (somma delle due barche). Poi **conferma** con le soglie G1-G5 di sopra su semi mai guardati 214701-214900 (600 regate per barca), casi 6q e la variante scelta; G4 (boe dal lato sbagliato) si legge lì, dopo la parte sulle boe.

**Risultati del giro di scelta** (300 regate per caso, 0 errori di pagina; uscite in `sperimentale/voce-214/isteresi/`), contro `6q`, Deriva / Fiocco, fascia al 95%:

| Caso | Contatti per barca | Zig-zag | Arrivo mediano | Contatti contro `6v` | Regate con boa sbagliata (6q: 4 / 6) |
| --- | --- | --- | --- | --- | --- |
| `6v` | −13% / −19% | **+15% / +8%** | +0,3% / +0,3% | — | 6 / 12 |
| `6vh` | −17% / −21% | −36% / −41% | +0,5% / +0,7% | −4% / −3% | 8 / 12 |
| `6vs` | −17% / −18% | −11% / −17% | +0,6% / +1,0% | −5% / +1% | 9 / 11 |
| `6vhs` | −17% / −24% | **−39% / −50%** | **+1,1% [+0,2, +1,7]** / +0,7% | −4% / −6% | 9 / 12 |

**Scelta, con la regola scritta prima: `vhs`** (tutte e tre la rispettano; `vhs` ha meno zig-zag in somma, 2,32 per barca contro 2,58 di `vh`). **Da tenere d'occhio:** nella Deriva l'arrivo dei rivali di `vhs` è +1,1%, appena fuori da G3 (±1%); `vh` è +0,5%. Le boe dal lato sbagliato non cambiano con l'isteresi: nel Fiocco 11-12 regate contro 6 di oggi.

## Boe dal lato sbagliato: cause (21 dicembre, `diag_boe.py`)

Rigiocate su GitHub le 38 regate del Fiocco della conferma con almeno una boa sbagliata (in `6q` o in `6v`), con un registro a ogni boa sbagliata; tutte e 76 identiche alla conferma (la prima prova era con 1 minuto di preparazione invece di 3: regate diverse, errore mio, rifatta). Il «lato sbagliato» nel gioco (`roundCheck`): attraversare nel verso sbagliato la semiretta che parte dalla boa nella direzione d'uscita, a qualunque distanza.

- Nelle 25 regate di `6v` con una boa sbagliata, **12** hanno una decisione della guida nuova nei 10 s prima, spesso con prue molto lontane dalla rotta voluta (−107, −110, −114, −125, −177 gradi) a 2-6 m dalla boa. Le altre 13 non c'entrano con la guida nuova (spesso il rivale sta virando), come le 14 di `6q`.
- Due regate «a giri» (42 boe sbagliate in una di `6v`, 35 in una di `6q`): il rivale che gira a vuoto attorno alla boa, già visto nella 210, c'è anche con la guida di oggi.

**Variante `o`** (scritta dopo questi risultati): fra le prue che la guida nuova valuta, si scartano quelle la cui rotta prevista (accostata e poi dritta, per 15 s) attraversa la semiretta della boa nel verso sbagliato; se non ne resta nessuna, guida di oggi. Per questo controllo la previsione gira senza passare col vento in prua (le scelte sono sulle stesse mure). **Variante `r`:** la stessa correzione del verso in cui si gira anche nella previsione dei contatti (`sim214`), che oggi gira sempre dalla parte più corta, anche passando col vento in prua: un difetto della guida nuova trovato guardando queste regate. Prova locale su 4 regate: `o` toglie la boa sbagliata in 2, una resta, una peggiora (da 1 a 5); `r` non cambia queste 3 regate. Troppo poche per decidere.

**Revisione indipendente (21 dicembre, sul codice di `h`, `s`, `o`, `r`):** un errore grave, mio: in `storta214` il verso era rovesciato (in `roundCheck` da `pa ≥ 0` ad `a < 0` è il giro **giusto**), quindi `o` scartava le prue che giravano bene la boa; la prova locale qui sopra misurava la variante al contrario e non vale. Corretto; i due giri di conferma appena partiti (50863617051, 50863622658) fermati e rilanciati. Con le lettere spente il codice è identico a prima (verificato dal revisore leggendo). Minori: (1) **`s` è più corta di quanto scritto**: durante i 2 s della decisione tenuta il bisogno non si guarda, quindi «3 s dall'ultimo bisogno» vuol dire in pratica una decisione in più dopo l'ultima presa con bisogno; il codice resta quello della scelta, la descrizione è questa; (2) `b.t214` si azzera solo dentro la guida nuova (non durante lo stacco o i giri di penalità): con `h` una barca può rientrare con la soglia di 3 lunghezze dopo molto tempo, raro; (3) con `r` ora gira senza passare col vento in prua anche la previsione dell'altra barca (prima solo la propria: corretto insieme).

## Conferma dell'isteresi e prima prova di `o` e `r` (21 dicembre)

Semi mai guardati 214701-214900, venti 6, 10 e 14, 600 regate per caso e per barca; casi `6q`, `6vhs`, `6vhso`, `6vhsor`. **`vhs` si giudica con G1-G5** (soglie di sopra, scritte prima). **Per `o` e `r` questo giro è il primo**: se una passa G4 vale come scelta, e la conferma va fatta su altri semi (214901-215100).

**Risultati** (giri 50864127983 Deriva e 50864135032 Fiocco, 600 regate per caso, 0 errori di pagina; uscite in `sperimentale/voce-214/conferma-isteresi/`). **`vhs` contro `6q`, soglie scritte prima**, Deriva / Fiocco:

| # | Cosa | Deriva | Fiocco | Esito |
| --- | --- | --- | --- | --- |
| G1 | Contatti per barca | −21% [−24, −18] | −24% [−27, −20] | passa |
| G2 | Zig-zag (non oltre +10%) | −46% [−49, −43] | −48% [−50, −45] | passa |
| G3 | Arrivo mediano (entro ±1%) | +0,8% [+0,4, +1,4] | +0,7% [+0,2, +1,2] | passa (stima; la fascia arriva a +1,4%) |
| G4 | Ferme oltre 10 s | 0 contro 0 | 0 contro 0 | passa |
| G4 | Regate con almeno una boa sbagliata | **18 contro 9** | **37 contro 16** | **non passa** |
| G5 | Tempo di calcolo | — | (passo 2) | passa |

**L'isteresi risolve gli zig-zag** (da +14%/+10% a −46%/−48%) e tiene il calo dei contatti; **resta il difetto delle boe**, ora più grande (con l'isteresi si resta più a lungo nella guida nuova). `o`: Deriva 16 regate, Fiocco 32 (contro 18 e 37 di `vhs`): aiuta poco. **`r` dà regate identiche a `o`** in tutte e due le barche, e non è un caso: con le scelte sulle stesse mure la virata più corta non passa mai col vento in prua (|t0 − t1| < 180), quindi `gira214` non cambia niente; la mia lettura della regata 214183 era sbagliata, e il revisore non l'ha vista. `r` si toglie.

**Cause in Deriva** (`vhso`, 25 regate rigiocate su GitHub, tutte identiche alla conferma, `conferma-isteresi/boe_deriva.txt`): delle 16 boe sbagliate, 4 con decisioni della guida nuova nei 10 s prima, sempre a circa 95 gradi dalla rotta voluta, a 4-8 m dalla boa (la barca si allontana e attraversa al ritorno, fuori dalla previsione di `o`); 5 in virata vicino alla boa; 6 senza la guida nuova; 2 regate «a giri» (33 e 34) come con la guida di oggi.

## Varianti per la zona della boa (21 dicembre, scritte dopo la conferma)

- **`z`**: entro 20 m dalla boa da girare la guida nuova sceglie al più 45 gradi dalla rotta (non 90).
- **`y`**: entro 20 m dalla boa da girare torna la guida di oggi.

20 m e 45 gradi: ipotesi nostre. **Giro di scelta** su semi nuovi 214901-215000 (300 regate per caso), casi `6q`, `6vhs`, `6vhsoz`, `6vhsoy`. **Come si sceglie, scritto prima:** passano le varianti con regate con boa sbagliata non più di `6q` in tutte e due le barche, contatti per barca non oltre +5% e zig-zag non oltre +10% su `6vhs`; fra queste, quella con meno regate con boa sbagliata. Poi conferma su 215001-215200 con G1-G5.

**Risultati del giro di scelta** (giri 50881624582 Deriva e 50881631037 Fiocco, 300 regate per caso, 0 errori di pagina; `sperimentale/voce-214/boa-zy/`). Deriva / Fiocco:

| Caso | Regate con boa sbagliata (6q: 4 / 8) | Contatti contro `6vhs` | Zig-zag contro `6vhs` | Contatti contro `6q` | Zig-zag contro `6q` | Arrivo contro `6q` |
| --- | --- | --- | --- | --- | --- | --- |
| `6vhs` | 7 / 12 | — | — | −24% / −23% | −47% / −47% | +1,4% / +1,1% |
| `6vhsoz` | **6** / 14 | +1% / 0% | −6% / −2% | −23% / −23% | −50% / −48% | +1,1% / +1,1% |
| `6vhsoy` | **4 / 7** | +2% / +1% | +6% / +7% | −22% / −22% | −44% / −43% | +0,6% / +1,0% |

**Scelta, con la regola scritta prima: `vhsoy`** (`z` non passa nella Deriva). Boe sbagliate ogni 100 barche con `y`: 0,27 e 0,47 (oggi 0,27 e 0,53). **Da tenere d'occhio per G3:** su questi semi l'arrivo di `vhs` è +1,4% nella Deriva; con `y` +0,6% e +1,0%.

**Conferma** su semi mai guardati 215001-215200 (600 regate per barca), casi `6q` e `6vhsoy`, soglie G1-G5 di sopra.

**Revisione indipendente di `y` e `z` (21 dicembre): un errore grave, mio.** Nel ramo `y` la guida di oggi veniva chiamata **dopo** che la guida nuova le aveva cancellato le memorie (`rottaU`, `cedeDa`, `cedeA`) a ogni passo: chi aveva la precedenza poteva sommare gli scarti, chi cedeva perdeva la continuità. In più la decisione tenuta (2 s) e il caso «nessuno a cui cedere» decidevano ancora dentro i 20 m. **I numeri di `6vhsoy` qui sopra misurano quella versione e non valgono come scelta.** Corretto: il controllo della boa sta in cima alla guida nuova (subito dopo la virata), le memorie della guida di oggi restano intatte (si azzerano una volta sola entrando, se la guida nuova stava decidendo), e c'è un contatore (`R.n214y`, sesto numero di `n214`) per vedere che il ramo scatta davvero. Con lettere spente niente cambia (verificato dal revisore). Note: sull'ultimo lato (arrivo) `y` non vale; con `y` e `z` insieme vince `z`. La conferma appena lanciata (50889246956, 50889255089) è stata fermata.

**Rifatti insieme:** scelta di `6vhsoy` corretta sui semi 214901-215000 (si confronta con `6q` e `6vhs` dello stesso giro, che non cambiano: le regate sono deterministiche) con la stessa regola scritta sopra; e conferma `6q`, `6vhsoy` sui semi 215001-215200, che vale solo se la scelta passa.

**Risultati, `y` corretto** (giri 50889608834 e 50889622331 la scelta, 50889615208 e 50889628613 la conferma; 0 errori di pagina; `sperimentale/voce-214/boa-y2/`). Il ramo `y` scatta davvero ma poco: 206 passi in 300 regate nella Deriva, 139 nel Fiocco (vicino alla boa la guida dei rivali entra raramente nel punto in cui si cede).

- **Scelta** (214901-215000, contro `6q` e `6vhs` dello stesso giro): Deriva passa (regate con boa sbagliata 4 contro 4; contatti +2%, zig-zag +8% su `vhs`); **Fiocco no: 10 contro 8** (zig-zag +10%, al limite). Con la regola scritta prima `y` non è scelta.
- **Conferma** (215001-215200, 600 regate per barca), `6vhsoy` contro `6q`, solo come numeri:

| # | Deriva | Fiocco |
| --- | --- | --- |
| G1 contatti per barca | −19% [−22, −16] | −20% [−24, −17] |
| G2 zig-zag | −40% [−44, −37] | −47% [−50, −44] |
| G3 arrivo dei rivali | +1,0% [+0,6, +1,5] (sul limite) | +0,3% [−0,1, +0,8] |
| G4 ferme oltre 10 s | 0 contro 0,03 ogni 100 barche | 0 contro 0 |
| G4 regate con boa sbagliata | 12 contro 16 | **23 contro 22** |
| boe sbagliate in tutto, ogni 100 barche | 3,40 contro 0,57 (tre regate «a giri»: 10, 40, 43) | 0,83 contro 2,37 (due «a giri» in `6q`: 10, 40) |

**Come lo leggo.** Su questi semi la differenza delle boe fra la guida di oggi e quella nuova è sparita (23 contro 22, 12 contro 16), mentre nella conferma di `vhs` (37 contro 16) e nella scelta (10 contro 8) c'era. Le regate «a giri» attorno a una boa ci sono con tutte e due le guide e pesano più di tutto il resto sul totale: sono la voce 211/210, non la 214. **Con le soglie scritte prima `vhsoy` non è dimostrata per il gioco** (G4 Fiocco: una regata in più; scelta del Fiocco non passata). G5 misurato solo per `v` (passo 2); G6 (collaudi della giuria e dei rivali) non lanciato. **Da decidere con Ale:** se basta questo per provarla nell'allenamento al posto della «guardano tutte» di oggi (che è `v`, senza isteresi), o se prima si guardano a mano le regate del Fiocco con `y` e una boa sbagliata.


## Via la guida «di oggi» (2 gennaio 2027, Ale: «toglierei proprio la guida "di oggi" perché non ha più senso»)

**Perché.** Nelle regate registrate a 24 barche col Fiocco: 4, 19, 22 e 25 contatti fra rivali con «di oggi», circa 2 a regata con «guardano tutte». Lucio aveva scelto «di oggi» credendo che fosse quella giusta: anche il nome inganna. A 6 barche, 600 regate per barca (sopra): contatti −19% e −20%, zig-zag −40% e −47%, arrivo +1,0% e +0,3%, regate con boa sbagliata pari.

**Cosa cambia:** la riga «Guida dei rivali» sparisce dall'allenamento e i rivali «guardano tutte» sempre, anche nei tornei e nella carriera. Scuola e lezioni restano come sono.

**Prima si misura sul gioco di oggi** (1.5.17), guida vecchia e nuova sugli stessi semi: 4, 6 e 12 barche (`conta_211.py`); a 24 è in corso. Mai misurate prima 4 e 12 con questo gioco. **Cambiato il 2 gennaio, prima di vedere i risultati (Ale: si corre a 24, le piccole solo per finali e sfide): i 12 non si misurano, decide il 24, 4 e 6 fanno da controllo.** Soglie, scritte prima: contatti fra rivali **non in più** in nessun caso; regate non finite dai rivali e boe sbagliate non in aumento dimostrato (fascia al 95%); tempo mediano entro l'1,5%; millisecondi a passo riportati. Poi collaudi di giuria e rivali, e revisione indipendente.

**Risultato a 24 barche** (giri 53271570159 e 53264908121, semi 211601-610, venti 6, 10 e 14, 30 regate per barca a coppie, 0 errori di pagina; `sperimentale/voce-214/due_guide.py`), «di oggi» → «guardano tutte»:

| | Deriva | Fiocco | Soglia |
| --- | --- | --- | --- |
| contatti fra rivali | 588 → 121 | 553 → 86 | passa |
| boe sbagliate | 5 → 7 [−3, +6] | 9 → 10 [−6, +8] | passa |
| rivali non arrivati (su 690) | 0 → 2 [0, +5] | 0 → 7 [+2, +12] | **Fiocco non passa** |
| tempo mediano | +5,81% | +3,37% | **non passa** (1,5%) |
| partiti oltre 60 s dal via (senza soglia) | 0 → 22 | 10 → 51 | — |
| tocchi di boe (senza soglia) | 250 → 200 | 378 → 290 | — |
| ms a passo | 1,38 → 1,27 | 1,69 → 1,79 | si riporta |

Le soglie non si cambiano: due su quattro non passano. Causa dei ritardi alla partenza e dei non arrivati: non cercata. In corso 4 e 6 barche.

**Risultato a 4 e 6 barche** (giro 53272229172, semi 212001-040, venti 6, 10 e 14, 120 regate a coppie per caso, 0 errori di pagina), «di oggi» → «guardano tutte»:

| | Deriva 4 | Deriva 6 | Fiocco 6 | Soglia |
| --- | --- | --- | --- | --- |
| contatti fra rivali | 35 → 31 [−14, +6] | 113 → 65 [−67, −31] | 61 → 31 [−47, −14] | passa |
| boe sbagliate | 0 → 1 [0, +3] | 3 → 3 | 2 → 3 [−4, +7] | passa |
| rivali non arrivati | 0 → 1 [0, +3] | 0 → 0 | 0 → 0 | passa |
| tempo mediano | +0,20% | +0,72% | +0,12% | passa |
| partiti oltre 60 s dal via (senza soglia) | 2 → 11 (su 360) | 5 → 41 (su 600) | 18 → 47 (su 600) | — |

A 4 e 6 barche passano tutte le soglie. I ritardi alla partenza crescono in tutti i casi, anche a 24: è il difetto da cercare per primo. Si aspetta la risposta di Ale sui due difetti a 24 prima di toccare il gioco.

**Nel gioco dalla 1.5.18** (Ale, 2 gennaio: «la guida "di oggi" è obsoleta, non saprei perché dovrei sceglierla»), con le due soglie a 24 barche non passate e dette. Vale in allenamento, tornei e regate della carriera di prova; restano con la guida vecchia Scuola, esercizi e le due regate a due barche. Revisione indipendente: nessun difetto bloccante, un testo falso corretto. Giro completo 53275206845: tredici collaudi rossi, tutti per confronti o campioni tarati sulle regate di prima, nessuno per un difetto del gioco; corretti e ripassati (53276665160, 53282858247, 53283888539, 53286258153). Distacchi del triangolo su 160 regate: segno giusto 1302 su 1326 (giro 53285219079).

## Chi parte tardi (2 gennaio 2027, con la 1.5.18)

**Uno per uno** (`sperimentale/voce-214/partenze_tardi.py`, giro 53290802620, 240 regate a 6 barche, semi 212001-040, 0 errori di pagina): partiti oltre 60 s dal via 41 su 600 in Deriva e 47 su 600 nel Fiocco, gli stessi numeri di stamattina. Dal via al taglio queste barche passano **il 69% (Deriva) e il 63% (Fiocco) del tempo oltre la linea**: partite in anticipo o finite fuori dall'estremo, non riescono a tornare. Il resto è dietro la linea, metà cedendo e metà navigando; ferme 0-1%.

**Meccanismo, visto nelle tracce:** chi è oltre la linea deve virare o strambare per tornare; se intanto deve cedere a una barca accanto, `cede214` misura gli scarti dalla bolina stretta sulle mure che ha, cioè **via dalla linea**. Esempio: Fiocco, seme 212036, 10 nodi, barca 3, dagli 8 agli 80 s se ne va di bolina fino a 230 m di lato e 87 m oltre la linea, poi torna e taglia a 160 s. È il sospetto del revisore. La correzione c'è dalla 1.4.73 (`OCS218`, §9.36 della 218) ma vale solo nel Fiocco a 24 barche.

**Variante a** (`rientro-a.patch`): `OCS218` in tutte le regate con questa guida. Nessuna costante nuova. Il Fiocco a 24 non cambia: lì i ritardi hanno un'altra causa, da cercare.

**Criteri, scritti prima dei risultati.** Scelta: semi 212001-040 a 6 barche (120 regate per barca) e 211601-610 a 24 in Deriva (30 regate). Conferma su semi mai guardati solo se passa.

| Cosa | Soglia |
| --- | --- |
| contatti fra rivali | non in più in nessun caso (regola di Ale) |
| partiti oltre 60 s dal via | almeno un terzo in meno a 6 barche |
| boe sbagliate, non arrivati | nessun aumento dimostrato (fascia al 95%) |
| tempo mediano | non più lento dello 0,5% |

**Diagnosi a 24 barche** (giro 53290805138, 60 regate, semi 211601-610, 0 errori):

- **Chi non arriva non è perso.** Tutti e 9 (2 in Deriva, 7 nel Fiocco) erano sull'ultimo lato e navigavano verso l'arrivo, a 30-240 m dalla linea, quando si è chiusa la finestra d'arrivo (1,5 volte il tempo del primo). È l'1% nel Fiocco; Ale l'11 novembre aveva lasciato la finestra com'è col 3% (`DECISIONI.md`). Non è un guasto della guida: sono barche lente, sette su nove a 6 nodi.
- **Deriva, 22 in ritardo su 690:** 43% del tempo oltre la linea, il resto dietro, metà cedendo e metà navigando.
- **Fiocco, 51 su 690:** solo il 13% oltre la linea (`OCS218` lì c'è già). Il 51% è dietro la linea a cedere e il 36% a navigare: è l'affollamento, cioè il limite già dichiarato nella 218 (§9.41).

**Variante a, scelta** (giri 53291768119 e 53291771220, «gioco» → «variante», stessi semi, 0 errori):

| | Deriva 6 (120 regate) | Fiocco 6 (120 regate) | Deriva 24 (30 regate) |
| --- | --- | --- | --- |
| contatti fra rivali | 65 → 58 [−15, +1] | **31 → 33 [−4, +8]** | 121 → 106 [−36, +5] |
| contatti tutti, pilota compreso | 114 → 110 | **56 → 66 [−2, +24]** | 136 → 125 |
| partiti oltre 60 s | 41 → 24 (−41%) | 47 → 29 (−38%) | 22 → 17 |
| boe sbagliate | 3 → 1 | 3 → 4 [−2, +4] | 7 → 4 |
| non arrivati | 0 → 0 | 0 → 0 | 2 → 2 |
| tempo mediano | −0,28% | −0,07% | +0,08% |
| tocchi di boe (senza soglia) | 163 → 201 [+14, +67] | 243 → 276 [+11, +55] | 200 → 207 |

In Deriva passa tutte le soglie; **nel Fiocco no, 2 contatti in più.** La fascia dice che può essere il caso: si rimisura su 300 regate per barca mai guardate (semi 212101-200, giro 53293986209). I tocchi in più sono soprattutto lo spillo della linea (lato 0: 99 → 125 e 109 → 129): chi torna ci passa sopra; è la voce 211.

**Conferma** (giro 53293986209, 300 regate per barca, semi mai guardati 212101-200, 0 errori):

| | Deriva 6 | Fiocco 6 |
| --- | --- | --- |
| contatti fra rivali | 177 → 174 [−15, +9] | **109 → 113 [−8, +17]** |
| partiti oltre 60 s (su 1500) | 76 → 48 (−37%) | **103 → 78 (−24%, soglia un terzo)** |
| boe sbagliate | 7 → 4 | 11 → 5 |
| non arrivati | 2 → 3 [0, +3] | 0 → 0 |
| tempo mediano | −0,30% | −0,07% |
| tocchi di boe (senza soglia) | **400 → 502 [+62, +140]** | 623 → 672 [+5, +92] |

**Esito: nel Fiocco non entra** (contatti in più in tutte e due le prove, anche se ogni volta dentro il caso). **In Deriva passa tutte le soglie a 6 e a 24, ma tocca lo spillo un quarto di volte in più,** cosa che non avevo messo fra le soglie. Il gioco non è toccato: decide Ale se farla entrare subito in Deriva o insieme alla 211.
