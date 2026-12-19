# Voce 193 — La barca a due, randa e fiocco: modello di calcolo (proposta, 15 dicembre 2026)

**Fermata 1: niente codice.** Dati e fonti in `RICERCA-FIOCCO-193.md`. Il gioco non si tocca: si lavora in `sperimentale/voce-193/`.

## Perché ripartire e non aggiustare il prototipo

Il prototipo (`sperimentale/fiocco.html`) mette un fiocco sulla barca a una vela di ottobre: stesso scafo, stesso velista, 37% di vela in più. Il 4 ottobre l'avevamo lasciato così perché «non c'è fonte per la resistenza» di una barca a due. Ora c'è, e nel frattempo il motore della Deriva è diventato molto migliore. Conviene costruire la barca a due **dal motore di oggi, coi numeri del 470** (senza usarne il nome), e tenere dal prototipo i comandi e il pannello.

## Modello più semplice

1. **Due vele, ognuna con la sua scotta.** Ogni vela ha la sua curva misurata da sola (F214: il fiocco va in stallo a circa 19° e piano, la randa a circa 27° e di colpo). Le forze si sommano.
2. **La randa copre il fiocco in modo graduale,** come nella tabella ORC (F215), al posto del taglio fra 95° e 107°.
3. **Una sola correzione di insieme,** funzione del vento apparente, per arrivare alle forze misurate con le due vele (F212): la somma semplice è bassa di circa 0,25 fra 70° e 100°.
4. **Farfalla:** col fiocco sull'altro lato oltre circa 150° apparenti, niente ombra (F214).
5. **Fiocco a collo in virata:** finché resta dal lato vecchio dà il momento misurato (F216), in scala per questa barca. Non più due costanti senza fonte, come nel tentativo di ottobre.
6. **Scafo, deriva, timone e resistenza** dai numeri del 470 (F211, F212); peso 250-275 kg in due.
7. **Trapezio come numero:** quanto il peso va fuori bordo, da 0 a 1,7 m. Se nel gioco ci sarà lo decide Ale più avanti.

## Come si misura (soglie nostre, scritte prima)

Per tarare si usano **solo le forze** (P1). Velocità e virata sono dati diversi e servono da controllo: se non tornano lo si riporta, non si ritara su di loro.

| # | Cosa | Soglia |
| --- | --- | --- |
| P1 | Forze delle due vele insieme, da 20° a 100° apparenti, contro F212 | scarto medio al più 0,08 sulla spinta e 0,15 di lato |
| P2 | Velocità con 5 m/s, 11 andature da 30° a 130°, contro F211 | entro 0,4 nodi in ogni andatura |
| P3 | Bolina contro le barche **vere** (F213), a 5, 6, 8 e 10 m/s: velocità e velocità verso il vento | fra la media della flotta −0,4 nodi e il migliore +0,4 |
| P4 | Virata con 6-7 m/s contro le sei misurate (F4) | minimo fra 1,8 e 3,8 nodi; di nuovo al 90% della velocità entro 15 s |
| P5 | Fiocco a collo contro fiocco che sbatte, 20 virate per tipo | a collo gira più in fretta in almeno 18 coppie su 20 |
| P6 | Farfalla contro fiocco coperto, 160° apparenti | spinta con la farfalla 1,2 ± 0,15 |
| P7 | Vento forte, 80 kg al trapezio | vele piene a 6 m/s, da alleggerire a 8; senza trapezio, da alleggerire già a 5-6 |
| P8 | Barca della Deriva | identica al bit: il suo motore non si tocca |

**Controprova:** il prototipo di oggi, passato allo stesso metro, si riporta com'è.

## Ipotesi e rischi

- Galleria F214 e tabella ORC sono di barche a chiglia; la seconda anche più grandi. Il rapporto fra fiocco e randa però è quello del 470 (39%).
- Il momento del fiocco a collo viene da uno yacht di 70 piedi in scala 1:17 (non da una barca da Coppa America, come scritto qui fino al 19 dicembre), e il banco usa area × lunghezza dove la fonte divide per area^1,5 (momento alto del 32%): la scala è un'ipotesi nostra.
- P3: il vento della regata è misurato a 1 km dal campo, e con onda. Il calcolo della fonte stessa è alto di circa 0,3 nodi a 8 m/s e 0,9 a 10: **può non passare a 10 m/s**, e allora si cerca la causa.
- Di misurato in acqua abbiamo solo la bolina e le virate.
- Oltre 130° veri la fonte usa lo spinnaker: con solo randa e fiocco lì non c'è confronto.

**Aspetta il via di Ale.** È un lavoro di solo calcolo: niente da vedere finché i numeri non tornano, poi si passa al prototipo da provare.

## Esito, P1 (18 dicembre 2026, via di Ale: «vai con tutti i numeri»)

Banco `sperimentale/voce-193/banco_forze.js`, uscita in `banco_forze.txt`. Curve di ogni vela da sola lette da F214 fig. 15 a) e 16 a) (fiocco pancia 14%, randa 10%), ombra da F215, aree 9,1 e 3,6 m², scotte scelte per la spinta massima. **Precisazione del metro (non cambia la soglia):** la correzione d'insieme si tara sugli angoli 20, 40, 60, 80 e 100 e P1 si giudica solo sugli altri (30, 50, 70, 90); sugli angoli di taratura lo scarto è zero per costruzione.

- **P1 passa:** sugli angoli di controllo lo scarto medio è 0,017 sulla spinta (soglia 0,08) e 0,038 sulla forza di lato (soglia 0,15). Lo scarto più grande è a 30° sulla forza di lato (−0,088).
- **Controprova:** la somma senza correzione dà 0,141 e 0,423: non passerebbe. Il metro vede la differenza.
- **Cosa non convince:** per tornare a F212 la correzione sulla **resistenza** cresce molto con l'angolo: 1,29 a 20°, 1,51 a 40°, 2,16 a 60°, 2,67 a 80°, 3,01 a 100°. Quella sulla portanza resta fra 1,15 e 1,32. Probabile causa: le prove di F212 sono con lo scafo e con le vele regolate per la spinta più grande con vele vere; nel banco le scotte arrivano dove le curve misurate da sole hanno meno resistenza. Va guardato nel passo P2, prima di fidarsi della resistenza fra 60° e 100°.
- **Curve lette:** fiocco al massimo 1,56 a 19°, randa 1,22 a 27°, come nella ricerca. Nei 10° dopo il massimo perdono quasi lo stesso (fiocco −26%, randa −22%); la differenza è nella forma: la randa perde il 20% nei primi 3°, il fiocco cala piano.
- **Dal foglio di calcolo (F212):** dislocamento 275 kg, centro velico a 2,81 m sull'acqua, pescaggio con la deriva 1,085 m, area dello scafo sotto l'acqua vista di lato 0,974 m². Servono a P2.

## Esito, P2 e P3 (18 dicembre 2026)

Banco `sperimentale/voce-193/banco_velocita.js` (uscita in `banco_velocita.txt`): velocità a regime con le vele di P1 e lo scafo, la deriva e il timone di F212 (le sue equazioni: avanti, di lato, imbardata). Per il vento forte, **ipotesi nostre** dichiarate nel file: raddrizzamento col trapezio al più 220 kgf·m (F4), braccio 2,81 + 0,40 m, e quando il momento non basta le due forze delle vele calano dello stesso fattore.

- **P2 passa:** 11 andature su 11 entro 0,4 nodi da F212 a 5 m/s; scarto più grande +0,27 a 30°, poi +0,19 a 40°, gli altri entro 0,15. **Attenzione:** P2 non è una prova indipendente, scafo e forze di bersaglio sono dello stesso autore; dice che il banco è montato bene.
- **P3 non passa (6 su 8):** a 5 e 6 m/s velocità e velocità verso il vento sono nelle fasce delle barche vere (4,90 e 3,77 nodi; 5,55 e 4,12). **A 8 e 10 m/s la barca è troppo lenta:** 5,62 nodi tutte e due le volte, contro fasce da 5,70 e da 6,10 (sotto di 0,08 e 0,48); la velocità verso il vento invece è dentro (4,36 e 4,49). **Stringe troppo:** il meglio verso il vento esce a 37-42° dal vento, scarroccio compreso, contro i 44-52° del migliore misurato (F213). La potenza scende al 66% a 8 m/s e al 46% a 10, contro l'80% e il 65% dell'ipotesi di F213.
- **Cause possibili, da guardare prima di toccare numeri:** (1) il modo in cui calano le vele: noi riduciamo spinta e forza di lato insieme, mentre chi regola apre la randa e perde soprattutto forza di lato, tenendo spinta; questo porterebbe la barca più veloce e più larga; (2) il braccio sbandante (0,40 m sotto l'acqua è un'ipotesi); (3) il raddrizzamento di F4 è di un'altra fonte. Per P3 non si ritara: si cerca la causa.
- **Fermo qui per questa voce in questa sessione:** P4-P8 (virata, fiocco a collo, farfalla, vento forte, barca della Deriva) hanno bisogno del motore in movimento (`motore2.js`), non del banco a regime.
- **Diagnosi della causa (1), stesso giorno** (`diagnosi_p3.js`, non cambia il modello): se col vento forte le scotte si aprono per la spinta massima con la forza di lato sotto il limite, invece di ridurre tutto dello stesso fattore, la bolina diventa 4,90 / 5,71 / 6,07 / 5,92 nodi a 5 / 6 / 8 / 10 m/s, verso il vento 3,76 / 4,12 / 4,48 / 4,43, angolo 40-44°. **A 8 m/s rientra; a 10 m/s resta sotto di 0,18 nodi** e l'angolo resta un po' più stretto del vero. Proposta per il motore: il vento forte si fa aprendo le vele (è anche quello che chi gioca impara a fare), non con un fattore. Il resto della distanza a 10 m/s si guarda col motore in movimento (P7).

## Esito, P6, P7 e P8 coi banchi a regime (18 dicembre 2026)

P4 e P5 (virata, fiocco a collo) hanno bisogno del motore in movimento e restano da fare. Gli altri tre si misurano coi banchi a regime.

- **P6 non passa, e dice che il banco non vale in poppa** (`banco_p6.js`, `banco_p6.txt`). Bersaglio letto il 18 dic da F214 fig. 10 (Tatano 1982): a 160° apparenti randa e fiocco dallo stesso lato circa 1,03, a farfalla con l'asta circa 1,22 (rapporto 1,18; è da qui la soglia 1,2 ± 0,15). Il banco dà **1,48 e 2,06, rapporto 1,39** (soglia 1,05-1,35). **Causa vista:** le scotte migliori escono cazzate del tutto (incidenza 155-160°), perché oltre l'ultima misura le curve delle vele restano costanti (portanza 0,95-0,98, resistenza 0,58-0,60) e la correzione d'insieme, tarata fino a 100°, resta quella di 100° (resistenza ×3). Per la poppa servono curve oltre lo stallo (resistenza di una lastra piana, circa 1,2 a 90°) o direttamente F214 fig. 10 come bersaglio fra 100° e 180°: **nessun ritocco qui, è lavoro del motore**.
- **P7 passa, di poco** (`banco_p7.js`, `banco_p7.txt`): a vele piene il momento sbandante in bolina è 157 kgf·m a 5 m/s, **215 a 6** (limite col trapezio 220: margine 2%), 287 a 7. Col trapezio il primo vento da alleggerire è 7 m/s (soglia: piene a 6, da alleggerire a 8); senza trapezio 5 m/s con l'ipotesi di 0,9 m di braccio in meno (6 m/s con 0,7 m, 5 con 1,1). Sopra 7 m/s a vele piene l'equilibrio non ha senso (oltre 10 nodi): conferma che lì si alleggerisce.
- **P8 passa:** i banchi non toccano `js/`; `impronta1b` 25 corse su 25 identiche al riferimento (18 dic).

**Prossimo:** `motore2.js` in movimento per P4 e P5, con le curve oltre lo stallo per la poppa (P6 da rifare lì).

## Esito, P4 (18 dicembre 2026, sera)

Primo motore in movimento, `motore2_virata.js` (uscita `motore2_virata.txt`). È solo il moto in avanti: la prua gira come nelle tre virate misurate di F4 (2,9, 3,4 e 5 s) e le vele hanno la tabella di P1. Ipotesi nostre dichiarate nel file: vele che sbattono sotto 10° apparenti (0,10), acqua trascinata 10%, forma della barra a mezzo seno.

- **Prima prova, 0 su 6:** senza la resistenza del timone la barca perde solo il 20-30% (minimo 3,9-4,5 nodi). Causa visibile: la barra a 40° frena molto.
- **Seconda prova, P4 passa (6 su 6):** con la resistenza del timone di F212 (termine con il quadrato della barra, già nello scafo del banco) e la barra misurata in ogni virata di F4, il minimo è fra **2,01 e 2,47 nodi** (36-45% della velocità di prima; soglia 1,8-3,8) e la barca torna al 90% **in 6,3-7,8 s** (soglia 15).
- **Cosa non convince:** (1) perde un po' più di F4 (36-45% contro 42-53%) e torna più in fretta (circa 7 s contro circa 10); (2) la virata veloce perde di più, come in una sola delle due figure di F4; (3) il termine del timone di F212 è tarato per barre piccole e qui arriva a 47°: metà del termine dà 3,46 nodi, tutto 2,13. Le ipotesi sulle vele e sull'acqua contano poco (1,88-2,29 nodi).
- **P5 (fiocco a collo) resta da fare:** serve la rotazione della barca (inerzia e smorzamento), che questo motore non ha; con la prua imposta il momento del fiocco non cambia niente.

## Esito, P5 (18 dicembre 2026, sera)

Motore di P4 più la rotazione (`motore2_collo.js`, uscita `motore2_collo.txt`): il timone (F212) gira la barca, il fiocco aggiunge il suo momento (F216, tabella 14) finché il vento apparente è entro 15° dalla prua, e l'acqua frena la rotazione. Ipotesi nostre dichiarate nel file: inerzia 500 kg·m², scala del momento del fiocco (vento apparente × 12,7 m² × 4,7 m), timone al centro a 10° dalla bolina nuova. Lo smorzamento è tarato su **una** virata di F4 (la rossa, 3,4 s); le altre due servono da controllo.

- **P5 passa, ma il criterio misura poco.** A collo si gira più in fretta in **20 coppie su 20** (soglia 18), con 0,46-0,56 s di guadagno su 3,2-3,7 s. Con la scala del solo fiocco (3,6 m²) il guadagno è 0,14 s. Il modello non ha nulla di casuale: qualunque momento nel verso giusto vince in tutte le coppie. **Lezione:** un criterio «quante volte vince» su un modello deterministico non può non passare; serviva una soglia sul guadagno (per esempio fra 0,2 e 1 s, se ci fosse una fonte).
- **Cosa non convince:**
  - lo smorzamento tarato è 4468, contro i 400 del gioco: undici volte tanto;
  - i controlli vengono schiacciati: la virata blu dura 3,30 s contro 2,9, la verde 3,96 contro 5. Il modello rende la durata poco sensibile alla barra.
  - La rotazione va rifatta prima di portarla nel gioco: smorzamento lineare più quadratico, oppure lo scarroccio durante la virata, che qui manca.

## Rotazione e poppa, seconde prove (18 dicembre 2026, sera)

**Rotazione (P5): seconda prova migliore** (`motore2_collo.js lin`, uscite in `motore2_collo.txt`). Il freno dell'acqua sulla rotazione è ora proporzionale alla velocità della barca (derivata idrodinamica Nr', la forma di solito usata per gli scafi), non al quadrato della rotazione. Tarato sulla virata rossa di F4, Nr' = 0,019.

| Virata di F4 | Misurata | Quadratico (prima prova) | Lineare (seconda prova) |
| --- | --- | --- | --- |
| blu | 2,9 s | 3,30 | **2,40** |
| verde | 5 s | 3,96 | **4,59** |

Entrambi i controlli stanno entro 0,5 s (la lettura del grafico ha ±1 s). L'inerzia conta poco: con 300, 500 e 800 kg·m² i tempi cambiano di meno di 0,1 s. P5: 20 su 20, guadagno del fiocco a collo 0,54-0,67 s. **Si tiene la forma lineare.**

**Poppa (P6): seconda prova, non passa, e la causa ora è una sola** (`banco_p6b.js`, `banco_p6b.txt`). Oltre l'ultima incidenza misurata ogni vela è una lastra in stallo (forza perpendicolare alla vela 1,2 a 90°; provati 1,1 e 1,3).
- **Correzione d'insieme riportata a 1 entro 120°:** a 160° la farfalla dà **1,17** contro 1,22 di F214, il fiocco coperto **0,84** contro 1,03; rapporto 1,39 (soglia 1,05-1,35).
- **Correzione di 100° tenuta:** valori assurdi (2,4 e 3,4). Va sciolta.
- **La causa che resta è l'ombra:** la tabella ORC (barche a chiglia) spegne del tutto il fiocco coperto da 150° in su. In F214, che è una deriva, il fiocco coperto tira ancora: ne servirebbe il 46%.
- **Non la cambio:** prendere l'ombra da F214 vorrebbe dire tarare sul numero con cui si giudica, e P6 non misurerebbe più nulla. Serve una seconda fonte sull'ombra del fiocco in poppa; va in `LIBRERIA.md` come ricerca da fare.

**Poppa, terza lettura (stessa sera): la causa scritta sopra era sbagliata.**

| Fonte | Cosa dice |
| --- | --- |
| Chalmers, ILCA 7 in galleria (fig. 16-18) | una vela da sola, in poppa, spinge 1,40 a 150°, 1,45 a 170°, 1,43 a 190° |
| F214 fig. 10, fiocco coperto del tutto | randa sulla sua area 1,03 × 0,519 / 0,371 = 1,44 |

Le due fonti sono indipendenti e concordano: **l'ombra totale di F215 era giusta**, mentre era basso il mio 1,2 per la vela in stallo.

**Con 1,44:**
- fiocco coperto **0,97** contro 1,03 (−6%);
- farfalla **1,36** contro 1,22 (+11%);
- rapporto 1,40, ancora fuori (soglia 1,05-1,35).

**Causa che resta:** nel banco il fiocco a farfalla tira come una vela libera (1,37 sulla sua area), mentre in F214 tira circa 0,67. Un fiocco tangonato, senza boma e girato, presenta meno area al vento. Il dato viene da una sola fonte, la stessa del metro, quindi non lo uso per tarare.

Si tiene 1,44 (due fonti) per la vela in poppa; per il fiocco a farfalla serve una seconda fonte. La riga in `LIBRERIA.md` va letta così.

**Poppa, quarta lettura (stessa sera): P6 passa con fonti indipendenti dal metro.** Fonte nuova: la documentazione del calcolo ORC (*ORC VPP Documentation 2026*, orc.org; tabelle 5.2, 5.5, 5.10 e funzioni d'ombra §5.6).

| Cosa | Fonti | Valore |
| --- | --- | --- |
| Fiocco col tangone | ORC: coefficienti dello spinnaker asimmetrico su tangone, area del fiocco × 1,064 | **0,77** sulla sua area a 160° |
| Fiocco col tangone | F214 | 0,67 |
| Randa in poppa | ORC (tab. 5.2), Chalmers, F214 | 1,32, 1,40-1,45, 1,44 |

Le fonti concordano. Col fiocco su tangone di ORC e la randa a 1,44: fiocco coperto **0,97**, farfalla **1,19**, rapporto **1,22** (soglia 1,05-1,35; F214: 1,03, 1,22, 1,18). **P6 passa.** Il fiocco viene da ORC, non da F214, quindi il metro non è servito a tarare.

**Errore mio trovato strada facendo (va corretto in P1):** F215, usata dal 18 dic come «ombra della randa sul fiocco», è la portanza del fiocco stesso nella tabella ORC (tab. 5.5: 1,45 a 50°, 0 a 150°), non un'ombra. In ORC un fiocco non sovrapposto non è mai coperto (§5.6.2: il fattore conta solo la parte che sporge oltre il triangolo di prua). Il banco P1 la usa come moltiplicatore sul fiocco fra 50° e 150°; P1 passa lo stesso perché la correzione d'insieme compensa.

**Cosa resta aperto:** quanto tira il fiocco coperto in poppa.
- ORC: niente ombra (0,87 a 160°);
- F214: quasi niente (fra 0 e 0,3, secondo quanto si assegna alla randa).

Sono barche diverse (chiglia e deriva). **Prossimo:** rifare P1 con l'ombra giusta e vedere quanto cambia la correzione d'insieme.

**Banco rifatto senza la finta ombra (stessa sera).**

- **Fra 50° e 135° il fiocco non è più coperto** (ORC §5.6.2: un fiocco non sovrapposto non lo è mai).
- **In poppa:** la forma d'ombra di ORC (da 135° a 180°, lineare) con tutto il fiocco coperto. Ipotesi nostra: su una deriva il fiocco sta tutto nella scia della randa, come in F214.
- **P1 passa ancora** (0,016 e 0,041). La somma delle vele senza correzione è più vicina al bersaglio (spinta 0,057 invece di 0,141); la correzione d'insieme sulla portanza a 100° scende da 1,15 a 0,87.
- **P2 passa** (scarto massimo −0,20 nodi a 80°).
- **P3, P4, P5 e P7 restano identici:** in bolina l'ombra non c'era già prima.
- **P6:** fiocco coperto **1,15**, farfalla **1,37**, rapporto **1,19**: **passa** (F214: 1,03, 1,22, 1,18). I valori assoluti sono alti del 12% tutti e due.

**Riepilogo 193:** passano P1, P2, P4, P5, P6, P7, P8; **non passa P3** (vento forte, a 10 m/s la barca resta sotto).

**P3, terza prova (stessa sera): 7 su 8, non passa ancora** (`diagnosi_p3_orc.js`, `diagnosi_p3_orc.txt`). Per alleggerire si usa ora il modo di ORC (§5.1.3, eq. 5.47-5.48): appiattire riduce la portanza in proporzione e la resistenza indotta col quadrato, fino a 0,53; solo dopo si riduce l'area. Ipotesi nostra: altezza efficace della vela 6,25 m (provati 5,5 e 7).

| Vento | Velocità | Verso il vento | Angolo col scarroccio | Appiattimento |
| --- | --- | --- | --- | --- |
| 5 e 6 m/s | dentro | dentro | | |
| 8 m/s | 5,74 (fascia da 5,70) | 4,47 | | 0,66 |
| 10 m/s | **5,71 (fascia da 6,10)** | 4,56 (dentro) | **37°** | 0,53 |

Con 5,5 m: 5 su 8; con 7 m: 6 su 8.

**In tutti e tre i modi di alleggerire (prima prova, scotte aperte, ORC) il difetto è lo stesso:** a 10 m/s la barca del banco stringe troppo (37° contro i 44-52° delle barche vere). Verso il vento va bene, ma va più piano. È il rischio scritto nella proposta: la fonte stessa a 10 m/s calcola 0,9 nodi in più del misurato, e la regata vera aveva onda. Lo scafo del banco (F212) non ha l'onda. **Ci si ferma qui per P3:** si riporta, non si ritara.

**Si tiene il modo di ORC** per alleggerire: è quello con fonte, e porta 8 m/s dentro.

**Correzione (18 dic, notte): il «P6 passa» scritto dopo il cambio dell'ombra era sbagliato.** In `banco_p6b.js` l'ultima riga aggiungeva il fiocco sul tangone allo «stesso lato», che conteneva già il fiocco coperto: lo contava due volte. Con l'ombra di ORC fino a 180° il fiocco coperto tira ancora il 44% a 160°, e la farfalla guadagna circa il 2,5% (misurato nel gioco, `tests/fisica/fiocco_banco.js`). Nel gioco (1.4.47) l'ombra va da 135° a 150° e poi è totale, come in F214 su una deriva (ipotesi nostra): farfalla +13%.
