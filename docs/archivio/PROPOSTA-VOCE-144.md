# Voce 144 — Due lacune della prova dello spazio trovate dal banco (proposta, 4 dicembre 2026, Opus)

Prima fermata: niente codice nel motore. Le due lacune sono uscite dalla 139c (`PROPOSTA-VOCE-139.md` «139c»). Tutte e due riguardano `provaSpazio` (`js/regate.js`, voce 140 A, 1.3.97), la funzione che, quando la colpa sarebbe di chi ha cambiato rotta (H) per la 16, controlla se l'altra (K) aveva spazio per tenersi lontana.

## Le due lacune

**A. Il cambio di rotta sbagliato (caso 147, F177; 16.1, 43.1(b)).** La prova fa partire il tempo di reazione di K dal **primo** campione, negli ultimi 5,2 s, in cui la prua di H si è spostata di 2° o più. Nel caso 147 S prima poggia per evitare PA (via da PB), poi orza verso PB. La prova parte dalla poggiata (a 1 s) invece che dall'orzata (a 4 s): PB «reagisce» 2,5 s prima che S cominci a orzarle addosso e risulta che aveva spazio. Nel banco PB è in colpa 16 volte su 16; per il caso la colpa è di S.

**B. Gli ostacoli (caso 146, F177; definizione di «spazio», 16.1, 31).** Nella prova K gira via da H per 40°, ma senza guardare cosa c'è da quella parte. Nel caso 146 W non può orzare senza toccare la barca giuria. La prova lo ignora, dice che W aveva spazio e dà la colpa a W 13 volte su 16; per il caso la colpa è di L.

## Il modello più semplice

- **A.** Il punto di partenza è l'inizio dell'**ultimo** tratto in cui H gira **verso** K: si va indietro dal contatto finché la prua di H si avvicina alla direzione di K, e ci si ferma al primo campione in cui smette di farlo. Lo spostamento minimo resta 2°, come oggi (DH140). Se H non ha mai girato verso K, la prova non si fa: la colpa resta quella di base, come oggi. *Ipotesi nostra:* conta l'ultimo cambio di rotta verso l'altra; il caso 147 dice che l'obbligo della 16.1 nasce «quando chi ha la precedenza cambia rotta».
- **B.** Durante la manovra simulata di K, se lo scafo di K tocca la barca giuria, la boa della partenza o una boa del percorso (stessa misura degli urti di oggi, `statoOggetto`), quella manovra non vale e **K non aveva spazio**. Non si prova l'altro verso: dall'altra parte c'è H. *Ipotesi nostra:* un solo verso, quello di oggi.

Nessuna costante nuova. Due interruttori, `V144A` e `V144B`; spenti, il gioco è identico alla 1.4.0.

## Criteri (soglie nostre, scritte ora, prima del codice)

| # | Cosa | Soglia |
| --- | --- | --- |
| P1 | c147c: colpa a S (16) | almeno 14 su 16 |
| P2 | c146c: colpa a L (16) | almeno 14 su 16 |
| P3 | Le altre 36 scene del banco | identiche; se una cambia si riporta con la causa e non si ritocca la scena |
| P4 | Banco F1v (`banco_f1v.py`), semi di guardia e di conferma | come oggi: G1 36/36 e 35/35, G2 39/39 e 40/40 |
| P5 | Regate intere, 450 (semi 5451-5600) | contatti e arrivo mediano entro ±2%; colpa del pilota non in aumento; regola 16 riportata |
| P6 | Registrazioni (`rigiudica_registrazioni.py`) | colpevoli cambiati riportati uno per uno, col caso di Ale con la Rossa che non torna indietro |
| P7 | Collaudi: `regole_15_16`, `431a`, `contatto_vero`, `invarianti`, `giri`, `casi` | verdi, o cambiati solo dove P5-P6 dicono perché |
| P8 | Lo strumento vede | contatore di quante volte A sposta il punto di partenza e B trova un ostacolo, sopra zero nelle due scene |

Regola dei semi: P4 su due gruppi di semi, uno mai guardato prima.

## Rischi

- A può cambiare il verdetto anche in casi a due barche, quando chi ha la precedenza fa un'orzata in due tempi: P3, P4 e P6 lo misurano.
- B può dare ragione a chi si infila fra una barca e la barca giuria anche quando non aveva diritto a starci (il «barging»). Il caso 146 dice che lì la 18 non vale e che la sottovento non deve dare spazio per passare la barca giuria. Però, se orza, deve dare a W lo spazio per tenersi lontana, che comprende quello per non toccare la barca giuria. Quindi B è corretta finché la sottovento **cambia rotta**; se tiene la rotta, la prova dello spazio non si fa (com'è oggi). Il caso 146 cita il 114 per «lo spazio comprende quello per rispettare la 31».
- La 18 alla boa (140 B) usa anche lei `provaSpazio`: B può cambiare il suo esito vicino alle boe. Lo misura P3, con le scene alla boa.

## Fonti

F177 casi 146, 147, 114 (letti per intero il 4 dic); F15 16.1, 31, 43.1(b) e definizione di «spazio». Nessuna fonte nuova.

## Esito (4 dicembre 2026, Opus): non entra nel gioco

Patch in `sperimentale/voce-144/v144.patch`; il gioco resta alla 1.4.0. **Due cambi dichiarati dopo la prima misura:** A come scritta («l'ultimo tratto in cui H gira verso K») nel 147 non cambiava niente (1/16): l'orzata di S, misurata sulla posizione di PB in quel momento, la allontana da PB, e la poggiata di prima risultava invece «verso PB». Diventata «l'ultima manovra»: l'ultimo tratto in cui la prua gira sempre nello stesso verso per almeno G16 (10°).

| # | Soglia | Misurato |
| --- | --- | --- |
| P1 | c147c a S ≥ 14/16 | **9/16** (prima 0/16) — non raggiunto |
| P2 | c146c a L ≥ 14/16 | **3/16**, uguale a prima — non raggiunto, e B **non misurata**: la scena è sbagliata. W parte troppo vicina a L e per il gioco non si tiene lontana già prima dell'orzata (esonero della voce 105), contro i fatti del caso. Con W a 0,9 lunghezze invece di 0,7 è ancora così; non allargata oltre (sarebbe una quarta stesura a verdetti visti) |
| P3 | altre 36 scene identiche | sì |
| P5 | 450 regate (giro 47395676136): contatti ±2%, colpa del pilota non in aumento | contatti 501 → 500; **colpa del pilota 182 → 185 (in aumento)**; regola 16 da 21 a **40**; 25 verdetti cambiati in 21 regate, quasi tutti da 10-11 a 16 contro chi aveva la precedenza (7 col giocatore) |
| P4, P6, P7 | — | non lanciati: con P1, P2 e P5 già fuori non servono per decidere |

**Perché non va:** «l'ultima manovra» prende anche le correzioni di timone di 10° e più che i rivali e il giocatore fanno di continuo; così il tempo di reazione dell'altra parte più tardi e la 16 scatta molto più spesso (il rischio scritto nella proposta). Il caso 147 avrebbe bisogno di riconoscere quale cambio di rotta ha creato la collisione, non l'ultimo. **Come si potrebbe riprovare (non fatto):** fra le manovre degli ultimi 5,2 s, quella dopo la quale le rotte vanno a collisione (a rotte costanti la distanza minima scende sotto MARGINE_14), e per B una scena del 146 riscritta da capo con W a distanza da «tenersi lontana» secondo il gioco. Decide Ale se tenerla aperta.
