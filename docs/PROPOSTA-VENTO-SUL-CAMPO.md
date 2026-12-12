# Proposta: il vento diverso da un punto all'altro del campo (voce 137)

*Fermata 1, 30 novembre 2026 (Opus). Domanda di Ale: «i venti e le raffiche si possono migliorare?». Nessun codice nel gioco finché non c'è il via. Legata all'idea 136 (lezioni sui salti, `IDEA-LEZIONI-SALTI.md`).*

## 1. Com'è oggi (letto nel codice, 1.3.93)

- **Salti** (`SALTI2`, `newShift`, `stepShift`, `js/motore.js`): un solo numero di gradi per tutto il campo (`shiftDeg`). Quando il vento gira, gira **nello stesso istante per tutte le barche**. Oscillante 2 regate su 3 (±12-15°, mezza oscillazione 60-75 s), persistente 1 su 3.
- **Raffiche** (`spawnGust`, `ventoDa`, `js/gioco.js`): zone che vanno sottovento a 0,8 volte la velocità del vento; nelle regate lunghe 80-160 m di raggio, 2-4 minuti di vita. Danno **solo vento in più** (`k` sempre positivo), ognuna con un suo piccolo salto (`sh`). Nascono sopravento a una barca a caso, a destra e a sinistra con la stessa probabilità.
- **Rivali** (`js/regate.js`, bolina): virano a tempo (`boardMax`) o per la marcatura, non guardano né salti né raffiche.
- Semplificazioni già dichiarate (`archivio/PROPOSTA-SALTI-VENTO.md` §8): vento oscillante uguale ovunque; periodi accorciati.

**Cosa manca per imparare la tattica:** il salto non si vede arrivare (tutti lo prendono insieme), non ci sono buchi di vento da evitare, e nessun lato del campo ha più pressione dell'altro (F102: il lato si sceglie anche per la pressione).

## 2. Il modello più semplice plausibile, in tre tappe

Ogni tappa ha il suo interruttore, spento di partenza: a interruttore spento il gioco resta **identico al bit**. **Solo nelle regate lunghe del torneo e dell'allenamento** (dove già ci sono le raffiche come zone, `gustZona`); la Scuola non cambia.

### Tappa 1: i cali (buchi di vento)
Una parte delle zone di raffica diventa un **calo**: stesso disegno sull'acqua ma più chiaro, `k` negativo. Nessuna fisica nuova: è la stessa zona con il segno cambiato.
- `CALI_FRAZ` = 0,35: frazione delle zone che sono cali. **Ipotesi nostra.**
- `CALI_K` = da −0,15 a −0,30: il vento nel calo è dal 70 all'85% del medio. **Ipotesi nostra**, da confrontare coi dati NOAA (F105, vento medio di 2 minuti contro quello di 10: quanto scende sotto la media).
- Il calo porta anche un piccolo salto, come la raffica (F68: un cambio di pressione porta di solito un'altra direzione).

### Tappa 2: il salto che arriva
L'oscillazione (e la rotazione persistente) **viaggia sottovento** alla stessa velocità delle raffiche: in un punto più a valle arriva dopo. Il salto in un punto è `S(t − d/c)`, con `d` la distanza lungo il vento da un riferimento sopravento al campo e `c` = 0,8 × vento (la stessa velocità delle zone di oggi, per coerenza; **ipotesi nostra**).
- Con 10 nodi, `c` è circa 4 m/s: sulla bolina lunga (620 m) il salto ci mette circa 2 minuti e mezzo a scendere dalla boa alla linea. Chi è più sopravento lo prende prima, e chi è dietro lo **vede arrivare** guardando la prua delle barche davanti. È quello che si fa in mare; la fonte va cercata (§5).
- **Come si vede (cambiato dopo aver letto F160 per intero):** i salti di direzione **non si leggono sulle increspature**, si vedono dagli angoli delle barche più avanti. Quindi niente segni nuovi sull'acqua: bastano le barche (rivali e fantasmi) che il gioco disegna già, più le zone di pressione, che portano un loro salto (F68). Meno lavoro di prima. Ale e Lucio giudicano su immagini se si capisce.

### Tappa 3: il lato con più pressione
In ogni regata un lato del campo (sinistra o destra, estratto dal seme) ha **più zone di raffica e meno cali**. Lo si vede prima del via guardando l'acqua (F102, Chieffi: scegliere il lato secondo la pressione).
- `PRESS_LATO` = 0,65: probabilità che una zona di raffica nasca dal lato forte (oggi 0,5). **Ipotesi nostra.**

## 3. Criteri (soglie scritte ora, attese nostre)

Misure sul giro «Misura» di GitHub, semi di guardia 7001-7300 per scegliere, conferma su 7301-7600 mai guardati (regola dei semi). Prima si misura il gioco com'è sugli stessi semi.

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Interruttori spenti: `impronta1b.js`, `polare.js`, `raffiche_e_virate.js` e i confronti al bit dei collaudi identici | identici |
| C1 | (tappa 1) Tempo di bolina passato in un calo (vento sotto il 90% del medio), pilota | dal 10 al 30% |
| C2 | (tappa 1) Fattore di raffica della voce 78 (`misura_raffiche_vere`) | mediana fra 1,08 e 1,16 (oggi 1,12), 99° percentile ≤ 1,30 |
| C3 | (tappa 1) Vento medio sentito dalle barche in bolina rispetto a oggi | entro ±5% |
| C4 | (tappa 2) Ritardo misurato del salto fra due punti a 100 m lungo il vento | 100/c entro ±10% |
| C5 | (tappa 2) La regola della lezione 11 resta vera: in vento oscillante il pilota che vira sugli scarsi batte quello che vira a tempo | in almeno 60 coppie su 100 |
| C6 | (tappa 2) Il pilota che vira quando vede scarsa la barca davanti batte quello che vira quando è scarso lui | in almeno 55 coppie su 100 (se no: il salto che arriva non serve a niente in gioco) |
| C7 | (tappa 3) Il pilota che va verso il lato forte batte quello che va dall'altra parte | in almeno 60 coppie su 100, guadagno mediano fra il 2 e l'8% del tempo di bolina |
| C8 | (tutte) Il caso non deve decidere tutto: fra rivali con le stesse doti, regate vinte dal più forte del gruppo | non più di 10 punti sotto il valore di oggi |
| C9 | (tutte) Tempo di calcolo per passo | non più del 10% in più |
| K7 | Pannello a 1360x650 | come sempre, zero pixel in più |
| V | (tappe 1-2) Cali e segni del salto si distinguono sull'acqua | Ale e Lucio su immagini in Chrome e Firefox |

Per C5 e C6 serve un pilota nuovo che sappia virare sui salti (oggi il pilota dei collaudi non li guarda). È una parte del lavoro, ed è anche lo strumento della misura proposta nell'idea 136.

## 3 bis. I rivali vedono quello che vedresti tu (Ale, 30 nov: «gli avversari sarebbero svantaggiati, come si risolve?»)

- **Regola:** ogni tappa entra nel torneo **solo insieme alla parte dei rivali**; prima si prova nell'allenamento, dove C8 misura quanto perdono i rivali che non vedono.
- **Senza barare:** il rivale legge il vento solo dove lo vedrebbe un velista (l'acqua davanti e sopravento entro `VISTA` m, le barche davanti), mai il vento di tutto il campo.
- **Regole semplici:** devia attorno a un calo se costa poca strada; vira sullo scarso visto, con l'isteresi che c'è già (`boardT`); prima del via sceglie il lato dove conta più raffiche.
- **Doti:** gli esperti guardano più lontano e reagiscono prima (`VISTA` e `react` più grandi), i principianti vedono meno e sbagliano di più. **Ipotesi nostre**, da tarare sul banco.
- **Criterio in più (R1):** con la parte dei rivali accesa, fra il pilota che legge il vento e i rivali esperti il distacco medio torna entro ±10% di quello di oggi.

## 4. Rischi

- **Rivali ciechi:** senza la loro parte (§3 bis) non vedono cali, salti né lato forte; tu guadagneresti su di loro e gli esperti diventerebbero più facili (voce 2). Per questo nel torneo si accende solo con la loro parte; il lavoro si lega alla 114 (macchina a stati).
- **Più fortuna:** cali e lati possono decidere una regata. C8 è la guardia; se non passa, le costanti si abbassano e lo si dice.
- **Tutti i confronti al bit delle regate cambiano** quando l'interruttore si accende: riferimenti nuovi per i collaudi delle regate (`regole_15_16`, `regola18`, `coach`, `storico_rivali`, `freccia`…), e misure di riferimento rifatte (voce 109).
- **Coach, aiuto «scarso/buono» e layline:** oggi conoscono il vento medio uguale ovunque. Con la tappa 2 devono usare il vento nel punto della barca (l'aiuto) o dirlo (il Coach). Da controllare uno per uno.
- **Testi:** la lezione 11 e la finestra del torneo («il vento è quello di un campo di regata vero») vanno riletti.
- **Periodo accorciato più propagazione:** la lunghezza dell'onda del salto (circa 600 m con 10 nodi) è simile alla bolina, come in mare con periodi veri e boline vere; è un'ipotesi da tenere d'occhio, non una misura.

## 5. Fonti

- **Già in elenco:** F31 e F32 (la raffica scurisce l'acqua), F68 (un cambio di pressione porta un'altra direzione), F81 (raffiche e cali, deriva singola), F102 (lato secondo la pressione e salti, Chieffi; numeri da ricontrollare sul video), F41, F113 e F114 (regole dei salti), F105 (dati NOAA delle raffiche).
- **Cercate il 30 novembre (solo risultati di ricerca, pagine da leggere prima di usarle in un testo):** F150 (US Sailing: il calo è acqua più chiara e più liscia), F151 (Bethwaite tramite Sailzing: l'acqua è circa metà raffica e metà calo), F152 (Bureau of Meteorology: raffiche fino al 40% sopra il medio in 10 minuti), F153 (le barche sopravento annunciano i salti, senza dire quanto prima).
- **Seconda ricerca (30 novembre sera):** F151 completata (raffica e calo si alternano in media ogni 60 s circa, con qualunque vento); F154 (Dellenbaugh: con vento leggero conta più la pressione, con vento forte i salti); F155 (oltre la velocità di carena più vento serve poco); F156 (raffiche scure e barche vicine che sbandano; il suo «doppio del vento» non si usa). Ancora non trovati: quanto scende il vento in un calo, quanto prima si vede un salto sulle barche davanti, a che velocità scende un salto (una rivista la dice «particolarmente incerta»).
- **Cosa cambia ancora:** criterio nuovo **C10** (tappa 1): fra l'entrata in una raffica e quella in un calo, il pilota in bolina impiega in media fra 30 e 120 s (F151 dice circa 60). **C7 si divide per vento:** il lato forte deve valere di più col vento leggero del torneo che con quello forte (F154); la fisica della barca lo dovrebbe dare da sola (F155), e la misura lo controlla.
- **Terza ricerca (30 novembre sera, articoli scientifici):** F157 (sul mare lo scarto tipo della velocità del vento è l'8-10% della media, misurato), F158 (le strutture grandi del vento viaggiano circa alla velocità media), F159 (scarto tipo della direzione circa 12° sulla terra, meno sul mare).
- **Cosa cambia per la terza ricerca:** `CALI_K` scende a **da −0,10 a −0,25** (vento nel calo fra il 75 e il 90% del medio): con uno scarto tipo del 10% (F157), il 75-80% è già un calo raro. Criterio nuovo **C11**: lo scarto tipo del vento sentito dal pilota in bolina, su 10 minuti, fra l'8 e il 15% della media (F157; un po' di più perché la vela sta più in basso dell'anemometro e le raffiche del gioco sono più rade; ipotesi nostra). `c` si prova in due varianti nello stesso giro: 0,8 × vento (come le raffiche di oggi) e 1,0 × vento (F158). **C12, solo riportato:** lo scarto tipo della direzione sentita in bolina; F159 dà circa 12° sulla terra, sul mare deve venire di meno. Se il gioco sta sopra, si dice (oggi le oscillazioni da sole fanno 8-11°).
- **Cosa cambia nella proposta:** il disegno del calo (più chiaro e liscio) ha ora una fonte; `CALI_FRAZ` si sceglie in modo che raffiche più cali coprano circa metà del campo (F151; oggi le raffiche coprono il 35-42% della bolina, voce 63), resta comunque un'ipotesi nostra. **Non trovati:** di quanto scende il vento in un calo (`CALI_K` resta ipotesi nostra; si può stimare dai dati NOAA F105) e quanti secondi prima le barche davanti mostrano il salto (`c` resta ipotesi nostra).

## 6. Costo e ordine

Opus. Tappa 1 media (riusa le zone di oggi), tappa 2 grossa (vento in ogni punto, pilota nuovo, disegno), tappa 3 media. Ogni tappa ha la sua Fermata 2 e il suo giro mirato su GitHub; il giro completo a fine tappa. Consiglio: **prima la tappa 1**, che costa meno e da sola già insegna qualcosa (evitare i buchi), poi la 2, che è quella che serve alle lezioni sui salti (136).

**Da Ale serve:** il via (anche solo alla tappa 1) e, a lavoro fatto, la prova a occhio su immagini (criterio V).

## 7. Fonti in `fonti-pdf/vento-137/` (fuori da git): tutte lette

Lette intere il 30 novembre (§8) e il 1° dicembre (§9): TNO 1991 (F157), Larsén 2026 (F157), Chowdhuri e altri 2025 (`Taylor-clearcut-arxiv-2025.pdf`, F164), manuale World Sailing (F163, per intero le parti sul vento: sezioni A, E, J, L, N, U, W; il resto parla di uffici, barche e documenti). **Restano fuori:** Speed & Smarts n. 122 e 129 (hyse.org, irraggiungibile il 30 novembre) e gli articoli di Cheng 2017 e Hilland-Christen 2024 (F158, non scaricabili come PDF; i loro risultati sono riassunti in F164).

## 8. Letti interi il 30 novembre (lavoro leggero)

SE-001 e SE-002 (F160), dispensa Snipe (F161), parti sul vento delle regole World Sailing (F162). Cosa cambia: la tappa 2 non disegna segni nuovi sull'acqua (§2, tappa 2); per le lezioni dell'idea 136 c'è una cornice pronta, i tre tipi di lato di Walker (oscillante, un lato favorito, nessuno dei due) e la regola del rischio (SE-002: meglio tante mosse sicure, come virare sullo scarso, che una scommessa sugli angoli del campo). Restano da leggere a capitoli: TNO, Larsén 2026, manuale World Sailing.


## 9. Letti interi il 1° dicembre: cosa cambia

**Cosa dicono, in breve.**
- **Quanto varia il vento sul mare (F157).** Le misure del TNO a West Sole danno circa **15% su un'ora col vento leggero** e **8-10% sopra 10 m/s** (circa 20 nodi). Dentro 3 minuti la variazione è molto minore (4-8% a 73 m): **col vento leggero buona parte della variazione è lenta, di minuti**. Sul mare queste variazioni lente sono più forti di quanto prevedono i modelli fatti sulla terra. Larsén 2026 (13 stazioni del Mare del Nord, licenza CC BY 4.0) dice lo stesso: col vento leggero la variazione cresce, perché contano i vortici grandi. Con la formula di Jeans (2024), citata da Larsén, a 10 m di quota: 14% con 6 nodi, 10% con 10 nodi, 8,5% con 16 nodi. Vicino all'acqua la variazione è un po' più alta che a 10 m; nessuna delle due fonti misura sotto i 10 m. La formula neutra del TNO, portata a 3 m (l'altezza di una vela), dà circa 9% col vento medio-forte (conto nostro).
- **A che velocità viaggiano le strutture del vento (F164).** Chowdhuri e altri (2025) misurano su una radura in un bosco, con un vento molto più turbolento che sul mare: le strutture viaggiano fra **0,7 e 1,0 volte** il vento medio, secondo il metodo di calcolo. Gli altri studi che citano danno 0,67-0,8 (vigneto) e circa 1 per le strutture grandi (Cheng 2017, Higgins 2012). Mentre viaggiano, le strutture si deformano, tanto più quanto più il vento è turbolento. Sul mare la turbolenza è circa cinque volte più bassa, quindi l'idea di un salto che scende sottovento senza deformarsi regge meglio. Resta però una semplificazione, e va dichiarata.
- **Il comitato di regata (F163).** Il vento cambia da un punto all'altro del campo: è diverso ai due estremi di una linea lunga, fra la boa di bolina e il battello, fra il giro interno e quello esterno del trapezio. Salti di **5-15°** sono normali e non fanno cambiare il percorso; ci si pensa da 20° in su; il percorso si sposta solo se il salto durerà almeno tutta la bolina dopo. Il manuale distingue quindi, come il gioco, i salti che vanno e vengono da quelli che restano. Nessun numero sui cali né su quanto prima si vede arrivare un salto.

**Cosa cambia nella proposta (prima di qualunque misura, quindi non è un ritocco a risultati visti).**
- **C11 diviso per vento.** Lo scarto tipo del vento sentito dal pilota in bolina su 10 minuti resta fra l'8 e il 15%. In più, col vento leggero del torneo (8 nodi o meno) deve stare **almeno al 10%** (F157: 14% con 6 nodi, circa 15% su un'ora). Se il gioco di oggi sta già sotto, lo si riporta com'è: è un'informazione, non un motivo per cambiare le soglie.
- **Criterio nuovo C13 (tappa 1, solo riportato):** quanta parte della variazione è lenta. Si confronta lo scarto tipo su 10 minuti con quello dentro finestre di 1 minuto; col vento leggero ci si attende che la parte lenta sia la maggiore (F157, I3 contro I60). È l'argomento per fare i cali come zone grandi che si attraversano e non come un tremolio veloce del vento. Senza soglia: non c'è un numero misurato all'altezza di una vela.
- **`c` in tre varianti nello stesso giro:** 0,7, 0,8 e 1,0 volte il vento (prima erano due). 0,7 è il valore che Chowdhuri preferisce, 1,0 quello degli altri studi sulle strutture grandi. Il costo è solo qualche lavoro in più su GitHub.
- **Semplificazione da dichiarare nel gioco (tappa 2):** il salto scende sottovento senza deformarsi. In mare le strutture si deformano mentre viaggiano (F164); sul mare un po' meno, perché la turbolenza è più bassa.
- **Salti di oggi:** le oscillazioni di ±12-15° (`SALTI2.amp`) stanno nella fascia che il manuale considera normale (5-15°); il salto persistente massimo di 25° coincide già con la soglia di annullamento di F162. **Non cambiano.**
- **Restano ipotesi nostre, senza fonte:** di quanto scende il vento in un calo (`CALI_K`) e quanti secondi prima le barche davanti mostrano il salto. Nessuna delle quattro fonti lette lo dice.

## 10. Ricerca del 1° dicembre (pomeriggio): F151 letta intera

- **Profondità del calo, una stima nostra.** Per Bethwaite il calo è il vento «di gradiente» (una raffica già rallentata) e le raffiche stanno sopra. Se le raffiche danno il 10-40% in più e coprono metà dell'acqua (F151), la media sta il 5-20% sopra il calo: il calo è all'**83-95% del medio**. Cade nella parte bassa della fascia di `CALI_K` (da −0,10 a −0,25). Proposta: `CALI_K` **da −0,10 a −0,20**. Resta un'ipotesi nostra, ricavata da un riassunto senza autore (il libro non l'abbiamo).
- **Le zone grandi («surge») scendono piano:** circa un quarto della velocità del vento, con il 10-20% di vento in più, e durano 2-12 minuti (Bethwaite, foto dalla costa di Sydney). Sono una cosa diversa dalle raffiche e dai salti, che viaggiano a 0,7-1,0 volte il vento (F164). Per la tappa 3 (lato con più pressione) è un appoggio: una zona di pressione grande e lenta si vede prima del via e resta per buona parte della bolina.
- **Le oscillazioni vere («rolls»)** hanno un periodo di 3-10 minuti e saltano da 5° a 40°. Il gioco ha periodi accorciati (mezza oscillazione 60-75 s), già dichiarati; l'ampiezza ±12-15° sta dentro la fascia.
- **Ancora non trovato:** quanti secondi prima si vede il salto sulle barche davanti. C'è un solo aneddoto (un velista che annunciava un salto «cinque secondi prima»), non è una misura. Speed & Smarts n. 122 resta irraggiungibile (hyse.org non risponde nemmeno il 1° dicembre).

## 11. Seconda tornata del 1° dicembre (F168, F170)

- **Il calo sembra uno scarso (F168, Alberti):** «non scambiare un rinforzo per un buono né un calo per uno scarso». Entrando in un calo il vento apparente va avanti e cala, come in uno scarso, finché la barca rallenta. Con la tappa 1 il gioco lo farà da solo (il motore usa già il vento apparente). **Criterio nuovo C14, solo riportato:** quante volte il pilota che vira sugli scarsi vira per un calo invece che per un salto. Se succede spesso, è un'occasione per una lezione (idea 136) e un tranello anche per i rivali (§3 bis).
- **Si vira quando il vento passa la media, non al primo scarso (F168).** Il pilota di C5 e i rivali della §3 bis devono virare così; oggi la regola del pilota va controllata su questo punto prima della misura.
- **Cinque tipi di vento (F168):** progressivo, stabile, instabile, pulsante, oscillante. Il gioco ha oscillante e persistente (cioè progressivo); con le tappe 1 e 3 arriva qualcosa di simile al pulsante (zone di pressione). «Instabile» (forza e direzione che cambiano molto, vento leggero) resta fuori: lo si dichiara.
- **Costa (F170):** le regole fisse («vicino a terra il vento gira a destra») non reggono; il gioco non ha coste, quindi niente da fare. Lo si scrive solo perché non entri in un testo.

## 12. Due articoli scaricati da Ale (1° dicembre, F172 e F173)

- **Sydney 2000 (F173):** con la terra intorno il vento cambia molto in poche centinaia di metri (circa 5 nodi fra due punti della stessa baia). È un appoggio per la tappa 3 (un lato del campo con più vento) e dice che i nostri numeri di mare aperto (F157) sono il caso tranquillo. L'arrivo della brezza (fino a un'ora di vento confuso, partenze rinviate) è un'idea per un giorno speciale, non per questa voce.
- **Nacra 17 (F172):** il vento misurato a qualche centinaio di metri dalle barche basta già a sbagliare la velocità prevista: un'altra conferma che il vento non è uguale su tutto il campo. Nessun numero su cali o salti.
- **Restano senza fonte** la profondità del calo (stima nostra 83-95%, §10) e l'anticipo con cui si vede arrivare un salto.
- **Atlanta 1996 (F174, F175):** stessa lezione di Sydney a scala di ore: il calo prima della brezza (un'ora a circa 6 nodi) e la brezza che arriva prima al largo e poi sotto costa. Sulla scala di una bolina niente numeri nemmeno qui. **Le riviste di meteorologia misurano il vento per prevederlo nelle ore, non per la tattica dei minuti:** su cali e anticipo del salto la fonte, se esiste, è nei libri di vela (Bethwaite, Walker, Houghton), che non abbiamo. F176 (Powell 1993) lo dice in chiaro: le squadre di Coppa America misuravano il vento sul campo anche con elicotteri, ma non pubblicano. Dallo stesso articolo, solo indicativo: raffica media circa 1,4 volte il vento medio con la brezza dell'Avana.

## 13. Tappa 1 pronta per il via (5 dicembre 2026, Opus, in autonomia; solo proposta, il codice non cambia)

Riassume in un posto solo quello che vale per la **tappa 1 (i cali)**, dopo le letture dei §8-12 e una rilettura del codice della 1.4.1 (`js/gioco.js`: `spawnGust`, `ventoDa`, `updateGusts`, `gustGeom`). Le tappe 2 e 3 restano come scritte sopra.

**Cosa si è visto rileggendo il codice (cambia il modo di farla, non l'idea):**
- **Un calo «convertito» da una raffica non basta.** Se il 35% delle zone diventasse calo, le raffiche scenderebbero dal 35-42% della bolina a circa il 25%, il vento medio sentito calerebbe di 4-6% e il fattore di raffica (C2) cambierebbe. **Scelta di Claude:** i cali sono **zone in più**, con un loro orologio (`CALI_INT`), non raffiche col segno cambiato. Le raffiche di oggi restano identiche, estrazione per estrazione.
- **`ventoDa` va toccata in un punto:** oggi con le zone sovrapposte conta tutta solo la raffica più forte (`kMax`, voce 78), le altre per il 30%. Un calo (k negativo) non sarebbe mai «il più forte» e conterebbe per il 30%. Si tiene a parte il calo più profondo (`kMin`), che conta tutto anche lui: `k = kMax + kMin + RAFF_SOMMA × (resto)`.
- **Il disegno** (`js/disegno.js`, scurimento dell'acqua con `gustAt`) oggi conosce solo zone più scure: il calo va disegnato a parte, acqua più chiara e più liscia (F150, F151). È la parte con più rischio di pixel (K7) e di gusto (V).
- **Estrazioni a caso:** l'orologio dei cali usa estrazioni proprie solo a interruttore acceso, quindi con `CALI` spento il gioco è identico al bit (N0).

**Costanti (tutte ipotesi nostre, con l'appoggio scritto):**

| Costante | Valore | Appoggio |
| --- | --- | --- |
| `CALI_K` | da −0,10 a −0,20 (al centro il vento è dall'80 al 90% del medio) | stima del §10 da F151 (83-95%) e F157 |
| Raggio e vita | come le raffiche delle regate lunghe (80-160 m, 120-240 s) | stessa zona, nessuna fisica nuova |
| `CALI_INT` | scelto perché i cali coprano circa il 10-15% della bolina, così raffiche più cali ≈ metà del campo | F151 (metà raffica, metà calo); oggi le raffiche coprono il 35-42% |
| Salto del calo | come la raffica (`sh`, ±6° al livello del torneo) | F68 |
| Forma | la stessa della raffica, `(1 − d²)²` | nessuna fisica nuova |

**Criteri della tappa 1 (soglie scritte ora; si misura prima il gioco com'è sugli stessi semi, guardia 7001-7300, conferma 7301-7600):**

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | `CALI` spento: `impronta1b.js`, `polare.js`, `raffiche_e_virate.js`, confronti al bit dei collaudi | identici |
| C1 | Tempo di bolina del pilota **dentro una zona di calo** (qualunque profondità) | dal 10 al 20% (**cambiato prima di misurare, e lo dico:** la stesura del 30 nov diceva «vento sotto il 90% del medio, dal 10 al 30%»; con la forma `(1 − d²)²` solo il cuore di un calo scende sotto il 90%, e la soglia di prima avrebbe chiesto cali su mezzo campo. Il tempo sotto il 90% si riporta) |
| C2 | Fattore di raffica (`misura_raffiche_vere`) | mediana fra 1,08 e 1,16, 99° percentile ≤ 1,30 |
| C3 | Vento medio sentito in bolina rispetto a oggi | entro ±5% (conto atteso: circa −2%) |
| C10 | Fra l'entrata in una raffica e quella in un calo, in bolina | media fra 30 e 120 s (F151: circa 60) |
| C11 | Scarto tipo del vento sentito in bolina su 10 minuti | fra l'8 e il 15%; col vento del torneo sotto 8 nodi almeno il 10% (F157) |
| C13 | Parte lenta della variazione (10 minuti contro finestre di 1 minuto) | solo riportata |
| C14 | Virate del pilota «sugli scarsi» causate da un calo | solo riportata (serve il pilota della tappa 2: se non c'è ancora, si salta e lo si dice) |
| C8 | Regate vinte dal più forte fra rivali con le stesse doti | non più di 10 punti sotto oggi |
| C9 | Tempo di calcolo per passo | non più del 10% in più |
| K7 | Pannello a 1360x650 | zero pixel in più |
| V | Il calo si distingue dalla raffica e dall'acqua normale | Ale e Lucio, immagini in Chrome e Firefox |

**I rivali (§3 bis) nella tappa 1, la regola più semplice:** in bolina, se un calo è sulla propria rotta entro `VISTA` metri e sull'altra mura no, il rivale vira prima del tempo (con l'isteresi di oggi, `boardT` > 8 s, e la stessa prova di rotta libera di `cambiaBordoGuarda`). `VISTA`: principiante 60 m, esperto 150 m (**ipotesi nostre**, due estremi come chiede la voce 82). Il rivale guarda solo le zone che il giocatore vede disegnate, mai il vento in un punto. Criterio **R1**: fra il pilota e i rivali esperti il distacco medio resta entro ±10% di oggi. **Ordine:** prima la tappa 1 nell'allenamento senza la parte dei rivali (si misura quanto perdono, C8), poi la parte dei rivali, e solo allora il torneo.

**Rischi in più rispetto al §4:** le registrazioni e la moviola devono ridisegnare i cali (controllare `js/registratore.js` e `js/moviola.js` prima di scrivere codice); la rotta ottimale (`js/rotta.js`) usa `ventoDa` e quindi li vedrà da sola, ma i suoi collaudi cambiano; la regola «la bolina dura circa N minuti» delle lezioni e del Coach va ricontrollata col vento medio un po' più basso.

**Costo:** medio. Un interruttore in `js/gioco.js`, poche righe in `ventoDa` e `updateGusts`, il disegno, la regola dei rivali in `js/regate.js`; un giro «Misura» con 2-3 valori di `CALI_INT` insieme (scelta sui semi di guardia, conferma sugli altri), poi il giro completo. **Serve da Ale:** il via alla tappa 1 (consiglio di Claude: sì, dopo la 114 A) e, a lavoro fatto, il giudizio sulle immagini (V).

## 14. Tappa 1: esito della misura (5 dicembre 2026, Opus; via di Ale «137 ok tappa 1»; il gioco non cambia)

Patch `sperimentale/voce-137/t1.patch` (tre interruttori: `CALI`, `CALI_X`, `CALI_RIV`, tutti spenti), strumento `tests/misura_cali.py`, regate lunghe del torneo con gli esperti e il pilota dei collaudi. Misura del gioco di oggi salvata in `tests/misure-salvate/v1.4.1/` (`cali-7001-7300`, `cali-7301-7600`). Una sola variante, `CALI_X` = 3 (le altre due previste, 2 e 4, non sono servite: vedi C1).

**Due correzioni dichiarate prima della misura vera** (dopo una prova su 2-4 semi di guardia):
- **C1 torna alla definizione del 30 novembre** (vento sentito sotto il 90% del medio della regata, dal 10 al 30%). La versione del §13 («dentro una zona di calo, 10-20%») era appoggiata su un errore mio: il «35-42% in raffica» della voce 63 era misurato come «vento almeno 2 nodi sopra», non come «dentro la zona»; dentro le zone delle raffiche il pilota sta l'80% della bolina. La quota dentro le zone di calo si riporta.
- **C9 si misura sul PC**, gioco e patch sullo stesso computer: su GitHub i pezzi girano su computer diversi (tempo per passo del gioco di oggi da 0,055 a 0,096 ms fra un pezzo e l'altro), e il +24% del primo giro era quello.

| # | Soglia | Gioco di oggi (guardia / conferma) | Cali, rivali come oggi (guardia / conferma) | Cali con la regola dei rivali (guardia / conferma) | Esito |
|---|---|---|---|---|---|
| N0 | identico a cali spenti | — | 12 regate identiche (7001-7012, PC); `polare`, `raffiche_e_virate`, `impronta1b` identici | | sì |
| C1 | 10-30% sotto il 90% del medio | 12,8% / 12,8% | 14,0% / 14,2% | 12,0% / 13,1% | sì, **ma passa anche il gioco di oggi: il criterio non distingue** |
| (dentro un calo) | riportato | 0 | 41% / 41% | 31% / 29% | — |
| C2 | mediana 1,08-1,16, 99° ≤ 1,30 | 1,122-1,272 / 1,122-1,272 | 1,124-1,285 / 1,128-1,289 | 1,123-1,285 / 1,124-1,283 | sì |
| C3 | ±5% | 1,118 / 1,118 | −1,9% / −2,0% | −2,0% / −1,6% | sì |
| C10 | media 30-120 s | — | 43 / 39 s | 41 / 45 s | sì |
| C11 | 8-15% (sotto 8 nodi ≥ 10%) | 9,6% / 9,5% | 10,1% / 10,2% | 9,8% / 9,9% | sì; **sotto 8 nodi non misurato**: il torneo ha solo 10 e 12 nodi |
| C13 | riportato | 6,9 contro 9,6% | 7,5 contro 10,1% | 6,9 contro 9,8% | la parte lenta è la maggiore, come in F157 |
| C14 | riportato | — | — | — | non misurato: manca il pilota che vira sugli scarsi (tappa 2) |
| C8 | non oltre −10 punti | 37,1% / 38,7% | 35,6% / 35,9% | 41,9% / 40,0% | sì |
| C9 | ≤ +10% (PC) | 0,2017 ms | +4,7% | — | sì |
| R1 | distacco rivali-pilota ±10% | −33,2 / −36,5 s | −34,2 (+3%) / −34,0 (−7%) | −32,3 (−3%) / **−29,3 (−20%)** | **sì senza la regola dei rivali; no con la regola** (conferma) |
| K7 | pannello invariato | — | la patch disegna solo sull'acqua | | da collaudare quando entra |
| V | Ale e Lucio | — | immagini in `sperimentale/voce-137/cali-chromium.png` e `cali-firefox.png` (calo chiaro in basso a destra, raffica scura in alto a sinistra, vista allontanata) | | **aspetta Ale** |

**R1 si misura così (scelta di Claude, la stessa per tutte le colonne):** media di (arrivo del rivale − arrivo del pilota) sui rivali arrivati prima della fine della corsa, che si ferma quando arriva il pilota; circa 200 rivali su 900 non arrivano in tempo e restano fuori. È una misura parziale, e lo dico.

**La regola dei rivali scatta davvero:** prova sul PC, semi 7001-7006: da 4 a 16 virate «per un calo» a regata, con 3 rivali.

**Cosa ne segue (consiglio di Claude, decide Ale):**
1. **I cali passano tutti i criteri misurabili, in guardia e in conferma, se i rivali restano come oggi.** Manca solo V. Se Ale e Lucio dicono che il calo si vede, si possono accendere **nell'allenamento**, come diceva l'ordine del §13 (versione nuova del gioco, collaudi coi confronti al bit rifatti).
2. **Nel torneo no, per ora:** la regola semplice dei rivali (virare prima per evitare un calo visto davanti) rende gli esperti più facili nella conferma (−20%). Virare presto costa più di quanto rende un calo evitato: andrebbe pesato (virare solo se il calo è profondo e lungo sulla rotta), da provare con le sue due fermate.
3. **C1 andrà riscritto** per la tappa 2 o per una nuova misura: il gioco di oggi lo passa già.

## 15. Tappa 1, parte dei rivali: la regola pesata (6 dicembre 2026, Opus; fermata 1, il codice del gioco non cambia)

**Il problema (§14):** con la regola semplice (vira appena vedi un calo sulla tua rotta e non sull'altra) gli esperti diventano più facili del 20% nella conferma (R1 da −36,5 a −29,3 s). Cause possibili, **non ancora misurate** (si misurano col primo giro, vedi «Sonda»): (a) **virate in più**: la regola fa virare a metà bordo e il bordo dopo riparte da zero, quindi la bolina ha più virate, e ogni virata costa secondi; (b) **virate verso il lato sbagliato o oltre la layline**: la regola non guarda dove sta la boa; (c) **calo che si sposta**: i cali scendono col vento verso chi risale, e uno visto a 150 m sulla rotta può non esserci più quando ci si arriva (o esserci anche sull'altra mura).

**Il modello più semplice plausibile: anticipare, non aggiungere.** Il rivale non fa virate in più per un calo, **sposta** quelle che farebbe comunque:
1. **Anticipa:** vira per un calo visto davanti solo se la virata a tempo era vicina, cioè `boardT ≥ ANT × boardMax` (esperto `ANT` = 0,5, principiante 0,8: l'esperto anticipa di più).
2. **Rimanda:** se la virata a tempo è arrivata ma sulla rotta dopo la virata c'è un calo e su quella di adesso no, il rivale prosegue al più `RIMANDO` secondi in più (esperto 20 s, principiante 0: il principiante non ci pensa). È lo stesso meccanismo del rinvio per le barche vicine (`cambiaBordoGuarda`), con un suo tetto.
3. **Solo cali che contano:** conta solo un calo con `|k| ≥ K_MIN` (0,15: la metà più profonda, i cali vanno da −0,10 a −0,20) e che la rotta attraversa nel cuore (distanza laterale sotto 0,5 × raggio invece di 0,7).
4. **Mai oltre la layline:** né anticipa né rimanda entro 30 m dal bersaglio (la regola `near` di oggi) e non rimanda se il bordo di adesso è già oltre la layline (`LAY_MARG`, come oggi).
`VISTA` resta 60 m per i principianti e 150 per gli esperti. Il rivale guarda solo le zone disegnate, mai il vento in un punto (§3 bis). **Tutte le costanti nuove sono ipotesi nostre** (`ANT`, `RIMANDO`, `K_MIN`, lato 0,5), con i due estremi che chiede la voce 82; nessuna fonte dà numeri per questo, le fonti (F151, F165) dicono solo che conviene evitare i buchi e stare dove c'è pressione.

**Varianti, tutte in un giro (scelta sui semi di guardia 7001-7300, conferma su 7301-7600 mai guardati con questa regola):**

| Var. | Cosa | Perché |
| --- | --- | --- |
| A0 | regola del §14 (`CALI_RIV` di oggi) | per confronto, rifatta sullo stesso giro |
| A1 | solo «anticipa» (punto 1), cali di ogni profondità | dice quanto pesava la causa (a) |
| A2 | A1 + «rimanda» (punti 1-2) | |
| A3 | A2 + solo cali profondi e nel cuore (punti 1-3) | la regola completa |

Il punto 4 è in tutte le varianti A1-A3. Si sceglie sui semi di guardia la variante che passa tutti i criteri; se ne passa più d'una, la più semplice (prima nella tabella). Poi la conferma, solo sulla scelta.

**Criteri (soglie scritte ora, attese nostre):**

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | `CALI_RIV` spento: regate identiche al carattere a quelle della 1.4.6 (stessi semi), `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` | identici |
| R1 | Distacco medio rivali esperti − pilota, misurato come nel §14, rispetto al gioco senza cali (riferimento salvato `v1.4.1`, −33,2 / −36,5 s) | entro ±10% |
| R2 | **nuovo:** la regola deve aiutare i rivali, non solo non danneggiarli. Stessi semi, cali accesi, con la regola contro senza: tempo d'arrivo medio dei rivali arrivati in tutte e due | con la regola non più lenti (differenza ≤ 0 s), e la regola scatta in almeno 1 regata su 2 |
| R3 | Virate di bolina per rivale, con la regola contro senza | non più del 10% in più |
| C8 | Regate vinte dal più forte fra rivali con le stesse doti | non più di 10 punti sotto oggi (37,1 / 38,7%) |
| C1-C3 | quelli del §14 | come nel §14 (i cali non cambiano: solo la guida) |

R2 dice se la regola serve: se nessuna variante la passa, **la regola non entra** e nel torneo i cali vanno con i rivali come oggi (R1 passava, +3% / −7%), dichiarando che i rivali non li vedono. È un esito accettabile e lo dico prima.

**Sonda (solo riportata, nello stesso giro):** per rivale e regata, virate di bolina, virate «per un calo» anticipate e rimandate, e quante delle anticipate finiscono comunque in un calo entro 60 s (causa c).

**Strumento:** `tests/misura_cali.py` prende `--riv 0..3` (la variante) e registra per rivale le virate e i tempi; giro «Misura» di GitHub con la patch in `sperimentale/voce-137/` (4 varianti × 600 semi, il gioco senza cali già salvato in `tests/misure-salvate/v1.4.1/`). Il codice nuovo è una funzione in `js/regate.js` accanto a `caloDavanti`, con un interruttore; spento = gioco identico.

**Rischi:** il distacco R1 resta una misura parziale (circa 200 rivali su 900 non arrivano prima del pilota e restano fuori, §14); R2 si misura solo sui rivali arrivati in tutte e due le regate, e lo dico nel rapporto. Il «rimanda» allunga un bordo: vicino ad altre barche può cambiare i contatti; se la variante scelta è A2 o A3, prima di entrare nel gioco si guardano anche i contatti in bolina (`collaudo_avversari_deriva`, `collaudo_regola21`).

**Costo:** medio-basso: circa 30 righe nella patch, un giro «Misura» (circa 20 pezzi), poi la conferma. **Serve da Ale:** il via («Via 137 A»).

## 16. Ricerca del 6 dicembre: quanto è profondo un calo? (Opus, Ale «vai con la 3, poi la 1»)

**Una misura diretta della profondità di un calo non l'ho trovata.** Ricerche in rete su cali e raffiche nelle regate, fattori di raffica sul mare, campi di regata misurati con più anemometri. Quello che c'è:
- **Nessun libro o articolo letto dà «il calo è al N% del medio» misurato.** Le pagine di vela ripetono il riassunto di Bethwaite (F151: metà acqua raffica, metà calo; raffiche +30-40%); il libro resta in `LIBRERIA.md`.
- **Fattori di raffica sul mare misurati (boe e piattaforme):** circa 1,25-1,34 per la raffica di pochi secondi rispetto alla media (risultati di ricerca, non letti interi: non diventano fonti). Dicono quanto sale il vento, non quanto scende in un calo.
- **F180 (Pezzoli e Bellasio 2014, campi di regata di Santander):** letta; misure a terra e in barca solo nei grafici, e differenze fra zone del campo su scala di chilometri (brezza contro gradiente), non cali di cento metri. Utile per la tappa 3, non qui.

**Quello che si può dire con una misura vera (F157, già letta):** sul mare, a 10 nodi, lo scarto tipo del vento in un punto è circa il 10% (14% a 6 nodi). Se il vento si distribuisce come una campana (ipotesi nostra), sta sotto il 90% del medio circa il 16% del tempo e sotto l'80% circa il 2-3%. Nel gioco, col pilota in bolina: 12,8% del tempo sotto il 90% senza cali, **14,0% con i cali**; scarto tipo **10,1%** (§14, C1 e C11). **Con i cali di oggi il gioco sta già dove dice la misura in mare aperto.** Renderli più profondi lo porterebbe sopra, a meno di cambiare tipo di giornata.

**Limiti, detti:** F157 misura sopra i 10 m; vicino all'acqua, all'altezza di una vela di deriva, il vento varia un po' di più, ma quanto non è misurato. Vicino a terra varia molto di più (F173: circa 5 nodi fra due punti della stessa baia).

**Esito:** i cali restano come sono (−10/−20%) per la giornata normale; una **giornata «vicino a terra»** con cali più profondi resta un'idea per la tappa 3, appoggiata a F173 e dichiarata. Si va avanti con la 137 A (§15).

**Cambi dichiarati prima di vedere i risultati (6 dic, avvio della misura):** (1) il riferimento di R1 non è più quello salvato `v1.4.1` ma i cali spenti rimisurati sulla 1.4.6 (variante «s»), perché la 1.4.4 ha cambiato la guida dei rivali (regola 13); (2) la corsa continua dopo l'arrivo del pilota finché arrivano tutti i rivali (al più 1500 s): R1 e C8 restano calcolati come nel §14 (solo i rivali arrivati prima del pilota), R2 usa tutti i rivali arrivati in tutte e due le regate; (3) una virata diversa cambia i numeri a caso di tutto il resto della regata, quindi R2 è un confronto rumoroso: conta la media su circa 900 coppie, non la singola regata. Strumenti: `tests/misura_cali.py --varianti s,0,1,2,3,4`, lettore `tests/leggi_137a.py`; patch `sperimentale/voce-137/v137a.patch` (`CALI_RIV` = 0 spenta, 1 regola del §14, 2-4 = A1-A3).

## 17. 137 A: esito sui semi di guardia (6 dicembre 2026, Opus; il gioco non cambia)

Giri «Misura» 47674599530 (gioco 1.4.6: cali spenti, cali senza regola, regola del §14; semi 7001-7600, riferimenti in `tests/misure-salvate/v1.4.6/cali137a-*.txt.gz`), 47675801283 (A2, A3) e 47676892039 (A1 corretta: nel primo giro la patch faceva rimandare anche A1, che era uscita identica ad A2; errore mio, corretto e rimisurato). 300 regate per variante, 900 rivali, nessun errore della pagina. R2 = arrivo con la regola − senza, stessi semi e stesse barche (± errore tipo).

| Var. | R1 (±10% sui cali spenti, −33,1 s) | R2 (≤ 0 s) | scatta | R3 virate (≤ +10%) | C8 (≥ 33,8%) | Esito |
| --- | --- | --- | --- | --- | --- | --- |
| cali senza regola | −34,2 s (+3%) | — | — | 6635 | 36,1% | riferimento |
| regola del §14 | −34,2 s (+3%) | **+4,0 ± 1,1 s** | — | **+20,2%** | 34,9% | no |
| A1 anticipa | −31,8 s (−4%) | **+3,0 ± 1,0 s** | 99% | +8,2% | 35,4% | no |
| A2 anticipa e rimanda | −31,8 s (−4%) | **+1,3 ± 1,0 s** | 100% | +5,3% | 35,3% | no |
| A3 solo cali profondi | −34,0 s (+3%) | **+1,6 ± 0,9 s** | 84% | +3,5% | 37,0% | no |

(C8 senza cali sulla 1.4.6: 43,8%; con i cali e i rivali come oggi 36,1%, −7,7 punti: passa.)

**Nessuna variante passa R2: evitare i cali non fa arrivare prima i rivali, con nessuna delle quattro regole.** Meno virate in più vuol dire meno danno (da +4,0 s a +1,3-1,6 s), ma il guadagno non arriva mai sopra lo zero. Sonda: delle virate anticipate, l'84% finisce comunque dentro una zona di calo entro 60 s (A3: 610 su 708). I cali sono grandi (80-160 m di raggio) e scendono col vento: virare per evitarne uno spesso porta in un altro, o nello stesso. La misura è grossolana (conta anche il bordo esterno della zona, dove il vento cala poco) ed è solo un indizio.

**Come previsto nel §15, la regola non entra e la conferma non si fa** (non c'è una variante scelta). È coerente col §16: coi cali di oggi il vento medio cala del 2% e c'è poco da guadagnare evitandoli. **Per il torneo:** i cali con i rivali come oggi passano R1 (+3%) e C8 (−7,7 punti); si dichiara che i rivali non li evitano. Accenderli nel torneo cambia una decisione di Ale (5 dic: solo nell'allenamento): decide lui.

## 18. Tappa 2 pronta per il via: il salto che arriva (6 dicembre 2026, Opus; fermata 1, il codice non cambia)

Riassume quello che vale per la tappa 2 dopo una rilettura del codice della 1.4.6 (`js/gioco.js`: `ventoDa`, `windAt`, `setShifts`; `js/motore.js`: `newShift`, `stepShift`; `js/rotta.js`: `rotCopia`, `rotVento`). Spiegata ad Ale in chat il 6 dic («ok»).

**Com'è oggi (letto nel codice):** il salto è un numero solo, `shiftDeg`, uguale in tutto il campo nello stesso istante; `ventoDa` lo somma alla direzione di ogni punto, insieme a una piccola oscillazione veloce (`osc`, ±4,5°, anche lei uguale ovunque) e al salto proprio di ogni raffica (`g.sh`, già locale). Quando gira, gira per tutti insieme.

**Il modello più semplice plausibile:** il salto in un punto è quello che c'era più sopravento un po' di tempo prima. Il gioco tiene la storia di `shiftDeg` (un valore ogni 0,5 s, ultimi 240 s) e `ventoDa` legge il valore di `τ = d / c` secondi fa, dove `d` è la distanza lungo il vento fra il punto e una linea di riferimento `D_REF` metri sopra la boa di bolina; lo stesso ritardo per `osc`. Il salto proprio delle raffiche resta com'è (scende già con loro). Prima di `τ` secondi dall'inizio la storia non c'è: si usa il primo valore. La velocità del vento non cambia: è solo direzione.
- Con 10 nodi e `c` = 0,8 × vento (circa 4 m/s), dalla boa alla linea (620 m) il salto ci mette circa 2 minuti e mezzo: è circa metà del periodo dell'oscillazione del gioco (mezza oscillazione 60-75 s, già accorciata e dichiarata). Lungo la bolina convivono quindi scarso e buono: chi sta in alto può avere già il buono mentre chi sta in basso ha ancora lo scarso. È il punto della tappa, ed è anche il rischio maggiore (vedi «Rischi»).

**Costanti (tutte ipotesi nostre):**

| Costante | Valore | Appoggio |
| --- | --- | --- |
| `c` | due varianti nello stesso giro: 0,8 × vento (come le zone di oggi) e 1,0 × vento | F158, F164: le strutture grandi viaggiano circa alla velocità media del vento; una rivista dice la velocità del salto «particolarmente incerta» |
| `D_REF` | 150 m sopra la boa | nessuna: serve solo che tutto il campo stia sottovento alla linea di riferimento |
| storia | 240 s, un valore ogni 0,5 s | basta per `d` fino a circa 900 m con `c` = 4 m/s |

**Cosa vede il giocatore:** niente di nuovo sull'acqua (F160: i salti non si leggono sulle increspature); si vedono gli angoli delle barche davanti. Nelle regate lunghe i rivali sono 5; il fantasma (con un amico) idem.

**Criteri (soglie scritte ora; guardia 7001-7300, conferma 7301-7600; si misura prima il gioco com'è sugli stessi semi):**

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Interruttore spento: regate identiche al carattere alla 1.4.7, `polare.js`, `raffiche_e_virate.js`, `impronta1b.js`, confronti al bit dei collaudi | identici |
| C4 | Ritardo misurato del salto fra due punti a 300 m lungo il vento (correlazione delle due serie) | 300/c entro ±10% (controlla che il codice faccia quello che dice) |
| C5 | La regola della lezione 11 resta vera: in vento oscillante il pilota che vira sugli scarsi batte quello che vira a tempo | in almeno 60 regate su 100 |
| C6 | Il pilota che vira quando vede scarse le barche davanti batte quello che vira quando è scarso lui | in almeno 55 regate su 100; se no, la tappa non entra |
| C6b | Lo stesso, ma con un «oracolo» che legge il vento 150 m sopravento sulla propria rotta | solo riportato: dice quanto vale l'informazione al massimo |
| C2, C3, C11 | velocità del vento | identici a interruttore acceso (cambia solo la direzione); se no c'è un errore |
| C8 | Vince il più forte fra rivali con le stesse doti | non più di 10 punti sotto la 1.4.7 |
| C9 | Tempo per passo (sul PC) | non più del 10% in più |
| R1 | Distacco rivali esperti − pilota (come nel §14) | entro ±10% della 1.4.7 |
| K7 | Pannello a 1360x650 | zero pixel in più |
| V | Si capisce dalle barche davanti che il salto sta arrivando | Ale e Lucio, su un video o una regata giocata |

**Due piloti nuovi, solo per le misure** (`tests/`, mai nel gioco): (1) vira sugli scarsi: vira quando il vento sentito è più di `S_SOGLIA` gradi più scarso della media degli ultimi 60 s (F168: «quando il vento passa la media»); (2) vira sugli scarsi visti: come (1), ma guarda la prua delle barche entro 200 m davanti e sopravento e vira quando sono scarse loro; senza barche davanti fa come (1). `S_SOGLIA` 5°: ipotesi nostra. Sono anche lo strumento della misura dell'idea 136.

**Cosa va toccato (dalla rilettura; ogni pezzo controllato a parte):**
- `ventoDa` e `windAt`: la storia e il ritardo (poche righe).
- `js/rotta.js`: oggi registra un solo `sd` per istante; deve leggere la stessa storia (si ricava dai campioni che registra già).
- Moviola e file della regata: la moviola ridisegna il vento registrato; da controllare se legge `sd` come la rotta.
- Aiuto «scarso/buono», layline, frecce del vento e Coach: da controllare uno per uno se usano il vento nel punto della barca (`windAt`, giusto) o il salto globale (`shiftDeg`, da cambiare o da dire).
- I rivali: oggi virano a tempo e non guardano i salti, quindi non cambiano; R1 e C8 controllano che non diventino più facili. Una loro regola per i salti è una voce a parte (dentro la 114), solo se C6 dice che leggere le barche davanti rende.
- Testi: lezione 11 e riquadro del torneo, da rileggere.

**Rischi:** (1) con l'onda del salto lunga quanto la bolina, «virare sullo scarso» può diventare meno netto, perché in alto è già buono; C5 lo controlla. Se C5 non passa con nessuna delle due `c`, si dice e si decide con Ale (periodo dell'oscillazione più lungo, che però allunga anche le regate senza propagazione). (2) Tutti i confronti al bit delle regate lunghe cambiano a interruttore acceso. (3) Il costo è grosso: vento, rotta ottimale, moviola, aiuti, due piloti, banco.

**Ordine:** passo 1, la patch del vento con l'interruttore e C4, N0, C9 (sul PC); passo 2, i due piloti e il giro «Misura» con le due `c` (C5, C6, C6b, C8, R1); passo 3, se passa, aiuti, Coach, rotta, moviola, testi e V; poi il giro completo. **Serve da Ale:** il via («Via tappa 2»).

## 19. Tappa 2: esito dei passi 1 e 2 (8 dicembre 2026, sera, Opus; via di Ale dell'8 dic; il gioco non cambia)

**Cosa è stato fatto.** Patch `sperimentale/voce-137/t2.patch` (`js/gioco.js`: storia di `shiftDeg` ogni 0,5 s, ultimi 480 valori; `windAt` legge salto e oscillazione veloce di `τ = d / c` secondi fa, con `d` la distanza lungo il vento dalla linea 150 m sopra la boa; solo regate lunghe in corsa, non negli esercizi; geometria calcolata una volta per passo. `js/avvio.js`: `__sv.salto(c)`, `__sv.salSd`). Interruttore `SALTO_C` = 0 di serie. Strumenti: `tests/misura_salto.py` (C4, C8, R1, C9, N0) e `tests/misura_piloti_salto.py` (C5, C6, C6b). Regata lunga del torneo, esperti, 4 barche, preparazione 60 s, pilota dei collaudi; **semi 7001-7100** (i primi 100 dei semi di guardia; quelli di conferma non sono serviti, vedi C6). Varianti c = 0 (spento), 0,8 e 1,0 volte il vento. Giri Misura 48122889655 e 48128895734 (C4-C9), 48123526177 (piloti, 1600 regate); confronti al bit con la patch: giro 48122973707. Nessun errore della pagina; il pilota arriva sempre.

| # | Soglia (scritta il 6 dic) | c = 0,8 | c = 1,0 | Esito |
| --- | --- | --- | --- | --- |
| N0 | spento = identico | 100 regate su 100 identiche (vento e arrivo); confronti al bit verdi in Chromium e Firefox (8 collaudi per browser) | | passa |
| C4 | ritardo fra due punti a 300 m entro ±10% | +0,1% (peggiore +0,5%); controllo esatto: scarto massimo 0,042° | +0,3%; 0,014° | passa |
| C5 | scarsi batte tempo in almeno 60 su 100 | 69 (−31,7 s mediani) | 77 (−43,8 s) | passa (oggi, c = 0: 71) |
| **C6** | visti batte scarsi in almeno 55 su 100; se no la tappa non entra | **38** (+3,7 s) | **31** (+3,9 s) | **non passa** (c = 0: 39) |
| C6b | oracolo contro scarsi, solo riportato | 15 (+38,7 s) | 18 (+25,2 s) | (c = 0: 49, +0,1 s) |
| C8 | non più di 10 punti sotto il gioco di oggi | 37,0% contro 38,9% | 34,0% | passa |
| R1 | distacco rivali − pilota entro ±10% | −22,5 s contro −25,0 (−10,0%, sul bordo) | −24,4 s (−2,4%) | passa |
| C9 | tempo per passo non più del 10% | GitHub, 100 semi: +5,1% | +6,6% | passa su GitHub; sul PC, 5 semi: +14/+15% (vedi sotto) |
| C2, C3 | velocità del vento identica | fattore di raffica 1,146 contro 1,144; vento medio 1,0731 contro 1,0744 | 1,144; 1,0741 | statistiche uguali; le serie non sono identiche e non possono esserlo: le raffiche nascono attorno alla barca del giocatore, che col salto fa un'altra strada (criterio scritto male, lo dico) |

**C9 sul PC.** Su 5 semi le regate intere fanno +14% e +15% per passo. Nella stessa regata, alternando c = 0 e 0,8 nella stessa pagina, 300 000 letture del vento costano uguale (268/274, 284/268, 253/237 ms) e 600 passi vanno anzi un 4% più veloci: la differenza viene da regate diverse, non dal codice. Riportato così, la soglia non cambia.

**Perché C6 non passa (lettura, non misura nuova).** Il pilota «visti» vira quando le barche davanti, fino a 200 m sopravento, mostrano uno scarso: lo scarso gli arriva circa 40-60 s dopo, mentre lui sta ancora prendendo il buono, e l'oscillazione dura 60-75 s per metà. Vira quindi in anticipo e perde (anche l'oracolo, che vede il vento vero 150 m sopra, perde 15 e 18 volte su 100). A c = 0 (salto uguale ovunque) le barche davanti dicono la stessa cosa del proprio vento, solo con più rumore: 39 su 100. **Così come è scritto, il salto che arriva non premia chi guarda le barche davanti; la tappa 2 non entra** (regola scritta prima). Il gioco resta alla 1.4.16.

**Cosa si potrebbe fare (decide Ale; sarebbe un criterio nuovo, da scrivere prima):** un pilota che usa le barche davanti per *aspettare* invece che per anticipare (vira sul proprio scarso solo se le barche davanti non sono già tornate al buono; idea nostra, senza fonte che la confermi). Oppure lasciare la tappa 2 e passare alla tappa 3 (lato con più pressione). La patch resta in `sperimentale/voce-137/t2.patch`.

## 20. Tappa 3 pronta per il via: il lato con più vento (11 dicembre 2026; scelta di Ale «b»; fermata 1, il codice non cambia)

**Modello più semplice plausibile.** In ogni regata lunga un lato del campo, sinistro o destro guardando il vento e sorteggiato, ha **più raffiche e meno cali**. Si fa spostando dove nascono raffiche e cali di traverso al vento (`campoNasce`, voce 165), senza cambiarne il numero né la forza: il vento medio del campo resta quello di oggi, cambia solo dove sta.
- `PRESS_LATO` = 0,65: quota delle raffiche nate nella metà forte (oggi 0,5); i cali al contrario (0,35). **Ipotesi nostra**: le fonti (F102, F173, F180) dicono che il lato con più vento esiste e va scelto, non quanto pesa.
- Il lato si vede **solo dall'acqua** (raffiche più scure, già disegnate): nessuna scritta e nessun avviso del Coach.
- Vale in tutte le giornate di vento (1.4.27); nella Scuola niente.

**Rivali (§3 bis, la tappa entra solo con la loro parte).** Prima del via ogni rivale conta le raffiche che vede entro `VISTA` (60 m principianti, 150 esperti) a sinistra e a destra della boa, e se una parte ne ha almeno una in più fa più lungo il primo bordo verso quella. Conta solo quello che vedrebbe un velista, mai il vento di tutto il campo. Da leggere nel codice alla fermata 2: come oggi il rivale sceglie il primo bordo e quanto lo tiene.

**Criteri (attese nostre, scritte ora; semi di guardia 7001-7300, conferma su 7301-7600 mai guardati):**
- **C7** il pilota che va verso il lato forte batte quello che va dall'altra parte in almeno 60 regate su 100, con un guadagno mediano fra il 2 e l'8% del tempo di bolina.
- **C8** fra rivali con le stesse doti, le regate vinte dal più forte non più di 10 punti sotto il valore di oggi.
- **R1** col pilota dei collaudi contro gli esperti, il distacco medio entro ±10% di quello di oggi (i rivali non diventano più facili).
- **C3** vento medio sentito in bolina entro ±5%.
- **W3** su 900 regate intere: contatti e non arrivati non oltre +5%.
- **N0, C9, K7** come sempre: interruttore spento = gioco identico al bit, calcolo non oltre +10%, pannello a 1360x650.

**Rischi.** Se il lato forte pesa troppo la regata si decide al primo bordo (C7 ha anche il tetto dell'8%); se i rivali non lo vedono, gli esperti diventano più facili (R1). Con le giornate «dal mare» i salti sono piccoli e il lato può contare più dei salti: è plausibile, ma va guardato.

**Serve da Ale:** il via.

## 21. Tappa 3: esito sui semi di guardia (11 dicembre 2026; via di Ale; il gioco non cambia)

Patch `sperimentale/voce-137/lato.patch` (accesa: `lato_on.patch`), strumento `misura_lato.py`. Giro 48864076284 (semi 7001-7300, 4 varianti) e 48864093668 (900 regate intere, 86001-86900).

| # | Soglia | Misura | Esito |
| --- | --- | --- | --- |
| **C7** | forte batte debole in almeno 60 su 100, guadagno 2-8% | **143 su 286 (50%)**, guadagno mediano 0,1 s (0,0%) | **non passa** |
| C3 | vento in bolina entro ±5% | 1,0712 → 1,0727 (+0,1%); il pilota nella metà forte sente 1,0856, in quella debole 1,0494 (+3,4% fra le due) | passa |
| C8 | non più di 10 punti sotto | 43,0% → 44,3% | passa |
| R1 | distacco entro ±10% | −21,2 → −22,7 s (+7%) | passa |
| W3 | contatti e non arrivati non oltre +5% | contatti 629 → **681 (+8,3%)**, alla boa 12 → 18; non arrivati 908 → 913 | **non passa** |
| C9 | non oltre +10% | 0,069 → 0,077 ms per passo (+12%) | **non passa** (di poco, misura di tempo) |
| — | rivali | verso il lato forte 319, verso l'altro 302, nessuna scelta 279 su 900: ~~contando le raffiche non lo riconoscono~~ **conteggio sbagliato, non si usa** (correzione del 12 dic: conta se il primo bordo andava già dalla parte scelta, non se è la parte forte; lo stesso errore detto sotto per il §22, trovato dal revisore a contesto pulito, voce 177) | |

**Perché (lettura):** spostare il 65% delle raffiche su una metà dà solo il 3,4% di vento in più a chi ci sta; e in bolina la raffica aggiunge appena il 2-5% di velocità (misura dell'11 dic, voce 175), quindi il guadagno sparisce nel rumore dei salti. Anche i rivali, che contano poche raffiche entro 60-150 m, sbagliano quasi una volta su due. **La tappa così non entra.** Una variante più forte (per esempio una differenza fissa di vento fra i due lati, come i 5 nodi di Sydney, F173) sarebbe una proposta nuova, da scegliere su questi semi e confermare su 7301-7600: decide Ale.

## 22. Tappa 3, seconda prova: un lato col vento medio più forte (11 dicembre 2026; «sì» di Ale; il gioco non cambia)

Patch `lato2_06/10/15.patch`: raffiche come oggi (LATO_P 0,5), vento medio più forte da un bordo all'altro del campo del 6, 10 o 15% (±150 m dall'asse, F173); i rivali indovinano il lato con probabilità 0,55 (principianti) e 0,75 (esperti), ipotesi nostre. Giri 48870122968, 48870141658, 48870158817 (semi 7001-7300).

| Differenza | vento in bolina, forte / debole | C7 forte batte debole (≥ 60%) | guadagno mediano (2-8%) | C8 (≥ 33%) | R1 (±10%, −21,2 s) |
| --- | --- | --- | --- | --- | --- |
| 6% | 1,082 / 1,057 | 140 su 287 (48,8%) | −0,5 s (−0,1%) | 37,3% | −22,1 s |
| 10% | 1,095 / 1,046 | 159 su 285 (55,8%) | +2,6 s (0,7%) | 42,7% | −22,3 s |
| 15% | 1,102 / 1,037 | 151 su 284 (53,2%) | +2,3 s (0,6%) | 44,3% | −22,1 s |

**Nessuna variante passa C7: la tappa 3 non entra e non si fa la conferma.** Il conteggio «rivali verso il lato forte» di `misura_lato.py` è sbagliato (conta se il primo bordo andava già dalla parte scelta, non se la parte scelta è quella forte): non si usa.

**Perché (lettura, non misura nuova):** anche con il 6% di vento in più fra i due piloti il guadagno è di 2-3 s su circa 380 s di bolina. Nel gioco, di bolina a 10-12 nodi, più vento dà poca velocità in più (raffica +24% → +2-5%, voce 175; polare 10 → 15 nodi a 45°: 5,2 → 5,5 nodi) e il pilota tiene sempre lo stesso angolo dal vento, quindi non stringe di più nella pressione. Se nelle derive vere, con 10-12 nodi, la pressione valga di più di bolina (velocità e angolo), è una domanda per la fisica (`FISICA-E-TARATURE.md`, confronto con Day 2017) e per il velista, non per questa voce.

## 23. Voce 178: il lato con più vento a 6-8 nodi (12 dicembre 2026, in autonomia; via di Ale dell'11 dic; il gioco non cambia)

Stessa patch della §22 (`lato2_06/10/15.patch`) e stessi criteri della §20, con il vento della regata forzato a 6, 7 o 8 nodi (6 + seme % 3, 100 semi per vento): strumento `sperimentale/voce-178/misura_lato_leggero.py` (copia di `misura_lato.py`, cambia solo il vento), lettura per vento `per_vento.py`. Giri: guardia 48878609760 (6%), 48878620989 (10%), 48878632615 (15%); conferma 48891451798 (15%); W3 48891545049 (900 regate intere, semi 86001-86900, `misura_intere_leggero.py`).

**Semi di guardia 7001-7300:**

| Differenza | vento in bolina forte / debole | C7 (≥ 60%) | guadagno (2-8%) | per vento: 6 / 7 / 8 nodi |
| --- | --- | --- | --- | --- |
| 6% | 1,085 / 1,053 | 147 su 279 (52,7%) | 1,0% | 53,6 / 48,9 / 55,4% |
| 10% | 1,094 / 1,049 | 157 su 278 (56,5%) | 1,3% | 61,1 / 48,3 / 59,6% |
| **15%** | 1,102 / 1,035 | **171 su 281 (60,9%)** | **2,7%** | 65,6 / 55,9 / 61,1% |

Col 15% C7 passa di poco; anche C8 (39,7 → 37,3%), R1 (−32,0 → −34,3 s, +7%), C3 (+1,4%), C9 (0,070 → 0,067 ms). **Conferma su 7301-7600 (mai guardati), 15%:** C7 **172 su 279 (61,6%), guadagno 2,9%** (per vento 65,2 / 59,3 / 60,4%); C8 39,7 → 41,3%; R1 −35,7 → −34,5 s; C3 1,0695 → 1,0871 (+1,6%); C9 0,065 → 0,064 ms. **Tutto confermato.**

**W3 (900 regate intere a 6-8 nodi, lato acceso contro spento): contatti 419 → 377 (−10%, passa); non arrivati 911 → 996 (+9,3%, soglia +5%): non passa**, e in tutti e tre i venti (6: 319 → 338; 7: 283 → 312; 8: 309 → 346). Il pilota arriva sempre: i non arrivati sono rivali rimasti fuori dalla finestra d'arrivo (circa uno per regata anche senza il lato, come a 10-12 nodi).

**La voce 178 non entra** (W3). Altre cose viste:
- Il guadagno c'è col vento leggero e non a 10-12 nodi, come atteso (polare a 45°: 6 → 10 nodi = da 3,7 a 5,2 nodi): la lettura della §22 era giusta. A 7 nodi il guadagno è sempre il più piccolo, senza una causa letta.
- **La differenza di vento sentita è circa metà di quella nominale** (15% nominale → 6,1-6,5% fra i due piloti), perché il pilota sta fra 20 e 120 m dall'asse e il vento cresce su ±150 m (punto trovato dal revisore a contesto pulito, voce 177).
- In 19-22 coppie su 300 il pilota forzato a stare da una parte non arriva (forte 8-11, debole 8-13): escluse da C7, come nella §22.
- **Nel gioco oggi non ci sono regate sotto gli 8 nodi** (tornei e stagione: 10 o 12 nodi; la giornata «vento leggero» della 1.4.27 non scatta mai): anche se fosse passata, la 178 sarebbe rimasta spenta finché non ci sono regate a vento leggero. **Decisione per Ale:** volere regate a 6-8 nodi nel torneo? Allora si riprova la 178 con un modo per tenere i rivali dentro la finestra d'arrivo.

**Revisore a contesto pulito (voce 177, 12 dic), nessun errore grave; due punti medi, accolti:** (1) C7 passa di circa un punto e dipende da come si contano le coppie in cui un pilota forzato non arriva: contando come vittoria del forte quelle in cui arriva solo lui, la guardia scende a 59,7% e la conferma resta 60,7%; anche il 15% è la sola variante sopra soglia fra tre (la conferma su semi nuovi regge). (2) Che i non arrivati in più siano «rivali fuori dalla finestra d'arrivo» è una lettura, non una misura (lo strumento conta solo gli arrivi mancati; +85 su 900 regate, circa 2,3 volte l'errore): prima di riprovare la 178 va guardato dove sono quelle barche a 1500 s. Le differenze fra 6, 7 e 8 nodi (circa 90 coppie per gruppo, ±5 punti) non si distinguono dal rumore.

## 24. Tappa 2 rifatta: chi sta dietro vira quando il salto arriva a lui (12 dicembre 2026; idea di Ale; fermata 1, il codice non cambia)

**Il difetto della prova dell'8 dic (letto nel codice di `tests/misura_piloti_salto.py`).** Il pilota «visti» virava nell'istante in cui le barche davanti mostravano lo scarso, quindi 30-60 s prima che lo scarso arrivasse a lui; l'«oracolo» faceva lo stesso a 150 m. Ale (12 dic): «se chi sta dietro vuole copiare la virata di quello davanti deve farlo quando arriva nella sua posizione, non prima; i principianti potrebbero anticipare o ritardare un po' di più dei professionisti». Il C6 di §19 misurava quindi un pilota sbagliato, non il salto che arriva.

**Due modi di «aspettare», tutti e due nello stesso giro (ipotesi nostre, nessuna fonte li misura):**
- **A, quando il salto arriva a me.** Visto lo scarso su una barca `Δd` metri più sopravento, il pilota vira dopo `τ = Δd / (c + vmg)`: il salto scende a `c` e lui gli va incontro risalendo a `vmg`. Con 10 nodi, `c` ≈ 4 m/s e `vmg` ≈ 2,5 m/s, a 200 m sono circa 30 s.
- **B, dove ha virato lui.** Il pilota vira quando arriva all'altezza (lungo il vento) in cui ha virato la barca davanti: è la lettura alla lettera. **Avviso già ora:** nel nostro modello il salto scende verso chi sta dietro, quindi lo incontra prima di arrivare a quel punto (a 200 m: salto dopo circa 30 s, punto raggiunto dopo circa 80 s, quando metà dell'oscillazione, 60-75 s, è quasi passata). B rischia di virare quando il buono è già tornato; si misura lo stesso, perché è quello che fa chi «copia».
- **Errore sul momento** (l'idea dei principianti): il momento della virata di A e B è spostato a caso di ±0, ±20% e ±50% di `τ` (rispettivamente perfetto, esperto, principiante; **ipotesi nostre**). Serve a sapere quanto errore si mangia il vantaggio, e quindi come tarare i rivali dopo.
- **Oracolo con attesa** (solo riportato, C6b): vento vero 150 m sopravento, virata dopo `150 / (c + vmg)`. È il massimo che vale l'informazione.

**Cosa si può aspettare onestamente.** Un pilota che vira esattamente quando lo scarso arriva a lui fa, al meglio, quello che fa chi vira sul proprio scarso, ma prima: chi vira sul proprio scarso aspetta di essere 5° sotto la media degli ultimi 60 s (`S_SOGLIA`), e intanto perde qualche secondo; le barche davanti gli dicono anche se lo scarso è un salto vero o solo l'oscillazione veloce di ±4,5°. Il vantaggio possibile sta tutto lì: se è piccolo, C6 non passerà nemmeno così, e lo diremo.

**Criteri (soglie di §18, non cambiano):** C6 visti (A o B, senza errore) batte scarsi in almeno 55 regate su 100; C5 resta ≥ 60; C6b, e le varianti con errore, solo riportati. N0, C4, C8, R1, C9 come in §19 (non serve rimisurarli se la patch del vento resta la stessa: si rimisurano solo se va riportata sulla 1.4.28 e cambia). **Semi:** guardia 7001-7300 (già usati nel §19, ma solo i primi 100 e con un altro pilota); **conferma su 7601-7900, mai usati** (7301-7600 sono serviti alla tappa 3). Varianti di `c` 0,8 e 1,0, come allora. Se passa solo una fra A e B, la conferma si fa solo su quella.

**Se passa:** la tappa 2 entra solo con la parte dei rivali (§3 bis): i rivali che leggono le barche davanti con l'errore della loro bravura (esperti ±20%, principianti ±50%, oppure i valori che la misura indicherà), poi W3 su 900 regate intere, aiuti, moviola e testi come in §18, passo 3. **Se non passa:** la tappa 2 si chiude per davvero e resta la 179.

**Lavoro:** la patch `t2.patch` è sulla 1.4.16 e va riportata sulla 1.4.28 (nel mezzo: 1.4.26 salti più lenti, 1.4.27 giornate di vento, che toccano proprio il salto: da rileggere prima); poi due piloti nuovi nello strumento e un giro «Misura». Costo medio. Opus.

**Serve da Ale:** il via («via 137 attesa»).

**Via di Ale (12 dic), con una precisazione:** «non virerà nel punto di quello davanti ma dove si aspetta di trovare quel punto che si sta spostando». È la A: la B (vira all'altezza in cui ha virato l'altro) non si misura. Nello stesso giro restano, per confronto, `visti` e `oracolo` dell'8 dic (anticipano), perché dalla 1.4.27 i salti sono più lenti (mezza oscillazione 90-250 s contro 60-75).

**Correzione dello strumento prima del giro (detta qui, la soglia non cambia).** Prova su 1 seme: leggendo la media delle prue di tutte le barche viste, `attesa` virava 27 volte contro 8 di `scarsi` (la stima salta quando una barca entra o esce dalla vista o vira). Ora ogni barca si confronta con la sua prua media sullo stesso bordo (60 s) e conta solo dopo 10 s su quel bordo. Su 2 semi: 12,5 virate contro 5; non corretto oltre, per non tarare il pilota sul risultato (le prue dei rivali seguono anche i piccoli salti delle raffiche locali, che a chi sta dietro non arrivano). Patch `t2b.patch` (la `t2.patch` riportata sulla 1.4.28; cambia solo la riga di `js/avvio.js`).

## 25. Voce 171, prova con un servizio meteo: licenze (12 dicembre 2026; lavoro leggero, il gioco non cambia)

- **AROME (Météo-France, F188):** dati aperti con la **Licence Ouverte 2.0** (si possono usare citando la fonte; il testo della licenza non l'ho letto, da confermare), scaricabili senza chiave. **Passo di 1 ora** e griglia di circa 2-3 km (0,025°): non vede raffiche, cali e oscillazioni di qualche minuto, cioè quello che conta in una regata di 10-25 minuti. Al più dà l'andamento lento di una giornata (rotazione di qualche grado all'ora), che il gioco ha già come rotazione persistente. Anche il pacchetto più fine (0,01°) ha passo di 1 ora. Non ho controllato se nei file ci siano il vento a 10 m e le raffiche: sta nella documentazione Météo-France.
- **PredictWind (F189):** servizio commerciale; il testo delle condizioni non si legge con i nostri strumenti. **Serve la lettura a mano** (Ale), cercando le parole «redistribute», «personal use», «commercial», «data».
- **Lettura (non misura):** con un passo di un'ora nessuno dei due può dire qualcosa sulle oscillazioni di 2-8 minuti del gioco. Per quelle le fonti utili restano le misure ad alta frequenza già usate (F183-F185). Consiglio di Claude: la prova coi dati AROME non vale il lavoro (file da centinaia di MB per un dato che il gioco ha già); si chiude la 171 se Ale è d'accordo, o si tiene solo la lettura delle condizioni di PredictWind.

## 26. Tappa 2 rifatta: esito (12 dicembre 2026; via di Ale; il gioco non cambia)

Patch `t2b.patch`, strumento `tests/misura_piloti_salto.py` (piloti del §24), giro Misura 48943450806: 7200 regate con la patch, semi 7001-7300, c = 0, 0,8 e 1,0 volte il vento; nessun errore della pagina, il pilota arriva sempre. Un pezzo del gioco senza patch (7271-7280) è fallito all'installazione del browser: non serve a questa lettura (le tre `c` stanno tutte nella parte con la patch).

| c | C5 scarsi batte tempo (≥ 60%) | **C6 attesa batte scarsi (≥ 55%)** | attesa20 | attesa50 | visti (anticipa) | oracolo (anticipa) | oracoloA (aspetta) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 225 su 300 (75%) | 90 (30%), +2,6 s | 95 | 97 | 92 | 121 | 84 |
| 0,8 | 216 (72%) | **90 (30%)**, +5,0 s | 92 | 86 | 99 | 83 | 108 |
| 1,0 | 214 (71%) | **105 (35%)**, +0,8 s | 105 | 99 | 101 | 87 | 99 |

**Le regate alla pari** (stesso arrivo al centesimo, 38-51 su 300 per `attesa`) contano come non vinte nel C6 com'è scritto; tolte, `attesa` vince comunque solo il 34% (c = 0,8) e il 41% (c = 1,0) delle regate decise. **C6 non passa: la tappa 2 non entra, e si chiude** (§24: «se non passa, la tappa 2 si chiude per davvero»). Non si fa la conferma.

**Cosa si vede (lettura, non misura nuova):**
- Aspettare va meglio che anticipare solo per l'oracolo a c = 0,8 (108 contro 83, 42% contro 31% delle decise), la direzione detta da Ale; non basta.
- **Anche l'oracolo che aspetta, che conosce il vento vero 150 m più su, perde contro chi vira sul proprio scarso** (58-66% delle regate decise). Nel modello del gioco, sapere prima che salto arriva non vale più di sentirlo: la regola della lezione 11 (C5, 71-75%) basta già a prendere quasi tutto il guadagno. Le giornate di vento della 1.4.27 (salti più lenti) non cambiano il verdetto dell'8 dic.
- Il pilota che legge le barche vira 9-12 volte a regata contro 3-4 di `scarsi`: le prue dei rivali seguono anche i salti delle raffiche locali, che a chi sta dietro non arrivano (detto nel §24 prima del giro). Errore del ±20% o ±50% sul momento: nessuna differenza misurabile (±3 regate).
- Non si indaga oltre (regola del giro della lista). La patch `t2b.patch` resta per chi volesse riprovare con un'altra regola.

## 27. Voce 178 dopo la 179: il W3 era misurato male (12 dicembre 2026; via di Ale «sì certo»; il gioco non cambia)

**Il difetto (trovato guardando dove sono i non arrivati, punto del revisore del §23).** Gli strumenti delle regate intere (`sperimentale/voce-168/misura_intere.py`, `voce-178/misura_intere_leggero.py` e tutti quelli costruiti sulla corsa di `tests/collaudo_rotta_assoluta.py`) fermano la regata quando arriva il pilota (`R.phase === 'done'`) e contano come «non arrivati» i rivali che in quel momento sono ancora in acqua. Nel gioco, dopo l'arrivo del giocatore, la regata continua (`torChiudi`) finché i rivali arrivano o si chiude la finestra (primo arrivato × 1,5). **Il «non arrivati» del W3 contava i rivali dietro al pilota**, non quelli fuori dalla finestra.

**Strumento nuovo:** `sperimentale/voce-178/misura_dove.py` (stesse regate, poi `torChiudi` come nel gioco; per ogni rivale davvero fuori dalla finestra: lato del percorso, distanza dalla boa, giri, scuffia). **Controprova** (`controprova_dove.py`): un rivale spostato di 3 km all'arrivo del pilota risulta fuori dalla finestra in 2 regate su 2: il metro vede i non arrivati.

**Misura** (patch `lato179.patch`: il lato della §22 al 15%, solo con 8,5 nodi o meno, sulla 1.4.29; vento forzato a 6-8 nodi; semi 86001-86900 come il W3 del §23; giro 48960343838; un pezzo del gioco senza patch, 86601-86630, fallito all'installazione del browser: confronto sugli 870 semi comuni; nessun errore della pagina):

| | lato spento | lato acceso |
| --- | --- | --- |
| **rivali davvero fuori dalla finestra** | **0** | **0** |
| conto vecchio (rivali dietro al pilota al suo arrivo) | 885 | 965 (+9,0%) |
| contatti | 415 | 369 (−11%) |

**W3 passa** (0 → 0; contatti −11%). Gli altri criteri della 178 erano già passati (§23: C7 60,9% e 61,6% in conferma, C8, R1, C3, C9). Il «+9%» del conto vecchio dice un'altra cosa: col lato acceso il pilota dei collaudi ha qualche rivale in più dietro di sé al suo arrivo, cioè i rivali, che indovinano il lato forte solo nel 55% (principianti) e 75% (esperti) dei casi, perdono un po' rispetto a lui (R1 era +7%, entro il ±10%). **La 178 potrebbe entrare: decide Ale** (il verdetto cambia per un metro corretto, non per una soglia cambiata).

**Stesso difetto altrove (voce 180):** il W3 delle giornate di vento (G3), della voce 176 A (A3, +13,7%), della 179 (L2), della 92 (C4, +7 e +4) e il «non arrivati» o l'«arrivo mediano dei rivali» di misura_114, misura_manovre, misura_giuria e altri strumenti sulla stessa corsa: da rileggere uno per uno.

## 28. Voce 178 nel gioco: 1.4.30 (12 dicembre 2026; Ale: «sì certo»)

La patch `lato179.patch` entra con gli interruttori accesi (`LATO`, `LATO_RIV` = true), senza due parti mai usate (la funzione `latoVisto` della prima prova e il dato `b.latoV`, scritto e mai letto): il gioco nuovo dà le stesse regate della misura del §27, al bit, sui semi 86001-86003 (3 su 3). Giri mirati verdi (`CHANGELOG.md` 1.4.30). Della 137 sono nel gioco la tappa 1 (cali) e la tappa 3 nelle regate leggere; la tappa 2 non è entrata.


## 29. Voce 182: il lato più ventoso si vede (12 dicembre 2026; Ale: «entra»)

**Modello:** nelle regate leggere (lato acceso, 1.4.30) l'acqua ha una tinta che segue `pressLato`: più scura verso il lato forte, più chiara verso il debole, con la **stessa scala delle chiazze** (raffica: 0,55 × k / 0,3; calo: 0,3 × k / 0,15), con k = ±7,5% al bordo (`LATO_D` / 2). Nessuna costante nuova. Solo disegno: vento, raffiche e fisica non cambiano. Patch `sperimentale/voce-182/tinta.patch`; strumento `sperimentale/voce-182/misura_scuro.py` (pilota fino a 150 s, poi lo stesso istante disegnato con e senza tinta, 1360×650; luminosità mediana della metà dello schermo verso il lato forte contro quella verso il debole).

**Prima prova (semi 18201-18203, guardati):** a vista normale lo schermo copre circa 70 m del campo e la tinta cambia su 300 m: differenza fra le due metà dovuta alla tinta 0,6-4 su 255, cioè invisibile; a vista lontana (zoom 0,25) 5-9 su 255, sotto le chiazze delle raffiche, che restano la cosa più scura sullo schermo. Le due metà differiscono già senza tinta (fondo del mare sfumato dall'alto in basso, chiazze, ombre).

**Criteri (scritti prima del giro; semi mai guardati: guardia 18301-18330, conferma 18331-18360):**
- **V1** vista lontana (zoom 0,25, tasto 2 sei volte): la metà verso il lato forte è più scura con la tinta in almeno l'80% delle schermate **e** almeno 25 punti più spesso che senza tinta (il metro deve distinguere la tinta dal fondo).
- **V2** vista normale (zoom 1): solo riportato.
- **V3** fisica identica: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` uguali con la patch.
- **V4** regate non leggere: nessun cambio (dal codice: la tinta si disegna solo con `campo.lato`).

**Esito (giro 48981241782, 60 regate leggere, nessun errore della pagina).** Controllo: sul gioco senza patch «con» e «senza» tinta sono identici in 60 su 60 (il metro vede lo zero). Con la patch, schermate con la metà verso il lato forte più scura:

| | vista normale (zoom 1), con / senza | vista lontana (zoom 0,25), con / senza | differenza mediana delle due metà, lontana (su 255), con / senza |
| --- | --- | --- | --- |
| guardia 18301-18330 | 23 / 19 su 30 | **24 / 20** (80% / 67%) | 14,0 / 5,2 |
| conferma 18331-18360 | 18 / 14 | **20 / 14** (67% / 47%) | 5,9 / −0,7 |

**V1 non passa:** 80% e 67% (soglia 80% in tutti e due i gruppi), e solo +13 e +20 punti sul «senza» (soglia +25). V3 passa (`impronta1b.js` 25 corse identiche; i banchi della fisica non caricano `disegno.js`); V4 dal codice. **Con la scala delle raffiche la tinta non si riconosce**: il vento in più al bordo è il 7,5%, una raffica debole è il 20-40%. Le chiazze e il fondo dello schermo contano più della tinta. **Decisione per Ale:** (a) una tinta più forte della proporzione (per esempio tre volte), dichiarata come esagerazione per farla vedere; (b) lasciarla fuori. Il gioco non cambia.

**Decisione di Ale (12 dic): non entra.** Una tinta più forte del vero sarebbe la soluzione per chi gioca: il lato forte si deve indovinare, non leggere dal colore. La patch resta in `sperimentale/voce-182/`.
