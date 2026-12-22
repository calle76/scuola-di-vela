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

**Errore mio, corretto (22 dic):** le due serie qui sopra giravano con **60 s di preparazione** (il valore predefinito dello strumento), mentre la 214 e le tue regate hanno 3 minuti. Rifatta la serie da guardare con 180 s (run 50968904444, 1800 regate, A1 1800 su 1800): contatti prima del via **1,79 a regata nella Deriva e 1,42 nel Fiocco** (come la 214: 1,90 e 1,37), dopo il via uguali (0,37 e 0,38). Velocità d'urto prima del via, mediana: Deriva 0,85 m/s, Fiocco 1,06 m/s (un po' più lenti); dopo il via 1,44 e 1,48. Tocchi lenti (sotto 3 cm e 0,1 m/s, con le negative): **Deriva 8,2%, Fiocco 5,1%**: ancora sotto il 10%, la chiusura del passo C regge.

**Risposta ad Ale («capire quanto»):** una giuria che perdonasse i tocchi lenti toglierebbe 5-8 contatti su 100 nella Deriva e 1-3 su 100 nel Fiocco. I nostri contatti sono quasi tutti urti a 2-3 nodi, non sfioramenti: se sono troppi (il confronto con le regate vere non c'è, §2), il rimedio è che le barche non si vengano addosso, non una giuria più buona. **Il passo B (rivali prima del via) resta la strada**, con la proposta di dettaglio da scrivere: aspetta il via di Ale.

## 7. Passo B — rivali prima del via: proposta di dettaglio (fermata 1, 22 dicembre 2026)

### 7.1 Cosa dice la misura (180 s di preparazione, semi 216001-216300, 900 regate per barca, guida `vhsoy` dopo il via; prima del via la guida è la stessa con tutte e due le guide)

| | Deriva | Fiocco |
| --- | --- | --- |
| Contatti prima del via a regata (di cui fra due rivali / col pilota) | 1,79 (**1,04** / 0,75) | 1,42 (**0,94** / 0,49) |
| Fra rivali, quando: −180…−90 s / −90…−45 / −45…−15 / −15…0 | 314 / 157 / 263 / 203 | 310 / 283 / 168 / 82 |
| Stati della guida (le due barche): attesa-attesa / arrivo-attesa / arrivo-arrivo / avvicinamento-avvicinamento | 219 / 169 / 72 / 352 | 351 / 154 / 71 / 170 |
| Regole: 10 / 15 / 11 / 13 / 16 | 365 / 241 / 224 / 85 / 21 | 356 / 179 / 203 / 59 / 43 |
| **Chi aveva la colpa, al momento del contatto, cedeva proprio all'altra barca** (`c114` = 2; a una terza: 90 e 55) | **540 su 935** (attesa 160, arrivo 136, avvicinamento 188, partenza 51) | **493 su 832** (attesa 256, arrivo 116, avvicinamento 77, partenza 38) |
| Velocità d'urto mediana; angolo fra le prue mediano | 0,92 m/s; 92° | 1,04 m/s; 98° |
| Contatti fra rivali a regata con 6 / 10 / 14 nodi | 0,68 / 1,15 / 1,30 | 0,52 / 0,85 / 1,44 |

**Lettura:**
- Il grosso è nell'**ATTESA e nell'ARRIVO** (da −180 a −45 s: Deriva metà, Fiocco sette su dieci), quasi tutti con **mure opposte** (regola 10 la più frequente, angolo mediano 97-116°): nella zona d'attesa, dove tutti dovrebbero stare a dritta, in più di metà dei contatti fra due barche in ATTESA una delle due è mure a sinistra (regola 10: Deriva 118 su 219, Fiocco 198 su 351).
- Nell'**AVVICINAMENTO** (da −45 s) i contatti della Deriva fra due barche in avvicinamento sono fra prue poco aperte (angolo mediano 39°; dal −45 in poi, in tutti gli stati, 59°; regole 15, 11, 10, 13): il gruppo che scende verso la linea.
- **In più di metà dei contatti (58-59%) chi ha la colpa, in quel passo, stava cedendo proprio all'altra barca**: il pericolo era visto, la manovra non è bastata. Da quanto tempo cedesse lo strumento non lo dice (manca `cedeDa`: da aggiungere). Come si cede dipende dallo stato: in ATTESA chi cede **frena** (`frena114`, solo lì); in ARRIVO e AVVICINAMENTO cambia rotta con la previsione di sempre (`cedeAvv1b`), che considera pericolosa solo una barca che passa a meno di 2 lunghezze. Nella Deriva i colpevoli che cedevano all'altra erano in attesa solo 160 volte su 540: il freno spiega una minoranza; nel Fiocco circa metà (256 su 493).
- Più vento, più contatti (le barche vanno più forte e frenano peggio).

### 7.2 Il modello più semplice plausibile: tre varianti, in un giro solo

Tutte e tre toccano **solo la guida dei rivali prima del via** (ARRIVO e ATTESA, `R.t < 0`, prima dell'AVVICINAMENTO); dopo il via e nell'AVVICINAMENTO resta tutto com'è. Patch nella copia per le misure, come nella 214.
- **B1 «vedere prima»:** solo con `b.leg === 0 && R.t < 0` (ARRIVO, ATTESA e AVVICINAMENTO), nel filtro della previsione di `cedeAvv1b` (oggi: barca pericolosa se al momento più vicino passa a meno di `2 * L`) la distanza diventa **3 lunghezze**; gli altri «2 * L» del codice (la libertà dello scarto e le altre righe) restano. Così si comincia a cedere prima. Costante nuova `R_ATT` = 3 lunghezze, **ipotesi nostra**. In ATTESA il modo di cedere resta il freno.
- **B2 «la guida che guarda tutte anche nell'attesa»:** in ARRIVO e ATTESA chi cede usa `cede214` (la guida `vhsoy`: prova più prue e la frenata, sceglie quella che passa libera da tutte, con l'isteresi) al posto di `cedeAvv1b`; **in ATTESA `frena114` si toglie** (oggi prevale su qualunque scelta, riga 664: lasciandolo, B2 cambierebbe poco). Il rallentare lo fa `frena214`, che però si somma alla vela lascata di ATTESA (`ferma114`, `att114`): rischio di barche ferme, lo guardano G-3 e G-7. Nessuna costante nuova: quelle della 214.
- **B3 = B1 + B2.**

### 7.3 Criteri (attese nostre, scritte ora)

Semi **di scelta 216601-216800** (venti 6, 10 e 14: 600 regate per barca e per variante) e **di conferma 216801-217000**, mai guardati; 6 barche, 180 s; casi `6q` (la guida del torneo) e `6vhsoy`. Prima del via i due casi hanno lo stesso codice: B-1, G-2, G-3 e G-4 si misurano su `6q` (sull'altro devono venire uguali: è un controllo dello strumento); G-1, G-5, G-7 e G-8 su tutti e due. Il riferimento è la copia senza variante sugli stessi semi. **Prima del giro, allo strumento si aggiungono:** zig-zag prima del via, `cedeDa` al contatto, rivali fermi, scuffie, tempi d'arrivo, partenza e contatti del pilota (molti ci sono già in `misura_210.py`). Passa una variante che rispetta **tutto, in tutte e due le barche**:
- **B-1 (lo scopo):** contatti fra due rivali prima del via **−40% o più**, con l'intervallo al 95% (ricampionando i semi) tutto sotto −20%.
- **G-1** contatti fra rivali dopo il via non oltre **+10%**; **G-2** contatti col pilota prima del via non oltre **+10%**;
- **G-3** rivali che tagliano la linea entro 15 s dal via: non meno di **−3 punti** su 100; partenze anticipate non oltre **+2 punti** (più strette di P3 e P4 della 210, −5 e +3: lì si cambiava il numero di barche, qui si tocca proprio la partenza, quella che Ale chiamava «disastrosa»);
- **G-4** zig-zag dei rivali prima del via non oltre **+10%** (da aggiungere allo strumento: oggi conta solo quelli dopo il via);
- **G-5** rivali arrivati non meno di **−1 punto**; boe dal lato sbagliato non più del riferimento + 2 regate su 600;
- **G-7** rivali fermi più di 10 s dopo il via e scuffie dei rivali: ciascuno non più del riferimento + 5 su 600 regate; tempo d'arrivo medio dei rivali non oltre **+1%**;
- **G-8** pilota: parte entro 15 s non meno di −3 punti, contatti per colpa sua non oltre +10%;
- **G-6** il metro deve vedere: almeno 300 contatti fra rivali prima del via nel riferimento di scelta, per barca (con 600 regate se ne attendono circa 600 e 560).

**Come si sceglie, scritto prima:** fra quelle che passano sui semi di scelta, la più semplice (B1, poi B2, poi B3); si conferma sui semi di conferma con le stesse soglie, e vale solo se passa anche lì. **Se nessuna passa:** si guarda la causa che si vede nei numeri e si prova **una** variante in più nello stesso modo (regola «riprovare, non parcheggiare»), poi si riporta.

### 7.4 Rischi e costo

- **B2 non è mai stata provata con barche quasi ferme:** la guida `vhsoy` è fatta per barche in moto; nell'attesa può tenere le barche in giro e peggiorare le partenze (lo vede G-3).
- **Se entra, cambia il gioco in tutte le regate** (torneo compreso: la partenza è la stessa con le due guide): nuova versione, collaudi della partenza e dei rivali (`collaudo_partenze`, `avversari1b`, `avversari_deriva`), confronti al bit passati alla versione nuova, revisione indipendente prima.
- **Il pilota automatico non cambia:** dei contatti prima del via il 30-40% resta col pilota; se calano anche quelli, va spiegato perché.
- **Costo della misura su GitHub:** 3 varianti più il riferimento, 2 casi, 2 barche, 600 regate: circa 9600 regate per la scelta (circa 2 ore e mezza di GitHub), la metà o meno per la conferma.

## 8. Passo B, giro di scelta (22 dicembre 2026, via di Ale)

Semi 216601-216800, venti 6, 10 e 14 nodi, 180 s, casi `6q` e `6vhsoy`, 600 regate per barca, caso e variante (9600 in tutto, run 50984756631, nessun errore di pagina). Lettore `sperimentale/voce-216/leggi_216b.py`. **Controllo dello strumento:** prima del via `6q` e `6vhsoy` danno gli stessi contatti in 600 regate su 600, per tutte le varianti. Riferimento: contatti fra rivali prima del via 1,12 a regata (Deriva) e 0,98 (Fiocco); G-6 passa.

| | B1 Deriva | B1 Fiocco | B2 Deriva | B2 Fiocco | B3 Deriva | B3 Fiocco |
| --- | --- | --- | --- | --- | --- | --- |
| **B-1** fra rivali prima del via (−40%, fascia sotto −20%) | −3,9% [−13, +8] ✗ | +9,8% [−3, +24] ✗ | −38,6% [−46, −31] ✗ | **−76,1%** ✓ | **−45,5%** ✓ | **−74,6%** ✓ |
| G-2 col pilota prima del via | +1% | −2% | −51% | −69% | −47% | −70% |
| G-3 entro 15 s (−3 punti) | −1,5 | −0,8 | **−5,4** ✗ | **−3,8** ✗ | **−5,8** ✗ | **−4,5** ✗ |
| G-3 anticipate (+2 punti) | +0,4 | +0,3 | **+2,4** ✗ | **+4,1** ✗ | +1,5 | **+3,5** ✗ |
| G-4 zig-zag prima del via | +1% | +2% | −9% | −21% | −8% | −14% |
| G-8 pilota entro 15 s (−3 punti) | 0 | **−3,2** ✗ | −1,8 | **−3,7** ✗ | **−3,3** ✗ | −1,3 |
| G-1 fra rivali dopo il via, `6q` / `6vhsoy` | +9% / **+17%** ✗ | −8% / **+26%** ✗ | +7% / **+21%** ✗ | −17% / −7% | −10% / **+11%** ✗ | −20% / **+13%** ✗ |
| G-5 regate con boe sbagliate, `6q` / `6vhsoy` (+2) | 13→12 / 11→5 | **15→22** / **16→27** ✗ | 13→11 / **11→18** ✗ | **15→30** / **16→26** ✗ | 13→8 / 11→10 | 15→13 / **16→26** ✗ |
| G-7 scuffie, `6q` / `6vhsoy` (+5) | **11→24** ✗ / 18→18 | 5→3 / 2→6 | 11→14 / 18→15 | 5→7 / 2→4 | 11→14 / **18→25** ✗ | 5→1 / 2→1 |

Fermi, arrivati e tempi d'arrivo passano ovunque (tempo d'arrivo fra −0,4% e +0,3%); contatti per colpa del pilota sempre in calo (fino a −63%).

**Nessuna variante passa tutto.** Come si legge:
- **B1 non serve:** prima del via non cambia quasi niente (−4%, +10%).
- **B2 e B3 tolgono quasi tutti i contatti dell'arrivo e dell'attesa** (B2, `6q`: Deriva da 349 a 65, Fiocco da 399 a 41) e la metà o più di quelli col pilota, **ma peggiorano le partenze**: anticipate Deriva da 123 a 196, Fiocco da 124 a 246; rivali oltre 30 s o mai partiti Deriva da 300 a 417, Fiocco da 455 a 599. Causa che si vede: senza il freno, chi cede nell'attesa si sposta e a −45 s non è più al suo posto.
- **Le guardie dopo il via sono dentro il rumore, e lo dico senza cambiare le soglie:** B1, che prima del via non cambia quasi niente, sposta dopo il via i contatti fino a +26% e le regate con boe sbagliate da 16 a 27; le regate prendono strade diverse e con 100-130 contatti e 10-30 regate quelle soglie (valore stimato, senza fascia) possono fallire per caso. Se Ale vuole, si possono riscrivere con la fascia al 95%; la decisione è sua, e vale solo per il giro dopo.

**La variante in più (B4, l'unica permessa dalla regola scritta):** come B2, ma solo fino a −60 s; poi torna il freno dell'attesa, così le barche hanno 15 s per rimettersi al loro posto prima dell'avvicinamento. «−60 s» è un'ipotesi nostra. Stessi semi di scelta (le regate senza variante sono deterministiche, si riusano).

## 9. Passo E: frenata d'emergenza e aiuto del gioco (scritto il 22 dicembre prima delle misure; decisione di Ale in `DECISIONI.md`)

**Perché:** Ale accetta un aiuto del gioco dichiarato, solo fra due rivali, dove la guida non arriva; prima però la manovra vera. Si misura a **24 barche** (il caso che interessa ad Ale), un passo alla volta, con i confronti.

**Modelli (solo nella copia per le misure, `misura_216.py`):**
- **E1, frenata d'emergenza vera.** Ogni rivale, a ogni passo, guarda gli altri rivali entro 4 lunghezze (mai il giocatore). Se prevede, andando dritti tutti e due, che i centri passino a meno di **1,2 lunghezze** entro **3 s**, **molla la vela**. Se è lui a dover cedere a quella barca (`cedeA`), gira anche di **40°** dalla parte che allontana di più. Chi ha la precedenza molla solo la vela (regola 14: anche lui deve evitare il contatto se può). La velocità cala solo quanto la fisica della barca permette. 1,2 lunghezze, 3 s e 40° sono ipotesi nostre.
- **E2 = E1 + aiuto del gioco.** Mentre la frenata d'emergenza è attiva, il gioco toglie velocità oltre la fisica: la velocità si dimezza in circa 0,7 s (tempo caratteristico 1 s, ipotesi nostra). Nel gioco andrebbe dichiarato come semplificazione.
- **B5:** lo spazio di pericolo prima del via a 4 lunghezze invece di 2 (B1 era 3), chiesto da Ale; da sola.

**Misura:** caso `24vhsoy` (24 barche, guida «guardano tutte»), Deriva e Fiocco, venti 6, 10 e 14 nodi, 180 s di preparazione, semi 216801-216900 (300 regate per caso e variante); varianti 0, B5, E1, E2. Il tempo di frenata d'emergenza (secondi per regata, somma sulle barche) si registra, per vedere quanto la si usa.

**Cosa ci aspettiamo (soglie nostre, scritte prima):** E1 contatti fra rivali in tutta la regata **almeno −30%**; E2 **almeno −70%** (fascia al 95% sui semi). Guardie per tutte e due: contatti col pilota non oltre +10%; rivali entro 15 s dal via non meno di −3 punti; arrivati non meno di −1 punto; tempo d'arrivo medio dei rivali non oltre +1% per E1 e **+2% per E2** (l'aiuto rallenta per costruzione); scuffie non oltre +5 su 300. Per la decisione del 21 dicembre sulle regate da 24 si guardano i risultati, non solo le soglie: se una guardia manca di poco lo si dice e decide Ale.

**Rischio principale:** con E2 si potrebbero vedere barche che si fermano «per magia» nella folla; se passa, prima di qualsiasi versione si guarda in moviola una regata da 24, e la vede anche Ale.

**Correzioni dopo il revisore (prima di qualsiasi misura):**
- **E1** scatta solo fra barche che **si avvicinano** (almeno 0,2 m/s, ipotesi nostra). Prima scattava anche fra barche vicine che si allontanano.
- La previsione usa la velocità vera, scarroccio compreso.
- La prua di chi gira è **fissata al primo passo** e mai nell'angolo morto. Chi è quasi fermo (sotto 0,3 m/s) non gira.
- Niente frenata durante i giri di penalità, né per chi è arrivato o fuori tempo.
- **In poppa** la vela mollata resta a 0,42 come nel resto della guida, quindi E1 frena poco: è realistico, perché in poppa mollare non toglie spinta. Lo dico ora.
- **E2** smorza anche lo scarroccio.
- **Contatori nuovi:** episodi, secondi totali, durata massima di un episodio, secondi quasi fermi durante l'emergenza, quante volte chi cede gira.

**Guardie in più, scritte ora:**
- partenze anticipate non oltre +2 punti;
- regate con boe sbagliate non oltre +2 su 300;
- rivali oltre 30 s o mai partiti non oltre +3 punti;
- fermi dopo il via non oltre +5;
- partenza del pilota entro 15 s non meno di −3 punti;
- colpe del pilota non oltre +10%;
- **E2:** episodio più lungo non oltre 10 s nella mediana delle regate, sennò si vedrebbero «fermi magici».

**Come si leggono:**
- Il tempo d'arrivo si confronta **a coppie**: stessa regata e stessa barca arrivata in tutte e due le varianti.
- La fascia al 95% si fa ricampionando i semi a coppie.
- **La soglia di E1 (−30%) e quella di E2 (−70%) valgono sull'estremo della fascia più vicino allo zero.**

### 8.1 Risultato di B4 (run 51011341379, stessi semi di scelta, 2400 regate nuove, 0 errori di pagina)

**Prima del via B4 passa tutto, con tutte e due le barche.**
- Contatti fra rivali prima del via: Deriva **−43,5%** [−50, −36], Fiocco **−70,0%** [−75, −65].
- Contatti col pilota prima del via: −50% e −58%.
- Rivali entro 15 s dal via: −2,8 e −1,8 punti. Partenze anticipate: +1,2 punti per tutte e due.
- Zig-zag prima del via: −2% e −15%. Pilota entro 15 s dal via: +0,5 e −0,2 punti.
- Colpe del pilota in tutta la regata: da −35% a −49%.

**Dopo il via, come è scritto, B4 non passa.**

| Guardia (dopo il via) | Deriva `6q` | Deriva `6vhsoy` | Fiocco `6q` | Fiocco `6vhsoy` |
| --- | --- | --- | --- | --- |
| G-1, contatti fra rivali (soglia +10%) | −5,8%: passa | **+10,1%** | −11,5%: passa | **+21,7%** |
| G-5, regate con boe sbagliate (soglia +2) | 13 → 14: passa | 11 → 13: passa | **15 → 21** | **16 → 19** |

Tutto il resto passa.

**Contatti fra rivali dopo il via, con la fascia al 95% ricampionando i semi** (calcolata dopo, solo per informazione; le soglie non cambiano):

| | Deriva `6q` | Deriva `6vhsoy` | Fiocco `6q` | Fiocco `6vhsoy` |
| --- | --- | --- | --- | --- |
| B4 | [−21, +11] | [−15, +48] | [−26, +6] | [−7, +59] |
| B1, che prima del via non cambia quasi niente | [−8, +27] | [−8, +50] | [−23, +11] | **[+1, +61]** |

Le fasce di B4 comprendono lo zero. Quelle di B1 sono larghe quanto le sue, e in un caso B1 «peggiora» con una fascia che sta tutta sopra lo zero. Queste guardie, con circa 120 contatti, non distinguono un effetto vero dal caso.

**Decisione di Ale (21-22 dicembre):** si guardano i risultati, si va avanti un passo alla volta.

**Proposta, da approvare da Ale:** conferma di B4 sui semi mai guardati 216801-217000, con le guardie dopo il via lette sulla fascia. Il gioco non è toccato.

**Conferma di B4: regola scritta prima del giro** (via di Ale del 22 dicembre)
- **Semi mai guardati:** 216801-217000, venti 6, 10 e 14, 180 s, casi `6q` e `6vhsoy`, riferimento e B4 nello stesso giro.
- **Criteri prima del via:** B-1, G-2, G-3, G-4 e G-8 come in §7, con le stesse soglie.
- **Guardie dopo il via, cambiate su decisione di Ale e valide solo da questo giro:**
  - G-1 (contatti fra rivali dopo il via) **non passa solo se la fascia al 95% sta tutta sopra lo zero**, cioè se il peggioramento è dimostrato;
  - per le regate con boe dal lato sbagliato vale la stessa regola, sulla differenza fra le due varianti;
  - le altre guardie restano come in §7.
- **Lettore:** `leggi_216b.py --fascia-dopo`.

### 9.1 Risultato del passo E (run 51023883075, 24 barche, semi 216801-216900, 2385 regate su 2400: un pezzo fermato dal limite di 4 ore, il giro risulta «cancelled»; 0 errori di pagina)

| Contatti fra rivali, tutta la regata | Deriva | Fiocco |
| --- | --- | --- |
| riferimento (a regata) | 10,0 | 9,4 |
| B5 (4 lunghezze prima del via) | **+28%** [+21, +34] | **+33%** [+25, +41] |
| E1 (frenata d'emergenza) | **+32%** [+26, +40] | **+50%** [+43, +58] |
| E2 (E1 + aiuto) | −7% [−12, −2] | **+55%** [+47, +63] |

**Non passa niente, e tutte e tre le varianti peggiorano.**
- **B5:** i contatti aumentano prima del via, del 48% nella Deriva e del 56% nel Fiocco. Più spazio di pericolo vuol dire più barche che si scansano nella folla.
- **E1:** i contatti aumentano in tutte le fasi. Le colpe del pilota salgono del 24-27%, i rivali fermi dopo il via passano da 1 a 115 nella Deriva.
- **E2:** prima del via la Deriva fa −37%. Dopo il via, però, i contatti salgono del 35-110%, le barche ferme sono migliaia, il tempo d'arrivo cresce del 2,6-3,6% e gli arrivati nel Fiocco calano di 2,6 punti.

**Causa che si vede, dai contatti dopo il via:**
- **E1:** i contatti con le stesse mure (regola 11) passano da 72 a 315 nella Deriva e da 56 a 357 nel Fiocco. La virata di 40° all'ultimo porta la barca addosso a quella accanto.
- **E2:** gli urti sotto 0,3 m/s passano da 81 a 1002 nella Deriva e da 86 a 1309 nel Fiocco. Frenano anche le barche con la precedenza, e quelle ferme vengono colpite dalle altre.

**Variante subito (regola «riprovare, non parcheggiare»; scritta prima del giro):**
- **E3:** frena (vela mollata, nessuna virata) **solo chi deve cedere, e solo se l'altra barca gli sta davanti** (entro 100° dalla prua, ipotesi nostra). Chi ha la precedenza non è toccato: tiene la rotta e si scansa all'ultimo come già fa la guida (regola 14: `cedeAvv1b`, entro 1,5 lunghezze; correzione del 22 dicembre, avevo scritto «continua dritto» senza controllare). Due anteprime fermate per questo errore e rilanciate col via di Ale (run 51075504005 ed E4 51075527124, 10 semi).
- **E4:** E3 più l'aiuto, sempre solo su chi cede.

Soglie e guardie come E1 ed E2 (§9). Il riferimento si riusa da questo giro, perché le regate sono deterministiche.

### 9.2 Anteprime di E3 ed E4 (10 semi, 30 regate da 24 barche per barca: solo indicazione) e passo F

| Contatti fra rivali | Deriva | Fiocco |
| --- | --- | --- |
| E3 (frena solo chi cede) | −2% [−13, +12] | +7% [−11, +27] |
| E4 (E3 + aiuto, tau 1 s) | +6% [−7, +22] | +15% [−5, +37] |

- **E3 non cambia niente.** La guida di oggi fa già frenare chi cede (`frena214`), quindi una frenata d'emergenza in più non aggiunge nulla.
- **E4 peggiora in acqua libera** (+39% e +116%). L'aiuto con tau 1 s è troppo forte: le barche si fermano (138 e 150 rivali fermi dopo il via contro 0) e vengono colpite.

**Passo F (chiarimento di Ale, scritto prima del giro):**
- **Nessun innesco nuovo.** Il gioco rende più efficace solo la frenata che il rivale fa già quando cede: `frena214` dopo il via, `ferma114` nell'attesa.
- **Due potenze:** tau **4 s** (poco, quella che Ale spera) e **2 s**.
- **Soglie:** contatti fra rivali −30% sull'estremo della fascia; guardie come §9.
- **Prima anteprima:** 10 semi, come per E3 ed E4.

### 8.2 Conferma di B4 (run 51026408966, semi mai guardati 216801-217000, 4800 regate, 0 errori di pagina; guardie dopo il via lette sulla fascia, come scritto prima)

- **Fiocco: passa tutto**, in tutti e due i casi.
  - Contatti fra rivali prima del via **−67,7%** [−73, −62].
  - Col pilota prima del via −55%.
  - Rivali entro 15 s dal via −0,1 punti; anticipate +1,7 punti.
  - Colpe del pilota da −39% a −40%.
- **Deriva: non passa per due soglie mancate di poco.**
  - **B-1 −38,3%** [−46,5, −29,9]: la soglia era −40%. La fascia sta sotto −20%, quindi quella parte passa; la stima no.
  - **Rivali entro 15 s dal via −3,3 punti:** la soglia era −3.
  - Tutto il resto passa, compreso `6vhsoy`. Colpe del pilota da −26% a −34%.
- **Nella scelta la Deriva aveva dato −43,5% e −2,8 punti.** Sui semi nuovi lo stesso effetto esce poco più debole.
- **Da decidere (Ale):** B4 nel gioco solo per il Fiocco, oppure anche per la Deriva, dicendo che ha mancato due soglie di poco.

### 9.3 Anteprime del passo F (10 semi, 30 regate da 24 barche per barca: solo indicazione)

| Contatti fra rivali | Deriva tau 4 | Deriva tau 2 | Fiocco tau 4 | Fiocco tau 2 |
| --- | --- | --- | --- | --- |
| tutta la regata | −3% | **−19%** [−30, −4] | +15% | +13% |
| prima del via | +8% | −2% | **+39%** | **+47%** |
| primi 60 s | −52% | −43% | −64% | −57% |
| entro 40 m da una boa | +6% | −28% | −10% | −22% |
| resto | −27% | **−57%** [−75, −34] | −8% | **−34%** [−50, −12] |

**Come si legge:**
- **Dopo il via la frenata aiutata funziona**, soprattutto con tau 2 s.
- **Prima del via peggiora il Fiocco:** nell'attesa le barche si fermano nella folla e vengono colpite.
- Tempo d'arrivo da −0,3% a +2,0%, rivali fermi dopo il via 0-1.
- **Pilota partito entro 15 s:** Deriva tau 2 −20 punti, Fiocco +13 e +20. Con 30 partenze per caso non si distingue dal rumore; da guardare nel giro grande.

**Varianti successive (scritte prima del giro, stesse soglie del §9):**
- **F2d:** la frenata aiutata con tau 2 s, **solo dopo il via**.
- **B4+F2d:** prima del via B4, dopo il via F2d.

Prima un'anteprima di 10 semi, poi il giro grande su quella che promette.

### 9.4 Anteprime di F2d e B4+F2d (10 semi, 30 regate per barca: solo indicazione)

| Contatti fra rivali, tutta la regata | Deriva | Fiocco |
| --- | --- | --- |
| F2d | −10% [−22, +7] | −10% [−17, −3] |
| **B4+F2d** | **−34%** [−42, −23] | **−41%** [−51, −31] |

- **B4+F2d** fa calare i contatti in tutte le fasi: prima del via −33% e −45%, primi 60 s −61% e −50%, boe −22% e −31%, resto −39% e −36%.
- Contatti col pilota nel Fiocco −48%; tempo d'arrivo +1,8%; nessun fermo.
- **Difetto: le partenze dei rivali peggiorano.** Entro 15 s −4,2 e −4,6 punti; oltre 30 s +4,9 e +3,5. Lo fa anche F2d da sola (−4,3 punti nel Fiocco): la frenata aiutata subito dopo lo sparo rallenta chi sta partendo.

**Giro grande (scritto prima):**
- **Varianti:** B4+F2d e **B4+F2d30**, cioè l'aiuto solo da 30 s dopo il via (30 s è un'ipotesi nostra).
- **Semi:** 216801-216900, contro il riferimento del passo E.
- **Soglie del §9:** contatti fra rivali −30% sull'estremo della fascia, più le guardie.
- **Conferma** su semi mai guardati (217001-217100) per la variante scelta.

### 9.5 Giro grande di B4+F2d e B4+F2d30 (run 51088443221, 24 barche, semi 216801-216900, 1200 regate, 0 errori di pagina)

| | Deriva B4+F2d | Deriva **B4+F2d30** | Fiocco B4+F2d | Fiocco **B4+F2d30** |
| --- | --- | --- | --- | --- |
| contatti fra rivali, tutta la regata | −33,4% [−37,4, −29,3] | **−33,0% [−36,5, −29,3]** | −40,9% [−44, −37] | **−38,5% [−42, −34,5]** |
| prima del via | −37% | −37% | −51% | −51% |
| primi 60 s | −28% | −15% | −51% | −30% |
| entro 40 m da una boa | −22% | −22% | −16% | −17% |
| resto | −32% | −34% | −37% | −29% |
| contatti col pilota | −31% | −30% | −31% | −26% |
| colpe del pilota | −31% | −30% | −36% | −32% |
| rivali entro 15 s dal via | **−4,7** | −1,7 | **−9,2** | −2,7 |
| rivali oltre 30 s o mai partiti | **+3,2** | +0,6 | **+7,4** | +1,0 |
| tempo d'arrivo, a coppie | +0,15% | +0,16% | +0,81% | +0,44% |
| regate con boe sbagliate | 75 → 89 | 75 → 78 | 106 → 114 | 106 → 110 |

- **B4+F2d30 è la variante buona:** le partenze restano a posto, e il resto delle guardie passa (arrivati, scuffie, fermi, anticipate, pilota).
- **Boe sbagliate:** col valore secco del §9 (+2) non passano. Con la regola decisa da Ale per le guardie dopo il via («dalla conferma di B4 in poi»: non passa solo un peggioramento dimostrato) passano, con fasce −19/+25 e −18/+26 su 300 regate. Va detto che quel valore secco era stato scritto nel §9 prima di quella decisione.
- **Soglia principale:** Fiocco passa. **Deriva manca di 0,7 punti:** stima −33,0%, ma l'estremo della fascia è −29,3% contro −30%. Lo riporto com'è.

**Conferma (scritta prima del giro):**
- **Cosa:** B4+F2d30 contro il riferimento, sui semi mai guardati **217001-217100**, 24 barche, Deriva e Fiocco, venti 6, 10 e 14, 180 s.
- **Soglie del §9:** contatti fra rivali −30% sull'estremo della fascia.
- **Boe sbagliate e contatti dopo il via:** lette sulla fascia (decisione di Ale).

### 9.6 Conferma di B4+F2d30 (run 51117901551, semi mai guardati 217001-217100, 24 barche, 1200 regate, 0 errori di pagina)

| | Deriva | Fiocco |
| --- | --- | --- |
| contatti fra rivali, tutta la regata (−30% sull'estremo) | −30,6% [−35,1, **−26,4**]: **non passa** | **−42,4%** [−46, −38]: passa |
| prima del via | −39% | −57% |
| primi 60 s | −14% | −19% |
| entro 40 m da una boa | **−4%** [−20, +12] | −22% |
| resto | −31% | −30% |
| contatti col pilota | −31% | −33% |
| colpe del pilota | −25% | −28% |
| rivali entro 15 s dal via | −1,0 punti | −2,8 punti |
| tempo d'arrivo, a coppie | +0,14% | +0,83% |
| scuffie dei rivali (+5) | **65 → 75: non passa** | 13 → 11 |
| regate con boe sbagliate | 89 → 79 | 100 → 110 (fascia −11/+31: con la regola sulla fascia passa; col valore secco +2 no) |

- **Fiocco: confermato.** Tutte le guardie passano; le boe sbagliate passano con la regola decisa da Ale per le guardie dopo il via.
- **Deriva: non confermato.**
  - La stima (−30,6%) è sopra la soglia, ma l'estremo della fascia (−26,4%) no.
  - Le scuffie salgono di 10 su 300 regate, contro un massimo di 5.
  - Alle boe nella Deriva il pacchetto quasi non agisce (−4%, contro −22% nella scelta).
- Fra scelta e conferma il Fiocco regge (−38,5% → −42,4%), la Deriva cala (−33,0% → −30,6%).

## 10. B4+F2d30 nel gioco, solo Fiocco (22 dicembre 2026, via di Ale: «metti le patch nel gioco»; scritto prima delle misure)

**Dove si accende:** solo dove è stata confermata, cioè allenamento del **Fiocco con 24 barche e guida «guardano tutte»**. La Deriva resta com'è (non confermata, §9.6). Con 6-16 barche il pacchetto intero non è stato misurato: spento.

**Differenza dalla variante misurata, trovata mettendola nel gioco:** la decisione di Ale dice «solo fra due rivali, mai quando c'è di mezzo il giocatore», ma `b4f2d30` aiutava la frenata anche quando il rivale cedeva al giocatore. I numeri del §9.5 e del §9.6 sono quindi di una variante che non rispettava quella regola. Nel gioco l'aiuto è spento per ogni rivale che ha il giocatore in gara entro 30 m (`D_CEDE`, la distanza in cui la guida ne tiene conto). Per questo si rimisura.

**Dichiarazione nel gioco:** una frase nel menù dell'allenamento, solo quando il pacchetto è acceso.

**Conferma sul gioco vero** (`misura_gioco_216.py`, patch `v1.4.66.patch`):
- **Semi mai guardati** 217101-217200, venti 6, 10 e 14, 180 s, Fiocco, 24 barche, «guardano tutte»: 300 regate col gioco com'è e 300 con la patch.
- **Soglie:** quelle del §9 (contatti fra rivali −30% sull'estremo della fascia, e le guardie). Boe sbagliate lette sulla fascia (decisione di Ale).
- **Il resto del gioco identico al bit:** Deriva 24 «guardano tutte», Fiocco 24 «di oggi», Fiocco 16 e 6 «guardano tutte», 4 semi e venti 6, 10 e 14. Attesa: 48 su 48. Controprova: nel Fiocco a 24 «guardano tutte» le regate devono essere diverse.
- **Limite noto:** con la preparazione di 1 minuto B4 non agisce (lavora fino a 60 s dal via); resta solo l'aiuto dopo il via. La misura vale per i 3 minuti.
- **Dopo il revisore (stessa sera, primi giri 51152733887 e 51152760733 fermati senza leggerli):** l'aiuto è spento anche quando la barca a cui il rivale cede è il giocatore, a qualsiasi distanza (la decisione dura 2 s e lui poteva uscire dai 30 m nel frattempo). Lettore: `leggi_216e.py --fascia-boe`. Stessi semi e stesse soglie.

### 10.1 Risultato (giri 51153319225 e 51153312364): passa tutto, entra nella 1.4.66

- **Contatti fra rivali −42,5%** [−45,8, −38,9], da 3041 a 1750 su 300 regate. Prima del via −58%, primi 60 s −14% [−35, +14] (non dimostrato), entro 40 m da una boa −14% [−24, −2], resto −33%.
- **Guardie:** contatti col pilota −15%, sue colpe −24%; rivali entro 15 s −0,9 punti, oltre 30 s +0,5; anticipate +0,5; pilota entro 15 s +7,7; arrivati uguali; tempo d'arrivo +0,53%; scuffie 5 → 3; fermi 0; regate con boe sbagliate 98 → 100 [−20, +24].
- **Al bit:** 48 su 48 identiche fuori dal caso acceso, 12 su 12 diverse nel caso acceso.
- I contatti col pilota calano meno che con la variante di studio (−15% contro −33% e −26%). I semi sono diversi e il pacchetto ora non agisce vicino a lui: quale delle due cose conti di più non è stato misurato.
