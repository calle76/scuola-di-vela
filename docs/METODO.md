# Metodo di lavoro

Scritto il 25 ottobre 2026. Raccoglie la successione di lavoro che il progetto ha scoperto strada facendo e le dà i nomi che usa lo sviluppo professionale di giochi. Vale anche per i progetti futuri. Le regole di dettaglio per Claude Code restano in `CLAUDE.md`; le decisioni prese stanno in `DECISIONI.md`.

## 1. Il principio

**Si decide prima quello da cui dipendono più cose, perché cambiarlo dopo costa di più.**

Esempio del progetto: la 1.0.6 ha cambiato la resistenza dello scafo e gli avversari hanno cominciato a superare la linea allo sparo (dal 22-32% all'83%), perché frenavano a una distanza fissa; la 1.0.11 (bolina) ha reso da correggere tre passi delle lezioni. Da lì la regola «prima la barca, poi il resto» (17 ottobre 2026).

## 2. Le fasi

| Fase | Cosa si fa | Cosa è vietato | Nel progetto |
| --- | --- | --- | --- |
| **Idea** | Una pagina: cos'è il gioco, per chi, i principi che non si toccano (i «pilastri») | — | `PROGETTO.md` |
| **Preproduzione** | Prototipi usa e getta per togliere prima il rischio più grosso | Costruirci sopra contenuti | `sperimentale/` (fiocco) |
| **Fetta verticale** | Un pezzo piccolo ma completo, dall'inizio alla fine | Allargarsi ad altri livelli | La 1.0 (livello 1 fino all'attestato) |
| **Sistemi** | Fisica e regole del livello, poi congelamento con l'impronta | Scrivere lezioni o tarare medaglie | Barca dell'1b, 1.0.24-1.0.46 |
| **Produzione** | Avversari, manovre, lezioni, menu sopra i sistemi congelati | Toccare la fisica senza una ragione forte e dichiarata | 1b dopo il 23 ottobre |
| **Alfa** | Tutte le funzioni del livello ci sono, anche grezze | Aggiungere funzioni nuove | da definire per l'1b (§5) |
| **Beta** | Tutti i contenuti ci sono; si correggono solo difetti e testi | Aggiungere contenuti | da definire per l'1b (§5) |
| **Taratura** | Numeri, difficoltà, tempi delle medaglie | Cambiare sistemi o contenuti | «Per ultimi i tempi delle medaglie» |
| **Uscita** | Versione pubblicata per chi gioca (Lucio) | — | Tag della versione, `main` |

Ogni livello nuovo ripete la successione da «Preproduzione» in poi.

## 3. Quando decidere

Si decide **all'ultimo momento responsabile**: il più tardi possibile, ma prima che il costo di non aver deciso cominci a salire. In pratica:

- **Decisioni ad alto costo di cambiamento: presto.** Piattaforma e motore; comandi; unità e convenzioni (gradi, metri, nodi, verso degli angoli); formato dei salvataggi; modello fisico di base; contenuti come dati e non come codice; struttura dei livelli; regole legali.
- **Decisioni a basso costo: tardi.** Testi, numeri, soglie, aspetto grafico, ordine delle lezioni, punteggi.

Ogni decisione presa va in `DECISIONI.md` con il suo costo di cambiamento. Prima di aprire un livello nuovo si rileggono le righe ad alto costo.

## 4. Revisione a fine tappa

Dopo ogni congelamento, traguardo o livello: mezz'ora, tre domande, risposte scritte in fondo a questo file (§7).

1. Cosa ha funzionato e va tenuto?
2. Cosa ci ha fatto rifare lavoro, e perché?
3. Quale regola aggiungiamo (a `CLAUDE.md`, a questo file o a `DECISIONI.md`)?

## 5. Traguardi con nome

Ogni livello ha tre traguardi, decisi **prima** di cominciare la produzione:

- **alfa:** l'elenco delle funzioni che devono esserci;
- **beta:** l'elenco dei contenuti che devono esserci;
- **uscita:** taratura fatta, collaudi verdi, prova a mano, tag.

**Proposta per l'1b [da decidere con Ale]**, dall'ordine di `archivio/ROADMAP.md`:
- *1b alfa:* avversari con la barca dell'1b, torneo T2, replay semplice, menu, attestato e brevetto dell'1b;
- *1b beta:* lezioni brevi dell'1b scritte e giocabili;
- *1b uscita:* tempi delle medaglie, collaudi, prova a mano di Ale e di Lucio.

## 6. Abitudini che rendono il lavoro fluido

- **Un solo fronte aperto** alla volta; il resto va in `STATO.md`, «Prossimo lavoro».
- **`main` sempre giocabile:** si committa solo con collaudi verdi e versione chiusa (`CLAUDE.md`, «Git»). Niente rami per compito: per un progetto con una persona e Claude Code complicherebbero più di quanto aiutano (decisione del 26 ottobre 2026).
- **Strumenti interni prima del lavoro ripetitivo:** laboratorio, registratore, pilota dei collaudi. Se un controllo si fa a mano più di tre volte, si chiede a Claude Code uno strumento.
- **Un giocatore con gli occhi nuovi** a ogni beta: Lucio non verifica la vela, ma se si perde in una lezione la lezione non è chiara.
- **Grafici invece di tabelle** quando si confrontano due versioni (Python con matplotlib).
- **La lista delle cose da fare sta nel repository** (`STATO.md`), così la leggono anche le chat; in `RIPARTI-DA-QUI.md` resta solo quello che non può andare su GitHub.

## 7. Revisioni fatte

(la revisione di fine tappa non è ancora stata fatta; le lezioni di metodo, voce per voce, sono sotto)

## Una lezione a ogni voce (Ale, 29 novembre 2026: «vedi come ottimizzare ogni volta che si impara»)

A ogni voce chiusa (e a ogni errore che costa un giro in più) Claude scrive **una riga** qui sotto: cosa ha fatto perdere tempo o crediti e cosa cambia da subito. Il cambio si applica nello stesso momento: uno strumento nuovo in `tests/`, una riga in `CLAUDE.md`, una nella memoria. Una lezione che resta solo scritta non conta.

| Data | Cosa è successo | Cosa cambia |
| --- | --- | --- |
| 29 nov | Collaudi lunghi lanciati sul PC per abitudine (Ale: «non doveva farli GitHub?») | Sul PC solo i controlli veloci; il resto su GitHub (memoria) |
| 29 nov | 12 mutanti lanciati come 12 giri interi: 96 lavori, 3 ore di coda su GitHub (circa 20 lavori insieme) | Giri mirati con `patch` e `solo`; giro completo a fine blocco (`CLAUDE.md`) |
| 29 nov | `controlli.yml` si fermava al primo rosso (bash di GitHub con `-e`): un giro rifatto | Nei file di GitHub ogni comando che può fallire si scrive con `\|\| e=$?`; un mutante prova ogni controllo nuovo prima di fidarsi |
| 29 nov | Criterio V2 della 116 impossibile (regola delle colpe chiesta anche nelle regate senza contatti): un giro rosso per niente | Rileggere ogni criterio chiedendosi «può essere vero in tutti i casi?» prima di lanciare |
| 29 nov | Lo script per leggere i registri dei giri riscritto ogni volta, e gli indirizzi dei registri scoperti per tentativi | `tests/leggi_giro.sh` (giro, pezzi, rossi, G6, riepilogo) con gli indirizzi scritti in cima |
| 29 nov | Un segnaposto («RISULTATI_DA_SCRIVERE») è entrato nel `CHANGELOG.md` della 1.3.86 col commit, e un'intestazione di `STATO.md` rovinata da una sostituzione automatica | Segnaposti sempre in MAIUSCOLO_CON_TRATTINI; prima di ogni commit `git diff --cached \| grep -E '[A-Z]{3,}_[A-Z_]{3,}'`, e le righe cambiate da uno script si rileggono |
| 29 nov | I registri di GitHub stavano anche su indirizzi `productionresultssa31-32`, fuori dall'elenco: due giri letti a metà | `leggi_giro.sh` dice di dichiarare da 0 a 39 |
| 29 nov | Voce 111: il caso noto (L4) non preso dai conti scritti prima; conto nuovo aggiunto dopo aver visto | Mettere nei criteri almeno un caso noto preso da una regata vera, e provarlo **prima** di scrivere gli altri conti |
| 29 nov | Voce 123: il criterio C5 diceva «confronti al bit identici», ma la correzione cambia apposta le regate con un mucchio: tre rossi da spiegare dopo, e quattro giri mirati separati per lanciare i collaudi legati | Nei criteri si scrive prima quali confronti possono cambiare e come si spiega ogni regata diversa (contatti e `R.giriSpinta` prima e dopo); `lancia_tutti.sh --solo a,b,c` mette tutti i collaudi legati in un giro solo |
| 29 nov | Voce 124: controllo nuovo e controprova del suo mutante lanciati insieme, verdetto in un'ora | Ogni controllo nuovo nasce con il giro del suo mutante nello stesso momento |
| 30 nov | Voci 122+108: misurate A+B insieme, poi solo A e solo B in un secondo giro: due ore in più per sapere quale parte causava cosa | Le varianti di una proposta in più parti si lanciano tutte nello stesso giro fin dall'inizio (insieme e ciascuna da sola) |
| 30 nov | Voce 122: il primo criterio sul caso di Ale si basava sul file ripassato in `contacts()`, che sotto 0,3 m non è affidabile (M1 e M2 non si rifacevano) | Per i casi presi dalle regate vere si usa prima `tests/leggi_regate.py` (legge il file com'è) e il ripasso solo per la colpa |
| 30 nov | Voce 127: un collaudo che misura suoni veri in tempo reale chiedeva tutte e 3 le misure sopra la soglia; una al limite faceva rosso a caso | Nei collaudi con misure rumorose il criterio è sulla mediana, con un minimo per ogni misura, e nasce con la controprova di un mutante |
| 30 nov | Voce 126: il collaudo della finale con l'amico, corso davvero in due browser a turno, ha trovato in una prova un errore (finestra a regate finite e file mancante) e due sforamenti del pannello che a leggere il codice non si vedevano | Le funzioni a più giocatori si collaudano facendo il giro intero dello scambio dei file, non solo il primo passo |
| 30 nov | Banco tappa 3: il controllo c5 (scena specchiata, stessa colpa) dava «falliti» che erano la giuria giusta: con mure diverse lo specchio scambia chi deve cedere | Ogni controllo di coerenza nasce col suo dominio scritto (quando vale e quando no), e si guarda a mano il primo fallito prima di contarlo |
| 30 nov | `allenamento` A7 S4 rosso con un messaggio che mostrava solo le condizioni giuste: la causa (pilota fuori dalla finestra) non si vedeva | Il messaggio di un controllo stampa tutte le condizioni che verifica, non solo alcune |
| 30 nov | 1.3.93: il «Codice per la finale» era nascosto in «Stagione → Con un amico» (e sparito col Nazionale scelto): Ale non lo trovava. In più `finale_amico` K7 era rosso dalla 1.3.92 (Bacheca) e non era fra i rossi noti di `STATO.md` | Una funzione nuova si collauda partendo dalla finestra dove il giocatore la cerca, non dal pulsante che ne apre il codice; leggendo un giro completo, ogni rosso non noto si nomina in `STATO.md` |
| 30 nov | Voce 137: nella proposta avevo messo segni sull'acqua per far vedere i salti; letta per intero una fonte (F160), i salti di direzione sull'acqua si leggono male e si guardano le barche davanti. Le fonti viste solo nei risultati di ricerca non bastano per disegnare una cosa | Prima della Fermata 2 si leggono per intero (o a capitoli) le fonti che reggono una scelta di disegno o una costante; più tornate di ricerca con parole diverse, anche in italiano e negli articoli scientifici |
| 4 dic | Voci di pulizia nate da un'idea («togli gli interruttori», «rifai i testi») scritte senza guardare chi li usa: la 131 era già fatta dalla 1.3.83 e la 112 avrebbe rotto banco e quattro mutanti | Prima di mettere in lista una pulizia: `grep` di chi usa la cosa e del `CHANGELOG.md`; la voce nasce con l'elenco dei suoi usi |
| 4 dic | Voce 139: nel primo giro del banco dei casi lo specchio dava la colpa all'altra barca nelle scene a mure diverse (giusto: specchiando si scambiano le mure e la 10 non è simmetrica), e il mutante con la 10 rovesciata lasciava la colpa giusta in 2 scene su 8, ma per la 16 | Prima di usare una trasformazione come controllo (specchio, passo avanti) si verifica che il regolamento non cambi sotto di essa; un banco di giuria confronta sempre colpa **e** regola. Applicato: specchio solo a mure uguali, `collaudo_casi` confronta tutte e due |
| 4 dic | Voce 138: la famiglia F1v rifatta due volte prima che lo strumento vedesse i casi di G2 (con l'altra di bolina chi vira se ne allontana: nessun contatto possibile); e la scena del caso di Ale costruita «perché il contatto ci sia» spostava proprio la grandezza che la 138 misura | Prima di correre un banco, una prova di 20-40 semi sul PC che conti i casi di ogni fascia dei criteri (T1); una scena presa da una registrazione segue il file (prue e velocità ogni 0,25 s), e ogni ritocco si controlla sulla grandezza che il criterio misura |
| 4 dic | Voce 140 A: una costante nuova `ESAME` c'era già in `contenuti.js` (i file di `js/` condividono i nomi): la pagina non partiva e un giro veloce su GitHub è andato tutto rosso | Prima di lanciare un giro con una patch: la pagina caricata sul PC in Chromium e Firefox senza errori (10 s), e i nomi nuovi cercati con `grep` in tutto `js/` |
| 4 dic | Voce 140 A: «la giuria esamina» fatto la prima volta rimandando anche la penalità: 10 collaudi rossi (invarianti, giri, semaforo, regola21…) perché la penalità è stato del gioco, non solo testo. | Quando si rimanda qualcosa al giocatore, si rimanda **solo quello che si vede**: lo stato (penalità, debito, classifica) cambia subito come prima. |
| 4 dic | 1.3.98: la giuria nuova era stata misurata su scene costruite e regate simulate, non sui contatti veri di Ale; lì è uscito subito un difetto della 138 (4 casi su 54) che il banco F1v non poteva vedere (la barca che manovra aveva sempre la precedenza da tanto). | **Ogni cambio della giuria si rigiudica anche sulle registrazioni** (`tests/rigiudica_registrazioni.py`, pochi minuti sul PC), prima del commit. |
| 4 dic | 1.3.99 (140 B): il criterio B1 chiedeva «concorda» su una scena disegnata a occhio (c93b), con la boa in un punto che decide il verdetto; il modello ha dato 11 su 16 e la diagnosi ha mostrato che le 5 sbagliate dipendono da dove sta la boa rispetto alla prua. | Quando una scena del banco decide su un dettaglio del disegno (posizione della boa, istante dell'orzata), **scriverlo nella scena prima di misurare** e dare anche una soglia sulle varianti che il modello giudica davvero, non solo sull'esito. |
| 4 dic | 139b: una scena (caso 25) ritoccata tre volte per far nascere il contatto; dalla seconda stesura in poi i verdetti erano già sotto gli occhi. | Una scena che non dà il contatto del caso **alla prima o seconda stesura** si lascia fuori e si dice perché; i ritocchi si fanno guardando solo `--righe` (traiettorie), mai `--dettaglio` (verdetti). |
| 4 dic | 1.4.0 (140 C): due punti del codice davano per scontato che il colpevole fosse una delle due barche che si toccano (messaggio al giocatore, registro `contLog.g`): il banco vedeva la colpa sbagliata anche a giuria giusta. | Quando una regola nuova allarga chi può essere colpevole, prima di misurare cercare (`grep`) tutti i punti che ricavano il colpevole dalla coppia (`=== A ? i : j`, `other`). |
| 4 dic | 139c: regola «due stesure, solo traiettorie» applicata dall'inizio; le scene si sono chiuse in mezz'ora e le lacune sono uscite come misure, non come ritocchi. | Tenerla: una scena nuova ha al massimo due stesure guardate con `--righe`, poi si misura e si riporta com'è. |
| 4 dic | 144: due ipotesi sbagliate sulla causa (la 15 a inizio scena, poi «verso l'altra») prima di guardare il dato giusto; e una scena del banco (146) con un fatto del caso non rispettato (W che si tiene lontana) scoperto solo dopo. | Prima di misurare una scena nuova, controllare con la giuria stessa i fatti del caso che non sono il verdetto (chi si tiene lontana all'inizio, chi ha la precedenza e da quando); per la causa, una riga di diagnosi sul valore che decide, non un'ipotesi alla volta. |
| 8 dic | Controllo dei collaudi: le «instabilità» trovate a parità di commit venivano tutte da collaudi cambiati fra un giro e l'altro | Per dire che un collaudo è instabile si confrontano giri con gioco, `tests/` e patch identici (`tests/storia_esiti.py`); un rosso «atteso» a ogni versione è rumore: va separato, non abituato |
| 8 dic | Voce 169 C: corretta la misura del distacco prima di guardare che cosa sbagliava; i dati dicevano che la misura era giusta e lenta era la barca (D1b peggiorato, tolta) | Prima di correggere uno strumento che sbaglia, rifare a mano un caso sbagliato coi dati della regata: misura sbagliata o cosa misurata strana |
| 9 dic | Voce 169: i casi noti del pilota delle lezioni presi dai registri dei giri, che salvano solo le ultime 4 righe di un collaudo «da controllare»: 3 casi invece di 10, giro completo rosso | Un elenco di casi noti si scrive dall'uscita intera del collaudo (`noti.py righe FILE`), mai dal riepilogo del giro |

## Tempo massimo per voce (Ale, 29 novembre 2026)

A inizio voce si scrive quanto tempo merita (per esempio «mezza giornata»). Se lo supera, ci si ferma e si decide con Ale se continuare, ridurre o lasciare. Le varianti di una voce si provano tutte nello stesso giro, e il banco delle precedenze è lo strumento principale (voce 102, «banco completo»).

## Revisione del metodo a fine blocco (Ale, 29 novembre 2026)

A ogni fine blocco di lavoro Claude risponde per iscritto, **senza aspettare che Ale lo chieda**, a una domanda fissa: «cosa farebbe qui un professionista che non stiamo facendo?». Le risposte utili diventano voci di `DA-FARE.md`. Nasce dal 29 novembre: banco completo, mutanti, misure salvate e pezzi grandi sono arrivati solo quando Ale ha chiesto.

## Le date si controllano, non si ricopiano (30 novembre 2026)

Ho ricordato ad Ale il disco esterno con la data scritta in `STATO.md` (25 nov), ma la copia era del 29. Prima di ricordare la copia si guarda l'ultima cartella sul disco, se è collegato; se non lo è, si chiede.

## Un caso di contatto si misura con la sagoma degli scafi (1° dicembre 2026)

Per l'oss. 158 il primo conto (distanza fra i centri, 2,8 m) diceva «sarebbero passati vicini ma liberi»; con la sagoma degli scafi del gioco (`HULL_PTS`) e le barche che si incrociano a 125° gli scafi passavano a 0,3-0,4 m, cioè sotto il margine della giuria. Quando una domanda è «si sarebbero toccati?», il conto si fa subito con la sagoma, non con i centri.

## Una scritta che dipende da un dato calcolato dopo si aggiorna quando il dato nasce (1° dicembre 2026)

Nella 1.3.94 la riga del momento decisivo veniva compilata con la schermata finale, ma il segno nasce dopo (all'arrivo del giocatore) e a inizio regata nessuno la nascondeva: mostrava la regata prima in 7 regate su 8. L'ha trovato il collaudo scritto insieme al codice, non io leggendo. Regola: ogni scritta che legge un dato prodotto altrove si aggiorna nel punto in cui il dato nasce e si azzera dove si azzera il dato; il collaudo controlla sempre più regate di fila, non una sola.

## Un numero che viene da un calcolo non si scrive a mano nei testi (1° dicembre 2026)

Nella 1.3.95 i testi dicevano sempre «1 punto» di penalità: vero col torneo a quattro barche, falso dalle regate a sei (1,4), e Ale l'ha visto in classifica. Regola: un valore che il gioco calcola (penalità, punti di chi non arriva, soglie) nei testi si scrive chiamando la stessa funzione del calcolo; nelle lezioni e nel glossario, che sono fissi, si scrivono tutti i casi che il gioco ha.

## Un'idea nuova si innesta su ciò che è già deciso (2 dicembre 2026)

La prima stesura dei «rivali che imparano» (Claude Chat) aggiungeva tre strati nuovi accanto alla bravura della voce 82, già decisa con tetto, crescita e circuiti. Riletta `CARRIERA.md`, bastava dividere la bravura in tre per fase e decidere dove va la stessa crescita: nessuna simulazione da rifare. Regola: prima di proporre un meccanismo nuovo si cerca in `CARRIERA.md`, `DECISIONI.md` e nelle proposte vive quello che già fa metà del lavoro, e ci si innesta.

## Prima di riaprire una voce per un caso giocato, rileggere il file (4 dicembre 2026)

La voce 100 è stata riaperta dall'oss. 159 con «la Verde dopo la boa supera Ale da sottovento»; il passo A, rileggendo il file, ha trovato la Verde ancora sul lato di bolina (colonna «lato» delle righe B): la regola 17 non c'entrava. **Applicato da ora:** quando un caso giocato fa riaprire una voce, prima di scrivere la proposta si controllano nel file lato, mure e boa di ciascuna barca. E sul PC di Ale `awk` legge i decimali con la virgola (lingua italiana): si lancia con `LC_ALL=C`, se no 363.5 diventa 363.


## Un collaudo nuovo si prova su una corsa sola prima di mandarlo su GitHub (4 dicembre 2026)

Il collaudo dei contatori (C1, voce 114 A) è andato su GitHub due volte contando zero errori dal file: nel file le barche hanno la sigla (il colore), nel gioco il nome del rivale. Il controllo «almeno 20 errori in tutto» non l'avrebbe visto, perché contava i numeri del gioco e non quelli del file. **Applicato da ora:** un collaudo nuovo si prova in locale su una corsa sola (col freno), e si guarda a mano che **tutte e due** le parti del confronto abbiano numeri diversi da zero; il minimo di casi si conta su ciascuna parte, non su una sola.
- **Aggiunta (stesso giorno):** un collaudo lanciato con `timeout` che supera i 10 minuti passa da solo in background e **continua a girare**. Rilanciarlo «perché sembra fermo» fa girare due collaudi insieme (successo con `collaudo_storico_rivali.py`). Prima di rilanciare si guarda che il primo sia finito davvero: **non con `ps`**, che nella sandbox non vede i comandi lanciati prima, ma con l’elenco dei compiti in background (e si ferma il vecchio con TaskStop), e i collaudi lunghi si lanciano subito in background, senza `timeout`.

## Prima di dire «regola sbagliata nel testo», cercare il caso ufficiale (4 dicembre 2026)

Nella 100 passo A avevo scritto che il terzo contatto dell'oss. 159 andava citato con la 12, senza fonte. Il banco dei casi l'ha smentito: il caso 53 (scena `c53c`) dice 15 per lo stesso schema. **Applicato da ora:** una proposta che cambia la regola citata o la colpa si confronta prima con `docs/CASE-BOOK-MAPPA.md` e con le scene del banco. Il banco intero con e senza la modifica (un giro Misura, pochi minuti) si lancia **prima** di scrivere documenti e versioni.

## Prima di cambiare come una barca aspetta, guardare da dove parte (5 dicembre 2026)

Nella 114 A ho provato due guide nuove dell'attesa prima del via, tutte e due sopra la stessa ipotesi: che i contatti nascessero da come la barca si muove nella sua zona. La sonda (stato delle due barche a ogni contatto) ha mostrato invece che molti nascono **mentre le barche raggiungono la zona**, e solo dopo, leggendo `startSpots`, ho visto perché: il posto sulla linea è sorteggiato senza guardare dove la barca nasce, quindi a −180 s mezza flotta attraversa il campo. **Applicato da ora:** prima di scrivere una guida nuova per una fase, una sonda su pochi semi che dica in che stato erano le barche nei contatti, e la lettura del codice che le mette dove sono all'inizio della fase.

## Una soglia appoggiata su un numero di un'altra misura: prima si rilegge come era misurato (5 dicembre 2026)

Nella 137 avevo riscritto C1 («dentro una zona di calo, 10-20%») partendo dal «35-42% di bolina in raffica» della voce 63. Quel numero però voleva dire «vento almeno 2 nodi sopra», non «dentro la zona»: dentro le zone delle raffiche si sta l'80% della bolina. L'ho visto solo con la prima prova dello strumento, e ho dovuto tornare alla definizione di prima. **Applicato da ora:** quando una soglia nuova si appoggia su un numero misurato da un'altra voce, si copia nella proposta anche la definizione di quel numero, e lo strumento nuovo misura tutte e due le cose. In più: il tempo di calcolo non si confronta fra pezzi di GitHub (computer diversi, fino a +75%), solo sullo stesso computer.

## Dopo un'interruzione, prima di rilanciare: la patch è quella del codice di adesso? (6 dicembre 2026)

Il giro rosso della 1.4.3 (V1, 3 casi su 60) provava la patch `v143`; la sessione interrotta aveva già corretto il difetto nei file, ma non nella patch. Sul PC i 10 semi passavano, su GitHub no, e la differenza sembrava di ambiente. **Cambio:** a ripresa di lavoro, `diff` fra la patch committata e `git diff` del momento prima di leggere un giro come esito; a ogni correzione dopo un giro, patch nuova con un nome nuovo (`v143b`), mai la stessa.

## Uno stato che può mancare si confronta come sì/no (6 dicembre 2026)

La 163 era `A.virando !== B.virando` con `virando` indefinito per chi non ha mai virato e `false` per chi ha finito: per settimane la 13 è stata citata, e la colpa decisa, contro chi aveva virato prima (38 contatti su 501 nelle 450 regate di misura). È uscita solo leggendo a mano i contatti di Ale. **Cambio:** i confronti fra stati booleani che nascono a metà regata si scrivono con `!!`; e quando due collaudi diventano rossi dopo una correzione del gioco, si guarda prima se il metro dipendeva dalla scena che la correzione ha cambiato (qui Z3 e K4, tutti e due difetti del metro).

## Il costo di un calcolo si misura prima di scrivere la proposta (6 dicembre 2026)

La proposta della 162 pesava i momenti coi metri sulla rotta ottimale; solo implementando ho misurato che calcolarla all'arrivo costa circa 1 s (e c'è solo in Deriva), e il metro è cambiato dopo il via. E il pannello: in Firefox la schermata finale del torneo ha 24 px liberi, in Chromium più di 250. **Cambio:** una proposta che usa un calcolo esistente in un momento nuovo (all'arrivo, a ogni passo) ne misura prima il tempo; una frase nuova in un riquadro si prova prima in Firefox col caso più lungo.

## Prima di lanciare le varianti, una regata di prova per ciascuna (6 dicembre 2026)

Nella 137 A la variante A1 («solo anticipa») rimandava anche lei: è uscita identica alla A2, 300 regate su 300, e ho dovuto rifare il giro. La prova sul PC aveva solo le varianti s, 0, 1 e 4. **Cambio:** prima di un giro con più varianti, sul PC una regata per **ogni** variante con lo stesso seme, e un contatore che mostri la differenza (qui «rimandate» doveva essere 0 in A1). E dalla stessa voce: una regola che «evita» qualcosa si misura contro la stessa barca senza la regola (R2), non solo contro il pilota: è lì che si è visto che non serviva.

## Un effetto voluto che sposta una fascia decisa da Ale: chiedere prima di ritarare (6 dicembre 2026)

Coi cali nel torneo il triangolo lungo è passato da 10,6 a 11,1 minuti, fuori dai 9-11 decisi da Ale. Ho lanciato subito tre misure per accorciare i lati, come nella 1.3.66; Ale: «non accorciare niente, è giusto che i tempi si allunghino se si va più piano». Tre giri «Misura» buttati. **Cambio:** quando un rosso viene da un effetto voluto della modifica (non da un difetto) e la fascia è una scelta di Ale, prima si riporta il numero e si chiede; si ritara solo dopo la risposta.

## Uno strumento nuovo si prova coi mutanti prima di credere al suo «niente» (6 dicembre 2026)

Nella 118 TypeScript dava 269 segnalazioni e nessun errore vero: sembrava dire «codice pulito». Il primo mutante (`R.mraks`) è passato senza essere visto, perché TypeScript non conosce la forma degli oggetti del gioco. **Cambio:** ogni controllo nuovo entra con almeno un mutante per tipo di errore che dice di trovare (qui 10: 9 visti, 1 limite dichiarato) e con una soglia minima di cose guardate (qui 5000 letture), sotto la quale esce rosso.

## Una ricerca automatica sfrutta i bordi del metro (6 dicembre 2026)

Nella 121 il punteggio contava i contatti «dopo il primo secondo», la regola del lettore per scartare le barche messe in acqua sovrapposte. La ricerca ha imparato subito a mettere le barche quasi attaccate: 603 contatti su circa 700 fra 1 e 2 s. **Cambio:** prima di dare un metro a uno strumento che ottimizza, chiedersi che cosa farebbe per gonfiarlo senza trovare niente; i bordi delle esclusioni vanno resi larghi (qui: barche ad almeno una lunghezza all'inizio) e il primo giro va letto anche nella distribuzione, non solo nel totale.

## Un metro nuovo confrontato col vecchio: prima si guardano a mano i casi del vecchio (7 dicembre 2026)

Nella 114 il criterio T1 chiedeva che lo zig-zag di rotta ritrovasse l'80% di quelli del metro vecchio. Il 72% è sembrato un difetto del metro nuovo; a mano, 2 casi persi su 5 erano del vecchio, che conta un «cede» acceso e spento con la prua ferma. La soglia presumeva che il vecchio fosse giusto. **Cambio:** quando un criterio misura un metro nuovo contro uno vecchio, prima di scrivere la soglia si guardano a mano 5 casi del vecchio, e la soglia si scrive sui casi che sono davvero quello che si vuole contare.

## Una causa vista solo dal metro che la contiene va verificata con un altro metro prima di costruirci sopra (7 dicembre 2026)

Dalla 104 lo zig-zag dei rivali si spiegava coi cambi di idea («cedo sì / cedo no»), perché il metro contava proprio quelli. La tappa 1 della 114 li ha bloccati: il metro vecchio è sceso da 130 a 1, lo zig-zag di rotta è rimasto 159 → 162. Otto prove (7 della 104 e questa) sono state costruite su una causa mai guardata dalla traiettoria. **Cambio:** prima di costruire una correzione su una causa, una sonda con un metro che non dipende da quella causa (qui la prua) dice se la causa c'è; la tappa 0 avrebbe potuto farlo contando quanti zig-zag di rotta cadono durante un «cede» acceso e spento.


## La scena di banco che isola un caso non dice quanto pesa nelle regate (7 dicembre 2026)

Nella famiglia F2 il 59% degli zig-zag era di chi ha la precedenza, e su quello si è costruita la memoria H1/H3: −79% in F2, ma solo −7/−13% nelle regate intere, dove la stessa sonda ha poi mostrato che il 77% è di chi deve cedere. **Applicato subito:** prima di scegliere su quale causa intervenire, la sonda va letta anche nelle regate intere, e la causa si sceglie su quelle; il banco serve per provarla.

## Un criterio letto dallo stato della guida si sposta quando la guida cambia (7 dicembre 2026)

Le «coppie dopo il via» contavano solo i rivali che sapevano di cedere: la decisione bloccata le faceva crescere da 25 a 226 senza che le barche stessero affiancate di più (dalle traiettorie: 565 → 537). Per giorni H3+T1 e H4 sono sembrate peggiori per questo. **Applicato subito:** prima di usare un criterio su una variante, controllare se legge una variabile che la variante cambia; se sì, affiancargli un conto dalle sole traiettorie (coppieT in `misura_114.py`).

## Prima di leggere una traccia, controllare nel codice il verso delle coordinate; e tre semi non bastano per scegliere (7 dicembre 2026)

Ho riportato ad Ale quattro barche «partite in anticipo» che erano invece regolari: avevo supposto che il lato giusto della linea avesse y negativo, e nel gioco è il contrario (`b.ocs` scatta con `wy <= 0`). E P1 sul PC dimezzava gli zig-zag su tre semi (54 → 27) e nelle 450 regate non cambiava niente. **Applicato subito:** in ogni lettura di traccia si cita la riga di codice che fissa il verso; una prova sul PC serve solo a vedere che il codice gira, la decisione di lanciare si prende guardando i casi ricostruiti (sono spariti?), non il conto su pochi semi.

## Sui semi di guardia si misurano tutte le famiglie che si misureranno in conferma (7 dicembre 2026)

M1b è stata scelta sui semi di guardia misurando regate e banco tappa 1, ma non la tappa 2; in conferma la famiglia della boa (F5) è uscita fuori soglia, e a quel punto non si poteva più correggere senza consumare semi nuovi. Insieme: la base della conferma (la versione in uso sugli stessi semi) si lancia nello stesso momento della variante, non dopo. **Applicato:** da oggi i giri di guardia comprendono banco tappa 1, tappa 2 e regate, per la base e per ogni variante, lanciati insieme.


## Un riferimento al bit si sposta nella versione che cambia apposta quello che confronta (8 dicembre 2026)

La 1.4.11 cambiava la guida dopo il via, ma cinque collaudi confrontavano ancora al bit con la v1.4.10; con soli giri mirati nessuno se n'è accorto, e il giro completo della 1.4.12 li ha trovati rossi tutti insieme, facendo sembrare colpevole la versione sbagliata. **Applicato subito:** quando una versione cambia apposta la guida o le regate, nella stessa versione si cercano i riferimenti (`grep -ln 'RIF.*v1\.' tests/*.py`) e si spostano su di lei, con la controprova che con il cambio spento tornano identici. E un rosso del giro completo si confronta sempre con lo stesso collaudo sulla versione di prima (giro mirato senza patch) prima di dare la colpa alla versione nuova.

## Le attese sui giri di GitHub consumano il limite delle chiamate (8 dicembre 2026)

Notte dell'8 dic: sette `gh run watch` in fila (uno ogni 3 s per giro, per ore) hanno esaurito le 5000 chiamate l'ora e bloccato per qualche minuto anche lo scarico dei risultati. **Applicato subito:** per aspettare un giro si usa `gh run watch -i 60 ID` (una chiamata al minuto), un solo giro per volta, e si comincia dall'ultimo che finisce; `gh api rate_limit` non consuma il limite e dice quando si riapre.

## Una prova che sembra fallire per un criterio può fallire per un altro: guardare dove stanno le barche prima di cambiare la parte sospetta (8 dicembre 2026)

Passo 2 della partenza a stati: la prima versione faceva partire meno barche entro 15 s. Prima di toccare l'attesa, la distanza dallo spillo allo sparo ha mostrato che il 29% delle barche era oltre l'estremo, e dieci traiettorie la causa (l'avvicinamento a prua fissa con lo scarroccio). Una sola correzione, scelta sui semi di guardia, confermata sui semi mai usati. **Applicato subito:** nel banco F6L la frazione fuori dagli estremi allo sparo si guarda sempre insieme alle partite entro 15 s.

## Un collaudo lungo si rifà dove è fallito, non sul PC con un limite di tempo a caso (8 dicembre 2026)

Per ritrovare il caso del G12 ho rifatto il collaudo dei giri in Firefox sul PC con `timeout 3600` e `GIRI_CACHE`: la cache riscrive a ogni regata tutto il file (176 MB alla fine), il collaudo è diventato lentissimo e il limite di un'ora l'ha fermato a metà, senza uscita. Su GitHub, con una sonda di tre righe nella patch, il caso è uscito al primo giro. **Applicato subito:** per trovare un caso in un collaudo lungo si manda su GitHub la patch con una riga di stampa (seme e traiettoria), non si rifà il collaudo sul PC; `GIRI_CACHE` solo per poche regate.

## Una voce fra i noti si prova con il nome che usa il giro (8 dicembre 2026)

Ho scritto la Z4 della regola 18 con il nome corto del file (`collaudo_regola18.py`), ma il giro la cerca con il nome completo di `tests/lancia_tutti.sh` (`collaudo_regola18.py (regola 18, voce 49)`): il giro dopo sarebbe tornato rosso. **Da ora:** il nome si copia dall'elenco di `lancia_tutti.sh`, e prima del commit si prova `python3 tests/noti.py esito "<nome del giro>" <browser> <uscita>`, che deve dire NOTO.

## Un sorteggio nuovo non deve spostare i numeri a caso degli altri (8 dicembre 2026)

Nella 1.4.15 (voce 167 A) il carattere nuovo nasceva con `Math.random`, e ogni numero a caso dopo scivolava di uno: sarebbero cambiati anche venti e doti, e i confronti con la 1.4.14 non avrebbero più detto cosa cambia per davvero. **Regola:** un sorteggio nuovo usa un generatore suo, con un seme che c'è già (come `stRnd`), e quello che sostituisce si fa ancora e si scarta; poi si controlla che il resto sia identico alla versione di prima (qui 800 tornei su 800). E lo strumento: l'immagine del mare di `collaudo_impronta.py` cambia fra due copie identiche della pagina in cartelle con nomi diversi; quando si confrontano versioni con `--pagina`, prima si confrontano due copie uguali, per sapere quali differenze sono dello strumento.

## Un «non ora» va scritto col suo criterio di ripresa (8 dicembre 2026)

La voce 49 B era ferma dal 24 novembre con un criterio scritto allora (Z7: si fa se nelle regate giocate c'è un contatto alla boa con un debito di spazio aperto ogni cinque regate). L'8 dic è bastata una lettura di 10 secondi delle registrazioni per chiuderla (0 su 33). **Regola:** ogni voce messa «non ora» porta con sé il dato che la farebbe riaprire o chiudere e dove si legge; alla revisione di fine blocco si rileggono quei dati.

## Ogni criterio deve avere la sua misura nello strumento prima del lancio (8 dicembre 2026)

Il passo 1 delle boe aveva il criterio BZ8 «arrivo mediano dei rivali ±1%», ma `misura_boe_114.py` non registra i tempi d'arrivo: me ne sono accorto scrivendo il confronto, con i giri già partiti. **Regola:** prima di lanciare, per ogni riga della tabella dei criteri si indica la riga dell'uscita dello strumento da cui si legge; una riga senza sorgente si aggiunge allo strumento prima, o si dichiara non misurata.

## Una soglia fra due gruppi si scrive contro la base, non contro zero (8 dicembre 2026)

Nell'impianto della 167 B avevo scritto «colpe degli aggressivi non sopra quelle dei normali». La base misurata dopo mostra che lo sono già oggi, con la stessa guida (0,035 contro 0,030 e 0,033 contro 0,020): la soglia sarebbe stata rossa prima di cambiare una riga, e passarla avrebbe chiesto di correggere il caso, non la modifica. **Regola:** quando un criterio confronta due gruppi (caratteri, livelli, rivali e pilota), si misura prima la differenza com'è oggi e la soglia dice di quanto può **cambiare**; se una soglia scritta prima della base va riletta, lo si dice nella proposta prima del giro.

## Un criterio misura solo dove la modifica agisce; un comportamento nuovo si prova prima su una scena (8 dicembre 2026)

Nella 167 B, B1-K1 contava anche gli episodi in poppa, dove B1 per scelta non fa niente: la soglia era irraggiungibile per come era scritta. B2 è stata provata tre volte sul giro intero (450 regate ciascuna) prima di capire che la copertura non tiene nemmeno contro il pilota, che non reagisce. **Regole:** (1) quando si scrive una soglia, la si ricontrolla dicendo «su quali casi agisce la modifica, e quanti sono fra quelli contati»; (2) un comportamento nuovo dei rivali (coprire, seguire) si prova prima su una scena piccola e ripetibile (due barche, il caso che deve riuscire) e solo dopo sul giro intero.

## Si campiona contando i passi, non sommando il tempo; e si legge prima il file che c'è già (8 dicembre 2026, sera)

Due errori in una sera. (1) `misura_salto.py` prendeva una lettura ogni 0,5 s sommando 1/60 di secondo: per gli arrotondamenti servivano 31 passi, non 30, e il ritardo del salto (C4) usciva corto del 3% su tutti i semi; un controllo esatto (salto in B adesso contro salto in A «atteso» secondi prima: scarto 1,5° invece di 0) l'ha trovato. **Regola:** negli strumenti si campiona ogni N passi interi; un criterio di ritardo ha anche il suo controllo esatto accanto alla correlazione. (2) La 1.4.17 («il registratore scriva il livello dei rivali») partiva da una lettura sbagliata: il livello c'era già dalla 1.3.54 (`avversari=` nella riga delle impostazioni), e diceva «principianti» per la regata che Ale ricordava con gli esperti. **Regola:** prima di aggiungere un dato al file, cercarlo nell'intestazione di un file vero (`grep -m1` sui file di `registrazioni/`).

## Un collaudo che stampa «FALLITO» deve anche uscire con 1: lo strumento che giudica legge solo il codice (9 dicembre 2026)

Le prime controprove della voce 170 hanno dato tre mutanti «non presi» (`bacheca`, `stagione`, `nazionale`) che il collaudo in realtà vedeva: righe «NO» e «ESITO: FALLITO», ma uscita 0. Il giro decide i collaudi «chiari» solo dal codice d'uscita, quindi otto collaudi non potevano mai diventare rossi; uno, `sei_barche`, falliva così da quando è nato (14 nov: N2, accettato da Ale alla 1.2.38, ma il giro non l'ha mai mostrato). **Regola:** un collaudo nuovo nasce con la sua controprova (un mutante che deve farlo uscire con 1), e `tests/controllo_uscite.py`, fra i controlli di ogni push, verifica che ogni collaudo chiaro del giro abbia un'uscita diversa da 0. Quando uno strumento giudica da un segnale solo (codice d'uscita, una riga), la controprova guarda quel segnale, non il testo stampato.

## Un mutante deve spegnere tutti i punti dove sta la regola, e ogni correzione dello strumento si prova prima del giro (9 dicembre 2026, voce 170 c-d)

Tre mutanti su `lezione_salti` e due su `esercizi_regata` non sono stati presi perché la bocciatura sta in più punti (`fatto`, `fallito`, una costante): prima di scrivere il mutante, cercare tutte le righe che usano la soglia (`grep`), e spegnerle insieme. Solo se anche così passa, il collaudo è cieco (così è per C1 in `esercizi_regata`: nessun pilota sbaglia sulla velocità). E una modifica a `controprove.py` si prova in locale su un collaudo rapido prima di pushare: un commento a metà riga ha fatto fallire un giro intero senza risultati.

## Un cambio di schermata si collauda da ogni uscita, e una finestra finale in più passa dai collaudi di tutte le finestre (11 dicembre 2026, 1.4.20)

La 1.4.19 aveva aggiunto cinque righe alla classifica finale e lanciato solo il suo collaudo: la finale, più alta, usciva dai 650 px. E la moviola si provava solo chiudendola col suo pulsante: lasciandola aperta la regata dopo si bloccava. **Regola:** chi tocca `torMostra` lancia anche `finale_subito` e `finale_amico`; chi apre una modalità (moviola, rotta ottimale) la prova uscendo da ogni pulsante visibile. E per una differenza di pixel con l'acqua animata serve contare che cosa il disegno legge, perché i pixel cambiano sempre (`moviola_vento` V3b).

## Una misura si divide per le condizioni prima di confrontare; un collaudo si sceglie dai file cambiati, non a memoria (11 dicembre 2026)

Due errori in un giorno, visti solo dopo. (1) La raffica in poppa sembrava dare +10% di velocità: mescolavo regate a 10 e a 12 nodi, e le barche «senza raffica» delle regate a 12 alzavano la media. Separate, +17-18%, come la fisica. **Regola:** ogni confronto «con contro senza» si fa dentro gruppi con le stesse condizioni (vento, andatura, livello), e si riporta per gruppo. (2) Per la 1.4.25 non era stato lanciato `registrazioni_ricche`, già rosso: l'ho scoperto con la versione dopo. **Regola:** finché non c'è lo strumento della voce 177, prima di chiudere una versione si cercano coi nomi delle funzioni cambiate (`grep`) i collaudi che le usano, e si lanciano tutti. Ale (11 dic): «vedi tu cosa può ridurre gli errori che da solo non puoi vedere» → voce 177.

## Gli errori ripetuti diventano strumenti: tre controlli della voce 177 (12 dicembre 2026)

(1) **Prima di chiudere una versione:** `python3 tests/collaudi_da_lanciare.py` (o `vA vB`) e giro mirato con la riga `-f solo=…` che stampa; i «da guardare» si leggono, il giro completo resta a fine blocco (lo strumento vede solo i collaudi che nominano ciò che è cambiato). (2) **Prima del rapporto ad Ale su una misura che decide se una cosa entra nel gioco** (e per ogni versione che tocca `regate.js` o il motore): il revisore a contesto pulito di `docs/REVISORE.md` (agente Sonnet, un rapporto per agente); nella prova ha trovato 3 errori noti su 3 e due punti veri nuovi sulla 137, nessun grave falso. Il materiale che gli si passa non deve contenere la risposta (nella prova B `STATO.md` la conteneva). (3) **Patente, versioni nei testi, marchi, `STATO.md` lungo, tag mancanti:** li guarda `controllo_testi.js` a ogni push. Lezione di strada: un mutante messo in un commento non prova niente; si mette dove il controllo deve guardare (dentro un testo del gioco).

## Contare gli eventi, non i campioni (voci 175 e 178, 12 dicembre 2026)

Nella 175 il criterio V1 sembrava passare con centinaia di campioni, ma erano 2-9 entrate in raffica per gruppo, ripetute ogni 0,2 s; con 26 entrate su semi nuovi è sceso sotto soglia (0,387 contro 0,4). Nella 178 C7 passava di un punto e dipendeva da come si contavano le coppie scartate. **Cambio applicato:** il lettore della 175 scrive ora il numero di eventi accanto ai campioni; da qui in avanti ogni criterio dichiara nella proposta **quanti eventi indipendenti** servono (non quanti campioni) e, se passa con meno di due punti di margine, si allarga il gruppo di conferma prima di chiudere. Il revisore a contesto pulito (voce 177) l'ha visto in entrambi i casi: si lancia prima di ogni esito che fa entrare qualcosa nel gioco.

## Prima di una prova con dati di fuori, la loro scala (voce 171, 12 dicembre 2026)

La prova coi venti di un servizio meteo è caduta al primo controllo: il passo dei dati (un'ora) è più lungo del fenomeno da confrontare (oscillazioni di minuti). **Cambio applicato:** in ogni proposta che usa dati esterni si scrive, accanto alla licenza, il passo nel tempo e nello spazio dei dati e quello del fenomeno; se il primo è più grosso, la proposta si ferma lì.

## Prima di bocciare un'idea, il pilota deve farla come un velista (voce 137, 12 dicembre 2026)

L'8 dic la tappa 2 era stata bocciata con un pilota che virava appena vedeva lo scarso sulle barche davanti, 30-60 s prima che gli arrivasse: Ale l'ha visto a parole in un minuto («deve virare quando arriva nella sua posizione»). Rifatta col pilota giusto non è entrata lo stesso, ma la prima bocciatura misurava un'altra cosa. **Cambio applicato:** in ogni proposta con un pilota di misura c'è una riga «cosa fa il pilota, passo per passo, in parole da velista», da far leggere ad Ale prima del giro.

## Un collaudo verde può non toccare la modifica; un giro mirato lungo non parte (voce 179, 12 dicembre 2026)

La regata leggera esiste solo nei tornei lunghi, e i collaudi con `#collaudo` girano coi tornei corti: zero confronti al bit cambiati non voleva dire «niente è cambiato», ma «quasi nessun collaudo ci passa». La provano solo le varianti «regate lunghe». E con 18 nomi in `solo` GitHub ha rifiutato il giro. **Cambi applicati:** nel rapporto di un giro mirato si dice quali collaudi passano davvero dalla modifica; `collaudi_da_lanciare.py` divide da solo l'elenco in più giri sotto i 220 caratteri.

## Un numero che boccia va guardato da vicino prima di crederci (voce 178, 12 dicembre 2026)

Il W3 della 178 (e l'A3 della 176 A) bocciavano con «rivali non arrivati +9% e +14%», ma lo strumento fermava la regata all'arrivo del pilota: contava i rivali dietro di lui. L'ha scoperto guardare *dove* fossero quei rivali, il punto chiesto dal revisore. **Cambio applicato:** quando un criterio boccia una voce da solo, prima del verdetto si guardano 3-4 casi a mano (dove, quando, perché) e si fa una controprova che il metro veda la cosa (qui: un rivale spostato di 3 km deve risultare non arrivato).

## L'esito dei controlli dopo il push si legge subito, non a fine blocco (1.4.29, 12 dicembre 2026)

Dopo il push della 1.4.29 il controllo dei nomi era rosso (una proprietà `T.leggera` scritta e mai letta), e lo è rimasto per quattro push perché l'esito l'ho guardato solo alla fine. **Cambio:** dopo ogni push si aspetta `controlli.yml` (un minuto) e lo si legge prima di passare ad altro; sul PC lo stesso controllo si fa prima del commit con `TS=/usr/share/code/resources/app/extensions/node_modules/typescript node tests/controllo_nomi.js`.

## Pratiche professionali da ripassare a fine sessione (12 dicembre 2026)

Ale aveva chiesto di proporre da solo le pratiche dei professionisti; la revisione indipendente non l'ho mai proposta, è arrivata da lui (voce 177). Causa: mi fidavo dei controlli sul codice e sulle misure, che non vedono gli errori di ragionamento. **Cambio applicato:** alla domanda di fine sessione si ripassa questo elenco e si dice quale manca o è usata poco:
1. **Revisione indipendente** dei rapporti (`REVISORE.md`), anche all'indietro (voce 180).
2. **Soglie e analisi scritte prima** dei risultati (pre-registrazione): già usata.
3. **Semi di guardia e di conferma separati** (dati mai visti): già usata.
4. **Numero di eventi indipendenti e margine** dichiarati (non solo campioni): dal 12 dic.
5. **Controprova** (il metro misura davvero: mutanti, campione non vuoto): già usata.
6. **Integrazione continua** (controlli a ogni push, giri completi): già usata.
7. **Analisi delle cause di un errore** (perché è nato, non solo come si corregge) e lezione in `METODO.md`: già usata.
8. **Elenco dei rischi e dei limiti** in ogni esito: da tenere.
9. **Revisione esterna da un esperto del campo** (il velista): domande a ogni voce nautica.
10. **Riproducibilità:** chi rilancia lo stesso comando ottiene gli stessi numeri (strumenti e patch in `sperimentale/`).
Quando ne manca una, si propone ad Ale senza aspettare.

## Un nome nel rapporto non è una misura: «non arrivati» contava altro (voce 180, 12 dicembre 2026)
Cinque criteri (W3, A3, G3, L2, C4) avevano un numero chiamato «non arrivati» che contava i rivali dietro al pilota al suo arrivo: due verdetti sbagliati (178, 176 A) e uno (92) senza base. Rifatti con la chiusura del gioco (`sperimentale/voce-180/chiusa.py`): 0 rivali davvero fuori tempo su 3600 regate. **Cambio:** ogni numero di un criterio si scrive con *come* è contato (non solo il nome), e prima di usarlo per bocciare si controlla su una regata che conti la cosa del nome (controprova: il caso che il nome descrive deve far salire il numero).

## Lo strumento va su GitHub prima del giro (voce 176, 12 dicembre 2026)
Un giro «Misura» è partito con `--giri` ma con `chiusa.py` ancora solo sul PC: l'opzione è stata ignorata senza errori e il criterio C5 non è stato misurato; giro rifatto. **Cambio:** prima di lanciare, `git status` sugli strumenti usati dal giro; dopo, si controlla nella prima riga d'uscita che il campo nuovo ci sia. Da ora `chiusa.py` si ferma con un'opzione che non conosce.

## Un contatore del meccanismo non misura il danno (voce 92, 12 dicembre 2026)
Per i «rimbalzi» chiesti dal revisore ho contato i ritorni al punto 2 sotto la boa: ma tornare al punto 2 è proprio ciò che fa la correzione, quindi il conto doveva crescere. La soglia (≤ 27) è caduta (39) mentre il danno vero, il tempo perso, calava (mediana 63 → 36 s). **Cambio:** quando un criterio conta un evento, accanto si scrive anche quanto costa (secondi, posti) e la soglia va sul costo; il conto dell'evento resta solo riportato.

## Il codice che entra è quello misurato? Si confronta al bit (voce 180 parte 2, 12 dicembre 2026)
Il revisore della 167 ha notato che la 1.4.16 era stata riscritta (`v1416.patch`) dopo le misure fatte con un'altra patch (`b12.patch`); nessuno aveva controllato che le due dessero le stesse regate. Controllato ora: identiche al bit, 2250 righe su 2250, ma era un rischio scoperto. Undici revisioni all'indietro non hanno trovato errori gravi; i punti medi erano quasi tutti di tipi già coperti dalle regole venute dopo (semi, eventi e margine, contatori del meccanismo). **Cambio:** quando la patch che entra nel gioco non è quella misurata (riscritta, ripulita, con meno interruttori), prima della versione si rilancia lo strumento sul gioco nuovo con gli stessi semi di conferma e si confronta al bit col lato patch del giro di allora. Strada più corta: `gh workflow run misura.yml --ref vX.Y.Z …` misura una versione già chiusa senza patch.

## Un criterio «per costruzione» si misura lo stesso (voce 183, 12 dicembre 2026)
Il C2 della 183 («zero disaccordi fra classifica e distacco») doveva valere per costruzione e non decideva; misurato, ha dato 54 casi e così ha trovato un secondo difetto, vecchio di mesi: all'altezza di una boa il distacco cresceva di 1 s al secondo. **Cambio:** i criteri che passano per costruzione restano nella proposta e si misurano; non decidono, ma ogni caso che non torna si guarda. In più: le righe «cambia al bit rispetto alla vX» della versione prima, se valgono ancora (lo dice un giro col gioco senza patch), si riportano nella voce nuova del diario, perché i collaudi leggono solo la prima voce.

## I collaudi cambiati per una patch stanno con la patch (voce 176 B, 13 dicembre 2026)
Ho messo in `tests/` due collaudi già adattati al cancello mentre il cancello era solo una patch: sul gioco di `main` sarebbero falliti. **Cambio:** finché la versione non si chiude, i collaudi adattati stanno in `sperimentale/voce-NNN/` accanto alla patch; in `tests/` entrano col commit della versione.

## Prima di scrivere le soglie, misurare il «prima» col metro nuovo (voce 181, 13 dicembre 2026)
Tre criteri della 181 sono caduti su cose che il metro avrebbe mostrato subito sul gioco di prima: M3 (il mare di prima, da solo, varia già di 8,0 dB contro una fascia 3-8), S2 (il metro balla di ±1,5 dB fra un giro e l'altro senza nessun cambio) e H6 (il limite del peso, che sale a ogni aggiunta di suoni, dimenticato nella proposta). **Cambio applicato:** quando si scrive un criterio nuovo, il collaudo si lancia prima sul gioco di prima (due volte, per vedere quanto balla) e la soglia si scrive dopo quel numero; i limiti di costo dei collaudi esistenti (peso, tempo di decodifica) si rileggono con `grep` e si mettono nella proposta.

## Una modifica che cambia la durata delle regate o la finestra delle impostazioni ha i suoi collaudi fissi (giro completo della 1.4.35, 13 dicembre 2026)
Il giro completo dopo la 1.4.34 e la 1.4.35 ha dato quattro rossi che i giri mirati non avevano visto: la finestra delle impostazioni sforava di 27 pixel nel torneo (la terza scelta dei suoni, più lunga, mandava a capo una riga: avevo misurato solo il pannello), e due collaudi che corrono regate lunghe intere (`registrazioni_ricche`, `sei_barche`) avevano tetti e elenchi scritti per regate di 10 minuti. **Cambio applicato:** se una patch tocca una scritta o una scelta della finestra delle impostazioni, nel giro mirato vanno `cono` e `registratore` (misurano la finestra a 1360x650 in torneo, regata e navigazione libera); se cambia la durata o il percorso delle regate lunghe, vanno anche `registrazioni_ricche`, `sei_barche` e `giri_avversari`.

## Una variante che fa passare un criterio va data a un revisore prima di crederci (voce 88, 13 dicembre 2026)
Oggi una correzione (D3: niente spinta dalle onde più corte della barca) faceva passare O1, ma il revisore indipendente ha visto che la causa vera era il banco (5 onde eterne a cui la barca si agganciava) e che la giustificazione fisica non reggeva. Due regole: prima di cercare la fisica, si controlla che il rosso non venga dallo strumento (componenti poche, regolari, semi che non cambiano niente); e ogni variante scelta guardando il rosso va al revisore prima di entrare nella proposta. Se i semi cambiano le medie di meno di 0,1 punto, la conferma su altri semi è vuota: va detto.

## Il banco calcola col passo del gioco, o dice perché no (voce 88, passo F, 13 dicembre 2026)
Il controllo F0 (barca ferma nelle onde) era rosso anche nel motore di prima: il banco calcolava a 0,05 s, il gioco a 0,004-0,006 s, e con onde di periodo 0,5 s il passo grosso inventava una spinta all'indietro. Con la barca in moto non pesava (meno dello 0,1%), quindi le misure restano; ma un controllo di strumento va fatto **col passo del gioco** fin dall'inizio. Applicato: `f0_passo.js` col passo fine, e nei banchi nuovi il passo è un argomento (`DT88`).

## Le attese in fila non cercano il proprio nome (13 dicembre 2026)
Una fila di misure aspettava con `pgrep -f banco88f.js` che finisse il banco: quel testo era nel suo stesso comando, quindi ha aspettato se stessa per un'ora. Applicato: si aspetta il numero del processo (o la notifica del compito), mai un testo che compare nel comando che aspetta.

## Un controllo nuovo dice se il caso c'è davvero (1.4.37, 13 dicembre 2026)
L1 della layline al primo lancio ha detto «la regata provata non ha il cancello: il controllo non misura»: senza quella riga sarebbe passato a vuoto. Applicato: ogni controllo nuovo verifica prima che la situazione da misurare ci sia, e la controprova (codice vecchio) deve farlo fallire.

## Una stima scritta in una proposta si controlla prima sul caso di oggi (voce 185, 13 dicembre 2026)
La proposta 185 prometteva 60-80 regate «contro le circa 110 di oggi», ma il conto di oggi non era stato fatto con lo stesso metro: nella simulazione la carriera di oggi ne richiede già 148. Applicato: in ogni simulazione si misura per prima cosa la situazione di oggi (qui la politica «oggi»), e una promessa di miglioramento si scrive solo rispetto a quel numero.

## Contare quante volte ogni regola blocca (voce 185, 13 dicembre 2026, sera)
Nella simulazione della carriera aperta la regola dell'allenamento, che sembrava un dettaglio, bloccava da sola 9651 offerte ed era una delle due cause di C5. Si è visto solo dopo, cercando il perché di un rifiuto nell'esempio. Applicato: in ogni simulazione con regole che filtrano (soglie, condizioni, calendario), ogni filtro conta quante volte ha bloccato e il numero si stampa insieme ai criteri. Un criterio vero per costruzione (qui C3) si segnala nel rapporto come «non misura».

## Il revisore prima di fidarsi dei numeri (voce 185, 13 dicembre 2026, notte)
Un revisore indipendente sul codice della simulazione ha trovato i numeri a caso del mondo legati alle scelte del giocatore (i profili non correvano nello stesso mondo) e un criterio diventato vero per costruzione con la regola nuova (C7 col tetto 28). La griglia già lanciata è stata fermata e rifatta. Applicato: in una simulazione che confronta strategie, ogni sorteggio del mondo ha il suo flusso (anno, finestra, barca); a ogni regola nuova si ricontrolla quali criteri diventano veri per costruzione, e lo strumento lo stampa accanto al numero.

## Una frase su un numero si fa col conto prima di scriverla (voce 185, 13 dicembre 2026, notte)
Nel modello del posto si era scritto «una stagione storta non basta per uscire», ma con una reputazione che si muove del 30% a torneo per 4-5 tornei l'anno una stagione la porta già al 76% della strada (1 − 0,7⁴). C13 l'ha mostrato dopo il lancio. Applicato: ogni frase della specifica che promette un comportamento («non basta», «subito», «raro») si accompagna al conto che la regge, scritto prima di lanciare.

## La frequenza di base si conta, non si stima a mente (voce 185, 13 dicembre 2026, notte)
Per la quinta prova la stima «chi vale la media finisce negli ultimi 3 una volta su 4» era fatta a mente e sbagliata di dieci volte: nel modello il giocatore migliora e i rivali no. C12, C13 e C14 sono risultati senza casi. Applicato: prima di scrivere la soglia di un criterio su un evento raro, un lancio di 20-30 semi conta quante volte l'evento succede, e il numero si scrive nella specifica accanto alla soglia.

## Il criterio misura la conseguenza che le regole prevedono (voce 185, 13 dicembre 2026, notte)
C14(a) voleva il prezzo del nazionale nelle barche perse, ma con le regole a due piani una stagione storta nel nazionale fa solo scendere nello zonale. Il criterio non poteva passare. Applicato: per ogni criterio si scrive quale regola del modello produce l'effetto misurato; se nessuna lo produce, il criterio si riscrive prima del lancio.

## Un criterio di «ripresa» non conta ciò che il caso stesso ha restituito (voce 185, 13 dicembre 2026, notte)
C16 contava come ripresa per merito l'offerta «la tua barca», che arrivava perché la fortuna aveva già restituito il Gennaker. Così passava con 68-73%, mentre col conto giusto è al 51-53%. Il revisore l'ha trovato. Applicato: quando un criterio misura un effetto, si escludono dal conteggio gli eventi prodotti dal meccanismo stesso che si sta provando, e lo si scrive nella specifica.

## Prima del commit che tocca STATO.md, il controllo dei testi in locale (13 dicembre 2026, notte)
Aggiungendo una frase a ogni prova, la riga della carriera ha portato `STATO.md` a 7057 byte, e i controlli di GitHub sono diventati rossi (corretto con il commit dopo). Applicato: chi tocca `STATO.md` lancia `node tests/controllo_testi.js` prima del commit, e la riga di una voce si riscrive invece di allungarsi.

## I pari merito si decidono a sorte, mai con l'ordine di un elenco (voce 185, 13 dicembre 2026, notte)
In `corto.js` le classifiche con molti pari merito (somme di posti da 1 a 4) si decidevano con l'ordine dell'elenco: la finale del Fiocco per il medio andava dal 36% al 51% a seconda di dove stava il giocatore. Il revisore l'ha trovato. Applicato: ogni ordinamento che decide qualcosa ha uno spareggio esplicito, a sorte con un flusso del mondo oppure con una regola scritta nella specifica.

## Un prototipo che riusa una simulazione si controlla al bit contro di essa, e si guarda in fotografia (voce 185, 13 dicembre 2026)
Il prototipo di carta riscrive `corto.js` a passi: il confronto di tutte le carriere al bit, con un mutante che deve essere trovato, garantisce che il giocatore veda gli stessi numeri misurati. Il collaudo automatico passava, ma solo le fotografie hanno mostrato il riassunto di fine anno che ripeteva il diario e nascondeva il titolo. Applicato: per ogni pagina nuova da giocare, almeno tre fotografie guardate prima di consegnarla.

## Il giocatore automatico deve poter usare quello che si misura (voce 185, 13 dicembre 2026, sera)
S2 («osare rende») non passava con nessuna variante: il medio «ambizioso» vuole solo il timone e rifiutava il 70% delle porte vinte (da prodiere), quindi il premio non arrivava mai. Trovato solo seguendo le carriere una per una, dopo tre giri di varianti. Applicato: prima di misurare un premio, si conta su pochi semi quante volte il profilo scelto lo raccoglie davvero; se lo rifiuta per costruzione, si cambia profilo prima di guardare i risultati.

## Il giro automatico della notte si legge anche se non l'abbiamo lanciato noi (14 dicembre 2026, notte)
Il giro completo partito da solo il 13 dic alle 15.12 (49126210590) era rosso e nessuno l'aveva letto: tre confronti al bit in Firefox (cambio voluto della 1.4.32, dichiarato a mano fino alla 1.4.35 e poi dimenticato) e `suoni_stereo` in Chromium. Applicato: a inizio sessione `gh run list --workflow collaudi.yml -L 3`, e un giro rosso si legge per intero prima di cominciare; un cambio al bit voluto si chiude spostando subito il riferimento del collaudo, non ridichiarandolo a ogni versione. Con `leggi_giro.sh` un nome di cartella già usato mescola i registri di due giri: nome sempre nuovo (giro e data).
- **I controlli veloci si lanciano sulla patch prima del commit** (14 dic 2026, 1.4.40): i giri mirati erano verdi, ma `controllo_nomi` ha trovato dopo il push `dataset.all2` letto e mai scritto (lo scrive l'HTML). Prima di committare codice in `js/`: `node tests/controllo_nomi.js` sul PC, o `gh workflow run controlli.yml -f patch=…`.
- **Quando una misura oscilla, guarda cosa cambia fra le prove prima di ripeterla** (14 dic 2026, `suoni_stereo` S2): la mediana di 5 coppie di pagine non bastava (31 minuti, una volta su 3 fuori) perché a cambiare era il vento simulato, non l'audio. Togliendo il vento dal confronto (rapporto nello stesso istante) la misura è ferma a ±0,02 dB e vede un cambio di 2 dB.
- **Una regola a due rami si prova su pochi semi prima della misura vera** (14 dic 2026, voce 185): «richiesta se la barca è tua, consiglio se no» dava 0 consigli, perché nel modello chi corre sopra la Deriva ha quasi sempre la barca sua. Un controllo da 20 semi l'ha visto prima delle soglie; cambio scritto nella proposta prima della misura. Applicato: ogni ramo nuovo ha un contatore nel controllo (più di 0), guardato subito su un gruppo piccolo.
- **Una soglia presa da un'altra proposta si riporta alla scala di adesso** (14 dic 2026, voce 82): S4b «distanza ≥ 25» era sulla scala 0-100 della guida, misurata sulla bravura di `corto.js` (30-70): fuori, ma per la scala. Applicato: quando si copia una soglia si scrive accanto su quale scala era.
- **Un evento che cambia la barca a metà anno rilegge tutto ciò che l'anno ha messo in calendario all'inizio** (14 dic 2026, voce 185, sostituzione): gli inviti pensati per la barca lasciata restavano, e S1, S6, B1 cadevano. E un controllo che riconosce un fatto da una frase (A1, «hai mollato») va aggiornato quando lo stesso fatto arriva con parole nuove. Applicato: chi accetta perde gli inviti già in calendario; A1 conta anche «Lasci a metà la stagione».

## Gli script delle misure stanno nel repo, non in $TMPDIR (voce 185, 14 dicembre 2026)
La sessione del 14 dic si è interrotta a metà della batteria di conferma, e lo script che la lanciava stava in `$TMPDIR`: è andato perso ed è stato ricostruito leggendo il registro della sessione. **Applicato:** la batteria della carta è in `sperimentale/carriera-185/batteria14.sh`; ogni script che lancia una misura lunga si scrive accanto ai file che produce. Nella stessa giornata il controllo dei testi in locale prima di toccare `STATO.md` (lezione del 13 dic) è stato saltato due volte: i controlli veloci su GitHub sono diventati rossi; ripresa.

## Prima il gioco momento per momento, poi i documenti (carriera, 14 dicembre 2026, sera)
Idea di Ale: prima di scrivere le regole nuove della carriera, raccontare il gioco come lo vive il giocatore, un momento dopo l'altro, e decidere un punto per volta. Il racconto ha fatto venire fuori cose dimenticate (la manovra del Coach fra le regate, il compagno, gli amici) e regole in conflitto (la porta che faceva saltare una tappa intera senza scarto). **Applicato:** per ogni cambio grosso di forma (carriera, livello nuovo) si fa prima il racconto in chat, con i punti segnati [c'è], [deciso], [nuovo], [?]; i documenti si scrivono solo dopo il riassunto approvato.

## I conti fatti a voce si rifanno con la simulazione (voce 189, 14 dicembre 2026, sera)
Nel racconto della carriera avevamo detto «10 regate all'anno contando la regata extra»; dopo aver deciso che la regata extra fa saltare una regata di tappa, il massimo è 9. La simulazione l'ha mostrato subito (E2). **Applicato:** a ogni regola cambiata a voce, prima di scriverla nei documenti come numero, si rifà il conto con la simulazione, e il documento riporta il numero misurato.

## Prima di ogni push che tocca STATO.md, `node tests/controllo_testi.js` (14 dicembre 2026, sera)
Due commit di fila sono andati su GitHub con `STATO.md` a 7142 byte (limite 7000) e i controlli sono diventati rossi. **Applicato:** chi allunga «Dove siamo» lancia il controllo in locale prima del commit (un secondo), e accorcia le righe vecchie invece di aggiungere.

## Uno strumento che riassume deve controllare che le parti facciano il totale (14 dicembre 2026, sera)
Il revisore ha trovato che `tests/rivedi_regate.py` perdeva 59 contatti su 227 (regate prima della 1.3.46, «senza verdetto») e li scriveva come «0 diversi»: un riassunto che sembrava un controllo fatto. **Applicato:** lo strumento ora si ferma se contatti ≠ con verdetto + senza verdetto + non rigiudicabili, o se i diversi elencati non sono quelli contati; e la tabella separa «colpevole diverso» da «solo regola diversa» e riporta la versione del gioco, perché un confronto fra versioni diverse non è un tasso d'errore.

## Un verdetto diverso si spiega rifacendo il caso con l'ingrediente che manca (15 dicembre 2026)
Dei 5 verdetti diversi tre erano limiti dello strumento, ma solo guardandoli a mano sono usciti i due dubbi veri sulla giuria. **Applicato:** prima di dire «limite dello strumento» si rimette l'ingrediente mancante e si controlla che il verdetto torni; e un sospetto nato da un caso si conta subito su tutte le registrazioni.

## Di un giro rosso si legge l'uscita completa, non la coda (15 dicembre 2026)
Il registro di GitHub mostra solo le ultime 15 righe di un collaudo fallito: con la 192 A ho creduto che cadesse solo il confronto al bit, e invece cadevano anche due scene. **Applicato:** il numero scritto in «ESITO: FALLITO (n)» deve coincidere con le righe FALLITO lette; se no si scarica l'uscita intera (artefatto del giro). E uno strumento che salva un riferimento si rifiuta se il giro è incompleto (`collaudo_casi.py --salva` l'aveva riscritto con 3 scene su 39).

## Una modifica alla giuria si prova anche sul semaforo, prima di scrivere i criteri (15 dicembre 2026)
La 192 B passava tutti i suoi criteri ed era già scritta come versione pronta; cadeva solo `collaudo_semaforo.py`, che i criteri non nominavano. **Applicato:** i criteri di ogni voce sulla giuria comprendono `collaudo_semaforo.py` nei due browser (il verdetto non cambia da un istante all'altro), e i documenti dicono «entrata» solo dopo l'ultimo giro verde.

## Prima di scrivere un documento nuovo, guardare se c'è già (18 dicembre 2026)
Ho scritto da capo `PROPOSTA-VOCE-193.md` senza accorgermi che c'era già quella del 15 dicembre, con le soglie su cui Ale aveva dato il via; rimessa com'era prima di usarla. **Applicato:** prima di creare un file in `docs/` o in `sperimentale/`, `git ls-files` sul nome, e la voce di `DA-FARE.md` dice sempre dove sta la proposta.

## Un collaudo in background si controlla dal suo file, non con `ps` (18 dicembre 2026)
Ogni comando gira nella sua sandbox con i suoi processi: `ps` da un altro comando non vede il collaudo, e Python sotto `freno.py` tiene l'uscita in memoria finché non finisce. Ho creduto morto un collaudo ancora vivo e ne ho lanciato un secondo insieme (fermato subito). **Applicato:** i collaudi in background si lanciano con `python -u` e l'uscita in un file del blocco note; se il file è vuoto si aspetta l'avviso di fine, non si rilancia.

## `STATO.md` si misura prima del commit (18 dicembre 2026)
La sessione del 17 aveva allungato `STATO.md` a 7697 byte; il controllo T4 (al più 7000) l'ha visto solo dopo il push della 1.4.43, e due giri di controlli sono venuti rossi. Sul PC `controllo_testi.js` non gira (serve TypeScript e il proxy non lascia scaricarlo). **Applicato:** prima di ogni commit che tocca `STATO.md`, `wc -c docs/STATO.md` (al più 7000).

## Anche la controprova chiede un numero minimo di casi (18 dicembre 2026)
La controprova di M7 (velista avanti in poppa, 1.4.45) diceva «cadrebbe» con zero fotogrammi di poppa: la corsa era troppo corta e la condizione «niente poppa» la faceva passare. Era la regola del metro che non misura, applicata al criterio ma non alla sua controprova. **Applicato:** ogni controprova ha la sua soglia di casi (qui almeno 200 fotogrammi), scritta come quella del criterio.

## Registri e allegati di GitHub: il server cambia a ogni giro (18 dicembre 2026)
Ale ha dato il permesso per productionresultssa4.blob.core.windows.net, ma gli allegati dei giri arrivano da server gemelli col numero che cambia (sa4, sa6, sa7, sa11). **Applicato:** si aggiunge a `allowed_domains` il numero che compare nell'errore, sempre della forma productionresultssaN.blob.core.windows.net, e lo si dice nel rapporto. **21 dicembre:** con 40 allegati da server diversi gli elenchi lunghi o col `*` sono stati rifiutati in modo incostante; ha funzionato `gh run download ID -p "misura-gioco-*"` fuori dalla sandbox. Attenzione: fuori dalla sandbox `$TMPDIR` è `/tmp`, quindi si scrive con un percorso esatto nella cartella di lavoro di Claude.

## Il riepilogo di GitHub non mostra tutte le righe cadute (18 dicembre 2026)
Nel riepilogo dei giri (e in `--log-failed`) della 195 compariva solo «R3 le regate della Scuola» con «ESITO: FALLITO (3)»; le altre due righe cadute, le scene 15g e 15h, c'erano solo nell'uscita completa del collaudo, negli allegati. **Applicato:** quando il numero dei FALLITO mostrati non torna con quello dell'ESITO, si scarica l'allegato (`gh run download … -n collaudi-chromium-N`, con `XDG_CACHE_HOME` nella cartella temporanea) e si legge l'uscita intera. Registri e allegati arrivano da results-receiver.actions.githubusercontent.com e da productionresultssaN.blob.core.windows.net con N che va da 0 a oltre 30.

## Il giro completo prima della versione, anche quando i mirati sono verdi (18 dicembre 2026)
La 195 B, terza prova, aveva verdi tutti i collaudi mirati scelti (regole 15-16, semaforo, regola 18, casi) e N7 fuori dichiarato. Il giro completo della 1.4.47 ha però trovato `collaudo_giuria_virata` rosso: un contatto vero (29/11) giudicato al contrario. Quel collaudo riguardava la giuria ma non era nell'elenco. **Applicato subito:** il giro mirato di una modifica alla giuria comprende tutti i collaudi con «giuria» o con contatti veri (`giuria_virata`, `casi`, `regole_15_16`, `regola18`, `semaforo`), e la versione aspetta comunque il giro completo. **Lezione sui criteri:** «vince in almeno 18 coppie su 20» su un modello senza nulla di casuale non può non passare (193 P5); su un modello deterministico serve una soglia sulla grandezza.

## Una revisione indipendente prima di ogni versione con codice nuovo (18 dicembre 2026, livello Fiocco)
Per la 1.4.47 la revisione indipendente l'ha chiesta Ale, non io. Un revisore separato, che ha ricevuto solo la proposta, il codice e i risultati, ha trovato in dieci minuti: un difetto vero (l'avviso «la vela sbatte» sul Fiocco usava l'angolo morto della Deriva), numeri riportati meglio di come uscivano (G3, G6), un'ipotesi cambiata dopo aver visto il criterio fallire e non detta, e la causa sbagliata di un rosso (io avevo detto 1.4.45; era la 1.4.44, verificato). **Da ora:** prima di pubblicare una versione con codice nuovo nel gioco, una revisione indipendente con un revisore separato, senza aspettare che la chieda Ale; il suo rapporto e cosa si è corretto vanno nel CHANGELOG. E un rosso non si attribuisce a una versione senza averla provata come riferimento.

## I criteri non vedono quello che non nominano (19 dicembre 2026, 1.4.48-1.4.50 e voce 114)
Tre versioni, e ogni volta il difetto era fuori dai criteri: un verdetto della giuria che poteva restare per sempre, rotte che giravano la boa dal lato sbagliato, le scritte della barra del fiocco nascoste. Due li ha trovati il revisore indipendente, uno il controllo di un numero fuori soglia. **Applicato:** prima di misurare si scrive anche «che cosa potrebbe andare storto senza che nessun criterio se ne accorga», e per ogni cosa visibile il collaudo controlla che si veda.

## Un giro verde può aver perso dei pezzi (19 dicembre 2026, voce 114)
Un pezzo della misura era caduto scrivendo l'uscita e GitHub l'aveva segnato verde: 130 regate contro 150, coi contatti «prima del via» che sembravano cambiati e non lo erano. **Applicato:** `misura.yml` scrive direttamente nel file e fallisce se lo script cade; `confronta_boe.py` si rifiuta di confrontare liste di regate diverse.

## Rileggere la differenza prima di lanciare, non dopo (19 dicembre 2026, voce 114)
Quattro varianti sono partite con un errore mio (la barca scartava anche con l'altra lontana), visto solo rileggendo la patch successiva. **Applicato:** prima di un lancio di più varianti si rilegge tutta la differenza, ramo per ramo, chiedendosi che cosa fa la barca quando non c'è pericolo.

## «File non trovato» è un controllo non fatto (19 dicembre 2026, 1.4.50)
La 1.4.50 è uscita col controllore dei nomi rosso: l'avevo lanciato col nome sbagliato, aveva risposto «file non trovato» e non me n'ero accorto; i controlli rossi li ho visti tre push dopo. Nessun effetto sul gioco (un interruttore delle misure letto e mai dichiarato). **Applicato:** prima di un tag si lanciano i controlli veloci con i nomi scritti in `controlli.yml`, e l'esito di `controlli.yml` si legge dopo ogni push, non a fine blocco.

## Cambiare barca: ogni costante di una coppia si scala insieme (19 dicembre 2026, 1.4.51)
Il Fiocco aveva l'inerzia di rollio scalata e lo smorzamento no, e nessun criterio guardava lo sbandamento in virata: G3 misurava solo velocità e tempi e passava 20 su 20. Il difetto l'ha trovato Ale giocando. **Applicato:** per ogni barca nuova si elencano le costanti della Deriva rimaste uguali e si dice perché; le virate si provano anche in raffica, contando le scuffie accanto a quelle della Deriva.

## Provare il comando nel momento in cui serve, non solo in quello comodo (19 dicembre 2026, 1.4.52)
Il fiocco a collo passava 30 prove su 30, ma tutte premevano il tasto a velocità zero: da 14 nodi la barca nel vento va subito indietro, e lì il tasto non faceva niente. L'ha trovato il revisore. **Applicato:** per ogni comando nuovo una prova parte dalla situazione già avviata (la barca che arretra, che sbanda, in ritardo di qualche secondo). E quando si prende un coefficiente si copia anche la formula con cui la fonte l'ha diviso.

## Una barca che va troppo forte: guardare tutte le forze, non solo quella che spinge (19 dicembre 2026, 1.4.53)
Al traverso il Fiocco correva troppo e il primo sospetto era lo scafo. Scafo e spinta erano giusti: mancava la forza di lato, quindi l'equipaggio non era mai al limite. I banchi della 193 arrivavano a 5 m/s al traverso e non potevano vederlo. **Applicato:** per ogni barca nuova si confrontano con la fonte spinta, forza di lato e resistenza, a ogni andatura e fino al vento più forte giocabile. E una correzione suggerita dal revisore si collauda come codice nuovo: la prima, di una riga, faceva scuffiare 6 virate su 144.

## Un collaudo rosso a caso: prima si confronta la cosa con se stessa (19 dicembre 2026, M4)
M4 è stato rifatto quattro volte «finché passava». È bastato misurare lo stesso disegno due volte per vedere 19,5 ms di differenza inventati dal metro. **Applicato:** ogni misura di tempo ha due controprove, lo stesso codice due volte (deve dare zero) e un costo aggiunto apposta (deve cadere). Un rosso a caso si studia alla seconda volta, non si rilancia.

## Correggere un difetto ne scopre un altro che lo copriva (19 dicembre 2026, voce 200)
Tolto il salto dello sbandamento, le scuffie sono passate da 1 a 61: il salto nascondeva un equipaggio che a 45° rientrava. Quattro varianti sui tempi non cambiavano niente; una traccia passo passo di una sola virata l'ha mostrato subito. **Applicato:** se due varianti non spostano il numero, si guarda un caso passo passo prima di provarne altre. E la scelta si conferma su una griglia mai guardata.

## Un comportamento nuovo si prova anche dove non serve (19 dicembre 2026, voce 200)
L'equipaggio che passa in anticipo andava bene in tutte le virate, ma la stessa regola scattava anche a barca ferma nel vento e la rovesciava. I banchi provavano solo le virate decise; l'ha trovato il revisore, e al giro dopo lo stesso difetto nelle virate fatte piano. **Applicato:** per ogni regola nuova del motore si elencano gli stati in cui la condizione può essere vera (ferma, indietro, piano, C, poppa) e almeno uno entra nel banco con la sua controprova (H8, H9).

## Un collaudo del disegno deve guardare il disegno (19 dicembre 2026, voce 201)
Due volte il collaudo dei filetti è stato verde senza misurare niente: prima il quadro era largo zero (pagina ancora al menu), poi leggeva lo stato calcolato e non i tratti disegnati, e su un bordo solo. La prima volta l'ha mostrato una controprova caduta, la seconda il revisore togliendo i filetti. **Applicato:** un collaudo del disegno controlla per primo che il quadro abbia una misura, legge tratti o pixel, prova i due bordi, e ha come controprova il gioco senza la cosa nuova.

## Un difetto chiaro trovato per strada si corregge, non si mette in lista (19 dicembre 2026, 1.4.56)
Chiusa la 1.4.55, due difetti piccoli erano finiti in DA-FARE; Ale ha chiesto perché. La correzione erano quattro righe. **Applicato:** un difetto chiaro trovato dal revisore si corregge prima di chiudere, o nella versione subito dopo se tocca un'altra barca; in lista solo ciò che chiede una scelta.

## Un punto giusto sulla vela può sembrare sbagliato visto dall'alto (19 dicembre 2026, 1.4.57)
Il filetto della randa era sulla balumina, ma a un'altezza che dall'alto cadeva a metà vela. **Applicato:** la posizione di un disegno nuovo si sceglie su una tavola di immagini con più varianti, ai due bordi, prima di pubblicare.

## Un «mai più lento della barca» vale quanto la barca (19 dicembre 2026, F2.1)
La rotta del Fiocco non era mai più lenta della barca guidata, ma quella barca andava circa il 15% più piano: passava anche con la tabella sbagliata. L'ha mostrato la controprova (1 caso su 299). Un avversario simulato, che non usa il calcolo da controllare, ha distinto le due tabelle (315 casi contro 143) e ha trovato un limite vecchio anche nella Deriva. **Applicato:** prima di fidarsi di un confronto con una barca si guarda quanto è lontana dal limite; se la controprova non vede niente, si cambia metro e lo si dichiara.

## Un calcolo fatto a pezzi trova il gioco cambiato (19 dicembre 2026, 1.4.59)
Dividere il calcolo della rotta per non bloccare la pagina ha aperto due casi nuovi: il giocatore che intanto va altrove (vento e barca non sono più quelli) e un errore che lascia il pulsante spento. Li ha visti il revisore, non le 400 regate. **Applicato:** ogni lavoro che dura più di un istante ha nel collaudo tre prove in più: lasciato a metà, rifatto subito, finito con un errore.

## Dopo un ritocco si riguarda l'immagine (19 dicembre 2026, 1.4.60)
Mettere i pulsanti della moviola su una riga ha allargato il riquadro fin sopra uno strumento: tutti i collaudi erano verdi, l'ha mostrato la foto. **Applicato:** ogni ritocco di grafica, anche di una riga, si chiude con una foto nuova; e il difetto visto diventa un controllo.

## Prima di misurare si rileggono le decisioni (20 dicembre 2026, 1.4.61)
I rivali del Fiocco sono stati tarati con 4 barche, ma «sempre sei» era deciso dal 14 dicembre: la conferma è stata rifatta. **Applicato:** prima di scrivere le condizioni di una misura, `grep` delle decisioni su barche, vento e percorso. E prima del push della versione si lancia anche `node tests/controllo_testi.js`: qui il rosso l'ha trovato GitHub, a versione già pubblicata (`STATO.md` troppo lungo).

## Il banco fa solo gesti che il gioco permette (20 dicembre 2026, 1.4.62)
Nel banco della virata la barra, arrivata la prua, saltava in un passo: frenava la barca vecchia di 10 punti e faceva sembrare il difetto quasi risolto. L'ha visto il revisore. **Applicato:** nei banchi la barra si muove sempre alla velocità del gioco (1,6 al secondo), e il «prima» si confronta con una misura già scritta: se non torna, si cerca perché. E mai aspettare un processo con `pgrep -f` dentro un ciclo: trova sé stesso e non finisce (persi 10 minuti).

## Una correzione che vieta deve lasciare sempre una via d'uscita (20 dicembre 2026, 1.4.63)
La prima stesura della 207 vietava al rivale le rotte «peggiori di adesso». Le due scene vere passavano, zero contatti su 80; ma con due barche affiancate tutte le rotte risultavano peggiori e il rivale restava fermo. L'ha trovato il revisore con una scena che io non avevo. **Applicato:** quando si aggiunge un divieto alla guida, la prima scena da scrivere è quella in cui la barca deve ancora poter fare la cosa giusta, prima di lanciare le misure grandi.

## Prima di lanciare si controlla che la misura veda la soglia (20 dicembre 2026, 1.4.63)
La soglia era +5% di contatti, ma 150 regate oscillano da sole di ±20%: lo stesso codice è sembrato neutro (+3%), poi da bocciare (+12%), e con 1500 regate migliora (−8%). **Applicato:** ogni criterio in percentuale dice quante regate servono, calcolate prima dalle regate già fatte, e il risultato si scrive sempre con la sua fascia. Se cambio idea due volte sulla stessa scelta, parte un revisore solo su quella domanda.

## Chi sceglie cosa controllare deve conoscere i divieti (21 dicembre 2026, voce 214 passo 0)
La guida nuova controllava fra gli scafi solo le 6 prue più vicine alla rotta; il primo conto, quello che le sceglieva, non sapeva del divieto di passare davanti, e le 6 erano tutte vietate: il ripiego teneva la rotta e la barca passava davanti. E la frenata nella previsione era istantanea, mentre la barca vera rallenta in secondi. L'hanno mostrato le scene costruite, non i numeri delle regate. **Applicato:** il conto che sceglie i candidati usa gli stessi divieti del conto preciso, e si scorre la lista finché ci sono scelte permesse; ogni previsione usa la dinamica misurata sul banco (qui la frenata), non un numero fisso; prima del giro grande, scene costruite con la traccia passo per passo.

## Un collaudo nuovo esce con errore quando fallisce, e sceglie come sceglie il giocatore (21 dicembre 2026, 1.4.64)

Il primo giro di `collaudo_allenamento_flotta.py` stampava «13 FALLITI» ed era verde: lo script non usciva con 1. E 12 di quei 13 erano veri per una ragione sbagliata: la guida scelta da codice non passava da `allMostra`, che è dove la scelta entra nella regata. **Applicato:** ogni collaudo nuovo finisce con `sys.exit(1)` se c'è un fallimento (si verifica una volta guardando che un caso rotto faccia diventare rosso il giro); le scelte di un menù si fanno passando dalla funzione che il clic chiama, e il collaudo controlla che la scelta abbia effetto (qui: decisioni nuove > 0).

## Una variante nuova: il verso si legge nel codice, il ramo nuovo va in cima e ha il suo contatore (21 dicembre 2026, voce 214)

Due errori miei nella stessa sera, tutti e due trovati dal revisore: (1) il «lato sbagliato» della boa scritto a memoria col verso rovesciato (`roundCheck` dice +1 per il giro giusto), così la variante `o` scartava le prue buone; (2) il ramo `y` («vicino alla boa la guida di oggi») messo dopo l'azzeramento delle memorie e dopo la decisione tenuta, così misurava un'altra cosa. In più una variante (`r`) che non poteva cambiare niente per costruzione. **Da ora:** (a) il verso o il segno di una regola del gioco si copia dalla funzione che la conta, con la riga citata nel commento; (b) una variante che «lascia decidere un'altra guida» si mette in cima, prima di tutto quello che scrive sulla barca, e ha un contatore che il lettore riporta (se è zero o quasi, si dice); (c) prima di lanciare una variante si chiede «in quale caso darebbe un risultato diverso?»: se la risposta è «mai», non si lancia; (d) il revisore guarda il codice di ogni variante **prima** del giro, non durante (oggi due giri fermati e rifatti).

## Un confronto fra flotte di grandezza diversa si fa per coppia o per barca (22 dicembre 2026, voce 216)

Nella prima stesura della 216 ho messo accanto «contatti a regata» di una nostra regata a 6 barche e udienze per prova di flotte da 25-40 barche, e ne ho tratto che eravamo «nella fascia» del racconto di Ale; ho anche scritto a memoria che chi aveva toccato «aveva fatto i giri», mentre il verbale dice che si era ritirata. Il revisore li ha trovati tutti e due. **Da ora:** un conteggio fra flotte di grandezza diversa si riporta per coppia di barche e per barca, e se le due fonti non contano la stessa cosa (udienze contro contatti) si scrive che il confronto non regge; ogni fatto preso da un verbale si cita dal testo, non dal riassunto.

## La prova di uno strumento usa un riferimento che non passa dalla stessa misura, su tutta la fascia (22 dicembre 2026, voce 216 passo A)

Per la velocità d'urto avevo scritto «scene del banco con velocità nota, da ferme a 2 m/s»; il riferimento scritto ignorava lo scarroccio e non passava, quello che l'ha sostituito misurava di nuovo gli spostamenti dei centri, e le scene arrivavano solo a 0,24 m/s. Il revisore l'ha detto. **Da ora:** il riferimento di uno strumento si calcola per un'altra strada (qui: da velocità e prua), si prova su tutta la fascia che poi si legge, e se si cambia dopo aver visto il risultato si scrive «non verificato come era scritto», non «passa».

## Una misura nuova riparte dalle condizioni di quella a cui si confronta (22 dicembre 2026, voce 216)

Il passo A riusava lo strumento della 210 col suo valore predefinito (60 s di preparazione), mentre i numeri della 214 a cui lo confrontavo e le regate di Ale hanno 3 minuti: i contatti prima del via erano un terzo. L'ho visto solo preparando il passo B, e ho rifatto la serie. **Da ora:** prima di lanciare una misura che si confronta con un'altra, si elencano le opzioni della misura vecchia (preparazione, venti, casi, versione del gioco) e si scrivono nel comando.
- **Anteprima breve prima del giro grande (voce 216, 22 dic):** 10 semi (30 regate per barca, 15-25 minuti) prima di 100 semi (2-4 ore). Ha scartato E3, E4, F4, F2 e mostrato il difetto delle partenze di B4+F2d, risparmiando quattro giri grandi. Si fa sempre quando le varianti sono più di una e il giro grande dura ore; l'anteprima indica, non decide.
- **Rendere più efficace una manovra che c'è già, non aggiungerne una nuova (voce 216, idea di Ale):** le frenate d'emergenza nuove hanno peggiorato i contatti, la frenata già in atto aiutata li ha ridotti. Prima di inventare un comportamento si guarda se la guida ne ha già uno da rinforzare.
- **Le righe «cambia al bit rispetto alla vX» vanno ripetute nella voce nuova del CHANGELOG** finché il riferimento del collaudo non si sposta (22 dic: la 1.4.64 e la 1.4.65 non le avevano ripetute, il giro notturno 51007417027 è diventato rosso con cinque collaudi «non dichiarati»). `tests/noti.py` legge solo la prima voce. A ogni versione nuova si copiano dalla voce precedente.
- **Prima di misurare una variante si rileggono le decisioni che la riguardano** (voce 216, 22 dic): l'aiuto doveva valere «mai col giocatore», la variante misurata in due giri grandi non lo controllava e me ne sono accorto solo portandola nel gioco; conferma da rifare. Da ora le condizioni decise da Ale si scrivono come elenco nella proposta e si spuntano nel codice prima del primo giro.
- **Uno strumento per GitHub si prova in una copia pulita del commit** (voce 218, 23 dic): tre giri falliti per un percorso relativo che sul PC non si vedeva, perché lì il codice era già modificato. Da ora, prima di lanciare: `git archive HEAD` in una cartella nuova e lo stesso comando del giro da lì.
- **Il revisore si chiama prima della misura lunga, non dopo** (voce 218, 23 dic): tre revisori hanno trovato difetti veri prima delle conferme; l'ultimo ha visto che una mossa d'aiuto faceva ignorare il giocatore per 5 s, cosa che i numeri non mostravano. Da ora: codice, revisore, correzioni, poi la conferma.
- **Una misura che non si muove si butta** (stessa voce): la prima prova dei fotogrammi era fatta a gara ferma. Ogni misura stampa anche il tempo di gara trascorso.
- **La causa si conta prima di scrivere il rimedio** (voce 218, 23 dic): il rimedio `l` si basava su «la mossa interrotta vicino al giocatore», ma solo in 3 contatti su 138 il rivale ne aveva avuta una nei 20 s prima; il contatore è arrivato insieme al rimedio e la prova è costata tre ore. Da ora: prima il contatore sulle regate che ci sono, poi il rimedio.
- **Una conferma fallita si rifà una volta sola, e la somma conta** (stessa voce): la regola nuova chiede di passare anche sommando i numeri della prova fallita, così non si riprova finché esce bene.
- **Prima di un commit col codice si lanciano tutti e otto i controlli veloci, non un sottoinsieme** (voce 218, 23 dic): la 1.4.68 è uscita col controllo dei nomi rosso perché ne avevo lanciati solo alcuni. L'elenco è in `.github/workflows/controlli.yml`.
- **Una funzione con un interruttore automatico si prova sul PC di chi gioca prima di chiamarla fatta** (voce 218, 23 dic): la 1.4.68 era confermata su 300 regate ma da Ale il freno la teneva spenta, e l'ha scoperto lui con una riga nella Console. Da ora: chi aggiunge un interruttore lo collauda anche alla velocità misurata da Ale (21 ms).
- **Uno strumento cambiato si fa partire una volta qui prima di mandarlo su GitHub** (voce 218, 23 dic): il confronto al bit della 1.4.71 è fallito in tutti i pezzi perché la copia temporanea non aveva il `CHANGELOG.md`, e l'ho saputo venti minuti dopo. Basta vedere che la copia si crea e la regata comincia.
- **La conferma usa lo stesso metro scritto nella regola** (voce 218, 24 dic): il rientro degli anticipati era definito su 90 s e l'ho confermato con un conto fino a 180 s senza dirlo; l'ha visto il revisore. Prima di lanciare una conferma si confronta il campo che lo strumento conta con la frase della regola.
- **Prima di chiedere un articolo ad Ale si cercano titolo e file in casa** (voce 129, 24 dic): gli ho fatto scaricare «Science of the 470 Sailing Performance», che era già la fonte F4 e stava in `fonti-pdf/` da ottobre. Da ora: `ls fonti-pdf` e `grep` dell'autore in `FONTI-PUBBLICHE.md` e `LIBRERIA.md` prima di mandare un link.
- **Un lettore si prova con dati finti che devono fallire** (voce 218, 24 dic): il primo lettore delle boe sbagliate diceva «passa» anche con zero casi, e contava zero errori alle barche che non finivano il lato; l'ha visto il revisore. Da ora ogni regola ha un numero minimo di casi, chi non finisce si conta a parte, e prima della prova il lettore legge un file buono e alcuni rotti.
- **Ad Ale si dice di quale prova si parla** (24 dic, «prima hai detto passa… poi no»): due rimedi diversi nello stesso rapporto vanno separati col nome della cosa, non con «passa» e «non passa» sparsi.
- **Una patch di prova, spenta, deve essere identica al gioco** (voce 218, 24 dic): riscrivendo una riga avevo spento un controllo sia nella base sia nella variante; l'anteprima «passava» e non valeva niente, 40 minuti di GitHub buttati. L'ha visto il revisore. Da ora, prima di lanciare: confronto al bit fra il gioco e la patch con le costanti spente, e revisore prima dell'anteprima, non solo della conferma.
- **Prima di dire «causa trovata» si controlla l'effetto che si vede, non solo quello che lo spiegherebbe** (voce 219, 24 dic): la quota di spinta del fiocco sembrava la causa delle due barche simili; il numero giusto da confrontare era la velocità persa senza fiocco, e lì il gioco torna con la fonte. Gli abbuoni di regata sono una fonte buona per queste domande.
- **Un controllo non passato non si declassa senza spiegarlo** (voce 219, 24 dic): «la scotta migliore salta a 150°» era il segno di un errore nella forza della vela, e l'avevo messo fra i minori; l'ha ritrovato Ale giocando. Le forze si controllano da sole, prima della velocità.
- **Le attese si provano prima sulla misura vera** (voce 219, 24 dic): cinque controlli non li passava nemmeno la vela misurata in galleria, quindi non dicevano niente. Da ora, prima di giudicare il gioco, il banco gira sul riferimento; e se due fonti non concordano il risultato è una fascia, non un numero.
- **Dopo un cambio della barca le controprove dei collaudi possono girare a vuoto** (voce 219, 24 dic): quattro collaudi erano rossi non per un difetto ma perché sui semi scelti per la barca vecchia la situazione da provare non capitava più. Si cercano semi nuovi e si scrive quanti se ne sono provati; non si abbassa la soglia.
- **Togliere un limite si prova guardando che cosa quel limite evitava** (voce 219, 24 dic): il boma dei rivali tenuto a 41° serviva a non strambare a vela aperta; tolto e basta, quasi tutte le strambate lo erano. L'ha trovato la soglia scritta prima, alla prima regata.
- **Un aumento su casi rari si rifà su semi nuovi prima di chiamarlo difetto, o caso** (voce 219, 24 dic): boe sbagliate 1 contro 7 su 320 regate; su altre 320, 6 contro 6.
- **Un conto va separato per momento della regata** (voce 219, 24 dic): «scuffie 284 → 77» contava anche le barche già arrivate, 179 su 284. L'ha trovato il revisore. Da ora lo strumento divide: in gara, dopo l'arrivo.
- **Un effetto scritto nel codice del giocatore va cercato anche in quello dei rivali** (voce 219, 24 dic): il colpo del boma in strambata mancava ai rivali; l'ha notato Ale chiedendo perché non scuffiassero lì.
- **Un metro con un tetto va fatto parlare quando lo tocca** (voce 219, 25 dic): lo strumento teneva il dettaglio di 6 scuffie per barca e «367 in gara» era solo un minimo. Ora scrive quante ne restano senza dettaglio.
- **Le misure dei rivali si fanno anche coi giri di penalità** (voce 219, 25 dic): nelle regate normali il colpo del boma non cambiava niente; il guaio era tutto nei giri.
- **Uno strumento non imita il gioco, lo esegue** (voce 219, 25 dic): la prima mappa delle manovre aveva i rivali riscritti a mano e sei difetti messi apposta non li vedeva; rifatta sul codice vero li vede. Uno strumento nuovo si prova con difetti messi apposta, e ogni difetto non visto chiede una prova in più.
- **`sperimentale/manovre/prova.js` si lancia a ogni modifica di barca o rivali** (voce 219, 25 dic): 936 caselle in circa 80 s, confronto con `base.json`; a versione chiusa `--accetta`.
- **Quando un caso noto cambia si controlla con la versione di prima, non con l'elenco** (voce 219, 25 dic): `pilota_lezioni` sembrava cambiato dalla 1.4.77 ed era l'elenco rimasto indietro di una versione.
- **Prima di dare la colpa al gioco si guarda chi guida la prova** (voce 219, 25 dic): la virata del giocatore sembrava lenta per la scotta; era il mio pilota che non teneva la barra a fondo. L'ho detto ad Ale prima di provarlo. Da ora: due tracce passo per passo, poi la causa.
- **Un rosso in un solo browser si ripete decine di volte sulle due versioni prima di chiamarlo caso** (1.4.78, 25 dic): `raddrizzata` falliva una volta su quattro ed era un difetto vero (14 su 60 contro 0); 320 regate non lo mostravano. `suoni_zoom`, ripetuto uguale, era un caso (18 prove su 18 sotto soglia). E quando un collaudo «sposta la barca di colpo» e fallisce, si cerca dove il gioco fa lo stesso salto.
- **Un comando di rete per volta**, solo con github.com e api.github.com: due insieme e uno viene rifiutato.
- **Lo sbandamento si legge col segno** (1.4.80, 26 dic): in uscita di virata la barca pende ancora dal lato vecchio; col valore assoluto la regola si spegneva dopo un secondo. L'ha trovato il revisore, non le mie misure.
- **Un caso noto che peggiora si misura su semi mai guardati, con e senza la modifica, e con la regola scritta prima** (1.4.80): «11,7% di anticipi» su 60 partenze era 4,6% su 240. Un rosso si spiega col caso preciso (registro del Coach, voci della giuria) prima di toccare il collaudo.
- **Sul PC di Ale al più 4 processi, e i collaudi a orologio vero da soli** (25 dic): con 5 insieme 71 °C e più lento; `pannello` falliva solo in compagnia. **Due giri GitHub con la stessa patch e lo stesso `solo` si annullano** (cambiare una parola in `solo`).
- **Una raffica di prova sale in 3 secondi, non di colpo** (voce 219 V8, 26 dic): col gradino il picco di sbandamento arrivava prima di ogni reazione e la misura non diceva niente.
- **Prima di usare un punto letto da un grafico si legge la legenda dei simboli** (V7): l'1,03 «del fiocco» era dello spinnaker.
- **Tolto un difetto, si cercano le costanti nate per aggirarlo** (V15, trovato dal revisore): l'angolo d'attesa dei rivali del Fiocco compensava il fiocco che spingeva da mollato.
- **Un numero che somiglia alla fonte non basta: la fonte deve parlare dello stesso caso** (V15): «senza fiocco» non è «fiocco che sbatte», e la somiglianza ha nascosto il difetto due giorni.
- **Per provare una copia del gioco, copie vere e non collegamenti** (26 dic): un collegamento a `sperimentale/` faceva leggere il gioco del repository. **E una misura per volta:** due insieme, PC a 92 °C.
- **Le modifiche fatte su consiglio del revisore si fanno rivedere anche loro, prima di uscire** (1.4.81-82, 26 dic): saltato, e in moviola c'era un difetto. **Prima del push girano tutti e otto i controlli veloci,** anche `controllo_testi.js` e `controllo_nomi.js`.
- **Prima di scrivere un'attesa si legge la formula e si guarda se il numero c'è già** (voce 222, 26 dic): 4 attese su 7 erano già decise dal codice o dalla mappa. Non erano prove. E una fonte si confronta solo col suo caso: vela cazzata non è vela aperta.
- **Quando il pilota di prova si comporta peggio dei rivali, il primo sospettato è il pilota** (voce 222, 26 dic, trovato da Ale guardando i filmati): una regola istantanea del gioco, rallentata alle mani, ondeggia da sola. **E un colore che riassume più prove deve dire quale prova si vede.**
- **Un controllo si legge dal suo codice d'uscita, mai da `tail`** (voce 222, 26 dic): `controllo | tail -1 && git push` va avanti anche se il controllo è rosso, ed è successo. Prima del push `set -o pipefail`. **E una prova con un solo momento di partenza non basta:** a 3 nodi il difetto usciva solo partendo 3 secondi dopo.
- **Il valore «oggi» di una soglia si rimisura oggi, non si copia dall'ultimo esito scritto** (voce 222 §21, 26 dic): copiati dalla 1.4.62, due criteri bocciavano anche il gioco com'è. Trovato dal revisore.
- **Una soglia «al più +10% rispetto alla versione prima» lascia sommare gli aumenti** (voce 222, 27 dic, domanda di Ale): cinque +5% di fila passano tutti e fanno +28%. Sui contatti fra rivali il limite si conta anche dalla versione col numero più basso, stesse regate; una versione vecchia qualsiasi non basta, se aveva più contatti. **E un controllo si prova rimettendo il difetto:** `fiocco_sbandamento.js` passava anche con la regola sbagliata, e non era in nessuna lista.
- **Le fasce dichiarate prima valgono anche nel lettore dei risultati** (voce 222, 27 dic, trovato dal revisore): avevo scritto tre fasce di vento e poi sommato 6-30 nodi in un conto solo; «non passa» era falso fino a 20 nodi, e ci avevo pure costruito sopra una spiegazione. Prima di spiegare un «non passa» si guarda in quali venti sta.
- **Il nome dato a una prova deve dire che cosa fa davvero il pilota** (voce 222 §24, 27 dic, trovato dal revisore): «chi lascia orzare la barca» era un pilota che orzava apposta, e il risultato sembrava la straorza cercata. Prima di dire «la barca fa da sola» si prova con la barra al centro. **E un effetto che esce solo spegnendo un comando non è ancora un meccanismo:** è l'ipotesi stessa.
- **La mediana non racconta la sequenza** (voce 222 §24 bis, 27 dic, trovato dal revisore): «scuffie a 106°, orza fino a 24°» sembrava «prima il traverso, poi la scuffia», ma erano prove diverse. Per dire «prima A, poi B» si conta prova per prova in quante A viene davvero prima di B.
- **Un numero noto che peggiora si segue passo per passo** (1.4.86, 27 dic): «strambata controllata non completata» da 4 a 15 su 100 sembrava un danno della barca nuova ed era il pilota, che il difetto l'aveva da mesi, nascosto fra i «fallimenti noti». La prima spiegazione era sbagliata: l'ha detto la traccia, non il ragionamento.
- **Prima di contare le prove, contare i casi diversi** (1.4.87, 27 dic): 72 prove con 18 timonieri erano 8 casi, perché il timoniere non cambiava niente. Prima di fissare un minimo si controlla quali variabili muovono davvero il risultato, e si variano quelle.
- **Un criterio con zero casi va scritto «non misurato» in ogni riga del lettore** (voce 222 §25, 27 dic): la regola dei 10 casi stava su due criteri, gli altri davano «passa» con 0 scuffie contro 0. **E un controllo del disegno che usa la stessa formula del disegno non è un controllo:** si guarda l'immagine.
- **Se una cosa dipende da come ci si è arrivati, si prova anche con un'altra partenza** (voce 222 §25, 27 dic, trovato dal revisore): la farfalla a 160° c'era per la velocità di lancio della prova, e io l'avevo spiegata con la fisica della barca. Dove c'è una soglia per accendere e un'altra per spegnere, lo stato all'inizio decide il risultato.
- **Uno «zero casi» vale solo per quello che il controllo guarda** (voce 224, 29 dic): il conto dei seguiti su chi non c'è più guardava le persone e non i circoli, e ho detto «zero» quando qualche frase su un circolo lasciato c'era ancora. Accanto a uno zero si scrive cosa è stato contato; e a ogni scelta nuova ci si chiede di chi parla la frase, e se quando arriva è ancora lì.

**27 dicembre 2026 (voci 222 e 219).** Un difetto «trovato» può essere nel metro: la virata del Fiocco «ripartiva presto» soprattutto perché il banco usciva a 60-76° dal vento e la fonte era letta come un numero solo. **Applicato:** prima di correggere si rilegge la fonte punto per punto e si guarda la prua, non solo la velocità. E prima di lanciare regate si cerca nel codice chi usa davvero il dato cambiato: 320 regate sono uscite identiche perché con 6 barche nessuno lo leggeva.

**27 dicembre 2026 (1.4.88).** Un giro di 60 regate buttato: le lettere della variante, scritte a mano, spegnevano «i rivali guardano avanti» sia nel gioco sia nella patch. **Applicato:** `misura_218.py --var gioco`, e prima di lanciare si confronta la copia col gioco riga per riga.

**27 dicembre 2026 (1.4.89, voce 223).** Il collaudo scritto da chi scrive il codice era verde con sette difetti dentro: quattro varianti rotte su otto passavano. **Applicato:** le varianti rotte si provano prima di mandare il giro lungo su GitHub. E le bozze del pannello erano sparite: **una bozza si salva nel progetto prima di mostrarla.**

**27 dicembre 2026 (1.4.90, voce 141).** Il diario non salvava i punti di penalità, e il collaudo era verde: chi scrive il codice aveva dimenticato lo stesso campo in tutti e due. **Applicato:** quando si copia un dato da una riga già esistente, il collaudo parte dall'elenco dei campi di quella riga, non dalla memoria. E non si tocca il codice mentre un collaudo lungo lo sta leggendo: un giro buttato.

**27 dicembre 2026 (1.4.91, voce 198).** Un controllo rosso della moviola era sbagliato lui, non il gioco, ed era rosso da versioni senza che nessuno lo guardasse; e una frase accorciata aveva perso il «non» («non cazzare»). **Applicato:** un rosso si confronta subito con la versione di prima, per sapere di chi è; quando si accorcia un testo di manovra, il collaudo confronta i verbi con la frase intera.

**28 dicembre 2026 (1.4.92, voce 141).** Un nome di funzione nuovo (`invPrima`) c'era già in un altro file: con gli script separati la seconda copia vince in silenzio. E la revisione ha trovato un pulsante che portava alla tappa sbagliata, perché il collaudo apriva le finestre dal codice e non dai pulsanti. **Applicato:** prima di scegliere un prefisso si cerca in tutti i file di `js/`; ogni pulsante nuovo si preme almeno una volta nel collaudo, arrivandoci dalla strada del giocatore; e per ogni obiettivo ci si chiede se si vince senza correre.
In più: il confronto con la versione di prima era rosso su GitHub e verde sul PC, perché un sorteggio non aveva il seme. **Applicato:** un confronto rosso si rifà prima fra la versione vecchia e sé stessa.

**28 dicembre 2026 (collaudo della protesta, voce 223).** Il giro notturno era rosso in Chromium (3 regate su 20 diverse dalla 1.4.88) e verde in Firefox: apertura e corsa erano in due `evaluate`, e i fotogrammi in mezzo pescavano numeri a caso. La regola c'era già ed è stata saltata scrivendo il collaudo nuovo. **Applicato:** apertura e corsa insieme; controprova sui tre semi, insieme uguali e separate diverse, 3 su 3.

**28 dicembre 2026 (riesame della carriera, voce 224).** L'inverno è stato costruito per primo e si vedeva dopo tre ore di gioco: nessuna proposta diceva quanto bisogna giocare per arrivare alla novità. **Applicato:** nell'ordine dei lavori c'è la colonna «quanto si gioca per vederlo», e si comincia dal pezzo che si vede prima. E un disegno complicato (costruire ogni volta una scena nuova) era nato da una cosa creduta impossibile e mai provata, copiare la regata: provata, funziona. **Applicato:** prima di scartare una strada perché «non si può», la si prova fuori dal gioco.
In più: corsa e prova in due `evaluate`, saltata di nuovo la regola scritta la mattina stessa (2 rossi su 10, colpa del collaudo). **Applicato:** la regola sta nel `README.md` degli strumenti, accanto al comando; se ricapita, diventa un controllo automatico come `controllo_commenti.py`.

**28 dicembre 2026 (voce 224, richiesta capita male).** Ale ha chiesto il riesame di quello che sta «fuori dalla regata», cioè la storia. Claude ha lavorato un giorno su schermate e misure, e non si è fermato quando Ale ha chiesto perché. **Applicato:** prima di un lavoro grosso, due righe in chat («ho capito questo, alla fine avrai questo») e si aspetta il sì; se Ale chiede il perché di una cosa, ci si ferma e si risponde.

**28 dicembre 2026 (1.4.93, fine regata).** Le quattro correzioni passavano tutti i miei controlli, e la revisione separata ha trovato sette casi. Avevo provato solo la strada che avevo in mente: la coppa si leggeva a fine tappa, ma non uscendo da «Menu», ricaricando la pagina o ritirandosi; il riquadro nuovo aveva rotto la rotella e le finestre piccole; i punti scritti venivano da una formula rifatta e non da quella del punteggio, che ha un tetto. **Applicato:** prima di scrivere una correzione si elencano le uscite (Menu, Esc, pagina ricaricata, ritiro) e i modi di scorrere (tasti, rotella, finestra piccola), e il collaudo le prova coi pulsanti veri; un numero scritto sullo schermo si confronta col numero che il gioco usa.
La seconda revisione ne ha trovati altri due: il collaudo delle finestre piccole fermava la pagina, e così in Firefox dava 5 su 5; con la pagina viva era 0 su 5. **Applicato:** quello che si vede sullo schermo si prova con la pagina viva.
I tempi: quattro difetti piccoli hanno preso quasi tre ore, e ad Ale era stato detto «pochi minuti» parlando di un pezzo solo. **Applicato:** ad Ale si dice a che ora finisce tutto il lavoro, non un suo pezzo.
In più: «Deriva superata» andava tolta dal 14 dicembre, ma la decisione stava solo in `DECISIONI.md` e non l'ha fatta nessuno. **Applicato:** una decisione che chiede di cambiare il gioco entra nello stesso momento anche in `DA-FARE.md`.

**29 dicembre 2026 (1.4.94, togliere una cosa).** Prima di togliere la finestra «Deriva superata» ho cercato se era l'unica a dire qualcosa, e ho sbagliato: il diritto al nazionale l'avevo letto ne «Il circuito», aperto a mano, ma chi gioca torna al menu senza vederlo. L'ha trovato la revisione separata, non il collaudo, che apriva la stessa finestra a mano. **Applicato:** una frase che «resta» si cerca lungo la strada di chi gioca, un pulsante dopo l'altro (parte S3). «Non c'è» si prova solo dove prima c'era: gli stessi nove casi girano anche nella 1.4.93, che mostra la finestra in quattro. **Applicato:** chi toglie una cosa lancia il collaudo anche sulla versione che ce l'ha, e conta quante volte la vede.

**29 dicembre 2026 (1.4.95, togliere una parola).** Avevo contato a mano 9 frasi con «zonale» o «nazionale» nella prova: erano 23 o 24, secondo i rivali sorteggiati. La finestra dell'allenamento l'ha trovata la prova che preme ogni pulsante; le stagioni cominciate prima, la revisione separata. **Applicato:** quando una parola deve sparire, prima si scrive la prova che apre tutto e la cerca, poi si corregge.
In più: cambiando una condizione dello sponsor ne ho rotto un altro caso, la finale ancora da correre, e la mia prova nuova era verde perché non lo guardava. **Applicato:** prima di toccare una condizione sulla stagione si scrivono tutti i suoi stati (nessuna, in corso, finita, finita con la finale da correre, lasciata, nata in una versione prima), e la prova li passa tutti.
E la prova nuova era rossa solo su GitHub: rimettevo il seme fra un passo e l'altro, dove la pagina consuma numeri a caso. La regola c'era già e non l'ho seguita. **Applicato:** il seme si rimette nella stessa chiamata che fa il passo; una prova coi sorteggi si rilancia qui con un disturbo che consuma numeri di continuo (25 secondi) prima di mandarla su GitHub (25 minuti).
**La misura del lavoro** (Ale: «Ma tutto sto lavoro per togliere una frase?»): avevo usato i controlli delle modifiche grosse e aggiunto tre correzioni che potevano aspettare. **Applicato:** i soli testi si pubblicano coi controlli veloci e una prova delle finestre toccate (`DECISIONI.md`, 29 dicembre).

**29 dicembre 2026 (voce 224, la proposta delle scelte).** Push rosso per `STATO.md` 155 byte oltre il limite: non avevo lanciato il controllo dei testi, che dura pochi secondi. **Applicato:** prima di ogni push, anche di soli documenti, `node tests/controllo_testi.js`.

**29 dicembre 2026 (1.4.96, la tappa di prova).** Il mio collaudo scriveva a mano gli arrivi di tutte e due le barche della sfida, e così non vedeva che nel gioco vero, quando vinci, il rivale naviga ancora: ogni vittoria contava «di netto». L'ha trovato la revisione separata. **Applicato:** quando un collaudo scrive un risultato a mano, almeno un caso si naviga davvero e si confronta coi numeri veri (T9).

**29 dicembre 2026 (1.4.97, il nuovo che ti segue).** Tre volte ho costruito o proposto una cosa che Ale non aveva detto (la scelta fra due, l'effetto alla regata dopo, il seguire in regata). E il collaudo dell'inverno scriveva i dati prima di chiamare la funzione, al contrario del gioco: il conto aperto si perdeva e il collaudo era verde. **Applicato:** prima di costruire un'idea di Ale, tre righe di come si gioca (dove, cosa faccio, quando ho fallito); e un collaudo su una finestra la apre dalla finestra, nell'ordine del gioco (U9). In più: di `collaudo_inverno.py` avevo lanciato solo alcune parti sul PC, e il rosso (K2) l'ha trovato GitHub dopo la pubblicazione. **Applicato:** di un collaudo modificato si lanciano tutte le parti prima del tag, quelle lunghe su GitHub con la patch.

**29 dicembre 2026 (1.4.98, la regata dei migliori).** La 1.4.97 aveva rotto un collaudo che non avevo rilanciato (`collaudo_fine_regata.py`): la finestra nuova chiudeva la strada a chi clicca «Vai». L'ha trovato il revisore, leggendo. **Applicato:** quando si mette una finestra davanti a un pulsante, si cercano tutti i collaudi che lo cliccano (`grep -l` in `tests/`) e si lanciano prima del tag.

**29 dicembre 2026 (voce 226, la mappa degli avvenimenti).** Due errori miei nello stesso strumento. Un criterio (T8, «sì contro no, strada diversa») sembrava passare al 93%, ma anche due «no» con dadi diversi facevano 92%: non misurava niente. E una regola ricopiata a mano da un documento era diversa dal gioco. **Applicato:** ogni confronto porta accanto il suo metro (lo stesso confronto senza la cosa misurata), e una regola copiata in due posti ha un controllo che li confronta (`sperimentale/trama/controllo.js`).

**29 dicembre 2026 (1.4.99, un elenco solo).** Una soglia di 5 punti «da 100 casi in su» non reggeva: con 142 casi il solo caso ne sposta 4, e un numero giusto è uscito fuori. **Applicato:** prima di scrivere una soglia si calcola quanto si muove il numero per caso con quei casi (con 600 casi, 2 punti); e due medie si confrontano solo a parità di situazione (qui posto e distacco). E due regole uguali sulla carta erano diverse nello strumento (Lunardi «può» arrivare, nel gioco arriva sempre): **applicato:** oltre alle probabilità si confronta anche quando una cosa nasce, leggendo una carriera raccontata.

**29 dicembre 2026 (1.5.0, la barca che si consuma).** I primi pesi li avevo scelti sulla media degli errori a regata, e la stagione media tornava. Ma gli errori vengono a gruppi (tre urti nella stessa regata): una stagione su quattro usciva rovinata. **Applicato:** un peso che si somma nel tempo si tara sulle stagioni pescate dalle regate vere, non sulla media. Altri due errori della stessa sera: il collaudo provocava strambate prima del via in ogni regata, e me ne sono accorto solo perché le regate pulite erano zero; e quattro gruppi di prove insieme hanno portato il PC a 82 °C. **Applicato:** ogni collaudo stampa quanti casi ha misurato, anche quelli puliti; al massimo due prove col browser insieme, sempre col freno.

**30 dicembre 2026 (revisione degli avvenimenti).** Lo strumento supponeva 4-5 scelte a stagione, e quel numero era finito fra i risultati. Nel gioco vero, contate coi pulsanti, sono 1,15. E un giro su GitHub era verde con 12 carriere su 12 ferme a metà: lo script stampava l'errore e usciva con zero. **Applicato:** un numero che entra nello strumento come ipotesi si conta nel gioco prima di usarlo; e di un giro si legge quante prove sono arrivate in fondo, non il colore.

**30 dicembre 2026 (1.5.2, un posto per tappa).** Tre errori miei. (1) Ho lanciato la mappa delle manovre, 4 processi, sopra altri collaudi già in corso: il PC è salito a 82 °C, e un collaudo è uscito rosso. **Applicato:** prima di lanciare una cosa pesante si guarda cosa gira già; i collaudi che guidano regate intere vanno su GitHub con una patch. (2) L'intestazione di un collaudo prometteva «sfida aperta», ma il generatore non la creava mai: l'ha visto il revisore. **Applicato:** ogni caso promesso nell'intestazione ha un contatore, e il collaudo fallisce se è zero. (3) Avevo scritto la soglia del lato pensando a una bolina lunga; la regata 2 è un triangolo. **Applicato:** prima di scrivere una soglia si apre la regata vera e si guarda il percorso. (4) Il «caso peggiore» della finale, 8 casi scelti a mano, dava 0 pixel; giocando ne uscivano 8. **Applicato:** quando la misura dipende da dove il testo va a capo, si provano almeno 100 casi a caso, e si controlla che il collaudo veda il difetto prima della correzione.

**30 dicembre 2026 (1.5.4, le prime tre storie).** Una mia funzione nuova si chiamava come una vecchia (`stoFrase`): nel browser l'ultima caricata prende il posto dell'altra senza nessun errore, e i controlli veloci erano verdi. L'ha visto un collaudo che correva davvero una regata. **Applicato:** `controllo_nomi.js` cerca le funzioni definite in due file. E il revisore ha rotto una copia del gioco apposta: quattro volte il collaudo nuovo è rimasto verde, due per un «oppure» messo per comodità. **Applicato:** in un controllo niente «oppure»; se la finestra può essere coperta da un'altra, si toglie l'altra e si guarda quella giusta.

**30 dicembre 2026 (misure della 1.5.4).** 48 carriere corse dal pilota, 2093 regate, per sapere se una frase esce: non è uscita, perché due piloti su tre non potevano farla uscire. Una carriera scritta a mano lo dice subito. **Applicato:** prima di simulare regate ci si chiede se la regata cambia la risposta; se no, si scrive il risultato a mano. E un controllo che gira in un secondo (`controllo_testi.js`) si lancia prima del push, anche quando si toccano solo documenti: questa volta è uscito rosso su GitHub.

**30 dicembre 2026 (1.5.5, il posto ai migliori).** Tre errori miei. (1) Ho lanciato tre catene di collaudi insieme per fare prima: ognuna aveva il freno, ma il PC è salito a 77 °C, sopra il limite di 72. **Applicato:** insieme solo i collaudi corti, due per volta; quelli che guidano regate intere vanno su GitHub. (2) Il collaudo misurava la quota solo fra i casi in cui il sorteggio c'era stato, e non vedeva quelli saltati: l'ha visto il revisore. **Applicato:** il denominatore di una quota si conta dai fatti (sfide vinte), mai dal campo che il codice scrive. (3) Nel caso «tre eccezioni insieme» vinceva sempre la stessa: ora si prova anche l'ordine opposto.

**30 dicembre 2026 (voce 230, vento forte).** Il difetto «a 10 m/s stringe troppo» stava in lista da dodici giorni, ma era del banco di prova: la barca del gioco, misurata, faceva un'altra cosa. E il criterio prendeva la velocità «all'angolo migliore» su una curva piatta, dove l'angolo migliore è quasi un sorteggio. **Applicato:** prima di lavorare su un difetto in lista lo si rimisura sul gioco di oggi; e un criterio su «il migliore» si affianca al confronto allo stesso angolo della fonte.

**30 dicembre 2026 (1.5.6, freno in virata e farfalla).** Due errori miei: il segno del freno sbagliato all'indietro (trovato dal revisore, quattro giri di regate rifatti) e un'animazione che nella moviola si bloccava, perché lì l'orologio del gioco è fermo. **Applicato:** un termine nuovo del motore si prova anche con la barca che va all'indietro prima di lanciare le regate; un disegno che dura nel tempo ha nel collaudo la moviola vera. E 320 regate non bastano per i contatti: due gruppi con la stessa barca hanno dato +12% e −9%. E un voto peggiorato della mappa non si accetta perché il criterio lo permette: prima si spiega, con molte coppie e con la barca vecchia contro se stessa (Ale mi ha fermato, 30 dic).

**30 dicembre 2026 (1.5.7, la chiamata).** Ho detto ad Ale «con vento forte rischi» senza guardare che vento c'è nel gioco: a 18 nodi non si naviga quasi mai. E lui ha provato il tasto E nella 1.5.6, dove non c'era: avevo detto «pubblicata» senza dire cosa mancava. **Applicato:** un effetto si misura prima ai venti che si incontrano davvero (6-15 nodi); a ogni pubblicazione si dice cosa c'è e cosa non c'è ancora. E un collaudo nuovo si prova sempre con due rotture apposta.

**31 dicembre 2026 (1.5.8, il fiocco che resta di là).** I collaudi passavano, ma le foto mostravano un fiocco bianco su scafo bianco che non si vedeva, e il revisore ha trovato il fiocco che saltava di lato per mezzo secondo e la moviola che usava il vento sbagliato. **Applicato:** un disegno nuovo si guarda in foto prima del revisore, e il collaudo misura lo spostamento fotogramma per fotogramma, da tutti e due i lati. Un errore mio: un comando inutile ha riportato indietro un file già modificato; rifatto subito. E un'attesa a tempo che finisce la manovra al posto del giocatore non è una conseguenza: lo ha visto Ale.

**31 dicembre 2026 (1.5.9, l'equipaggio avanti e indietro).** Ho pubblicato un documento senza lanciare il controllo dei testi, e su GitHub è uscito rosso per 11 byte. E il collaudo nuovo era in un pezzo solo: oltre quattro minuti per scoprire due righe rosse che erano difetti suoi, non del gioco. **Applicato:** `controllo_testi.js` anche prima di un push di soli documenti; un collaudo lungo nasce a pezzi (`PARTE=`), così quelli brevi si provano in meno di un minuto e quello lungo va su GitHub.

**31 dicembre 2026 (1.5.10, il prodiere).** Il collaudo passava, ma i consigli del pannello, seguiti alla lettera, rovesciavano la barca: il robot leggeva i numeri interni, non le scritte. L'ha trovato il revisore. **Applicato:** quando il gioco dà consigli, un robot gioca seguendo solo quelli (T9). E un collaudo in tempo reale col freno termico può diventare rosso per le pause: prima di cercare la causa si rilancia senza freno, anche sulla versione di prima.

**31 dicembre 2026 (1.5.11, la base e le boe).** Il collaudo del prodiere contava le boe con la stessa regola del gioco, e la regola era sbagliata: 60 giri «finiti» su 60 senza girare una boa. L'ha visto Ale giocando. **Applicato:** il giro di boa si misura sulla scia, con una regola scritta a parte. Quattro collaudi vecchi erano rossi da tre versioni perche' il pannello era cambiato: **quando cambia il pannello si cercano (`grep`) i collaudi che leggono quell'elemento.** E un consiglio si misura anche contando quante volte cambia idea.

**31 dicembre 2026 (1.5.12, la manovra senza E).** Una correzione piccola al momento della chiamata ha fatto scuffiare 6 giri su 20 dove erano 0: si e' visto solo perche' il robot coi tasti e' stato rilanciato subito. **Applicato:** a ogni cambio del timoniere si rilancia il robot coi tasti a 14 nodi, non solo il controllo della cosa cambiata. E due misure insieme senza freno hanno portato il PC a 77 gradi: **sul PC una per volta e col freno, anche quando durano un minuto.**

**31 dicembre 2026 (pulizia, voce 232).** La 1.5.6 cambiava apposta la fisica del Fiocco, ma due collaudi confrontavano ancora con versioni di prima: rossi per sei versioni, mescolati a un difetto vero. **Applicato:** per capire se un rosso al bit viene da una costante nuova, la si azzera in una copia: se tutto torna identico è solo il riferimento da spostare. E quando cambia la fisica di una barca si cercano subito tutti i `RIF` in `tests/`.

**31 dicembre 2026 (voce 225).** Le rotture finte scadono in silenzio quando cambia il codice: la lista del 28 dicembre ne diceva 14, erano 20 (non verificato se le altre 6 siano scadute dopo o fossero sfuggite). **Applicato:** `controprove.py --scadute` a ogni push; chi cambia una riga del gioco usata da una rottura la aggiorna subito.

**31 dicembre 2026 (voce 234 e 1.5.13).** Tre collaudi recenti su 11 restavano verdi col gioco rotto: guardavano la funzione e non il valore salvato, o «uno per circolo» e non «il primo». E il collaudo della base premeva B e N senza guardare se erano scritti: l'ha visto Ale. **Applicato:** un collaudo nuovo nasce con la sua rottura finta; un comando nuovo si controlla anche leggendo lo schermo a 1360x650. **Errore mio:** 1.5.13 pubblicata senza rifare la mappa delle manovre: prima del push di una versione si lanciano `prova.js --accetta` e `controllo_testi.js`.

**31 dicembre 2026 (1.5.14, voce 233 pezzo 2).** Quattro errori miei. (1) La mappa delle manovre dava 18 caselle migliorate, ma erano false: sostituisce `applyInput` e il compagno non si muoveva. **Applicato:** un miglioramento che non ti aspetti si spiega prima di accettarlo. (2) Una rottura finta non era vista: il collaudo contava i metri e non le scuffie. (3) Ho lanciato `controprove.py` senza `--solo`, cioè tutte e 324 sul PC. (4) Cinque collaudi insieme sul PC: 74 °C e un'attesa di 19 minuti. **Applicato:** sul PC al più due insieme, i lunghi su GitHub con una patch; nel filtro `solo` niente spazi.
