# Voce 195: quello che resta della 192 (proposta, 18 dicembre 2026; fermata 1, nessun codice)

Viene dalla 192, che non è entrata (`PROPOSTA-VOCE-192.md`, «Esito»): due difetti veri della giuria, che valgono anche per il giocatore.

## A. Chi è sopravento, con prue molto diverse

**Il difetto:** `chiCede(A, B)` guarda da che lato sta B rispetto alla prua di A, e A è sempre la barca col numero più basso. Con prue lontane più di 40° le due viste possono non concordare (27 contatti su 93 affiancati con le stesse mure, 23 su 81 verdetti di regola 11). La media delle prue (192 A) rendeva il verdetto indipendente dal numero, ma faceva cadere 15g e 15h: in 15g decideva per 2 cm.

**Proposta:** quando le due viste non concordano (solo allora: dove concordano non cambia niente), si sceglie con una regola che non dipende dal numero. Tre candidate, **misurate tutte e tre sugli stessi casi prima di sceglierne una**:
1. **la vista della barca più vicina al vento** (prua a meno gradi dal vento vero): è quella per cui «sopravento» ha il senso più chiaro;
2. **la posizione lungo il vento:** è sopravento chi sta più a monte del vento, misurato fra i centri;
3. **la vista di chi sta davanti** (la barca che l'altra ha più a prua): chi sta dietro ha più tempo per vedere e tenersi lontano.
Prima di misurare si cerca nel Case Book (F177) un caso con prue molto diverse; se uno dei tre lo contraddice, è scartato senza misurarlo.
**Scelta:** quella che passa tutti i criteri; se più d'una, quella che cambia meno verdetti di oggi. Se nessuna, A resta com'è e lo si scrive.

## B. L'esonero di chi scansa, stabile per tutta l'accostata

**Il difetto (192 B):** guardare l'esonero all'inizio vero dell'accostata è giusto, ma l'inizio si trovava solo quando la barca aveva già girato abbastanza; prima valeva il controllo dei 5,2 s, e a metà accostata il verdetto si rovesciava (semaforo giallo, poi colpa all'altra, seme 5 esperti).

**Proposta:** l'inizio dell'accostata si cerca **all'indietro** nella storia della barca: il primo istante del tratto continuo in cui gira a più di 1 °/s (ipotesi nostra), al più 5,2 s prima. Mentre l'accostata continua, quell'istante non cambia più, quindi il verdetto non si rovescia. Se la barca non sta girando, come oggi.

## Criteri (attese nostre, scritte prima)

| # | Cosa | Soglia |
| --- | --- | --- |
| N1 | A: stesso verdetto scambiando l'ordine delle barche, sui contatti rigiudicati | 100% per la regola 11, con almeno 20 casi in cui oggi è diverso |
| N2 | Banco dei casi ufficiali (`collaudo_casi.py`) | nessuna scena che oggi concorda smette di concordare |
| N3 | `collaudo_regole_15_16.py` (15g, 15h, 16b compresi) **e `collaudo_semaforo.py`**, Chromium e Firefox | verdi |
| N4 | B: il caso del 9/12 a 456,59 s | colpa alla Rossa |
| N5 | Contatti per regata dei rivali, 450 regate su semi nuovi (GitHub) | non oltre +10% |
| N6 | Interruttori spenti | regate identiche al bit alla 1.4.45 |
| N7 | B: il verdetto non si rovescia mai durante un'accostata | 0 rovesci contati a ogni fotogramma in `collaudo_semaforo.py` e su 450 regate; **controprova:** con la B del 15 dicembre almeno 1 (il seme 5 esperti) |
| N8 | La Scuola | non peggiora (Ale, 17 nov): regate della Scuola identiche, o le differenze guardate una per una |

A e B si provano separate. Rischio principale: A cambia anche la guida dei rivali (usa la stessa regola); se N5 non passa, si prova solo nella giuria al contatto, e lo si dice.

**Modello:** Opus. **Aspetta il via di Ale.**

## Esito (18 dicembre 2026, via di Ale «prova entrambe»): non entra nessuna delle due

Patch in `sperimentale/voce-195/` (`v195-spenta`, `v195-a1`, `-a2`, `-a3`, `-b`); strumenti `rigiudica_195.py` (contatti registrati) e `misura_195.py` (regate intere). Collaudi: giri 50287767260 (A1), 50287780057 (A2), 50287792616 (A3), 50287804726 (B); regate intere: giro 50288206501 (450 semi nuovi 195001-195450, ogni variante sugli stessi semi). Nel Case Book (F177) nessun caso con prue molto diverse dice chi è sopravento: nessuna candidata scartata prima di misurare.

| # | A1 (prua più vicina al vento) | A2 (più a monte del vento) | A3 (vista di chi sta davanti) | B (esonero dall'inizio dell'accostata) |
| --- | --- | --- | --- | --- |
| N1 verdetti di regola 11 che cambiano scambiando le barche (oggi 23 su 82) | 0, sì | 0, sì | 0, sì | – |
| N2 casi ufficiali | **c46c smette di concordare** | **c46c e c53c** | sì | sì (c147c era instabile e resta instabile: 7 su 16 invece di 9) |
| N3 `regole_15_16`, `semaforo` | **cadono 15g e 15h**, Chromium e Firefox | **15g e 15h** | **15g e 15h** | verdi, Chromium e Firefox |
| N4 caso del 9/12 a 456,59 s | Rossa | Rossa | Rossa | Rossa, **ma anche il gioco com'è dà Rossa con lo strumento di oggi: N4 non distingue** |
| N5 contatti (gioco 323) | 321 | 314 | 320 | 321, sì |
| N6 interruttori spenti | 450 su 450 identiche | | | |
| N7 rovesci dell'esonero a metà accostata, sulle 450 regate (gioco 2145; in `collaudo_semaforo.py` non contati a fotogramma: il collaudo è solo verde) | – | – | – | **750: no** (soglia 0) |
| N8 Scuola (R3) | **10 e 6 su 12** | **7 e 4 su 12** | **8 e 5 su 12** | 12 su 12 |

**A:** tutte e tre le regole tolgono i verdetti che dipendevano dal numero, ma tutte e tre fanno cadere 15g e 15h e cambiano la Scuola: A resta com'è. Visto dopo, non deciso: in 15g e 15h tre regole diverse danno lo stesso verdetto, opposto a quello atteso dalle scene; può darsi che siano le due scene a contare sul punto di vista della barca A. Da guardare con le fonti prima di ogni nuova prova.

**B:** passa N2, N3, N5 e N8, ma i verdetti a metà accostata si rovesciano ancora (750 contro 2145). Due cause probabili, non verificate: la ricerca dell'inizio si ferma a 5,2 s, quindi nelle accostate più lunghe il punto di partenza scivola; e l'esonero cambia 9 volte più spesso di oggi (75617 cambi contro 8563), perché a 1 °/s la barca entra ed esce di continuo dal «sta girando». Una seconda prova (l'inizio ricordato finché l'accostata dura, su semi nuovi) sarebbe una variante nuova, scritta dopo aver visto questi numeri: decide Ale.

**Il metro:** N7 vede (2145 rovesci sul gioco com'è, la controprova), N1 vede (23 casi). La 192 B del 15 dicembre come controprova di N7 non è stata rifatta: al suo posto il gioco com'è, che ne ha già 2145.

## B, seconda prova (18 dicembre 2026; Ale: «si prova, inutile lasciare sempre le cose in lista»)

Variante scritta dopo aver visto la prima (dichiarato), misurata su semi nuovi 195451-195900: il verdetto si decide all'inizio dell'accostata e resta finché l'accostata è la stessa; l'inizio si cerca anche con la prua di adesso, l'inversione del verso si vede a ogni passo, e per uscire c'è un'isteresi (W195/2). Patch `v195-b2.patch`; giri 50297705950 (collaudi), 50297692440 (450 regate). Su 2 e poi 4 semi di prova (195901-195904) tre ritocchi, ciascuno guardando i rovesci rimasti uno per uno.

| # | gioco com'è | B seconda prova | soglia | |
| --- | --- | --- | --- | --- |
| N2 casi ufficiali | | c147c instabile prima e dopo | nessuna concorde che smette | sì |
| N3 `regole_15_16`, `semaforo` | | verdi, Chromium e Firefox | verdi | sì |
| N5 contatti | 352 | 371 (+5,4%; fra rivali 146 → 144; col pilota 206 → 227) | +10% | sì |
| N6 interruttore spento | | 450 su 450 identiche | | sì |
| N7 rovesci a metà accostata | 2420 | **82 (−97%)** | 0 | **no** |
| N8 Scuola (R3) | | 12 su 12 | | sì |

**Non entra per N7.** I rovesci rimasti, guardati sui semi di prova, nascono quando due barche si avvicinano e la giuria comincia allora a ricordare la loro storia: per i primi istanti l'esonero non ha ancora un passato su cui decidere. Da sapere anche: l'esonero cambia 8 volte più spesso di oggi (74729 cambi contro 9120), cioè all'inizio e alla fine di ogni accostata; il semaforo resta verde nei collaudi, ma potrebbe vedersi cambiare colore più spesso. Decide Ale: terza prova (l'esonero che parte solo quando la memoria della coppia copre l'inizio dell'accostata), oppure B così con N7 fuori dichiarato.

## B, terza prova: entra nella 1.4.47 con N7 fuori dichiarato (18 dicembre 2026)

Ale ha scelto (a), una terza prova, con la regola detta prima: se N7 non arriva a 0, entra così col numero dichiarato. Cambi rispetto alla seconda, scritti dopo aver visto i suoi rovesci uno per uno sui semi di prova 195901-195912: (1) se la memoria della coppia comincia dopo l'inizio dell'accostata, niente esonero, deciso una volta; (2) il verso dell'accostata dall'ultimo tratto, perché contato dall'inizio si capovolgeva oltre 180°. Provata e tolta una quarta idea (l'inversione solo dopo 2°: 15 rovesci su 12 semi invece di 1 su 8). Patch `v195-b3.patch`; misura su semi nuovi 196001-196450 (giro 50307466253), collaudi 50307481478.

| # | gioco com'è | terza prova | soglia | |
| --- | --- | --- | --- | --- |
| N2 casi ufficiali | | c147c instabile prima e dopo (9 su 16 in Chromium, 10 in Firefox) | nessuna concorde che smette | sì |
| N3 `regole_15_16`, `semaforo`, `regola18` | | verdi, Chromium e Firefox | verdi | sì |
| N5 contatti | 323 | 340 (+5,3%; fra rivali 114 → 133, +17%) | +10% | sì |
| N6 interruttore spento | | 450 su 450 identiche | | sì |
| N7 rovesci a metà accostata | 2195 | **65 (−97%)** | 0 | **no, accettato** |
| N8 Scuola (R3) | | 12 su 12 | | sì |

Da tenere d'occhio giocando: i contatti fra rivali (+17%) e il semaforo, che può cambiare colore più spesso (l'esonero cambia 68372 volte contro 8679).

## B, quarta prova (18 dicembre 2026, sera): la terza non entra

Il giro completo della 1.4.47 (terza prova) ha trovato `collaudo_giuria_virata` rosso in tutti e due i browser. **V2**, il contatto vero del 29/11 17:49 in cui la Verde orza addosso alla Rossa, dava Rossa 11 invece di Verde 16.

**Causa vista:** la Verde zigzaga di circa 30° ogni secondo e mezzo. La terza prova apriva un'accostata nuova a ogni inversione, e l'ultima (0,5 s prima del contatto) cominciava quando la Rossa non si teneva già più lontana: esonero alla Verde.

**Quarta prova** (`v195-b4.patch`, nella versione `v1447.patch`): l'accostata continua anche se il verso s'inverte (`inizio195` guarda solo quanto gira, non in che verso), e non ci sono più accostate nuove per inversione.

**Risultati** (giro mirato 50323432472, Chromium e Firefox):
- verdi: V1, V2 e V3 di nuovo giusti; regole 15-16, semaforo, regola 18, casi ufficiali;
- `collaudo_coach` cambia al bit: è atteso, va dichiarato;
- `collaudo_momenti`, D1b: su 40 regate «posti persi» non vince mai (manovra 26, salto 7, guadagnati 6). È ancora da capire se è un caso o un effetto vero.

**Manca la misura dei rovesci** (N7, N5, N6; giro 50323425219, semi 196451-196900). È finita su GitHub, ma lo scarico degli allegati ora viene rifiutato da qui: la scarica Ale. La «terza prova» sopra resta come storia, **non è entrata**.

**Il rosso di `collaudo_momenti` (D1b), guardato sul PC (Chromium, col freno):**

| Semi | Senza la B | Con la B (quarta prova) |
| --- | --- | --- |
| 9001-9040 (quelli della guardia) | «posti persi» vince 1 volta (seme 9025): passa | 0 volte: non passa |
| 9041-9080 (mai guardati) | (uscita persa) | 2 volte: passa |

Sui semi nuovi, con la B, «posti persi» vince ancora. La guardia stava in piedi su una sola regata su 40: la B non toglie quel tipo di momento, cambia quale regata lo mostra. **Proposta per l'ingresso:** dichiarare D1b tra i fallimenti noti con questo motivo e i numeri. La soglia non si cambia.

## B, quarta prova: la misura (giro 50323425219, semi 196451-196900, scaricata da Ale il 18 dicembre)

| # | Gioco | B4 | Soglia | Passa |
| --- | --- | --- | --- | --- |
| N5 contatti | 330 | 335 (+1,5%; fra rivali 146 → 144; col pilota 184 → 191) | +10% | sì |
| N6 interruttore spento | | 450 su 450 identiche | | sì |
| N7 rovesci a metà accostata | 2254 | **90 (−96%)** | 0 | **no, accettato** (regola di Ale: se N7 non va a 0, entra col numero dichiarato) |

Altro: errori 0; non arrivati 401 → 404; regola 11 da 86 a 91, regola 16 da 23 a 20, regola 12 da 2 a 0; 155 regate su 450 uguali al gioco. Collaudi mirati (giro 50323432472): verdi casi, regole 15-16, semaforo, regola 18, giuria in virata; coach cambia al bit (da dichiarare); momenti D1b rosso su 9001-9040 (0 vinte su 40 «persi»; senza B 1 su 40, con B su 9041-9080 2 su 40: caso, da dichiarare in `fallimenti_noti.txt`). **Entra come 1.4.48, dopo il livello Fiocco**, con giro completo prima del tag.

## B, quinta prova (19 dicembre 2026): il verdetto scade

**Pulizia, prima:** la quarta prova riscritta senza il codice morto e senza la A è identica: 100 regate su 100 uguali (giro 50424484725), 0 differenze su 5.984.212 chiamate a storie casuali (revisore indipendente).

**Difetto trovato dal revisore, che nessun criterio guardava:** l'accostata continua anche se il verso s'inverte, quindi con uno zigzag lungo il verdetto dell'inizio restava valido senza limite (scene costruite: deciso a 1 s, ancora valido a 14 s con la situazione rovesciata; e un verdetto riusato 25 s dopo in un'accostata diversa, se nel mezzo nessuno lo chiedeva). Nelle sue 30 regate 2 contatti su 27 avevano un verdetto così vecchio; nessuna colpa sbagliata trovata.

**Cambio:** dopo `SCAD195` = 2 · T15 = 10,4 s il verdetto si decide di nuovo sugli ultimi 5,2 s (ipotesi nostra: più lungo di una virata intera, 90° a 8-10 °/s).

**Criteri, scritti prima della misura** (semi nuovi 197001-197450): scene del revisore 1, 2 e 3, tutte giuste (S1); N5 contatti al più +10%; N7 rovesci almeno −95% sul gioco di oggi (0 non si raggiunge: accettato da Ale per la quarta prova); N2, N3 e `collaudo_giuria_virata` verdi in Chromium e Firefox. Da sapere: il metro N7 interroga l'esonero a ogni passo, e ora la domanda scrive lo stato: 4 regate su 30 cambiano solo per questo (revisore).

**Misura** (giro 50436494975, 450 regate, semi 197001-197450): N5 contatti 337 → 360 (+6,8%, soglia +10%; fra rivali 152 → 161; col pilota 185 → 199); **N7 rovesci 2116 → 105 (−95,0%, soglia −95%: passa di pochissimo)**; S1 sei scene su sei giuste. Altro: errori 0; non arrivati 432 → 444; cambi dell'esonero 8630 → 67563; regate uguali al gioco 157 su 450. N2, N3 e `giuria_virata`: nel giro completo 50436498432.
