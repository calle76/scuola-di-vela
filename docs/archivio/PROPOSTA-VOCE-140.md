# Proposta: la giuria che riesamina (voce 140)

*Fermata 1, 4 dicembre 2026 (Opus, in autonomia dopo la 139). Domanda di Ale (1° dic): «una giuria più intelligente, che verifichi con più calma prendendo dalla registrazione». Nessun codice nel gioco finché non c'è il via. Il metro è il banco dei casi ufficiali (voce 139, `PROPOSTA-VOCE-139.md` «Esito»; `tests/collaudo_casi.py`).*

## 1. Cosa ha trovato il banco

Su 32 scene, la giuria del gioco sbaglia per **tre motivi** che si possono correggere (gli altri sono semplificazioni dichiarate: solo contatti, niente danni, mure dalla prua):

| Motivo | Scene | Oggi | Caso ufficiale |
| --- | --- | --- | --- |
| **A. La 16 è più severa del regolamento** | 13, 46 col contatto, 105 | basta che chi ha la precedenza giri di 10° verso l'altra negli ultimi 5,2 s: colpa sua | conta se l'altra **aveva spazio per tenersi lontana reagendo subito, in modo marinaresco** (16.1 e definizione di «spazio»; casi 24, 25, 75, 105). Nel 25 un'orzata di circa 30° in due lunghezze lascia spazio, nel 75 una di 45° in tre |
| **B. La 18 col debito aperto non guarda come naviga chi ha diritto allo spazio** | 93 alla boa | col debito aperto la colpa è sempre di chi deve lo spazio | chi ha diritto allo spazio è esonerato solo se navigava **dentro** quello spazio (43.1(b)); se orza addosso all'altra fuori dallo spazio che le serve, la colpa è sua (15, 16) |
| **C. Chi è spinta da una terza barca** | 51 col contatto | chi tocca prende la colpa per la 11 | è esonerata (43.1(a)) se è stata costretta dall'infrazione di un'altra |

La 138 (43.1(a) per chi cambia mure costretto: casi 30 e oss. 158) è a parte e viene prima.

## 2. Il modello più semplice plausibile

**Parte A, «la prova dello spazio» (la più importante).** Al contatto, se la giuria di oggi darebbe la **16** a chi ha la precedenza (H), si riesamina: si rifà al calcolatore l'ultimo tratto **con l'altra barca (K) che reagisce come una barca condotta bene**:
- da quando H ha cominciato a cambiare rotta (il primo istante, negli ultimi T15 s, in cui la sua prua si è mossa verso K), K aspetta **T_REAZ** secondi e poi gira **via da H** (orza o poggia, dalla parte che allontana) a **W_MAN** gradi al secondo, fino a **G_MAX** gradi, alla sua velocità;
- H fa quello che ha fatto davvero (prue e posizioni registrate);
- se in questa prova gli scafi restano sempre ad almeno **MARGINE_14** (1 m, già nel gioco), K **aveva spazio**: la colpa è sua, con la regola di base (10, 11 o 12). Se no, H non le ha dato spazio: colpa ad H per la 16, come oggi.

Serve una cosa sola che il gioco non tiene: le **posizioni** degli ultimi T15 + 1 s per ogni barca (oggi tiene solo le prue, `storiaH`, ogni 0,25 s). Si aggiungono x e y agli stessi campioni.

**Parte B (18 e 43.1(b)).** Col debito della 18 aperto, se al contatto chi ha diritto allo spazio (D) ha girato verso chi lo deve negli ultimi T15 s di almeno G16 e **la prova dello spazio dice che l'altra non poteva evitarlo**, D navigava fuori dallo spazio che le serve per girare la boa: la colpa torna alle 15 e 16 (caso 93). Per sapere «lo spazio che le serve» si usa la rotta verso la boa (`boaDi`): girare verso l'altra **e** lontano dalla boa non è dentro lo spazio. Più incerta della A: si fa dopo, con le sue misure.

**Parte C (tre barche).** Al contatto fra K e Y, se K negli ultimi T15 s ha girato verso Y mentre una terza barca Z non si teneva lontana da K (scafi previsti sotto MARGINE_14, come nella 1.3.84), K è esonerata; la colpa va a… nessuno: la regola dice che Y ha la precedenza e K è esonerata. **Questa è una scelta di gioco da chiedere ad Ale:** un contatto senza penalità per nessuno (e magari una penalità a Z, che non ha toccato nessuno), oppure lasciare com'è. Si fa per ultima.

**«Riesamina» anche a vista (gusto di Ale, da scegliere):** il calcolo è istantaneo, ma si può mostrare come lo immaginava Ale: al contatto «Contatto: la giuria esamina…» e dopo 2 s il verdetto con la spiegazione («l'orzata della Rossa ti lasciava spazio: dovevi poggiare subito»). Oppure il verdetto subito come oggi.

## 3. Costanti nuove (ipotesi nostre, da dichiarare)

| Costante | Valore | Da dove |
| --- | --- | --- |
| T_REAZ | 1,0 s | ipotesi nostra: un timoniere attento (il regolamento dice «subito», caso 24); da variare 0,5-1,5 s nelle misure |
| W_MAN | 15°/s | ipotesi nostra, fra le correzioni di rotta (fino a 10°, G16) e le virate del banco (20°/s); i casi 25 e 75 (30° in due lunghezze, 45° in tre) danno meno di 10°/s per **chi orza**: chi scansa può girare più in fretta |
| G_MAX | 40° | ipotesi nostra: oltre si cambia andatura, non è più «scansarsi» |

Nessuna fonte dà questi numeri per una deriva (cercate: casi del Case Book, F15); si sceglieranno sui primi semi e si confermeranno su altri (regola dei semi), dichiarandolo.

## 4. Criteri (soglie nostre, scritte ora)

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Interruttore `V140` spento: impronte, `polare.js`, `raffiche_e_virate.js`, confronti al bit, `collaudo_casi` | identici |
| A1 | Banco dei casi, parte A accesa: 13, 46 col contatto e 105 | da «NON concorda»/«instabile» a **concorda** (almeno 7 prove su 8) |
| A2 | Banco dei casi: 92 (dove la 16 è giusta: chi ha la precedenza poggia sempre di più addosso all'altra) e 93 senza boa | restano **concorda** |
| A3 | Banco dei casi: le altre 26 scene | **identiche** (K2 di `collaudo_casi`, salvo quelle in A1) |
| A4 | Banco delle precedenze (famiglie F1-F5, G1-G3) e regate intere del giro «Misura» | contatti con la 16 prima e dopo, solo riportati; colpe cambiate guardate a mano su 20 a caso: ognuna deve avere l'altra barca che poteva scansarsi |
| A5 | Collaudi delle regole (`regole_15_16`, `431a`, `coach_regata`, `semaforo`) | verdi, o cambiati solo dove A4 dice perché |
| B1 | Banco dei casi: 93 alla boa | da «NON concorda» a **concorda**; 81, 15, 9 restano **concorda** |
| T1 | Lo strumento vede: in ogni scena di A1 la prova dello spazio è stata fatta (contatore) | almeno 1 per prova |

**Il semaforo e i rivali.** Il semaforo usa la stessa funzione: con la A accesa sarà giallo meno spesso. La guida dei rivali chiama la stessa funzione (`chiCede1516(b, o, true)`): **si decide prima se la prova dello spazio vale solo per la giuria al contatto** (consigliato: la guida resta com'è, si misura a parte con la 114) **o anche per semaforo e rivali**.

## 5. Rischi

- La prova dello spazio usa una barca ideale che scansa: con T_REAZ troppo corto la colpa va quasi sempre a chi cede, con T_REAZ troppo lungo quasi sempre a chi orza. Le misure su più valori servono a vedere quanto è sensibile.
- Più contatti con la colpa al giocatore che «non ha reagito»: è il regolamento, ma va spiegato bene nel messaggio (Coach e riga della penalità).
- Le scene del banco sono lette dai disegni a occhio: un «concorda» non dimostra che la giuria sia giusta in tutte le regate, dice che non contraddice i casi ufficiali.

## 6. Costo, ordine, cosa serve da Ale

Opus, costo medio: parte A una sessione (posizioni nella storia, prova dello spazio, interruttore, banco), più un giro «Misura» mirato; B e C dopo, ognuna con le sue misure. Ordine: 138 → 140 A → 140 B → 140 C.

**Da Ale:** (1) il via alla parte A; (2) gusto: verdetto subito o «la giuria esamina…» per 2 s; (3) per la C: un contatto può finire senza penalità per nessuno?

## Esito della parte A (4 dicembre 2026, Opus; via di Ale: «giuria che esamina 2 s, può anche esaminare per più tempo»)

**Il codice** (`js/regate.js`, sopra la 1.3.96; patch `sperimentale/voce-140/v140-esame.patch`): `provaSpazio(H, K)` come al §2, con le costanti del §3 (T_REAZ 1 s, W_MAN 15°/s, G_MAX 40°) più due nostre dichiarate ora: l'inizio del cambio di rotta di H è il primo campione della finestra con la prua a **2°** o più da quella d'inizio (`DH140`), e dopo il contatto H si prolunga dritta per **1 s** (`T_DOPO`). Interruttore `V140`, `__sv.v140(acceso, T_REAZ, W_MAN, G_MAX)`. Solo giuria e semaforo; la guida dei rivali no (scelta consigliata al §4, nessuna risposta diversa da Ale).

**La giuria che esamina** (`V140E`, `__sv.v140e`): nei contatti col giocatore compare «Contatto con …: la giuria esamina…», e dopo **2,5 s** (`T_GIURIA`, gusto di Ale: almeno 2) il verdetto («Verdetto: penalità a te, +15 s» o «penalità a …») con la riga del perché; penalità e giri arrivano col verdetto, e all'arrivo del giocatore si chiudono tutti gli esami aperti. Il perché dice anche, quando c'è, «l'altra barca ha cambiato rotta, ma ti lasciava lo spazio per scansarti reagendo subito (regola 16.1)» o «l'altra barca ha manovrato perché non ti tenevi lontano, ed è esonerata (regola 43.1(a))». Fra rivali niente attesa.

| Criterio | Esito |
| --- | --- |
| A1 casi 13, 46 col contatto, 105 | **tutti e tre «concorda»** (13: B 14 su 16, le altre 2 restano ad A per la 15; 46: W 16 su 16; 105: P 16 su 16) |
| A2 casi 92 e 93 | restano «concorda» (16 su 16) |
| A3 le altre scene identiche | **no, una cambia**: c158 (il caso di Ale) passa da «Rossa in 9 su 14» a «Rossa in 12 su 14», ancora «instabile»: le prove in cui Ale prendeva la 16 ora vanno alla Rossa. Cambio nella direzione giusta, ma non era fra quelli scritti |
| Sensibilità (non era un criterio) | con T_REAZ 0,5 o 1,5 s, W_MAN 10°/s, G_MAX 25° le sei scene di A1, A2 e c158 escono uguali (c158 11-12 su 14) |
| A4 regate intere (giro 47297115411, semi 5451-5600, 450 regate) | contatti 499 → 501; **con la 16 da 46 a 16**; 10 da 110 a 121, 11 da 118 a 136; colpa del pilota 186 → 179; arrivo mediano +1,3 s. **Le 20 colpe cambiate da guardare a mano non le ho guardate**: il giro non salva le traiettorie; resta da fare con le registrazioni delle prossime regate |
| A5 collaudi delle regole (giro veloce con la patch 47307368361 e sul PC) | **Correzione dopo aver visto, dichiarata:** la prova dello spazio toglieva la 16 anche nella 16.2 (`regole_15_16` 16a e S2: chi ha la precedenza poggia verso l'altra che le passa a poppa); ora non vale quando l'altra, a mure diverse, sta passando a poppa. **Atteso cambiato, dichiarato:** `regole_15_16` 16b (orzata verso la sopravento affiancata a 3 m): ora B per la 11, come nel caso 25. **Un primo modo della giuria che esamina rimandava anche la penalità** (rossi `invarianti` I2, `giri`, `regola21` K4, `semaforo`): ora la penalità conta subito e si rimanda solo quello che si vede. Poi `riquadro_bandiere` (letto dopo il verdetto, nuovo Q4f) e `giri` D1 (riga della regola letta dopo il verdetto) verdi sul PC; `coach` K1 e `storico_rivali` R3 (confronti al bit con la 1.3.91) cambiano perché cambia la giuria: riferimento portato alla 1.3.97. Sul PC `giri` K1 (30 prove, non su GitHub con 12) dà 4 regate su 30 con giri riconosciuti, tutti veri: difetto noto dalla 1.3.84 (CHANGELOG 1.3.85), non nuovo |

## Correzioni dopo il controllo sulle registrazioni (1.3.98, 4 dicembre 2026)

Ale ha chiesto se la giuria nuova era stata provata sui contatti veri delle sue registrazioni: non lo era (A4 mancava). Strumento nuovo `tests/rigiudica_registrazioni.py` (uscita in `sperimentale/voce-140/rigiudica-1.3.98.txt`). **Trovato un difetto della 138 (1.3.96), correzione dichiarata dopo aver visto:** in 4 contatti su 55 chi aveva appena virato a pochi metri dall'altra (15) veniva esonerato perché poi poggiava; ora niente esonero se chi manovra aveva la precedenza da meno di T15 s. **Costante cambiata su richiesta di Ale:** `T_REAZ` da 1 a 1,5 s (F178). Con tutte e due: 3 colpevoli diversi dalla giuria di prima su 54 (uno è il caso di Ale), contro 10 della 1.3.97. Una prima stesura chiedeva che la storia coprisse 5,2 s prima della manovra: nel banco dei casi faceva perdere il caso 30 (scene di 6 s); tolta prima di misurare il resto. F1v, banco dei casi, regate intere e collaudi: `CHANGELOG.md` 1.3.98.

## Esito della parte B (1.3.99, 4 dicembre 2026)

Modello come nel §2, con «lontano dalla boa» = la prua si è allontanata dalla direzione della boa rispetto all'inizio della finestra. **B1 non raggiunto:** c93b da 1 a 11 prove su 16 alla barca giusta (instabile, non «concorda»); nelle 5 che restano alla 18 il contatto arriva mentre L orza ancora verso la boa (boa a circa 23° dalla prua di partenza): per il modello è dentro lo spazio. Non cambiato dopo aver visto. 81, 15, 9 e le altre scene identiche. Collaudi verdi (giro 47336407081). Contatti con la 18 nelle regate intere: 2 su 501. Possibile seguito, da decidere: definire «lo spazio che le serve» con la rotta per girare la boa invece della direzione della boa.

## Parte C: chi è spinta da una terza barca (scritta il 4 dicembre 2026, prima del codice)

**Il caso 51 (F177), letto per intero:** W non si tiene lontana da MW, MW poggia e costringe ML a poggiare. MW e ML infrangono la 11 ma sono **esonerate** (43.1(a)), perché costrette dall'infrazione di W; **W è squalificata**. Ale (4 dic): «se il regolamento lo prevede può finire anche senza penalità». Qui il regolamento non lascia il contatto senza colpevole: **la penalità va a W**, anche se W non ha toccato nessuno. Senza una terza barca da incolpare resta com'è oggi.

**Modello.** Al contatto fra K e Y, se la giuria di adesso dà la colpa a K, si cerca una terza barca Z (entro 40 m, `PREC_VICINE`) per cui vale lo stesso controllo della 138 (`esonero138(K, Z)`): all'inizio della manovra di K, Z doveva tenersi lontana da K (10-12 sulle istantanee, precedenza di K non appena presa), Z non stava già girando, e a rotte costanti Z sarebbe passata a meno di 1 m da K. In più **K ha girato via da Z** (la prua si è allontanata dalla direzione di Z). Allora K è esonerata, Y non ha colpa, **la penalità è di Z** con la regola che Z infrangeva verso K. Il perché: «X è stata costretta a poggiare dalla Y, che non si teneva lontana (regola 43.1(a))». Se le terze barche possibili sono più d'una, la più vicina a K. Solo giuria al contatto; il semaforo e la guida dei rivali no (il semaforo guarda solo due barche).

**Cosa va toccato fuori dalla giuria:** la penalità a una barca che non è nella coppia (punti, giri, secondi: stesso codice), l'elenco delle penalità e i messaggi (anche «penalità a te» se Z è il giocatore), il registro (`contColpa`), l'invariante I2 (oggi vuole il colpevole nella coppia: va allargata solo per questo caso, segnato `e140c`), il rivale in colpa che si stacca (voce 108: Z si stacca da K).

**Criteri (soglie nostre, scritte ora):**

| # | Cosa | Soglia |
| --- | --- | --- |
| C1 | Banco dei casi, c51c: atteso cambiato **prima** di misurare (colpa a W per la 11, non più «nessuna»: il caso squalifica W) | concorda (almeno 14 prove su 16) |
| C2 | Scena di controllo nuova c51v: come c51c ma W tiene la rotta lontana e MW poggia da sola su ML | colpa a MW (11) in almeno 14 su 16: niente esoneri regalati |
| C3 | Le altre 35 scene del banco | identiche |
| C4 | Regate intere (450, semi 5451-5600): contatti con la colpa a una terza barca | solo riportati; contatti totali e arrivo mediano entro ±2% |
| C5 | Collaudi: `invarianti`, `contatto_vero`, `giri`, `regole_15_16`, `431a`, `riquadro_bandiere`, `coach_regata`, `registratore_barche` | verdi, o cambiati solo dove C4 dice perché |
| C6 | Lo strumento vede: in c51c la terza barca è stata trovata (contatore) | in ogni prova con contatto MW-ML |

### Esito della parte C (4 dicembre 2026, Opus, 1.4.0)

C1 c51c concorda 14/16 (prima 0/16); C2 c51v 16/16 a MW; C3 identiche; C4 1 contatto cambiato su 501, totali uguali; C5 verdi nei due browser. Tutti i criteri raggiunti. **Cambio dichiarato dopo i primi giri:** il controllo della 138, preso com'era, scartava W perché stava già girando (e dritta passava a 1,32 m): per la terza barca la virata verso K non scarta e la previsione la fa continuare a girare (fino a G_MAX). Con questo la voce 140 è chiusa (A, B, C).
