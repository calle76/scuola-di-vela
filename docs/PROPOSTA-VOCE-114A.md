# Proposta: i rivali prima del via, guida a parte (voce 114 A)

*Fermata 1, 1° dicembre 2026 (Opus, in autonomia mentre Ale è assente). Idea di Ale (1° dic): «due momenti staccati: partenza e regata, in cui i rivali sanno di dover aspettare e prepararsi per il via, cosa molto diversa dal cercare di arrivare alla boa il più velocemente possibile». Nata dall'oss. 158. Nessun codice nel gioco finché non c'è il via.*

## 1. Com'è oggi (letto in `js/regate.js`, `aiControl`, 1.3.93)

- **La fase prima del via ha già un pezzo suo**, ma solo negli ultimi 45 s: punto d'attesa 1,5 lunghezze dietro la linea, frenata con la vela che sbatte (`hold`), simulazione della propria partenza quattro volte al secondo e partenza per essere sulla linea allo zero (1.0.16, `PROPOSTA-PARTENZE.md`).
- **Prima di −45 s** il rivale va verso un punto d'attesa 6 lunghezze dietro la linea **con la guida generale**, quella fatta per andare alla boa: bordi, poppa a piena velocità, virate e strambate quando servono. Nella regata di Ale (oss. 158) a −1:55 la Rossa scendeva in poppa a 6 nodi in mezzo alle altre.
- **Chi cede a chi** è la stessa logica della regata (`cedeAvv1b`): previsione a velocità costante rifatta a ogni passo, scostamento di rotta. Prima del via le barche sono lente, vicine e girano in tutte le direzioni: la previsione cambia di continuo e nasce lo zig-zag (10 nella regata di Ale in 3 minuti; voci 104 e 114).
- Le regole 15 e 16 nella guida dei rivali valgono solo dopo lo sparo (1.3.56); la giuria le applica sempre.

**Cosa dice il banco (tappa 3, 30 nov, famiglia F6, 3 rivali da −45 s):** prima del via le regole più usate nei contatti sono la **15 (91) e la 13 (67) su 262**: barche che cambiano mure o virano nella zona d'attesa addosso a un'altra; circa **1 barca su 7 non parte entro 15 s** dal via; coppie incollate 5,8-7,2%. **La fase da −3 minuti a −45 s non è misurata da nessuno strumento** (F6 comincia a −45 s): è proprio quella dell'oss. 158.

## 2. Cosa dicono le fonti (lette il 1° dicembre)

- **F165 (MIT, derive):** non allontanarsi più di circa 30 s di navigazione dalla linea; scegliere una zona, un po' sopra la layline del punto dove si vuole partire, e **restarci orzando piano per tenere la posizione**; «non serve correre in giro»; da 1 minuto a 30 s prima avvicinarsi piano mure a dritta con un buco sottovento; poggiare e accelerare negli ultimi 5-10 s.
- **F169 (dispensa italiana):** la linea si divide in **tre settori** e si sceglie il settore, non il punto; mai agli estremi; le barche si dispongono su un arco più indietro della linea, più arretrato al centro; con linea corta o molte barche si arriva presto e si fanno sbattere le vele, poggiando ogni tanto per difendere il buco sottovento, **senza mai fermarsi del tutto**; buco sottovento «doppio» nell'ultimo minuto; per consumare tempo meglio orzare oltre la bolina e ripoggiare che rallentare; l'avvicinamento «classico» (lasco mure a sinistra e virata a 1,5-2 minuti) è quello di quasi tutti e finisce nella mischia.
- **F166 (Perry, match race, solo idee generali):** tre fasi (entrata, fase di mezzo, avvicinamento finale); sotto pressione **fermarsi** prua al vento invece di andare dritti più di 10 s.
- **F168 (Alberti):** non partire isolati; non avere troppo vicino una barca sottovento.
- **F167 e F15:** prima del via valgono le stesse regole di precedenza (10-16); la 21 solo dopo lo sparo.

## 3. Il modello più semplice plausibile

Prima dello sparo il rivale ha **tre stati**, con cambi solo per eventi precisi (è il primo pezzo della macchina a stati della 114):

1. **Attesa nel proprio settore** (dall'inizio a −T_AVV): la barca sta in una **corsia** sua, una striscia larga CORSIA m davanti al proprio posto di partenza (`startX`, già distribuiti lungo la linea), fra 3 e 8 lunghezze dietro la linea (F165: entro circa 30 s). Dentro la corsia **va piano**: bolina larga o traverso con la vela lascata, velocità massima V_ATT; arrivata a un bordo della corsia orza fino a fermarsi e riparte sulle altre mure (F169: consumare tempo orzando), **mai in poppa** dentro la zona d'attesa. Se è fuori dalla corsia ci torna con la guida di oggi ma con la vela regolata per V_ATT.
2. **Avvicinamento** (da −T_AVV a quando la simulazione dice di partire): come oggi verso il punto 1,5 lunghezze dietro la linea, mure a dritta (F165).
3. **Partenza**: come oggi (simulazione della partenza, accelerazione negli ultimi secondi). **Non si cambia**: è la parte che funziona e che i collaudi delle partenze misurano.

**Precedenze prima del via, un cambio solo:** quando prima dello sparo un rivale deve cedere, **non cambia rotta: rallenta** (lasca e orza verso il vento, come la frenata `hold` che esiste già) e lo tiene per almeno T_ISTERESI s e finché la distanza dall'altra non cresce. Cambiare rotta resta solo quando rallentare non basta (l'altra gli sta già addosso, sotto UNA lunghezza, o lui è sottovento e l'altra arriva da dietro). È quello che dicono F166 (fermarsi) e F169 (frenare e tenere la posizione), ed è ciò che toglie la causa dello zig-zag (rifare la previsione e girare di nuovo a ogni passo). In più, **niente virate né strambate volute** (cambi di bordo della corsia) se una barca è entro R_MAN m nella direzione in cui si gira: è la causa dei contatti con la 13 e la 15 trovati dal banco.

**Cosa resta com'è:** il carattere aggressivo (punta chi è mure a sinistra) vale solo nell'avvicinamento; partenze anticipate, rientro e regola 21 invariati; dopo lo sparo la guida di oggi.

**Aggiunta del 2 dicembre (via di Ale ai rivali che imparano, `PROPOSTA-RIVALI-CHE-IMPARANO.md`):** ogni costante qui sotto va riscritta con due estremi, principiante ed esperto, perché la bravura di partenza della voce 82 sposterà il rivale fra i due; e da questa voce si registrano i contatori degli errori di partenza (contatti con colpa, partenze anticipate), senza effetto in acqua. **Aperto:** se le partenze anticipate entrano qui (7 partenze dei rivali su 12 nelle tre regate del torneo del 1° e 2 dic, di Lucio e di Ale; limite del collaudo per i principianti 30%; due regate sono poche, si rimisura con la F6L).

**Interruttore `V114A`, spento di partenza:** a interruttore spento il gioco resta identico al bit.

### Costanti (tutte ipotesi nostre salvo dove detto)

| Costante | Valore | Da dove |
| --- | --- | --- |
| T_AVV | 45 s | il valore di oggi (1.0.16); F165 dice 30-60 s |
| profondità della zona d'attesa | 3-8 lunghezze dietro la linea | F165: entro circa 30 s di navigazione; a V_ATT circa 40 m |
| CORSIA | 1,6 volte lo spazio fra due posti di partenza vicini, al massimo 3 lunghezze | ipotesi nostra: corsie che si sfiorano appena |
| V_ATT | 2,5 nodi | ipotesi nostra («non serve correre in giro», F165); da provare 2 e 3 |
| T_ISTERESI | 3 s | ipotesi nostra, come le prove della 104 («cedere qualche secondo in più dimezza i contatti alla boa») |
| R_MAN | 3 lunghezze | ipotesi nostra |

## 4. Lo strumento: una famiglia nuova nel banco (F6L)

La F6 di oggi comincia a −45 s. Serve **F6L, l'attesa lunga**: da 4 a 6 rivali messi come all'inizio di una regata vera (gli stessi posti di partenza del gioco), da −150 s a 15 s dopo il via, guida vera; si contano contatti prima del via (colpa e regola), zig-zag (lettore della tappa 1), coppie incollate, barche in poppa sopra 4 nodi nella zona d'attesa, partenze anticipate, barche partite entro 15 s, distanza dalla linea e velocità allo sparo. Semi nuovi: **23001-24200 per guardare, 24201-25400 per la conferma** (regola dei semi). Prima si misura il gioco di oggi sugli stessi semi; il gioco di oggi è salvato per versione (voce 109).

In più, sulle regate intere del giro «Misura» (torneo, 4 e 6 barche), il lettore delle regate (`tests/leggi_regate.py`) conta contatti e zig-zag prima del via.

## 5. Criteri (soglie scritte ora, attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Interruttore spento: `impronta1b.js`, `polare.js`, `raffiche_e_virate.js` e confronti al bit dei collaudi | identici |
| T1 | Lo strumento vede: nel gioco di oggi, F6L ha almeno 50 contatti prima del via e almeno 50 zig-zag per gruppo | se no, F6L va rifatta prima di misurare |
| P1 | Contatti prima del via in F6L (rivali fra loro) | almeno −40% rispetto a oggi, in guardia e in conferma |
| P2 | Zig-zag prima del via in F6L | almeno −60% |
| P3 | Contatti con la 13 e la 15 prima del via in F6 (la famiglia di oggi) | almeno −30%, e i contatti di F6 in tutto non aumentano |
| P4 | Barche partite entro 15 s (F6 e F6L) | non meno di oggi meno 2 punti (oggi 85-86% in F6) |
| P5 | Partenze anticipate nelle regate intere | come i limiti di `collaudo_partenze.py` (esperti sotto il 20%, principianti sotto il 30%) e non più di oggi più 3 punti |
| P6 | Ritardo allo sparo e distanze di `collaudo_partenze.py` | i criteri di oggi passano |
| P7 | Barche in poppa sopra 4 nodi nella zona d'attesa (F6L) | almeno −80% |
| R1 | Torneo: distacco medio fra il pilota e i rivali esperti | entro ±10% di oggi (i rivali non diventano più facili né più difficili) |
| P8 | Distribuzione lungo la linea allo sparo (terzi), velocità allo sparo | solo riportati |
| V | Ale e Lucio, a occhio, in una regata vera | «meno confusione prima del via»; il file della regata letto con `leggi_regate.py` |

Le soglie non si cambiano dopo aver visto i numeri senza dirlo; un numero fuori fascia si riporta com'è.

## 6. Rischi

- **Partenze peggiori:** rivali lenti in attesa potrebbero arrivare tardi all'avvicinamento (P4, P6 lo guardano); se succede, T_AVV o la profondità della zona si spostano e lo si dice.
- **Rivali troppo passivi:** se rallentano sempre, il giocatore li supera prima del via con facilità; R1 e P8 lo guardano.
- **Tutti i confronti al bit delle regate cambiano** quando l'interruttore si accende: riferimenti nuovi per i collaudi delle regate (`regole_15_16`, `regola18`, `coach`, `storico_rivali`, `freccia`…) e misure di riferimento rifatte (voce 109).
- **Il giocatore resta libero di fare confusione:** la proposta cambia solo i rivali; i contatti fra il giocatore e un rivale calano solo se il rivale lo evita meglio.
- **Lega con la 138:** se la 43.1(a) passa anche per la 13, una barca costretta a virare da un rivale in torto non prende più la colpa. Le due voci si misurano separate.

## 7. Costo e ordine

Opus. Una sessione per il codice e la famiglia F6L, un giro «Misura» con le varianti di V_ATT (2, 2,5 e 3 nodi) tutte insieme, il giro completo a fine lavoro. Consiglio: prima di accenderla nel torneo, accenderla nell'allenamento e far giocare Ale e Lucio (criterio V).

**Da Ale serve:** il via (anche solo per F6L e la misura del gioco di oggi, che non toccano il gioco).
