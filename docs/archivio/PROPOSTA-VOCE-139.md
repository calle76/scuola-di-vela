# Voce 139: il banco della giuria coi casi ufficiali

*4 dicembre 2026 (Opus). Via di Ale alla fase 1 e alla 139 («procedi in autonomia»). È uno strumento di misura: non tocca `index.html` né `js/`, quindi le due fermate diventano «criteri scritti qui prima di misurare» e «misura riportata». Fonte: F177, World Sailing, The Case Book 2025-2028 (copia in `fonti-pdf/regole/`); mappa dei casi in `CASE-BOOK-MAPPA.md`. I casi si riassumono con parole nostre, il testo del libro non si copia.*

## Cosa fa

`tests/banco_casi.py` mette in acqua, in una regata di Deriva (regole 15, 16 e 18 accese), le barche di un caso ufficiale e **le guida su rotte fisse**: prua, velocità e manovre (orzate, poggiate, virate, strambate) scritte per ogni barca, istante per istante; la guida dei rivali non decide niente. Così la scena è uguale in ogni prova e quello che si misura è **solo la giuria**: a ogni contatto chi prende la colpa e per quale regola, e ogni 0,1 s chi deve cedere secondo il gioco (la stessa funzione del semaforo, `chiCede1516`).

Ogni scena porta scritto, prima di misurare:
- **il caso** e il suo esito ufficiale, in breve;
- **cosa deve uscire**: colpa a quale barca e con quali regole al contatto, oppure «nessun contatto»; per alcune scene anche le **fasi** (finestre di tempo in cui deve cedere una barca precisa, per esempio «dopo che S ha passato la prua al vento cede S, regola 13»);
- **le lacune già note**: quando sappiamo già leggendo che il gioco non può dare l'esito ufficiale (giudica solo i contatti, non ha i danni, la 43.1(a) vale solo sulla 16), lo si scrive prima.

Quando il caso non ha contatto ci sono due scene: quella **fedele** (nessun contatto: il gioco non penalizza nessuno, e se il caso penalizza qualcuno è la lacuna «solo contatti», caso 88) e, dove ha senso, quella **col contatto** (la barca che nel caso scansava all'ultimo va dritta), che misura la colpa che il gioco darebbe.

## Il modello più semplice

- Posizioni e rotte lette dai disegni dei casi a occhio, in lunghezze di barca (la nostra, 4,2 m, anche quando il caso parla di barche più grandi), prue rispetto al vento (10 nodi da nord, senza salti), velocità della nostra barca: bolina 2,3 m/s, lasco 3,1, poppa 2,3 (le stesse del banco delle precedenze). **Ipotesi nostre:** velocità di rotazione 20°/s nelle virate e strambate, 10°/s nelle orzate e poggiate se il caso non dice altro.
- Le scene prima del via (casi 13, 51, 53) si corrono a regata partita: le regole 11, 15 e 16 nel gioco non cambiano prima dello sparo (dichiarato).
- Le scene lontano dalle boe (la 18 è la seconda parte).
- **Varianti:** ogni scena si corre 8 volte con piccoli scostamenti sorteggiati da un seme fisso (posizioni ±0,25 m, prue ±1°, velocità ±3%, istanti delle manovre ±0,3 s) e ognuna anche **specchiata** (destra e sinistra scambiate: le mure si scambiano, la colpa deve passare alla barca specchiata): 16 prove per scena. Dove il disegno lascia un dubbio vero (per esempio quanti secondi passano fra l'orzata e il contatto) la scena lo dichiara e lo sorteggia dentro una fascia.

## Criteri (soglie nostre, scritte prima di misurare)

1. **La prova vale** solo se è successo quello che la scena chiede: contatto fra le due barche indicate (dopo il primo secondo), oppure nessun contatto. È un fatto geometrico, le barche sono guidate su rotte fisse: non dipende dalla giuria. Una scena con meno di 14 prove valide su 16 si rifà (dichiarandolo), non si giudica.
2. **Esito per scena**, sulle prove valide: **concorda** se la colpa va alla barca giusta in almeno 7 prove su 8; **non concorda** se ci va al massimo in 1 su 8; **instabile** in mezzo (la giuria cambia idea per scostamenti piccoli: da guardare). La regola si conta a parte (giusta se è fra quelle accettate dalla scena).
3. **Fasi:** concordano se nella finestra chi cede è quello giusto in almeno 9 campioni su 10.
4. **Il banco vede** (prova dello strumento, criteri scritti ora):
   - (V1) le **lacune già note** escono come «non concorda»: caso 30 (la 43.1(a) fuori dalla 16: il gioco dà la colpa ad A per la 10, il caso a B per la 12) e la scena col contatto del caso 51 (chi è spinto da un'altra prende la colpa per la 11);
   - (V2) le scene fedeli senza contatto non hanno contatti (nessuna penalità) in tutte le prove valide;
   - (V3) con i **mutanti** della voce 115 su una copia del gioco: `m01` (regola 10 rovesciata) fa passare a «non concorda» tutte le scene la cui colpa attesa è per la 10 (almeno 4); `m02` (regola 16 spenta) cambia l'esito di almeno una scena con la 16 attesa. Se il banco non vede questi errori finti, non guarda bene.
5. **Niente soglia sul gioco.** Il banco non promuove né boccia la giuria: dice quanti casi concordano, quali no e perché. Le scene che non concordano diventano materiale per la 138 e la 140 (giuria che riesamina), con le due fermate loro.

## Dopo

- **Parte 2:** i casi della regola 18 (2, 9, 12, 15, 25, 59, 63, 75, 81, 95, 114, 118) con la boa.
- Se concorda, il banco entra fra i collaudi come **non-regressione della giuria** (un comando, esito salvato per versione), e ogni proposta che tocca la giuria lo rilancia.

## Rischi

- I disegni si leggono a occhio: una scena può non essere il caso. Per questo ogni scena dichiara i suoi numeri e le varianti mostrano se l'esito dipende da un dettaglio.
- Le barche guidate a rotta fissa non sono barche vere (niente scarroccio, niente perdita di velocità in virata se non scritta): misurano la giuria, non la guida.
- `chiCede1516` chiamata ogni 0,1 s per le fasi tiene viva la regola 16 come fa il semaforo del giocatore (`R.r16`): è lo stesso effetto che c'è in ogni regata.

## Esito (4 dicembre 2026, Opus)

**Fatto:** `tests/banco_casi.py` (strumento), `tests/banco_casi_scene.py` (31 scene da 24 casi, più `c158`: la regata di Ale dell'oss. 158, aggiunta dopo per la 138), `tests/banco_casi_leggi.py` (lettore), `tests/collaudo_casi.py` con `tests/casi_rif.json` (non-regressione, in `lancia_tutti.sh` fra i lunghi). Uscite in `sperimentale/voce-139/` (`giro3.txt` Chromium, `giro3-firefox.txt`, mutanti). Parte 1 (regole 10-16 e 43: 27 scene) e parte 2 alla boa di bolina (casi 9, 15, 81, 93: 4 scene). I casi della boa di poppa (2, 12, 25, 59, 63, 75) restano: il bastone del gioco ha solo la boa di bolina, servono le scene sul triangolo.

**Correzione dello strumento dopo il primo giro (dichiarata):** lo specchio (destra e sinistra scambiate) scambia le mure, e con loro chi ha la precedenza per la 10: non è una simmetria del regolamento. Nel primo giro (`giro1.txt`) le prove specchiate delle scene a mure diverse davano, giustamente, la colpa all'altra barca. Ora lo specchio si usa solo nelle scene a mure uguali; nelle altre le 16 prove sono 16 varianti. Altre scene rifatte prima del giro finale perché non succedevano (criterio 1): casi 7, 13, 23, 53, 99 (geometria, non giuria).

**Misura (Chromium e Firefox identici, 31 scene × 16 prove, nessun errore di pagina):**

| Esito | Scene |
| --- | --- |
| **concorda (21)** | 87, 123, 26, 99, 50 col contatto, 88 col contatto, 7, 14, 24 (due), 53 (due), 93, 27, 6 (fasi), 17 (fasi), 92, 23, 9, 81, 15 |
| **NON concorda (5 + c158)** | **13**: A orza fino alla bolina ~5 s prima del contatto; il caso dice che dava spazio a B (colpa a B, 11), il gioco dà la 16 ad A in 14 prove su 16. **30**: A stramba perché B le copre il vento e subito si urtano; caso: colpa a B (12), A esonerata (43.1(a)); gioco: A per la 10 in 16 su 16. **51**: MW spinta da W tocca ML; caso: nessuna delle due in colpa; gioco: MW per la 11 in 16 su 16. **23b**: PL al giardinetto rovescio; per il regolamento le mure le dà il boma (mure a sinistra), per il gioco la prua (mure a dritta): colpa a S per la 11 in 15 su 15. **93 alla boa**: W ha virato nella zona e lascia spazio; L ci entra e orza subito; caso: colpa a L (15 e 16); gioco: W per la 18 in 15 su 16, perché col debito della 18 aperto non si guarda se l'altra naviga dentro lo spazio. **c158** (regata di Ale, oss. 158): colpa ad Ale (13 in 11, 16 in 4 su 15); lettura nostra coi casi 30 e 50: alla Rossa |
| **NON concorda, solo contatti (3)** | 50, 88, 46 senza contatto: il caso penalizza chi non si è tenuto lontano anche senza urto, il gioco giudica solo i contatti (semplificazione nota, da dichiarare nelle lezioni) |
| **instabile (2)** | **46 col contatto**: L orza 25° in 5 s verso W; caso: colpa a W (11); gioco: L per la 16 in 12 su 16. **105**: S orza piano in poppa verso P; caso: colpa a P (10); gioco: S per la 16 in 5 su 16 (quando l'orzata è più rapida di circa 4°/s) |

**Cosa ne viene (materiale per la 138 e la 140, nessuna correzione qui):**
1. **La 16 del gioco è più severa del regolamento** (13, 46, 105): oggi basta girare di 10° verso l'altra negli ultimi 5,2 s perché la colpa sia di chi ha la precedenza; per il regolamento conta se l'altra aveva spazio per tenersi lontana reagendo subito. Due casi danno numeri: nel 25 un'orzata di circa 30° in due lunghezze lascia spazio, nel 75 una di 45° in tre lunghezze. Con il mutante `m02` (16 spenta) 13, 46 e 105 diventano «concorda» e il 92 (dove la 16 è giusta) «non concorda»: la 16 serve, va resa meno severa, non tolta. È il cuore della **140** (giuria che riesamina: «l'altra poteva tenersi lontana?»).
2. **La 43.1(a) vale solo sulla 16** (30, 51): la **138** la estende alla 13; il banco dice che serve anche per la 10 e la 11 (chi è costretta da un'altra).
3. **La 18 col debito aperto** (93 alla boa): manca il «navigava dentro lo spazio?» della 43.1(b).
4. **Mure dal boma** (23b): solo in poppa al giardinetto rovescio; piccolo, da valutare con la 140.
5. **Solo contatti** (50, 88, 46) e **danni** (123, 26): semplificazioni da dichiarare, voce 125 per i danni.

**Controlli dello strumento:**
- V1 lacune note: 30 e 51 escono «NON concorda». **OK.**
- V2 scene fedeli senza contatti: in 1 prova su 16 della scena 88 c'è un contatto (le varianti la avvicinano). **Non passa com'era scritto («in tutte le prove»)**; la scena vale lo stesso (15 prove valide, criterio 1). Detto meglio dopo averlo visto: V2 controlla la scena, non la giuria, perché una prova con contatto non vale.
- V3 mutanti (copie del gioco con `RADICE`): `m01` (10 rovesciata) cambia la colpa in **6** delle 8 scene della 10 (soglia «almeno 4» passata, «tutte» no): nelle scene 99 e 88 col contatto la colpa resta giusta ma per la 16, perché con la 10 rovesciata la barca che orza diventa quella con la precedenza. Con la regola tutte e 8 cambiano, e `collaudo_casi` le vede tutte e 8. `m02` (16 spenta) cambia la 92. **OK.** `m03` (43.1(a) spenta): 46 col contatto e 105 passano a «non concorda» (la 43.1(a) del gioco oggi ne salva una parte).

## 139b: boa di poppa (4 dicembre 2026, Opus)

Fatto come nella riga di `DA-FARE.md`, senza proposta a parte (solo strumento, il gioco non cambia). Boa di poppa nel banco (`rif="boa2"`). Scene 75, 2, 59 (col contatto aggiunto): **concordano** tutte (16, 16, 15 prove su 16/16/15). Il caso 25 non entra (tocca il boma: con i soli scafi il contatto non arriva mai nella fase del caso; tre stesure, alla terza avevo visto i verdetti della seconda e mi sono fermato), il 12 non è ricostruibile senza il disegno, il 63 non ha contatto. Restano da fare i casi 95, 114, 118, 146, 147, 149 (boa di bolina e partenza): voce nuova se servono.

## 139c: partenza e tre barche (4 dicembre 2026, Opus)

Barca giuria nel banco (`rif="cb"`). **146** instabile (3/16 a L, 13/16 a W 11): la prova dello spazio della 140 A non tiene conto della barca giuria (né di altri ostacoli) quando decide se chi doveva tenersi lontano aveva spazio. **147** non concorda (0/16, PB 10 in tutte): contatto 1,6 s dopo l'orzata di S (reazione 1,5 s); da capire se la scena lascia davvero a PB la poggiata (il caso parla solo di virare o tenere la rotta) o se la giuria non vede l'orzata dopo la poggiata. Due stesure per scena, poi fermo (lezione della 139b). Non entrati: 95, 114 (regola 31 solo per il giocatore), 118 (nessun contatto), 149 (i rivali non fanno giri). Le due lacune vanno nella voce 144.
