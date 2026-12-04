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
