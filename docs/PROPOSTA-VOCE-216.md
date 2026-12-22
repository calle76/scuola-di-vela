# Voce 216 — Quanti contatti in una regata vera, e giuria meno severa sui tocchi?

*Fermata 1 (22 dicembre 2026). Nessuna riga del gioco toccata. Domanda di Ale (22 dic): «mi sembra dai racconti che i contatti siano davvero pochi, uno direi a regata… bisognerebbe alleggerire la severità, capire quanto». Cautele scritte nella voce: prima i rivali, poi la giuria; stesso metro per il giocatore.*

## 1. Cosa dicono le bacheche ufficiali (fonte F228, letta il 22 dic)

Lette con Playwright (le pagine si riempiono solo nel browser) le sezioni «Protest Decisions» e «Rule 42» dei tre mondiali 470, più le classifiche e i 13 verbali in PDF delle udienze. Script in `sperimentale/voce-216/leggi470*.py`; i dati grezzi (con nomi e numeri velici) restano fuori da git.

| Campionato | Barche iscritte | Prove di flotta | Udienze fra barche (incidenti) | Squalifiche per incidente fra barche | Contatti scritti nei verbali | Penalità regola 42 (giuria in acqua) | Partenze UFD/BFD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mondiale 2024 | 61 | 22 (11 prove, due flotte da circa 30) | 3 (+1 contatto arrivato come richiesta di riparazione) | 1 (regola 18.3, senza contatto) | 1 (mure opposte, scafo rotto; chi era in colpa si è ritirata) | 8 | 15 |
| Mondiale 2025 | 49 | 23 (11 prove a due flotte da circa 25, più la regata di medaglia a 10) | **0** | 0 | 0 | 8 | 7 |
| Mondiale juniores 2025 | 42 | 13 (11 prove a flotta unica, più le due finali MR/FR) | 5 | 2 (regola 10, senza contatto) | 0 | 3 | 14 |
| **In tutto** | | **58** | **8** (0,14 per prova di flotta) | **3** (0,05) | **1** | 19 (0,33) | 36 |

Le altre righe delle bacheche (riparazioni, riapertura, una protesta fuori tempo) non sono contate fra le udienze; il contatto del 2024 è arrivato in udienza come richiesta di riparazione di chi aveva lo scafo rotto (la protesta era stata ritirata). Nelle colonne delle regate di medaglia non c'è nessun codice di penalità, e le bacheche non dicono se c'erano arbitri in acqua.

**Cosa si può leggere da qui, e cosa no.**
- Si legge: in flotte di 25-40 derive, **le udienze fra barche sono rare** (un mondiale intero, 23 prove di flotta, senza nessuna) e **nei verbali i contatti quasi non ci sono**: degli 8 incidenti con i fatti scritti, in 6 «non c'è stato contatto», in uno chi aveva la precedenza ha orzato per evitarlo, e uno solo è un contatto. Le due squalifiche per la regola 10 dei juniores sono **mancati scontri**: chi aveva la precedenza ha dovuto poggiare.
- Non si legge: **i giri di penalità fatti spontaneamente in acqua non finiscono sulla bacheca** (la regola 44.1 permette di chiudere lì: chi rompe una regola **può** fare i giri). Per l'unico contatto il verbale dice che chi era in colpa si è ritirata (la penalità adeguata quando c'è un danno serio, 44.1(b)), e l'udienza c'è stata solo perché lo scafo dell'altra era rotto. Quindi 0,14 per prova è un **pavimento**, non il numero dei contatti veri. Le penalità della regola 42 invece sono date dalla giuria in acqua e sono tutte scritte: dicono che una giuria che guarda ne trova circa una ogni tre prove di flotta, ma su un'altra cosa (pompare, rollare), che nel gioco non c'è.
- L'altro riferimento che abbiamo, **SailGP** (`LIBRERIA.md`, solo riassunti): circa una penalità fra barche a regata con 10-12 catamarani, con arbitri che vedono tutto. Barche e campo troppo diversi per usarlo come soglia.

**Conclusione onesta:** le fonti confermano il racconto di Ale nella forma «i contatti sono pochi», ma **non danno un numero di contatti per regata**, e non dicono da nessuna parte che un tocco leggero resti impunito. Il regolamento (F15) va nel senso opposto: un contatto fra chi deve tenersi lontano e chi ha la precedenza è quasi sempre una regola rotta (10-13; la 14 colpisce anche chi ha la precedenza, ma solo se c'è danno), e chi la rompe può liberarsi coi giri senza udienza (44). **Ipotesi nostra, non verificata:** i racconti «uno a regata» sono i giri fatti, che il gioco conta già come contatti penalizzati.

## 2. Com'è fatto un nostro contatto (dalle misure già fatte)

**Come lo decide il gioco** (`js/regate.js`, sezione «semaforo e contatti»): c'è contatto quando i poligoni dei due scafi si sovrappongono; al primo tocco la giuria decide subito chi doveva tenersi lontano e lo penalizza (punti, due giri o 15 s), le due barche perdono il 40% della velocità e vengono spinte via di 0,3 m. Finché restano a meno di 2 m è lo stesso contatto (voce 106), salvo un ritocco evitabile (voce 122). **Non c'è nessuna soglia sulla forza del tocco:** uno sfioramento di un centimetro a velocità relativa quasi zero pesa come uno speronamento.

**Quanti** (misure della voce 214, `sperimentale/voce-214/conferma/`, 600 regate per riga, semi fissi, pilota automatico al posto del giocatore):

| Barca, guida | Barche | Contatti a regata | di cui prima del via | dopo il via | alle boe (entro 20 m) | Regate senza contatti dopo il via |
| --- | --- | --- | --- | --- | --- | --- |
| Deriva, di oggi | 6 | 2,85 | 1,90 | 0,96 | 0,15 | 263 / 600 |
| Deriva, `vhsoy` | 6 | 2,37 | 1,90 | **0,47** | 0,06 | 384 / 600 |
| Fiocco, di oggi | 6 | 2,23 | 1,37 | 0,86 | 0,16 | 274 / 600 |
| Fiocco, `vhsoy` | 6 | 1,84 | 1,37 | **0,48** | 0,07 | 380 / 600 |
| Deriva, `vhsoy` | 12 | 5,23 | 3,86 | 1,37 | 0,25 | 178 / 600 |
| Deriva, `vhsoy` | 24 | 11,89 | 6,83 | 5,06 | 0,96 | 3 / 600 |
| Fiocco, `vhsoy` | 24 | 11,53 | 5,83 | 5,70 | 0,96 | 4 / 600 |

- **Il confronto va fatto per coppia o per barca, non per regata:** le coppie di barche crescono col quadrato della flotta (15 a sei barche, 276 a 24, circa 400 in una flotta da 30). Dopo il via, con `vhsoy`: per coppia 0,031 (6 barche), 0,021 (12), 0,018-0,021 (24); per barca 0,16, 0,23 e 0,42-0,48 contatti a regata. Le bacheche danno al più un pavimento di circa 0,005 udienze per barca a regata (8 su circa 1700 «barca-prova»): **i due numeri non si possono confrontare**, perché i giri in acqua mancano. Dire «a sei barche siamo sotto uno a regata» (0,47-0,48) è vero, ma non dice che siamo realistici.
- Il grosso, a sei barche, sta **prima del via**: 1,4-1,9 contatti a regata, il 74-80% del totale, e la maggior parte più di 30 s prima del segnale (Deriva 767 su 1138, Fiocco 679 su 820). Regole prima del via: 10 (mure opposte), 15 (precedenza appena presa), 11 (stesse mure, sopravento). È la zona della 114 A e della 108 (barche «incollate» nell'attesa). Attenzione: il 40% dei contatti prima del via nella Deriva (456 su 1138) e il 35% nel Fiocco (285 su 820) coinvolgono la barca 0, cioè il **pilota automatico** al posto del giocatore.
- **Durata** (voce 106, 987 contatti, **misura vecchia**: fatta con lo stacco a 0,5 m, prima delle voci 108 e 122 e della guida `vhsoy`; da rifare nel passo A): gli scafi si staccano di 0,5 m in 2,3 s di mediana; 77% entro 5 s, 90% entro 17 s, massimo 44 s; tutte le separazioni oltre 10 s sono prima del via, quasi tutte con le stesse mure.
- **Sovrapposizione e velocità al tocco: non misurate.** Nessuna misura fatta finora le registra (`contLog` scrive tempo, coppia, regola, colpevole, distanza dalla boa, virata, partenza). Per costruzione la compenetrazione al primo tocco è circa velocità d'avvicinamento per un passo di simulazione (gli scafi si spingono fuori a ogni passo): compenetrazione e velocità sono quasi la stessa misura. Ma quanto forte arrivano le barche non lo sappiamo: è proprio il numero che servirebbe per dire «tocco leggero».

## 3. Proposta

**Raccomandazione: non alleggerire la giuria sui contatti in generale.** Il motivo è il regolamento e il principio 4 (il gioco insegna le regole), **non i numeri delle bacheche**, che non permettono il confronto (§2). Dove i contatti sono troppi lo si vede comunque da noi: prima del via e con molte barche. Si corregge alla causa (cautela della voce: prima i rivali).

Tre passi, nell'ordine; ciascuno con la sua fermata.

### Passo A — Misurare com'è fatto un tocco (solo strumento, gioco intatto)

In una copia del gioco per le misure (come `sperimentale/voce-210/misura_210.py`), al primo tocco di ogni contatto si scrive anche: velocità relativa delle due barche lungo la direzione d'urto (m/s), compenetrazione al primo tocco e massima (cm), angolo fra le prue, durata fino al distacco di 2 m (`D_STACCO` di oggi) e, per confronto con la 106, di 0,5 m, se chi aveva la precedenza ha cambiato rotta nei 3 s prima. 6 barche, Deriva e Fiocco, guida `vhsoy`; **semi 216001-216300 per guardare, 216301-216600 per confermare** (regola dei semi).

Criteri dello strumento (attese nostre, scritte ora):
- **A1** il conteggio dei contatti con la patch è **identico al bit** a quello senza patch sugli stessi semi (la patch legge e basta);
- **A2** almeno 500 contatti misurati **per tipo di barca** (Deriva, Fiocco), con i venti delle regate di torneo (6-15 nodi a sorteggio, come nella 214); dopo il via, a 300 semi, se ne attendono solo circa 140 per barca: si dichiara e, se serve, si allunga la serie (il metro non deve essere vero con zero casi);
- **A1b** lo strumento si prova prima su scene del banco delle precedenze con velocità d'avvicinamento nota (almeno 20 scene, da ferme a 2 m/s): la velocità d'urto letta deve stare entro 0,05 m/s da quella nota;
- **A3** si riportano le distribuzioni intere (mediana, 10° e 90° percentile), separate prima e dopo il via.

### Passo B — Rivali prima del via (la causa)

Con i numeri di A, si riapre la parte «attesa del via» della 114 A / 108 per i contatti a più di 30 s dal segnale (Deriva due su tre di quelli prima del via, Fiocco cinque su sei). La proposta di dettaglio si scrive dopo A, con le sue soglie; l'obiettivo dichiarato ora: **contatti prima del via fra due rivali, a sei barche, −40% o più**; quelli col pilota automatico si contano a parte (il pilota non è un giocatore: se cala anche lui, va detto perché). Guardie: quelle già scritte della 114 (partenze fuori linea, zig-zag, boe sbagliate, tempi di arrivo), più **contatti dopo il via non oltre +10%** e **contatti col giocatore (pilota) prima del via non oltre +10%**.

### Passo C — Soltanto se A lo giustifica: la «tolleranza dello scafo»

Non una giuria più buona, ma un possibile difetto di misura: **se** il poligono dello scafo (`js/regate.js`, il contorno del disegno, 4,2 m per 1,44 m) fosse più largo dello scafo vero in qualche punto (prua, poppa arrotondate; scafi sbandati che si toccano più in alto o più in basso), una sovrapposizione di pochi centimetri a velocità quasi nulla nel mare vero potrebbe non essere un tocco. **Oggi questa premessa non ha fonte:** il passo C parte solo se si trova un piano di forma dello scafo usabile da confrontare col poligono; senza, si chiude. Regola proposta: **un contatto con compenetrazione massima sotto `P_TOLL` e velocità d'urto sotto `V_TOLL` è uno sfioramento**: niente penalità, niente perdita di velocità, il suono resta più leggero; se le barche restano in sfioramento più di `T_TOLL` s diventa un contatto vero (così non si resta incollati). Vale per il giocatore e per i rivali con lo stesso codice.

- Costanti nuove, **tutte ipotesi nostre**: `P_TOLL` = 3 cm, `V_TOLL` = 0,1 m/s, `T_TOLL` = 2 s (al primo tocco `P_TOLL` e `V_TOLL` sono quasi la stessa soglia, vedi §2: se A lo conferma, ne resta una sola). I valori definitivi si scelgono **dalla forma dello scafo e da A**, non dal numero di contatti che si vuole togliere; si dichiara prima di applicarli quanti contatti cadono sotto ogni soglia (1, 2, 3, 5 cm; 0,05, 0,1, 0,2 m/s).
- Criteri (attese nostre, scritte ora):
  - **C1** nessun contatto con velocità d'urto ≥ 0,3 m/s diventa sfioramento (verificato su tutti i contatti dei semi di conferma, e contato: devono essercene);
  - **C2** banco delle precedenze (`PROPOSTA-BANCO-PRECEDENZE.md`, 6800 scene): verdetti identici per tutte le scene con compenetrazione oltre `P_TOLL`;
  - **C3** invarianti (voce 116) a zero; **C4** sfioramenti lunghi (oltre `T_TOLL`) che diventano contatti: contati e riportati, e nessuna coppia incollata più di 10 s dopo il via in più di oggi;
  - **C5** quanta parte dei contatti diventa sfioramento: **si riporta e basta**, senza soglia (è la risposta al «capire quanto» di Ale); se è sotto il 10% il passo C non vale il codice e si chiude senza entrare;
  - **C6** fisica intatta: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici.

**Cosa non si propone, e perché.** Una «protesta non sempre» (il rivale che a caso non protesta): nessuna fonte per la probabilità, e insegnerebbe che toccare conviene. Una giuria diversa per il giocatore e per i rivali: esclusa dalla voce.

## 4. Rischi

- **Il paragone con le bacheche resta zoppo:** i giri fatti in acqua non si vedono. La fonte che manca sono i rapporti degli arbitri delle prove con arbitraggio diretto, dove ogni penalità è scritta: da cercare (`LIBRERIA.md`). Le regate di medaglia di queste bacheche non ne hanno.
- **Passo A:** dopo il via i contatti sono pochi (circa 140 per barca in 300 regate): le code delle distribuzioni saranno incerte.
- **Passo C:** uno sfioramento senza penalità può insegnare a passare «a filo»; con `V_TOLL` bassa il rischio è piccolo, ma va guardato in una regata giocata da Ale.
- **Passo B:** la 114 ha già chiuso dieci varianti alle boe senza entrare; la partenza è andata meglio (114 A dentro), ma non è detto che si scenda del 40%.

## 5. Cosa serve da Ale

Il via al passo A (solo misura, leggero). B e C si propongono con i numeri di A.

## 6. Passo A fatto (22 dicembre 2026, via di Ale)

**Strumento:** `sperimentale/voce-216/misura_216.py` (copia della 210/214, 6 barche, guida `vhsoy`, venti 6, 10 e 14 nodi, Deriva e Fiocco), lettore `leggi_216.py`, validazione `banco_216.py`. Giri «Misura» su GitHub: semi da guardare 216001-216300 (run 50936224849) e di conferma 216301-216600 (run 50944600809), 1800 regate ciascuno, nessun errore di pagina.

**Criteri dello strumento:**
- **A1 passa:** 3600 regate su 3600 identiche alla copia senza l'aggiunta.
- **A1b: non verificato come era scritto.** Il criterio chiedeva scene da ferme a 2 m/s; le 40 scene «struscio» del banco hanno velocità d'urto fra 0,16 e 0,24 m/s soltanto. Col primo riferimento scritto (u·sin dell'angolo di convergenza) **non passava** (scarto 0,12 m/s su tutte): ignorava lo scarroccio, diverso per le due barche. Il riferimento cambiato dopo (velocità media dalla traiettoria della scena, ultimo secondo) dà scarto massimo 0,032 m/s, ma **misura quasi la stessa cosa** (spostamenti dei centri, su un secondo invece che su un passo): controlla normale, segno e conti, non i difetti noti (spinte di terze barche, scafo che ruota). **Controllo in più, indipendente, su tutta la fascia degli urti veri:** la stessa velocità stimata da velocità e prua (`vu`, senza scarroccio) sta entro 0,05-0,07 m/s di mediana da `vn` (90% entro 0,19-0,32 m/s) sui contatti oltre 0,5 m/s di tutte e quattro le serie; la differenza è dello stesso ordine dello scarroccio. Basta per dire «urto lento o veloce», non per i centimetri al secondo. Nel farlo è venuto fuori che `tests/banco_tocchi.py` non partiva più dalla voce 104: corretto.
- **A2 passa:** contatti misurati (guardare / conferma) Deriva 857 / 791, Fiocco 533 / 522; dopo il via 377 / 332 e 282 / 305.

**Com'è fatto un nostro contatto** (A3; semi da guardare, fra parentesi la conferma; «10%-90%» = otto contatti su dieci stanno lì dentro):

| | Deriva prima del via | Deriva dopo il via | Fiocco prima del via | Fiocco dopo il via |
| --- | --- | --- | --- | --- |
| Velocità d'urto, mediana (m/s) | 1,06 (0,99) | 1,41 (1,39) | 1,52 (1,50) | 1,55 (1,46) |
| Velocità d'urto, 10%-90% | 0,12-2,86 | 0,31-2,61 | 0,43-2,98 | 0,65-2,85 |
| Angolo fra le prue, mediana | 60° (57°) | 97° (98°) | 129° (123°) | 104° (99°) |
| Prua girata da chi aveva la precedenza nei 3 s prima, mediana / 90% | 1,5° / 44° | 8° / 39° | 20° / 53° | 10° / 53° |
| Secondi fino a 2 m di distacco, mediana / 90% | 4,4 / 11,4 | 3,4 / 11,1 | 2,9 / 5,6 | 3,8 / 12,8 |
| Compenetrazione massima, mediana | 1,1 cm | 1,9 cm | 1,8 cm | 2,0 cm |

- **Non sono sfioramenti lenti:** a metà dei contatti le barche si vengono addosso a più di 1-1,5 m/s (2-3 nodi), quasi sempre di traverso o di prua (angolo mediano 60-130°). Le barche «incollate» con la stessa prua ci sono, ma soprattutto nella Deriva prima del via (lì il 10% dei contatti ha prue entro 0,1°).
- **La compenetrazione non dice niente:** per come il gioco separa gli scafi è sempre di 1-4 cm; conta la velocità.
- **Tabella del passo C** (contatti con compenetrazione sotto 3 cm **e** velocità d'urto sotto la soglia; guardare / conferma): sotto 0,05 m/s Deriva 3,2% / 3,8%, Fiocco 2,1% / 1,9%; sotto **0,1 m/s (il valore proposto)** Deriva **6,3% / 8,2%**, Fiocco **2,6% / 2,7%**; sotto 0,2 m/s Deriva 10,9% / 13,4%, Fiocco 3,9% / 3,4%. **Queste percentuali contano anche le velocità d'urto negative** (26 e 32 contatti in cui i centri si allontanano: scafo che ruota o spinta, non tocchi lenti); tolte quelle, sotto 0,1 m/s restano Deriva 5,0% / 6,3%, Fiocco 0,9% / 1,1%.
- **C5 decide (regola scritta prima: sotto il 10% il passo C non vale il codice):** col valore proposto tutte e quattro le misure stanno sotto il 10%, con le negative e senza. **Il passo C si chiude senza entrare.** Alzare la soglia a 0,2 m/s per farlo passare sarebbe scegliere la soglia dal risultato, e passerebbe comunque solo nella Deriva. Il passo C era comunque fermo: la fonte sulla forma dello scafo non l'abbiamo.
- **Fra due rivali o col pilota:** dei contatti, 528 / 480 (Deriva) e 314 / 323 (Fiocco) sono fra due rivali, gli altri col pilota automatico; la velocità d'urto mediana è la stessa (Deriva 1,2-1,3 m/s, Fiocco 1,5-1,6 m/s).
- **Limiti dello strumento:** le posizioni si salvano a fine passo, dopo le spinte; un contatto che nasce dopo che un'altra coppia ha spinto una delle due barche conta la spinta come velocità, e una poppa che ruota dà velocità quasi zero (non registrato quale giro di spinta: da aggiungere se lo strumento si riusa). «Gira» è il cambio netto di prua in 3 s: chi gira di 40° e torna indietro dà 0.
- **Strani, da guardare (16 su 1390 contatti nei semi da guardare):** 11 contatti nascono con gli scafi già sovrapposti di 0,3-1,5 m, 10 con 14 nodi, quasi tutti con la prua di chi aveva la precedenza girata di 60-70° in 3 s (ipotesi da verificare: una barca scuffiata, che la giuria non guarda, che si raddrizza addosso all'altra; o uno scafo che ruota in fretta: lo strumento misura solo lo spostamento dei centri). In 5 la velocità d'urto è di 5-7,6 m/s: 3 sono barche che si vengono incontro di prua con 14 nodi (velocità da prua e rotta uguale, plausibili); 2 hanno prue parallele e velocità da prua e rotta quasi zero, cioè un salto di posizione nello stesso passo (probabilmente la spinta di una terza barca); lì lo strumento sbaglia.

**Risposta ad Ale («capire quanto»):** una giuria che perdonasse i tocchi lenti toglierebbe 5-8 contatti su 100 nella Deriva e 1-3 su 100 nel Fiocco. I nostri contatti sono quasi tutti urti a 2-3 nodi, non sfioramenti: se sono troppi (il confronto con le regate vere non c'è, §2), il rimedio è che le barche non si vengano addosso, non una giuria più buona. **Il passo B (rivali prima del via) resta la strada**, con la proposta di dettaglio da scrivere: aspetta il via di Ale.
