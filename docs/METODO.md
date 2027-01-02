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

## Lezioni dal 30 novembre al 27 dicembre 2026

Spostate il 31 dicembre 2026, parola per parola, in `archivio/METODO-lezioni-fino-al-27dic.md`: si cercano con `grep -n "parola"`. Valgono ancora.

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

## Lezioni dal 27 dicembre 2026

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

**31 dicembre 2026 (documenti lunghi, richiesta di Ale).** `STATO.md` stava sempre a pochi byte dal limite, quindi ogni aggiunta dava rosso: toglievo il minimo per rientrare. **Applicato:** a fine lavoro `STATO.md` torna sotto 5 KB e `DA-FARE.md` sotto 20 KB; `controllo_testi.js` avvisa prima del rosso.

**31 dicembre 2026 (riordino della lista).** La conferma della 218 era finita il 24 dicembre ed è rimasta una settimana con scritto «da leggere»: letta in quattro secondi, bocciava la patch. **Applicato:** a inizio sessione si guarda anche `gh run list --workflow misura.yml -L 3`, e un giro finito si legge prima di aprire una voce nuova.

**1° gennaio 2027 (modelli della terza barca).** Avevo preso una misura (velisti a 2 m dal centro) da una barca più stretta e l'avevo detta ad Ale come buona per il 49er: in proporzione sono 2,40. **Applicato:** una misura presa da un'altra barca si riporta in proporzione prima di usarla; criteri, codice e previsioni in un commit prima di aprire i dati di confronto.

**1° gennaio 2027 (manovra da prodiere, 1.5.15).** La sosta al centro l'avevo inventata io nella 1.5.12 e tutti i collaudi erano verdi: misuravano la mia sequenza, non quella vera. **Applicato:** prima di scrivere una manovra si elencano i gesti in ordine, nella proposta, e li conferma Ale; i collaudi vengono dopo.

**1° gennaio 2027 (rilevamento, 1.5.16).** Una regola data nella lezione dalla 1.3.30 era falsa e l'ho ripetuta ad Ale senza provarla; l'ha vista Massimo. Sarebbe bastato un conto di tre righe. **Applicato:** una regola del tipo «se questo numero cresce, allora» si prova prima col vento fermo.

**2 gennaio 2027 (voce 232, 1.5.17).** La scena costruita era perfetta, ma le regate intere hanno mostrato partenze più tarde, e il revisore tre casi in cui la regola nuova cancellava uno scarto. **Applicato:** una regola nuova che decide la rotta di un rivale parte spenta dappertutto tranne dove serve, e si controlla per prima cosa che non venga dopo quelle che evitano le barche.

**2 gennaio 2027 (collaudo del compagno e della protesta).** La 1.5.15 aveva cambiato il timoniere che fa da pilota al collaudo del compagno, e la 1.5.17 i rivali che la protesta confronta con una versione vecchia: due rossi trovati solo dal giro completo. **Applicato:** prima di chiudere una versione si cerca con `grep` in `tests/` chi usa le funzioni cambiate e chi ha una versione di riferimento (`RIF`).

**2 gennaio 2027 (guida dei rivali unica, 1.5.18).** La guida nuova era pronta dal 21 dicembre, ma restava una scelta chiamata «di oggi» contro «(prova)»: Lucio ha scelto quella sbagliata e per giorni abbiamo letto come difetti dei rivali i contatti della guida vecchia. E dopo il cambio tredici collaudi erano rossi solo perché confrontavano o pescavano le regate di prima. **Applicato:** una prova che passa diventa la scelta di partenza, o si toglie l'altra, e i nomi delle scelte non dicono mai «oggi»; i confronti al bit con versioni vecchie usano `tests/guida_vecchia.py`; un collaudo che conta casi rari si tara su almeno 100 regate.

**2 gennaio 2027 (prodiere non avvisato, 1.5.19).** Una scuffia su 60 giri sembrava rumore attorno alla soglia (+1,02% contro 1%); guardata secondo per secondo era un difetto vero, la chiamata che scadeva a metà virata. E la prima correzione fatta a intuito, senza traccia, non serviva a niente. **Applicato:** davanti a una scuffia o a un contatto inatteso prima la traccia, poi la correzione, anche se è un caso solo.
