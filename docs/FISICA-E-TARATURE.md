# Fisica e tarature

Il motore simula una deriva singola da circa 4,2 m con una sola vela (randa) e un timoniere. I valori sono **tarati per essere plausibili**, non ricavati da misure su una barca reale: servono a far imparare comportamenti corretti, non a prevedere prestazioni.

Tutto il motore è nella funzione `step(S, C, E, dt)` di `index.html`: `S` è lo stato della barca, `C` i comandi (`sheet` da 0 a 1, `tiller` da −1 a 1, positivo = barra a dritta), `E` il vento (`twd` direzione di provenienza in gradi, `tws` intensità in m/s). La simulazione avanza a passi di circa 1/240 di secondo.

## Dalla 1.3.59: la barca M (voce 84)

**Vale su quello che segue dove le cose sono diverse** (la descrizione sotto è quella della 1.1.0-1.3.58, lasciata per la storia). Proposta, decisione di Ale e numeri: `PROPOSTA-BARCA-MOTORE.md`, `sperimentale/barca-84/GIRO6.md`. Codice: `js/motore.js`, sottosezione «LA BARCA DELLA VOCE 84».

| Cosa | Prima | Dalla 1.3.59 | Tipo |
| --- | --- | --- | --- |
| Massa barca + timoniere | 135 (75) kg | 160 (80) kg | fonte: Day §4 |
| Area della vela | 7,0 m² | 7,92 m² (la tela intera) | fonte: F119 + formula ORC |
| Altezza del centro velico `zCE` | 2,0 m | 2,8 m | fonte: Flay, F121 |
| Braccio del timoniere | 1,0 m | 0,90 m | fonte: Taylor |
| Vela di bolina | curva `CL`/`CD` | tabella ORC di Day letta all'incidenza **+ 7°** | tabella con fonte; i 7° sono **taratura** (Day e F121; controllo su Binns, F109, Semb, regate) |
| Scafo | vasca ×1 | vasca **×0,93** (la vasca SSPA, F121 tab. 2) | **taratura** |
| Raddrizzata dello scafo | formula | F121 fig. 31 fino a 22,5°, poi la forma del 470 (F4 fig. 4) | fonte |
| Vela che fileggia | sul vento apparente | sull'incidenza, da 0° (Newman e Low 1984) a 10° | 0°: fonte; 10°: **ipotesi** |
| Angolo morto (1.3.61) | — | portanza ORC spenta col vento apparente fra 19° e 26° | **taratura** (il più severo che lascia Day e Binns; Day §6.2: apparente di bolina 27-33°) |
| Tetto della resistenza indotta (1.3.61) | — | al massimo 0,15 della forza laterale | teoria della deriva (7-15%) |
| Resistenza della vela che sbatte | 0,2 | 0,08 | fonte: F109 (0,02-0,08) |
| Vela piatta e svergolata col timoniere al limite | no | sì (Day §2.3-2.4), in 1,5 s | il ritardo è **ipotesi**; è fisica del velista, senza interruttore (Ale, 26 nov) |
| Poppa: forza della vela | 1,15 | Magnander (F120, F124) | fonte |
| Deriva alzata nelle portanti | no | attrito 0,0049 → 0,0026 fra 100° e 140° | qualitativa |
| Smorzamento della resistenza indotta | u² + 0,4 | u² + 0,1 sopra 2,9 nodi (Day fig. 11); dalla 1.3.60 0,3 da ferma con una rampa fra 0,6 e 2,9 nodi | Day per la barca in movimento; da ferma **taratura** (`PROPOSTA-RIPARTENZA.md`) |

**B8 riscritto da Ale (26 nov):** ogni costante ha una fonte, oppure è tarata su una parte dei dati, controllata sul resto e dichiarata come taratura. **Limiti noti:** B2 (Binns 9 nodi a 60°: −5,1%, soglia ±5); la poppa resta del 20-30% sotto le misure prese con surf e S (voci 86-88); le strambate non costano niente (voce 85); con 18 nodi la barca riparte dalla virata più piano del vero se si lasca troppo.

**Dalla 1.4.75 (voce 219): la vela oltre lo stallo.** Oltre 30° d'incidenza portanza e resistenza vengono dalla tabella `STALLO` di `js/motore.js`, a metà strada fra F124 e F214 (le due gallerie non concordano: la media è una scelta nostra); oltre 110° la forma della piastra F146 vista dalla balumina. Fra 24 e 30° passaggio liscio, sotto non cambia niente. Il pavimento della 1.3.65 resta nel codice ma conta solo in quel passaggio. Fiocco automatico: 17° meno 15 volte l'appiattimento della randa, mai sotto 12,5; un grado in meno per ogni grado di sbandamento oltre 12 (ipotesi nostre, scelte sulle prove). Esito e soglie non passate: `PROPOSTA-VOCE-219.md` §15.

## Il modello, passo per passo

1. **Vento apparente.** Vettore del vento reale meno vettore della velocità della barca (avanzamento più scarroccio). Se ne ricavano l'angolo `awa` rispetto alla prua (positivo = da dritta) e l'intensità `aws`.
2. **Boma.** La scotta fissa l'angolo massimo del boma, da `minBoom` (9° dalla 1.0.11, prima 14°: anche cazzata a ferro la randa non sta sull'asse; nessuna fonte diretta, `archivio/PROPOSTA-BOLINA.md`) a `maxBoom` (85°). Il vento spinge il boma fino a quel limite, ma mai oltre la direzione del vento stesso.
3. **Forze sulla vela.** Angolo di incidenza α = |awa| − angolo del boma. Portanza `CL(α)`: cresce fino a 1,35 a 20°, poi cala (stallo). Resistenza `CD(α) = 0,06 + 1,15·sin²α + sailCL2·CL²` (`sailCL2` 0,08 dalla 1.0.11, prima 0,12: di bolina CD vale 0,34, fra le stime di F17 §2.1, §2.5 e fig. 12), più una resistenza extra quando la vela sbatte (α < 6°). È l'unica resistenza in aria: vale per vela, albero, scafo e timoniere insieme. La pressione è ridotta dallo sbandamento (fattore cos φ). **Angolo morto:** quando il vento apparente scende sotto `luffA0` (22° dalla 1.0.11, prima 27°) l'inferitura si sgonfia e la portanza cala fino ad annullarsi; porta del tutto sopra 29° (prima 34°).
4. **Spinta e forza laterale.** Spinta = L·sin|awa| − D·cos|awa|; forza laterale = L·cos|awa| + D·sin|awa|.
5. **Avanzamento.** Massa 135 kg (barca più timoniere). Resistenza dello scafo dalla tabella della vasca più `appDA` (dalla 1.0.6, vedi le costanti), aumentata dallo sbandamento e dalla barra angolata. **Dalla 1.0.11 resistenza indotta:** `Ri = side²·u·|u| / (π·½·ρ·TE²·(u² + 0,4)²)` (Delft, F17 eq. 15), con `TE` = 0,80 m: la spinta laterale ora frena. Il termine 0,4 (lo stesso dello scarroccio) la spegne a barca ferma: senza, verso 0,2 m/s frenerebbe più della vela e la barca non ripartirebbe.
6. **Scarroccio.** La deriva oppone una resistenza laterale che cresce col quadrato della velocità: a bassa velocità la barca scivola di più.
7. **Timone.** Velocità di rotazione proporzionale a velocità della barca × seno dell'angolo della pala (fino a 30°). Senza velocità il timone non funziona; all'indietro funziona al contrario. Barca ferma nel vento: la prua poggia da sola, lentamente (al massimo 6 °/s), ma **solo** se il vento apparente è a meno di 36° dalla prua **e** la barca va a meno di 0,5 m/s (circa 1 nodo), avanti o indietro, con l'effetto che si spegne avvicinandosi a quella velocità (riga 443 di `index.html`, costanti senza fonte). **Semplificazione dichiarata (0.20.1):** fuori da quella fascia, con la barra al centro la prua non gira; una barca che arretra a circa 1 nodo, o con la prua fra 36° e 56° dal vento e la scotta lascata, resta all'indietro con la prua ferma anche per minuti (misura sul motore: a 10 nodi, scotta tutta lascata, 237 partenze su 366 fra 0° e 60° dal vento). Si esce con la barra verso il boma finché la barca arretra (misura nel `CHANGELOG.md`, 0.20.1). Il motore non è stato cambiato.
8. **Sbandamento.** Momento sbandante = forza laterale × 2 m (altezza del centro velico). Momento raddrizzante = timoniere sporto fuori (75 kg × fino a 1 m) più stabilità di forma dello scafo. Il timoniere si regola da solo con circa 0,9 s di ritardo, per questo le raffiche improvvise fanno sbandare. Oltre 60° la barca scuffia.

## Costanti (`BOAT`)

| Costante | Valore | Significato |
| --- | --- | --- |
| `mass` | 135 kg | Barca più timoniere |
| `sailArea` | 7,0 m² | Superficie della randa |
| `HULL_DA` (tabella in `motore.js`), `hullScale`, `appDA`, `rhoW` | vasca, 1, 0,0049 m², 1025 kg/m³ | **Dalla 1.0.6** resistenza dello scafo = (area di resistenza della vasca × `hullScale` + `appDA`) × ½ ρ v·\|v\|. Tabella misurata su uno scafo Laser da circa 160 kg, da 2 a 9 nodi (F16, F17 fig. 2), costante fuori da quell'intervallo; `appDA` = attrito di deriva e timone (F17 fig. 11, bolina). Fino alla 1.0.5: `hullK1`·u + `hullK2`·u² + `hullK4`·u⁴ con 4, 12, 0,9, cioè da 1,45 a 2,5 volte la vasca. Proposta e misure in `archivio/PROPOSTA-VELOCITA.md` |
| `rudderDragK` | 45 | Resistenza della barra angolata |
| `foilK` | 520 | Resistenza laterale della deriva (solo 1a dalla 1.0.45; senza fonte: con 2,4 m/s dà circa metà dello scarroccio di F17) |
| `minBoom`, `maxBoom` | 9°, 85° | Escursione del boma (`minBoom` 14° fino alla 1.0.10) |
| `luffA0`, `luffW` | 22°, 7° | Vento apparente sotto cui la vela si sgonfia, e ampiezza della transizione (`luffA0` 27° fino alla 1.0.10) |
| `sailCL2` | 0,08 | Peso di CL² nella resistenza della vela (0,12 fino alla 1.0.10; dalla 1.0.11 in `BOAT`) |
| `TE` | 0,80 m | **Dalla 1.0.11** profondità efficace di scafo e deriva per la resistenza indotta (ipotesi: dà il 14% di F17 §3.4 con 10 nodi). 0 = senza. Costante: in Delft cala sbandando e cambia col numero di Froude (`archivio/PROPOSTA-BOLINA.md`) |
| `turnLen` | 1,05 m | Lunghezza efficace per la rotazione |
| `maxRudder` | 30° | Angolo massimo della pala |
| `zCE` | 2,0 m | Altezza del centro velico. **Più bassa del vero, dichiarato** (Ale, 23 ottobre 2026, `archivio/PROPOSTA-CENTRO-VELICO-1B.md`): Day 2017 e l'inferitura danno circa 2,5-2,8 m, ma il motore non ha lo svergolamento della vela che con vento forte abbassa il centro velico e toglie potenza; con 2,6 m la bolina dell'1b con 15-20 nodi va sotto Day e F24 (−4% / −8%), con 2,0 m ci sta dentro. Si riprende con lo svergolamento, dopo il congelamento. 25 nov 2026: con le misure della classe (F119) il centro velico è a 2,7-2,8 m sull'acqua e il braccio fino alla deriva a 3,0-3,15 m; `PROPOSTA-BOLINA-POCO-VENTO.md` ultima parte |
| `sailorMass`, `hikeArm` | 75 kg, 1,0 m | Timoniere e braccio massimo fuori bordo |
| `formK` | 400 Nm | Stabilità di forma |
| `rollI`, `rollDamp` | 260, 520 | Inerzia e smorzamento del rollio |
| `capsizeAt` | 60° | Soglia di scuffia |
| `yawK` | 4 /s | Quanto in fretta la rotazione segue la barra (dalla 1.0.4 in `BOAT`, prima scritto nella formula) |
| ~~`backMax`~~ | tolto nella 1.0.8 | Era la velocità massima all'indietro (1,2 m/s), senza fonte. Ora all'indietro conta solo la vela che sbatte contro la resistenza della tabella della vasca, misurata con la prua avanti (semplificazione dichiarata, nessun freno di poppa): `archivio/PROPOSTA-RETROMARCIA.md` |
| `backDrag` | 1,5 | Dalla 1.0.13: all'indietro la resistenza dello scafo della vasca si moltiplica per 1,5 (specchio di poppa e pala al contrario). **Ipotesi, nessuna fonte**: scelto per una retromarcia «un po' più lenta» (Ale), circa −15% di velocità massima; non cambia quanto presto parte |
| `ironsA`, `ironsU`, `ironsYaw` | 36°, 0,5 m/s, 6 °/s | Barca ferma nel vento: sotto quel vento apparente e quella velocità la prua poggia da sola, fino a quella rotazione (come sopra) |

**Timone dell'1b (`RUD2`, dalla 1.0.24, solo per la barca con `S.lv === 2` che va avanti ad almeno `uMin`; nella navigazione libera e nelle regate dell'1b).** `docs/archivio/PROPOSTA-STALLO-TIMONE.md` §8.

| Costante | Valore | Significato |
| --- | --- | --- |
| `maxRudder` | 45° | Barra tutta: nelle virate misurate del 470 la barra arriva a 45° (F4) |
| `xR` | 1,9 m | Distanza della pala dal centro di rotazione. **Stima** (poppa di una barca da 4,2 m) |
| `stallA` | 22° | Angolo effettivo oltre cui la pala stalla. F4 15° (modellino 1:5), F35 30° (calcolo a grandezza vera): **fissato prima di misurare**, a metà |
| `dragK` | 117 N·s²/m² | Resistenza della pala sull'angolo effettivo: 12 kgf a 15° e 6 nodi (F4, pala del 470, 0,169 m²: 184 fino alla 1.0.43), scalata nella 1.0.44 alla pala di 0,107 m² (F37). Con tutta la pala in acqua (0,129 m²) sarebbe 141 |
| `yawG`, `yawRho` | 1,5 /m² (fino alla 1.0.30: 0,6), 0 m | Quanto in fretta la pala fa girare la barca e smorzamento lineare dello scafo. **Ipotesi tarate** con 10 e 14 nodi. Dalla 1.0.31 la pala sente V² = u² + (r·xR)² (anche l'acqua che le arriva di lato perché la poppa ruota) |
| `hullKq`, `Izz` | 400 N·m·s², 200 kg·m² | 1.0.31: acqua contro il solo scafo che ruota (−hullKq/Izz·r·\|r\|, anche a barca lenta) e inerzia d'imbardata con l'acqua trascinata. **Stime** della revisione in chat, fissate prima di misurare (`archivio/PROPOSTA-VIRATE-AVVERSARI.md`). **1.0.43:** `hullKq` da 600 a 400, **tarato** perché la virata con la sola freccia fosse più agile restando nelle fonti (2,5-3,5 s con 8-16 nodi), venti 10 e 14 di scelta (`archivio/PROPOSTA-VIRATA-1B.md`). La virata aiutata dal peso del timoniere non c'è: l'agilità che ne viene sta dentro il timone (semplificazione dichiarata) |
| `uMin` | 0,5 m/s | Sotto, e all'indietro, il timone del livello 1 (barra fino a 30°) |
| `DERIVA2.q`, `DERIVA2.u0` | 873 N·s/m², 0,307 m/s | **Dalla 1.0.45 scarroccio dell'1b** (`archivio/PROPOSTA-SCARROCCIO-1B.md`): velocità laterale = side / (q·√(u² + u0²)), q = ½·ρ·K con K 1,70 m² da F17 eq. 11-12 e le misure di F37 (deriva 1,176, pala 0,527 con l'acqua al 90%). Barca dritta, scia della deriva sulla pala a zero (F17 non dà `a0`), pala che non vede lo scarroccio. `u0` ipotesi: da ferma come l'1a. Di bolina 2,4-3,2°; col 470 misurato in vasca (F35 fig. 12, scalato) 3,0-4,0° |
| `RUD2_SICURA` | 35/45 | **Dalla 1.0.25** la sola freccia porta la barra fino a 35°, Maiusc + freccia fino a 45°, sempre a 1,6 al secondo come nel livello 1. **Regola del gioco, nessuna fonte** (nella 1.0.24 la freccia andava piano, 20°/s) |

**Boma spinto dell'1b (`BOMA2`, dalla 1.0.26, tasto Z tenuto premuto, solo per la barca con `S.lv === 2`).** `docs/archivio/PROPOSTA-SPINGI-BOMA.md`. Il boma resta a `angle` dalla parte dove si trova; la vela è una piastra (forza normale `CN = CL(α)·cos α + CD(α)·sin α`) applicata al centro velico lungo il boma: spinge indietro, di lato, e fa girare la prua verso il boma con velocità `√(|M| / Kq)`. Mentre il boma è spinto il timone usa la formula del livello 1.

| Costante | Valore | Significato |
| --- | --- | --- |
| `angle` | 80° | Boma spinto (fonti: «circa 90°», «tutto fuori»). **Stima** |
| `xMast` | 0,8 m | Albero a prua del centro della barca. **Stima** |
| `dCE` | 0,9 m | Centro velico lungo il boma, dall'albero. **Stima** |
| `Kq` | 1230 N·m·s² | Resistenza dell'acqua allo scafo che ruota (smorzamento quadratico). **Stima** da carena, pala e deriva |

**Salti di vento dell'1b (`SALTI2`, dalla 1.0.28; barca dell'1b nella navigazione libera e nella regata nei salti).** `docs/archivio/PROPOSTA-SALTI-VENTO.md`. Il vento oscilla attorno al medio, uguale in tutto il campo; le raffiche restano con il loro salto.

| Costante | Valore | Significato |
| --- | --- | --- |
| `amp` | 12-15° | Ampiezza dell'oscillazione, scelta per regata (fonti: 10-20° tipico) |
| `half` | 60-75 s | Mezza oscillazione, scelta per regata: periodo 2-2,5 minuti (fonti: 3,5-8 minuti; **accorciato** per la bolina di 300 m, tenendo il rapporto periodo/bolina che dà il guadagno) |
| `jit` | ±10% | Ogni mezza oscillazione diversa di tanto in ampiezza e durata |
| `persRate`, `persMax`, `persAmp` | 10-20° per 200 s, 25°, 3-5° | Salto persistente (una regata su tre): rotazione dalla stessa parte dal via, fino a 25°, più una piccola oscillazione. **Ipotesi**, nessun numero nelle fonti |

Altre costanti nel codice di gioco: colpo della strambata con vela aperta `GYBE_KICK = 260 °/s`, scalato con (vento / 15 nodi)^1,6 e con una variazione casuale tra −15% e +25%; soglia della strambata «violenta»: boma aperto oltre 45°. **Dalla 1.4.86 nella Deriva e dalla 1.4.87 nel Fiocco** (`STRAMBATA` in `js/motore.js`): un quarto di quel colpo; poi per 5 s il boma può toccare l'acqua (altezza / lunghezza 0,25) e chi orza si inclina in fuori (peso a 0,7 m sopra la deriva). Quattro ipotesi nostre. Semplificazioni: il timone risponde sempre e la straorza spontanea non c'è, mentre un velista (F249) dice che c'è; la scuffia arriva circa 1 s dopo il boma (`PROPOSTA-VOCE-222.md` §24).

## Risultati delle tarature

Misurati con i collaudi in `tests/`.

**Velocità con vento di 10 nodi** (vela regolata al meglio):

| Angolo dal vento | 30° | 35° | 40° | 45° | 48° | 50° | 60° | 90° | 110° | 135° | 150° | 180° |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nodi (dalla 1.0.11) | 1,3 | 2,7 | 3,9 | 4,7 | 4,8 | 5,0 | 5,5 | 6,0 | 5,7 | 4,9 | 4,4 | 4,1 |
| Nodi (1.0.6-1.0.10) | 0 | 1,3 | 2,6 | 3,8 | 4,4 | 4,8 | 5,4 | 6,0 | 5,7 | 5,0 | 4,4 | 4,1 |
| Nodi (fino alla 1.0.5) | 0 | 1,1 | 2,3 | 3,4 | 4,0 | — | 4,6 | 5,2 | 5,0 | 4,2 | 3,8 | 3,5 |

**Dalla 1.0.11** la barca non avanza sotto circa 26° dal vento e arranca (meno di 2 nodi con 10 nodi di vento) fino a circa 32°; la velocità utile controvento è massima a 42-48° (F17 §6.1: 40-46°; fig. 9: 40,5-44°). Fino alla 1.0.10: ferma sotto circa 31-33°, arrancava fino a 40°, VMG migliore intorno a 50° (45–48° fino alla 1.0.5). Le dispense di vela danno circa 35° per lato per le derive, 45° come convenzione didattica.

**Confronto con le fonti (dalla 1.0.11, rapporti, non soglie):** VMG di bolina contro Day 2017 (F17 fig. 8) −15% con 6 nodi, −9% con 10, +7% con 15; di poppa invariata (dall'8 al 10% sotto). Contro Binns con 12 nodi (F17 fig. 5) da −1% a +1% fra 42° e 60°; con 9 nodi (fig. 4) da −12% a −15% fra 46,5° e 60°, −14% a 42°. Lo scarto che resta è col vento leggero. **Limite noto, dichiarato il 17 ottobre 2026** (`archivio/PROPOSTA-BOLINA.md` §11, decisione di Ale): esclusi la rampa dell'angolo morto (con poco vento la vela porta già al massimo), lo sbandamento e la vasca sotto i 3 nodi; ne spiegano una parte il braccio sbandante `zCE` senza fonte (solo col vento forte: con 2,8 m il +7% con 15 nodi diventerebbe −1%) e la resistenza della vela scelta più alta di Day (0,34 contro 0,20 + timoniere); con tutte e due resta circa −9% con poco vento, **senza causa trovata**. Il motore non è stato cambiato.

**Confronto con le fonti (1.0.6, rapporti, non soglie):** VMG contro le previsioni di Day 2017 (F17 fig. 8, stessa vasca): di poppa dall'8 al 10% sotto con 6, 10 e 15 nodi; di bolina −22% con 6 nodi, −14% con 10, +5% con 15. Contro le misure di Binns (F10, da F17): con 12 nodi −4% a 60° e −6% al traverso, −27% a 42°, dal −21 al −32% sottovento (misure con del surf). Le cause probabili (vela che non stringe con poco vento, resistenza indotta assente, timoniere che raddrizza troppo bene) sono in `archivio/PROPOSTA-VELOCITA.md` §4.

**Virata** (partendo di bolina, `raffiche_e_virate.js`, scotta tutta cazzata): dalla 1.0.11 a 3,9 nodi riesce in 3,0 secondi, a 1,9 nodi in 6,6; dalla 1.0.6 alla 1.0.10 3,3 e 7,6 secondi; quasi ferma, fallisce e la barca arretra. Fino alla 1.0.5: 4,0 secondi, e a 1,9 nodi falliva.

**Raffica improvvisa** da 10 nodi, di bolina a 45° dal vento con il boma a 21° (scotta 0,1 fino alla 1.0.10, circa 0,16 dalla 1.0.11):

| Raffica | Senza reagire (1.0.11) | Lascando entro mezzo secondo (1.0.11) | Fino alla 1.0.10 |
| --- | --- | --- | --- |
| 16 nodi | sbandamento 26° | 15° | 27-28° / 16° |
| 18 nodi | 39° | 22° | 41-42° / 23-24° |
| 20 nodi | 53° | 30° | 55° / 31-33° |

`raffiche_e_virate.js` tiene la **scotta** fissa a 0,1, che dalla 1.0.11 vuol dire boma a 16,6° invece di 21,1°: lì escono 38° / 54° / 67° (scuffia), ma il confronto non è alla pari. Con la scotta che suggerisce il gioco (boma = apparente − 17°) una raffica da 20 nodi fa scuffiare sia nella 1.0.10 (71°) sia nella 1.0.11 (67°).

**Strambata con la vela tutta aperta:** dalla 1.4.86 nella Deriva 6 nodi circa 4° di sbandamento, 10 nodi 7-11°, 15 nodi 22-37°, nessuna scuffia (`collaudo_strambata.py`). Prima: 19°, 39-58°, scuffia sempre.

**Regate** (percorso a bastone, boa a 140 m): 3,5–6 minuti; avversari al via di solito entro 12 secondi dallo zero con 3 o 5 minuti di preparazione (in circa una partenza su dieci di più: difetto noto). Dalla 0.14, con il giro di boa vero, gli avversari principianti impiegano in media circa 150 s di bolina e 93 s di poppa con 10 nodi.

## Prototipo del fiocco (`sperimentale/fiocco.html`, non nel gioco)

Prova sperimentale di una seconda vela, in vista di una futura deriva a due. **Non è una versione del gioco**, e il motore di `index.html` non cambia: verificato che, per una barca senza scotta del fiocco, polare, virate e raffiche restano identiche carattere per carattere. Le costanti sono ipotesi, elencate in `CONTENUTI-DA-VERIFICARE.md`.

- **Tappa A — il fiocco come seconda superficie portante.** Stesso vento apparente delle due vele, area 2,6 m² (37% della randa), scotta propria (10°–80°), centro velico a 1,6 m. Spinta e forza laterale si sommano; il momento sbandante diventa `forza_randa · 2,0 m + forza_fiocco · 1,6 m`.
- **Tappa B — l'interazione, nella sola forma dell'ombreggiamento.** Alle andature larghe la randa copre il fiocco: la pressione del fiocco è ridotta secondo un fattore «fessura» che vale 1 sotto `slotA0` di vento apparente e 0 sopra `slotA0 + slotW`. (Una prima taratura, 40° e 100°, metteva l'ombra già al traverso: le fonti parlano di fiocco coperto alle andature larghe e in poppa, non al traverso; la seconda, 85° e 135° con una perdita massima del 70%, è stata ritarata nella tappa C, sotto.) **Semplificazione dichiarata: la copertura dipende solo dall'angolo del vento apparente, non da come sono regolate le due vele.** Nella realtà una randa cazzata a ferro copre il fiocco meno di una tutta lascata, a parità di andatura.
- **Tappa C, primo compito — coerenza fra quello che si vede e la forza del fiocco coperto.** In tappa B il pannello diceva «qui non si regola (coperto dalla randa)» mentre il fiocco dava ancora dal 10% al 19% della spinta: una vela che sbatte non tira. Taratura nuova: `slotA0` da 85° a **95°**, `slotW` da 50° a **12°**, `slotShade` da 0,70 a **1,00**. Quindi niente ombra fino a 95° apparenti, ombra totale da **107°**, che non è un numero scelto: è l'angolo oltre il quale `jibRange()` non trova più una posizione con i filetti dritti (`maxJib` 80° più la finestra di incidenza 8°–27°). I due confini coincidono per costruzione. Il 95° viene dall'unica fonte quantitativa (F4): nel 470 il fiocco aggiunge spinta fino a circa 100° apparenti. A 10 nodi, 95° apparenti sono circa **126° reali** e 107° apparenti circa **132° reali**.
- **Tappa C, secondo compito — nessun momento di imbardata dovuto alle vele: semplificazione dichiarata.** Deciso il 4 ottobre 2026 di **non** modellarlo, dopo averne misurato l'effetto fuori dal motore.
  - **Cosa fa il motore.** La barca gira solo col timone: `step()` non calcola un momento di imbardata, ricava dalla barra una *velocità di rotazione voluta* e ci va dietro in circa un quarto di secondo. L'unica eccezione è la prua che poggia da sola quando la barca è quasi ferma dentro l'angolo morto.
  - **Cosa dicono le fonti.** Con randa e fiocco regolati, deriva giù e barca piatta, la barra sta circa al centro: scafo e vele sono quasi in equilibrio. Sbandando, la barca tende a **orzare**, e la tendenza cresce con lo sbandamento (F4). Cazzando la randa il centro velico arretra e la barca orza di più; lascando, il contrario (F1).
  - **Cosa chi gioca non sente.** Il fiocco cazzato che fa poggiare; la randa cazzata che fa orzare; la barca che orza da sola sbandando, e che in raffica tira verso il vento. Sono effetti veri e didatticamente importanti: restano fuori dal prototipo.
  - **Perché il solo fiocco è stato scartato.** Si era proposto di modellare il contributo del **solo** fiocco, lasciando alla randa l'equilibrio già implicito nel motore, così che la barca senza fiocco restasse identica per costruzione. Misurato fuori dal motore (`sperimentale/misure_tappaC2.txt`), quel modello dà una barca **sempre poggiera**: su 12 casi (6, 10 e 14 nodi × 45°, 70°, 90° e 110° reali) il momento del fiocco fa poggiare **12 volte su 12**, e il termine che dovrebbe far orzare con lo sbandamento vale dal 3% al 23% dell'altro, senza mai ribaltarlo. È il contrario di quello che dice la fonte. Emulando quel momento con la barra libera, a 10 nodi, la barca partita di bolina a 45° passa a **75° dopo 10 secondi** e a **124° dopo 60**, superando i 60° dal vento in **5,9 s**: circa 3 gradi al secondo di scarto con la barra al centro, cioè ingiocabile. Il momento di imbardata riguarda **tutta la barca**, non il solo fiocco, e non si può aggiungere a metà.
  - Il termine che farà girare la prua col **fiocco a collo** è un'altra cosa, e starà nel terzo compito della tappa C: dovrà funzionare anche a barca ferma, dove questo valeva zero.
- **Tappa C, terzo compito — il fiocco a collo in virata non è modellato: semplificazione dichiarata.** Deciso il 4 ottobre 2026, dopo averne provato due modelli fuori dal motore.
  - **Cosa fa il motore oggi.** In virata il fiocco **non va mai a collo**: `step()` mette sempre le due vele sottovento, e l'unico effetto del fiocco sulla virata è la **resistenza della vela che sbatte**, già nel modello della randa. Nell'angolo morto il fiocco non dà forza laterale. Quindi la frase «entrando in virata il fiocco va tenuto cazzato» è vera nel prototipo, ma per la ragione sbagliata.
  - **Com'è la virata oggi** (banco `sperimentale/banco_tappaC3.js`, 10 nodi da nord, raffiche spente, partenza di bolina a 45° con circa 3,5 nodi): fiocco cazzato **4,35 s**, fiocco tutto lascato **4,75 s**, senza fiocco **3,88 s**. Su una griglia fissa di 84 casi (4 andature × 7 velocità × 3 regolazioni) riescono **75 virate su 84**; su 200 tentativi con seme fisso, **179 su 200** col fiocco cazzato contro **136 su 200** col fiocco lascato. **Attenzione: i valori assoluti del banco non sono confrontabili con quelli del browser** (`collaudo_tappaC.txt` dà 4,7 s senza fiocco perché tiene la barra a 0,8 invece di spingerla a fondo): confrontabili sono solo le righe dello stesso banco fra loro.
  - **Il modello scartato, pronto se un giorno servisse** (`sperimentale/PROPOSTA-C3.md`). Una variabile di stato, il lato del fiocco che insegue quello del boma con un ritardo `backT`; finché è rimasto indietro, il fiocco è a collo e aggiunge una velocità di rotazione `backRate · (vento apparente / 10 nodi)² · (1 − scotta del fiocco) · (1 − fattore di sgonfiamento)`, nel verso che allontana la prua dal vento. Valori provati: `backRate` 12 °/s, `backT` 1,2 s. Fuori dall'angolo morto vale esattamente zero (0,0° di scarto in 60 s con la barra al centro), e funziona anche a barca ferma.
  - **Perché è stato scartato.** (1) In un motore cinematico l'effetto è una **taratura**: due costanti senza nessuna fonte e il verso scritto nel codice, quindi il criterio «col fiocco cazzato si vira meglio» è vero per costruzione. (2) Le soglie dei criteri sono state scritte **dopo** aver visto i numeri del banco, contro la regola dei prototipi che le vuole dichiarate prima. (3) La memoria del lato del fiocco è un **sostituto dell'equipaggio**: con il prodiere e le due scotte della barca a due (tappa C4) andrebbe rifatta da capo. (4) Il guadagno è **modesto**: da 75 a 78 virate su 84, da 179 a 188 su 200 col fiocco cazzato, e col lascato da 136 a 138. (5) Cambia un comportamento in navigazione libera: col fiocco cazzato **non ci si potrebbe più fermare nell'angolo morto** (la barca passa da 21,6° a 42,9° dal vento, come se il fiocco non ci fosse).
  - Un modello più semplice, senza memoria del lato, era stato provato per primo ed è peggio di non fare niente: resiste nella prima metà della virata e le riuscite scendono da 75 a 69 su 84.
- **Tappa C, quarto compito — la barca a due non è modellata: sovrainvelamento dichiarato.** Deciso il 4 ottobre 2026 di **non** cambiare massa e coppia raddrizzante del prototipo. Il confronto proposto (quattro configurazioni, da 135 a 250 kg) **non è stato eseguito**: le ragioni si vedono già dai numeri che abbiamo, e due delle tre non riguardano la stabilità. Proposta completa e criteri in `sperimentale/PROPOSTA-C4.md`.
  - **Il problema.** Il prototipo ha lo scafo e il timoniere del gioco (135 kg in tutto, un velista da 75 kg) con il 37% di vela in più: una raffica da 20 nodi fa scuffiare e a 15 nodi la virata non riesce.
  - **Primo motivo: senza trapezio la barca a due sarebbe meno stabile di questa.** Conto aritmetico sulle costanti attuali (`sailorMass·g·hikeArm·cos φ + formK·sin 2φ/2`): la coppia raddrizzante del prototipo vale **83,7 kgf·m** al massimo, che cade a 22,6° di sbandamento. La fonte (F4) dà a una deriva a due **circa 60 kgf·m senza trapezio** e **circa 220 con il trapezio**, con il massimo a circa 25°. Quindi il nostro timoniere singolo, sporto a 1 m, è già **più** stabile di due persone sedute in banda; l'unica configurazione che risolve davvero il sovrainvelamento è quella **col trapezio**, che per il livello 3 sarebbe una **seconda novità principale** (vedi `archivio/VISIONE-LIVELLI-E-CARRIERA.md`: una per livello) e un meccanismo nuovo, non una taratura. Nota buona: la **forma** della nostra curva è già coerente con la fonte (massimo a 22,6° contro circa 25°); è solo il valore che differisce.
  - **Secondo motivo: nel motore la massa non entra nella resistenza dello scafo.** La resistenza è `4u + 12u² + 0,9u⁴`, senza dislocamento: la massa agisce solo sull'accelerazione. A regime una barca da 250 kg andrebbe come una da 135, e anzi **più veloce**, perché sbanda meno e le vele prendono più vento (`cos φ`) e lo scafo frena meno (`heelDrag`). Una barca più pesante che va più forte è sbagliata; per ritarare `hullK2` e `hullK4` **non c'è fonte** (polari pubbliche di derive non risultano, F10 non è stata letta).
  - **Terzo motivo: il peso dell'equipaggio dovrebbe diventare un'azione del prodiere**, non l'automatismo da 0,9 s che c'è oggi. È il contenuto della lezione 2.5 «Raffiche in due»: tocca motore e pannello, non quattro costanti.
  - **Conseguenza.** La barca a due non si approssima cambiando costanti: si costruisce in una volta — massa, resistenza dello scafo, peso dell'equipaggio come comando, trapezio e pannello — quando ci sarà una fonte per la resistenza. Fino a lì il prototipo resta sovrainvelato, e il livello 3 va giocato con vento da leggero a medio.
  - **Il timone del motore non è coerente con la fonte, e non è stato cambiato.** Conto a 6 nodi, gli stessi della fonte: la resistenza totale dello scafo del motore vale **21,2 kgf** contro i **19 kgf** della fonte (vicina); la resistenza del timone a 15° vale **2,9 kgf** contro i **12 kgf** della fonte, e il motore arriva a **10,9 kgf** solo vicino a **30°**. Quindi il prezzo è dell'ordine di grandezza giusto, ma all'angolo sbagliato. Quello che non si compensa: **nella pala del motore non c'è stallo.** La velocità di rotazione cresce con il seno dell'angolo fino a 30°, così portare la barra da 15° a 30° fa girare **1,93 volte più in fretta**, e barra a fondo è **sempre** la scelta migliore per girare. Nella realtà oltre circa 15° la pala stalla, si perde autorità e resta solo la resistenza: è una cosa che si insegna e che nel gioco oggi non si sente. Resta una calibrazione futura, con due avvertenze: toccare il timone cambia **tutte** le virate e tutti i tempi delle prove e delle fasce (è una modifica al gioco, non al prototipo), e la via più piccola non è abbassare `maxRudder` ma far **calare** la velocità di rotazione oltre i 15°, così la barra a fondo resta possibile e diventa un errore.
- **La lettura del fiocco non ha memoria.** Il messaggio del pannello dipende solo dal fatto che esista una posizione della scotta con i filetti dritti (`jibRange`), qualunque sia la causa che la toglie: randa che copre oppure scotta già al massimo. Esiste da 31° a **107°** di vento apparente, ed è stretta (meno di 10°) da 98° in su. **Dalla tappa C i filetti del fiocco sbattono per copertura esattamente dove quella posizione non esiste più, cioè da 108°**: `jibShadedAt` non ha più una soglia propria (era metà della pressione perdibile, 111°, e con la rampa stretta sarebbe scesa a 101°, facendo dire «sbatte» dove il pannello dice «Fiocco regolato»). Strumento e messaggio non possono più contraddirsi. Una prima versione usava un'isteresi di 4°, ed è stata tolta: metteva una banda di incertezza proprio sul punto di lavoro del gran lasco, e la lettura finiva per dipendere da come ci si era arrivati.
- **Dove il fiocco non si regola il pannello lo dice**, invece di dare un consiglio inutile: «qui non si regola (coperto dalla randa o scotta al massimo); nella realtà si porta dal lato opposto: non ancora nel gioco». La manovra a farfalla **non è modellata**.
- **Nelle lezioni il prototipo naviga con la sola randa.** I testi delle lezioni parlano di «la vela», e il pannello delle lezioni ha margine zero a 1360×650. Verificato che una lezione guidata con gli stessi comandi dà lo stesso identico stato finale del gioco.
- **Non c'è**, per ora, l'effetto opposto: l'upwash della randa sul fiocco (la randa induce un flusso ascendente che fa rendere di più il fiocco di bolina) e il downwash del fiocco sulla randa. Attenzione: la spiegazione corretta è l'upwash, **non** l'accelerazione «Venturi» dell'aria nella fessura, che le fonti indicano come sbagliata. Di conseguenza il fiocco **non migliora la bolina**: la velocità utile controvento resta migliore a 50° invece dei 48° della barca a una vela.
- **La barca del prototipo è sovrainvelata:** stessa deriva del gioco, stesso timoniere da 75 kg, il 37% di vela in più. Una raffica da 10 a 20 nodi senza reagire fa scuffiare, dove con la sola randa si fermava a 55°. **Nessuna di queste misure calibra la futura barca a due.**

## Semplificazioni dichiarate

- Planata solo nella resistenza (dalla 1.0.6): oltre i 6,5 nodi l'area di resistenza misurata in vasca cala, come in una barca che comincia a planare; sopra i 9 nodi resta costante (nessuna misura). Non ci sono assetto, onde né cambio di comportamento.
- Resistenza indotta (dalla 1.0.11) con `TE` costante: non cala sbandando e non cambia col numero di Froude, quindi con la barca sbandata è un po' sottostimata; a bassa velocità è smorzata (u² + 0,4) come lo scarroccio. Manca la parte dovuta al timone girato (dRi, 2-3,5% in F17). Di bolina con vento forte la barca va ancora un poco troppo forte (+7% su Day con 15 nodi): il gioco sventa solo lascando, non svergolando.
- La deriva resta sempre tutta giù, anche in poppa.
- Una sola vela, niente fiocco.
- Timoniere automatico: nella realtà gestire il peso è una parte importante della conduzione.
- Niente onde né corrente (salvo i piccoli disturbi di rotta nell'esercizio della lezione 2). **Dalla 1.0.23 la barca balla su un'onda corta solo disegnata** (`archivio/PROPOSTA-MOTO-SUL-MARE.md`): rollio e beccheggio del disegno secondo da dove arrivano le onde (sottovento, come le increspature), con ampiezza e periodo **ipotesi nostre senza fonte** (5° di rollio con 15 nodi, periodo 1,5-2,5 s). Il motore non la vede: velocità, rotta, sbandamento vero e scuffia non cambiano.
- Raddrizzamento con un pulsante, in 3 secondi.
- Raffiche come chiazze che viaggiano col vento, senza la struttura reale del vento sull'acqua.
- Il fiocco non va mai a collo: in virata conta solo per la resistenza della vela che sbatte (tappa C, terzo compito).
- **Livello 1: la barca gira più stretta e risponde alla barra più in fretta di una deriva vera, per scelta didattica** (dichiarato il 17 ottobre 2026). Curvatura media in virata 0,45-0,46 rad/m contro 0,11-0,23 delle virate misurate di un 470 (F4); la rotazione insegue la barra in circa 0,25 s; la pala non stalla mai, quindi sbattere la barra dà la virata più rapida e senza costi, mentre in F4 fa perdere più velocità. L'1b (dalla 1.0.24) ha un timone più realistico, che però non raggiunge ancora l'obiettivo di insegnare ad accompagnare la barra (`archivio/PROPOSTA-STALLO-TIMONE.md` §8).
- **Salti di vento uguali in tutto il campo** (1b, dalla 1.0.28): nella realtà arrivano con le raffiche e si vedono sull'acqua; periodi accorciati rispetto alle fonti per la bolina del gioco.
- **Nell'1b: sotto 1 nodo circa (`RUD2.uMin`, 0,5 m/s) e all'indietro la pala non stalla** (dichiarato il 17 ottobre 2026, osservazione 57): lì vale il timone del livello 1, e la barra in più (Maiusc) aiuta sempre un poco (uscita dall'angolo morto circa il 10% più rapida, virata lenta sempre più rapida). Nella realtà a quelle velocità la pala stalla facilmente, ma le forze sono piccole; per la pala che va all'indietro nessuna fonte con numeri. Lasciato così per decisione di Ale; da riprendere se giocando sembra troppo facile.
- **Il momento delle vele esiste solo col boma spinto** (1b, dalla 1.0.26): in navigazione normale la vela non fa girare la barca. Con il boma spinto il timoniere non si sporge dall'altra parte quando la barca sbanda verso il vento.
- Nessuna tendenza orziera nella navigazione normale (c'è solo nell'esercizio di rotta): né dalla randa, né dal fiocco, né dallo sbandamento. Vale anche per il prototipo del fiocco (tappa C, secondo compito). **Limite dichiarato per i livelli 1 e 2 (Ale, 19 ottobre 2026); si riprende al livello 3.** **Cambiato il 23 ottobre 2026: entra nella barca dell'1b prima del congelamento** (`archivio/VISIONE-LIVELLI-E-CARRIERA.md`, F38); l'1a resta senza. **Fatto nella 1.0.46** (`archivio/PROPOSTA-ORZIERA-1B.md`): momento `spinta · zCE · sin(sbandamento)` / `Izz` (F4 eq. 6), nullo a barca dritta; lo scafo sbandato che orza da solo resta fuori (F4 senza numeri). `zCE` 2,0 m è probabilmente basso: Day 2017 e l'inferitura danno circa 2,5-2,8 m sull'acqua (boma non trovato).

- **Col poco vento la bolina è più lenta del vero** (voce 81, limite noto, Ale, 25 novembre 2026; motore invariato): con 3-9 nodi dal 10 al 16% sotto Day, Binns e F109, con 12 nodi giusta, con 15 nodi +6%; la virata con 3,2 nodi perde 1,74 m invece di 0,67. Causa probabile: la rampa della vela fra 22° e 29° di vento apparente (`luffA0`, senza fonte) taglia la portanza, e la vela frena forse troppo (fonti non concordi). Il braccio sbandante vero è circa 3,0 m (F121), 2,0 nel gioco: più lungo, la barca non vira più bene a 16 nodi. Correzioni provate e scartate: braccio, svergolamento, rampa, rampa con vela e braccio (`PROPOSTA-VELA-E-RAMPA-81.md`).

- **Niente virata rollata** (voce 73, 22-23 novembre 2026): tre prove in `sperimentale/virata-rollata-73/`, non adottate (`PROPOSTA-BARCA-73.md`). Con poco vento la virata del gioco perde circa 1 m più di quella misurata (F109: 0,67 m con 3,2 nodi, gioco 1,7 m con la prua girata come nella misura); col vento medio è vicina al vero (F109 4,4 m, gioco 3,4). F109 conferma anche la bolina lenta con poco vento: a 45° con 3,2 nodi 0,88 m/s contro 1,05.

- **Cono d'ombra delle vele (dalla 1.2.25, solo nel torneo; `PROPOSTA-CONO-D-OMBRA.md`, F75).** Non è nel motore: è il vento che `js/regate.js` passa a `step`. Solo meno vento, lungo il vento apparente di chi copre girato di 5° verso poppa: 54% / 38% / 29% in meno a 0,5 / 1 / 2 altezze d'albero, zero a 10 lunghezze, zero a una lunghezza di lato. **Ipotesi nostre:** altezza d'albero 5,5 m; da spinta a vento con la radice; la retta fra 2 altezze d'albero e 10 lunghezze; 5° anche al lasco; ombra piena da 10° d'incidenza della vela; fra più barche vale la più forte; le misure di yacht grandi usate su una deriva. **Mancano:** il vento girato nella scia (circa 4° di scarso), la zona favorevole sottovento e avanti (+20% di spinta), il rifiuto sulla barca sopravento.

## Da tenere presente

- **Unità:** `S.r` in gradi/s, `S.heelRate` in **radianti/s**. Ogni impulso di sbandamento va convertito con `D2R`.
- Angolo morto: nel gioco il cerchio delle andature lo disegna fino a 40° per lato, i testi citano la convenzione didattica di 45°, il motore lo fa sentire sotto circa 26-32° (dalla 1.0.11; prima fra 33° e 40°). Se si cambia, vanno allineati motore, cerchio, lezioni 1-3 e 5, glossario e avversari.
- **Soglia unica dell'angolo morto: 40° (decisione della 0.20.2, dopo la terza registrazione di Ale).** Rosa, voce «Andatura», registro degli errori (`IRONS_A = 40`), suggerimento «all'indietro» e regola d'uscita del passo 5.4 usano tutti 40°. Il suggerimento e il 5.4 prima usavano 45°. È stata scartata la soglia unica a 45°, perché il motore naviga fra 40° e 44°. Velocità di equilibrio con la scotta migliore, stesso metodo di `polare.js`:

  | Vento | 40° | 42° | 44° | 46° | Miglior guadagno controvento |
  |---|---|---|---|---|---|
  | 6 nodi | 1,34 | 1,61 | 1,88 | 2,15 | a 49° |
  | 10 nodi | 2,32 | 2,77 | 3,21 | 3,63 | a 48° |
  | 15 nodi | 3,53 | 4,16 | 4,74 | 5,12 | a 46° |

  Con 45° la rosa avrebbe detto «angolo morto» con la barca a 4 nodi.

  **Costo della soglia a 40° per il suggerimento: misura sul solo motore, senza raffiche.** Le partenze sono 1.404: prua da 0° a 38° ogni 2°, due mure, da 0 a −2 nodi, vento di 6, 10 e 14 nodi, scotta 100 e 50. Il pilota spinge la barra verso il boma finché la barca arretra sotto la soglia, poi la centra e cazza (0,27 al secondo, fino a 0,3). L'uscita conta con la prua ad almeno 40° e la barca che va avanti per 3 s. La ricaduta conta se la barca torna ad arretrare entro 30 s.

  | Cambio di testo a | Uscite | Ricadute | Tempo d'uscita: mediana | Tempo d'uscita: massimo |
  |---|---|---|---|---|
  | 45° | 1.404 su 1.404 | 0 | 8,0 s | 13,7 s |
  | 42° | 1.404 su 1.404 | 0 | 8,4 s | 14,2 s |
  | 40° | 1.404 su 1.404 | 0 | 8,9 s | 15,4 s |

  Con 40° si esce circa 1 s più tardi, senza fallimenti. Il suggerimento ha un'isteresi di 3°: dal secondo testo si torna al primo solo sotto 37°. Il motore (`step()`, compresa la riga che fa poggiare da sola la barca lenta sotto 36° di vento apparente) non cambia.

## Stato finale del prototipo del fiocco

Riassunto in parole semplici, al 4 ottobre 2026, con le tappe A, B e C chiuse. Il prototipo vive in `sperimentale/fiocco.html` e **non è il gioco**: `index.html` non è stato toccato.

### Cosa fa

- **Il fiocco è una seconda vela vera**, con la sua scotta (tasti Q ed E), i suoi filetti e il suo disegno. Spinge e sbanda insieme alla randa, e sbanda un po' meno di lei perché è più bassa.
- **Alle andature larghe la randa gli toglie il vento.** Fino a 95° di vento apparente il fiocco lavora pieno; fra 95° e 107° perde pressione; da 107° non spinge più del tutto.
- **Il pannello dice cosa fare, e dove non c'è niente da fare lo ammette.** Se esiste una posizione della scotta con i filetti dritti, il pannello dice se cazzare o lascare; se è una posizione stretta, lo dice; se non esiste (oltre 107° apparenti, o nell'angolo morto) dice che lì il fiocco non si regola, invece di dare un consiglio inutile. Strumento e messaggio non possono contraddirsi: la forza del fiocco si annulla esattamente dove il pannello dice che non si regola.
- **La barca senza fiocco è rimasta quella del gioco**, verificato carattere per carattere a ogni tappa.

### Cosa non fa, e perché

| Cosa manca | Perché | Dove sta il dubbio |
| --- | --- | --- |
| **Il momento di imbardata dovuto alle vele** (randa cazzata che fa orzare, fiocco cazzato che fa poggiare, barca sbandata che orza da sola) | Il motore gira solo col timone. Modellare il **solo** fiocco dà una barca sempre poggiera, il contrario di quello che dice la fonte, e ingiocabile: circa 3 °/s di scarto con la barra al centro. Il momento riguarda tutta la barca e non si aggiunge a metà | Tappa C, secondo compito. Fonte F4, una sola barca: le due affermazioni su cui si regge la decisione sono in `CONTENUTI-DA-VERIFICARE.md`, da verificare su altre fonti |
| **Il fiocco a collo in virata** | In un motore cinematico sarebbe una taratura: due costanti senza fonte e il verso scritto nel codice, quindi «col fiocco cazzato si vira meglio» sarebbe vero per costruzione. Il meccanismo sostituisce l'equipaggio e andrebbe rifatto col prodiere. Guadagno misurato modesto: da 75 a 78 virate riuscite su 84 | Tappa C, terzo compito. Nessuna fonte dice quanto spinge un fiocco a collo, né in gradi al secondo né in newton |
| **Il fiocco a farfalla** (dal lato opposto alla randa, in poppa) | È la manovra vera per far lavorare il fiocco in poppa, spesso con un'asta. Non modellata: il pannello lo dice a chi gioca | Da modellare più avanti. Da verificare da quale andatura serve e se sulle derive a due si usa l'asta |
| **La massa e il peso dell'equipaggio di una barca a due** | Senza trapezio la barca a due sarebbe **meno** stabile di questa (circa 60 kgf·m contro i nostri 83,7), e col trapezio sarebbe una seconda novità per il livello 3. Inoltre nel motore la massa non entra nella resistenza dello scafo, quindi una barca più pesante andrebbe più veloce, e per ritarare la resistenza non c'è fonte | Tappa C, quarto compito. **Il prototipo resta sovrainvelato:** una raffica da 20 nodi fa scuffiare, a 15 nodi la virata non riesce. Il livello 3 va giocato con vento da leggero a medio |
| **Il peso dell'equipaggio come comando** | Oggi il timoniere si sporge da solo con 0,9 s di ritardo. Nella realtà gestire il peso è una parte importante della conduzione, ed è il contenuto della lezione 2.5 | Tocca motore e pannello, non le costanti: si farà con la barca a due |
| **L'upwash della randa sul fiocco** (il flusso ascendente che fa rendere di più il fiocco di bolina) | Non modellato. Di conseguenza il fiocco non migliora la bolina: l'ottimo resta a 50° invece dei 48° della barca a una vela | Fonte F5. Attenzione: la spiegazione corretta è l'upwash, **non** l'accelerazione «Venturi» nella fessura, che le fonti dicono sbagliata |
| **Lo stallo del timone** | La pala del motore non stalla mai: barra a fondo (30°) fa girare 1,93 volte più in fretta che a 15°, ed è sempre la scelta migliore. La fonte mette lo stallo oltre circa 15° | Una fonte, una barca. Cambiarlo tocca tutte le virate e tutti i tempi del gioco: non è una modifica al prototipo |
| **La planata** | Dalla 1.0.6 c'è solo nella resistenza (tabella della vasca fino a 9 nodi, poi costante); niente assetto né onde | Fonti F4, F16, F17. Il resto sta al livello 3 |
| **La resistenza indotta** | Non c'è: la spinta laterale non frena | F17 (§3.4, fig. 11). Compito successivo alla resistenza dello scafo |
