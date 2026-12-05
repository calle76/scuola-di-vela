# Proposta: i rivali prima del via, guida a parte (voce 114 A)

*Fermata 1, 1° dicembre 2026 (Opus, in autonomia mentre Ale è assente); **riscritta il 4 dicembre** (Opus, gioco alla 1.4.0): costanti a due estremi, contatori degli errori, partenze anticipate, giuria nuova. Idea di Ale (1° dic): «due momenti staccati: partenza e regata, in cui i rivali sanno di dover aspettare e prepararsi per il via, cosa molto diversa dal cercare di arrivare alla boa il più velocemente possibile». Nata dall'oss. 158. Nessun codice nel gioco finché non c'è il via.*

## 1. Com'è oggi (letto in `js/regate.js`, `aiControl`; riletto il 4 dic sulla 1.4.0: il blocco della partenza non è cambiato)

- **La fase prima del via ha già un pezzo suo**, ma solo negli ultimi 45 s: punto d'attesa 1,5 lunghezze dietro la linea, frenata con la vela che sbatte (`hold`), simulazione della propria partenza quattro volte al secondo e partenza per essere sulla linea allo zero (1.0.16, `PROPOSTA-PARTENZE.md`).
- **Prima di −45 s** il rivale va verso un punto d'attesa 6 lunghezze dietro la linea **con la guida generale**, quella fatta per andare alla boa: bordi, poppa a piena velocità, virate e strambate quando servono. Nella regata di Ale (oss. 158) a −1:55 la Rossa scendeva in poppa a 6 nodi in mezzo alle altre.
- **Chi cede a chi** è la stessa logica della regata (`cedeAvv1b`): previsione a velocità costante rifatta a ogni passo, scostamento di rotta. Prima del via le barche sono lente, vicine e girano in tutte le direzioni: la previsione cambia di continuo e nasce lo zig-zag (10 nella regata di Ale in 3 minuti; voci 104 e 114).
- Le regole 15 e 16 nella guida dei rivali valgono solo dopo lo sparo (1.3.56); la giuria le applica sempre.
- **La giuria è cambiata dopo la prima stesura** (1.3.96-1.4.0): 43.1(a) per chi vira o cambia rotta costretta, «prova dello spazio» per la 16, 43.1(b) alla boa, esonero di chi è spinta da una terza. Vale anche prima del via, quindi i contatti di oggi si misurano di nuovo sulla 1.4.0 (le misure del banco qui sotto sono del 30 nov, sulla giuria vecchia).
- **Principianti ed esperti oggi** differiscono, nella partenza, solo nel margine sul via (`startM`: 1,5 ± 1,5 s contro 0,5 ± 0,5 s; nel torneo spostato dal tratto «partenza» del rivale, `aiTratti`). Tutto il resto del blocco è uguale per tutti.

**Cosa dice il banco (tappa 3, 30 nov, famiglia F6, 3 rivali da −45 s):** prima del via le regole più usate nei contatti sono la **15 (91) e la 13 (67) su 262**: barche che cambiano mure o virano nella zona d'attesa addosso a un'altra; circa **1 barca su 7 non parte entro 15 s** dal via; coppie incollate 5,8-7,2%. **La fase da −3 minuti a −45 s non è misurata da nessuno strumento** (F6 comincia a −45 s): è proprio quella dell'oss. 158.

## 2. Cosa dicono le fonti (lette il 1° dicembre)

- **F165 (MIT, derive):** non allontanarsi più di circa 30 s di navigazione dalla linea; scegliere una zona, un po' sopra la layline del punto dove si vuole partire, e **restarci orzando piano per tenere la posizione**; «non serve correre in giro»; da 1 minuto a 30 s prima avvicinarsi piano mure a dritta con un buco sottovento; poggiare e accelerare negli ultimi 5-10 s.
- **F169 (dispensa italiana):** la linea si divide in **tre settori** e si sceglie il settore, non il punto; mai agli estremi; le barche si dispongono su un arco più indietro della linea, più arretrato al centro; con linea corta o molte barche si arriva presto e si fanno sbattere le vele, poggiando ogni tanto per difendere il buco sottovento, **senza mai fermarsi del tutto**; buco sottovento «doppio» nell'ultimo minuto; per consumare tempo meglio orzare oltre la bolina e ripoggiare che rallentare; l'avvicinamento «classico» (lasco mure a sinistra e virata a 1,5-2 minuti) è quello di quasi tutti e finisce nella mischia.
- **F166 (Perry, match race, solo idee generali):** tre fasi (entrata, fase di mezzo, avvicinamento finale); sotto pressione **fermarsi** prua al vento invece di andare dritti più di 10 s.
- **F168 (Alberti):** non partire isolati; non avere troppo vicino una barca sottovento.
- **F167 e F15:** prima del via valgono le stesse regole di precedenza (10-16); la 21 solo dopo lo sparo.

## 3. Il modello più semplice plausibile

Prima dello sparo il rivale ha **tre stati**, con cambi solo per eventi precisi (è il primo pezzo della macchina a stati della 114):

1. **Attesa nel proprio settore** (dall'inizio a −T_AVV): la barca sta in una **corsia** sua, una striscia larga CORSIA m davanti al proprio posto di partenza (`startX`, già distribuiti lungo la linea), fra PROF_MIN e PROF_MAX lunghezze dietro la linea (F165: entro circa 30 s). Dentro la corsia **va piano**: bolina larga o traverso con la vela lascata, velocità massima V_ATT; arrivata a un bordo della corsia orza fino a fermarsi e riparte sulle altre mure (F169: consumare tempo orzando), **mai in poppa** dentro la zona d'attesa. Se è fuori dalla corsia ci torna con la guida di oggi ma con la vela regolata per V_ATT.
2. **Avvicinamento** (da −T_AVV a quando la simulazione dice di partire): come oggi verso il punto 1,5 lunghezze dietro la linea, mure a dritta (F165).
3. **Partenza**: come oggi (simulazione della partenza, accelerazione negli ultimi secondi). **Non si cambia**: è la parte che funziona e che i collaudi delle partenze misurano.

**Precedenze prima del via, un cambio solo:** quando prima dello sparo un rivale deve cedere, **non cambia rotta: rallenta** (lasca e orza verso il vento, come la frenata `hold` che esiste già) e lo tiene per almeno T_ISTERESI s e finché la distanza dall'altra non cresce. Cambiare rotta resta solo quando rallentare non basta (l'altra gli sta già addosso, sotto D_GIRA, o lui è sottovento e l'altra arriva da dietro). È quello che dicono F166 (fermarsi) e F169 (frenare e tenere la posizione), ed è ciò che toglie la causa dello zig-zag (rifare la previsione e girare di nuovo a ogni passo). In più, **niente virate né strambate volute** (cambi di bordo della corsia) se una barca è entro R_MAN nella direzione in cui si gira: è la causa dei contatti con la 13 e la 15 trovati dal banco.

**Con la giuria nuova:** rallentare invece di girare va d'accordo con la «prova dello spazio» (la giuria guarda se l'altra poteva tenersi lontana) e con la 43.1(a): chi ha la precedenza e la tiene senza cambiare rotta non prende colpe nuove. Il rischio è l'opposto: una barca che frena davanti a un'altra che la segue (regola 12, chi è dietro cede): la frenata si fa solo se nessuna barca è entro R_MAN a poppavia sulla stessa rotta, se no si gira come oggi.

**Cosa resta com'è:** il carattere aggressivo (punta chi è mure a sinistra) vale solo nell'avvicinamento; rientro dopo l'anticipo e regola 21 invariati; dopo lo sparo la guida di oggi.

### 3.1 Due estremi per ogni costante (via di Ale del 2 dic)

Ogni costante nuova ha due valori: **principiante (bravura 0)** ed **esperto (bravura 100)**; il valore usato è la media pesata con la bravura di partenza del rivale, `cP` da 0 a 100. **Finché la voce 82 non c'è**, `cP` viene dal livello di oggi: 0 per i principianti, 100 per gli esperti; il tratto «partenza» del torneo continua a spostare solo `startM`, come oggi (scelta di Claude: un solo numero cambia per volta, così le misure restano leggibili). La 82 metterà al posto di quello 0/100 la bravura vera.

| Costante | Principiante (0) | Esperto (100) | Da dove |
| --- | --- | --- | --- |
| T_AVV (inizio dell'avvicinamento) | 45 s | 45 s | il valore di oggi (1.0.16), uguale per tutti perché è la parte che funziona; F165 dice 30-60 s |
| PROF_MIN-PROF_MAX (zona d'attesa) | 4-9 lunghezze | 3-6 lunghezze | F165: entro circa 30 s di navigazione; il principiante sta più indietro e più largo (ipotesi nostra) |
| CORSIA | 2 volte lo spazio fra due posti vicini, al massimo 4 lunghezze | 1,6 volte, al massimo 3 lunghezze | ipotesi nostra: per l'esperto corsie che si sfiorano appena, per il principiante che si accavallano |
| V_ATT | 3,5 nodi | 2,5 nodi | ipotesi nostra («non serve correre in giro», F165); da provare per l'esperto 2 e 3 |
| T_ISTERESI | 1,5 s | 3 s | ipotesi nostra, come le prove della 104 («cedere qualche secondo in più dimezza i contatti alla boa») |
| R_MAN | 1,5 lunghezze | 3 lunghezze | ipotesi nostra: il principiante guarda meno intorno prima di virare |
| D_GIRA | 1 lunghezza | 1 lunghezza | ipotesi nostra: sotto, rallentare non basta per nessuno |

Il principiante resta **plausibile** (più veloce, più disordinato, guarda meno), non sbagliato per costruzione: gli errori di struttura (zig-zag, cedere per 90 s) si tolgono a tutti e due.

### 3.2 I contatori degli errori (senza effetto in acqua)

Da questa voce ogni rivale conta, regata per regata, i propri errori, e a fine regata si sommano nello storico (`stoAgg`, oggi conta solo i contatti totali). Campi nuovi, tutti a 0 nei salvataggi vecchi:

| Campo | Cosa conta | Fase (voce 82) |
| --- | --- | --- |
| `cPre` | contatti con colpa sua prima dello sparo | partenza |
| `ocs` | partenze anticipate (richiamo individuale) | partenza |
| `cDopo` | contatti con colpa sua dopo lo sparo, lontano dalle boe | navigazione |
| `cBoa` | contatti con colpa sua entro la zona della boa, e boe toccate | boe |
| `zz` | zig-zag: «ci ripensa» 3 volte in 10 s (stessa definizione del lettore del banco, tappa 1) | navigazione |

Solo colpe sue, non i contatti subiti. Si contano anche con l'interruttore spento: non toccano niente in acqua (criterio N0b). Nessuno li vede nel gioco finché non arriva la 82.

### 3.3 Partenze anticipate: dentro o fuori? (punto aperto del 2 dic)

**Consiglio di Claude: in questa voce si contano e si misurano, ma la guida non cambia.** Motivi: (1) sono «lasciate così» da Ale con la F147; (2) il dato che le fa sembrare troppe sono 7 partenze su 12 in tre regate, pochissime, e tutte a 0,01-0,02 s dallo sparo (cioè il margine `startM`, non un difetto della guida); (3) la 82 le userà come errore da cui imparare, e un principiante che parte presto è plausibile. **Se** la F6L e le regate intere danno i principianti sopra il 30% (il limite di `collaudo_partenze.py`) anche con la 114 A, si apre una voce piccola a parte (margine minimo sullo sparo), con le sue due fermate. Decide Ale.

**Interruttore `V114A`, spento di partenza:** a interruttore spento il gioco resta identico al bit (i contatori ci sono lo stesso, ma non cambiano niente).

## 4. Lo strumento: una famiglia nuova nel banco (F6L)

La F6 di oggi comincia a −45 s. Serve **F6L, l'attesa lunga**: da 4 a 6 rivali messi come all'inizio di una regata vera (gli stessi posti di partenza del gioco), da −150 s a 15 s dopo il via, guida vera; si contano contatti prima del via (colpa e regola), zig-zag (lettore della tappa 1), coppie incollate, barche in poppa sopra 4 nodi nella zona d'attesa, partenze anticipate, barche partite entro 15 s, distanza dalla linea e velocità allo sparo. Metà delle scene con rivali principianti, metà esperti, riportate separate. Semi nuovi: **23001-24200 per guardare, 24201-25400 per la conferma** (regola dei semi). **Primo passo, prima di ogni codice nel gioco: misurare il gioco di oggi (1.4.0) sugli stessi semi** (criterio T1); il gioco di oggi è salvato per versione (voce 109).

In più, sulle regate intere del giro «Misura» (torneo, 4 e 6 barche), il lettore delle regate (`tests/leggi_regate.py`) conta contatti e zig-zag prima del via.

## 5. Criteri (soglie scritte ora, attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Interruttore spento: `impronta1b.js`, `polare.js`, `raffiche_e_virate.js` e confronti al bit dei collaudi | identici |
| N0b | Contatori accesi, interruttore spento: le regate intere del giro «Misura» (450, semi della voce 109) | identiche al bit alla 1.4.0 |
| C1 | I contatori contano davvero: su 50 regate intere registrate, `cPre`, `ocs`, `cDopo`, `cBoa`, `zz` uguali a quelli contati dal file della regata (contatti col colpevole e richiami sono già nel file; a `leggi_regate.py` si aggiunge il conteggio per barca e per fase, lo zig-zag c'è già); e almeno 20 errori in tutto (se no il controllo non ha misurato niente) | uguali, ≥ 20 |
| T1 | Lo strumento vede: nel gioco di oggi, F6L ha almeno 50 contatti prima del via e almeno 50 zig-zag per gruppo | se no, F6L va rifatta prima di misurare |
| P1 | Contatti prima del via in F6L (rivali fra loro) | almeno −40% rispetto a oggi, in guardia e in conferma, sia principianti sia esperti |
| P1b | Contatti prima del via: esperti meno dei principianti | sì, in tutti e due i gruppi di semi (altrimenti i due estremi non servono) |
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
- **Giuria cambiata dopo il 30 nov:** le misure di oggi del banco F6 sono sulla giuria vecchia; i confronti si fanno solo sulla 1.4.0 rimisurata.
- **Regola 12 nelle frenate:** chi frena con una barca dietro potrebbe far prendere colpe a quella (vedi §3); P1 e i verdetti per regola lo guardano.
- **Il salvataggio cambia** (campi nuovi nello storico): i salvataggi vecchi devono aprirsi con i contatori a 0; si prova con un salvataggio della 1.4.0.

## 7. Costo e ordine

Opus. Tre passi: (1) F6L e misura del gioco di oggi (non toccano il gioco); (2) contatori (versione nuova, gioco identico in acqua); (3) la guida nuova sotto `V114A`, un giro «Misura» con le varianti di V_ATT dell'esperto (2, 2,5 e 3 nodi) tutte insieme, il giro completo a fine lavoro. La pulizia degli interruttori (112) resta con la 114, non con questa. Consiglio: prima di accenderla nel torneo, accenderla nell'allenamento e far giocare Ale e Lucio (criterio V).

**Da Ale serve:** il via (anche solo al passo 1, che non tocca il gioco) e la scelta sulle partenze anticipate (§3.3: consiglio «contarle, non cambiarle»).

## Esito del passo 1 (4 dicembre 2026, Opus; il gioco non cambia)

Strumento: `tests/banco_f6l.py`. Per ogni seme una regata del torneo con preparazione di 3 minuti; i rivali corrono da −180 s a +15 s e la barca del giocatore è portata 5 km lontano. Il seme sceglie (scelte fatte prima di misurare, dichiarate nell'intestazione dello script):
- livello: principianti o esperti;
- 3 o 5 rivali (i due in più sono copie dei tratti dei primi due);
- bastone o triangolo;
- vento: 8 direzioni, 10 o 12 nodi.

**Si parte da −180 s, non da −150 s come diceva il §4:** è l'inizio vero della preparazione.

**Misura della 1.4.0, semi 23001-24200 (gruppo di guardia), giro 47412731970, 1200 regate, nessun errore della pagina:**

| Gruppo | Contatti prima del via (a regata) | Zig-zag prima del via (a regata; quanti prima di −45 s) | Oltre la linea allo sparo | Partite entro 15 s | Poppa sopra 4 nodi prima di −45 s (s a barca) | Allo sparo: distanza dalla linea, nodi (mediane) |
| --- | --- | --- | --- | --- | --- | --- |
| principianti, 3 rivali | 158 (0,53) | 560 (1,87; 497) | 6,7% | 88,2% | 10,4 | 3,8 m, 4,7 |
| principianti, 5 rivali | 735 (2,45) | 2266 (7,55; 2054) | 6,3% | 72,4% | 8,2 | 6,9 m, 1,2 |
| esperti, 3 rivali | 101 (0,34) | 494 (1,65; 451) | 5,4% | 92,6% | 10,4 | 3,1 m, 4,4 |
| esperti, 5 rivali | 546 (1,82) | 1814 (6,05; 1652) | 6,0% | 79,1% | 7,8 | 6,8 m, 0,8 |
| tutti | 1540 (1,28) | 5134 (4,28; 4654) | — | 81,2% | 8,9 | 5,9 m, 2,1 |

- **T1 (lo strumento vede):** 1540 contatti e 5134 zig-zag, soglia 50 per gruppo: **passato** (anche ognuno dei quattro gruppi supera 50).
- **Per regola, i contatti prima del via:** 15 (606), 11 (492), 10 (258), 13 (160), 16 (23), 12 (1). Il banco del 30 nov (F6, da −45 s, giuria vecchia) aveva 15 e 13 in testa.
- **Il 91% degli zig-zag prima del via cade prima di −45 s**, nella fase che oggi usa la guida generale: è proprio la parte che la 114 A cambia.
- **Partenze anticipate:** oltre la linea allo sparo il 5-7% (la colonna «ocs» dello strumento contava anche chi passa fuori dalla linea dopo lo sparo: 13,0%, non è la definizione giusta; da qui si usa il contatore del gioco, passo 2). Nei limiti di `collaudo_partenze.py`.
- **Con 5 rivali la partenza è cattiva anche per gli esperti:** allo sparo, a metà della flotta mancano 7 m alla linea e la velocità è sotto 1 nodo; dopo 15 s, il 21-28% non ha ancora tagliato la linea. Il criterio P4 lo guarda.

## Passo 2: i contatori (1.4.1, in corso)

Codice in `js/regate.js` (sottosezione «contatori degli errori dei rivali»), patch anche in `sperimentale/voce-114a/contatori.patch` per il giro delle regate intere. Prima prova, 8 semi F6L (23001-23008) in Chromium:
- **1.4.0 e 1.4.1 danno regate identiche** (tutte le misure del banco uguali);
- **contatori e banco danno gli stessi numeri** sui contatti prima del via (21 su 21) e sugli zig-zag prima del via (30 su 30). Il banco li conta per un'altra strada, in Python, sulle traiettorie;
- **N0b, passato:** le 450 regate intere (`sperimentale/regola-17/misura_r17.py --conf m4 --lungo`, semi 5451-5600, giro 47413794539) sono identiche carattere per carattere con e senza contatori (994 righe). Le correzioni venute dopo (sotto) toccano solo il modo di contare gli zig-zag, che non entra nella guida.
- **C1** (`tests/collaudo_contatori.py`, 54 regate lunghe del torneo, semi 25501-25518): rivale per rivale, i contatori del gioco contro i conteggi fatti dal file della regata.
  - **Primi tre giri inutili, per difetti del collaudo:** dal file contava zero, perché nel file le barche hanno la sigla (il colore) e nel gioco il nome. Corretto; lezione in `METODO.md`.
  - **Dopo la correzione** (giro 47416810469): contatti prima dello sparo 21 = 21, contatti dopo 23 = 23, partenze anticipate 11 = 11, **uguali rivale per rivale**. Zig-zag 303 contro 308.
  - **Tre correzioni dichiarate al contatore degli zig-zag**, fatte dopo aver visto i numeri: l'episodio va prima o dopo lo sparo secondo il primo cambio, come il lettore; la barca si guarda negli istanti delle righe del file (ogni 6 passi, sfasati di 2); la prua si arrotonda al grado, come nel file.
  - **Ultimo giro** (47417715526): totali uguali (363 = 363; zig-zag prima del via 75 contro 74, dopo 233 contro 234), ma **23 rivali su circa 190 hanno uno zig-zag in più o in meno** del file. **C1 non passato per gli zig-zag**: la soglia era «uguali». Contatti e partenze anticipate passano.
  - **Cosa ne segue (scelta di Claude):** il contatore resta così. Per la voce 82 conta la somma di una stagione, e lì la differenza è sotto l'1%. Non cerco oltre la causa (regola «niente diagnosi lunghe su chi non passa di poco»).

## Passo 3: prima prova della guida nuova (4 dicembre 2026, non entrata)

Patch `sperimentale/voce-114a/v114a.patch` (corsia d'attesa, frenata di chi cede, costanti del §3.1 così come scritte). Banco F6L sui semi di guardia 23001-24200, giro 47425710652; nel gioco non cambia niente.

| | 1.4.1 | con la guida nuova | criterio |
|---|---|---|---|
| contatti prima del via, tutti | 1540 | **2083 (+35%)** | P1: −40% → **no** |
| di cui regola 10 (mure opposte) | 258 | **957** | |
| zig-zag prima del via | 5134 | 5142 (uguale) | P2: −60% → **no** |
| poppa sopra 4 nodi prima di −45 s, esperti | 21020 s-barca | 5338 (−75%) | P7: −80% → no, di poco |
| poppa, principianti | 21654 | 23496 (+9%) | P7 → **no** |
| partite entro 15 s | 81,2% | 84,5% | P4 → sì |
| partenze anticipate | 13,0% | 11,9% | |

**Causa probabile (da verificare):** nella corsia tutti vanno al traverso alternando le mure nella stessa fascia di profondità, quindi si incrociano a mure opposte (regola 10 quasi quadruplicata). I principianti, con la corsia più larga e profonda, ci entrano poco e restano come prima. Gli zig-zag non calano perché la frenata vale solo per chi cede e i cambi di «cede a» restano.


## Passo 3: seconda versione, attesa su una mura sola (5 dicembre 2026, Opus, in autonomia; non entrata)

**Fonti, prima di scrivere (via di Ale: «cerca come si aspetta davvero»).** Riletta F165 (MIT) nel testo: il primo dei tre modi è «di bolina lenta, orzando, **mure a dritta**», da una zona entro 30 s di navigazione dalla linea, «non serve correre in giro», restare nella zona orzando piano. F169: arrivare presto e far sbattere le vele senza mai fermarsi del tutto. Le pagine di allenatori trovate in rete (Wind Check, Sailjuice, manuale OK) non si aprono (403 o 404); una sola letta (dispensa FFV in inglese), senza niente sull'attesa. Nessuna fonte dice che chi aspetta alterni le mure: la prima versione lo faceva, ed era la causa dei contatti a mure opposte.

**Il modello (patch `sperimentale/voce-114a/v114b.patch`, la prima resta in `v114a.patch`).** Stesse costanti del §3.1, stessa frenata di chi cede. Cambia la zona: un rettangolo davanti al proprio posto, spostato di lato come il punto d'attesa di oggi; ci si entra dall'angolo dietro a destra (guardando il vento) e da lì si risale piano mure a dritta; nella metà sinistra o vicino al bordo verso la linea si orza fino a fermarsi (vela lasca). Niente virate né strambate dentro la zona; uscendo di poco si resta a dritta, si rifà l'entrata solo se spinti a più di 4 lunghezze. A −45 s si va dalla zona al punto d'attesa vicino alla linea sempre a dritta. **Due ritocchi fatti dopo una sonda su 16 semi di guardia (23001-23016) e prima del giro, dichiarati:** prima c'era un giro di rientro a ogni uscita dalla zona e a −45 s si tornava al punto lontano di oggi (6 lunghezze); tutte e due facevano incrociare a mure opposte.

**Misura: banco F6L, semi di guardia 23001-24200, giro 47433509336 (1.4.1 dal riferimento salvato `tests/misure-salvate/v1.4.1/`).** Semi di conferma non toccati: si misurano solo se la guardia passa.

| | 1.4.1 | v2 (una mura) | criterio | esito |
|---|---|---|---|---|
| contatti prima del via, principianti | 893 | 478 (−46%) | P1: −40% | sì |
| contatti prima del via, esperti | 647 | 551 (−15%) | P1: −40% | **no** |
| esperti meno dei principianti | sì (647 < 893) | no (551 > 478) | P1b | **no** |
| zig-zag prima del via | 5134 | 1523 (−70%) | P2: −60% | sì |
| poppa sopra 4 nodi prima di −45 s | 42674 s-barca | 3320 (−92%; principianti −97%, esperti −87%) | P7: −80% | sì |
| partite entro 15 s | 81,2% | 76,4% (−4,8 punti) | P4: non oltre −2 punti | **no** |
| contatti con la regola 10 | 258 | 408 | — | peggio |
| oltre la linea allo sparo | 6,5% / 5,8% (princ./esp.) | 6,7% / 5,4% | — | uguale |
| «ocs» del banco (anche chi passa fuori dalla linea dopo lo sparo, §passo 1) | 13,0% | 26,7% | — | raddoppiato, causa non cercata |
| allo sparo, esperti con 5 rivali: distanza e nodi (mediane) | 6,8 m, 0,8 | 4,4 m, 2,9 | P8, riportato | — |

**Seconda versione non passata (P1 esperti, P1b, P4).** Come chiesto da Ale, dopo due versioni mi fermo.

**Cosa ho capito.**
1. **Aspettare su una mura sola fa quello che le fonti promettono per la confusione «di movimento»:** zig-zag −70%, poppa veloce quasi sparita, contatti dei principianti −46%. È la parte giusta e conviene tenerla.
2. **I contatti che restano nascono soprattutto prima di −45 s e mentre le barche raggiungono la zona** (sonda sui 16 semi: in 8 contatti su 11 una delle due stava ancora entrando nella zona, in 5 di questi mure a sinistra, e in 7 l'altra era ferma nella sua); per gli esperti i contatti prima di −45 s restano quasi gli stessi (402 → 385). Una barca ferma che deve cedere (regola 11 o 15) non riesce a scansarsi.
3. **La causa di fondo non è nella guida dell'attesa ma nell'inizio della preparazione:** a −180 s le barche nascono in punti a caso 38-80 m dietro la linea (`startSpots`), mentre il loro posto sulla linea (`slots`, in `js/regate.js`) è **sorteggiato a parte**, senza guardare dove nascono. Quindi mezza flotta attraversa il campo per raggiungere il proprio posto, e lo fa con la guida generale. Vale anche nella 1.4.1, e spiega perché lì il 91% degli zig-zag cade prima di −45 s.
4. **Gli esperti stanno peggio perché la loro zona è più stretta e più vicina alla linea** (3-6 lunghezze, corsia di 12,6 m con posti a 14 m): con 5 rivali le zone si toccano e chi entra passa in quella del vicino.
5. **Meno partite entro 15 s:** con la v2 le barche arrivano dalla zona alla linea più presto e aspettano ferme più a lungo; allo sparo sono più vicine e più veloci (esperti con 5 rivali: 4,4 m e 2,9 nodi contro 6,8 m e 0,8), ma più barche non tagliano entro 15 s e il conteggio «ocs» del banco raddoppia: probabilmente barche che finiscono fuori dagli estremi. Ipotesi, non verificata.

**Cosa proporrei per una terza versione (decide Ale; nessun codice finché non c'è il via):** (a) **assegnare il posto sulla linea in base a dove la barca nasce** (ordinati da sinistra a destra), così nessuno attraversa il campo: è un cambio piccolo, fuori dalla guida, e da misurare prima da solo sulla 1.4.1 (forse toglie già buona parte dei contatti prima di −45 s); (b) poi la v2 sopra, con la zona degli esperti non più stretta di quella dei principianti (la differenza fra i due resta nella velocità e nella frenata); (c) per P4, guardare dove finiscono le barche che non partono entro 15 s prima di cambiare l'avvicinamento.

## Passo 3: terza strada (5 dicembre 2026, via di Ale «114 A prova terza strada»; non entrata)

Due patch misurate insieme sul banco F6L, semi di guardia 23001-24200, 1.4.1 dal riferimento salvato:
- **`v114c-posti.patch`** (giro 47437340715): solo il posto sulla linea dato secondo dove la barca nasce, da sinistra a destra (il sorteggio resta, per non cambiare le estrazioni dopo);
- **`v114d.patch`** (giro 47437345662): i posti nuovi più l'attesa a dritta della seconda versione, con la zona degli esperti larga come quella dei principianti (`CORSIA` 2 e `CORSIA_MAX` 4 lunghezze invece di 1,6 e 3; cambio dichiarato prima del giro).

| | 1.4.1 | solo posti (c) | posti + attesa a dritta (d) | criterio | esito di (d) |
|---|---|---|---|---|---|
| contatti prima del via, principianti | 893 | 940 | 401 (−55%) | P1: −40% | sì |
| contatti prima del via, esperti | 647 | 668 | 547 (−15%) | P1: −40% | **no** |
| esperti meno dei principianti | sì | sì | no (547 > 401) | P1b | **no** |
| zig-zag prima del via | 5134 | 5257 | 1300 (−75%) | P2: −60% | sì |
| poppa sopra 4 nodi prima di −45 s | 42674 | 43419 | 3469 (−92%) | P7: −80% | sì |
| partite entro 15 s | 81,2% | 80,6% | 77,5% (−3,7 punti) | P4: non oltre −2 | **no** |
| regola 10 | 258 | 278 | 428 | — | peggio |

**I posti dati secondo dove si nasce non servono** (contatti +4%): l'ipotesi del punto 3 della seconda versione era sbagliata, o almeno non è la causa che conta. La terza strada non passa negli stessi punti della seconda. **Mi fermo qui sulla 114 A** (tre tentativi; la regola di Ale era fermarsi dopo due).

**Cosa ho capito in più (sonda su 40 semi di guardia, 23001-23040, con la patch d, 19 contatti prima del via):**
- **Negli esperti 5 contatti con la regola 10 hanno una barca già nella zona,** una delle due girata mure a sinistra (prua da 24° a 108° dal vento sul lato sinistro). Dentro la zona la guida chiede sempre mure a dritta; a girarle è il cedere: la frenata (`frena114`) si annulla se una barca è «dietro sulla stessa rotta» entro `R_MAN`, e allora si cede come oggi, cambiando rotta (`cedeAvv1b`), anche fino a virare o strambare. **`R_MAN` vale 3 lunghezze per gli esperti e 1,5 per i principianti:** l'esperto rinuncia a frenare il doppio delle volte. È la spiegazione più probabile di P1 e P1b, ma non è verificata.
- **Una barca ferma che deve cedere non si scansa** (2 dei 19 contatti: la colpevole era ferma, sotto 0,6 nodi).
- **Restano le entrate nella zona:** in 10 dei 19 contatti, prima di −45 s, una delle due non era ancora entrata.

**Se si volesse riprovare (decide Ale), l'idea più piccola e misurabile:** nella zona chi cede frena sempre, senza l'eccezione della barca dietro (`R_MAN`), e se è ferma e deve cedere poggia restando a dritta invece di girare. È un cambio di una riga; da provare prima con un giro solo, sugli stessi semi di guardia.

## Passo 3: quarta prova, «nella zona chi cede frena sempre» (5 dicembre 2026, via di Ale «prova l'idea»; non entrata)

Patch `sperimentale/voce-114a/v114e.patch` = `v114d` più due cambi: nella zona d'attesa chi cede frena anche con una barca dietro (niente eccezione `R_MAN`), e se è già ferma poggia restando a dritta con la vela regolata. Banco F6L, semi di guardia, giro 47469281110.

| | 1.4.1 | terza (d) | quarta (e) | soglia | esito |
|---|---|---|---|---|---|
| contatti prima del via, principianti | 893 | 401 | 417 (−53%) | −40% | sì |
| contatti prima del via, esperti | 647 | 547 | 530 (−18%) | −40% | **no** |
| esperti meno dei principianti | sì | no | no (530 > 417) | P1b | **no** |
| zig-zag prima del via | 5134 | 1300 | 1364 (−73%) | −60% | sì |
| partite entro 15 s | 81,2% | 77,5% | 77,8% (−3,4 punti) | non oltre −2 | **no** |

**Quasi identica alla terza: l'eccezione della barca dietro non era la causa che conta** (la sonda locale su 40 semi dava già 24 contatti contro 19). La spiegazione del punto «Cosa ho capito in più» qui sopra è quindi **smentita**. Quattro prove, nessuna passa P1 per gli esperti e P4; tutte passano P2 e P7.

**Cosa resta vero dopo quattro prove:** aspettare a dritta toglie gli zig-zag e la poppa veloce, e dimezza i contatti dei principianti; gli esperti restano intorno a −15/−18% e partono un po' peggio. Non so ancora perché gli esperti non migliorano: una differenza che non ho toccato è la profondità della zona (3-6 lunghezze contro 4-9 dei principianti) insieme agli altri parametri di `aiParams` (gli esperti stringono di più il vento e hanno più `react`). **Consiglio di Claude:** fermare la 114 A come voce a sé e riprenderla dentro la 114 (macchina a stati), dove la partenza diventa uno stato; tenere la patch `v114e` come punto di partenza. Decide Ale.
