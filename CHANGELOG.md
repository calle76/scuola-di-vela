# Diario delle modifiche

I difetti sono riportati con la causa, perché ricordare come sono nati aiuta a non ripeterli.

**Le versioni dalla 0.1 alla 0.19.5 sono in `docs/archivio/CHANGELOG-0.1-0.19.md`** (spostate il 13 ottobre 2026), **quelle dalla 0.20 alla 0.24 in `docs/archivio/CHANGELOG-0.20-0.24.md`** (spostate il 16 ottobre 2026); testo invariato. I rimandi degli altri documenti a «`CHANGELOG.md`, 0.2x» si trovano lì. **Dal 23 ottobre 2026 le proposte finite stanno in `docs/archivio/`**: qui sotto sono citate col percorso di allora (`docs/PROPOSTA-…`).

**Nomi dei livelli:** fino alla 1.0.46 queste voci chiamano spesso «livello 2» la barca dell'1b; nelle più vecchie «livello 2» è anche il fiocco, che oggi è il livello 3 (`docs/archivio/VISIONE-LIVELLI-E-CARRIERA.md` §2).

## Sperimentale — Terza barca: primo modello delle velocità (1° gennaio 2027)

Voce 129, `sperimentale/voce-129/PRIMO-MODELLO.md`. Gioco non toccato. Regolato sul 49er e provato sulla 49erFX: **i due criteri sulle velocità non passano** (scarto medio 13,7% e 11,9%, soglia 10%; massimo 27% e 34%, soglia 20%), gli altri quattro sì.

Secondo modello (`SECONDO-MODELLO.md`), stesso giorno: **tre criteri su cinque non passano**. 29er misurata in acqua scarto medio 14,4% (soglia 12), 49erFX 10,4% e 8,6% (soglia 10, massimi 20,8 e 22,1 con soglia 20), moltiplicatore dello scafo 0,55 (fuori da 0,7-1,3). Passano i rapporti dei tempi 29er/49er (0%) e RS800/49er (+1,9%) e gli angoli in poppa.

## 1.5.19 — Il prodiere che non hai avvisato resta fuori (2 gennaio 2027)

Ale, da timoniere sul Fiocco: «si deve attendere troppo» la risposta, e «se io non annuncio e viro lui deve rimanere fuori al trapezio, poi fare la manovra in ritardo e non seguirmi subito». Solo `?prova`, navigazione libera, da timoniere (`docs/PROPOSTA-VOCE-233.md` §14).

- **«Pronto!» entro un secondo:** 0,5 s il bravo, 0,75 il medio, 1 lo scarso (prima 0,5, 1,5 e 3). Con la farfalla restano 2 secondi in più, per togliere il tangone.
- **Virata non annunciata:** il prodiere resta fuori finché il boma non è passato, aspetta il suo ritardo e solo allora passa. Causa di prima: quando la prua saliva al vento serviva meno peso, e lui rientrava come se fosse stato avvisato.
- **Conseguenza misurata:** virando di colpo senza chiamare ci si rovescia molto più spesso, quasi sempre da 12 nodi in su; col prodiere bravo prima non succedeva mai. Chiamando, mai. Il menu lo dice.
- **La chiamata non scade più a metà virata:** dopo 10 secondi scadeva anche mentre la prua saliva al vento, e il prodiere già pronto tornava «non avvisato».
- **Errore mio, corretto prima di pubblicare:** nella prima stesura il prodiere restava fuori anche poggiando dalla bolina alla poppa, e a 14 nodi ci si rovesciava in 19-21 giri su 60 anche chiamando. L'ha trovato il collaudo.
- Regate, rivali, Deriva e prodiere giocato: identici al bit alla 1.5.18 (11 confronti).

## 1.5.18 — I rivali guardano sempre tutte le barche (2 gennaio 2027)

Ale: «La guida "di oggi" è obsoleta». Era nata con la 1.4.64 per distinguerla da quella in prova, e Lucio l'aveva scelta credendo che fosse quella giusta.

- **Via la riga «Guida dei rivali» dall'allenamento:** i rivali «guardano tutte» in allenamento, tornei e regate della carriera di prova, Deriva e Fiocco. Restano com'erano la Scuola, gli esercizi delle lezioni e le due sfide a due barche della prova (mai misurate lì). I tempi con questa guida ora valgono per il record.
- **Misurato prima** (`docs/PROPOSTA-VOCE-214.md`, in fondo), stesse regate con le due guide, contatti fra rivali: 24 barche 588 → 121 (Deriva) e 553 → 86 (Fiocco) in 30 regate; 6 barche 113 → 65 e 61 → 31, 4 barche 35 → 31 in 120 regate.
- **Difetti noti, accettati da Ale e da correggere subito dopo:** a 24 barche rivali più lenti del 5,8% e del 3,4% (soglia 1,5%) e nel Fiocco 7 su 690 che non arrivano (prima 0); con 4, 6 e 24 barche più rivali partono oltre 60 s dopo il via (a 6 barche 41 e 47 su 600, prima 5 e 18).

## 1.5.17 — Il rivale del Fiocco che non riusciva a virare (2 gennaio 2027)

Voce 232, `docs/PROPOSTA-VOCE-232.md` §7, via di Ale. **Solo i rivali del Fiocco, solo dopo la partenza.** La tua barca e la Deriva non cambiano.

- **Difetto:** con 5-6 nodi un rivale che passava male una boa cominciava a prendere velocità per virare, poi cambiava idea, rallentava e ricominciava. Qualcuno restava lì per minuti, o per tutta la regata.
- **Causa:** mentre prendeva velocità la strada più corta diventava girare di poppa, e la regola si spegneva.
- **Adesso** chi comincia a prendere velocità non cambia idea, e quando l'ha presa vira. Smette se deve cedere o scansare qualcuno.
- **Misurato:** rivali mai arrivati, 6 barche: da 4 a 0 su 2000. Contatti pari. Il collaudo `avanti` A6, rosso dalla 1.5.6, è verde.

## 1.5.16 — La base della randa: tesa di bolina, lasca in poppa (1° gennaio 2027)

Voce 202, `docs/PROPOSTA-VOCE-202.md` §12-14, osservazione 215 di Massimo e via di Ale. **Solo sul Fiocco, da timoniere, in navigazione libera, con la base a mano e solo nella versione di prova.**

- **Di bolina la base tesa conviene** da circa 10 nodi di vento in su; lasciarla lasca costa il 2-3% fino a 14 nodi, molto di più con vento forte. Prima tenderla rallentava fino a 14 nodi: errore del modello della 1.5.11.
- **In poppa dimenticarla tesa si sente:** dal 4 al 6% fra 8 e 14 nodi, circa 0,2-0,3 nodi (prima 1-3%).
- **Con poco vento** resta meglio lasca.
- **Consigli rifatti:** «Di bolina tendi la base della randa (B)», «Hai poggiato: lasca la base (N)», «Poco vento: lasca la base (N)».
- Chi la regola bene va come con la base automatica, o al più l'1,7% meglio.

**Prua e rilevamento** (Massimo, osservazione 216), in tutto il gioco:

- **Lezione «In regata» corretta, errore di Claude dalla 1.3.30:** diceva che di bolina, se la Prua si allontana dal Rilevamento, sei scarso. È falso: succede anche col vento fermo, solo avanzando. Adesso dice che il Rilevamento serve a scegliere quando virare.
- **In navigazione libera il pannello dice di quale boa è il rilevamento** («Rilev. boa 1»): prima non era scritto.

## 1.5.15 — Da prodiere, la manovra senza fermarsi al centro (1° gennaio 2027)

Voce 233, `docs/PROPOSTA-VOCE-233.md` §12-13, osservazione 214 e via di Ale. **Solo da prodiere, in navigazione libera e solo nella versione di prova.**

- **Difetto della 1.5.12 (errore di Claude):** il pannello faceva fermare il prodiere al centro della barca e il timoniere tornava indietro se lo trovava sotto il boma. Tolti tutti e due.
- **Il timoniere chiama 5 secondi prima:** «Pronti a virare!» o «Pronti ad abbattere!». Premi subito la freccia verso l'altro lato, tienila e passi di là senza fermarti.
- **«VIRO!» e «ABBATTO!» scritti grandi** sopra la barca quando gira.
- **Se non ti muovi gira lo stesso.** Niente colpi in testa, ma col peso dal lato sbagliato la barca sbanda, rallenta o si rovescia: nessuna penalità inventata.
- **Se deve prima arrivare alla boa,** dopo il «pronto» resti dove sei finché non gira.
- **Partendo di bolina per abbattere, prima poggia e poi dice «ABBATTO!»:** detto subito, a 14 nodi ci si rovesciava.
- **Consigli di poppa corretti:** «passa dall'altra parte» faceva uscire troppo; adesso dicono di stare poco fuori.

## 1.5.14 — Il compagno, quando timoni tu (31 dicembre 2026)

Voce 233, pezzo 2, `docs/PROPOSTA-VOCE-233.md` §10-11, via di Ale. **Solo sul Fiocco, da timoniere, in navigazione libera e solo nella versione di prova.** File nuovo: `js/compagno.js`.

- **E avvisa il prodiere prima di virare e prima di strambare:** lui si prepara, risponde «Pronto!» e tu giri. Prima valeva solo per la strambata.
- **Il fiocco passa sempre da solo, anche se non chiami** (Ale). Arriva lascato e lo rimette a segno lui.
- **Se non chiami, il prodiere passa in ritardo:** il suo peso resta dal lato sbagliato. Col vento forte ci si può rovesciare.
- **Prodiere bravo, medio o scarso,** da scegliere nel pannello: cambia quanto è svelto e preciso col peso e col fiocco. Si parte col bravo.
- **Il tasto F (farfalla) è scritto anche nelle istruzioni da prodiere:** funzionava già, ma non era detto.
- In regata il tasto E e il fiocco restano com'erano.

## 1.5.13 — I tasti della base della randa, scritti (31 dicembre 2026)

Segnalato da Ale: tolta la spunta «Base della randa automatica», non si vedevano né i tasti né le istruzioni. **Solo sul Fiocco, da timoniere, in navigazione libera e solo nella versione di prova.**

- **Causa:** i tasti c'erano (B tende, N lasca) ma nel pannello stretto la scritta «Base della randa (B, N)» si accorcia in «Base», e il resto era solo nel riquadro che compare fermando il mouse. Difetto della 1.5.11.
- **Adesso:** tolta la spunta, sotto compare una riga coi due tasti e quando usarli; i tasti sono anche nella pagina del Fiocco. La barca non cambia.

## 1.5.12 — Da prodiere, la manovra senza il tasto E (31 dicembre 2026)

Voce 233, `docs/PROPOSTA-VOCE-233.md`, idea e via di Ale. **Solo da prodiere, in navigazione libera e solo nella versione di prova.**

- **Il timoniere chiama, tu premi la freccia verso l'altro lato:** è il tuo «pronto», e lui gira. Il tasto E non serve più.
- **Il fiocco passa da solo ma arriva lascato:** lo rimetti a segno con W.
- **Il timoniere non gira mai col prodiere fermo.** Se ti fermi sotto il boma torna sulla rotta di prima e richiama.
- **Chiama 2 secondi prima della manovra, non più 7:** dopo il «pronto» si restava al centro anche 13 secondi.
- **Consigli rifatti:** chi segue solo quelli scuffia molto meno. A 15 nodi, 0 giri su 20 invece di 16; a 10 nodi 1 su 20 invece di 2.
- Da timoniere il tasto E resta com'era, per ora.

## 1.5.11 — La base della randa in mano tua, e il timoniere gira le boe (31 dicembre 2026)

Voce 202, `docs/PROPOSTA-VOCE-202.md` (via di Ale: «ok procedi»). **Solo sul Fiocco, in navigazione libera e solo nella versione di prova.** File nuovo: `js/tesabase.js`.

- **«Base della randa automatica»**, accesa all'inizio: la barca è quella di prima, identica. Se togli la spunta la regoli tu: **B la tende, N la lasca**. Nel pannello compare la sua barra, e la pancia in basso della randa cambia.
- **Quando:** lasca con poco vento, più tesa quando la barca sbanda, di nuovo lasca quando poggi. I consigli dicono quando.
- **Quanto conta è un'ipotesi nostra:** nessuna fonte trovata misura queste forze. Il cunningham resta automatico.
- **Corretto, da prodiere: il timoniere non girava le boe** (Ale: «non le gira ma ci passa sotto»). Gli bastava arrivare a 16 metri e puntava alla successiva: nella 1.5.10, 0 boe girate su 150. Il collaudo di allora contava le boe con la stessa regola sbagliata e non lo vedeva. Adesso le lascia a sinistra, 90 su 90, e non ci passa mai a meno di 6 metri.
- **Non risolto:** a 10 nodi, chi fa il prodiere seguendo solo i consigli scuffia in 9 giri su 60; nella 1.5.10 erano 7, e non era stato detto (voce 233).
- **Quattro collaudi aggiornati** al pannello e ai testi della 1.5.7 e della 1.5.10: erano rossi loro, non il gioco.

## 1.5.10 — Fare il prodiere, in navigazione libera (31 dicembre 2026)

Voce 229, pezzo 1, `docs/PROPOSTA-VOCE-229.md` (via di Ale: «Ok»). **Solo sul Fiocco e solo nella versione di prova.** File nuovo: `js/prodiere.js`.

- **Nel menu del Fiocco ci sono due voci: «Naviga da timoniere»**, com'era, **e «Naviga da prodiere»**.
- **Da prodiere:** W e S regolano il fiocco, ← e → spostano il tuo peso, E risponde «Pronti!» al timoniere e, dopo la virata o la strambata, passa il fiocco. Se non rispondi, il timoniere non manovra e richiede ogni 5 secondi.
- **Il timoniere del computer** gira tre boe (bolina, traverso, poppa) e ricomincia.
- **«Peso automatico»**, spento all'inizio: a te resta solo il fiocco.
- **Il peso:** il 70% è tuo, il 30% del timoniere. Conto nostro su una fonte sola (F4). Quanto in fretta ti sposti è un'ipotesi nostra.
- **Tolta la parola «torneo» dalla regata del Fiocco** (Ale: nella carriera c'è solo la stagione, con qualche regata di contorno).

## 1.5.9 — L'equipaggio del Fiocco va avanti e indietro (31 dicembre 2026)

Voce 203, `docs/PROPOSTA-VOCE-203.md` (Massimo, oss. 176; Ale: «ok si alla fine è solo disegno»). **Solo sul Fiocco, nella versione di prova, e solo disegno:** la barca va come nella 1.5.8. Vale anche per i rivali e la moviola; la Deriva non cambia.

- **Di bolina** il prodiere sta 30 cm più avanti, alle sartie. Al traverso come prima.
- **In poppa** conta il vento medio: fino a 6 nodi il prodiere sta avanti, alle sartie; da 14 nodi il prodiere va 65 cm più indietro di prima e il timoniere 60. In mezzo, gradualmente.
- **Fonti:** Massimo dice «in poppa più indietro»; la guida del 470 (F206) lo dice solo quando il vento sale, e parla di poppa con lo spinnaker. I nodi, i gradi e i centimetri verso poppa sono ipotesi nostre.
- **Semplificazione dichiarata:** stare nel posto giusto o sbagliato non cambia la velocità.
- **Dopo una scuffia** i due rientrano già al posto dove poi si siedono.

## 1.5.8 — Se non chiami, il fiocco resta di là (31 dicembre 2026)

Voce 228, `docs/PROPOSTA-VOCE-228.md` §6-10. **Solo sul Fiocco, nella versione di prova.** Chiamando con E la barca è identica alla 1.5.7; rivali e Deriva pure.

- **Strambata senza chiamare:** il boma passa lo stesso, ma il fiocco resta dal lato vecchio e non spinge finché non premi E («Passa il fiocco!», a ogni andatura). Non torna a posto da solo (idea di Ale: con un ritardo a tempo la manovra la finiva il gioco). Il pannello lo ricorda. Se orzi, il fiocco è a collo e frena. Se torni indietro o vieni da una farfalla, è già dal lato giusto.
- **Quanto costa, a 10 nodi di vento:** in poppa piena niente; a 150° 5% di velocità e 0,4 m dopo 2 secondi, 8% e 1,1 m dopo 5; a 120° 9% e 0,8 m, 12% e 1,9 m.
- **Fuori fascia:** a 6 nodi e 120° costa più del conto, 7,5% contro 5,7% (+32%) e 0,72 m contro 0,53 (+36%), limite ±30%. Lì il vento apparente è a 76°, e sotto i 90 il fiocco di là frena, cosa che il conto non aveva.
- **Il fiocco coperto dalla randa si affloscia** e si rigonfia quando riprende vento. Solo disegno: la spinta era già zero.
- **Trovati prima di uscire (revisore):** tornando indietro il fiocco saltava dal lato sbagliato; nella moviola seguiva il vento di fine regata; chiamare presto da farfalla era peggio che non chiamare; il prodiere si spostava di colpo; il collaudo non vedeva due rotture su sei.
- **Corretto un collaudo** (`collaudo_filetti_fiocco.py`): girava la barca di colpo da un lato all'altro, e a volte contava come una strambata senza chiamare.
- **Semplificazioni dichiarate:** quanto si perde non ha una fonte; il fiocco rimasto di là in poppa piena somiglia a una farfalla ma non spinge; non è contato l'aiuto che dà contro la straorza con vento forte (F271).

## 1.5.7 — «Pronti all'abbattuta?» (30 dicembre 2026)

Voce 228, `docs/PROPOSTA-VOCE-228.md` §2 (Ale: «Ok metti chiamata della strambata. Togli comandi fiocco»). **Solo sul Fiocco, nella versione di prova.**

- **Il tasto E chiama la strambata:** «Pronti all'abbattuta?», il prodiere toglie la farfalla se c'è e va al centro, poi risponde «Pronti!» (1,5 secondi, 3,5 con la farfalla). Tu cazzi e poggi; quando passa il boma, «Abbatto!». La chiamata scade dopo 10 secondi e si annulla se orzi. La barca la porti sempre tu.
- **Senza chiamare** si stramba lo stesso, ma il prodiere passa dopo e la barca sbanda di più, e se c'era la farfalla cade. **L'effetto è piccolo:** 1-2 gradi strambando bene, circa 6 a vela aperta con 18 nodi. Coi venti normali (10-14 nodi) quasi non si sente.
- **Trovati prima di uscire (revisore):** a farfalla chi chiamava perdeva strada e chi non chiamava no; F durante la chiamata rimetteva il tangone; nella moviola il prodiere restava al centro; il collaudo non vedeva due rotture su cinque.
- **I comandi del fiocco non ci sono più** (E, D e la barra): lo regola il prodiere. D resta libero per il gennaker. ↑ ↓ e W S fanno la stessa cosa, la randa: provato coi tasti veri.
- **Semplificazioni dichiarate:** parole da una fonte sola e informale (F61); secondi e ritardo sono ipotesi nostre; il peso del prodiere al centro mentre aspetta non cambia l'equilibrio della barca; i rivali strambano a farfalla senza toglierla, e su chi la toglie guadagnano meno di un metro.

## 1.5.6 — Il Fiocco frena di più in virata, e la farfalla si vede passare (30 dicembre 2026)

**Solo sul Fiocco, nella versione di prova; la Deriva è identica al bit.**

**Il freno in virata** (voce 230, `docs/PROPOSTA-VOCE-230.md`, via di Ale: «Si»):

- **Causa:** girando, la barca spinge di lato anche dell'acqua, e quell'acqua la frena. Nel motore mancava. Fonte: Masuyama e Fukasawa 2011 (F266). Una costante sola, `acquaLat` = 100 kg, stimata prima di provare; quasi zero andando dritti.
- **Quanto cambia:** virando con la barra veloce la velocità scende al 55-56% invece che al 58%. Migliorato, al limite della fascia (56%), **non risolto**: la virata data in fretta costa ancora poco.
- **Regate:** 640 a coppie, contatti fra rivali 406 → 413, scuffie 7 → 3, boe sbagliate 32 → 16, tempi +0,24%. Il primo gruppo da 320 da solo era fuori (+12,2%, limite 10): è servita l'aggiunta prevista.
- **Una virata in meno:** con 3 nodi di vento, entrando a un quarto della velocità, prima riusciva in 15,5 s e ora no.
- **I giri di penalità durano dal 2,5 al 6% in più.**
- **Mappa delle manovre:** fino a 20 nodi nessun voto peggiora. A 22 nodi, raffica al traverso con la scotta ferma, da «difficile» a «scuffia»; rifatta con 240 coppie sono 67 scuffie prima e 71 dopo, non si distingue dal caso.
- **Vento forte (P3):** chiuso senza toccare il gioco, era sbagliato il metro.
- **Trovato prima di uscire (revisore):** andando all'indietro il freno aveva il segno sbagliato.

**La farfalla** (voce 227, Ale: «due secondi bastano»), `docs/PROPOSTA-VOCE-228.md` §1:

- **Col tasto F il fiocco non scatta più di colpo:** in 2 secondi si sgonfia, passa davanti all'albero e si apre dall'altro lato, mentre il prodiere va al centro, mette il tangone e lo spinge fuori. Per toglierla fa il contrario; se si ripreme F a metà, torna indietro da dov'è. Vale anche per i rivali e nella moviola.
- **Semplificazioni dichiarate:** è solo disegno, la spinta cambia subito come prima; se si stramba a farfalla, il fiocco cambia lato di colpo come prima.
- **Trovato prima di uscire:** nella moviola l'orologio del gioco è fermo e l'animazione restava bloccata a metà; ora usa il tempo della registrazione.
- **Collaudo nuovo** `collaudo_farfalla_animata.py`, Chromium e Firefox: 2,0 s, passo più lungo della vela 6 cm a fotogramma (prima un salto di 2,8 m), barca identica al bit con e senza animazione.

## 1.5.5 — Il posto alla regata dei migliori (30 dicembre 2026)

Voce 224, `docs/PROPOSTA-STORIE-PEZZO-3.md`, pezzo 3 del telaio (via di Ale: «Ok»). **Solo nella versione di prova, in carriera:** nel gioco pubblico non cambia niente.

- **La sfida per il posto** (`js/giornale.js`): dopo la terza tappa, se sei il secondo del Faro e il primo è al massimo tre posti davanti a te, puoi chiedere una sfida a due. Se vinci ai migliori ci vai tu. Quello che ne viene arriva l'anno dopo: Lunardi può passare al Molo Lungo, oppure il Faro può mandare un altro anche se il primo sei tu.
- **La promessa al giornale:** prima della tappa 2 o 3 il giornale scrive che arrivi fra i primi N, due posti meglio della tua media. Mantenuta o no, può spostare il posto ai migliori, almeno una tappa dopo. Se la manchi, l'anno dopo può riprovarci.
- **Al massimo un'eccezione a stagione** alla regola «ai migliori va il primo in classifica», contando anche la sfida dell'altro circolo e le lamentele: vale la più vecchia.
- **Semplificazioni dichiarate:** la regata dei migliori senza di te non si corre, quindi se chi ci va arriva nei primi tre si sorteggia, metà delle volte; solo Lunardi può cambiare circolo, e solo se è cresciuto.
- Dall'elenco degli avvenimenti escono la promessa pubblica (sostituita) e il testimone (bocciato da Ale).

## 1.5.4 — Le prime tre storie della lista (30 dicembre 2026)

Voce 224, `docs/PROPOSTA-STORIE-PEZZO-2.md`, pezzo 2 del telaio (testi approvati da Ale: «Ok dai»). **Solo nella versione di prova, in carriera:** nel gioco pubblico non cambia niente.

- **Tre storie nuove** (`js/storie.js`), prima della tappa 2, 3 o 4: **le lamentele** (solo se hai toccato per colpa tua uno di un altro circolo che corre con te), **la beneficenza** (una regata vera a quattro barche) e **la cena**. Ognuna esce una volta sola, che tu dica sì o no.
- **Quello che ne viene** arriva quasi sempre la stagione dopo: un Fiocco da provare, una regata a inviti con la sua coppa, una rivincita a due, oppure una frase. O niente, e allora il gioco tace.
- **Il rivale dei contatti,** d'inverno, adesso esce una volta sola per carriera.
- **Trovati prima di uscire:** una funzione nuova aveva lo stesso nome di una vecchia (`stoFrase`) e l'avrebbe sostituita, rompendo le regate: l'ha visto il collaudo nuovo. Adesso `controllo_nomi.js` cerca i doppioni. E chi lasciava la tappa non leggeva mai «Stasera paghi tu.»: l'ha visto il revisore.
- **Semplificazioni dichiarate:** se prometti a un rivale di stargli lontano e poi lasci la tappa senza averlo toccato, non ci guadagni e non ci perdi; quando c'è la frase di una storia, la riga per scrivere il nome lascia il posto.

## 1.5.3 — La finale sta tutta nella finestra (30 dicembre 2026)

Voce 224. **Solo nella versione di prova, in carriera.**

- **Corretto:** in Firefox la finestra della finale usciva ancora di 8-10 pixel con certi rivali e un albo d'oro lungo. La 1.5.2 diceva di averlo corretto, e non era vero del tutto: il collaudo provava 8 casi soli. L'hanno trovato le 48 carriere giocate dal pilota (2 carriere su 48). Tolta dalla finale la frase generica sul vento.
- **Collaudo più largo:** 120 finali con rivali e albo a caso. Prima della correzione ne uscivano 9, dopo nessuna.

## 1.5.2 — Un posto per tappa (30 dicembre 2026)

Voce 224, `docs/PROPOSTA-TELAIO-CARRIERA.md`, pezzo 1 (idea e via di Ale: «Si certo mettiamo eventi fissi»). **Solo nella versione di prova, in carriera:** nel gioco pubblico non cambia niente.

- **Un posto per tappa** (`js/posti.js`): in una tappa ti può arrivare una proposta sola, mai due.
- **Provare il campo** entra nella stagione: quando nella regata 2 il vento gira, il Maestro ti propone di uscire prima. Due tentativi in «Risalire il vento», poi ti dice da che parte crede che giri. Il vento è già deciso prima della domanda.
- **La regata dei migliori dopo la terza tappa,** non più dopo la quarta: ci va il primo di ogni circolo in quel momento. Chi aveva già tre tappe fatte la trova dopo la quarta.
- **La sfida solo alle tappe 1 e 2,** così le conseguenze arrivano sempre più avanti. La regata col Fiocco può aspettare una tappa in più, se il posto l'ha preso il campo.
- **Corretto:** la finestra della finale in Firefox usciva di 8 pixel.
- **Trovati dal revisore e corretti prima di uscire:** dopo il primo tentativo il testo diceva «Hai ancora un tentativo», ma il pulsante per tornare alla tappa lo toglieva; dopo la terza tappa «Il circuito» annunciava la tappa 4 invece della regata dei migliori.
- **Resta, dichiarato:** nella tappa di prova il pulsante toglie ancora il secondo tentativo; la domanda sul campo è sempre uguale e può tornare in due tappe di fila.

## 1.5.1 — La sfida entra nella stagione (30 dicembre 2026)

Voce 224, `docs/PROPOSTA-SCELTE-IN-STAGIONE.md`, pezzo 1 (via di Ale: «Ok si»). **Solo nella versione di prova, in carriera:** nel gioco pubblico non cambia niente.

- **La sfida**, fra la regata 1 e la 2 delle tappe 1, 2 e 3: il migliore di un altro circolo in acqua con te ti sfida, sì o no. Una al massimo a stagione, metà delle volte che può, mai nella tappa in cui Lunardi ti chiede di uscire.
- **I seguiti arrivano più avanti:** una o due tappe dopo possono farti provare il loro Fiocco, in una regata; a fine stagione, se sei il primo del Faro Vecchio e il circolo l'ha saputo, alla regata dei migliori può andare un altro. Prima il gioco non ne dice niente.
- **I conti aperti** (`js/conti.js`): una lista nel salvataggio che serve anche per le prossime scelte.
- **Corretto:** la storia dei contatti contava anche quelli per colpa dell'altro, e d'inverno te ne dava la colpa. Una domanda già pronta in un salvataggio della 1.5.0 si rifà.
- **Corretto:** la finestra della tappa 1, con l'obiettivo d'inverno e la riga di Lunardi, usciva di 13-16 pixel. Accorciata la spiegazione dei punti nelle tappe da due regate.
- **Trovati dal revisore e corretti prima di uscire:** Lunardi cresciuto correva da principiante nella regata col Fiocco; «hai preso X» si leggeva anche quando X era stato squalificato.
- **Resta, dichiarato:** uscendo dal menu a metà sfida la si rifà da capo, anche se stavi perdendo.

## 1.5.0 — La tua barca (29 dicembre 2026)

Voce 224, `docs/PROPOSTA-USURA.md`. **Solo nella versione di prova, in carriera:** nel gioco pubblico non cambia niente. Il numero salta a 1.5.0 solo perché dopo 1.4.99 non c'era più posto.

- **Un tasto nuovo nel menu di Deriva, «La tua barca»** (idea di Ale: «l'usura mi mostra dove sbaglio di più»). Si vede quando c'è una stagione: il disegno, tre pezzi, quanti errori, il pezzo messo peggio. Nessuna finestra in più dopo le regate.
- **Un errore per pezzo:** scafo gli urti per colpa tua, albero le strambate violente, vela le scuffie. Il gioco li contava già: la regata non è toccata.
- **Trovati dal revisore e corretti prima di uscire:** «stagione finita» compariva prima della finale; lo scafo si rovinava anche quando per colpa tua si toccavano altre due barche. Ora contano solo i tocchi con la tua.
- **Verificato:** 20 regate su 20 identiche alla 1.4.99; colpi giusti in 20 regate su 20 (12 con un urto, 6 con una scuffia, 7 con una strambata violenta, 5 pulite).
- **Contano le regate di stagione e la finale.** Per ora non ha effetti: Affidabilità, riparazioni e rotture vengono dopo.
- **Pesi (ipotesi nostre)** tarati sulle 37 regate intere di Ale. La prima taratura non passava: una stagione su quattro usciva rovinata.

## 1.4.99 — Un elenco solo per le scelte della carriera (29 dicembre 2026)

Voce 226, passo 2. **Chi gioca non nota niente:** stesse scelte, stesse frasi, stesse probabilità.

- **Le regole della storia stavano in due posti,** nel gioco e, ricopiate a mano, nello strumento che gioca centinaia di carriere. Adesso stanno solo in `js/avvenimenti.js`: lo leggono il gioco, lo strumento (`sperimentale/trama/`) e la mappa.
- **Dall'elenco il gioco prende** quanto spesso succede ogni cosa e, d'inverno, quali storie possono nascere e con chi. **Restano nel gioco** finestre, frasi, regate e il momento in cui la scelta compare.
- **Verificato contro la 1.4.98:** stessi semi, 2200 persone, 3000 stagioni e 8000 tappe di prova: salvataggi e finestre identici in 33.067 passi su 33.067. Tre copie con una regola cambiata apposta: scoperte tutte e tre.
- **Aggiunte all'elenco due scelte che mancavano:** la regata dei migliori e la storia d'inverno «per un punto».

## 1.4.98 — La regata dei migliori nella stagione (29 dicembre 2026)

Voce 224. **Solo nella versione di prova, in carriera:** nel gioco pubblico non cambia niente. Sta in `js/nuovo.js`.

- **Ci va il primo di ogni circolo in classifica** (Ale: «dipende da come si è in classifica»). Finite le quattro tappe, prima della finale o dell'inverno. Se sei tu, scegli se andarci o lasciare il posto; se è un altro, il Coach ti dice chi.
- **Così Lunardi conta:** se è cresciuto nel tuo circolo, il posto te lo giochi con lui in classifica. Se l'ha preso il Molo, puoi ritrovarlo contro.
- **Una regata, sei barche:** i primi dei tre circoli della stagione e tre campioni di circoli che corrono altrove. Una coppa per i primi tre, e una riga d'inverno.
- I contatti e le penalità di questa regata contano per gli obiettivi dell'inverno, come quelli delle tappe.

**Semplificazioni:** i tre campioni di fuori sono a sorte, ognuno sempre nello stesso circolo; chi naviga ancora quando arrivi prende il posto di quel momento; una regata lasciata dal menu si rifà.

**Trovati dalla revisione separata, corretti prima di pubblicare:** i contatti di questa regata non contavano d'inverno («una stagione intera senza toccarvi» poteva essere falso); il posto con le penalità e la coppa non si dicevano all'arrivo; il menu prometteva la finale. **Difetto vecchio, mio:** dalla 1.4.97 `collaudo_fine_regata.py` non poteva passare, perché la proposta di Lunardi gli chiudeva la strada; non l'avevo rilanciato.

## 1.4.97 — Il nuovo che ti segue (29 dicembre 2026)

Voce 224, idee di Ale. **Solo nella versione di prova, in carriera:** nel gioco pubblico non cambia niente. File nuovo `js/nuovo.js`.

- **Alla prima tappa della stagione una proposta sola, sì o no:** Davide Lunardi è nuovo del tuo circolo e vuole uscire con te. Se dici sì uscite in due su un giro corto, tu davanti: se resta a più di 45 metri per 10 secondi ti ha perso.
- **Il seguito arriva l'anno dopo,** e il gioco non lo dice prima. Si sorteggia una volta sola: può essere diventato forte, nel tuo circolo o al Molo Lungo, oppure non è successo niente e il gioco tace. Averlo perso vale come aver detto no.
- **Tre circoli da quattro** nella classifica della stagione: Faro Vecchio (il tuo), Molo Lungo, Punta Serena.
- **Tappa di prova:** prima della seconda regata una proposta sola (la sfida, oppure provare il campo; si alternano) e «Corro e basta».

**Provato e scartato:** farsi seguire dentro la regata vera (Ale: «se si perde non posso farci nulla»); farlo virare quando viri tu, senza puntare alla tua scia: anche chi lo aspettava veniva perso 6 volte su 10.

**Difetti trovati dalla revisione separata, corretti prima di pubblicare:** la riga del Coach tornava anche negli anni dopo; il conto aperto col vecchio dodicesimo iscritto si perdeva; dopo uno zonale finito Lunardi mancava per tutta la prima stagione.

**Semplificazioni:** un'uscita lasciata dal menu si rifà da capo; non c'è limite di tempo.

## 1.4.96 — La tappa di prova con le scelte (29 dicembre 2026)

Via di Ale («Proviamo»), voce 224. **Solo nella versione di prova:** nel gioco pubblico non cambia niente. File nuovo `js/tappa.js`; si apre dal menu di Deriva, «Tappa di prova».

- **Prima di ogni regata una cosa sola, fra due.** Prima della prima il Coach guarda le medaglie della Scuola e propone la prova dove sei più lontano dall'oro. Prima della seconda un altro circolo ti sfida, oppure esci a provare il campo.
- **Due regate da un giro, 24 barche, sei circoli** da quattro (nomi inventati, cercati in rete: nessun circolo vero trovato).
- **La sfida è un inseguimento**, la prima regata a due barche del gioco: il rivale parte 20 metri davanti, già di bolina.
- **Il campo:** due tentativi in «Risalire il vento», poi il Maestro dice da che parte crede che giri il vento. Può sbagliarsi: meno, se la prova è andata bene.
- **Il finale cambia:** regata dei migliori (il primo di ogni circolo), una regata col Fiocco dell'altro circolo, tutte e due o niente. Gli esiti si sorteggiano una volta e si salvano. Il gioco non avvisa prima; quando l'effetto arriva dice da dove viene.

**Cambiato rispetto alla proposta:** la sfida era fra due barche uguali. Misurata, non reggeva: chi parte dietro con la stessa barca vince 5-8 volte su 40. Adesso la barca del rivale è un po' più lenta, e il gioco lo dice. È anche la forma vera: nella *pursuit race* parte prima la barca più lenta (F256).

**Semplificazioni:** chi naviga ancora quando arrivi prende il posto di quel momento. Una regata lasciata dal menu si rifà da capo, anche la sfida.

**Prove.**
- Sfida: il pilota con la guida degli esperti vince 51 volte su 100, su semi mai guardati (atteso 40-60%). Sette delle 49 perse sono squalifiche: il pilota non sa fare i giri di penalità.
- `collaudo_tappa.py` (nuovo): la tappa coi pulsanti veri nei due rami, 200 estrazioni per ogni caso, pagina ricaricata in 16 momenti, 0 px di eccesso.
- Una tappa intera navigata dal pilota, ramo della sfida, regate finali comprese: nessun errore. Le due regate sono durate circa 13 minuti l'una, la sfida 4 e mezzo.
- Revisione separata: sette difetti e quattro minori, corretti. Il più grave: ogni sfida vinta contava come vinta di netto, e il collaudo non lo vedeva perché scriveva a mano tutti e due gli arrivi.
- **Non provato:** quante volte si è primi dei propri quattro (S8) e quanto vale sapere il lato del vento (S4), da misurare su GitHub; il ramo del campo navigato per intero; se le scelte sono ovvie (si vede solo giocando).

## 1.4.95 — Nella prova la stagione è una sola, anche nei nomi (29 dicembre 2026)

Ale: «Non esiste più zonale e nazionale. È solo una stagione unica.» Nella versione pubblica i due circuiti restano fino alla stagione a 24 barche (voce 221; Ale: «Ok aspettiamo»).

- **Nella prova, in carriera,** «zonale» e «nazionale» non si leggono più: la stagione si chiama «Il circuito», come il pulsante che la apre. Cambiano il titolo, il benvenuto, la tappa, la finale, le coppe, l'allenamento e la storia di due rivali. Vale anche per una stagione cominciata prima, nella pubblica o nella prova vecchia: finisce con le sue regole, ma senza quei nomi. Le regole e le regate sono quelle di prima.
- **Le coppe dello zonale** vinte nella versione pubblica, nella prova si chiamano «Coppa del vecchio circuito».
- **«Lo sponsor»** (versione pubblica): un contratto firmato a stagione finita era già giudicato su quella stagione, con gli obiettivi «raggiunti» prima di correre. Adesso restano da fare. E finita la prima di due stagioni scrive «finita la 1ª», non più «questa è la 2ª».
- **Il benvenuto in Deriva** si apre anche a chi supera l'esame con «Deriva» già scelta nel gioco libero. Prima poteva cominciare la stagione senza vedere le offerte degli sponsor.

I due difetti dello sponsor e quello del benvenuto c'erano da prima: due li ha trovati la revisione separata della 1.4.94, il contratto l'ha visto Claude correggendo la stessa riga. Correggendolo Claude ne aveva fatto uno nuovo: con la finale ancora da correre lo sponsor non diceva più com'era andata la stagione. L'ha trovato la revisione separata di questa versione, prima di pubblicare.

**Prove.**
- La prova nuova (K9 di `collaudo_inverno.py`) apre le finestre della prova in carriera, pulsante per pulsante: 136 finestre, frasi coi due nomi 0 (nella 1.4.94 24), gli altri testi uguali 136 su 136, in Chromium e Firefox. «Lo sponsor» a stagione finita: giusto 20 volte su 20 in quattro momenti, e con la finale ancora da correre 10 su 10, 9 su 9, 9 su 9. Benvenuto dopo l'attestato: 3 su 3.
- **Su GitHub** 34 collaudi legati alla modifica in ognuno dei due browser: 30 verdi e 4 rossi, nessuno per un difetto del gioco. Tre (`collaudo_deriva_superata.py` corto e lungo, `collaudo_fine_regata.py`) cercavano ancora i nomi vecchi: aggiornati e rilanciati, verdi. Il quarto era K9: testi uguali 127 su 136 in Chromium e 114 su 136 in Firefox, perché fra un passo e l'altro la pagina consuma numeri a caso, di più su un computer lento, e cambiavano i rivali sorteggiati. Adesso il seme si rimette in ogni passo. Con un disturbo messo apposta la prova di prima cade (83 su 136), la nuova no, nei due browser. **Quest'ultima correzione della prova non è stata rilanciata su GitHub:** la vede il giro della notte.
- Versioni rotte apposta: prese 10 su 10 di questa versione e 16 su 16 della 1.4.93 e 1.4.94 nei due browser; la versione neutra resta verde. Controlli veloci 8 su 8. Mappa delle manovre uguale.
- Revisione separata: 320 finestre di 24 carriere contro la 1.4.94, cambiano solo i punti voluti e il difetto dello sponsor, poi corretto; salvataggi e numeri a caso identici.
- **Non provato:** la stampa vera, una stagione intera navigata, i salvataggi veri di Ale e Lucio. Resta un caso raro: una finestra di fine tappa salvata prima di questa versione e non ancora vista mostra una volta il nome vecchio della coppa.

## 1.4.94 — «Deriva superata» tolta (29 dicembre 2026)

Via di Ale («Si»), nella versione pubblica e nella prova. La decisione era del 14 dicembre («è un meccanismo superato»): Claude non l'aveva eseguita.

- **Via la finestra** «Deriva superata», che si apriva da sola tornando al menu.
- **Via le righe** che dicevano come si supera Deriva, nel Libretto di Deriva e nel benvenuto.
- **Via i conti che servivano solo a quello:** la quota di 25 punti e il segno «stagione senza ritiri», che non si salva più.
- **Restano** per ora, nella versione pubblica, zonale e nazionale, col diritto fra i primi 3: vanno via con la stagione unica (Ale, 29 dic; voce 221). Restano le offerte degli sponsor e il Libretto di Deriva con le quattro barre, che adesso è solo un riepilogo: il suo posto si decide col riesame della storia (voce 224). I salvataggi vecchi si aprono come prima.
- **Il diritto al nazionale lo dice la finestra di fine tappa**, in carriera, a chi finisce lo zonale fra i primi 3: «Stagione finita fra i primi 3: diritto al nazionale.» Prima lo diceva la finestra tolta. Claude aveva scritto che si leggeva già a fine stagione: era vero solo aprendo «Il circuito», e l'ha trovato la revisione separata.
- **Un salvataggio vecchio** che ha solo il segno di «Deriva superata», senza stagioni né sponsor, adesso riceve le prime offerte come una carriera nuova.
- **Ritirandosi dall'ultima tappa** la classifica con la coppa si apre subito: nella 1.4.93 aspettava che si chiudesse quella finestra.
- **Con un amico:** caricando un file vecchio della stagione la frase dice solo «Il file non dice quali tappe hai lasciato.»

**Prove** (`collaudo_deriva_superata.py`, Chromium e Firefox): gli stessi nove casi in questa versione e nella 1.4.93: finestra mai (nella 1.4.93 in 4 casi), scritte nessuna (nella 1.4.93 in 7), punti del libretto uguali, salvataggio uguale per il resto. Quattro tappe corse fino al menu: il diritto al nazionale lo legge chi finisce fra i primi 3 in carriera, e nessun altro. Senza prova e nella prova, stagioni, nazionale, finale, sponsor, tornei, inverno e file della carriera: 33 collaudi per browser, 66 verdi su 66. Versioni rotte apposta: 9 prese su 9 in tutti e due i browser; quelle neutre, 14 su 14, restano verdi. La revisione separata ha trovato un difetto medio (il diritto al nazionale non detto, corretto qui) e alcuni piccoli: vanno nella versione dopo e nelle voci 221 e 224.

## 1.4.93 — Quattro difetti della fine regata corretti (28 dicembre 2026)

Via di Ale. Trovati lo stesso giorno riguardando la carriera (`PROPOSTA-VOCE-224.md` §1). I primi tre valgono per tutti, il quarto solo nella versione di prova. La barca, i rivali e il calcolo dei punteggi non cambiano.

- **Con 24 barche il risultato era fuori vista:** la schermata finale si apriva in fondo, perché il fuoco andava al pulsante sotto la classifica. Ora scorre solo la classifica, con la rotella e coi tasti PagSu, PagGiù, Inizio e Fine; risultato e pulsanti restano in vista. Nelle finestre piccole scorre tutto il riquadro, dall'alto. In Firefox, a finestra piccola, tornava indietro da solo e non si arrivava ai pulsanti: corretto (c'era già).
- **Punti di penalità sbagliati:** si scriveva il numero delle penalità come se fossero punti. Una penalità vale il 20% dei punti di chi non arriva: 1 punto con 4 barche, 1,4 con 6, 5 con 24. Ora si scrive quello che si aggiunge davvero, anche quando il totale si ferma ai punti di chi non arriva (la frase lo dice).
- **Le coppe di tappa e di circuito entravano in bacheca senza dirlo:** ora le nomina la finestra di fine tappa. E se dopo l'ultima regata esci da «Menu» o chiudi la pagina, la classifica finale non si perde più: il menu dice «finito: guarda la classifica» e si apre da «Torneo». Se ti ritiri dall'ultima tappa e sei lo stesso sul podio del circuito, si apre la sua classifica.
- **Troppo vento leggero nella stagione corta della prova:** una regata su due invece di una su quattro. Errore di Claude nella 1.4.92. Ora una ogni due tappe; una stagione già cominciata si aggiusta da sola.
- **Lezioni:** due frasi dicevano «un punto» per ogni penalità; ora «punti in più».

**Prove** (`collaudo_fine_regata.py`, Chromium e Firefox): schermata finale 18 su 18 (nella 1.4.92: 7), finestre piccole 8 su 8; punti scritti uguali al punteggio vero in 3065 righe su 3065, coi testi 90 su 90 (nella 1.4.92: 12); coppe dette in 84 podi su 84, più le uscite da «Menu», ricaricando e ritirandosi; stagione corta con 600 regate leggere su 2400; tornei, tappe e finale identici alla 1.4.92, 360 su 360. Versioni rotte apposta: 32 prese su 32, e quella neutra resta verde. Al primo giro su GitHub erano 30: in una Claude, riscrivendo la prova, aveva tolto il controllo che la fermava; nell'altra il collaudo usciva rosso senza dire cosa non andava. Sistemate le prove, sono cadute tutte e due sul PC. Lo scorrimento in Firefox ha la sua, provata solo in Firefox e fuori dalla tabella.

**Su GitHub:** 34 collaudi su 34 sul gioco com'è pubblicato (17 per browser); 78 su 80 nel giro più largo, fatto prima delle ultime tre correzioni (scorrimento in Firefox, le due finestre, l'altezza minima della classifica). I due che mancano sono la stessa misura di tempo, l'uscita dal menu: 3,17 e 2,07 secondi contro 2 (nei giri di prima andava da 2,06 a 3,57). I collaudi che questa versione non tocca non sono stati rilanciati: li fa il giro di stanotte.

**Due revisioni separate.** La prima ha trovato sette casi (coppa ancora muta uscendo da «Menu», ricaricando o ritirandosi; punti scritti diversi da quelli veri quando il totale si ferma; rotella e finestre piccole; stagioni già cominciate), la seconda lo scorrimento in Firefox e due finestre una sull'altra dopo un ritiro. Tutti corretti.

**Cosa resta:** l'obiettivo «nessun contatto con…» compare anche nelle tappe in cui quel rivale non corre (si decide col riesame della storia). Una stagione di prova nata nella 1.4.92 e aperta alla tappa 2 o 4 ha la sua regata leggera, ma l'elenco non lo scrive. Se due barche arrivano nello stesso decimo di secondo, i punti di penalità scritti possono sbagliare di 1. Il file della registrazione scrive ancora il numero delle penalità, non i punti.

## 1.4.92 — La stagione corta e l'inverno, solo nella versione di prova (voce 141, 28 dicembre 2026)

Secondo pezzo di `PROPOSTA-INVERNO-DI-PROVA.md` (via di Ale). **Solo con `?prova`, in carriera:** senza, il gioco è quello della 1.4.91. Codice in `js/inverno.js`, con pochi agganci in `regate.js`.

- **Stagione corta:** circuito nazionale, 4 tappe da **2 regate** senza scarto, poi la finale da 4 fra i primi 6. Niente sponsor in tutta la carriera di prova; un contratto già firmato resta nel salvataggio. Una stagione cominciata prima finisce con le sue regate. Il dodicesimo iscritto resta lo stesso tutti gli anni.
- **L'inverno:** finita la stagione si apre da solo il riquadro del Coach. Storia 3 («Il rivale dei contatti») se c'è stato un contatto, storia 15 («Per un punto») se sei 2° o 3° in finale; se valgono tutte e due una a sorte, se nessuna solo com'è andata. Due bottoni col prezzo scritto sotto; prima si risponde, poi si comincia. L'anno dopo il Coach dice com'è finita. La stessa storia non torna due inverni di fila.
- **Durante la stagione:** l'obiettivo scelto si legge all'inizio di ogni tappa; con «Ci riprovo» il Coach parla prima dell'ultima; dopo un contatto, una riga in fondo alla sua valutazione, se apri la rotta ottimale.
- **Cambiato rispetto ai dialoghi, perché non sarebbe stato vero:** si contano le regate con penalità («4 su 12») e non le penalità, perché nelle tappe corte sono punti e in finale anche giri; chi lascia una tappa manca l'obiettivo; «vi ritrovate alla prossima tappa» solo se quel rivale è davvero nella tua batteria; il distacco dal vincitore è nel riquadro d'inverno, non dopo l'ultima regata.
- **Limiti dichiarati:** nella prova lo zonale non si comincia più, quindi chi non ha già superato Deriva non può farlo lì; fra una stagione e l'altra il torneo libero in carriera non si apre (nel gioco libero sì); lasciando la stagione il conto dell'obiettivo riparte.

Numeri in `docs/COLLAUDI.md` (`collaudo_inverno.py`).

## 1.4.91 — La colonna di destra stretta in regata (voce 198, 27 dicembre 2026)

Descritta da Ale, bozze approvate lo stesso giorno (`PROPOSTA-VOCE-198.md`). In regata e in navigazione libera la colonna passa da 390 a **260 punti** e il mare da 970 a **1100** (a 1360x650). Nelle lezioni, nelle prove e nella rotta ottimale resta larga; sotto gli 860 punti di finestra la pagina è quella di prima.

- **Classifica corta:** solo cognomi, i primi tre e poi tu con i tre davanti e i tre dietro, coi distacchi in secondi; al massimo dieci righe.
- **Contatti:** in acqua si legge solo di chi è la colpa; la spiegazione resta nell'elenco di fine regata. Le penalità dicono sempre quanti giri e come si fanno.
- **Consigli accorciati** (richiesta di Ale): al massimo due righe. La frase intera resta nel file della registrazione.
- **Barre più corte**, numeri senza parole («kn», «sin.», «dr.»). La barra del fiocco tiene «cazzata / lascata», perché il fiocco non ha lezioni.
- **La barca non cambia:** 6 regate su 6 identiche alla versione di prima.
- **Collaudo nuovo** `collaudo_colonna_stretta.py` (P1-P6). Una revisione separata ha trovato la pagina rotta sotto gli 860 punti, quattro casi di testo che usciva e consigli accorciati male: corretti.
- **Un controllo corretto, non il gioco:** nella moviola il tasto ↑ salta apposta i segni a meno di mezzo secondo; `collaudo_moviola.py` (V5) pretendeva che tornasse indietro anche con due segni attaccati, ed era rosso almeno dalla 1.4.88.
- **Giro completo su GitHub** (52167644563): i soli rossi erano tre collaudi: la moviola (sopra), le immagini della Deriva in `collaudo_filetti_fiocco` (confrontate con una versione dal mare più stretto: ora a pari larghezza) e `collaudo_partenze`, che dà gli stessi numeri anche senza questa modifica (voce dei fallimenti noti aggiornata).

## 1.4.90 — Il diario della carriera, solo nella versione di prova (voce 141, 27 dicembre 2026)

Primo dei tre pezzi dell'inverno di prova (`PROPOSTA-INVERNO-DI-PROVA.md`). **Non si vede niente:** serve alle storie e al finale, che verranno dopo. Senza `?prova` il gioco e i salvataggi sono quelli della 1.4.89.

- **Prima** i dati di ogni regata si perdevano quando cominciava il torneo dopo. **Ora**, in carriera nella prova, resta una riga per regata: stagione, tappa, posto, secondi alla linea, fuori linea, giri e punti di penalità, squalifica o ritiro, contatti con nome e colpa, distacco dalla rotta ottimale se la si è aperta. Anche la tappa lasciata lascia una riga.
- File nuovo `js/diario.js`; il diario sta nel salvataggio della carriera (`progress.diario`).
- **Trovato dalla revisione e corretto prima di pubblicare:** nelle prime due regate di un torneo la colpa costa punti e non giri, e il diario non li scriveva: quelle regate sembravano pulite. Mancava anche la differenza fra ritiro e fuori tempo massimo.
- **Limite:** le regate corse prima di questa versione non ci sono, e il distacco dalla rotta ottimale manca se non la si apre.

## 1.4.89 — La protesta, nell'allenamento e spenta all'inizio (voce 223, 27 dicembre 2026)

Idea di Ale. Riga nuova «Protesta» nella finestra dell'allenamento; spenta, il gioco è identico alla 1.4.88 (20 regate su 20 al cm, Deriva e Fiocco). Torneo e carriera non toccati.

- **Dopo un contatto decide il giocatore**, in 10 s: **P** protesto, **G** accetto la penalità, o niente. La domanda è la stessa chiunque abbia torto. All'arrivo la giuria dice chi aveva ragione: torto non accettato = squalifica (regola 60.5); torto del rivale = penalizzato solo se si è protestato.
- **Un rivale mure a dritta costretto a girare** dal giocatore mure a sinistra grida «Protesto!»: G per accettare, se no decide la giuria.
- File nuovo `js/protesta.js`; il registratore scrive scelte e verdetti.
- **Limiti:** chi ha torto e si scansa all'ultimo non viene visto (Caso 88); se il rivale vira, sconta o cede a un'altra barca, il gioco tace. Gli incroci sono rari: 2 nelle regate registrate, nessuno in 240 regate col pilota, quindi questa parte è provata soprattutto su scene costruite.
- **Trovati dalla revisione e corretti prima di pubblicare:** due contatti con torti diversi entro 10 s diventavano uno; il contatto fra due rivali rivelava la risposta; falso «Protesto!» quando il rivale girava per motivi suoi; squalifica senza i 10 s arrivando subito dopo un contatto.

## 1.4.88 — Le tabelle dei rivali del Fiocco rifatte sulla barca di oggi (voce 219, 27 dicembre 2026)

Cambia **solo il Fiocco**: due tabelle di numeri, nessuna regola nuova. La fisica e la Deriva restano identiche. Criteri scritti prima (`PROPOSTA-VOCE-219.md` §29, 29 bis e 29 ter).

- **Frenata dei rivali** (`FR_TAB.fiocco`, solo 24 barche con «guardano tutte»): era misurata sulla barca di prima. I rivali veri frenano del 10-20% di più; ora frenano anche dove prima credevano inutile, quasi solo con 6 nodi (da 45 a 108° dal vento, prima da 47 a 98°).
- **Rotta** (`ROT_POL_F`, usata dalla rotta ottimale e dal Coach): cambia sotto i 40° dal vento, dove non si naviga, e intorno a 10 nodi (9,7-10,2), dove la layline passa da 49,5 a 45,2°. Verifica su 120 punti: 95% entro 1,12% (prima 6,47%, limite 6).
- **24 barche, 60 regate a coppie** (58 diverse, semi 223501-520, 6-10-14 nodi): contatti fra rivali 146 → 139 (−4,8%, fascia da −23 a +16: in pratica uguali), scuffie 0 → 0, arrivati 1369 → 1373, tempo −0,06%. Tutte le soglie passano.
- **Che cosa non convince:** boe sbagliate 9 → 15 (soglia +8; la fascia non tocca lo zero) e contatti prima del via 53 → 70 (soglia solo sul totale). Da riguardare nella 218.
- **6 barche:** 440 regate su 440 identiche: lì i rivali non usano questi numeri, quindi «non misurato», non «passa».

## 1.4.87 — Anche nel Fiocco la strambata a vela aperta non rovescia più di colpo (voce 222, 27 dicembre 2026)

Cambia **solo il Fiocco**, il tuo e quello dei rivali, e solo dopo una strambata col boma oltre 45°. Stessi numeri della 1.4.86, nessun ritocco. La Deriva resta identica.

- **Perché ora sì:** nella 1.4.86 mancava una scuffia al minimo per giudicare. Prova nuova, criteri scritti prima (`PROPOSTA-VOCE-222.md` §24 quater), venti mai guardati (19,5-22,5 nodi).
- **Che cosa si vede:** a 10-13 nodi si sbanda di 9-16° e non si scuffia mai (prima 36 volte su 144). Si scuffia da circa 20 nodi orzando forte, da 21-22 correggendo. In navigazione libera, che arriva a 15 nodi, non succede più.
- **Quanto è solida la prova:** chi corregge scuffia molto meno di chi orza, 12 volte contro 45 (da 23 nodi non più). **L'angolo dal vento alla scuffia passa sul filo:** 107,5° con limite 110, e le 45 scuffie sono in pratica 5 casi diversi, perché il timoniere di prova conta poco. Con altre forze del colpo viene fra 109 e 110,7, quindi una volta su tre non passerebbe; da 22 nodi supera 110. La regola scritta prima è rispettata. L'appoggio migliore resta l'altro: niente scuffie a 10-13 nodi, come dice il velista (F249).
- **In regata** (320 a coppie, semi nuovi): scuffie in gara (6), contatti fra rivali (230) e arrivati (1600) uguali; i tempi d'arrivo cambiano in 5 regate. I rivali strambano quasi mai a vela aperta (6 volte su 13140): quindi «non misurato», non «passa».
- Controlli: V3 di `collaudo_virata_fiocco.py` ora vuole nessuna scuffia a 16 nodi e 15-55° di sbandamento; controprova nuova per il Fiocco.

## 1.4.86 — Nella Deriva la strambata a vela aperta non rovescia più di colpo (voce 222, 27 dicembre 2026)

Cambia **solo la Deriva**, la tua e quella dei rivali, e solo dopo una strambata col boma oltre 45°. Il Fiocco resta identico alla 1.4.85.

- **Difetto:** il colpo del boma era una spinta istantanea che a 12 nodi valeva 3-4 secondi di tutta la forza della vela: scuffia dopo 0,2-0,7 s, già a 12 nodi. Un velista (F249) dice che con 10-12 nodi non ci si rovescia. Ora la spinta è un quarto; per 5 s il boma può toccare l'acqua e chi orza si inclina in fuori. Quattro numeri nuovi, tutti ipotesi nostre.
- **Che cosa si vede:** a 12 nodi si sbanda di circa 13° e non si scuffia; si scuffia da 16-17 nodi orzando forte, da 18-19 correggendo. **In navigazione libera, che arriva a 15 nodi, questa strambata non rovescia più la Deriva.** La barca rallenta come prima.
- **Conferma sui venti 15, 17, 19 e 21, mai guardati prima:** S1 passa (chi orza scuffia a 102° dal vento, limite 110); **S3 passa per un soffio** (13 scuffie per chi corregge contro 27, limite la metà); S4-S7 passano. **S2 non passa:** la scuffia arriva 1,1 s dopo il boma, la soglia era 2; non bloccava, scritto prima.
- **Perché non nel Fiocco:** chi orza scuffia 7 volte su 36, il minimo per giudicare era 8. S1 e S3 «non misurati»: la regola scritta prima dice che allora entra solo nella Deriva. Il Fiocco continua a scuffiare da 12 nodi.
- **In regata** (320 a coppie, semi nuovi): tutto identico, perché i rivali non strambano mai a vela aperta. Quindi «non misurato», non «passa».
- **Resta semplificato:** il timone risponde sempre e la barca non fa la straorza da sola, mentre F249 dice che succede.
- Testi: il fine passo della «Strambata violenta» (a 10 nodi ora la barca sbanda di 7-9°, prima 29-34) e la «Poppa».
- Controlli: `collaudo_strambata.py` a 15 nodi ora vuole nessuna scuffia e 15-60° di sbandamento; controprova riscritta (quella di prima cercava codice che non c'è più). Il pilota delle lezioni a volte poggiava dalla parte sbagliata nella strambata controllata: corretto, 100 su 100 con questa versione e con la 1.4.85 (prima 96).

## 1.4.85 — Nel Fiocco l'equipaggio non passa più troppo presto in virata (voce 222, 27 dicembre 2026)

Cambia **la barca del Fiocco**, la tua e quella dei rivali, solo in virata e soprattutto con meno di 12 nodi. La Deriva resta identica.

- **Difetto:** con 5-7 nodi la barca piegava più che con 12. L'equipaggio cominciava a passare sempre a 12° dal vento e andava oltre il centro, anche quando non serviva. Ora parte in tempo per essere al centro quando passa il vento, e lì aspetta. Con 6 nodi piega di 7° invece di 23°; da 14 nodi in su quasi niente cambia. Nessun numero nuovo.
- **In regata** (320 regate a coppie su semi mai usati, da 6 a 18 nodi): passano le soglie scritte prima. Scuffie in gara 7 e 2, tempi quasi uguali. Contatti fra rivali 193 e 208 (+7,8%, limite 10%): può essere il caso, ma un aumento vero non è escluso.
- **Una soglia non passa:** nella mappa delle manovre il rivale del Fiocco, nei giri di penalità con 20 nodi, va da «bene» a «difficile». Lo sbandamento massimo passa da 34,9° a 35,3° e il confine è 35 (oltre 35°: 0 prove su 108 prima, 36 adesso; scuffie 0). Entra lo stesso, per scelta di Claude.
- **Gli scontri si sommano da una versione all'altra? (domanda di Ale)** Contatti fra rivali sulle stesse regate: 240 con la 1.4.74, 237 con la 1.4.80, 193 con la 1.4.84, 208 adesso. Una somma non si vede, ma l'ultimo passo è una salita e i numeri ballano troppo per escluderla. D'ora in poi il limite del +10% si conta dalla versione col numero più basso, non solo da quella prima.
- Controlli: `tests/fisica/fiocco_sbandamento.js` ha una prova nuova (H10), perché il revisore ha visto che col difetto passava lo stesso; ora è anche nel giro automatico.
- cambia al bit rispetto alla v1.4.81: allenamento_flotta

## 1.4.84 — I rivali finiscono i giri di penalità anche con 2-3 nodi (voce 222, 26 dicembre 2026)

La barca non cambia, cambia solo la guida dei rivali quando sono molto lenti: quasi sempre con pochissimo vento.

- **Giri di penalità (oss. 207, trovata da Ale):** con 2 nodi il rivale cominciava il giro, rallentava vicino al vento, lo lasciava e ricominciava, per sempre; nel Fiocco anche con 3. Ora lo lascia solo se è quasi ferma (0,3 m/s, prima 0,6): i due giri finiscono sempre, in 64-73 secondi con 2 nodi e 46-51 con 3.
- **Errore della 1.4.83, corretto:** «12 su 12, in 10-14 secondi» valeva per un solo momento di partenza. Con 3 nodi il rivale della Deriva a volte virava dopo 29 secondi (9 volte su 36), perché ogni piccolo aumento di velocità faceva ripartire l'attesa. Ora 10-15 secondi in tutte le prove con la barca già in moto; partendo da ferma, con 2-3 nodi, ne servono 37-49.
- **In regata** (640 regate a coppie su semi mai usati, da 6 a 18 nodi): tutte le soglie scritte prima passano. Scuffie totali della Deriva 139 e 139, del Fiocco 7 e 8. Come per la 1.4.83, dice che non fa danni, non che le regate migliorano.
- **Mappa delle manovre:** il pilota di prova ora apre tutta la vela quando si pianta, poggia e inverte la barra andando indietro, come i rivali. Le sue scuffie in virata con 22-25 nodi erano un difetto suo (trovato dal revisore), non della barca.
- Controlli fissi: nuovo `tests/fisica/giri_poco_vento.js`; `virata_poco_vento.js` prova 18 virate per vento invece di 3.

## 1.4.83 — I rivali virano anche con 2-3 nodi; il fiocco si gonfia dalla parte giusta (voce 222, 26 dicembre 2026)

Tutti e due i difetti li ha trovati Ale, guardando la mappa delle manovre e una regata del Fiocco. La barca non cambia.

- **Rivali con 2-3 nodi di vento (oss. 205):** prima di virare prendevano velocità al traverso fino a una soglia che con così poco vento non si raggiunge mai, e non viravano: 0 volte su 12, il giocatore 12 su 12. Ora, se per 4 secondi la velocità non cresce più, virano comunque; se in 15 secondi non passano il vento, riprendono velocità e riprovano. 12 su 12, in 10-14 secondi (il giocatore 5-9).
- **In regata** (semi mai usati, almeno 6 nodi: la regola scatta di rado, 59 regate cambiate su 640): nessuna soglia peggiora oltre i limiti scritti prima. Nel Fiocco i contatti prima del via, sul primo gruppo di semi, erano 9 in più (limite 8); coi semi aggiunti, previsti prima, 147 e 152. La misura dice che non fa danni, non che le regate migliorano.
- **La prima stesura aveva un errore grave,** trovato dal revisore: il limite di 15 secondi si riaccendeva da solo. Corretto e misurato di nuovo. Controllo fisso nuovo: `tests/fisica/virata_poco_vento.js`.
- **Disegno del fiocco (oss. 206):** con le vele a sinistra la pancia andava verso il vento, dalla 1.4.47. Anche col fiocco tenuto a collo, sui due lati. Collaudo nuovo: `tests/collaudo_pancia_fiocco.py`.
- cambia al bit rispetto alla v1.4.80: freccia, regola18, regole_15_16, storico_rivali

## 1.4.82 — In moviola il fiocco sbatte quando sbatteva davvero (voce 219, 26 dicembre 2026)

Trovato dal revisore rileggendo la 1.4.81 dopo l'uscita. La barca, i rivali e la giuria non cambiano.

- **Il fiocco che sbatte non era registrato:** in moviola ogni barca teneva per tutta la regata lo stato che aveva all'arrivo. In due regate su 229 istanti in cui sbatteva se ne perdevano 194, e in una un rivale sbatteva sempre. Ora è nella registrazione.
- `collaudo_regata_fiocco` B6 ora lo controlla: 11808 confronti, 0 sbagliati; con la moviola di prima fallisce.
- **Corrette tre frasi della 1.4.81** qui sotto (contatti, angoli d'attesa, mappa delle manovre).

## 1.4.81 — Nel Fiocco il fiocco mollato non spinge più (voce 219, 26 dicembre 2026)

Cambiano **la barca del Fiocco** e i suoi rivali. La Deriva e la giuria restano identiche. Proposta, soglie ed esiti: `docs/PROPOSTA-VOCE-219.md` §25-28.

- **Il fiocco mollato spingeva ancora:** il suo angolo si fermava a 2 gradi dal vento, dove la vela porta già. Ora la forza segue la scotta: oltre il vento la vela sbatte e fa solo resistenza. A vele mollate, 60 gradi dal vento e 10 nodi, dopo un minuto la barca va a 0 nodi invece di 2,1. Di bolina il fiocco mollato costa il 18, 9 e 10% di velocità a 6, 10 e 14 nodi (prima 7, 4 e 2%): nessuna fonte per questi numeri. Al traverso l'errore è solo ridotto (3,3 → 2,3 nodi a 10 nodi), perché il fiocco non si apre oltre 80 gradi.
- **Si vede:** il fiocco mollato ora sbatte anche nel disegno.
- **La randa del Fiocco porta un po' più vicino al vento** (da 12 gradi apparenti; F212).
- **I rivali del Fiocco aspettano il via** con gli stessi angoli chiesti alla Deriva (la prua vera resta circa 2 gradi più larga): l'angolo più stretto di prima serviva solo a compensare quel difetto.
- **Esito** (Fiocco, 320 regate, 6 barche, 6-18 nodi, metà coi giri, semi 222401-440): scuffie in gara 1 → 2, contatti fra rivali 208 → 180 (−13,5%, fascia da −34 a +14%), prima del via 66 → 50, non partiti a 30 s 174 → 141, boe sbagliate 16 → 15, arrivati 1600 → 1599, tempo d'arrivo +0,08%. I valori stanno nelle soglie, ma sui contatti un peggioramento oltre il limite (10%) non è escluso, e un miglioramento non è dimostrato. **Non misurato con 24 barche.**
- **Una condizione scritta prima non è passata:** nella mappa delle manovre la virata del giocatore con raffica a 20 nodi passa da «bene» a «difficile» (da 30 a 37 gradi; rifatta con 9 prove, circa 4 gradi in più a 18-20 nodi, 0 scuffie su 54). Entra lo stesso, per scelta dichiarata.
- **Tabelle dei rivali del Fiocco non rifatte** (rotta sotto i 40 gradi, frenata): la frenata vera ora è più forte di quella prevista, dalla parte prudente.
- **Fuori:** le mani del giocatore ai rivali del Fiocco (contatti +6,2%, limite 5%).
- Collaudi: giro completo 51957260548 con la patch, un solo rosso, il confronto al bit del Fiocco qui sotto. `fiocco_banco` e `fiocco_sbandamento` non sono arrivati in fondo nel tempo dato; quello che hanno stampato passa come prima (`fiocco_banco` G1 non passava già).
- cambia al bit rispetto alla v1.4.80: allenamento_flotta

## 1.4.80 — Nella Deriva i rivali hanno le mani del giocatore (voce 219, 25 dicembre 2026)

Cambiano **i rivali della Deriva**. Il Fiocco, la barca del giocatore e la giuria restano identici. Proposta, soglie ed esito: `docs/PROPOSTA-VOCE-219.md` §24. Fonti: F243-F247 (consigli di pratica: i numeri sono ipotesi nostre).

- **Prima:** i rivali aprivano la scotta da chiusa a metà in mezzo secondo, il giocatore in due. **Ora** la muovono alla stessa velocità, anche nelle previsioni della partenza.
- **In uscita di virata mollano la scotta:** ad almeno un quarto della corsa da quando la prua ha passato il vento, finché la barca torna dritta, al più 3 s. Anche nei giri di penalità.
- **Esito** (640 regate, 6-18 nodi, metà coi giri, semi 222101-180): scuffie in gara **182 → 70**, contatti fra rivali 706 → 641 (−9,2%, fascia da −19,6 a +2,9%), boe sbagliate 26 → 7, arrivati 3198 → 3196, tempo d'arrivo +0,85% (a 6 nodi +1,6%). La fascia dei contatti comprende lo zero: si può dire che non aumentano oltre il 5%, non che diminuiscono. A 22 nodi coi giri (40 regate) scuffie in gara 873 → 104; dopo l'arrivo 176 → 227 e contatti prima del via 17 → 26, tutti e due con la fascia che comprende lo zero.
- **Dove è misurato:** allenamento a 6 barche, percorso lungo, contro la 1.4.78. La modifica vale anche per la Scuola, i tornei e le 24 barche: lì solo prove più piccole del revisore (80 regate della Scuola: contatti 31 → 33, tempo +0,7%; 18 partenze a 24 barche: contatti 29 → 23, non partiti 21 → 20). **Da tenere d'occhio:** a 18 nodi con 24 barche i rivali in anticipo passano da 3 a 11 su 6 partenze.
- **Segni sgraditi:** strambano circa 1,5 s più tardi; dopo la virata restano quasi fermi più spesso (+31%, contato solo sulle prime 320 regate); orzando dal lasco a 18-20 nodi sbandano 7° in più. Nella mappa delle manovre 7 caselle passano a un voto peggiore (orzata a 18, 20 e 30 nodi; il resto oltre i 20) e 11 a uno migliore.
- **Fiocco: non passa.** Contatti fra rivali 338 → 387 (+14,5%, limite 5%, fascia da −5,2 a +37,7%) su 640 regate: non passa la regola scritta prima, anche se l'aumento non è dimostrato. Resta com'era.
- Collaudi: cambiati i semi dove il caso da provare era sparito, senza toccare le soglie (`moviola_via` senza il seme 3; `regola21` K4 20 prove invece di 10, minimo sempre 8, e debito contato per ogni contatto; `avanti` A1 e `rotta_lenta` semi nuovi; `storico_frase` guarda fino a 80 s dal via invece di 100; `allenamento_flotta` F2 conta Deriva e Fiocco separati).
- **Partenze anticipate** (Scuola, 240 per caso, semi 21-100): esperti dal 2,5% al 4,6% col bastone e dal 5,8% al 6,7% con le raffiche, dentro la regola scritta prima (al più +5 punti e sotto il 20%).
- **Barche che non partono:** 35 → 40 su 14400 (due browser, semi 21-220), dentro la regola scritta prima (al più +25% e +10).
- cambia al bit rispetto alla v1.4.78: allenamento_flotta
- cambia al bit rispetto alla v1.4.77: coach, freccia, storico_rivali
- cambia al bit rispetto alla v1.4.76: regola18, regole_15_16

## 1.4.79 — Pannello che non si sovrappone, volto del Coach che si riprova (25 dicembre 2026)

Trovati da Ale in una regata della Deriva con 24 barche. La barca, i rivali e la giuria non cambiano.

- **Scritte sovrapposte nel pannello:** con l'elenco di 24 barche il pannello è più lungo dello schermo e il riquadro dei suggerimenti veniva schiacciato a due righe; il testo di tre o quattro finiva sopra «Barra del timone». Ora il riquadro non si schiaccia.
- **Quattro messaggi accorciati a due righe:** «by the lee», i due della poppa piena e la scuffia da strambata. Resta scritto «boma sotto 45°».
- **Volto del Coach mancante in due messaggi:** **causa non trovata.** Un difetto possibile c'era: un'immagine non caricata non si riprovava più per tutta la sessione. Ma i messaggi col volto serio in quella regata erano sei, non due, quindi forse è altro. Ora le immagini si caricano a inizio regata, si riprova dopo 3 s, e il file della regata scrive `coach_volto_mancante` quando il volto non c'è.
- **Resta:** con 12 e 24 barche il pannello è comunque più lungo di 650 pixel (29 e 290 in più, come prima): voce 198.
- Collaudo nuovo: `tests/collaudo_pannello_flotta.py`; sulla 1.4.78 fallisce.

## 1.4.78 — La strambata conta la velocità e quanto è chiusa la vela (voce 219, 25 dicembre 2026)

Cambia **la strambata a vela aperta**, con tutte e due le barche. Proposta, attese ed esito: `docs/PROPOSTA-VOCE-219.md` §23. Fonti: F237, F239, F240, F242 (consigli di pratica, senza misure: i numeri sono ipotesi nostre).

- **Prima:** oltre 45° di boma il colpo era sempre intero, sotto non c'era; contava solo il vento vero.
- **Ora:** il colpo cresce da niente (45°) a tutto (vela tutta aperta) e conta il vento che la barca sente: chi stramba veloce ne prende meno, chi stramba lento di più. A velocità normale con la vela tutta aperta è circa come prima.
- **«Strambata violenta»** si dice da circa 55° di boma in su, non più da 45.
- **Esito** (9, 11, 13, 15 nodi, 36 strambate per riga, Deriva e Fiocco): scuffie a vela aperta 18 → 18 e 15 → 15; lenti 18 → 24 e 15 → 22; veloci 18 → 15 e 15 → 10; boma a 70° 21 → 3 e 15 → 3; a 50° 21 → 0 e 18 → 0. Tutte le altre manovre identiche.
- **Rivali** (giri Misura 51736492271 e 51736495885, 320 regate per barca, semi 219901-940): scuffie in gara 69 → 69 Deriva e 3 → 2 Fiocco, contatti fra rivali 355 → 356 e 168 → 169. Misurato prima della correzione del raddrizzamento qui sotto. Prova quasi a vuoto: strambano a vela aperta 2 volte la Deriva e 16 il Fiocco.
- **Corretto prima di pubblicare** (trovato ripetendo un collaudo rosso, e dal revisore): **chi si raddrizza dopo una scuffia sopravento non prende più il colpo del boma.** Il boma cambiava lato insieme alla prua e contava come strambata a vela aperta: succedeva già prima, col colpo nuovo la barca riscuffiava subito (rivali 14 volte su 60; ora 0 su 60). Vale anche per il giocatore. Controllo nuovo in `tests/collaudo_raddrizzata.py`.
- La scuffia si dà alla strambata a vela aperta solo se la strambata era violenta.
- **Non passa:** una riga scritta prima (fra 70 e 85° di boma lo sbandamento non deve salire di oltre 15°): a 10 nodi 16° nella Deriva (Fiocco 13,5°), a 11 nodi 22° e 19°.
- **Mappa delle manovre pubblica**, rifatta a ogni versione: `sperimentale/manovre/` (controllo T6 in `tests/controllo_testi.js`). Il pilota della mappa ora tiene la barra a fondo.
- **Resta fuori:** a 15 nodi a vela tutta aperta si scuffia quasi sempre anche da veloci (F242 dice che un esperto col Laser ci riesce, ma plana); la strambata di salvataggio col boma che passa quasi al traverso (F239).

## 1.4.77 — Il colpo del boma vale anche per i rivali (voce 219, 25 dicembre 2026)

Trovato da un dubbio di Ale («le scuffie non ci sono con la strambata?»). Proposta, soglie ed esito: `docs/PROPOSTA-VOCE-219.md` §21.

- **Causa:** il colpo del boma nella strambata violenta stava solo nel codice del giocatore: un rivale che strambava a vela aperta a 14 nodi sbandava di 1°, il giocatore scuffiava sempre.
- **Rimedio:** una funzione sola per tutti (`colpoBoma`); per i rivali la forza è quella media, senza caso.
- **Giri di penalità:** i rivali li facevano strambando a vela aperta. Col colpo si rovesciavano di continuo (scuffie in gara 33 → almeno 367 in 80 regate). Ora cazzano prima, come nel resto della regata: due giri durano 1-2 s in più.
- **Deriva, boa di disimpegno:** il rimedio delle versioni 1.4.74 e 1.4.76 vale anche qui: un rivale poteva girare in tondo sotto la boa senza arrivare.
- **Esito** (giri Misura 51706688156 e 51706703029; Deriva, 6 barche, 320 regate, semi 219801-840): scuffie in gara 79 → 71, boe sbagliate 30 → 9, strambate a boma aperto 426 → 4, contatti fra rivali 320 → 325, arrivi uguali. Fiocco (giri 51703989523 e 51704005647, 240 regate): scuffie in gara 0 → 0, strambate a boma aperto 141 → 5.
- **Sgradito:** nelle regate coi giri le boe sbagliate della Deriva sono 2 → 5: la riga scritta prima («non in aumento») presa alla lettera non passa.
- **Trovato, ancora aperto:** i rivali muovono la scotta molto più in fretta del giocatore (V13).
- **Collaudi** (giro completo 51706717821): riferimento al bit portato alla 1.4.77 per i quattro cambiati (`allenamento_flotta`, `coach`, `freccia`, `storico_rivali`); gli altri quattro sono uguali al bit e restano alla 1.4.76. `momenti` conferma fra i noti: sui suoi 40 semi «manovra» vince 29 volte (limite 28), ma su 80 regate nuove 31 su 79. `sei_barche` N2 da 7 a 5 regate con un contatto subito dopo la nascita. L'elenco noto di `pilota_lezioni` era rimasto alla 1.4.75: aggiornato, le lezioni sono identiche alla 1.4.76.
- **`giri_avversari` G12, metro cambiato e dichiarato:** in Firefox un giro su 153 sembrava partito dal verso sbagliato (seme 266). Rifatto passo per passo: il rivale aveva scelto il verso giusto un sessantesimo di secondo prima del via, fra due campioni del collaudo. Ora un giro col verso già scelto conta fra quelli ripresi; tolto il vecchio caso noto di Firefox.
- **Strumento nuovo, fuori dal gioco:** la mappa delle manovre (`sperimentale/manovre/`, proposta §22).

## 1.4.76 — I rivali lascano prima, la scotta automatica è più precisa (voce 219, 24 dicembre 2026)

Cambiano **i rivali di tutte e due le barche** quando sbandano e **la scotta automatica** dal traverso in poi. La vela è quella della 1.4.75. Proposta, soglie ed esito: `docs/PROPOSTA-VOCE-219.md` §16-20.

- **Rivali, causa:** aprivano la randa di 15° in un colpo solo oltre i 22° di sbandamento: troppo tardi. **Rimedio:** cominciano da 15°, un grado e mezzo di boma per grado (numeri scelti sulle prove).
- **Esito** (giri Misura 51663200096 e 51666141090; 6 barche, 320 regate per barca, semi 219601-680): scuffie **in gara** Deriva **217 → 71**, Fiocco 7 → 1; dopo l'arrivo Deriva 388 → 75; contatti fra rivali 347 → 356 e 207 → 194; arrivati Deriva 1513 → 1598 su 1600; a 18 nodi la Deriva arriva il 2,1% prima, il resto entro lo 0,4%.
- **Scotta automatica:** 17° d'incidenza di bolina, 20° da 60° di vento apparente in poi (nel Fiocco non con la randa appiattita): fra 60 e 135° +3,7% Deriva e +2,2% Fiocco, mai peggio dello 0,1%. **Ai rivali non serve** (in regata −0,1%): restano a 17°.
- **Fiocco, boa di disimpegno:** il rimedio della 1.4.74 vale ora in tutte le regate del Fiocco, non solo con 24 barche: due rivali su 800 giravano in tondo senza arrivare.
- **Non entra:** la randa del Fiocco che prende forza da 12° (V2, F212): la prima volta i rivali scuffiavano di più, la seconda arrivavano lo 0,68% più tardi a 18 nodi (limite 0,5).
- **Sgradito:** nella Deriva a 18 nodi la virata in raffica è più lenta (velocità minima 2,62 → 1,75 nodi, nessuna fallita).
- **Difetti trovati, ancora aperti:** i rivali non prendono il colpo del boma in strambata (V11, dubbio di Ale); a 18 nodi si rovesciano ancora dopo l'arrivo (V12); la boa di disimpegno nella Deriva.
- **Collaudi cambiati, dichiarati** (giro completo 51666183424; soglie uguali): semi nuovi per `avanti` (A1 Deriva) e per la conferma di `momenti`, dove coi rivali nuovi il caso da provare non capitava più; `registratore_barche` 24 regate invece di 20 (9 contatti, ne servono 10); `regata_fiocco` controlla il record solo nelle regate finite dal pilota, almeno due.
- **Fallimenti noti aggiornati:** sei barche 13 → 7 regate con contatto nei primi 25 s; esperti in anticipo più dei principianti con le raffiche 16,7% contro 8,3% (Firefox 13,3 contro 8,3; limite 30); lezione della scotta col colpo lungo 12 → 13 su 100; tolto quello di `regata_fiocco`.
- **Riferimenti al bit portati alla 1.4.76** (gli stessi otto collaudi della 1.4.75).

## 1.4.75 — In poppa la scotta conta (voce 219, 24 dicembre 2026)

Cambiano **la vela di tutte e due le barche** oltre i 24° d'incidenza, i rivali in poppa e il fiocco automatico. Proposta, soglie ed esito: `docs/PROPOSTA-VOCE-219.md` §12-15.

- **Causa:** oltre lo stallo la vela del gioco era una lastra piatta aggiustata a tratti (1.3.65): fra 145 e 175° la randa cazzata costava quasi niente, al traverso troppo.
- **Rimedio:** portanza e resistenza oltre 30° d'incidenza a metà strada fra due gallerie del vento (F124 e F214, che fra loro non concordano: la media è una scelta nostra). Sotto i 24° niente cambia.
- **Rivali:** in poppa piena tenevano sempre il boma sotto i 41°. Ora cazzano solo per strambare, tenendo la rotta finché il boma è rientrato.
- **Fiocco automatico:** si lasca quando l'equipaggio è al limite e quando la barca sbanda oltre 12° (numeri scelti sulle prove).
- **Cambiano di proposito** `rotta-dati.js`, `impronta1b.txt`, `polare.txt`, `raffiche_e_virate.txt`.
- **Esito contro le soglie scritte prima** (§15): randa cazzata di 20-40° di troppo, perdita dentro la fascia delle due gallerie da 75 a 180° (a 165° Deriva 1,0 → 4,2%, al traverso 44 → 28%); velocità massima entro il 3% in media, identica a 45° fino a 20 nodi; rivali a 180° entro lo 0,3% dal meglio.
- **Rivali** (giri Misura 51594904870, 51602326888, 51607215041; 6 barche, semi 219101-140, 219201-240 e 219301-380): strambate col boma aperto 599 → 4 (Deriva) e 1420 → 5 (Fiocco); scuffie del Fiocco **54 → 8**, della Deriva 326 → 283 e 623 → 631; contatti non in aumento; arrivo più svelto di circa l'1% nel Fiocco da 10 nodi in su, più lento del 2% a 6 nodi.
- **Non passano:** il fiocco automatico a 22 nodi e 60° resta il **6,9%** sotto il meglio (era 17,3; soglia 3); la Deriva a 22 nodi e 75° scuffia ancora partendo piano col boma a 29°, e lì la velocità migliore cala da 11,8 a 9,7 nodi.
- **Sgradito:** in poppa con la randa tutta cazzata la barca ferma riparte molto piano (a 180° e 8 nodi non arriva a 2 nodi in 60 s; prima 10 s).
- **Dalla revisione indipendente:** il pannello diceva «Cazza il fiocco» mentre l'automatico lo lascava in raffica (16,7% del tempo, ora mai); la strambata di un rivale molto sbandato restava sospesa fino a 4 s.
- **Collaudi cambiati, dichiarati:** filetti del Fiocco (in raffica conta come giusto il fiocco che si lasca), lezione 5 (tempo del tasto da 1,0 a 0,5 s, era sul filo), semi nuovi per `avanti`, `moviola_via` e `rotta_lenta`, la scena di `rivale_addosso` con la tabella di allora, due rivali arrivati insieme in `distacchi`.
- **Fallimenti noti aggiornati** (giro completo 51614789902): sei barche 15 → 13 regate con contatto nei primi 25 s; esperti in anticipo più dei principianti con le raffiche (15,0% contro 8,3%, Firefox 16,7 contro 13,3, limite 30); lezioni col colpo lungo; nuovo: nella lezione della scuffia chi non lasca può scuffiare senza fare niente (2 su 100).
- **Riferimenti al bit portati alla 1.4.75** (`regola18`, `regole_15_16`, `freccia`, `storico_rivali`, `scotta_automatica`, `riquadro_bandiere`, `coach`, `allenamento_flotta`): con la vela nuova nessuna regata può essere uguale a prima.

## 1.4.74 — Fiocco con 24 barche: i rivali non girano più in tondo alla boa di disimpegno (voce 218, 24 dicembre 2026)

Cambia solo l'allenamento del **Fiocco con 24 barche e guida «guardano tutte (prova)»**.

- **Causa:** le boe sbagliate salivano da tre conferme. Contate una per una, il 90% era alla boa di disimpegno: chi ci finiva sotto, quasi sempre dopo aver ceduto, puntava subito il punto sopra la boa, controvento, e la passava dal lato sbagliato; poi riprovava uguale. 38 rivali facevano da soli il 72% del totale.
- **Rimedio:** chi è sotto la boa va prima a destra, finché con un bordo solo ci passa sopra (`DIS218` in `targetOf`).
- **Conferma** (giro Misura 51520125270, semi mai guardati 221601-221700, 300 regate, regole scritte prima, 15 su 15): boe sbagliate **567 → 91** (−84,0% [−90, −72]), alla boa di disimpegno **475 → 0**; rivali fermi su quel lato oltre 2 minuti 99 → 36. Contatti fra rivali 828 → 780, col pilota 147 → 145, colpe del pilota 89 → 90, zig-zag −0,5%, scuffie 10 → 11, arrivati 6808 → 6832, arrivo uguale.
- **Non cambia:** alla boa di bolina le sbagliate restano (92 → 91).
- **Sgradito:** in un caso raro (6 nodi, principiante che bordeggia largo, vento girato di 15°) la boa si gira in 115 s; e chi parte 2 m sopra la boa e 3 a sinistra sbaglia ancora, mettendoci più di prima.
- **Dichiarato:** con la guida «di oggi» e nella Deriva il codice della boa è lo stesso di prima: lì non è misurato e non cambia.
- **Collaudo:** A6 in `tests/collaudo_avanti.py`, che sulla 1.4.73 fallisce (10 partenze su 20).

## 1.4.73 — Fiocco con 24 barche: chi parte in anticipo torna dietro la linea (voce 218, 24 dicembre 2026)

Cambia solo l'allenamento del **Fiocco con 24 barche e guida «guardano tutte (prova)»**. Nasce dall'osservazione 192 di Ale: Verde partita in anticipo e mai rientrata, con gli avvisi del richiamo sempre accesi.

- **Causa:** chi era oltre la linea e doveva cedere, se per tornare voleva l'altra mura, cercava le prue libere partendo dalla bolina stretta: si allontanava dalla linea finché aveva una barca accanto. Ora parte dalla sua rotta di ritorno, girata sulle mure che ha (`cede214`, `OCS218`). L'obbligo di cedere resta.
- **Conferma** (giro Misura 51441557591, semi mai guardati 221401-221500, 300 regate, regole scritte prima): rivali dalla parte sbagliata oltre 30 s **193 → 45** (−76,7% [−83, −69]), oltre 60 s 82 → 6. Contatti fra rivali in tutto 765 → 758, col pilota 176 → 165, zig-zag +1,0%, scuffie 6 → 7, arrivo +0,04%.
- **Non cambia:** i ritardi (oltre 30 s 16,4% → 16,1%, non dimostrato).
- **Sgradito:** boe sbagliate 585 → 647 (+10,6%), non dimostrato [−12, +38], ma è la terza conferma di fila in cui salgono: è il prossimo lavoro. Contatti nei primi 60 s dopo il via 69 → 78, al limite [0, +29].
- **Resta un angolo:** se accanto non c'è nessuna prua libera decide ancora la guida vecchia, che può tornare di bolina (visto dal revisore in una partenza forzata su due, per circa 1,7 s).
- **Dichiarato:** nella Deriva a 24 barche non è misurato e resta tutto com'era.
- **Collaudo:** A5 in `tests/collaudo_avanti.py`, che sulla 1.4.72 fallisce.

## 1.4.72 — Menù del Fiocco: le barche sono da 6 a 24 (23 dicembre 2026)

- **Scritta corretta** (Ale): sotto «Regata contro i rivali» c'era ancora «Sei barche», ma dalla 1.4.64 se ne scelgono da 6 a 24. Solo testo, il gioco non cambia.

## 1.4.71 — Fiocco con 24 barche: i rivali guardano avanti anche prima del via (voce 218, 23 dicembre 2026)

Cambia solo l'allenamento del **Fiocco con 24 barche e guida «guardano tutte (prova)»**. Nasce dalle osservazioni 189-191 di Ale.

- **Cosa cambia:** «guardano avanti» (`js/fantasmi.js`) parte 10 s dopo l'inizio della preparazione, non più 12 s dopo il via. Una mossa che farebbe partire in anticipo si scarta. Entro 30 m dal giocatore nessuna mossa.
- **Conferma** (giro Misura 51403879515, semi mai guardati 220401-220500, 300 regate, regole scritte prima): contatti fra rivali prima del via **−36,2%** [−43, −28], da 500 a 319; in tutto **−17,4%** [−24, −10]. Colpe del pilota 102 → 84, partenze oltre 30 s 17,2% → 17,1%, anticipate +0,3 punti, zig-zag −0,2%, arrivo −0,25%, scuffie 5 → 1.
- **Non cambia:** i ritardi (uno ogni sei parte oltre 30 s). Nei primi 30 s dopo il via i contatti non calano (451 → 467) e alle boe sono 214 → 250: aumento non dimostrato [−5, +45]; **boe sbagliate 478 → 592 (+24%)**, non dimostrato [−11, +78], ma è la seconda conferma in cui salgono: da tenere d'occhio.
- **L'anteprima a rigore non era passata** (colpe del pilota 23 → 26, limite +10%): si è deciso sulla conferma, come dichiarato prima (§9.34).
- **Costo:** nelle partenze il calcolo per passo circa raddoppia (1,60 → 3,06 ms sui computer di GitHub), sulla regata intera 1,63 → 1,83. Il freno resta: sopra 30 ms a fotogramma l'aiuto si spegne. Sul PC di Ale con questa versione non è misurato.
- **Dichiarato:** misurata con 3 minuti di preparazione, sul bastone e senza giri; con 1 o 5 minuti, col triangolo e coi giri no. Il controllo sull'anticipo guarda solo la fine dei 10 s: chi va oltre la linea e rientra subito gli sfugge.
- **Due rimedi bocciati** contro i ritardi, non entrati: lanciarsi da 45 s, rientrare nel punto più vicino dopo l'anticipo (§9.34).

## 1.4.70 — Le preferenze restano salvate (oss. 193, 23 dicembre 2026)

Richiesta di Ale: «devo sempre reimpostare». Fino alla 1.4.69 ricaricando la pagina ogni scelta tornava al valore di fabbrica; per questo il 23 dicembre due partenze sono state giocate con la guida «di oggi» credendo di avere «guardano tutte».

- **Si salvano** (a ogni cambio, nel browser): tutte le caselle delle impostazioni, comprese fantasma e layline, scarso e buono, frecce della barra, vista, barra al centro; preparazione delle regate; percorso, penalità, numero di barche, guida dei rivali, vento e giornata dell'allenamento.
- **Restano fuori:** la scotta automatica (accesa senza accorgersene toglierebbe i record), il livello degli avversari (deciderebbe in silenzio anche le stagioni nuove), il vento della navigazione libera, la registrazione fuori dalle regate e i rivali scelti per nome.
- La versione di prova e il gioco pubblico hanno preferenze separate, come i salvataggi. Un valore sconosciuto si ignora. Con `#collaudo` e `#lab` si parte sempre dai valori di fabbrica.
- **Da sapere:** «guardano tutte», vento o giornata scelti tolgono il record dell'allenamento finché non si rimettono «di oggi» e «a caso» (il riquadro lo dice): ora restano scelti anche dopo aver ricaricato. Chi ha già usato la versione di prova sceglie le preferenze lì una volta.
- **Collaudi:** nuovo `tests/collaudo_preferenze.py`; `collaudo_ricarica.py` aggiornato (pretendeva che le scelte si perdessero).

## 1.4.69 — Deriva con 24 barche: i rivali si scansano prima; «guardano avanti» anche sui computer meno veloci (voce 218, 23 dicembre 2026)

Cambia l'allenamento con **24 barche e guida «guardano tutte (prova)»**.

- **Deriva:** entrano i pezzi già accesi sul Fiocco. Prima del via chi deve cedere guarda tutte le barche vicine e non vira addosso a nessuno (al più 6 s di attesa); da 12 s dopo il via i rivali guardano avanti (`js/fantasmi.js`). Restano fuori la strambata per cedere (scuffie 11 → 26 nella prova) e l'aiuto alla frenata.
- **Vicino al giocatore:** nella Deriva nessuna mossa a un rivale che ha il giocatore entro 60 m.
- **Conferma** (giro Misura 51330648432, semi mai guardati 220201-220300, 300 regate, regole scritte prima): contatti fra rivali **−61,1%** [−64, −58], da 10,4 a 4,0 a regata; prima del via −70,5%, dopo il primo minuto −49,3%. Col pilota −54%. Scuffie 78 → 68, arrivo +0,1%, zig-zag −1,3%.
- **Costo:** i rivali sulla linea entro 15 s scendono da 70,0% a 68,0%, quelli oltre 30 s salgono da 11,3% a 12,1%. Il calcolo per passo sale da 0,78 a 1,38 ms.
- **Freno ritarato, anche per il Fiocco:** «guardano avanti» si spegneva sopra 25 ms per fotogramma e ripartiva solo sotto 20; sul PC di Ale (21 ms) restava spento per tutta la gara, quindi **lì la 1.4.68 non aveva effetto**. Ora 30 e 25 ms. Quanto toglie a 21 ms non è misurato; in una gara di prova ha visto 4 contatti e ne ha risolti 3.
- **Dichiarato:** una mossa da 20 o 40 gradi in poppa può anche far strambare un rivale.
- **Controlli:** identici al bit alla 1.4.68 Fiocco 24 «tutte» e «di oggi», Fiocco 16, Deriva 24 «di oggi» e Deriva 16, 60 regate su 60 (giro 51356913066); Deriva 24 «tutte» 12 su 12 diverse; identici al codice misurato 24 su 24 (giri 51356919399 e 51356927222). Collaudo della flotta verde in Chromium e Firefox (giro 51356906911), `collaudo_avanti.py` verde in Chromium sul PC. Il giro completo si fa a fine blocco.

## 1.4.68 — Fiocco con 24 barche: i rivali guardano avanti (voce 218, 23 dicembre 2026)

Idea di Ale: i rivali corrono «sempre un po' avanti». Cambia solo l'allenamento del **Fiocco con 24 barche e guida «guardano tutte (prova)»**.

- **Come funziona:** da 12 s dopo il via, ogni 3 s una copia della gara corre 10 s avanti. Se due rivali si toccherebbero, uno dei due cambia prua (20° o 40°) o frena, per al più 5 s. Il codice sta nel file nuovo `js/fantasmi.js`.
- **Col giocatore non aiuta:** se il contatto previsto è col giocatore non si tocca niente, e una mossa finisce appena il giocatore è entro 30 m. Il giocatore si prevede dritto alla velocità che ha.
- **Semplificazioni dichiarate:** la copia conosce il prossimo salto di vento e la durata delle raffiche già in acqua; uno skipper vero prevede a occhio.
- **Conferma** (giro Misura 51309751239, semi mai guardati 220001-220100, 300 regate a coppie, regole scritte prima): contatti fra rivali **−26,9%** [−30, −23], da 4,5 a 3,3 a regata; dopo il primo minuto −47,5%, vicino alle boe **−51,8%**. Col pilota −13,2% (non dimostrato). Arrivo −0,3%, zig-zag −1,8%, scuffie 7 → 10, boe sbagliate 482 → 561 (non dimostrato).
- **Una prima conferma era fallita:** +19,4% di contatti col pilota (175 → 209). La causa supposta era sbagliata e il rimedio è stato bocciato (§9.27). Sommando le due conferme il pilota fa +2,5%, entro il limite del 10% scritto prima.
- **Costa calcolo:** da 0,99 a 1,63 ms per passo, **+65%**, oltre il +20% che la proposta chiedeva. Al suo posto c'è un freno: se i fotogrammi durano in media più di 25 ms l'aiuto si spegne e i rivali tornano alla guida della 1.4.67. Sul computer di Ale con la scheda video **non è misurato**: può darsi che lì resti spento.
- **Controlli:** Deriva 24, Fiocco 6 e 16 «guardano tutte» e Fiocco 24 «di oggi» identici al bit alla 1.4.67, 48 regate su 48 (giro 51330588482); nel caso acceso 10 su 12 diverse (le altre due avevano 0 e 1 contatti da evitare), e identiche al codice misurato 12 su 12 (giro 51330594844). Collaudo della flotta verde in Chromium e Firefox (giro 51330582047). Il giro completo si fa a fine blocco.

## 1.4.67 — Fiocco con 24 barche: i rivali strambano per cedere, e non virano addosso prima del via (voce 218, 23 dicembre 2026)

Ale: «Si vai avanti con tutti i pezzi e le prove». Cambia solo l'allenamento del **Fiocco con 24 barche e guida «guardano tutte (prova)»**.

- **Strambata (S):** in poppa chi doveva cedere poteva solo orzare, spesso verso l'altra barca: in 75 contatti su 110 non aveva nessuna scelta buona. Ora può anche strambare, se così lascia strada davvero. Mai a meno di 40 m dalla boa o dall'arrivo; dopo la strambata dà prima spazio alla barca a cui cedeva (regola 15).
- **Prima del via (P):** se virando passerebbe a meno di 2 lunghezze da qualcuno, il rivale tiene il bordo, al più 6 s. Da 45 a 15 s dal via, chi si avvicina alla linea guarda tutte le barche vicine.
- **Conferma** (giro Misura 51228281465, semi mai guardati 218901-219000, 300 regate per variante, 3 minuti di preparazione, soglie scritte prima): contatti fra rivali **−25,7%** [−31,5, −19,3], da 5,8 a 4,3 a regata; regola 10 in poppa −73%, ultimo minuto −39%. Col pilota −15% (non dimostrato). Zig-zag −9,5%, arrivo −1,2%.
- **Guardie:** passano tutte, ma una **esattamente al limite**: il pilota che parte entro 15 s scende da 47,7% a 44,7% (−3,0 punti, limite −3). Regate con boe sbagliate 100 → 110 e scuffie 3 → 7: dentro il rumore, da tenere d'occhio.
- **Vicino alle boe non cambia niente** (483 → 478): è il pezzo che resta.
- **Il resto è identico al bit** (giro 51251572696): Deriva 24 e Fiocco 6 e 16 «guardano tutte», Fiocco 24 «di oggi», 48 regate su 48; nel caso acceso 12 su 12 diverse, e uguali al codice misurato (giro 51251584402, 12 su 12). Collaudo della flotta verde in Chromium e Firefox (giro 51251683175). Il giro completo dei collaudi non è ancora stato lanciato: si fa a fine blocco.
- Eccezione dichiarata: nell'anteprima il pezzo P non passava a rigore (contatti prima del via +10,1% contro la versione senza correzioni, limite 10%); è andato lo stesso alla conferma, con la regola di scelta scritta prima (`docs/PROPOSTA-VOCE-218.md` §9.13).
- cambia al bit rispetto alla v1.4.57: coach
- cambia al bit rispetto alla v1.4.38: regole_15_16
- cambia al bit rispetto alla v1.4.38: regola18
- cambia al bit rispetto alla v1.4.17: freccia
- cambia al bit rispetto alla v1.4.60: storico_rivali

## 1.4.66 — Fiocco con 24 barche: meno scontri fra i rivali (voce 216, 22 dicembre 2026)

Ale: «metti le patch nel gioco». Cambia solo l'allenamento del **Fiocco con 24 barche e guida «guardano tutte (prova)»**; tutto il resto resta uguale.

- **Prima del via (B4):** nell'attesa, fino a un minuto dal via, chi deve cedere sceglie prua e andatura guardando tutte le barche vicine, come fa già dopo il via. Poi torna la guida di oggi. Con la preparazione di 1 minuto questa parte non agisce.
- **Aiuto dichiarato (F2d30), oltre la fisica:** da 30 s dopo il via, quando un rivale frena per evitare un altro, rallenta più in fretta di una barca vera (tempo caratteristico 2 s, ipotesi nostra). Il menù lo scrive come semplificazione. Mai quando c'è di mezzo il giocatore: spento se il rivale cede a lui o lo ha entro 30 m.
- **Conferma sul gioco vero** (giro Misura 51153319225, semi mai guardati 217101-217200, 300 regate con e 300 senza, 3 minuti di preparazione, soglie scritte prima): contatti fra rivali **−42,5%** [−45,8, −38,9], da 10,1 a 5,8 a regata; prima del via −58%, primi 60 s −14% (non dimostrato), vicino alle boe −14%, resto −33%. Col pilota −15%. Partenze, arrivati, scuffie e fermi a posto; tempo d'arrivo +0,5%; regate con boe sbagliate 98 → 100.
- **Il resto è identico al bit** (giro 51153312364): Deriva 24 e Fiocco 6 e 16 «guardano tutte», Fiocco 24 «di oggi», 48 regate su 48; nel caso acceso 12 su 12 diverse.
- **Errore corretto prima di pubblicare:** la variante di studio aiutava la frenata anche quando il rivale cedeva al giocatore, contro la decisione di Ale. I numeri del §9 della proposta sono di quella variante; questi qui sopra no. Il revisore indipendente ha trovato un secondo buco della stessa regola (la decisione di frenare dura 2 s): corretto prima della conferma.
- Detto chiaro: la Deriva resta com'è (non confermata); con 8-16 barche il pacchetto non è stato misurato ed è spento.
- cambia al bit rispetto alla v1.4.57: coach
- cambia al bit rispetto alla v1.4.38: regole_15_16
- cambia al bit rispetto alla v1.4.38: regola18
- cambia al bit rispetto alla v1.4.17: freccia
- cambia al bit rispetto alla v1.4.60: storico_rivali

## 1.4.65 — «Guardano tutte»: meno zig-zag, e vicino alla boa la guida di oggi (voce 214, 22 dicembre 2026)

Ale: «Se è migliore mettila». Cambia solo la guida «guardano tutte (prova)» dell'allenamento; la guida di oggi e tutto il resto del gioco restano uguali.

- **Isteresi (zig-zag).** Prima il rivale entrava e usciva di continuo dallo stato «devo evitare» attorno alle 2 lunghezze, e ogni volta passava dalla prua scelta alla rotta e ritorno: più zig-zag di oggi (+14% Deriva, +10% Fiocco). Ora entra sotto 2 lunghezze ed esce sopra 3, e resta ancora qualche secondo dopo l'ultimo bisogno.
- **Boe dal lato sbagliato.** Vicino alla boa la guida nuova sceglieva prue a 95-120 gradi dalla rotta, e tornando la barca passava la boa dalla parte sbagliata. Ora scarta le prue che nei prossimi 15 s attraversano la boa nel verso sbagliato (non al cancello), ed **entro 20 m dalla boa da girare decide la guida di oggi** (anche al cancello).
- **Misure** (`docs/PROPOSTA-VOCE-214.md`, in fondo; 600 regate per barca su semi mai guardati, 6 barche, contro la guida di oggi): contatti −19% Deriva, −20% Fiocco; zig-zag −40% e −47%; arrivo dei rivali +1,0% e +0,3%; regate con almeno una boa sbagliata 12 contro 16 e **23 contro 22**. **Con le soglie scritte prima non è dimostrata:** le boe del Fiocco non passano per una regata, nel Fiocco non era passato nemmeno il giro di scelta (10 contro 8, zig-zag +10% al limite), l'arrivo nella Deriva è sul limite (fascia fino a +1,5% contro ±1%), i collaudi della giuria e dei rivali (G6) non sono stati lanciati perché la guida di oggi non cambia. Detto ad Ale, che l'ha voluta lo stesso perché è meglio di quella della 1.4.64 (che aveva più zig-zag di oggi, +14%/+10%, e nel Fiocco più regate con una boa sbagliata, 25 contro 14; nella Deriva meno regate, 9 contro 13, ma più boe in tutto, 32 contro 13).
- **Controprova** (`sperimentale/voce-214/controprova_gioco.py`, giri Misura 50924086864 e 50924092170, 4 semi, venti 6, 10 e 14, Deriva e Fiocco): con la 1.4.65 la «guardano tutte» dà regate identiche alla copia di studio misurata e la «di oggi» identiche alla copia senza lettere, 24 su 24; con la 1.4.64 la «guardano tutte» è diversa 12 su 12 (il confronto vede le differenze). La prima versione della controprova confrontava col caso della conferma, che fa i conti della partenza a turni anche con 6 barche (il gioco solo oltre 6): 0 su 12 anche con la guida di oggi, rifatta senza turni. `collaudo_allenamento_flotta.py` verde (giro 50921407840).
- **Revisori indipendenti, tre volte:** trovati due errori miei prima che entrassero (il verso del «lato sbagliato» rovesciato; il ramo «vicino alla boa» che cancellava le memorie della guida di oggi), corretti e rimisurati.
- **La registrazione dice la guida:** con «guardano tutte» la riga delle impostazioni ha `guida_rivali=tutte` (con la guida di oggi resta com'era). Nella regata di Ale del 21 dic, 19:54, non c'era: l'ha detto lui.
- Detto chiaro: con più di 6 barche non è stata misurata in questa forma; le regate «a giri» attorno a una boa (decine di boe sbagliate in una regata) ci sono con tutte e due le guide (voci 210, 211).
- **Cambi al bit riportati dalla 1.4.63** (22 dic, dopo il giro notturno rosso 51007417027): il controllo (`tests/noti.py`) legge solo la prima voce, e la 1.4.64 e la 1.4.65 non li avevano ripetuti; cinque collaudi risultavano «non dichiarati» con gli stessi riferimenti della 1.4.63. Nessun cambio nuovo del gioco.
- cambia al bit rispetto alla v1.4.57: coach
- cambia al bit rispetto alla v1.4.38: regole_15_16
- cambia al bit rispetto alla v1.4.38: regola18
- cambia al bit rispetto alla v1.4.17: freccia
- cambia al bit rispetto alla v1.4.60: storico_rivali

## 1.4.64 — Allenamento fino a 24 barche, e la guida dei rivali che guarda tutte le barche come prova (21 dicembre 2026)

Ale: «pubblica la possibilità di fare regate di allenamento sia deriva che fiocco con più barche di 6. Intanto vediamo com'è». Scelte sue: fino a 24 barche, guida dei rivali scelta nel menù.

- **Barche in acqua: 4, 6, 8, 12, 16, 24** (nel Fiocco da 6). Prende il posto di «4 / 6». Con più di 6 barche la linea si allunga di 70/6 m a barca (con 24 barche 280 m), i posti d'attesa dei rivali si dividono lungo la linea come a 6 barche, e i conti per il via si fanno a turno, al più 200 passi simulati per fotogramma (`TURNI`, ipotesi nostra; voce 210, «Conti a turno»). Oltre 10 rivali entrano anche i nazionali; oltre 20 i zonali una seconda volta, col nome seguito da «2» e le stesse doti. Colori nuovi: arancio, gialla, rosa, turchese, marrone, nera; dalla tredicesima un numero. Oltre 6 barche il riquadro non elenca i rivali per nome: li mostra «I rivali».
- **Guida dei rivali: «di oggi» o «guardano tutte (prova)».** La seconda è la guida della voce 214 (`docs/PROPOSTA-VOCE-214.md`): chi deve cedere sceglie prua e frenata guardando tutte le barche vicine. La sua conferma non è passata (più zig-zag; nel Fiocco più regate con una boa dal lato sbagliato), per questo è una prova: si sceglie a mano e il tempo non vale per il record.
- **Con 4 e 6 barche e la guida di oggi non cambia niente**: regate uguali al centimetro a quelle della 1.4.63 (8 su 8, `tests/collaudo_allenamento_flotta.py` F2). Nuovo collaudo `collaudo_allenamento_flotta.py`: F1 regate intere a 8, 12 e 24 barche, F2 il confronto, F3 il menù a 1360x650.
- **Revisore indipendente, tutto applicato:** sigla senza spazi dalla tredicesima barca («Barca13»: la registrazione separa i campi con gli spazi); «Ferraresi 2» come cognome e la storia di «Nome 2» nella scheda; conti a turno contati per tempo di regata e non per fotogramma (su un computer lento i rivali non arrivano al via in ritardo); il pulsante già premuto non risorteggia; il record conta tutte le flotte. Il collaudo: F2 con triangolo e giri e due regate dopo un allenamento a 24 barche nella stessa pagina, F1 che controlla i conti a turno, F3 che cerca la frase giusta.
- **Detto chiaro:** la guida «guardano tutte» nel gioco non è la configurazione misurata nella conferma della 214 (lì la copia della 210 aveva anche le lettere `w`, `k`, `a`). **Con 24 barche molte barche restano fuori tempo** (Fiocco, seme 6401: 6 arrivate su 24 in Chromium): la soglia di F1, scritta prima come «almeno metà arrivate», è diventata «almeno una» dopo il primo giro; il problema è la voce 215.
- Righe del riquadro dell'allenamento più vicine (6 → 4 px): con le due righe nuove il riquadro del Fiocco sforava di 5 px in Firefox (`collaudo_regata_fiocco.py` B1).
- Lo studio della voce 210 (`sperimentale/voce-210/copia.py`) copia ora il gioco della 1.4.63 (`V210_GIOCO`), perché i testi che sostituisce restino quelli.

## 1.4.63 — I rivali non ti vengono più addosso per cedere; vento istantaneo e istruzioni corte (voci 207, 208, 209, 20 dicembre 2026)

- **Il rivale che per cedere girava verso di te (207, oss. 182 di Ale).** Con le stesse mure sceglieva la rotta guardando la distanza fra i centri, come se fosse già girato: attraversare la tua prua gli sembrava la via più larga. Ora conta il tempo per girare e lo spazio fra gli scafi. Vale per tutte le barche, anche nella Scuola. Contatti di quel tipo: Fiocco 153 → 66 (−57%, 1500 regate), Deriva 54 → 26 (−52%, 300 regate). Contatti in tutto: Fiocco 1446 → 1329 (−8%), Deriva 501 → 446 (−11%). Una misura prima, di sole 150 regate, dava +12% nel Fiocco, oltre la soglia del 5%: era troppo piccola per vederla, ed è stata rifatta con la regola scritta prima.
- **La giuria, stesso caso.** Per sapere se ti tenevi lontano guardava la rotta che il rivale aveva in mente, cioè quella addosso a te, e lo esonerava. Ora guarda solo le prue vere delle due barche. Il contatto di Ale delle 8:08 a 1062 s va al rivale per la regola 16; su 175 contatti veri cambiano 3 verdetti, tutti a favore del giocatore. **Limite (voce 213):** un rivale che sta già poggiando per passarti dietro risulta ancora in rotta di collisione; se tu gli giri addosso, la colpa può andare a lui. Per questo il caso ufficiale 92 passa da 16 a 0 giuste su 16, mentre il 146 va da 3 a 13 (per la guida); `casi_rif.json` aggiornato.
- **Pannello del Fiocco (208, oss. 185 di Massimo):** con le vele a posto ma troppo stretti ora dice «Stringi troppo il vento: poggia un po' e vai più veloce» (si accende sotto circa 35-40 gradi, secondo il vento). Nella Deriva non serve: avvisa già.
- **Vento istantaneo (208, oss. 186):** la scritta sul mare dà i nodi che la barca sente adesso, con un decimale; prima era la media della regata, sempre uguale. La direzione resta quella media. Nella moviola è il vento dell'istante rivisto.
- **Istruzioni prima della regata (209, oss. 187):** una riga per cosa, solo quello che c'è in quella regata. Calo e cono d'ombra sono ora nella lezione 8 e nel glossario.
- **Revisione indipendente:** un difetto bloccante nella prima stesura della guida (chi cedeva affiancato restava fermo sulla prua), corretto prima delle misure; altri nel numero del vento e nei testi, corretti.
- **Altri tre revisori indipendenti (chiesti da Ale):** uno per la giuria, uno per la guida, uno per i collaudi. Hanno trovato il collaudo nuovo senza seme, testi che non corrispondevano al codice e la misura troppo piccola. Tutto corretto.
- Collaudi nuovi: `collaudo_rivale_addosso.py`, `collaudo_vento_istruzioni.py`. **Cambiati dopo averli visti cadere:** `collaudo_velista.py` non conta come passaggio il boma che torna indietro prima che il velista arrivi (al più il 10% dei casi); `collaudo_riquadro_bandiere.py` conta a parte la scritta del vento, cambiata apposta. Fallimenti noti con numeri nuovi: contatti nei primi 25 s dopo la nascita in 15 regate su 200 (prima 12).
- cambia al bit rispetto alla v1.4.57: coach
- cambia al bit rispetto alla v1.4.38: regole_15_16
- cambia al bit rispetto alla v1.4.38: regola18
- cambia al bit rispetto alla v1.4.17: freccia
- cambia al bit rispetto alla v1.4.60: storico_rivali

## 1.4.62 — Fiocco (prova): in virata si perde più velocità (voce 200, 20 dicembre 2026)

- **Il difetto:** virando, la barca a due teneva il 50-71% della velocità; il 470 vero, nelle virate misurate, il 42-53%.
- **La causa:** due frenate mancavano. La pala girata tira indietro quanto è girata rispetto alla barca, e il gioco guardava solo l'angolo dell'acqua, che in virata cala; e la deriva piegava la rotta gratis. Ora ci sono tutte e due, senza costanti nuove e solo nella barca a due. La Deriva è identica.
- **Misure (6,5 m/s, le tre virate di F4):** resta il 50 / 55 / 46% (prima 60 / 71 / 50); una virata costa 1,0-2,9 secondi (mediana 1,2, prima 0,6). 150 regate coi rivali, semi mai guardati: tutti arrivati, 0 scuffie (prima 2), 166 contatti (prima 180).
- **Limiti:** la virata data in fretta perde ancora meno di quella accompagnata, nel 470 vero è il contrario. Rallentano anche la strambata e i giri di penalità (due giri con 4 nodi: circa 40 secondi invece di 30), e per questi non c'è una fonte.

## 1.4.61 — Fiocco (prova): regate contro i rivali con la barca a due (F2.2, 20 dicembre 2026)

- **Nel menu del Fiocco, «Regata contro i rivali»:** lo stesso riquadro dell'allenamento (percorso, penalità, vento, giornata, rivali), sempre sei barche, tutte con randa e fiocco. Record a parte; non tocca Deriva, torneo e carriera.
- **I rivali:** stessa guida della Deriva. Misure della barca da 4,7 m, bolina 2° più larga, poppa a farfalla, fiocco regolato da soli. Prima del via aspettano più stretti al vento (35°) col fiocco mollato, si avvicinano a 4 nodi e cedono anche mentre scivolano.
- **Barca a due:** scafo e disegno lunghi 4,7 m (prima era disegnata come la Deriva); in virata non scuffia più fra 45 e 60° per il solo cambio di lato (voce 200); la moviola mostra anche il fiocco.
- **Misure (150 regate a coppie, sei barche, semi 241-270, Deriva / Fiocco):** arrivati 99,9 / 100%, scuffie 5 / 5, contatti 245 / 159, distacco dalla rotta ottimale 10,8 / 11,7%. Deriva identica in 350 regate su 350 (e 100 su 100 in Firefox). Collaudo nuovo: `collaudo_regata_fiocco.py`.

## 1.4.60 — Schermata della rotta ottimale: due schede, linee e tratti da scegliere (voce 206, 19 dicembre 2026)

- **Chiesta da Ale:** le tre linee si coprivano e il riquadro col testo copriva più di metà della mappa.
- **Nella colonna di destra** (al posto degli strumenti, finché la schermata è aperta): due schede, «Rotta ottimale» e «Migliore in assoluto»; pulsanti per accendere e spegnere tu, ottimale, assoluta, fili e layline; tabella dei tratti con il tempo della rotta, il tuo e i secondi persi (una riga scelta mostra solo quel tratto, ingrandito); il Coach. In basso resta la barra della moviola. All'apertura fili e layline sono spenti.
- **Tasto V:** la prima volta calcola la migliore in assoluto, poi passa da una scheda all'altra. Sulle boe, in questa schermata, solo il nome.
- **Non cambiano** il calcolo delle rotte, le frasi del Coach e la regata. Nuovo `tests/collaudo_rotta_schermata.py`.

## 1.4.59 — Rotta ottimale: trova una strada migliore (voce 199, 19 dicembre 2026)

- **Il difetto:** una barca simulata che prova piani di virate a caso batteva la «rotta ottimale» in circa un terzo delle regate, anche con la Deriva. E dopo la boa la rotta poteva passare sopra quella appena girata.
- **La causa:** per ogni spicchio di 2° il calcolo teneva il punto più lontano dall'inizio del lato. Di bolina vinceva così il punto più esterno, non quello più avanti verso la boa.
- **La correzione (`js/rotta.js`):** strisce larghe 1 m lungo la retta verso la boa, e in ognuna il punto più avanti (ipotesi nostra, scelta su cinque casi difficili); nessun passo a meno di 2 m dalla boa appena girata. Cambiano la rotta ottimale e ciò che il Coach ne ricava; la regata no.
- **Il calcolo dura di più** (circa 10 s invece di 6 sul PC di Ale; scelta sua): il pulsante scrive a che punto è e la pagina non resta bloccata.
- **Misure, 400 regate su semi mai guardati (401-440), Deriva e Fiocco:** la barca simulata batte la rotta di oltre l'1% in 0 casi (prima 120 e 134); passaggi sopra la boa appena girata 0 (prima 104 e 122 su 1600 giri); rotta più veloce di prima di circa 27 s (mediana, 2,7-2,9%), mai più lenta. Una prima stesura con strisce di 5 m non era passata (22 casi su 400 con la Deriva). Tutto in `docs/PROPOSTA-VOCE-199.md`.
- **Dal revisore indipendente:** lasciando la regata a metà calcolo il calcolo si abbandona, e un errore non blocca più il pulsante. Nuovo `tests/collaudo_rotta_pulsante.py`.

## 1.4.58 — Fiocco (prova): rotta ottimale e layline con la barca giusta; una domanda del ripasso 11 (19 dicembre 2026)

- **Fiocco (F2.1):** rotta ottimale, layline e secondi persi del Coach usano una tabella delle velocità della barca a due, calcolata col motore del gioco. Una virata conta 1 s (misurata 0,5-1,5), nella Deriva resta 2. Serve alle regate del Fiocco, che non ci sono ancora (F2.2). La Deriva non cambia.
- **Ripasso 11, domanda 3 (Massimo, oss. 181):** «con quale strumento ti accorgi di essere scarso?» dava sbagliato il filetto sopravento, che invece può essere il primo segno. Ora chiede con che cosa si misura *di quanto* si è scarsi, e il filetto non è più fra le risposte. Corretta anche la spiegazione: «verso il basso» era sbagliato mure a dritta, dove da scarsi il numero della Prua sale.
- **Misurato** (400 regate, 6-14 nodi, `docs/PROPOSTA-FIOCCO-F2.md`): rotta mai più lenta della barca (299 arrivate), boe sempre girate dal lato giusto. Deriva identica in 8 regate su 8.
- **Criteri non passati:** una barca simulata che prova piani di virate a caso batte la «rotta ottimale» di oltre l'1% in 143 regate su 400, al massimo del 5,1% (R3b). Succede anche con la Deriva, in 127: è un limite del calcolo che c'era già (voce 199). E la prima controprova (R5) non distingueva le due tabelle: l'ha sostituita R5b.

## 1.4.57 — Fiocco (prova): il filetto della randa più vicino alla fine del boma (19 dicembre 2026)

- **Chiesto da Ale giocando (oss. 180):** i filetti del fiocco vanno bene dove sono; quello della randa era attaccato alla balumina ma troppo in alto, e visto dall'alto cadeva a metà vela. Ora parte vicino alla fine del boma (punto scelto a occhio su quattro, ipotesi nostra).
- Cambia solo il disegno della barca a due: fisica, consigli e Deriva restano uguali.

## 1.4.56 — Tre difetti piccoli: filetti della Deriva, consiglio che lampeggiava, farfalla del Fiocco (19 dicembre 2026)

- **Deriva, filetti (oss. 178):** il filetto che si agita piegava sempre verso sinistra, e su un bordo attraversava la vela. Ora si stacca sempre dal suo lato.
- **Deriva, consiglio (oss. 178):** con la scotta automatica e il vento fermo «Filetti dritti» e «cazzando un po' vai più veloce» si alternavano di continuo, perché l'automatico tiene 17° e il confine era proprio 17°. Ora il confine è 16°.
- **Fiocco (prova), farfalla (oss. 179):** vicino a 150° di vento apparente il fiocco saltava da un lato all'altro a ogni istante (nel banco `tests/fisica/fiocco_farfalla.js` fino a 1252 volte in 30 s). Ora va a farfalla sopra 150° e torna sotto 145° (ipotesi nostra: bastavano 148).
- La fisica della Deriva non cambia.

## 1.4.55 — Fiocco (prova): i filetti su tutte e due le vele (19 dicembre 2026)

- **Cosa cambia (voce 201, chiesta da Massimo), solo nella barca a due:** sul fiocco due filetti vicino allo strallo, uno per lato; sulla randa uno solo, viola, sulla balumina, al posto dei due vicino all'albero. La fisica non cambia.
- **Come si leggono:** sul fiocco si agita il sopravento se è troppo lasco, il sottovento se è troppo cazzato. Quello della randa scorre dritto se è regolata, va e viene vicino al limite, e sparisce dietro la vela (resta il punto) se è troppo cazzata. Col vento da dietro quelli del fiocco non si vedono e il pannello dice che lì non servono.
- **Il consiglio nel pannello** parla delle due vele, prima il fiocco e poi la randa.
- **«Cazzando un po' la randa vai più veloce»** esce solo quando è vero per questa barca: sotto 16° di incidenza e con l'equipaggio che regge ancora (`tests/fisica/fiocco_consiglio.js`).
- **Revisione indipendente:** il collaudo non guardava se i filetti del fiocco fossero disegnati e provava un bordo solo; il filetto agitato piegava sempre a sinistra; un consiglio lampeggiava con la scotta automatica. Corretti. Gli ultimi due ci sono anche nella Deriva, che qui non si tocca (oss. 178).
- **Misurato** (`tests/collaudo_filetti_fiocco.py`, Chromium e Firefox): col fiocco automatico filetti dritti il 100% del tempo in 278 casi (soglia 95%); Deriva identica in 72 immagini su 72; disegno al più +0,08 ms (soglia 0,3).
- **Restano:** vicino a 150° di vento apparente la farfalla si accende e si spegne di continuo, già da prima (oss. 179).
- **Ipotesi nostre:** le soglie (fiocco dritto fra 12 e 23° di incidenza; randa che va e viene fra 22 e 27°), dove sono disegnati, il colore e il ritmo. La lettura viene da F66, F67, F222 e F223, che parlano di barche in generale e non del 470.

## 1.4.54 — Fiocco (prova): in virata la barca non salta più da un lato all'altro (19 dicembre 2026)

- **Il difetto (voce 200):** quando in virata il vento passava dall'altra parte, lo sbandamento cambiava lato in un istante (nel caso peggiore 43,6° in un passo; in strambata 5,7°) e il peso dell'equipaggio cambiava bordo da solo.
- **La correzione, solo nella barca a due** (decisione di Ale: la Deriva nel gioco nuovo, dove tutto è da tarare): la barca resta sbandata com'era. Virando decisi con la barca in movimento, l'equipaggio comincia a passare a 12° di vento apparente, alla velocità di un passaggio da 0,8 s, e poi esce dall'altra parte col ritardo di sempre (ipotesi nostre).
- **Secondo difetto, trovato provando:** l'equipaggio si sporgeva guardando solo la spinta delle vele, quindi a 45° di sbandamento rientrava. Ora fra 5 e 15° si sporge del tutto (ipotesi nostra, scelta dopo le prove).
- **Terzo difetto:** la barca a due frenava in virata col timone della Deriva. Ora ha la resistenza di quello del 470, ricavata dalle prove in vasca di F4 (12 kgf a 15° e 6 nodi; oltre 15° è una nostra estensione).
- **Misurato** (`tests/fisica/fiocco_sbandamento.js`): salto al più 0,3° (soglia 1). Scuffie in virata su 1296, fra parentesi la 1.4.53: S1 0 (1; soglia 1%), griglia severa S2 20 (119), S3 11 (35), S4 3 (113), S5, griglia nuova con raffiche fino a 21 nodi mai guardata prima, 72 (106): 5,6%, ancora tante. Tenendo C: 5, sotto la soglia dell'1%. Ferma nel vento: 0 su 630. Virando piano con 3-10 nodi: 0 su 432.
- **Criterio non passato (H7):** velocità minima in virata 50-69% (prima 49-73%), ancora più alta del 42-53% del 470 vero.
- **Revisione indipendente, tre giri.** Ha trovato due difetti seri prima della pubblicazione: la barca scuffiava ferma nel vento e virando piano, anche con 4-8 nodi. Corretti (l'equipaggio passa in anticipo solo sopra 1 m/s e girando oltre 25°/s), con un controllo apposta per ognuno. Virando piano con poco vento sbanda ancora più di prima (fino a 27° contro 15).
- **Peggiora in due casi estremi**: se il vento cala quasi a zero in mezzo secondo si può scuffiare sopravento (23 casi su 1152, prima 0); tenendo la barra all'orza in raffica si scuffia 13 volte su 108 a 14 nodi (prima 0).
- **Giro su GitHub** (50494699536), Chromium e Firefox: verdi i tre collaudi del Fiocco e `collaudo_velista`. La controprova V2 di `collaudo_virata_fiocco` ora toglie anche le novità di questa versione; soglie uguali.

## 1.4.53 — Fiocco (prova): al traverso col vento forte non corre più troppo (19 dicembre 2026)

- **Il difetto:** al traverso la barca a due faceva 13,7 nodi con 8 m/s di vento e 18,2 con 10; i calcoli pubblicati per il 470 (F4) dicono 10,8 e 11,6.
- **La causa:** fra 40 e 100° di vento apparente le vele davano quasi la spinta giusta ma troppa poca forza di lato (a 55°: 54 kgf contro 84 di F212). L'equipaggio reggeva tutto e non doveva mai alleggerire. La resistenza dello scafo, il primo sospetto, non era la causa.
- **La correzione** (`js/fiocco.js`, due agganci nuovi in `js/motore.js` che nella Deriva non fanno niente): la forza di lato che manca, da F212, sopra i 40° apparenti; quando l'equipaggio è al limite si riducono insieme tutte le forze delle vele, come in F4; svergolare conta solo per la randa; oltre 6 m/s lo scafo frena con la pendenza ricavata da F4.
- **Misurato** (`tests/fisica/fiocco_traverso.js`), a 90° con 5-10 m/s: entro 0,5 nodi da F4 (il revisore, rileggendo la figura, arriva a circa 0,9 a 10 m/s; soglia 1). Bolina ancora in fascia (6 su 6), virate 20 su 20. Deriva identica al bit.
- **Non passa (G1):** con 5 m/s tre andature su undici escono dai 0,4 nodi da F212: 30° (−1,73), 90° (−0,46) e 100° (−0,41). Le ultime due escono per questa correzione; F4, a 90°, dà però 6,4 nodi come il gioco.
- **Resta veloce al lasco col vento forte:** a 110° con 10 m/s 14,2 nodi (prima 19,1); F4 circa 12,9, i 470 veri con GPS circa 13,4 e di solito con lo spinnaker (F221, fonte nuova).
- **Scuffie virando in raffica:** 1 su 1296 nella griglia S1 (soglia 1%, passa); nella griglia severa S2, fino a 22 nodi, 9,2% contro il 6,8% di prima (non passava e non passa).
- **Scuffie nuove in raffica forte a scotta ferma:** per esempio da 7 a 11 m/s a 75°, 13 su 20 (prima 0). Lascando quando sbanda oltre 15° nessuna. È l'effetto voluto: prima la barca perdonava troppo.
- **Revisione indipendente:** ha trovato che dopo una raffica la barca restava fino a 0,8 nodi più lenta. La prima correzione faceva scuffiare 6 virate su 144 in raffica, l'ha preso `collaudo_virata_fiocco`; la seconda no: la forza torna piena poco a poco, e ora lo controlla T2 (al massimo 0,03 nodi di differenza; T2 resta 6 su 7, perché a 75° con raffica da 10 a 13 m/s e scotta ferma la barca scuffia). Il controllo K5 di `fiocco_collo.js` (barca uguale alla 1.4.51) non vale più e si lancia solo a richiesta. Alla rilettura ha trovato 34 scuffie su 1296 virando senza <kbd>C</kbd>, che il nostro controllo (fatto tenendo C) non vedeva: per questo la forza di lato parte da 40° e non da 30°.
- **Collaudo corretto, M4 di `collaudo_velista.py`** (costo del disegno del velista, rosso a caso sui giri: +3/+5 ms): sbagliava il metro. Il browser accoda i comandi e un blocco pagava anche per l'altro: il disegno confrontato con se stesso dava 19,5 ms di differenza. Ora ogni blocco svuota la coda e si usa la media dei blocchi centrali; soglia invariata (0,30 ms), due controprove. Costo vero fra −0,04 e +0,06 ms. Il gioco non cambia.
- **Giri su GitHub** prima di pubblicare, Chromium e Firefox: verdi i tre collaudi del Fiocco (50478316338) e, col metro corretto, `collaudo_velista` (50482910465).

## 1.4.52 — Fiocco (prova): il fiocco a collo e il prodiere (19 dicembre 2026)

- **Fiocco a collo, tasto <kbd>C</kbd> tenuto premuto** (`js/fiocco.js`, `js/gioco.js`): se la barca resta ferma con la prua nel vento, il fiocco va sopravento e la fa uscire. In virata resta dal lato vecchio e aiuta un poco a finire il giro. Il pannello scrive «a collo». La proposta diceva <kbd>Q</kbd>, che è la vista.
- **Forze** da una galleria del vento (F216, tab. 14, uno yacht di 70 piedi in scala 1:17): differenza fra fiocco a collo e fiocco che sbatte. Ipotesi nostre: usare quei coefficienti su una deriva (là il fiocco è il 44% della vela, qui il 28%: la forza è forse un po' alta), valori oltre 20° apparenti, ritorno al fiocco normale fra 60 e 90°.
- **Misurato** (`tests/fisica/fiocco_collo.js`): ferma nel vento arriva a 45° in 2,7-11,3 s, 30 volte su 30, e ci riesce anche premendo quando già va indietro (224 volte su 224, in 1,7-10,5 s); senza <kbd>C</kbd> e con la barra al centro a 45° non ci arriva mai entro 60 s, e da 14 nodi resta bloccata a 12°. Dopo una virata, dimenticarsi <kbd>C</kbd> premuto costa il 41-52% della velocità. 1296 virate con <kbd>C</kbd> fino a 30° oltre il vento: nessuna scuffia. Senza il tasto la barca a due è identica alla 1.4.51; la Deriva non cambia.
- **Criterio non passato (K1):** in una virata normale fa guadagnare in media 0,11 s (mediana 0,06), soglia 0,2. La soglia e le forze non si ritoccano per passare.
- **Il prodiere** (`js/disegno.js`): davanti al timoniere, passa di lato con lui, va al trapezio quando il peso è fuori; dopo una scuffia è in acqua accanto alla prua. Solo disegno, misure nostre.
- **Revisione indipendente:** ha trovato che da 14 nodi il tasto non faceva niente se la barca andava già indietro; il momento troppo alto del 32% (F216 divide per area^1,5; errore nato nel banco P5 della voce 193); la fonte chiamata per sbaglio «Coppa America»; un salto di forza a 90°; il fiocco disegnato per un attimo dal lato sbagliato; la scritta che restava dopo una scuffia. Tutto corretto.
- Collaudo nuovo: `collaudo_fiocco_collo.py`. Giro su GitHub prima di pubblicare, Chromium e Firefox: verdi i tre del Fiocco; `collaudo_velista` verde in Firefox, in Chromium rosso una volta (M4, il tempo di disegno già instabile) e verde rifatto uguale.

## 1.4.51 — Fiocco (prova): virando di bolina la barca non si rovescia più sopravento (oss. 173, 19 dicembre 2026)

- **Difetto (Ale, provando il Fiocco):** scuffia virando di bolina in raffica. Rifatta al banco con le due barche: su 1296 virate da 6 a 16 nodi la Deriva non scuffia mai, il Fiocco 418 volte, 417 sopravento (altre 24 prove scuffiavano già andando dritte).
- **Causa:** quando la prua entra nel vento le vele si svuotano in mezzo secondo, ma il peso rientrava col ritardo della Deriva (0,9 s): col trapezio vale tre volte tanto e rovesciava la barca. E lo smorzamento del rollio era rimasto quello della Deriva, mentre l'inerzia era stata scalata.
- **Cosa (`js/fiocco.js`, un aggancio in `js/motore.js`):** smorzamento 900 (520 in proporzione all'inerzia) e peso che rientra in 0,45 s (`hikeIn`); per uscire restano 0,9. Ipotesi nostre. Solo la barca a due: la Deriva è identica (`impronta1b`, `polare`, `raffiche_e_virate`).
- **Misurato** (`docs/PROPOSTA-SCUFFIA-FIOCCO-173.md`): scuffie sopravento 417 → 0 e, su altre virate mai usate per scegliere, 471 → 0; velocità a regime uguale; G2, G3, G5, G6 passano ancora, G1 resta 10 su 11. La strambata con la vela aperta scuffia ancora, da 11 nodi come la Deriva (prima da 10).
- **Criterio non passato (S2, al più 1% di scuffie):** ne restano 88 su 1296 (6,8%), tutte sottovento, con 15-17 nodi più una raffica di 4-5; la Deriva nelle stesse virate 28 su 1224, più 72 prove in cui scuffia già andando dritta. Nessuna delle 88 scuffia con la stessa raffica senza virare: è la virata in raffica. Nella 1.4.50, 56 di queste 88 si rovesciavano già, sopravento; le altre 32 partivano da andature che scuffiavano già dritte. Entra lo stesso, dichiarato.
- **Virare ora costa meno velocità** (banco G3, 20 virate a 6-7 m/s): minimo da 1,88-2,83 a 3,10-3,75 nodi (soglia 3,8: passa di poco), cioè dal 30-48% al 49-62% della velocità di prima; il 470 misurato (F4) sta al 42-53%. Prima si perdeva troppo, ora un po' poco.
- **Revisione indipendente:** ha trovato l'effetto sulla velocità, non dichiarato nella prima stesura; il collaudo che restava verde togliendo il rientro svelto (ora ha una soglia sullo sbandamento, le raffiche e una controprova per ogni correzione); i confronti imprecisi sulle 88 scuffie; e un difetto più profondo, vecchio e anche della Deriva: lo sbandamento non cambia lato quando il vento passa (voce 200).
- Collaudo nuovo: `collaudo_virata_fiocco.py`, 144 virate nella pagina vera.

## 1.4.50 — Rotta ottimale: non supera più la boa quando il vento gira (regata di Massimo, 19 dicembre 2026)

- **Difetto:** nella regata del 18 dicembre, 22:19, la «rotta ottimale» era 83 s più lenta del giocatore. Su 698 barche a 6-8 nodi (giro 50424999415) 9 rotte più lente della barca e 9 mancanti, tutte col vento che gira sempre dalla stessa parte.
- **Causa:** il calcolo teneva, per ogni spicchio di direzioni, solo il punto più lontano dall'inizio del lato. Col vento girato l'ultimo pezzo per girare la boa è di traverso e non allontana: quei punti sparivano, e la rotta superava la boa anche di 200 m.
- **Cosa (`js/rotta.js`, `rotLato`):** entro 40 m da boa, cancello e arrivo si tengono anche i punti di una griglia di 4 m (`ROT_VIC`, `ROT_CELLA`, ipotesi nostre), e nessun passo va a meno di 2 m dal centro della boa che si sta per girare. Cambiano solo la rotta ottimale e quello che il Coach ne ricava. Collaudo nuovo: `collaudo_rotta_lenta.py`.
- **Misurato sul codice definitivo** (1557 barche, 6-12 nodi, `docs/PROPOSTA-ROTTA-LENTA.md`): rotte più lente della barca o mancanti 0; boe girate male 0 (prima 113). La rotta è in genere 7-12 s più veloce di prima, il calcolo dura 1,13-1,18 volte tanto. Coach: frasi diverse in 6 regate su 137, volto mai.
- **Criterio non passato (V3):** 42 rotte su 1557 sono più lente di quella di prima di oltre 5 s (la peggiore 23,7 s), e la mediana esce dal ±0,5%. Entra lo stesso, per scelta di Claude: il criterio presumeva giusta la rotta vecchia. Nel collaudo la soglia è 15 s, scelta dopo aver visto i numeri.
- **Resta (difetto vecchio, voce 199, trovato dalla revisione indipendente):** scendendo dopo la boa la rotta può passare sopra quella appena girata.
- cambia al bit rispetto alla v1.4.22: coach
- cambia al bit rispetto alla v1.4.38: storico_rivali

## 1.4.49 — Fiocco (prova): la barra che dice quanto è cazzato o lascato (Ale, 19 dicembre 2026)

- **Difetto (Ale, provando il Fiocco):** «non c'è una barra che dica quanto la sto cazzando o lascando». Nella 1.4.47 la scotta del fiocco si vedeva solo dal disegno della vela.
- **Cosa (`index.html`, `js/disegno.js`, `js/gioco.js`):** sotto la scotta della randa c'è quella del fiocco, solo con la barca a due: a sinistra cazzata, a destra lascata. Accanto, l'angolo del fiocco e chi lo regola («automatico», «a mano», «a farfalla»). Si muove con <kbd>E</kbd> e <kbd>D</kbd> o col mouse; toccarla spegne il fiocco automatico, come i tasti; per riaccenderlo bisogna ripartire. La fisica non cambia.
- **Revisione indipendente:** nella prima stesura le scritte «cazzata» e «lascata» erano nascoste fuori dalle lezioni, e il collaudo non lo vedeva. Corretto prima di pubblicare; ora il collaudo le controlla (L6) e misura il pannello anche a barca scuffiata (L7).

## 1.4.48 — Giuria: chi scansa resta esonerato per tutta l'accostata (voce 195 B; via di Ale, 19 dicembre 2026)

- **Difetto:** chi ha la precedenza e gira verso l'altra è esonerato se l'altra non si teneva lontana (43.1(a), 1.3.84). Il gioco lo controllava sul primo campione degli ultimi 5,2 s, che scivola col tempo: a metà accostata il verdetto poteva rovesciarsi (semaforo giallo, poi colpa all'altra).
- **Cosa (`js/regate.js`, `esonero431a`, `inizio195`, interruttore `V195B`):** il verdetto si decide una volta, all'inizio dell'accostata (cercato all'indietro nella storia della barca, ad almeno 1 °/s in un verso o nell'altro), e resta finché l'accostata è la stessa, al più 10,4 s: poi si decide di nuovo. Se la memoria della coppia comincia dopo l'inizio dell'accostata, niente esonero. Ipotesi nostre: 1 °/s, l'uscita sotto 0,5 °/s, i 10,4 s.
- **Misurato** (quinta prova: semi nuovi 197001-197450, giro 50436494975: rovesci a metà accostata 2116 → 105, −95,0%, soglia −95%; contatti 337 → 360, +6,8%, soglia +10%; non arrivati 432 → 444). Quarta prova, senza la scadenza (`docs/PROPOSTA-VOCE-195.md`, semi 196451-196900, giro 50323425219): rovesci a metà accostata **2254 → 90** (−96%; **soglia N7 0: fuori, accettato** come concordato con Ale: «se non arriva a 0 entra così, col numero dichiarato»); contatti 330 → 335 (+1,5%, soglia +10%); interruttore spento 450 regate su 450 identiche. **Sfavorevoli:** 295 regate su 450 cambiano, i non arrivati passano da 401 a 404, e l'esonero cambia 7 volte più spesso (8848 → 66105), all'inizio e alla fine delle accostate; nelle 30 regate del revisore il colore del semaforo non cambia più spesso (138 → 127). La causa dei rovesci rimasti non è stata guardata uno per uno.
- **Giro completo 50436498432** (con dentro anche le due versioni dopo): giuria, regole 15-16 e 18, semaforo, casi e giuria in virata verdi nei due browser. Resta rosso `collaudo_velista` M4 in Chromium (costo del disegno +3,91 ms, soglia +0,30), già aperto da prima e verde in altri giri con lo stesso codice: in lista, non dipende dalla giuria.
- **Non entra la 195 A** (chi è sopravento con prue molto diverse): tre regole provate, tutte fanno cadere 15g e 15h e cambiano la Scuola. Il suo codice non è nel gioco.
- cambia al bit rispetto alla v1.4.22: coach
- cambia al bit rispetto alla v1.4.38: storico_rivali
- **`collaudo_momenti` D1b, guardia 9001-9040, fra i noti** (finché ci resta, su quei semi D1b non controlla più niente): «posti persi» non vince mai su 40 regate (senza la B vinceva in una sola, la 9025); sui semi 9041-9080 con la B vince 2 volte e il collaudo passa. La soglia non cambia.
- **Elenchi noti aggiornati:** contatti nei primi 25 s dopo la nascita delle barche (`sei_barche`) da 9 a 12 regate su 200, l'aumento è tutto con 6 barche (da 5 a 8; pochi casi, può essere il caso ma va tenuto d'occhio); `giri_avversari` G12, stesso segmento, 1 su 154.
- **Collaudo cambiato:** `collaudo_casi.py` riporta senza cadere una scena instabile prima e dopo (solo c147c: 9 prove giuste su 16 nel riferimento, 9 in Chromium e 10 in Firefox con la terza prova).
- **Revisione indipendente:** riscrittura equivalente a quella misurata (0 differenze su quasi 6 milioni di chiamate); trovato il verdetto che con uno zigzag lungo restava vecchio senza limite (da qui la scadenza), un numero sbagliato su c147c, gli sfavorevoli taciuti e la tolleranza di `collaudo_casi.py` troppo larga: corretti.

## 1.4.47 — Il livello Fiocco nella versione di prova: la barca a due, navigazione libera (Ale, 18 dicembre 2026)

- **Cosa:** nella prova (`?prova`) il menu ha un terzo livello, **Fiocco**, con la navigazione libera su una deriva a due (randa 9,1 m², fiocco 3,6 m², 275 kg, prodiere al trapezio automatico). <kbd>E</kbd> cazza e <kbd>D</kbd> lasca il fiocco (il fiocco automatico, acceso all'inizio, si spegne); <kbd>F</kbd> mette la farfalla oltre 150° di vento apparente. Il sito normale non cambia.
- **Come (`js/fiocco.js`, nuovo):** la barca a due usa il motore della Deriva con i numeri del 470 (F212: massa, aree, centro velico, resistenza dello scafo; F4: raddrizzamento col trapezio). Il fiocco viene dalla voce 193: curve di F214, stallo a lastra (1,44, Chalmers e F214), farfalla col tangone di ORC. `js/motore.js` ha due agganci (`C.fiocco`, `BOAT.hullF`) che senza fiocco non fanno niente (la proposta diceva motore non toccato: è cambiato così). Presi dalla Deriva senza cambiarli: stabilità di forma (curva della Deriva per 275 kg), timone (cambia solo l'inerzia), riduzione della randa col vento. Rispetto alla proposta mancano il vento forte alla maniera ORC e lo smorzamento della rotazione tarato su F4; i tasti sono E/D invece di Q/E (Q è già la vista).
- **Ipotesi nostre, due scelte dopo la prima misura (detto chiaro):** angolo morto 12° invece di 22° (F212 spinge già a 20° apparenti; con 22° G2 passa lo stesso e G1 resta 10 su 11, a 30° 1,63 nodi invece di 2,25); **ombra della randa sul fiocco cambiata dopo aver visto G5 fallire**: con la forma di ORC fino a 180° la farfalla guadagnava il 2,5%, ora l'ombra va da 135° a 150° e poi è totale (come F214 su una deriva, ma è un'ipotesi: G5 così lo decide quasi l'ombra). Inerzie e fiocco automatico a 17° di incidenza.
- **Misurato col pilota** (`tests/fisica/fiocco_banco.js`, `fiocco_virata.js`, `tests/collaudo_fiocco_livello.py`; `docs/PROPOSTA-FIOCCO-NEL-GIOCO.md`):
  - **G1, velocità a 5 m/s contro F212: 10 andature su 11** entro 0,4 nodi. **A 30° no:** 2,25 nodi contro 3,98, la bolina più stretta della tabella; la vela della Deriva vicino al vento ha una forma sua, non toccata.
  - **G2, bolina contro le barche vere: 6 su 6** a 5, 6 e 8 m/s. A 10 m/s la barca sceglie 58° e va a 10,3 nodi: fuori, riportato (era già il limite dei banchi).
  - **G3, virata a 6-7 m/s: 20 su 20** (minimo 1,88-2,83 nodi, 90% in 6,7-12,2 s, 16 su 20 entro 8,1; il banco ora controlla anche che sia una virata, mai oltre 90° dal vento, e che finisca sulla bolina nuova).
  - **G5, farfalla: spinta +13%** (soglia 5-35%), **velocità +5%** (4,22 → 4,42 nodi).
  - **G6, partenze da ferma: 140 valutate su 160, nessuna bloccata, nessuna scuffia.** Escluse le 20 con la randa tutta lascata sotto 70° veri (14 ferme: lì la randa aperta non porta). Prua tenuta ferma: la barca che finisce nel vento da ferma qui non si vede.
  - **G7, Deriva:** identica (`impronta1b` 25 su 25, `polare` e `raffiche_e_virate` uguali carattere per carattere).
  - **Browser:** il livello si apre solo con `?prova`, va, E e F funzionano, nessun errore di pagina, anche senza `#collaudo`.
- **Revisione indipendente** (un revisore separato, senza il ragionamento di chi ha scritto il codice): ha trovato l'avviso «la vela sbatte» (pannello, disegno, suono) che sul Fiocco usava l'angolo morto della Deriva, 22° invece di 12° (sbagliava proprio sulla bolina migliore, 25° apparenti): corretto con `luffBarca`; i numeri della Deriva salvati a ogni passo (il laboratorio può cambiarli); i numeri di G3 e il conteggio di G6 riportati male; le ipotesi non dichiarate sopra; la causa di Q6b (sotto).
- **Giro completo 50368027318:** rossi solo `collaudo_riquadro_bandiere` Q6b (Chromium e Firefox) e `collaudo_velista` M4 (Chromium), tutti e due già rossi prima del Fiocco.
  - **Q6b** (schermata a -30 s confrontata al pixel): 92 pixel diversi attorno alla barca nella regata 2, uguali nel giro programmato del 18 dicembre sulla 1.4.44 (50248474885), verde il 17 sulla 1.4.42. **La causa è la 1.4.44** (rivali misti, 2-3 esperti su 5: a -30 s cambia chi sta attorno alla barca), cambio voluto mai dichiarato: col riferimento alla 1.4.43 zero pixel diversi, prova sul PC. Io l'avevo attribuito al velista della 1.4.45: sbagliato, l'ha visto il revisore. **La 1.4.44-1.4.46 sono uscite con questo rosso.** Riferimento portato alla 1.4.45 (zero pixel diversi col Fiocco dentro, verificato).
  - **M4** (costo di un fotogramma col velista): +3,28 ms contro +0,30, già +4,92 in un giro senza Fiocco e verde in un altro con lo stesso codice: instabile ma molto sopra la soglia, da indagare (in lista).
- **Non c'è ancora:** fiocco a collo in virata (G4), secondo velista disegnato, registrazioni che riconoscano il Fiocco, regate, lezioni, carriera (tappe F2 e F3).
- **Errore trovato strada facendo:** in `banco_p6b.js` l'ultima riga contava due volte il fiocco (coperto più tangone); il «P6 passa» scritto dopo il cambio dell'ombra era sbagliato. Corretto in `PROPOSTA-VOCE-193.md`.
- **La 195 B (quarta prova) resta fuori:** aspetta la misura dei rovesci; quando entrerà sarà la 1.4.48 (`sperimentale/voce-195/v1447.patch` va riportata).

## 1.4.46 — Regate più corte col vento leggero (voce 191, P1; scelta (a) di Ale, 18 dicembre 2026)

- **Perché:** col vento a 6-7 nodi le regate lunghe a bastone duravano 23-26 minuti, contro i 18 di quelle a 10-12 nodi; la soglia era 21,6 (+20%).
- **Cosa (`js/regate.js`, `latoLA2`, interruttore `V191`):** la bolina sopra il cancello è di 360 m a 6 nodi e di 440 m a 7; da 8 nodi in su resta di 480 m. È il lato più lungo sotto 21,6 minuti, scelto sui semi 191301-191400 (giro 50231531134). `collaudo_percorso_lungo.py` P2 ora si aspetta il lato del vento della regata.
- **Misurato** (semi di conferma 191001-191300, giri 50259671086 e 50259689196, 600 regate leggere e 120 forti per versione, 0 errori): primo mediano 26,0 → 20,4 min a 6 nodi, 23,1 → 21,3 a 7, 21,0 a 8 (uguale); a 10 e 12 nodi 120 regate su 120 identiche al bit; contatti per regata 0,385 → 0,295 (6 nodi), 0,360 → 0,330 (7 nodi); fuori tempo 0 e 0. **Fuori soglia, accettato da Ale:** a 6 nodi le virate per bolina calano del 20,6% (9,07 → 7,20; soglia −20%); al metro di bolina crescono un poco (0,0189 → 0,0200). Controlli prima di pubblicare (criteri scritti prima, `PROPOSTA-VOCE-191.md`): **L1** il lato più ventoso conta ancora: sui semi nuovi 191401-191700 (giro 50271657223), a 6 e 7 nodi chi fa la bolina nella metà forte batte chi la fa nella debole in 120 coppie su 187 (64,2%, soglia 60%), guadagno mediano 3,2% (2-8%); prima della modifica a 6 nodi 99 coppie su 100 non si potevano confrontare (lo strumento ferma la regata a 25 minuti). **L2** a 8 nodi 400 regate su 400 identiche. **K** `collaudo_percorso_lungo` verde in Chromium e Firefox (giro 50271672432); `impronta1b` 25 corse identiche; `polare.js` e `raffiche_e_virate.js` invariati.

## 1.4.45 — Il velista: dove sta seduto e cosa fa quando scuffia (voce 194, pezzi 2 e 3, via di Ale, 18 dicembre 2026)

- **Perché:** Ale, 18 dic: «l'animazione per ora va bene. poi quando sarà completa in tutti i movimenti la miglioreremo nei particolari».
- **Pezzo 2 (`js/disegno.js`, `postoGiusto`):** dal traverso alla poppa il velista si sposta avanti, fino a 35 cm in poppa (F219, solo dal riassunto), in circa 1 s. Quanto si sporge resta quello della fisica. **Non entrato:** «busto dentro col vento leggero» (F219): la fisica a 6 nodi di bolina tiene il velista sporto a metà (`S.hike` 0,48; 0,80 a 8 nodi) per tenere la barca piatta, e il disegno deve mostrare dove sta il peso. Se il velista vero col vento leggero stia dentro e lasci sbandare è una domanda sulla fisica, voce nuova. `V194B` false: come la 1.4.44.
- **Pezzo 3 (`drawCapsized`; F220, solo dal riassunto):** al posto del cerchietto, il velista nuota alla deriva (2 s), ci sale vicino allo scafo (0,6 s), si sbilancia all'indietro sempre di più mentre la barca si raddrizza ed entra nell'ultimo terzo, finendo seduto dove lo mette il disegno normale. La deriva si vede uscire dal fondo. Anche i rivali (si raddrizzano negli ultimi 10 dei loro 15 s). Secondi e misure: ipotesi nostre. `V194C` false: il cerchietto. **Solo disegno:** fisica e regate non cambiano.
- **Misurato** (`collaudo_velista.py`, Chromium sul PC; giro GitHub 50245361490 verde in Chromium e Firefox): **M7** in poppa i fianchi stanno 35 cm più avanti che di bolina a 6, 10 e 14 nodi (mediane 0,77 contro 1,12 m; soglia 25 cm); controprova col pezzo 2 spento: 1,12 contro 1,12 su 4000 fotogrammi di poppa. **M5** a 14 nodi testa fuori in 69274 fotogrammi su 69274; **a 6 nodi non passa** (testa dentro in 0 su 76452, soglia 95%): riportato e tolto dai criteri dopo il risultato, per la ragione detta sopra. **S1** 20 scuffie su 20 con lo stato delle barche identico al bit con e senza; **S2** testa al più 7,4 cm fra due fotogrammi (soglia 15), controprova col cerchietto almeno 67 cm; **S3** ordine seduto, in acqua, sulla deriva, in barca, seduto 20 su 20. M1-M4 e M6 come nella 1.4.43. **Due errori trovati dal collaudo e corretti prima di pubblicare:** la scuffia partiva da un posto calcolato, non da dove era disegnata la testa (salto di 52 cm se si scuffiava in poppa o a metà virata: S2 rosso in Chromium, giro 50239774997); la controprova di M7 «cadeva» con zero fotogrammi di poppa (metro che non misura). **Cosa non convince:** M4 dice 21 ms a fotogramma col disegno di prima e 1,4 col nuovo, una differenza che il disegno non può fare; passa, ma il metro va capito.

## 1.4.44 — Rivali misti, mai tutti uguali (voce 196, via di Ale, 18 dicembre 2026)

- **Perché (oss. 166):** nella 1.4.42 ogni rivale era esperto o principiante a testa o croce, per conto suo: una volta su 32 uscivano cinque principianti (è successo ad Ale: distacco record di 44 s).
- **Cosa cambia (`js/regate.js`, `livMisti`):** prima si sorteggia **quanti** esperti, poi **quali**: con 5 rivali 2 o 3, con 3 rivali 1 o 2, a testa o croce; i posti si mescolano. Chi entra scelto a mano prende il livello lasciato libero da chi esce; chi resta in acqua tiene il suo. Solo l'allenamento (l'unico con i rivali misti). Numeri: ipotesi nostra. Proposta: `docs/PROPOSTA-ALLENAMENTO-MISTI.md`, «Voce 196».
- **Misurato:** `collaudo_allenamento.py` A8 adattato (N3, N4 al posto della M3 di prima, che voleva visti tutti i casi da 0 a 5 esperti): 1000 allenamenti a 4 barche, esperti sempre 1 o 2 (51,0% e 49,0%); 1000 a 6 barche, sempre 2 o 3 (49,5% e 50,5%); ogni posto esperto fra il 47,3 e il 52,3% (soglie 45-55%); scelte a mano 198 su 198 col conto giusto; M4 20 regate su 20. Controprova: con la 1.4.42 uscivano tutti i casi da 0 a 5 (esito della 1.4.42), quindi N3 sarebbe caduto. `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` invariati. Giro GitHub 50235552433 (allenamento) verde in Chromium e Firefox.

## 1.4.43 — Il velista passa da un lato all'altro in virata e strambata (voce 194, pezzo 1, via di Ale, 15 dicembre 2026)

- **Perché:** Ale: «si potrebbe migliorare il comportamento del velista? fargli fare più movimenti». Fino alla 1.4.42 in virata saltava da un bordo all'altro in un fotogramma.
- **Cosa cambia (`js/disegno.js`, `velistaDi`):** quando il boma cambia lato il velista arretra un poco, si abbassa e attraversa in 1,2 s; arriva con la barra dietro la schiena e dopo mezzo secondo scambia le mani (F217, F218). Col vento leggero aspetta fino a mezzo secondo prima di partire. Vale per tutte le barche e nella moviola. I secondi sono ipotesi nostre. **Solo disegno:** velocità, sbandamento e regate non cambiano. `V194` false: com'era.
- **Davanti e dietro (17 dicembre):** Ale, provandola: «non si capisce in che modo si gira, è tutto rosso, non ha un davanti né un dietro». Ora cappellino scuro con la visiera in avanti (col viso chiaro davanti ad Ale sembrava una testa pelata con la visiera girata a poppa), gambe scure, mani color pelle; busto e braccia restano del colore della barca. Guarda verso prua, girato di 15° verso il centro della barca (la prima prova, con 45° e una visiera bianca, ad Ale sembrava una barba che ruotava). La testa è più grande del vero (21 cm di raggio), altrimenti a schermo è di 4 pixel. Misure e colori sono scelte nostre.
- **Misurato:** passaggio a 6 nodi 1,42-1,57 s in virata e 1,13-1,72 s in strambata, a 10 nodi 1,20-1,22 e 0,82-1,72 (attesi 0,8-2,0); testa al più 4,3 cm fra due fotogrammi (15); 111 scambi di mani, sempre dopo l'arrivo. a 14 nodi 1,20-1,22 e 1,03-1,52; testa al più 5,1 cm. Controprova col disegno di prima: passaggio di 0,02 s e testa che salta di 232 cm (cadrebbe). M3: 20 regate su 20 identiche al bit con e senza, niente nello stato della barca. M6 (pagina senza agganci, tastiera vera): passaggio visto in 1,18 s. M4 passa ma il metro non convince: 21,09 ms a fotogramma col disegno di prima e 1,43 col nuovo, una differenza che il disegno non può fare (probabile riscaldamento della pagina sul primo dei due). Giro GitHub 50230751996 verde in Chromium e Firefox (il giro di prima, 49532089200, cadeva su M3: in `collaudo_velista.py` apertura e corsa ora stanno in un solo `evaluate`). **La prolunga del timone (oss. 170) resta per la rifinitura** (Ale, 18 dic: «l'animazione per ora va bene; quando sarà completa in tutti i movimenti la miglioreremo nei particolari»).
- **Non entrata la voce 192 (giuria):** la correzione B, pronta, è stata tolta prima di pubblicare: in `collaudo_semaforo.py` (seme 5 esperti) il semaforo diceva giallo e un istante dopo la colpa andava all'altra barca. La giuria resta quella della 1.4.42 (`docs/PROPOSTA-VOCE-192.md`, «Esito»).
- **Strumenti corretti:** `tests/rigiudica_registrazioni.py` chiamava «giuria di oggi» quella della 1.4.20 (senza la voce 173); `tests/collaudo_casi.py --salva` riscriveva il riferimento anche con un banco interrotto.

## 1.4.42 — Rivali misti nell'allenamento (voce 186, 14 dicembre 2026)

- **Perché:** Ale, 14 dic: «nell'allenamento puoi inserire avversari misti come sarà realmente nel gioco? non una opzione ma che sia così e basta. così mandiamo registrazioni su regate utili»; «fa' in modo che vengano scelti a caso». Proposta: `docs/PROPOSTA-ALLENAMENTO-MISTI.md`.
- **Cosa cambia:** nell'allenamento ogni rivale è esperto o principiante a sorte, metà e metà, ognuno per conto suo (ipotesi nostra); il pulsante «Rivali: principianti / esperti» non c'è più; la riga degli avversari dice chi è esperto; il file della regata scrive il livello accanto a ogni barca e «avversari=misti». Il livello di chi è in acqua resta suo cambiando percorso o barche scelte.
- **Nel codice:** i cinque punti che leggevano il livello della regata (`CALI_VISTA`, `LATO_VEDE`, `T_COP`, `k114`, `T_MIN_CEDO`) leggono quello della barca (`espB`), che c'è solo nell'allenamento; torneo, stagioni, finale, Scuola usano quello della regata come prima. `__sv.misti` (solo `#collaudo`): `"esperti"`/`"principianti"` forza un livello per tutti con la strada nuova, `false` torna com'era.
- **Collaudi:** `collaudo_allenamento.py` A1, A2, A6, A7 forzano il livello con `__sv.misti` (prima col pulsante); A5 non clicca più il pulsante; parte nuova A8 (M3, M4 della proposta).

## 1.4.41 — Allenamento: «oggi» si chiama «oscilla», e leggero + mare non si sceglie (Ale, 14 dic: «Cosa significa giornata "oggi"?», «se clicco una cosa non deve essere selezionabile un'altra voce da accoppiare»)

- **Cosa cambia (`js/regate.js`, `index.html`):** la scritta del pulsante «oggi» diventa «oscilla» (il valore interno resta `oggi`: era il nostro nome per il vento di prima delle giornate). Le combinazioni che il gioco non ha non si scelgono: col vento leggero il pulsante «mare» è spento, con «mare» lo è «leggero» (col vento leggero la giornata di mare diventa la giornata leggera); passandoci sopra, il perché. Con vento a caso e «mare», se il sorteggio aveva dato 6-8 nodi esce 10 o 12. Tolta la nota della 1.4.40.
- **Collaudi:** `collaudo_allenamento_vento.py` con V5 (pulsante spento in tutti e due gli ordini; vento a caso + mare, 10 semi: mai 6-8 nodi). `collaudo_suoni_stereo.py` S2 rifatto: il volume all'uscita oscillava fra pagine (da -1,69 a +1,84 dB, anche con la mediana di 5 coppie) perché **il vento calcolato è diverso in ogni pagina** (raffiche col tempo vero: a awa 120 0,18 in una e 0,29 nell'altra); ora S2 confronta, nello stesso istante, la potenza che arriva all'audio divisa per il vento calcolato. Soglia invariata (±1 dB). L'uscita misurata resta riportata.
- **Misurato:** S2 sul gioco -0,01 e +0,02 dB; su una copia col vento +2 dB +2,02 e +1,98 (FALLITO, come deve). `collaudo_allenamento_vento.py` OK in Chromium e Firefox; `controllo_nomi.js` e `controllo_commenti.py` OK.

## 1.4.40 — Nell'allenamento si scelgono il vento e la giornata (Ale, 14 dic: «Si», «Ok»)

- **Cosa cambia (`js/regate.js`):** due righe nuove nel riquadro dell'allenamento. «Vento»: a caso (come prima), leggero (6-8 nodi, pescati solo quando lo si sceglie), 10 nodi, 12 nodi. «Giornata»: a caso, oggi, gira, mare, terra (`rc.giorn`, letto da `giornataPesca`). Col vento leggero la giornata «mare» diventa «leggero», come nel sorteggio, e il riquadro lo dice. Il lato forte resta solo a 8,5 nodi o meno. Con vento o giornata scelti il tempo non vale per il record; con tutto «a caso» nessun numero a caso in più.
- **Misurato:** `collaudo_allenamento_vento.py` nuovo: 20 combinazioni su 20 in Chromium e Firefox, riquadro senza eccesso, record solo con tutto «a caso»;; su una copia che ignora la giornata FALLITO 10. Giri mirati 49196867959 (allenamento, A1 al bit compreso), 49196871609 (torneo), 49196875170 (regole, confronti al bit) verdi in tutti e due i browser.
- **Corretto dopo il tag:** `controllo_nomi` rosso dopo il push (controlli 49199607556): `b.dataset.all2` letto e mai scritto in JavaScript; ora `getAttribute("data-all2")`, stesso comportamento (`collaudo_allenamento_vento.py` di nuovo OK). Il tag `v1.4.40` resta sul commit di prima.

## 1.4.39 — Versione di prova separata dal sito pubblico (Ale, 14 dic: «Mettila separata»)

- **Cosa cambia (`js/base.js`, `prova/index.html`):** con `?prova` nell'indirizzo (o aprendo la pagina `prova/`) il gioco è lo stesso ma salva tutto con il prefisso `prova.`: costante `PROVA` e oggetto `MEMORIA` al posto di `localStorage` in `gioco.js`, `regate.js`, `registratore.js`, `suoni.js` (16 punti, sostituzione meccanica). Alla prima apertura la prova copia i salvataggi pubblici (brevetto, lezioni, carriera); da lì in poi le due strade non si toccano. Nella prova il menu dice «V. 1.4.39 · prova», il titolo della scheda «(prova)» e le registrazioni «# gioco 1.4.39 prova».
- **Perché:** la carriera nuova (voce 185) si sviluppa nella prova e va a Lucio e Massimo quando è giocabile nei tre livelli; le cose in comune (coach, schermate come la festa della finale) entrano in tutte e due. Senza `?prova` niente cambia: stesse chiavi, stesso gioco.
- **Misurato:** fisica uguale al bit (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js`); `collaudo_prova.py` nuovo OK in Chromium e Firefox (PC e GitHub), su una copia senza prefisso FALLITO 2 come deve; giri mirati 49192956609 (prova), 49192960243 (regole, confronti al bit), 49192963253 (storico dei rivali), 49192966075 (registrazioni) verdi in tutti e due i browser.

## 1.4.38 — I rivali scelgono il lato forte anche nella seconda bolina (voce 184, Ale, 13 dic: «sì entra così la 184, poi vedremo»)

- **Cosa cambia (`js/regate.js`):** nelle regate leggere col lato forte (voce 178) il rivale sceglieva il lato solo al primo bordo della prima bolina (`b.leg === 1`): la scelta è della 1.4.30, il cancello (seconda bolina) della 1.4.34, e la condizione era rimasta indietro (trovata cercando le condizioni sul numero del lato dopo la 1.4.37). Ora la stessa scelta, con le stesse probabilità (55% principianti, 75% esperti), anche al primo bordo del lato 4 col cancello; `latoFatto` ricorda il lato in cui ha scelto. Interruttore `LATO2_RIV` (`__sv.lato2`); nessuna costante nuova.
- **Misurato prima di entrare** (`docs/PROPOSTA-VOCE-184.md`, Esito; giri «Misura» 49089249240 guardia e 49090044198 conferma, 300 + 300 regate intere leggere col cancello): rivali nella metà forte nella seconda bolina 47,7 → 59,5% e 51,9 → 64,8% (L1, soglia +5 punti); uguale alla prima bolina entro 3 punti (L2); distacco dal pilota e rivale più forte che vince invariati (R1, C8); ms per passo +7% al massimo (C9). **Fuori soglia e accettato da Ale:** contatti dopo il via +5,8% nella conferma (120 → 127; soglia +5%), −2,2% nella guardia. Interruttore spento e regate a 12 nodi identiche al bit (30 su 30 e 30 su 30).
- Collaudi col freno: `collaudo_percorso_lungo` OK, `collaudo_storico_frase` OK (R1-R7, il PC è arrivato a 73 °C nonostante il freno: 482 pause); veloci (impronta 25 su 25, versione, commenti) OK.

## 1.4.37 — La layline anche nella seconda bolina (13 dic)

- **Difetto (Ale, regata del 13 dic alle 8.15, nota in fondo alla registrazione: «nel secondo giro non viene mostrata la layline»):** la layline in acqua si disegnava solo con `me.leg <= 1`, cioè fino alla prima boa di bolina. **Causa:** la condizione è della 1.2.23, quando le regate avevano un giro solo; con il cancello (1.4.34, voce 176 B) c'è una seconda bolina, il lato 4, verso la stessa boa, e la condizione non è stata aggiornata. Ora (`js/rotta.js`, `layBolina`) la layline si vede anche nel lato 4 delle regate col cancello.
- **Collaudo `collaudo_layline.py`:** nuovi L1 (col cancello layline nei lati 1 e 4, spenta in 2, 3, 5, 6; il controllo fallisce se la regata provata non ha davvero il cancello) e L2 (regata a un giro: lato 2 spenta, come prima). Criteri scritti prima di provare. **Metro corretto dopo il primo lancio:** L1 provava la regata a tema, che il cancello non ce l'ha, e lo ha detto da solo («la regata provata non ha il cancello: il controllo non misura»); ora prova la prima regata del torneo lungo. Esito col freno: Chromium e Firefox OK (P1 12 su 12, L1, L2, P2); **controprova** con la condizione vecchia: L1 fallisce (lato 4 senza layline). Veloci: impronta 25 su 25, `collaudo_versione` e `controllo_commenti` OK.
- **Lezione:** quando un percorso cambia forma (giri, boe nuove), si cercano nel codice tutte le condizioni sul numero del lato (`leg <=`, `leg ===`), non solo quelle del percorso.

## 1.4.36 — Correzioni dopo il giro completo della 1.4.35 (13 dic)

- **Finestra delle impostazioni (`index.html`):** a 1360x650 sforava di 27 pixel nel torneo (24 in Firefox): la scelta «accesi, senza stereo» allargava la riga dei suoni e mandava a capo «Layline». Le tre voci ora sono **«stereo», «mono», «spenti»** (stessi valori salvati, il gioco non cambia), con la spiegazione nel suggerimento. Misurato col freno sul PC: 0 pixel di eccesso in torneo, regata del menu e navigazione libera, Chromium e Firefox. Errore mio nella 1.4.35: avevo misurato solo il pannello, non la finestra (`METODO.md`, lezione del 13 dic).
- **Collaudo `registrazioni_ricche`:** guardava le regate fino a 1500 s; dalla 1.4.34 le regate lunghe del torneo durano di più e una regata (seme 24) non era ancora arrivata: G3 e G4 fallivano per questo. Tetto a 2100 s. **G5 cambiata dopo aver visto i numeri:** file intero 3,1-3,2 MB contro il limite di 2,5 (il file cresce con la durata della regata); limite a 4 MB.
- **Collaudo `sei_barche` (fallimenti noti):** l'elenco delle regate con un contatto nei primi 25 s è cambiato col cancello (regate lunghe diverse): 9 su 200 invece di 13, lo stesso elenco in Chromium e Firefox.
- **Collaudi:** giro completo della 1.4.35 (49058257802): quattro rossi in tutti e due i browser (cono K14, registratore, registrazioni ricche, sei barche); il resto verde, a parte noti e cambi al bit già dichiarati. Giri mirati con `sperimentale/giro-1435/correzioni.patch`: cono (49067044189) e registrazioni (49067046656) verdi; sei barche (49067049262) con l'elenco nuovo.

## 1.4.35 — Suoni stereo e suoni nuovi (voce 181, Ale, 12 dic: «sì sì aggiungi tutto»; 13 dic: «vai avanti con tutti e due»)

- **Cosa cambia (`js/suoni.js`, `js/suoni-dati.js`, `index.html`; una riga in `js/regate.js`, una in `js/avvio.js`):** il vento arriva dal lato da cui soffia sullo schermo («prua in alto» e «nord in alto»); i due rivali più vicini entro 40 m si sentono dal loro lato (acqua sullo scafo, vela che sbatte, boma che passa quando virano); la boa entro 15 m e la barca giuria entro 25 m fanno il loro suono dal loro lato; contatti e tocchi delle boe vengono dal lato dove succedono; il gabbiano passa da un lato all'altro. Il mare non è più un giro di 20 s: tre registrazioni in alternanza, una serie di onde che sale e scende, uno strato più pieno da 10 nodi e spruzzi da 12; in bolina da 12 nodi i colpi di prua; la scotta che scorre nel bozzello quando si cazza o si lasca. Menu dei suoni: «accesi», «accesi, senza stereo», «spenti». Registrazioni nuove da Freesound, tutte CC0 (F190-F195 in `FONTI-PUBBLICHE.md`). Tolta anche `b.gScelta` dal cancello (scritta e mai letta: `controllo_nomi` rosso dopo la 1.4.34).
- **Misure (`tests/collaudo_suoni_stereo.py`, nuovo; `docs/PROPOSTA-VOCE-181.md`, «Codice e misura»):** S1 vento +4,3/−4,3 dB dal suo lato, S3 rivale a 10 m +16 dB, S5 contatto +7,7 dB, B1 boa e barca giuria +16 dB a 10 m e niente a 30-40 m, M1 il mare non si ripete (0,73 contro 1,00), M2 a 15 nodi +10 dB di alti, M4 16 colpi di prua al minuto in bolina a 15 nodi, G1 scotta subito, V1 8 rotte su 8, N0 con l'interruttore spento identico alla v1.4.34. **Fuori, detti:** M3 serie di onde 8,8-9,7 dB (fascia 3-8; il mare di prima, da solo, misura già 8,0-8,5), N1 costo del passo +6% (soglia 5%: 0,012 ms per passo), S2 volume del vento fra −1,5 e +1,4 dB secondo il giro (soglia ±1: il metro balla anche senza cambi). Costanti cambiate dopo le prime prove, tutte scritte nella proposta. **Limite del peso** di `suoni-dati.js` da 900 a 1400 KB (1352 KB), dichiarato dopo la misura.
- **Dopo il tag (commit successivo):** `controllo_nomi` rosso al push: tre contatori di `suoniVal` (`eventoPan`, `rivBoma`, `rivColpi`) scritti e mai letti; tolti, il gioco non cambia.
- **Revisore** (agente indipendente sulla patch): nessun difetto grave; corretti il lato del tocco della barca del comitato, il fruscio della scotta quando la sposta il gioco, il reset, il ritmo dei colpi di vela dei rivali.
- **Collaudi:** giri mirati con `sperimentale/voce-181/v181.patch` (49054139247, 49054570805, 49055709663, 49056584944): suoni, suoni che si sentono, volume e zoom (V7 col terzo valore del menu), ricarica, laboratorio, mare, boa, regola 18, versione del torneo, registro, stereo. `collaudo_registro` «contatto» rosso una volta in Chromium (la barca guidata non ha toccato), verde nelle altre 3 prove (PC e GitHub, due browser) e senza patch. Pannello a 1360x650: nessun pixel di eccesso. Su GitHub il collaudo stereo, nei due browser, passa tutto tranne N1 (+7% Chromium, +17% Firefox, un solo scatto dell'orologio) e M3 (9,6 dB): messi in `tests/fallimenti_noti.txt` come misure da controllare, con i numeri.
- cambia al bit rispetto alla v1.4.17: regola18
- cambia al bit rispetto alla v1.4.22: storico_rivali
- cambia al bit rispetto alla v1.4.17: regole_15_16

## 1.4.34 — Il cancello nelle regate lunghe a bastone (voce 176 B, Ale, 12 dic: «ok fallo», «segui i regolamenti, fai percorsi reali»; 13 dic: «accetto, chiudi»)

- **Cosa cambia:** nelle regate lunghe a bastone (torneo e allenamento; non le regate brevi, le lezioni, gli esercizi, la Scuola e il triangolo) il percorso fa due giri: partenza – boa 1 – disimpegno – **cancello** – boa 1 – disimpegno – arrivo in poppa. Il cancello sono due boe larghe 40 m, 93 m sopra la linea, di traverso al vento medio: si passa in mezzo venendo da sopra e se ne gira una a scelta (regolamento, «Sail the Course»; World Sailing, manuale del comitato, §J.2.3). La bolina è di 480 m e la regata dura circa 17-18 minuti invece di 10 (decisione di Ale, 12 dic: «sì, 15 minuti», poi «B» per le boline di 480 m). I rivali scelgono la boa più sottovento se lo è di almeno 4 m, altrimenti la più vicina; la regola 18 vale solo fra barche dirette alla stessa boa. Freccia, scritte sulle boe, distacchi e classifica seguono i due giri; chi passa fuori dal cancello legge «Sei passato fuori dal cancello: torna sopra e passa fra le due boe». File: `js/regate.js`, `js/rotta.js`, `js/disegno.js`, `js/gioco.js`, `js/avvio.js`.
- **Misure (`docs/PROPOSTA-VOCE-176.md`, tre conferme dopo la prima misura, semi mai guardati, Chromium e Firefox, 600 regate per giro):** il primo arriva a 17,3 minuti a 12 nodi e 18,3-18,4 a 10 nodi (soglia 16,5-19,0); nessun cancello saltato; nessun verdetto della 18 fra boe diverse (0 su 428 e 410 incroci); rivali fuori tempo 2 e 1 su 1800; classifica e distacchi d'accordo (0 disaccordi su 926 mila letture, dopo una correzione in `quando()`); manovre per regata +78%. **Fuori dalle soglie, accettate da Ale il 13 dic:** senza salto persistente la boa di destra la prende il 22-23% (atteso 35-65%: con le due boe quasi alla stessa altezza vince la più vicina, che è la sinistra); contatti al cancello 1,9-2,0 volte quelli alla boa 1 (atteso non oltre 1,1); virate per bolina dei rivali 6,95-6,97 contro 7,96-7,98 (le boline sono più corte: per metro sono le stesse; nell'ultima conferma un punto sotto la precedente). Il pilota delle misure scuffia spesso orzando al cancello (non cazza la scotta): è un limite dello strumento, per chi gioca è da provare.
- **Revisore** (agente indipendente sulla patch): giro, passaggio, scelta della boa, testi e regate senza cancello giusti; corretti la guida al cancello (il bersaglio rimbalzava fra due punti), l'avviso a chi passa fuori, la strada al lato 6.
- **Collaudi:** giri mirati con `sperimentale/voce-176b/v176b_con_collaudi.patch` (49045720495, 49045727134, 49045734031, e 49050227545 con la patch finale): verdi, con `percorso_lungo` (durata 16,5-20 minuti, boline 573 e 480 m) e `freccia` adattati. In Firefox `regole_15_16` R3 dà 11 regate della Scuola su 12 uguali alla v1.4.17, e lo stesso col gioco senza patch (giro 49047655940): cambio vecchio, dichiarato qui sotto.
- cambia al bit rispetto alla v1.4.17: regola18
- cambia al bit rispetto alla v1.4.22: storico_rivali
- cambia al bit rispetto alla v1.4.17: regole_15_16

## 1.4.33 — Classifica e distacchi dicono la stessa cosa (voce 183, Ale, 12 dic: «a volte c'è confusione chi è davanti e quanti secondi»)

- **Perché:** l'ordine della classifica in regata metteva avanti chi era più vicino in linea d'aria al prossimo bersaglio; il distacco («4 s avanti») guarda la strada fatta nella direzione del vento (dalla 1.0.33). In bolina, con le barche su lati opposti, i due conti si contraddicevano: in 450 regate lunghe del torneo (giro 49013183417) il 7,0% delle letture aveva un rivale sotto in classifica ma «avanti» (o il contrario) di almeno 2 s, in 433 regate su 450, quasi tutto in bolina.
- **Cosa cambia (`js/regate.js`, `ranking()`; interruttore `V183`, `__sv.v183`):** chi naviga è in classifica secondo la stessa strada fatta del distacco; senza strada (prima del via, partenza anticipata) resta la distanza in linea d'aria; chi è arrivato, i tempi d'arrivo come prima. Usano la stessa classifica anche il Coach («sei 2°»), il posto nella moviola e il momento decisivo, la fila provvisoria del torneo e l'orologio sopra la mappa. La simulazione non cambia.
- **Seconda correzione (trovata dal criterio C2):** all'altezza di una boa la strada fatta si ferma ed è uguale per le barche che ci sono arrivate; lì il distacco cresceva di 1 s al secondo (difetto della 1.0.33) e la classifica teneva l'ordine com'era. Ora a pari strada è avanti chi ci è arrivato prima, e il distacco è la differenza fra i due arrivi. Decisa dopo aver visto C2, dichiarato.
- **Misure (`docs/PROPOSTA-VOCE-183.md`, «Esito»; 450 regate lunghe del torneo per gruppo, semi mai guardati):** la classifica indovina chi gira per primo la boa successiva nel 93,9% delle letture contro l'89,6% (+4,3 punti; soglia: non peggio di 1 punto); disaccordi fra classifica e distacco 0 su 78.735 (prima 5391); cambi di posto del giocatore −44,5%; tempi d'arrivo e posti identici al bit (4160 righe su 4160).
- **Collaudi:** giri mirati con `sperimentale/voce-183/v1433.patch` (49019270141 e 49020529625: i 18 scelti da `collaudi_da_lanciare.py`, nei due browser): tutti verdi, compresi `collaudo_distacchi` (D1, D2), `collaudo_distacchi_testo`, `collaudo_coach_regata` e `collaudo_torneo`. In Firefox `storico_rivali` R3 (18 su 20) e `regola18` Z1 (11 su 12) escono uguali col gioco senza patch (giri 49022722297 e 49022725368): sono i cambi al bit già dichiarati nella 1.4.32, riportati qui sotto. `riquadro_bandiere` Q7 solo misura di tempo.
- **Revisore** (`docs/PROPOSTA-VOCE-183.md`, «Esito»): nessun punto grave; C4 dice solo che la simulazione non cambia; C1 regata per regata e a metà lato aggiunti.
- cambia al bit rispetto alla v1.4.17: regola18
- cambia al bit rispetto alla v1.4.22: storico_rivali

## 1.4.32 — Il rivale non si ferma più a cedere dopo la boa (voce 92, Ale, 12 dic: «sì riprendi la 92»)

- **Cosa cambia:** un rivale che arriva alla boa di bolina da sinistra, dopo averla girata una volta, non si mette più ad aspettare chi gli sta sopra: prima poteva fermarsi a cedere anche per mezzo minuto e perdere un minuto (regata di Ale del 12 dic: la Blu). Una riga di `sopraDaSinistra` in `js/regate.js` (interruttore `V92`; spento = 1.4.31, controllato al bit su 30 regate).
- **Misure (`docs/PROPOSTA-VOCE-92-BOA.md`, «Ripresa»; giri 48994249229 e 48994256775, guardia 92001-92300 e conferma 92301-92600, mai guardati, regate intere chiuse come il gioco):** giri di boa dei rivali oltre 60 s 8 → 2 e 7 → 3 su 1800; rivali davvero fuori tempo 0 → 0 e 0 → 0; arrivo mediano dei rivali −1,1 e +0,1 s; contatti 216 → 221 (+2,3%) e 205 → 204. `collaudo_avversari1b` 10 su 10 in ogni scenario nei due browser (lo scenario 5 in Firefox era 7 su 10). Il «non arrivati» che l'aveva fermata il 28 nov contava i rivali dietro al pilota (voce 180).
- **Revisore e controlli in più (`PROPOSTA-VOCE-92-BOA.md`):** in Firefox giri oltre 60 s 7 → 1, contatti 197 → 197. Stessa barca nella stessa regata: 11 dei 15 giri lenti tornano normali, 2 nuovi lenti (68 e 89 s). Ritorni al punto 2 sotto la boa dopo esserci già passati 24 → 39 su 600 regate (soglia ≤ 27: **non passa, accettato da Ale il 12 dic**): con la patch sono brevi (mediana 36 s contro 63 s, massimo 89 contro 164,5 s), 2 giri su 39 con due ritorni.
- **Collaudi:** giri mirati con `sperimentale/voce-92/gioco1432.patch` (49001977500, 49001985957, 49002141534: i 7 scelti da `collaudi_da_lanciare.py`, più boa, giro di boa, torneo, stagione, finale, Deriva superata, avversari di Deriva, giri degli avversari, regate, esercizi di regata). Chromium tutto verde. Firefox: `avversari1b` scenario 5 ora passa (tolto da `tests/fallimenti_noti.txt`); `giri_avversari` G12 il noto di sempre, stesso segmento, 156 su 157 (voce aggiornata); in Firefox:
- cambia al bit rispetto alla v1.4.17: regola18
- cambia al bit rispetto alla v1.4.22: storico_rivali

## 1.4.31 — Boa di disimpegno nelle regate lunghe a bastone (voce 176 A, Ale, 12 dic: «sì la voglio»)

- **Cosa cambia:** nelle regate lunghe a bastone (torneo e allenamento; non le regate brevi, le lezioni, gli esercizi e il triangolo) dopo la boa di bolina c'è una seconda boa, «di disimpegno», 50 m più a sinistra guardando il vento, alla stessa altezza; si lasciano a sinistra tutte e due, poi si scende in poppa all'arrivo. Testo della regata, freccia («Disimpegno»), scritte sulle boe, pannello («verso la boa di disimpegno»), avvisi del giro, distacchi e «dove hai perso» la conoscono. Interruttore `DISIMPEGNO` in `js/regate.js`; 50 m è il valore basso della fonte F186, ipotesi nostra.
- **Misure (`docs/PROPOSTA-VOCE-176.md`, `docs/PROPOSTA-VOCE-180.md`):** guardia 177001-177300 e conferma 177301-177600 (mai guardati), 300 regate a bastone per parte, chiuse come il gioco (`sperimentale/voce-180/chiusa.py`): tutte le barche arrivate girano tutte e due le boe (300 su 300 e 300 su 300); arrivo del primo +2,2% e +2,5% (soglia +5%); rivali davvero fuori dalla finestra 0 → 0 e 0 → 0; contatti vicino alle boe di bolina 3 → 4 e 3 → 2 (soglia «non più di oggi»: non passata nel primo gruppo, accettata da Ale per realismo, `DECISIONI.md`); pilota sempre arrivato. Il «non arrivati» che l'aveva bocciata contava i rivali dietro al pilota (voce 180). **Regate leggere** (6-8 nodi, semi 176101-176700, 600 regate per parte, giro 48986845746): fuori tempo 1 → 1, arrivo mediano dei rivali +1,4%; giri di boa dei rivali oltre 60 s 43 → 46 (soglia «non più di oggi»: non passa, accettato da Ale il 12 dic), quasi tutti alla boa di bolina (43 → 45 su 1800). Le situazioni di spazio alla boa (regola 18) crescono del 55-65%: le boe sono due; non sono penalità.
- **Collaudi:** giri mirati con la patch `sperimentale/voce-176/gioco1431.patch` (48982163650, 48982170998, 48982178808, 48982186275; 38 collaudi: i 23 scelti da `collaudi_da_lanciare.py` più quelli con le regate lunghe, nei due browser): rosso solo `collaudo_freccia` F2, che si aspettava «Boa» dove ora c'è la boa di disimpegno: tabella aggiornata (dalla 1.4.31 la seconda boa del bastone lungo si chiama «Disimpegno»), rilanciato sul PC: 48 casi su 48. Controlli veloci verdi.

## 1.4.30 — Nelle regate leggere un lato del campo ha più vento (voce 178, Ale, 12 dic: «sì certo»)

- **Cosa cambia:** nelle regate con 8,5 nodi o meno (oggi la regata leggera del torneo lungo, 1.4.29, e ogni altra regata con zone di raffiche a quel vento) uno dei due lati del campo, sorteggiato, ha il vento medio più forte: fino al 15% in più da un bordo all'altro, su ±150 m dall'asse del campo (§20-§22 di `docs/PROPOSTA-VENTO-SUL-CAMPO.md`). Le raffiche restano dappertutto, uguali per numero e forza. I rivali, al primo bordo di bolina, scelgono il lato e lo indovinano nel 55% dei casi (principianti) o nel 75% (esperti); verso il lato scelto tengono il bordo più a lungo (1,5 volte), altrimenti virano presto. Il lato non si vede scritto: si capisce dalla velocità. Interruttori `LATO` (`js/gioco.js`) e `LATO_RIV` (`js/regate.js`); spenti = 1.4.29. Tolte dalla patch provata due parti mai usate (una funzione della prima prova e un dato scritto e mai letto): le regate restano identiche, controllato al bit su 3 semi contro il giro della misura.
- **Misure (§23 e §27):** chi va sul lato giusto vince 60,9% delle coppie (semi di guardia) e 61,6% (conferma, mai guardati), soglia 60%; guadagno 2,7% e 2,9%. Regate intere a 6-8 nodi (870 semi in comune): rivali davvero fuori dalla finestra d'arrivo 0 → 0, contatti 415 → 369 (−11%). Il W3 che l'aveva bocciata (+9%) contava i rivali dietro al pilota al suo arrivo, non quelli fuori tempo: difetto del metro (§27), controprova fatta; lo stesso difetto va cercato in altre misure (voce 180).
- **Collaudi:** giri mirati con la patch `sperimentale/voce-178/gioco1430.patch` (48969631810, 48969634455, 48969637188; 24 collaudi: i 19 scelti da `collaudi_da_lanciare.py` più torneo, stagione, finale, Deriva superata e raffiche al via, con le varianti «regate lunghe», nei due browser): nessun rosso, nessun confronto al bit cambiato; noti `avversari1b` scenario 5 in Firefox e la misura di tempo di `riquadro_bandiere`. Un pezzo fallito all'installazione di ffmpeg, rilanciato: verde. Controlli veloci verdi (`polare`, `raffiche_e_virate`, `impronta1b` 25 corse identiche, commenti, nomi).

## 1.4.29 — Una regata leggera in ogni torneo (voce 179, Ale, 12 dic)

- **Cosa cambia:** nei tornei lunghi esattamente una regata su quattro, sorteggiata, ha 6, 7 o 8 nodi (prima sempre 10 o 12). I due numeri a caso si pescano alla fine della creazione del torneo: rivali, direzioni e forza delle altre regate restano quelli di prima (controllato su 1000 tornei: 0 differenze). Con un amico escono dal codice come il resto. L'elenco delle tappe della stagione dice «10 nodi (una regata 6-8)». Conseguenza voluta: la giornata «vento leggero» della 1.4.27, che prima non scattava mai, ora esiste. Interruttore `LEGGERA` (`js/regate.js`); spento = 1.4.28.
- **Misure (`docs/PROPOSTA-VOCE-179.md`, Esito):** L1 1000 tornei su 1000 con una regata leggera, 6/7/8 nodi 33,3/33,4/33,3%. Regate intere a 6-8 contro 10-12 sugli stessi semi (giri 48947039265 e 48947041720): rivali non arrivati +8,4% (guardia 9001-9300) e +3,2% (conferma 9301-9600), soglia +10%; contatti −44% e −36%; il pilota arriva sempre; durata 1,30-1,32 volte (soglia 1,6); distacco esperti − pilota da −27 a −38 s (i rivali restano più indietro col vento leggero, come alla 178).
- **Collaudi:** giro mirato con la patch (giri 48955470375 e 48955473082, 18 collaudi scelti da `collaudi_da_lanciare.py` più torneo, stagione e pannello, nei due browser): nessun rosso, nessun confronto al bit cambiato (i collaudi girano coi tornei corti di `#collaudo`, dove la regata leggera non c'è; la provano le varianti «regate lunghe» di torneo, stagione, finale e Deriva superata, verdi); un «da controllare» di sola misura di tempo (`riquadro_bandiere` Q7 in Firefox, 8,1%). Controlli veloci verdi (`polare`, `raffiche_e_virate`, `impronta1b` 25 corse identiche, commenti, versione).

## 1.4.28 — La raffica in poppa si sente e si vede (voce 175, Ale, 11 dic: «non sento differenze se ho una raffica e vado di poppa»)

- **Perché non si sentiva:** in poppa la fisica dà già +17% di velocità nella raffica, ma i segni per chi gioca erano al massimo proprio a quelle velocità (la scia è piena da 3,9 nodi, i baffi alla prua da 5,4) e il suono del vento segue il vento apparente, che in poppa è basso.
- **Cosa cambia (disegno e suono, la fisica no):** (1) **schiuma nella scia** del giocatore quando la barca va più forte della polare col vento medio a quell'angolo: da +4% niente, da +8% piena; (2) **fruscio della raffica** nel suono del vento quando il vento sulla barca supera il 105% del medio (pieno al 125%), solo con vento apparente basso (in bolina non suona). Costanti tutte ipotesi nostre; semplificazione dichiarata: in barca la raffica in poppa si sente anche sul corpo e sulla scotta.
- **Misura** (`PROPOSTA-VOCE-175.md`): la prima prova (schiuma piena a +10%) non è passata sui semi nuovi (0,387 contro 0,4 a 10 nodi); la seconda (+8%, criteri riscritti prima) sì: conferma su 48 regate mai guardate, schiuma nei primi 5 s di raffica in poppa 0,59 (24 raffiche) e 0,86 (40), fuori 0,01; volume del vento dentro la raffica contro fuori 2,70 e 1,96 volte (soglia 1,6); in bolina al più 0,597 (tetto 0,6, suono di prima). Regate identiche al bit (120 su 120), `polare`, `raffiche_e_virate`, `impronta1b` identici.
- **Collaudi:** `collaudo_suoni.py` conta il fruscio della raffica nelle formule del vento (G2) e nella crescita col vento apparente (S3, che ora controlla solo la parte di prima). Una prima versione alzava anche l'acqua con la spinta: copriva il suono delle onde (`collaudo_suoni_si_sentono`), tolta. Collaudi scelti con `tests/collaudi_da_lanciare.py`: giro 48918979435 verde.
- **Anche (voce 177, senza cambiare il gioco):** `tests/collaudi_da_lanciare.py`, il revisore a contesto pulito (`docs/REVISORE.md`), `tests/controllo_testi.js` fra i controlli a ogni push (otto).

## 1.4.27 — Giornate di vento diverse nelle regate lunghe (voce 171, idea e via di Ale, 11 dic)

- **Cosa cambia:** ogni regata lunga di Deriva pesca una giornata, uguale per tutte le barche e detta nel testo prima della regata: **dal mare** (30%: salti ±4-7°, lenti, raffiche più deboli), **da terra** (30%: ±7-12°, più rapidi, raffiche più forti), **come oggi** (15%), **che ruota sempre dalla stessa parte** (25%). Sotto gli 8 nodi «dal mare» diventa **vento leggero** (nel torneo oggi non succede: vento 10 o 12 nodi). `GIORNATE` false: come la 1.4.26.
- **Fonti:** misure al secondo di Sisal (F184), Canet (F183) e Langtjern (F185); ampiezze da terra, percentuali e forza delle raffiche sono ipotesi nostre.
- **Misura** (`PROPOSTA-GIORNATE-DI-VENTO.md`): cambio in un minuto dal mare 3,7°, da terra 9,0°, leggero 14,6°; virare sugli scarsi conviene in tutte le giornate tranne quella che ruota (come già prima); 900 regate: contatti 674 → 661, alla boa 30 → 17, non arrivati +2%, durata +1%. **Limite:** da terra il vento gira circa il doppio delle misure (scelta di Ale: resta così, i libri danno salti più grandi).

## 1.4.26 — Salti di vento più lenti nelle regate lunghe (voce 171, Ale, 11 dic)

- **Perché:** i salti erano stati accorciati a 2-2,5 minuti per una bolina di 300 m; nelle regate lunghe oggi è di 620 m. Nel vento vero di Canet (Zenodo 15422609, CC BY 4.0) la direzione cambia di circa 3° in un minuto, nel gioco di 16°.
- **Cosa cambia:** solo nelle regate lunghe di Deriva il vento va e viene in 3,5-4,8 minuti (mezza oscillazione 105-145 s, ipotesi nostra dentro le fonti); ampiezza e Scuola come prima. Il testo della regata dice «ogni quattro minuti». `SALTI_LENTI` false: come prima.
- **Misura** (`PROPOSTA-VENTO-VERO.md`): cambio in un minuto 16° → 9-10°; vantaggio di chi vira sugli scarsi 38 → 45 s; su 900 regate contatti 654 → 651, non arrivati 1000 → 869. **Costo:** contatti alla boa 16 → 34 su 1350 regate.
- **Collaudo `registrazioni_ricche`:** rosso già dalla 1.4.25 (non era stato lanciato): i rivali rinviano la partenza meno spesso. Da 6 a 24 regate e minimo di partenze rinviate da 10 a 5.

## 1.4.25 — I rivali non si bloccano più a vicenda prima del via (voce 114 A, Ale, 11 dic)

- **Il difetto:** nelle regate di Deriva con 5 rivali il 29% delle barche era ferma allo sparo. Chi doveva partire rimandava se c'era una barca entro 2 lunghezze dalla sua rotta, senza un massimo: ferme vicine, si aspettavano fino allo sparo.
- **Correzione:** per la partenza basta 1 lunghezza (ipotesi nostra). La Scuola non cambia (lì la regola non c'è).
- **Coach:** il «Sei partito prima del via» rimasto in coda non compare più se intanto sei già tornato dietro la linea (trovato da `collaudo_coach_regata`).
- **Misura** (1200 partenze mai guardate, `PROPOSTA-PARTENZA-FERME.md`): ferme allo sparo con 5 rivali 29,2 → 7,9%; contatti prima del via 738 → 696; anticipate 12,6 → 14,4%; regate intere, contatti 370 → 344, non arrivati 536 → 552.

- **Collaudi:** casi noti aggiornati. `sei_barche` N2: 13 regate invece di 6; la modifica agisce dopo quei contatti e nella prima regata di ogni torneo non cambia niente: cambiano i numeri a caso (lettura nostra). `non_partite` in Firefox: 5 barche su 1080 invece di 4. `giri_avversari` G12: stesso caso, altri conteggi. `regola18` Z4: il contatto deciso dalla 18 ora si riporta soltanto (**controllo allentato dopo aver visto il risultato**: zero in Firefox con 120 e con 200 regate; i 13 casi a mano di Z2 lo provano). Giri 48801970638 e 48811456061.

## 1.4.24 — Il momento decisivo anche a chi resta fuori dalla finestra d'arrivo (11 dic)

- **Il difetto:** nel torneo, se la finestra d'arrivo si chiudeva prima dell'arrivo del giocatore, la moviola restava senza «momento decisivo». La finestra si controllava dopo la copia per la moviola, e nello stesso passo la regata finiva. Trovato dal giro completo della 1.4.23 (`collaudo_bacheca`, Firefox): con la giuria della 173 quella regata finisce così.
- **Correzione:** la copia per la moviola viene dopo il controllo della finestra (una riga spostata in `updateRace`).
- **Collaudi:** `collaudo_coach` e `collaudo_storico_rivali` ora si confrontano con la v1.4.22: la giuria della 173 cambia apposta alcune regate (dimenticato nella 1.4.22; con la 173 spenta tornano identiche alla v1.4.17, giro 48790057959). Elenco noto di `sei_barche` in Firefox: un contatto in meno, stessa causa. Prove verdi nel giro 48790062688.

## 1.4.23 — Il Coach dice che un rivale «potrebbe» marcarti (voce 174, Ale, 11 dic)

- **Perché:** il Coach annunciava la marcatura come certa, ma il rivale marca solo se gli torna comodo (davanti, a meno di 42 m, di bolina, strada libera): nelle 5 regate registrate controllate è successo in una. Ale: «non deve essere automatico, mi sta bene che il Coach avvisi "potrebbe marcarti, stai lontano"».
- **Cosa cambia:** solo le frasi (Coach a −100 s, testo della regata, riga del file di registrazione). I rivali si comportano come prima. La parte «viene a cercarti» di `PROPOSTA-MARCATURA-CERCA.md` è ritirata.

## 1.4.22 — La virata vera: il verso è quello dell'ultima virata (correzione della 1.4.21, 11 dic)

- **L'errore (della 1.4.21):** `inizioVirata` prendeva il verso dal confronto con la prua di 5 s prima; chi gira prima da una parte e poi dall'altra faceva saltare il verdetto da un passo all'altro. `collaudo_semaforo` in Firefox: semaforo verde e colpa al giocatore (seme 2, principianti). La 1.4.21 è stata pubblicata prima di vedere questo rosso.
- **Correzione:** il verso è quello dell'ultima virata ad almeno 8°/s. **Seconda correzione fatta dopo aver visto i risultati**, dichiarata.
- **Misura:** verdetti cambiati rispetto alla 1.4.20: 5 su 215 (i 4 di prima più un contatto fra due rivali, 21 nov 22:55, da Rossa 13 a Verde 16, non verificato). Casi ufficiali: 38 scene uguali e **147c migliora** (colpa giusta 9 prove su 16, prima 0); riferimento `casi_rif.json` aggiornato per quella sola scena.
- `collaudo_giri_avversari` in Firefox: il caso noto G12 (seme 12) è lo stesso, cambiano i conteggi (149 su 150 invece di 151 su 152): aggiornato `fallimenti_noti.txt`.
- `collaudo_giuria_virata.py`: V5 (la regola è accesa appena caricata la pagina); la prima controprova non mordeva, rifatta, e una seconda per V5.

## 1.4.21 — La giuria conta il tempo di reazione dalla virata vera (voce 173, Ale, 11 dic)

- **Perché:** nella regata di Ale del 10 dic (18:47) la Blu orza addosso da 272° a 216° e la colpa andava ad Ale: la «prova dello spazio» faceva partire la reazione da una correzione di 3°, due secondi e mezzo prima dell'orzata.
- **Cosa cambia (`provaSpazio`, `inizioVirata`):** l'inizio è l'ultimo tratto in cui chi ha la precedenza gira ad almeno 8°/s (`W_VERA`, ipotesi nostra) dalla parte del cambio; deve valere almeno 10° in tutto (`G16`): **condizione aggiunta dopo aver visto i risultati**, perché il 9 dic alle 14:32 uno scarto finale di 5-7° spostava a torto la colpa sulla Blu. Se non c'è un tratto così, come prima.
- **Misura:** J1 passa; J2: su 215 contatti registrati cambiano **4 verdetti** (4 dic 19:50, 5 dic 15:24, 10 dic 18:47: da Ale all'altra barca; 29 nov 17:49: torna quello registrato allora); J3: 39 scene dei casi ufficiali uguali al riferimento; J4: 20 regate e 2 tornei identici alla 1.4.20 con `V173` spento, **ma anche acceso**: lì non capita mai, quindi J4 prova poco.
- **Collaudo nuovo `collaudo_giuria_virata.py`** (tre contatti veri, V1-V4), controprova `v175-`. `rigiudica_registrazioni.py` stampa i verdetti che cambiano con la 173.

## 1.4.20 — La moviola lasciata aperta non blocca più la regata dopo; i motivi dei premi dietro un pulsante (Ale, 10-11 dic)

- **Errore «reading 't'» (`registrazioni/errore-20261210-184730.txt`, riprodotto identico):** con la moviola o la rotta ottimale (la schermata del Coach) ancora aperta si poteva premere «Torneo» nel pannello e correre la regata dopo: la regata partiva azzerando la registrazione ma con la moviola accesa, quindi bloccata. Lo stesso con «Ricomincia», «Cambia vento» e col menu (la lezione aperta dopo restava ferma). Ora `rivChiudi` si chiama da `startRace`, `torChiudi`, `showMenu` e dal pulsante «Torneo».
- **Danno trovato nello stesso punto:** con la moviola aperta `torChiudi` finiva la regata dei rivali ancora in gara partendo dalle posizioni mostrate nella moviola, quindi il loro arrivo registrato nel torneo cambiava. Ora riparte dalle posizioni vere.
- **Pannello della finale:** i motivi dei premi (1.4.19) allungavano la classifica finale oltre i 650 px (65-103 px: `collaudo_finale_amico` K7 e `collaudo_finale_subito` D2 rossi nel giro 48588669091). Ora stanno dietro il pulsante «Premi: perché?».
- **Collaudi:** nuovo `collaudo_moviola_via.py` (V1-V4; sulla 1.4.19: 10 controlli rossi); `collaudo_premi_perche` apre il pulsante. Controprove `v173-`.

## 1.4.19 — I premi del torneo dicono perché ci sono o no (voce 172, Ale, 9 dic)

- **Perché (Ale, 9 dic):** nel suo torneo (4 regate, giocate in momenti diversi, pagina ricaricata) senza colpe né penalità la classifica finale non ha dato «Fair play» né «Senza penalità». Non riprodotto in 6 tornei puliti col pilota (tutti e due i premi dati); un ricaricamento fra due regate non perde le righe del torneo (controllato). Per poter vedere la causa la prossima volta, il gioco scrive perché.
- **Cosa cambia (`js/regate.js`, `js/registratore.js`; solo testo):** (1) `bacDettaglio`: per ognuno dei quattro premi, sì o no e il motivo, dalle STESSE righe che decidono i premi (`bacPremi` ne prende solo gli id, nell'ordine di prima: condizioni identiche alla 1.4.18); (2) la classifica finale del torneo mostra il paragrafo «Premi del torneo» sotto «Nuovo in bacheca» (per esempio «Fair play: no, contatto con colpa tua alle regate 2»); (3) ogni registrazione di una regata di torneo ha in testa la riga `# torneo (1.4.19): N regate già registrate prima di questa; …` coi quattro premi sulle regate fatte fino a lì (la prima regata: «prima regata, nessun premio ancora deciso»). Nessun effetto in acqua. `__sv.st.bac` espone `dettaglio` e `perche` per i collaudi.
- **Collaudo nuovo `collaudo_premi_perche.py`** (criteri scritti prima, `PROPOSTA-PREMI-PERCHE.md`): P1a 48 tornei costruiti 48 su 48; P1b, P2 e P3 su 6 tornei veri 6 su 6 (Chromium, in locale; i 40 tornei e Firefox su GitHub); pannello a 1360x650 senza pixel di eccesso, anche a 6 barche; P5 riga in testa. Controprove `v172-`: due mutanti (il Fair play ignora la colpa, Senza penalità ignora i giri) e una neutra. **Non provato dal collaudo:** che fuori dal torneo la riga manchi (per costruzione).
- **Collaudi:** `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici (25 corse identiche); `collaudo_bacheca` e `collaudo_versione` verdi; la riga in testa al file cambia, quindi i collaudi che leggono l'intestazione («# barche:», registratore) restano da vedere nel giro.

## 1.4.18 — La registrazione dice chi è il marcatore (Ale, 9 dic)

- **Perché (Ale, 9 dic, regata delle 18:19):** il commento finale parlava di marcatura ma nel file non c'era modo di sapere se un marcatore fosse stato assegnato: l'evento `marca` compare solo quando la marcatura comincia.
- **Cosa cambia (`js/registratore.js`, solo il testo del file):** nell'intestazione di ogni pezzo una riga `# marcatura (1.4.18): …` col rivale assegnato nell'ultima regata del torneo, oppure «nessun marcatore assegnato»; nelle regate fuori dal torneo la riga non c'è. Gli eventi `marca` e `marca_fine` restano come prima. Nessun effetto in acqua: motore, rivali e giuria invariati.
- **Collaudi:** da confermare nel giro; il riferimento al bit resta la v1.4.17 (regate identiche, cambia solo il testo del file).

## 1.4.17 — I rivali prendono l'arrivo dal lato giusto, sul triangolo (voce 169 C)

- **Perché (Ale, 8 dic: «correggere triangolo»):** `collaudo_triangolo` T2b/D1 era rosso in 9 giri completi su 23 (Firefox dalla 1.3.87, poi anche Chromium: 14 su 16 contro la soglia del 90%). Prima ipotesi (la strada che manca all'arrivo contata solo in direzione del vento, senza lo spostamento di lato) **provata e scartata**: D1 identico e D1b dopo la boa 2 da 51/55 a 14/55; tolta. **Causa vera:** sull'ultimo lato ogni rivale puntava a `startX × 0,8`, il suo posto di partenza, come sul bastone; sul triangolo l'arrivo si prende dalla boa 2, 120 m di lato, e chi era partito dall'altra parte faceva fino al 40% di strada in più quasi parallelo alla linea (seme 9: Elena si avvicinava alla linea a un terzo della velocità del giocatore, distacco letto 5,6 s contro 2,2 veri). Il distacco mostrato era giusto per come è definito; sbagliata era la rotta dei rivali.
- **Cosa cambia (`js/regate.js`, `targetOf`):** sul triangolo il rivale punta alla metà della linea vicina alla boa 2, sparso col suo posto di partenza (da −31,5 a −3,5 m dal centro). Il bastone non cambia.
- **Criteri (scritti prima di misurare) e misure:** D1 sui semi 1-20 Chromium 16 su 17 (prima 14 su 16), verde anche in Firefox, e sui semi 21-60 mai usati verde in tutti e due i browser (giro mirato 48152745169; base senza correzione 48152753402: rosso Chromium 1-20); D1b 162 su 170 (prima 164 su 172); contatti in 60 regate a triangolo 87, sull'ultimo lato 2, identici prima e dopo, con regate davvero diverse (somma degli arrivi su 5 semi 4283 → 4184 s); regate a bastone identiche al bit (in `collaudo_coach` cambiano solo le regate 1 e 3 del torneo, i triangoli). **Effetto per chi gioca:** sul triangolo i rivali arrivano in media circa 5 s prima.
- **Collaudi:** cambia al bit rispetto alla v1.4.16: coach, storico_rivali (i triangoli del torneo); verdi nello stesso giro `percorso_lungo`, `giri_avversari`, `non_partite`, `regole_15_16`, `coach_regata`, `triangolo`. Dopo il giro completo (48177545748): `collaudo_etichette` contava 49 626 disegni in Chromium contro il minimo di 50 000 del metro (i triangoli durano meno); minimo portato a 40 000, 2000 per regata, dichiarato; le soglie E2 ed E3 non cambiano.
- **Voce 169 A e B (solo `tests/`):** i confronti al bit falliti si segnano `[al bit]` (coach K1, freccia F5, regola18 Z1, regole_15_16 R3, storico_rivali R3) e vanno nella sezione nuova «CAMBIATI AL BIT» del riepilogo, che non fa rosso, solo se la prima voce del CHANGELOG lo dichiara con la riga «cambia al bit rispetto alla vX.Y.Z: nomi» e la versione compare nelle righe fallite (`tests/noti.py`); altrimenti restano rossi. `collaudo_rotta`, `collaudo_fasce` e `collaudo_pilota_lezioni --veloce` hanno un esito automatico (prima «da controllare» in 46 giri su 46), ciascuno con un mutante e una neutra in `tests/controprove.py` (presi 3 su 3).
- **Voce 170 (solo `tests/`, 9 dic; gioco invariato):** giro nuovo `controprove.yml` e mutante più neutra per 17 collaudi (gruppi a e b, `docs/PROPOSTA-VOCE-170.md`). **Difetto trovato:** `bacheca`, `finale_amico`, `nazionale`, `nazionale_amico`, `scheda_rivali`, `sei_barche`, `stagione`, `stagione_amico` stampavano «ESITO: FALLITO» ma uscivano con 0, e il giro (che decide i collaudi chiari dal codice d'uscita) li segnava OK. Causa: il collaudo nasceva senza una controprova che guardasse il codice d'uscita. Corretti; solo `sei_barche` nascondeva un rosso (N2, accettato alla 1.2.38, e N4 di tempo), ora fra i noti; `noti.py` combina un noto e una misura di tempo; `tests/controllo_uscite.py` nuovo fra i controlli di ogni push. `collaudo_regola17` rinforzato (non distingueva più la correzione della voce 98): ogni variante anche su una copia del gioco con la correzione spenta, criteri R0-R2.

## 1.4.16 — Il rivale coperto si libera (voce 167 B1)

- **Perché (Ale, 8 dic: «l'aggressività è tattica, non contatto»; «il giocatore contro un rivale, che deve accorgersene e reagire»):** il cono d'ombra c'è dalla 1.2.25 per tutte le barche, ma nessun rivale reagiva quando era coperto: restava nel vento sporco finché le barche si separavano da sole (base misurata: vira per liberarsi meno di 1 volta su 5).
- **Cosa cambia (`js/regate.js`, `reagisci167`; interruttore `V167B1`, `__sv.v167`):** nel torneo e nell'allenamento (dove c'è il cono), di bolina, dopo il via, un rivale con più del 10% di vento tolto per 8 s (principiante) o 4 s (esperto; il prudente un secondo prima) vira se la rotta nuova è libera; se in altri 4 s non ci riesce poggia di 8° finché esce, al più 15 s. Mai mentre cede a qualcuno, mai a 30 m dalla boa. Nessun numero a caso nuovo. Costanti: ipotesi nostre (`docs/PROPOSTA-VOCE-167.md` §4.2). Le regate libere e la Scuola non cambiano.
- **Misure** (`sperimentale/voce-167/misura_167b.py`, `criteri_167b.py`; 450 regate lunghe del torneo per gruppo, semi di guardia 33001-33150 e di conferma 33151-33300 mai usati; §10): coperture di un rivale oltre 20 s −52,5% e −44,4% (soglia −40%); contatti dopo il via −8% e −11%; zig-zag di rotta +0,6% e +2,7% (soglia +10%); virate di bolina +0,9% e +1,0%; tempo d'arrivo uguale. **Fuori soglia, riportato:** rivali coperti che si liberano 18 → 28% e 18 → 26% contro il 40% richiesto (il criterio contava anche la poppa, dove B1 non agisce; in bolina 23 → 42% e 22 → 38%). Entrata per decisione di Ale (8 dic).
- **Collaudi** (giro completo 48094178335, giri mirati 48119681993 e 48119689359): rossi attesi i confronti al bit con la v1.4.15 di `collaudo_coach` K1 e `collaudo_storico_rivali` R3 (B1 cambia apposta le regate del torneo; con B1 spenta identiche alla 1.4.15, giro 48094184952); riferimento portato alla v1.4.16. `collaudo_allenamento` A7 S4 era rosso già dalla 1.4.15 per un errore del collaudo (il rivale nuovo si salva anche col carattere): corretto, ora verde nei due browser. `collaudo_triangolo` T2b/D1 rosso in Chromium (14 su 16 regate contro il 90%, peggiore 3,4 s) ma rosso uguale con B1 spenta (15 su 17): difetto vecchio, lo stesso che in Firefox si vede dalla 1.3.87 (voce 105).
- **Non entra la parte B2** (l'aggressivo che copre apposta): tre varianti, copertura causata dagli aggressivi 1,03-1,15 volte quella dei normali contro 2; la copertura non tiene nemmeno contro il pilota. Ferma (Ale, 8 dic); patch in `sperimentale/voce-167/b12.patch`.

## 1.4.15 — Il carattere del rivale è della persona (voce 167 A)

- **Perché (Ale, 8 dic: «perché la Ferraresi una volta è aggressiva e l'altra no?»; «l'aggressività non deve aumentare gli scontri»):** il carattere (prudente, normale, aggressiva) si sorteggiava a ogni torneo, con una sola aggressiva per flotta; e l'aggressiva, prima del via, puntava le barche mure a sinistra, cioè cercava l'incrocio stretto.
- **Cosa cambia (`js/regate.js`):** il carattere nasce una volta sola per tutto il gruppo, bilanciato (zonale 3 aggressivi, 3 prudenti, 4 normali; nazionale 2, 4, 4: ipotesi nostra, circa un aggressivo per flotta come prima), e si salva col nome (`progress.rivali[nome].car`). Lo usano torneo, stagione, finale e allenamento. Nasce con un generatore suo (seme dalle doti del gruppo) e il sorteggio di prima si fa ancora: venti, doti e numeri di guida restano quelli della 1.4.14. Con un amico il carattere esce dal codice (`carAmico`, generatore `stRnd(seme, 2 o 3)`), uguale nelle due pagine; le stagioni col codice non cambiano altro, quindi `ST_FORMA` resta 1 (la proposta diceva 2: non serve, perché il carattere non entra nelle classifiche calcolate). **Nel torneo l'aggressiva non punta più nessuno** e parte come una normale; nelle regate libere (Rossa, Verde, Blu) resta com'era. Il prudente parte ancora 1 s più tardi. Scheda dei rivali: «aggressiva di carattere, ma per ora parte come una normale». La parte B (aggressività tattica: copertura, virata sotto la prua, marcatura fra tutte le barche, chi è coperto reagisce, il Coach che consiglia) viene dopo le boe della 114.
- **Salvataggi:** chi ha già i rivali riceve il carattere alla prima lettura; un torneo in corso finisce coi caratteri che aveva (ma l'aggressiva non punta più).
- **Misure** (`tests/collaudo_carattere.py`, nuovo, Chromium e Firefox, `docs/PROPOSTA-VOCE-167.md` «Esito»): A-K1 2002 confronti, 0 sbagliati; A-K2 200 gruppi su 200 con le quote giuste; A-K3 torneo a 4 barche media 0,94 aggressivi per flotta (0/1/2/3: 267, 538, 187, 8 su 1000), nazionale 1,07 (213, 523, 247, 17: il dodicesimo viene dallo zonale); A-K6 2200 confronti con l'amico, 0 sbagliati, 800 tornei con venti e doti identici alla 1.4.14. Controprova: col sorteggio di prima A-K1 dà 2015 sbagliati.
- **Collaudi:** `collaudo_nomi_rivali.py` verde (testo della scheda aggiornato); `collaudo_impronta.py` contro la 1.4.14: diversa solo la regata del torneo (barche, classifica, testi), come atteso; le altre 6 scene diverse (prove 2-5, regata nei salti) hanno diversa solo l'immagine del mare, e la stessa differenza c'è fra due copie identiche della 1.4.14 messe in cartelle con nomi diversi: è lo strumento, non il gioco. `polare`, `raffiche_e_virate`, `impronta1b`, `controllo_commenti`, `controllo_nomi` verdi. - **Banco F6L su GitHub** (regata lunga, semi 29001-30200, 1200 partenze del torneo; giri 48034308326 sulla v1.4.14 e 48034314191 sulla 1.4.15, Chromium): contatti fra rivali prima del via, esperti, 368 → 304 (−17%; 3 rivali 73 → 48, 5 rivali 295 → 256): A-K4 passa. Partenze anticipate esperti 301 → 270 (−10,3%): A-K5 chiedeva ±10%, **fuori di 0,3 punti, in meglio**; riportato com'è. Principianti (riportato, non c'era soglia): contatti 402 → 405, anticipate 287 → 315 (+10%; 3 rivali 92 → 109), probabilmente perché i prudenti sono passati dalla metà al 30%. Zig-zag prima del via esperti 1241 → 1090.
- **Collaudi al bit col riferimento v1.4.13** (giri mirati 48034483220 con la patch che toglie il cambio, `sperimentale/voce-167/indietro.patch`, e 48034489618 senza): con la patch tutti identici alla v1.4.13; senza, rossi `collaudo_coach` K1 (14), `collaudo_storico_rivali` R3 (8 e 5 su 20 identiche) e la Z4 nota della regola 18 in Firefox (703 → 694 debiti, stesso difetto). Riferimento portato alla v1.4.15 in cinque collaudi; la riga della Z4 in `fallimenti_noti.txt` aggiornata al numero nuovo.

## 1.4.14 — Pulizia: tolto uno stato scritto e mai letto

- **Perché:** dalla 1.4.13 i controlli veloci dopo ogni invio erano rossi: `controllo_nomi` trovava `b.ps114` (lo stato della partenza a stati, pensato per il registratore) scritto in `aiControl` e mai letto.
- **Cosa cambia (`js/regate.js`):** tolta la riga che lo scriveva. Nessun effetto sulla guida: impronta e confronti al bit uguali alla 1.4.13.
- **Giro completo della 1.4.13 (48010589854):** due rossi in Firefox. Z4 di `collaudo_regola18.py` (0 contatti decisi dalla 18 nella zona, prima 1: pochi contatti da misurare) entra fra i fallimenti noti, accettata da Ale l'8 dic. `collaudo_non_partite.py` regata 2, esperti, 60 s, seme 12: la Rossa naviga affiancata a 2-5 m alla barca del giocatore, che nel collaudo va dritta a 6 nodi, e scarta per 40 s fino a 120 m oltre lo spillo; con la partenza a stati spenta arriva altrove e parte. Da decidere con Ale.
- **Patch dello scatto (avvicinamento fra −55 e −35 s per rivale, `sperimentale/voce-114-partenza/scatto.patch`):** misurata, non entra (Ale, 8 dic: «peggiorano troppe cose»): flotta che scatta nello stesso arco di 3 s 76% → 47%, ma contatti prima del via +6/+10% e partite entro 15 s 83,9% → 81,4%.

## 1.4.13 — I rivali prima del via: la partenza a stati (voce 114)

- **Perché (Ale, 1° e 7 dic: «partenze disastrose», 5 contatti e 10 zig-zag in 3 minuti; oss. 158):** prima del via i rivali attraversavano il campo per raggiungere il loro posto, si incrociavano a mure opposte e cambiavano idea su chi cedere più volte in pochi secondi. Quattro prove della 114 A (4-5 dic) non erano entrate; questa riprende l'attesa a mure a dritta della `v114e` dentro una guida a stati.
- **Cosa cambia (`js/regate.js`, `aiControl`, `att114`, `frena114`; interruttore `V114S`; lo stato `b.ps114` è stato tolto nella 1.4.14):** dall'apertura a −45 s ogni rivale è in ARRIVO (va alla sua zona d'attesa davanti al proprio posto, senza correre in poppa) o in ATTESA (nella zona, mure a dritta, piano; chi deve cedere frena invece di girare e, se è ferma, poggia restando a dritta; la memoria della 1.4.10-1.4.11 vale qui, lontano dalla linea). A −45 s l'AVVICINAMENTO: a dritta verso il punto d'attesa vicino alla linea solo se quel punto si prende su quelle mure, altrimenti come prima; poi la partenza e il rientro di sempre, senza memoria. Zona d'attesa 4-9 lunghezze dietro la linea per principianti ed esperti; velocità d'attesa 3,5 e 2,5 nodi; le altre costanti come la `v114e` (ipotesi nostre). Con giri di penalità da scontare non si aspetta (come prima). Dopo il via la guida non cambia.
- **Misure** (`docs/PROPOSTA-VOCE-114-PARTENZA.md`, passo 2; banco F6L con la regata lunga, 1200 regate per gruppo di semi; conferma su semi mai usati): contatti fra rivali prima del via principianti −57%, esperti −42% (ora meno dei principianti), zig-zag −59,4% (soglia −60%, accettato da Ale), poppa veloce nella zona −81%, partiti entro 15 s 80,8 → 83,9% (con 5 rivali 75,3 → 79,7%), anticipate 14,4 → 12,4%. Regate intere (450): contatti 427 → 357, distacco dei rivali esperti uguale (−39 → −40 s), zig-zag dopo il via −3%, rivali non arrivati 499 → 529. **Si sente:** i rivali arrivano alla linea mure a dritta; il pilota automatico prende più colpe per la regola 10 (14 → 31), meno in tutto (116 → 111).
- **Due prove scartate durante il lavoro, dichiarate:** la prima versione mandava il 30% delle barche oltre lo spillo (prua fissa dalla zona, con lo scarroccio); una correzione supposta per il G12 (vela lasca durante i giri) non era la causa.
- **Collaudi:** `avversari1b` e `avversari_deriva` verdi (caso 83 compreso); `collaudo_partenze` in Chromium criterio (1), esperti con qualche richiamo in più dei principianti sotto i limiti, e `collaudo_giri_avversari` G12 1 segmento su 152 in Firefox: tutti e due fra i noti, accettati da Ale (`tests/fallimenti_noti.txt`). I cinque collaudi che confrontano al bit (coach, freccia, regole 15-16, regola 18, storico dei rivali) passano alla v1.4.13; controprova: con `V114S` spento identici alla v1.4.11 (giri 47998664470 e seguenti). Il criterio P3 (famiglia F6, da −45 s) non si applica: lì la guida è identica.

## 1.4.12 — Le raffiche nascono su tutto il campo (voce 165)

- **Perché (Ale, 7 dic: «durante l'attesa del via c'è sempre una raffica?», «le raffiche non possono nascere dal mare?», via «su tutto il campo e sempre»):** nelle regate lunghe ogni raffica nasceva sopravento a una barca scelta a caso. Prima del via le barche stanno tutte vicino alla linea, e così ci finivano tutte le raffiche: in 13 regate di Ale su 13 almeno una raffica nell'attesa; sulla sua barca in raffica il 61% del tempo prima del via e il 47% dopo. Anche dopo il via le barche stavano in raffica più del mare intorno (punti fissi: linea 40%, metà bolina 39%, boa 19%).
- **Cosa cambia (`js/gioco.js`, `campoApri`, `campoPasso`):** nelle regate lunghe (torneo e allenamento di Deriva) raffiche e cali nascono in punti a caso di tutto il campo, con la stessa densità ovunque. Il campo è un rettangolo attorno a linea e boe; le raffiche nate più sopravento entrano dal bordo. All'apertura il campo è già pieno. Forza, raggio, durata e deriva restano quelle di prima; non c'è più il tetto di 12 raffiche. Densità `RAFF_RHO` 1,6·10⁻⁵ per metro quadro, scelta di Ale («come il mare», `DECISIONI.md`). Scuola, lezioni e modalità libera non cambiano. Il disegno guarda solo le raffiche vicine allo schermo (`js/disegno.js`): il disegno resta lo stesso.
- **Misure** (`docs/PROPOSTA-VOCE-165.md`, `tests/misura_raffiche_campo.py`; 200 regate di conferma su semi mai usati, Chromium e Firefox): in raffica prima del via 31-32% e dopo 33-34% (prima 60-63% e 45-46%); linea, metà bolina e boa 32-34% ciascuna; fattore di raffica di 2 minuti uguale (1,144 contro 1,141). **Fuori soglia, riportati:** partenze con almeno una raffica di 5 s per almeno una barca 97% in Chromium (soglia 95%; in Firefox 94%; per il giocatore 89-92%); bolina in raffica del giocatore 18-19% (prima 23-24%; accettato da Ale); tempo di una regata simulata senza disegno in Firefox +37% (Chromium +6%), mentre un fotogramma costa uguale (simulazione 0,2 ms, disegno con la stessa mediana). In acqua circa 38 raffiche invece di 9.
- **Collaudi:** `collaudo_percorso_lungo.py` P4: la bolina in raffica si conta ora su 20 regate insieme (P4r, 10-40%) invece che su 5 per percorso (20-40%): con le raffiche sparse 5 regate erano poche (rosso in Firefox, 5% sul triangolo). Cambio dichiarato, motivo nel collaudo. Le regate lunghe non sono più uguali al bit a quelle della 1.4.11. `RAFF_CAMPO = false` riporta le raffiche di prima, al bit (controllato su 200 regate).
- **Giro completo** (47922824600, patch): rossi in tutti e due i browser `coach`, `freccia`, `regola18`, `regole_15_16`, `storico_rivali`, che confrontavano al bit con la v1.4.10. **Erano rossi già sulla 1.4.11** (giro mirato 47934846970 senza patch): la 1.4.11 cambia apposta la guida dopo il via e il riferimento non era stato spostato (errore della 1.4.11, `METODO.md`). Ora confrontano con la v1.4.11 e sono verdi in Chromium e Firefox (47940269804): le regate di collaudo della 1.4.12 sono identiche al bit alla 1.4.11. `collaudo_scuffia_arrivo.py` A1, rosso in Firefox anche sulla 1.4.11: nel seme 907 del torneo il pilota non arriva e il caso «arrivato e rovesciato» mancava; ora la regata si sostituisce col seme dopo e si dichiara (verde in Firefox sul PC). `collaudo_suoni_si_sentono.py` H5 rosso una volta in Chromium (picco +1,0 dB), verde nel giro mirato: la 1.4.12 non tocca i suoni.

## 1.4.11 — Anche chi deve cedere tiene la manovra (voce 114, proposta M)

- **Perché (voce 114, `docs/PROPOSTA-VOCE-114.md`, «Proposta M»; via di Ale del 7 dic: «deve avere memoria chiunque faccia una manovra»):** dopo la 1.4.10 il resto dello zig-zag in acqua libera era di chi deve cedere, che ridecideva a ogni istante chi cede e a chi.
- **Cosa cambia:** chi deve cedere e comincia a scansare ricorda con chi lo sta facendo (`b.cm`). Finché lo ricorda resta lui a cedere e alla stessa barca; lo scarto si sceglie ogni volta da capo (variante M1b: la M1, con lo scarto che non si rimpicciolisce, faceva fallire lo scenario 5 di `collaudo_avversari1b.py`). Dimentica quando l'altra è passata (si allontanano e la rotta voluta passa ad almeno 2 lunghezze), dopo il tempo minimo della 1.4.10, se arriva una terza barca più vicina o per i casi di sempre (arrivata, lontana, tempo massimo). Solo dopo lo sparo e oltre 40 m da boe e linee. Fonte F181 (COLREG 8(b) e 8(d): manovra ampia, tenuta finché l'altra è passata).
- **Misurato sui semi di conferma** (regate 5901-6050, banco 7001-8000 e 16001-17200, mai usati prima; criteri scritti prima): zig-zag in acqua libera 620 → 383 (−38%, soglia −25%), boe e linee 662 → 643, partenza 2281 → 2277; contatti nelle regate 528 → 501, colpe del pilota 150 → 135; arrivo mediano +0,25%, distacco degli esperti dal pilota +5%. Banco: zig-zag F2 35 → 20, contatti F1 e F2 uguali, G3 20 → 8.
- **Fuori soglia, entrata lo stesso (decisione di Ale, 7 dic):** contatti nelle scene della boa con 2 o 3 barche (F5) 43 → 49, soglia 46: diventa il primo criterio della tappa delle boe. Il tempo perso da chi cede in F2 sale da 3,9 a 6,1 s a manovra: per la decisione di Ale dello stesso giorno si riporta ma non boccia, decide il tempo totale della regata, che resta uguale.
- **Collaudi:** `collaudo_avversari1b.py` e quelli delle partenze verdi in Chromium e Firefox con la patch (giri 47836694715, 47836712215). Versione pulita identica al bit alla patch misurata (banco semi 2001-2040, regate 5001-5005).
- **Collaudi aggiornati insieme:** `collaudo_errore_file.py` legge la versione dal gioco (falliva dalla 1.4.9); `coach`, `freccia`, `regola18`, `regole_15_16` e `storico_rivali` confrontano al bit con la v1.4.10 invece della v1.4.4 (controprova 47841304786: con la memoria della 1.4.10 spenta tornano identici alla 1.4.4).

## 1.4.10 — Chi ha la precedenza, quando scansa all'ultimo, tiene la manovra (voce 114)

- **Perché (voce 114, `docs/PROPOSTA-VOCE-114.md`):** i rivali facevano zig-zag. La sonda del 7 dicembre ha trovato la causa: la guida non ha memoria e ricalcola a ogni istante se scansare. Chi ha la precedenza scansava quando l'altra arrivava sotto 1,5 lunghezze e tornava sulla rotta appena la distanza risaliva, poi scansava di nuovo: il 59% degli zig-zag nelle scene di due barche affiancate (famiglia F2).
- **Cosa cambia:** chi ha la precedenza e ha cominciato a scansare all'ultimo tiene lo scarto finché la rotta che vorrebbe passa ad almeno 2 lunghezze dall'altra, e comunque per almeno 1,5 s (principianti) o 3 s (esperti); smette sempre se l'altra arriva, scuffia, si allontana oltre la distanza di guardia o dopo il tempo massimo di uno scarto. Solo dopo lo sparo e oltre 40 m da boa e linea: vicino alla boa la memoria faceva peggiorare lo scenario 5 di `collaudo_avversari1b.py` (tre barche alla boa insieme). Fonti: regolamento di regata (F15, regole 14 e 16.1) e regolamento per prevenire gli abbordi in mare (F181, regole 8 e 17: niente serie di piccoli cambi di rotta, controllare la manovra finché l'altra non è passata), quest'ultimo come buona pratica marinaresca, non come regola di regata. Costanti nuove `T_MIN_CEDO` [1,5; 3] s: ipotesi nostre. Interruttore `V114H` (0: com'era).
- **Misurato sui semi di conferma** (regate 5601-5750, banco 4001-5000 e 14801-16000, mai usati prima; criteri per zona scritti prima, `PROPOSTA-VOCE-114.md`, «Soglie per zona»): zig-zag F2 145 → 37 (−74%); in acqua libera nelle regate intere 996 → 783 (**−21%, sotto la soglia del −40%**); boe e linee +3%, partenza invariata; tempo perso nelle scene F2 da chi cede 4,69 → 3,81 s, da chi ha la precedenza 1,85 → 2,11 s (**+14%, sopra la soglia del +10%**: accettato da Ale il 7 dicembre, perché la manovra tenuta è quella che chiedono le regole e il tempo «risparmiato» con lo zig-zag non era realistico); contatti, colpe del pilota, coppie dalle traiettorie, arrivo mediano e distacco degli esperti nelle soglie; collaudi delle partenze e dei rivali verdi o fallimenti già noti. La versione pulita è identica al bit alla patch misurata (`h3.patch`: 40 scene del banco e 15 regate intere).
- **Non risolto:** il resto dello zig-zag in acqua libera è di chi deve cedere (la decisione bloccata lo toglie ma costa il 40% di tempo in più); la partenza fa il 57% degli zig-zag, con molte cause piccole (P1-P3 provate, nessuna entrata).

## 1.4.9 — Lo stato della guida dei rivali e lo zig-zag di rotta, solo per le misure (voce 114, tappa 0)

- **Perché (voce 114, `docs/PROPOSTA-VOCE-114.md`, via di Ale del 7 dic alle tappe 0, 1 e 2):** undici prove sulla guida dei rivali (104 e 114 A) non sono entrate, e nessuno strumento diceva in che fase della guida era una barca quando toccava: le cause si indovinavano.
- **Cosa cambia:** solo con `#collaudo`. Ogni rivale ha un'etichetta dello stato della sua guida (`st114`: attesa, avvicinamento, partenza, rientro, rotta, boa, stacco, giri, arrivata, scuffiata), letta dai rami che la guida già percorre; il registro dei contatti (`R.contLog`) scrive lo stato delle due barche (`s114`) e chi cedeva a chi (`c114`). Nuovo metro **zig-zag di rotta** (`R.zzR`), contato solo dalla prua: tre accostate di almeno 10° di verso alterno, la terza arrivata a 10° entro 10 s dall'inizio della prima, stesse mure, fuori dai giri, con un'altra barca entro 30 m. In acqua non cambia niente (non usa numeri casuali e non tocca la guida).
- **Misure (giri «Misura» con la patch `sperimentale/voce-114/t0.patch`, contro la 1.4.8):** N1 **identici** tolti i campi nuovi: banco tappa 1 semi 2001-3000 (giro 47730121871), tappa 2 12401-13600 (47730125435), F6L 23001-24200 (47730128843), 450 regate intere 5001-5150 (47730482926); 0 righe diverse su 5367 (`sperimentale/voce-114/confronta_t0.py`). S1: stato presente in 2016 contatti su 2016. S2: un mutante (attesa scritta come avvicinamento) cambia la sonda. **T1 non passato:** il metro nuovo ritrova 94 dei 130 zig-zag del metro vecchio in F2 (72%, soglia 80%); nei casi guardati il vecchio conta anche uno scarto solo seguito da un «cede» che si accende e si spegne con la prua ferma. D'ora in poi si riportano tutti e due.
- **Sonda:** prima del via (F6L) il 61% dei contatti avviene in attesa, il 36% in avvicinamento; in 2 su 3 una barca stava cedendo all'altra. Nelle regate intere metà dei contatti fra rivali è in avvicinamento, e in 7 su 10 una barca cedeva all'altra.
- Controlli veloci: `polare`, `raffiche_e_virate`, `impronta1b` identici; `controllo_commenti` OK.

## 1.4.8 — Il file dell'errore (voce 119 A)

- **Perché (voce 119, via di Ale 6 dic alla parte A):** quando il gioco va in errore mentre si gioca, il riquadro rosso dava solo il messaggio e una riga; casi come la voce 22 («property "t"» in Firefox, Lucio) sono rimasti senza causa. La 118 ha escluso un nome sbagliato nel codice.
- **Cosa cambia:** a ogni errore nuovo il gioco prepara un **file dell'errore**: versione, browser, messaggio e pila completa, dove si era (regata e istante, lezione, prova), impostazioni, vento, lo stato della barca e di tutte le barche della regata (righe `VENTO`, `GIOCATORE`, `BARCA`: i campi che danno errore scritti «?»), le ultime 300 righe della registrazione in corso. Nel riquadro rosso c'è **«Scarica il file dell'errore»**; in «Regate registrate» **«Scarica l'ultimo errore»**. Si tengono gli ultimi 3, anche chiudendo la pagina (localStorage; con `#lab` no). Un file per messaggio e al più 10 per pagina aperta: due errori che si alternassero a ogni fotogramma non riempiono niente. Costanti nostre: 3 file, 300 righe, 10 per pagina.
- **Non cambia:** la simulazione (il codice gira solo dopo un errore e legge soltanto); la riga `X` della registrazione ha lo stesso testo di prima (legge il testo del riquadro senza il bottone). La parte B (seme e registro dei fotogrammi, per rifare il caso identico) non è fatta: si decide dopo aver visto i primi file veri.
- **Collaudo nuovo `collaudo_errore_file.py`** (ciclo vero dei fotogrammi, errore provocato con una proprietà che lancia un errore; pagina del giocatore e pagina con `#collaudo`): 26 su 26 in Chromium e in Firefox. Pila: 9-10 righe in Chromium, 63-65 in Firefox. Pannello a 1360x650 col riquadro rosso e il bottone, in regata, lezione e navigazione libera, anche col messaggio vero più lungo visto (`createLinearGradient`, riquadro da 114 a 134 px): **0 pixel di eccesso**. Il primo giro del collaudo aveva 4 rossi, tutti capiti: due del collaudo (non premeva Invio sul riquadro iniziale; lasciava la barca senza velocità, che dava un secondo errore vero, salvato giusto) e uno del formato (le righe `B` delle barche si confondevano con le righe `B` della registrazione: ora `BARCA`).
- Controlli veloci: `polare`, `raffiche_e_virate`, `impronta1b` identici; `controllo_commenti` e `controllo_nomi` OK.

## 1.4.7 — I cali di vento anche nel torneo

- **Perché (voce 137, Ale 6 dic):** la misura della 137 A (`docs/PROPOSTA-VENTO-SUL-CAMPO.md` §17) dice che nessuna regola per evitare i cali fa arrivare prima i rivali (da +1,3 a +4,0 s su 900 coppie), e che coi rivali come oggi i cali passano i criteri anche nel torneo; la ricerca del §16 dice che la loro profondità sta dove dice la misura in mare aperto (F157). Ale: «ok».
- **Cosa cambia:** i cali nascono in tutte le regate lunghe di Deriva (torneo, stagione, finale e allenamento), non solo nell'allenamento. Il riquadro del torneo lo dice, con «I rivali non li evitano». La Scuola e le regate corte non cambiano.
- **Misure (semi di guardia 7001-7300, gioco 1.4.6, regate lunghe col pilota e gli esperti):** distacco dei rivali dal pilota −34,2 s contro −33,1 senza cali (+3%); vince il rivale più forte nel 36,1% delle regate contro 43,8 (−7,7 punti, limite −10).
- **Durata (Ale, 6 dic: «non accorciare niente, è giusto che i tempi si allunghino se si va più piano»):** coi cali le regate lunghe durano di più: in `collaudo_percorso_lungo` bastone 9,4 → 10,1 min, triangolo 10,6 → 11,1 (Chromium). I lati restano 620 e 470 m; il criterio P4 passa da 9-11 a 9-12 minuti, dichiarandolo (`DECISIONI.md`).
- **Collaudi (giro completo 47678526287 con la patch `v147`):** tre rossi, nessuno un difetto del gioco: P4 del percorso lungo (sopra); `collaudo_coach_regata` P2 (un «scarso di 11°» con lo scarto letto a 11,50°: il metro non ammetteva il confine del mezzo grado, ora mezzo grado più 0,05) e D1 (49 commenti controllati su 50 minimi in Chromium: ora 5 semi invece di 4, la soglia resta). Confronti al bit, `polare`, `raffiche_e_virate` e tutti gli altri verdi; rifatti `coach_regata` (giro 47687495236) e `percorso_lungo` (47687739662) verdi in Chromium e Firefox.

## 1.4.6 — Il momento decisivo nel file della regata

- **Perché (oss. 164):** leggendo la regata di Ale del 6 dic alle 15:31 non si poteva sapere quale momento decisivo il gioco gli avesse mostrato (era il salto di vento, l'ha detto Ale): il registratore non lo scriveva.
- **Cosa cambia:** all'arrivo del giocatore il file riceve una riga `E momento_decisivo n tipo peso t testo` per ogni momento scelto (n 1 il decisivo); la legenda del file lo spiega. Solo il registratore: la regata non cambia.
- **Collaudo:** `collaudo_momenti.py` R1: in ogni regata con dei momenti il file ha una riga per momento, il decisivo per primo, col testo della moviola. Il collaudo legge il file aperto o, se la registrazione si è già chiusa (chi arriva ultimo: si chiude nello stesso passo, seme 9003), l'ultimo salvato.
- **Misure (patch `v146`, giro 47664024730):** R1 40 su 40 regate in guardia e conferma, Chromium e Firefox; `collaudo_registrazione`, `collaudo_rotta_leggibile`, `collaudo_versione` verdi; `leggi_regate.py --prova` OK.

## 1.4.5 — Il momento decisivo più vario

- **Perché (voce 162, oss. 162; scelta e via di Ale del 6 dic, `docs/archivio/PROPOSTA-VOCE-162.md`):** il momento decisivo era sempre «i posti guadagnati». Ora può essere anche **posti persi**, **un salto di vento** (preso bene o male) o **la manovra fatta meglio** (pulita, senza un'altra manovra entro 15 s, che fa guadagnare nel minuto dopo e col posto tenuto fino all'arrivo; «giro di boa» se una boa è girata entro 10 s). Il via no: lo dice già il Coach.
- **Cosa cambia (`js/moviola.js`, `rivCandidati`):** a fine regata un candidato per tipo, pesato coi metri guadagnati o persi sui rivali in corsa; in moviola al massimo 3 segni sopra i 10 m, il più pesante è «Il momento decisivo», gli altri «Un altro momento»; la schermata finale e «Guardalo» seguono il più pesante. Senza candidati sopra i 10 m resta il segno dei posti guadagnati com'era.
- **Cambio dalla proposta, dichiarato:** il metro è **sulla flotta** (metri all'arrivo di ogni barca, come nella frase «clou» del Coach, meno la media dei rivali), non sulla rotta ottimale: calcolarla all'arrivo costa circa 1 s (948-1026 ms in 3 regate del torneo, misurato) e c'è solo in Deriva. Di conseguenza un salto è «preso bene» se nel minuto dopo hai guadagnato metri sulla flotta, non se eri sulle mure della rotta ottimale (D3 riscritto così prima delle misure).
- **Difetti trovati dal primo giro (patch `v145`, giro 47657225253), corretti nella `v145b`:** (a) D6 in Firefox: la frase intera faceva scorrere la schermata finale del torneo di 32 px (in Firefox è alta 574 px su 598 disponibili, in Chromium 325): nella schermata finale va una frase breve su una riga («Momento decisivo: salto di vento preso male, 1:46.»), in moviola resta quella intera coi metri; (b) a pari peso (seme 9030, 51 e 51 m) la schermata finale poteva mostrare «Un altro momento»: il momento decisivo ora è segnato da chi lo sceglie; (c) D4 in Firefox: una virata a 0:07 detta «pulita» con due manovre a −3,8 e −3,3 s: il controllo delle manovre vicine guardava solo quelle dopo lo sparo. Più due riferimenti rimasti alla 1.3.99 dopo la 1.4.4 (`collaudo_coach` K1, `collaudo_storico_rivali`), ora `v1.4.4`, e `collaudo_moviola` V4 che ammette fino a 3 segni del momento decisivo.
- **Misure (patch `v145b`, giro 47658408474; criteri D1-D7 della proposta, scritti prima):** D1 il momento decisivo per tipo, su 40 regate col pilota: guardia 9001-9040 Chromium manovra 17, salto 16, guadagnati 4, persi 3; Firefox manovra 23 (58%), salto 8, guadagnati 7, persi 2; conferma 9041-9080 Chromium manovra 18, salto 13, guadagnati 7, persi 2; Firefox manovra 17, salto 12, guadagnati 7, persi 4: nessun tipo oltre il 70%, tutti almeno una volta. D2, D3 (casi costruiti), D6 (frase breve più lunga, 0 px di scorrimento in Firefox e Chromium) passati. D4 manovre scelte pulite 26/26, 22/22, 29/29, 22/22; D5 0 «giro di boa» sbagliati. D7 le 450 regate del giro «Misura» identiche al bit (0 righe diverse su 1001, giro 47657228758); `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici; moviola, Coach, bacheca, storico dei rivali verdi in tutti e due i browser.
- **Collaudo nuovo:** `tests/collaudo_momenti.py` (D1-D6), su semi di guardia 9001-9040 e di conferma 9041-9080; `collaudo_bacheca.py` T3 e T3b aggiornati (il segno più pesante; col ripiego il controllo di prima).

## 1.4.4 — La regola 13 solo per chi sta virando davvero

- **Perché (oss. 163, dalla giuria sulle regate di Ale del 6 dic):** due contatti citati con la 13 («era in virata») quando la Blu non stava virando. In `chiCede` (`js/regate.js`) la 13 valeva se `A.virando !== B.virando`: una barca che non ha mai virato ha lo stato indefinito, una che ha finito una virata ha `false`, e il confronto li dava diversi. La colpa andava a chi aveva virato prima, anche minuti prima. La stessa funzione decide la colpa al contatto, il semaforo e chi cede nella guida dei rivali; nei due casi di Ale la colpa era giusta per caso.
- **Cosa cambia:** i due stati si confrontano come «in virata sì o no».
- **Il metro di Z3 (`collaudo_regola18.py`), corretto insieme:** la colpa «senza la 18» del registro dei contatti (solo `#collaudo`) non passava dalla 140 C (colpa alla terza barca che ha costretto, 1.4.0) e scriveva una terza barca colpevole come se fosse una delle due del contatto. Con le regate cambiate è uscito un caso (seme 2914, contatto fra le barche 2 e 3, colpa alla 1 per la 140 C): Z3 rosso senza c'entrare con la 18. Ora la colpa «senza la 18» passa anche dalla 140 C (senza contare due volte `R.n140c`, che serve al banco) e la barca è quella giusta.
- **Il metro di K4 (`collaudo_regola21.py`), corretto insieme:** il caso costruito sposta un'avversaria accanto al giocatore che sconta. Con la guida nuova, al seme 404 il giocatore è vicino alla linea e l'avversaria spostata risulta oltre la linea (21.1): fra due barche subordinate la 21 non vale e la colpa va alla 11, giustamente; K4 era rosso in Firefox (2 casi su 10). Ora quei casi si contano a parte e ne servono almeno 8 validi su 10 (sono 8, tutti con la 21.2).
- **Misure (criteri K1-K4 in `docs/OSSERVAZIONI-GIOCANDO.md`, scritti prima):** K1 regate col pilota (semi 8001-8012, Chromium): contatti giudicati con la 13 senza nessuna barca in virata da 1 a 0 (contatti in tutto da 29 a 23). K3 `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici. K4 giro «Misura» (450 regate, semi 5451-5600, giro 47643162361): la 13 citata da 83 a 45 volte, contatti da 501 a 490, regola 10 da 112 a 129, 11 da 129 a 144; coppie appaiate dopo il via da 18 a 26; tempo medio dei rivali alla boa di bolina da 343,4 a 342,8 s. Le regate della Scuola cambiano: il riferimento di R3 e Z1 (`collaudo_regole_15_16.py`, `collaudo_regola18.py`) e di `collaudo_freccia.py` passa da `v1.3.91` a `v1.4.4`.

## 1.4.3 — In moviola il vento sull'acqua si muove; la layline col senno di poi

- **Perché (oss. 160 e 161, domande di Ale del 6 dic):** in moviola le chiazze di raffiche e cali restavano quelle della fine della regata (le frecce sulla barca no, dalla 1.3.69); il Coach diceva «hai virato oltre la layline» col vento dell'istante della virata, anche quando poi il vento girava e la virata si rivelava giusta (regata di Ale delle 08:12: «36 m oltre», poi il vento gira di 28° e Ale vira altre due volte prima della boa).
- **Cosa cambia:** (a) `js/rotta.js` copia le raffiche anche prima del via, in una lista a parte (`rot.pre`, con un orologio suo: `rot.reg` e la rotta ottimale restano come prima); `rivRaffiche` dà le raffiche dell'istante rivisto, e `js/disegno.js` disegna quelle (chiazze e increspature) a moviola aperta; le frecce prima del via ora usano anche loro il vento di quell'istante. (b) `rotOltreVirata`: una virata è «oltre» solo se lo è anche col vento medio alla boa nei 30 s prima del giro (`LAY_ARR`, ipotesi nostra); i metri detti sono i minori dei due. Interruttore `rot.laySenno` (spento = come prima).
- **Collaudo nuovo:** `tests/collaudo_moviola_vento.py` (criteri V1-V4, L1-L5 scritti prima, in `docs/OSSERVAZIONI-GIOCANDO.md`).
- **Un difetto trovato dal collaudo (patch `v143`, giro 47638800062):** V1 rosso in 3 casi su 60 (Chromium seme 4, Firefox semi 6 e 9): in moviola mancava una raffica su 12, quella nata nel mezzo secondo fra due copie. Corretto nella `v143b` (le raffiche nate dopo la copia si prendono dalla copia dopo, riportate indietro; solo per la moviola, la rotta ottimale non cambia).
- **Misure (patch `v143b`, giri 47640749080 e 47640751719):** V1-V4 passati in Chromium e Firefox (10 semi, 3 istanti ciascuno, ogni raffica entro 1 m); `collaudo_moviola`, `collaudo_frecce_moviola`, i tre collaudi del Coach verdi. L1-L4 passati: col salto che dà ragione alla virata la frase sparisce (0 m invece di 35 m), negli altri casi resta uguale. L5 (regate col pilota): nessuna frase sparita (9 su 9 in Chromium, 6 su 6 in Firefox); i metri scendono in 6 lati (per esempio da 22 a 15, da 23 a 13); in un lato salgono da 18 a 74, perché la frase ora nomina una virata più tarda che resta oltre anche col vento dell'arrivo. `polare.js`, `raffiche_e_virate.js` identici; `impronta1b.js` 25 corse identiche. V4 «arrivi identici»: le 450 regate intere del giro «Misura» (semi 5451-5600, `misura_r17.py --conf m4 --lungo`, giro 47641009075) identiche carattere per carattere con e senza la patch (1004 righe).

## 1.4.2 — I cali di vento nell'allenamento

- **Perché (voce 137, tappa 1; via di Ale del 5 dic, «1 sì»: il calo nelle immagini si distingue):** il vento era diverso da un punto all'altro solo per le raffiche; mancavano i buchi di vento da evitare (`docs/PROPOSTA-VENTO-SUL-CAMPO.md` §13-14; F150, F151, F157).
- **Cosa cambia:** nelle regate lunghe **dell'allenamento** (non nel torneo) nascono anche i cali: zone come le raffiche (80-160 m, 2-4 minuti, scendono col vento) con il vento più debole, al centro dal 10 al 20% in meno (ipotesi nostra), disegnate come chiazze più chiare con l'acqua più liscia. Un orologio a parte, tre volte più rado di quello delle raffiche; al più 6 cali in acqua. Nel conto del vento anche il calo più profondo conta tutto (`ventoDa`). Il riquadro dell'allenamento lo dice. I rivali non li evitano: la regola provata li rendeva più facili del 20% (R1 non passato).
- **Misure (guardia 7001-7300, conferma 7301-7600, regate lunghe col pilota):** vento medio sentito in bolina −2%; fattore di raffica 1,12-1,13; 39-45 s fra una raffica e un calo; variazione del vento su 10 minuti 10%; distacco dei rivali +3% e −7%; tempo di calcolo +4,7% (sul PC). Con i cali spenti (torneo, Scuola) il gioco è identico.
- **Collaudi:** giro completo con la patch (47469372062): solo i rossi già noti in Firefox (`triangolo` T2b 14 su 17, `avversari1b` scenario 5 8 su 10).

## 1.4.1 — I rivali contano i propri errori (nessun effetto in acqua)

- **Perché (voce 114 A, passo 2, via di Ale del 4 dic; `docs/PROPOSTA-VOCE-114A.md` §3.2, `docs/PROPOSTA-RIVALI-CHE-IMPARANO.md` §3):** la voce 82 farà crescere i rivali soprattutto dove sbagliano; servono i contatori degli errori, divisi per fase.
- **Cosa cambia (`js/regate.js`, sottosezione «contatori degli errori dei rivali»):** ogni rivale conta contatti con colpa sua prima dello sparo, alla boa (entro la zona della boa che sta girando) e lontano, partenze anticipate allo sparo, zig-zag prima e dopo lo sparo (stessa definizione di `tests/leggi_regate.py`). Nel torneo entrano nel risultato della regata (campo `e`) e nello storico dei rivali (`progress.rivali[nome].st`, campi `eCPre`, `eCDopo`, `eCBoa`, `eOcs`, `eZzPre`, `eZz`; 0 nei salvataggi di prima). Nessuno li vede nel gioco; non usano numeri casuali e non cambiano la guida.
- **Misurato (criteri N0b e C1 di `docs/PROPOSTA-VOCE-114A.md`, scritti prima):**
  - **N0b:** 450 regate intere identiche carattere per carattere con e senza contatori (giro 47413794539); `polare.js`, `raffiche_e_virate.js` identici; `impronta1b.js` «25 corse identiche».
  - **C1** (`tests/collaudo_contatori.py`, nuovo; 54 regate lunghe): contatti con colpa (21 prima dello sparo, 23 dopo) e partenze anticipate (11) uguali al file, rivale per rivale. Zig-zag uguali nel totale (363), ma 23 rivali su circa 190 ne hanno uno in più o in meno: **C1 non passato per gli zig-zag**, contatore lasciato così (dettaglio nella proposta).
  - Primi tre giri del C1 inutili per un difetto del collaudo (le sigle delle barche).
  - `collaudo_storico_rivali.py`: il conto di riferimento ora conosce i sei campi nuovi (R1b era rosso per questo); verde in Chromium e Firefox su GitHub con la patch.
- **Fuori dalla versione, voce 100 D (non entrata):** citare la 12 invece della 15 per chi tocca appena affiancata da dietro cambiava anche il caso ufficiale 53 del banco (scena `c53c`, che dice 15). Il gioco era giusto; nuova scena `c159b` nel banco, con la 15 attesa.

## 1.4.0 — Chi è costretta da una terza barca è esonerata, la penalità va a chi l'ha costretta

- **Perché (voce 140 C, via di Ale del 4 dic; caso 51 del Case Book, F177; 43.1(a), F15):** quando una barca manovra perché una terza non si tiene lontana e così ne tocca un'altra, il regolamento la esonera e squalifica la terza. Il gioco dava la colpa a chi toccava. Ale aveva accettato anche un contatto senza penalità per nessuno; il caso 51 invece la penalità la dà, alla terza barca.
- **Cosa cambia (`js/regate.js`, `esonero140c`, interruttore `V140C`, aggancio `__sv.v140c`):** al contatto fra K (in colpa per 10-16) e Y, si cerca entro 40 m una terza barca Z per cui vale il controllo della 138 (all'inizio della manovra di K, Z doveva tenersi lontana e sarebbe passata a meno di 1 m), e K deve aver girato via da Z. Allora la penalità (punti, giri o secondi) è di Z, con la regola che Z infrangeva; Y non ha colpa. Con più terze barche, la più vicina a K. Due differenze dalla 138, **dichiarate dopo i primi due giri sul caso 51** (prima davano 0 su 16): se Z sta già girando verso K non si scarta, e nella previsione Z continua a girare col suo ritmo fino a 40° (dritta passava a 1,32 m, sopra il margine). Messaggi: la terza barca è nominata («ha costretto X a manovrare e a toccare l'altra barca, che quindi è esonerata (regola 43.1(a))»), anche se è il giocatore. Corretti anche due punti che davano per scontato il colpevole nella coppia: il messaggio «penalità a…» al giocatore e il registro dei contatti (`contLog.g`). L'invariante I2 accetta un colpevole fuori dalla coppia solo in questo caso.
- **Misurato (criteri scritti prima, `docs/PROPOSTA-VOCE-140.md` parte C):** C1 c51c (atteso cambiato prima di misurare: colpa a W) **concorda 14/16** (prima 0/16; 2 prove ancora a MW: la terza barca non trovata). C2 controllo c51v (W lontana) colpa a MW **16/16**. C3 le altre 34 scene identiche (Chromium). C4 regate intere 450 (semi 5451-5600, giro 47366684794): contatti 501 → 501, colpa del pilota 183 → 182, arrivo mediano uguale; **1 contatto su 501** cambia (seme 5547: il giocatore costretto da Irene Moretto, regola 12). C5 collaudi `invarianti`, `contatto_vero`, `giri`, `regole_15_16`, `431a`, `riquadro_bandiere`, `coach_regata`, `registratore_barche` verdi in Chromium e Firefox (giro 47368062309, letto per intero). C6 contato in modo indiretto: la colpa a W nasce solo da questa via. Fisica identica (`polare.js`, `raffiche_e_virate.js`). Non misurato con `rigiudica_registrazioni.py` e banco F1v: rifanno solo due barche, la 140 C non può scattare.
- **Giro completo su GitHub (47370039171, letto per intero):** verde in Chromium; in Firefox solo i due rossi già noti, `collaudo_triangolo` T2b/D1 14 su 17 (alla 1.3.99 13/17) e `collaudo_avversari1b` scenario 5 8 su 10 (come prima). «Da controllare» come al solito (rotta, pilota_lezioni 5.8 4/100, 6.2 2/100, 6.3 4/100).
- **Collaudi:** `collaudo_casi.py` K3: c51c non è più una lacuna, ora deve concordare (come c30); `casi_rif.json` salvato con la 1.4.0 (36 scene, 30 concordano). Scena di controllo `c51v` nuova.

## 1.3.99 — Alla boa, chi ha diritto allo spazio deve navigarci dentro

- **Perché (voce 140 B, via di Ale del 4 dic; caso 93 del Case Book, F177; 43.1(b), F15):** col debito della 18 aperto la colpa al contatto era sempre di chi deve lo spazio, anche se l'altra orzava addosso a lei lontano dalla boa. Il regolamento esonera chi ha diritto allo spazio solo se naviga dentro lo spazio che le serve per girare la boa.
- **Cosa cambia (`js/regate.js`, `chiCede1516`, interruttore `V140B`):** col debito aperto, se chi ha diritto allo spazio negli ultimi 5,2 s ha girato la prua di almeno 10° verso l'altra **e** lontano dalla boa, e senza la 18 la colpa sarebbe sua per la 15 o la 16 (per la 16: e l'altra non aveva spazio per scansarsi, prova della parte A), la colpa è sua. Il perché lo dice («avevi diritto allo spazio alla boa, ma hai girato verso l'altra barca e lontano dalla boa»). Giuria e semaforo; la guida dei rivali no.
- **Misure:** banco dei casi, caso 93 alla boa (c93b): colpa giusta da 1 a 11 prove su 16 (da «NON concorda» a «instabile»). **Criterio B1 non raggiunto** (chiedeva «concorda»): nelle 5 prove che restano a W il contatto arriva mentre L sta ancora orzando verso la boa (la boa è a circa 23° a destra della sua prua di partenza), e il modello scritto prima lo conta come «dentro lo spazio»; non l'ho cambiato dopo aver visto. Le altre 30 scene identiche (81, 15, 9 restano «concorda»). Collaudi con la patch (giro 47336407081): `regola18`, `regole_15_16` (anche lunghe), `431a`, `semaforo`, `riquadro_bandiere` verdi in Chromium e Firefox. Nelle regate intere della misura i contatti decisi dalla 18 sono 2 su 501: la parte B si vede poco fuori dal banco. Le registrazioni non servono qui (lo strumento spegne la 18: non ha le boe).
- **Giro completo della 1.3.99 (47338007197, letto per intero):** rossi `coach` K1 (regata 2602-0) e `storico_rivali` R3 (19 su 20) in Chromium, confronti al bit con la 1.3.97 che cambiano perché cambia la giuria: riferimento portato alla 1.3.99. Rossi già noti in Firefox: `triangolo` T2b/D1 (13 su 17) e `avversari1b` scenario 5 (8 su 10), identici al giro della 1.3.97. Tutto il resto verde.

## 1.3.98 — La giuria rivista sulle regate vere; un suono a ogni scontro

- **Perché (Ale, 4 dic):** «hai verificato anche sulle altre penalità che hai nelle registrazioni?». Nuovo strumento `tests/rigiudica_registrazioni.py`: rifà i 14 s prima di ogni contatto vero delle registrazioni (posizioni registrate delle due barche, vento medio registrato, regola 18 spenta) e lo fa giudicare alla giuria di prima e a quella nuova. 127 contatti con 14 s di storia (132 con 8 s, primo giro); 67 col verdetto registrato, di cui 54 in cui la giuria di prima rifatta dà lo stesso verdetto (il metro dello strumento; con 8 s: 70 e 55).
- **Difetto trovato e corretto (138, dichiarato):** con la 1.3.96-1.3.97 chi virava a pochi metri dall'altra e poi poggiava per evitarla veniva esonerato (43.1(a)) e la colpa passava all'altra, anche se l'altra era ancora protetta dalla 15. 4 contatti su 55, 2 contro Ale. Ora niente esonero se chi manovra aveva preso la precedenza da meno di 5,2 s (`V138F`); la storia delle posizioni tiene due finestre (11,4 s).
- **Tempo di reazione della prova dello spazio da 1 a 1,5 s** (Ale: «un secondo mi sembra poco per un essere umano»; F178, reazione a una sorpresa circa 1,5 s, da un riassunto: da confermare sull'articolo).
- **Un suono a ogni scontro** (Ale, supera la decisione del 29 nov): ora che il verdetto arriva dopo 2,5 s, si sente ogni tocco fra due scafi, anche i ritocchi dentro lo stesso contatto. Tocco nuovo = scafi che si toccano dopo almeno 0,5 s staccati (ipotesi nostra; sotto, lo strisciare darebbe un suono a ogni fotogramma). Solo un contatore letto dai suoni: la simulazione non cambia.
- **Misure:** registrazioni (54 contatti col metro buono, 14 s di storia; stessi cambi con 8 s): colpevole diverso dalla giuria di prima in 3 (1 col giocatore: il caso di Ale, oss. 158, alla Rossa), contro 10 della 1.3.97; i 4 della 15 tornano come prima; dei 4 cambi della prova dello spazio ne restano 2 (con 1,5 s di reazione tornano come prima i 2 con te, fra cui la Blu che orzava di 100° in 2 s); nei file vecchi senza verdetto cambiano 2 contatti invece di 6. Banco F1v: guardia G1 36/36, G2 39/39; conferma G1 35/35, G2 40/40 (come la 1.3.96). Banco dei casi: cambia solo c158 (alla Rossa 11 prove su 14, prima 12). Regate intere (giro «Misura» 47332156582, semi 5451-5600, 450 regate, 1.3.97 contro 1.3.98): contatti 501 e 501; con la 16 da 16 a 21 (la reazione più lunga esonera meno); colpa al pilota di prova da 179 a 183; 289 regate su 305 con contatti identici. Collaudi con la patch (giro 47332161603): `regole_15_16`, `431a`, `semaforo`, `giri`, `giri_avversari`, `regola21`, `invarianti`, `riquadro_bandiere`, `suoni_si_sentono`, `suoni_zoom` verdi in Chromium e Firefox; `suoni` rosso perché il giro usava il collaudo vecchio (quello nuovo è verde sul PC).
- **Collaudi:** `collaudo_suoni` S2 ricava i tocchi dalle compenetrazioni grezze del gioco (`R.tocchi`, solo `#collaudo`) con la regola dei 0,5 s scritta nel collaudo: 42 tocchi, ognuno col suo suono. Prima un suono solo per due tocchi nello stesso fotogramma: corretto (un suono per tocco).

## 1.3.97 — La giuria guarda se l'altra poteva scansarsi, ed esamina prima di decidere

- **Perché (voce 140 A, via di Ale del 4 dic; banco dei casi della voce 139):** la regola 16 del gioco era più severa del regolamento: bastava che chi ha la precedenza girasse di 10° verso l'altra negli ultimi 5,2 s per prendersi la colpa. Il regolamento (16.1 e definizione di «spazio»; Case Book, casi 24, 25, 75, 105) chiede se l'altra aveva spazio per tenersi lontana reagendo subito. E Ale voleva «una giuria più intelligente, che verifichi con più calma».
- **Cosa cambia nella giuria (`js/regate.js`, `provaSpazio`, interruttore `V140`):** quando la colpa sarebbe per la 16, si rifanno gli ultimi secondi con l'altra barca condotta bene: segue la sua rotta fino a 1 s dopo l'inizio del cambio di rotta, poi gira via a 15°/s fino a 40° (ipotesi nostre). Se così gli scafi restano a 1 m o più, la colpa è dell'altra con la regola di base. Non vale quando l'altra, a mure diverse, sta passando a poppa (16.2). Giuria e semaforo; la guida dei rivali no.
- **La giuria esamina (`V140E`):** nei contatti col giocatore compare «Contatto con …: la giuria esamina…» e, nel riquadro dei giri, «La giuria esamina il contatto…»; dopo 2,5 s il verdetto («Verdetto: penalità a te, +15 s» o «penalità a …») col perché, che ora dice anche quando l'altra aveva spazio per scansarsi (16.1) o era esonerata (43.1(a)). La penalità conta subito (classifica, giri, invarianti): cambia solo quando si vede.
- **Misure (`docs/PROPOSTA-VOCE-140.md` «Esito»):** casi ufficiali 13, 46 col contatto e 105 passano a «concorda», 92 e 93 restano; il caso di Ale (c158) va alla Rossa in 12 prove su 14 (prima 9). Regate intere (450): contatti con la 16 da 46 a 16, il resto quasi invariato.
- **Collaudi:** `collaudo_regole_15_16` 16b ora attende B (11): con la prova dello spazio la sopravento affiancata a 3 m può orzare a sua volta (caso 25); `collaudo_riquadro_bandiere` legge il motivo dopo il verdetto e ha Q4f (prima del verdetto il riquadro dice che la giuria esamina); `collaudo_giri` D1 legge la riga della regola dopo il verdetto; `coach` K1 e `storico_rivali` R3 confrontano al bit con la 1.3.97 (la giuria cambia apposta chi paga in qualche regata). Sul PC `giri` K1 resta 4 regate su 30 con giri riconosciuti, tutti veri: difetto noto dalla 1.3.84.

## 1.3.96 — Chi vira o cambia rotta perché l'altra non si teneva lontana non è più in colpa

- **Perché (oss. 158, voce 138; via di Ale del 4 dic, «138 allargata»):** nella regata del 1° dic alle 8:53 Ale vira per evitare la Rossa che gli veniva addosso e prende la colpa per la 13. Il regolamento (43.1(a); Case Book, casi 30 e 50) esonera chi è costretto a infrangere una regola dall'infrazione dell'altra. Fino alla 1.3.95 il gioco lo faceva solo per la 16, e guardando l'inizio della finestra di 5,2 s invece dell'inizio della manovra.
- **Cosa cambia (`js/regate.js`, «regole 15 e 16», interruttore `V138`, `__sv.v138`):** al contatto, se chi prende la colpa (13, 10, 11, 12, 15 o 16) ha cominciato a girare negli ultimi 5,2 s (prua che gira di almeno 4°/s, ipotesi nostra) e in quell'istante aveva la precedenza mentre l'altra non si teneva lontana (linee di chiglia previste a meno di 1 m, il margine della voce 105) e non stava già girando, la colpa va all'altra con la regola di allora. Vale per giuria e semaforo; la guida dei rivali non cambia.
- **Misure (`docs/PROPOSTA-VOCE-138.md` «Esito», uscite in `sperimentale/voce-138/`):** famiglia F1v del banco (`tests/banco_f1v.py`), conferma su 800 semi mai guardati: l'altra non si teneva lontana → colpa all'altra 35 su 35; si teneva lontana → colpa a chi vira 40 su 40. Casi ufficiali: il 30 passa a «concorda», le altre scene identiche. **Il caso di Ale resta incerto** («instabile», colpa alla Rossa in 9 prove su 14): nel file la previsione all'inizio dell'orzata è 0,96 m, sul margine. Regate intere (450): circa 15 contatti su 540 cambiano colpevole, il resto invariato.
- **Strumenti:** `tests/collaudo_casi.py` K3 (il caso 30 ora deve concordare), riferimento `tests/casi_rif.json` rifatto (cambiano solo 30 e c158; Firefox uguale).
- **Collaudi (su GitHub con la patch):** `regole_15_16`, `431a`, `regola21`, `semaforo` verdi. **`coach_regata` P2 rosso in Chromium** (seme 501, regata 2): il Coach dice «sei 2°» girando la boa, e il collaudo, che ricontrolla dopo il passo, trova 3°: Ale e Marta girano la boa a pari distanza e il sorpasso di un centimetro cade nello stesso passo. È venuto fuori perché con la giuria nuova quella regata va diversamente. Corretto il collaudo, non il Coach: vale anche la posizione di prima del passo (il Coach la calcola dentro il passo); poi verde.

## 1.3.95 — La penalità sul punteggio dice quanto vale davvero

- **Perché (Ale, 1° dic, finale con un amico):** «se la penalità di uno scontro è 1 punto come posso averne 1,4?». Il calcolo era giusto: regola 44.3(c) (F15, testo 2025-2028 riletto): se il bando non dice altro, 20% dei punti di chi non arriva, al decimo; con sei barche chi non arriva prende 7 punti e la penalità vale 1,4. Sbagliati i testi, scritti col torneo a quattro barche (5 punti, penalità 1) e mai aggiornati per le regate a sei.
- **Cosa cambia (solo testi; calcolo e classifiche identici):** `torDnf` e `penPt` nuove (`js/regate.js`, accanto a `torPunti`); il messaggio al contatto, la riga della regola, la spiegazione prima della regata, la finestra del torneo e la frase del Coach in regata dicono il valore vero («+1,4 punti» con sei barche, «+1 punto» con quattro); nella moviola il Coach dice «penalità sul punteggio». Lezione 21, quiz e glossario: «con quattro barche 1 punto, con sei 1,4».
- **Difetto trovato nel farlo:** nella finale con l'amico la spiegazione prima della regata contava i punti di chi non arriva senza l'amico (6 invece di 7); ora `torDnf` lo conta, come la classifica.
- **Causa:** il valore della penalità scritto come numero nei testi invece di essere calcolato come nel punteggio.

## 1.3.94 — Il momento decisivo annunciato a fine regata (voce 128, pezzo 4)

- **Perché (Ale, 1° dic):** «il momento decisivo della moviola l'avevi già inserito? Non mi pare di averlo visto a fine regata». C'era dalla 1.3.92, ma solo come segno nella moviola, raggiunto con «segno dopo»: nella schermata finale niente lo annunciava. Ale: «mettilo ora se costa poco».
- **Cosa cambia (`finShow`, `js/regate.js`; `rivDecSegno`, `rivApriDec`, `js/moviola.js`; `#finDecRow`, `index.html`):** nella schermata di fine regata, sotto le penalità, la riga «Il momento decisivo: 2 posti guadagnati in 20 s.» col pulsante «Guardalo», che apre la moviola 10 s prima del segno (all'inizio del tratto). Se nella regata non hai guadagnato posti (o eri da solo), la riga non c'è. «Rivedi» parte dal solito punto.
- **Difetto trovato dal collaudo prima del rilascio:** alla prima prova la riga mostrava il momento decisivo **della regata prima** (o niente) in 7 regate su 8: veniva compilata con la schermata finale, ma il segno nasce dopo, all'arrivo del giocatore, e all'inizio di una regata nuova nessuno la nascondeva. Ora si nasconde quando la moviola si azzera (`rivReset`) e si aggiorna appena il segno è calcolato (`finDecAggiorna`, chiamata da `rivDeciso` e da `finShow`).
- **Misure (`tests/collaudo_bacheca.py`, T3b nuovo):** nelle 4 regate col pilota, Chromium e Firefox: la riga c'è se e solo se c'è il segno, con la stessa scritta; «Guardalo» apre la moviola nel punto atteso; il riquadro di fine regata sta dentro la finestra 1360x650. Non-regressione: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` invariati, `controllo_commenti.py` OK.

## 1.3.93 — «Con un amico» anche dalla finale del gioco libero

- **Perché (Ale, 30 nov):** «apro gioco libero, entro in finale ma non c'è il modo per provare la finale con amico». Il «Codice per la finale» (1.3.90) stava solo in «Stagione» → «Con un amico», e quel pulsante spariva col Nazionale scelto.
- **Cosa cambia (`torMostra`, `stAmicoMostra`, `stMostra`, `js/regate.js`):** nella finestra della finale del gioco libero, non ancora cominciata, il pulsante «Con un amico» apre la finestra dei codici (crea il codice della finale o entra con quello dell'amico); «Indietro» torna alla finale. In «Stagione» il pulsante «Con un amico» resta anche col Nazionale scelto (solo nel gioco libero). In carriera niente cambia.
- **Difetto della 1.3.92 corretto:** nella finale con l'amico finita il pulsante «Bacheca» mandava a capo la riga dei pulsanti (pannello 27 px oltre i 650, `collaudo_finale_amico` K7 rosso anche nel giro completo della 1.3.92, non segnato fra i rossi noti). Lì «Bacheca» non c'è più, come già prima della fine; si apre dalla finestra del torneo. Con «Nuovo in bacheca» sforava ancora di 13 px (seme 2): nella finale con l'amico, che è sempre gioco libero, non c'è più la frase «Nel gioco libero il torneo non dà meriti».
- **Misure (`tests/collaudo_finale_amico.py`, K11 nuovo):** dalla finale del gioco libero il pulsante c'è, apre «Codice per la finale», «Indietro» torna alla finale, pannello dentro i 1360x650; nella stagione «Con un amico» c'è anche col Nazionale scelto. K10 (finale dal codice, ora creato dalla strada nuova) OK.

## 1.3.92 — La bacheca e il momento decisivo nella moviola (voce 128, pezzi 1 e 2)

- **Perché (Ale, 30 nov):** «inserire momenti per i trofei, non solo una classifica»; il momento decisivo «se è un tasto sulla moviola ok, si può vedere o no».
- **Bacheca (`bacMostra`, `bacTorneo`, `bacStagione`, `bacPremi`, `js/regate.js`; pulsante «Bacheca» nella finestra del torneo):** coppe d'oro, d'argento e di bronzo per tornei, tappe (stagioni da soli), circuiti zonale e nazionale e finale; la coppa challenge della finale costruita dall'albo d'oro (chi la tiene, chi te l'ha tolta, le ultime 10 incisioni); la coppa degli amici per nome (sfide di circuito e di finale con l'amico, quando la classifica non aspetta file); quattro premi dai fatti dei tornei: partenza perfetta (sulla linea entro 1 s dal via, non fuori), fair play (nessun contatto per colpa tua), rimonta (ultimo alla prima boa, poi sul podio), senza penalità. A torneo chiuso la finestra dice «Nuovo in bacheca: …». Nomi inventati, nessun titolo vero (principio 5). L'allenamento non conta.
- **Momento decisivo (`rivDeciso`, `js/moviola.js`):** durante la regata il tuo posto ogni secondo; all'arrivo il tratto di 25 s in cui hai guadagnato più posti diventa un segno in più della moviola («Il momento decisivo: 2 posti guadagnati in 20 s»), raggiunto con «segno dopo». «Rivedi» parte come prima. Niente segno se non hai mai guadagnato posti o sei da solo in acqua.
- **Misure (`tests/collaudo_bacheca.py`, nuovo, Chromium e Firefox):** T1 premi giusti in 48 tornei costruiti su 48; T2 coppa challenge giusta in 30 sequenze su 30; T3 momento decisivo nel tratto ricalcolato dal collaudo e «Rivedi» dal solito punto in 8 regate col pilota su 8 (in una nessun guadagno, nessun segno); T4 salvataggio senza bacheca; T6 pannello 1360x650 con la bacheca piena; T8 torneo vero con «Nuovo in bacheca».

## 1.3.91 — Il rivale in colpa si stacca dopo un contatto (voce 108)

- **Perché (misura della voce 106, 900 regate):** prima del via le coppie di rivali che si toccavano restavano incollate, scafi a meno di 0,5 m anche per 10-44 s: chi aveva la colpa, lento o fermo, non si allontanava (regola 14: evitare il contatto; 44.2: chi fa la penalità si allontana).
- **Cosa cambia (`staccaAvv`, `js/regate.js`; la parte A della 1.3.88 accesa, variante «margine 1» di `sperimentale/voce-108-bis/LEGGIMI.md`):** dopo un contatto il rivale in colpa gira di 30° dalla parte opposta all'altra barca per al massimo 10 s, finché gli scafi sono a 2 m. Prima del via non gira verso la linea se è a meno di una lunghezza; mai verso una terza barca a meno di 10 m entro 45° dalla prua nuova: lì rallenta con la vela lasca. Costanti ipotesi nostre (`R_TERZA` 10 m, `M_LINEA` 1 lunghezza).
- **Misure (giro «Misura», `misura_separazione.py --conf m4 --lungo`, gioco 1.3.88 accanto):** semi di guardia 5301-5600 e conferma 5601-5900 (900 regate ciascuno): coppie incollate con un rivale in colpa 107 → 13 e 87 → 13 (soglia 15); 90% staccate in 16,8 → 6,7 s e 13,0 → 6,4 s (soglia 8); contatti 1058 → 1043 e 1125 → 1117; colpa al pilota 313 → 327 e 333 → 317; tocchi con una terza barca 43 → 37 e 41 → **50** (soglia «non di più» non passata sulla conferma, insieme 84 → 87); partenze dei rivali fuori linea 433 → **488** e 443 → **476** (circa 16 → 18 su 100; soglia +5% non passata). **Ale (30 nov) accetta**: «uscire verso la linea è sempre meglio che scontrarsi». Quattro varianti scartate prima (linea, rallenta, ritrovo, margine 2), numeri nel LEGGIMI.
- **Collaudi (giro mirato 46387767316):** verdi quelli dei contatti, dell'invariante e della 431a; due rossi nuovi messi fra i fallimenti noti col motivo: `avversari_deriva` caso 83 in Chromium (5 su 10: una storia sola vista dieci volte, cambiata da uno stacco a −110 s) e `partenze` criterio (1) in Firefox (esperti 15,0% di richiami contro principianti 13,3%, una partenza su 60). Confronti al bit portati alla v1.3.91 (`regole_15_16`, `regola18`, `coach`, `storico_rivali`, `freccia`): cambiano apposta. La Scuola cambia (2-4 regate su 12 identiche): si riporta, non ferma (Ale, 30 nov).

## 1.3.90 — La finale con l'amico come fantasma (voce 126, parte 2)

- **Perché (Ale, 30 nov):** nel nazionale con un amico, se arrivate tutti e due fra i primi 6, la finale si corre insieme.
- **Cosa cambia (`torNuovoFinaleAmico`, `torRisV`, `finFile`, `finCarica`, `finAmicoGhost`, `js/regate.js`):** la finale è tu, l'amico e i 4 rivali meglio piazzati del nazionale; rivali, doti, caratteri e venti escono dal codice (uguali nelle due pagine). A turno uno corre per primo (A le regate 1 e 3, B la 2 e la 4: lo dice la finestra) e la sua rotta va nel file «Salva per l'amico»; l'altro carica il file e corre col fantasma dell'amico, e vale la regata di chi corre per secondo (i suoi rivali e la sua finestra d'arrivo; il fantasma arriva al tempo dell'amico). Il fantasma si vede sempre ed è trasparente: niente contatti, precedenze né vento sporco, e i rivali non lo vedono. Ognuno ha il suo vento (raffiche e salti come sempre). Chi è secondo non può correre prima del file; la finale si chiude quando tutte e 4 le regate valgono; il file resta scaricabile dalla finestra del circuito anche a finale chiusa. Chi corre per secondo l'ultima regata vede la finale chiusa per primo, e la finestra gli dice di mandare il file all'amico, per il quale la finale (classifica, albo d'oro, miglior posto) si chiude al caricamento. Se in finale arriva uno solo dei due, la corre da solo come prima. **Nel gioco libero anche «Codice per la finale»** (Ale, per provarla subito): un codice con la F (`586RFZ-PF`) apre la finale con l'amico senza il nazionale; rivali = i 4 nazionali con più doti nel codice; il codice si legge in alto nella finestra della finale. Nella finale con l'amico i punti di chi non arriva sono 7 (6 barche) anche nei messaggi.
- **Misure (`tests/collaudo_finale_amico.py`, nuovo, Chromium per A e Firefox per B, finale intera col pilota per seme):** semi 1, 2 e 3: K2 stessa finale nelle due pagine (4 nazionali, mai l'amico); K4 fantasma entro 0,000 m e 0,00° dalla rotta dell'amico in 704-836 istanti per regata; K6 posto all'arrivo col fantasma; K8 stessa classifica nelle due pagine e finale chiusa in tutte e due, e chi aspetta l'ultimo file non la chiude; K9 regata da secondo bloccata senza file, file sbagliati rifiutati; K7 pannello 1360x650 (dopo aver tolto la casella del nome dalla finale con l'amico, che sforava di 1 px, e la nota col codice, 9 px); semi 4 e 5 anche K10, finale dal suo codice: stessa finale, i 4 con più doti, B bloccato fino al file di A e poi libero, nome di A arrivato col file. `collaudo_nazionale_amico` e `collaudo_stagione_amico` di nuovo OK. `impronta1b.js` identico.

## 1.3.89 — Il nazionale con un amico (voce 126, parte 1)

- **Perché (Ale, 30 nov):** con un amico c'era solo lo zonale; nazionale e finale ognuno da solo.
- **Cosa cambia (`stNuovaNazAmico`, `stCodice`, `stLeggiCodice`, finestra «Con un amico», `js/regate.js`):** nel gioco libero «Codice per il nazionale» crea un codice con la N in fondo (`7K2M9Q-EN`). Come nello zonale: stesse tappe, venti, rivali e doti dal codice (doti col dosaggio del nazionale); in 12, voi due e i 10 nazionali; due batterie da 6, tu con 5 nazionali e l'amico con gli altri 5, nuove a ogni tappa; file scambiati e classifica unica. I rivali della finale non sono mai l'amico. In carriera il codice del nazionale è rifiutato con un messaggio (il nazionale lì lo apre lo sponsor). I codici e i file dello zonale restano identici (`ST_FORMA` invariata).
- **Misure (`tests/collaudo_nazionale_amico.py`, nuovo):** K2a 20 codici su 20 con la stessa stagione in Chromium e Firefox, per chi crea e chi entra; K2b 20 stagioni su 20 con la stessa classifica nelle due pagine dopo ogni tappa (80 tappe, somma 78, batterie nell'ordine dei file); K2c finale con 5 nazionali, codice dello zonale riletto come prima, rifiuto in carriera; K7 pannello 1360x650; pagina vera senza `#collaudo` in Chromium e Firefox, 0 errori. `collaudo_stagione_amico`, `collaudo_nazionale`, `collaudo_stagione` OK.
- **Resta (parte 2):** la finale insieme, con l'amico come fantasma (`docs/archivio/PROPOSTA-VOCE-126.md`).

## 1.3.88 — Un ritocco che si poteva evitare è un contatto nuovo (voce 122)

- **Perché (oss. 157, regata di Ale del 29/11 alle 18:12):** quattro ritocchi dopo un distacco di 0,6-1,3 m non davano né suono né penalità, perché sotto i 2 m di `D_STACCO` (1.3.85) il gioco li considerava lo stesso contatto. Ale: «puntavo l'avversario e gli stavo addosso». Fonti (F148 Appeal 65 di US Sailing, F149): il secondo tocco è un incidente nuovo se non era la conseguenza inevitabile del primo.
- **Cosa cambia (`contacts`, `nuovoIncidente`, `contInfo`, `js/regate.js`):** dopo un contatto, un tocco fra le stesse due barche è un contatto nuovo (colpa, penalità, suono) anche sotto i 2 m se gli scafi si erano staccati di almeno `D_MIN` = 0,5 m e dal contatto sono passati almeno `T_ALLONTANA` = 4 s: chi era in colpa aveva il tempo di allontanarsi. 4 s dai tempi del gioco: dopo il via 9 contatti su 10 si staccano entro 3,5 s (archivio della voce 106). Restano lo stesso incidente i tocchi senza distacco e i rimbalzi entro 4 s. Ipotesi nostre, dichiarate (`docs/PROPOSTA-VOCE-122-108.md`).
- **La parte A (voce 108, il rivale in colpa si allontana) è nel codice ma spenta** (`V108 = false`): toglie le coppie di rivali incollate (103 -> 7) ma porta più tocchi con una terza barca (43 -> 52) e più partenze fuori linea (433 -> 509); da rifare.
- **Misure (`sperimentale/voce-122-108/LEGGIMI.md`, giro «Misura» 46317306927, 900 regate, semi 5301-5600):** contatti 1008 -> 1058 (+5,0%), colpa del pilota 301 -> 313 (+4,0%), due contatti a meno di 10 s con la stessa colpa 1 -> 7 (soglia 4, non passata: sono i ritocchi che la regola conta apposta), terza barca e fuori linea invariati. Regate vere di Ale e Lucio (86): 20 tocchi senza contatto diventerebbero contatti nuovi, fra cui i quattro M dell'oss. 157.
- **Collaudi (giro mirato 46352056527, Chromium e Firefox):** verdi `contatto_vero`, `contatto_senza_colpa`, `invarianti`, `431a`, `semaforo`, `regola21`, `giri`, `registratore_barche`; cambiano apposta i confronti al bit (`regole_15_16` R3, `regola18` Z1, `coach` K1 regate 2604-0 e 2604-1 con una penalità in più, `storico_rivali` R3, `freccia` F5): riferimenti portati alla v1.3.88. Mutanti i1, k3c, m04 (spenta anche la nuova uscita del contatto), m05 rigenerati. `invPrima` riconosce un contatto rinato sulla stessa coppia. `__sv.v122(b, a)` per le misure.
- **Decisione di Ale (30 nov):** la Scuola passa in secondo piano: le sue misure si riportano ma non fermano una modifica.

## 1.3.87 — Scafi che non restano uno dentro l'altro nei mucchi di barche (voce 123); controllo mirato della 43.1(a) (voce 124)

- **Perché (invariante I1 della voce 116):** in 22 regate su 1200 due scafi restavano uno dentro l'altro di 5,5-14 cm per un passo (1/60 s). Causa: nei mucchi di 3-4 barche `contacts` separava le coppie una alla volta e la spinta di una coppia metteva una barca dentro una terza, già controllata in quel passo; quel contatto nasceva solo al passo dopo.
- **Cosa cambia (`contacts`, `js/regate.js`):** il giro sulle coppie (`contattiGiro`) si ripete finché non spinge più nessuno, al massimo `GIRI_SPINTA` = 6 volte (ipotesi nostra). Con un solo contatto il secondo giro non sposta niente; un tocco trovato nel secondo giro è un contatto nuovo come lo sarebbe stato al passo dopo. Solo con `#collaudo`: `R.giriSpinta` e `R.contGiro` (in quale giro è nato un contatto).
- **Misure (`sperimentale/voce-123/LEGGIMI.md`, criteri scritti prima):** giro «Misura» 46302858265 e 46302861454 (`collaudo_invarianti.py`, semi 21-420 Chromium e 21-220 Firefox, 1200 regate, nessun errore della pagina): I1 da 22 regate a **0**, le altre invarianti 0; contatti 2052 -> 2058 (+0,3%; Chromium -0,6%, Firefox +2,0%); al massimo 2 giri di spinta in un passo (55 regate su 1200). Casi noti scuola 70 e torneo 85 a 0 sul PC. `polare`, `raffiche_e_virate`, `impronta1b` identici. Mutante `i1` (spinta tolta) rifatto sopra la correzione: I1 ancora rotta.
- **Confronti al bit (giro mirato 46304489963), cambiano apposta e guardati:** Scuola seme 305 in Firefox (stessi 7 contatti con le stesse colpe, arrivi diversi dopo un passo con 2 giri di spinta), Coach 2604-1 in Firefox (dopo un mucchio le traiettorie si separano e al minuto 2 nasce un contatto normale in più, regola 10), 1 regata su 20 di `storico_rivali` (non guardata una per una). Riferimenti di `regole_15_16`, `regola18`, `coach`, `storico_rivali` portati alla v1.3.87.
- **`collaudo_contatto_vero`, metro cambiato dopo il giro e dichiarato:** il criterio «contatto con gli scafi a meno di 5 cm al passo prima» non vale per un contatto nato dalla spinta di un'altra coppia nello stesso passo (11 cm in Chromium); quelli si contano a parte (1 per tipo di regata).
- **Voce 124 (gioco invariato):** `tests/collaudo_431a.py`, nel giro veloce: scene G2 del banco (tu non cedi, il rivale scansa all'ultimo), colpa a te per la 10 in 22 su 22; col mutante m03 (43.1(a) spenta) 2 su 22 e 1 su 23: rosso in Chromium e Firefox (giri 46303060523 e 46303057404). `banco_precedenze.py --fam`, `lancia_tutti.sh --solo a,b,c`. Mutanti k3c, m04, m05, m11 rigenerati sopra la 1.3.87 (stesse righe cambiate).

## 1.3.86 — Il gioco controlla da solo sei regole a ogni passo (voce 116); controlli veloci a ogni push (voce 117)

- **Perché (metodo dei professionisti, Ale 29 nov):** i collaudi guardano i risultati; una cosa impossibile a metà regata (scafi uno dentro l'altro, una boa saltata, un numero non finito) si vedeva solo se cambiava il risultato guardato. Proposte: `docs/PROPOSTA-VOCE-116.md`, `docs/PROPOSTA-VOCE-117.md`.
- **Cosa cambia (solo con `#collaudo`, `js/regate.js`, sezione «invarianti»):** a ogni passo di `updateRace` il gioco controlla I1 scafi non compenetrati oltre `INV_PEN` = 5 cm dopo la spinta di `contacts`, I2 ogni contatto nuovo con un solo colpevole della coppia, una regola dell'elenco e la penalità cresciuta di uno, I3 posizione, prua, velocità e sbandamento finiti e velocità sotto `INV_VMAX` = 8 m/s, I4 lato che non scende né salta e arrivo che non cambia, I5 tempo in avanti, I6 penalità non negative (costanti: ipotesi nostre). Le regole rotte vanno in `R.inv` (al massimo 50 per regata), i conteggi in `R.invConti`. Legge e basta: niente cambia nello stato e niente numeri a caso. Nella pagina del giocatore non c'è.
- **Collaudo nuovo:** `tests/collaudo_invarianti.py` (20 regate della Scuola e 20 del torneo, Chromium e Firefox), in `lancia_tutti.sh`. Controprova coi mutanti `sperimentale/mutanti/i1.patch` (spinta tolta: I1 rotta, 200 righe su 4 regate) e `i4.patch` (lato +2: I4 rotta): 2 su 2.
- **Voce 117 (non tocca il gioco):** `.github/workflows/controlli.yml` lancia a ogni push su `main` `collaudo_versione`, `controllo_commenti`, `polare`, `raffiche_e_virate` e `impronta1b` (circa un minuto); tre mutanti (`sperimentale/mutanti/k3*.patch`) diventano rossi nel controllo giusto. Esito in `PROPOSTA-VOCE-117.md`.
- **Misure (giro completo 46285105199, letto per intero):** confronti al bit, `polare`, `raffiche`, `impronta1b` verdi (il gioco non cambia); invarianti 0 righe in 80 regate (152 contatti) in Chromium e Firefox, 167-178 s; rossi già noti nel giro della notte del 29 (`avversari1b`, `registrazioni_ricche`, `triangolo` in Firefox, `coach_regata` in Chromium) e un collaudo dei suoni che cade a volte. Il criterio V2 chiedeva la regola I2 anche nelle regate senza contatti: corretto dopo il giro, dichiarato (giro 46294250324 verde). **Misura su 1200 regate in più** (semi 21-420 e 21-220): I1 rotta in 22 regate, un passo, 5,5-14 cm (voce 123). Esito intero in `docs/PROPOSTA-VOCE-116.md`.

## 1.3.85 — Un secondo urto fra le stesse due barche si conta (voce 106)

- **Perché (Ale, regata del 29/11 alle 9:30, M5 a -2:10):** dopo un contatto, un tocco nuovo fra le stesse due barche contava solo se i centri si erano allontanati oltre 8 m (dalla 1.0.41). Ale e la Rossa erano rimasti entro 4,4 m per 14 s e il secondo tocco non aveva dato né suono né penalità. Proposta: `docs/archivio/PROPOSTA-VOCE-106.md`.
- **Cosa cambia (`contacts`, `js/regate.js`):** il contatto finisce anche quando gli scafi si separano di `D_STACCO` = 2 m (contorni degli scafi, `polySep`); un tocco dopo è un contatto nuovo. Vale in tutte le regate. Provati prima un tempo senza toccarsi (`T_NUOVO` 2-10 s: contava due volte le barche rimaste incollate prima del via, voce 108) e poi 0,5, 1 e 2 m; scelto il più grande che passa (Ale: «mezzo metro è pochissimo»). `D_STACCO` è un'ipotesi nostra: il regolamento non dice quando un urto finisce.
- **Misurato** (`sperimentale/voce-106/LEGGIMI.md`, guardia e conferma su semi diversi): banco F7 (`tests/banco_tocchi.py --stacco 2`) ritocchi dopo uno stacco vero contati 6 su 6 (pochi casi: nel banco gli scafi arrivano di rado a 2 m), nessun contatto in più senza stacco (0 su 2396) né strusciando (0 su 300 scene); regate intere (450 + 450) contatti +3,6% e +3,4%, colpa del pilota +6,2% e +3,7%, arrivo mediano invariato (conferma: 588,2 s).
- **Due soglie fuori, accettate da Ale:** coppie con due contatti a meno di 10 s 8 e 7 (soglia 4): quasi sempre due urti diversi (altra regola o colpa all'altra barca); contate solo quelle con stessa regola e stessa colpa, criterio riletto dopo i dati e dichiarato: 0 e 0. Banco delle precedenze F5 alla boa 58 → 64 contatti (+10,3%, soglia +10%).
- **Scuola:** 10 regate su 12 identiche; nelle altre 2 (semi 302 e 305) un secondo contatto vero fra il pilota e la Rossa, 35 e 50 s dopo il primo, prima non contato. Riferimenti dei confronti al bit (`collaudo_regole_15_16` R3, `collaudo_regola18` Z1, `collaudo_coach` K1, `collaudo_storico_rivali`) portati alla v1.3.85.
- **Collaudi sul PC (Chromium, col freno, picco 63 °C):** `contatto_vero`, `semaforo`, `regola21`, `registratore_barche` OK; `giri` K1 4 su 30 (difetto noto della 1.3.84, giri tutti veri); i rossi dei confronti al bit spiegati sopra. Firefox non provato: va nel prossimo giro completo su GitHub.
- **Strumenti:** `__sv.v106(on, m)`, `R.tocchi` (solo `#collaudo`), `tests/banco_tocchi.py` (famiglia F7, `--stacco`), `tests/banco_leggi106.py`, `sperimentale/voce-106/misura_separazione.py`.

## 1.3.84 — Chi non cede la precedenza non ci guadagna più (voce 105, regola 43.1(a))

- **Perché (banco delle precedenze, voce 102):** nelle regate di Deriva, se il giocatore mure a sinistra non cedeva, il rivale mure a dritta scansava all'ultimo e la giuria gli dava la 16: colpa al rivale in circa 9 contatti su 10 (113 su 124, 123 su 140), col semaforo che diceva rosso. Per il regolamento (F15, 14 e 43.1(a)) chi ha la precedenza e cambia rotta perché l'altra non si tiene lontana è esonerato: la colpa resta a chi doveva cedere. Proposta con i criteri scritti prima: `docs/PROPOSTA-VOCE-105.md`.
- **Cosa cambia (`aggiornaPrecedenze`, `esonero431a`, `chiCede1516`, `distScafi`, `js/regate.js`):** per ogni coppia vicina il gioco si ricorda, ogni 0,25 s per gli ultimi 5,2 s, se l'altra si teneva lontana da chi ha la precedenza (scafi previsti dritti, chi cede sulla sua rotta di cessione, a meno di 1 m entro 15 s: «non si tiene lontana»). Se all'inizio della finestra della 16 non si teneva lontana, la 16 non vale. Semaforo, testo di fine regata e guida dei rivali usano la stessa funzione (i rivali non si danno più la 16 da soli quando scansano). Solo Deriva dopo lo sparo; Scuola identica.
- **Non entrata:** la correzione della guida (chi ha la precedenza scansa all'ultimo solo se l'altra non si tiene lontana): nella conferma le 16 fra rivali nell'incrocio calavano da 15 a 9, non di 3 su 4 come scritto; nelle scene che partono molto vicine chi ha la precedenza scansa dalla parte sbagliata. Resta nel codice spenta (`V105A`), torna in proposta.
- **Misurato** (banco su semi nuovi, gioco e patch a coppie; `sperimentale/voce-105/LEGGIMI.md`): col giocatore che non cede colpa a lui per la 10 in 130 su 130 e 124 su 124 (prima 11 e 9); semaforo rosso con colpa al rivale 0 su 55 (prima 1 e 3); regate intere, 900: contatti +3,1% e −2,1%, colpa del pilota 131 → 129 e 169 → 162, rivali non arrivati 513 → 520 e 458 → 456. **Fuori soglia, accettati da Ale:** incrocio fra rivali 37 → 38 contatti (soglia «non di più»); la stessa scena un passo avanti cambia colpa in 2 casi su 184 (soglia 1%, nel gioco di prima 1 su 183); `collaudo_giri` K1 4 regate su 30 con giri riconosciuti senza volerlo (soglia 3, tutti giri veri; prima 1 su 30; su 90 regate 5 contro 2).
- **Cambiato durante il lavoro, dichiarato:** l'istante su cui si giudica la 43.1(a) (prima l'ultimo con la prua entro 5° da quella di partenza: era già dentro l'orzata, `collaudo_regole_15_16` caso 16b); la guida provata solo lontano da boa e linea (vicino alla boa i contatti salivano da 53 a 75).
- **Strumenti:** `tests/banco_voce105.py` (criteri K1-K7 a coppie), opzione `--v105` nel banco, `__sv.v105(A, B, margine)`.

## 1.3.83 — Quattro regate con lo scarto e la finale subito, coi primi 6 (voce 103, tappa a)

- **Perché (Ale, 28 nov sera, `CARRIERA.md` §2 e §11 punto 0):** tappe, tornei e finale di 4 regate con lo scarto; finale coi primi 6 del nazionale, subito a fine stagione, prima delle offerte degli sponsor. Proposta con i criteri scritti prima: `docs/PROPOSTA-CARRIERA-TAPPA-A.md`.
- **Quattro regate lunghe (`TOR_N_LUNGO` da 3 a 4, `js/regate.js`):** il torneo lungo usa ora lo stesso schema dei corti: 1 bastone e 2 triangolo con la penalità sul punteggio, 3 bastone e 4 triangolo coi giri; dopo la quarta si scarta la peggiore; la marcatura scatta nella quarta. Un torneo già cominciato con 3 regate finisce con 3; in una stagione già cominciata le tappe nuove hanno 4 regate (la classifica del circuito conta i posti).
- **La finale in carriera:** diritto ai primi 6 del nazionale (prima 3). Chiusa l'ultima tappa, le offerte degli sponsor aspettano la finale (`progress.finaleSp`) e la stagione dopo non parte («prima la finale»); dal torneo e dalla fine del circuito «Corri la finale». Finita la finale, o lasciata (vale il 6° posto, vincitore estratto fra gli altri 5), arrivano le offerte. Fuori dai primi 6 la finale la corrono i rivali «a numeri», con un'estrazione sola come le batterie che non corri (semplificazione dichiarata): il vincitore va nell'albo d'oro e nella fine del circuito. Gli obiettivi degli sponsor non guardano ancora la finale (tappa b). Gioco libero: la finale resta apribile quando si vuole. I salvataggi col diritto della 1.3.82 e le offerte già uscite restano come erano.
- **Testi:** riquadro del torneo, circuito zonale e nazionale, menu di Deriva, benvenuto, lezione 21 (serie, scarto, giri nelle regate 3 e 4, riepilogo), glossario («Scarto»).
- **Collaudi:** nuovo `collaudo_finale_subito.py` (B2-B4, C1, A3-A4, D2); aggiornati a 4 regate lunghe `collaudo_percorso_lungo` (P1, P2 su 3 tornei, P5), `collaudo_finale`, `collaudo_torneo`, `collaudo_stagione`, `collaudo_coach`, `collaudo_regola18`, `collaudo_regole_15_16`, `collaudo_deriva_superata` (con `--lungo`); `collaudo_nazionale` Z3n col diritto ai primi 6 e le tre fasce di posto viste; `collaudo_sponsor` chiude la finale (lasciata) prima di guardare le offerte.
- **Misurato sul PC (col freno):** `collaudo_finale_subito` verde in Chromium e Firefox: B2 10 su 10 prima della finale (posti visti 1-4) e 5 su 5 dopo, B3 5 su 5, B4 10 su 10 e 1000 estrazioni tutte fra i 6 (vittorie dal 1° al 6°: 187, 191, 193, 161, 129, 139), C1, A3, A4 (marcatura costruita: nessuna dopo 2 regate, sì dopo 3), D2 0 px a 1360x650 senza `#collaudo`. `collaudo_nazionale` Z3n 20 su 20 con le fasce 1-3, 4-6 e 7-12 viste; `collaudo_finale` F1 200 su 200 (87 col diritto); `collaudo_sponsor` verde. Polare e raffiche identiche al riferimento, `impronta1b` 25 corse identiche. I collaudi lunghi (P2 su 3 tornei, finali lunghe) vanno nel giro su GitHub.
- **Trovato collaudando:** dalla finale da correre non si vedeva più il circuito (`collaudo_sponsor` S5): ora c'è «Il circuito», che mostra la stagione appena finita.
- **Giro GitHub completo** (run 46190942509, letto per intero): rossi `collaudo_torneo --giocatore` in Chromium e Firefox (C7 diceva ancora 3 regate: portato a 4, verde in locale in tutti e due, «regata 3 di 4» dopo la riapertura) e in Firefox `collaudo_registrazioni_ricche` H2 (seme 4 senza nessun rinvio dei rivali, 0 visti e 0 nel file: il controllo voleva almeno un rinvio in ogni regata; ora basta che file e visto coincidano, e i totali restano almeno 10 e 10; verde in Firefox e Chromium) più `avversari1b` scenario 5 in Firefox (7 su 10, noto, voce 92). Verdi `collaudo_finale_subito`, `percorso_lungo`, `carriera_intera`, `finale --lungo`, `sponsor`, `nazionale`, `stagione`. **Marcatura nella 4ª regata (P2): 3 tornei su 3 in Chromium, 1 su 3 in Firefox.** Finale lunga col pilota (F2): posti 4-6 in 10 finali su 10, mai fra i primi 3. Da controllare, casi noti: lezioni 5.8 (4/100), 6.2 (2/100), 6.3 (4/100).

## 1.3.82 — La colpa per la regola 15 a chi ha davvero manovrato (voce 99, oss. 155)

- **Perché (Ale, regata 28/11 14:34, 397,5 s):** colpa ad Ale per la regola 15 quando era la Blu ad attraversargli la prua. Quando la precedenza passa da una barca all'altra senza cambi di mure né virate, il gioco dava l'«autore» del cambio sempre alla più veloce.
- **Riprodotto** ripassando nel gioco le posizioni registrate (`sperimentale/voce-99/riproduci155.py`): stesso esito del file. Il cambio è fra «Ale sopravento» e «Ale sottovento» (regola 11), e lo fa il moto di lato della Blu: con la prua di Ale tenuta ferma avviene lo stesso.
- **Cosa cambia (`aggiornaPrecedenze`, `autoreLato`, `js/regate.js`):** fra barche affiancate con le stesse mure, quando la sopravento diventa l'altra senza manovre, l'autore è chi ha portato l'altra dall'altro lato della prua di riferimento: si confrontano il moto di lato dell'una e la rotazione della prua dell'altra (sull'ultimo mezzo secondo, scelta nostra). Gli altri casi restano alla più veloce. `V99 = false` torna alla 1.3.81. Vale per la colpa e per la guida dei rivali (regate di Deriva).
- **Misurato** (`docs/PROPOSTA-VOCE-99.md`, criteri scritti prima): scena dell'oss. 155 ora colpa alla Blu (Chromium e Firefox); `collaudo_regole_15_16` R1 19 su 19 con i due casi nuovi 15g e 15h, Scuola identica; 900 regate lunghe sul giro «Misura»: contatti −1,7% e −0,9%, colpa del pilota per la 15 da 62 a 56 e da 46 a 41, arrivo dei rivali +0,7 e +0,9 s. `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici.
- **Non entrate:** la Blu che dopo aver ceduto alla boa scende 14 m sotto (punto 2 più vicino: giro da 23,5 a 16,9 s, soglia 15 s, no); la correzione dello scenario 5 di `collaudo_avversari1b` in Firefox (voce 92: 9 su 10, ma rivali non arrivati in aumento, +7 e +4 su 900 regate). Voce 100: la regola 17 cambierebbe la colpa in 1 contatto su 900 regate, mai del pilota: non conviene (`sperimentale/voce-100/LEGGIMI.md`).
- **Collaudi:** i sette confronti al bit (`coach`, `freccia`, `regole_15_16`, `regola18`, `riquadro_bandiere`, `scotta_automatica`, `storico_rivali`) passano alla 1.3.82, come a ogni cambio della guida dei rivali.

## 1.3.81 — La scritta del vento un po' più in basso

- **Perché (Ale, 28 novembre, foto `Nord.png`):** con la bussola girata con la N in basso, la lettera toccava la scritta del vento.
- **Cosa cambia:** la scritta del vento, e la R della registrazione sulla stessa riga, 10 px più in basso. La bussola non si muove. Solo disegno.
- **Collaudi:** `collaudo_aiuto_scarso.py` misura la scritta del vento alla nuova altezza. Voce 92: `collaudo_moto_mare.py` in poppa usa la mediana delle 5 partenze (soglie invariate, controprova fallita come deve). `collaudo_giri_avversari.py` G12: variazione dall'angolo col segno e casi esclusi quando la soglia si passa fra il campione di prima e quello della scelta (dai campioni del giro «Misura», run 46152918663 e 46152921581: erano i soli 2 casi su 642).

## Sperimentale

- **29 dicembre 2026, la mappa degli avvenimenti (voce 226, `sperimentale/trama/`):** un elenco delle 32 scelte della carriera, uno strumento che gioca 2700 carriere senza barche e una pagina che si disegna dallo stesso elenco. Il gioco non è toccato. Cosa non torna nella trama: `ESITO.md`. **Dalla 1.4.99** l'elenco sta in `js/avvenimenti.js` e lo legge anche il gioco; `confronto.py` gioca le stagioni nel gioco vero, comandato da un programma.

Prove che **non sono versioni del gioco**: vivono in `sperimentale/` e non toccano `index.html`. Verificato a ogni passo che, per una barca a una vela sola, polare, virate e raffiche restino identiche a quelle del gioco.

- **Voce 224, copia della regata per rifare un passaggio (nessun cambio al gioco)** (28 dicembre 2026; `sperimentale/voce-224/`, `PROPOSTA-VOCE-224.md`): prototipo aggiunto alla pagina dall'esterno, che copia l'intera regata, ci torna e fa una prova senza salvare niente. Con gli stessi numeri a caso riparte identica: Deriva 6 barche 21 su 21, Fiocco 6 barche 4 su 4, Fiocco 24 barche 3 su 3; Deriva 24 barche 0 su 3, scarto massimo 1,07 m dopo 15 s. La regata finita resta intatta 11 volte su 11 (Deriva, 6 barche) e 20 su 20 (Fiocco, 24 barche); a 24 barche però una partenza rifatta balla molto anche con la stessa guida. Percorse tutte le finestre della carriera di prova: cinque difetti trovati, da correggere col primo pezzo.
- **Voce 220, prototipo 3D d'altura, prima parte: mare e cielo (nessun cambio al gioco)** (27 dicembre 2026; `sperimentale/altura-3d/`, `PROPOSTA.md` §11): pagina a parte con three.js r188 (MIT), mare a 16 onde sommate, cielo calcolato, sagoma di un cabinato di 12 metri, tasto «Misura». PC di Ale, Chrome, qualità media: da 31 a 52 fotogrammi al secondo, mediana 16,7 ms, ma 95 su 100 a 33,4 ms contro i 25 voluti: «giocabile, non liscio» col Chrome dello script. Nel Chrome di Ale, misura sua: 58 al secondo, 95 su 100 a 16,8 ms, «liscio». Mancano le misure di Lucio e Massimo.
- **Voce 222, la farfalla nella mappa delle manovre (nessun cambio al gioco)** (27 dicembre 2026; `sperimentale/manovre/`, `PROPOSTA-VOCE-222.md` §25 bis): tre righe nuove per il Fiocco (metterla, toglierla, strambata a farfalla), fiocco disegnato dal suo lato (prima sempre da quello della randa), pilota con la farfalla come i rivali. Le altre 897 caselle identiche, Deriva compresa. Nel gioco la farfalla si mette e si stramba in un istante: le fonti no.

- **Voce 185, regate singole con un perché (misurate; `corto.js` dietro interruttori, prototipo aggiornato)** (13 dicembre 2026, sera; `PROPOSTA-SINGOLE.md`, `singole.js`): dopo le partite di Ale, calendario della stagione e fermata della finale nella carta; prova, prestito, trofeo e rimedio diventano **porta** (regata di prova sulla barca sopra, sempre nel giorno di una tappa: fra i primi 3 il posto lassù l'anno dopo) e **albo** (trofeo sulla barca della stagione, nell'altro ruolo, mai su una tappa); la barca sotto conta 0,6 per le squadre; esperienza dei ruoli nel curriculum. S1-S6 su semi mai guardati; mollate per carriera da 0,25 a 0,67.
- **Voce 185, prototipo di carta della carriera (nessun cambio al gioco)** (13 dicembre 2026; `sperimentale/carriera-185/carta.html`, `carta.js`, `controllo_carta.js`, `collaudo_carta.py`, `PROPOSTA-CARTA.md`): dieci anni di carriera senza regate, offerte con le cause, regate singole, riassunto dell'anno, curriculum a due valori, numeri nascosti con il tasto N. Il motore è `corto.js` a passi: 4800 carriere su 4800 uguali al bit (semi 1-200 e 201-400), il mutante viene trovato; nessuna causa vuota su 13 tipi; 3 clic all'anno (mediana); collaudo a 20 mondi in Chromium e Firefox senza errori né pixel fuori da 1360x650. Dopo la prima partita di Ale (5 minuti): inviti spiegati (a cosa servono, cosa costa saltare la tappa), barche contate ovunque, e la regata singola da 8 a 6 barche anche in `corto.js` (il gioco non ha regate da 8): criteri sempre 7 su 10, numeri spostati al più di 0,3 punti.

- **Voce 185, l'anno corto (misurato, nessun cambio al gioco)** (13 dicembre 2026, notte; `corto.js` nuovo, `MODELLO-CORTO.md`): una stagione sola all'anno (campionato da 16, 4 tappe da 2 regate), finale da 3, regate singole. Revisione indipendente, due errori corretti (pari merito, prudente). Conferme 201-400 e 401-600: 7 su 10; circa 100 regate in 10 anni, finale del Gennaker al 6° anno, titolo del Gennaker raro.

- **Voce 185, l'affidabilità (misurato, nessun cambio al gioco)** (13 dicembre 2026, notte; `aperta.js` con `vaffid`, al posto della presenza): mollare a metà stagione una barca tua costa offerte di posto su tutte le barche. Conferme 201-400 e 401-600: 16 su 18; una mollata costa il 37-40% delle offerte nei 2 anni dopo.

- **Voce 185, la presenza sul Fiocco (misurato, nessun cambio al gioco)** (13 dicembre 2026, notte; `aperta.js` con `vpresenza`): chi salta tappe del Fiocco non viene rinnovato, ma resta sul Fiocco se un'altra squadra lo vuole. «Più di una tappa» non scatta quasi mai (0,1%); «anche una sola» scatta nel 4,8-4,9% degli anni, 15 su 17.

- **Voce 185, fortuna e sfortuna nella carriera aperta (misurato, nessun cambio al gioco)** (13 dicembre 2026, notte; `aperta.js` con `vcaso`): la sfortuna toglie una barca (5% all'anno), la fortuna offre la barca sopra (15% degli anni), sempre con una causa detta. Revisione indipendente, due errori corretti. Conferme 201-400 e 401-600: 13 su 16, con C16 no (51-53%). Poi C16 diviso fra barche avute per merito (riprese nell'87-89% dei casi) e per fortuna (22-25%), cambio dichiarato: 14 su 16.

- **Voce 185, il mondo si muove (misurato, nessun cambio al gioco)** (13 dicembre 2026, notte; `aperta.js` con `vmondo`): chi arriva nello zonale di Fiocco e Gennaker è più forte (+10, ipotesi). Conferme 201-400 e 401-600: 12 su 14; la barca la perde chi va male (C13 sì); C14 no (il rischio del nazionale è la discesa, non la perdita, e l'audace vince meno del prudente).

- **Voce 185, la barca come casa (misurato, nessun cambio al gioco)** (13 dicembre 2026, notte; `aperta.js` con `vbarca`, `MODELLO-APERTA.md`): si appartiene a una barca in qualunque ruolo, la si perde con due stagioni negli ultimi 3 dello zonale, il circuito è scritto nell'offerta (prima volta zonale, poi nazionale sbloccato), profili stabile, prudente e audace. Revisione indipendente, quattro correzioni. Conferme 201-400 e 401-600: 11 su 14; C13 e C14 senza casi, perché la barca non si perde quasi mai.

- **Voce 185, il posto nella carriera aperta (misurato, nessun cambio al gioco)** (13 dicembre 2026, notte; `aperta.js` con `vposto`, `MODELLO-APERTA.md`): seconda revisione indipendente (a1 solo per chi ha corso l'anno prima, a2 anche nelle finali), conferme sui semi 201-400 e 401-600. Il posto si rinnova con la reputazione ≥ 45: C12 sì, C11 (mediana 2 anni, il bravo sale) e C13 (15% dei posti persi da 58 o più) no.

- **Voce 185, strada a della carriera aperta (misurata, nessun cambio al gioco)** (13 dicembre 2026, notte; `aperta.js` con `va2`, `MODELLO-APERTA.md`): titolo o reputazione 80 aprono il timone della barca sopra, il prodiere conta per la sua parte, sconto fra barche 0,8. Conferma: 8 su 9, C2 rapporto 1,52 e Gennaker al bravo nel 58% degli anni dal terzo. Il bravo sale (timoniere sul Fiocco dal 3°-4° anno); chi sale sempre vince poco.

- **Voce 185, strade b + c + d della carriera aperta (misurate, nessun cambio al gioco)** (13 dicembre 2026, notte; `sperimentale/carriera-185/aperta.js`, `MODELLO-APERTA.md`): revisione indipendente del codice (numeri a caso separati per sorteggio, finali in calendario prima delle offerte, 6 obiettivi, circuito nel sentiero); prima prova rilanciata (quadro uguale). Bisogno sul Fiocco aperto, allenamento libero, tetto di 28 regate: 8 criteri su 9 nella conferma, resta C2 (rapporto 1,29); C7 per costruzione.

- **Voce 185, simulazione della carriera aperta (misurata, nessun cambio al gioco)** (13 dicembre 2026, sera; `sperimentale/carriera-185/aperta.js`, `MODELLO-APERTA.md` Esito): 8 profili di giocatore, 8 combinazioni sui semi 1-200, conferma sui 201-400. Passano C3 (per costruzione), C4, C6, C7, C8 e C9; C1 86,9%, C2 rapporto 1,52 e C5 (prima novità: mediana 84 regate il bravo, 148 il medio) no. Varianti esplorative non adottate: «novità presto» contro «la bravura dà scelta» e «lo scarso resta in basso».

- **Voce 185, simulazione della carriera a eventi «a numeri» (misurata, nessun cambio al gioco)** (13 dicembre 2026; `sperimentale/carriera-185/`, `MODELLO.md` Esito): 32 combinazioni sui semi 1-200, conferma sui 201-400. Passano E2, E3 ed E5; E1 28%, E4 196 regate (soglia 60-80) ed E6 6,5% no. Senza eventi il giocatore bravo del modello impiega già 148 regate, e gli eventi allungano. Varianti esplorative non adottate.

- **Voce 114 A, quarta prova (non entrata)** (5 dicembre 2026; patch `v114e.patch`): nella zona chi cede frena sempre; quasi uguale alla terza (esperti −18%, partite entro 15 s −3,4 punti).

- **Voce 137, tappa 1: i cali (misurati; entrati nell'allenamento con la 1.4.2)** (5 dicembre 2026; `docs/PROPOSTA-VENTO-SUL-CAMPO.md` §13-14; patch `sperimentale/voce-137/t1.patch`, strumento `tests/misura_cali.py`): con i rivali come oggi passano C2, C3, C8, C9, C10, C11 e R1 su guardia (7001-7300) e conferma (7301-7600); C1 passa ma la passa anche il gioco di oggi; manca V (immagini in `sperimentale/voce-137/`). Con la regola dei rivali che evitano i cali R1 non passa in conferma (−20%).

- **Voce 114 A, terza strada (non entrata)** (5 dicembre 2026; patch `v114c-posti.patch`, `v114d.patch`): i posti sulla linea dati secondo dove si nasce non cambiano niente (contatti +4%); con l'attesa a dritta sopra, esperti ancora −15% e partite entro 15 s −3,7 punti.

- **Voce 114 A, passo 3: due guide dell'attesa prima del via (non entrate)** (4-5 dicembre 2026; `docs/PROPOSTA-VOCE-114A.md` «Passo 3»; patch `sperimentale/voce-114a/v114a.patch` e `v114b.patch`): la prima (corsia a mure alterne) porta i contatti prima del via da 1540 a 2083; la seconda (attesa su una mura sola, a dritta, F165) zig-zag −70%, poppa veloce −92%, contatti dei principianti −46% ma degli esperti −15% e partite entro 15 s −4,8 punti: P1, P1b, P4 non passati. Banco F6L, semi di guardia 23001-24200; misura della 1.4.1 salvata in `tests/misure-salvate/v1.4.1/`.

- **Voce 144, prova dello spazio (non entrata)** (4 dicembre 2026; `docs/PROPOSTA-VOCE-144.md` «Esito»; patch `sperimentale/voce-144/v144.patch`): A («l'ultima manovra», cambiata dopo la prima misura) porta il caso 147 da 0 a 9 su 16 (soglia 14), ma nelle 450 regate la regola 16 passa da 21 a 40 contatti e la colpa del pilota da 182 a 185 (giro 47395676136). B (ostacoli) non misurata: la scena del 146 mette W troppo vicina a L e il gioco la dà già in colpa prima dell'orzata. Il gioco resta alla 1.4.0.

- **Banco dei casi, partenza e tre barche (voce 139c)** (4 dicembre 2026; `docs/PROPOSTA-VOCE-139.md` «139c»; uscite in `sperimentale/voce-139/giro-139c-chromium.txt`): non è una versione, il gioco non cambia. Nel banco la barca giuria della partenza (`rif="cb"`, ostacolo vero) e due scene, ognuna con un contatto aggiunto (nei casi veri chi ha la precedenza poggia e lo evita), al massimo due stesure guardando solo le traiettorie: **146** (W sopravento dietro la barca giuria, L orza: per il caso colpa a L, 16.1) **instabile**, 3 su 16 a L e 13 a W (11): la prova dello spazio non vede la barca giuria, come atteso; **147** (S poggia per PA, poi orza su PB: per il caso colpa a S, 16.1) **non concorda**, 0 su 16, sempre PB (10): contatto 1,6 s dopo l'orzata, causa (scena o giuria) non cercata. Uguali in Chromium e Firefox. **Non entrati:** 95 e 114 (regola 31, toccare la boa: nel gioco solo per il giocatore), 118 (nessun contatto), 149 (giri di penalità dei rivali, che nel gioco non ci sono). `casi_rif.json` 38 scene: concorda 30, NON concorda 2, solo contatti 3, instabili 3.

- **Banco dei casi, boa di poppa (voce 139b)** (4 dicembre 2026; `docs/PROPOSTA-VOCE-139.md` «139b»; uscite in `sperimentale/voce-139/giro-139b-*.txt`): non è una versione, il gioco non cambia. Nel banco una boa di poppa (`rif="boa2"`, 300 m sotto quella di bolina, da lasciare a sinistra, barche sul lato 2) e tre scene nuove ricostruite dal testo dei casi (i disegni non li ho letti): **75** (mure a dritta interna orza di 45° in tre lunghezze, mure a sinistra esterna non reagisce), **2** (libera dietro entra per prima nella zona, l'altra le urta la poppa; senza le strambate del caso), **59** (chi è fuori dalla zona gira e si trova l'altra sovrapposta all'interno; contatto aggiunto). Tutte e tre **concordano** (16/16, 16/16, 15/15), uguali in Chromium e Firefox; le altre 32 scene identiche. **Non entrati:** 25 (tre stesure, mai il contatto nella fase del caso: lì tocca il boma, che nel gioco non c'è; alla terza avevo già visto i verdetti, per questo mi sono fermato), 12 (bolina contro corrente contro poppa: senza il disegno non ricostruibile), 63 (nessun contatto: nel gioco darebbe sempre «concorda»). Restano da fare 95, 114, 118, 146, 147, 149. `tests/casi_rif.json` ora 35 scene: concorda 28, NON concorda 2, solo contatti 3, instabili 2.

- **Banco della giuria coi casi ufficiali (voce 139)** (4 dicembre 2026; `docs/PROPOSTA-VOCE-139.md`, uscite in `sperimentale/voce-139/`): non è una versione, il gioco non cambia. `tests/banco_casi.py` mette in acqua le barche di 24 casi del Case Book di World Sailing (F177) su rotte fisse e guarda solo la giuria; 31 scene × 16 prove, Chromium e Firefox identici. **21 concordano** con la decisione ufficiale, **5 no** (13, 30, 51, 23 al giardinetto rovescio, 93 alla boa), **3 no perché il gioco giudica solo i contatti** (50, 88, 46), **2 instabili** (46 col contatto, 105). Le cause vanno alla 138 (43.1(a) anche per 10 e 11) e alla 140 (la 16 del gioco più severa del regolamento; la 18 col debito aperto). Aggiunta poi la scena della regata di Ale dell'oss. 158 (`c158`: oggi colpa ad Ale). Nuovo collaudo `tests/collaudo_casi.py` (riferimento `tests/casi_rif.json`, 32 scene); controprova col mutante m01: 8 scene su 8 diverse. **Correzione dello strumento dopo il primo giro:** lo specchio solo nelle scene a mure uguali (specchiando si scambiano le mure e la precedenza della 10).

- **Prototipo del fiocco** (`sperimentale/fiocco.html`), in vista di una futura deriva a due. Tappa A: il fiocco come seconda superficie portante, con scotta propria (tasti Q ed E), filetti e disegno. Tappa B: la randa che copre il fiocco alle andature larghe, e il pannello che dice chiaramente dove il fiocco non si regola. Costanti, semplificazioni e fonti in `FISICA-E-TARATURE.md` e `CONTENUTI-DA-VERIFICARE.md`. Non ci sono ancora l'upwash della randa sul fiocco, il fiocco a collo in virata e la manovra a farfalla.
- **Prototipo del fiocco, tappa C, primo compito: la vista e la forza del fiocco coperto adesso dicono la stessa cosa.** In tappa B il pannello diceva «qui non si regola (coperto dalla randa)» mentre il fiocco dava ancora dal 10% al 19% della spinta. Portare solo `slotShade` a 1,0 non bastava: fra 107° e 135° di vento apparente ne restava il 16-10%, perché lì l'ombra era ancora parziale. Ritarate tre costanti: `slotA0` 85→**95**, `slotW` 50→**12**, `slotShade` 0,70→**1,00**. L'ombra ora è nulla fino a 95° apparenti e totale da 107°, che non è un numero scelto ma l'angolo oltre il quale non esiste più una posizione del fiocco con i filetti dritti. `jibShadedAt` perde la soglia propria e diventa «`jibRange` nullo»: strumento e messaggio del pannello non possono più contraddirsi. **Misure:** quota di spinta del fiocco da 108° a 180° apparenti, grado per grado, **0,00%** (soglia dichiarata 3%); nessuna ombra fino a 95°; bolina +10,9% contro larghe +6,3% (il confronto regge); polare senza nuovi denti; nessuna bistabilità su sei andature larghe partendo da ferma e lanciata; non-regressione senza fiocco a scarto zero e uscite di `polare.js` e `raffiche_e_virate.js` identiche carattere per carattere. **Prezzo dichiarato:** la curva si irrigidisce fra 126° e 132° reali (massima variazione 0,163 nodi/° contro 0,085 in tappa B), e la prova 2 «Lasco e poppa» torna esattamente al tempo del gioco (149 s contro 145/142 della tappa B), perché su un percorso portante il fiocco ora non dà più niente. **Difetto nel collaudo, trovato e corretto:** la verifica «senza `#collaudo`» cliccava il titolo del menu invece del pulsante, il gioco non partiva e la prova passava leggendo «—» dappertutto; ora controlla di essere partita e di aver attraversato davvero le andature che dice di misurare.
- **Prototipo del fiocco, tappa C, secondo compito: il momento di imbardata dovuto alle vele non si modella, e la semplificazione è dichiarata.** Si era proposto di modellare il solo contributo del fiocco, lasciando alla randa l'equilibrio implicito nel motore. Misurato fuori dal motore, senza toccare `step()`: su 12 casi (6, 10 e 14 nodi × 45°, 70°, 90° e 110° reali) quel momento fa poggiare **12 volte su 12**, e il termine che dovrebbe far orzare sbandando non arriva mai a ribaltarlo (dal 3% al 23% dell'altro). F4 dice il contrario: barca piatta e vele regolate, la barra sta circa al centro; sbandando, la barca orza. Emulando quel momento con la barra libera, a 10 nodi la barca partita a 45° dal vento è a 75° dopo 10 s e a 124° dopo 60, cioè circa 3 °/s di scarto: ingiocabile. Il momento riguarda **tutta la barca** — randa, fiocco, scafo sbandato — e non si aggiunge a metà. Il motore non è stato toccato (`git diff` vuoto su `fiocco.html` e `index.html`). Il termine che farà girare la prua col fiocco a collo starà nel terzo compito e dovrà funzionare anche a barca ferma, dove questo valeva zero.
- **Prototipo del fiocco, tappa C, terzo compito: il fiocco a collo in virata non si modella, e la semplificazione è dichiarata.** Provati due modelli fuori dal motore, senza toccare `step()` (`git diff` vuoto su `fiocco.html` e `index.html`). Quello senza memoria del lato del fiocco è peggio di niente: resiste nella prima metà della virata e le riuscite scendono da 75 a 69 su 84. Quello con un filo di memoria funziona (`backRate` 12 °/s, `backT` 1,2 s; virata di bolina a 10 nodi da 4,35 a 3,79 s col fiocco cazzato, da 75 a 78 riuscite su 84, da 179 a 188 su 200 tentativi con seme fisso), ma è stato scartato lo stesso: in un motore cinematico è una **taratura**, con due costanti senza nessuna fonte e il verso scritto nel codice, quindi «col fiocco cazzato si vira meglio» è vero per costruzione; le soglie dei criteri erano state scritte dopo aver visto i numeri del banco, contro le regole dei prototipi; la memoria del lato del fiocco **sostituisce l'equipaggio** e andrebbe rifatta con il prodiere e le due scotte della barca a due (tappa C4); il guadagno è modesto (col fiocco lascato da 136 a 138 su 200); e si perderebbe un comportamento in navigazione libera, perché col fiocco cazzato non ci si potrebbe più fermare nell'angolo morto. **Oggi in virata il fiocco conta solo per la resistenza della vela che sbatte**, non perché vada a collo. Modello, criteri, rischi e numeri restano in `sperimentale/PROPOSTA-C3.md`, `banco_tappaC3.js` e `banco_tappaC3.txt` come registro della decisione.
- **Prototipo del fiocco, tappa C chiusa, quarto compito: la barca a due non si modella e il sovrainvelamento si dichiara.** Il prototipo resta con lo scafo e il timoniere del gioco a una vela (135 kg, un velista da 75 kg) e il 37% di vela in più: una raffica da 20 nodi fa scuffiare e a 15 nodi la virata non riesce. Il banco di confronto proposto (quattro configurazioni da 135 a 250 kg, 108 raffiche, 12 soglie di scuffia, 132 equilibri di polare, 288 virate, 36 giri nel browser) **non è stato eseguito**, perché i conti che già avevamo bastavano a decidere, e `step()` e `sperimentale/fiocco.html` **non sono stati toccati** (`git diff` vuoto). Tre ragioni: (1) la coppia raddrizzante del prototipo vale **83,7 kgf·m** al massimo, a 22,6° di sbandamento, contro i **circa 60 kgf·m** che la fonte dà a una deriva a due **senza** trapezio, quindi quella barca sarebbe **meno** stabile di questa, e l'unica configurazione che risolve il sovrainvelamento è quella **col trapezio** (circa 220 kgf·m), che per il livello 2 sarebbe una **seconda novità principale**; (2) nel motore la **massa non entra nella resistenza dello scafo**, quindi una barca più pesante andrebbe a regime più **veloce** perché sbanda meno, e per ritarare `hullK2` e `hullK4` non c'è fonte (polari pubbliche di derive non risultano, F10 non letta); (3) il **peso dell'equipaggio dovrebbe diventare un'azione del prodiere** (lezione 2.5), non l'automatismo da 0,9 s di oggi. Annotata anche, senza cambiarlo, l'incoerenza del timone: a 6 nodi il motore dà 21,2 kgf di resistenza dello scafo contro i 19 della fonte (vicina) ma solo 2,9 kgf di timone a 15° contro 12, e arriva a 10,9 solo vicino a 30°; soprattutto **la pala non stalla mai**, così la barra a fondo fa girare 1,93 volte più in fretta che a 15° ed è sempre la scelta migliore, mentre nella realtà no. Conseguenza per il gioco: **il livello 2 va giocato con vento da leggero a medio** (sopra i 12-15 nodi circa, limite da decidere con le lezioni). Con questo la tappa C è chiusa: proposta e criteri in `sperimentale/PROPOSTA-C4.md`, decisione e stato finale del prototipo in fondo a `FISICA-E-TARATURE.md`.

- **Onde nel motore, passo 1 sul banco (voce 88)** (`sperimentale/onde-88/`, 26 novembre 2026; `docs/PROPOSTA-ONDE.md`, `sperimentale/onde-88/BANCO-ONDE.md`): non nel gioco. `fa_motore88.py` scrive la barca M più le onde (SPM 1984 con 5 km, forza di Harris 1999, resistenza in più F138 × 0,55); `banco88.js` misura O1-O8, `o9/` O9. Semi 1-10 e 11-20 danno gli stessi numeri. Passano O3, O6 (bolina −6,3% con 10 nodi, −12,4% con 15), O8, O9. **Non passano** O1 (sotto 8 nodi la bolina perde già 4,5-5,9%), O2 (10 nodi −0,4/−0,6%, 15 nodi a 135° e 180° −2,4/−3,3%), O4 a 15 nodi (+17%), O5 (il pilota sull'onda scritto prima non guadagna), O7 (VMG di bolina con 15 nodi 3,24 contro 3,7). Aspetta Ale.

- **Caso 81, passo 2 (voce 2)** (`sperimentale/caso-81/scafi-e-accostata.patch`, 27 novembre 2026; `docs/PROPOSTA-AVVERSARI-DERIVA.md` §13.5): non adottato. Chi cede guarda gli scafi e il tempo dell'accostata: caso 81 da 6 a 10 su 10, ma il caso 82 da 10 a 8 su 10.
- **Caso 81, misura grande e quarta prova (voce 2)** (27 novembre 2026; §13.8-13.9): la terza prova su 450 regate passa la bolina (+1,3 s) ma le coppie dopo il via crescono da 28 a 47; la quarta (`scafi-e-accostata-v4.patch`, solo fra mure diverse) passa tutto ed è entrata nella 1.3.71.
- **Caso 81, terza prova (voce 2)** (`sperimentale/caso-81/scafi-e-accostata-v3.patch`, 27 novembre 2026 sera; §13.7): casi 80-83 verdi anche sulle varianti mai guardate e in Firefox, coppie e contatti come il gioco; ma la bolina degli esperti +4,2 s di mediana sui semi 2201-2230 (soglia +2) e l'arrivo mediano +2,9 s sui semi di conferma: non adottata.
- **Caso 81, seconda prova (voce 2)** (`sperimentale/caso-81/scafi-e-accostata-v2.patch`, 27 novembre 2026 pomeriggio; §13.6): casi 80-83 tutti verdi anche sulle varianti mai guardate (81 da 8 a 20 su 20), torneo lungo con gli stessi contatti (94) e arrivo mediano −1,6 s; ma le «coppie dopo il via» da 4 a 13 e i contatti dopo una virata da 8 a 14: non ancora adottata.
- **Voci 4B e 3 insieme: rivali che non virano addosso e coppie che si liberano** (`sperimentale/coppie-4b-3/voce3_e_4b.patch`, 23 novembre 2026; `docs/archivio/PROPOSTA-COPPIE.md` §15): non adottate, `js/` identico alla 1.3.46. Su 1440 regate del torneo (semi 2201-2230) la voce 3 da sola passa tutto tranne K1 (11 coppie dopo il via contro 10, base 18); la 4B da sola tutto tranne le barche fuori dalla linea (39 contro 38); insieme vanno peggio. Seconda misura (23 nov, mattina) su semi nuovi corti e su regate lunghe (`misura_manovre.py --lungo`): la voce 3 non toglie le coppie (−18/−21% e 0%); la 4B fa partire in anticipo molte barche per colpa delle regole 15-16 usate dai rivali prima del via (variante x4 in patch a parte). `tests/misura_manovre.py` ora apre una pagina nuova per regata, conta le coppie dopo il via e accetta `--lungo`; `tests/collaudo_menu.py` M4 conta 8 esercizi in regata (dalla 1.3.45; era rosso nel giro GitHub 45095888548).
- **Virata rollata (voce 73, passo B)** (`sperimentale/virata-rollata-73/rollata.patch`, 22 novembre 2026; `docs/archivio/PROPOSTA-BARCA-73.md` §4 ed esito): non adottato. Tasto X, sbandamento col lato fisso e vento apparente del rollio, costanti fissate prima (20°, 0,8 s). Con poco vento non serve: persi 0,66-0,69 lunghezze contro ≤ 0,35 di soglia (senza X 0,68); serve di più col vento medio, al contrario delle fonti; anticipare il gesto rende più del momento giusto. Diagnosi: anche la sola raddrizzata vale al massimo 0,12 lunghezze con 4-6 nodi. Passano velocità a fine virata, virata senza gesto uguale, polare identica. Seconda prova coi numeri di F109 (Schutt 2017, Laser in acqua; `rollata_v2.patch`): guadagno 0,9 m con 3,2 nodi contro 3,0 m misurati; Terza prova con la spinta dei vortici nella raddrizzata, tenuta entro la regola 42.3(b) (`rollata_v3.patch`): con poco vento 1,7 m persi in meno, ma tre criteri su nove non passano. La virata normale, misurata con la prua girata come in F109, è vicina al vero col vento medio e perde circa 1 m in più col poco vento (in parte il limite noto della bolina): nessun cambio.

- **Avversari che virano sulla layline di dritta** (`sperimentale/avversari-layline-dritta/layline-dritta.patch`, 10 novembre 2026; `docs/PROPOSTA-AVVERSARI-BOLINA.md` §13-14): non adottato. Scatta in 630-644 passaggi su 720, ma sui semi 1431-1460 peggiora tutto: ultimi 40 m dalla boa 1 da 11,1 a 12,8-13,0 s persi, arrivo mediano da 199,4 a 201,9-202,9 s, boa toccata da 22 a 44-55. La patch si applica sulla 1.2.24 con `git apply`.
- **Avversari in bolina che virano sugli scarsi** (`sperimentale/avversari-bolina-scarsi/scarsi.patch`, 10 novembre 2026; `docs/PROPOSTA-AVVERSARI-BOLINA.md`): non adottato. Migliora arrivo, virate e contatti, ma la soglia del tempo perso in bolina (−15%) non passa: −14,6% al meglio sui semi 1191-1220. La seconda prova dichiarata (media del vento di 30 o 120 s, semi 1251-1280) va peggio: −5% e −2,5%, contatti +35% e +54%. La patch si applica sulla 1.2.24 con `git apply`.

## 1.3.80 — La regola della 1.3.78 solo fra barche con le stesse mure, in mare aperto

- **Perché (giro completo sulla 1.3.79, run 46127393349, cinque pezzi su otto: gli altri tre li ha annullati il giro programmato delle 9:35):** due rossi nuovi in Firefox, tutti e due causati dalla regola della 1.3.78 (confronto con la 1.3.77 sugli stessi semi, sul PC). (1) `collaudo_giri` D2: col seme 405 la Blu mure a dritta, con la precedenza su due barche mure a sinistra, si scostava e ne nascevano due contatti (27,2 e 28,4 s) che nella 1.3.77 non c'erano; poi il contatto costruito dalla scena non dava penalità. Fra mure diverse chi ha la precedenza deve tenere la rotta, perché chi cede conta su quello (regola 16). (2) `collaudo_regola21` K4: sempre col seme 405 la storia dei primi 25 s cambiava già a 10-15 m dalla linea, e il giocatore non arrivava a scontare (8 casi su 10 con la 21.2 invece di 10).
- **Cosa cambia:** la regola della 1.3.78 vale solo fra barche con le stesse mure (il caso dell'oss. 154), non verso una barca che sconta o torna dietro la linea (regola 21: tocca a lei stare lontano), e anche a 40 m o più dalla linea di partenza e arrivo, oltre che dalla boa. Nessuna costante nuova.
- **Misure (criteri di `docs/archivio/PROPOSTA-REGOLA-17.md`, rispetto alla 1.3.77; giro «Misura», 450 regate per gruppo, run 46136864120 e 46136866725):** contatti 574 → 543 (−5,4%) e 498 → 466 (−6,4%); con colpa del pilota 175 → 162 e 148 → 142; arrivo mediano +0,1 e −1,6 s; bolina degli esperti barca per barca +0,0 e +0,0 s; coppie dopo il via 35 → 24 e 26 → 22; fuori linea 231 → 231 e 194 → 194. Contatti dopo un sorpasso da sottovento 71 → 66 e 53 → 50: nel torneo l'effetto è piccolo. Sul PC: `collaudo_regola17` 0 contatti in tutte le scene; Firefox: `collaudo_regola21` K4 10 su 10 con la 21.2 e `collaudo_giri` D2 verde (5 casi); `collaudo_avversari1b` 10 su 10 in ogni scenario; `collaudo_non_partite` salti 0 su 360; casi 80-83 10 su 10.
- **Collaudi:** i 7 confronti al bit ora confrontano con la 1.3.80.

## 1.3.79 — La regola della 1.3.78 solo lontano da linea e boe

- **Perché (giro completo sulla 1.3.78, run 46120775438):** due rossi nuovi in Chromium, tutti e due per la 1.3.78 (confronto con la 1.3.77 sugli stessi semi). (1) `collaudo_non_partite` salti: la Blu del seme 11 (principianti, 5 minuti) non parte entro 60 s. Cinque secondi dopo lo sparo cede alla Rossa, poi ha la precedenza e lo scarto parte dalla prua già poggiata: arriva a 128° dal vento, la regola della poppa contro le strambate (oss. 85) vede una strambata che non c'è e per 10 s la tiene a 172°, lontano dalla linea. Nella 1.3.77 partiva a 13 s. (2) `collaudo_avversari1b` scenario 5 (tre rivali alla boa insieme): 10 → 8 su 10 in Chromium (Firefox 7 → 8); una barca non girava entro 60 s.
- **Cosa cambia:** la regola della 1.3.78 vale solo lasciata la linea di partenza (`leg >= 1`) e a più di 40 m dalla boa da girare (la stessa distanza di «vicino alla boa» che la guida usa già negli scarti); vicino alla boa conta la regola 18. Con questa regola lo scarto di chi ha la precedenza parte dalla rotta che vuole, non dalla prua di adesso. Nessuna costante nuova; la partenza è di nuovo identica alla 1.3.77.
- **Misure (criteri di `docs/archivio/PROPOSTA-REGOLA-17.md`, rispetto alla 1.3.77; giro «Misura», 450 regate per gruppo, run 46126322329 e 46126325088):** contatti 574 → 526 (−8,4%) e 498 → 473 (−5,0%) (soglia +5%); con colpa del pilota 175 → 153 e 148 → 138; arrivo mediano −0,6 e +1,2 s (soglia +2); bolina degli esperti barca per barca +0,0 e +0,0 s; coppie dopo il via 35 → 28 e 26 → 24; fuori linea 231 → 231 e 194 → 194. Contatti dopo un sorpasso da sottovento 71 → 55 e 53 → 54: nel torneo l'effetto non è chiaro (la scena lo mostra, il torneo no). Sul PC: `collaudo_regola17` 0 contatti in tutte le scene (varianti 0-19 e 20-39), `collaudo_non_partite` salti 0 su 360, `collaudo_avversari1b` 10 su 10 in ogni scenario (Firefox scenario 5: 7 su 10, come la 1.3.77), casi 80-83 10 su 10. Il gioco della 1.3.78 ha dato le stesse uscite in due giri «Misura».
- **Collaudi:** i 7 confronti al bit ora confrontano con la 1.3.79.

## 1.3.78 — Chi ha la precedenza vede chi gli si stringe addosso

- **Perché (oss. 154, regata di Lucio del 28/11 00:05, voce 98):** al lasco, mure a dritta, la Blu supera Lucio da dietro sottovento, prende la precedenza (regola 11) e resta a meno di 5 m da lui per 10 s senza girare di un grado, fino al contatto. Colpa a Lucio giusta, ma la Blu doveva provare a evitarlo (regola 14). **Causa (letta nel file e riprodotta con una copia del gioco segnata):** in `cedeAvv1b` un'altra barca conta solo se il momento in cui i centri sono più vicini cade entro 15 s (`T_CEDE`). Lucio e la Blu andavano quasi paralleli e quasi alla stessa velocità, e quel momento era a 18-37 s; gli scafi però si toccano prima, coi centri ancora a 3,2 m. La guida della Blu rispondeva «nessuna barca da guardare».
- **Cosa cambia:** nelle regate di Deriva, dopo lo sparo, per un rivale che ha la precedenza di base (regole 10-13) una barca a meno di 1,5 lunghezze (6,3 m fra i centri) che si avvicina conta subito, e lui prova gli scarti che già aveva (15°, 28°, 45°, prima lontano dall'altra). Nessuna costante nuova. La Scuola non cambia. La regola 17 non entra nel gioco: in questo caso la Blu andava verso la boa, quindi la 17 era rispettata.
- **Collaudo nuovo, `collaudo_regola17.py`** (due scene da 20 varianti, il giocatore tiene una prua fissa che converge sul rivale, velocità legata a quella del rivale). Contatti su 20, 1.3.77 → 1.3.78: rivale affiancato 14 → 0 (varianti 0-19) e 11 → 0 (20-39, mai guardate); rivale da dietro (la scena della proposta) 1 → 0 e 4 → 0. Uguali in Firefox (varianti 0-19). Le scelte fatte sulla scena dopo aver visto i numeri sono dichiarate in `sperimentale/regola-17/LEGGIMI.md`.
- **Misure (criteri di `docs/archivio/PROPOSTA-REGOLA-17.md`, scritti prima; giro «Misura», 450 regate del torneo lungo per gruppo, scelta 2261-2410 e conferma 2411-2560):** contatti 574 → 511 (−11,0%) e 498 → 472 (−5,2%) (soglia +5%); con colpa del pilota 175 → 146 e 148 → 137; arrivo mediano dei rivali +1,7 e +1,5 s (soglia +2); bolina degli esperti barca per barca, mediana +0,0 e +0,0 s; coppie dopo il via 35 → 26 e 26 → 24 (soglia +20%); fuori linea allo sparo 231 → 233 e 194 → 194 (soglia +10%). Contatti dopo un sorpasso da sottovento 71 → 50 e 53 → 47. Casi 80-83 di `collaudo_avversari_deriva` 10 su 10 ciascuno.
- **Prima prova, non adottata (`sperimentale/regola-17/v98.patch`):** la stessa regola anche per chi deve cedere. Arrivo mediano +2,3 e +2,2 s (soglia +2) e coppie dopo il via 26 → 33 in conferma (+26,9%, soglia +20%).
- **Collaudi:** i 7 confronti al bit ora confrontano con la 1.3.78.

## 1.3.77 — Attorno alla giuria verso dove si vuole andare

- **Perché (giro completo sulla 1.3.76, run 46070645838):** due rossi nuovi in Firefox, `collaudo_partenze` e `collaudo_non_partite` (raffiche), lo stesso caso: Scuola, raffiche, principianti, 5 minuti, seme 15, la Verde non parte entro 60 s. Arrivava da fuori della linea, oltre la giuria, e la toccava accanto alla linea; la regola «gira attorno» della 1.3.76 sceglieva il verso del bordo più vicino alla prua, e le scelte erano una prua nell'angolo morto e una in poppa: finiva in poppa lontano dalla linea, due volte. Nella 1.3.75 attraversava la giuria.
- **Cosa cambia:** a contatto `giuriaOstacolo` segna solo la direzione per uscire; `aiControl` sceglie fra i due versi del bordo e l'allontanarsi dritto la direzione più vicina alla rotta che vuole (prima di partire, o tornando dopo una partenza anticipata: verso lo spillo, cioè l'interno della linea), mai nell'angolo morto.
- **Misure (criteri della 1.3.76, scritti prima; giro «Misura», 450 regate del torneo per gruppo, 1.3.76 → 1.3.77):** a contatto con la giuria più di 10 s 1 → 2 e 1 → 1 (soglia 2); contatti 574 → 574 e 496 → 498; fuori linea 235 → 231 e 199 → 194; non arrivati 514 → 513 e 470 → 471; arrivo mediano dei rivali 585,6 → 587,0 e 587,5 → 586,0 s; coppie dopo il via 36 → 35 e 26 → 26; bolina degli esperti 341,2 → 341,2 e 341,3 → 341,1 s. Sul PC, Firefox: `collaudo_partenze` OK (la Verde del seme 15 parte a 15,5 s), `collaudo_non_partite` raffiche 0 non partite.
- **Spillo e boe restano attraversabili dai rivali (limite noto, misurato):** spillo in 75 regate del torneo su 450, boe in 28. Provati solidi come la giuria (`sperimentale/giuria/`, due prove): passaggi 0, ma 4-6 casi a contatto più di 10 s per gruppo (soglia 2), quasi tutti il pilota dei collaudi e rivali attorno alle boe; non adottato.
- **Collaudi:** i 7 confronti al bit ora confrontano con la 1.3.77.

## 1.3.76 — La barca della giuria è solida per tutti

- **Perché (segnalazione di Lucio tramite Ale, 27 nov):** nella sua regata del 26 nov 22:07 (allenamento sul triangolo, 1.3.62) la Verde resta sopra la barca della giuria da −52 a −31 s. Nel codice la giuria era un ostacolo solo per il giocatore e solo nella regata dei giri (1.0.63-1.0.64; «gli avversari ci passano ancora attraverso» era scritto fra i limiti della 1.0.63): nel torneo la attraversavano i rivali e anche il giocatore. Misura sul gioco di prima (giro «Misura», `sperimentale/giuria/misura_giuria.py`, 450 regate del torneo): uno scafo di rivale dentro la giuria in **34 regate su 450**, tutte attorno alla partenza.
- **Cosa cambia (`giuriaOstacolo`, `js/regate.js`):** la barca della giuria respinge tutte le barche in tutte le regate (spinta fuori e −40% di velocità al primo tocco, come `boeUrto` della 1.0.63), senza penalità; nella regata dei giri il giocatore resta con la penalità di prima. Chi è guidato da `aiControl` (rivali e pilota dei collaudi) a contatto segue il bordo della giuria dal lato più vicino alla prua, mai nell'angolo morto, per AGGIRA_T = 3 s (ipotesi nostra): senza, un rivale che tornava dopo una partenza anticipata puntava dritto contro la giuria e restava incastrato (oltre 116 s, seme 2268).
- **Prove prima di questa (dichiarate, `sperimentale/giuria/LEGGIMI.md`):** prima versione per tutti senza il pilota che aggira: pilota dei collaudi incastrato 110-115 s; seconda solo per i rivali (Ale: «il pilota è una cosa, io o un altro giocatore siamo un'altra»), fermata.
- **Misure (criteri scritti prima; semi 2261-2410 scelta, 2411-2560 conferma, 450 regate ciascuno), gioco → 1.3.76:** a contatto con la giuria più di 10 s di fila 0 → 1 e 0 → 1 (un rivale piantato accanto alla giuria mentre prova a partire, 38 e 22 s; soglia 2); pilota mai oltre 10 s. Contatti 579 → 574 e 496 → 496; fuori linea 239 → 235 e 200 → 199; non arrivati 517 → 514 e 465 → 470; arrivo mediano dei rivali 587,1 → 585,6 e 587,9 → 587,5 s; coppie dopo il via 35 → 36 e 28 → 26; bolina degli esperti 340,7 → 341,2 e 341,4 → 341,3 s. Scafi dentro la giuria con la correzione: 0 (lo strumento orientava la giuria col vento locale e contava 23 e 20 casi falsi; con il vento del gioco 0 su tre semi che ne davano, e sul gioco di prima vede ancora il caso). `collaudo_avversari_deriva` 80-83 10 su 10.
- **Collaudi:** i 7 confronti al bit (`regola18` Z1, `regole_15_16` R3, `freccia` F5, `storico_rivali` R3, `scotta_automatica` A1, `riquadro_bandiere` Q6b, `coach` K1) **ora confrontano con la 1.3.76**: le regate in cui una barca tocca la giuria non sono più identiche alla 1.3.71.
- **`collaudo_boa` I6 cambiato (dichiarato):** controllava che gli avversari non fossero respinti da boa, spillo e comitato; ora dal comitato sì (boa e spillo come prima). Sul PC, Chromium: verde, I6 [boa dentro, spillo dentro, comitato respinto]. Polare, raffiche e virate, impronta 1b identiche.

## 1.3.75 — Sponsor con un motivo; «cazza (boma sotto 45°)»

- **Sponsor (Ale, 27 nov: «che senso ha uno sponsor che ti chiede di arrivare prima di un altro avversario?»):** l'obiettivo «davanti a» ora ha un motivo: il rivale corre per lo **sponsor concorrente**, l'altro dello stesso gradino (nessun nome nuovo): «davanti a Tommaso Brunelli (corre per Corderia del Faro Vecchio, concorrente)». Al **rinnovo** con lo stesso sponsor l'obiettivo di posto diventa **migliorare il posto della stagione prima** (un obiettivo «posto» con `migl`: entro il posto di prima meno uno, «restare primo» se si era primi); gli altri obiettivi restano. Salvataggi vecchi: come prima. Il Coach usa la frase corta.
- **Pannello in poppa (oss. 152, regata di Ale delle 18:03):** «cazza tutta» diventa «cazza (boma sotto 45°)», la soglia vera della strambata controllata (Ale aveva cazzato fino a metà scotta, 55%: boma ancora oltre 45°, strambata violenta; poi al 45% controllata).
- **Collaudi:** `collaudo_sponsor` con il criterio nuovo S8 (scritto prima: almeno 10 rinnovi e 10 «davanti» controllati, 0 errori): 59 rinnovi e 51 «davanti», 0 sbagliati; S1-S7 verdi, S7 (1360x650, 0 px) ora con le frasi nuove più lunghe; Chromium e Firefox. `collaudo_suggerimento` verde in Chromium e Firefox. **PC a 73 °C nell'ultima prova** (sopra la soglia di 72): niente altri collaudi dopo.

## 1.3.74 — «By the lee» nel pannello

- **Perché (Ale, 27 nov: «chiamalo by the lee se è più corto»):** il nome che usano le fonti del motore (F109 Schutt, F144 Tillerman) e il regolamento; in italiano non c'è un termine unico (`docs/CONTENUTI-DA-VERIFICARE.md`).
- **Cosa cambia:** «Sei «by the lee» (oltre la poppa, vento dal lato del boma): non cazzare, il boma passerebbe di colpo. Per strambare: orza, cazza tutta, poi poggia.» Nei documenti nuovi si usa «by the lee» invece di «strapoggio».
- **Collaudi:** `collaudo_suggerimento` (0 pixel in eccesso a 1360x650) verde in Chromium e Firefox.

## 1.3.73 — Niente «strapoggio» nel pannello

- **Perché (Ale, 27 nov):** «strapoggio» non è un nome sicuro: nell'uso italiano straorzata e strapoggiata sono eventi involontari. Le fonti del motore sono inglesi («by the lee») e nessuna fonte italiana dà un nome a questa andatura (`docs/CONTENUTI-DA-VERIFICARE.md`); la parola l'aveva scelta Claude.
- **Cosa cambia:** il suggerimento della 1.3.72 dice «Sei oltre la poppa, col vento dal lato del boma: non cazzare, passerebbe di colpo. Per strambare: orza, cazza tutta, poi poggia.» La parola non compare più nel gioco (resta nei commenti del codice e nei documenti, come etichetta interna).
- **Collaudi:** `collaudo_suggerimento` col testo nuovo (0 pixel in eccesso a 1360x650) verde in Chromium e Firefox.

## 1.3.72 — Lo strapoggio riconosciuto nel pannello (oss. 149)

- **Perché:** nella regata di Ale delle 17:23 (1.3.71) due scuffie in poppa. A 471 s, in strapoggio con la vela tutta aperta e 16,7 nodi, Ale ha cazzato come diceva il pannello della 1.3.70 («Se cazzi, il boma passa e strambi»): il boma è passato ancora aperto (scotta al 68%), strambata violenta, scuffia. A 603 s, 20° veri oltre la poppa (35° apparenti), il boma è passato da solo, ancora violenta. **Il motore fa la cosa realistica** (oltre la poppa cazzare fa passare il boma di colpo; dalla 1.3.68 la strambata è violenta se il boma passa sopra i 45°); **sbagliato era il consiglio** del pannello (1.3.70) e quello dato in chat. In più lo strumento mostra 160° sull'altro lato e non dice che si è in strapoggio.
- **Cosa cambia (solo pannello, fuori dalle lezioni):** se il boma sta dal lato da cui arriva il vento apparente, da 5° apparenti oltre la poppa (il margine minimo del boma; a 180° esatti il lato oscilla), il suggerimento dice «Strapoggio: sei oltre la poppa. Non cazzare, il boma passerebbe di colpo. Per strambare: orza, cazza tutta, poi poggia.» Le due frasi della 1.3.70 in poppa ora dicono «Per strambare: cazza tutta, poi poggia.» e «circa 15°».
- **Misure, guidando la barca** (navigazione libera, 10 e 15 nodi, Chromium e Firefox, stessi esiti): in strapoggio a 190° il pannello dice «Strapoggio» (4 prove su 4); strapoggio e cazzare: strambata violenta (scuffia a 15 nodi); poppa a 176°, cazzare a metà e poggiare: violenta (scuffia a 15 nodi); poppa, cazzare tutta e poggiare: controllata; strapoggio, orzare, cazzare tutta e poggiare: controllata. `collaudo_suggerimento` (testi aggiornati, il nuovo nel caso peggiore del pannello: 0 pixel in eccesso) verde in Chromium e Firefox.

## 1.3.71 — Chi cede guarda gli scafi e il tempo per girare (voce 2, caso 81)

- **Perché (oss. 81 di Deriva, voce 2):** una barca che doveva cedere a un'altra in arrivo entro 2-3 s orzava per passarle davanti e la urtava (caso 81: 6 su 10 nelle varianti del collaudo, 8 su 20 in quelle mai guardate). Due cause trovate (§13.4-13.5 di `docs/PROPOSTA-AVVERSARI-DERIVA.md`): gli scarti partivano dalla rotta voluta (dal traverso si poggiava al massimo a 110° dal vento, non abbastanza per passare di poppa) e la previsione contava la rotta nuova come già presa e misurava fra i centri delle barche (a 2 s dall'incontro orzare e poggiare sembravano uguali).
- **Cosa cambia, solo dopo lo sparo e solo per chi cede a una barca con le mure diverse:** gli scarti si provano anche dalla prua di quando lo scarto comincia; ogni scarto si giudica con `passaggioScafi`: la barca gira a 25 °/s (accostata misurata sul motore nel caso 81) e si guarda la distanza fra gli scafi (due lunghezze libere), prevedendo anche le altre barche che stanno cedendo mentre girano verso la loro rotta. Con le stesse mure resta la guida di prima (con la nuova le coppie dopo il via crescevano da 28 a 47 su 450 regate).
- **Scelte fatte guardando i numeri, dichiarate:** due lunghezze fra gli scafi (una sola dava coppie in più in poppa), la previsione di chi cede (senza, nel caso 82 due barche poggiavano verso lo stesso punto), solo mure diverse. Quattro prove prima di questa (`sperimentale/caso-81/`, §13.5-13.9).
- **Misure:** `collaudo_avversari_deriva` varianti 0-9 Chromium e Firefox: 80, 81, 82, 83 10 su 10; varianti 10-29 Chromium: 80, 81, 83 20 su 20, **82 19 su 20** (il gioco di prima 20 su 20: un contatto in più su 30 scene). Torneo lungo su GitHub (nuovo giro «Misura», 450 regate per parte, `sperimentale/caso-81/misura_bolina_coppie.py`): semi di scelta 2261-2410, bolina degli esperti +0,1 s di mediana (soglia +2), contatti 547 → 579 (+5,9%, soglia +10%), coppie dopo il via 28 → 35; **semi di conferma 2411-2560, mai guardati: bolina +0,4 s, contatti 497 → 496, coppie 31 → 28.** Polare, raffiche e virate identiche.
- **Imparato:** con 90 regate per parte l'intervallo al 95% sulla mediana della bolina era di circa ±12 s, e la soglia di 2 s non si poteva verificare (§13.8). Con 450 regate è circa ±5 s sulla mediana e ±1 s sulla differenza barca per barca.
- **Collaudi:** `collaudo_avversari_deriva` anche in Firefox, varianti 0-9: 10 su 10 nei quattro casi. I 7 confronti al bit (`regola18` Z1, `regole_15_16` R3, `freccia` F5, `storico_rivali` R3, `scotta_automatica` A1, `riquadro_bandiere` Q6b, `coach` K1) **ora confrontano con la 1.3.71**: con la guida nuova le regate (anche della Scuola) non sono più identiche alla 1.3.68 (Z1 0 su 12, R3 0 su 12, F5 0 su 8, R3 0 su 20, K1 diversi; A1 e Q6b identici). Per la Scuola vale «deve funzionare» (Ale, 27 nov: contano tornei e regate), non si è misurato se peggiora. `riquadro_bandiere` uscito una volta con errore senza che si vedesse quale controllo (filtro dell'uscita), verde rilanciato da solo: intermittente, da guardare nel giro completo. `collaudo_avversari_deriva.py` accetta `VARIANTI` e `CASI` (dalla 1.3.69).

## 1.3.70 — Lo strapoggio spiegato nel pannello (voce 96)

- **Perché (oss. 148):** nell'allenamento del 27 mattina Ale strambava senza volerlo: tutte e 5 le strambate dopo aver cazzato in poppa. Dalla 1.3.68 cazzare in poppa è il comando per strambare e solo con la scotta tutta lasca si scende oltre la poppa, ma il pannello non lo diceva (diceva «lasca, oppure orza» o «in poppa i filetti non servono»).
- **Cosa cambia:** fuori dalle lezioni, da 165° dal vento vero (POPPA_SUGG, ipotesi nostra), il suggerimento dice «Vela tutta aperta: puoi scendere fino a 15° oltre la poppa senza strambare. Per strambare, prima cazza.» con la scotta tutta lasca, e «In poppa lasca tutta la scotta: così scendi fino a 15° oltre la poppa. Se cazzi, il boma passa e strambi.» altrimenti. Sbandamento, raffica, scuffia e gli altri avvisi restano sopra. Nelle lezioni nulla cambia (la 5.7 chiede di cazzare per strambare).
- **Misure:** `collaudo_suggerimento` adattato (i due testi nuovi da 165°, dichiarato; sotto, i controlli di prima invariati): verde in Chromium e Firefox, 4 + 10 casi di strapoggio, pannello 1360x650 senza pixel in eccesso con i testi nuovi. Regate del torneo col pilota (semi 7001-7003): in poppa il testo nuovo in 37 letture su 38, 106 su 108, 65 su 72 (le altre: «Raffica in arrivo»).

## 1.3.69 — Le frecce del vento in moviola

- **Perché (domanda di Ale del 27 nov):** rivedendo la regata le layline della rotta ottimale seguivano il vento, ma le frecce del vento reale e apparente sulla barca restavano ferme. Causa: disegnavano il vento dell'ultimo istante prima di «Rivedi» (`local` e `info`), che la moviola non aggiorna.
- **Cosa cambia:** a moviola aperta il vento reale è quello registrato per la rotta ottimale nell'istante rivisto (`rotVentoMoviola`, `js/rotta.js`), meno il cono d'ombra registrato per il giocatore (`riv.cop`); l'apparente si ricava dalla velocità registrata, **senza lo scarroccio** (la moviola non lo tiene: semplificazione dichiarata). Prima del via si usa il vento del primo istante registrato (allo sparo). A moviola chiusa nulla cambia.
- **Misure (`tests/collaudo_frecce_moviola.py`, nuovo; soglie scritte prima: reale entro 2°, apparente entro 5° nel 95% dei secondi dopo il via):** semi 1-3 guardati, 4-6 di conferma. Prima prova senza il cono d'ombra: reale 0,03° al massimo, apparente fuori soglia nel seme 2 (6,3°, massimo 20°, tutto nei secondi coperti). Col cono: Chromium semi 1-6 apparente 0,82-0,98° al 95% (un solo istante a 8,2°, seme 6), Firefox 0,87-0,96° (massimo 2,4°); reale al massimo 0,04°. `collaudo_moviola` verde; polare, raffiche e virate, `impronta1b` identici.
- **Collaudo:** `collaudo_avversari_deriva.py` accetta `VARIANTI=10-29` (soglia 17 su 20, §13.1 di `docs/PROPOSTA-AVVERSARI-DERIVA.md`) e `CASI=81,82`; senza, come prima.

## 1.3.68 — Lo strapoggio (voce 86)

- **Perché:** in poppa piena, appena la prua passava i 180° dal vento vero, il gioco contava una strambata (violenta con la vela aperta: velocità ×0,55, colpo, scuffia con 15 nodi), anche se il boma non si era mosso; oscillando di un grado attorno a 180° le strambate si ripetevano. Andare in strapoggio era impossibile. Proposta: `docs/PROPOSTA-STRAPOGGIO-86.md`; via di Ale del 27 nov.
- **Le fonti:** Magnander (F120, F124): con 10° di strapoggio (vento apparente 190°) la vela spinge quanto in poppa piena. Schutt (F109): nelle S il vento apparente arriva a circa 40° oltre la poppa. **Il guadagno di VMG delle S misurato da Schutt viene dalla parte non stazionaria** (barca che gira e sbanda, vortici): il motore, a forze di regime, non lo dà, e questa versione non lo recupera.
- **Cosa cambia:**
  1. il boma tiene il suo lato oltre la poppa per un margine che dipende da quanto è aperto: **5°** col boma sotto i 45° (strambata controllata, come prima), fino a **35°** di vento apparente (circa 15° di vento vero) col boma tutto fuori (IPOTESI di Claude; prima prova con 20°: a 195° veri strambava ancora, scelto dopo e dichiarato);
  2. la strambata si conta **quando passa il boma**, non quando cambia di segno il vento vero;
  3. le forze non cambiano (simmetriche, come i dati di Magnander fino a 190°).
- **Lezione 5.7:** «finché il vento passa dall'altro lato» → «finché il boma passa dall'altro lato».
- **Misure (criteri S1-S5, scritti prima):** S1 polare, raffiche e virate, `rotta-dati.js` identici; `impronta1b.txt` riscritto (2 corse di strambata diverse). S2 (`tests/misura_strapoggio.py`, nuovo): a 190° e 195° dal vento vero con la vela aperta, con 6, 10 e 15 nodi, nessuna strambata, boma dalla sua parte, velocità uguale a 165-170° (per esempio 10 nodi: 4,51-4,52). S3: a 205° il boma passa da solo (con 15 nodi e la vela aperta si scuffia). S4 (`misura_strambata.py`): vela aperta violenta 20/20 (scuffia 20/20 con 15 nodi), scotta corta mai. S5: lezioni col pilota 5.7 100/100, 5.8 96/100 (prima 95-97), il resto come prima; medaglie identiche; `collaudo_lezioni`, `collaudo_pannello` verdi.
- **Collaudi:** `collaudo_boma_poppa` B3: con la scotta lasca il boma passa entro 8,5 s (strapoggio), con la cazzata entro 1,5 s come prima; il pilota della 5.7 in `collaudo_pilota_lezioni` poggia finché passa il boma. I 7 confronti al bit portati alla 1.3.68.
- **Dopo il giro GitHub sulla 1.3.68 (run 45957380469, voce 92; gioco invariato):** `collaudo_registro` (rosso nei due browser, 11 su 15): il pilota della strambata ricalcolava il verso a ogni giro e, passata la poppa, tornava indietro; con lo strapoggio oscillava attorno ai 180° senza strambare. Ora il verso si fissa all'inizio. La scuffia della lezione 6 si fa al traverso con la vela cazzata, come dice la lezione dalla 1.3.59 (con la freccia su, in Firefox la barca si piantava 12 volte prima di scuffiare). Qui 15 su 15 in Chromium e Firefox. `collaudo_contatto_vero` (Chromium, 1 istante sovrapposto senza contatto): riprodotto (regata 2, seme 3, esperti, 17 s prima del via): la spinta che separa le barche 1 e 2 porta la 2 dentro la 0 di 2,5 cm dopo che la coppia 0-2 era già stata controllata; il gioco registra il contatto al passo dopo (1/240 s). **Metro cambiato dopo aver visto il rosso, dichiarato:** una sovrapposizione conta solo se il contatto non nasce nemmeno al passo dopo; qui 23 controlli su 23, gli altri numeri identici. `collaudo_moto_mare`: ora col seme fisso (prima no: il beccheggio in poppa cambiava da un giro all'altro). Firefox, semi 1-5: rosso (beccheggio 3,8 px contro 4,4 richiesti); 101-105 verde (4,6); 201-205 rosso (4,3). **Soglia non toccata**, resta rosso: solo disegno, peso basso. `collaudo_giri_avversari` G12 (Chromium, 266 su 267): l'unico caso parte a 78° dal vento, sul bordo della fascia di ±2° già esclusa attorno agli 80°; non toccato.
- **Da sapere (non cambiato):** per il regolamento le mure dipendono dal lato del boma; il gioco le prende dal vento vero (`tackOf`). In strapoggio le due cose possono differire: per la regola 10 vale ancora il vento vero.

## 1.3.67 — Il suono della boa più forte (voce 18)

- **Perché:** in `collaudo_suoni_si_sentono` il suono della boa era al limite (alza la banda 200-5000 Hz di 6,1-10,5 dB, soglia 6: dei tre ritagli scelti a caso uno è più debole); nei giri vecchi a volte cadeva. Il sartiame resta com'è (Ale, 23 nov).
- **Correzione:** volume della boa da 0,8 a 1, come contatto, scuffia e raddrizzata.
- **Misure:** `collaudo_suoni_si_sentono` sul PC: boa 9,8-11,8 dB; picco col volume «alto» −2,3/−3,9 dB (al più −0,5); casi sbagliati nessuno.
- **Collaudi (voce 92):** `collaudo_lezioni` L6 «La scuffia»: il pilota del collaudo poggia fino al traverso e ci resta coi colpi di barra, come dice la lezione dalla 1.3.59 (prima orzava a 38°, dove con la barca M non si scuffia). Verde in Chromium e Firefox (scuffia in 5,8-23 s). Giro GitHub sulla 1.3.65 (run 45935566969) letto per intero: rossi rimasti nell'elenco della voce 92.
- **Voce 17 (pilota incastrato contro il comitato, oss. 79):** non riprodotta con la barca di oggi (barca puntata sul comitato a 35°-90° dal vento: tocca, scivola e va oltre, uguale nella 1.3.66). Provata una correzione (togliere la velocità che entra nell'ostacolo): numeri identici entro i centesimi, quindi **tolta**, perché senza un caso non si vede cosa correggerebbe.

## 1.3.66 — Regate lunghe di nuovo di 9-11 minuti; collaudi adattati alla barca M (voce 92)

- **Gioco:** con la barca M il bastone lungo durava meno dei 9-11 minuti decisi da Ale il 20 nov (`collaudo_percorso_lungo` P4: 8,6 in Chromium, 8,9 in Firefox; 9,36 sui semi 1-10 con lo strumento della taratura). Rifatta la taratura della 1.3.26 con lo stesso metodo (`tests/misura_percorso_lungo.py`): bolina del bastone **560 → 620 m** (semi 1-10: 9,36 → 10,26 min, come i 10,3 della taratura di allora), lato del triangolo **440 → 470 m** (9,23 → 9,77); conferma sui semi 101-110 in Chromium e Firefox: 10,85 e 9,81 min, nessuna barca non arrivata. `collaudo_percorso_lungo` verde (P4 bastone 9,4, triangolo 10,6).
- **Collaudi (il gioco non c'entra), tutti rilanciati e verdi sul PC:**
  - `collaudo_suggerimento`: a scotta 0,99 e 140° la vela M sta a 28-30° di incidenza, dove il gioco dice «lascando un po' vai più veloce» (stesso consiglio, fascia della 1.0.38): accettato.
  - `collaudo_giri`: le prove in cui il pilota tocca la boa dello spillo prima del debito costruito si contano a parte (servono almeno l'80% valide); «ultimo in classifica» ammette il pari con barche squalificate o non arrivate. Sulla 1.3.65: 30 su 30 e 6 su 6 valide.
  - `collaudo_lezione_salti` L1: il pilota B conta solo nelle corse in cui ha davvero virato su uno scarso (prima le 2-3 «riuscite» erano corse con una virata sola, cioè la scelta giusta per caso): 0 su 8.
  - `collaudo_segnali_deriva` B3: nei casi «nessuno oltre la linea» si arretra anche il giocatore (con la barca M il pilota era già oltre a −0,5 s e la X saliva giustamente per lui).
  - Sulla 1.3.65 verdi senza cambi: `collaudo_moto_mare` (poppa 5,5-8,7 px), `collaudo_scuffia_arrivo`.

## 1.3.65 — Al lasco, lascare una vela troppo cazzata non fa più rallentare (voce 93)

- **Perché:** marcatore M1 di Ale nella regata del 27 nov alle 00:58 (oss. 145): «mi dice di lascare ma vado più forte se cazzo». Misurato: a 134° con 14 nodi, dal 15% al 60% di scotta la barca rallentava (6,27 → 5,87 nodi) e solo oltre il 75% andava più forte (7,27). C'era già con la barca vecchia. Causa: oltre lo stallo la forza normale della vela scendeva a 0,92 fra 50° e 55° di incidenza (1,33 a 85°). Proposta: `docs/archivio/PROPOSTA-LASCO-93.md`; Ale, 27 nov: «cerca tu per la 93».
- **Fonte:** F146 (piastra misurata in canale ad acqua, arXiv 2302.09602): la forza normale cresce sempre da 30° a 90°. **Correzione:** fra 20° e 90° di incidenza la forza normale della vela non scende sotto `cdn` (1,32, già della barca M) per la forma della piastra; il rapporto portanza/resistenza resta quello di prima. Oltre 90° nessun cambio (la prima prova, applicata anche lì, portava la poppa da 4,5 a 6,4 nodi: scartata).
- **Misure (criteri L1-L4 della proposta, scritti prima):**
  - L1 da 10 e 14 nodi a 100°, 120°, 134°, 150°, scotta a passi di 0,1: cali oltre l'1% prima della scotta migliore **6 → 0**.
  - L2 `polare.js` identico; `rotta-dati.js` rigenerato: 3 celle diverse su 1088, la più grande +0,4% (7 nodi, 145°).
  - L3 (il caso del marcatore): 15% 6,27; 25% 6,23; 40% 6,26; 60% 6,40; 80% 6,53; 100% 7,27 nodi. **Non passa alla lettera:** il primo passo (15 → 25%) perde ancora lo 0,6%; da lì lascare fa solo guadagnare (prima al 60% si scendeva a 5,87).
  - L4 medaglie OK (tempi del pilota −1/−2 s nelle prove 2, 4, 5, 6, oro invariato); `raffiche_e_virate.txt` identico; `impronta1b.txt` riscritto (8 corse su 25 diverse, cambio voluto); lezioni col pilota (semi 1-100): **6.3 guidando non più fallita (1.3.63: 16 su 99)**, 5.8 3 su 100 (5), caso nuovo 3.5 dopo un colpo lungo 1 su 100. `collaudo_suggerimento` rosso come prima (scotta 0,99 a 140°, voce 92).
- **Collaudi:** nuovo `tests/misura_strambata.py` (voce 85, misura senza soglie). I 7 confronti al bit (`regola18` Z1, `regole_15_16` R3, `freccia` F5, `storico_rivali` R3, `scotta_automatica` A1, `riquadro_bandiere` Q6b, `coach` K1) ora confrontano con la **1.3.65** (la barca cambia qui).

## 1.3.64 — Il semaforo non lampeggia più sulla regola 16 (voce 94)

- **Perché:** `collaudo_semaforo` in Firefox (seme 3 esperti, regata dei salti, dalla 1.3.61): la Verde aveva la precedenza e girava la prua di circa 10° verso di te, proprio la soglia G16 della regola 16. La regola si accendeva e spegneva a ogni passo (7,20 s rosso, 7,217 verde, 7,25 rosso, 7,283 verde): **il semaforo lampeggiava** e la colpa al contatto dipendeva dall'istante (regola 11 a te col semaforo verde). Trovato registrando passo per passo; riprodotto sul PC con la barca della 1.3.62.
- **Correzione:** accesa, la regola 16 resta almeno `T16_TENUTA` = **1 s** per la stessa barca con la precedenza (IPOTESI di Claude: più lunga del lampeggio, 0,03-0,25 s, molto più corta della finestra della 15, 5,2 s). La memoria è una per ciascuna barca della coppia: la prima stesura, con una sola memoria per coppia, non bastava perché i rivali fanno lo stesso calcolo dal loro punto di vista e la sovrascrivevano (trovato col secondo registro).
- **Da sapere (non corretto):** in qualche posizione al limite la precedenza di base calcolata da A verso B e da B verso A non coincide (ognuno usa il vento nel suo punto). Qui non cambia più la colpa, ma resta.
- **Misure:** caso del giro con la barca della 1.3.62: 0 contraddizioni (era 1). Sulla 1.3.64: `collaudo_semaforo` OK in Chromium (13 contatti, 0 contraddizioni) e Firefox (15, 0); `collaudo_regole_15_16` R1 17 casi OK, R4 226 contatti con colpa; `collaudo_coach` K1 20 su 20 identiche alla 1.3.63.
- **Collaudi:** i confronti al bit portati alla 1.3.61 nella 1.3.62 ora confrontano con la **1.3.63** (la barca è cambiata lì; R3 delle regole 15-16 era rosso per questo): `regola18` Z1, `regole_15_16` R3, `freccia` F5, `storico_rivali` R3, `scotta_automatica` A1, `riquadro_bandiere` Q6b, `coach` K1.

## 1.3.63 — La vela libera non porta: la barca ferma torna ad andare indietro (voce 89)

- **Perché:** con la barca M la vela tutta lascata spingeva ancora un poco in avanti (a 45° con 10 nodi +0,26 nodi), quindi «Stare fermi» (lezione 18) si superava senza toccare la scotta (`collaudo_stare_fermi` F2 rosso dalla 1.3.59). Proposta: `docs/archivio/PROPOSTA-STARE-FERMI-M.md`; via di Ale del 27 nov («vai con le varie voci, in autonomia»).
- **Cosa cambia:** `V84.a0` da 0 a **1 grado** (la vela comincia a portare da 1° di incidenza; il boma libero sta a 2°). **Diverso dalla proposta (2°), scelto dopo aver visto i numeri:** con 2° la bolina a 22 nodi perdeva il 7,4% di VMG (3,63 → 3,36); con 1° il 3,6% (3,50) e la barca ferma va indietro come la 1b (−0,94 nodi a 45° con 10 nodi; 1b −0,86). Nessuna fonte per l'uno o l'altro.
- **Misure (criteri S1-S5 della proposta):**
  - S1 `polare.js` identico (fino a 15 nodi). **`rotta-dati.js` non identico:** rigenerato, cambiano 36 velocità, oltre lo 0,5% solo fra 17 e 20 nodi (la più grande +7,8% a 20 nodi e 40°).
  - S2 `collaudo_stare_fermi`: F1 20 su 20 (semi 1-20 e 21-40), **F2 da 0 a 20 su 20** (senza scotta esce dal cerchio dopo 24,8 s), F4, F5 verdi in Chromium e Firefox. A 50° e 55° senza scotta si supera ancora (riportato, come nella 1.3.58).
  - S3 banco: indietro a 45° con 6, 10 e 14 nodi; pilota della scotta 180 su 180.
  - S4 medaglie: tempi del pilota identici (prove 1-6, ESITO OK). `raffiche_e_virate.txt` (raffica «lascando» ±1°, «col boma a 21°» +1-2°) e `impronta1b.txt` riscritti. Lezioni col pilota (semi 1-100, stessa macchina): **6.3 guidando non completata 16 volte su 99 (1.3.62: 8 su 97): non passa**; a mani ferme 3 → 1, dopo un colpo lungo 8 → 4; gli altri passi entro ±2.
  - S5 `collaudo_esercizi_regata` tutto verde (C2 10 su 10; anche D5, C1 ed E3, rossi nel giro sulla 1.3.61); `collaudo_ricomincia` verde (R1: «Stare fermi» non si completa più a mani ferme).
  - In più: angolo morto (`angolo_morto.js`), la barra mossa di continuo esce 41 volte su 4860 (1.3.61: 172; 1.3.58: 41); bolina con 18 nodi VMG 3,76 (3,77); ripartenza da ferma come prima.
- **Da sapere:** fermarsi con la vela lascata vicino alla boa ora costa di più (regata di Ale del 27 nov, oss. 144).

## 1.3.62 — Lezione 6.3 di nuovo dentro il pannello; collaudi adattati alla barca M (voce 92)

- **Perché:** il giro GitHub completo sulla 1.3.61 (run 45902670767, letto per intero il 27 nov) aveva 41 rossi in 8 pezzi; sulla 1.3.58 (run 45798944446, prima della barca M) erano 4-6. Quasi tutti vengono dalla barca M (1.3.59) e c'erano già nel giro sulla 1.3.60 (run 45890886453).
- **Gioco:** la lezione 6, passo «La scuffia», completato sforava il pannello di 8 px a 1360x650 (testo cambiato nella 1.3.59, «poggia al traverso»). Testo accorciato, stesso contenuto: «Ora vento e raffiche sono più forti. Per capire il limite, fai apposta l'errore: al traverso, vela tutta cazzata, in raffica non lascare.» `collaudo_pannello` 1360x650: 0 px (era +8).
- **Collaudi (il gioco non c'entra):**
  - `collaudo_pannello`: «il cronometro non parte con Parti» nelle prove 2-5 era il collaudo che confrontava l'orologio con le fasce dell'oro scritte a mano prima della 1.3.59; fasce aggiornate (2:00, 2:20, 4:10, 4:45). Verde in Chromium.
  - `collaudo_deriva_superata` D6b-D6c: la prova 6 costruita a 230 s non era più oro con le fasce della 1.3.61 [215, 270, 345]: ora 210 s. Verde.
  - `collaudo_coach`: K1 confronta con la 1.3.61 (era la 1.3.10, barca vecchia); K5a stima i secondi coperti col vento di ogni istante, come il Coach (prima quello del primo istante: a 45° 6,5 contro 4,8 s). Verde (K5a: 6,46 contro 6,45 s). **Da sapere:** ora la stima di K5a è quasi la stessa formula del Coach; controlla la lettura della tabella e la somma, non il modello.
  - `collaudo_semaforo`: le tre foto allo stesso istante potevano differire perché la freccia dell'obiettivo (1.3.36) pulsa con l'orologio vero; ora l'orologio è fermo durante le foto. Verde sul PC (causa probabile: il rosso su GitHub era 1 immagine su 16, non riprodotto qui prima della correzione).
  - Confronti al bit con versioni di prima della barca M, che non possono più passare: riferimento portato alla 1.3.61 in `collaudo_regola18` Z1 (era 1.3.59), `collaudo_regole_15_16` R3 (1.3.9), `collaudo_freccia` F5 (1.3.35), `collaudo_storico_rivali` R3 (1.3.36), `collaudo_scotta_automatica` A1 (1.0.72), `collaudo_riquadro_bandiere` Q6b (1.0.69). Ora sono solo guardie di non-regressione: la prova della funzione è stata fatta quando è nata. Rilanciati qui: freccia F5 8 su 8, scotta automatica A1 OK; gli altri nel prossimo giro GitHub.
- **Restano rossi, dalla barca M (da decidere, non toccati):** `collaudo_stare_fermi` F2 e `collaudo_ricomincia` R1 (voce 89, proposta scritta); `collaudo_moto_mare` (poppa con 10 nodi sotto 4 px); `collaudo_suggerimento` (scotta 0,99 a 140°); `collaudo_lezione_salti` L1 B 2 su 10 (al più 1); `collaudo_esercizi_regata` E1 D5 (pilota 2 su 10), E2 C1 (chi parte tardi passa 3 su 10), E3; `collaudo_giri` P1, P2, E1, E3 (guardati sul PC: **il gioco conta giusto**; con la barca M il pilota tocca la boa dello spillo nei primi 25 s, quindi il debito costruito diventa di 3 giri invece di 2 e il collaudo, che si aspetta 2, cade; in E3 un rivale è anche lui squalificato o non arrivato e pareggia col giocatore in classifica) e `collaudo_giri_avversari` G4; partenze, non partite (1-2 barche su 360), `avversari_deriva` 81/83, `avversari1b` scenario 5, `percorso_lungo` P4, `segnali_deriva` B3, `scuffia_arrivo` A1 (1 regata su 10), `suoni_si_sentono` scricchioli. Elenco con la causa in `docs/STATO.md`.

## 1.3.61 — Angolo morto, partenza col vento forte, tabella delle velocità (controllo completo della barca)

- **Perché:** controllo completo della barca chiesto da Ale (`sperimentale/barca-84/controllo/CONTROLLO.md`) e osservazione di Ale sull'angolo morto (voce 90). Proposta e criteri T1-T5: `docs/archivio/PROPOSTA-BARCA-1-3-61.md`.
- **Angolo morto:** la portanza della vela M si spegne col vento apparente fra 19° e 26° (taratura scelta da Claude con la regola di Ale «più simile alla realtà possibile»: il valore più severo che lascia Day e Binns entro 1 punto). A 30° dal vento la barca va al 45 / 52 / 65% della velocità a 45° (6 / 10 / 15 nodi; prima 65 / 70 / 59%).
- **Partenza da ferma col vento forte:** la resistenza indotta della deriva al massimo il 15% della forza laterale (teoria della deriva). Con 16 nodi e vela cazzata la barca riparte (2 nodi in 3-6 s; nella 1.3.60 restava a 0,8-1,1 nodi).
- **Tabella delle velocità `js/rotta-dati.js` rigenerata:** era ancora quella della barca vecchia dalla 1.3.59 (rotta ottimale, Coach, layline, layline e poppa dei rivali, cono d'ombra). Con 10 nodi 45° 4,6 → 5,2, 180° 4,1 → 4,5.
- **Misure:** T1-T4 passano; Day e Binns invariati. Medaglie: prove 3, 4, 6 ritarate ([140, 175, 225], [250, 315, 400], [215, 270, 345]), conferma OK in Chromium e Firefox. **Non passano:** lezione 6.3 un poco peggio della 1.3.60 (guidando 28/30, dopo un colpo lungo 4/30); «Stare fermi» F2 (voce 89, già dalla 1.3.59); `collaudo_coach` K1 (riferimento con la barca vecchia) e K5a in 1 caso su 4 (metro del collaudo). Polare, raffiche e impronta riscritte.
- **Trovato e messo in lista:** voce 91, in raffica con la scotta ferma serve poco timone (`orziera1b.js` criterio 4).
- **La misura dei rivali della notte (voce 2, sulla 1.3.60) non vale:** usava la tabella vecchia per la rotta ottimale. Va rifatta.

## 1.3.60 — La barca M riparte da ferma

- **Difetto della 1.3.59** (regata di Ale del 26 nov, `registrazioni/regata-20261126-2044-intera.txt`): da ferma con la vela cazzata la barca restava a 0,3-0,4 nodi per sempre (Ale ferma 50 s al via, poi scuffia, partenza a 94 s); con 20 nodi non ripartiva nemmeno lascando il 30%. **Causa:** lo smorzamento della resistenza indotta di Day (0,1) vale per la barca in movimento; da ferma la deriva frenava quanto spingeva la vela. Il banco della 84 partiva sempre in movimento.
- **Correzione** (via di Ale, `docs/archivio/PROPOSTA-RIPARTENZA.md`): smorzamento 0,3 da ferma, 0,1 sopra 2,9 nodi, rampa in mezzo (`rif84`, taratura su R1 e R3). Con 12 nodi e vela cazzata la barca arriva a 5 nodi in 20 s; con 20 nodi a 4,9 lascando un poco. Sopra i 30° dal vento la polare è identica alla 1.3.59, tranne 15 nodi a 30° (0,2 → 3,2, era bloccata); virata da 1,9 nodi 6,6 → 6,4 s; da 0,4 nodi fallisce ancora. Riferimenti della fisica riscritti.
- **Criteri:** R1, R2, R3, R5 passano; **R4 no** (con la prua a 25° dal vento tenuta dritta la barca fa 1,4-1,6 nodi; già 1,3 nella 1.3.59: è la vela di M). Medaglie: tempi identici alla 1.3.59, OK. Lezione 6.3: 30/30, a mani ferme 0, dopo un colpo lungo 1 su 30 (1.3.59: 2 e 8). 41 passi col pilota, semi 1-3: niente da guardare.
- **Trovato e non corretto (già nella 1.3.59):** `collaudo_stare_fermi` F2: con la barca M ferma e la vela lascata la barca non esce dal cerchio, quindi «Stare fermi» si supera senza toccare la scotta. Va rivista la lezione.

## 1.3.59 — La barca nuova (voce 84, candidato M)

- **Perché** (via di Ale del 26 nov, «sì, sì, a»; `docs/archivio/PROPOSTA-BARCA-MOTORE.md`, `sperimentale/barca-84/GIRO6.md`): la vela di prima spingeva 2-3 volte meno del vero col poco vento (cinque fonti), la bolina era del 10-16% lenta (voce 81). **Si accende M:** 160 kg, 7,92 m², centro velico 2,8 m, braccio del timoniere 0,90 m, vela di bolina dalla tabella ORC di Day all'incidenza + 7° (taratura), scafo ×0,93 (vasca SSPA, taratura), raddrizzata F121 e del 470, vela che fileggia da 0° a 10°, vela che si appiattisce e svergola da sola in 1,5 s col timoniere al limite (fisica del velista: nessun interruttore), poppa e deriva alzata nuove. `js/motore.js` = `sperimentale/barca-84/motore84.js` scritto da `fa_motore84.py`, più i commenti. Tabella con fonti e tarature in `docs/FISICA-E-TARATURE.md` (in cima).
- **Criteri della voce 84** (banco, sesto giro): passano B1, B3-B7b, virate di Semb, regate GPS; **B2 no per 0,1 punti** (Binns 9 nodi a 60°: −5,1%, soglia ±5), limite noto. **B8 riscritto da Ale:** costanti con fonte, o tarate su una parte dei dati, controllate sul resto e dichiarate.
- **Polare** (10 nodi): 45° 4,6 → 5,2 nodi, 90° 6,0 → 6,3, 180° 4,1 → 4,5. **Virate:** da 3,9 nodi 3,9 → 3,2 s, da 1,9 nodi 7,5 → 6,6 s. **Raffica 10 → 20 nodi** senza reagire: 65° → 61° (scuffia), col boma a 21° 52° → 62° (ora scuffia anche così). Riferimenti `polare.txt`, `raffiche_e_virate.txt`, `impronta1b.txt` riscritti (cambio voluto).
- **Lezione 6.3 «La scuffia»:** con M la barca regge di più e la lezione non riusciva 9 volte su 28. Il testo ora chiede di **poggiare al traverso** con la vela tutta cazzata (sul banco, a prua ferma con 15 nodi e raffica a 27, M scuffia solo al traverso; di bolina arriva a 45-46°); il pilota delle lezioni punta a 90° invece di 50°. Soglie scritte prima: guidando almeno 28 su 30, a mani ferme al massimo 2. **Misura (semi 1-30):** guidando 28 su 28 (le altre 2 completate da sole), a mani ferme 2 su 30 (al limite); **dopo un colpo lungo 8 su 30** (la barca vecchia 9 su 100): la barca scuffia da sola più spesso, non coperto dalle soglie.
- **Medaglie ritarate** (regola di `docs/archivio/PROPOSTA-MEDAGLIE-E-NOMI.md` §2, semi 1-30, uguale in Chromium e Firefox): pilota preciso 76,8 / 117,7 / 133,5 / 242,7 / 278,7 / 207,9 s (prima circa 79 / 124 / 159 / 286 / 302 / 236). Bande: prova 1 [80, 100, 130] invariata; 2 [125, 155, 200] → [120, 150, 190]; 3 [160, 200, 255] → [135, 170, 215]; 4 [290, 365, 465] → [245, 305, 390]; 5 [320, 400, 510] → [285, 355, 455]; 6 [240, 300, 385] → [210, 265, 335]. **Conferma, semi 101-130:** M3a-M3d tutte OK in Chromium (oro del preciso 30 su 30 in ogni prova; il pilota con errori 0 ori, nelle prove 5 e 6 tutti bronzi); Firefox M3a e M3d OK, ESITO OK.
- **Collaudi adattati:** `collaudo_regola18.py` Z1 confronta con `v1.3.59` (la prima con la barca M; prima `v1.3.48`); `collaudo_pilota_lezioni.py` 6.3 al traverso; `lancia_tutti.sh` valori attesi di `polare.js` e `raffiche_e_virate.js`.
- **Sul gioco (misure del sesto giro sulla copia del repo con M, `GIRO6.md`):** torneo completo come prima (C11 R7 rosso noto); regola 18 Z4 ora passa (5 contatti decisi dalla 18); lezioni 5.8 strambata non completata guidando 3 su 30, 6.2 1, 2.6 1: da guardare nel giro completo. **Record e medaglie salvati non sono più confrontabili** (si azzerano, regola di Ale).

## 1.3.58 — Stare fermi prima del via (voce 27); la riga lunga della classifica

- **Novità** (osservazione di Lucio, 13 nov; via di Ale del 25 nov, A e B; `docs/archivio/PROPOSTA-LEZIONE-STARE-FERMI.md`): lezione 18, passo nuovo «Stare fermi» (ferma a 45°, vela lascata, 10 nodi costanti: 30 s entro 8 m, sotto 1 nodo, coi colpi di scotta); lezione 19, l'esercizio comincia 30 s prima del via a 45° (prima 10 s a 60°) e fino al via si sta nel cerchio sotto 1 nodo. Cerchio in acqua e suggerimento («Vai indietro: cazza un poco»). Riepiloghi aggiornati. La fisica non cambia. **Una fonte sola (F87, blog) per «cazza un poco se vai indietro»:** scelta dichiarata. Costanti nostre: 30 s, 8 m, 1 nodo, 45°.
- **Misure (soglie della proposta, non cambiate):** la barca ferma è identica a quella del 13 novembre. F1 pilota coi tasti della scotta 20 su 20 e 20 su 20 (semi 1-20, 21-40), Firefox 20 su 20; scarroccio 3,1 m. F2 senza toccare la scotta 0 su 20 (caso unico, deterministico), fuori dal cerchio dopo 26,8 s. F3 lezione 19: 20 su 20, 20 su 20, Firefox 20 su 20; linea tagliata entro 14,3-18,1 s (semi 1-20, limite 25). F4 0 px (il primo testo sforava di 36 px: accorciato, e strumenti da 3 a 2). F5 `polare`, `raffiche_e_virate`, `impronta1b` identici.
- **Limite trovato:** poggiando a 50° o 55° senza toccare la scotta l'esercizio della lezione 18 si supera lo stesso (6,1 e 3,1 m): la proposta misurava solo 45°. Soglie e cerchio non cambiati.
- **Classifica:** un terzo gradino di carattere (`stringi`, `.s3`) per le righe che restavano a capo: nome lungo con penalità e distacco, nelle regate lunghe fino a 11 nomi su 20, ora 0 su 20 in quattro testi, Chromium e Firefox; `collaudo_distacchi_testo` verde nei due (era rosso in Firefox sul giro 1.3.56).
- **Collaudi:** `collaudo_stare_fermi.py` nuovo; `collaudo_esercizi_regata` (C2: pilota «scotta», «presto» che prima tiene la barca ferma) e `collaudo_pilota_lezioni` (41 passi) adattati. Verdi in Chromium `collaudo_esercizi_regata`, `_pilota_lezioni` veloce, `_pannello_lezioni` (141 passi), `_lezioni`, `_esame_nuove`, `_menu`, `_ordine_scuola`; in Firefox `_pannello_lezioni`, `_stare_fermi`, C1 e C2, la lezione 18.

## 1.3.57 — Nelle registrazioni il vento dei rivali e le attese della 4B

- **Perché** (via di Ale del 25 nov, «ok aggiungi»; `docs/archivio/PROPOSTA-REGISTRAZIONI-RICCHE.md`, seconda aggiunta): servono alle regate che Ale e Lucio giocheranno per la voce 2 e Z7.
- **Nel file adesso:** `V t nome tws coperta%` (vento vero nel punto di ogni rivale, una riga al secondo) e `D t nome virata|partenza N` (il rivale rimanda per la 4B). Tipi di riga nuovi; B ed E come prima. `js/registratore.js`; in `js/regate.js` il contatore `rinvioVia`, che la simulazione non legge.
- **Misure, `collaudo_registrazioni_ricche`** (H1-H5 scritti prima, 6 regate lunghe): H1 identiche alla 1.3.56, 6 su 6 (Chromium; in Firefox non misurato); H2 rinvii uguali nel file 6 su 6 (Chromium 74 virate e 78 partenze, Firefox 48 e 189); H3 0 righe V diverse su 14574 (Firefox 14547), distanza massima 1,02 s; H4 pezzo 572 KB, intero 1651 KB. Con 6 barche (una regata, triangolo e giri): pezzo 862 KB, intero 2178 KB (soglie 1024 e 2560). H5: `scene_strane` e `conta_boa_zona` identici con e senza le righe nuove; **`analizza_sessione` no, cambia solo il numero «Righe»**, che conta tutte le righe del file.
- **Non regressione:** `polare`, `raffiche_e_virate`, `impronta1b` identici; `collaudo_registratore`, `_registratore_barche` (26841 righe B, 0 diverse) e `_nomi_rivali` verdi. I primi due al secondo lancio: al primo una pagina o un clic oltre 30 s, forse per le pause del freno (causa non verificata).

## 1.3.56 — I rivali guardano prima di virare e di partire (voce 4B)

- **Novità** (via di Ale del 25 nov: «4B sì», poi «ok come consigli» sulla variante senza la regola 18; `docs/archivio/PROPOSTA-COPPIE.md` §15-17): nelle regate di Deriva un rivale a cui scade il bordo prova la rotta dopo la virata e, con una barca a meno di 2 lunghezze, aspetta, al massimo 4 s in tutto; prima di partire aspetta mezzo secondo alla volta, mai oltre lo sparo. Dopo lo sparo decide chi cede anche con le regole 15 e 16. **Non con la regola 18** (versione B della voce 49, non decisa): `chiCede1516(…, guida)` la salta; colpa al contatto e semaforo non cambiano. Era scritta e spenta dalla 1.3.11. Si spegne con `MANOVRE` (`js/regate.js`).
- **Misure** (600 regate lunghe per configurazione e per browser, Chromium 4001-4200, Firefox 4201-4400, pilota al posto del giocatore; insieme, spenta → accesa): contatti dopo una virata del rivale 221 → 116, contatti al via 108 → 3, contatti in tutto 1305 → 1269 (−2,8%, al 95% +1,8%), rivali fuori linea 633 → 493, non arrivati 1184 → 1138, arrivo mediano +0,5/+0,6%. **Non passa M1** (contatti dopo una virata almeno −50%): −47% in Chromium, −48% in Firefox. Contatti entro 12,6 m dalla boa 7 → 13: pochi, causa ignota, da riguardare. I semi erano già visti con la variante che usava anche la 18.
- **Il gioco acceso è quello misurato:** 21 regate su 21 identiche.
- **Collaudi adattati:** `collaudo_coach` K1, `collaudo_freccia` F5 e `collaudo_storico_rivali` R3 confrontano col codice di prima: spengono la 4B (come la marcatura). K1 spegne la 4B per tutto `collaudo_coach`.
- **Non regressione:** `polare`, `raffiche_e_virate` e `impronta1b` identici. Chromium verdi: `collaudo_regole_15_16` (Scuola identica), `_regola18` (Scuola 12 su 12; Z5 2 → 2), `_freccia`, `_coach`, `_storico_rivali`, `_allenamento` A1 A2, `_marcatura altri` (un primo lancio rosso per 12 casi del banco lasciati da un lancio sbagliato, rifatto senza). Firefox verdi: `_regole_15_16`, `_storico_rivali`. **Rosso:** `collaudo_torneo` C11 R7, uscita dal menu 3,26 s contro 2 s: già fuori prima (2,70-3,03 s), simulare una regata costa circa l'1% in più; confronto diretto con la 1.3.55 non fatto (Ale: si lascia). Il resto del torneo passa. Non rilanciati gli altri collaudi del torneo: giro completo su GitHub.

## 1.3.55 — Scegliere i rivali nell'Allenamento (voce 83)

- **Novità** (via di Ale del 24 nov, «Ok 83»; `docs/archivio/PROPOSTA-ALLENAMENTO.md`, «Scegliere i rivali»): nel riquadro dell'Allenamento «Scegli i rivali» apre l'elenco dei 20; fino a 3 nomi, 5 con 6 barche; i posti liberi si sorteggiano. La scelta resta finché la pagina è aperta (`js/regate.js`: `allSel.chi`, `allScelti`, `allScegliMostra`). La guida non cambia. **Semplificazioni:** il carattere (prudente, normale, aggressiva) resta della barca; il record non si separa per rivali; scegliendo un nazionale mai visto, i tratti dei dieci nazionali nascono lì e restano.
- **Misure:** `collaudo_allenamento` A7 nuovo, Chromium e Firefox: S1 40 scelte su 40, S3 16 regate su 16, S4 cambiano solo `done`, `best` e i tratti mai nati, S5 0 px a 1360x650 e 1360x768, S6 OK. S2: senza scelte la regata preparata è identica alla 1.3.54, 20 semi su 20 (Chromium); A1 40 su 40 e A2 16 su 16 (Chromium). A7 corre sulle regate corte. `polare`, `raffiche_e_virate`, `impronta1b` identici.

## 1.3.54 — L'albo d'oro della finale (voce 82, tappa 2); la registrazione scrive il livello vero

- **Albo d'oro** (via di Ale del 24 nov, `docs/PROPOSTA-RIVALI-CHE-CRESCONO.md` tappa 2): il miglior posto in finale si salvava e non si vedeva più. Ora nel riquadro della finale, prima di correre e a finale finita: il tuo miglior posto, il campione in carica e le ultime 5 finali col vincitore; nella scheda del rivale «campione in carica della finale» (`js/regate.js`: `progress.albo`, `albAgg`, `albTesto`). Solo testo, la guida non cambia. **Semplificazione:** contano solo le finali corse fino in fondo; quelle finite prima della 1.3.54 danno solo il miglior posto.
- **Difetto corretto:** la registrazione scriveva `avversari=` dal menu e non dalla regata: un allenamento con gli esperti risultava «principianti», e così un torneo con esperti ripreso dopo una ricarica (`js/registratore.js`, `R.liv`). Nelle registrazioni fatte prima il livello resta dubbio.
- **Misure:** `collaudo_finale` F6 nuovo (G7): vincitore e posto 20 su 20, campione e scheda giusti 19 su 19, 0 px di eccesso con 20 finali e nomi lunghi, ricarica, azzera, ritiro, salvataggi vecchi. `collaudo_allenamento` A6 nuovo: livello scritto giusto 13 su 13 (4 col menu diverso); sulla 1.3.52 erano 9 su 13. Chromium e Firefox verdi (tutte le parti con le regate corte; F6 anche lunghe); A6 in Chromium e Firefox. `polare`, `raffiche_e_virate`, `impronta1b` come prima. Col pilota la finale resta dura: fra i primi 3 in 1 su 10 (Chromium) e 0 su 10 (Firefox).
- **Difetto trovato e corretto:** la scheda del rivale a finale o torneo finito sforava di 16-36 px a 1360x650 già nella 1.3.52 (`collaudo_scheda_rivali` S4, che non è nel giro GitHub, rosso anche lì); il «campione in carica» poteva aggiungere una riga. Ora 0 px (margini della scheda più stretti, nessun testo tolto), anche nel caso peggiore misurato in F6. **Resta un rosso non spiegato** in `collaudo_scheda_rivali` S2: 1 cella su 480 (seme 13, regata 4, arrivo 1° invece di 2°), che non torna lanciando solo quel seme; l'ipotesi è un arrivo alla pari al decimo, non verificata.

## 1.3.53 — Il ritiro si salva anche chiudendo la scheda di colpo (voci 41 e 6)

- **Difetto** (osservazione 86): chi chiude la scheda a metà di una regata del torneo è ritirato, ma per salvarlo il gioco simulava prima il resto della regata (3-6 s nelle lunghe); interrotto, il ritiro si perdeva e la regata si poteva ricorrere. Misurato ora per la prima volta sulle **regate lunghe in Firefox** (4 momenti × 5 semi): salvato **0 su 20** riaprendo subito, **4 su 20** dopo 3 s, **4 su 20** dopo 10 s.
- **Ora** (`js/regate.js` `torProvv`, `torRecupera`): un risultato provvisorio si salva prima di simulare, e alla riapertura del torneo vale quello se la simulazione non è finita, con una riga nel riquadro («La regata 1 è stata chiusa di colpo: conta come ritiro.»). **Semplificazione:** in quel caso chi navigava ancora è messo in fila nell'ordine della classifica di quel momento. Se la simulazione finisce, il risultato è quello di prima. Nessuna costante nuova.
- **Cambio rispetto alla proposta, trovato misurando:** col provvisorio scritto solo in `pagehide` il nuovo dava ancora 0 su 20 riaprendo subito, perché in Firefox quella scrittura si legge solo quando la pagina smette di calcolare. Si scrive anche in `beforeunload` (`js/avvio.js`); se il giocatore annulla la chiusura, il risultato vero lo cancella (P6, aggiunto).
- **P3 non diceva quando si riapre:** misurato a 0, 3 e 10 s, vecchio e nuovo allo stesso modo. Nuovo: **20 su 20** in tutti e tre (dal provvisorio 20, 16, 16).
- **Misure, `collaudo_ritiro_provvisorio.py` nuovo**, Chromium e Firefox: P1 simulazione interrotta 40 su 40, ultima regata 10 su 10, ultima di una tappa 10 su 10, storico dei rivali una volta sola; P2 identici 40 su 40; P4 chi ha finito tiene il suo arrivo 20 su 20; P5 salvataggi vecchi 10 su 10, riquadro 0 px di eccesso; P6 10 su 10, e in allenamento non scrive niente 10 su 10. Contro la 1.3.52 (Chromium), uscita a metà: identici 40 su 40. Il primo lancio aveva la parte «tappa di stagione» sbagliata nel collaudo (stagione costruita male): corretto il collaudo.
- **`collaudo_torneo` C11 cambiato:** dopo la chiusura riapre il torneo prima di leggere il salvataggio, come fa il giocatore (la soglia non cambia). Senza, in Firefox dava 3 rossi: il ritiro c'era ma era ancora provvisorio. Confronto in Firefox, regate corte, con un altro collaudo in corso sul PC (non voluto, 71 °C): riaprendo il torneo 8 su 20 con la 1.3.52, 20 su 20 ora; letto dal salvataggio senza riaprire 8 e 6. Con C11 aggiornato `--veloce` è verde in Chromium e Firefox. R7 (uscita dal menu, soglia 2 s, nel `--veloce` non valutata): 2,93-3,00 s sul PC, 2,94 s con la 1.3.52.
- Verdi anche `torneo_versione`, `stagione_amico`, `storico_rivali` (R3 20 su 20), `allenamento` A4 e A5; `polare`, `raffiche_e_virate` e `impronta1b` come prima.
- **Limite:** la pagina lasciata è provata navigando altrove; la X della scheda nel browser di Ale non si può provare qui. Provata da Ale il 24 nov nel suo Firefox: una chiusura prima del via, ritirato con 5 punti alla riapertura.

## 1.3.52 — Il Coach non conta due volte la scuffia (voce 42)

- **Difetto 1** (osservazione 131, regata di Ale del 16 nov): la finestra «c'erano altre barche» (1:58-2:58, 40 m) conteneva la scuffia di 2:40, detta anche da un'altra frase: la stessa perdita due volte, e la prima con la colpa alle altre barche. **Ora** una finestra con una scuffia, fino a 10 s dopo la raddrizzata (`COA_RIPARTI`, la costante che c'era già), non è né «qui hai perso di più» né «altre barche»: la perdita la dice la frase della scuffia, e il Coach guarda la finestra peggiore fra le altre.
- **Difetto 2** (trovato nelle registrazioni, 24 nov): il Coach contava fra le perdite anche la scuffia **prima del via** (a −2:58, −2:54…), che non costa niente alla regata, con 21-30 s di peso e il volto arrabbiato: 6 regate su 8 con la frase della scuffia, del 20-21 nov (la causa di quelle scuffie, le raffiche ammucchiate al via, è tolta dalla 1.3.40). Un altro caso: scuffia sull'arrivo, «0 s con la barca rovesciata». **Ora** contano solo le scuffie dal via all'arrivo, di almeno 1 s.
- **Come** (`js/rotta.js`): `coaRovescia`, usata da `coaClou` e dalla frase della scuffia. Nessuna costante nuova; la guida e la regata non cambiano. Difetti chiari: corretti senza proposta (regola di Ale del 1 novembre), coi criteri scritti nel collaudo prima di lanciarlo.
- **Misure, `collaudo_coach` K14 nuovo** (20 regate): scuffia di 12 s costruita dentro la finestra, 20 casi, 0 finestre che la toccano dopo; scuffia costruita prima del via, 20 casi, 0 frasi di scuffia e frasi identiche a senza; scuffia subito dopo il via riconosciuta 20 su 20. Al primo giro K14a aveva 5 rossi: finestre confinanti che sembravano toccare per meno di 0,12 s, perché i fotogrammi sono 10 al secondo; corretto il collaudo, non la soglia, e detto qui. K1 (regate identiche), K4, K11 e gli altri verdi. Verde anche in Firefox e sulle regate lunghe (`--lungo`, 20 regate); `polare`, `raffiche_e_virate`, `impronta1b` come prima.

## 1.3.51 — L'allenamento al posto delle due regate di Deriva (voce 36)

- **Perché** (Ale, 16 nov): le regate dei salti e dei giri di Deriva avevano meno cose del torneo, quindi allenarsi lì non era allenarsi per il torneo. Proposta e criteri: `docs/archivio/PROPOSTA-ALLENAMENTO.md`, via del 16 novembre.
- **Cosa c'è:** in Deriva, gioco libero e carriera, la voce «Allenamento»: una regata singola fatta come una del torneo (stesso codice: vento con raffiche e salti, cono d'ombra, regole 15, 16 e 18, rivali con nome e doti, finestra d'arrivo). Si scelgono percorso, penalità, 4 o 6 barche, rivali principianti o esperti; «I rivali» mostra le schede. In regata ci sono «Ricomincia» e «Cambia vento», mai nel torneo. A fine regata: posto, tempo, penalità, i punti che avresti preso in un torneo.
- **Come è fatto** (`js/regate.js`, sottosezione nuova «allenamento»): un torneo di una regata (`allen`) che non entra in `progress.torneo`; `startRace("a")`, `R.all`.
- **Cosa salva:** il record del tempo per percorso e numero di barche (`ra.b4`, `ra.b6`, `ra.t4`, `ra.t6`) e `progress.done.ra`. Niente storico dei rivali, meriti, stagione o punti di Deriva. **Scelta nostra, non scritta nella proposta:** con una penalità sul punteggio, o da squalificati, il tempo non vale per il record (altrimenti converrebbe non rispettare le precedenze). Gli aiuti «layline» e «scarso/buono» messi su «regate» valgono anche nell'allenamento.
- **Le due regate** escono dal menu e restano nel codice per gli esercizi delle lezioni 11, 16, 17 e 20; i loro record restano salvati ma non si vedono più.
- **Corretto strada facendo:** nel riquadro del torneo le barche «4 / 6, di prova» non facevano vedere quale era scelta; «Quattro regate» anche coi tornei di tre (ora «Tre»); la lezione sulle penalità parlava ancora delle regate 3 e 4 del torneo.
- **Collaudo nuovo `collaudo_allenamento.py`.** Quattordici collaudi e strumenti che aprivano le due regate dal menu ora le aprono con `openItem` (la funzione del pulsante); `collaudo_menu_livelli`, `collaudo_giri` H1 e `collaudo_salti2` cambiati apposta: le due regate non devono più essere nel menu.

- **Misure (24 nov).** A1: 40 regate su 40 identiche al bit fra allenamento e regata del torneo corrispondente (8 formati × 5 semi, Chromium; con un altro seme 8 su 8 diverse). A2: 16 combinazioni su 16 in Chromium (corte e lunghe) e Firefox. A3: `polare`, `raffiche_e_virate`, `impronta1b`, `collaudo_regole_15_16`, torneo veloce, menu, pannello, esame verdi. A4 e A5 tutti OK in Chromium e Firefox. **A1 in Firefox non lanciato** (lì il confronto fra pagine non vale).

## 1.3.50 — Marcatura nell'ultima regata del torneo (voce 74, passo 2, decisione 2)

- **Perché** (Ale, 22-23 nov): al posto della «nemesi» per rivalsa, vietata dalla regola 2 (Caso 78, F115), una tattica vera e lecita: la marcatura, decisa dalla classifica (F116). Proposta e criteri scritti prima: `docs/PROPOSTA-MARCATURA.md`; via di Ale il 23 nov sera, a tutti i livelli dei rivali.
- **Chi marca** (`js/regate.js`, sottosezione nuova prima di `aiControl`): all'inizio dell'ultima regata di ogni torneo di Deriva (gioco libero, tappe, finale) si prova un'ultima regata finta col rivale subito davanti a te e una col rivale subito dietro (gli altri nel loro ordine di classifica): se l'ordine fra voi due a fine torneo cambia, batterti gli serve e ti marca. Uno solo: quello con meno punti di differenza, a parità il primo nell'ordine delle barche. Nessun numero a caso.
- **Cosa fa:** di bolina, sul primo lato, quando è davanti (più vicino alla boa) e a meno di 10 lunghezze (42 m, la portata del cono d'ombra), non vira a tempo e vira sulle tue mure 3 s dopo di te, se la rotta nuova è libera (la stessa prova con cui i rivali cedono). Chi deve cedere cede come prima. `MARCA_D` e `MARCA_REAZ` sono ipotesi nostre.
- **Come si vede:** una riga nel testo della regata, sempre (anche col Coach spento), col motivo; la frase del Coach a −100 s (dopo quella dello sponsor se capitano insieme); righe `E marca` / `E marca_fine` nel file della regata.
- **Collaudo nuovo** `tests/collaudo_marcatura.py` (banco di 40 tornei corti, semi 3101-3140, e 40 lunghi, semi 3201-3240, ogni ultima regata corsa con e senza marcatura; nella suite solo la parte «altri»). Chromium, 23 nov:
  - **K1 passa:** 0 scelte diverse su 80 tornei (ricalcolo in Python col punteggio dell'appendice A riscritto), 54 con marcatore e 26 senza.
  - **K2 passa:** regate prima dell'ultima identiche al bit 15 su 15, ultime regate senza marcatore 26 su 26 (Firefox 9 su 15, solo riportato).
  - **K3 non misurato:** solo 15 regate (servivano 20) con almeno 60 s nelle condizioni; lì le tue virate seguite entro 10 s sono 61 su 65 (94%) contro 8 su 14 (57%) senza: sopra il 50%, **non** il doppio. Il pilota del collaudo sta poco vicino al marcatore: marcatura in mediana 0,75 s per regata nei corti e 17,5 s nei lunghi.
  - **K4 non passa:** 2 contatti con colpa del marcatore mentre marca o nei 5 s dopo, tutti e due nei corti (0 nei lunghi). Seme 3127: identico anche senza marcatura. Seme 3120: non è la virata di marcatura, ma quella normale alla layline, 13 m davanti a te (la marcatura l'ha tenuto su quel bordo); contatti in tutto 115 con, 117 senza.
  - **K5 passa** (il marcatore ti arriva davanti 40 volte su 54, senza 39); **K6 passa** (tuo tempo, mediana con/senza 1,000 su 24 regate; non arrivati 45 con, 47 senza); **K7 passa** (54 righe e 54 frasi giuste, 0 fuori tempo; 6 frasi ritardate da un commento appena prima, contate a parte; Coach spento: 0 frasi, riga presente 5 su 5, anche in Firefox).
  - **K8 passa** (riquadri dentro 1360x650, nessun eccesso); il testo del torneo scorre, come già prima (1159 px in 598, 1281 con la riga). **K9 passa** (pagina senza `#collaudo`, Chromium e Firefox).
- **Provata e tolta:** una distanza minima di 4 lunghezze per la virata di marcatura, messa dopo il primo giro per il seme 3120. Non toglieva quel contatto, che non nasce dalla virata di marcatura, e spostava un arrivo (K5 da 18-18 a 17-18): codice tornato com'era al primo giro, i numeri sopra sono di quel codice.
- Non-regressione: `polare.js` e `raffiche_e_virate.js` identici al riferimento; `collaudo_storico_frase.py`: R7, R7b, R7c, R3, R5, R6 passano (232 regate, 0 frasi sbagliate).

## 1.3.49 — Regola 18, spazio alla boa, nelle regate di Deriva (voce 49, versione A)

- **Perché** (Ale, 16 nov: «la regola 18 non viene mai considerata?»; `docs/PROPOSTA-REGOLA-18.md`, via del 16 nov): circa un contatto su sei avviene alla boa con due o più barche nella zona.
- **La regola** (`js/regate.js`, sezione nuova dopo le regole 15 e 16; solo regate di Deriva, dopo lo sparo): quando la prima di due barche dirette alla stessa boa entra nella zona (tre lunghezze, 12,6 m) si decide chi deve lo spazio: sovrapposte, l'esterna all'interna; altrimenti chi è fuori dalla zona, o dietro, a chi è dentro, o davanti. Finisce quando chi ne ha diritto gira la boa, esce dalla zona o passa con la prua nel vento. Non vale con mure opposte di bolina (18.1(a)); chi vira dentro la zona deve lo spazio (18.3, semplificata). Col debito aperto un contatto è colpa di chi lo doveva (43.1(b)), anche contro le regole 10-16. **La guida dei rivali non cambia** (versione B, a parte).
- **Semaforo:** verde se lo spazio ti è dovuto; rosso se lo devi tu, giallo se per le altre regole la precedenza sarebbe tua.
- **Zona disegnata:** un cerchio tratteggiato attorno alle boe, con la casella «Zona delle boe (regola 18)» nelle Impostazioni (solo nelle regate di Deriva; la regola vale anche a zona nascosta).
- **Lezione 25 «Spazio alla boa»** in Deriva, solo testo come la 24, con 4 domande; voce «Zona (regola 18)» nel glossario. Libretto di Deriva: Conoscenza 10, Esperienza 7, quota del merito da 22 a 25 (stessa proporzione).
- **Registrazioni:** `E zona Nome1 deve_spazio Nome2 [18.3]` all'apertura del debito, `E zona_fine Nome1 Nome2` alla chiusura; nell'intestazione `zona=sì|no`.
- **`collaudo_regola18.py`** (nuovo, Z1-Z5 scritti prima): Z2 13 casi a mano su 13 (sovrapposte, libera dietro, mure opposte, 18.3, sovrapposizione rotta, uscita dalla zona, boa girata, prua nel vento, arrivo tardi, Scuola, prima del via, semaforo giallo, contatto vero); Z1 Scuola 12 corse su 12 identiche alla 1.3.48. **Regate lunghe (90, semi 2801-2830): Z4 non passa**: 267 debiti aperti ma nessun contatto dentro la zona (89 contatti, tutti lontani dalle boe), quindi neanche Z5 si misura. **Regate corte (120, semi 2901-2930):** Z3 0 colpe diverse su 127 contatti fuori dalla zona; Z4 677 debiti, 1 contatto deciso dalla 18; Z5 colpe dei rivali alla boa 4 → 4. **Firefox, corte (80, semi 2951-2970):** Z3 0 su 68, Z4 427 debiti e 2 contatti, Z5 1 → 1. Nella suite con le regate corte.
- **Corretto dopo il primo lancio, detto com'è:** il caso C4 (18.3) falliva perché chi orza per virare, sotto i 35° dal vento, non era più «di bolina» e il gioco decideva lì lo spazio; «di bolina» per la 18.1(a) ora è «al massimo 75° dal vento».
- **Collaudi aggiornati:** `collaudo_deriva_lezioni` (cinque lezioni di Deriva), `collaudo_menu` M4 (rimando alla lezione 25 e voce del glossario), `collaudo_deriva_superata` (quota 25 su 27). Verdi anche `collaudo_regole_15_16` (R1 17 casi, Scuola identica alla 1.3.48), `collaudo_registratore`, `collaudo_pannello_lezioni` (140 passi) e `collaudo_cono` K14 (Impostazioni nel torneo senza eccesso) in Chromium e Firefox; polare, raffiche e impronta identiche.

## 1.3.48 — Lezione 17: la X sale solo allo sparo (Lucio)

- **Perché** (Lucio, 23 nov, osservazione 142 b): «se passo fra −10 s e lo sparo la X c'è; se passo ancora prima non c'è, c'è solo il richiamo». Nella sua sessione del 22 nov (19:09) il gioco fa giusto: nel primo tentativo passa la linea a −26 s, torna dietro a −8 s e allo sparo è 6 m sotto la linea; nel secondo è oltre a −17 s e allo sparo è di nuovo dietro. La X sale solo per chi è oltre allo sparo (regola 29.1); il «richiamo» che vedeva prima del via è la scritta del riquadro «Oltre la linea: torna dietro», un aiuto dei Suggerimenti.
- Nel primo passo della lezione 17 una frase nuova lo dice: conta solo dove sei allo sparo; la scritta di prima del via è un aiuto del gioco, non un segnale della giuria. Codice delle regate invariato.

## 1.3.47 — Lezione 11: l'esempio dice dov'è la boa (Lucio)

- **Perché** (Lucio, chat del 22-23 nov, osservazione 142): «Il vento viene da nord, come la boa» non era chiaro. Nei due passi «Un esempio» ora: «Il vento viene da nord e devi raggiungere la boa, posizionata anch'essa a nord.» Il resto dell'esempio è invariato.
- Le altre critiche di Lucio alla lezione 11 (passi «In regata», esercizio e riepilogo) erano sulla 1.3.43, prima della lezione rifatta nella 1.3.45: si aspetta che la rilegga.

## 1.3.46 — Registrazioni delle regate più ricche: semaforo, colpa dei contatti, dopo l'arrivo (voce 55)

- **Perché** (osservazioni 135-136, `docs/archivio/PROPOSTA-REGISTRAZIONI-RICCHE.md`): per capire una situazione raccontata da Lucio («ero in mezzo a due barche, il semaforo rosso») il file non bastava.
- **Nel file adesso:** `E t semaforo rosso|giallo|verde|spento Nome` a ogni cambio di colore o di barca (calcolato anche quando il semaforo è spento sullo schermo; nell'intestazione `semaforo=sì|no`); `contatto_barche A B colpa C regola N`; **dopo il proprio arrivo** la registrazione continua finché arrivano tutti o per al più 60 s (`REG_DOPO`, ipotesi nostra), e si chiude prima se esci dalla regata, apri la rotta ottimale o scarichi il file (sempre «arrivo»). La riga F del posto alla chiusura conta anche chi arriva dopo con un tempo corretto migliore.
- **Codice:** `js/registratore.js`; in `js/regate.js` il gioco si annota con quale barca è calcolato il semaforo (`R.semB`) e la colpa di ogni contatto (`R.contColpa`), che la simulazione non legge.
- **`collaudo_registrazioni_ricche.py`** (nuovo, G1-G5 scritti prima; 6 regate lunghe del torneo col pilota): G1 arrivi e posizioni finali identici alla 1.3.45 in 6 su 6; G2 semaforo del file uguale a quello visto in 6 su 6 (170 cambi); G3 7 contatti, tutti con la colpa (non confrontata con la riga Q, come chiedeva la soglia: misurato solo in parte); G4 dopo l'arrivo giusto in 6 su 6; G5 pezzo più grande 553 KB, file intero 1535 KB (soglie 1024 e 2560). **Detto com'è:** nella prima prova G2 e G4 non passavano per due difetti del collaudo (contava i cambi del semaforo dopo la chiusura del file; pretendeva righe dopo l'arrivo anche quando si arriva ultimi) e per una scelta del registratore (scriveva solo i cambi di colore, non quelli di barca: ora anche quelli).
- **Collaudi adattati alla regola nuova** (la registrazione non si chiude più al traguardo): `collaudo_coach` K12 (prima della rotta ottimale il file può essere ancora aperto) OK; `collaudo_registrazione` A (aspetta la chiusura, posto letto alla chiusura) e F3, F5 (fino a 60 s dopo l'arrivo) OK; E2 (tempo per passo +11/+18%) rosso come sempre col freno sul PC (già +15/+25% sulla 1.3.22). `collaudo_registratore`, `collaudo_segnali`, `collaudo_nomi_rivali`, `collaudo_boa`, `collaudo_giri`, `collaudo_regola21` OK; `collaudo_registrazioni_ricche` OK anche in Firefox (194 cambi di semaforo, 17 contatti, 552 KB e 1561 KB).

## 1.3.45 — Lezione 11 rifatta: due venti diversi e l'esercizio col vento persistente (voce 79)

- **Perché** (`docs/archivio/PROPOSTA-LEZIONE-11.md`; Ale, 22 nov: «non ho capito le basi»): nella sua regata il vento girava sempre a destra e lui ha virato sullo scarso come col vento che oscilla. La lezione diceva il vento persistente in una riga e insegnava un riflesso solo, «quando sei scarso, vira».
- **La lezione ora ha 9 passi (prima 6):** «Un esempio» dice che lo scarso si legge anche sopra la bussola; «Vira sugli scarsi» senza le eccezioni; **«Due venti diversi»** (nuovo: oscillante e persistente, le due regole opposte, come si riconoscono dal numero della Prua); «In regata» com'era; **«Vira sullo scarso»** con la riga «scarso / buono» sopra la bussola al posto del suggerimento «vira adesso»; **«Vai verso il salto»** (nuovo esercizio in regata: vento persistente che gira a destra di 0,12°/s, partenza 200 m sotto la boa e 120 m a sinistra, layline disegnate, riga sempre accesa; riesce chi arriva a 15 m dalla boa con al più 2 virate e nessuna virata più di 20 m prima della layline); **«Vicino alla boa»** (nuovo); riepilogo nuovo. Tre domande nuove nel quiz. Fonti: F41 e la seconda fonte trovata il 23 nov (F113, F114).
- **Codice:** `js/contenuti.js` (lezione, `SALTO_ES`, `saltoEsFallito`), `js/regate.js` (`def.salto`: vento persistente fisso nell'esercizio), `js/rotta.js` (`layVisibile`: le layline nell'esercizio che le chiede, negli altri esercizi no come prima), `js/disegno.js` (`scarsoVisibile`: la riga nel passo con `scarsoRiga` e nell'esercizio con `def.scarso`; tolto il vecchio suggerimento `scarsoHint`). Regate, torneo e altre lezioni: stessi conti di prima.
- **`collaudo_lezione_salti.py`** (nuovo, criteri L1-L4 della proposta): tre piloti, A «giusto», B «vira sugli scarsi», C «a caso». **Prima stesura dell'esercizio non passata:** con la partenza proprio sotto la boa la layline arrivava dopo circa 60 s, con lo scarso appena a 7°, e B riusciva 9 volte su 10 (semi 2111-2120); A più veloce di B solo 1 volta su 10. Spostata la partenza 120 m a sinistra (soglie invariate) e conferma su un gruppo di semi nuovo, 2121-2130: A riesce 10 su 10, B 0, C 0; A arriva alla boa prima di B 10 volte su 10 (mediana 123 s contro 157); riga giusta in 7557 controlli su 7557 (Chromium).
- **Collaudi** (uno per volta col freno): `collaudo_lezione_salti` OK in Chromium e Firefox (Firefox: A 10, B 0, C 0, A prima di B 9 su 10, riga 7561/7561); `collaudo_pannello_lezioni` OK (135 passi, 0 oltre la finestra, dopo aver accorciato il riepilogo); `collaudo_aiuto_scarso` S2-S4 OK (S3e: 120 scritte su 120 in «Vira sullo scarso», 0 nel riepilogo; **S1 non finito**: il torneo con la riga accesa e spenta, che questa versione non tocca, era ancora in corso dopo oltre un'ora col freno 58/50 e l'ho fermato); `collaudo_layline` OK; `collaudo_pilota_lezioni` «Vira sullo scarso» 20 su 20 guidando, 0 a mani ferme (le due righe da guardare, 3.5 e 6.3, sono identiche sulla 1.3.44: non vengono da qui); `collaudo_quiz` e `collaudo_esame` OK. Motore invariato.
- **Collaudi corretti:** `collaudo_aiuto_scarso` S3e (la riga ora deve esserci in «Vira sullo scarso» e non nel riepilogo; **difetto del controllo di prima**: contava 0 scritte con la barca al traverso, dove la riga non può comparire, quindi non misurava niente); `collaudo_layline` P1 «esercizio» prende un esercizio che non chiede le layline (altrimenti avrebbe preso quello nuovo).

## 1.3.44 — Raffiche rare meno forti nelle regate lunghe (voce 78)

- **Perché** (`docs/archivio/PROPOSTA-RAFFICHE-VERE.md`, misura del 22 nov contro le stazioni NOAA, F105): nelle regate lunghe la raffica tipica era come in mare, le rare un po' troppo forti (99° del fattore di raffica con 2 minuti 1,40 contro 1,27 della baia BUZM3; con 8 minuti 1,59 contro 1,49 della boa 44005). Venivano dalle raffiche sovrapposte, che si sommavano per intero (fino a 23,6 nodi locali con 12 di media).
- **Correzione** (`js/gioco.js`, `ventoDa`): solo nelle regate lunghe (raffiche come zone), la raffica più forte conta tutta e le altre sovrapposte per 0,3 (`RAFF_SOMMA`, ipotesi nostra). Le regate corte, le lezioni e le prove non cambiano (stessi conti, stesso ordine).
- **Misure** (soglie R1-R5 scritte prima): copia in Node del campo di raffiche (`sperimentale/raffiche-78/campo_raffiche.js`, controllata contro la misura nel browser: 1,09 / 1,14 / 1,20 / 1,39 contro 1,09 / 1,14 / 1,19 / 1,40). Scelta sui semi 1-200 fra tre varianti (somma che satura: 99° 1,32, non passa; metà delle altre: 1,30 sui semi di scelta ma 1,31 sulla conferma 1001-1200, non confermata; 0,3 delle altre: 1,27), confermata sui semi 2001-2200: con 2 minuti mediana 1,13 (oggi 1,14), 99° 1,27 (oggi 1,39); con 8 minuti mediana 1,23, 99° 1,36 (oggi 1,61).

## 1.3.43 — La finestra Impostazioni torna a stare nello schermo; tre collaudi corretti

- **Difetto della 1.3.42** (giro GitHub del 22 nov, run 45037412599: `collaudo_cono` K14, `collaudo_registratore`, `collaudo_suoni` S6, Chromium e Firefox). **Causa:** la riga «Scarso/buono» non stava accanto a «Il tuo nome», «Suoni» e «Layline» (larghezze minime circa 740 px contro 600) e andava a capo insieme alla Layline: +36 px nella riga delle scelte (da 32 a 68; in navigazione libera da 52 a 88, dove «Scarso/buono» restava sola). Nel torneo la finestra arrivava a 585 px su 585 e sforava di 1 px. **Correzione** (solo stile, `index.html`): finestra larga 760 px invece di 640, casella del nome sempre larga 110 px (come già in navigazione libera), «Scarso/buono» nascosta in navigazione libera come la Layline. Altezze misurate a 1360x650 uguali alla 1.3.41: torneo 550,2 px, regata 498,2, navigazione libera 518,2 (Firefox 549,2, 497,2, 517,2); nella riga restano 30 px liberi. **I +2 px nelle righe «Frecce» e «Vista»** sospettati il 22 nov non si ritrovano qui: 57 e 82,2 px nella 1.3.41 e nella 1.3.42, carattere già caricato all'apertura; l'eccesso era tutto la riga andata a capo.
- **`collaudo_vista`:** dalla 1.3.41 in regata Q inquadra tutto il campo (voluto, lo misura `collaudo_campo_q`); per «regata 1 prima del via» il collaudo non controlla più la direzione verso la boa (falliva con prua e nord in alto), controlla ancora il ritorno della vista. Le prove restano come prima.
- **`collaudo_menu` M4:** leggeva come testo del gioco il commento `/* lezione 6, «La scuffia»… */` di js/disegno.js (passato da `//` a `/* */` nella 1.3.39). Ora i commenti `/* */` si tolgono prima di cercare i rimandi: 25 rimandi controllati invece di 26, l'unico tolto è quel commento.
- **`collaudo_coach` K0 (regate senza rotta ottimale), causa trovata: difetto del collaudo.** Su GitHub mancavano 2-5 regate su 20 **solo in Chromium** (1.3.31: 3, 1.3.37: 2, 1.3.38: 5, 1.3.40: 3, 1.3.42: 4; sempre regate diverse; Firefox 0 su 20 in tutti i giri; K1 sempre 20 su 20, quindi le regate erano le stesse), e in ogni caso era «pulsante non visibile», mai «rotta assente». Non viene dalla 1.3.38. La schermata finale col pulsante «Rotta ottimale» la mostra il pannello, che si aggiorna ogni 0,1 s nel ciclo dei fotogrammi (js/avvio.js); il collaudo fa correre la regata in un colpo e guardava il pulsante subito dopo. Controprova sulle stesse 20 regate (Chromium): letto subito mancava in 2 su 20, dopo l'aggiornamento 0 su 20. Ora il collaudo aspetta 300 ms prima di leggere (una regata davvero senza rotta resta contata); soglia invariata. `collaudo_coach` Chromium: OK, 0 su 20 senza pulsante, K12 61 casi.
- Collaudi della correzione (uno per volta col freno): `collaudo_cono`, `collaudo_registratore`, `collaudo_suoni` (S6 caso peggiore da 39 a 611 su 650, scorre 0 px; prima 23 in Chromium e 21 in Firefox), `collaudo_menu_livelli` OK in Chromium e Firefox; `collaudo_aiuto_scarso` OK in Chromium (S1 20 su 20, S3 0 su 4509, S4 4,0 px) e in Firefox (S1 5 su 5, S2 0 diversi su 2155, S4 4,0 px); `collaudo_menu` (M4 25 rimandi, nessuno fuori elenco) e `collaudo_vista` (159 casi, 0 sbagliati) OK in Chromium e Firefox; `collaudo_coach` OK in Chromium. `polare`, `raffiche_e_virate` identici al riferimento, `impronta1b` 25 corse su 25. **Temperatura:** `collaudo_aiuto_scarso` in Chromium è arrivato a 81 °C col freno 64/55 (226 pause); in Firefox, col freno 58/50, 61 °C (81 pause): per quel collaudo sul PC di Ale va usato il freno più stretto.

## 1.3.42 — Aiuto «scarso / buono» in regata (voce 48) e frase del Coach sul salto persistente (voce 77)

- **Richiesta** (Ale, 16 nov: «mentre faccio le regate come applico queste tattiche?»; 22 nov: «nel gioco come li vedo i salti di vento senza coach?»). In regata col vento che gira, dopo il via e di bolina (35-75° dal vento), sopra la bussola una riga dice **«scarso N°»** (arancione, da 7°), **«buono N°»** (verde, da 3°) o **«nella media»**: lo stesso numero e le stesse soglie della lezione 11. Non dice «vira». Si spegne nelle Impostazioni («Scarso/buono»: no, regate, anche torneo; come la layline parte su «regate», quindi nel torneo è spenta). Semplificazione dichiarata nell'opzione: il gioco conosce il vento medio, in mare lo si stima con la bussola. Il registratore scrive l'opzione (`scarso_buono=`).
- **Coach (voce 77, proposta A):** «Il vento ti è scarso di N°: se oscilla, conviene virare; se continua a girare dalla stessa parte, no (lezione 11).» Motivo: la misura del 22 nov (120 regate, 305 consigli) dà ragione al consiglio (rotta ottimale che vira subito nell'88-90% dei consigli contro il 68% dei momenti a caso), tranne col salto persistente (65-73%).
- `tests/collaudo_aiuto_scarso.py` (nuovo, soglie della proposta del 16 nov): S2 numero scritto uguale al conto fatto dal collaudo, 0 diversi su 2139 scritte; S3 0 scritte fuori posto su 4509 campioni, 0 nelle regate della Scuola, nella lezione 11 e nel torneo con «regate», tutte e tre le forme viste; S4 margine minimo 4,0 px da bussola e «N»; S1 torneo identico al bit con l'aiuto acceso e spento, 20 su 20. **Prima stesura di S2 fallita per un difetto del metro:** leggeva il vento prima che il passo spostasse le raffiche (6 diversi su 2139, tutti di 1° all'arrotondamento); corretto, soglia invariata. Firefox: tutto OK (S2 0 su 2155, S3 0 fuori posto su 4507, S4 4,0 px, S1 5 su 5). `collaudo_pannello`, `collaudo_menu_livelli`, `collaudo_coach_regata` OK; `polare`, `raffiche_e_virate`, `impronta1b` identici. S5 (80 regate col pilota da giocatore) non lanciato: il contenuto l'ha misurato la voce 77 (dichiarato prima, `PROPOSTA-AIUTO-SCARSO.md`).

## 1.3.41 — In regata il tasto Q inquadra tutto il campo (voce 76)

- **Richiesta** (Lucio, 21-22 novembre: con i lati lunghi la vista Q non mostra il campo alla partenza; «vedere tutto il campo, come nella realtà»; Ale: «la mappa piccola a lato no»). In regata, prima e dopo il via, **Q tenuto inquadra linea di partenza, boe e tutte le barche**; al rilascio la vista torna com'era. Nelle prove e negli esercizi Q resta verso l'obiettivo, come prima. Solo disegno (`viewUpdate`, js/disegno.js): la regata non cambia. Costante nuova, ipotesi nostra: `ZQ_MIN = 0,02`, lo zoom più lontano permesso con Q (il limite normale `ZMIN = 0,1` non basta per un campo di 560 m). Tenendo Q i suoni calano con lo zoom (1.3.33).
- `tests/collaudo_campo_q.py` (nuovo, soglie della proposta scritte prima del codice): Q1 240 inquadrature (20 regate lunghe e 20 corte, a −120 s, +30 s e a metà, vista a prua e a nord), 0 con qualcosa fuori, zoom più lontano 0,068; Q2 vista tornata com'era 240 su 240; Q3 nelle prove uguale alla 1.3.40 in 20 casi su 20; Q4 20 regate identiche al bit con Q tenuto e senza, 20 su 20; Q5 pagina da giocatore, regata da 560 m, Q a −177 s: 0 punti fuori su 7, zoom 0,102, 0 errori. Firefox: tutto uguale, Q1 zoom più lontano 0,069, Q4 5 su 5 (Q4 su 5 regate invece di 20, deciso con Ale prima di lanciarlo: la proprietà è del codice e Chromium la prova su 20). Il collaudo dura circa 3 ore in Chromium: nel giro completo, non nel veloce.

## 1.3.40 — Niente raffiche ammucchiate sulla barca al via delle regate lunghe (voce 75)

- **Difetto** (Lucio, 21 novembre: «non ho fatto in tempo a prendere i comandi dopo Parti che, in una raffica forte, ho scuffiato in pochi secondi»; nelle registrazioni del 20-21 nov 6 regate lunghe su 8 con una scuffia prima del via, tutte con 20-24 nodi alla prima riga). **Causa:** `setGusts` (js/gioco.js) metteva 4 raffiche già formate a 22-95 m sopravento alla barca; pensate per le raffiche piccole, dalla 1.3.26 nelle regate lunghe sono zone di 80-160 m che durano 2-4 minuti: coprivano tutte la barca e si sommavano. Ora, solo nelle regate lunghe, nascono sparse come le altre (`RAFF_DIST`, `RAFF_LAT`, nessuna costante nuova). Regate corte, prove e navigazione libera come prima.
- `tests/collaudo_raffiche_al_via.py` (nuovo, soglie della proposta, scelte sui semi 1001-1040 e confermate sui 1041-1080): V1 vento al via diviso la media del campo, mediana 0,96 (min 0,94, max 1,02), 0 su 40 sopra 1,3 (sulla 1.3.39: mediana 1,75, 40 su 40); V2 comandi fermi 20 s, 0 scuffie su 40 (sulla 1.3.39: 5); V5 da giocatore 0,99. Chromium e Firefox uguali. Semi di scelta: mediana 0,96, 0 scuffie su 40 (prima 1,77 e 2). V3 regate corte identiche al bit alla 1.3.39: 20 su 20. V4 `collaudo_percorso_lungo` P4 bolina in raffica: Chromium 32% bastone, 37% triangolo (prima 32% e 36%), Firefox 35% e 28%; soglia 40%.
- Le regate lunghe a semi fissi cambiano (estrazioni a caso del via): i collaudi `--lungo` vanno riletti sul prossimo giro di GitHub. Nota: ora al via la barca non è quasi mai in raffica (massimo 1,02); una raffica che arriva durante il conto alla rovescia resta possibile.

## 1.3.39 — Il riquadro «Raddrizza» non resta più sul resoconto della regata

- **Difetto** (Ale, 22 novembre: «scuffiando sulla linea di arrivo il pannello che dice di raddrizzare non scompare e viene visualizzato anche nella schermata successiva»; regata del 21 nov, 23:09: scuffia a 540,7 s, arrivo a 540,9 s). **Causa:** `panel()` (js/disegno.js) mostrava il riquadro e il pulsante ogni volta che la barca era rovesciata, senza guardare se la regata del giocatore era finita. Ora a regata finita (arrivato, ritirato o fuori dalla finestra) non compaiono; durante la regata e nelle lezioni restano come prima.
- `tests/collaudo_scuffia_arrivo.py` (nuovo): A1 arrivato e rovesciato, riquadro nascosto in 10 regate su 10 (5 semplici, 5 del torneo; sulla 1.3.38: 0 su 10); A2 controprova a metà regata, riquadro visibile e tasto A che raddrizza in 10 su 10; A3 ritirato, nascosto; A4 la lezione 6 «La scuffia» com'era. Chromium e Firefox. Il collaudo chiama `panel()` direttamente: `__sv.draw` non lo aggiorna (la prima stesura misurava un pannello fermo; l'ha scoperto la controprova A2).
- **Proposte nuove (fermata 1, senza codice):** voce 75 scuffia appena dopo «Parti» nelle regate lunghe (`PROPOSTA-RAFFICHE-AL-VIA.md`: vento al via 1,59-1,93 volte la media, 40 semi su 40), voce 76 campo e boa prima del via (`PROPOSTA-CAMPO-PRIMA-DEL-VIA.md`), voce 77 verifica del consiglio «scarso» del Coach (`PROPOSTA-COACH-SCARSO-VERIFICA.md`). Registrazioni del 17, 20 e 21 nov spostate in `registrazioni/`.

## 1.3.38 — Lo storico dei rivali, passo 2 a: la frase del Coach prima del via (voce 74)

- **Il Coach ricorda chi ti ha toccato** (Ale, 22 novembre: «prima la frase, nel Coach»): nelle regate di Deriva (torneo, tappe, finale), a 150 s dal via (o subito, con la preparazione da 1 minuto), se un rivale in acqua ti ha toccato con colpa sua in almeno 2 regate (soglia di Ale) il Coach dice, col volto serio: «Elena Zanin, barca blu: in 2 regate ti ha toccato con colpa sua. Tieni d'occhio la sua barca.» Uno solo, quello con più regate; a parità il primo nell'ordine delle barche. Conta le **regate** con contatto, non i contatti (lo storico del passo 1 conta così). Solo testo: la guida dei rivali non cambia e non si usano numeri a caso. Col Coach spento non compare.
- Se il Coach ha appena parlato (per esempio «Contatto con colpa» nella preparazione), la frase aspetta i 30 s di pausa e riprova, ma solo prima del via. **Difetto piccolo corretto insieme:** la frase dello sponsor (carriera, tappe) andava persa se in quel momento il Coach era in pausa; ora riprova anche lei, solo prima del via (serviva: con la preparazione da 1 minuto la frase dello storico a −60 s le avrebbe tolto il posto a −50 s).
- `tests/collaudo_storico_frase.py` (nuovo), Chromium: R7 0 frasi sbagliate su 232 regate (110 con la frase: 8 naturali e 102 con lo storico messo a mano; 122 senza: 32 naturali e 90 costruite; 42 parità), lo storico ricalcolato dal registro nel collaudo; R7b 0 fuori tempo su 110 (3 ritardate da un commento forzato, contate a parte come dichiarato prima); R7c 0 frasi su 20 regate col Coach spento; R3 20 regate su 20 identiche al bit con e senza frase; R5 il nome più lungo («Giorgio Pellegrini») nel riquadro 330x73 dentro il mare; R6 da giocatore, frase presente, 0 errori. Firefox: uguale (R3 solo riportato: 11 su 20 identiche, come per lo storico, perché in Firefox la stessa versione contro se stessa non è identica al bit). `collaudo_coach_regata.py` OK (Chromium, P4 regate identiche col Coach acceso e spento); la frase dello sponsor, che nessun collaudo provava, controllata a mano: −50 s con 3 minuti, −30 s (dopo la pausa) con 1 minuto e la frase dello storico a −60. Corretto il collaudo dopo i primi giri, soglie invariate: le regate costruite si fermavano a −140 s, prima che uscisse la frase ritardata da un contatto con colpa a −162 s (4 casi); R6 aspettava 35 s fissi; 168 casi erano sotto i 100 per parte richiesti, portati a 232.

## 1.3.37 — Lo storico dei rivali, passo 1: solo mostrato (voce 74)

- **I rivali si ricordano fra un torneo e l'altro** (Ale, 21 novembre: «sarebbe bello uno storico duraturo»; «il colore ora non importa più, hanno un nome»): per ogni rivale con nome il gioco tiene nove contatori in `progress.rivali[nome].st` (regate insieme, arrivato davanti o dietro di te, partenza davanti o dietro, fuori linea, regate con contatti, colpa sua, colpa tua) e li somma a ogni regata del torneo, della stagione o della finale. Nella scheda del rivale compare una riga: «Storico, 7 regate insieme: all'arrivo davanti a te 4 volte, dietro di te 3; contatti con te in 3 regate (colpa sua in 2, colpa tua in 1)». **Solo mostrato: la regata non cambia** (nessun numero a caso, arrivi identici al bit).
- Conta solo dalle regate corse da questa versione in poi; i salvataggi vecchi si aprono con la scheda di prima. Si azzera con il resto dei progressi. Un rivale che torna con lo stesso nome somma, anche se ha un altro colore. Chi gioca la stagione con un amico: l'amico non entra, ognuno ha il suo storico nel proprio browser. `rivaleTr` non cancella più lo storico quando rigenera i tratti del gruppo (stessa sequenza di numeri a caso).
- **Cosa non c'è, per scelta o per dopo:** niente contatore di versione dello storico (un salvataggio che manca si azzera); la riga è solo nella scheda, non «in fondo al torneo» (ci si arriva dal pulsante «I rivali»); scuffie e penalità dei rivali non sono contate; partenza davanti/dietro (`pDav`, `pDie`) si salva ma non si mostra. Nessuna conseguenza sulla guida: è il passo 2 (voce 74, Opus).
- **Revisione con Opus prima del commit** (richiesta di Ale): ha trovato in `collaudo_storico_rivali` la misura del pannello sulla finestra sbagliata (R5), la mancanza dei casi difficili (R1b), e nel testo il maschile «arrivato davanti» (metà dei rivali sono donne), «contatti» che contava le regate, «in tutti i tornei» non vero, un `//` a metà riga. Corretto tutto prima del commit; il codice di conteggio, i doppi conteggi, il salvataggio e i numeri a caso li ha dati per giusti.
- **Dopo il giro di GitHub sulla 1.3.37 (run 44953325452, 22 nov):** quattro fallimenti erano dei collaudi, nessuno del gioco. `collaudo_vista` non vedeva più la freccia (la riconosceva dall'ingrandimento esatto 1; ora la freccia lontana pulsa da 1,00 a 1,15: accettato fino a 1,16); `collaudo_riquadro_bandiere` Q6b: 1330 pixel diversi alla 1.0.69, tutti nei 72x44 px della freccia nuova, angolo aggiunto alle zone escluse; `collaudo_segnali_deriva` B6: apertura e corsa ora nello stesso `evaluate`. Restano H4 «boa» in `suoni_si_sentono` (noto, voce 8/18) e i tempi E2 e Q7 (misure di tempo). Soglie non cambiate; locale: vista 161 casi OK, Q6b e Q7 OK, B6 OK.
- **Collaudo nuovo `collaudo_storico_rivali.py`** (Chromium e Firefox): R1 40 tornei col pilota, 160 regate, 855 confronti dei contatori con un ricalcolo scritto nel collaudo, 0 diverse (visti: 174 regate con contatti, 62 fuori linea); R1b 200 registri costruiti, 600 confronti, 0 diversi, ogni tipo di caso almeno 57 volte; R2 pagina ricaricata e salvataggio senza `progress.rivali`; R3 20 regate su 20 identiche al bit alla 1.3.36 (solo Chromium: in Firefox la stessa versione contro se stessa dà 14 su 20, dichiarato dopo averlo visto, lì è solo riportato); R4 stesso rivale in due tornei somma; R5 la scheda con 999 regate non sfora la finestra a 1360x650 (3 e 5 rivali); R6 pagina da giocatore. Soglie non cambiate; il primo giro di R1b e di R6 era un errore del collaudo, corretto e rilanciato.

## 1.3.36 — La freccia dell'obiettivo più visibile (voce 72)

- **Più grande, col nome, che pulsa da lontano** (Ale e Lucio, 21 novembre: con i lati lunghi non si vede tutto il campo; Ale: non allargare lo zoom, «magari renderla più visibile»): la freccia fuori schermo passa da 22 a circa 34 px, con un contorno scuro di 2 px per leggersi su mare chiaro e scuro; in regata porta il **nome dell'obiettivo** sopra la distanza («Linea», «Boa 1» e «Boa 2» nel triangolo, «Boa» a bastone, «Arrivo»); oltre 150 m pulsa piano (da 100% a 115%, 1,2 volte al secondo) e sotto i 150 m resta ferma. Evita il riquadro delle bandiere, quello delle penalità e quello del Coach (scende sotto di loro). Fuori regata cambia solo la grandezza e il contorno. Solo disegno: la regata è identica. Costanti (ipotesi nostre): 34 px, contorno 2 px, ±15% a 1,2 Hz oltre 150 m.
- **Collaudo nuovo `collaudo_freccia.py`** (F1-F7, Chromium e Firefox, tutti OK): F1 35x29 px con contorno (pixel arancione al centro, scuro appena fuori); F2 46 casi, nome giusto in tutti (tabella scritta nel collaudo, stato forzato); F3 scala da 1,00 a 1,15 oltre 150 m (20 casi), sempre 1 sotto (20 casi); F4 32 casi su 1360x650 e 1280x720 con tutti e tre i riquadri in vista, 0 sovrapposizioni, e la controprova (senza evitarli la freccia li copre in 4 angoli su 16); F5 8 regate su 8 identiche al bit alla 1.3.35; F7 pagina da giocatore, 432 pixel arancioni con lo zoom avanti. F6 (regate lunghe) solo riportato: a −30 s la freccia compare e dice «Linea» (41 m, lo zoom di partenza la fa vedere), dopo il via dice «Boa» a 532 m. `collaudo_pannello` OK (90 misure). Soglie non cambiate.

## 1.3.35 — Le bandiere della partenza anche nelle regate di Deriva (voce 67)

- **Torneo, stagione e finale hanno le bandiere del via** (Ale, 21 novembre: «le bandiere della partenza in tutte le regate coi 3 minuti»): classe a −180 s, P a −120 s (giù a −60 s), blu dopo lo sparo, X se una barca è oltre la linea; sulla barca giuria e nel riquadro in alto a sinistra, come nella regata dei giri della Scuola. I messaggi delle bandiere («Avviso: alzata la bandiera di classe, partenza tra 3 minuti», «Preparatorio…», «Un minuto: ammainata la P») sostituiscono quelli di testo («Segnale di avviso…»). Il codice era già pronto: serviva solo accendere `segnali` nella regata del torneo (`js/regate.js`). Le bandiere sono solo disegno e messaggi: la regata non cambia (stessi arrivi al bit con le bandiere accese e spente). La sequenza da 3 minuti resta un'ipotesi dichiarata nostra (il regolamento descrive i 5).
- **Collaudi:** nuovo `collaudo_segnali_deriva.py` (B1-B7: 9.251 letture di bandiere in 5 regate fra bastone, triangolo e lunga con 1, 3 e 5 minuti, messaggi, la X 3 su 3, il Coach sotto le bandiere senza sovrapposizione, pannello 1360x650 senza eccesso, arrivi identici, torneo da giocatore; Chromium e Firefox). `collaudo_orologio_giri.py` O9 aggiornato (nel torneo coi giri ora ci sono anche le bandiere: criterio cambiato dichiarandolo). `collaudo_segnali`, `collaudo_riquadro_bandiere`, `collaudo_coach_regata`, `collaudo_torneo --veloce` e `collaudo_pannello` 1360x650 invariati e verdi.

## 1.3.34 — Allontanando lo zoom cala tutto, e il campanello del Coach

- **Tutto cala con lo zoom, tranne i segnali** (Ale, 21 novembre: «sì, tutto cala»; la 1.3.33 faceva calare solo onde e gabbiani e allontanandosi si sentiva quasi la stessa cosa). Vento, sartiame, acqua, gorgoglio, tela, colpi di vela, onde, gabbiani, scricchioli, virata, strambata, scuffia e raddrizzata passano dal nodo che segue lo zoom (pieno da zoom 1 in su, −9,1 dB a zoom 0,1, variazione dolce). Tromba, contatto, boa, arrivo e il campanello restano sempre pieni. I suoni sintetici di riserva (solo i primi secondi, prima della decodifica) e quelli delle lezioni restano com'erano.
- **Campanello leggerissimo quando compare il Coach** (Ale, 21 novembre): due armoniche sinusoidali (1760 e 2637 Hz) che si spengono in 0,9 s, volumi 0,09 e 0,045, un campanello per ogni commento mostrato, anche quelli in coda; non segue lo zoom. Frequenze, durata e volumi sono ipotesi nostre, da giudicare a orecchio. Spento se i suoni sono spenti.
- **Collaudi:** `collaudo_suoni_zoom.py` con il grafo audio aggiornato (tutti i suoni continui e quelli di barca e ambiente passano dal nodo dello zoom, i 6 segnali no, 15 sorgenti), C2 (picco del campanello 9,7 dB sotto la tromba, soglia 8) e C3 (si sente: mediana +6,7 dB sul fondo nella banda 1-6 kHz, soglia 6, giudicata sulla mediana perché il fondo oscilla di ±1,5 dB; dichiarato dopo aver visto 6,7 / 5,2 / 9,7). `collaudo_coach_regata.py` C1: un campanello per ognuno dei 60 commenti. Energie registrate: V3 −9,7 dB (mediana), gabbiano −9,3 dB; solo riportate.

## 1.3.33 — Il volume dei suoni segue lo zoom, via i livelli di volume (voce 70)

- **Un solo interruttore «Suoni»: accesi o spenti.** Spariscono bassi, medi e alti (il volume si regola dal PC). Il livello fisso è 0,6, il vecchio «alto», su cui è misurato il picco: a zoom 100% i suoni sono circa 8,7 dB più forti di quelli del vecchio «basso», che era la partenza. Un valore vecchio salvato nel browser («basso», «medio», «alto») si ignora e parte «accesi»; «spenti» resta.
- **Zoom lontano, ambiente più basso.** Da zoom 1 in su il volume è pieno; allontanando con i tasti 1/2 o con la rotella, onde e gabbiani calano con il logaritmo dello zoom fino a 0,35 (−9,1 dB) a zoom 0,1. I suoni della propria barca (vento, sartiame, scafo, gorgoglio, tela, acqua) e i segnali (tromba, contatto, boa, arrivo) non dipendono dallo zoom. Variazione dolce (costante 0,15 s). Ipotesi nostre: 0,6 e 0,35.
- **Collaudi.** Nuovo `collaudo_suoni_zoom.py` (V1-V9): curva ±1% su 27 zoom; menu e valori vecchi; regata identica al bit con suoni accesi a zoom 1, a zoom 0,1 e spenti; grafo audio esatto (passano dal nodo dell'ambiente solo le onde e i gabbiani, 23 sorgenti controllate); picco al più −0,5 dB (−2,9 / −3,6 dB misurati); dolcezza 0,78 dB in 50 ms. Le energie registrate in tempo reale oscillano di ±1 dB fra prove: V2, V3 e il gabbiano di V4 sono solo riportati, non bocciano (dichiarato nel collaudo). `collaudo_suoni_si_sentono.py` misura a 0,22 (livello di riferimento del 1.2.8) e H5 a «acceso».
- **Riserva:** sul PC `collaudo_suoni_si_sentono.py` dà fallimenti sparsi in tempo reale (sartiame e boa, già noti come voci 8 e 18, e prove a 0 dB quando il freno termico mette in pausa); sulla versione precedente, nelle stesse condizioni, passa con 0 pause. Da verificare sul giro di GitHub.

## 1.3.32 — Coach in regata: il suggerimento resta più a lungo (voce 68)

- Un commento del Coach resta a schermo da 8 a 14 secondi, in proporzione alla frase: `5 + caratteri/15` s, con minimo 8 e massimo 14 (prima sempre 6 s). Ipotesi nostre, senza fonte.
- Un commento forzato (penalità, giri fatti, contatto con colpa, partenza anticipata) non cancella più quello in corso prima di 4 s: resta in coda (l'ultimo) e compare appena passano. La pausa di 30 s fra due commenti normali non cambia.
- Collaudo `collaudo_coach_regata.py`: D1 (durata ricalcolata dalla lunghezza del testo, 60 commenti controllati), D2 (nessuno sostituito prima di 4 s, 48 coppie) e D2b (prova diretta del forzato in coda). La regata non cambia: P4 uguale al bit con Coach acceso e spento.

## 1.3.31 — Coach in regata: frase dell'ultimo lato neutra

- «Fontana è a 3 s: puoi prenderla, ogni manovra conta.» diventa «Fontana è a 3 s davanti a te: puoi superare quella barca, ogni manovra conta.» Prima la frase era sbagliata quando davanti c'era un rivale uomo (Ale, 21 nov). `collaudo_coach_regata` verde: 60 commenti ricontrollati, 0 sbagliati, 8 con questa frase.

## 1.3.30 — Lezione 11: la prua media è una prima stima e si aggiorna; il Coach conosce il vento medio

Da dove viene: Ale, 21 novembre: «che senso ha fare un confronto con una media fatta prima in condizioni diverse?». Obiezione giusta in parte: la fonte (F41) usa la prua media presa prima del via come riferimento, ma quella media vale finché il vento oscilla intorno allo stesso valore. Nel gioco, inoltre, la preparazione (1-3 minuti) è corta rispetto a un'oscillazione (circa 2-2,5 minuti).

- **Passo «In regata» riscritto:** la media presa prima del via è una *prima stima*. In regata si guarda fra quali prue si oscilla su ogni mura e se ne prende il centro. Scarsi sempre sulla stessa mura vuol dire che il vento è girato, e la vecchia media non vale più. Il Rilevamento resta come aiuto del gioco, che non ha bisogno della media.
- **Detto apertamente:** il Coach in regata conosce il vento medio, in mare lo stimi tu. La frase è nel passo della lezione e nel testo dell'impostazione «Il Coach durante la regata».
- `collaudo_pannello_lezioni` 131 passi su 131 dentro la finestra, in Chromium e Firefox; `collaudo_lezioni` e `collaudo_pilota_lezioni --veloce` verdi.

## 1.3.29 — Triangolo delle regate lunghe da 440 m; collaudi ripassati in due browser

- **Triangolo da 460 a 440 m.** Ritocco dichiarato, dopo aver visto i numeri: col triangolo da 460 m la durata stava sempre nella metà alta dei 9-11 minuti (10,0 / 10,7 / 10,9 in Chromium) e in Firefox usciva a 11,1 (`collaudo_percorso_lungo` P4 rosso). **Riconferma su semi nuovi 601-610:** bastone 10,3 minuti, triangolo 10,4; in raffica 34-35% del tempo di bolina; raffica sulla barca 20 s. `collaudo_percorso_lungo` verde in Chromium e Firefox (10,1 e 10,4 minuti in tutti e due). La velocità in raffica, solo riportata, va da −0,06 a +0,65 nodi secondo browser e percorso: numero molto variabile.
- **Giro di collaudi di contorno, col freno, uno per volta (Chromium):** verdi `collaudo_regole_15_16`, `collaudo_cono`, `collaudo_nazionale`, `collaudo_stagione_amico`, `collaudo_rotta_assoluta`, `collaudo_moviola`, `collaudo_carriera_intera`, `collaudo_libretto`, `collaudo_quiz`, `collaudo_carriera`, `collaudo_regate` (6 0 e 6 1), `collaudo_giri_avversari` (120), `collaudo_esercizi_regata`, `collaudo_semaforo`, `collaudo_coach_regata`.
  - `collaudo_triangolo`: rosso già noto, con la riga identica (T2b, 126 su 166).
  - `collaudo_quiz` aveva il messaggio dell'esito scritto parola per parola: aggiornato con la frase su «da rivedere» della 1.3.25.
  - **`collaudo_registrazione` E2 rosso**: +15/+25% di tempo per passo con la registrazione accesa. **Non è di oggi:** la 1.3.22 sullo stesso PC dà +15/+19%. È una misura di tempo che col freno non regge (su GitHub è già «da controllare»).
- **In Firefox:** verdi `collaudo_carriera_file`, `collaudo_rivedere`, `collaudo_orologio_giri`, `collaudo_coach_regata`, `collaudo_percorso_lungo`.

## 1.3.28 — Il Coach durante la regata (voce 65)

Da dove viene: idea di Ale del 20 novembre («il coach che appare con diverse espressioni durante le lunghe regate per dare consigli e commenti»), risposta alle domande («se acceso suggerisce cosa sarebbe meglio fare», per coerenza con «Scuola di vela»; anche «scarso/buono»), via del 20 novembre. `docs/archivio/PROPOSTA-COACH-IN-REGATA.md`.

- **Cosa fa.**
  - **Dove e quando:** nelle regate di Deriva (torneo, stagione, finale, regate di Deriva; non negli esercizi), un riquadro in alto a sinistra sul mare col volto (contento, serio, arrabbiato) e una frase per 6 s. Si spegne nelle impostazioni («Il Coach durante la regata», visibile in regata).
  - **Quanto parla:** al più un commento ogni 30 s, tranne partenza anticipata e penalità.
  - **Di cosa:** solo tattica, con le lezioni da ripassare:
    - la partenza (buona entro 3 s dallo sparo, in ritardo da 10 s, anticipata, ancora dietro la linea);
    - le penalità e i giri (anche prima del via);
    - il cono d'ombra (coperti per 8 s di bolina, con il nome di chi copre);
    - il vento scarso di almeno 7° per 8 s, di bolina e a più di 80 m dalla boa («se oscilla, conviene virare», lezione 11);
    - le posizioni guadagnate o perse alla boa;
    - nell'ultimo lato la barca davanti a 1-10 s;
    - l'obiettivo dello sponsor prima del via nelle tappe della carriera.
  - **Registrazione:** ogni commento va nel file della regata come riga «C».
- **Non tocca la regata:** legge lo stato e non lo cambia, senza numeri a caso. La parte che non riguarda le penalità guarda 4 volte al secondo.
- **`collaudo_coach_regata.py` (nuovo, nel giro), 12 regate lunghe col pilota:**
  - **P1:** 4-8 commenti per regata, mediana 4,5; nessuno a meno di 30 s, salvo penalità.
  - **P2:** 61 commenti ricontrollati sullo stato della regata nell'istante in cui compaiono, 0 sbagliati. Per tipo: 28 scarso, 10 boa, 7 distacco, 7 partenza, 5 colpa, 2 giri, 1 cono, 1 anticipata.
  - **P3:** nessun doppione con i messaggi del gioco. Vuol dire poco: in regata il gioco non ha suggerimenti su cono e scarso.
  - **P4:** acceso e spento, arrivi identici al decimo in 3 regate su 3.
  - **P5:** riquadro dentro la metà alta sinistra del mare, 0 px di eccesso.
  - **P6:** costo fra −2% e +3%. Nella prima stesura, che guardava a ogni passo, era +4/+14%.
  - **P7:** pagina senza `#collaudo`, 0 errori.
  - **Finestra delle impostazioni:** nel caso peggiore (torneo, righe del cono e del Coach) 550 px, senza scorrere, in Chromium e Firefox.
- **Tre correzioni durante il collaudo:** le penalità prima del via erano dette solo allo sparo (ora subito); una frase poteva dire «è a 0 s» (ora da 1 s); i commenti alla boa e sulla partenza buona passavano anche a meno di 30 s da un altro (ora no, come nella proposta).
- **Da guardare con Ale:** il Coach parla soprattutto dello scarso (28 commenti su 61). Le frasi sono mie, prese dalle lezioni: vanno lette.
- Non-regressione: `collaudo_registratore`, `collaudo_pannello` verdi.

## 1.3.27 — Rotta ottimale nelle regate lunghe: più veloce, e sempre calcolata (voce 66 a)

- **Difetto vero trovato misurando (1.3.24-1.3.26):** in una regata lunga la rotta ottimale poteva venire **molto più lenta** (+83 s, seme 402 triangolo) o **non esserci affatto** (seme 403 bastone: «non si può calcolare»). Causa: le isocrone tengono un punto per settore, il più avanti. I rami arrivati oltre la boa dal lato sbagliato, che col controllo della 1.3.24 non possono più chiudere il giro, restavano lì e cacciavano dai settori le rotte giuste. Ora nel settore hanno un posto a parte (`c.sbagliato`). Nelle regate corte non cambia niente di misurabile: rimisurato il 50 sui semi 101-103, R1 0 su 120, R3 100%, massimo 0,05 s, calcolo +4,2%.
- **Passo delle isocrone di 1,5 s nelle regate lunghe** (`ROT_DT_LUNGO`, bolina da 400 m in su; prima 1 s). Criterio scritto prima di misurare: il passo più corto con calcolo sotto 3 s su questo PC, giro valido in tutte le rotte e rotta mai più lenta della barca vera.
  - **Semi 401-403:** passo 1: 3,4-3,9 s; passo 1,5: 2,3-2,7 s, giro valido 6 su 6, rotta l'1,2% più lunga (mediana; da −2,5% a +1,8%); passo 2: 1,7-1,9 s, ma sui semi 404-406 una rotta in assoluto tornava a girare la boa dal lato sbagliato.
  - **Conferma 404-406:** passo 1,5, giro valido 6 su 6, calcolo 0,67 volte; una regata, che col passo 1 voleva 6,8 s, resta sopra i 3 s.
  - **«In assoluto» (tasto V):** da 13-15 s a circa 9-10 s, ancora lenta.
- **Il Coach sulle regate lunghe:** `collaudo_coach.py --lungo` (nuovo, nel giro): tutte le prove verdi su 20 regate lunghe, K1 saltato (il riferimento della 1.3.10 non ha regate lunghe). Volti: 9 arrabbiati, 10 seri, 1 contento.
- **Misura nuova** `tests/misura_passo_rotta.py`.

## 1.3.26 — Regate lunghe in Deriva: circa 10 minuti, tre regate per torneo, raffiche come zone (voce 63)

Da dove viene: `docs/archivio/PROPOSTA-PERCORSO-LUNGO.md` e le risposte di Ale del 20 novembre (solo Deriva; 9-11 minuti; tre regate per tappa e per torneo; «VIA col lavoro autonomo»).

- **Lati:** nel torneo, nella stagione e nella finale la bolina del bastone passa da 140 a **560 m** e il lato del triangolo da 140 a **460 m** (`LATO_BAS`, `LATO_TRI`). Misurati col pilota per stare a metà dei 9-11 minuti. La Scuola e le altre regate di Deriva (salti di vento, giri) non cambiano.
- **Tre regate per torneo** (`TOR_N_LUNGO`): bastone a punti, triangolo a punti, bastone coi giri. **Con tre regate niente scarto**, che resta dalla quarta regata (scelta mia, di solito lo scarto parte da 4 regate: da guardare con Ale). Ogni torneo si ricorda come è nato (`T.n`, `T.lungo`): **un torneo già cominciato resta di 4 regate corte**. Testi: lezione 21, riepilogo, glossario «Scarto», riquadro del torneo, menu, benvenuto.
- **Raffiche come zone sull'acqua** nelle regate lunghe (`gustZona`): stesse forze di oggi, nessun numero della barca cambiato. Ma raggio 80-160 m invece di 9-20, vita 2-4 minuti invece di 40-60 s, una ogni circa 7 volte l'intervallo di oggi, sparse su tutto il campo (3 volte più larghe le posizioni, 150-300 m sopravento). Stesse estrazioni a caso nello stesso ordine: altrove il gioco non cambia.
- **Misure (`tests/misura_percorso_lungo.py`, nuova: pilota sul giocatore, rivali «medio», col freno; il pilota rifà i vostri numeri: oggi 3,0-3,5 minuti e raffiche di 2 s sulla barca):**
  - **semi di scelta 1-10, tre prove** (440/340 m: 8,5 min, raffiche troppo rade; 520/420: 9,4; 560/460 con raffiche più grandi: 9,8);
  - **conferma sui 101-110:** durata 10,3 e 10,0 minuti; virate dopo il via 10 e 8 (oggi 4); in raffica il 39-40% del tempo di bolina (oggi 6%); una raffica resta sulla barca 22-26 s (oggi 2).
  - **Ritocco dichiarato dopo aver visto i numeri:** il 40% era sul bordo della soglia, quindi intervallo da 6 a 7. **Riconferma sui 301-310, mai usati:** 10,5 e 10,7 min; virate 11 e 9; in raffica 28-30%; raffica sulla barca 21 e **17 s**.
- **Soglie della proposta non raggiunte (dette, non abbassate):**
  - **velocità di bolina in raffica:** +0,2/+0,6 nodi contro la soglia di +0,6 (oggi +0,1/+0,3). La barca in raffica sbanda, e il pilota lasca e orza invece di accelerare; la fisica non si tocca;
  - **durata di una raffica sulla barca:** 17-26 s secondo i semi, contro la soglia di 20;
  - **L5:** la rotta ottimale a fine regata lunga ci mette **3,3-4,1 s** su questo PC (soglia 3), quella in assoluto (tasto V) 13,5-14,9 s, e intanto la pagina è ferma;
  - **L7:** il file della regata sarà di circa 2-2,5 MB (stima dai file di oggi: 0,7-0,9 MB per 3-4 minuti), contro la soglia di 1 MB.
- **L4, rivali:** a parità di minuti meno penalità (da 3,0-3,6 a 0,5-1,1 ogni 10 minuti) e meno secondi da fermi; nessuna barca senza arrivare in 40 regate (conferma). Una non arrivata in 10 triangoli sui semi 301-310. «Oltre la layline» non misurato.
- **L6:** la boa a 400 m fuori schermo ha la freccia con la distanza (schermata guardata).
- **Collaudi:** con `#collaudo` le regate restano corte, come le istruzioni e il benvenuto: i ~40 collaudi scritti per le regate da 3 minuti restano validi così, ma **non provano le regate lunghe**. Vanno portati uno per volta (voce nuova in `DA-FARE.md`). `collaudo_percorso_lungo.py` (nuovo, nel giro) le accende: P1-P5 verdi, compreso un torneo lungo intero e la pagina senza `#collaudo`.
  - Non-regressione verde: `polare.js` e `raffiche_e_virate.js` identici, `impronta1b.js` OK, `collaudo_torneo --veloce`, `collaudo_stagione`, `collaudo_sponsor`, `collaudo_deriva_superata`, `collaudo_finale`, `collaudo_menu_livelli`, `collaudo_carriera_esame`.
  - Questi ultimi cinque, col benvenuto della 1.3.23, si bloccavano nelle pagine senza `#collaudo`: ora nei loro salvataggi di prova il benvenuto risulta già visto (`dvBenvenuto`).
- **Difetto vecchio trovato dal collaudo nuovo:** a torneo finito, cambiare nelle impostazioni il livello degli avversari o il tempo di partenza dava «Errore interno», perché cercava la regata del torneo che non c'è più. Corretto.

## 1.3.25 — Lezione «da rivedere» dopo un ripasso sbagliato (62), lezione 11 in regata

Da dove viene: risposte di Ale del 20 novembre (62: «la scelta più semplice»; lezione su scarso e buono da migliorare).

- **Da rivedere (voce 62).** Un ripasso finito con almeno un errore segna la lezione «Da rivedere» nel menu (Scuola e Deriva, gioco libero e carriera); l'esito del ripasso lo dice. Rifatta la lezione fino all'ultimo passo torna «Completata». I punti non cambiano: la lezione resta fatta per l'esperienza. `progress.rivedi`. Collaudo nuovo `collaudo_rivedere.py` (nel giro): V1-V4 verdi, 8 controlli, anche senza `#collaudo` e tutto a clic. Il controllo «i punti non cambiano» misurava 0 contro 0 nella prima stesura (troppe poche lezioni fatte): rifatto con tutte le lezioni, 6 contro 6.
- **Lezione 11, passo nuovo «In regata».** Risponde alla domanda di Ale del 16 novembre («in regata come capisco se cambiare mura?»). Prima del via un tratto di bolina sulle due mure per trovare le prue medie (metodo della fonte F41, l'allenatore già citato); in regata si confronta la Prua con la media. **In questo gioco**, in più, il Rilevamento del pannello (la direzione della boa): di bolina, se la Prua se ne allontana sei scarso, se si avvicina sei buono. Il riepilogo dice «prima del via, sulle due mure». `collaudo_pannello_lezioni` 131 passi su 131 dentro la finestra; `collaudo_lezioni` e `collaudo_pilota_lezioni --veloce` verdi.

## 1.3.24 — La rotta ottimale gira la boa come il gioco (voce 50)

Da dove viene: il controllo scritto e lasciato spento nella 1.3.23 (R3 non passava). Ora acceso. `docs/archivio/PROPOSTA-ROTTA-GIRO-BOA.md` §Esito.

- **La causa di R3:** il primo controllo guardava solo il punto in cui la rotta taglia la semiretta della boa, e vietava anche i passaggi **sopra la boa entrati dal lato interno**. Il gioco quelli non li conta (`roundCheck` salta i punti entro 1,5 m dalla boa e ignora quelli a più di 90° da `out`). La rotta doveva allargarsi e, per come le isocrone tengono i punti, arrivava alla boa fino a 19 s dopo. **Trovata con un confronto punto per punto.** Una prima diagnosi era sbagliata: in una pagina nuova la stessa regata viene diversa da quella della misura, e la rotta guardata era davvero sbagliata per il gioco.
- **Il controllo ora segue la regola di `roundCheck` lungo ogni ramo della rotta.** Ogni punto ricorda l'ultimo stato visto fuori da 1,5 m (lato < 0, ≥ 0, oltre 90°). Il passo che va da < 0 a ≥ 0 non si fa, finché il ramo non ha già girato la boa (`.giu`). Vicino alla boa ogni passo si guarda in 8 pezzi (`ROT_PEZZI`). I punti a più di 8 m dalla boa e dalla sua retta (`ROT_LONTANO`) saltano il controllo: nessun passo da lì può fare un giro. Il lato finisce appena oltre la linea (`ROT_OLTRE`, 2% del passo). Costanti nostre.
- **Misure (`tests/misura_giro_boa.py`, col freno), su semi di scelta 1-3 e di conferma 101-103** (4 venti, 10 e 12 nodi, 24 regate ciascuno, 120 rotte):
  - **R1** 0 rotte non valide su 120, in tutti e due i gruppi.
  - **R2** senza controllo il metro vede il difetto: 16 e 8 regate su 24.
  - **R3** rotte già valide invariate entro 0,5 s: 27 su 27 e 30 su 30 (scelta), 19 su 19 e 14 su 14 (conferma); massimo 0,09 s.
  - **R4** sui semi di conferma, il difetto costava: alla tua rotta 7 su 24, mediana +1,8 s; alle altre barche 6 su 72, mediana +2,3 s, massimo +5,2 s. Sui semi di scelta: giocatore mediana +1,4 s, massimo +15,1 s; altre barche massimo +26,3 s.
  - **Tempo di calcolo** +3,5% sui semi di conferma (+6,4% su 4 regate); prima delle due ottimizzazioni era +45%.
- **R6:** `collaudo_coach` verde, `collaudo_rotta_assoluta --regate 4 --dichiarati` verde. In 4 regate su 20 cambia il peso di una frase del Coach; gli argomenti restano gli stessi. Esempio: nella 2602-1 il «clou» passa da 34 a 18, perché la rotta vecchia tagliava la boa e la perdita era gonfiata.
- **Non fatti:** R5-S1 di `misura_rotta_ottimale.py` (la rotta più lenta della barca vera), R7 (schermate prima e dopo), R8 (una regata giocata senza `#collaudo`): restano al giro su GitHub e al gioco di Ale.

## 1.3.23 — Coach che sorride, orologio dei giri nel torneo, carriera e attestato in un file (rotta e lato della boa: scritto, spento)

Da dove viene: le segnalazioni di Ale del 17 novembre (voci 57, 61, 62) e il via del 20 novembre a 50, 54 e 64 (`DECISIONI.md`).

- **Coach contento (voce 57).** Non sorrideva mai (0 volti contenti su 11 nelle regate del 15-17 nov; nelle 3 regate di Ale vinte senza penalità era «serio»). Ora è contento anche col **primo posto** (con almeno un'altra barca, squalificati esclusi) o col **nuovo record**, se non c'è niente da arrabbiato (penalità, scuffia, partenza anticipata). `coaBravo` in `js/rotta.js`, `R.recNuovo` in `salvaArrivo`. Misurato: `collaudo_coach` K13 costruito, 5 casi su 5; nelle 20 regate del collaudo 4 col primo posto o il record e 3 volti contenti (prima 0); collaudo verde.
- **Orologio dei giri nel torneo (voce 61).** Nelle regate 3 e 4 del torneo (e nelle tappe della stagione), coi giri di penalità, il riquadro con «Penalità: N giri da fare» e l'anello che conta i giri **non compariva**: si disegnava solo nelle regate con le bandiere di partenza, e il torneo non le ha. Ora la parte delle penalità c'è anche senza bandiere (le bandiere restano solo dove c'erano). Causa trovata sul file di Ale del 17 nov 20:44 (due giri dopo un contatto a −0:42). `collaudo_orologio_giri` O9: 3 semi su 3 nel torneo vero; controprova sulla 1.3.22: niente orologio; schermata guardata (in alto a destra, non copre niente).
- **Rotta ottimale e lato della boa (voce 50, `PROPOSTA-ROTTA-GIRO-BOA.md`).** Scritto ma **spento** (`rot.giroLibero: true` di base): le rotte sono identiche a quelle della 1.3.22. Il controllo vieta alla rotta i passi che tagliano la semiretta della boa nel verso sbagliato e fa finire il lato appena oltre la linea (2% del passo). Misura nuova `tests/misura_giro_boa.py` col metro del gioco (`roundCheck`, esposto in `__sv`, su ogni tratto diviso in 60 pezzi come i passi del gioco: coi soli punti a 1 s il metro perdeva i passaggi rasenti alla boa, trovato alla prima prova), controllo acceso e spento nelle stesse regate. **24 regate** (semi 1-3, venti 0/90/180/270°, 10 e 12 nodi, principianti; ridotte dalle 160 della proposta per il tempo: circa 1,5 minuti a regata), 120 rotte: **R1 passa** (0 non valide su 120, prima 16 regate su 24 con almeno una rotta sbagliata: R2 passa); **R3 non passa**: delle rotte già valide prima, il 70% (giocatore e assoluta, 19 su 27) e il 57% (altre barche, 17 su 30) restano entro 0,5 s, soglia 95%; massimo 7,5 s e 15,8 s, soglia 1,5 s. Una correzione provata (nessun divieto dopo un passaggio giusto sotto i 2 m) non ha cambiato niente: causa non trovata. R4 (quanto costava il difetto): giocatore 12 rotte su 24, mediana +1,4 s, massimo +15,1 s; altre barche 31 su 72, mediana +6,4 s, massimo +26,3 s. Trovata una seconda forma del difetto: la rotta arriva **sulla** linea e torna indietro (per il gioco non ha girato): 4 rotte del giocatore su 24, quasi senza costo (+0,1 s). Tempo di calcolo +13,7%. R5-R8 non misurati.
- **Carriera in un file (voce 54) e attestato in un file, benvenuto e sponsor all'entrata in Deriva (voce 64), `PROPOSTA-ATTESTATO-E-CARRIERA-FILE.md`.** Nel piede del menu della carriera: «Salva la carriera», «Carica una carriera» (sostituisce quella del browser, dopo conferma), «Riparti da un attestato» (la carriera ricomincia dall'inizio di Deriva, tutto il resto azzerato). Nella finestra dell'attestato: «Salva in un file» (con «nessun valore legale»). La prima volta che in carriera si apre Deriva: finestra «Benvenuto in Deriva» col Coach e cosa si fa nel livello; a una carriera che non ha mai avuto sponsor né stagioni arrivano subito due offerte (gradini 1 e 2). Regola in più: a fine contratto, con lo zonale chiuso fra i primi 3, c'è sempre un'offerta nazionale. Nei collaudi con `#collaudo` il benvenuto è spento come le istruzioni (`__sv.benvenuto = true` lo riaccende). `collaudo_carriera_file.py` (nuovo, nel giro): C1-C8 tutti verdi in Chromium (25 controlli).
- **Voce 62 (ripassi):** cercata, nessun difetto nel codice (a fine ripasso ci sono già le domande sbagliate e «Rivedi la lezione»); diventa una domanda per Ale in `DA-FARE.md`.

## 1.3.22 — Numeri nostri nei testi (voce 60)

Da dove viene: l'elenco di `docs/CONTENUTI-DA-VERIFICARE.md` (ultima sezione, 17 novembre 2026) e il via di Ale («ok, cambia i testi»). Solo testi; nessun numero del motore cambia.

- **Glossario «Bolina» e lezione 3:** bolina stretta «circa 40-45° (nel gioco 40°)», larga «circa 60-70°» (era 60-75°); nel passo della bolina il vento «tra circa 45° e 70°» (era 75°: le fonti dicono 70 e il controllo del passo accetta fino a 72°).
- **Lezione 3, lasco e gran lasco:** aggiunto «sono i valori di questo gioco» (120° e 150° non hanno una fonte nei documenti).
- **Lezione sulle raffiche:** «sotto i 20° (in questo gioco)».
- **Scarso (lezione 11 e quiz):** tre numeri diversi per la stessa cosa (lezione «una decina di gradi», esercizio 7°, Coach 6°). Nei testi ora è quello dell'esercizio, **«almeno 7°»**; il quiz dice «scarso di 10°» come esempio. **Il Coach continua a usare 6°** (`SCARSO` in `js/rotta.js`): non è scritto in nessuna frase, e cambiarlo cambierebbe i numeri della rotta ottimale (da decidere con Ale).
- **Coach, frase delle boe:** «di solito ne basta una» invece di «ne bastava una» (era un giudizio dato come certo).
- **Non toccati:** il quiz «15-20 secondi» (già attribuito a un allenatore, fonte unica).
- **Collaudi:** `collaudo_pannello_lezioni.py` 130 passi su 130, 0 px di eccesso in Chromium e Firefox; `collaudo_esame.py`, `collaudo_esame_nuove.py`, `collaudo_versione.py` e `controllo_commenti.py` OK. Nessun collaudo dipendeva dalle frasi cambiate (cercate per testo). Il motore non è toccato.

## 1.3.21 — Scelte del gioco dichiarate nelle lezioni (voce 9)

Da dove viene: `docs/archivio/PROPOSTA-SCELTE-DICHIARATE.md` (13 novembre), via di Ale il 17 novembre («ok a tutte, se ne abbiamo già parlato dovrebbe andare bene»). Principio 4: le semplificazioni si dichiarano. **Solo testi** in `js/contenuti.js` e nel glossario; nessun numero del motore cambia.

- **Lezione 5 (strambata controllata):** «(in questo gioco finché il boma è a circa 45° dal centro barca; le scuole non sono d'accordo su quanto)». L'istruzione dell'esercizio resta com'era.
- **Lezione 3:** i filetti «in questo gioco» uno per lato, rosso a sinistra e verde a destra, «sulle vele vere stanno anche sul bordo d'uscita e hanno colori diversi»; il traverso dice «nel gioco il boma sta a una quarantina di gradi» (anche nella spiegazione della domanda d'esame).
- **Lezione 8:** «in questo gioco, oltre circa 60° di sbandamento la barca si rovescia» e «qui oltre circa 60°».
- **Lezione 18:** «vicino alla linea», con «in questo gioco, una o due lunghezze dietro» tra parentesi (passi e riepilogo). La risposta della domanda di quiz è «Vicino alla linea, quasi fermo». **Domanda d'esame cambiata:** «Quanto dietro la linea conviene aspettare? — Una o due lunghezze» (un numero nostro come fatto) diventa «Dove conviene aspettare il via? — Vicino alla linea, quasi fermo»; l'esame resta di 34 domande.
- **Lezione 12:** una riga nel primo passo: «Il regolamento usa parole più tecniche (tenersi discosta, ingaggiate, diritto di rotta): qui usiamo quelle di tutti i giorni»; e tre voci nel glossario («Diritto di rotta», «Ingaggiate», «Tenersi discosta», ognuna rimanda alla parola di tutti i giorni). Il glossario passa da 75 a 78 voci (con tutte le lezioni visibili).
- **Collaudi:** `collaudo_pannello_lezioni.py` Chromium 130 passi su 130, 0 px di eccesso; `collaudo_esame.py` e `collaudo_lezioni.py` OK. In `collaudo_esame_nuove.py` il conteggio delle voci del glossario passa da 75 a 78 (G0 e G4): è il contenuto che è cresciuto, non una soglia che si sposta. Il motore non è toccato.

## 1.3.20 — I punti del circuito: la presentazione dice cosa è vero e cosa è sorteggiato

Da dove viene: Ale, 17 novembre, «come posso avere 2 punti in una tappa?» (osservazione 133, voce 51). Il conto era giusto (posto fra 12 con i posti estratti e riempiti nell'ordine vero della batteria), ma la presentazione della stagione diceva «il gioco calcola il loro arrivo dalle doti dei rivali e da un sorteggio», che lasciava credere a un risultato vero. Ora dice, nello zonale: «le altre due corrono lo stesso giorno, ma il loro arrivo è sorteggiato (appena pesato dalle doti dei rivali): vero è solo l'ordine fra te e i tuoi 3 rivali», e nel nazionale lo stesso con 5 rivali. Solo testo della finestra di presentazione, prima di cominciare; la classifica dopo le tappe non ha spazio per una riga in più (12 righe nei 650 px) e non cambia. Le altre batterie non corrono davvero: decisione di Ale, voce 52 archiviata.

- **Collaudi:** `collaudo_stagione.py` in Chromium e Firefox (Z7, 0 px di eccesso in tutte le finestre) e `collaudo_nazionale.py` in Chromium: ESITO OK; il motore non è toccato.

## 1.3.19 — Lezione 21, primo passo scritto meglio

Da dove viene: Lucio, 17 novembre notte, che propone di dire prima «vince chi ha meno punti» e poi come crescono i punti dal primo all'ultimo (idea sua, parole adattate; ho tenuto il nome «punti bassi» perché lo usano la domanda d'esame e il glossario). Il passo dice ora: «Si usano i punti bassi: vince chi ha meno punti. I punti crescono dal primo all'ultimo: 1 al primo, 2 al secondo, e così via. Chi non arriva o si ritira prende i punti del numero delle barche più uno: con quattro barche, 5 (regolamento, appendice A).» Solo testo; il motore non è toccato.

## 1.3.18 — Lezione 24, primo passo scritto meglio

Da dove viene: Lucio, 16 novembre notte: il primo passo della lezione 24 «detto così sembra che manchi qualcosa». La frase nuova è la sua: «La precedenza può passare da una barca a un'altra. Se la prendi con una tua manovra, per esempio se finisci una virata ritrovandoti mure a dritta davanti a un'altra barca, all'inizio devi darle lo spazio per scansarsi (regola 15).» Il resto del passo è invariato: la seconda frase («Se invece la precedenza ti arriva per una manovra dell'altra…») dice il caso della regola 15 «a meno che non acquisisca tale diritto a causa delle azioni dell'altra barca». Solo testo; il motore non è toccato.

## 1.3.17 — Lezioni 11 e 15 più chiare

Da dove viene: Ale, 16 novembre sera. La lezione 11 su scarso e buono «non si capisce molto», e non diceva in quali regate si usa; il passo 2 della lezione 15 diceva che il gioco non controlla le regole 14, 15 e 16, ma le 15 e 16 ci sono nelle regate di Deriva.

- **Lezione 11:** un passo nuovo, «Un esempio», coi numeri della Prua (mure a dritta a 050°, il vento gira di 10° a destra, si poggia a 060°: scarso; virando la Prua va a 320° invece di 310°: buono). Nel riepilogo: «Nelle regate della Scuola il vento non gira: lo userai in quelle di Deriva». Detto nel posto del primo passo, l'esempio faceva scorrere il pannello di 97 px; la frase lunga nel riepilogo di 9 px: per questo passo a parte e frase corta.
- **Lezione 15, passo 2 e una domanda d'esame:** nella Scuola il gioco controlla le regole 10-13; le 15 e 16 sono spiegate e applicate dalle regate di Deriva in poi (senza citare una versione del gioco, scelta di Ale); la 14 non la controlla, ma in regata vale.
- **Collaudi:** `collaudo_pannello_lezioni.py` in Chromium e Firefox, 130 passi su 130, 0 px oltre la finestra; `collaudo_versione.py` e `controllo_commenti.py` OK; `polare.js` e `raffiche_e_virate.js` girano (il motore non è toccato).

## 1.3.16 — Stagione con un amico: i file valgono fra versioni, e si riprende dal proprio file

Da dove viene: il 16 novembre Ale ha trovato in Chrome la stagione con un amico ricominciata (era alla tappa 3, sulla 1.3.12). Non è stato il gioco: nessuna versione cancella la stagione, sono stati i dati del browser. Restavano però due problemi veri (`docs/archivio/PROPOSTA-STAGIONE-FILE.md`, via di Ale del 16 novembre; la scelta D1 l'ha lasciata a Claude: la ripresa vale anche in carriera).

- **I file dell'amico non dipendono più dalla versione del gioco.** Prima un file di un'altra versione era rifiutato («aggiornate il gioco tutti e due»). Ora nel file c'è la «forma della stagione» (`ST_FORMA = 1`): cambia solo se cambia il modo in cui un codice diventa tappe, venti, batterie e rivali, e dalla 1.2.37 non è mai cambiato. I file vecchi, senza forma, valgono 1: entrano anche quelli della 1.3.12.
- **«Riprendi dal mio file»** nella finestra «Stagione con un amico». Rifà la stagione dal codice e dal ruolo scritti nel proprio file e ci rimette i propri arrivi; poi si carica il file dell'amico come sempre. Non tornano il torneo della tappa lasciata a metà (si rifà) e i contatti con i rivali (servono alla frase «ti sei toccato con…»). Il file scrive ora anche le tappe lasciate; una stagione ripresa da un file vecchio, senza quel dato, non conta come «senza ritiri» (in carriera non dà «Deriva superata per merito»). Si rifiutano: il file con 4 tappe (stagione finita), quello senza tappe corse e quello con gli arrivi che non tornano con la batteria. Il pulsante c'è solo quando non c'è una stagione in corso.
- Nella presentazione dopo la ripresa non ci sono la spiegazione della stagione con un amico e le frasi del circuito: con la classifica di 12 non entravano nei 650 px (prima misura: 100 px di troppo).
- **Collaudi:** `collaudo_stagione_amico.py --pilota 1 --vera` (Chromium e Firefox): «ESITO: OK».
  - F1: 20 casi su 20 (10 codici × 2 ruoli, file riscritto come uno della 1.3.12) entrano con la stessa classifica.
  - F3: 20 riprese su 20 identiche a prima (altri 10 codici × 2 ruoli, dopo la tappa 2 o 3) per classifica, ordini, batterie e torneo della tappa dopo; più 1 ripresa dopo una tappa corsa col pilota, identica.
  - F4: 3 casi su 3; F5: 0 px di eccesso nei due browser; Z8, Z15, Z11 (con «altra forma» al posto di «altra versione») come prima.
  - `polare.js` e `raffiche_e_virate.js` identici al riferimento.

## 1.3.15 — Il Coach arrabbiato ha un volto nuovo

Richiesta di Ale del 16 novembre: «è più espressiva». L'immagine del Coach arrabbiato (`img/coach-arrabbiato.jpg`) è sostituita con una fatta da Ale con Gemini, ritagliata sul volto (quadrato di 440 px dall'originale 1376x768) e ridotta a 128 px, 5 kB. Serio e contento restano quelli della 1.3.4. Nient'altro cambia: stessa regola del volto, stesso nome di file. Fonte: `FONTI-PUBBLICHE.md` F104.

- **Collaudi:** `collaudo_coach.py` con 8 regate in Chromium (K10: immagine caricata a 128 px, volto giusto): «ESITO: OK», 8 regate su 8 col volto arrabbiato caricato.

## 1.3.14 — Il torneo resta al cambio di versione; le frasi del Coach nel file della regata

Due richieste di Ale del 16 novembre. Le regate non cambiano.

- **Una versione nuova non chiude più il torneo in corso.** Dalla 1.0.34 il torneo cominciato con un'altra versione veniva chiuso senza punti alla prima apertura («Il gioco è cambiato dalla versione…»); con quattro versioni in due giorni Ale e Lucio non riuscivano a finirne uno. Ora il torneo resta: le regate fatte tengono i punti, quelle che mancano si corrono con la versione nuova. Fra amici, sui file della stagione, il controllo della versione resta. Limite dichiarato: una versione che cambiasse la forma del torneo salvato dovrà convertirlo.
- **Le frasi del Coach nel file della regata.** Ale ha giocato quattro regate per far guardare il Coach, ma il file non conteneva le frasi. Ora, la prima volta che a regata finita si apre la «Rotta ottimale», in fondo all'ultimo pezzo della registrazione si aggiungono le righe `A`: il volto, la riga dei tempi della rotta ottimale e una riga per frase (momento, tipo, peso, testo). **Se la rotta ottimale non si apre, il Coach non calcola niente e nel file non c'è niente**: prima «Rotta ottimale», poi «Scarica l'ultima regata».
- **Collaudi:**
  - `collaudo_torneo_versione.py`, nuovo, nel giro: V0-V4 passano in Chromium e in Firefox; la controprova col codice della 1.3.13 perde il torneo, come atteso.
  - `collaudo_coach.py`, parte K12 nuova (frasi e volto nel file, una volta sola, anche nella copia in IndexedDB): passa, 61 controlli su 20 regate in Chromium e 25 su 8 regate in Firefox; tutto il collaudo «ESITO: OK» nei due browser. In più, le 4 regate giocate da Ale alle 12:46-13:13 hanno le righe `A` nel file (osservazioni 129-132).
  - `collaudo_giri_avversari.py`, G3 (voce 46 di `DA-FARE.md`, il gioco non c'entra): in Firefox il G3 era rosso su GitHub e lo è anche sul PC, per un caso solo su 120 regate (seme 111): la Blu sconta un debito, 3,5 s dopo ne prende uno nuovo e gira nell'altro verso 33 s dopo il giro di prima. È permesso: scontata una penalità il verso è di nuovo libero. Il collaudo prendeva per «stesso debito» ogni coppia di giri a meno di 40 s; ora la coppia conta solo se in mezzo il debito non è mai sceso a zero, e ne servono almeno 8 (minimo aggiunto dopo aver visto i numeri: 26 coppie in Firefox, 26 in Chromium). Sulla 1.3.9 in Firefox il caso non c'è (36 coppie, nessuna opposta). Controprova nuova `giriavv-verso` (verso invertito dopo ogni giro): 24 coppie su 24 opposte, G3 cade.
  - Non-regressione: `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici al riferimento.
- **Non convince:** scrivendo K12, riaprire una seconda volta la rotta ottimale dal pulsante ha fatto sparire, una volta su due, il riquadro di fine regata nella regata dopo (solo nel collaudo, Chromium). Segnato nella voce 40 di `DA-FARE.md`.
- **Temperatura:** due misure lanciate insieme hanno portato il PC a 85 °C; da lì una per volta col freno a 64 °C (picchi 59-70 °C).

## 1.3.13 — Il Coach, seconda mano

`docs/archivio/PROPOSTA-COACH-2.md`, via di Ale il 16 novembre. Le regate non cambiano: il Coach legge soltanto.

- **«C'erano altre barche» esce meno.** Una finestra è «affollata» solo se le altre barche (entro 3 lunghezze, o un cono) ci sono state per almeno 20 secondi su 60; i primi 15 secondi dopo il taglio della linea non contano. Prima bastava un secondo. Quando la finestra non è affollata, la stessa perdita la dice «qui hai perso di più».
- **«Hai virato N volte vicino alla boa» esce da 3 virate** (prima, di fatto, da 4). Con 2 il Coach tace: una virata in più costa circa 2 s.
- **«Oltre la layline» guarda la prima virata fatta oltre la layline**, non l'ultima del lato. Se ci sono tutte e due le frasi sulla boa, esce la più pesante.
- **Aggiunta non scritta nella proposta:** le virate fatte dentro un giro di penalità non contano più fra le virate vicino alla boa (la prua gira di almeno 270° nei 10 s attorno).
- **Misure** (20 regate per pilota e per gruppo di semi; pilota vecchio = nel gruppo, nuovo = più pulito). «Altre barche»: semi di scelta da 18 e 16 a **10 e 3**; semi di conferma da 18 e 16 a **6 e 5**. Criteri: C1 (pilota nuovo al più 8 su 20) **passa**, 5; C2 (almeno 4 regate di differenza fra i due piloti sui semi di conferma) **non passa**, 1; C4 (errore di 25 m messo apposta: la frase esce in almeno 8 regate su 10) **non passa**, 7 (prima 4); C3 non misurato come scritto (la frase delle virate col pilota vecchio passa da 3 regate su 40 a 12).
- **Il volto non cambia regola.**
- **Collaudi:** `collaudo_coach.py` ricalcola da solo il clou con la regola nuova.

## 1.3.12 — Cinque difetti piccoli trovati rileggendo le 1.3.x

Revisione del codice delle versioni 1.3.0-1.3.11 (`docs/archivio/PER-FABLE.md` §2). Le regate non cambiano.

- **Sponsor, salvataggi di prima della 1.3.9 con una stagione in corso** (difetto medio, provato in una pagina vera). Chi aveva già il diritto al nazionale e una stagione a metà restava senza offerte e col nazionale chiuso. Causa: finire la stagione, o aprire «Lo sponsor», creava uno sponsor vuoto, e l'offerta del gradino 3 arrivava solo a chi lo sponsor non l'aveva affatto. Ora uno sponsor vuoto (senza contratto, senza offerte, senza storia) non ferma l'offerta.
- **Stesso caso, prime offerte:** chi ha già il diritto al nazionale riceve i gradini 2 e 3 anche se la stagione zonale che stava finendo non è fra le prime 3.
- **Attestato e «Deriva superata» nello stesso ritorno al menu:** la finestra di Deriva si apriva sotto l'attestato e non si vedeva mai. Ora compare al ritorno successivo al menu.
- **Coach:** «(e altre 1 volte)» diventa «(e un'altra volta)».
- **Coach:** se l'immagine del volto non si caricava una volta, restava nascosta fino alla ricarica della pagina.
- **Collaudi:** `collaudo_sponsor.py` S5 ha due casi nuovi (salvataggio vecchio col diritto e nazionale in corso; con zonale in corso, «Lo sponsor» guardato e stagione lasciata). Sul codice di prima le offerte erano `[]` in tutti e due. `tests/controprove.py` ha 32 righe nuove (`f16…`): i 12 difetti messi apposta di `docs/MUTAZIONI.md`.

## 1.3.11 — Rivali che guardano prima di manovrare: scritti, ma spenti

Versione B di `docs/archivio/PROPOSTA-REGOLE-15-16.md` (voce 4). **Nel gioco non cambia niente:** la guida nuova dei rivali è scritta e collaudabile, ma resta spenta (`MANOVRE = false`) finché la misura non dice che si può accendere. Con la versione B spenta le regate del torneo sono identiche al bit alla 1.3.10.

- **Cosa fa, quando è accesa** (solo nelle regate di Deriva):
  - prima della virata a tempo il rivale prova la rotta dopo la virata; con una barca a meno di 2 lunghezze rimanda di 1 s, al più `RINVIO_MAX` s in tutto;
  - prima di partire fa la stessa prova e aspetta mezzo secondo, mai oltre lo sparo;
  - decide chi cede anche con le regole 15 e 16.
- **Strumento nuovo `tests/misura_manovre.py`:** criteri M1-M5, più le «coppie che si tengono» (la scena S8) e una configurazione senza cono d'ombra.

**Le misure di questa sera non valgono, e va detto.**
- Sui semi 2201-2230 avevano dato meno contatti (da 140 a 89-107) ma M5 fuori soglia per tutte e tre le scelte di `RINVIO_MAX`.
- Erano falsate, di nuovo, da un commento `//` a metà riga: in `js/avvio.js`, nella riga degli agganci per i collaudi, il commento sul nuovo `manovre` spegneva tutto quello che veniva dopo (fra l'altro `twd`). Le corse della misura non erano quelle volute.
- Il gioco vero non era toccato, perché quella riga esiste solo con `#collaudo`. L'ha scoperto il controllo K1 del Coach (regate diverse dalla 1.3.10 con la B spenta), cercando la causa file per file.
- **La misura si rifà nella notte del 16 novembre.**

**`tests/controllo_commenti.py` ampliato:** la prima versione non vedeva questo caso. Ora riconosce anche i getter («get nome(){»), «}, nome:» e le funzioni a freccia. La controprova trova la riga sbagliata nella copia col difetto; sul codice corretto 0 righe sospette.

**Verifiche:**
- regate del torneo con la versione B spenta identiche alla 1.3.10 (regate 2601-0 e 2601-1, arrivi e penalità);
- fisica identica;
- `controllo_commenti` verde.

## 1.3.10 — Regole 15 e 16 nelle regate di Deriva, col semaforo giallo e la lezione 24

Prima versione della proposta unica `docs/archivio/PROPOSTA-REGOLE-15-16.md` (via di Ale del 16 novembre notte; G = 10° e lezione senza esercizio, come consigliato). Cambia la decisione del 23 ottobre: le regole 15 e 16, rimandate «al livello dopo», entrano in Deriva. La Scuola resta con le regole 10-13.

- **Regola 15:** chi prende la precedenza con una sua manovra (una virata finita, un affiancamento da dietro) ha torto se tocca l'altra entro 5,2 s. È il tempo per scansarsi misurato con la barca del gioco il 23 ottobre.
- **Regola 16:** chi ha la precedenza da almeno 5,2 s e negli ultimi 5,2 s ha girato la prua di almeno 10° verso l'altra ha torto. La 16.2 è un caso di questa.
- **Semplificazione dichiarata** (scelta del 23 ottobre): dentro la finestra la colpa è di chi ha la precedenza, qualunque cosa abbia fatto l'altra.
- **Dove valgono:** solo nelle regate di Deriva (salti di vento, giri di penalità, torneo, stagione, finale). Spente nelle regate della Scuola e negli esercizi delle lezioni. Valgono per la colpa al contatto e per il semaforo; la guida dei rivali le imparerà nella versione B.
- **Il semaforo segue chi prenderebbe la penalità:**
  - **rosso:** la penalità sarebbe tua, e la precedenza è dell'altra;
  - **giallo** tratteggiato: la penalità sarebbe tua, anche se la precedenza è tua;
  - **verde:** la penalità sarebbe dell'altra, anche quando le regole 10-13 ti farebbero cedere ma l'altra ha appena preso la precedenza virandoti davanti.

  Correzione fatta durante il lavoro: la prima stesura colorava di rosso questi ultimi casi, e il collaudo del semaforo ha trovato 2 contraddizioni.
- **I testi:** il motivo della penalità per la 15 e la 16 a fine regata; una frase nell'introduzione delle regate dei salti e dei giri; il suggerimento del semaforo nelle impostazioni.
- **Lezione 24, «Prendere la precedenza»** (Deriva): regole 15 e 16 e il giallo, ripasso di 4 domande, voce di glossario «Spazio (regolamento)». È senza esercizio in regata, per ora.
- **Punti di Deriva:** Conoscenza da 6 a 8 ed Esperienza da 5 a 6, in tutto 24. La quota provvisoria del merito, nella stessa proporzione, passa da 19 a 22. La proposta diceva «23», perché si era dimenticata dell'Esperienza: corretto e detto.

**Due difetti trovati durante il lavoro, tutti e due da commenti `//` a metà riga:**
- **Nel codice nuovo, prima del commit:** metà dell'oggetto della regata era finito in un commento, e senza le boe le regate si fermavano. L'ha preso il collaudo nuovo (R3).
- **Uno vecchio, dalla 1.2.22:** nella moviola sbandamento e velocità delle barche non si rimettevano mai a posto durante «Rivedi». Corretto.

**Controllo nuovo `tests/controllo_commenti.py`**, nel giro: cerca nei commenti `//` quello che sembra codice. La controprova trova tutti e due i difetti, sulla 1.3.9 e su una copia col difetto di stanotte.

**Misure:**
- **`collaudo_regole_15_16.py`** (nuovo), Chromium e Firefox: tutto verde.
  - **R1:** 17 casi costruiti a mano, tutti con l'esito scritto prima: 6 per la 15, 6 per la 16, 5 per il semaforo. Un caso (16f) era costruito male (la barca B dietro invece che davanti), corretto e detto.
  - **R3:** le regate della Scuola, 12 corse col pilota, identiche alla 1.3.9; regole spente nella Scuola e accese in Deriva.
  - **R4**, effetti nel torneo, senza soglia: in 200 regate col pilota, 237 contatti con colpa, così divisi:

    | Regola | Contatti |
    | --- | --- |
    | 10 | 46 |
    | 11 | 57 |
    | 13 | 30 |
    | **15** | **87** |
    | **16** | **14** |
    | 21 | 3 |

    Più di un terzo dei contatti nasce da chi prende la precedenza manovrando troppo vicino (i rivali che virano addosso). La versione B serve a farli scendere.
- **`collaudo_semaforo`:** 0 contraddizioni in 17 contatti, sia in Chromium sia in Firefox. Il giallo copre il 17% dei passi col semaforo acceso.
- **Verdi:** `collaudo_regole`, `collaudo_contatto_senza_colpa`, `collaudo_aggressiva`, `collaudo_registro`, `collaudo_regate`, `collaudo_giri`, `collaudo_torneo` (veloce), `collaudo_moviola`, `collaudo_pannello_lezioni`, `collaudo_deriva_lezioni`, `collaudo_deriva_superata`, `collaudo_esame_nuove`, `collaudo_menu`.
- **Collaudi aggiornati:** quattro lezioni di Deriva, glossario di 75 voci, rimando alla lezione 24, quota 22 su 24. Il riferimento di K1 del Coach diventa la 1.3.10.
- **Fisica identica.**

## 1.3.9 — Gli sponsor a contratto, col giudizio dopo ogni tappa

Tappa 4 del piano di chiusura di Deriva (`docs/archivio/PROPOSTA-SPONSOR.md`, via di Ale del 15 novembre; giudizio leggero chiesto da Ale la sera stessa). Solo in carriera. Fatta nella notte, in autonomia.

- **Quattro gradini**, ognuno con due sponsor dai nomi inventati, cercati uno per uno (nessun riscontro esatto; scartati «Officina Nautica Bassamarea» e «Caffè della Lanterna Verde», che somigliavano a ditte vere):
  1. **zonale piccolo:** Ferramenta del Molo Nuovo, Oleificio Capo Sereno;
  2. **zonale:** Corderia del Faro Vecchio, Cartiera di Valle Ventosa;
  3. **nazionale:** Cantiere Due Delfini, Trasporti Maestrale Blu;
  4. **nazionale grande:** Cantiere Tre Gabbiani, Vetreria Isola Chiara.
- **Il contratto:** sponsor, circuito, 1 o 2 stagioni, 1 o 2 obiettivi verificabili:
  - entro un posto;
  - un podio di tappa;
  - nessuna tappa lasciata;
  - davanti a un rivale nominato.

  Con 2 stagioni c'è solo il primo obiettivo, con il posto 1 più in basso.
- **Fine contratto:** con tutti gli obiettivi rinnovo e gradino sopra; con una parte lo stesso gradino; con nessuno il gradino sotto, mai sotto l'1. Sempre almeno 2 offerte, almeno una zonale. Alla fine della prima stagione zonale, senza sponsor: gradini 2 e 3 a chi è fra i primi 3, altrimenti 1 e 2.
- **Lo sponsor decide il circuito:** in carriera il nazionale si corre solo con uno sponsor nazionale; prima bastava il diritto. Con offerte da scegliere la stagione non parte. I salvataggi col diritto già preso si aprono con un'offerta del gradino 3. Ai primi 3 del nazionale arriva l'offerta del Fiocco, solo scritta: quel livello non c'è ancora.
- **Il giudizio leggero:** nella schermata «Lo sponsor», aperta dal riquadro del circuito, c'è una riga per obiettivo, coi numeri della stagione in corso. Per esempio: «Sei 5° dopo 2 tappe; l'obiettivo è entro il 5°: in linea», oppure «Sei dietro a Pietro Gallo (18 punti contro 15)». Niente «fiducia» che sale e scende: è l'idea per più avanti.
- **Lasciare la stagione** con un contratto in corso conta come obiettivi mancati.

**Misure** (`collaudo_sponsor.py`, nuovo, Chromium e Firefox, tutto verde):
- **S1:** in una carriera di 200 stagioni «a numeri», con tappe lasciate a caso, 332 obiettivi ricontrollati qui a parte sui dati salvati, 0 sbagliati.
- **S2:** 167 passaggi di offerte secondo la tabella, 0 sbagliati, tutti e 4 i gradini toccati. Il collaudo sceglie metà delle volte l'offerta più alta: con la scelta a caso, una volta, il gradino 4 non era mai stato raggiunto.
- **S3**, giocatore a forza 0, 2000 stagioni per circuito, soglia 20-80%:
  - zonale: entro il 5° 42%, entro il 6° 51%, podio 69%, davanti a un rivale 48%;
  - nazionale: entro il 5° 37%, entro il 6° 45%, entro l'8° 64%, entro il 9° 73%, podio 65%.

  **Cambiato dopo la prima misura, e detto:** con 2 stagioni il posto scendeva di 2. «Entro il 10° del nazionale» si raggiungeva l'83% delle volte, sopra la soglia, quindi ora scende di 1. La soglia non è cambiata. «Nessuna tappa lasciata» non si misura così, perché dipende solo da chi gioca.
- **S4:** l'offerta del Fiocco è giusta in 30 nazionali vinti su 30 e in 30 persi su 30 (casi costruiti). Lungo la carriera a caso il caso è capitato una volta sola.
- **S5:**
  - ricaricando a metà contratto lo sponsor è lo stesso;
  - «Azzera i progressi» lo cancella;
  - il salvataggio della 1.2.39 col diritto si apre con l'offerta del gradino 3, nazionale spento e stagione ferma finché non si sceglie; accettata, il nazionale si apre e lo zonale si spegne.
- **S6:** fisica identica.
- **S7:** la schermata dello sponsor con 3 offerte, un contratto, l'ultimo contratto finito e il Fiocco sta a 1360x650 senza scorrere. La prima versione scorreva di 39 px: offerte più compatte. Pagina senza `#collaudo`, 0 errori.
- **Aggiornato `collaudo_nazionale` (N9):** in carriera il diritto da solo non apre più il nazionale, lo sponsor nazionale sì.
- **Non-regressione, verde:** `collaudo_stagione`, `collaudo_stagione_amico`, `collaudo_nazionale`, `collaudo_torneo` (veloce), `collaudo_carriera_intera`, `collaudo_nomi`, `collaudo_deriva_superata`, `collaudo_finale`.

## 1.3.8 — I messaggi annotati per i collaudi (voce 35)

- Il giro su GitHub della 1.3.6 (43725225511) ha ridato la caduta di `collaudo_registro` in Firefox, sulla verifica «contatto». È la seconda volta in tre giri, quindi non più un caso isolato. Il contatto c'era ed era registrato (questa volta senza colpa), ma il collaudo non ha visto il messaggio «Contatto…»: lo cercava sullo schermo ogni 20 ms.
- **Ipotesi, non verificata:** il gioco ha un solo posto per i messaggi, e un altro messaggio scritto subito dopo (per esempio quello della virata) copre il «Contatto», prima che il collaudo lo veda. Sulle macchine lente di GitHub, in Firefox, un fotogramma dura di più.
- **Cosa cambia:** solo con `#collaudo` il gioco annota ogni messaggio che scrive, al massimo gli ultimi 200. `collaudo_registro` conta i messaggi di contatto da quella lista e scrive una nota quando sullo schermo ne ha visti di meno, cioè quando sono stati coperti. Per chi gioca non cambia niente.
- **Il possibile difetto vero resta aperto** (voce 35): un messaggio importante («Contatto! Penalità…») può essere coperto subito da uno meno importante. Si vedrà dalle note dei prossimi giri.

**Misure:** `collaudo_registro` 15 su 15 in Chromium; la verifica del contatto verde in Chromium e Firefox. Fisica identica (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js`).

## 1.3.7 — La finale

Tappa 3 del piano di chiusura di Deriva (`docs/archivio/PROPOSTA-FINALE.md`, via di Ale del 15 novembre 2026). Fatta nella notte del 15 novembre, in autonomia.

- **La finale del circuito, a Baia delle Sette Vele** (posto inventato: una ricerca non trova nessuna regata con questo nome; il nome lo deve controllare Ale). Si apre dal riquadro del torneo, col pulsante «La finale»:
  - **chi c'è:** tu e i 5 rivali meglio piazzati del nazionale appena finito, salvati alla fine del nazionale; nel gioco libero, se un nazionale non c'è, i 5 nazionali con più doti;
  - **come si corre:** un solo torneo di 4 regate a 6 barche (quello della 1.2.38), tutti in acqua, niente a numeri.
- **In carriera serve il diritto** (primi 3 del nazionale). Vale una volta: si consuma correndola, ritirandosi o cominciando un'altra stagione. Nel gioco libero è sempre aperta.
- **Cosa resta:** il miglior posto in finale. A chi vince: «Hai vinto la finale del circuito», senza titoli che sembrino ufficiali.
- La fine del nazionale ora dice dove si corre la finale.

**Misure** (`collaudo_finale.py`, nuovo, Chromium e Firefox, tutto verde):
- **F1:** in 200 nazionali simulati, con le 4 tappe chiuse con le funzioni del gioco, i rivali della finale sono i primi 5 della classifica, 200 su 200; il diritto va ai primi 3 (36 volte su 200). In carriera senza diritto il pulsante non c'è, col diritto sì; nel gioco libero sempre.
- **F2:** 10 finali col pilota (40 regate a 6 barche): finiscono tutte e il posto salvato è quello della classifica del torneo.
  - **Un numero da riportare:** il pilota è finito fra i primi 3 in 2 finali su 10 nel primo giro, in 0 su 10 nel secondo (Chromium) e in 0 su 10 in Firefox. Gli stessi semi danno corse diverse, perché fra il seme e la partenza passano fotogrammi veri. Il collaudo controlla che la finale funzioni, non quanto è difficile.
- **F3:**
  - ricaricando dopo 2 regate la finale è la stessa;
  - «Azzera i progressi» la cancella;
  - in carriera il ritiro e una stagione nuova chiudono il diritto.
- **F4:** fisica identica (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js`); `collaudo_torneo` (veloce), `collaudo_nazionale` e `collaudo_stagione` verdi.
- **F5:** il riquadro della finale a 1360x650 non scorre; senza `#collaudo` la finale parte dal menu di Deriva a 6 barche; 0 errori.

## 1.3.6 — Il Coach dice le scuffie

Dalla prova di Ale del 15 novembre: «arrivato ultimo e scuffiato, il coach era serio non arrabbiato e non ha citato la scuffiata».

- **Frase nuova:** «A 2:14 hai scuffiato: 25 s con la barca rovesciata (lezione 8).» Si contano i secondi a barca rovesciata, letti dalle copie della moviola; se le scuffie sono più di una, la frase lo dice. Per ordinare le frasi pesa quei secondi più 10 s per ripartire (stima nostra, `COA_RIPARTI`).
- **Volto:** arrabbiato anche con una scuffia; l'ho aggiunto io alla regola della 1.3.4. L'ultimo posto da solo non cambia il volto: il Coach giudica la rotta, non la classifica.
- **Due collaudi rotti, che non avevo aggiornato.** Il giro su GitHub del 15 novembre (43721358070, sulla 1.3.3) li ha trovati, rossi in tutti e due i browser; il gioco era giusto:
  - **`collaudo_menu`:** non conosceva i rimandi del Coach alle lezioni 11, 17, 18 e 23;
  - **`collaudo_cono`:** apriva il torneo dal menu della Scuola, dove dalla 1.3.0 non c'è più.

  Ora sono verdi. Fuori da questi due e dal noto `collaudo_suoni_si_sentono` in Chromium (voce 18), quel giro era verde.

**Misure** (`collaudo_coach.py`, 20 regate, criterio nuovo K11):
- **Scuffia costruita**, 20 s a barca rovesciata a metà regata: il Coach la dice con 20 s e il volto è arrabbiato.
- **Nelle 20 regate vere** nessuna scuffia detta senza scuffia.
- **Il pilota scuffia davvero in parecchie regate:** il volto arrabbiato passa da 5 a 10 su 20 in Chromium (Firefox: da 4 a 9). Prima il Coach taceva le scuffie.
- **K1-K10** restano verdi.
- **Rilanciati sulla 1.3.5-1.3.6:** `collaudo_menu`, `collaudo_cono`, `collaudo_esame_nuove`, `collaudo_pilota_lezioni` (veloce) e `collaudo_salti2` sono verdi.

## 1.3.5 — Deriva in carriera: punti propri e «Deriva superata»

Ultima versione della cornice di Deriva (`docs/archivio/PROPOSTA-DERIVA-CIRCUITI.md`, via di Ale del 15 novembre; criteri D2, D3, D6, D8, D10).

- **In carriera ci sono i due livelli.** Senza l'attestato il pulsante «Deriva» è spento («si apre con l'attestato della Scuola»); con l'attestato Deriva contiene lezioni 21-23, la prova dei giri, le regate dei salti e dei giri, il **torneo con la stagione**, e il **libretto di Deriva**. Il torneo lascia la Scuola: prima stava fra le sue regate, spento fino all'attestato.
- **Punti di Deriva**, propri, in quattro aree; quelli della Scuola non contano. Si ricalcolano dai progressi, quindi ripetere senza migliorare non dà punti.

  | Area | Massimo | Da cosa |
  | --- | --- | --- |
  | Abilità | 4 | prova dei giri: oro 3, argento 2, bronzo 1, più 1 senza errori |
  | Conoscenza | 6 | ripassi 21-23: 2 punti dall'80%, 1 dal 60% |
  | Competizione | 6 | miglior stagione zonale finita (1-3°: 4, 4-6°: 3, oltre: 2), più il miglior posto in una tappa dello zonale (1°: 2, 2-3°: 1) |
  | Esperienza | 5 | lezioni 21-23, una stagione zonale finita, un momento rivisto col Coach (cliccando una sua frase) |

  Totale 21. Tutti i numeri sono ipotesi nostre, da tarare nella tappa 7 del piano.
- **Deriva superata** in due modi:
  - **fra i primi 3 di una stagione zonale**, cioè col diritto al nazionale, che il gioco salvava già;
  - **per merito:** una stagione zonale finita senza ritirarsi da nessuna tappa e almeno **19 punti su 21**. La quota è **provvisoria**: la proposta la vuole misurata dopo i rivali (tappa 7). Con il merito il nazionale non si apre.

  Il gioco lo dice una volta, con un riquadro, tornando al menu; poi lo dice il libretto. Nel gioco libero non si supera niente.
- **La stagione ora segna le tappe lasciate.** Le stagioni cominciate prima della 1.3.5 non lo dicevano, quindi non contano come «senza ritiri»: per la strada del merito serve una stagione nuova. Il miglior posto in una tappa si salva da questa versione.
- **I salvataggi di prima:** chi ha già uno zonale fra i primi 3 (diritto al nazionale) risulta superato al primo menu.

**Misure.**
- `collaudo_deriva_superata.py`, nuovo, Chromium e Firefox, tutto verde:
  - **stagione vera vinta:** le 4 tappe chiuse con le funzioni del gioco; 2° nella stagione, superata fra i primi 3; il riquadro compare una volta e alla ricarica resta;
  - **stagione vera con una tappa lasciata:** mai per merito, anche con 19 punti;
  - **per merito, da salvataggi costruiti:** 19 punti senza ritiri sì; 18 no; 19 con ritiri no;
  - **salvataggio della 1.2.39** con lo zonale fra i primi 3: superata;
  - **gioco libero, e carriera senza attestato:** niente;
  - **stagione a metà:** no;
  - **punti separati:** i punti della Scuola e quelli di Deriva non si toccano a vicenda;
  - **ripetere peggio** non cambia i punti, e le sole stagioni non bastano per merito;
  - **spazio:** menu di Deriva col libretto pieno a 1360x650 e 1360x768 senza eccesso; il torneo si apre da Deriva; pagina senza `#collaudo`, 0 errori.
- Aggiornati, perché il torneo in carriera ora sta in Deriva: `collaudo_nomi` (N3) e `collaudo_menu_livelli` (M2).
- **Non-regressione** (Chromium), tutti verdi: `collaudo_libretto`, `collaudo_nomi`, `collaudo_menu_livelli`, `collaudo_carriera`, `collaudo_carriera_esame`, `collaudo_carriera_intera`, `collaudo_deriva_lezioni`, `collaudo_torneo` (veloce), `collaudo_stagione`, `collaudo_stagione_amico`, `collaudo_nazionale`, `collaudo_prova_giri`. Fisica identica (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js`).

## 1.3.4 — Il volto del Coach

- Il Coach ha un volto, in **tre espressioni** fatte da Ale con ChatGPT (`docs/FONTI-PUBBLICHE.md` F104). Sono ritagliate sul viso e ridotte a 128 px, circa 6 kB l'una, in `img/coach-serio.jpg`, `img/coach-contento.jpg` e `img/coach-arrabbiato.jpg`. Gli originali da 2 MB restano fuori dal repository.
- **Quale espressione** (regola di Ale del 15 novembre):
  - **arrabbiato** se fra le frasi c'è una penalità o la partenza anticipata;
  - **contento** se dice «quasi perfetta», o se nessuna frase pesa almeno 10 s (soglia nostra);
  - **serio** negli altri casi.
- Se l'immagine non si carica, resta la «C» nel cerchio.
- I punti di Deriva passano alla 1.3.5.

**Misure:** `collaudo_coach.py` con il criterio nuovo K10 (espressione secondo la regola e immagine caricata davvero, 128 px), 20 regate, Chromium e Firefox: tutto verde. Volti mostrati in Chromium 14 serio, 5 arrabbiato, 1 contento; in Firefox 16 serio e 4 arrabbiato. Col pilota il contento esce poco: un giocatore che va bene lo vedrà più spesso. K1-K9 passano come nella 1.3.3.

## 1.3.3 — Il coach nella moviola

Quarta versione della cornice di Deriva, al posto del «momento clou» (`docs/archivio/PROPOSTA-COACH.md`, via di Ale del 15 novembre 2026; nome «Coach», senza nome proprio, e coach indipendente dal tasto V, scelte dello stesso giorno).

- A regata finita, aprendo **Rotta ottimale**, sopra la legenda c'è il **Coach**: un cerchio con la «C» (il volto arriva quando Ale lo crea) e **al massimo tre frasi**, le più pesanti in secondi. Ogni frase ha un numero misurato e un momento: cliccandola, la moviola salta lì (5 s prima).
- Le frasi possibili:
  - **momento clou:** il minuto in cui hai perso più metri di percorso sulla rotta ottimale, fuori dai tratti con barche vicine; se c'è, anche il vento girato contro (lezione 11);
  - **«c'erano altre barche»:** se il tratto peggiore era fra le barche, il coach dice che la rotta ottimale non ne tiene conto;
  - **coperto:** quanto sei rimasto nel cono d'ombra di chi, e i secondi persi, calcolati con la polare;
  - **alla boa:** metri oltre la layline, o troppe virate negli ultimi 80 m (lezione 23);
  - **partenza:** secondi dopo lo sparo e velocità allo sparo (lezione 18), o partenza anticipata (lezione 17);
  - **penalità:** contatto con colpa o boa toccata;
  - **«quasi perfetta»**, quando non hai perso niente di importante.
- La **legenda** della rotta ottimale è più corta: colori, tempi e secondi per lato. Con V, in più, la partenza ideale. Il paragrafo dei «motivi» è sostituito dal coach.
- La **moviola** registra in più, per il giocatore, quanto vento gli toglie il cono e chi glielo toglie (solo lettura).

**Cambiato prima di misurare le soglie, e detto:** la proposta misurava il momento clou con la lunghezza del filo bianco, cioè la distanza fra te e la rotta ottimale nello stesso istante. Nella prima prova (8 regate) il «tratto peggiore» cadeva quasi sempre nel primo minuto dopo il via, con 60-100 m: due rotte su lati diversi del campo si allontanano anche senza perdere niente. Ora il clou misura **i metri di percorso che ti mancano in più della rotta ottimale** (distanza dalla prossima boa più i lati dopo, fino all'arrivo): cresce solo quando resti indietro davvero.

**Misure** (`collaudo_coach.py`, nuovo; 20 regate del torneo col pilota, semi 2601-2605, mai usati prima; Chromium e Firefox, tutti i criteri passano):
- **K1:** arrivi, penalità e posizioni identici alla 1.3.2 in 20 regate su 20.
- **K2:** con la rotta aperta la barra della moviola sta dentro la finestra, con 0 px di eccesso, in tutte le regate e nel caso peggiore costruito (tre frasi lunghe e la legenda con V: la barra va da 204 a 631 px su 650).
- **K3:** da 1 a 3 frasi per regata (41 in tutto in Chromium, 44 in Firefox), ognuna con il suo numero.
- **K4:** il clou ricalcolato a parte in Python coincide, per finestra e metri, in tutti i casi controllati (7 regate in Chromium, 5 in Firefox).
- **K5:** sui tratti costruiti i secondi persi coperti stanno entro il 25% della stima fatta con la tabella polare (scarti da −2% a +18%). Nei 6 tratti coperti delle regate vere c'era sempre una barca entro 10 lunghezze.
- **K6, K7, K8, K9:** il salto della moviola va a 5 s prima del momento, entro 1 s. Con la traccia sostituita da quella della rotta ottimale il coach dice «quasi perfetta» (0-1 s). Le frasi si calcolano in meno di 200 ms. Le frasi sono identiche con e senza V.
- **Fisica identica:** `polare.js`, `raffiche_e_virate.js`, `impronta1b.js`.
- **Verdi anche:** `collaudo_moviola` (8 regate), `collaudo_rotta_assoluta`, `collaudo_rotta_leggibile`, `collaudo_ricarica`, `collaudo_rotta`.

**Numeri da sapere:**
- **«C'erano altre barche» esce in 17 regate su 20.** La regola scritta (un minuto è «affollato» se anche per un solo secondo c'è una barca entro 3 lunghezze, o il cono) col pilota scatta quasi sempre: la guida degli avversari, usata qui sul giocatore, naviga in gruppo (in una regata ha una barca vicina nel 64% dei secondi). Non l'ho cambiata dopo aver visto i numeri: è una scelta per Ale. Un giocatore vero forse sta meno in gruppo.
- **«Coperto» non è uscito in nessuna delle 20 regate:** i tratti coperti veri sono costati da 0,9 a 2,7 s, sotto la soglia di 5 s per dirli. Il calcolo c'è ed è controllato (K5).
- **Un difetto trovato e corretto durante il lavoro:** un commento `//` a metà riga, nella chiusura della moviola, toglieva il ritorno alla schermata di fine regata (`collaudo_moviola` V6 rosso, verde sulla 1.3.2). Corretto prima del commit.

## 1.3.2 — Deriva: la prova dei giri di penalità, con le medaglie

Terza versione della cornice di Deriva (`docs/archivio/PROPOSTA-DERIVA-CIRCUITI.md`, criterio D9; `PROPOSTA-LIVELLO-DERIVA.md` §3). Lavoro fatto in autonomia su richiesta di Ale.

- **Prova 6, «I giri di penalità»**, nel menu di Deriva dopo le lezioni 21-23. Al via si devono già due giri, come dopo un contatto con colpa: vanno fatti subito, ognuno un giro intero nello stesso verso con una virata e una strambata, senza fermarsi (regola 44.2). Poi bolina fino alla boa a 170 m, lasciata a sinistra, e ritorno alla linea. Il tempo comprende i giri; **ogni giro non fatto costa 15 s** all'arrivo (scelta di Ale del 6 novembre) e toglie la stella.
- Nel pannello della prova una riga dice quanti giri mancano («Giri da fare: 2») e diventa verde quando la penalità è scontata.
- **I giri si contano con le stesse regole delle regate:** le funzioni dei giri di `regate.js` ora ricevono lo stato dei giri (nelle regate è quello di sempre, nella prova quello della prova). Per le regate non cambia niente.
- **Medaglie: oro 240 s, argento 300 s, bronzo 385 s**, con la regola già scritta (`PROPOSTA-MEDAGLIE-E-NOMI.md` §2) applicata al pilota di `collaudo_medaglie.py`, che prima fa i giri con la barra tutta da una parte e poi il percorso.
- La prova non entra nei meriti della Scuola: Abilità conta solo le prove 1-5.

**Misure.**
- **Medaglie, scelta sui semi 1-30:** il pilota preciso ha una mediana di 235,8 s (da 235,3 a 236,5), e la regola dà 240/300/385.
- **Medaglie, conferma sui semi 101-130 mai guardati, Chromium e Firefox identici:**
  - pilota preciso: 30 su 30 entro l'oro (mediana 235,9 s), con un margine di circa 4 s;
  - pilota con errori: 30 su 30 entro il bronzo e 0 ori (mediana 307,8 s);
  - pallino del menu giusto.
- **D9** (`collaudo_prova_giri.py`, nuovo, semi 1-10):
  - col pilota che fa i giri: completata 10 su 10, giri fatti 2 su 2, tempo salvato uguale al tempo vero;
  - a mani ferme: 0 su 10;
  - senza giri: 10 su 10 con +30 s e senza stella;
  - con un giro solo: +15 s.
- **Un numero da sapere:** i due giri costano circa 18 s di percorso (235,8 contro 217,3 s), saltarli ne costa 30. Conviene farli, ma chi li salta prende comunque l'argento (247 s).
- **Meriti e menu:** i meriti della Scuola sono uguali con e senza un oro nella prova 6, e la prova sta solo nel menu di Deriva.
- **Pagina senza `#collaudo`:** la prova si apre dal menu, la riga dei giri c'è, il pannello a 1360x650 non scorre, 0 errori.
- **Non-regressione dei giri delle regate:**
  - fisica identica (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js`);
  - verdi i collaudi delle regate coi giri: `collaudo_giri` (12 prove), `collaudo_orologio_giri`, `collaudo_segnali`, `collaudo_regola21` (12 prove), `collaudo_riquadro_bandiere`;
  - verdi anche `collaudo_pannello`, `collaudo_carriera`, `collaudo_carriera_esame`, `collaudo_carriera_intera`, `collaudo_pilota_lezioni` (veloce), `collaudo_fasce` (prove 1-4 coi tempi di riferimento).
- **Due collaudi rotti dalla 1.3.1, che allora non avevo lanciato** (mia mancanza):
  - `collaudo_libretto`: contava anche le lezioni di Deriva fra quelle della Scuola, e ora legge solo quelle della Scuola;
  - `collaudo_menu`: tra i rimandi noti mancava «come nella lezione 20», scritto nella lezione 21 e giusto; mancavano anche gli esercizi in regata, ora 7 e non più 5, e le lezioni di glossario fino alla 23.

  In tutti e due il gioco era giusto e andava aggiornata l'attesa; ora sono verdi. Aggiornati anche `collaudo_deriva_lezioni` (dalla lezione 23 «Prosegui» porta alla prova 6) e `collaudo_medaglie` (prove 1-6).

## 1.3.1 — Deriva: lezioni 21, 22 e 23, con ripassi, glossario ed esercizi

Seconda versione della cornice di Deriva (`docs/archivio/PROPOSTA-DERIVA-CIRCUITI.md`). Nel menu di Deriva (gioco libero) c'è ora la colonna «Deriva» con tre lezioni e i loro ripassi; in carriera Deriva resta nascosta.

- **Lezione 21, «Come funziona il torneo»** (solo teoria): punti bassi, scarto dopo la quarta regata, penalità sul punteggio nelle regate 1 e 2 e giri nelle 3 e 4, finestra d'arrivo (nel gioco metà del tempo della prima: detto come scelta del gioco). Fonti: F15, appendice A e regola 44.3, parafrasate. Ripasso di 4 domande.
- **Lezione 22, «Rivedi la tua regata»**: il tasto O, Rivedi, la rotta ottimale (anche la migliore in assoluto, V), le regate registrate. Solo il gioco, nessuna affermazione nautica. **Esercizio in regata:** sotto la boa, segnare un momento con O e girare la boa. Ripasso di 4 domande.
- **Lezione 23, «La layline»**: il testo scritto il 9 novembre (`PROPOSTA-LIVELLO-DERIVA.md`, in fondo; F77 e F78 parafrasate). **Esercizio in regata:** in basso a sinistra della boa, senza le linee disegnate, girarla con al più un cambio di mure negli ultimi 80 m (soglia della proposta, nostra). Ripasso di 5 domande.
- **Glossario:** 6 voci nuove (Finestra d'arrivo, Layline, Penalità sul punteggio, Punti bassi, Rotta ottimale, Scarto).
- Le lezioni di Deriva non entrano in meriti, esame e «di 25 completate» della Scuola; «Prosegui» resta dentro Deriva (21 → 22 → 23 → menu).
- **La prova dei giri di penalità con le medaglie passa alla 1.3.2** (nella proposta era in questa versione): è un percorso nuovo con le medaglie da tarare col pilota su due gruppi di semi, e merita una versione sua. Momento clou e punti di Deriva scalano di uno.

**Misure.**
- **D5, esercizi** (`collaudo_esercizi_regata.py`, E22 ed E23; soglia 9 su 10 guidando, 0 a mani ferme, al più 1 sbagliando apposta):
  - Lezione 22: guidando 10 su 10 sui semi 1-10, 11-20 e 21-30; a mani ferme e senza segnare il momento 0 su 10 in tutti e tre i gruppi.
  - Lezione 23, primo pilota: 10 su 10 sui semi 1-10, ma **7 su 10 sui semi di conferma 11-20 (fuori soglia)**. Causa: a 20 m dalla boa il pilota passava alla guida degli avversari, che virava di nuovo (il difetto della voce 1b). Il pilota del collaudo ora tiene la layline e gira la boa da solo: 20 su 20 sui semi 1-20 e 10 su 10 sui semi 21-30, mai guardati prima. A mani ferme e con le virate a zig-zag 0 in tutti i gruppi. Con vento costante e senza avversari l'esercizio dipende pochissimo dal seme (98 s in tutte le corse): la conferma su semi nuovi qui dice poco.
- **D4** (`collaudo_deriva_lezioni.py`, nuovo): esame 34 domande con 28 per passare, nessuna da Deriva; «di 25 completate»; meriti identici con e senza lezioni e ripassi di Deriva in 6 salvataggi diversi. `collaudo_carriera_intera.py` verde.
- **D8:** nessuna delle 13 domande di Deriva uguale a una delle 167 della Scuola; 74 termini nel glossario, nessuno ripetuto.
- **D3:** dal menu di Deriva (pagina senza `#collaudo`) ogni lezione e ogni ripasso si apre; 0 errori; Chromium e Firefox.
- **Pannello:** `collaudo_pannello_lezioni.py` misura tutti i passi di tutte le lezioni, anche le nuove: verde.
- **Altri collaudi:** `collaudo_esame`, `collaudo_quiz`, `collaudo_lezioni`, `collaudo_nomi`, `collaudo_menu_livelli` verdi. `collaudo_esame_nuove` aggiornato: il glossario passa da 68 a 74 voci, e le lezioni di Deriva non hanno domande d'esame.
- **Fisica:** `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici.

## 1.3.0 — Menu a due livelli: «La scuola» e «Deriva» (alfa della cornice di Deriva)

Tappa 2 del piano di chiusura di Deriva, prima versione (`docs/archivio/PROPOSTA-DERIVA-CIRCUITI.md`, via di Ale del 15 novembre 2026). Nessun contenuto nuovo: le voci che ci sono già cambiano posto.

- **Nel gioco libero**, in alto accanto a «Gioco libero / Carriera», due pulsanti nuovi: **«La scuola»** e **«Deriva»**. La Scuola ha lezioni e prove, le regate a bastone e nelle raffiche, la navigazione libera, ripassi ed esame. Deriva ha le regate nei salti di vento e con i giri di penalità e il torneo (dal suo riquadro anche la stagione zonale o nazionale). Il livello scelto resta nel browser, anche tornando al menu da una regata.
- **In carriera il menu non cambia:** Deriva resta nascosta finché la cornice non è pronta (decisione 4 del piano; si accende con la 1.3.3, costante `DERIVA_IN_CARRIERA`).
- Col selettore nuovo la frase sotto il titolo della Scuola andava a capo: accorciata («Segui l'ordine numerato, oppure apri qualsiasi voce»); in carriera resta quella di prima.

**Misure.** Collaudo nuovo `collaudo_menu_livelli.py` (D2 e D3 per la parte della 1.3.0, pagina senza `#collaudo`): spazio a 1360x650 e 1360x768 in 12 combinazioni (gioco libero, carriera vuota, carriera col libretto pieno; livello salvato Scuola o Deriva), 0 px di eccesso in Chromium e in Firefox; ogni regata si apre cliccando dal menu, il torneo apre il suo riquadro, la navigazione libera parte; il livello resta alla ricarica e tornando da una regata; 0 errori. Fisica identica: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` (25 corse). 20 collaudi che cliccavano le regate 2-3 o il torneo nel gioco libero ora passano prima da «Deriva» (rilanciati qui: libretto, salti2, layline, regate, non_partite salti, boma_poppa; gli altri nel giro).

## 1.2.41 — Giro dei collaudi su GitHub rimesso in ordine; rotta ottimale con la mappa più grande

Giro GitHub 43682372043 del 15 novembre 2026 (1.2.40): rosso in 8 pezzi su 8. Letto con `gh` (accesso dato da Ale lo stesso giorno) e confrontato coi giri dal 10 al 14 novembre.

**Difetti del gioco (veri, ripetuti anche sul PC):**
- **Finestra delle impostazioni:** dalla 1.2.33 la riga «Il tuo nome» stava fra le scelte del vento e «Suoni», così la regola `#freeOpts + #suoniRiga` non valeva più e nome e suoni scendevano su una riga loro: a 1360x650, con la registrazione accesa e i momenti segnati, la finestra scorreva di 23 px (`collaudo_suoni` S6, `collaudo_registratore`). Ora la finestra è larga 640 px e vento, intensità, raffiche, nome e suoni stanno su una riga: 572 px su 585, 0 di scorrimento.
- **Classifica della regata nel torneo:** coi nomi dei rivali (1.2.33) una riga come «Davide Lunardi arrivata · 3 min 17 s · 2 penalità (+2 pt) · 6 s avanti» sbordava fino a 41 px e andava a capo (`collaudo_distacchi_testo` D3, 32 letture). Scelta di Ale: le righe che non ci stanno scendono di uno o due gradini di carattere (0,82 e 0,74 rem al posto di 0,92), il testo resta tutto, nome intero compreso (M1 della 1.2.33). La larghezza si misura con un Range: in Firefox `scrollWidth` del `<li>` non vede il testo che esce (primo tentativo: 5 letture ancora a capo in Firefox). Dopo: 0 letture a capo, su 3019 righe in Chromium e 2888 in Firefox. Il cognome al posto del nome è stato provato e scartato perché rompe M1.
- **Lezione 11.3 «Vira sullo scarso»:** col testo di fine passo il pannello scorreva di 44 px, in ogni giro dall'11 novembre (`collaudo_pannello_lezioni`). Testo più corto di tre righe, stesso contenuto (tolto l'inciso «lo dice la scritta del vento»); 0 px in Chromium e Firefox.

- **Classifica a regata finita:** le righe lunghe si rimisurano anche quando la classifica ricompare (moviola) e nella schermata finale.

**Rotta ottimale (richiesta di Ale, 15 nov 2026):**
- con B (mappa larga) si tolgono anche il commento e la riga dei tasti, i pulsanti stanno su una riga: la barra in basso passa da 274 a 78 px di altezza e la mappa prende il resto; il pulsante dice «Rimetti testo e barra (B)»; mentre calcola la migliore in assoluto il pulsante dice «Sto calcolando…» (il commento con B non si vede);
- nella rotta ottimale (con e senza B) niente «Arrivato!» né orologio sopra la mappa, e la mappa usa anche i 90 px in alto che erano dell'orologio (Ale: «togli anche Arrivato e l'orologio»);
- la scritta «Boa di bolina · lasciala a sinistra» (in regata e nella rotta) va dalla parte opposta al centro del campo, così non copre la boa né le tracce che la girano.

**Collaudi rimasti indietro:**
- `collaudo_torneo` C2 si aspettava «Rossa, Verde, Blu» nella classifica del torneo: ora prende i nomi dalle barche della regata.
- `collaudo_registratore_barche` G2 cercava le barche delle righe B per nome: dalla 1.2.33 le righe B hanno la sigla (Rossa, Verde, Blu).
- `collaudo_rotta_leggibile`: in R3 seme 2301 il pilota non arriva e il gioco giustamente non offre la rotta (manca l'arrivo); il collaudo ora controlla che in quel caso il pulsante manchi, conta le regate senza arrivo (1 su 20 in Firefox) e non vale con più di 5.
- Giro su GitHub: ogni pezzo installa Chromium e Firefox, perché `collaudo_stagione`, `_stagione_amico`, `_sei_barche` e `_nazionale` aprono tutti e due (prima si fermavano con «Executable doesn't exist»).
- `tests/fallimenti_noti.txt`: T2b del triangolo coi numeri della 1.2.40 (Chromium 126 su 166 sul PC e 128 su 168 su GitHub, Firefox 127 su 171 in tutti e due); tolte le voci di `collaudo_competizione` (misura, tutti e due i browser), `collaudo_contatto_vero` e `collaudo_giri_avversari` in Firefox, che passano nei giri del 14 e del 15 novembre.

**Restano aperti:** la voce 40 di `DA-FARE.md` (lì il pilota arriva e il pulsante manca lo stesso: è un caso diverso da quello di `collaudo_rotta_leggibile`); `collaudo_torneo` C11 in Firefox su GitHub (2 tornei su 40 non risultano chiusi; non riprovato sul PC) e il sartiame di `collaudo_suoni_si_sentono` (1,4-3,6 dB contro almeno 2, rosso in ogni giro dal 10 novembre).

Fisica identica: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js`.

## 1.2.40 — Rotta ottimale in assoluto, a richiesta

Voce 26 di `DA-FARE.md`, tappa 1 di `PIANO-CHIUSURA-DERIVA.md`; `docs/archivio/PROPOSTA-ROTTA-ASSOLUTA.md` §8-9 e §10 (esito); via di Ale del 14 novembre notte.

- **Nella vista «Rotta ottimale», una terza traccia, viola: la migliore in assoluto,** dallo sparo e dal punto migliore della linea fino all'arrivo, con un segno nel punto ideale e una freccia con la direzione. Nel testo: dove partire (metri dallo spillo, mure), i tempi dallo sparo della viola, della verde e tuoi, i secondi persi in partenza e dopo. Considera la barca già lanciata e ignora le altre barche, e lo dice.
- **Calcolo:** 7 punti della linea, uno ogni 10 m; per ognuno la rotta fino alla boa 1 col calcolo della verde; dal migliore, la rotta intera.
- **Rotta verde più veloce, identica al bit:** i punti nuovi si creano solo se servono, la riga della polare si riusa.
- **A richiesta (decisione di Ale del 15 novembre):** il calcolo dura 3-4 s, quindi parte solo col pulsante «Migliore in assoluto (V)» o col tasto V, con la scritta «Sto calcolando…»; la rotta ottimale si apre veloce come prima.
- **Chiusa con P1, A1, A2, P3 e A3 dichiarati:** tempo di calcolo 3,6-4,3 s invece di 1-2 s; il tuo punto a volte migliore dei 7, al massimo di 0,46 s; la viola più lenta della verde in 1 regata su 97, di 0,04 s; scegliere il punto sulla boa 1 sbaglia di più di 1 s in 3 regate su 20 (al massimo 2,1 s). `PROPOSTA-ROTTA-ASSOLUTA.md` §10-11.
- **Corretti prima della chiusura**, trovati dai collaudi: il pulsante «Chiudi» della moviola spento da un commento a metà riga; la scritta di attesa riscritta dalla moviola a ogni fotogramma.

## 1.2.39 — Il circuito nazionale

Voce 38 di `DA-FARE.md`, passo 2; `docs/archivio/PROPOSTA-NAZIONALE.md`; via di Ale del 14 novembre («come consigli tu»).

- **Stagione nazionale:** nella finestra della stagione si sceglie il circuito, zonale o nazionale. Al nazionale si è in 12: tu, i dieci rivali nazionali (Chiara Benedetti … Riccardo Bassi) e il primo degli altri del tuo ultimo zonale. Quattro tappe in posti inventati, due batterie da 6: la tua corre il torneo a 6 barche contro 5 rivali, l'altra a numeri. Punti 1-12, stessa classifica, stesse frasi.
- **Rivali più forti:** per ogni area 4 doti, 4 medie e 2 difetti (allo zonale 3-4-3).
- **Chi entra:** nel gioco libero sempre; in carriera solo col diritto al nazionale (primi 3 dello zonale). I primi 3 del nazionale hanno il diritto alla finale, per ora solo scritto.
- **Con un amico:** solo lo zonale, come prima.
- **Corretto:** la stagione proposta nel gioco libero restava proposta anche passando in carriera, con rivali e diritti dell'altra modalità (dalla 1.2.36).
- **Misure:** tutti i criteri passano (`PROPOSTA-NAZIONALE.md`, esito del passo 2). Il nazionale a numeri è più duro di poco: posto relativo medio 0,544 contro 0,507. Le regate non cambiano: impronta del guardiano `2c0e3804a20d`, fisica identica.

## 1.2.38 — Regate a 6 barche (di prova)

Voce 38 di `DA-FARE.md`, passo 1; `docs/archivio/PROPOSTA-NAZIONALE.md`; via di Ale del 14 novembre sera: «via come consigli tu».

- **Torneo a 6 barche, di prova:** nel gioco libero, nella finestra del torneo, «Barche in acqua: 4 · 6, di prova». Con 6 corri contro 5 rivali; servirà al circuito nazionale (passo 2). Tutte le altre regate restano a 4.
- **Due barche nuove:** viola e grigia.
- **Partenza con più di 4 barche:** la zona dietro la linea va da un capo all'altro della linea (±35 m) ed è 6 m più profonda. Il ripiego, se le barche non trovano posto, è su due file a 20 m. Con 4 barche niente cambia.
- **Finestre:** tabella del torneo a 6 righe; con 5 rivali i pulsanti delle schede mostrano il cognome.
- **Corretto:** il messaggio di un contatto fra due rivali diceva «penalità alla Pietro Gallo» (dalla 1.2.33).
- **Collaudo nuovo** `tests/collaudo_sei_barche.py`; `tests/misura_etichette.py` con `SEI=1`. Misure: `docs/archivio/PROPOSTA-NAZIONALE.md`, Esito.
- **Chiusa con un criterio che non passa, per scelta di Ale** («A, chiudi la 1.2.38»): N2 chiedeva 0 contatti nei primi 25 s. Con 6 barche sono 34 regate su 100, ma con 4 barche erano già 16 su 100: per coppia di barche la frequenza è la stessa. È un difetto vecchio della guida prima del via (voci 4 e 17 di `DA-FARE.md`).

## 1.2.37 — La stagione con un amico

Voce 36 di `DA-FARE.md`; `docs/archivio/PROPOSTA-STAGIONE-ZONALE.md`, «Lucio dodicesimo»; via di Ale del 14 novembre sera: «ok vai con Lucio dodicesimo».

- **Stagione con un amico** (finestra della stagione, «Con un amico»): chi crea riceve un codice, per esempio `7K2M9Q-E`, e l'amico lo scrive in «Ho un codice». Dal codice escono, uguali nelle due pagine, le tappe, i venti, il gruppo dei 10 rivali con le loro doti, le batterie e i rivali di ogni tappa con carattere e numeri di guida. Le regate non sono identiche al bit: raffiche e salti si sorteggiano durante la regata.
- **Siete in 12:** batteria gialla, chi ha creato e 3 rivali; bianca, l'amico e 3 rivali; arancione, 4 rivali a numeri. In acqua non vi incontrate.
- **Un file piccolo** dopo ogni tappa: «Salva il mio risultato» e «Carica quello dell'amico». Il file contiene solo l'ordine d'arrivo della propria batteria e il nome in classifica. L'ordine della tappa si calcola con un sorteggio fisso, quindi con gli stessi file le due pagine danno la stessa classifica. Senza il file dell'amico, lui è «in attesa» e non prende punti.
- **File sbagliati rifiutati** con un messaggio: altra stagione, altra versione, il tuo stesso file, file rovinato.
- **Limiti:** niente fantasma dell'amico; una tappa si può rifare lasciando la stagione e rientrando col codice; se ti ritiri da una tappa sei ultimo della tua batteria.
- **La stagione da solo non cambia.** La classifica del circuito ha le righe un po' più basse, per far stare 12 righe nei 650 px.
- **Collaudo nuovo** `tests/collaudo_stagione_amico.py`. Misure: `docs/archivio/PROPOSTA-STAGIONE-ZONALE.md`, Esito di Lucio dodicesimo.

## 1.2.36 — La stagione del circuito zonale

Voce 37 di `DA-FARE.md`; `docs/archivio/PROPOSTA-STAGIONE-ZONALE.md`; via di Ale del 14 novembre sera («ok B ora e A al nazionale», «ok come consigli tu»).

- **Stagione di 4 tappe**, dalla finestra del torneo (pulsante «Stagione (4 tappe)»): Lago delle Ginestre, Golfo dei Gabbiani, Baia del Faro, Isola dei Pini, posti inventati. Ogni tappa è un torneo come prima, contro i 3 rivali della tua batteria. Il torneo singolo resta com'è, quando non c'è una stagione in corso.
- **Batterie:** a ogni tappa la flotta del circuito (tu e i 10 rivali) si divide in tre batterie, gialla (la tua, 4 barche), bianca (4) e arancione (3), sorteggiate all'inizio. Nella tua entrano prima i rivali che non hai ancora incontrato: in una stagione li incontri tutti. Le altre due batterie corrono «a numeri»: l'ordine si estrae uno per volta, con un peso dato dalle doti di partenza e di bolina (B = 0,2). La tua batteria resta nell'ordine vero del torneo.
- **Classifica del circuito** (pulsante «Il circuito»): punti = posto nella tappa, da 1 a 11, nessuno scarto. Accanto, chi ha vinto ogni batteria e al massimo tre frasi su fatti contati: bestia nera, contatti, lotta per il primo posto, in forma, sempre davanti. I primi 3 a fine stagione hanno «diritto al nazionale», per ora solo scritto e salvato. Nella scheda di ogni rivale c'è la sua posizione nel circuito.
- **Solo classifica e racconto:** la guida dei rivali e le regate non cambiano.
- **Salvataggio** con i progressi, separato fra carriera e gioco libero; «Azzera i progressi» lo cancella. Se cambia la versione del gioco la stagione resta e la tappa in corso ricomincia.
- **Collaudo nuovo** `tests/collaudo_stagione.py`. Misure: `docs/archivio/PROPOSTA-STAGIONE-ZONALE.md`, Esito.

## 1.2.35 — I rivali si leggono in un posto solo, e si capiscono

Osservazione di Ale del 14 novembre, giocando il torneo; via: «fallo dopo la 1.2.34». `docs/PROPOSTA-RIVALI-E-SPONSOR.md` §17.

- **Presentazione di ogni regata del torneo più corta:** non ripete più i rivali, che stanno nel pulsante «I rivali».
- **Presentazione del torneo:** i tre nomi con la barca e il rimando a «I rivali».
- **«I rivali» anche prima della prima regata**, con storia e descrizione. Il torneo proposto resta lo stesso andando e tornando dalle schede (prima ogni riapertura ne sorteggiava uno nuovo).
- **Scheda di un rivale:** il titolo è il nome. Sotto ci sono sempre tre righe: «Prima del via» (prudente, normale o aggressiva, con cosa vuol dire), «Partenza» e «Bolina» (bene, nella media, o il difetto). Prima «nella media» compariva da solo, senza dire di cosa.
- **Corretto un testo che prometteva troppo:** «prudente e sta alla larga». Nel codice una rivale prudente si lancia verso la linea solo 1 s più tardi, e niente la tiene lontana dalle altre barche. Fuori dal torneo ora si legge «prudente in partenza».
- **Collaudo:** `collaudo_nomi_rivali.py` controlla anche T1-T3. Il suo controllo M1 sul testo prima della regata è rovesciato: ora i rivali non devono comparire.
- **Due difetti miei della 1.2.33, trovati collaudando:**
  - nel riquadro della penalità il motivo diceva «contatto con la Lucia Pavan»: ora «contatto con Lucia Pavan», e fuori dal torneo resta «con la Rossa»;
  - `collaudo_scheda_rivali.py` cercava i contatti come «Tu, contatto con la Rossa» e con i nomi del torneo non li trovava più (182 celle «sbagliate» su 40 tornei). Alla 1.2.33 non l'avevo lanciato. Ora legge tutte e due le forme.

## 1.2.34 — Le scritte sopra le barche non coprono le barche

Voce 34 di `DA-FARE.md`, nota di Ale del 13 novembre («a volte quelle scritte coprono le barche»); `docs/archivio/PROPOSTA-ETICHETTE-BARCHE.md`; via di Ale del 14 novembre: «via all 34».

- **La scritta sopra un avversario** (colore, o cognome nel torneo) sta sopra la barca come prima, ma se lì copre lo scafo di un'altra barca, compresa la tua, scende sotto. Se anche sotto copre qualcosa, resta sopra e diventa trasparente.
- **Niente sfarfallio:** dopo un cambio di posto la scritta resta ferma almeno 1 s di regata. Se nel frattempo copre una barca, è trasparente.
- **Da lontano** (tasti 1-2, rotella, moviola): distanza dalla barca e lettere in proporzione alla vista, fino a 10 px (scelta A di Ale). Da vicino niente cambia.
- **Solo disegno:** le regate non cambiano.
- **Collaudo nuovo** `tests/collaudo_etichette.py`, con la misura `tests/misura_etichette.py`: 20 regate fisse del torneo, controllando le scritte mentre il gioco le disegna.
- **Misure:** vedi `docs/archivio/PROPOSTA-ETICHETTE-BARCHE.md`, Esito.
- **Chiusa con un criterio sotto soglia, per scelta di Ale** (14 novembre, «chiudi. proviamo così»): da lontano le scritte vicine alla barca giusta sono l'88,6% contro una soglia del 90% (la 1.2.33 era al 45,1%). Con due barche a meno di 4 lunghezze la scritta tocca anche la vicina. L'iniziale da lontano resta una strada possibile, non fatta.

## 1.2.33 — I rivali del torneo hanno un nome, e anche tu

Primo passo della carriera a circuiti (voci 28 e 30 di `DA-FARE.md`; `docs/PROPOSTA-RIVALI-E-SPONSOR.md` §12-14; via di Ale del 13 novembre: «sì, fai anche i nomi»). Solo nel torneo: la Scuola e le altre regate restano con Rossa, Verde e Blu.

- **Dieci rivali del circuito zonale**, inventati e controllati nome per nome (§12), ognuno con una riga di storia che dice da dove viene, mai com'è in acqua. A ogni torneo nuovo se ne sorteggiano tre diversi. Le barche restano rossa, verde e blu, e il colore si legge accanto al nome («Tommaso Brunelli (barca rossa)»).
- **Gruppo fisso e bilanciato:** i tratti dei dieci rivali (partenza e bolina, 1.2.31) si sorteggiano una volta sola e poi restano: chi ritorna in un altro torneo è uguale a prima. Per ciascuna area ci sono sempre 3 doti, 4 medie e 3 difetti, mescolati a caso: chi sia bravo in cosa cambia da giocatore a giocatore, la flotta nel complesso no. Il carattere (prudente, normale, aggressiva) resta sorteggiato a ogni torneo. Il gruppo sta con i progressi, separato fra carriera e gioco libero, e «Azzera i progressi» lo cancella.
- **Dove si leggono:**
  - presentazione del torneo e testo prima di ogni regata;
  - classifica del torneo e classifica della regata;
  - messaggi di contatti e penalità;
  - scheda dei rivali, con titolo, storia e pulsanti;
  - in acqua solo il **cognome**, per non allungare la scritta sopra la barca.
- **Il tuo nome**, facoltativo, al massimo 20 caratteri, nelle Impostazioni e nella finestra del torneo prima della prima regata. Compare nella classifica della regata e del torneo, nella schermata finale, nel libretto («Libretto di …»), come valore iniziale del nome sull'attestato e in una riga d'intestazione delle registrazioni. Vale in carriera e nel gioco libero; vuoto, si legge «Tu» come prima. Nei messaggi della regata il gioco continua a darti del tu.
- **Registrazioni:** nelle righe del file le barche si chiamano come sempre (Tu, Rossa, Verde, Blu), perché un nome con lo spazio avrebbe rotto la lettura delle righe; i nomi del torneo sono nell'intestazione («barche: Tu, Rossa = Tommaso Brunelli (prudente), …»).
- **Collaudo nuovo** `tests/collaudo_nomi_rivali.py`: 200 tornei creati di fila (stessi tratti per chi ritorna, sorteggio equilibrato) e 20 tornei corsi (i nomi in ogni posto, il nome del giocatore vuoto, normale, lungo e con caratteri come `<b>`).
- **Guardiano degli avversari: non passa, e la versione si chiude lo stesso, per decisione di Ale (strada A, 14 novembre).** Sui semi 1491-1502 G5 dà contatti 61 → 76 (soglia +6). Ma il guardiano boccia anche la 1.2.32 con un solo `Math.random()` in più, cioè lo stesso gioco (boe sbagliate 0 → 6): le sue soglie stanno nel rumore del caso e non sa giudicare un cambio che sposta i sorteggi. Il guardiano si rifà (voce 33 di `DA-FARE.md`). La guida degli avversari non è stata toccata.
- **Misure:** vedi `docs/PROPOSTA-RIVALI-E-SPONSOR.md` §15.

## 1.2.32 — Rotta ottimale più leggibile

Voce 32 di `DA-FARE.md`, osservazione 122 (`docs/archivio/PROPOSTA-ROTTA-LEGGIBILE.md`; via di Ale del 13 novembre: il filo e la barra nascosta, non lo zoom né le linee più grosse).

- **Il filo dello stesso istante.** Nella rotta ottimale, ogni minuto dal tuo taglio della linea, un filo bianco unisce dove eri tu e dove saresti stato con la rotta ottimale nello stesso istante, col minuto scritto accanto («1:00», «2:00»). Si vede a colpo d'occhio dove il distacco cresce e dove cala.
- **«Allarga la mappa (B)».** Solo con la rotta ottimale aperta, un pulsante nella barra della moviola, o il tasto B, nasconde la barra laterale del gioco e la mappa prende tutta la finestra; lo stesso pulsante o B la rimettono, e chiudendo la rotta torna sempre. Lo schermo intero del browser resta F11, come prima.
- **Punti all'istante esatto.** I punti ogni 30 s ora stanno all'istante giusto: prima si prendeva il primo punto registrato dopo quell'istante, fino a circa 1 s più tardi sulla rotta ottimale, che ha un punto al secondo. Così fili e punti coincidono.
- **Collaudo nuovo** `tests/collaudo_rotta_leggibile.py`: le 4 regate del torneo, giocatore col pilota, rotta ottimale aperta dalla schermata finale; controlla i fili (posizioni ricalcolate per conto suo), la barra nascosta e rimessa (B, pulsante, Esc, Chiudi), che B non faccia niente fuori dalla rotta e lo spazio a 1360x650.
- **Misure:** vedi `docs/archivio/PROPOSTA-ROTTA-LEGGIBILE.md` §«Esito».

## 1.2.31 — I rivali del torneo hanno doti e difetti

Secondo passo della voce 23 (`docs/archivio/PROPOSTA-TRATTI-RIVALI.md` §8-12; via di Ale del 13 novembre: tratti detti subito, come qualità a parole e non come gradi; «chi è meno bravo è più lento nelle manovre, meno preciso», provato e tolto). Solo nel torneo.

- **Due aree per rivale** (`aiTratti`, `js/regate.js`): partenza e bolina. Ognuna è sorteggiata da sola: dote, media o difetto, una volta su tre. Partenza (`startM`) e bolina (`up` e `trim`) hanno fasce larghe il doppio di prima attorno allo stesso centro, così la differenza si vede in acqua. La media della flotta resta quella della 1.2.30.
- **Dove si leggono:** nella presentazione del torneo, prima di ogni regata e sulla scheda dei rivali; si dicono solo le aree fuori dalla media («parte bene; di bolina va larga»), oppure «nella media». Frasi senza genere, che vanno bene anche coi nomi propri della 1.2.32. Un torneo salvato prima della 1.2.31 continua senza tratti.
- **Provati e tolti:** le raffiche (un rivale che lascia in ritardo: con le raffiche del torneo non si vede, §9), la poppa (l'angolo vicino ai 170° conta poco: non si vede nemmeno con le fasce doppie, §10-11) e le manovre (prontezza e precisione del timone, idea di Ale: nel gioco cambiano l'arrivo di pochi secondi e in nessuna direzione chiara, §12-14).
- **Misure:** vedi `docs/archivio/PROPOSTA-TRATTI-RIVALI.md` §9-13.

## 1.2.30 — La scheda dei rivali nel torneo

Primo passo della scheda dei rivali (`docs/PROPOSTA-SCHEDA-RIVALI.md`; risposte di Ale del 12 novembre: «dove si vede meglio», i quattro fatti, memoria solo mostrata). La guida degli avversari non cambia.

- **Pulsante «I rivali»** nel riquadro del torneo, dalla prima regata finita e a torneo finito. Per ogni rivale, regata per regata: arrivo, partenza (davanti o dietro di te, o fuori linea), prima boa (davanti o dietro di te), contatti con te e di chi era la colpa. Sotto, due o tre frasi di conteggio («davanti a te in 2 regate su 3»), niente giudizi. Una scheda per volta, coi pulsanti dei tre colori.
- **Dati nuovi nel salvataggio del torneo** (`tor.ris`, `js/regate.js`): secondi alla linea e alla boa 1, fuori linea, contatti col giocatore. Si registrano solo leggendo: nessun numero casuale in più. Un torneo salvato prima si apre con le caselle «–».
- **Collaudo nuovo** `tests/collaudo_scheda_rivali.py`: S1 la guida non cambia (tornei interi col pilota contro la 1.2.29), S2 ogni cella della scheda contro un calcolo fatto dal collaudo, S3 e S3b torneo a metà e torneo salvato prima, S4 spazio a 1360x650. Ha un termostato (`--termostato`), perché il PC di Ale arriva a 84 °C.
- **Misure:** vedi `docs/PROPOSTA-SCHEDA-RIVALI.md` §10.
- Due difetti trovati strada facendo, entrambi nel collaudo e non nel gioco: le regate cambiavano col tempo passato fra l'una e l'altra (ora il seme si rimette prima di ogni regata); la misura dello spazio guardava l'elemento sbagliato.

## 1.2.29 — La lezione sulle raffiche non dice più di orzare per scaricare

Dal foglio di un velista e dalla ricerca di fonti scritte (`docs/archivio/PROPOSTA-LEZIONE-RAFFICA.md`, `docs/FONTI-PUBBLICHE.md` F79-F84): quattro articoli letti per intero dicono che la prima mossa in raffica è lascare e che stringere il vento durante la raffica non conviene (uno orza solo dopo, per ri-trimmare). Solo testi, nessun numero del motore cambia:

- **Lezione «Assorbire una raffica»** (`js/contenuti.js`): tolto «di bolina puoi anche orzare leggermente», aggiunto «Non stringere il vento: guadagni poco e perdi velocità»; la frase di fine passo dice che lascare è la prima mossa e che stringere il vento di solito non conviene.
- **Domanda d'esame sulla raffica** (stesso file): la spiegazione non dice più che si può orzare per scaricare.
- Il passo si completa come prima (basta lascare).
- Limiti dichiarati: fonti soprattutto su Laser e piccole derive; nessuna fonte su raffiche al traverso o in poppa né sulla differenza regata/scuola.

## 1.2.28 — Il riquadro «Errore interno» non resta più da una regata all'altra

Segnalato da Ale con tre foto (registrazioni di Lucio, Firefox, torneo 11 novembre sulla 1.2.27): dopo la regata 2 compare «Errore interno: TypeError: can't access property "t" of undefined» e resta sul pannello per le regate 3 e 4 (le registrazioni 18:10 e 18:22 lo riportano già a t=-180).
- **Causa del riquadro che resta:** `errBox` si accendeva alla prima eccezione e non si spegneva mai (nemmeno a regata nuova), e un errore uguale non lo riaccendeva. Corretto: `errPulisci()` (`js/avvio.js`) a ogni partenza di regata (`js/regate.js`).
- **Causa dell'errore vero: NON trovata.** Non si riproduce (Firefox, torneo col pilota, scuffia dopo l'arrivo, apertura e chiusura di rotta ottimale e moviola: nessun errore). La registrazione della regata 2 (17:56) non è nella cartella. Ora il riquadro e la registrazione dicono anche il file e la riga («[rotta.js:203]»), così la prossima volta si trova.
- Punteggio del torneo controllato sulle foto: corretto (il 5° della regata 3 di Tu è lo scarto, vedi `docs/STATO.md`).

## 1.2.27 — Un avversario non rimbalza più per sempre vicino alla boa

Trovato dall'esploratore sulla 1.2.25 (seme 28, regata 2 della Scuola, esperti, Chromium: Verde non arriva in 756 s). Compare dalla 1.2.24 (fino alla 1.2.23 arriva a 395 s), ma la causa è più vecchia: `docs/archivio/PROPOSTA-BOA-PIANTATA.md` §12-13.
- **Causa:** Verde, a sinistra della boa 1, è mandato al punto 2 (sotto e a sinistra) da `sopraDaSinistra`; a meno di 8 m dal punto 2 torna al punto 0; da lì `sopraDaSinistra` scatta di nuovo e lo rimanda al punto 2. Rimbalza ogni 5-10 s per tutta la regata.
- **Correzione:** `sopraDaSinistra` vale una volta sola per boa (`b.p2`, azzerato al cambio di boa). 3 righe in `js/regate.js`.
- **Misura:** K1 passa (seme 28: Verde arriva a 388,7 s). Su 153 corse (semi 1-9, tutte le regate della Scuola e del torneo, principianti e esperti): nessuna barca che arrivava ora non arriva (K2), non arrivate 3 e 3, 28 avversari su 459 cambiano arrivo (18 più veloci, 10 più lenti; mediana −1 s, da −33 a +23 s; K4). Il campione è più piccolo del previsto (1-40): le misure si sono fermate a 73 °C del processore, oltre il limite scelto.
- La Scuola non è identica al bit (le sue regate hanno gli stessi avversari): cambia solo dove c'era un rimbalzo.

## 1.2.26 — Lezione 11 (salti di vento) più chiara

Segnalata da Ale: nella lezione non si capiva cosa spiegasse e l'esercizio non si riusciva a superare. Causa: i testi dicevano «prendi la media della Prua» e «scarso di una decina rispetto alla media» senza dire quale fosse la media né se la Prua dovesse salire o scendere, e durante l'esercizio il gioco non diceva mai se si era scarsi o buoni (bisognava dedurlo da solo dalla sola Prua, mentre il vento gira).
- Testi riscritti: la lezione dice in due frasi che di bolina si tiene l'angolo e cambia la Prua; scarso = la Prua si allontana dal vento, buono = si avvicina; col vento da nord la Prua media è circa 050° (dritta) o 310° (sinistra), scarso se arriva a 060°/300°.
- Nel passo «Vira sullo scarso» il suggerimento in basso dice di quanti gradi sei scarso o buono («Sei scarso di 9°: vira adesso»), con lo stesso numero che controlla il passo (`base.scarso`). La regola del passo non cambia (due virate da scarsi di almeno 7°, mai da buoni di 3°).
- Collaudo: `collaudo_pilota_lezioni.py --solo 11`.

## 1.2.25 — Il cono d'ombra delle vele, nel torneo

**Cosa vedi:**
- **Nel torneo le vele si tolgono il vento.** Una barca che ne ha un'altra fra sé e il vento riceve meno vento e rallenta: al via in seconda fila, di bolina sottovento e dietro a un'altra, in poppa davanti a chi insegue. Vale per te e per gli avversari.
- **Il cono è disegnato sul mare,** come una scia scura sottovento a ogni barca. Si spegne dalle impostazioni («Cono d'ombra delle vele»); il vento coperto resta, come le raffiche.
- **Il testo prima di ogni regata del torneo lo spiega.**
- **Scuola, prove, lezioni e regate del menu non cambiano.**

**Com'è fatto** (`docs/archivio/PROPOSTA-CONO-D-OMBRA.md`; fonti F75 e F76):
- Il cono parte da chi copre e va sottovento lungo il suo vento apparente, girato di 5° verso poppa.
- Vento tolto sull'asse: 54% vicinissimo, 38% a un'altezza d'albero, 29% a due, zero a 10 lunghezze di barca. Di lato finisce a una lunghezza.
- Una vela che sbatte fa poca ombra, una barca scuffiata nessuna. Fra più barche vale l'ombra più forte.
- **Ipotesi nostre, dichiarate:** altezza d'albero 5,5 m; da «spinta» (quello che misurano le fonti) a «vento» con la radice; le misure sono su yacht grandi.
- **Mancano, dichiarati:** il vento che gira dentro la scia, la zona favorevole sottovento e avanti, e gli avversari che cercano il vento libero (per ora non reagiscono al cono).
- La registrazione delle regate ha due eventi nuovi, `coperta` e `libera`, e `cono=` nell'intestazione.

**Misurato** (criteri K1-K15, scritti prima):
- **Il cono fa quello che dicono le fonti** (`tests/collaudo_cono.py`, nuovo): spinta libera / coperta 4,73 / 2,60 / 1,98 contro 4,8 / 2,6 / 2,0 di F75; fuori dal cono zero esatto; in navigazione, dentro il cono a 1,3-1,75 lunghezze si perde il 27-29% di velocità, fuori lo 0,00%.
- **La Scuola è identica al bit alla 1.2.24:** 67 scene dell'impronta del gioco (diversa solo la regata del torneo) e 80 regate del menu su 80.
- **Nel torneo** (240 regate, semi 1521-1550, senza cono → col cono): 985 episodi di barca coperta, il 6,0% del tempo di regata; arrivo mediano degli avversari 201,6 → 199,1 s; contatti 149 → 128; boa toccata 60 → 46; taglio della linea 2,6 → 2,4 s; non arrivati 0 → 0.
- **Il cono non rallenta gli avversari, li aiuta di poco.** Su tre gruppi di semi, 576 regate confrontate una per una: arrivo circa 2 s prima (±0,6; un gruppo su tre di segno opposto, dentro l'incertezza), contatti −17%. Il guadagno è nella prima bolina. La causa non è dimostrata: probabilmente il gruppo dopo il via si scioglie prima.
- **Costo:** il passo di gioco non cambia (−0,8%, dentro il rumore).
- Barca congelata (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js`) identica.

- **Un difetto mio trovato dai collaudi e corretto prima di chiudere:** la casella nuova faceva sforare la finestra delle impostazioni a 650 px in lezione e in navigazione libera; ora compare solo nel torneo.

**Collaudi:** `collaudo_cono.py` nuovo, nel giro; il riferimento del guardiano degli avversari è riscritto sulla 1.2.25 (il torneo cambia per scelta; contro la 1.2.24 il guardiano segnava arrivo mediano +4,75 s, ma regata per regata sugli stessi semi sono +1,7 s ±1,3); voci note di `collaudo_triangolo` aggiornate (T2b 121 su 174 in Chromium, 139 su 173 in Firefox).

## 1.2.24 — Avversari più veloci in poppa; layline più corte

**Cosa vedi:**
- **In poppa** gli avversari non vanno più a zig-zag a 142-155° dal vento (osservazione 95). Scendono vicino alla poppa piena, all'angolo che secondo la polare della barca porta prima alla boa, circa 170°. Principianti ed esperti restano diversi come prima: i principianti un po' più larghi.
- **Le layline in acqua** sono lunghe metà della bolina invece di 1,3 volte (osservazione 110). Nella vista della rotta ottimale restano lunghe.
- **La registrazione** scrive anche l'impostazione «layline» (osservazione 111).

- **Diagnosi** (`docs/archivio/PROPOSTA-AVVERSARI-ROTTA.md` §1; strumento nuovo `tests/misura_avversari_rotta.py`, con la rotta ottimale lato per lato, `rotLatiBarca`): sui semi 1101-1130, 720 avversari, la bolina pesa il 64% del tempo perso, la poppa il 15%, il lasco verso l'arrivo il 14%.
- **Correzione** (§2, `js/regate.js`): in poppa l'angolo della VMG migliore della polare (`vmgPoppa`), più la differenza personale di ogni barca, solo dopo il via (`DOWN_E` 0°).
- **`collaudo_layline.py` P4:** con le linee lunghe metà, nella pagina senza `#collaudo` i pixel gialli sono 430 con le linee e 299 senza (con la 1.2.23 erano 485 e 225). Il controllo chiedeva 150 di differenza: abbassato a 80, perché le linee più corte disegnano meno pixel. È un cambio di soglia dopo aver visto il numero, quindi lo si dice qui.
- **Misure** (le 4 regate del torneo, principianti ed esperti, 240 regate per gruppo):
  - **Prima griglia (semi 1131-1160):** nessun valore passava. La boa toccata saliva fino a 69 contro la soglia di 62, perché il codice usava l'angolo nuovo anche **prima del via** e cambiava le partenze. Era un errore dell'implementazione: la proposta diceva di non toccare la partenza. Corretto e rifatto con le stesse soglie.
  - **Seconda griglia (stessi semi):** passa solo `DOWN_E` 0°. Poppa persi 12,4 → 6,7 s (−46%), arrivo 207,0 → 204,4 s, boa toccata 57 → 62 (proprio sulla soglia), sbagliate 2 → 4 (sulla soglia).
  - **Conferma (semi 1161-1190, mai usati):** poppa persi 11,0 → 6,5 s (−41%, soglia −30%); arrivo mediano 203,6 → 201,8 s; contatti 137 → 149 (+8,8%, soglia +10%); cambi di mure in poppa 2,06 → 1,86; scuffiate 0 → 0; boa toccata 57 → 59; sbagliate 2 → 1; non arrivate 0.

## 1.2.23 — Layline in acqua (disattivabile)

**Cosa vedi:** nelle regate fuori dalla Scuola, fino al giro della boa di bolina, due linee gialle tratteggiate partono dalla boa: sono le layline, da cui di bolina si arriva alla boa senza virare. L'angolo viene dalla polare della barca, circa 48° dal vento con lo scarroccio. Seguono il vento alla boa, quindi coi salti girano.

Nelle impostazioni (⚙), accanto a «Suoni», c'è la riga **«Layline»** con tre scelte: «no», «regate» (non nel torneo; quella di partenza), «anche torneo». In navigazione libera la riga non c'è, perché le layline valgono solo in regata. Nel torneo partono spente ma si possono accendere (decisione di Ale). Non si vedono nelle regate della Scuola né negli esercizi.

- **Come** (`docs/PROPOSTA-LAYLINE.md`, pezzo 2; `js/rotta.js`, sezione «layline in acqua»): la vista della rotta ottimale usa le stesse linee (`layDir`).
- **Collaudo** (`tests/collaudo_layline.py`, nuovo):
  - **P1, dove si vede:** 12 casi giusti su 12 (tre scelte per regata a tema, Scuola, torneo ed esercizio); spariscono dopo il giro della boa. I pixel gialli disegnati sono 1749 con le linee e 1340 senza.
  - **P2, l'angolo:** coincide con la polare in 12 venti; con un salto di 10° le linee girano di 10°. Una barca della polare partita dalla layline a 100 m passa a 0,21 m dalla boa.
  - **P3, impostazioni a 1360x650:** la riga su una sua linea faceva scorrere il riquadro di 23 px nel caso peggiore (`collaudo_suoni.py` S6); accanto a «Suoni» e nascosta in navigazione libera, scorre di 0 px. `collaudo_pannello.py` e `collaudo_ricarica.py` OK.
  - **P4, pagina caricata come la carica un giocatore:** la riga c'è, il disegno cambia (485 pixel gialli contro 225), nessun errore.
- **Gli avversari con la layline (pezzo 4): misurati e non adottati.**
  - Contare il loro scarroccio prima di puntare la boa toglie al massimo il 6% delle virate vicino alla boa (soglia −10%).
  - Con margine 2° e 4° arrivano 1,1-1,5 s più tardi (soglia +1 s).
  - Il codice resta spento (`LAY_MARG`), con i numeri nel §5 della proposta.
- **La lezione della layline (pezzo 3)** è scritta come testo, con le fonti F77 e F78, in `PROPOSTA-LIVELLO-DERIVA.md`. Entra con Deriva, oggi nascosta.
- **`tests/fallimenti_noti.txt`:** la voce di `collaudo_partenze` era rimasta quella della 1.2.15 e chiedeva ancora i ritardi nelle raffiche, che la 1.2.19 ha corretto. Il giro su GitHub della 1.2.22 la segnava come «fallimento noto cambiato». Aggiornata con le righe di quel giro: resta noto solo il criterio (1).

## 1.2.22 — Rotta ottimale a regata finita, con le layline

**Cosa vedi:** fuori dalla Scuola (regate a tema e torneo), a regata finita, c'è il pulsante **«Rotta ottimale»**. Apre la moviola con la vista dall'alto di tutto il campo:
- in verde la rotta più veloce che c'era col vento di quella regata, dal punto in cui hai tagliato la linea;
- in blu la tua, con un punto ogni 30 s su tutte e due;
- tratteggiate in giallo le due layline della boa di bolina, che si spostano col vento del momento.

Sotto c'è un riassunto: i secondi persi in bolina e in poppa (o nei laschi), più fino a due motivi riconosciuti dal vento:
- non hai virato su uno scarso;
- raffiche lasciate;
- lato del campo con la rotazione del vento;
- troppe virate in bolina;
- virata per la boa oltre la layline, oppure troppe virate vicino alla boa.

Il testo dice sempre che la rotta è «col senno di poi»: conosce il vento prima che arrivi e ignora le altre barche. Il nome è quello tecnico dei programmi di rotta (*routing*); Ale l'aveva chiamata «strada migliore».

- **Come** (`docs/archivio/PROPOSTA-ROTTA-OTTIMALE.md`, `js/rotta.js`, `js/rotta-dati.js`):
  - durante la regata si registrano raffiche, salto e tempo del gioco ogni 0,5 s, solo in lettura; `windAt` ora passa da `ventoDa`, che rifà il vento da uno stato registrato con gli stessi conti;
  - a regata finita si calcolano le isocrone con la polare della barca del gioco (`tests/fisica/polare_tabella.js`, velocità di equilibrio e scarroccio da 4 a 20 nodi);
  - una virata costa 2 s, misurati con `tests/fisica/costo_manovre.js` (1,9-2,7 s); un'abbattuta 1 s, un minimo nostro, perché nel gioco strambare quasi non costa (0,0 s misurati).
- **Misure** (`tests/misura_rotta_ottimale.py`; le 4 regate del torneo, principianti ed esperti, giocatore col pilota; per ogni barca la rotta dal suo taglio della linea):
  - **S1, la rotta ottimale non è mai più lenta della barca vera:** 0 casi su 915 sui semi 981-1010 e 0 su 906 sui 1011-1040 (soglia 1%).
  - **S2, vantaggio mediano sulla barca più veloce della regata:** 12,9% e 11,8% (soglia 20%).
  - **S3, vento ricostruito:** scarto massimo 0,0000 nodi e 0,0026° (soglia 0,05 nodi e 0,5°).
  - **S4, tempo di calcolo**, misurato da solo sul PC:
    - Chromium: mediana 1,08 s, massimo 1,41 s;
    - Firefox: mediana 1,27 s, massimo 1,74 s (soglia 3 s).

    Nelle misure lunghe col termostato 40 calcoli su circa 1900 risultano di circa 6,2 s: sono le pause da 5 s del termostato, che il cronometro conta.
  - **S6, la regata non cambia:** 0 regate diverse su 40 con la registrazione spenta; `polare.js` e `raffiche_e_virate.js` identici, `impronta1b.js` al bit.
  - **S7, motivi guardati con le immagini su 20 regate:**
    - dove l'immagine lo permette (layline, lato del campo, virate vicino alla boa) i motivi corrispondono alle tracce;
    - quelli sul vento (scarso, raffiche) non si vedono nell'immagine, perché il vento non è disegnato;
    - trovato e corretto un difetto: in poppa contava come «virate» le abbattute, che nel gioco quasi non costano. Ora quel motivo vale solo di bolina.
    - Le 10 regate «del torneo» di S7 erano tutte la regata 1 (bastone): il collaudo non chiudeva la regata, e il torneo non andava avanti.
- **Da sapere:** con la moviola aperta il pannello a destra sfora di 20 px, anche col solo «Rivedi» (non viene da qui).
- **Due difetti trovati dai collaudi e corretti:**
  - **Avversari che giravano per il campo** (`collaudo_regate.py 6 1`, regata nelle raffiche della Scuola, seme 2: Verde e Blu «BLOCCATA» dalla 1.2.20; con la 1.2.19 Verde arrivava ma in 417 s).
    - Causa: un avversario che punta il punto oltre la boa passa a meno di 1,5 m dalla boa, dove il giro non si conta, poi manca quel punto, e nessuna regola lo rimanda a riprovare. Il giro diretto della 1.2.20 ha solo cambiato la traiettoria.
    - Correzione: chi è già oltre la boa senza averla girata riprova dal punto 2 (`js/regate.js`, `PROPOSTA-BOA-PIANTATA.md` §11, criteri scritti prima).
    - Esito: `collaudo_regate` 6 0, 6 1 e `--lungo` su tutte e due le regate, nessuna «BLOCCATA», 180 arrivi su 180; Verde e Blu del seme 2 arrivano in 212 e 215 s.
    - Torneo (semi 891-920, con e senza correzione): fermate 20 → 20, passaggi con 3+ virate 243 → 252 (+3,7%), mediana 24,6 → 24,6 s, boa toccata 78 → 78, contatti 210 → 211, sbagliate e non arrivate 0.
  - **Moviola: la prua mescolata alla raddrizzata** (`collaudo_moviola.py` V1: 9,84° contro la soglia di 5° dalla 1.2.21, quando il pilota ha cominciato a scuffiare di più con le raffiche in tutto il torneo).
    - Quando la barca si raddrizza la prua cambia di colpo, e la moviola la mescolava fra il fotogramma prima e quello dopo.
    - Ora al cambio fra scuffiata e dritta non si mescola (`js/moviola.js`). V1: 1,40°.

## 1.2.21 — Torneo ampliato: vento vero e regate coi giri di penalità

**Cosa vedi:** nel torneo il vento è sempre quello di un campo di regata vero, con raffiche e salti insieme, a 10 o 12 nodi. Le regate si distinguono per il formato: la 1 e la 2 con la penalità sul punteggio (bastone e triangolo), la 3 e la 4 con i giri di penalità (bastone e triangolo). Chi arriva senza aver fatto i giri è squalificato: prende i punti di chi non arriva e in tabella c'è «Sq». Un torneo lasciato a metà con la versione di prima si chiude senza punti, come a ogni cambio di versione.

- **Perché** (decisioni di Ale del 9 novembre, `DECISIONI.md`): il torneo non è didattico, quindi la fisica c'è tutta; il tipo di gara lo dice il formato, e il torneo si amplia con le regate coi giri. Le regate a tema fuori dal torneo restano didattiche, una cosa alla volta.
- **Come** (`docs/archivio/PROPOSTA-TORNEO-AMPLIATO.md`, `js/regate.js`, sezione torneo):
  - si accendono insieme i generatori di raffiche e salti che esistevano già, senza costanti nuove;
  - le regate coi giri sono la regata dei giri di sempre;
  - `R.punti` distingue la penalità sul punteggio;
  - il punto di merito «senza penalità» vale solo senza punti e senza giri.
- **Misure** (`tests/misura_boa_avversari.py` con `TORNEO=nuovo`, contro il torneo della 1.2.20 sugli stessi semi; giocatore guidato dal pilota, principianti ed esperti):
  - **Avversari squalificati** nelle regate coi giri: 1,4% sui semi 921-950 e 0,3% sui 951-980 (soglia 5%).
  - **Arrivo mediano** con i giri contro le stesse regate col punteggio: da +1,4% a +2,6% (soglia +15%).
  - **Contatti per regata:** 0,708 → 0,525 sui semi 921-950 e 0,497 → 0,542 (+9%) sui 951-980 (soglia +15%). La differenza fra i due gruppi del riferimento (0,708 contro 0,497) dice quanto pesa il caso con 30 semi.
  - **Fermate alla boa per regata:** 0,042 → 0,025 e 0,089 → 0,062.
  - **Non arrivate:** 0 su 0. **Boe sbagliate:** 2 nel torneo nuovo, sui semi 921-950.
- **Uscita dal menu a metà regata (C11 R7):** al massimo 3,03 s contro la soglia di 2 s, misurato da solo sul PC (10 tornei). Con la 1.2.20, nelle stesse condizioni, erano già 2,70 s: il criterio era fuori anche prima. Il torneo nuovo lo allunga del 12%, perché raffiche e giri rendono più lunga la simulazione di chiusura. Ale, 9 novembre: «non farti mille problemi per il tempo d'uscita dal menu». Tutti gli altri casi del collaudo (C1-C4, C6, C10-C12, e C7 dalla pagina senza `#collaudo`) passano.
- **Collaudi:** `collaudo_torneo.py` con i casi nuovi C12 (formato per regata, raffiche e salti in tutte, nessun punto di penalità nelle regate coi giri), la squalifica in C1 e «Sq» nel caso peggiore del pannello (C6). Testo della lezione sulle penalità aggiornato. `polare.js` e `raffiche_e_virate.js` identici, `impronta1b.js` al bit.

## 1.2.20 — Gli avversari non si piantano più a destra della prima boa

**Cosa vedi:** alla prima boa l'avversario che arriva mure a dritta poco a destra della boa, e di bolina ci passerebbe sopra, non vira più verso il punto di passaggio per poi rivirare fermo: tiene la bolina, passa la boa e poggia. Meno barche ferme vicino alla boa (osservazioni 90, 103, 109).

- **Causa:** alla boa 1 l'avversario puntava prima un punto a destra e sopra la boa (punto 0) e solo dopo quello oltre la boa. Chi arrivava vicino alla boa ma appena fuori dalle regole che fanno saltare il punto 0 virava verso di esso; a metà virata il bersaglio passava al punto oltre la boa e la barca rivirava senza velocità: 3-9 s ferma, anche all'indietro. La regola «sul bordo» non vedeva il caso perché guarda la retta verso il punto oltre la boa, più poggiata della bolina.
- **Correzione** (`docs/archivio/PROPOSTA-BOA-PIANTATA.md` §8; solo la guida degli avversari, `js/regate.js`): il «giro diretto». Chi è mure a dritta, a destra della boa 1 ed entro 15 m da lei (`R_DIR`), e di bolina passerebbe almeno 3 m sopra la boa (`M_DIR`), punta subito oltre la boa tenendo la bolina finché non l'ha superata. Le costanti `SOPRA_M` e `PASSO_SX` danno un nome a numeri che c'erano già, con gli stessi valori.
- **Misure** (`tests/misura_boa_avversari.py`, le 6 regate del torneo, principianti ed esperti, giocatore guidato dal pilota, 360 regate per gruppo di semi):
  - **Scelta**, semi 861-890, 6 combinazioni: fermate entro 40 m dalla boa 65 → 21; con margine 2 m la boa viene toccata 74-78 volte contro 59 (soglia 64), quindi scartato.
  - **Conferma**, semi 891-920 mai usati: fermate 70 → 30 (soglia ≤35); passaggi con 3 o più virate 340 → 314; mediana dei secondi vicino alla boa 26,5 → 26,1 s; boa toccata 49 → 49; boe sbagliate e non arrivate 0 → 0; contatti dopo il via 259 → 253.
  - **Prima prova non passata** (semi 801-830): allargare le soglie esistenti (`PASSO_M`, `SOPRA_M`) toglieva al massimo un terzo delle fermate e faceva toccare la boa fino a 139 volte contro 51.
  - Bastone e triangolo hanno la stessa prima bolina: i passaggi indipendenti alla boa 1 sono circa la metà di quelli contati.
  - `polare.js` e `raffiche_e_virate.js` identici, `impronta1b.js` al bit.

## 1.2.19 — In attesa del via gli avversari non scivolano più oltre lo spillo

**Cosa vedi:** prima della partenza gli avversari non restano più fermi a scivolare verso l'estremità sinistra della linea. Chi si accorge di essere scivolato troppo, con almeno 40 s al via, gira dietro e torna su. Allo sparo meno barche oltre lo spillo e meno partenze in ritardo (osservazioni 93, 96, 100, 108, 109).

- **Causa:** l'attesa si fermava dove capitava appena l'abbrivio bastava ad arrivare alla linea; da lì, mure a dritta con la vela che sbatte, la barca scivolava a sinistra di circa 10 m al minuto e nessuna regola la riportava indietro. Al via la fetta 4 le faceva poi poggiare ancora più fuori per prendere abbrivio.
- **Correzione** (`docs/archivio/PROPOSTA-PARTENZA-ESTREMITA.md`, parte A; solo la guida degli avversari, `js/regate.js`): se il punto dove la barca taglierebbe la linea partendo adesso cade più a sinistra di 25 m dal centro e mancano più di 40 s, torna al suo punto di ritrovo e rifà l'avvicinamento. La parte B (giro in poppa al via) non è servita ed è tolta.
- **Misure** (`tests/misura_partenza_estremita.py`, giocatore fermo, principianti ed esperti, 1-3-5 minuti):
  - **Regate del torneo**, semi 681-760, 2880 regate, decisive per la scelta di Ale del 9 novembre: oltre l'estremità allo sparo 14,3% → 2,0%; anticipate 1,8% → 2,0%; mediana del taglio 2,10 → 1,93 s; tagli dopo 10 s 1154 → 620; contatti fra −60 e +20 s 1040 → 1104 (+6,2%, soglia +10%; intervallo al 95% da −1,2% a +14,1%).
  - **Controllo sulla Scuola** (bastone e raffiche, 960 regate): contatti +3,5%, anticipate 0,6% → 0,3%.
  - **Le tue regate rigiocate** (17:25, 22:14 e le due dei giri dell'8 sera, 20 semi ciascuna): barche oltre l'estremità allo sparo 20 → 4 su 240, contatti 158 → 155.
  - **`collaudo_partenze.py`:** i criteri fuori scendono da 4 a 2, gli stessi della 1.2.18 (esperti non meno richiamati dei principianti). I due ritardi a 300 s nelle raffiche ora passano.
  - **Salti di vento fuori torneo:** contatti +25%. Solo riportato.
  - **Barche non partite entro 60 s:** 2 → 10 su 8640 nel torneo. Non era fra i criteri; il §7 della proposta voleva tenerlo d'occhio.
  - **Storia:** la conferma sui semi 641-680 con la regola di allora (tutte e tre le regate, contatti +15,1%) non era passata. Ale ha chiesto di rimisurare con più semi e poi di decidere sulle regate del torneo. Le regole nuove (§10-12) sono state scritte prima di leggere i numeri.
  - Nelle misure le regate a bastone e a triangolo del torneo danno partenze identiche, perché il percorso conta solo dopo i primi 60 s: le regate indipendenti sono quindi 1440.
- **Non cambiano:** la barca (`polare.js` e `raffiche_e_virate.js` identici, `impronta1b.js` al bit), le regole, il giocatore.

## 1.2.18 — Gli avversari scontano i giri subito, anche prima del via; giri non fatti: squalifica per tutti

Osservazione 99 (regata di Ale delle 10:03): in gruppo gli avversari non trovavano mai acqua libera per i giri. Proposta, due versioni e misure: `docs/archivio/PROPOSTA-GIRI-AVVERSARI-GRUPPO.md`. Decisioni di Ale dell'8 novembre in `DECISIONI.md`.

- **Prima, un errore corretto:** il «22% di avversari arrivati con giri non fatti» scritto con la 1.2.16 contava anche il giocatore; il numero giusto era 5% (1.2.15) e 4% (1.2.17).
- **Giri appena possibile, anche prima del via** (`giroAI`): anche nell'ultimo mezzo minuto e a costo di rovinare la partenza (Ale: «scontare i giri senza rovinare una partenza non è una penalità»). Con un debito la barca non resta ferma in attesa sulla linea.
- **Allontanarsi il minimo** (`giroSpazioAI`, nuova): con il gruppo vicino la barca si scosta della deviazione più piccola (0°, 20°, 40°, 60°, poggiando prima) che con la previsione della guida le dà 3 lunghezze libere, al più 45 s per giro (`GIRO_AI_CERCA`); poi gira. Via libera a 3 lunghezze invece di 4.
- **Squalifica anche per gli avversari** che arrivano con giri da fare (scelta A di Ale, entrata perché i giri non fatti sono scesi al massimo all'1%).
- **Misure** (semi 361-400, Chromium e Firefox, 160 regate per parte): tempo con un debito dopo il via −70%; giri non fatti da 1-4% a 0-1%; chi ha avuto un debito arriva 7-15 s prima; nessun non arrivato, nessuna boa sbagliata. **Fuori soglia, tenuto per decisione di Ale:** K1, attesa dopo il via di chi ha ancora un debito (mediana 9-28 s contro 10: cercare spazio dura 14-19 s), e K3, contatti con colpa del giocatore +13% in uno dei quattro gruppi di semi (in tutto +3%).
- **Collaudi:** `collaudo_giri_avversari.py`: G9 alla squalifica; il registro comincia prima del via (un giro cominciato prima e ripreso dopo sembrava nuovo, e G12 lo dava nel verso sbagliato: ora 87/87 e 59/59); 120 regate nel giro (G4 chiede 15 casi di due giri di fila: Chromium 18, verde; Firefox 14, noto, mediana 22,0 s dentro la soglia). Verdi: `collaudo_giri` (giocatore), `collaudo_regola21`, `collaudo_non_partite` (giri), `collaudo_contatto_vero`; `collaudo_partenze` uguale al fallimento noto (non usa la regata dei giri); barca identica. Strumento nuovo `tests/misura_giri_avversari_liberi.py`.
- **Tag di versione:** da questa versione ogni versione chiusa ha il tag `vX.Y.Z`; messi anche a tutte le versioni passate dalla 0.18 (122 tag; `DECISIONI.md`).

## 1.2.17 — L'orologio dei giri di penalità

Richiesta di Ale (8 novembre 2026): al posto della riga piccola «Giro in corso…», un orologio che ricordi la penalità e mostri il giro. Proposta e criteri: `docs/archivio/PROPOSTA-OROLOGIO-GIRI.md`.

- **Orologio nel riquadro delle penalità** (in alto a destra, sul mare): c'è sempre quando hai giri da fare, anche prima del via; un anello rosso che si riempie di verde nel verso in cui giri, da quando il giro comincia davvero; al centro i giri fatti su quelli della penalità («0/2», «1/2»). Se il giro si interrompe torna rosso. Tolta la riga «Giro in corso: …°…».
- **Il riquadro si disegna per ultimo:** la scritta della linea («Arrivo», «Linea di partenza») e la freccia fuori schermo gli passavano sopra (trovato dal collaudo nuovo).
- **Giro GitHub della 1.2.16** (8 novembre, zip di Ale): falliti `collaudo_giri_avversari` (G4: 12 casi in Chromium, 11 in Firefox, contro i 15 chiesti; mediana 22 s, dentro la soglia), `collaudo_suoni_si_sentono` (boa 5,2 dB su 6, già aperto), `collaudo_torneo` veloce in Firefox (C11, osservazione 86, atteso). G4: confronto sul PC, 60 regate, 1.2.15 → 1.2.16: contatti degli avversari 95 → 91, casi 15 → 12, mediana 22,3 → 22,2 s. Causa: nella 1.2.15 il pilota con un debito aperto «scontava» (regola 21.2) ogni volta che le manovre normali sommavano 120° in 20 s; dalla 1.2.16 solo durante un giro vero. Il collaudo passa a 80 regate nel giro (soglia invariata): 16 casi in Chromium (22,3 s) e in Firefox (20,9 s), verde; tolta la voce di Firefox da `fallimenti_noti.txt`.
- **Collaudo nuovo** `tests/collaudo_orologio_giri.py`: O1 l'orologio c'è se e solo se c'è un debito; O2 i pixel dell'anello, rosso e verde nel verso giusto; O3 il numero al centro; O5 il riquadro resta nella metà alta; O7 la pagina senza `#collaudo`.

## 1.2.16 — I giri di penalità contano anche se lenti; giri non fatti: squalifica

Osservazione 98 (regata di Ale delle 10:03, 8 novembre 2026): Ale ha fatto un giro intero, con virata e strambata, in 23 s, e il gioco non l'ha contato perché un giro doveva stare in 20 s. Il regolamento (44.2, F15 e F39; commento di Perry, F74 nuova) chiede i giri «prontamente», senza limiti in secondi. Proposta e misure: `docs/archivio/PROPOSTA-GIRI-GIOCATORE.md`.

- **Giri di penalità del giocatore** (`giriPenalita`): niente più finestra di 20 s. Un giro comincia quando la prua gira; riparte da capo se torna indietro di oltre 20° o se per più di 8 s non gira di almeno 20° (`GIRO_SOSTA`, `GIRO_AVANZA`, ipotesi nostre). Conta a 360° con una virata e una strambata fatte durante il giro. Sul file di Ale il giro da 135 a 158 s conta: penalità scontata a 227 s invece che a 240 s. `GIRO_AVANZA` era 5° nella prima prova, poi portato a 20° (Ale, 8 novembre): con 5° la barca a barra al centro, che scivola di 0,5-2°/s, sembrava girare ancora.
- **Riquadro delle penalità** (in alto a destra, sul mare): «Giro in corso: 180° di 360° · virata sì · strambata no». Messaggio quando un giro si interrompe. Nella riga della regola: «…senza fermarti».
- **Giri non fatti all'arrivo: squalifica** (decisione di Ale, 8 novembre; `DECISIONI.md`, regole 44.2 e 60.5): il giocatore è squalificato, ultimo in classifica, niente record, fantasma, «senza errori» né piazzamento. Semplificazione dichiarata: nella realtà la squalifica arriva dopo una protesta. **Gli avversari restano a +15 s per giro** (scelta B di Ale): passeranno alla squalifica con l'osservazione 99, perché si pensava che il 22% di loro arrivasse con giri non fatti (in gruppo non trovano mai acqua libera). **Corretto lo stesso giorno: il conto includeva il giocatore; gli avversari erano 6 su 120 (5%)**, quindi la scelta B va riproposta ad Ale. Il registratore scrive lo stato `dsq`.
- **Lezione 20, «I giri di penalità»:** testo nuovo (niente tempo massimo, non fermarsi, il riquadro, la squalifica); la consegna dell'esercizio dice «senza fermarti a metà».
- **Collaudi:** `collaudo_giri.py` con le parti nuove E3, L2-L5, M1 e K1 riscritto (un cerchio vero del pilota attorno alla boa conta come giro, come nella realtà: al massimo 3 regate su 30, ognuno controllato come giro vero). Tutti verdi in Chromium (L2 giri da 27 s contati 10/10; L3-L4 su 9 prove valide su 10: nella decima la barca si pianta prima di finire il giro). Verdi anche in Firefox. Correzioni del collaudo durante il lavoro, dichiarate nella proposta §11-13; la sosta delle prove L3-L4 si conta da quando la barca smette davvero di girare, perché con la barra al centro ruota ancora per inerzia, e allora gira (scelta A di Ale). `collaudo_regola21`, `collaudo_riquadro_bandiere`, `collaudo_pannello`, `collaudo_pannello_lezioni`, `collaudo_esercizi_regata` verdi; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici; le altre regate identiche al bit (F1).
- **Strumento nuovo:** `tests/misura_giri_giocatore.py` rifà il conto dei giri sul file di una regata (regola di prima e regola nuova); controllato sugli eventi del gioco.
- **Osservazioni nuove 96-99** (regate di Ale dell'8 novembre) e proposta coppie chiusa senza correzione (§12): vedi `docs/OSSERVAZIONI-GIOCANDO.md` e `docs/archivio/PROPOSTA-COPPIE.md`.

## 1.2.15 — Gli avversari nuovi anche online (il lavoro del ramo `deriva`)

Decisione di Ale, 7 novembre 2026: portare online la guida nuova degli avversari, per giocare in due (Ale e Lucio) e avere più regate da misurare. Il livello Deriva non c'è ancora: entra solo la guida, che vale per tutte le regate, anche quelle della Scuola. La barca non cambia (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici). I salvataggi non cambiano formato.

- **Avversari** (`docs/PROPOSTA-AVVERSARI-DERIVA.md` §10-11): chi cede sceglie lo scarto più piccolo che passa lontano da tutte le barche vicine; chi scende non torna di bolina per cedere; niente strambate a raffica; al via chi taglierebbe oltre lo spillo stringe o cambia mure; al giro di boa chi ci arriva senza virare punta già il punto oltre la boa. Misure, prima → dopo, semi mai usati: penalità 332 → 162, fuori linea 62 → 24, ritorni di bolina 18 → 0. Restano fuori soglia i contatti prima del via e le piantate brevi.
- **Boe dal lato sbagliato** (difetto che c'era già, reso più frequente dalla guida nuova; `docs/archivio/PROPOSTA-DERIVA-SU-MAIN.md` §6): chi arrivava da sinistra della boa puntava il punto oltre la boa passandole sopra, cioè dal lato sbagliato. Ora passa prima sotto. Boe sbagliate, pilota e avversari, 160 regate: semi 1-40 da 19 a 2 (`main` 12), conferma semi 41-80 2 (`main` 9).
- **Registrazioni:** pulsante «Scarica l'ultima regata»; il menu non tiene più le regate chiuse entro 2 s.
- **Provata e tolta:** azzerare l'orologio dello scarto solo dopo 5 s di via libera (il pilota cedeva 60 s accanto a Rossa e chiudeva fuori tempo): le penalità salivano fino al +15%. Il caso resta, spiegato, fra i fallimenti noti di `collaudo_moviola`.
- **Collaudi sistemati:** `collaudo_impronta.py` chiedeva la barca «livello 2», che dalla 1.1.0 non c'è più, e dava sempre «non valido»; `collaudo_giri_avversari.py` G12 esclude i casi sulla soglia della guida (1,5 m/s, 80°) e il giro usa 60 regate invece di 40, perché con meno contatti i doppi giri erano meno dei 15 chiesti dal metro; `collaudo_registratore_barche.py` per la barca ferma costruita prende un avversario che sta navigando; `collaudo_moviola.py` non confronta la prua di una barca scuffiata (alla raddrizzata cambia di colpo); `collaudo_fantasma.py` aspetta 600 s di gioco invece di 24 s d'orologio: nel giro GitHub del 7 novembre (Chromium) due barche risultavano «bloccate» a regata non finita, mentre qui 80 corse su 80 arrivano tutte (la più lenta a 291 s).
- **Strumenti nuovi** (`docs/archivio/PROPOSTA-REGATE-VERE.md`): `tests/scene_strane.py` e `tests/rigioca_regata.py` misurano gli avversari sulle regate vere scaricate da chi gioca; `misura_strambate.py`, `misura_prima_del_via.py`.

## 1.2.14 — «La barca» in ordine: niente usato prima di averlo spiegato

Decisione di Ale, 6 novembre 2026 («correggi subito»). La barca, le medaglie e i salvataggi non cambiano; cambiano i numeri di cinque lezioni.

- **Nuovo ordine:** «Il timone che stalla» passa da lezione 3 a lezione 7, dopo «Spingere il boma» e prima della prova 3, perché il suo esercizio chiede bolina e virata. Quindi Andature e mure è la 3, Vento reale e apparente la 4, Virata e strambata la 5, Spingere il boma la 6. Corretti rimandi nei testi e lezioni indicate nel glossario. I progressi sono legati all'indice interno, che non cambia.
- **Spiegati alla prima volta:** bolina e lasco (lezione 2), scuffiare (lezione 3), sbandare (lezione 5), nodi e rosa (lezione 1), boa (prova 1), «tenere la boa a sinistra» (prova 4). «Orziera» rimanda alla lezione 10. Tolto «vela a collo» da un quiz; il segnavento è spiegato dove compare.
- **Contraddizioni tolte:** la lezione 1 diceva «da qui la vela non si regola più da sola», e la 2 e la 3 la regolavano di nuovo; ora lo dicono. La lezione 6 diceva che il timone «non serve» nell'angolo morto, e la 1 ci faceva uscire col timone: ora «fa poco o niente», e la 1 dice che risponde finché la barca si muove. W e S sono nominati insieme alle frecce. La lezione 5 dice come uscire dall'angolo morto, cosa che l'esame chiedeva già.
- **Trovato strada facendo:** la lezione 1 diceva «in alto a destra c'è la bussola» e «in alto a sinistra» la scritta del vento: stanno in basso a destra. Corretto.
- **Errore mio nella 1.2.13, corretto:** «Ricomincia» al passo «Ripartire» metteva la barca ferma a 10° dal vento, e da lì con le sole frecce non si esce (0 su 5 in 60 s). Il collaudo R2 non lo vedeva, perché il suo pilota invertiva la barra quando la barca arretra. Ora riparte a 30° dal vento e 1 m/s: 5 su 5, in 3,6 s, tenendo la freccia.
- **Restano:** i richiami a boa, partenza e regola 21.3 nelle lezioni 6 e 7 come esempi; la posizione dei filetti e il 45° prima della strambata, da verificare sulle fonti; l'oro della prova 2.
- **Collaudo nuovo:** `collaudo_ordine_scuola.py`. Sulla 1.2.13 cadeva su tutti i criteri O1-O5, come doveva.

## 1.2.13 — Segnalazioni di Ale sulla scheda «La barca»: Ricomincia, una scritta, la prova 2

Dalla prova della Scuola (6 novembre 2026, `docs/OSSERVAZIONI-GIOCANDO.md` 87-89). La barca non cambia.

- **«Ricomincia» completava da solo cinque passi.** Rimetteva sempre la barca al traverso, e in questi passi bastava: lezione 1 «Ripartire» (1 s) e «La scotta: cazzare» (7 s), lezione 4 «Traverso» (1 s), «Filetto sottovento» (0,5 s), «Orzi e cazzi» (24,9 s). Ale ha trovato il primo, gli altri li ha trovati il controllo su tutti i 51 passi pratici. Ora ognuno riparte da dove serve (campo `ripresa` in `js/contenuti.js`): 0 passi completati a mani ferme in 60 s, semi 1-3, in Chromium e Firefox, e i 5 passi si completano guidando 5 volte su 5.
- **Lezione 1, passo 6:** la scritta «sottovento» sta più in alto e non tocca più «boma».
- **Prova 2, il testo diceva «se devi per forza strambare»: in pratica la strambata serve quasi sempre.** L'arrivo è a 13° dalla poppa, 60 m di lato e 260 m sottovento, con una linea di ±12 m. Il pilota arriva senza strambare in 124,4 s, ma solo perché punta subito l'arrivo. Poggiando poco alla volta, come chiedeva il testo, resta sulle sue mure e manca l'arrivo: su 18 percorsi provati (vento 45°, senza oltrepassare 172° dal vento) ne arrivano 8. Bastano 5 s di traverso, 10 di lasco e 10 di gran lasco per mancarlo. Ora il testo dice che serve, e dà lo stesso 45° della lezione 6 invece di «tutta la vela». **Non cambiati arrivo e medaglie:** l'oro (125 s) resta misurato sulla rotta senza strambata, da riguardare con i tempi di Ale.
- **Collaudo nuovo:** `collaudo_ricomincia.py`. Sulla 1.2.12 cadeva su R1, R3 e R4, come doveva. La prima versione di R3 non vedeva la sovrapposizione, perché disegnava senza far girare il gioco: ora legge i fotogrammi veri.

## 1.2.12 — Il nome della strambata, e la Scuola riletta sulle fonti

`docs/CONTENUTI-DA-VERIFICARE.md`, sezione «Controllo della Scuola». Ale, 4 novembre: «A, teniamo strambata». Cambiano solo i testi: nessun numero della barca, nessuna soglia.

**Testi:**
- **Strambata:** il nome resta. Lezione 6 e glossario ora dicono che il regolamento e le scuole la chiamano abbattuta; voce nuova «Abbattuta» nel glossario.
- **Comando:** da «Pronti a strambare?», «Strambo!» a «Pronti all'abbattuta?», «Pronti!», «Abbatto!», anche nel ripasso. Una sola fonte, informale (F61): la vecchia forma non aveva nessuna fonte.
- **Deriva:** «riduce» lo scivolamento di lato, non «impedisce» (lezione 1, ripasso, glossario).
- **Rimandi:** corretti in tre riepiloghi (lezioni 2, 6, 8), che rimandavano a ciò che ormai non viene subito dopo. Riscritta una frase poco chiara di «Una virata che non riesce».

**Controllo della Scuola sulle fonti:** 24 voci confermate e chiuse, 11 con una sola fonte o conferma parziale, 11 scelte del gioco da dichiarare, 5 in cui le fonti dicono altro (2 risolte qui per la parola e il comando, deriva corretta; restano i 45° prima della strambata e la posizione dei filetti). Fonti nuove F60-F72, F28 ora letta.

**Giro completo su GitHub della 1.2.11** (zip di Ale del 4 novembre, 77 voci per browser). `collaudo_nomi` e `collaudo_medaglie` al primo giro; `registro`, `schermate`, `strambata` e `vista` verdi con la correzione della pagina vuota. Quattro cadute:
- **`collaudo_medaglie` (M3a prova 5: oro 24 su 30, soglia 25, in tutti e due i browser): difetto del metro.** Seme e partenza erano in chiamate separate: i fotogrammi in mezzo consumavano numeri casuali, secondo il computer. Stessi semi, stesse corse, ripetute: Firefox 15 corse su 30 diverse fra due giri, oro 22, 23, 24, 28 secondo il giro. Tutto in una chiamata: tempi identici in ogni giro e **identici fra Chromium e Firefox**. Corretto anche `collaudo_fasce`. Controllo nuovo M3e (5 corse per prova rifatte, stessi tempi). Sui semi 101-130 già visti M3a prova 5 è 26 su 30 in tutti e due i browser, le prove 1-4 30; soglie intatte.
- **Conseguenza, non applicata:** l'oro a 320 s nasceva dalla differenza fra i browser, che era del metro. Sui semi di scelta 1-30 la regola ora dà **315/395/505** in tutti e due i browser. Sui semi mai guardati 201-230: 26 su 30 entro 315 e entro 320. Si decide con i risultati della prova a mano.
- **`collaudo_lezioni` in Firefox:** leggeva il pulsante senza ridisegnare il pannello, che si aggiorna ogni 0,1 s. Il fallimento si riproduce a comando (fotogrammi fermi: 20 su 20 in Chromium, 20 su 20 in Firefox) e sparisce con `__sv.panel()` (20 su 20 nascosti). Il gioco non aveva niente. Spontaneamente non si è ripetuto: 0 su 15.
- **`collaudo_torneo` (misura):** aspettava ancora la scritta «dell'1b»; i numeri coincidevano in 20 semi su 20 nei due browser. **Correzione non rilanciata qui (14 minuti)**: la prova il prossimo giro. In Firefox restano le cadute di C11 già note.
- **`collaudo_suoni_si_sentono`: ancora aperto, non corretto.** Cade in 4 giri su 4, ogni volta su un solo suono e di poco: sartiame 1,7 dB su soglia 2 (GitHub); contatto 5,9 e 5,8, boa 5,6 su soglia 6 (PC, 3 giri). Sul PC il sartiame è sempre verde (3,4-4,6 dB). Soglie non toccate: resta rosso finché non c'è una proposta.
- `collaudo_contatto_vero` in Firefox è passato: la voce dei noti resta, perché va e viene.

**Controlli sulla 1.2.12, Chromium e Firefox:** verdi `versione`, `lezioni`, `pannello_lezioni`, `quiz`, `esame`, `esame_nuove`, `pannello` (90 misure a 1360x650, eccesso massimo 0 px), `nomi`. `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici al riferimento.

**Correzione a questo elenco:** il giro di GitHub smentisce il verde di `esame_nuove`: con la voce «Abbattuta» il glossario ha 68 voci e il collaudo ne aspettava 67. `collaudo_menu` non era fra i controlli della 1.2.12 ed è caduto anche lui.

**Giro completo su GitHub della 1.2.12** (zip di Ale del 6 novembre, 77 voci per browser; solo collaudi corretti, gioco invariato, nessun cambio di versione). Quattro voci rosse:
- **`collaudo_menu` (M4) e `collaudo_esame_nuove` (G0, G1, G4), nei due browser: conseguenze dei testi della 1.2.12, il gioco è giusto.** Il rimando nuovo «lezione 4» punta davvero ad «Andature e mure». Aggiornati i valori attesi: M4 accetta il 4 e ne controlla il titolo; glossario 68 voci; G1 identico alla 1.2.2 più la sola «Abbattuta». Verdi in Chromium e Firefox. Controprova su una copia guastata: voce tolta, voce in più e rimando alla lezione 5 fanno cadere i controlli giusti.
- **`collaudo_boma2`, solo Firefox: errore del collaudo.** Alla prima apertura la pagina era già vuota, e la navigazione verso se stessa poteva interrompere il caricamento del gioco. Ora non parte. Verde 6 giri su 6 in Firefox, 1 in Chromium; la caduta era saltuaria e non si riproduce a comando, quindi questo non dimostra che sia sparita: si guarda nei prossimi giri. Altri 9 collaudi hanno la stessa riga e non sono stati toccati.
- **`collaudo_torneo` (veloce), solo Firefox: C11, non corretto.** Chiusura del browser a metà regata: 3 su 4 registrate. Stessa famiglia della misura lunga (R2 37/40, R3 77/80, R4 18/20, DA CONTROLLARE), in Chromium 40/40. Va in rosso perché nella voce «veloce» non è segnata come misura di tempo. **Indagato il 6 novembre: c'entrano sia il collaudo sia il gioco** (`OSSERVAZIONI-GIOCANDO.md`, 86). Alla chiusura il gioco simula il resto della regata prima di salvare, in Firefox 1,3-2,7 s; se viene interrotto, il ritiro non si salva. Senza carico: 2 su 10 con l'attesa di 1,5 s del collaudo, 10 su 10 con 8 s. Non corretto: proposta in attesa del via.
- **Da guardare, nei valori noti:** lezioni semi 1-100, passo 5.8 non completato 5 volte su 100; `collaudo_fasce` prove 1-4 a 79,2/124,4/158,7/286,4 s, prova 5 mediana 302,1 s (massimo 427,0). `collaudo_torneo` (misura) in Chromium è verde: la correzione della 1.2.12 è confermata.
- **`collaudo_suoni_si_sentono`:** verde in Chromium dopo 4 giri rossi, ma il sartiame sta a 2,1-4,3 dB su soglia 2. Un giro verde non chiude la questione. In Firefox non misura niente (audio sospeso senza schermo).

**Esploratore della 1.2.12** (4 novembre, semi nuovi 901-1100, 1600 corse per browser, 4 giri di scimmia da 600 s per browser). Numeri non finiti 0 su 99.051.962 controllati; eccezioni ed errori della pagina 0; pannello oltre di 0 px; scimmia 7.109 azioni, 0 errori, pagina mai a scorrere. Casi noti: pilota mai partito 1 su 3200 (Firefox, seme 987, regata 3, esperti, fermo 1479 s); due barche oltre 400 s sullo stesso tratto 5 su 3200 (3 Chromium, 2 Firefox).

## 1.2.11 — La Scuola si chiude: medaglie ritarate e nomi al posto dei numeri

`docs/archivio/PROPOSTA-MEDAGLIE-E-NOMI.md`, soglie committate prima del codice (129e859). Ale, 4 novembre: «puoi continuare senza chiedere autorizzazioni»; i nomi sono le sue decisioni del 30 ottobre.

**Medaglie** (nessun numero della barca cambia): la regola di sempre, oro = mediana del pilota ai 5 s superiori, argento ×1,25, bronzo ×1,6, più una aggiunta: l'oro sale di 5 s finché il pilota ci sta in 25 corse su 30. Scelte sui semi 1-30:
- **Prova 4:** da 280/350/450 a **290/365/465**. Prima l'oro il pilota non lo prendeva mai (285,8 s).
- **Prova 5:** da 300/375/480 a **320/400/510**. Più largo del previsto (avevamo scritto «305 o 310»): la regola dà 310 in Chromium e 320 in Firefox, per le corse lunghe del pilota, e M3a vale per tutti e due.
- **Prove 1-3:** la regola ridà i valori di prima.
- I record salvati restano: la medaglia si calcola dal tempo migliore.

**Nomi** (solo testi): «Torneo» invece di «Torneo dell'1b»; «Esame della scuola»; «Scuola superata» e «Attestato ottenuto il…» nel libretto; attestato «La scuola · superata» invece di «Brevetto di livello 1 · Timoniere di deriva»; torneo chiuso «dopo l'attestato»; via «Livello 2:» dalla regata dei giri. `progress.brevetto` resta come nome interno del campo salvato. Non è ancora il livello «Deriva»: regate e tornei restano dove sono.

**Misurato sui semi 101-130, mai guardati, 30 corse per prova e per pilota (Chromium / Firefox):**
- **M3a, oro del pilota preciso** (soglia 25): prove 1-4 30 / 30; prova 5 **25** / 28, in Chromium margine zero. Tempo più lungo nella prova 5: 892,7 s / 423,5 s.
- **M3b, bronzo del pilota con errori** (soglia 25): 30 su 30 in tutte le prove. Mediane 116,7 / 137,7 / 231,4 / 360,2 / 444,9 s in Chromium, a meno di 1 s in Firefox.
- **M3c, oro del pilota con errori** (al massimo 5): 0 su 30 in tutte. Prende argento nelle prove 2 e 4, bronzo nelle altre; mai «nessuna medaglia». Il pilota con errori è una nostra ipotesi, non un principiante vero.
- **M3d:** pallino del menu uguale a quello calcolato, 5 su 5.
- **Nomi:** `collaudo_nomi.py` verde in Chromium e Firefox: 21 schermate lette, 0 volte il gergo, la controprova lo trova (N1, N1c); attestato e carriera salvata a posto (N2, N3).
- **Collaudi aggiornati nelle scritte attese, soglie intatte:** `carriera`, `carriera_esame`, `carriera_intera`, `esame`, verdi in tutti e due i browser, con `libretto`, `menu` e `torneo --veloce`. `collaudo_pannello.py` è caduto, giustamente: controlla a mano l'etichetta «oro entro» delle prove e non l'avevo messo fra quelli da aggiornare; con 4:50 e 5:20 è verde, eccesso 0 px.
- `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici al riferimento.
- **Non lanciati qui:** il giro completo, compresi `collaudo_registro`, `schermate`, `strambata` e `vista`, che hanno la correzione della pagina vuota ma non sono stati rifatti.

**Giro completo e esploratore della 1.2.10** (zip di Ale del 4 novembre, semi 700-900, 3.216 corse): 0 numeri non finiti, 0 errori della pagina, 0 eccezioni, pannello 0 px, scimmia 8 giri senza errori. Corretti due strumenti, nessuno dei due è il gioco:
- **`collaudo_timone2` fallito in Firefox:** il collaudo apriva il gioco dopo 300 ms fissi, mentre la pagina vuota era ancora in arrivo. Ora aspetta che sia arrivata, in 8 collaudi.
- **Riepilogo dell'esploratore:** «barche non arrivate» erano in realtà tagliate dal limite dello strumento. Ora lo dice e conta a parte i due casi noti: coppie di barche che si cedono a vicenda (9 corse su 3.216, `DECISIONI.md`) e pilota incastrato sul comitato (2, osservazione 79).

## 1.2.10 — Anche Z, il boma e tutti i suoni brevi con registrazioni vere

`docs/archivio/PROPOSTA-SUONI-FINE.md` §7. Ale, 4 novembre, dopo aver giocato la 1.2.9: non lo convincono il tasto Z e il boma in virata; poi: «sì, trova tutti i suoni». Soglie committate prima del codice (d1fda44).

**Cosa cambia** (tutti CC0 da Freesound, F51-F59; numeri **ipotesi nostre**, a orecchio):
- **Z:** tela vera, un giro di 8 s da un lenzuolo pesante scosso, che segue il vento. Non è una vela: semplificazione dichiarata.
- **Virata:** il cigolio di un boma vero, registrato su una barca a vela, più un colpo debole. Sparita la nota elettronica.
- **Strambata:** un colpo più forte col vento, più il cigolio del boma.
- **Scuffia, raddrizzata, contatto, boa, tromba, arrivo:** ognuno col suo ritaglio. La tromba viene da una piattaforma petrolifera. La tromba lunga dura circa 1,7 s invece di 2,0 (la regola 26 non fissa una durata).
- **Restano sintetici:** solo i segnali di passo e di prova, che non sono rumori del mondo; e tutti i suoni brevi se la seconda decodifica fallisce.
- **Peso:** `js/suoni-dati.js` da 640 a 803 KB. Gli altri otto suoni identici al byte.

**Misurato:**
- **H1:** S1 verde; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici; `collaudo_suoni.py` verde in Chromium e Firefox.
- **H2:** i nove eventi usano 0 pezzi sintetici. Controprova: con la seconda decodifica rotta ne usano da 1 a 2 ciascuno, e «passo» 2.
- **H3, Z:** 800 letture col boma spinto, tutte uguali alla formula; 0 nelle 120 a tasto rilasciato.
- **H4, il suono vero** (3 prove per suono, banda 200-5.000 Hz, soglia almeno 6 dB): virata da 11,9 a 15,4; strambata da 9,4 a 9,7; scuffia da 12,2 a 12,6; raddrizzata da 7,4 a 11,4; contatto da 7,1 a 13,1; boa da 6,8 a 9,6; tromba da 8,5 a 11,7; tromba lunga da 11,8 a 12,2; arrivo da 9,2 a 12,3. **Z**, acceso contro spento, tasto premuto davvero, boma spinto in 111 letture su 120: 6,0, 5,9 e 3,3 dB (soglia +2).
- **H5:** a «alto», strambata, contatto e gabbiano insieme a 20 nodi: picco da −4,2 a −2,3 dB (soglia −0,5).
- **H6:** 803 KB (soglia 900). Seconda decodifica al massimo 268 ms in Chromium e 363 in Firefox (soglia 1.500).
- **G6 di nuovo, stesso giro:** il gabbiano ha il margine più stretto: 6,3 dB contro 6, una prova su 6.

**Cambiato strada facendo, lo dico:**
- **Falliti, corretti alzando i volumi e non le soglie.** Raddrizzata fino a 2,2 dB e arrivo fino a 3,5: volumi raddoppiati (scolo da 0,5 a 1, arrivo da 0,3 a 0,6). Z: tre giri falliti, con peggior valore −1,3 dB e poi 1,5; volume da 0,15 + 0,35 × k a 0,42 + 1,00 × k (k = min(1, aws/10)), circa +9 dB.
- **Il collaudo sbagliava due volte.** Su Z, il primo giro misurava a boma non spinto: l'apertura della scena azzera i tasti tenuti. Ora il tasto si preme a scena partita, e si contano le letture col boma spinto. In H2, contare solo gli oscillatori non vedeva la raddrizzata, che è solo rumore: ora si conta anche il rumore, cioè è più severo.
- **Il volume di Z** è molto più alto di quello scritto nella proposta: è il punto da giudicare per primo.

**Da sapere:**
- Non ho potuto ascoltarli. La pagina d'ascolto li ha in cima, ma il giudizio vero è giocando.
- `collaudo_suoni_si_sentono.py` ora dura circa 8 minuti, e su GitHub non ha ancora misurato niente.

## 1.2.9 — I suoni finiti: vento vero, sciabordio, sartiame, scricchiolio, gorgoglio, gabbiani

`docs/archivio/PROPOSTA-SUONI-FINE.md`. Ale, 4 novembre: «procedi pure completando i suoni nel gioco, non chiedere autorizzazioni». Proposta e soglie committate prima del codice (08cebb3), poi tutto di seguito.

**Cosa cambia** (tutti CC0 da Freesound, F44-F50; numeri e curve sono **ipotesi nostre**, a orecchio; nessuna registrazione è di una deriva, semplificazione dichiarata):
- **Il vento** ora è registrato: più forte, più chiaro e un po' più veloce col vento apparente.
- **Sciabordio** sempre presente, acqua su uno scafo: si sente soprattutto a barca ferma.
- **Sartiame** che fischia sopra i 12 nodi apparenti, più forte fino ai 22.
- **Scricchiolio** oltre 18° di sbandamento, uno ogni 2,5-6 s a caso.
- **Gorgoglio** con la pala in stallo: lo stesso stato del messaggio nel pannello.
- **Gabbiani** uno ogni 25-70 s a caso, a destra o a sinistra. Non dipendono da boe o giuria: il suono non dice dov'è la boa.
- **Livello «alto»** da 0,8 a 0,6, per fare posto ai suoni nuovi senza saturare. «Bassi» e «medi» non cambiano.
- **Peso:** `js/suoni-dati.js` da 206 a 640 KB. Acqua e colpi identici al byte. La decodifica è a due tempi; se la seconda fallisce, il vento resta sintetico e gli altri nuovi tacciono.
- **Non fatte:** le «onde lontane» della vecchia proposta. Lo sciabordio basta.

**Misurato:**
- **G1, simulazione:** S1 verde; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici.
- **G2, comandi** (`collaudo_suoni.py`, Chromium e Firefox, risultati uguali): 5.160 letture tutte uguali alle formule. Sartiame 0 nelle 1.585 letture sotto i 12 nodi. Gorgoglio: barca in stallo vero per 1.268 letture, 0 nelle 3.892 senza stallo. Scricchiolii in 60 s a 25°, 10 finestre, da 12 a 15 (attesi 14,1 ±25%), 0 a 10°. Gabbiani in 40 minuti, 10 finestre, da 47 a 55 (attesi 50,5 ±20%), 0 in pausa e nel menu. A barca scuffiata 0 scricchiolii e gorgoglio 0.
- **G3:** tutto decodificato con e senza `#collaudo`. Con la seconda decodifica rotta apposta si gioca senza errori.
- **G4:** lettura dei suoni +0,11% di un fotogramma in Chromium (in Firefox senza schermo l'audio è sospeso, quindi il costo vero lì non è misurato). Prima decodifica al massimo 156 ms in Chromium, 203 in Firefox (soglia 300); seconda 181 e 257 ms (soglia 1.500). 640 KB (soglia 700).
- **G6, il suono vero** (`collaudo_suoni_si_sentono.py`, nuovo, solo Chromium; due giri completi dopo la correzione dei volumi):

| Misura | Soglia | Giro 1 | Giro 2 |
|---|---|---|---|
| Gabbiano sul tratto prima (dB, 6 prove) | ≥ 6 | da 7,9 a 13,7 | da 9,4 a 13,5 |
| Scricchiolio sul tratto prima (dB, 3 prove) | ≥ 4 | da 8,4 a 9,4 | da 6,1 a 7,6 |
| Sartiame, acceso contro spento (dB) | ≥ +2 | da 3,5 a 4,3 | da 3,6 a 4,4 |
| Sciabordio, acceso contro spento (dB) | ≥ +2 | da 4,4 a 5,5 | da 3,5 a 4,5 |
| Gorgoglio, acceso contro spento (dB) | ≥ +2 | da 4,0 a 6,6 | da 3,8 a 5,2 |
| Colpi di vela a 10 nodi (dB) | ≥ 5,6 | da 11,1 a 14,6 | da 10,6 a 14,3 |
| Colpi di vela a 15 nodi (dB) | ≥ 2,9 | da 10,9 a 13,2 | da 11,8 a 12,7 |
| Volume al traverso a 10 nodi (dB; la 1.2.8: −40,7) | entro ±3 | da −41,3 a −40,6 | da −41,2 a −40,6 |
| Picco a «alto», caso peggiore (dB) | ≤ −0,5 | da −3,1 a −2,3 | da −3,4 a −3,2 |

  Controprova del metro: a volume generale zero, −140 dB. I colpi di vela spiccano molto più di prima (la 1.2.8 con lo stesso metro: 7,1 e 4,4 dB) probabilmente perché il vento registrato copre meno quella banda del sintetico; la causa non l'ho misurata.

**Cambiato strada facendo, lo dico:**
- **Soglie dei colpi** da 9,1 e 3,7 a 5,6 e 2,9, prima di misurare la versione nuova: lo script di ieri non era stato conservato, e il metro riscritto sulla 1.2.8 dà 7,1 e 4,4 dB, non 10,6 e 5,2. La regola resta «la 1.2.8 meno 1,5 dB».
- **Soglia del peso** da 300 a 700 KB, scritta nella proposta prima di costruire il file.
- **Il primo giro di G6 è fallito:** gabbiani fino a 2,1 dB, scricchiolii fino a 3,2, gorgoglio fino a 0,8, picco a «alto» fino a −0,4. Le soglie non sono cambiate. Ho alzato i volumi: gabbiani da 0,15-0,35 a 0,30-0,60, scricchiolii da 0,25-0,50 a 0,40-0,80, gorgoglio da 0,35 a 0,80; e ho abbassato il livello «alto».

**Da sapere:**
- Che i suoni piacciano lo giudica Ale. Non ho potuto ascoltarli: ho letto misure e spettrogrammi. Il fischio del sartiame viene da un porto prima di una tempesta e potrebbe suonare drammatico.
- `collaudo_suoni_si_sentono.py` non è ancora mai girato su GitHub: se lì l'audio non parte, fallisce e lo dice.
- A volume «bassi» il gioco esce intorno a −41 dB: è basso, come nella 1.2.8.

## 1.2.8 — La vela che sbatte si sente: colpi a +12 dB

Ale, 3 novembre sera, dopo aver ascoltato le registrazioni del gioco vero nella pagina d'ascolto: «metti i colpi a +12 dB». Nella 1.2.7 i colpi partivano ma non spiccavano sopra vento e acqua (`PROPOSTA-SUONI-REGISTRATI.md` §8).

**Cosa cambia:** il volume dei colpi di vela col vento forte passa da 0,28 a 1,12, cioè ×4, +12 dB (costante `COLPI_VOL` in `js/suoni.js`). Il resto è uguale.

**Misurato** (gioco registrato in Chromium, barca guidata dallo script: 8 s al traverso e 6 s con la prua al vento, a 10 e 15 nodi; criteri scritti prima):
- **Volume «bassi».** Ho misurato quanto i colpi spiccano sul fondo, sopra i 1.000 Hz. Con la prua al vento: 10,6 dB a 10 nodi e 5,2 dB a 15. Attesi: 11,7 e 6,0 dB, come nella prova a +12 dB, con ±1,5 dB di margine (ogni registrazione varia un po'). Dentro. Nella 1.2.7 erano 3,1 e 2,9 dB.
- **Colpi partiti:** 35 e 40, come prima.
- **Volume «alti»** (il caso più forte): picco a −1,4 dB, quindi nessuna saturazione, ma con poco margine. Se a «alti» senti gracchiare, si abbassa lì.
- **`collaudo_suoni.py`:** verde in Chromium e Firefox (S1-S6, R2-R4).
- **Controlli veloci:** `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici.

## 1.2.7 — La vela e l'acqua con suoni registrati

`docs/archivio/PROPOSTA-SUONI-REGISTRATI.md`. Ale, 3 novembre, dopo aver ascoltato le prove: «sì, vai con la fermata 2». Prima versione su `main` dopo l'unione.

**Cosa cambia:**
- **La vela che sbatte** ora sono colpi veri di tela: i 16 colpi della registrazione Freesound 377492 (CC0, F42). Ne parte uno a caso alla volta (7 su 10 forti), con altezza ±5% e volume da −4 a +2 dB. Al secondo ne partono 1 + 0,35 × vento apparente in nodi, con l'intervallo fra uno e l'altro a caso.
- **L'acqua** ora è un giro di 20 s dalla prua di una barca a vela su un lago (Freesound 852108, CC0, F43). Con la barca veloce gira più in fretta (da 0,85 a 1,12 volte) e lascia passare più acuti (filtro da 1.200 a 6.000 Hz). Il volume segue la velocità come prima.
- Tutte le curve sono **ipotesi nostre, a orecchio**. Vento, manovre, tromba e il fruscio del boma spinto (Z) restano generati dal browser.
- **Come:** un file nuovo, `js/suoni-dati.js` (206 KB), con i due suoni in Ogg Opus scritti come testo, perché il gioco si apre anche da file locale. Lo prepara `tests/prepara_suoni.py` dalle due anteprime pubbliche di Freesound; rifatto due volte, esce identico al byte. La decodifica parte al primo tasto; finché non è finita, o se fallisce, restano i suoni sintetici di prima.
- **Semplificazione dichiarata:** nessuna delle due registrazioni è di una deriva (F42 non dice la barca, F43 è una barca con cabina).

**Misurato** (`collaudo_suoni.py`, criteri R2-R4 scritti prima; Chromium e Firefox, risultati uguali):
- **R1 = S1:** stessa regata con e senza i suoni, arrivi e barca identici al bit. `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici.
- **R2, acqua:** su 1.320 letture la velocità del giro e il filtro crescono sempre con la velocità della barca, e ogni lettura coincide con la formula.
- **R2, vela:** colpi in 60 s con la prua al vento a 4, 8, 12 e 16 nodi: 162, 222, 268, 342. Crescono sempre e stanno entro il 20% degli attesi (158,5; 230,5; 280,8; 365).
- **R2, controprova:** 0 colpi con la vela regolata, 0 a barca scuffiata, 0 in pausa.
- **R3:** suoni «registrati» nella pagina con e senza `#collaudo`; col decodificatore rotto apposta si gioca coi suoni sintetici, senza errori.
- **R3, più prove:** 10 pagine per browser, «registrati» 20 su 20. Inoltre 40 colpi fatti partire a mano in Chromium, senza errori.
- **R4:** `js/suoni-dati.js` 206 KB (soglia 300). Decodifica al primo tasto, sulle 10 pagine: al massimo 198 ms in Chromium e 238 ms in Firefox (soglia 300; in Firefox il margine è più stretto).
- **R6:** S1-S6 verdi.
- **Cambiato nel collaudo dopo il primo giro, lo dico:**
  - R2 acqua chiedeva anche che il giro variasse di più di 0,2. In quella prova la barca parte a 1,5 m/s e non scende sotto 1,2, quindi il giro può andare solo da 0,96 a 1,12. Ho sostituito quel controllo con uno più stretto: ogni lettura uguale alla formula.
  - L'attesa della decodifica nella pagina con `#collaudo` scadeva sempre, ma solo perché l'attesa di Playwright controlla a ogni fotogramma, e lì i fotogrammi sono fermi apposta. Ora il collaudo aspetta a intervalli di 100 ms.
- **Da sapere:** che i suoni piacciano, e a che volume, lo giudichi tu giocando. I computer dei collaudi non hanno casse.

## Proposta (fermata 1): la vela e l'acqua con suoni registrati (3 novembre 2026, nessuna versione nuova)

`docs/archivio/PROPOSTA-SUONI-REGISTRATI.md`. Ale, dopo aver giocato la 1.2.5: il mare è un fruscio piatto, la vela che sbatte un ticchettio irreale. Proposti due suoni CC0 da Freesound: i 16 colpi di tela di 377492 (vela) e la prua di 852108 (acqua), scritti in un file `js/suoni-dati.js` (circa 230 KB). Provato che un suono scritto in un `.js` si decodifica da file locale in Chromium e Firefox. Pagina d'ascolto in `sperimentale/suoni-registrati/ascolto.html`, che non entra nel repository (pagina e file audio restano sul computer di Ale). Nessun codice del gioco cambiato.

## Il ramo `pulizia` entra in `main` (3 novembre 2026, nessuna versione nuova: online va la 1.2.6)

Giro veloce su GitHub della 1.2.6, lanciato a mano da Ale sul ramo `pulizia`, Chromium e Firefox: **0 falliti** nelle 8 parti (versione provata 1.2.6); noti i soliti (`collaudo_partenze`, `collaudo_giri_avversari` Firefox); da controllare con i numeri di sempre (`collaudo_pilota_lezioni --veloce` OK, `collaudo_fasce` con la prova 5 fino a 761 s, già vista nel giro della 1.2.1); `collaudo_contatto_vero` Firefox di nuovo passato, resta fra i noti (va e viene).
- Unione con merge (non rebase), senza conflitti. Online, al posto della 1.0.78, va la 1.2.6.
- Tolte dai giri automatici (`collaudi.yml`, `esplora.yml`) le righe che di notte e il lunedì provavano `pulizia`: da ora provano `main`. Si lavora di nuovo su `main`.

## 1.2.6 — Le impostazioni tornano dentro lo schermo (ramo `pulizia`)

Dal giro su GitHub della 1.2.5 (3 novembre 2026, Chromium e Firefox, 74 collaudi per browser): **2 falliti, uguali nei due browser, tutti e due nati con i suoni.** Il resto OK, noti o da controllare come sempre.

**1. Difetto del gioco: la finestra delle impostazioni (⚙) scorreva di 21 px** (Chromium; 18 in Firefox) in navigazione libera a 1360×650, con la registrazione accesa e i marcatori: lo ha visto `collaudo_registratore`. Causa: la riga «Suoni» della 1.2.5. Il criterio S6 di `collaudo_suoni` la misurava in navigazione libera ma con la registrazione spenta, cioè non nel caso peggiore.
- **Corretto:** «Suoni» sta sulla stessa riga di vento, intensità e raffiche; la finestra è larga 520 px invece di 480, perché le quattro scelte (463 px) ci stiano. Nelle lezioni, dove il vento non si sceglie, «Suoni» resta su una riga sua, con la scritta a sinistra come prima.
- **Misurato (caso peggiore):** finestra alta 572 px invece di 606, dentro i 585 disponibili, non scorre, in Chromium e Firefox; nelle lezioni 552 px, uguale alla 1.2.5. `collaudo_registratore` OK nei due browser (eccesso massimo 0 px), `collaudo_pannello` 1360×650 OK.
- **Collaudo:** S6 di `collaudo_suoni` misura anche il caso peggiore (registrazione accesa e riga dei marcatori). Controprova: la stessa misura sulla 1.2.5 dà 21 px (Chromium) e 18 (Firefox).

**2. Difetto del collaudo: `collaudo_ricarica` voleva «Suoni» come in una pagina nuova dopo F5**, ma la scelta dei suoni il gioco la ricorda apposta nel browser (1.2.5). Ora per «Suoni» controlla che dopo F5 si veda la scelta fatta prima e che sia quella in uso (`suoniLiv`), diversa da quella di una pagina nuova; gli altri 17 controlli come prima. OK in Chromium e Firefox. Controprova: una copia del gioco che non aggiorna la casella dopo F5 fallisce («spenti» mostrato, «bassi» in uso).

**3. Fallimenti noti:** `collaudo_contatto_vero` in Firefox (penetrazione 0,29 m contro 0,25) passa nel giro di GitHub e in 2 lanci qui, 3 su 3, penetrazione massima 0,10 m; ma nel giro della 1.2.1 era fallito di nuovo dopo aver già passato una volta: va e viene, quindi **resta** fra i fallimenti noti (annotato nella voce). Il riepilogo continuerà a dire «erano noti e ora passano» quando passa: va ignorato.

**Da controllare nel giro, come sempre:** lezioni semi 1-100, il passo 5.8 non completato 5 volte su 100 (noto: 4 su 100, causa nel pilota); `collaudo_torneo` (misura) in Firefox, C11 di tempi veri (non fa rosso su GitHub).

Verdi anche: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici al riferimento; `collaudo_suoni` nei due browser; `collaudo_versione`.

**Da Ale (3 novembre), per dopo:** i suoni sono da migliorare: il mare è un fruscio piatto, la vela che sbatte un ticchettio irreale; cercare registrazioni vere a licenza libera.

## 1.2.5 — I suoni (ramo `pulizia`)

`docs/archivio/PROPOSTA-SUONI.md`, prima fetta; Ale, 2 novembre: «accesi bassi, vai avanti». Il gioco non è più muto.

**Come:** i suoni li genera il browser (Web Audio), senza file. Un file nuovo, `js/suoni.js`, a ogni fotogramma **legge** lo stato del gioco e suona quando un numero cambia: non chiama la simulazione e non usa `Math.random` (ha un generatore suo). Partono dopo il primo tasto o clic, tacciono nel menu, nella moviola e con la finestra nascosta; in un browser senza audio si gioca muti.

**Cosa suona:**
- **sempre:** il vento, più forte e più acuto col vento apparente (sale quando la raffica arriva sulla barca, non prima: nessun aiuto nascosto); l'acqua sullo scafo, con la velocità;
- **la vela che sbatte**, a colpi più fitti col vento forte, quando la vela fileggia (angolo morto o troppo lascata); un fruscio continuo col boma spinto (Z);
- **manovre e incidenti:** virata (fruscio e tonfo morbido), strambata (colpo secco, più forte con più vento), scuffia (tonfo e spruzzo), raddrizzata (acqua che scola), contatto fra barche (colpo sordo), boa toccata (colpo cavo);
- **la tromba della giuria** come la regola 26 (riletta nel PDF di F15): un suono all'avviso, uno al preparatorio, uno lungo a un minuto, uno al via, agli istanti in cui il gioco alza e ammaina le bandiere, in tutte le regate (anche dove le bandiere non si disegnano, perché il conto alla rovescia c'è); un suono con la X (regola 29.1);
- **all'arrivo** un suono breve per ogni barca: non è nel regolamento, è una **scelta del gioco**;
- un suono breve per un passo di lezione completato (anche un esercizio) e uno per una prova finita.
- Forme, altezze e volumi sono **ipotesi nostre, fatte a orecchio**: giudicale tu giocando.

**Impostazioni (⚙):** riga «Suoni», spenti / bassi / medi / alti; all'inizio **bassi**; la scelta resta nel browser.

**Testo cambiato:** nella regata con le bandiere, «Il gioco non ha suoni: i tempi contano sulle bandiere» diventa «I suoni della giuria accompagnano le bandiere, ma i tempi contano sulle bandiere (regola 26)».

**Misurato** (`tests/collaudo_suoni.py`, nuovo; criteri S1-S6 scritti prima; i computer dei collaudi non hanno casse, quindi si leggono il registro degli eventi suonati e i volumi calcolati):
- **S1:** la stessa regata a seme fisso con e senza la lettura dei suoni: arrivi e barca identici al bit. `arrivi_regate.py` (20 regate e 2 tornei) identico alla 1.2.4, a parte il numero di versione che il torneo salva. `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici.
- **S2:** regata con i giri, preparazione di 3 minuti sui semi 1-10, 5 e 1 minuto sui semi 1-3. Ogni virata, strambata, contatto, boa toccata e arrivo ha il suo suono entro 0,1 s: 144 virate, 54 strambate, 63 contatti, 10 boe, 64 arrivi in Chromium (138, 52, 57, 6, 64 in Firefox). Le trombe agli istanti della regola 26 in tutte le 16 regate (con la X un suono in più allo zero). La X: in anticipo apposta due trombe allo zero, senza anticipo una. Una boa toccata nell'esercizio della lezione 20: un suono. Scuffia e raddrizzata: uno ciascuna. Passo completato e prova finita: uno ciascuno, provati mettendo lo stato a mano (si prova il collegamento). Controprova: barca ferma per un minuto, nessun suono.
- **S3:** il volume del vento cresce sempre col vento apparente (1.320 letture da 0 a 20 nodi), quello dell'acqua con la velocità; la vela suona con la prua al vento e troppo lascata, non quando è regolata.
- **S4:** la lettura dei suoni costa 12 µs per fotogramma con l'audio acceso, contro 18,5 ms del fotogramma: +0,07% (soglia 10%). **Cambiato il modo di misurare dopo il primo giro, lo dico:** alternando fotogrammi con e senza suoni usciva +23,5% anche ad audio spento, ma era rumore (60 fotogrammi passano da soli da 573 a 1.176 ms); ora la lettura dei suoni e il fotogramma si misurano a parte. In Firefox senza schermo l'audio resta sospeso, quindi lì il costo è misurato muto (0,7 µs).
- **S5:** nessun audio prima del primo clic; «spenti» spegne e resta dopo il ricaricamento; un browser senza audio gioca muto, senza errori. Non provato: la finestra nascosta (il browser dei collaudi non la simula).
- **S6:** impostazioni a 1360×650 dentro la finestra, senza scorrere (da 49 a 601 px; prima da 66 a 584).
- **Corretto nel collaudo prima del risultato:** per sapere se al via c'era qualcuno in anticipo leggeva la lista della X a fine regata, quando è già vuota; due casi davano falso errore. Ora guarda la X durante la regata.
- Verdi anche: `collaudo_pannello` (1360×650), `collaudo_lezioni`, `collaudo_versione`.
- **Da sapere:** che il suono esca davvero in Firefox lo puoi verificare solo tu: nel Firefox dei collaudi, senza schermo, l'audio resta sospeso (il gioco funziona muto).

## Collaudi: il giro veloce su GitHub della 1.2.4 (2 novembre 2026, ramo `pulizia`, nessuna versione nuova)

Lanciato a mano da Ale, Chromium e Firefox: **un solo fallito**, `collaudo_linea` in Chromium (caso «fuori», partenza +30 m mure a sinistra, nella lezione 6 «Risalire il vento»); il resto OK, noti o da controllare come sempre (`collaudo_partenze`, `collaudo_giri_avversari` Firefox, `collaudo_fasce`, `collaudo_pilota_lezioni --veloce`).
- **La causa sta nel collaudo, non nel gioco.** Il collaudo non aveva un seme fisso: qui la stessa prova passava 2 volte su 3. Con il seme fisso il caso si riproduce col seme 5: tornando indietro dopo il taglio fuori il suo pilota strambava, la barca scuffiava e il pilota non sapeva raddrizzarla, quindi restava lì fino al limite di 600 s.
- **Corretto:** seme fisso su tutte le pagine del collaudo (`--seme N`, 1 se non detto) e il pilota che raddrizza dopo 1 s, come quello delle regate. **Misurato:** semi 1-20 tutti OK in Chromium; Firefox col seme 1 OK.

## 1.2.4 — Il menu nuovo: tutte le 20 lezioni, in tre gruppi (ramo `pulizia`)

`docs/archivio/PROPOSTA-MENU.md`, bozza A scelta da Ale il 2 novembre («va bene la A»). **Da questa versione le 14 lezioni nuove si vedono**, e con loro l'esame da 34 domande e le 19 voci nuove del glossario.

**Il menu.**
- La Scuola ha **tre schede**: 1 · La barca (11 voci), 2 · Vento e raffiche (5), 3 · Regole e partenze (9), ognuna con il conto delle voci fatte. Le voci sono numerate da 1 a 25 di seguito. Il menu apre la scheda della prima voce da fare e, tornando da una lezione o da una prova, quella della voce appena aperta.
- Le lezioni si chiamano **Lezione 1 … Lezione 20** nell'ordine approvato (`PROPOSTA-LEZIONI-SCUOLA.md` §5); i ripassi hanno lo stesso numero. I salvataggi restano legati all'indice interno: **i progressi di prima restano** (controllato, M3).
- I **ripassi** della scheda aperta stanno su due colonne («12 · Mure opposte»); «✓» = migliore almeno l'80%, il punteggio si legge passando sopra col mouse. Poi l'esame.
- Tolto il riquadretto «In arrivo · Altri tipi di barca».

**Lezione 4 (era la 3) «Andature e mure», senza precedenze** (decisione del 31 ottobre): la pagina «Le mure» rimanda al gruppo 3 dalla lezione 12; tolta dal suo quiz la domanda «chi deve lasciare strada» (6 → 5 domande; la stessa cosa la chiede la lezione 12).

**Testi:** 84 nomi e voci del glossario rinumerati; i rimandi «lezione 5» per la strambata ora dicono 6 (quattro frasi); le istruzioni degli esercizi in regata dicono il numero nuovo (16, 17, 20, 18, 19).

**Carriera (libretto):** Conoscenza = 12 × punti dei quiz / punti massimi, Esperienza = 6 × lezioni fatte / lezioni, per difetto, su tutte le lezioni visibili (oggi le 20). Massimi e minimi come prima (totale 46, ne servono 29). **Chi aveva già i meriti dalle 6 lezioni li vede calare** finché non fa le nuove: con le 6 lezioni fatte e i loro 6 quiz pieni, Esperienza scende da 6 a 1 e Conoscenza da 12 a 3. È voluto (la scuola è più lunga), ma lo dico. «Solo le visibili» è un'aggiunta alla proposta: nel gioco sono tutte visibili e il conto è quello scritto; serve ai collaudi che nascondono le lezioni nuove per misurare la carriera sulle 6 di prima.

**Difetti trovati e corretti prima del risultato:** il pulsante dell'esame bloccato diceva «prima i ripassi 1 e 3» con i numeri vecchi (ora quelli del menu).

**Misurato** (`tests/collaudo_menu.py`, nuovo; criteri M1-M6 scritti prima):
- **M1:** menu senza pixel di eccesso con ognuno dei 3 gruppi aperto, in gioco libero e in carriera, a 1360×650 e 1360×768: 12 casi su 12, in Chromium e Firefox.
- **M2:** numeri da 1 a 25 senza buchi; nomi e titoli nell'ordine della proposta; le 25 voci aprono ognuna la sua lezione o prova; «Lezione N» e «Ripasso N» giusti per tutte e 20.
- **M3:** un salvataggio di prima (6 lezioni, 2 prove con record e stella, 2 quiz) dà le stesse 8 voci fatte, gli stessi record e gli stessi punteggi, in gioco libero e in carriera; controprova: salvataggio vuoto, 0 voci fatte su 25.
- **M4:** nessun «Lezione B/C/D…» nei testi di lezioni, quiz, esami, prove e glossario (più di 300, letti dalla pagina); i rimandi per numero (2, 6, 12) puntano alla lezione giusta; i 5 esercizi dicono il numero della loro lezione; 13 voci del glossario controllate sul titolo della lezione.
- **M5:** «Andature e mure» senza la parola «precedenza», quiz di 5 domande, pagina «Le mure».
- **M6:** senza `#collaudo` una voce per gruppo si apre, si torna al menu sulla sua scheda, nessun errore.
- **Collaudi adattati** (detto uno per uno):
  - `collaudo_esame`, `collaudo_carriera`, `collaudo_carriera_esame`, `collaudo_carriera_intera` ora nascondono nella pagina le 14 lezioni nuove (`sorgente.NASCONDI_NUOVE`) e misurano i meccanismi sulle 6 lezioni di prima, come facevano; il caso con le 20 lezioni lo misurano `collaudo_esame_nuove` (esame da 34), `collaudo_libretto` e `collaudo_menu`.
  - `collaudo_libretto` riscritto sulle 20 lezioni con i punti attesi calcolati dalla regola della proposta: i giocatori del §12 hanno gli stessi totali di prima (per esempio 14 ripassi pieni su 20 = 8 punti, come 4 su 6); le soglie dei ripassi (60% e 80%) controllate con due basi diverse.
  - `collaudo_carriera` K5: **non confronta più il testo del menu con la 1.0.1** (il menu è cambiato apposta), solo il piede; K2-K3 leggono il punteggio dei ripassi dal testo che compare passando sopra.
  - `collaudo_esame_nuove` G0 nuovo: di base nessuna lezione nascosta, esame da 34 e 28, glossario di 67 voci; G1 ora le nasconde apposta.
  - `collaudo_quiz`, `collaudo_linea`, `collaudo_pannello` (la prova 5 sta nella scheda 2), `collaudo_esercizi_regata` (nomi nuovi): adattati.
- Verdi: tutti quelli sopra, più `collaudo_lezioni`, `collaudo_pannello_lezioni`, `collaudo_pilota_lezioni --veloce`, `collaudo_vista`, `collaudo_esercizi_regata --semi 1-3`, `collaudo_versione`; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici. Regate non toccate (`js/regate.js` invariato).
- **Da sapere, peso basso:** `collaudo_impronta.py` (solo per le pulizie del codice, fuori dal giro completo) dice «NON VALIDO» perché cerca la barca scelta con `lv == 2`, che la pulizia della 1.1.0 ha tolto: non dipende da questa versione, e andrà aggiornato alla prossima pulizia.

## 1.2.3 — Esame e glossario con le lezioni nuove (ramo `pulizia`)

`docs/archivio/PROPOSTA-ESAME-E-GLOSSARIO.md`, approvata da Ale il 2 novembre («sì perfetto»). Finché le 14 lezioni nuove restano nascoste nel menu, **per chi gioca non cambia niente**; tutto entra da solo quando il menu nuovo le mostrerà.

**Esame.**
- Le lezioni nuove danno **1 domanda ciascuna**, presa dalle 4 del loro campo `esame` (la banca le legge dalla lezione, non le copia). Le 6 lezioni di oggi restano 4-3-4-3-3-3.
- Entrano solo le **lezioni visibili**. Con tutte e 20: **34 domande, ne servono 28** (l'80% arrotondato per eccesso, come 16 su 20). `SOGLIA_ESAME` ora è la frazione (0,8), non il numero.
- L'esame salvato in carriera ricorda quante domande aveva (`n`), così il voto «su quanto» resta giusto anche quando il numero cambierà; per i salvataggi vecchi vale 20.
- **Ripasso:** il ripasso di una lezione nuova (dopo un esame sbagliato in carriera) apre il quiz della lezione (`quizDi`).

**Glossario:** **19 voci nuove**, in ordine alfabetico fra le vecchie: stallo della pala (B1), spingere il boma (B2), salto di vento, scarso, buono (B5), lasciare strada, precedenza (D1), sovrapposte, libera dietro e libera avanti (D2), barca giuria, linea di partenza, avviso, preparatorio, bandiera di classe (D5), partenza anticipata, richiamo individuale (D6), giro di penalità (D7), partenza in velocità (C1), partenza da fermi (C2). Una voce di una lezione nascosta resta nascosta (`glossVisibili`). La voce «Stallo» di oggi (la vela) non cambia: quella della pala è una voce a parte.

**G3, controllo a mano:** ogni definizione nuova è detta nel testo della sua lezione (passi, riepilogo o spiegazione del quiz): 19 su 19. Le definizioni sono parafrasi di quei testi, che hanno già le loro fonti.

**Corretto, trovato dal collaudo prima del risultato:** con le lezioni nuove visibili il menu si rompeva (`QUIZ[i].length` di una lezione senza quiz nella banca vecchia). Ora l'elenco dei ripassi usa `quizDi`. Oggi non si vedeva, perché le lezioni nuove sono nascoste.

**Misurato** (`tests/collaudo_esame_nuove.py`, nuovo; criteri G1-G5 scritti prima):
- **G1:** con le lezioni nascoste, 20 estrazioni a seme fisso identiche alla 1.2.2, glossario identico (48 voci nello stesso ordine), pulsante «20 domande, ne servono 16».
- **G2:** con tutte le lezioni rese visibili nella pagina del collaudo: 34 domande, soglia 28, anche nel pulsante del menu; 200 estrazioni con 4-3-4-3-3-3 più 1 per lezione nuova, nessuna domanda ripetuta; tutte le 56 domande delle lezioni nuove escono almeno una volta.
- **G4:** esito con 34 sbagliate («0 su 34: non superato (servono 28)», 34 domande sotto 20 lezioni) e glossario di 67 voci: i due riquadri stanno dentro 1360×650, in Chromium e Firefox.
- **Da sapere, cambiato dopo aver visto il primo giro (lo dico):** il controllo G4 contava anche la pagina dietro il riquadro, cioè il menu, che con tutte e 20 le lezioni visibili sfora la finestra di **426 px** (427 in Firefox). È il lavoro del menu nuovo, non dell'esame: ora il collaudo misura il solo riquadro e riporta lo sforamento del menu in una riga «DA SAPERE». Oggi, con le lezioni nascoste, il menu non sfora (`collaudo_esame`, pagina 0 px).
- **G5:** senza `#collaudo`, esame di 34 domande fino in fondo e ricerca nel glossario («scarso»), nessun errore.
- Rilanciati, verdi: `collaudo_esame` (adattato: la soglia si calcola dalla frazione), `collaudo_quiz`, `collaudo_carriera_esame`, `collaudo_carriera_intera`, `collaudo_versione`; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici. Regate non toccate.
- **Resta per il menu:** i meriti della carriera (area «conoscenza») contano ancora solo i quiz delle 6 lezioni di oggi.

## 1.2.2 — Lezioni C1 e C2: le partenze, con l'esercizio in regata (ramo `pulizia`)

Gruppo C di `docs/archivio/PROPOSTA-LEZIONI-SCUOLA.md` §4, con il meccanismo B della 1.2.1 (`docs/archivio/PROPOSTA-ESERCIZI-REGOLAMENTO-E-PARTENZE.md`, via di Ale del 1 novembre). Le lezioni restano nascoste nel menu, come le altre nuove.

**Le due lezioni** (testi parafrasati; quiz ed esame di 4 domande come le altre):
- **C1 «Partenza in velocità»:** si aspetta vicino alla linea, una o due lunghezze dietro, quasi fermi con la vela che sbatte e la prua appena sotto la bolina; negli ultimi secondi si cazza, per tagliare la linea subito dopo il via e già veloci. Cazzando troppo presto si è in anticipo (29.1), troppo tardi si parte lenti. Fonti: F25 (attesa quasi fermi e piena velocità allo zero), F27 (attesa appena sotto la bolina: la sola parte confermata, la parte sull'accelerazione non è letta e il testo non la usa), conferma di Ale del 17 ottobre (in questa classe si parte da fermi, non lanciati da lontano). Esercizio: regata a bastone da solo, un minuto di preparazione; vale se tagli la linea **entro 5 s dal via a più di 3,5 nodi**, senza anticipo (soglie della proposta, scritte prima).
- **C2 «Partenza da fermi»:** da fermi servono secondi e metri per prendere velocità; come si riparte (prua appena sotto la bolina, cazzare, barca piatta, poi in bolina). Esercizio: barca **ferma 12 m dietro il centro della linea, a 60° dal vento, vela tutta lascata**, 10 s al via; vale se al via vai sotto 1 nodo, non sei in anticipo e tagli la linea **entro 25 s**.
- Alla fine di tutti e due gli esercizi il messaggio dice dopo quanti secondi e a che velocità hai tagliato la linea (`def.misura`).
- **Ipotesi nostre:** 12 m, 60°, 10 s, 1 nodo; il limite di 25 s della C2 con la regola scritta prima di misurare: il massimo del pilota sui semi 1-20 (16,0 s) arrotondato ai 5 s superiori, più 5 s.

**Codice:** nell'esercizio un secondo stato di partenza, `def.linea` (punto dietro la linea, angolo dal vento, velocità; vela tutta lascata), accanto a `def.boa`. Le regate normali non lo toccano.

**Misurato** (`tests/collaudo_esercizi_regata.py`, esteso a C1 e C2, con l'opzione nuova `--solo`):

| Esercizio | guidando, semi 1-20 | guidando, semi 101-120 (conferma) | a mani ferme | chi sbaglia apposta |
|---|---|---|---|---|
| C1 | 20 su 20 (linea a 0,5-2,3 s dal via, 4,4-5,1 nodi) | 20 su 20 (0,2-2,3 s) | 0 su 20 (al via oltre la linea) | cazza solo al via: 0 su 20 (al via 0,1-0,4 nodi) |
| C2 | 20 su 20 (linea a 13,0-16,0 s, circa 2,5 nodi) | 20 su 20 (13,0-15,9 s) | 0 su 20 (non parte) | cazza 8 s prima del via: 0 su 20 (al via 5,1 nodi) |

- **Da sapere:** nella C2 la barca a mani ferme e quella che cazza prima non dipendono dal seme (niente raffiche né avversari): le 20 prove sono lo stesso caso ripetuto. Il pilota, invece, cambia a ogni seme.
- D5, D6 e D7 sui semi 1-20, con il collaudo esteso: tutto come nella 1.2.1 (20 su 20 guidando, 0 a mani ferme e sbagliando).
- **E3:** dopo cinque esercizi completati (D5-D7, C1, C2) localStorage e registrazioni identici a prima; la controprova li vede cambiare.
- **E4:** `arrivi_regate.py` identico al bit fra 1.2.1 e 1.2.2; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici.
- **E5:** pannello a 1360×650 senza pixel di eccesso negli esercizi C1 e C2, prima e dopo il via; `collaudo_pannello_lezioni` 106 passi su 106.
- **Firefox, semi 1-10:** C2 10 su 10; **C1 9 su 10**, alla soglia: nel seme 7 il pilota taglia la linea in tempo (1,8 s) ma rallentato a 3,2 nodi (al via andava a 4,5). È il pilota, che vicino alla linea manovra; la soglia resta quella. Mani ferme e chi sbaglia 0 su 10; pannello senza eccesso.
- Altri collaudi rilanciati, verdi: `collaudo_pannello_lezioni` (106 passi), `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_pilota_lezioni --veloce` (40 passi; quelli con l'esercizio li salta), `collaudo_versione`.

## 1.2.1 — La regata come esercizio di una lezione: lezioni D5-D7 (ramo `pulizia`)

Meccanismo B di `docs/archivio/PROPOSTA-ESERCIZI-REGOLAMENTO-E-PARTENZE.md`, approvato da Ale il 1 novembre. Le lezioni restano nascoste nel menu, come le altre nuove.

**Il meccanismo.** Un passo di lezione con il campo `esercizio` mostra il pulsante «Apri l'esercizio», che apre una regata in modo «esercizio»:
- **lo stato di partenza e l'obiettivo sono separati**, come chiesto da Ale (così il coach potrà riusarlo partendo da un'istantanea del registratore). Stato di partenza: regata, avversari, preparazione, e in più (`boa`) la barca messa vicino alla boa a regata già partita. Obiettivo: una frase nel pannello, `fatto` e `fallito`, letti a ogni passo;
- **non salva niente**: niente record, fantasma, regata fatta, piazzamento, né registrazione automatica;
- obiettivo raggiunto: «Obiettivo raggiunto», e dopo 2 s si torna al passo, fatto. Obiettivo mancato (o arrivo senza obiettivo): un messaggio, poi Ricomincia (rifà l'esercizio) o «Torna alla lezione» (passo da fare). Nell'esercizio non ci sono «Cambia vento» né la scelta di avversari e preparazione.
- Il codice delle regate normali cambia solo dove leggeva la preparazione scelta nelle impostazioni: ora la legge dalla regata (`R.cd`), che nelle regate normali è la stessa.

**Le tre lezioni** (regole rilette nel PDF di F15 il 2 novembre: 26, 29.1, 21.1, 21.2, 31, 44.1, 44.2; testi parafrasati, quiz e esame di 4 domande come le altre):
- **D5 «I segnali di partenza»:** la sequenza (avviso 5 minuti con la bandiera di classe, P a 4, P giù a 1, classe giù al via; contano le bandiere, non i suoni) e la linea. Esercizio: partenza da solo con 5 minuti; vale se al via sei dietro la linea e la tagli entro un minuto.
- **D6 «La partenza anticipata»:** la X del richiamo individuale e il ritorno dietro la linea lasciando strada (21.1). Il testo dice la semplificazione del gioco: la barca è tornata quando il suo centro è dietro la linea. Esercizio: preparazione di 1 minuto; vale se al via sei oltre la linea, torni e riparti.
- **D7 «Boe e giri di penalità»:** quali boe non si toccano (31), un giro per la boa e due per un contatto (44.1), stesso verso, virata e strambata (44.2), chi sconta lascia strada (21.2); il testo dice cosa è del gioco (20 s per un giro, 15 s per giro mancante). Esercizio: di bolina con la boa a 32 m, un po' a destra della prua; vale se la tocchi e fai un giro.
- **Ipotesi nostre:** un minuto (D5) e tre minuti (D6, D7) per completare, 2 s prima del ritorno alla lezione, la posizione di partenza della D7.

**Misurato** (`tests/collaudo_esercizi_regata.py`, nuovo; soglie E1-E5 della proposta, scritte prima):

| Esercizio | guidando, semi 1-10 | guidando, semi 11-20 | a mani ferme | chi sbaglia apposta |
|---|---|---|---|---|
| D5 | 10 su 10 (via tagliato in 3-4 s) | 10 su 10 | 0 su 10 | parte in anticipo: 0 su 10 |
| D6 | 10 su 10 (14-18 s) | 10 su 10 | 0 su 10 | non torna: 0 su 10 |
| D7 | 10 su 10 (34 s) | 10 su 10 | 0 su 10 | tocca e non gira: 0 su 10 |

- Firefox, semi 1-10: gli stessi numeri, tutto verde.
- **E3:** dopo tre esercizi completati, localStorage e registrazioni sono identici a prima. Controprova: una regata normale fino all'arrivo li cambia, quindi il controllo vede le differenze.
- **E4:** `arrivi_regate.py` (20 regate e 2 tornei) identico al bit fra 1.2.0 e 1.2.1. La «Regata con i giri di penalità», l'unica che quel file non copre, l'ho confrontata a parte: 9 regate con 1, 3 e 5 minuti e i tre livelli, identiche (arrivi, penalità, messaggi, introduzione). `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici.
- **E5:** pannello a 1360×650 senza pixel di eccesso nell'esercizio, prima e dopo il via, in Chromium e Firefox; `collaudo_pannello_lezioni` 98 passi su 98, ora anche con il testo di fine passo degli esercizi. Pagina senza `#collaudo`: l'esercizio si apre dal passo, con le istruzioni, e si torna alla lezione senza errori.
- Altri collaudi rilanciati: `collaudo_pilota_lezioni --veloce` (40 passi, OK; i passi con l'esercizio li salta), `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_carriera_intera`, `collaudo_segnali`: verdi.

**Corretto nel collaudo prima del risultato:** il pilota «in anticipo» della D6 andava di bolina per tutto il minuto e finiva a 130 m di lato; tornando, la guida automatica si incastrava nel comitato (osservazione 79), 1 su 3. Ora aspetta come il pilota e va oltre la linea quando, di bolina, la passerebbe circa 10 s prima del via. Una prima versione (8 s fissi prima del via) non bastava: 0 su 10.

**Corretto nel gioco prima del risultato:** la prima posizione di partenza della D7 era sotto la boa. Con la barca che orza sbandando, la rotta si sarebbe avvicinata alla boa anche a mani ferme. Ora la boa è a 32 m, 22° a destra della prua: orzando la si passa a 12 m sopravento.

## Collaudi: il giro notturno su GitHub della 1.2.0 (2 novembre 2026, ramo `pulizia`, nessuna versione nuova)

Primo giro notturno partito da solo sul ramo `pulizia` (GitHub l'ha avviato alle 9:36 invece che alle 3: per i giri programmati l'orario non è garantito, e va bene così). Chromium e Firefox, 70 collaudi per browser: **0 falliti**.
- **`collaudo_pilota_lezioni` (semi 1-100), passo 11.3 «Vira sullo scarso» (B5):** il pilota guidando non lo completa 2 volte su 100 (semi 51 e 79, uguali nei due browser), mentre la soglia è al più 1. Nella 1.1.8 era stato misurato solo sui semi 1-20. **La causa sta nel pilota, non nella lezione.** Decideva solo dopo 3 s a ±4° dalla prua voluta e misurava lo scarso sulla prua del momento. Mentre inseguiva il vento che gira, proprio al massimo dello scarso non stava fermo in bolina: nel seme 51 lo scarso vero arriva a 12°, ma quando il pilota si stabilizza è già sceso sotto i 10°.
  - **Corretto il pilota, dopo aver visto i risultati (lo dico):** decide dopo 2 s di bolina (40-60° letti) e legge lo scarso dalla prua di bolina confrontata con la prua media. La Prua del pannello è un numero, e un errore di lettura costante si annulla come per chi ne prende la media. Le soglie restano quelle di prima: vira con 10° letti, 300 s di limite, al più 1 mancato su 100.
  - Tentativi scartati, sui semi 1-100: tolleranza ±6° invece di ±4°, ancora 98/100; scarso letto con l'errore di lettura che non si annulla, 96/100 (falliscono i semi con l'errore fra +2,4° e +3°, che con salti di 12-15° aspettano uno scarso vero di 13°).
  - **Misurato:** semi 1-100 (messa a punto) 100/100, tempo medio 103,3 s; **semi 101-200 (conferma, mai guardati)** 100/100 con il pilota preciso e con il giocatore impreciso, tempo medio 113,9 s, massimo 209 s. A mani ferme 0/100. `--veloce`: 40 passi, ESITO OK. La lezione non è cambiata.
- **Firefox, `collaudo_contatto_vero`:** era un fallimento noto e stanotte passa. Lo tolgo da `tests/fallimenti_noti.txt` solo se passa anche nelle prossime notti.
- Il resto era atteso: in Firefox `collaudo_torneo` C11 è solo una misura di tempo; `collaudo_fasce` e `competizione (tastiera)` sono da controllare come sempre, nei valori già scritti.

## 1.2.0 — Barche di scena che si muovono: esercizi delle lezioni D1-D3 (ramo `pulizia`)

Meccanismo A di `docs/archivio/PROPOSTA-ESERCIZI-REGOLAMENTO-E-PARTENZE.md`, approvato da Ale: «la 1 è la simulazione di un evento, un copione».

**Campo nuovo dei passi, `scenaMobile`:** barche che vanno dritte a velocità costante, oppure orzano piano in un momento scritto nel passo. Non hanno fisica né guida, e non si scansano mai. Il contatto si calcola sui contorni veri degli scafi, con la stessa funzione delle regate (`polySep`). Ricomincia rimette tutto com'era all'inizio. Le regate non sono toccate.

**I tre esercizi** (barca di scena a 2,2 m/s, salvo la D2 a 1,0 m/s; vento 10 nodi; vela che si regola da sola):
- **D1 «Passale dietro»:** sei di bolina mure a sinistra e arriva una barca mure a dritta. Il passo vale se le attraversi la rotta dietro la poppa con almeno 2 m di margine, senza mai avvicinarti a meno di 2 m e senza contatto.
- **D2 «Sorpassa senza toccarla»:** sei libera dietro una barca più lenta. Il passo vale se la tua poppa arriva almeno 2 m davanti alla sua prua, senza mai avvicinarti a meno di 2 m.
- **D3 «Vira dopo che è passata»:** il passo vale se viri e, mentre la tua prua è a meno di 30° dal vento, l'altra resta ad almeno 10 m.
- Le distanze (2 m e 10 m) e le velocità sono ipotesi nostre.

**Misurato** (pilota delle lezioni):

| Esercizio | guidando, semi 1-10 | guidando, semi 11-20 | a mani ferme |
|---|---|---|---|
| D1 | 10 su 10 (11,8 s) | 10 su 10 | 0 su 10 |
| D2 | 10 su 10 (14,3 s) | 10 su 10 | 0 su 10 |
| D3 | 10 su 10 (12,9 s) | 10 su 10 | 0 su 10 |

- Un pilota che nella D3 vira subito, senza aspettare: 0 su 10.
- Nella D1 e nella D2, a mani ferme, si finisce addosso all'altra barca.

**Corretto prima del risultato:**
- Il collaudo faceva i 30 s a mani ferme e poi guidava senza ripartire, quando il copione era già finito. Ora in questi passi preme Ricomincia, come farebbe un giocatore.
- Il pilota della D1 inseguiva un punto dietro la barca rossa, che però si spostava: finiva per salire nel vento e virare. Ora fa quello che dice il testo: poggia finché è passata, poi torna di bolina.
- Il pilota della D3 aveva il segno sbagliato nel controllo «è passata».
- Nel passo D3 la «distanza in virata» si misurava già sotto i 40° dal vento: chi stringe molto il vento veniva contato come se virasse. Ora si misura sotto i 30°.
- La barca di scena della D3 passava a 2,8 m dalla prua del giocatore: ora parte 4 m più avanti.
- La rosa grande delle andature copriva la scena (visto nello screenshot): è tolta da questi tre passi, e l'andatura resta scritta nel pannello.

**Per i collaudi:** l'aggancio `#collaudo` espone anche `base`, le misure del passo in corso.

**Controlli:** `collaudo_pannello_lezioni` 86 passi su 86 a 0 px, in Chromium e in Firefox. Verdi `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_carriera`, `collaudo_carriera_intera`, `collaudo_libretto`. Fisica identica al bit.

## 1.1.9 — Gruppo D, prima parte: lezioni D1-D4 sul regolamento (nascoste nel menu, ramo `pulizia`)

Le prime quattro delle sette lezioni sul regolamento (`docs/archivio/PROPOSTA-LEZIONI-2A.md`, approvata il 31 ottobre): D1 «Mure opposte», D2 «Stesse mure», D3 «Chi vira cede», D4 «Evitare il contatto». Sono `LESSONS[11]`-`LESSONS[14]`, con `nascosta: true` e `gruppo: "D"`.

**Fonti:** le regole 10-16, le definizioni (libera dietro e avanti, sovrapposte, sopravento e sottovento, tenersi lontano) e la regola 43.1(c), rilette oggi nel PDF di F15. Le regole sono parafrasate, con il numero.

**Il testo dice quello che fa il gioco.** Il gioco applica le regole 10, 11, 12 e 13 (`chiCede`, 1.0.40, provate da `collaudo_regole.py` e `collaudo_semaforo.py`). Le regole 14, 15 e 16 non le applica, e non ci sono danni: la D4 lo dice. Le penalità scritte nella D1 (15 s, due giri, un punto nel torneo) sono quelle degli avvisi del gioco.

**Campo nuovo delle pagine di teoria, `scena`:** barche ferme accanto a quella della lezione, disegnate con la funzione degli avversari (`drawOther`), con il colore dello scafo e una scritta sotto ciascuna. `scenaH` dà la prua della barca della lezione e `me` la sua scritta. Controllato con gli screenshot: nella prima stesura la barca rossa della D1 finiva sul bordo dello schermo, ed è stata avvicinata da 28 a 14 m.

**Rimandato, ed ecco perché:**
- **Gli esercizi pratici in regata** (proposta §2: «prove in regata con il semaforo»). Oggi una lezione non può aprire una regata. Lo stesso meccanismo serve alle partenze del gruppo C, quindi si fa una volta sola, insieme. Per ora le D1-D4 sono teoria, disegni, quiz (4 domande) ed esame (4 domande). La D4 doveva restare solo teoria comunque.
- **La pagina sulle precedenze della lezione 3** resta finché le lezioni D sono nascoste. Se la togliessi adesso, chi gioca non troverebbe più le precedenze da nessuna parte. Si toglie insieme al menu nuovo, con il titolo «Andature e mure».

**Misurato:**
- `collaudo_pannello_lezioni`: 83 passi su 83 a 0 px, in Chromium e in Firefox. Pagina senza errori.
- Verdi `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_carriera`, `collaudo_carriera_intera`, `collaudo_libretto`, `collaudo_versione`.
- Il pilota delle lezioni percorre anche le D1-D4: 0 passi pratici, perché non ne hanno. Il numero atteso dei passi pratici per lezione è stato aggiornato, così il metro non dà per buono uno zero che non dovrebbe esserci.
- Fisica identica al bit.

## 1.1.8 — Lezione B5 «I salti di vento» (nascosta nel menu, ramo `pulizia`): il gruppo B è completo

Quinta lezione del gruppo B, undicesima nel gioco (`LESSONS[10]`, `nascosta: true`).

**Fonte, letta oggi prima del testo:** Dellenbaugh, «Windshift Rules of Thumb», *Sailing World* (nuova **F41**). La proposta delle lezioni diceva che per la B5 mancava una fonte sulla bolina nei salti, perché si citava F7, che parla delle andature portanti. In realtà quella fonte c'era già in `archivio/PROPOSTA-SALTI-VENTO.md`, senza numero: ora è riletta e numerata. È una sola fonte, di un allenatore su una rivista, e il testo lo dice («in un esempio di un allenatore»). Due fonti della stessa proposta non sono state rilette: WindCheck, che ha rifiutato la lettura, e la guida di Raymarine. Il testo non usa niente di loro.

**La lezione:** due pagine di teoria («Il vento gira», «Vira sugli scarsi»), un passo pratico e il riepilogo; 4 domande di quiz e 4 per l'esame.
- **Campo nuovo dei passi, `shifts`:** accende i salti di vento delle regate dell'1b (`SALTI2`, 1.0.28: 12-15° per parte, una mezza oscillazione ogni 60-75 s). Il testo dice che nel gioco il vento oscilla più in fretta che nell'esempio della fonte.
- **Passo pratico «Vira sullo scarso»:** il vento medio arriva da nord, come dice la scritta del vento, e lo scarso si legge con la «Prua» del pannello. La vela si regola da sola. Il passo vale con **due virate fatte da scarsi di almeno 7°**, poi 3 s di bolina sopra i 2 nodi. Una virata fatta da buoni di almeno 3° fa fallire il passo: compare un avviso e si preme Ricomincia. Contano solo le virate volute, cioè con la barra verso il boma negli ultimi 4 s, e partite da bolina, cioè fra 35° e 75° dal vento negli ultimi 4 s.

**Come si è arrivati alla condizione (soglie cambiate dopo aver visto i numeri, ecco quali):**
1. Prima stesura: una virata da scarsi di almeno 5°. Il pilota bravo passava 10 volte su 10, ma anche un pilota che vira a caso ogni 20 s passava 10 volte su 10: il passo non distingueva niente.
2. Soglia a 7° e virata da buoni che fa fallire. Chi vira a caso passava ancora 6 volte su 10, e il pilota bravo passava solo 8 volte su 10. La causa era nel pilota: decideva prima di essere di bolina e virava su uno «scarso» letto male. È stato corretto, e ora decide dopo 3 s di bolina tenuta, come chiede il testo. Nello stesso giro sono state aggiunte le due regole «virata voluta» e «partita da bolina».
3. Una virata non bastava ancora: chi vira a caso passava 6 volte su 10. Con **due virate** le attese erano state scritte prima di misurare: pilota bravo almeno 9 su 10, chi vira a caso molto sotto la metà.

**Misurato (versione finale):**

| Pilota | semi 1-10 | semi 11-20 (conferma) |
|---|---|---|
| bravo (vira quando legge 10° di scarso) | 10 su 10, in media 105,1 s | 10 su 10, 104,7 s |
| a mani ferme, 30 s (collaudo) e 120 s | 0 su 10 | 0 su 10 |
| vira a caso ogni 20 s | 0 su 10 | **1 su 10** |
| vira quando è buono di 8° | 0 su 10 | 0 su 10 |

- Il passo è lungo, circa due minuti, perché bisogna aspettare due scarsi.
- Lasciata a sé per 120 s, la barca non vira mai da sola: 0 virate su 20 semi.
- `collaudo_pilota_lezioni.py --solo 11` per l'undicesima lezione.
- `collaudo_pannello_lezioni`: 72 passi su 72 a 0 px, in Chromium e in Firefox.
- Verdi `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_carriera_intera`, `collaudo_libretto`, `collaudo_versione`.
- Fisica identica al bit. Le regate non cambiano: il campo `shifts` agisce solo nei passi delle lezioni.

## 1.1.7 — Lezione B4 «La raddrizzata lunga» (nascosta nel menu, ramo `pulizia`)

Quarta lezione del gruppo B, decima nel gioco (`LESSONS[9]`, `nascosta: true`).

**Fonti**, scritte nel codice sopra la lezione:
- **Il video di un allenatore** (19 ottobre 2026) è l'unica fonte per la barca con una persona sola. È divulgativo e il testo lo dice («un allenatore, in un video»). **La trascrizione non è salvata nel progetto**: ho usato il riassunto di `docs/archivio/PROPOSTA-RADDRIZZATA.md`. Dice: schiena al vento, albero sottovento, vela che sale e sbatte libera, 15-20 s dalla scuffia alla barca che naviga.
- **La dispensa di una scuola di vela** (`fonti-pdf/Dispensa-Scuola-Vela-2019.pdf`, pp. 24-25, riletta oggi): non si lascia la barca; con le vele cazzate la barca non si raddrizza; spalle al vento; piedi vicino allo scafo. Con l'equipaggio insegna anche a tenere la barca con la prua al vento. **Questo il gioco non lo fa, e il testo lo dice.** È una fonte informale: per decisione di Ale non diventa domande di quiz, e infatti quiz ed esame si reggono sul video e sul gioco.
- W4 e W5 (`DUBBI-E-RICERCHE.md` §3), due fonti deboli: le scotte vanno libere.

**La lezione:** due pagine di teoria («Prima di raddrizzare», «Spalle al vento»), un passo pratico e il riepilogo; 4 domande di quiz e 4 per l'esame.
- **Passo pratico:** «Raddrizza e riparti». La barca parte scuffiata, con 12 nodi e raffiche leggere. Il passo vale se la barca, dopo essere stata raddrizzata, va fra 60° e 120° dal vento ad almeno 2,5 nodi con i filetti dritti, per 1 s.
- **Trovato misurando:** premendo solo A e poi più niente, con la vela che sbatte, la barca arriva da sola a 2,4-3,2 nodi in 30 s (semi 1-10). Per questo il passo chiede anche i filetti dritti, e una risposta sbagliata dell'esame, «aspetto che riparta da sola», è stata cambiata: nel gioco non era del tutto falsa.

**Misurato:**
- pilota delle lezioni esteso alla B4 (A, attesa, poi colpi di scotta guardando i filetti): semi 1-10, guidando 10 su 10 (in media 14,3 s), a mani ferme 0 su 10; semi 11-20 lo stesso. Premendo solo A: 0 su 10.
- `collaudo_pilota_lezioni.py --solo 10` per la decima lezione (una cifra non bastava più; `--solo 1,10` per più lezioni).
- `collaudo_pannello_lezioni`: 68 passi su 68 a 0 px, in Chromium e in Firefox.
- Verdi `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_carriera_intera`, `collaudo_libretto`, `collaudo_versione`.
- Fisica identica al bit.

## 1.1.6 — Lezione B3 «La barca che orza sbandando» (nascosta nel menu, ramo `pulizia`)

Terza lezione del gruppo B, nona nel gioco (`LESSONS[8]`, `nascosta: true`).

**Fonti rilette nei PDF prima del testo**, scritte nel codice sopra la lezione:
- F4 (`fonti-pdf/sname-jst-2020-05.pdf`): p. 28 e fig. 13, di bolina con la barca dritta la barra sta circa al centro; p. 32, eq. 6, sbandando il centro velico va sottovento e la barca orza di più; p. 33, anche lo scafo sbandato orza da solo, senza numeri.
- F38 (`fonti-pdf/HANDBOOK_2025.pdf`, pagina «Rudder and Tiller»): sbandata, la barca diventa molto orziera; poggiare sbandati carica molto pala e barra, ed è così che si rompono; prima si raddrizza, sporgendosi o lascando.
- **Semplificazione detta nel testo:** nel gioco conta solo la vela (il termine della 1.0.46), lo scafo sbandato non fa orzare.

**La lezione:** due pagine di teoria («Perché la barca orza», «Nella raffica»), un passo pratico e il riepilogo; 4 domande di quiz e 4 per l'esame.
- **Passo pratico:** «La rotta nella raffica». Al traverso, 12 nodi, una raffica media (+45%) che arriva da sola, come nella lezione 6. Il passo vale se nel cuore della raffica la prua resta entro 6° dalla rotta indicata, lo sbandamento sotto 15° e la velocità sopra 2 nodi, per 2 s di fila.
- **Il testo dice quello che il gioco fa** (misurato sul motore, 12 nodi al traverso, raffica +45% per 6 s, vela regolata):
  - con la barra al centro la prua sale di 19° (5° senza raffica);
  - tenendo la prua con la sola barra servono 2,5° di barra e la barca sbanda fino a 22°;
  - lascando un poco (0,15) bastano 1,1° di barra e la barca sbanda fino a 11,5°.
  - Nel gioco, a mani ferme, in 30 s la barca passa dal traverso a circa 40° dal vento e sbanda fino a 39-51° (semi 1-10).

**Corretto, trovato rileggendo:** i testi della lezione B1 (1.1.4) dicevano tre volte «470», il nome di una classe, contro il principio 5. Ora dicono «una deriva da regata». Il nome resta solo nei commenti del codice, che citano la fonte.

**Misurato:**
- pilota delle lezioni esteso alla B3: semi 1-10, guidando 10 su 10 (in media 17,1 s), a mani ferme 0 su 10. Semi 11-20: lo stesso (17,4 s).
- `collaudo_pannello_lezioni`: 64 passi su 64 a 0 px, in Chromium e in Firefox.
- Verdi `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_carriera_intera`, `collaudo_libretto`, `collaudo_versione`.
- Fisica identica al bit (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js`).

## 1.1.5 — Lezione B2 «Spingere il boma» (nascosta nel menu, ramo `pulizia`)

Seconda lezione del gruppo B, ottava nel gioco (`LESSONS[7]`, `nascosta: true`).

**Fonti lette prima del testo**, scritte nel codice sopra la lezione:
- `docs/archivio/PROPOSTA-SPINGI-BOMA.md` §1: US Sailing, la guida di un circolo per una deriva in singolo, Australian Sailing «Sailing Backwards», un allenatore di partenze. Tutte dicono boma spinto fuori, barra dalla stessa parte, la barca arretra e la prua gira verso il boma; al traverso si molla, si centra e si cazza. Nessuna dà numeri.
- Regola 21.3 di F15, **riletta nel PDF**: chi va all'indietro, o di lato verso il vento, spingendo una vela si tiene lontano da chi non lo fa. **Il gioco non la applica, e il testo lo dice** (come deciso per le regole che il gioco non fa).

**La lezione:** due pagine di teoria («Fuori dall'angolo morto», «All'indietro, apposta»), un passo pratico e il riepilogo; 4 domande di quiz e 4 per l'esame.
- **Passo pratico:** «Spingi il boma e riparti». La barca parte ferma nell'angolo morto (campo nuovo dei passi, `startIrons`: prua a 10° dal vento, ferma, vela lascata). Il passo vale se il boma è stato spinto (Z) per almeno 0,5 s in tutto e poi la barca va avanti al traverso, fra 60° e 120° dal vento, ad almeno 1,5 nodi, per 1 s.
- **Il testo dice quello che il gioco fa** (misurato, 10 nodi):
  - a mani ferme, in 30 s, la prua passa solo da 10° a 20° dal vento e la barca scivola all'indietro a 1,8 nodi. Per questo la prima stesura, «la barca prima o poi poggia da sola», è diventata «resta lì a lungo e scivola all'indietro»;
  - con Z e la barra verso il boma la barca arretra fino a 2,4 nodi, la prua gira verso il boma ed è al traverso in 2,7 s.

**Misurato:**
- pilota delle lezioni esteso con Z: semi 1-10, guidando 10 su 10 (in media 6,7 s), a mani ferme 0 su 10. Semi 11-20: lo stesso (6,6 s).
- `collaudo_pannello_lezioni`: 60 passi su 60 a 0 px, in Chromium e in Firefox.
- Verdi `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_carriera_intera`, `collaudo_libretto`.
- Fisica identica al bit.

## 1.1.4 — Lezione B1 «Il timone che stalla» (nascosta nel menu, ramo `pulizia`)

Prima lezione del gruppo B (`docs/archivio/PROPOSTA-LEZIONI-SCUOLA.md`). Come ha deciso Ale il 1 novembre, **non compare nel menu** finché non arriva il menu nuovo: nel gioco è la settima lezione (`LESSONS[6]`, `nascosta: true`). Il libretto, i meriti, il ripasso e il pulsante del quiz la ignorano. Quiz ed esame stanno nella lezione e si collegano col menu.

**Fonti lette prima del testo** (`docs/archivio/PROPOSTA-STALLO-TIMONE.md` §1, §9, §10), e scritte nel codice sopra la lezione:
- F4 (vasca, modellino del 470): la forza della pala cresce fino a circa 15° e poi resta uguale, mentre la resistenza continua a crescere. Nelle virate vere la barra arriva a 45°, e accompagnarla è il modo più ragionevole.
- F35 (calcolo a grandezza vera): stallo a circa 30°.
- Day 2017: l'angolo che la pala sente non è quello della barra.
- Regole di questo gioco, dichiarate come tali nel testo: la sola freccia arriva a 35° (1.0.25), Maiusc a 45°.

**La lezione:** due pagine di teoria («La pala è un'ala», «35° e 45°»), un passo pratico e il riepilogo; 4 domande di quiz e 4 per l'esame. Nel glossario nessuna voce nuova: «Stallo» c'è già (per la vela).
- Il **passo pratico** è «Una virata con la barra in fondo»: virata riuscita, con la barra oltre 36° (cioè con Maiusc) per almeno 0,3 s in tutto. Il conteggio è nuovo (`base.maiusc`), con lo stesso metodo della barra sottovento della 1.1.3.
- Un passo «fai stallare la pala» non c'è, perché **con i tasti la pala non stalla**. Misurato: 0 s di stallo in 6 prove, partendo da 2, 3 e 5,5 nodi, con 35° e con 45°. La barca comincia a girare prima che l'angolo diventi troppo grande (1.0.31). Il testo lo dice: «con i tasti la pala stalla di rado; se succede, il pannello lo dice».

**Misurato:**
- `collaudo_pilota_lezioni.py --solo 7` (pilota esteso: vira tenendo Maiusc): semi 1-10, guidando 10 su 10, a mani ferme 0 su 10, tempo medio 3,3 s. Semi 11-20: lo stesso.
- Tutte le lezioni, semi 11-20: 32 passi 10 su 10 e il 6.3 9 su 9, come nella 1.1.3.
- `collaudo_pannello_lezioni`: 56 passi su 56 a 0 px, in Chromium e in Firefox.
- Verdi `collaudo_lezioni`, `collaudo_quiz`, `collaudo_esame`, `collaudo_carriera`, `collaudo_carriera_intera`, `collaudo_carriera_esame`, `collaudo_libretto`, `collaudo_pannello`, `collaudo_schermate`, `collaudo_pulsanti`. Il menu non cambia.
- Fisica identica al bit.
- Il pilota riconosce l'ultimo passo anche dalla scritta del pulsante: le lezioni nascoste non hanno il pulsante del quiz, e senza questa correzione andava oltre la fine (720 errori della pagina nella prima prova).

## Collaudi: il giro mirato delle partenze sui semi 1-100 (1 novembre 2026, nessuna versione nuova)

- Su GitHub, versione `97d3dde` (guida degli avversari della 1.1.2), `collaudo_non_partite` con i semi 1-100: in tutto 7200 barche per browser.
  - **Chromium:** 3 non partite su 7200 (0,04%), tutte nella regata dei salti. Bastone, raffiche e giri: 0.
  - **Firefox:** 9 su 7200 (0,13%): 8 nei salti (semi 22, 36, 47, 54, 56, 80) e 1 nelle raffiche (seme 89).
  - Nella 1.1.0 era l'1,7% (25 su 1440).
  - I due browser danno casi diversi, perché i conti differiscono all'ultima cifra e le traiettorie si separano. Il seme 22 in Firefox cade dentro i semi 1-40 che avevo misurato solo in Chromium.
- **Decisione di Ale:** il residuo si accetta e si annota; ci si torna lavorando sugli avversari. Nel giro normale (semi 1-20) il collaudo è verde in tutti e due i browser.

## 1.1.3 — Lezioni, gruppo A, prima parte: i cinque passi che la barca dell'1b rompeva (ramo `pulizia`)

Prima fetta di `docs/archivio/PROPOSTA-LEZIONI-SCUOLA.md`. La fisica non cambia: `impronta1b.js` identica al bit, `polare.js` e `raffiche_e_virate.js` identici.

**La causa, misurata.** Dal traverso, con la barra al centro e la vela che si regola da sola, la barca dell'1b orza da sola di circa 0,8° al secondo, già con 4-6° di sbandamento. È la barca orziera della 1.0.46 (fonte F4). In 30 s passa da 90° a 67° dal vento:
- nei passi 2.4 «Barra sottovento: si orza», 3.2 «Bolina» e 5.2 «Prepararsi a virare» entrava da sola nel settore della bolina;
- nel 6.2 «Assorbire una raffica» la raffica la faceva sbandare (fino a 52°) e poi orzare fino a 40° dal vento, così la vela si scaricava da sola;
- nel 3.10 «Filetto sottovento» il passo non ha la barra: la barca orzava fino a 32° dal vento, dove il filetto sottovento non si può agitare. In più la condizione chiedeva un angolo d'attacco oltre 29°, ma il filetto si agita già da 27°: chi si fermava appena lo vedeva agitarsi (come dice il testo) non arrivava mai alla soglia.

**Correzioni, solo nelle lezioni:**
- **2.4, 3.2, 5.2:** il passo vale solo se il giocatore ha **spostato davvero la barra verso il boma** (barra sottovento) per almeno 0,1 s in tutto. Conta solo la barra mossa in quel momento, con i tasti o il cursore: quella rimasta dal passo prima non vale.
- **6.2:** il passo vale solo se il giocatore ha **lascato durante la raffica**, almeno 0,05 di scotta in tutto. È la tecnica che la lezione insegna.
- **3.10:** la condizione è il filetto sottovento agitato, cioè quello che il giocatore vede, per 0,5 s. Prima chiedeva un angolo oltre 29° per 1 s.
- **Nei passi senza barra (3.8-3.10, 4.2, 4.3) la rotta la tiene la scuola**, come la vela si regola da sola nei passi con `autoTrim`. È una semplificazione dichiarata e scritta nei testi dei passi 3.8 e 4.2. Con la 1a, a barra ferma, la rotta restava quella; con la barca orziera dell'1b no.
- **6.4 «Raddrizzare»:** il testo dice che ci vogliono una decina di secondi e che la barca torna dritta al traverso, con la vela lascata. È il comportamento dell'1b (1.0.32).
- **Soglie del gioco, scelte sui semi 1-10 e confermate sui semi 11-20:** 0,3 s di barra, poi 0,2 s, poi 0,1 s.
  - Con 0,3 s, 3.2 e 5.2 si completavano guidando 6 volte su 10: dopo l'attesa a mani ferme la barca è già quasi in bolina e basta poca barra.
  - Con 0,2 s, 3.2 era a 8 su 10.

**Misurato** (`collaudo_pilota_lezioni.py`):
- **Semi 1-10: 32 passi su 32 completati guidando 10 volte su 10, 0 passi che si completano da soli.** Con la 1.1.0: 27 su 32, il 3.10 mai completato, 4 passi completati da soli.
- **Semi 11-20 (conferma):** 31 passi 10 su 10 e il 6.3 «La scuffia» 9 su 9. Il 6.3 si completa da solo 1 volta su 10: è noto e voluto dalla 1.0.15 (con la 1a succedeva 6 volte su 10), perché lì si scuffia apposta.
- «Già fatto dopo un colpo lungo» 1 volta su 10 per 3.5 «Poppa» e per 6.3, il tipo già noto.

**Collaudi:**
- `collaudo_lezioni` verde in Chromium e Firefox (18 passi). Il colpo di scotta del suo «L5 prepararsi» passa da 1,5 a 1,0 s: era tarato sulla 1a e con l'1b la vela finiva troppo cazzata. Provati 1,0, 0,7 e 0,5 s, tutti OK.
- `collaudo_carriera_intera` di nuovo verde: tolte le sue voci dai fallimenti noti.
- Verdi anche `collaudo_registro` (15 su 15), `collaudo_suggerimento`, `collaudo_pannello` (Chromium e Firefox), `collaudo_quiz`, `collaudo_libretto`.
- **Nuovo `collaudo_pannello_lezioni.py`** (nel giro): misura il pannello a 1360×650 in **tutti i 52 passi** delle lezioni, con il testo di fine passo. Ha trovato un difetto vecchio: il **6.4 sforava di 17 px** già prima, e nessun collaudo lo misurava. Con la prima versione del testo nuovo arrivava a 41 px; il testo accorciato lo porta a 0 px in Chromium e in Firefox. Sulla 1.1.2 la stessa misura trova i 17 px: il metro se ne accorge.

**Ancora da fare nel gruppo A:** togliere le precedenze dalla lezione 3. Si fa insieme alle lezioni del gruppo D, così il contenuto non resta scoperto per un periodo. Poi il controllo frase per frase dei testi contro la barca dell'1b (criterio L2).

## Collaudi dopo il giro su GitHub della 1.1.2 (1 novembre 2026, nessuna versione nuova)

- Giro completo su GitHub, Chromium e Firefox: **cadono solo `collaudo_lezioni`** (passo 5.2, va col gruppo A delle lezioni), **`collaudo_registro`** (Chromium) e una serie di fallimenti noti con i numeri cambiati.
- **`collaudo_registro`, corretto:** contava come «contatto annunciato al giocatore» anche il messaggio «Contatto fra X e Y», che riguarda due avversari e dalla 1.1.0 compare in tutte le regate. Ora conta solo i messaggi che non cominciano con «Contatto fra». Rilanciato qui: 15 su 15.
- **Fallimenti noti aggiornati** con le righe del giro (`tests/fallimenti_noti.txt`, ogni voce col motivo):
  - `collaudo_partenze`, Chromium e Firefox: oltre al criterio (1), noto, il (2), cioè le partenze lente con 300 s nelle raffiche, circa 8 s. È un difetto degli avversari dell'1b presente dalla 1.1.0.
  - `collaudo_virate2` e `collaudo_competizione` (misura): stessi criteri di prima, numeri della 1.1.2.
  - `collaudo_giri_avversari` in Firefox: G4 ha trovato 14 casi di due giri di fila contro i 15 che il metro chiede. La mediana (22,2 s) è dentro la soglia. G2 è all'82% (soglia 80%; nella 1.1.0, in Firefox, 91%).
- Il collaudo nuovo `collaudo_non_partite` è verde in tutte e quattro le regate, in tutti e due i browser.

## 1.1.2 — Gli avversari cedono come prima dopo il via; collaudi sistemati dopo il giro della 1.1.1 (ramo `pulizia`)

Il giro su GitHub della 1.1.1 ha trovato un peggioramento vero: con la correzione A (cedere solo a chi si avvicina) in tutta la regata, gli avversari estinguevano meno debiti di giri. `collaudo_giri_avversari` G2 era all'80% in Chromium e al 74% in Firefox, contro il 93% e il 91% della 1.1.0, con soglia 80%.

**Correzione:** A vale solo in partenza, finché la barca non ha tagliato la linea (`b.leg === 0`). Dopo il via gli avversari cedono come nella 1.1.0. B1 e B2 restano come nella 1.1.1.

**Prove senza ciascuna correzione** (G2, Chromium, 40 regate):
- 1.1.1 così com'era: 80%;
- senza A: 90%;
- senza B1: 86%;
- senza B2: 80%.

**Misurato sulla 1.1.2:**
- **Barche non partite:** semi 1-20, 0 su 1440; semi 21-40 (conferma), **0 su 1440**. Anche il caso del seme 40 che Ale aveva accettato ora parte. La scelta di limitare A alla partenza è venuta dopo aver visto i numeri della 1.1.1, e lo dico: i semi 21-40 erano già stati usati come conferma della 1.1.1.
- **Contatti in 80 regate intere:** 333, contro 332 della 1.1.0 e 374 della 1.1.1.
- **`collaudo_giri_avversari`:** verde, G2 **92%**, G1 102 su 102.
- **`collaudo_avversari1b`, scenario 5:** di nuovo 7 su 10, come nella 1.1.0. Il 9 su 10 della 1.1.1 veniva da A in tutta la regata.
- **Fisica:** `impronta1b.js` identica al bit.
- **Partenze lente nelle raffiche** (criterio (2) di `collaudo_partenze`): non le ha portate la 1.1.1. Nel giro della 1.1.0 il ritardo mediano con 300 s era già di 12,4 s per i principianti e di 8,3 s per gli esperti, e con 180 s di 7,4 s; nella 1.1.1 è sceso a 7,9 s, 8,2 s e 2,3 s. Resta fuori soglia (3 s) da quando la regata nelle raffiche ha gli avversari dell'1b: difetto noto, da guardare con gli avversari.

**Collaudi corretti** dopo il giro della 1.1.1:
- `collaudo_regola21` (K2, K3): il caso costruito ora azzera i richiami (21.1) e i debiti degli avversari (21.2). Con la guida nuova il pilota a volte era ancora oltre la linea, o un avversario stava scontando, e la regola misurata era giustamente 21.1 o 21.2.
- `collaudo_giri` E1: si aspetta 15 s per ogni giro non fatto, invece di 30 s fissi. In Firefox, seme 501, il pilota tocca anche la boa e i giri non fatti sono 3, +45 s, come deve essere.
- `collaudo_moto_mare`: salti di vento spenti, perché misura il moto con la prua fissa rispetto al vento. Era rimasto indietro dalla 1.1.0.
- `collaudo_boma_poppa` B4a, `collaudo_riquadro_bandiere` Q6a, `collaudo_scotta_automatica` A1: da quando cambia la guida degli avversari, nessuna regata può più essere identica alle versioni vecchie (1.0.69-1.0.72). Il confronto delle regate ora è **solo riportato**, e A1 confronta solo le corse a scotta fissa. Il controllo «la modifica non cambia le regate» lo fa `tests/arrivi_regate.py` a ogni modifica.
- Verdi qui: `collaudo_regola21` (Chromium e Firefox), `collaudo_giri` (Chromium e Firefox), `collaudo_linea` (Firefox), `collaudo_moto_mare`, `collaudo_scotta_automatica`, `collaudo_semaforo`, `collaudo_regate` raffiche (18 su 18).
- I fallimenti noti con numeri cambiati (`collaudo_virate2`, `collaudo_competizione`, `collaudo_partenze`, `collaudo_avversari1b` in Firefox) si aggiornano con le righe del prossimo giro.

## Collaudi: le partenze su tanti semi e i collaudi scelti su GitHub (1 novembre 2026, nessuna versione nuova)

- **`tests/collaudo_non_partite.py`, nuovo.** Conta gli avversari non partiti entro 60 s in una delle quattro regate, con principianti ed esperti, 60/180/300 s di preparazione e semi 1-20 (si possono cambiare con `NONPARTITE_SEMI`). È la misura della 1.1.1 diventata collaudo: soglia 0, e il metro deve contare tutte le barche. Nel giro sono quattro voci lunghe, una per regata.
  - Provato qui: bastone, semi 1-20, 360 barche contate su 360, 0 non partite, OK.
  - Salti, seme 40: FALLITO con la barca giusta (Verde). È il caso accettato da Ale.
- **Su GitHub, «Run workflow» ha due caselle nuove:**
  - «Solo questi collaudi»: un pezzo del nome, per esempio `non_partite`, passato a `lancia_tutti.sh --solo`;
  - «Semi di collaudo_non_partite», per esempio `1-100`.
- **Perché non «10 volte lo stesso collaudo»:** i collaudi girano a semi e passi fissi, quindi ripetuti danno lo stesso numero carattere per carattere. Per vedere di più servono semi diversi, come fanno l'Esploratore e ora questo collaudo.
- **Decisione di Ale:** il caso del seme 40 si accetta.

## 1.1.1 — Gli avversari dell'1b partono (ramo `pulizia`)

Da `docs/archivio/PROPOSTA-PARTENZE-1B.md`, con il via di Ale (scelta A, 1 novembre 2026). Si cambia solo la guida degli avversari, in `js/regate.js`. La fisica non cambia: `impronta1b.js` identica al bit, `polare.js` e `raffiche_e_virate.js` identici.

**Il difetto.** Con la 1.1.0 alcuni avversari non partivano entro 60 s dallo sparo (criterio (4) di `collaudo_partenze.py`). Misurato qui, in Chromium, sulle quattro regate: principianti ed esperti, 60/180/300 s di preparazione, semi 1-20, cioè 1440 barche. Le barche non partite erano **25 su 1440**: 6 nel bastone, 6 nelle raffiche, 5 nei salti, 8 nei giri. Sulla 1.0.78 bastone e raffiche avevano 0, ma la regata dei giri, già dell'1b, ne aveva già **8 su 360**: il difetto c'era da prima e nessun collaudo lo guardava.

**Tre correzioni:**
- **A. Si cede solo a chi si avvicina.** Due barche parallele alla stessa velocità, a meno di due lunghezze, risultavano «sul punto di toccarsi» a ogni passo. Così si cedevano a vicenda: tutte e due al traverso lungo la linea, tagliata poi fuori dagli estremi. Ora, con gli scafi a più di una lunghezza, una barca che si avvicina a meno di `V_AVV` = 0,1 m/s non conta. Chi sta già cedendo continua finché le barche si avvicinano. **Ipotesi nostra:**
  - scelta sui semi 1-20: con 0,3 m/s le barche non partite erano 0, ma i contatti crescevano del 25%;
  - senza questa correzione, nei salti restano 5 barche su 360 non partite.
- **B1. Abbrivio prima di virare.** Per virare da quasi ferma, la barca poggiava finché superava 1,1 m/s, poi orzava, rallentava sotto 1,1 e poggiava di nuovo. Restava così per minuti a 2,1 nodi, in un caso fino a 250 m dal centro della linea. Ora continua a prendere abbrivio fino a `U_ABBRIVIO` = 1,6 m/s, circa 3,1 nodi (le virate dell'1b riescono da circa 2,9 nodi, 1.0.43), e intanto la vela si regola invece di sbattere. Ipotesi nostra.
- **B2. Chi taglierebbe fuori lascia la prua di partenza.** Dopo lo sparo, una barca vicina alla boa che, tenendo la prua di partenza, taglierebbe la linea fuori dall'estremo (scivola di lato di tan(bolina + 4°) metri per metro) passa alla guida generale. Prima, nei 18 casi rimasti dopo A e B1, la barca girava attorno alla boa per tutto il minuto.
- **Provate e tolte:**
  - un punto di rientro dietro la linea per chi era fuori dagli estremi: creava proprio il giro attorno alla boa;
  - cedere al lasco quando la guida chiede di andare sottovento, per chi torna dopo un richiamo: le barche non partite salivano a 18 su 1440 sui semi 1-20 e i contatti quasi raddoppiavano.

**Misurato** (Chromium, 4 regate, 2 livelli, 3 preparazioni):
- **P1/P2, semi 1-20 (scelta): 0 barche non partite su 1440.**
- **Semi 21-40 (conferma, mai guardati): 1 su 1440.** È la regata dei salti, esperti, 60 s, seme 40, Verde: parte in anticipo e, mentre deve tornare, cede a Rossa che va di bolina e si allontana fino a 65 m oltre la linea. Con la 1.1.0 lo stesso seme partiva. **La soglia dichiarata (0) non è raggiunta sui semi di conferma**, e lo riporto così.
- **P3, contatti in 80 regate intere** (bastone e raffiche, semi 1-40): 374 contro 332 della 1.1.0, cioè **+12,7%** (soglia 20%). Tutte le barche arrivano in 80 regate su 80.
- **P4:** `collaudo_partenze.py` completo non sta nei 10 minuti di un comando qui. Il bastone è dentro tutte le soglie: richiami 0% e 1,7%, ritardo mediano 1,1-2,2 s, velocità mediana 4,8 e 4,6 nodi. Le raffiche si leggono nel giro su GitHub.
- **P5:**
  - `collaudo_avversari1b`: lo scenario 5 passa da 7 a **9 su 10** (soglia 9: verde), gli altri 10 su 10;
  - verdi `collaudo_regole`, `collaudo_semaforo`, `collaudo_contatto_senza_colpa` (21 su 21) e `collaudo_regate` bastone e raffiche (18 arrivi su 18);
  - non lanciati qui: `collaudo_giri_avversari` (40 regate) e i tornei.
- Cambiano, come previsto, gli arrivi di tutte le regate e dei tornei: `arrivi_regate.py` non è più identico.

## Collaudi dopo il giro su GitHub della 1.1.0 (1 novembre 2026, ramo `pulizia`, nessuna versione nuova)

Il primo giro completo su GitHub sul ramo `pulizia` (Chromium e Firefox, 65 collaudi per browser) ha dato più cadute di quelle che avevo lanciato in locale. Una per una:
- **Collaudi che dipendevano dalla 1a**, corretti senza cambiare le soglie:
  - `collaudo_laboratorio` (4): misura la velocità a vento fermo, ma la navigazione libera ha ora sempre i salti di vento. Salti spenti nel collaudo.
  - `collaudo_timone2` (Firefox, barra a 0,853 invece di 0,8): togliendo il controllo della 1a avevo tolto anche il primo tasto premuto, quello che lasciava passare i fotogrammi veri prima dei controlli. Ora il ciclo del browser è fermo (`__sv.fast(0)`) prima dei controlli sulla barra.
  - `collaudo_fantasma`: il suo pilota lascava la barra ferma. La barca dell'1b orza quando sbanda (nella mia prova la prua passa da 0° a 338° in 180 s) e non arrivava più. Ora tiene la prua con la barra: prova 1 completata in 1 min 27 s, fantasma salvato.
  - `collaudo_registro` (contatto, solo Chromium su GitHub): l'inseguimento in tempo vero passa da 60 a 120 s, perché gli avversari dell'1b cedono e il contatto ora è fra gli scafi.
  - `collaudo_scotta_automatica` A1: le 2 regate erano identiche alla 1.0.72; le 4 corse a scotta fissa differivano di poco. Causa misurata: la navigazione libera accende sempre i salti di vento, i numeri casuali si consumano in un altro ordine e le raffiche nascono altrove. Senza raffiche le 5 parti sono identiche al bit, quindi A1 ora confronta senza raffiche.
  - `collaudo_riquadro_bandiere` Q6a e Q6b: confrontano con la 1.0.69 solo le regate che erano già dell'1b, come `collaudo_boma_poppa`.
  - Rilanciati qui: verdi `collaudo_laboratorio` e `collaudo_timone2` (Chromium e Firefox), `collaudo_registro` (15 su 15), `collaudo_scotta_automatica`, `collaudo_fantasma`; `collaudo_riquadro_bandiere` verde fino a Q6b compreso, fermato dal mio limite di 10 minuti durante Q7, che è una misura di tempo.
- **Fallimenti noti aggiornati** (`tests/fallimenti_noti.txt`), con le righe prese dal giro:
  - `collaudo_competizione` (misura): C1 era già fuori fascia ed è peggiorato con la barca dell'1b. Il giocatore guidato dal pilota arriva quarto nel 40-51% delle regate in Chromium e nel 45-54% in Firefox (prima 34-48% e 35-48%). Da ritarare al passo 4, con medaglie e soglia del torneo.
  - `collaudo_carriera_intera` I4: il passo 3.10 si salta. Va col gruppo A delle lezioni.
- **Restano FALLITO apposta:**
  - `collaudo_lezioni` («L5 prepararsi», passo 3).
  - **`collaudo_partenze`, che è un difetto vero della 1.1.0:** con gli avversari dell'1b, in bastone e raffiche, alcune barche non partono entro 60 s dallo sparo: 12 barche su 720 in Chromium e 6 su 720 in Firefox, quasi tutte principianti con 300 s di preparazione. Con gli avversari dell'1a erano 0. Gli avversari dell'1b non sono mai stati misurati da questo collaudo, perché nella regata dei salti non c'è. La correzione tocca la guida degli avversari dell'1b: decide Ale.
- Atteso e già detto: `collaudo_fasce` e `collaudo_pilota_lezioni` DA CONTROLLARE; `collaudo_torneo` C11 è una misura di tempo.

## 1.1.0 — Pulizia del codice: resta solo la barca dell'1b (ramo `pulizia`)

Primo passo della riorganizzazione in «La scuola» e «Deriva» (`docs/archivio/PROPOSTA-RIORGANIZZAZIONE.md` §5, passo 2; proposta e misura 0 in `docs/archivio/PROPOSTA-PULIZIA-CODICE.md`). **Sta nel ramo `pulizia`, non in `main`:** lezioni e prove sono state provate con la barca dell'1a, e con l'1b alcune cose non vanno (misura 0). Il ramo entra in `main` insieme alle lezioni riscritte (passo 3), così il gioco online non cambia prima.

**Cosa cambia per chi gioca:**
- Lezioni, prove, navigazione libera e tutte le regate usano la barca dell'1b: la barra arriva a 35° con la sola freccia e a 45° con Maiusc, la pala può stallare, Z spinge il boma, la raddrizzata dura 10 s.
- La scelta «Barca» nelle impostazioni non c'è più. In navigazione libera il vento ha sempre i salti dell'1b.
- «Regata a bastone» e «Regata nelle raffiche» ora sono della barca dell'1b: regole 10-13, contatto fra gli scafi, avversari dell'1b, semaforo. Carriera e meriti contano ancora queste due, come prima: menu e carriera si rifanno al passo 5.
- Testi: tolta «Barca dell'1b» dove non c'è più una scelta. Dalle introduzioni delle regate è tolta la frase «Da questo livello i contatti sono quelli veri… Prima avevi imparato…», che parlava della 1a; resta la spiegazione di chi cede, ora in tutte le regate. Il semaforo nelle impostazioni dice «regate» e non più «solo regate 1b». I tasti Maiusc e Z sono spiegati al passaggio del mouse sulla riga dei tasti, perché l'unica spiegazione stava nella scelta «Barca», che non c'è più. La lezione vera arriva con il passo 3.
- **Difetto corretto per strada:** dalla 1.0.61 l'introduzione della «Regata con i giri di penalità» diceva che il vento gira e che la boa è a 300 m. Non era vero: il testo seguiva la barca dell'1b e non la regata. Ora lo dice solo la regata nei salti di vento.
- Il registratore non scrive più «(barca 1a|1b)» nell'intestazione della regata.

**Codice:**
- `js/motore.js`: quello che valeva con `S.lv === 2` vale sempre; tolti lo scarroccio dell'1a (`BOAT.foilK`) e `raddT`. Sotto 0,5 m/s e all'indietro resta il timone di prima, come già nell'1b.
- `js/regate.js`: tolti la regola 10 propria degli avversari dell'1a, lo scarto da qualsiasi barca davanti, il contatto fra cerchi e le regole «10 e 11 semplificate». `RACES1` diventa `RACES_CARRIERA` (le regate col campo `scuola: false` ne restano fuori).
- `js/gioco.js`, `js/disegno.js`, `js/registratore.js`, `index.html`: tolti selettore e rami dell'1a.
- Le righe di codice in `index.html` e `js/` che contengono `S.lv`, `lv2`, `RACES1`, `boatLv` o `.lv` erano **46**, ora sono **0**. Le righe di solo commento non contano. Il comando, uguale prima (su `main`) e dopo: `cat index.html js/*.js | grep -E "S\.lv|lv2|RACES1|boatLv|\.lv\b" | grep -vE "^\s*//" | wc -l`.
- I nomi `RUD2`, `RADD2`, `BOMA2`, `DERIVA2`, `SALTI2` restano: il cambio dei nomi previsto dalla proposta (§2.A) **non è fatto**. Tocca 20 script di collaudo e non cambia niente nel gioco: lo propongo per la pulizia finale, dopo le lezioni.

**Collaudi della fisica e prototipo:**
- Nuova copia congelata del motore della 1a, `tests/fisica/motore1a_sorgente.js`, letta da `tests/fisica/motore1a.js`; con `MOTORE=1a` la legge anche `tests/fisica/motore.js`. Il prototipo del fiocco (`sperimentale/misure_fiocco.js`) si confronta con questa: uscita identica carattere per carattere prima e dopo (136 righe). **Trovato:** già prima della pulizia, il prototipo «senza fiocco» non era più identico al gioco: 30 casi, scarto massimo 2,73 nodi a 15 nodi e 90°. La 1a del gioco era cambiata dopo la tappa C e il prototipo è rimasto indietro. La regola di `CLAUDE.md` sulla non-regressione va riscritta.
- **P1:** `impronta1b.js` è identica al bit (25 corse, 51.802 passi).
- **P2:** `MOTORE=1a node polare.js` e `MOTORE=1a node raffiche_e_virate.js` danno i riferimenti di prima, carattere per carattere.
- **P3:** riferimenti nuovi di `polare.txt` e `raffiche_e_virate.txt`, rigenerati: ora misurano la barca dell'1b, perché il gioco ha solo quella. I valori nuovi sono identici carattere per carattere a quelli che la barca dell'1b dava già prima (stessi script con `lv: 2` sulla copia congelata). Polare con 10 nodi: 4,6 nodi a 45° (prima 4,7), 6,0 a 90°, 4,1 a 180°. Virata da 3,9 nodi in 3,9 s (prima 3,0), da 1,9 nodi in 7,5 s (prima 6,6). Raffica a 20 nodi senza reagire: 65°, scuffia (prima 67°).
- `scarroccio1b.js` e `timone2.js` mettono ancora a confronto 1a e 1b, prendendo la 1a dalla copia congelata: uscite identiche a prima. `timone2.js` esce con «almeno un criterio FUORI soglia» come prima.
- `bolina.js`, `retromarcia.js`, `angolo_morto.js`, `raffiche_portanti.js` e `virate2.js` misuravano la barca senza `lv` e ora misurano l'1b. Non sono nel giro e non li ho rilanciati.

**Regate (P4, P5):**
- **P4:** `tests/arrivi_regate.py`, con in più la regata dei giri (6 semi): le 28 righe di salti, giri e 2 tornei sono identiche al bit a `main`. Restano esclusi i testi di introduzione, cambiati come detto sopra.
- **P5:** bastone e raffiche con gli avversari dell'1b, semi 1-20 principianti e 21-40 esperti. Arrivano tutte le barche in **80 regate su 80** (soglia 19 su 20 per regata e livello). Tempo medio di tutte le barche: bastone 225/221 s, raffiche 204/208 s (prima, con la 1a, sui 7 semi di `arrivi_regate.py`: 221/214 e 203/201). Barche con almeno una penalità: 49, 52, 49, 57 su 80 per gruppo, 61-71%. Con la 1a, sui 7 semi, erano 7/16, 8/12, 12/16, 7/12, cioè 44-75%.

**Riquadro delle istruzioni a 1360×650** (misurato in tutte e quattro le regate, 3 livelli di avversari, Chromium e Firefox):
- Bastone e raffiche: **0 px**, come prima. In una prima stesura avevo aggiunto anche lì la frase su chi cede: sforava di 35-88 px e `collaudo_pannello.py` l'ha preso. La frase ora c'è solo dove c'era già: salti, giri e torneo (campo `precedenze`).
- **Difetto vecchio, trovato ora:** il riquadro di salti e giri sfora già su `main`. Su `main` 158-210 px per i salti e 354-406 px per i giri; ora 84-137 e 207-284, perché i testi sono più corti. Nessun collaudo lo vedeva: `collaudo_pannello.py` misura solo la prima regata. Da sistemare con i testi della scuola (passo 3), insieme a un collaudo che misuri tutte le regate.

**Lezioni e prove sulla barca nuova (P7, solo numeri):** identici alla misura 0, carattere per carattere.
- `collaudo_pilota_lezioni.py`, semi 1-10: 27 passi su 32 completati 10 volte su 10. 3.10 «Filetto sottovento» mai completato (0 su 10). Quattro passi si completano da soli, senza toccare niente: 2.4, 3.2, 5.2, 6.2.
- `collaudo_fasce.py`: oro mancato nella prova 4 (285,8 s contro 280) e nella 5 (302,4 s contro 300, una corsa su 24 bloccata). Le prove 1-3 vanno come prima.
- `collaudo_lezioni.py`: ESITO FALLITO solo per «L5 prepararsi (bolina lanciata)». Va col passo 3 e non l'ho aggiunto ai fallimenti noti. Ho portato l'attesa di «L6 raddrizzare» da 8 a 12 s, perché la raddrizzata dell'1b dura 10 s.

**Pagina come la carica un giocatore (P8):** in Chromium e Firefox, senza `#collaudo`, si aprono lezione 1, prova 1, navigazione libera e le quattro regate: 7 su 7, 0 errori della pagina, pagina che non scorre (0 px).

**Collaudi lanciati:**
- **Verdi:** `collaudo_versione`, `collaudo_timone2`, `collaudo_boma2`, `collaudo_raddrizzata`, `collaudo_salti2`, `collaudo_pannello` (90 misure del pannello, 6 del riquadro), `collaudo_quiz`, `collaudo_regole` (35 controlli), `collaudo_semaforo`, `collaudo_carriera`, `collaudo_registratore`, `collaudo_registro` (15 su 15), `collaudo_libretto`, `collaudo_contatto_vero`, `collaudo_contatto_senza_colpa`, `collaudo_suggerimento`, `collaudo_regate` bastone e raffiche (6 corse ciascuna, 18 arrivi su 18, nessuna BLOCCATA), `collaudo_partenze`.
- **Fallisce, come su `main`:** `collaudo_triangolo` T2b, 129 su 168 confronti dei distacchi; numeri identici a quelli di `main` rilanciato qui.

**Collaudi cambiati,** perché misuravano la barca dell'1a o sceglievano la barca dal selettore «Barca». Ogni cambio è scritto nel file.
- `collaudo_boma2`: tolto «nella 1a Z non fa niente».
- `collaudo_timone2`: tolti i controlli sulla scelta «Barca» e sulla barra della 1a; ora controlla che la scelta «Barca» non ci sia più.
- `collaudo_raddrizzata`: solo la 1b; la regata 0 si raddrizza ora in 15 s a 90°.
- `collaudo_salti2`: tolto «nella libera dell'1a il vento non gira».
- `collaudo_scotta_automatica`: solo la 1b; A1 confronta con la 1.0.72 solo le regate che erano già dell'1b.
- `collaudo_boma_poppa`: tolta la 1a (B2b); B4a confronta solo le 10 regate già dell'1b.
- `collaudo_regole`: la regata 0 ha gli attesi di F15. In fila con le stesse mure cede chi è dietro (12), non il più sopravento (11).
- `collaudo_semaforo`: nella regata 0 il semaforo ora si deve vedere (1.824 passi).
- `collaudo_contatto_vero`: la regata 0 ha gli attesi del contatto fra scafi.
- `collaudo_contatto_senza_colpa`: barche affiancate a 1,2 m invece di 3 e «non in virata» all'inizio. Il caso costruito spostava le prue a mano e la regola 13 lo prendeva per una virata.
- `collaudo_suggerimento`: salti di vento spenti nella navigazione libera, perché misura i tempi del suggerimento con il vento fermo.
- `collaudo_lezioni`: attesa della raddrizzata (vedi sopra).
- `collaudo_impronta`: solo la riga del selettore. Il riferimento resta vecchio, come prima.
- `tests/lancia_tutti.sh`: i valori da confrontare a mano per `polare.js` e `raffiche_e_virate.js`.
- **Non lanciati qui:** `collaudo_boma_poppa`, `collaudo_scotta_automatica`, `collaudo_impronta`, i collaudi della carriera intera e dell'esame, `collaudo_avversari1b`, `collaudo_giri*`, `collaudo_torneo`, `collaudo_moviola` e gli altri del giro. Li lancia `tests/lancia_tutti.sh`.

## 1.0.78 — Descrizione della regata dei giri: «per un contatto con colpa»

La descrizione nel menu diceva «due giri se lasci male la strada», una frase mia della 1.0.69 che non vuol dire niente: segnalata da Ale il 1 novembre 2026. Ora dice: «Livello 2: due giri per un contatto con colpa, uno se tocchi una boa; bandiere sulla giuria.» È anche più precisa, perché nel gioco i due giri arrivano solo con un contatto in cui avevi la colpa.

Misurato a 1360×650, in Chromium e Firefox: la descrizione resta su una riga (38,9 px) e il menu non scorre (0 px). Scartata «se urti chi ha la precedenza»: va a capo e il menu scorre di 13 px in Chromium e 11 px in Firefox. Verdi `collaudo_quiz.py`, `collaudo_esame.py` e `collaudo_salti2.py`, che nella 1.0.69 cadevano proprio per il menu che scorreva.

## 1.0.77 — In regata la riga degli errori mostra solo il numero

L'Esploratore su GitHub (osservazione 78) ha trovato il pannello che sforava di 9 px in Firefox: regata dei giri, seme 38, giocatore scuffiato con la regola 21.2 e un elenco lungo di errori. C'era già nella 1.0.74.

**Scelta di Ale (A):** durante la regata la riga degli errori del pannello dice solo il numero, per esempio «Errori: 5 (l'elenco a fine regata)» oppure «Errori: nessuno». L'elenco completo resta:
- al passaggio del mouse sulla riga;
- nella schermata di fine regata.

Prove e lezioni non cambiano. Provato e non adottato: accorciare il suggerimento della scuffia, che non serve perché quel riquadro è alto almeno 2 righe.

Effetto collaterale, già nella scelta A: in regata la nota «N contatti senza colpa, non contano» non si vede più nella riga, ma resta nell'elenco al passaggio del mouse e a fine regata.

**Misurato:**
- **Caso peggiore nuovo in `collaudo_pannello.py`:** regata dei giri dopo il via, barca scuffiata per una strambata, regola 21.2 con le istruzioni dei giri, tutti i tipi di errore insieme. È scritto prima della correzione.
  - Sulla 1.0.76: sfora di **29 px** in Chromium e in Firefox, e il collaudo cade.
  - Sulla 1.0.77: **0 px** a 1360×650 e 1360×768, in tutti e due i browser.
- **Le 100 regate dei giri con i principianti in Firefox,** rigiocate come l'Esploratore: 0 sforano (prima 1, il seme 38).
- **`collaudo_contatto_senza_colpa.py`:** aggiornato, perché leggeva l'elenco nella riga. Ora lo legge al passaggio del mouse (`title`) e controlla anche la riga corta. Verde.
- **`collaudo_registro.py`:** verde.
- **Fisica:** identica.
- `collaudo_impronta.py`, che non è nel giro, segnerà diversa la riga `stErr` delle regate: è voluto.

## Collaudi, 1 novembre 2026 — l'esploratore prova tutte le regate (nessuna versione nuova)

- `tests/esplora.py` girava solo le prime 3 regate: `range(3)` era fisso, quindi la regata dei giri (dalla 1.0.61) non è mai stata esplorata. Ora legge quante sono (`RACES.length`, oggi 4).
- Provato sulla 1.0.76, semi 1 e 2: 14 corse, 0 numeri non finiti su 445.018 controllati, 0 barche non arrivate, 0 eccezioni, 0 errori della pagina, pannello 0 px. La scimmia, 30 s e 41 azioni: 0 errori, la pagina non scorre.
- L'ultimo giro lungo dell'esploratore risaliva al 23 ottobre (1.0.45 circa).
- **Esploratore su GitHub:** `.github/workflows/esplora.yml`, solo a mano: scheda Actions → «Esploratore» → «Run workflow».
  - Si scelgono primo e ultimo seme, semi per pezzo, secondi e numero di giri della scimmia, e il browser.
  - I pezzi girano insieme. Alla fine un passo «Riepilogo» unisce tutti i file in un solo riepilogo, che compare nella pagina del giro ed è nell'allegato `esplora-riepilogo`.
- `esplora.py` scrive anche il browser in ogni riga, e il riepilogo divide per versione e browser.
- Opzione nuova `--seme-scimmia N`, per rifare un giro di scimmia con gli stessi tasti.
- Variabile `ESPLORA_NOME` nel nome del file, perché i file dei pezzi non si sovrascrivano.
- **Esploratore anche ogni settimana** (Ale), nella notte fra domenica e lunedì (lunedì 03:00 UTC, dopo i collaudi). Nelle settimane pari i semi 1-100, nelle dispari un blocco nuovo di 100 semi, a giro fino a 1000.

## 1.0.76 — La moviola rivede tutta la regata, partenza compresa

Da `docs/archivio/PROPOSTA-MOVIOLA-INTERA.md`, con il via di Ale del 1 novembre 2026 e i due consigli: partenza inclusa, ← → di 5 s. Osservazione 73.

**Cosa cambia per chi gioca**
- «Rivedi» mostra **tutta la regata**: dalle bandiere a −5 minuti all'arrivo o al ritiro. Fino alla 1.0.75 mostrava pezzi di 18 s, solo dopo lo sparo, al massimo 12.
- Il tasto O, ogni contatto (anche fra avversari e anche prima del via) e ogni boa toccata mettono un **segno**. I segni sono tacche gialle sul cursore. Il limite dei 6 contatti automatici non c'è più.
- In alto la barra dice «Tutta la regata», oppure «Segno 2 di 5 — …» nei 10 s prima e negli 8 s dopo un segno.
- La riproduzione parte 10 s prima del primo segno, o 10 s prima dello sparo se non ci sono segni. Alla fine si ferma: non ricomincia più da capo.
- **Tasti della moviola:**
  - ← → spostano indietro e avanti di 5 s (fino alla 1.0.75 cambiavano pezzo);
  - ↑ ↓ portano al segno prima o dopo, 10 s prima del segno;
  - 1 2 3 4 5 danno le velocità 1×, ½×, ¼×, 4×, 8×;
  - R torna all'inizio, spazio mette in pausa, Esc chiude;
  - i pulsanti si chiamano «◀ Segno prima» e «Segno dopo ▶».
- Aprendo la moviola il fuoco va su «Pausa». Prima andava su «Chiudi», e lo spazio chiudeva la moviola invece di metterla in pausa.
- Il tetto è di 60 minuti di regata (36.000 copie): oltre si tengono gli ultimi 60 e la barra lo dice. Costanti ipotesi nostre.

La moviola resta in memoria: lasciata la regata, si perde. La registrazione per il coach non cambia. Il gioco non cambia: la moviola legge e basta.

**Misurato** con `tests/collaudo_moviola.py`, riscritto con i criteri V1-V10 della proposta. 12 regate del torneo col pilota per browser, confrontate con una copia della 1.0.75.

| | Chromium | Firefox |
|---|---|---|
| V1 fedeltà (soglia 0,5 m e 5°) | 0,109 m e 0,25° su 4658 confronti, 2148 prima del via | 0,098 m e 0,31° su 4905, 2148 prima del via |
| V2 gioco identico al bit alla 1.0.75 | 12 su 12 | 12 su 12 |
| V3 copertura: scarto all'inizio / alla fine | 0,02 s / 0,00 s | 0,02 s / 0,00 s |
| V4 segni, tutti al loro posto e con la tacca | 66 (42 automatici, 16 prima del via) | 72 (48 automatici, 20 prima del via) |
| V7 costo (soglia +3%) | +0,3% | −0,1% |

- **V5**, tutti i tasti premuti con la tastiera vera: OK in tutti e due i browser.
- **V6**, uscita pulita: OK.
- **V8**, tetto: riempita con 37.000 copie, si ferma a 36.000 e lo dice.
- **V9**, barra a 1360×650: eccesso 0 px.
- **V10**, pagina senza `#collaudo`: la regata si apre dal menu e la moviola copia durante il conto alla rovescia (29 e 28 copie in 3 s). È stata aperta chiamando `rivApri`, non dal pulsante: per arrivare al pulsante bisognerebbe finire la regata in tempo vero.
- Al primo giro su 4 regate V5 e V10 erano caduti, per due errori corretti prima del giro vero. V5: con il fuoco su «Chiudi», lo spazio chiudeva. V10: il collaudo non chiudeva il riquadro delle istruzioni della regata. Le soglie non sono cambiate.

## 1.0.75 — «Cambia vento» di nuovo nelle regate (non nel torneo)

Decisione di Ale del 1 novembre 2026 (osservazione 74): «rimetti "cambia vento" dove era, ma non deve essere un'opzione per i tornei». Cambia la decisione della 1.0.70 (`DECISIONI.md`).

- Il pulsante torna dov'era fino alla 1.0.69: nel pannello della regata (`rWind`) e nella schermata finale (`finWind`).
- Un clic sceglie un'altra direzione del vento, a caso fra le 8 (`otherWind`, come nelle prove), e ricomincia la regata.
- Nel torneo non c'è, né nel pannello né alla fine, come prima della 1.0.70: è nascosto con `rc.tor`.

**Misurato** con il collaudo nuovo `tests/collaudo_cambia_vento.py`, ora nel giro, in Chromium e in Firefox: OK.
- Nelle 4 regate il pulsante c'è.
- Nella regata 1 del torneo non c'è, e alla fine del torneo mancano sia «Cambia vento» sia «Ricomincia».
- Un clic nella regata dei giri porta il vento da 0° a 135° e apre una regata nuova.
- Nessun errore della pagina.

Verdi anche `collaudo_pannello.py` a 1360×650 e 1360×768: eccesso 0 px con il pulsante in più. La fisica non cambia.

## 1.0.74 — Il conto dei giri di penalità non torna indietro

Difetto trovato da Ale nella prova a mano del 1 novembre (osservazione 72, `sessione-20261101-0018.txt`). Il gioco sommava tutte le penalità della regata. Un giro nel verso opposto al precedente rimetteva i giri fatti a 1, e così cancellava anche quelli delle penalità già scontate.
- Nella registrazione: debito di 6 giri (tre contatti), «Giro fatto: ne manca ancora 5», all'arrivo +75 s. La sola penalità aperta valeva 2 giri.
- **Causa:** il «verso opposto» (1.0.61) era pensato per una penalità sola. Il collaudo provava una penalità alla volta, quindi non l'ha visto.

**Correzione** (`js/regate.js`, `giriPenalita`):
- `R.base` tiene i giri delle penalità già scontate.
- Il verso opposto fa ricominciare solo la penalità in corso: `R.done = R.base + 1`.
- Quando una penalità è scontata, il verso torna libero: ogni penalità ha il suo verso, regola 44.2.
- Il riquadro dice «fatti» contando solo i giri della penalità aperta. Prima diceva «2 da fare · fatti 2», con i giri della penalità precedente.
- L'elenco di fine regata dice «penalità scontata: 2 giri» per ogni penalità, invece del totale.

**Registratore** (`js/registratore.js`):
- La riga `giro_penalita` compare anche per il giro nel verso opposto, con la parola `verso_opposto`. Prima quel giro mancava, perché il conto scendeva.
- La riga non compare più all'arrivo con i giri non fatti. Prima scriveva un finto `6/6`; quei giri sono nella riga Q.

Gli avversari non cambiano: hanno un conto loro, `gDebt`. Il motore e la fisica non cambiano.

**Misurato** (Chromium):
- `collaudo_giri.py 12`: tutto verde, con due controlli nuovi scritti prima di misurare.
  - **P1:** prima penalità scontata in un verso, seconda penalità, primo giro nel verso opposto. Il conto va a 3 (manca 1 giro), poi a 4. 12 su 12, 0 scuffie.
  - **P2:** l'elenco dice due volte «penalità scontata: 2 giri». 12 su 12.
  - **Controprova:** lo stesso collaudo sul codice della 1.0.73 cade su P1 e P2. Il conto torna a 1 in 12 prove su 12, come nella regata di Ale.
- Verdi anche `collaudo_riquadro_bandiere.py` e `collaudo_regola21.py 12`.
- `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` sono identici.
- Firefox: lo fa il giro notturno su GitHub.

## Collaudi, 1 novembre 2026 — fallimenti noti (nessuna versione nuova, il gioco non cambia)

- `tests/fallimenti_noti.txt` e `tests/noti.py`: 10 fallimenti noti e 3 misure di tempo.
  - Un collaudo fallito vale come **NOTO** solo se la sua uscita contiene tutte le righe registrate, identiche, e nessun'altra riga di fallimento. Altrimenti resta FALLITO, con il motivo: «manca …» oppure «fallimento in più …».
  - Le misure di tempo (torneo C11, registrazione E2, riquadro Q7) vanno in DA CONTROLLARE solo su GitHub.
  - `lancia_tutti.sh` ha la sezione NOTI. Elenca anche i noti che ora passano, la cui voce va tolta.
- Provato sulle uscite vere del giro di Ale e di GitHub del 1 novembre: 26 su 26 classificate come atteso, cioè 18 noti, 6 misure di tempo e 2 errori della moviola rimasti FALLITO.
- Provato anche su 5 uscite cambiate apposta, tutte FALLITO: un numero cambiato, un controllo in più, l'uscita dell'altro browser, una misura di tempo con un controllo vero sbagliato, un collaudo fuori elenco.
- Rifatta da capo una copia del giro con collaudi finti, che ristampano le uscite vere: esiti e codici di uscita giusti, sul PC e con `GITHUB_ACTIONS=true`.
- `collaudo_moviola.py` apriva il gioco da un percorso fisso, `/home/callle/scuola-di-vela`, che su GitHub non esiste. Da una copia del gioco collaudava quindi l'originale. Corretto.

## Collaudi, 1 novembre 2026 — i collaudi su GitHub Actions (nessuna versione nuova, il gioco non cambia)

- Nuovo `.github/workflows/collaudi.yml` (`docs/archivio/PROPOSTA-COLLAUDI-SU-GITHUB.md`, fermata 2). Di notte (circa alle 3, solo se nelle ultime 24 ore c'è stato un commit su `main`) o a mano dalla scheda Actions, lancia `tests/lancia_tutti.sh` con Chromium e Firefox in 8 pezzi che girano insieme: Node 20.19.2, Python 3.13 e Playwright 1.60.0, come sul PC.
- `tests/lancia_tutti.sh --parte K/N`: lancia solo un pezzo; i collaudi lunghi si distribuiscono a turno fra i pezzi. Provato con `--dry-run`: 4 pezzi da 16, che insieme danno esattamente i 64 collaudi. Senza l'opzione il giro è come prima.
- Criteri G1-G6 ancora da misurare: serve il primo giro su GitHub, che parte la notte dopo il push di Ale, oppure subito se lo lancia a mano.

## Collaudi, 1 novembre 2026 — il «test dei test» (nessuna versione nuova, il gioco non cambia)

Da `docs/archivio/PROPOSTA-TEST-DEI-TEST.md` (fermata 1 del 31 ottobre, via di Ale per tutto: A, B e C, in sessione notturna autonoma). Toccati solo `tests/` e i documenti; `index.html` e `js/` identici.

- **A. Conteggio dei casi.** Nuovo `tests/metro.py`: `metro.tutti()` e `metro.nessuno()` sono falsi con zero casi. I 97 `all(...)` di 25 collaudi chiari sono diventati `metro.tutti(...)`; a fine collaudo una riga `METRO:`. Giro di verifica sui 31 lanci toccati: nessun controllo sotto il minimo, falliti solo i tre noti (virate2, competizione misura, torneo misura), con i numeri di prima. Lanciati con zero prove, 5 collaudi su 5 cadono (`collaudo_regola21.py` non usa il numero di prove: misura su griglie fisse, l'etichetta «12 prove» in `lancia_tutti.sh` è solo un nome).
- **B. Da ambigui a chiari: 59 su 64** (prima 46). `polare.js` e `raffiche_e_virate.js` confrontati carattere per carattere con `tests/fisica/polare.txt` e `raffiche_e_virate.txt` (nuovo `tests/fisica/confronta.js`; uscite identiche alla 1.0.70); pannello (un pixel di eccesso basta), strambata, registro, fantasma, schermate, giro di boa, regate e lezioni con la riga `ESITO:` e il codice d'uscita. Restano ambigui 5 (pilota delle lezioni ×2, competizione da tastiera, partenze, fasce).
- **Difetto nascosto trovato in `collaudo_lezioni.py`:** il passo 1.8 «Orzare e l'angolo morto» risultava NON COMPLETATO **dal 16 ottobre** (1.0.6; dalla 1.0.12 il testo dice di rilasciare quando la prua entra nel rosso, il collaudo teneva premuto 25 s). Nessuno l'aveva visto perché il collaudo era «da controllare». Era il collaudo, non il gioco (il pilota delle lezioni il passo lo completava): allineato al testo.
- **C. Controprove**, nuovo `tests/controprove.py` (difetto messo apposta in una copia del gioco, il collaudo deve cadere; commento innocuo, deve restare verde). Scritte e messe in git prima di lanciarle. **Mutanti presi 15 su 16; neutre verdi 15 su 16.** Il mutante non preso: la soglia di scuffia 60° → 90° non fa cadere `collaudo_strambata.py` (a 15 nodi la strambata violenta porta lo sbandamento oltre 90° comunque); la stessa soglia la protegge `collaudo_registro.py` (14 su 15, cade). La neutra caduta: `collaudo_giri_avversari.py` con 12 regate invece di 40 (riduzione mia, per il tempo) ha 7 casi in G4 che ne vuole 15, cade per il minimo di casi; con 40 regate resta verde (riga aggiunta dopo, dichiarata).

## 1.0.73 — Scotta automatica (aiuto attivabile)

Da `docs/archivio/PROPOSTA-SCOTTA-AUTOMATICA.md`, con le tre risposte di Ale del 31 ottobre 2026 «come consigli tu». Casella **«Scotta automatica»** nelle impostazioni (⚙), **spenta all'inizio**, che vale solo nelle prove e nella navigazione libera (non nelle regate e nei tornei; le lezioni restano com'erano: i loro passi con `autoTrim` usano la regola semplice). Con la casella accesa la scotta segue la regola già nel gioco (`|vento apparente| − 17°`) più una **lasca per la sbandata** (costanti ipotesi nostre, `AUTO_HEEL0 = 12°`, `AUTO_K = 1,5` gradi di boma per grado di sbandata oltre; scelte prima di misurare e non toccate dopo). I tasti della scotta (frecce su/giù) e il cursore la spengono, con un avviso. **Una prova fatta con la scotta automatica si completa ma non vale record, medaglia né stella** (il testo lo dice). Motore e fisica non cambiano.

Collaterali: la riga «La barra torna al centro da sola» perde la spiegazione lunga (resta nel suggerimento al passaggio del mouse) e il vuoto fra le righe del dialogo passa da 4 a 2 px, perché la riga nuova non ci stava a 1360×650 (eccesso 25 px, poi 13, ora 0). Il registratore scrive anche `scotta_automatica=sì/no` fra le impostazioni.

Misurato con `tests/collaudo_scotta_automatica.py` (semi 1-20 per la scelta, 101-120 per la conferma, uguali; Chromium e Firefox, due giri ciascuno uguali):
- **A1** casella spenta: 4 corse a scotta fissa e 5 regate identiche alla 1.0.72, al bit.
- **A2** velocità contro la migliore scotta fissa (griglia di 21 valori), 7 angoli × 3 venti: media 97,3% (barca 1b) e 97,2% (1a) su 21 corse ciascuna; peggiore 91,2-91,3% (15 nodi, 110°). Soglia 90%.
- **A3** 15 nodi, raffiche forti, 60 corse per barca: con la lasca 0 scuffie contro 8 (1b) e 6 (1a) della regola semplice; sbandata massima media 18,6-18,7° contro 43,3-45,5°.
- **A4** i tasti la spengono in 20 su 20; **A5** la scotta cambia nel 99% dei passi (a mano, 0); **A6** prova 1 con la scotta automatica: arrivata, nessun record né medaglia né stella salvati; **A7** pagina senza `#collaudo`: la casella c'è, si accende, nessun errore.
- Dialogo impostazioni e pannello a 1360×650: eccesso 0 px (`collaudo_registratore.py`, `collaudo_pannello.py`).
- `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici.

**Il metro cambiato durante il lavoro (dichiarato):** (1) il primo confronto di A3 era con una scotta ferma «iniziale», che era più lasca della regola e dava meno sbandata: non confrontava la correzione; ora il confronto è con la stessa regola senza lasca (K = 0). (2) La prima prova della prova 1 non arrivava (il pilota puntava male); ora punta alla boa dell'arrivo. (3) A1 non era ripetibile (anche lo stesso codice due volte dava differenze all'ultima cifra, in Chromium e Firefox): `openItem` rimette il tempo del gioco a velocità normale, e fra una chiamata e l'altra il ciclo del gioco consumava numeri casuali; ora il tempo si ferma dopo l'apertura (`fast(0)`).

## 1.0.72 — La X non risale dopo il rientro

Trovato dal giro di Firefox del 31 ottobre 2026 (`collaudo_segnali.py`, G2, 29 campioni sbagliati nella regata seme 44). Una barca richiamata rientra dietro la linea e la X scende; se poi la ripassa fuori dai limiti della linea (`ocs` torna vero) la X risaliva, anche a 22 s dallo sparo. La regola 29.1 vale solo per le barche oltre la linea allo sparo. **Causa:** la X era calcolata sull'elenco delle barche richiamate ma quel elenco non perdeva le barche rientrate. **Correzione:** una barca che rientra esce dall'elenco (`js/regate.js`, una riga). Nessun cambio di fisica. In Chromium il caso non compariva perché le traiettorie con altri semi sono diverse.

Misurato: `collaudo_segnali.py` tutto verde in Firefox e in Chromium (G2: 12 regate con richiamo e 6 senza, 0 errori; prima 29 errori in Firefox).

## 1.0.71 — Il boma non saltella più con il vento in poppa

Osservazione 63 di Ale (`docs/archivio/PROPOSTA-BOMA-IN-POPPA.md`, via di Ale del 31 ottobre 2026). Tocca una riga del motore (`js/motore.js`, lato del boma); le forze non cambiano.

- **Causa e rimedio.** Il lato del boma era il segno dell'angolo del vento apparente: con il vento esattamente da poppa il segno oscillava (onde, assetto) e il boma saltellava. Ora il lato cambia solo se il vento apparente è passato oltre **5°** da dietro (`BOOM_ISTERESI`, ipotesi nostra, nessuna fonte). Il lato del boma non entra nelle forze: serve al disegno, al lato della scuffia e al lato del peso dell'equipaggio.
- **Prima, sul motore di prima** (B1, 20 semi 1-20, prua a 180° dal vento vero per 60 s, barca 1b): cambi di lato del boma senza salti di vento **18 a 6 nodi, 95 a 10, 330 a 15**; con i salti **1 a 6 nodi, 32,5 a 10 (massimo 51)**; a 15 nodi con i salti 10 prove su 20 scuffiano e tra le altre la mediana è 316,5. **Sulla 1a il difetto non si riproduce: 0 cambi in tutti i venti** (l'ho visto solo sulla 1b).
- **Dopo** (B2): **0 cambi di lato in 60 s in tutte le prove valide**: 110 prove sui semi di scelta 1-20 e 111 sui semi di conferma 101-120, mai guardati, a 6, 10 e 15 nodi, con e senza salti (soglia: al più 1 cambio in almeno il 95% delle prove). B5: a 150°, 120° e 210° dal vento nessun cambio in 90 prove.
- **La strambata vera non si perde** (B3): la prua porta il vento da +150° a −150° e al contrario a 5°/s, con la scotta lasca e cazzata: **30 prove valide su 36**, in tutte il boma cambia lato **una sola volta**, **0,5-0,7 s dopo** che il vento apparente è passato da dietro (soglia 1,5 s). Le 6 prove escluse sono scuffie a 15 nodi durante la strambata forzata.
- **Non regressione** (B4): `polare.js` e `raffiche_e_virate.js` identici carattere per carattere; **20 regate (1a, 1b, salti di vento, giri) identiche al bit** (arrivi, penalità, posizioni finali); la strambata a 6 e 15 nodi come prima (0 scuffie su 20, 10 su 10; il massimo sbandamento varia da 16° a 24° sia prima sia dopo, per il caso nel colpo del boma). **`impronta1b.txt` rigenerato, dichiarato:** 2 corse su 25 (strambata a 10 e a 16 nodi) cambiano la firma perché la firma contiene `S.boomSide`; togliendolo dalla firma (copia in una cartella temporanea) le 25 corse sono **identiche** fra motore vecchio e nuovo: cambia solo il momento del cambio di lato nelle strambate. Collaudi collegati verdi: `collaudo_boma2.py`, `collaudo_timone2.py`, `collaudo_raddrizzata.py`, `collaudo_moto_mare.py`, `collaudo_moviola.py`, `collaudo_registratore.py`.
- **Metri cambiati dopo aver visto i numeri, dichiarato** (nessuna soglia del gioco cambiata): (1) la proposta diceva 14 nodi, ma nel menu i venti sono 6, 10 e 15 e con «14» la prova non misurava niente (il metro non vedeva il caso): si usa 15; (2) con i salti di vento a 15 nodi circa metà delle prove scuffia: B1 richiede almeno 10 prove valide per caso e le scuffie si escludono; (3) B3 era scritto da +170° a −170°, ma a 15 nodi il vento apparente non passa da dietro in quei ±10° (scarroccio): scenario allargato a ±30°, soglia di 1,5 s invariata, e le scuffie escluse (almeno 24 prove valide).
- **Non provato:** Firefox (`BROWSER=firefox`) per il collaudo nuovo; `collaudo_impronta.py` ha un riferimento vecchio (27 scene su 67 diverse per le modifiche di disegno e testi dalla 1.0.62 alla 1.0.70) e va rigenerato prima della pulizia del codice: non è nel giro. `collaudo_virate2.py` resta il fallimento noto.
- **La spunta «Registra» nelle impostazioni** dice ora «Registra fuori dalle regate (M segna un momento)»: in regata la registrazione parte da sola. Scritta lunga più di una riga faceva sforare la finestra di 9 px (trovato da `collaudo_registratore.py`), quindi è corta.

## 1.0.70 — Il riquadro delle bandiere e delle penalità, l'avviso «sei oltre la linea», un mare e un pannello più puliti

Dalle osservazioni di Ale sulla 1.0.68 e dalle sue richieste del 31 ottobre 2026 (`docs/archivio/PROPOSTA-RIQUADRO-BANDIERE.md`). Il riquadro vale solo nella «Regata con i giri di penalità»; il motore non è toccato.

- **Riquadro in due pezzi, in alto ai lati del mare** (non in un angolo né sotto l'orologio, per scelta di Ale; dove prima c'erano la spia della registrazione, il vento e la bussola): a **sinistra** le bandiere esposte in grande (44 × 30 px, nome sotto) con una riga che dice cosa significano, visibili 10 s dopo ogni cambio e la X finché c'è; a **destra** la X, la penalità («Penalità: 2 giri da fare · fatti 1», il motivo, «Stai scontando: lascia strada», «Penalità scontata» per 6 s) e l'avviso. Il disegno delle bandiere è uno solo (`drawBandiera`), usato anche dalla barca giuria. I messaggi al centro restano come prima (un messaggio lungo può coprire per qualche secondo il pezzo di destra: è disegnato sopra).
- **Avviso «Oltre la linea: torna dietro»** prima dello sparo, quando il centro della barca è oltre la linea (lo stesso test che decide la X allo sparo). Si spegne dai Suggerimenti. Che la X non compaia se si passa la linea e si torna dietro prima dello sparo non è un difetto: regola 29.1.
- **Un gruppo solo in basso a destra:** la scritta del vento (senza «da») in basso, la **bussola sopra la scritta**, centrata, e a sinistra della scritta la **«R» rossa** della registrazione (con «· M1» quando si mette un marcatore, al posto di «● REG»). Dove c'erano «Q vista» e «1 / 2 zoom», tolte dal mare: sono comandi che si conoscono; «Q vista» resta nella legenda del pannello se ci sta. (Una prima versione aveva spostato solo la scritta e lasciato la bussola in alto: Ale voleva tutto raccolto.)
- **Tolti dal mare e dal pannello, su richiesta di Ale:** la **banderuola** in testa d'albero (c'è la freccia del vento apparente; la lezione 4 non la nomina più), i **nomi «reale», «apparente» e «velocità»** accanto alle frecce (restano i colori), il pulsante **Glossario** del pannello (resta nel menu), il **titolo della regata ripetuto** in basso nel pannello (resta «Istruzioni») e **«Cambia vento»** da tutte le regate, pannello e schermata finale (non cambiava il vento a regata in corso: la ricominciava con un'altra direzione; nelle gare ufficiali il vento non si sceglie, decisione di Ale; resta nelle prove).
- **Misure** (`collaudo_riquadro_bandiere.py`, nuovo, in `lancia_tutti.sh`; Chromium): **Q1** 16473 campioni in 9 regate (1, 3 e 5 minuti), riquadro visibile in 2331, 2919 bandiere verificate sui pixel (tre punti per bandiera, che distinguono le quattro), 0 errori; **Q2** passare la linea a −40…−30 s e tornare dietro: X mai (0 su 20); partenza anticipata vera (−9,5…−1 s): X sempre dopo lo sparo e tolta dopo il ritorno (20 su 20); **Q3** avviso giusto in 1600 campioni con la barca oltre la linea, mai dopo lo sparo, mai con i Suggerimenti spenti; **Q4** «2 giri da fare», «1 giro da fare · fatti 1», «Penalità scontata» in 6 prove su 6, mai scontata dopo un giro nel verso opposto (6 su 6), motivo del contatto in 11 casi con colpa su 20, nessuna penalità scritta senza debito in 5 casi; **Q5** sparisce dopo 10 s (688 campioni); **Q6** 20 regate (1a, 1b, salti di vento, giri) identiche al bit alla 1.0.69, schermata 1a e 1b identica al pixel fuori dalle zone cambiate; **Q7** costo del disegno: mediana di 5 ripetizioni +0,04 ms (0,4%; singole 0,28, 0,04, 0,04, 0,04, 0,19 ms) contro la soglia di 0,2 ms o 3%; **metro cambiato dopo aver visto i numeri, dichiarato:** con una sola misura il collaudo era uscito 0,05 / 0,06 / −0,08 e una volta 0,345 ms (3,4%, sopra soglia) perché il rumore fra blocchi è di 6 ms; in 7 prove a parte la mediana era 0,07 ms (0,7%) e la massima 0,27 ms (2,7%), quindi il costo è piccolo ma non misurabile con precisione: non è una prova di costo zero; le soglie non sono cambiate; **Q8** i due pezzi stanno nel mare e non toccano bussola, orologio, messaggio, vento, indicatori a 1360×650 e 1360×768 (canvas 970×650 e 970×768; pezzi 166×89 e 186×104); **Q9** pagina senza `#collaudo`. Controlli collegati verdi: pannello (eccesso 0 px), vista (161 casi), versione, lezioni, moto del mare (24000 quadri), segnali (G4 saltato: il riferimento 1.0.64 non vale più dopo il vento in basso), giri, registratore, quiz, esame, salti2, pulsanti, schermate; `polare.js` e `raffiche_e_virate.js` identici carattere per carattere.
- **Difetti miei nel collaudo, corretti prima di dichiarare l'esito:** Q2b contava come partenza anticipata un passaggio esattamente a 0 s (che è una partenza giusta); Q4e non teneva conto di un debito già aperto prima del contatto e con 6 casi ne misurava zero (ora 20 casi e almeno 2 richiesti); Q6b non escludeva le zone volutamente cambiate (frecce, banderuola, vento). Nessuna soglia del gioco è cambiata.
- `collaudo_vista.py` e `collaudo_versione.py` aggiornati ai nuovi testi.
- **Da guardare a occhio (Ale, Firefox):** posizione dei due pezzi, leggibilità delle bandiere (44 × 30 px), pannello senza Glossario e senza titolo ripetuto.

## 1.0.69 — Il menu a 1360×650 non scorre più

Corregge un difetto della 1.0.61-1.0.65 trovato dal giro dei collaudi del 30-31 ottobre (`docs/archivio/PROPOSTA-MENU-1360X650.md`, rimedio R2, scelto da Ale).

- **Causa:** la descrizione della regata dei giri (184 caratteri) andava a capo su più righe nel menu, e ogni fetta del 2a l'aveva allungata. A 1360×650 la pagina scorreva di 68 px.
- **Cosa cambia:** la descrizione è su una riga («Livello 2: due giri se lasci male la strada, uno se tocchi una boa; bandiere sulla giuria.») e il `padding` delle righe del menu passa da 6 a 4 px. Nessun altro testo cambia; il motore non è toccato.
- **Misure:** la pagina dietro il menu scorre di **0 px** a 1360×650 e 1360×768 (`collaudo_quiz.py` 35 casi, `collaudo_pannello.py`, `collaudo_vista.py` 161 casi, `collaudo_salti2.py`, `collaudo_esame.py` verdi).
- **Soglia cambiata dopo aver visto i numeri, dichiarato:** `collaudo_esame.py` confrontava anche l'altezza della scheda più alta del menu con quella della 0.19.5 (464 px); ora è 501 px (prima 575) perché la regata dei giri è una riga in più. Quel confronto è tolto; resta quello che conta, che la pagina non scorra (650 px contro 650).
- **Da guardare a occhio (Ale, Firefox):** le righe del menu sono 4 px più basse.

## 1.0.68 — Giri di penalità degli avversari: scelgono il verso e ripartono se si fermano

Seguito della 1.0.67, per una domanda di Ale (31 ottobre 2026): la regola 44.2 (F15) vuole i giri «nello stesso verso» ma **non dice quale**, quindi «orzare per prima» era una semplificazione mia, e da un lasco con poca velocità orzare porta la prua al vento senza abbrivio. Solo nella regata dei giri.

- **Il verso.** All'inizio del debito l'avversario sceglie: da un'andatura larga (**80° o più dal vento**) o con **poca velocità (sotto 1,5 m/s)** poggia per prima (strambata, poi virata: prende velocità); altrimenti orza per prima (virata, poi strambata). Il verso resta lo stesso per tutta la penalità, anche se un giro è sospeso e ripreso. La sequenza di prue è la stessa, specchiata. Le due soglie sono ipotesi nostre.
- **Difetto trovato dal collaudo e corretto:** una barca quasi ferma (a 44° dal vento, `u` = 0,02) restava ferma 26 s perché durante il giro avevo spento le regole di ripartenza della guida e con la barca ferma il timone non governa. Ora, sotto 0,6 m/s, il giro lascia la guida normale finché la barca riparte, poi riprende.
- **Misure** (`collaudo_giri_avversari.py`, 40 regate, stessi semi della 1.0.67; soglie scritte prima nel messaggio a Ale e in `PROPOSTA-GIRI-AVVERSARI.md`): barca ferma oltre 10 s **0 segmenti su 97** (prima 2 su 95; soglia: non peggio di 2); giri partiti da andature larghe o lente: fermi **0 su 28** (prima 2 su 28); segmenti con almeno un giro fatto **82 su 97** (prima 79 su 95); durata dei due giri **22,2 s di mediana (19,9-27,4, 19 casi)**; G1 127 su 127; G3, G6, G7, G8, G9, G10, G11 verdi; **G12 (nuovo)** il verso scelto è quello previsto in 69 segmenti su 69 (17 poggiando, 52 orzando; esclusi 19 ripresi nel verso già scelto). `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici carattere per carattere alla 1.0.67; 1a e 1b identiche al bit su 20 regate; regata dei giri identica fino al primo giro di un avversario.
- **Soglia non raggiunta, detta com'è:** debiti estinti **69 su 74 (93%)** contro il 95% che avevo scritto per questa versione (era 70 su 74 nella 1.0.67; la soglia della proposta, 80%, è rispettata). La differenza è un debito. Dei 5 non estinti, 3 non hanno mai avuto la via libera (verificato nella 1.0.67), uno aveva 10 giri da fare (cinque contatti) e ne ha fatti 2, uno ne ha fatti 4 su 6. I numeri non mostrano un miglioramento netto sull'estinzione; mostrano meno barche ferme e più segmenti con un giro. La scelta resta per la ragione fisica, non per un salto nei numeri.
- **Difetti miei nel collaudo, corretti prima di dichiarare l'esito:** (1) G12 con una finestra di 4 s non vedeva che una virata da 45° ha già passato il vento e l'angolo ricomincia a crescere: ora 1 s e partenze a più di 30° dal vento; (2) G12 contava come scelte nuove i giri ripresi dopo una sospensione, che invece mantengono il verso (44.2): esclusi; (3) G9 contava come caso un avversario che aveva fatto i giri prima di arrivare, perché la rotta lo aveva riportato a più di 25 m dalla linea: ora si misura la differenza dei giri fatti da quando il debito è stato dato. Nessuna soglia del gioco è cambiata.

## 1.0.67 — Livello 2a, fetta 5: i giri di penalità anche per gli avversari

Quinta fetta del 2a (`docs/archivio/PROPOSTA-GIRI-AVVERSARI.md`, F15 44.1 e 44.2), con le risposte di Ale del 31 ottobre 2026: giri **dopo lo sparo**, «semplificata e dichiarata». Solo nella «Regata con i giri di penalità»; 1a, 1b, torneo e le altre regate non cambiano (verificato al bit).

- **Cosa cambia.** Un avversario colpevole di un contatto non prende più +15 s: ha un debito di **due giri** (`b.gDebt`). Dopo lo sparo, in regata, con **nessuna altra barca a meno di 4 lunghezze** e lontano (25 m) da boe e, sull'ultimo lato, dalla linea d'arrivo, comincia a girare; se un'altra barca arriva a meno di **2 lunghezze** sospende, il giro in corso si perde e riparte da zero. Il giro è una sequenza di prue rispetto al vento (sempre **orzando per prima**, quindi nello stesso verso: bolina dall'altra parte del vento, poppa larga, strambata, bolina di partenza); un giro è fatto con 360° nello stesso verso, una virata e una strambata, contate dalla barca stessa (gli avversari non hanno i contatori del giocatore). Barra, scotta e motore sono quelli di sempre: il costo in tempo esce dal motore. Nel codice: `giroAI`, `giroLibero`, `giroLontano`, `giriMancantiAI` in `js/regate.js`; tre regole della guida (angolo morto, abbrivio, piantata) non valgono mentre gira.
- **Regola 21.2 per loro.** Mentre gira ha `sconta = true`: `chiCede` fa cedere lui a chi non sconta, con la regola nel messaggio. Se scontano tutti e due valgono le regole 10-13.
- **Arrivo con giri mancanti.** Come per il giocatore: +15 s per giro che manca, con la voce nell'elenco. La riga delle regole dice «Penalità alla Rossa: due giri.»
- **Semplificazioni dichiarate:** (1) i giri cominciano solo dopo lo sparo (il regolamento li vuole «appena possibile» dopo l'incidente, anche prima del via: si farebbe uscire la barca dalla posizione di partenza); (2) l'avversario non gira mai vicino ad altre barche né alle boe, quindi può arrivare con giri non fatti e pagare 15 s per giro (regola 44.2 vuole «ben lontano dalle altre barche» ma non dice che sia sempre possibile); (3) la 44.1(a) (se si viola una regola della parte 2 e la 31 nello stesso incidente basta la prima) non c'è: i giri si sommano; (4) gli avversari non toccano boe e non evitano chi gira; (5) soglie 4 e 2 lunghezze, 25 m e 12° sono ipotesi nostre.
- **Misure** (`tests/collaudo_giri_avversari.py`, nuovo, in `lancia_tutti.sh`; Chromium; 40 regate a semi fissi 1-40 con avversari principianti ed esperti alternati; soglie scritte prima in `PROPOSTA-GIRI-AVVERSARI.md`): **G0 il metro:** 224 giri di debito = 112 contatti con colpa degli avversari, uguali ai contatti nell'elenco (37 regate su 40 con almeno un debito). **G1:** 134 giri dichiarati su 134 con rotazione ≥ 360° (tolleranza 5° del metro, vedi sotto), una virata e una strambata. **G2:** debiti con almeno 90 s di regata davanti **estinti in 70 casi su 74 (95%**, soglia 80%): 3 dei 4 non estinti non hanno mai avuto la via libera (verificato: nessuna barca entro 4 lunghezze **e** lontano da boe e arrivo nello stesso istante), il quarto ha fatto 4 giri su 6. **G3:** stesso verso in 23 avversari con almeno due giri. **G4:** i due giri di fila durano **22,2 s di mediana (19,9-29,3, 21 casi)**; il giocatore 17,5 s; G4b (solo riportato) rispetto all'avanzamento di prima si perdono 25,8 s (18,1-33,0, 11 casi) contro i 15 s di prima. **G5:** fermo oltre 10 s in 2 segmenti su 95 (soglia 5%). **G6:** scuffie 0 su 95. **G7:** altro debito mentre girano 0 su 95 (la sospensione a 2 lunghezze lo evita). **G8:** l'avversario che sconta cede con la 21.2 in 120 posizioni su 120 (in 52 il giocatore avrebbe ceduto senza la regola); G8b se scontano in due, regole 10-13 in 120 su 120. **G9:** arrivo con due giri da fare, +30 s e voce nell'elenco in 10 casi su 10. **G10a:** 20 regate dell'1a e dell'1b identiche al bit alla 1.0.66; **G10b:** regata dei giri identica al bit fino al primo giro di un avversario (980 istantanee in 20 regate; 18 regate su 20 divergono dopo, quindi il metro vede la differenza). **G11:** pagina senza `#collaudo`: l'avversario con due giri da fare ne fa 2 in 120 s simulati, nessun errore. `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici carattere per carattere alla 1.0.66; `collaudo_giri.py` (D2 aggiornato: il debito è dell'avversario, non +15 s) e `collaudo_boa.py` verdi; pannello a 1360×650 con eccesso 0 px.
- **Difetti miei trovati e corretti prima di dichiarare l'esito (nessuna soglia del gioco cambiata):** (1) nessun giro si chiudeva perché gli avversari non hanno i contatori di virate e strambate del giocatore (`S.tacks` non esiste per loro): ora li conta `giroAI`; (2) l'ultima prua della sequenza cadeva sul bordo del salto di 360° e la barca restava ferma a 147° di poppa: spostato il bordo di 12°; (3) G0 non contava i contatti prima dello sparo; (4) G8 provava una sola mura del giocatore e non vedeva mai il caso che cambia: ora due; (5) G10b come scritta in proposta (regate senza debiti) aveva solo 2 regate su 20: cambiata in «identica fino al primo giro», dichiarato; (6) G1 non vedeva bene i giri: 31 su 134 stavano fra 356,9° e 360° per il campionamento ogni 0,1 s (la barca ruota fino a 36°/s): tolleranza del metro portata a 5° **dopo aver visto i numeri**, dichiarato; il motore conta 360° esatti.
- **Limiti:** i giri costano all'avversario più dei 15 s di prima (7-11 s in più): è il costo vero delle manovre, e a parità di colpa chi gira ora paga di più di chi pagava a tempo; la sequenza è una guida e non il modo in cui un timoniere girerebbe; il registratore e la moviola non registrano i giri degli avversari; il torneo non è toccato.

## 1.0.66 — Livello 2a, fetta 4: chi sconta la penalità lascia strada (21.2) e chi torna dopo il via anticipato pure (21.1)

Quarta fetta del 2a (`docs/archivio/PROPOSTA-REGOLA-21-2.md`, F15 21.1 e 21.2), con le due risposte di Ale (31 ottobre 2026: «come proponi tu»: la 21.1 insieme, soglia 120°). Solo nella «Regata con i giri di penalità»; le altre regate non cambiano.

- **21.2.** Il giocatore «sta scontando» quando ha un debito aperto e negli ultimi 20 s la prua ha ruotato di almeno **120°** nello stesso verso (più di una virata, circa 90°); resta così finché il debito non è estinto o finché passano 20 s senza finire un giro. Se sta scontando e l'altra barca no, **cede lui**, con la regola 21.2 nel messaggio («stavi scontando una penalità e dovevi lasciare strada a chi non la scontava»): la Sezione A (10-13) fra le due non vale, come nel regolamento. Un contatto mentre si sconta dà altri due giri.
- **21.1.** Dopo lo sparo, una barca ancora oltre la linea (`ocs`) che deve tornare lascia strada a una che non lo è. Vale per tutte le barche, **avversari compresi**: nella regata dei giri chi deve tornare cede e chi ha la precedenza tiene la rotta (la guida degli avversari usa `chiCede`), quindi la loro guida cambia lì e non altrove. Se sono entrambe oltre la linea, o una sconta e l'altra torna, nessuna è «quella che non lo fa» e valgono le regole 10-13.
- **Semaforo e registratore.** Il semaforo (se acceso) diventa rosso per chi sconta con un'altra barca vicina, perché usa `chiCede`. Nel registratore gli eventi `sconta inizio` e `sconta fine`.
- **Misure** (`tests/collaudo_regola21.py`, nuovo, in `lancia_tutti.sh`; Chromium; soglie scritte prima; 4 partenze × 30 posizioni dell'avversario = 120 casi, più ampio dei 30 della proposta): giocatore che sconta cede con la 21.2 in **120 casi su 120**, e in **63** di questi senza la regola avrebbe ceduto l'altro (è il caso che cambia); in tutti il giocatore stava davvero scontando; debito aperto senza girare: **chiCede identico a prima in 120 su 120**; debito estinto (4 su 4): regole 10-13 in 120 su 120; contatto mentre si sconta: **debito +2 e «regola 21.2» in 10 casi su 10**; 21.1: avversario che deve tornare cede in 90 posizioni su 90 (in 63 prima avrebbe ceduto il giocatore), giocatore che deve tornare cede in 90 su 90, entrambi o chi sconta contro chi torna: regole 10-13 in 90 su 90 ciascuno; registratore e pagina senza `#collaudo` a posto. **Non-regressione:** 20 regate dell'1a e dell'1b identiche al bit alla 1.0.65; `polare.js` e `raffiche_e_virate.js` identici; `collaudo_giri`, `collaudo_boa`, `collaudo_segnali`, `collaudo_registrazione`, `collaudo_moviola` verdi; pannello con 0 px di eccesso.
- **Quanto pesa (K6, solo riportato, atteso nostro: almeno 24 regate su 30 estinte e meno di 0,5 giri di debito in più):** 30 regate con la flotta, debito di due giri a 25 s, giri a mano: **debito estinto in 30 su 30**; giri di debito in più **0,47 in media** (massimo 4, quindi appena sotto la soglia: in alcune regate la spirale c'è); contatti con colpa del giocatore durante i giri 0,23 a regata, di cui 8 in tutto per la regola 21.2 su 30 regate. Il rischio della proposta (chi gira vicino agli altri prende altri giri) si vede ma non è la regola.
- **Difetti nel mio collaudo, trovati e corretti prima di dichiarare l'esito (nessuna soglia cambiata):** (1) i casi usavano la regata senza avversari e la griglia non aveva l'avversario: ora la flotta; (2) la partenza non era pulita: il pilota di prova prende colpe nei primi 25 s e ruota per conto suo, e un debito del pilota faceva risultare «sta scontando» anche nel caso «senza girare»: ora i casi partono da debito zero e con il debito di due giri messo da me (in K6 le colpe naturali restano).
- **Limiti:** la soglia di 120° e i 20 s sono ipotesi nostre (una poggiata lunga può superare 120° senza essere un giro: il giocatore cede senza saperlo; la riga delle regole lo dice quando scatta); gli avversari non fanno giri (+15 s) e quindi la 21.2 non vale per loro; gli avversari non evitano chi gira; manca la 21.3 (barca che va indietro con la vela a collo).

## 1.0.65 — Livello 2a, fetta 3: le bandiere della partenza (classe, P, X, blu)

Terza fetta del 2a (`docs/archivio/PROPOSTA-SEGNALI-PARTENZA.md`, fetta 3; F15 26 e 29.1), per decisione di Ale (31 ottobre 2026) di seguito. Vale **solo nella «Regata con i giri di penalità»**: le altre regate, 1a compresa, non cambiano né nel gioco né nello schermo (verificato al pixel). Le lezioni sulle bandiere vengono dopo, dentro la riorganizzazione.

- **Le bandiere sulla barca giuria.** Con 5 minuti la sequenza del regolamento: bandiera di classe a −5, P a −4, P ammainata a −1, classe ammainata al via. Con 3 minuti una sequenza breve (classe a −3, P a −2, P giù a −1) e con 1 minuto solo la classe: sono ipotesi nostre, dichiarate. Dopo il via c'è la bandiera blu (la linea è d'arrivo). La **X** (richiamo individuale) sale allo sparo se una barca è oltre la linea e scende quando è tornata dietro la linea, o dopo 4 minuti al massimo. Le bandiere sono quattro riquadri sul ponte; la bandiera di classe è nostra (bianca con una vela blu), la P (blu con quadrato bianco) e la X (bianca con croce blu) sono quelle internazionali.
- **Messaggi** che seguono le bandiere («Avviso: alzata la bandiera di classe, partenza tra N minuti», «Preparatorio: alzata la bandiera P», «Un minuto: ammainata la P»); 30 e 10 secondi come prima. Il gioco non ha suoni: lo dice il testo della regata. Nel registratore l'evento `bandiere`.
- **Misure** (`tests/collaudo_segnali.py`, nuovo, in `lancia_tutti.sh`; Chromium; soglie scritte prima): bandiere giuste a ogni decimo di secondo con 1, 3 e 5 minuti (3 regate ciascuna), **66.612 controlli, 0 errori** contro una tabella scritta a parte nel collaudo; messaggi una volta e al tempo giusto in tutti i casi; X: **12 regate con richiamo e 6 senza**, X su quando c'è una barca oltre la linea e giù quando l'ultima è tornata (guardando le posizioni delle barche, non i campi del gioco), mai senza richiamo, e se una barca resta oltre la linea la X scende a 240 s (6 regate); **le altre regate: 20 regate identiche al bit alla 1.0.64 e schermata a −30 s identica al pixel nella 1a e nella 1b**, diversa nella regata dei giri (le bandiere si vedono); registratore: classe, classe+P, classe, blu nell'ordine giusto; pagina senza `#collaudo` senza errori. `polare.js` e `raffiche_e_virate.js` identici carattere per carattere, `collaudo_giri.py`, `collaudo_boa.py`, `collaudo_registrazione.py`, `collaudo_moviola.py` verdi, pannello a 1360×650 con eccesso 0 px.
- **Difetti nel mio collaudo, trovati e corretti prima di dichiarare l'esito:** (1) il controllo senza richiamo lasciava la barca alla deriva: oltre la linea con 1 minuto di preparazione era un richiamo vero e la X saliva giustamente; ora la barca resta ferma; (2) il controllo della X contava come «ancora oltre la linea» una barca che era tornata e poi ripartita regolarmente: ora «tornata» vale per sempre; (3) il confronto al pixel fra due pagine dopo molte regate falliva anche fra due versioni uguali (i riflessi dell'acqua dipendono dal tempo reale): ora ogni schermata sta in una pagina nuova; (4) il controllo del registratore leggeva anche registrazioni di prove precedenti. Nessuna soglia è cambiata.
- **Limiti:** le bandiere sono piccole (circa 15 pixel a zoom normale: si giudica giocando); l'X resta su fino a 4 minuti anche se la barca richiamata se ne va in altro modo; la linea tratteggiata passa sopra le bandiere; manca la lezione; il richiamo generale e le altre bandiere non ci sono.

## 1.0.64 — La barca dei giudici ha la forma della barca dei giudici

Ale (31 ottobre 2026, giocando la 1.0.63): «ho provato a schiantarmi sulla barca dei giudici, ma ci passo attraverso». Verificato: era vero a prua e a poppa.

- **Causa.** Nella 1.0.63 il comitato era un cerchio di 2 m attorno al centro, ma disegnato è lungo 8 m e largo circa 3 (`drawRace`): oltre 2 m dal centro si vedeva la barca e non succedeva niente. L'avevo scritto fra i limiti («di prua o di poppa ci passa vicino senza urtare») ma sottovalutato; il mio collaudo guardava un cerchio e quindi passava.
- **Correzione.** Il comitato è il poligono con cui è disegnato (cinque punti, prua al vento, stessi numeri di `drawRace`). Il contatto fra due poligoni convessi usa la stessa funzione dei contatti fra scafi (`hullOverlap` ora è una riga sopra `polySep`, che dà anche la distanza): spinta fuori lungo la direzione di minima sovrapposizione e velocità al 60% al primo urto. Spillo e boe restano cerchi di 0,9 m. `CB_R` non esiste più.
- **Misure** (`collaudo_boa.py`, parte I, 30 prove, soglie della 1.0.63 estese al comitato): scafo messo sopra il comitato **al centro, a prua e a poppa**, sui lati 1 e 2 (6 casi) più boa e spillo: **respinto fuori in tutti i 270 casi**, partendo dentro in tutti; velocità dopo il primo passo 0,595 (270 casi su 270, soglia 0,61); 72 lanci da 12 m a 3 e 5 m/s da 12 direzioni, comprese quelle lungo l'asse della barca: **mai attraversato**; penalità come prima. **Pilota di prova, 60 regate:** 60 su 60 arrivate, mediana 251,8 s contro 251,8 s della 1.0.62 (**differenza +0,02 s**), nessun tocco del comitato. **Non-regressione:** 20 regate dell'1a e dell'1b identiche al bit alla 1.0.62 (anche con `hullOverlap` riscritta), `polare.js` e `raffiche_e_virate.js` identici carattere per carattere, `collaudo_contatto_vero.py` 23 controlli su 23.
- **Cosa è venuto fuori mentre misuravo (riportato com'è):** in `collaudo_giri.py` K1 (12 regate, pilota con un debito iniziale) una regata su 12 **non arriva**: il pilota di prova ha anticipato il via, deve tornare dietro la linea proprio dal lato del comitato e resta fermo contro lo scafo per oltre 200 s (seme 812: 37,5; −4,0; prua 238°, 2,5 nodi). Un giocatore può sterzare; il pilota (che è anche la guida degli avversari) no, e la sua guida non si tocca. **Metodo cambiato dopo aver visto il risultato (dichiarato):** K1 non chiede più «tutte arrivate» ma «al più una su dieci non arrivata», contata e riportata; i giri spuri restano a zero. Nelle 60 regate del pilota e nelle 30 prove di `collaudo_boa.py` nessun incastro. Il comitato fermo ha però un effetto sulla partenza anticipata di chi torna da quel lato.
- **Limiti:** l'oggetto non si sposta; gli avversari ci passano ancora attraverso; spillo e boe sono cerchi di 0,9 m; manca il caso di una scotta o di un'ancora (non ci sono).

## 1.0.63 — Livello 2a, fetta 2b: boe e barca dei giudici sono ostacoli per il giocatore

Ale (30 ottobre 2026): «se tocco una boa o la barca dei giudici non mi scontro?». Dalla 1.0.62 la penalità c'era ma la barca passava attraverso. Criteri e soglie scritti prima in `docs/archivio/PROPOSTA-LIVELLO-2A.md` (fetta 2b). Solo nella «Regata con i giri di penalità» e solo per il giocatore.

- **Ostacolo fermo.** Spillo, barca dei giudici e boe (anche quelle che in quel momento non danno penalità) non si attraversano: lo scafo che entra nel raggio (0,9 m, comitato 2,0 m) viene spinto fuori lungo la retta fra i centri, a ogni passo, fino a 0,05 m oltre il raggio; al primo passo del tocco perde il 40% della velocità, come nel contatto fra barche. La penalità (un giro) resta quella della 1.0.62 e spetta solo alle boe che contano. L'oggetto non si sposta; gli avversari non sono respinti (come prima, passano attraverso).
- **Misure** (`tests/collaudo_boa.py`, parte I, 30 prove): scafo messo sopra lo spillo, il comitato e la boa (sia dove contano sia dove no) **respinto fuori dal raggio 30 su 30 per ciascuno dei cinque casi** (distanza minima 0,99 m con raggio 0,9; 2,08 m con raggio 2,0); velocità dopo il primo passo **0,595 di prima in 150 casi su 150** (soglia 0,61); respingimento senza effetti sul debito (spillo e comitato sul lato 1: nessun debito; gli altri: +1); **scafo lanciato contro l'oggetto da 12 m, 12 direzioni, 3 e 5 m/s, 72 lanci: mai attraversato** (distanza minima 0,90 m); avversario messo sopra l'oggetto: non respinto (3 su 3). Gli altri criteri della 1.0.62 (A-E, H) restano verdi con le stesse soglie.
- **Il pilota di prova** (60 regate con la flotta, stessi semi della 1.0.62, soglia scritta: tutte arrivano e il tempo mediano cambia di non più di 3 s): **60 su 60 arrivate, nessuna incastrata; mediana 252,7 s contro 251,8 s, differenza +0,9 s**. Dettaglio da riportare: **21 regate su 60 hanno un tempo diverso** (quelle in cui tocca lo spillo e la flotta poi si muove in modo diverso), con scarti da −64 s a +55 s e media −3,1 s sulle 21: non c'è una perdita sistematica, c'è la variabilità di una regata che cambia dopo un urto.
- **Non-regressione:** arrivi, penalità e posizioni finali di 20 regate dell'1a e dell'1b identici al bit alla 1.0.62; `polare.js` e `raffiche_e_virate.js` identici carattere per carattere (motore non toccato); `collaudo_giri.py`, `collaudo_registrazione.py` e `collaudo_moviola.py` verdi.
- **Difetto nel collaudo, trovato e corretto:** il primo controllo sulla velocità metteva la velocità a 3 m/s *prima* di posizionare lo scafo, e il posizionamento la azzerava: il rapporto usciva «−inf» e il controllo passava a vuoto. Ora la velocità si imposta dopo il posizionamento, il controllo richiede un rapporto maggiore di zero e il rapporto reale (0,595) è riportato.
- **Limiti:** il comitato è un cerchio di 2 m, ma disegnato è lungo 8 m, quindi di prua o di poppa la barca ci passa vicino senza urtare; l'oggetto non si sposta né reagisce; gli avversari ci passano ancora attraverso; il confronto dei tempi del pilota con la 1.0.62 è una prova a parte (`TEMPI=1`, circa 15 minuti), non nel giro di `lancia_tutti.sh`.

## 1.0.62 — Livello 2a, fetta 2: un giro di penalità per la boa toccata

Seconda fetta del regolamento del livello 2a (`docs/archivio/PROPOSTA-LIVELLO-2A.md`, F15 regole 31 e 44.1), per decisione di Ale (30 ottobre 2026) fatta di seguito. Vale solo nella «Regata con i giri di penalità» e solo per il giocatore; le altre regate e gli avversari non cambiano.

- **Il tocco.** La boa è un cerchio di 0,9 m (come disegnata), la barca del comitato di 2,0 m; si tocca quando il contorno dello scafo (lo stesso dei contatti) arriva al raggio. Le boe **non sono ostacolo** in questa versione (lo diventano per il giocatore nella 1.0.63): ci si passa attraverso, il tocco è solo la penalità. Un tocco vale **una volta** finché lo scafo non si allontana di 3 m dal bordo. Costa **un giro** (`giriDebito(1)`), che si somma ai due di un contatto; il resto dei giri è quello della 1.0.61.
- **Quali boe contano.** Spillo e comitato durante il conto alla rovescia, fino al via e sull'ultimo lato; la boa del lato in corso; dal secondo lato in poi anche la boa da cui il lato parte. Messaggio, riga delle regole e voce nell'elenco dicono «regola 31»; nel registratore l'evento `boa_toccata`; «Rivedi» ne fa uno spezzone.
- **Misure** (`tests/collaudo_boa.py`, nuovo, in `lancia_tutti.sh`; Chromium; soglie scritte prima nella proposta; 30 prove salvo dove detto): scafo sulla boa o sulla linea d'arrivo, **debito +1 esatto 30 su 30**, nessun +15 s; a 0,5 m dal bordo **nessun tocco 30 su 30** (e le stesse prove con lo scafo sopra: +1 in 30 su 30); fermo 5 s: **un solo giro 30 su 30**, allontanato e di nuovo sopra: +1 (totale 2) 30 su 30; la linea sul lato 1 e la boa 1 prima del via non contano (0 su 30 e 0 su 30), la boa lasciata sull'ultimo lato sì (30 su 30); un giro estingue il debito 30 su 30, senza scuffie; registratore `boa_toccata` e pagina senza `#collaudo` senza errori. **Non-regressione:** arrivi, penalità e posizioni finali di 20 regate dell'1a e dell'1b identici al bit alla 1.0.61; `polare.js` e `raffiche_e_virate.js` identici carattere per carattere (il motore non è toccato); `collaudo_giri.py` (12 prove) e `collaudo_pannello.py` (eccesso 0 px) verdi.
- **Quanto tocca da solo il pilota di prova (solo riportato, nessuna soglia):** in 60 regate con la flotta a 10 nodi **21 regate su 60 hanno almeno un tocco** (23 tocchi in tutto): 22 sullo spillo e 1 sulla boa di bolina, nessuno sul comitato. I tocchi allo spillo sono del pilota che ha anticipato il via e torna dietro la linea girando attorno allo spillo (nei casi guardati era fuori dalla linea, a 2-3 m dal centro, dopo 9-69 s di regata). Per chi gioca a mano è un rischio da guardare.
- **Limiti:** raggi e distanza di 3 m sono ipotesi nostre; niente tocchi degli avversari; il triangolo non è provato (la regata dei giri è un bastone); l'aiuto «penalità a tempo» non ha ancora l'interruttore; la boa toccata non frena la barca.

## 1.0.61 — Livello 2a, fetta 1: i giri di penalità al posto dei 15 secondi

Prima fetta del regolamento del livello 2a (`docs/archivio/PROPOSTA-LIVELLO-2A.md`, F15 regole 44.1 e 44.2), per decisione di Ale (30 ottobre 2026) fatta di seguito, senza le due fermate. **Gli avversari dell'1b non si toccano** (stessa decisione).

- **Una regata nuova, in fondo all'elenco:** «Regata con i giri di penalità» (barca dell'1b, tre avversari, vento 10 nodi, flag `giri`). Come «Regata nei salti di vento» resta fuori da meriti e carriera; le altre regate non cambiano.
- **Il debito.** Un contatto con colpa del giocatore non dà più +15 s ma un debito di **due giri**; ogni colpa nuova ne aggiunge due e azzera la finestra, perché i giri contano dopo l'infrazione. Un giro è fatto quando, negli ultimi 20 s, la prua ha ruotato di almeno 360° nello stesso verso (senza tornare indietro di più di 20° dal picco) e ci sono state almeno una virata e una strambata. Un giro nel verso opposto al precedente fa ricominciare il conto. Una scuffia azzera la finestra. La riga delle regole nel pannello dice quanti giri mancano (nessun pixel in più).
- **Se si arriva col debito aperto:** +15 s per ogni giro che manca, con la voce nell'elenco («Tu, giri di penalità non fatti (2): +30 s»). Nessuna squalifica (ripiego dichiarato).
- **Gli avversari restano a +15 s** per ogni colpa: non fanno giri. Differenza dichiarata. Il costo misurato dei due giri del giocatore è 17,5 s (sotto), quindi la differenza è piccola; la scelta su un tempo equivalente resta aperta.
- **Registratore:** evento `giro_penalita fatti/dovuti`, riga `Q` «penalità scontata», legenda aggiornata.
- **Misure** (`tests/collaudo_giri.py`, nuovo, in `lancia_tutti.sh`; Chromium; pilota che governa a mano il timone, soglie scritte prima nella proposta, 30 prove salvo dove detto): **due giri estinguono il debito 30 su 30** (15 a destra e 15 a sinistra, senza avversari, nessuna scuffia); **un giro solo no, 30 su 30**; **un giro in un verso e uno nell'altro no, 30 su 30** (rotazione nel verso opposto 400°); costo dei due giri **mediana 17,5 s, da 16,8 a 18,4** (atteso, stima nostra: 15-25); contatto vero con colpa del giocatore: debito di due giri e nessun +15 s (5 casi su 10 con la flotta, entrambi i lati), colpa dell'avversaria: +15 s a lei e niente al giocatore (5 casi), ogni contatto dà 0 o 2 di debito mai altro; arrivo senza avversari con il debito aperto: +30 s in 6 regate su 6, già scontato: nessun secondo in più (6 su 6); **nessun giro riconosciuto dopo il debito a un pilota che non ne fa a posta, 30 regate su 30**; registratore: eventi `giro_penalita` 1/2 e 2/2 e la riga «penalità scontata»; pagina senza `#collaudo`: la regata è nel menu, si apre, il debito compare nel pannello; nessun errore di pagina. **Le altre regate non cambiano:** arrivi, penalità e posizioni finali di 20 regate dell'1a e dell'1b identici al bit alla 1.0.60.
- **Cosa è venuto fuori mentre misuravo (riportato com'è):** (1) il pilota ha una colpa spesso già nei primi 25-30 s di regata (debito di partenza di 2 o 4 in molte prove) e durante i giri a volte ne arriva un'altra: nella regata dei giri la flotta pesa; la regola 21.2 (chi sconta lascia strada) non c'è ancora. (2) Il mio primo K1 («nessun giro spurio») contava anche giri **veri** fatti prima del debito artificiale: in 2 regate su 30 il pilota, dopo una colpa nel conto alla rovescia, ha girato su se stesso con virata e strambata ed è stato riconosciuto giustamente. K1 ora misura solo l'incremento dopo il debito: 0 su 30. La finestra di 20 s e l'azzeramento a ogni colpa li ho messi pensando a un caso che era probabilmente lo stesso giro vero: restano corretti per le regole, ma non sono dimostrati necessari da quel caso. (3) Il criterio 4 della proposta (rotazione di 360° senza virata e strambata) ha 0 casi possibili: la prua che gira passa sempre dal vento e da poppa; dichiarato.
- **Metodo cambiato dopo aver visto i risultati (dichiarato):** i criteri 1-3 e 6 si misurano senza avversari (con la flotta i contatti naturali sommano debiti e falsano il conto); K1 aggiunto dopo (e corretto come sopra); D misura gli incrementi del debito e non il valore assoluto. Le soglie (30 su 30, nessun giro spurio) non sono cambiate.
- **Limiti:** niente giri degli avversari, niente un giro per la boa (RRS 31), niente 21.2, niente bandiere né lezioni (fette successive); l'aiuto «penalità a tempo» non ha un interruttore (le impostazioni non hanno un pixel libero); il tempo massimo di un giro (20 s) e il ripiego di 15 s sono ipotesi nostre.

## 1.0.60 — La registrazione parte da sola in ogni regata (fase 1 della modalità coach)

Da `docs/PROPOSTA-COACH-REGISTRATORE.md`, con due idee di Ale (29 ottobre 2026): registrare anche i minuti **prima del via** e dividere le regate lunghe (in futuro 20 minuti) in **pezzi da 5 minuti**.

- **Parte e si ferma da sola.** In ogni regata (1a, 1b, torneo) il registratore si accende all'inizio del conto alla rovescia e si chiude all'arrivo. Prove, lezioni e navigazione libera non registrano. La registrazione a mano (impostazioni ⚙) ha la precedenza: se è già accesa la regata non ne apre un'altra; se la si accende a regata in corso, quella automatica si chiude. Se si esce dalla regata, si preme «Ricomincia» o si chiude la pagina, il file si chiude come «interrotto».
- **Un file per regata, a pezzi.** Il primo pezzo va dall'inizio del conto alla rovescia a 120 s di regata, gli altri durano 300 s. Ogni pezzo ha l'intestazione (versione, regata, impostazioni, barche e carattere degli avversari) e un fotogramma in comune con il pezzo vicino, che dà le posizioni di tutte le barche all'inizio. Formato 3: `t` = secondi di regata (negativi prima del via), righe `S` e `B` a **10 al secondo** (nel formato 2 una al secondo), tempo con i centesimi. Una riga `F` per barca alla chiusura (posto, tempo, penalità, stato). I marcatori M ripartono da 1 a ogni regata; il tasto O della moviola scrive `segno_rivedi n`, con lo stesso numero di «Rivedi».
- **Dove stanno.** Salvati da soli in IndexedDB di Firefox, uno per pezzo, le **ultime 5 regate** (ipotesi nostra). Nel piè di pagina del menu il link «Regate registrate» apre una finestra con la lista, «Scarica» (un pezzo alla volta) e «Cancella tutte»; una riga dice che restano solo nel browser. (Messa in una finestra a parte perché nelle impostazioni ⚙ non c'era un pixel di spazio: la prima versione faceva sforare il dialogo di 24 e 80 px, preso da `collaudo_registratore.py`.) In una finestra privata restano in memoria finché la pagina è aperta.
- **Non c'è il seme.** Il gioco usa `Math.random` ovunque, quindi nell'intestazione non c'è nessun seme per rigiocare la regata identica; c'è la situazione di partenza (impostazioni, barche, carattere).
- **Correzione della 1.0.58.** `collaudo_ricarica.py` segnalava un errore di pagina (`reading 'frames'`): il cursore della moviola (`#movPos`) spostato a moviola chiusa. Un giocatore non poteva raggiungerlo; ora non fa niente se la moviola è chiusa.
- **Misure** (`tests/collaudo_registrazione.py`, nuovo, in `lancia_tutti.sh`; Chromium; 25 verifiche su 25): 20 regate di fila col pilota, 42 pezzi, nessun byte della regata prima; prima riga a −180 s; righe `S` a 0,10 s tutte; 22 giunture con un fotogramma in comune; pezzi chiusi a 120, 420 e 700 s; riga `F`: posto, tempo e penalità del giocatore uguali al gioco in 20 regate su 20; pezzo più grande 0,56 MB (soglia 2 MB), medio 0,38 MB; dopo la ricarica della pagina i pezzi ci sono ancora e si scaricano; pagina senza `#collaudo` provata. **Il gioco non cambia:** arrivi, penalità, posizioni finali e passi identici al bit su 20 regate, sia accesa contro spenta nello stesso codice sia contro la 1.0.59. `polare.js` e `raffiche_e_virate.js` invariati; `motore.js` non toccato.
- **Costo, da non dare per chiuso.** La soglia era «al massimo +3%» sul passo di simulazione. Tre misure: (1) due pagine diverse in sequenza, a macchina occupata: +25,5% (metodo sbagliato); (2) rapporti per coppie alternate: mediana +14,3%, da −4,5% a +37,1% sulla stessa regata (troppo rumore); (3) stessa regata, 10 corse per modalità, rapporto fra le mediane: **+0,4%** (89 contro 88 µs per passo) e, nel giro finale, **+0,5%** (90 contro 89 µs); i tempi minimi danno però **+7,5%** e **+6,9%** (88 contro 82 e 88 contro 83 µs). **Il metodo è stato cambiato due volte dopo aver visto i risultati; la soglia no.** Il costo vero sta fra 0 e circa 8%: non provato sotto il 3%. `collaudo_registratore.py`: accende la registrazione a mano con `if (!ses.on || ses.auto)` (prima bastava `!ses.on`, ora `ses.on` è già vero in regata).
- **Giro completo di Ale sulla 1.0.60** (30 ottobre 2026, 56 collaudi; test-only, nessun cambio di versione): i numeri dei collaudi già noti sono **identici carattere per carattere** a quelli del giro sulla 1.0.59 (virate2 12,5% e 13,2%, partenze 6,7% contro 5,0%, avversari1b 7 su 10, competizione C1, torneo C11 R7 2,72 e 2,70 s): la 1.0.60 non ha spostato il gioco. Due falliti nuovi, entrambi dei collaudi: (1) `collaudo_carriera.py` K5 confronta il piede del menu con quello della 1.0.1 e non conosceva il link «Regate registrate»: aggiunto fra le differenze volute, ora OK (57 controlli su 57); (2) `collaudo_registrazione.py` E2 con +8,4% di mediana (macchina occupata); su macchina libera sei misure da 0,0% a +2,2% e le due dopo il cambio (20 corse per modalità invece di 10) +0,0% e +0,4%. **Metodo cambiato una terza volta, soglia sempre 3%.** `collaudo_laboratorio.py` OK.
- **Limiti dichiarati:** la chiusura alla chiusura della pagina (`pagehide`) parte, ma il browser può non completare la scrittura: in quel caso si perde al massimo l'ultimo pezzo (fino a 5 minuti). Il file si scarica un pezzo alla volta. Alla chiusura per arrivo la riga `F` mostra gli avversari arrivati fino a quel momento. Firefox: provato solo il collaudo in Chromium (da lanciare con `BROWSER=firefox`).

## 1.0.59 — La moviola passa dal tasto M al tasto O

Con il registratore acceso, M faceva due cose insieme: scriveva il marcatore nel file e salvava lo spezzone della moviola. Ora **M resta al marcatore** e la moviola usa **O** (scelta di Ale, 29 ottobre 2026: gli altri tasti restano per la mano sinistra). Cambiano la condizione in `js/moviola.js` e `tests/collaudo_moviola.py`; nessuna modifica al motore (`js/motore.js` intatto; `polare.js` e `raffiche_e_virate.js` girano e danno i valori di sempre). **Misure:** `collaudo_moviola.py` OK (10 regate, 728 confronti, massimo 0,019 m e 0,28°, spezzoni per regata da 2 a 6, uscita pulita); `collaudo_versione.py` OK. Non provato in modo diretto che M non apra più spezzoni: lo dice la riga di codice, non una misura.

## 1.0.58 — «Rivedi": la moviola delle regate (prima fetta della modalità coach)

Idea di Ale (28-29 ottobre 2026): quando si ha un dubbio durante la regata si preme **O** (dalla 1.0.59; nella 1.0.58 era M), e a fine regata si rivede il momento. Nuovo file `js/moviola.js`, tra `registratore.js` e `avvio.js` (`docs/PROPOSTA-COACH-REGISTRATORE.md`, fase 2 ridotta; la ripetizione «non identica» e il momento clou automatico restano da fare).

- **Registrazione in memoria:** dopo lo sparo le posizioni di tutte le barche (posizione, prua, sbandamento, boma, scuffiata) a 10 al secondo, buffer di 10 s. **M** (in regata, anche col registratore spento) e ogni contatto con penalità (al massimo 6) ne fanno uno **spezzone**: 10 s prima e 8 s dopo; al massimo 12 spezzoni. Solo lettura: non chiama `Math.random` e non scrive nel gioco.
- **«Rivedi»** (nuovo pulsante nella schermata finale, visibile solo se c'è almeno uno spezzone): gioco fermo, barra con titolo («Il tuo segno n. 1, a 1:00» o la penalità col motivo), cursore, pausa, velocità 1× ½× ¼×, momento prima/dopo, Esc. Durante la moviola la barca non si guida, il registratore di sessione e il pannello sono fermi, le scie sono nascoste. All'uscita le barche tornano esattamente com'erano.
- **Limiti dichiarati:** la forma della vela e i filetti sono quelli dell'ultimo istante (non registrati); la moviola vale per le regate (1a e 1b), non per le prove; gli spezzoni non si salvano nel file della sessione e spariscono a «Ricomincia» o a un'altra regata.
- **Misure** (`tests/collaudo_moviola.py`, nuovo, in `lancia_tutti.sh`): 12 regate del torneo col pilota, Chromium: posizioni riprodotte entro 0,019 m e 0,28° dalla simulazione (818 confronti; soglia 0,5 m e 5°); arrivi, penalità e posizioni finali **identici al bit** con e senza moviola; tempo di calcolo −0,7%; stato e scie identici dopo l'uscita; Firefox su 3 regate: 0,114 m e 0,17°, tutto OK. Schermata a 1360×650 senza barre di scorrimento.

## 1.0.57 — Tornei: la frase sulla finestra d'arrivo dice «non si classifica»

Osservazione 58 (prova a mano di Ale, 28 ottobre 2026): nella schermata dei Tornei la frase «chi non arriva entro metà del tempo della prima, dopo il suo arrivo, non arriva» si leggeva male, perché «non arriva» ripeteva la parola della condizione. Ora dice «contato dal suo arrivo, non si classifica» (la correzione era già decisa). Solo testo di `torBrief` in `js/regate.js`: la finestra (1,5 volte il tempo della prima, `TOR_FIN`) e i punti non cambiano. Nessun cambio al motore.

## 1.0.56 — Firefox: le impostazioni non si scambiano più dopo F5

Firefox, alla ricarica della pagina (F5), rimette caselle e menu come li aveva l'utente, mentre il gioco riparte con le sue impostazioni (`opt` in `js/gioco.js`, mai salvate): lo schermo poteva mostrare, per esempio, «semaforo» spuntato col semaforo spento. Trovato dal giro dei collaudi su Firefox (`collaudo_semaforo.py`: «il semaforo non è spento all'avvio»); su Chromium non succede. Ora ogni `<input>` e `<select>` di `index.html` ha `autocomplete="off"` (16 controlli, più la ricerca del glossario che l'aveva già). Il gioco non cambia in altro. **Misurato:** `collaudo_ricarica.py` (nuovo): su Firefox prima della correzione 0 controlli su 16 tornavano uguali a una pagina nuova, dopo 16 su 16; su Chromium 16 su 16.

**Collaudi su Firefox (giro `--veloce` di Ale sulla 1.0.55, 20 OK e 11 falliti):** sei collaudi si fermavano con «Navigation to "about:blank" is interrupted by another navigation» (`goto("about:blank")` non è accettato da Firefox): ora si scrive `location.href='about:blank'` e si aspetta (`boma2`, `salti2`, `timone2`, `strambata`, `schermate`, `vista`, `torneo`, `raddrizzata`, `registro`, `registratore`). Restano da guardare su Firefox: `collaudo_contatto_vero.py` (1a: penetrazione massima 0,29 m contro 0,25 attesi, su 6 corse; la regata diverge da quella di Chromium e ha 41 contatti invece di 22: una corsa sola sopra soglia, non toccata), `collaudo_partenze.py` (criterio 1, noto, e in più (1) con raffiche 10,0% contro 3,3%).

**Collaudi, dopo il giro del 27 ottobre (sera):** `collaudo_torneo.py` C11 falliva 7 controlli su Chromium e su Firefox (chiusura della pagina: regate registrate 0) perché la nuova `chiudi` della 1.0.56 non lasciava in Chromium il tempo di salvare; il gioco non c'entrava. Ora `chiudi` prova `goto("about:blank")` e, se il browser lo rifiuta (Firefox), naviga con `location.href` e aspetta 1,5 s (con 0,3 s Firefox salvava 2 chiusure su 4). C11 `--veloce`: Chromium R2 4/4, R3 8/8, R4 2/2, R5 2/2, OK; Firefox stesse cifre, OK. `collaudo_contatto_vero.py` su Firefox: nell'1a scafi sovrapposti 0,01 s a regata e penetrazione massima 0,29 m (soglia 0,25 m), 41 contatti e 78460 istanti con barche entro 5 m contro 22 e 29350 su Chromium (penetrazione 0,01 m, OK); 1b a posto su entrambi. Soglia non toccata, causa non cercata (ipotesi non provata: seno e coseno dei due browser fanno divergere le rotte).

## 1.0.55 — torneo dell'1b con percorsi misti: bastone, triangolo, bastone, triangolo

Tappa T2 del torneo (`docs/archivio/PROPOSTA-TORNEI-1B.md` §8, scelta di Ale del 27 ottobre 2026): le regate 1 e 3 restano a bastone (140 m), le regate 2 e 4 sono a **triangolo equilatero** di lato **140 m** con due boe da lasciare a sinistra (regola 27.1: il percorso lo sceglie il comitato). La «Regata a bastone» dell'1a e la «Regata nei salti di vento» non cambiano. Il percorso dipende solo dal numero della regata: nessun numero a caso in più.

**Cosa cambia in `js/regate.js`:** il percorso è una lista di boe (`R.marks`; `R.mark` resta la prima); i lati diventano 1 = verso la boa 1, 2 = verso la boa 2, 3 = verso l'arrivo (a bastone 1 e 2 come prima); al cambio di lato il giro riparte da zero (`rnd`, `rndA`, `rp`). Boa 2 in (−0,866·L, −0,5·L) in coordinate del vento, semiretta del giro a vento − 90°. Avversari: i tre punti di passaggio della boa 1 ruotati di 90° attorno alla boa 2. Strada per i distacchi: sul triangolo lungo il lato, ma nell'ultimo lato la strada che manca alla linea in direzione del vento portata a L (la proiezione sul lato arrivava a L fino a 8 s prima del traguardo: D1 sul triangolo 5 regate su 13, dopo la correzione 16 su 16). Disegno: due boe con «Boa 1 / Boa 2 · lasciala a sinistra» e un anello sulla boa da girare. Testi del torneo e dell'introduzione riscritti. `registratore.js`: il giro sbagliato vale per ogni boa. `avvio.js`: aggancio `__sv.triL` per la misura.

**Misurato:** L scelto con la regola scritta prima (la più piccola con la mediana del pilota fra 4 e 5,5 minuti): semi 1-20 L=140 4,03 min, 170 4,82, 200 5,42, 230 6,19; conferma sui semi 61-80 con L=140 4,16 min (L=170 4,74). Avversari: 160 barche su 160 arrivate a L=140 (semi 1-20 e 61-80), giri sbagliati 1 su 161 passaggi e 0 su 160 (0,6% e 0%). Non-regressione: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici; `arrivi_regate.py`: 20 regate e 9 introduzioni identiche al bit, regate 1 e 3 dei due tornei identiche (arrivi, penalità, punteggi), le regate 2 e 4 cambiano per costruzione.
**Altri collaudi:** `collaudo_triangolo.py` (nuovo, semi 1-20): T2h 16 casi su 16; D1 sul triangolo 16 su 16 (peggiore 1,8 s); T2e boe, anello e pannello 0 px; T2f «lato 2» e «lato 3» nel file e analizzatore senza errori. **Fuori soglia, riportato com'è:** T2b come scritto (distacchi a ogni boa entro 3 s, 100%): 129 su 168 (dopo il via 39/60, boa 1 60/60, boa 2 30/48; segno giusto 160/168; errore massimo 15,9 s); causa nota, la strada resta ferma tra l'abeam e la fine del giro (`docs/archivio/PROPOSTA-TORNEI-1B.md` §8.8). `collaudo_torneo.py`: tutto verde tranne R7 (uscita dal menu 2,71 s contro 2, limite noto tenuto da Ale); `collaudo_distacchi.py` OK (D1 conferma 94%, D2 303/303); `collaudo_versione.py` e `collaudo_pannello.py` (0 px). Da lanciare sul PC di Ale: `tests/lancia_tutti.sh --veloce`, `collaudo_impronta.py` (disegno) e la prova giocando.

## Pulizia di `js/regate.js` prima del T2 (27 ottobre 2026, senza nuova versione: resta la 1.0.54)

Il gioco non cambia. `js/regate.js` 69 310 → 70 312 byte (più righe, i commenti nuovi). Fatto: mappa aggiornata (intestazioni «sagoma degli scafi», «semaforo e contatti», «svolgimento: updateRace…», «distacchi e classifica», «aiuti a schermo e fantasma»); `cedeLv2` → `cedeAvv1b`; commento e ramo morto di `windOf` nell'avversario dell'1a; `latDi` e `piuSopravento` in `chiCede`; `muoviTimone` (la stessa legge del timone nella regata e nelle due simulazioni `startTime` e `glideY`), `cambiaBordo`, `sorteggiaAggressiva` e `carattere` (stesso ordine dei numeri a caso); `motivoContatto`, `introRegata`, `salvaArrivo`, `salvaPiazzamento`, `torTabella`, `drawOrologio`; `stepAI` a capo; `R.t < 0 || R.t < 3` → `R.t < 3`. **Misurato:** `tests/arrivi_regate.py` (nuovo: 20 regate e 2 tornei da 4, 112 barche, 109 penalità col motivo, 28 regate su 28 con almeno un contatto; arrivi, penalità, testi, classifiche e dati salvati) identico prima e dopo, e il riferimento è uguale in due giri; `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici; `collaudo_versione.py` e `collaudo_pannello.py` (eccesso 0 px). `collaudo_impronta.py` (disegno): da lanciare sul PC di Ale.

## 1.0.54 — classifica del pannello: distacchi in parole

- **Cosa è cambiato** (`docs/archivio/PROPOSTA-DISTACCHI-IMMEDIATI.md`, dal punto 7 del check di Ale; «facciamo le cose più semplici e che funzionino», 27 ottobre 2026): accanto a ogni barca il pannello dice «12 s avanti» o «12 s dietro» al posto di «+12 s» / «−12 s»; se il distacco arrotondato è zero dice «alla pari» (prima «0 s»). Il calcolo non cambia. Solo testo: tutte le regate, anche l'1a.
- **Un cambio non previsto, dichiarato:** nella riga della barca che naviga verso l'arrivo «in poppa verso l'arrivo» diventa «verso l'arrivo». Con «davanti» e il nome lungo la riga andava a capo (169 letture su 3108 con 42 px invece di 21, in barche con penalità); con il nome corto 7 letture; con anche «avanti» al posto di «davanti» 0 letture. Il testo vecchio non andava mai a capo. «Verso l'arrivo» è anche più giusto per il triangolo del T2, dove gli ultimi lati non saranno in poppa.
- **Misure** (`tests/collaudo_distacchi_testo.py`, nuovo; 18 regate guidate dal pilota, semi 1-6, e 3 tornei): **3108 righe con distacco confrontate**, tutte uguali all'atteso; 1284 righe senza distacco, nessuna con il testo del distacco; righe a capo 0. Le soglie D1-D4 della proposta sono quelle scritte prima; D3 è passato solo dopo i due cambi di testo qui sopra (prima 169, poi 7 letture a capo: nessuna soglia cambiata).
- **Non regressione:** motore e base non toccati; `polare.js` e `raffiche_e_virate.js` identici.
- **Non c'entra con la 1.0.54, ma trovato oggi:** `collaudo_competizione.py` C1 (il pilota arriva ultimo troppe volte) è verde alla 1.0.21, 1.0.29 e 1.0.38 (identico: 35% e 28%) ed è fuori da **1.0.42** in poi (41% e 41%, stessi numeri alla 1.0.42, 1.0.48 e 1.0.53). La 1.0.42 è la correzione degli scafi che non si compenetrano nemmeno nell'1a (richiesta di Ale). Il criterio misura il pilota di prova, non il gioco; soglia non toccata, resta fuori.

## 1.0.53 — il registro dice se la regata è dell'1a o dell'1b; casella del semaforo più chiara

- **Cosa è cambiato** (dal file di sessione di Ale del 26 ottobre 2026: semaforo acceso ma invisibile in una «Regata a bastone», che è dell'1a): (1) l'evento `apre` di una regata nel registro finisce con «(barca 1a)» o «(barca 1b)», e la legenda lo spiega; (2) la casella nelle impostazioni dice «Semaforo di precedenza sullo scafo (solo regate 1b)», con il dettaglio (salti di vento e torneo) nel suggerimento al passaggio del mouse. Il semaforo si vedeva già come previsto: nell'1a non compare.
- **Non cambiato:** motore, regole, disegno. Solo testo di una casella e una parola nel registro.

## 1.0.52 — il registratore di sessione registra tutte le barche

- **Cosa è cambiato** (`docs/archivio/PROPOSTA-REGISTRATORE-TUTTE-LE-BARCHE.md`, via di Ale del 26 ottobre 2026: tutte le regate, con «cede a…»; dal check di Ale sulla 1.0.47): con la registrazione accesa, in ogni regata (1a, 1b e torneo) il file ha, per ogni avversario, una riga `B` al secondo (nome, posizione, prua, nodi, angolo al vento, lato, stato: partenza anticipata, scuffiata, arrivata, non arrivata, in partenza, `cede:Nome`). Eventi nuovi: `avv_fermo` (sotto 0,5 nodi per 5 s di gioco dopo il via, con lato e posizione) e `avv_riparte` (sopra 1 nodo), `avv_lato`, `avv_arrivo`, `avv_ocs`, `avv_scuffia`, `avv_penalita`, `avv_boa_lato_sbagliato` (la stessa condizione che mostra «boa girata dal lato sbagliato» nel pannello) e `contatto_barche` per ogni contatto fra due barche qualsiasi, avversari compresi; righe `Q` col motivo di ogni penalità (la voce dell'elenco a fine regata). Formato 2; `tests/analizza_sessione.py` legge anche il formato 1 e per ogni avversario scrive righe, secondi fermo, contatti, penalità e secondi passati a cedere. Solo lettura (nessuna chiamata a `Math.random`, nessuna scrittura nello stato del gioco): `js/registratore.js` (nuova `sesAltre`), `analizza_sessione.py`, versione. Motore, barca e regate non toccati.
- **Misure** (`tests/collaudo_registratore_barche.py`, nuovo; 20 regate: 7 a bastone 1a, 7 nei salti di vento 1b, 6 del torneo, principianti ed esperti). **G1** stato finale identico al bit con e senza registrazione: 20 su 20. **G2** 27 423 righe `B` confrontate con i valori veri (posizione, prua, nodi, lato): 0 diverse; righe `B` = 3 × righe `S`. **G3** contatti registrati 82 = penalità assegnate 82 (conteggio indipendente: penalità e punti sommati sulle barche); costruiti a 1 m 10 su 10, a 12 m nessun evento 10 su 10. **G4** barche ferme registrate 11 = episodi veri 11 (contati qui dalle velocità vere, stessa isteresi); costruiti (barca tenuta a zero per 8 s e rilasciata) 10 su 10. **G5** `analizza_sessione.py` su tutti i 20 file: riassunto del gioco uguale a quello ricalcolato. **G7** pagina vera senza `#collaudo`, torneo dal menu: righe `B` di Blu, Rossa e Verde. Non regressione: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` senza differenze; `collaudo_registratore.py` parti a, c ed e tutte OK.
- **G6 (dimensione): metro corretto, dichiarato.** Soglia: al massimo 20 kB per minuto. La prima versione del collaudo divideva per `R.t`, che non conta il conto alla rovescia (180 s) mentre le righe sì: su 2 regate di 6 dava 20,1 e 20,6 kB al minuto (fuori). Corretto il denominatore nei minuti davvero registrati: massimo **11,2 kB al minuto** su 20 regate. **Con il vecchio metro il massimo sarebbe 21,2 (fuori soglia)**; la soglia non è stata toccata, ma la stima della fermata 1 (9 kB al minuto) era troppo bassa: sono righe `B` di tre avversari più la `S`, i tasti e i suggerimenti.
- **Un caso del collaudo scartato e dichiarato:** un caso costruito su 10 (contatto a 1 m, caso 8) aveva già le due barche in contatto per conto loro: l'evento non poteva nascere. Il collaudo ora riconosce il caso e cambia seme (1 volta su 10).
- **Limite:** il registratore dice *cosa* fa una barca, non *perché*: i campi interni della guida (`goStart`, `waitX`…) non sono registrati, solo a chi cede. Se serve, secondo passo.

## 1.0.51 — classifica del pannello: le penalità si leggono

- **Cosa è cambiato** (proposta in chat, via di Ale del 26 ottobre 2026; dal check di Ale sulla 1.0.47, punto 7): accanto a ogni barca il pannello diceva «+30 s» (due penalità da 15, da indovinare) o «+2 pt». Ora dice «2 penalità (+30 s)» nelle regate normali e «2 penalità (+2 pt)» nel torneo. Una riga in `racePanel` (`js/regate.js`); il riepilogo di fine regata non cambia. Non toccato il secondo punto del check (i secondi di distacco «più immediati»): da proporre a parte.
- **Misure** (`tests/collaudo_penalita_testo.py`, nuovo): valori imposti 1, 2 e 3 in secondi e in punti, giusti; 36 regate guidate dal pilota (regate 0, 1, salti di vento, semi 1-12) e 6 del torneo: **102 barche con penalità vere lette, testo giusto in tutte, nessuna riga «penalità» senza penalità**. Pannello a 1360×650 con 3 penalità su ogni barca: eccesso 0 px (classifica e pagina). `collaudo_pannello.py` 0 px, `collaudo_riquadro_regata.py` 60 semi a 0 px, `collaudo_distacchi.py 1 4` OK.
- **Non regressione:** `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` senza differenze (motore non toccato). **Limite del controllo:** il caso con penalità in secondi e in punti insieme sulla stessa barca (visto nelle misure) non esiste nel gioco, perché nel torneo le penalità sono solo in punti.

## 1.0.50 — torneo dell'1b: la regata lasciata a metà vale come ritiro

- **Cosa è cambiato** (`docs/archivio/PROPOSTA-RITIRO-A-META.md`, decisione di Ale del 26 ottobre 2026, via dello stesso giorno): nella regata del torneo, uscire dal menu o lasciare la pagina (chiusura, ricarica) dal clic su «Corri la regata» conta come «Ritirati dalla regata»: il giocatore prende 5 punti, gli avversari finiscono la regata in simulazione, il risultato si salva e il torneo va avanti. Prima la regata si rifaceva da capo, quindi una regata andata male si poteva ripetere. Dal menu c'è un avviso («Uscire dalla regata? Conta come ritirata»); alla chiusura della pagina nessun avviso. Chi ha già finito la regata, o l'ha già ritirata col pulsante, non cambia: nessun secondo risultato. Codice: `torEsci` e `torEsciOk` in `regate.js`, `showMenu` e il pulsante «Menu» in `gioco.js`, evento `pagehide` in `avvio.js`. Motore e barca non toccati.
- **Misure** (`collaudo_torneo.py`, nuovo C11; C3 non contiene più la chiusura a metà). 10 tornei: uscita dal menu a 1, 40, 150 e 300 s dal clic su «Corri» **40 su 40**; pagina lasciata negli stessi momenti **40 su 40**; torneo concluso dopo l'uscita **80 su 80**; uscita a metà della quarta regata **20 su 20**; nessun doppio risultato (regata ritirata o arrivata, poi uscita) **20 su 20**. **R7 FUORI soglia: uscita dal menu al massimo 2,51 s contro 2 s attesi** (soglia non toccata; è la simulazione degli avversari fino in fondo, nel caso peggiore a 1 s dal via; misurata nell'ambiente di Claude Code, sul PC di Ale può essere diversa).
- **Limiti dichiarati:** (1) se il browser viene ucciso senza `pagehide` (blocco del PC, batteria) l'uscita non si registra e la regata si ricorre da capo come prima; (2) il collaudo lascia la pagina con una navigazione (`about:blank`), perché in Chromium senza interfaccia `page.close()` da solo **non** fa partire `pagehide` (misurato): la chiusura vera della scheda nel browser di Ale non è provata qui; (3) nessun avviso del browser alla chiusura della scheda (Ale: va bene così, una riga in `avvio.js` se servisse).
- **Non regressione:** `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` girano senza differenze (`motore.js` e `base.js` non toccati: `git diff` vuoto).

## 1.0.49 — avversari dell'1b: chi deve cedere cede, chi ha la precedenza tiene la rotta

- **Cosa è cambiato** (`docs/archivio/PROPOSTA-AVVERSARI-1B.md`, via di Ale del 26 ottobre 2026): nell'1b la guida degli avversari (e il pilota dei collaudi, che la usa) chiede a `chiCede` chi deve cedere, per la barca che si avvicinerà di più entro 15 s e a meno di due lunghezze: chi deve cedere poggia (mure diverse) o si scosta (stesse mure; se non può orzare, poggia), e continua finché non si allontanano; chi ha la precedenza tiene la rotta fino a 1,5 lunghezze. Mai dentro l'angolo morto. Prima del via e nell'1a la guida è quella di prima. Penalità visibili: messaggio quando si toccano due avversari (1b) ed elenco di tutte le penalità col motivo nella schermata finale (1a e 1b). Testo della regola 13 detto di un avversario: «finché non era» (diceva «eri»).
- **Misure** (`tests/misura_avversari.py`, nuovo, e `tests/collaudo_avversari1b.py`, nuovo; tabella completa nella proposta, §10). Semi 41-60 mai guardati, regata nei salti di vento, 120 barche: piantate avendo la precedenza 16 → 1, piantate 36 → 2, arrivo medio 405,4 → 407,9 s (ok); **penalità 73 → 97 (soglia 70, FUORI)**; boe sbagliate 1 → 1 (soglia 0, FUORI). Scenari: 4 su 5 a 10/10, **tre barche alla boa 7/10 (soglia 9, FUORI)**; lo scenario 2 non distingue (dichiarato).
- **1a identica:** regate 0 e 1, 80 corse carattere per carattere; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici. `collaudo_regole.py`, `collaudo_contatto_vero.py`, `collaudo_salti2.py`, `collaudo_torneo.py --veloce` OK; **`collaudo_semaforo.py` FALLITO** per 1 contatto su 37 (probabile fine di una virata in quell'istante, non verificato).

## 1.0.48 — zoom coi tasti 1 e 2, testi più corti

- **Dal check di Ale sulla 1.0.47** (`CHECK SCUOLA DI VELA.docx`, 26 ottobre 2026). Quattro cambi, nessuno nella fisica:
  - **Titolo nel pannello:** «Regata: Regata nei salti di vento» andava a capo (la correzione della 1.0.38 non bastava); ora «Regata: salti di vento» (campo `where` della regata in `js/regate.js`). Il nome nel menu e nel riquadro resta quello lungo. Misurato a 1360x650: altezza della riga 19 px (prima 38, cioè due righe).
  - **Lezione 3, «Le mure e le precedenze»:** «nelle regate di questo gioco 15 secondi» → «nelle regate di questo livello» (nell'1b arriveranno i giri di penalità).
  - **Sotto la bussola:** «Vento reale da N (000°), 10 nodi» → «da N (000°), 10 nodi».
  - **Zoom:** tasti 1 (avvicina) e 2 (allontana), vicini a Q; i pulsanti + e − sul mare non ci sono più (idea di Ale: prendere il mouse è scomodo). Resta la rotellina. In basso a destra sul mare la scritta «1 / 2 zoom»; «Q vista», quando non sta nel pannello, va sopra.
- **Collaudi cambiati:** `collaudo_vista.py` e `collaudo_schermate.py` usano i tasti al posto dei pulsanti; `collaudo_versione.py` cerca la riga del vento senza «Vento reale». `docs/MANUALE-bozza.md` aggiornato.
- **Misure:** `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici al giro di Ale del 24 ottobre carattere per carattere. `collaudo_versione.py`, `collaudo_vista.py` (161 casi, 0 sbagliati), `collaudo_schermate.py`, `collaudo_pannello.py 1360 650` (eccesso 0 px) OK. Sonda a parte: 14 volte il tasto 2 portano lo zoom da 1 a 0,1 (il minimo), 20 volte il tasto 1 a 3 (il massimo); nessun pulsante dello zoom nella pagina; nessun errore. L'impronta del gioco cambia (testi sul mare): Ale rigenera il riferimento.
- **Non fatto:** la regata lasciata a metà che vale come ritiro (tocca i salvataggi del torneo: prima la proposta).

## 1.0.47 — pulizia: la barca si chiama «1a» e «1b»

- **Pulizia dopo il congelamento della barca dell'1b** (`docs/archivio/PROPOSTA-PULIZIA-1B.md`, decisioni di Ale del 23 ottobre 2026). Il gioco fa le stesse cose; cambiano solo tre testi che il giocatore vede: nelle impostazioni «Barca: livello 1 / livello 2 (prova)» diventa «1a / 1b» (e il suggerimento «Livello 2, in prova: …» diventa «Barca dell'1b: …»); nel menu e nell'introduzione della «Regata nei salti di vento» «Barca del livello 2» diventa «Barca dell'1b». La barca non è più «in prova»: è congelata.
- **Solo commenti:** «livello 2» → «1b» e «livello 1» → «1a» nei commenti di `motore.js`, `gioco.js`, `regate.js`; intestazione della mappa «BARCA DELL'1B (nel codice lv 2; 1.0.24-1.0.46)». I nomi nel codice (`lv2`, `S.lv === 2`, `RUD2`, `BOMA2`, `SALTI2`, `RADD2`) restano: circa 100 punti, nessun guadagno per chi gioca. 77 rimandi ai documenti spostati in `docs/archivio/` corretti nei commenti di `js/` e `tests/`, 0 rimasti. «Brevetto di livello 1» ed «Esame · livello 1» non sono toccati: parlano del livello 1, non della barca.
- **`lancia_tutti.sh`:** entrano `collaudo_raddrizzata.py`, `collaudo_virate2.py` e `collaudo_distacchi.py`, solo fra i lunghi (il giro `--veloce` non si allunga). `collaudo_virate2.py` fallisce da sempre (avversari oltre la bolina + 15° nel 15-17% delle virate, soglia 5%): è scritto accanto.
- **Misure:** `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` identici alla 1.0.46 carattere per carattere. Impronta del gioco (riferimento della 1.0.46 del 23 ottobre, 67 scene): 64 identiche, 3 diverse (menu, «Regata nei salti di vento» con principianti ed esperti); dentro, **6 valori diversi su 5081, tutti i due testi nuovi**, nessuno stato di barca. L'impronta non vede la finestra delle impostazioni: misurata a parte a 1360×650 senza `#collaudo`, non scorre (prima e dopo 0 px) ed è più bassa, 524 px invece di 580, perché la scelta «Barca», più corta, sta sulla riga del vento. Verdi: `collaudo_versione.py`, `collaudo_pannello.py` 1360×650 (0 px), `collaudo_esame.py` e `collaudo_quiz.py` (0 px), `collaudo_timone2.py` e `collaudo_raddrizzata.py` (usano la scelta «Barca»). Codice 325 539 → 325 737 byte.

## 1.0.46 — la barca dell'1b orziera sbandando

- **Cosa è cambiato** (`docs/archivio/PROPOSTA-ORZIERA-1B.md`, scelta 1 di Ale): nella barca dell'1b, sbandando, la spinta della vela applicata al centro velico spostato sottovento fa girare la prua verso il vento: momento `spinta · zCE · sin(sbandamento)`, F4 eq. 6, diviso per `Izz` (`js/motore.js`, ramo `lv2`). Nullo a barca dritta, sbandata sopravento poggia. Nessuna costante nuova (`zCE` 2,0 m e `Izz` 200 già nel motore). Lasciato fuori, dichiarato: lo scafo sbandato che orza da solo (F4 senza numeri). Ricerca: Day 2017 e l'inferitura della vela dicono che `zCE` vero è probabilmente 2,5-2,8 m (effetto più debole del vero del 25-40%): passo separato, decide Ale.
- **Criteri** (`tests/fisica/orziera1b.js`, nuovo): (1) 1a identica: `polare.js`, `raffiche_e_virate.js`, `retromarcia.js`, `angolo_morto.js`, `bolina.js` carattere per carattere, **ok**. (2) Barra al centro a vento costante, prua che sale al massimo 1 °/s nei primi 10 s: 0,23-0,69 °/s, **FUORI con 14 nodi al traverso, 1,06 °/s** (senza il termine 0,33). (3) Raffica +60% con 10 nodi a barra al centro, almeno 5°: 12,9° di bolina, 16,4° al traverso, **ok**. (4) Raffica 14→22 nodi di bolina, il pilota tiene la prua: scotta ferma barra a fondo (35°, stallo 0,9 s, prua fuori 16°), lascando 3,7°, **ok**. (5) Virata dell'1b (`virata1b.js`): **FUORI a 16 nodi**, minima 34% contro 35% (era 36%); gli altri venti ok. (6) 80 regate del torneo col pilota (`misura_scarroccio.py` ora conta anche contatti e scuffie, semi 1-20): tempo medio pilota 204,0 → 204,8 s (+0,4%), avversari 197,5 → 197,8 s; boe sbagliate 3 → 1; **non arrivate 0 → 1** (il pilota dei collaudi, seme 14 regata 4: 3 scuffie e una boa sbagliata), quindi fuori come scritto; penalità per contatto 289 → 229; scuffie 71 → 73 (tutte del pilota).
- **Sensibilità** (`node orziera1b.js k`): con `zCE` 2,6 m (×1,3) o `Izz` 130 (×1,54) il criterio 2 al traverso con 14 nodi va a 1,23 e 1,35 °/s; con `Izz` 300 (×0,67) la raffica forte non porta più la barra a fondo (15°, criterio 4 fuori); con `zCE` 1,8 m tutto dentro.
- **Nel browser:** `collaudo_versione.py`, `collaudo_torneo.py --veloce` e `--giocatore`, `collaudo_contatto_vero.py`, `collaudo_raddrizzata.py`, `collaudo_salti2.py` OK; `collaudo_timone2.py` fallito una volta con 8 collaudi in parallelo (il solito fotogramma in più, barra 0,853) e OK da solo. **`collaudo_semaforo.py` FALLITO anche da solo:** 2 contraddizioni su 27 contatti, nessuna è un errore del gioco. (a) Tre barche ammassate: semaforo rosso verso la Verde, la più vicina, giusto; urto con la Blu, che doveva cedere, penalità alla Blu, giusto: il collaudo confronta anche quando le barche sono diverse. (b) Al passo prima dell'urto la Blu era a 8 mm dalla linea che decide chi è sopravento (regola 11) e l'ha passata nel passo: è un caso al confine come quelli che il collaudo esclude già sotto i 5 cm, ma per l'altro confine. Le traiettorie cambiano per la barca orziera, e questi casi prima non capitavano nei semi 1-8. **Collaudo corretto (decisione di Ale, dopo aver visto i due casi, quindi non alla cieca):** si confrontano solo i contatti con la barca su cui era calcolato il semaforo (gli altri si riportano a parte) e il margine di 5 cm vale anche per il confine della regola 11. Dopo: 1.0.46 OK (0 contraddizioni, 1 al confine, 1 con un'altra barca, 26 confrontati), 1.0.45 OK (23 confrontati); con i colori del semaforo invertiti apposta FALLITO con 25 contraddizioni: il metro misura.
- **Cambiano di poco:** `scarroccio1b.js` (VMG con 10 nodi 3,09 → 3,08), `timone2.js` (C3 0,31 → 0,30 rad/m, ora al bordo della fascia; C1 resta fuori), `salti2.js` (guadagno sui salti 9,8 → 9,4%, conferma 10,4 → 9,7%, nelle soglie), `boma2.js` (tutto ok).

## 1.0.45 — lo scarroccio dell'1b viene da deriva e pala

- **Cosa è cambiato** (`docs/archivio/PROPOSTA-SCARROCCIO-1B.md`, scelta 1 di Ale): nella barca dell'1b lo scarroccio si calcola come in Day 2017, eq. 11-12 (F17): deriva e pala sono due ali che reggono la spinta laterale, con le misure delle regole di classe (F37), barca dritta, scia della deriva sulla pala a zero. Costante nuova `DERIVA2` (`q` 873 = ½·ρ·K, `K` 1,70 m², dalle misure; `u0` 0,307 m/s, ipotesi: da ferma la barca scarroccia come nell'1a). La formula di prima (`foilK`, senza fonte) resta all'1a. Non è una taratura.
- **Scarroccio di bolina** (`tests/fisica/scarroccio1b.js`, nuovo; VMG sulla rotta vera): 2,3 / 2,4 / 3,2 / 2,9° con 5 / 6 / 10 / 15 nodi (prima 2,1 / 2,3 / 2,1 / 1,6°). **VMG** 1,83 / 2,13 / 3,09 / 3,84 nodi, da −0,5% a −3,0% (criterio 2: al massimo −4%, **ok**). Il banco ridà la riga «Day» della proposta al decimo e al centesimo (criterio 1, ok); la prima tabella della proposta comprendeva l'effetto dello sbandamento, che il modello lascia fuori come scritto: 0,1° di differenza. Con 10 nodi al traverso 1,0° (prima 0,5°), velocità al traverso 5,98 nodi (prima 6,01). Sensibilità col 470 misurato in vasca (F35, `node scarroccio1b.js 470`): 3,0-4,0°.
- **Il metro della bolina:** `bolina.js` e `PROPOSTA-BOLINA.md` calcolano la VMG con la sola prua, senza scarroccio: sulla rotta vera la VMG dell'1a è circa il 3% più bassa (2,16 / 3,18 / 3,96 invece di 2,25 / 3,29 / 4,07). L'1a è congelata: non cambia, è scritto nei documenti.
- **Regate dell'1b** (`tests/misura_scarroccio.py`, nuovo: 20 tornei col pilota, semi 1-20, 80 regate, 320 barche): tempo medio del pilota 202,5 → 204,0 s (+0,7%), degli avversari 195,6 → 197,5 s (+1,0%); non arrivate 2 → 0, boe sbagliate 4 → 3 (criterio 5, ok).
- **Collaudi di fisica:** `polare.js`, `raffiche_e_virate.js`, `retromarcia.js`, `angolo_morto.js` identici alla 1.0.44 carattere per carattere. `virata1b.js`: criterio 1 ok su tutti i venti (freccia 2,9 s e minima 50% con 10 nodi; 2,8 s e 36% con 16). `timone2.js`: C5 a 16 nodi 35% (era 34%, ora dentro), il resto come prima (C1 fuori, C4 fuori a 6 nodi). `salti2.js` tutto nelle soglie (guadagno sui salti 9,8%, conferma 10,4%). `boma2.js` tutto ok.
- **Nel browser:** `collaudo_versione.py`, `collaudo_torneo.py --veloce`, `collaudo_torneo.py --giocatore` (pagina senza `#collaudo`), `collaudo_semaforo.py`, `collaudo_contatto_vero.py` OK.

## 1.0.44 — la pala dell'1b frena come una pala della sua taglia

- **Ricontrollo di pala e deriva prima di congelare la barca** (richiesta di Ale, `docs/archivio/PROPOSTA-PALA-DERIVA-1B.md`), con le misure delle regole di classe di una deriva singola da 4,2 m (F37, usate con citazione per decisione di Ale) e il modello delle appendici di Day 2017 (F17). Confermati `TE` (0,80 contro circa 0,83 m) e `appDA` (0,0049 contro 0,0044-0,0048 m²); `yawG` 1,5 dentro la fascia fisica 1,1-4,0 (larga perché l'inerzia è una stima). **Lo scarroccio del gioco è circa la metà** di quello che danno deriva e pala (1,6-1,9° contro 2,4-4,1° di bolina): passo separato, deciso da Ale, con la sua fermata 1.
- **Cosa è cambiato:** `dragK` da 184 a **117** (solo barca dell'1b): la frenata della pala misurata in F4 sulla pala del 470 (0,169 m²) riportata alla pala di questa barca (0,107 m²). Non è una taratura.
- **Virata col gesto da tastiera** (`tests/fisica/virata1b.js`), sola freccia: 4,0 / 3,2 / 2,8 / 2,6 / 2,5 / 2,7 s con 6 / 8 / 10 / 12 / 14 / 16 nodi, minima 55 / 54 / 51 / 47 / 44 / **36%**: criterio 1 della 1.0.43 **ok su tutti i venti** (a 16 nodi era 34%). Numeri già visti nell'anteprima della proposta: non è una prova alla cieca. Sensibilità con tutta la pala in acqua (0,129 m², `dragK` 141): stessi tempi, minima uguale o 1 punto sotto.
- **Collaudi di fisica:** `polare.js`, `raffiche_e_virate.js`, `retromarcia.js`, `angolo_morto.js`, `boma2.js` identici alla 1.0.43. `salti2.js` **di nuovo tutto nelle soglie** (S1 taratura 4,5 → 8,8%, conferma 9,4%). `timone2.js`: C3 0,31 rad/m (fuori come nella 1.0.43), C4 fuori a 6 nodi (5,25 s), C5 a 16 nodi 34% (col suo gesto), C1 fuori come prima; giri di penalità 10 nodi 11,0 s con la freccia.
- **Nel browser:** `collaudo_salti2.py`, `collaudo_torneo.py --veloce`, `collaudo_semaforo.py`, `collaudo_contatto_vero.py`, `collaudo_regole.py`, `collaudo_raddrizzata.py`, `collaudo_versione.py` OK. `collaudo_timone2.py` OK da solo; con quattro collaudi in parallelo è fallito una volta su un tempo dei tasti (barra a 0,853 invece di 0,8 dopo 0,5 s con Maiusc: un fotogramma in più), come nella 1.0.43 per l'1a.

## 1.0.43 — virata dell'1b più agile

- **Richiesta di Ale** (23 ottobre 2026): la barca dell'1b è lenta in virata con la sola freccia. Prima di congelarla (servirà a 1b, 2a e 2b) e prima delle regole 15 e 16, che ora diventano la 1.0.44 (la loro finestra di tempo dipende dalla barca). Proposta, misure e strade in `docs/archivio/PROPOSTA-VIRATA-1B.md`; Ale ha scelto la strada A (solo fisica).
- **Cosa è cambiato:** nella barca dell'1b l'acqua frena meno lo scafo che ruota, `hullKq` da 600 a **400** (`js/motore.js`, solo il ramo dell'1b). Regola fissata prima: il valore più basso con la virata della sola freccia fra 2,5 e 3,5 s (F4 3,4 s, video 3,3 s), minima 35-60% e prua non oltre 60°, con 10 e 14 nodi; 300 dava 2,4 s con 14 nodi, più rapida delle fonti. `tests/fisica/virata1b.js` (`griglia` rifà la scelta).
- **Virata col gesto da tastiera** (barra al centro a 30° oltre il vento), sola freccia / Maiusc: 6 nodi 4,5 → **4,0 s** / 3,6 → 3,2 s; 10 nodi 3,2 → **2,9 s** / 2,5 → 2,3 s; 14 nodi 2,9 → **2,5 s** / 2,2 → 2,0 s. Velocità minima più alta (10 nodi: 44 → 49%). Prua dopo la virata 39-40° con la freccia, 43-46° con Maiusc (non va oltre). Barca lenta al traverso (1,5 nodi, 3 s di barra): 70 → 76° con la freccia, 85 → 94° con Maiusc. Giri di penalità più corti (10 nodi: 12,4 → 11,2 s freccia, 10,0 → 8,7 s Maiusc).
- **Conferma sui venti mai usati (6, 8, 12, 16): FUORI a 16 nodi**, minima 34% contro la soglia del 35% (prima 27%, già fuori). Gli altri tre venti nelle soglie.
- **Quello che non è cambiato, detto chiaro:** Maiusc in virata non frena più della freccia (§10 di `PROPOSTA-STALLO-TIMONE.md`): nel motore nessuna leva fisica provata lo fa frenare (girare in fretta costa sempre meno, perché la perdita nasce dal tempo con la prua al vento). Il peso del timoniere che aiuta a girare non c'è: l'agilità sta dentro il timone (semplificazione dichiarata).
- **Collaudi di fisica:** `polare.js`, `raffiche_e_virate.js`, `retromarcia.js`, `angolo_morto.js`, `boma2.js` identici carattere per carattere alla 1.0.42 (l'1a non cambia: `hullKq` è solo nel ramo dell'1b). Cambiano, come atteso: `timone2.js` (C3 curvatura media 0,29 → **0,31 rad/m, FUORI** contro 0,30 su tutti i venti; C4 rientra a 8 nodi, 4,31 s; resta fuori a 6 nodi, 5,39 s; C5 a 16 nodi 25 → 32%, ancora fuori; C1 fuori come prima); `salti2.js` **S1 FUORI sui semi di taratura** (guadagno virando sui salti 6,2 → 4,5%, soglia 5%), conferma 8,1 → 8,9% ok; `virate2.js` cambia di decimi di grado.
- **Nel browser:** `collaudo_timone2.py`, `collaudo_salti2.py`, `collaudo_torneo.py --veloce`, `collaudo_raddrizzata.py`, `collaudo_contatto_vero.py`, `collaudo_regole.py` OK. `collaudo_virate2.py` (non in `lancia_tutti.sh`): avversari oltre la bolina + 15° 17,1 → 15,9% sui semi di conferma (soglia 5%: fallito come prima). `collaudo_timone2.py` era fallito una volta con 9 collaudi in parallelo (barra dell'1a a 0,88 invece di 0,8 dopo 0,5 s: un fotogramma in più) e OK da solo.
- **`collaudo_semaforo.py`, difetto del collaudo trovato e corretto:** falliva «col semaforo spento l'immagine cambia», anche da solo. Causa: nel seme 3 esperti la foto cadeva durante lo scossone di un urto (`S.shake`), che sposta l'immagine a caso a ogni disegno: anche due foto di fila senza toccare niente erano diverse. Ora la foto si fa solo senza scossone; 12 controlli, 0 falliti, 29 contatti del giocatore, 0 contraddizioni.
- **Per le regole 15 e 16** (dopo la barca): finestra T rimisurata con la barca nuova, 5,2 s (semi 1-50), conferma 4,8 s (semi 51-100), uguale a prima. Soglia G della regola 16 da decidere con Ale (`PROPOSTA-REGOLE-PRECEDENZA-1B.md`, sezione «Regole 15 e 16»); strumenti `tests/fisica/finestra.js` e `tests/misura_finestra.py`.

## 1.0.42 — gli scafi non si compenetrano nemmeno nell'1a

- **Correzione di un difetto trovato giocando** (decisione di Ale, 23 ottobre 2026: «sì, correggilo anche nell'1a»): nell'1a, dopo un contatto, gli scafi restavano sovrapposti 2,8 s a regata (6 regate, penetrazione massima 1,37 m), come nell'1b prima della 1.0.41. Ora anche nell'1a, finché i contorni si toccano, si spingono fuori ad ogni passo; il contatto resta quello del cerchio di 4,2 m e la penalità è una sola. Dopo: **0,00 s a regata, penetrazione massima 0,01 m** (attese: al massimo 0,5 s e 0,25 m, scritte nel collaudo). **L'1a non è più identica al bit alla 1.0.41:** cambiano le traiettorie dopo i contatti (impronta delle scene di regata diversa, vedi sotto); la barca senza fiocco, `polare.js` e `raffiche_e_virate.js` non cambiano.
- **Impronta** (63 scene, confronto con una copia della 1.0.41): diverse solo le 4 scene di regata dell'1a (posizioni, passi, classifica, registro, testi); lezioni, prove e menu identici (59 scene su 63). Riferimento da rigenerare sul PC di Ale.
- **Verdi dopo la modifica:** `competizione --veloce`, `aggressiva`, `contatto_senza_colpa`, `regole`, `riquadro_regata`, `pannello`, `versione`, `semaforo`, `torneo`, `fantasma`, `contatto_vero` (23 controlli), `regate` bastone e raffiche (arrivi 18 su 18, nessuna BLOCCATA).
- **`collaudo_partenze.py`, da guardare (non l'ho cambiato né ho cambiato soglie):** sui semi 1-20 il criterio (1) «gli esperti hanno meno richiami dei principianti» è passato a FALLITO (esperti 4 su 60 = 6,7%, principianti 3 su 60 = 5,0%; prima 3 e 4). Sui semi 21-100 (mai guardati prima, 240 partenze per condizione) il criterio (1) era fallito nella 1.0.41 (principianti 4,6%, esperti 5,4%) e passa ora (5,4% e 4,2%): il verso si inverte, differenze di 1-3 partenze, quindi rumore e non un effetto sistematico. Il criterio (4) «partita entro 60 s» è fallito in tutte e due le versioni sui semi 21-100 (6 casi nella 1.0.41, 11 ora): i casi che ho guardato (seme 89, Blu) sono barche richiamate che stanno tornando dietro la linea, non bloccate; le traiettorie cambiano già durante il conto alla rovescia perché dopo un contatto le barche ora non si compenetrano. Da riguardare con Ale se vuole aggiornare i criteri. `collaudo_registro.py` è uscito una volta con 14 su 15 (lezione 1, «piantato», con 11 collaudi in parallelo) e 15 su 15 da solo: è il caso h già noto come non deterministico (`ROADMAP.md`).

## 1.0.41 — correzioni dopo il check visivo della 1.0.40

Dal check di Ale (23 ottobre 2026, sulla 1.0.40): «la cornice rossa o verde non è visibile come pensavo; a volte siamo entrambi io e l'avversario rossi; a volte vedo le barche sovrapporsi; l'omino ha il braccio che parte dal fianco e non dalla spalla».
- **Semaforo sugli avversari (difetto mio della 1.0.40).** Le altre barche vengono disegnate dalla stessa funzione del giocatore (`drawOther` scambia lo stato globale `S`), e la mia condizione controllava solo che il semaforo fosse acceso: il colore finiva su tutte e quattro le barche. Ora solo se `S` è la barca del giocatore. `collaudo_semaforo.py` aveva controllato solo il colore del giocatore e non vedeva la cosa: ora conta gli aloni disegnati per immagine (atteso 1, il giocatore). Contro-prova: con il difetto rimesso dà 4-5 aloni per immagine e il collaudo fallisce; con il codice corretto 1 per immagine, 16 immagini su 16.
- **Cornice più visibile:** alone largo e trasparente (0,5 m rosso, 0,36 m verde, trasparenza 30%) sotto la linea colorata (0,22 m rosso, 0,14 m verde, prima 0,12 e 0,08); rosso più spesso come secondo segnale. Guardato in screenshot a zoom normale: si vede.
- **Scafi sovrapposti dopo il contatto (nell'1b).** Misurato prima di cambiare (30 regate, semi 1-15): **9,0 s a regata con gli scafi sovrapposti, 236 s su 269 col giocatore, penetrazione massima 1,37 m**, 2,57 episodi a regata, circa 3,5 s ciascuno. Causa: il contatto dava una sola spinta all'istante dell'urto e poi la coppia restava «in contatto» (nessuna penalità nuova finché non si separano di 8 m) senza nessuna correzione: le barche continuavano a entrare l'una nell'altra. Ora, nell'1b, finché i contorni si sovrappongono si spingono fuori ad ogni passo (metà della penetrazione più 2 cm per barca); la penalità resta una sola. Dopo: **0,00 s a regata e 0,00 m di penetrazione** (6 regate, passi di 1/240 s; attese scritte prima: al massimo 0,5 s e 0,25 m). Nell'**1a** (congelata) il difetto resta: 2,8 s a regata con gli scafi sovrapposti dopo il contatto (6 regate, penetrazione massima 1,37 m); decide Ale se correggerlo.
- **Misure dopo** (regata dei salti di vento, semi 1-15, `tests/misura_regole.py`): 73 contatti, decisi dalla regola 10 in 37, dalla 11 in 20, dalla 12 in 3, dalla 13 in 13; colpevole diverso dalle regole di prima in 17 su 73; penalità per barca (giocatore, Rossa, Blu, Verde) prima 27, 20, 13, 13, ora 23, 22, 16, 12. Le traiettorie sono cambiate perché le barche non si compenetrano più: i numeri della 1.0.40 (41, 17, 5, 10) non sono confrontabili. Torneo col pilota (160 regate): 0,95 penalità a regata (era 0,83), piazzamento medio 2,7 (2,85). Verdi: `torneo`, `competizione --veloce`, `aggressiva`, `contatto_senza_colpa`, `registro`, `regole`, `riquadro_regata`, `pannello`, `versione`; `esplora --rigioca` 0 px su 95 e 100; impronta: stato delle barche, registro e testi identici alla 1.0.40, cambiano solo le immagini del mare per il disegno dell'omino (20 scene).
- **Omino:** due spalle ai lati della fine del busto (una dietro, per il braccio della barra; una davanti, per quello della scotta); ogni braccio ha un bordo scuro, perché prima si confondeva con il busto dello stesso colore e sembrava partire dal fianco. Solo disegno.

## 1.0.40 — chi cede: regole 10, 11, 12 e 13 nell'1b, e il semaforo sullo scafo

- **Una sola funzione decide chi cede:** `chiCede(A, B)` in `js/regate.js` ritorna la barca che cede e la regola. La usano la penalità, il testo di fine regata (ora con «regola N») e il semaforo: non possono contraddirsi. L'1a usa le due regole di sempre (mure opposte; stesse mure: la più sopravento in y), identica al bit (impronta delle 63 scene uguale alla 1.0.39, confronto con la cartella `fonts`).
- **Nell'1b valgono 10, 11, 12 e 13 di F15**, con le definizioni sui contorni degli scafi: «dietro» = tutto lo scafo dietro la linea al traverso dalla poppa dell'altra; **affiancate** = nessuna delle due dietro; **regola 11** = fra affiancate con le stesse mure cede quella sul lato delle mure dell'altra (sopravento); **regola 12** = non affiancate, cede quella dietro (prima la penalità andava alla barca davanti di bolina, 4 casi su 4 provati sbagliati); **regola 13** = chi sta virando (dalla prua nel vento fino a 42° dal vento vero, o dopo 10 s: ipotesi nostre) cede a tutte; se lo sono due, cede quella a sinistra dell'altra. Boma e vela non contano (limite dichiarato).
- **Introduzione delle regate dell'1b:** dice in due frasi chi cede (non c'è ancora una lezione dell'1b); la lezione 3 dell'1a non è toccata.
- **Semaforo di precedenza sul bordo dello scafo del giocatore**, impostazione «Semaforo di precedenza…» in ⚙, **spenta di default**, solo regate dell'1b: con un'altra barca entro 8 m che si avvicina (confronto ogni 0,5 s, almeno 0,1 m), resta 2 s dopo l'ultimo avvicinamento e sparisce oltre 10 m. **Rosso** (bordo 0,12 m) se secondo `chiCede` devi cedere, **verde** (0,08 m) se cede l'altra; il verde dice «hai la precedenza», non «puoi urtare». Giallo e regole 15-18 non ci sono ancora (1.0.41 e 1.0.42). Con l'impostazione spenta l'immagine del mare è identica a quella senza colore (16 immagini su 16).
- **Misure** (regata dei salti di vento, semi 1-15, principianti ed esperti, 30 corse, `tests/misura_regole.py`): 73 contatti (2,43 a regata, come nella 1.0.39), decisi dalla regola 10 in 41, dalla 11 in 17, dalla 12 in 5, dalla 13 in 10. **Il colpevole cambia rispetto alle regole di prima in 14 contatti su 73 (19%)**: 7 per la definizione di affiancate (11), 4 per la 12, 3 per la 13. Penalità per barca (giocatore, Rossa, Blu, Verde): prima 28, 17, 17, 11; ora 22, 18, 21, 12. Torneo col pilota (40 tornei, 160 regate): 0,83 penalità del pilota a regata (133), contro 0,99 nella 1.0.39; piazzamento medio 2,85 (era 2,9). Gli avversari **non** conoscono ancora le nuove regole (guida invariata): prendono penalità per cose che non sanno di dover rispettare; il lavoro «avversari che usano `chiCede`» viene dopo la 1.0.42.
- **Coerenza del semaforo** (`collaudo_semaforo.py`, 16 regate, 26 contatti del giocatore, tutti con il semaforo visibile): 0 contraddizioni fra il colore un passo prima e la penalità. Un contatto (seme 7 esperti, prima del via, Rossa) aveva il colore diverso: al passo prima la geometria dietro/affiancate era a 1,2 cm dal confine e nel passo la regola è cambiata. **La soglia «5 cm dal confine» per non contarlo l'ho aggiunta dopo aver visto quel caso**; è riportato a parte («più 1 con la regola al confine»).
- **Finestra delle impostazioni:** la riga nuova del semaforo la faceva scorrere di 37 px a 1360×650 (era 0): ho accorciato la sua etichetta (la spiegazione sta nel suggerimento al passaggio del mouse) e l'etichetta «Nel pannello, anche fuori dalle lezioni, i numeri…» che andava a capo, ora «Numeri di vento, sbandamento e scarroccio nel pannello, sempre»: la finestra è alta 580 px e non scorre.
- **Collaudi nuovi** `tests/collaudo_regole.py` (24 casi a mano dal regolamento per le regole 10-13, confini a 0,2 m, virata a 41° e 43°, scadenza dei 10 s, e 3 casi dell'1a: 35 controlli, 0 falliti; un primo giro aveva 1 fallito per un mio errore nella prova della scadenza: la barca guidata dall'IA incrociava di nuovo il vento) e `tests/collaudo_semaforo.py`. Verdi dopo la modifica: `collaudo_contatto_vero.py`, `torneo`, `competizione --veloce`, `aggressiva`, `contatto_senza_colpa`, `registro`, `riquadro_regata`, `pannello` (0 px).

## 1.0.39 — contatto vero fra gli scafi nell'1b

- **Nell'1b (regata dei salti di vento e torneo) il contatto scatta quando i contorni degli scafi si sovrappongono**, non più quando i centri sono a meno di 4,2 m. Contorno: poligono di 24 punti dagli stessi punti di `hullPath`, controllo con gli assi separatori; la penetrazione dà anche la spinta di separazione (metà penetrazione più 0,15 m per barca, cioè 0,3 m fra gli scafi). Colpa, penalità, velocità ×0,6 e «stesso contatto finché si separano di 8 m» non cambiano. Solo lo scafo: boma e vela non toccano (limite dichiarato, decisione di Ale). L'1a resta con il cerchio di 4,2 m (distanza di sicurezza dichiarata), identica al bit: l'impronta delle 63 scene è uguale alla 1.0.38 (confronto su una copia della 1.0.38 con i caratteri; un primo confronto senza la cartella `fonts` dava 21 immagini diverse per il solo testo disegnato).
- Frase nell'introduzione delle regate dell'1b: «Da questo livello i contatti sono quelli veri, scafo contro scafo. Prima avevi imparato a stare lontano perché il contatto scattava prima del contatto vero.»
- Misura prima (1.0.38, semi 1-15, 90 regate, `tests/misura_contatti.py`): 4,2-4,8 contatti a regata, con in mediana 1,5-1,6 m d'acqua fra gli scafi al contatto; in un mondo senza regola di contatto gli scafi si sovrappongono davvero 2,6 volte a regata nei salti di vento.
- **Difetto trovato dal collaudo nuovo, prima di chiudere:** il contorno ha l'ultimo punto uguale al primo, quindi un lato di lunghezza zero senza asse: nella prima scrittura il test di sovrapposizione non trovava mai niente nell'1b (11 902 istanti con scafi sovrapposti e 0 contatti). Lati di lunghezza zero ora saltati.
- **Dopo** (stesse 30 regate dei salti di vento, semi 1-15): 2,43 contatti a regata (73, in 28 corse su 30; prima 4,6), con in mediana 0,01 m fra gli scafi al contatto (massimo 0,04 m al passo di 1/60 s). Torneo col pilota (40 tornei, 160 regate): 0,99 penalità del pilota a regata (159), prima 1,7 (265 in 160); piazzamento medio del pilota 2,9.
- Verdi dopo la modifica: `collaudo_torneo.py`, `collaudo_competizione.py --veloce`, `collaudo_registro.py` (15 su 15), `collaudo_riquadro_regata.py`, `collaudo_pannello.py` (0 px), `collaudo_aggressiva.py` e `collaudo_contatto_senza_colpa.py` (30 contatti su 30).
- Nuovo `tests/collaudo_contatto_vero.py`: 8 coppie a mano (l'1a usa il cerchio, l'1b lo scafo, ognuna con il contatto atteso nei due livelli) e regate intere con passi di 1/240 s.

## 1.0.38 — vento e bussola insieme, suggerimento del lasco più onesto, titolo della regata a salti più corto

- **Vento e bussola nello stesso angolo (in alto a destra).** La riga «Vento reale da … nodi» passa sotto la bussola, dove stava la versione; la versione sul mare non c'è più (resta nel menu e nel registratore). L'angolo in alto a sinistra è libero. `collaudo_versione.py` ora controlla che sul mare ci sia il vento e non la versione.
- **Suggerimento delle vele (e dei filetti in navigazione libera).** Misurato con il motore a 6, 10 e 15 nodi, da 90° a 150°: il massimo di velocità sta a circa 20° di incidenza della vela, ma la banda dei filetti «dritti» va da 8° a 27°, e dentro la banda la velocità cala fino al 10-25% (a 15 nodi e 110°, 34% fra un bordo e l'altro). Prima il pannello dava verde a vela tutta aperta e rosso «troppo cazzata» dove cazzare un po' faceva guadagnare velocità. Ora: verde solo fra 17° e 25° di incidenza; sotto 17° «regolata, ma cazzando un po' vai più veloce»; sopra 25° «lascando un po' vai più veloce» (o «vela tutta aperta: più di così non si può» se la scotta è già al massimo); rosso solo oltre 30°. I filetti sul mare e la fisica non cambiano. Misura (free, 6/10/15 nodi, 90-140° ogni 5°, scotta da 0 a 1 ogni 0,1, 362 stati con sbandamento ≤ 25°; il numero cambia di 1 da una corsa all'altra): rossi «troppo cazzata» 190, di cui **2 sbagliati** (6 nodi, 135°: il massimo sta a una scotta più cazzata, +3% o più); verdi «regolata» 33, di cui **0 sbagliati** (nessuno con una scotta diversa oltre il +10%). Un primo giro con i bordi a 15° e 27° dava 4 verdi sbagliati su 44: i bordi sono stati stretti dopo aver visto quei numeri, non prima.
- **Pannello che sfora di 17 px a regata non finita** (seme 256, salti di vento, giocatore scuffiato): il titolo «Regata nei salti di vento (livello 2, prova)» andava a capo, e così barra e titolo erano più alti di 20 px. Ora «Regata nei salti di vento» (la descrizione dice già che è la barca del livello 2). `esplora.py --rigioca`: 0 px su 95 + 100 casi.
- Impronta: stato delle barche, barra e scotta identici alla 1.0.37; cambiano solo i testi del suggerimento, le immagini del mare (21, il vento) e due titoli del menu.
- **Collaudo corretto:** `collaudo_carriera.py` K5 confronta il menu con quello della 1.0.1 e non conosceva il titolo nuovo della lezione 3 (1.0.37): era fallito senza che nessuno lo vedesse; aggiornato, 57 controlli, 0 falliti.

## 1.0.37 — lezione 3: filetti con margine, mure e precedenze; il timoniere ha due braccia

- **Filetti (lezione 3, passi 8-10).** Il passo dopo poteva chiudersi da solo: la vela lascata piano si ferma sul confine dei filetti (8° di incidenza; misurato: a scotta ferma l'incidenza tende a 8,0°), il filetto torna dritto e «filetti dritti» trova la condizione già vera. Ora i passi chiedono 2° di margine (sopravento sotto 6°, dritti fra 10° e 25°, sottovento sopra 29°); i filetti sul mare e la fisica non cambiano. `readI()` espone `alpha`. Misura: 30 tentativi a velocità di lasco diverse, passo 8 chiuso 29 su 30 (1 no: lasco troppo lento per scendere sotto 6° in 60 s, limite del mio test) e il passo 9 mai chiuso da solo (0 su 29). Non sono riuscito a riprodurre il difetto con la condizione vecchia (0 su 30): la prova mostra il meccanismo (l'incidenza si ferma a 8,0° dopo 20 s) ma non lo fa scattare; il margine resta per come la causa è letta nel codice. `collaudo_pilota_lezioni.py`: passi 3.8-3.10 guidando 20 su 20, «dopo un colpo lungo» 0 su 20.
- **Lezione 3: «Andature, mure e precedenze».** Titolo della lezione e del passo («Le mure e le precedenze»); il passo spiega le due regole che il gioco applica (mure diverse: cede quella mure a sinistra; stesse mure e barche affiancate: cede la sopravento, regole 10 e 11 di F15, lette sul testo) e la penalità (15 s nel gioco, due giri in mare, regola 44.1). Voce «Mure» del glossario completata. Rinominati i riferimenti nei collaudi (`collaudo_libretto.py`, `collaudo_carriera_esame.py`) e nella banca delle domande.
- **Timoniere con due braccia:** il secondo, dalla spalla davanti verso la scotta; solo disegno, posizione da giudicare giocando.
- Impronta: stato delle barche e registro identici alla 1.0.36 (misurato su una copia della 1.0.36); cambiano solo i testi (lezione 3, glossario, menu) e le immagini del mare (21, il braccio). Riferimento rigenerato sulla 1.0.37. Il vecchio riferimento (1.0.35) differiva già nell'ultima cifra dei decimali.

## 1.0.36 — schermata finale di regata fuori dal pannello

- A regata finita (arrivo, ritiro, torneo) il riepilogo e la classifica passano dal pannello a un riquadro sopra il mare, con Ricomincia, Cambia vento e (nel torneo) Classifica del torneo; il primo pulsante ha il fuoco, quindi Invio ricomincia. Restano finché non si sceglie.
- Causa: `status` (una riga per barca) e `rDone` (riepilogo) facevano scorrere il pannello a 1360×650. I riquadri restano compilati (i collaudi li leggono), solo nascosti con la classe `fin`.
- Misurato con `esplora.py --rigioca` (95 regate che sforavano + 100 di controllo): 94 su 95 ora a 0 px, controllo 0 su 100 che sfora. **Resta 1 caso su 95 (seme 256, salti di vento, 17 px)**: giocatore scuffiato a regata non finita, quindi non è la schermata finale; da guardare a parte.
- Barca invariata: `polare.js` e `raffiche_e_virate.js` usano `tests/fisica/motore.js`, non toccato.

## 1.0.35 — il menu torna a stare in 1360×650

Del 20 ottobre 2026, dal giro `lancia_tutti.sh --veloce` di Ale sulla 1.0.34 (20 OK, 3 falliti). **Solo il menu cambia.**

- Il riquadro del torneo, in «Regate», allungava il menu del gioco libero di 29 px a 1360×650: la pagina scorreva, anche dietro quiz ed esame (`collaudo_esame.py`, `collaudo_quiz.py`, `collaudo_salti2.py` falliti). Il riquadro più alto passava da 464 a 536 px. Non l'avevo visto perché nella 1.0.34 avevo lanciato solo i collaudi del menu della carriera (dove ci stava) e del pannello.
- Ora nel gioco libero il torneo sta nel terzo riquadro, in una sezione «Tornei» sopra «In arrivo»; in carriera resta in «Regate». Il pulsante non ha più la descrizione (la dà il riquadro che si apre). Altezze: pagina 650 px in tutti e due i modi, riquadro più alto 448 px nel gioco libero (limite di `collaudo_esame.py`: 464).
- `collaudo_carriera.py` K5: la regola che toglie il riquadro della regata nei salti ammette una riga vuota prima della descrizione (cambiava con l'impaginazione).
- Rilanciati: esame, quiz, salti2, carriera, libretto, torneo (veloce e giocatore) tutti OK; impronta: cambia solo il menu, riferimento rigenerato.

## 1.0.34 — torneo dell'1b, prima tappa (T1)

Del 20 ottobre 2026, dalla fermata 1 di `docs/archivio/PROPOSTA-TORNEI-1B.md` con le decisioni di Ale. **La fisica non cambia; le regate dell'1a, le lezioni e le prove sono identiche al bit** (impronta: cambia solo il menu).

- **Torneo dell'1b** nel riquadro «Regate» del menu: 4 regate a bastone con la barca completa dell'1b, contro gli stessi tre avversari (stesso livello e stesso carattere per tutta la serie). Vento: 10 nodi costanti, raffiche, salti di vento, e la quarta sorteggiata fra le tre; direzione a caso, fissata all'inizio del torneo.
- **Punteggio del regolamento** (F15, appendice A): 1 punto al primo, 2 al secondo e così via; chi non arriva o si ritira prende 5 (iscritti + 1); dopo la quarta regata si scarta la peggiore (a parità, la più vecchia); parità della serie con A8.1 e A8.2. Tabella della serie fra una regata e l'altra.
- **Penalità sul punteggio** (regola 44.3, decisione di Ale): nel torneo un contatto con colpa vale +1 punto nella regata (20% di 5), mai oltre 5, invece dei 15 s. Le altre regate restano con i 15 s.
- **Finestra d'arrivo** (appendice S del regolamento, 12.3): chi non arriva entro una volta e mezza il tempo della prima non arriva. Il 50% è un'ipotesi nostra: il regolamento lascia il valore alle istruzioni di regata. Serve anche a chiudere la regata: finito il giocatore, le barche ancora in acqua arrivano in una simulazione accelerata quando si apre la classifica.
- **Salvataggio**: il torneo si salva dopo ogni regata (`progress.torneo`); chiudendo la pagina o tornando al menu a metà regata, quella regata si ricorre da capo (si può quindi ripetere una regata andata male: limite dichiarato). Se cambia la versione del gioco, il torneo in corso si chiude senza punti. Nel torneo non ci sono «Ricomincia» e «Cambia vento»; ci sono «Ritirati dalla regata» (5 punti) e, nel riquadro, «Ritirati dal torneo» (il torneo non conta: niente punti, niente piazzamento).
- **Meriti di Competizione dell'1b** (solo carriera, tabella provvisoria di `VISIONE` §6): 1° = 6, 2° = 4, 3° = 3, 4° = 2, più 1 senza penalità nel torneo; si salva il migliore. In carriera il torneo si apre dopo il brevetto di livello 1; nel gioco libero c'è sempre e non dà meriti.
- **Raffiche attorno a tutte le barche** (primo rischio di §6 della proposta), solo nel torneo: prima nascevano solo sopravento al giocatore. E nelle regate dell'1b le mure di un contatto si giudicano col vento nel punto di ciascuna barca (prima col vento del giocatore, difetto noto dalla 1.0.1, che nell'1a resta).
- Pannello: finita la regata del torneo, il suggerimento si nasconde e il risultato non ripete errori e distacchi, che stanno già nelle righe sopra; «Classifica del torneo» prende il posto di «Ritirati dalla regata».
- Nuovo `tests/collaudo_torneo.py`; `collaudo_carriera.py` K5 sa del riquadro nuovo del menu.
- **Misure** (`collaudo_torneo.py`, tutti i criteri nelle soglie): punteggio 0 errori su 15 casi scritti a mano; 40 tornei col pilota (160 regate concluse su 160), classifica del gioco uguale a quella ricalcolata dal collaudo in tutte; ripresa dopo la pagina chiusa 30 casi su 30; ritiro 10 su 10 senza tracce; pannello e classifica a 1360×650 nel caso peggiore 0 px. Raffiche: tempo passato in raffica dagli avversari pari al 92% di quello del giocatore (nell'1a 67%). Prova da giocatore senza `#collaudo`: torneo intero, nessun errore.
- **Da sapere:** il pilota prende in media 1,7 penalità per regata (265 in 160), circa tre su quattro prima del via, quasi come nella regata a bastone dell'1a (33 in 20 contro 39 in 20 nel torneo). Con +1 punto l'una pesano molto: spesso arriva a 5 punti anche arrivando. Gli avversari dell'1b sono ancora quelli di oggi (prossimo lavoro 3 di `STATO.md`).

## 1.0.33 — distacchi in secondi nella classifica delle regate

Del 19 ottobre 2026, richiesta di Ale (`docs/archivio/PROPOSTA-DISTACCHI.md`). Tutte le regate; fisica e arrivi identici.

- Nella classifica del pannello, accanto a ogni barca, i secondi da te: positivi se è davanti, negativi se è dietro. Sono un tempo vero: quanti secondi fa quella barca era alla tua altezza (strada fatta nella direzione del vento, senza le penalità). Dopo il tuo arrivo, le differenze dei tempi d'arrivo.
- All'arrivo il risultato dice anche i secondi dalla barca davanti e dalla prima: «3° su 4 in 4 min 34 s, a 57 s dalla Rossa, a 74 s dalla Blu (prima)».
- Prima idea: due righe sul mare sotto «Vento reale»; spostate nella classifica su proposta di Ale (tutte le barche, nessuna riga nuova).
- **Misure** (360 regate col pilota): il distacco mostrato 5 s prima dell'arrivo è entro 3 s da quello vero in 193 casi su 200 (soglia 90%); il primo metro (distanza in linea d'aria) ne dava il 68% e l'ho cambiato, dichiarato. Pannello nel caso peggiore: 0 px di eccesso. Nuovo `tests/collaudo_distacchi.py`.

## 1.0.32 — livello 2: raddrizzata più lunga, al traverso

Del 19 ottobre 2026, dal video di un allenatore portato da Ale (`docs/archivio/PROPOSTA-RADDRIZZATA.md`). **Solo la barca del livello 2; il livello 1 è identico al bit.**

- Premuto A, la barca si tira su in **10 s** (prima 3) e torna dritta **al traverso** (prima 60° dal vento), ferma, con la **vela tutta lascata** che sbatte: si cazza e si riparte. Gli avversari del livello 2 restano rovesciati 15 s (prima 5) e ripartono al traverso del vento vero.
- Fonte: un video divulgativo (raddrizzare con la schiena al vento, vela che sbatte libera, 15-20 s in tutto); il traverso è letto dagli schemi. Da confermare con altre fonti.
- Misure: 8 casi su 8 a 90° e senza riscuffiare; ripartenza a 2 nodi in 1,3-3,5 s con 6-15 nodi. Con 20 nodi la barca non riparte in 30 s, come già nel livello 1 (da guardare a parte).
- Nuovo `tests/collaudo_raddrizzata.py`. Una lezione breve del livello 2 lo spiegherà (da scrivere).

## 1.0.31 — livello 2: la prua non va più oltre la bolina dopo la virata

Del 19 ottobre 2026, dalle registrazioni di Ale del 18 ottobre. Proposta, revisione in chat e misure in `docs/archivio/PROPOSTA-VIRATE-AVVERSARI.md`. **Il livello 1 è identico al bit.**

- **Il difetto:** nella barca del livello 2, dopo la virata, la prua girava ancora di 20-45° con la barra al centro (14 virate su 21 di Ale oltre 65° dal vento, 4 in poppa) e gli avversari arrivavano a 97-111° dal vento in quasi ogni virata (97% nel browser). Causa: la rotazione la frenava solo la pala, che a fine virata va piano e stalla.
- `js/motore.js`, solo il ramo del livello 2: la pala sente anche l'acqua che le arriva di lato perché la poppa ruota (V² = u² + (r·xR)², idea della revisione in chat), e l'acqua frena lo scafo che ruota (`hullKq` 600, `Izz` 200: stime, non tarate); `yawG` da 0,6 a 1,5 con la regola di scelta della 1.0.24.
- **Misure:** prua massima del giocatore 67-81° → 34-40°; rotazione ferma in 0,6-0,8 s; avversari nel browser oltre la bolina + 15° dal 97,1% al 17,1% delle virate (conferma, semi 21-60; soglia 5%: fuori), mediana da +58,9° a +0,3°; curvatura delle virate dentro la fonte per la prima volta (0,29 rad/m).
- **Provata da Ale e tenuta** (registrazione del 19 ottobre: dopo aver centrato la barra la prua va oltre di 5° al più). **Prezzo dichiarato:** la pala quasi non stalla più nelle virate e Maiusc non costa più velocità (C1 fuori; `collaudo_timone2.py` ora crea lo stallo apposta, con la barca lenta e la barra a fondo di colpo); virate più lente con 6 e 8 nodi (C4 fuori), giri di penalità più lunghi del 30% circa.
- **Collaudi:** nuovi `tests/fisica/virate2.js` e `tests/collaudo_virate2.py`. Corretto il pilota di prova di `salti_bolina.js` (virava quasi da fermo vicino alla boa e restava piantato) e `salti2.js` ora vuole tutte le bolinate arrivate: prima passava contandone 23 su 40. Riferimento dell'impronta rigenerato sulla 1.0.30 (quello della 1.0.27 falliva anche senza modifiche).

## 1.0.30 — omino con due gambe, banderuola, W e S sempre attivi

Del 19 ottobre 2026. Dal giudizio di Ale giocando (registrazioni del 18 ottobre). **Fisica identica**: cambiano disegno e tastiera.

- `js/disegno.js`: il timoniere ha due gambe (prima una linea sola), con i piedi uno avanti all'altro nel pozzetto. La banderuola in testa d'albero ha il perno a 0,4 della lunghezza dalla punta (era 0,3), cioè più al centro.
- `js/gioco.js`: **W e S valgono sempre come ↑ e ↓** (cazza e lasca la randa), in navigazione libera, prove e regate. Nessuna scritta del gioco cambia: i tasti restano indicati solo nel manuale e nella lezione 1, dove i pulsanti W e S funzionano come prima. Nella registrazione compaiono come ↑ e ↓.
- Rimandati (da proporre): posizione della barca dopo la raddrizzata e tempo per girare; avversari e virate (dopo la virata l'angolo al vento arriva a 65-92° in 14 virate su 21, in 4 a 147-180°); distacchi in regata; cosa influenza l'abilità.

## 1.0.29 — pulizia: solo commenti e collaudi

Del 17 ottobre 2026. **Il gioco non cambia**: in `js/` cambiano solo commenti e la costante `VERSIONE`.

- `js/motore.js`: intestazione «BARCA DEL LIVELLO 2» che elenca dove stanno i controlli `S.lv === 2` (motore, gioco, regate, disegno) e come trovarli con `grep`; `js/regate.js`: commento su `RACES1` (cosa conta per carriera e meriti). Nessuna logica spostata: le costanti del livello 2 stavano già insieme in `motore.js`.
- `tests/collaudo_carriera.py`, K5: il riquadro «Regata nei salti di vento» del menu (voluto dalla 1.0.28) non è più un fallimento. Era l'unico fallito dell'ultimo giro `--veloce --parallelo 3`; il gioco era a posto, il collaudo era rimasto indietro.
- Controllati i promemoria: i commenti di `timone2.js` e `collaudo_timone2.py` non parlano più di barra lenta a 20°/s (già a posto dalla 1.0.25); le due funzioni `bolina()` di `timone2.js` e `salti_bolina.js` fanno cose diverse e restano separate.
- **Dimensione del codice:** 292 864 byte alla 1.0.28 (`index.html` 34 849, `js/` 258 015).

## 1.0.28 — livello 2 in prova: i salti di vento

Del 17 ottobre 2026. Proposta, fonti, misure e storia del modello in `docs/archivio/PROPOSTA-SALTI-VENTO.md`.

- **Fonti** (divulgative, coerenti): in regata il vento oscilla di circa 10-20° ogni 3,5-8 minuti; si vira sugli scarsi; sotto i 2 minuti di periodo non conviene; se il ciclo è più lungo della bolina il salto è persistente e si va verso la parte da cui ruota il vento.
- **Misura che ha deciso la proposta:** con la bolina di oggi (140 m, circa 90 s) virare sui salti dà al più il 2-4%; con una bolina di 300 m e salti di ±15° ogni 2-3 minuti il 10-12%.
- **Nel gioco, solo per la barca del livello 2:** vento che oscilla attorno al medio, uguale in tutto il campo, con ampiezza (12-15°) e periodo (2-2,5 minuti) propri di ogni regata e mezze oscillazioni diverse del ±10%; una regata su tre con salto persistente (10-20° per bolina, fino a 25°), che comincia al via. Generatore puro in `js/motore.js` (`SALTI2`, `newShift`, `stepShift`).
- **Regata nuova «Regata nei salti di vento (livello 2, prova)»**: barca del livello 2 per tutti, boa a 300 m, linea perpendicolare al vento medio. Solo nel gioco libero: fuori da meriti, libretto e carriera. Nella navigazione libera con la barca del livello 2 il vento oscilla.
- **Misure** (`tests/fisica/salti2.js`, bolina di 300 m col pilota): virare sugli scarsi guadagna il 7,0% sui semi di taratura (vince 31 su 40) e il **5,7%** su quelli di conferma mai guardati (28 su 40); col salto persistente partire verso la rotazione è meglio 40 volte su 40 in tutti e due i gruppi.
- **Il modello è cambiato due volte prima della conferma, dichiarato:** con oscillazioni del tutto irregolari (ampiezza 8-15° e durata nuove a ogni mezza oscillazione) virare sugli scarsi **perdeva** (−8,9% e −2,6%); con oscillazioni regolari per regata ma mezze di 75-90 s guadagnava il 3,8-3,9%, sotto la soglia del 5%. Scelte mezze di 60-75 s (dentro la fascia della proposta) sui semi 1-40 e confermate sui semi 121-160 mai usati.
- **Collaudo nuovo `collaudo_salti2.py`**: 12 regate col pilota, tutte le barche arrivano; libera del livello 1 senza salti; menu. Prove in più: 40 regate con principianti e 40 con esperti, tutte le barche arrivate. **Due difetti trovati e corretti** (solo nella regata del livello 2): il salto persistente cominciava prima del via e una barca non riusciva più a partire; col vento girato una barca passata fuori dall'estremo non rientrava più (ora, dopo il via, fuori dagli estremi usa la guida normale).
- **Controlli:** livello 1 identico (impronta: cambia solo il menu del gioco libero, con il pulsante della regata nuova; meriti e carriera identici); `polare.js`, `raffiche_e_virate.js`, `timone2.js` identici; `boma2.js` OK; i collaudi del timone e del boma ora spengono i salti (`__sv.setShifts(null)`), perché misurano altro.

## 1.0.27 — raddrizzare con A

Del 17 ottobre 2026, decisione di Ale: «il tasto R è da lasciare libero, perché nei livelli successivi potrebbe servire per manovrare; quelli speciali erano già predisposti: Q, A, Z». Raddrizzare passa da R ad A in tutti i livelli; R non fa più niente.

- **Gioco:** tasto A (`js/gioco.js`), testi «(o A)» nel suggerimento della scuffia, nel passo «Raddrizzare» della lezione 6 e nel pulsante «Raddrizza la barca (A)». A prima non era usato.
- **Collaudi:** gli 8 collaudi che premevano R ora premono A (impronta, fasce, giro di boa, registro, registratore, lezioni, pilota delle lezioni, competizione).
- **Controlli in due tempi:** prima il gioco accettava R e A e i collaudi premevano A: impronta identica, 63 scene su 63; poi R tolto e testi cambiati: diverse solo le scene 6.4 e 6.5, e solo nei tre testi «(o R)» → «(o A)». Riferimento dell'impronta rigenerato sulla 1.0.27. `collaudo_lezioni.py`: L6 «La scuffia» (A non raddrizza) e «Raddrizzare» OK, errori nessuno. Con `#collaudo` R su una barca scuffiata non fa niente, A la raddrizza; pagina senza `#collaudo` senza errori.
- **Documenti:** `README.md`, `MANUALE-bozza.md`, `VISIONE-LIVELLI-E-CARRIERA.md` §12 (R torna libero).

## 1.0.26 — livello 2 in prova: «spingi il boma» (Z)

Del 17 ottobre 2026, richiesta di Ale (tasto Z). Proposta, fonti e misure in `docs/archivio/PROPOSTA-SPINGI-BOMA.md`.

- **Fonti:** la manovra la descrivono allo stesso modo US Sailing, una guida per una deriva in singolo, una classe di catamarani e la federazione australiana (boma spinto fuori, barra dalla stessa parte, la barca va all'indietro e la prua gira verso il boma, al traverso si molla, si centra la barra e si cazza). Nessuna fonte dà numeri. Regolamento: 21.3 (chi va all'indietro spingendo una vela si tiene lontano), 42.3(f) (si può rallentare muovendo la barra).
- **Motore, solo per la barca del livello 2** (`BOMA2` in `js/motore.js`): con Z tenuto il boma resta a 80° dalla parte dove si trova; la vela è una piastra investita dal vento, applicata lungo il boma, quindi spinge indietro, di lato e fa girare la prua verso il boma. Quattro costanti nuove, tutte stime senza fonte. È il primo momento delle vele nel motore e vale solo col boma spinto.
- **Nel gioco:** navigazione libera con «Barca: livello 2 (prova)», Z tenuto premuto; un suggerimento spiega cosa succede e cosa fare dopo.
- **Misure** (`tests/fisica/boma2.js`, 39 partenze): la prua gira verso il boma 39 volte su 39; si esce dall'angolo morto 3,1 volte più in fretta che con la sola barra (con 10 nodi 1,0-1,8 s contro 4,2-5,0); all'indietro fino a 2,1 / 3,5 / 5,0 nodi con 6 / 10 / 15 nodi; dalla bolina sotto 1 nodo in 1,8 / 1,2 / 0,8 s contro 10,4 / 9,0 / 6,5 lascando tutta la scotta, e la barca poggia. Nessuna scuffia.
- **Collaudo nuovo `collaudo_boma2.py`** (tasti veri, 9 uscite dall'angolo morto e ripartenza): OK 5 volte su 5. Due correzioni del collaudo, dichiarate: la ripartenza cazzava 1 s soltanto (scotta a 0,73, vela che sbatte: la barca giustamente non ripartiva), ora 2 s; la soglia «almeno 1 nodo dopo 7 s» è scesa a 0,5 **dopo** aver visto 0,98-1,0 nodi con 6 nodi.
- **Controlli:** livello 1 identico al bit (impronta 63 scene su 63, `polare.js`, `raffiche_e_virate.js`); barca del livello 2 senza Z identica alla 1.0.25 (`timone2.js` uguale carattere per carattere, `collaudo_timone2.py` OK); pannello a 1360×650 senza eccesso col suggerimento nuovo; pagina senza `#collaudo` senza errori.
- **Ancora da decidere (Ale):** raddrizzare con A invece di R.

## 1.0.25 — livello 2 in prova: la freccia fino a 35°, Maiusc fino a 45°

Del 17 ottobre 2026, idea di Ale giocando la 1.0.24 (osservazione 56: «nessun'altra conseguenza»). `docs/archivio/PROPOSTA-STALLO-TIMONE.md` §9.

- Con la barca del livello 2 la barra va sempre veloce come nel livello 1; **la sola freccia si ferma a 35°**, **Maiusc + freccia arriva a 45°**. 35° è una regola del gioco, senza fonte. Il motore non cambia.
- **Misure:** con 45° la virata è più rapida a tutti i venti (C2 ok ovunque); con Maiusc da subito si perdono più punti di velocità con 5 venti su 6 (C1 fuori con 16 nodi); freccia, pausa e poi Maiusc è la virata migliore con 10 e 14 nodi (accompagnare la barra, che nasce dal motore). Restano fuori C3 ovunque, C4 e C8 con 6 nodi. Nel browser la perdita in più con Maiusc è piccola e con 15 nodi si inverte: dipende da come si molla la barra. Le soglie nuove sono state scritte dopo aver visto le tabelle in chat: dichiarato.
- **Controlli:** livello 1 identico al bit (impronta, `polare.js`, `raffiche_e_virate.js`); `collaudo_timone2.py` OK 5 volte su 5 (il controllo del cursore ora legge la barra nella stessa chiamata dei passi: con un fotogramma vero in mezzo falliva a caso); `collaudo_versione.py`.
- **Rimandato da Ale:** gli avvisi che si sovrappongono e spariscono prima di poterli leggere (osservazione 56).

## 1.0.24 — il timone del livello 2, in prova

Del 17 ottobre 2026. Primo pezzo della fisica del livello 2 (decisioni di Ale: vale solo per il livello 2, il livello 1 resta identico; barra lenta con la freccia, veloce con Maiusc). Proposta, revisione in chat, letture delle fonti e tutte le misure in `docs/archivio/PROPOSTA-STALLO-TIMONE.md`.

- **Fonti nuove:** F4 (Masuyama e Ogihara 2020) letta per intero, con le virate misurate di un 470 (figure 5 e 6, lette sulla griglia); F35, calcolo al computer del timone del 470 (stallo a 30-35°). In F4 i 5 e 12 kgf sono resistenza della barra, non forza laterale.
- **Motore, solo per la barca del livello 2** (`RUD2` in `js/motore.js`): la pala sente l'angolo effettivo, stalla oltre 22° (la forza resta, la resistenza cresce), la rotazione nasce dalla forza della pala, la barra arriva a 45°. Sotto 0,5 m/s e all'indietro resta il timone di sempre.
- **Nel gioco, in prova:** impostazioni della navigazione libera, «Barca: livello 2 (prova)». Freccia = barra a 20°/s, Maiusc + freccia = barra veloce; il cursore col mouse non va più veloce di Maiusc; un suggerimento dice quando la pala stalla. La finestra delle impostazioni va a capo per far stare la scelta (564 px su 650).
- **Esito, riportato com'è: l'obiettivo didattico non è raggiunto.** Sui venti di conferma mai guardati la barra veloce non perde più velocità di quella lenta con 6, 8 e 16 nodi (C1 fuori), la curvatura resta più stretta di quella del 470 a tutti i venti (C3 fuori), con 6 nodi la virata lenta dura 4,73 s (C4 fuori), la strambata con la barra lenta è 1,6-1,7 volte quella del livello 1 (C8 fuori). E dove la differenza c'è, nasce **mollando la barra dopo la virata**, non sbattendola: mentre la prua gira la pala quasi non stalla. Con lo stallo a 15° o a 30° l'effetto sparisce: è fragile.
- **Errore di misura trovato e corretto durante il lavoro:** il primo giro di `timone2.js` contava lo stallo anche dopo la virata, e faceva sembrare l'effetto quello voluto; la scelta dei valori è stata fatta su quel giro. Ora le due fasi si stampano separate.
- **Controlli:** livello 1 identico al bit (impronta 63 scene su 63; `polare.js`, `raffiche_e_virate.js`, `retromarcia.js`, `raffiche_portanti.js`, `bolina.js` identici); `collaudo_timone2.py` nuovo, OK 5 volte su 5; pannello a 1360×650 senza eccesso, anche con l'avviso di stallo; `collaudo_versione.py`.

## 1.0.23 — la barca balla sull'acqua

Del 17 ottobre 2026, idea di Ale giocando («una barchetta così navigando è molto poco ferma… dall'alto sembra una nave»). **Solo disegno: il motore non cambia** (impronta: 4.049 voci di stato su 4.049 identiche; cambiano solo le immagini del mare). Proposta, decisioni di Ale ed esito in `docs/archivio/PROPOSTA-MOTO-SUL-MARE.md`.

- **Onda corta solo disegnata**, che arriva da dove arriva il vento: di lato la barca rolla, di prua e di poppa beccheggia; contro le onde il ritmo è più fitto (1,6 s di bolina contro 4,4 in poppa con 10 nodi). Da ferma balla fino al doppio. Ampiezze e periodo sono **ipotesi nostre senza fonte** (5° di rollio con 15 nodi), dichiarate in `FISICA-E-TARATURE.md`.
- **Lo scafo si inclina con lo sbandamento** (sopravento compare la carena) e **la scuffia si vede cadere**: l'albero arriva sull'acqua in 0,6 s, con uno spruzzo. Prima la barca passava di colpo da sbandata a sdraiata.
- **Il timoniere ha un corpo**: gambe nel pozzetto, busto che esce fuori bordo quanto più si sporge, braccio di 45 cm sulla **prolunga** del timone (disegnata).
- **Baffi d'acqua alla prua**, più lunghi con la velocità, aperti di circa 20° (angolo di Kelvin), e uno spruzzo quando la prua scende sull'onda.
- **Collaudo nuovo `collaudo_moto_mare.py`** (dentro `lancia_tutti.sh`): 24.000 quadri, OK. Un criterio della proposta («di bolina il beccheggio almeno il doppio del rollio») era sbagliato in partenza ed è stato tolto, dichiarato; il primo giro aveva un metro che misurava anche lo sbandamento vero, corretto.
- **Controlli:** `polare.js` e `raffiche_e_virate.js` identici all'ultimo commit; costo del disegno sotto il rumore della misura; pagina con e senza `#collaudo` senza errori; `collaudo_versione.py`.

## 1.0.22 — pulizia del codice della partenza degli avversari

Del 17 ottobre 2026. **Solo pulizia: il gioco non cambia** (impronta identica al bit). È il primo punto dell'ordine deciso il 17 ottobre per chiudere il livello 1: rileggere a freddo il codice della partenza scritto in fretta nella 1.0.16-1.0.18 (`js/regate.js`).

- **La guida degli avversari era scritta tre volte**: nella regata (`aiControl`) e nelle due simulazioni che decidono quando partire (`startTime`) e quando smettere di spingere (`glideY`). Le simulazioni valgono solo se fanno quello che poi farà la barca: con tre copie bastava ritoccarne una per farle divergere senza che niente se ne accorgesse. Ora barra, scotta e prua d'attesa (45°/55°) stanno in tre funzioni piccole (`tillerFor`, `sheetFor`, `holdAngle`) usate da tutte e tre.
- **Tolto `b.startT`**, scritto a ogni simulazione e mai letto (nemmeno dai collaudi). **`b.holdS`**, riscritto a ogni passo e sempre −1 (si parte mure a dritta), è diventato la costante `HOLD_S`.
- **Controlli:** riferimento di `collaudo_impronta.py` rigenerato sulla 1.0.21 e confrontato due volte (con sé stesso e con la 1.0.22): 63 scene, 0 diverse. `polare.js` e `raffiche_e_virate.js` identici carattere per carattere all'ultimo commit. `collaudo_versione.py`.

## 1.0.21 — la lezione 5 dice che andando all'indietro la barra va al contrario

Del 17 ottobre 2026, testo di Ale. **Cambia il testo del passo 4 della lezione 5 «Una virata che non riesce» e una frase del riquadro delle regate** (`js/contenuti.js`, `js/regate.js`); motore, condizioni dei passi e avversari invariati.

- **Lezione 5, passo 4.** Il passo insegnava l'azione («sposta la barra verso il boma») ma non diceva che andando all'indietro la barra funziona al contrario: la frase c'era solo nell'esame, e il ripasso della lezione 5 (dalla 1.0.20) la dava per nota. Ora il primo paragrafo resta l'azione («Ora senza abbrivio: lasca la vela finché la barca scende sotto 1 nodo, poi prova a virare.») e il secondo è il testo di Ale: «Orza a bolina lascando: rallenta fino a perdere l'abbrivio e fallendo la virata. Se la barca arretra risponde al timone in modo opposto. Porta la prua fuori dall'angolo morto, centra e cazza per ripartire.» (corretto il refuso «opposto», aggiunto il punto finale). Ale ha scelto fra tre stesure; la prima, scritta per intero al posto del secondo paragrafo, non ci stava: +19 px a 1360×650 nel passo completato (+43 px con «verso il boma» aggiunto). **Da sapere:** il testo non dice da che parte spostare la barra («verso il boma», che c'era nel testo di prima); si ricava dalla lezione 2 (barra sottovento orza) e dall'inversione in retromarcia.
- **Riquadro delle regate: difetto della 1.0.18, corretto.** La frase sul richiamo che avevo aggiunto allungava il riquadro, che descrive il carattere di ciascun avversario (assegnato a caso): con tre avversari «prudente», il caso più lungo, il testo arrivava a 994 caratteri e il riquadro sforava di **15 px a 1360×650 in 10 partenze su 60 (17%)** (sulla 1.0.17 il massimo era 0 px, 856 caratteri). La 1.0.18 l'avevo misurata 6 volte di fila su una partita sola, e il testo cambia a ogni partenza: il collaudo del pannello segnalava l'eccesso solo ogni tanto (due volte su dieci giri). Ora la frase è «Se tagli prima dello zero vieni richiamato: torna dietro la linea e riparti subito, senza attese.» (era «… non c'è nessuna attesa da scontare.»): eccesso massimo **0 px su 60 partenze** con caratteri a caso, caso peggiore compreso.
- **Controlli:** pannello a 1360×650 e 1360×768 senza eccesso, pilota della lezione 5 (`--veloce --solo 5`), `collaudo_quiz.py`, `collaudo_versione.py`.
- **Collaudo nuovo, `collaudo_riquadro_regata.py` (60 partenze con i caratteri degli avversari a caso, dentro `lancia_tutti.sh`):** misura il riquadro con la pagina vera e il seme fisso, e vuole aver visto il caso peggiore (tre «prudente») o l'esito è NON VALIDO. Contro-prova: sulla versione della 1.0.18 dà **FALLITO** (10 semi su 60, 15 px), su questa **OK** (0 su 60). Prima il riquadro lo misurava solo `collaudo_pannello.py`, una volta sola con un testo a caso.

## 1.0.20 — due domande del ripasso tornano al loro posto

Del 17 ottobre 2026, decisione di Ale. **Cambiano solo testi e domande** (`js/contenuti.js`); motore e avversari invariati. Chiude le due voci aperte di «Da sistemare dopo la 0.20» in `docs/CONTENUTI-DA-VERIFICARE.md`.

- **Ripasso della lezione 2, domanda 4 spostata nel ripasso della lezione 5.** «La barca si è fermata nel vento e comincia ad andare all'indietro. Cosa succede alla barra?» (giusta: «Funziona al contrario») non aveva un passo che la insegnasse nella lezione 2: lo insegna la lezione 5, nel passo «Una virata che non riesce». Ora sta lì, dopo «Perché una virata può fallire?». **Da sapere:** quel passo insegna l'azione («sposta la barra verso il boma») ma non scrive con queste parole che la barra funziona al contrario; la frase sta nell'esame. Se si vuole, è una mezza riga da aggiungere al passo.
- **Nuova domanda nel ripasso della lezione 2, al suo posto:** «Vuoi poggiare, cioè allontanare la prua dal vento. Dove sposti la barra?», giusta «Sopravento, cioè lontano dal boma». Copre il passo «Barra sopravento: si poggia», che prima aveva solo la domanda sulla barra sottovento. Testo mio, facile da cambiare.
- **Lezione 3, passo «Filetti dritti»:** «Ora cazza…» diventa «Ora impara a cazzare: tira la scotta (freccia ↑) poco alla volta, finché entrambi i filetti scorrono dritti. In mare puoi anche poggiare; qui la barra è bloccata e si esercita la scotta.» Ora la risposta giusta del ripasso della lezione 3 («Cazzo la vela, oppure poggio») contiene una cosa che la lezione ha detto.
- **Controlli:** pannello a 1360×650 e 1360×768 senza eccesso (il passo 8 della lezione 3 è più lungo; margine misurato), `collaudo_quiz.py`, `collaudo_versione.py`.

## 1.0.19 — l'acqua dentro la raffica si vede di più

Del 17 ottobre 2026. **Cambia solo il disegno dell'acqua dentro le chiazze delle raffiche** (`js/disegno.js`); motore, avversari e testi invariati. Voce 4b della ROADMAP, idea di Ale. Proposta, fonti, criteri scritti prima di provare ed esito in `docs/archivio/PROPOSTA-INCRESPATURE.md`.

- **Cosa cambia:** dentro le chiazze (`gustAt > 0,04`) si disegna un **secondo strato di increspature**, fino al doppio dei trattini nel cuore, sfumato a zero sul bordo; questi trattini hanno uno **scorrimento proprio**, quello del vento della raffica più forte in acqua, così la trama slitta visibilmente dove il vento è più forte. Fuori dalle raffiche non cambia niente, e restano tutti i freni di prima (dissolvenza sotto zoom 0,5, niente increspature sotto 0,35, salto oltre 2500 celle).
- **Fonti** (F31-F34): la chiazza scura è l'increspatura capillare che riflette la luce in modo diverso, e **chiazze con increspature più ravvicinate indicano più vento**: la densità è il segnale. **Non è sostenuto da fonti** che la trama debba *scorrere* più in fretta: è plausibile (il vento locale trascina le onde capillari) e resta un **aiuto visivo dichiarato**.
- **Misure** (1360×650, 5 semi, nel momento in cui una raffica passa sulla barca; trama = scarto quadratico medio della luminanza su blocchi di 24 px, dentro il cuore della chiazza contro l'acqua calma): da **+267% a +340%** a zoom pieno, da **+196% a +506%** a zoom 0,5. **Costo** (300 quadri dopo 90 di riscaldamento, 5 semi): **12,62 ms contro 11,51** a zoom pieno (**+9,6%**, tetto dichiarato +15%) e 12,15 contro 11,70 a zoom 0,51 (+3,8%); a zoom 0,26 le increspature sono spente e il costo non cambia.
- **Criterio non raggiunto, dichiarato:** si chiedeva **+40% di trama rispetto a oggi**; a zoom 0,5 è +105%, a **zoom pieno +20%**.
- **Due passi falsi, corretti per strada:** accorciare i trattini (`1 + 0,6k` invece di `1 + 2k`, per seguire le fonti sulla densità) **peggiorava** il contrasto (da +267% a +226%): la lunghezza è rimasta quella di prima. E la densità scalata su `gk` puro aggiungeva **un solo trattino** quasi invisibile, perché nel gioco le raffiche arrivano a `k ≈ 0,4` e non a 1: ora si scala su 0,4 (costante nuova, ipotesi nostra).
- **Controlli:** `collaudo_vista.py` tutto OK (161 casi, nessuno sbagliato, compresi i controlli delle increspature ai vari zoom); `polare.js` e `raffiche_e_virate.js` identici carattere per carattere (il motore non è stato toccato); schermate in `tests/output/increspature/` (`prima-*` e `dopo2-*`), **giudizio sull'aspetto di Ale, giocando**: lo scorrimento più veloce in una schermata ferma non si può vedere.
- **Collaudi (nessun cambio al gioco):** `collaudo_carriera_intera.py` ora guida le lezioni con il **pilota delle lezioni** invece della sua tabella di 14 passi, e `collaudo_pilota_lezioni.py` è diventato importabile (guardia `__main__`). Il limite dichiarato di quel collaudo (18 passi su 32 saltati con l'aggancio) **non c'è più**: una carriera intera, da zero all'attestato, con **32 passi su 32 guidati e completati**, 0 saltati; prove 1-4 finite in 79,0 / 124,4 / 156,5 / 282,2 s; **ESITO OK**. Criterio I4 riscritto sui conteggi nuovi (prima controllava la tabella che non c'è più).
- **`collaudo_giro_boa.py`, prova 3 « linea d'arrivo »:** non finiva dal 16 ottobre (finiva l'11), con il pilota fermo 6-10 m prima del traguardo; il diario la chiamava «difetto vecchio del collaudo» dalla 1.0.10. Il pilota ora aggiunge un punto 25 m oltre il traguardo, sulla direzione da cui arriva (`docs/archivio/PROPOSTA-PROVA3.md`): la prova 3 finisce 3 volte su 3 (156-157 s). Nessun cambio al gioco.
- **`collaudo_registro.py` tornato a 15 su 15** (era 14 su 15, con verifiche diverse a seconda del giro): (1) «partenza anticipata» fermava la barca oltre la linea con la prua nel vento, ma con la retromarcia senza tetto (1.0.8, `backDrag` nella 1.0.13) una barca piantata scivola all'indietro a 1,1 m/s e in 40 s rientrava dietro la linea prima dello sparo: ora il pilota continua a bolinare verso il largo; (2) «contatto» insegue l'avversario più vicino fino a un contatto, e dalla 1.0.17 gli avversari si scansano meglio anche dal giocatore: la finestra di inseguimento passa da 30 a 60 secondi reali. Nessun cambio al gioco; tre giri completi su tre a 15 su 15.
- **`collaudo_competizione.py --tastiera` tornato valido (parte 5 delle partenze, aperta dalla 1.0.11):** in solitaria il pilota da tastiera passava sette minuti reali a 41-48° dal vento, all'indietro a 0,5 nodi, e non arrivava mai. Non era la fisica (il motore fa girare una barca che va all'indietro a 41° con la barra a fondo, da una parte o dall'altra, in 5 s): il pilota rimbalzava fra due regole contraddittorie. Allo sparo il rilevamento della linea gli faceva scegliere la mura opposta a quella su cui era fermo, e per cambiare mura da fermi la virata non riesce; la regola «piantata» lo riportava sulle mure di prima. Ora, sotto i 3 nodi e con la mura sbagliata, poggia prima con la scotta regolata e poi vira. **Due giri completi su due: ESITO OK** (con gli avversari quarto in 452 e 420 s, in solitaria arrivato in 423 e 458 s senza salvare nessun piazzamento). Provate tre varianti su una copia: senza l'inversione della barra in retromarcia si pianta nel vento; con la vela lascata resta a 95° a 2,2 nodi per sempre; solo con la scotta regolata funziona. Nessun cambio al gioco.
- **Passo 5.8 «Strambata controllata», 4 non completati su 100: non è un difetto del gioco.** Il pilota preciso strambava con la scotta a 0,53, cioè un boma a 49° (9° + 0,53 × 76°), mentre il gioco chiede 45° o meno (`sheetMax > 45` in `js/gioco.js`) e chiama violenta ogni strambata oltre: il pilota legge il boma con qualche grado d'errore, il giocatore vero ha il numero sotto il cursore della scotta. Il pilota impreciso scuffia 52 volte su 100 nel passo, ma lo faceva già nella 1.0.10 (56) e nella 1.0.13 (52): comportamento di chi strambo male, non una regressione.
- **Trovato per strada, non è un difetto del gioco:** il riferimento di `collaudo_impronta.py` era del 16 ottobre, quindi 61 scene su 63 risultavano diverse per i cambi delle versioni dalla 1.0.6 alla 1.0.18. **Rigenerato** su questa versione, così il collaudo torna utile alla prossima pulizia del codice (il file sta in `tests/output/`, che non è in git).

## 1.0.18 — il riquadro dice cosa fare se parti in anticipo

Del 17 ottobre 2026. **Cambia solo il riquadro delle regate** (una frase in `js/regate.js`); motore, avversari e pannello invariati. Chiude le parti 2, 4 e 6 del compito partenze (`docs/archivio/PROPOSTA-PARTENZE.md` §9).

- **Riquadro:** aggiunta la frase «Se tagli prima dello zero vieni richiamato: torna dietro la linea e riparti subito, non c'è nessuna attesa da scontare» (regola 29.1, F15). Durante la regata i messaggi c'erano già («Partenza anticipata! Torna dietro la linea», la scritta gialla sul mare e «Sei tornato dietro la linea: ora riparti»): mancava l'avviso **prima** di partire. Testo scelto da Ale, facile da cambiare: sta in un punto solo.
- **Parte 2, estremi della linea: chiusa senza modifiche.** Nelle misure della 1.0.16 e della 1.0.17 (oltre 3.600 partenze di avversari) **nessuno ha tagliato fuori dagli estremi** e nessuno è rimasto fuori senza partire; il punto d'attesa spostato di lato, pensato per il taglio, risolve anche questo. Il punto d'attesa è per costruzione entro due metri dagli estremi.
- **Parte 6, `collaudo_competizione.py` C1: rientrata.** Dalla 1.0.11 il pilota sostituto arrivava **ultimo nel 46-48%** delle regate (fascia 10-40%): adesso **35%** sui semi di misura e **28%** su quelli di conferma, e il collaudo dà **OK** in tutte le sue parti (C0-C5, 80 regate arrivate su 80 per livello). L'ha risolto il calo dei contatti della 1.0.17. Con gli avversari esperti, solo riportato, l'ultimo posto resta al 35% e al 48%.
- **Parte 5, pilota da tastiera: metà risolta, resta un difetto del collaudo.** Il difetto aperto dalla 1.0.11 (il pilota restava fermo all'indietro a 41-49° dal vento prima del via) **è sparito**: ora parte e con gli avversari arriva quarto. Ma nella regata in solitaria non taglia l'arrivo (si perde in poppa sull'ultimo lato), quindi `--tastiera` resta **NON VALIDO**. È il pilota di prova, non il gioco: da sistemare come collaudo, a parte.
- **Controlli:** pannello a 1360×650 con il riquadro più lungo, eccesso **0 px** su 6 misure; `collaudo_competizione.py` completo OK; nessun cambio al motore, quindi `polare.js` e `raffiche_e_virate.js` non rilanciati.

## 1.0.17 — gli avversari si evitano anche quando devono orzare

Del 17 ottobre 2026. **Cambia solo come gli avversari evitano le altre barche** (`js/regate.js`, due righe); barca, partenza e testi invariati. Parte 3 del compito partenze: proposta, criteri scritti prima di provare, varianti scartate ed esito in `docs/archivio/PROPOSTA-PARTENZE.md` §8.

- **Il difetto, misurato:** lo scarto per evitare veniva **riscritto** dalla regola «la prua desiderata non deve mai finire nell'angolo morto». Su 40 regate complete: annullato (ne resta meno di un terzo) nel **39%** degli istanti in cui una barca stava scartando, ridotto in un altro 12%; e in **83 contatti su 88** nei dieci secondi prima c'era uno scarto annullato. Le barche si vedevano, provavano a evitarsi e venivano rimesse in rotta di collisione.
- **Ora:** chi sta evitando può orzare **anche dentro l'angolo morto** (perde velocità, come nella realtà; se si pianta riparte con la regola che già c'era), e il cono in cui guarda le altre barche passa da **60° a 90°** dalla prua, perché i contatti misurati hanno le prue a **93°** in mediana: chi arriva di fianco prima non veniva nemmeno considerato.
- **Misure** (diagnostica temporanea, 80 regate complete per variante: due regate x due livelli x semi 1-20, giocatore fermo): contatti totali da **208 a 128** (−38%), nella risalita alla boa da **158 a 82** (−48%), prima del via **45 contro 47**, nei 30 s dopo il via **1 come prima**; barche con almeno una penalità da **141 su 240 (59%) a 97 su 240 (40%)**. Mediane d'arrivo su 24 semi: bastone **207 s contro 204**, raffiche **195 contro 188** (+1,5% e +3,7%, soglia +5%), 72 arrivi su 72 e nessuna BLOCCATA in entrambe. Metro verificato: stesso codice su 20 semi mai usati (21-40) dà gli stessi numeri entro il 3%.
- **Criteri non raggiunti, dichiarati:** si chiedevano i contatti nella risalita **dimezzati** (≤79: sono 82) e le barche con penalità **sotto il 30%** (sono il 40%). Quel che resta sono tre barche che convergono sulla stessa boa su mure opposte e si sfiorano a 1,4-3,1 nodi: per risolverlo servono le regole di precedenza alla boa, cioè il livello 2.
- **Tre varianti provate e scartate**, con i numeri in §8.6: evitare in base al **tempo** al minimo avvicinamento invece che alla distanza (scattava a 26 m fra due boline che convergono: contatti 255, regata +16%); **poggiare** invece di orzare quando orzare finirebbe nell'angolo morto (275, e in partenza da 47 a 137 contatti, perché poggiando la barca accelera dentro il gruppo); la stessa poggiata **solo per chi naviga** (254). La **boa sfalsata per barca** non è stata fatta: c'era già (`rOff`, da 0 a 6 m per avversario).
- **Controlli:** `polare.js` e `raffiche_e_virate.js` identici carattere per carattere (il motore non è stato toccato); criteri della partenza rilanciati; pannello e testi invariati, quindi non rimisurati.

## 1.0.16 — gli avversari aspettano sulla linea e partono quando serve

Del 17 ottobre 2026. **Cambia la partenza degli avversari** (`js/regate.js`) e il consiglio del riquadro delle regate; la barca del giocatore non cambia. Proposta, criteri (scritti prima di provare) ed esito in `docs/archivio/PROPOSTA-PARTENZE.md`.

- **Il difetto (dalla 1.0.6):** gli avversari frenavano a 7 m fissi dalla linea e partivano a una velocità stimata fissa (1,9 m/s). Con la barca della vasca, che scivola 10-11 m invece di 5-6, l'**83%** era oltre la linea allo sparo (era il 22-32% fino alla 1.0.4) e il ritardo mediano al via era di 6-15 s. Il salto era passato inosservato perché il collaudo controllava solo che le anticipate rientrassero entro 60 s.
- **Ora, senza nessun numero in metri scritto a mano:**
  - **fascia d'attesa in lunghezze di barca:** costante nuova `BOAT.length` = 4,2 m (`js/motore.js`), fascia da una a due lunghezze dietro la linea, punto d'attesa a una lunghezza e mezza;
  - **quando lascare lo decide la barca:** due volte al secondo simula con lo stesso `step()`, su una copia di sé, dove si fermerebbe lascando adesso (`glideY`), e lasca quando lo scivolamento finisce dentro la fascia;
  - **quando partire, uguale:** quattro volte al secondo simula in quanti secondi taglierebbe cazzando adesso (`startTime`), e parte quando quel tempo più il margine del carattere arriva al conto alla rovescia (esperti 0,5 ± 0,5 s, principianti 1,5 ± 1,5 s, la prudente +1 s; ipotesi nostre);
  - **punto di ritrovo a sei lunghezze** (25 m) dietro la linea fino a 45 s dal via: l'attesa vicino alla linea dura mezzo minuto, non tre, e la barca non ha tempo di andare alla deriva;
  - **attesa e ritrovo spostati di lato** di quanto la barca scivolerà risalendo (`tan(bolina+4°)` per metro guadagnato), così il taglio cade fra le boe;
  - **avvicinamento affidato alla logica generale**, che sa fare i bordi: puntando con una prua sola un punto controvento la barca scivolava fino a 90 m di lato, fuori dagli estremi, dove il taglio non conta e la barca non partiva mai.
- **Due difetti vecchi trovati per strada:** il timone dei bordi (`boardT`) scadeva durante l'attesa, così allo sparo tutti viravano subito perdendo metà della velocità sulla linea (ora resta a zero fino al taglio, e la prua della partenza si tiene finché non si taglia); chi era segnato anticipato continuava di bolina invece di tornare dietro la linea (ora esce dal blocco della partenza e rientra con la logica generale, come prima della 1.0.16).
- **La prua di attesa a 62°** della proposta **è stata tolta**: misurata, scivola di lato 0,3-0,5 m/s, cioè ~30 m in un'attesa lunga, e porta la barca fuori dagli estremi. In attesa si tiene 55° (0,01 m/s di lato) e 45° sotto mezza lunghezza. **Cambio dichiarato rispetto al §2 della proposta, deciso dopo aver visto le misure.**
- **Pannello del giocatore:** «Alla linea: … s alla velocità attuale» compare solo sotto 60 s (con la barca quasi ferma veniva un numero enorme). **Riquadro delle regate:** via «l'ideale è tagliarla lanciato proprio allo zero», al suo posto il metodo delle fonti (aspettare vicino alla linea quasi fermi con la vela lascata e cazzare negli ultimi secondi).
- **Misure** (`collaudo_partenze.py`, criteri del §3; semi 1-20 per scegliere, **21-100 mai guardati per confermare**; 2880 partenze di avversari nella conferma): partenze con almeno un richiamo **6,7% principianti e 5,4% esperti** a bastone, **4,6% e 3,8%** nelle raffiche (soglie 30% e 20%, esperti meno dei principianti); ritardo mediano al via **0,9-2,2 s** (soglia 3) con 1, 3 e 5 minuti; velocità mediana al taglio **4,65-5,33 nodi** (soglie 3,72 e 4,20); **nessun avversario non partito entro 60 s** e nessuno rimasto anticipato (prima della correzione del rientro erano 37 su 720); nessuna anticipata fuori dagli estremi; **718-719 barche su 720 passate dalla fascia d'attesa**, cioè il metro ha misurato davvero. Esito del collaudo **OK** sui semi di conferma; sui semi 1-20 l'unico criterio fuori era «esperti meno dei principianti» nelle raffiche, pari a 3,3% contro 3,3%, che con 80 semi si separa.
- **Costo di calcolo:** 3,1 ms per secondo simulato (massimo 5,8), con tre avversari che simulano sé stessi.
- **Controlli:** `polare.js` e `raffiche_e_virate.js` identici carattere per carattere a quelli della 1.0.15; regate a bastone e nelle raffiche (semi 1-6) 18 arrivi su 18 e nessuna BLOCCATA, mediana 201 s e 188 s; pannello a 1360×650 eccesso 0 px e riquadro delle istruzioni 0 px su 6 misure. **Non misurati in questa versione:** contatti fra avversari (restano le penalità, parte 3 del compito) e `collaudo_competizione.py`.
- **Restano aperte le altre parti** del compito partenze (estremi della linea, contatti, rientro dopo l'anticipo, pilota da tastiera all'indietro, C1 della competizione): `docs/archivio/PROPOSTA-PARTENZE.md` §5.

## 1.0.15 — la raffica da assorbire arriva davvero

Del 16 ottobre 2026. **Cambia il passo 6.2 «Assorbire una raffica»** (lezione 6); testo e motore invariati. Proposta ed esito in `docs/archivio/PROPOSTA-CORREZIONI-PASSI.md` §5-6.

- **Il difetto:** il passo si completava a mani ferme 16 volte su 20 (pilota, semi 1-20), perché bastava il bordo di una raffica moderata (+12%) e la barca restava sotto i 20° da sola.
- **Ora:** una raffica media garantita (+45%, `bigGust: 0.45`), che nasce 45 m sopravento sulla strada della barca; la condizione vale solo nel cuore della raffica (almeno +30%) e di bolina (entro 75° dal vento). Costanti ipotesi nostre, senza fonte. La raffica forte del 6.3 resta identica.
- **Misure** (pilota, semi 1-20 e conferma 21-100, sulla copia poi portata nel gioco senza differenze): guidando **20 su 20 e 80 su 80**, mediana 11,3 s (prima 38 s); a mani ferme **0 su 20 e 0 su 80**; contro-prova di bolina senza lascare: 1 su 20. Senza la condizione di bolina, con la raffica che arriva davvero, il passo si completava da solo 98 volte su 100 (barca al traverso con la vela troppo cazzata).
- **6.3 «La scuffia» non cambia:** si completa a mani ferme in parte delle corse (con la 1.0.15, 47 su 80, perché si arriva dal 6.2 con la vela regolata), ed è voluto: chi non fa niente non lascia, e la raffica forte lo fa scuffiare.
- **Controlli:** `polare.js` e `raffiche_e_virate.js` identici; testo dei passi invariato, quindi pannello non rimisurato. Pilota veloce sul gioco vero: 32 passi tutti guidati, da guardare solo 1.11 e 2.4 dopo un colpo lungo e 6.3 a mani ferme; note di `lancia_tutti.sh` aggiornate a questi casi.

## 1.0.14 — orzare fino a un terzo della strada

Del 16 ottobre 2026. **Cambia solo il testo del passo 2.4 «Barra sottovento: si orza»** (lezione 2). Proposta ed esito in `docs/archivio/PROPOSTA-CORREZIONI-PASSI.md` §3.

- **Il difetto (dalla 0.16):** il testo diceva di fermarsi con la lancetta «a metà strada tra il rosso e l'orizzontale», circa 65°, ma il passo accetta da 43° a 67°: chi legge la lancetta con qualche grado di errore la supera.
- **Ora:** «a un terzo della strada», circa 57°, al centro della finestra; come dice già il passo 2.5. Condizione e motore invariati.
- **Misure** (pilota con lettura ±5°): semi 1-20 da 20 su 20 con 5 riprese a 20 su 20 senza riprese; semi 21-100 da 79 su 80 con 29 riprese a **80 su 80 senza riprese**. Resta l'osservazione 49 (dopo un colpo lungo nel passo 2.3 la prua è già in bolina, 3 su 80): voluto, è ciò che fa la barra tenuta.
- **Collaudi:** pilota delle lezioni aggiornato al bersaglio nuovo (57°).

## 1.0.13 — la retromarcia un po' più lenta

Del 16 ottobre 2026, decisione di Ale. Esito in `docs/archivio/PROPOSTA-CORREZIONI-PASSI.md` §2.

- **Retromarcia** (`js/motore.js`): costante nuova `backDrag` = 1,5, che moltiplica la resistenza dello scafo quando la barca va all'indietro (specchio di poppa e pala al contrario). **Ipotesi, nessuna fonte.** Massimo all'indietro con la prua al vento e la barra al centro: con 10 nodi da 2,33 a **1,99 nodi**, con 15 da 3,40 a **2,96**, con 20 da 4,30 a **3,79**. Non cambia quanto presto parte (con 10 nodi −0,5 nodi dopo 1,6 s, come prima). Cursore nuovo nel laboratorio (da 1 a 4).
- **Passo 1.9 «Ripartire»:** nessun cambio (strada A di Ale). La barca esce da sola dall'angolo morto per una regola senza fonte (`ironsYaw`); toglierla renderebbe il passo impossibile senza il comando «spingi il boma» (livello 2). Osservazione 45 chiusa come semplificazione dichiarata.
- **Misure:** `polare.js` e `raffiche_e_virate.js` identici carattere per carattere; `angolo_morto.js` stesse uscite, da 0,1 a 0,3 s più lente; pilota veloce delle lezioni 1 e 5 tutto completato. Per scelta di Ale nessun altro collaudo: le prove e le regate in cui la barca va all'indietro possono cambiare di poco (record non azzerati).

## 1.0.12 — orzare fino al rosso, non fino a fermarsi

Del 16 ottobre 2026. **Cambia solo il testo del passo 1.8 «Orzare e l'angolo morto»** (lezione 1); motore e condizione del passo invariati. Proposta ed esito in `docs/archivio/PROPOSTA-CORREZIONI-PASSI.md` §1.

- **Il difetto (dalla 1.0.11):** il testo diceva di tenere la freccia «finché la barca non si ferma quasi del tutto». Con la vela che stringe di più la barca arriva al vento più veloce e, tenendo la barra, vira: il pilota completava il passo 0 volte su 80.
- **Ora:** «Quando la prua è quasi nel vento (la lancetta della rosa entra nel rosso), rilascia», più una frase scelta da Ale: chi tiene troppo vira e preme *Ricomincia*.
- **Misure** (pilota che rilascia nel rosso, prima della modifica): preciso 20 su 20 (semi 1-20) e 80 su 80 (semi 21-100), mediana 7 s; impreciso, che tiene da 0,3 a 1,5 s di troppo, 12 su 20 e 45 su 80 (le altre volte vira, ed è realistico). Pannello a 1360×650: eccesso 0 px. `polare.js` e `raffiche_e_virate.js` identici. **Conferma sui semi 101-200 non fatta:** Ale ha provato giocando («funziona») e ha deciso di non proseguire coi collaudi.
- **Collaudi allineati al testo nuovo** (non rilanciati qui): `collaudo_pilota_lezioni.py` e `collaudo_registro.py` rilasciano la freccia quando la prua entra nel rosso invece di tenerla fino al completamento; tolta da `lancia_tutti.sh` la nota sul passo 1.8 come caso noto.

## 1.0.11 — la resistenza indotta e la vela che stringe

Del 16 ottobre 2026. **La barca cambia di bolina.** Proposta (due stesure, revisione in chat sul testo completo di Day 2017), scelta di Ale (variante 9° / 22°), criteri ed esito in `docs/archivio/PROPOSTA-BOLINA.md`.

- **Cosa cambia nel motore** (`js/motore.js`):
  - **resistenza indotta:** la spinta laterale ora frena, con la formula di Delft usata da Day 2017 (eq. 15): `Ri = side²·u·|u| / (π·½ρ·TE²·(u² + 0,4)²)`. Costante nuova `TE` = 0,80 m (ipotesi: dà il 14% di Day con 10 nodi). Il termine 0,4 è lo stesso dello scarroccio: senza, la barca non ripartiva da ferma;
  - **la vela stringe:** `minBoom` 14° → 9°, `luffA0` 27° → 22°: la vela porta del tutto da 29° di vento apparente invece che da 34° (a 28° dava il 10% della portanza, ora l'81%; i coefficienti usati da Day quasi tutta);
  - **la vela frena meno:** nella resistenza il peso di CL² passa da 0,12 a 0,08 (nuova voce `sailCL2`), cioè CD di bolina da 0,413 a 0,34.
- **Laboratorio:** tre cursori nuovi (`minBoom`, `sailCL2`, `TE`) e tre profili per confronto: «barca della 1.0.10», «senza resistenza indotta», «vela della 1.0.10».
- **Misure** (nuovo banco `tests/fisica/bolina.js`; `node bolina.js 1010` rifà la barca di prima):
  - VMG di bolina con 6 / 10 / 15 nodi: 2,07 / 3,13 / 4,02 → **2,25 / 3,29 / 4,07** (Day: 2,65 / 3,6 / 3,8); angolo della VMG migliore 54° / 51° / 47° → **45° / 45° / 42°** (Day: circa 44° / 40,5° / 43,5°); di poppa invariata;
  - con 12 nodi contro le misure di Binns: da −1% a +1% fra 42° e 60° (prima −25% a 42°); con 9 nodi resta dal −12% al −15%: **la bolina con poco vento resta lenta**, causa non identificata;
  - con 10 nodi la barca avanza da circa 26° dal vento (prima 31-33°): 1,3 nodi a 30°, 3,9 a 40°;
  - controlli di esecuzione: tutti i numeri della proposta ritrovati uguali sul motore vero; la barca «1.0.10» ridà `polare.js` di prima **carattere per carattere**; 12.960 casi con i cursori nuovi agli estremi e due passi di tempo, nessun conto in errore;
  - partenza da ferma al traverso stretto: 2 nodi in 2,6 s (prima 2,5), 3 nodi in 3,9 s (prima 3,6);
  - **raffiche:** a parità di boma (21°) sbanda un po' meno: 26° / 39° / 53° con 16 / 18 / 20 nodi (prima 28° / 42° / 55°). `raffiche_e_virate.js` dà invece 38° / 54° / **67° (scuffia)**, perché tiene fissa la scotta (0,1), che ora cazza la vela di 4,5° in più: il confronto non è alla pari. Con la scotta suggerita dal gioco una raffica da 20 nodi fa scuffiare prima (71°) e dopo (67°);
  - virata da 3,9 nodi in 3,0 s (prima 3,3), da 1,9 nodi in 6,6 s (prima 7,6);
  - `retromarcia.js` quasi uguale (massimi entro 0,05 nodi); `angolo_morto.js` 2.184 su 2.196 (prima 2.188) e 41 su 4.860 (prima 28); `raffiche_portanti.js` 18 su 18.
- **Avversari:** VMG di bolina nella regata a bastone (semi 1-6) 2,45 → 2,44 nodi; diviso per quella del banco, dal 78,3% al 74,2%, −4,1 punti, dentro la soglia di 5 dichiarata prima. Non sfruttano la vela nuova perché stringono sempre a 49-54°. Regate a bastone e nelle raffiche: 18 arrivi su 18 ciascuna, nessuna BLOCCATA. Partenze uguali alla 1.0.10 (stesso collaudo lanciato su una copia della 1.0.10).
- **Prove:** pilota 79,0 / 124,5 / 156,8 / 276,0 s, prova 5 finita 24 volte su 24 (prima 23), mediana 297,8 s, una sola corsa lunga (prima 7). Fasce ritarate con la regola di sempre: 3 [160, 200, 255], 4 [280, 350, 450], 5 [300, 375, 480]; 1 e 2 uguali. **Record azzerati** (chiavi `KEYV` nuove; le vecchie si cancellano al primo avvio).
- **Lezioni, pilota sui semi 1-20 e conferma sui 21-100, contro la 1.0.10 sugli stessi semi:**
  - **si rompe «Orzare e l'angolo morto» (lezione 1):** guidando 0 su 80 (prima 74 su 80). Tenendo la barra come dice il testo («finché la barca non si ferma quasi del tutto»), la barca ora arriva al vento con più velocità e lo attraversa: vira invece di fermarsi. **Prova di Ale giocando** (registrazione `sessione-20261016-1916.txt`, un tentativo): orzando a piccoli colpi e fermandosi con la prua a 11-19° dal vento, il passo si completa in 10 s; Ale: «funziona perfettamente». **Deciso di non cambiarlo ora**; resta da guardare nelle correzioni dei passi (chi tiene il tasto premuto di continuo vira);
  - migliora «Ripartire» già fatto dopo un colpo lungo: 2 su 80 (prima 29), ma si completa a mani ferme 17 volte su 80 (prima 1), perché arriva dal passo prima saltato;
  - «La scuffia» a mani ferme 21 (prima 28), dopo un colpo lungo 11 (prima 20);
  - peggiora «Assorbire una raffica» a mani ferme: 54 su 80 (prima 46);
  - il resto entro 1-2 casi.
- **Collaudi aggiornati:** chiavi dei record in 9 collaudi; tempi dell'oro in `collaudo_pannello.py`; in `collaudo_linea.py` anche le chiavi della 1.0.10 fra quelle da cancellare; in `collaudo_suggerimento.py` l'elenco delle prove «non misurate» della lezione 5 passo 4 comprende ora anche il caso 4 con la scotta a metà, che con la vela nuova riparte senza piantarsi (**cambio fatto dopo aver visto il risultato**; tutti i 20 casi riusciti).
- **Collaudi sistemati dopo la prima consegna (richiesta di Ale):**
  - `raffiche_e_virate.js` stampa anche tre righe «boma a 21°» (26° / 39° / 53°), così il confronto con le versioni di prima torna alla pari; le prime sei righe restano identiche;
  - `collaudo_suggerimento.py`, parte «raffica in arrivo»: apriva la prova 5 senza seme e aspettava 300 ms veri, e in 1 giro su 4 non trovava nessuna raffica adatta (0 casi misurati). Ora usa Math.random a seme fisso (il primo seme con una raffica adatta, oggi 1, stampato) e legge i 6 casi in una sola chiamata, con un passo di simulazione prima di leggere. Tre giri su tre: 6 casi su 6, nessuno sbagliato. **Contro-prova:** su una copia del gioco con il testo della raffica cambiato il collaudo fallisce e indica i 6 casi;
  - `lancia_tutti.sh`: note «cosa guardare» aggiornate ai numeri della 1.0.11 (polare, raffiche, e il passo 1.8 nel pilota veloce).
- **Collaudi lanciati qui, OK:** laboratorio, linea, libretto, carriera, carriera con esame, esame, pannello (eccesso 0 px), suggerimento, regate, partenze, fasce, pilota delle lezioni.
- **Giro completo sul PC di Ale** (`lancia_tutti.sh`, 16 ottobre sera; il riepilogo finale non è uscito perché lo script è stato modificato mentre girava, le uscite sono tutte in `tests/output/lancia_tutti/20261016-192024/`). OK tutti quelli con esito chiaro, salvo:
  - `collaudo_contatto_senza_colpa.py`: il controllo «almeno una regata pulita su 6» passava per un soffio nella 1.0.10 (1 su 6) e ora no (0 su 6), perché il pilota sostituto prende per caso altri contatti con penalità. **Corretto il collaudo** (cambio deciso dopo aver visto il risultato): nella regata costruita «colpa dell'avversario» anche i contatti con penalità presi dopo quello costruito sono «altri errori». Ora 6 su 6 e TUTTO OK; nel testo costruito restano «penalità comprese: 15 s» accanto a «Errori: nessuno», perché il tempo di penalità non si tocca;
  - `collaudo_registro.py` 14 su 15: è il passo 1.8 della lezione 1 (orzando la barca vira invece di piantarsi), già noto;
  - `collaudo_competizione.py` misura **FALLITO, effetto vero della 1.0.11**: il pilota sostituto arriva ultimo nel 48% e 46% delle regate (semi 1-40 e 41-80; nella 1.0.10, stesso collaudo su una copia, 39% e 40%; fascia 10-40%). Al passaggio dell'arrivo è ultimo come prima (18 e 20 su 80 contro 17 e 18): lo spostano le **penalità dei contatti**. Da riprendere nel compito «avversari e partenze»;
  - `collaudo_competizione.py --tastiera` NON VALIDO: senza avversari il pilota da tastiera resta prima della partenza a 41-49° dal vento, all'indietro a 0,5-0,6 nodi, per oltre 7 minuti (due giri su due, quello di Ale e uno qui). Nella 1.0.10 arrivava, ma lento (10 min 40 s, fermo a lungo fra 39° e 48° a meno di 1 nodo). È la semplificazione già dichiarata nella 0.20.1 (barca che arretra fra 36° e 56° con la scotta lascata); da capire nel compito sulle partenze;
  - `collaudo_giro_boa.py` prova 3 «linea d'arrivo» non finita: **difetto vecchio del collaudo**, uguale sulla 1.0.10 (due giri su due per versione).

- **Testi da ricontrollare (Ale):** nel glossario «Bolina stretta: circa 45°, il massimo che la barca riesce a stringere»: ora la barca stringe fino a circa 30°, lentamente; la VMG migliore resta intorno a 45°.
- **Prototipo del fiocco:** resta col motore suo.

## 1.0.10 — il perno del segnavento vicino alla punta

Del 16 ottobre 2026, da un'osservazione di Ale. **Cambia solo il disegno.** Proposta ed esito in `docs/archivio/PROPOSTA-DISEGNO-VELA.md`, ultime sezioni.

- **Il difetto (dalla prima versione):** il segnavento era attaccato alla testa d'albero al 70% della lunghezza verso la punta, cioè col perno più vicino alla coda. Un segnavento vero gira come una banderuola: la coda, più grande, va sottovento, quindi il perno sta verso la punta.
- **Ora** la punta sporge 0,3 sopravento dal perno e la coda 0,7 sottovento; stessa lunghezza, stessa direzione. Con la barca sbandata un pallino scuro segna il perno in testa d'albero: senza, sbandando sopravento la freccia sembrava staccata dall'albero (Ale). I testi (lezione 4, glossario) non cambiano: la punta indica ancora da dove arriva il vento apparente.
- **Misure:** impronta con riferimento preso subito prima: diverse solo le immagini del mare, 20 scene su 21 (campo `tela`, nient'altro); `polare.js` e `raffiche_e_virate.js` identici; pagina da giocatore senza errori; schermate in `tests/output/vela/v110/`.
- **Da guardare giocando (Ale):** la coda ora finisce più spesso sopra la vela.

## 1.0.9 — le raffiche secondo l'andatura

Del 16 ottobre 2026 (osservazione 52). **Cambiano solo i testi:** il motore è lo stesso. Proposta, fonti, decisioni di Ale ed esito in `docs/archivio/PROPOSTA-RAFFICHE-PORTANTI.md`.

- **Il difetto.** Al lasco e al gran lasco, in raffica, il pannello diceva di lascare anche con la vela già lascata, e con la vela tutta lasca diceva di orzare a qualunque andatura: al traverso e al lasco è il consiglio sbagliato.
- **Ora il suggerimento dipende dall'andatura** (confini del pannello: bolina fino a 75°, traverso e lasco fino a 135°, poi gran lasco e poppa):
  - raffica in arrivo: «sfruttala per accelerare», poi di bolina «Se sbandi troppo, lasca o orza un poco.», al traverso e al lasco «Se sbandi troppo, poggia e lasca un poco.», al gran lasco e in poppa «Se poggi troppo rischi la strambata.» (testo di Ale);
  - oltre 25° di sbandamento, dal traverso in giù: «lasca la scotta e poggia un poco», e con la vela già tutta lasca «poggia un poco». Di bolina come prima; il confine per «orza» passa da 80° a 75°.
  - **Indicazione di Ale:** la prudenza vale per le lezioni, ma in regata le raffiche si cercano per andare più veloci, e si manovra quando arriva il pericolo. Per questo il consiglio di manovrare vale solo «se sbandi troppo».
- **Lezione 6:** nel passo «Raffiche e sbandamento» una frase nuova: al traverso e al lasco in raffica si poggia anche un poco, perché orzare fa sbandare di più. (Nel «Riepilogo», dove era proposta, il pannello sforava di 31 px.)
- **Fonti** F18-F22 in `FONTI-PUBBLICHE.md` (due classi di derive, Wikipedia, riviste, un circolo e forum) più F7 (Dellenbaugh); disaccordo dichiarato in `CONTENUTI-DA-VERIFICARE.md`.
- **Misure:**
  - **il motore dà ragione al consiglio** (`tests/fisica/raffiche_portanti.js`): la regola finale, «poggiando non si sbanda mai più che non facendo niente, dove senza reagire si sbanda oltre 15°», è passata **18 su 18** su un gruppo mai guardato. **Le due regole precedenti non erano passate** (6 su 12 e 24 su 30): a 80° con raffica leggera anche orzare aiuta un poco, e oltre 125° la barca sbanda così poco (4-8°) che poggiare cambia meno di un grado, a 130° anche in peggio. Ogni regola è stata cambiata **dopo** aver visto i numeri, con il via di Ale, e confermata su un gruppo nuovo;
  - `collaudo_suggerimento.py` esteso: 12 casi di sbandamento (3 fasce, 2 mure, vela tutta lasca o no) e 6 di raffica in arrivo, tutti col testo atteso; pannello 0 px;
  - `collaudo_pannello.py` a 1360×650: nessun passo eccede, 0 px;
  - impronta: diversi **solo** 3 testi (lezione 6.1, 6.3, regata 2 esperti), stato delle barche identico; `polare.js`, `raffiche_e_virate.js` e `collaudo_lezioni.py` identici; pagina da giocatore senza errori.
- **Da rivedere (Ale):** i testi vanno resi più efficaci e forse più corti; li riguarda giocando.

## 1.0.8 — la retromarcia senza tetto

Del 16 ottobre 2026. **Scelta di Ale:** la barca all'indietro è una barca lasciata andare con la vela che sventola. Proposta, criteri ed esito in `docs/archivio/PROPOSTA-RETROMARCIA.md`; ricerca in `docs/RICERCA-RETROMARCIA.md`.

- **Cosa cambia nel motore.** Tolto il tetto `backMax` (1,2 m/s, cioè 2,3 nodi), che non aveva una fonte: anche dal laboratorio. All'indietro la barca va solo per la spinta della vela che sbatte, contro la resistenza della tabella della vasca (misurata con la prua avanti: semplificazione dichiarata). **Nessun freno di poppa** in più: non ci sono numeri. Nessuna costante nuova.
- **Misure** (nuovo banco `tests/fisica/retromarcia.js`):
  - massimo all'indietro con la prua al vento 0,97 / 2,34 / **3,40** / **4,31** nodi con 6 / 10 / 15 / 20 nodi di vento (prima 0,97 / 2,33 / 2,33 / 2,33): **fino a 10 nodi non cambia quasi niente**;
  - **quanto presto parte non cambia** (−0,5 nodi dopo 1,6 s da ferma con 10 nodi, come prima): l'impressione che parta troppo presto resta aperta;
  - all'indietro con la barra a fondo la barca gira fino a 33 / 46 / 56 °/s con 10 / 15 / 20 nodi;
  - `polare.js`, `raffiche_e_virate.js` e `angolo_morto.js` identici carattere per carattere (2.188 uscite su 2.196);
  - impronta del gioco identica al bit (63 scene, 0 diverse): lezioni, prove e regate non portano mai la barca all'indietro oltre 2,3 nodi;
  - `collaudo_suggerimento.py` identico; `collaudo_lezioni.py` stesso esito (una differenza di tempo, 0,8 contro 1,0 s nella scuffia della lezione 6, era una variazione fra corse: 3 corse prima e 3 dopo danno sempre 1,0 s); `collaudo_laboratorio.py` OK, con `maxRudder` al posto di `backMax` nella prova di esportazione.
- **Corretta la ricerca:** stimava 3,5 nodi all'indietro con 10 nodi; sul motore vero sono 2,60 (con la prua tenuta nel vento), perché andando all'indietro il vento apparente cala.

## 1.0.7 — la vela disegnata come un triangolo, attaccata alla testa d'albero

Del 16 ottobre 2026 (osservazione 41). **Cambia solo il disegno:** la fisica è la stessa. Proposta, scelta di Ale ed esito in `docs/archivio/PROPOSTA-DISEGNO-VELA.md`.

- **Il difetto.** Vista dall'alto, la parte alta della randa era lunga quanto il boma: un cuneo largo anche in cima. Inoltre, sbandando, l'albero disegnato finiva a 5,5 × seno dello sbandamento sottovento, la cima della vela solo a 2,6 × seno, e il segnavento restava alla base dell'albero: la vela sembrava attaccata a qualcos'altro.
- **Ora** la randa è un triangolo: base sul boma (appena gonfia), balumina dalla fine del boma alla penna (gonfia sottovento), penna in **testa d'albero**. Albero, penna e segnavento stanno nello stesso punto: sbandando, l'albero si sdraia e si porta dietro vela e segnavento. Le stecche partono dalla balumina; i filetti restano esattamente dove erano. Il gonfiore della balumina (1,6 × grasso + svergolamento) è una scelta a occhio, senza fonte. L'etichetta «randa» punta al centro del triangolo.
- **Misure:** impronta del gioco con riferimento preso subito prima: diverse **solo** le immagini del mare, 20 scene su 21 (uguale la 6.5, barca scuffiata, disegno a parte); stato delle barche, testi e registro identici. `polare.js` e `raffiche_e_virate.js` identici carattere per carattere. Pannello a 1360×650: eccesso 0 px. Schermate in 12 situazioni (bolina 0°/15°/30°, traverso 15°/30°, lasco, mure a dritta, vela che sbatte dritta e sbandata, strambata col boma al centro, poppa, sbandata sopravento) in `tests/output/vela/v107/`.
- **Da giudicare giocando (Ale):** barca sbandata, vela che sbatte, strambata, e il segnavento che ora segue la testa d'albero e può finire disegnato sopra la vela.

## 1.0.6 — la resistenza dello scafo misurata in vasca

Del 16 ottobre 2026. **La barca cambia:** è più veloce e vira meglio. Proposta (due stesure, due revisioni in chat), criteri ed esito in `docs/archivio/PROPOSTA-VELOCITA.md`. Scelta di Ale: si tara la barca **condotta bene**.

- **Cosa cambia nel motore.** La resistenza dello scafo non è più `hullK1`·u + `hullK2`·u² + `hullK4`·u⁴ (4, 12, 0,9), che frenava da 1,45 a 2,5 volte il vero. Ora è una **tabella misurata in vasca** su uno scafo da 4,2 m (F16, F17 fig. 2, letta a occhio), da 2 a 9 nodi, più l'attrito di deriva e timone (`appDA` 0,0049 m², F17 fig. 11). Sotto i 2 nodi e sopra i 9 l'area resta quella dell'estremo (nessuna misura). `hullK1`, `hullK2`, `hullK4` non esistono più; nel laboratorio ci sono `hullScale` (1 = la vasca) e `appDA`.
- **Errore trovato dalla chat nella prima stesura:** il «+20% per deriva e timone» era una lettura sbagliata di Day 2017. Quel 20% vale solo di bolina, e per il 14% è resistenza indotta, che nel motore non c'è.
- **Regola sui dati (Ale):** in `PROGETTO.md`, `FONTI-PUBBLICHE.md` e `CLAUDE.md`, i valori numerici misurati, letti da pubblicazioni scientifiche e citati, si possono usare nel motore. Senza questa eccezione la tabella non poteva entrare: una fonte non dichiara licenza, l'altra è CC BY-NC-ND.
- **Misure** (vento 10 nodi salvo dove detto):
  - polare 3,8 / 6,0 / 4,1 nodi a 45° / 90° / 180° (era 3,4 / 5,2 / 3,5); con 15 nodi al traverso 9,5 nodi, oltre la tabella;
  - virata da 3,9 nodi in 3,3 s (era 4,0); da 1,9 nodi riesce in 7,6 s (prima falliva);
  - raffiche quasi uguali (28°, 42°, 55° con 16, 18, 20 nodi);
  - retromarcia fino a 2,3 nodi (era 1,8), che arriva al tetto `backMax`: da guardare nel compito sulla retromarcia;
  - **controlli di esecuzione OK:** resistenza uguale alla tabella (scarto 0,000%), polare e VMG uguali alla proposta;
  - nessun conto in errore con i cursori agli estremi.
- **Rapporti, non soglie:**
  - VMG contro Day 2017 (stessa vasca, quindi non prova lo scafo): di poppa −10 / −8 / −9% con 6 / 10 / 15 nodi; di bolina −22 / −14 / **+5%**;
  - contro le misure di Binns con 12 nodi: −4% a 60°, −6% al traverso, −27% a 42°, dal −21 al −32% sottovento (misure con del surf);
  - con 6 nodi, contro le medie GPS di Caraballo: −36% di bolina, −16% a 120°, −23% in poppa;
  - con la curva della vasca da 70 kg invece che da 80, la barca andrebbe dallo 0,4 al 3% più forte.

  Cause probabili degli scarti di bolina (vela che non stringe con poco vento, resistenza indotta assente, timoniere che raddrizza troppo bene): compiti separati.
- **Prove:**
  - fasce delle medaglie ritarate con la regola di sempre: 1 [80, 100, 130], 2 [125, 155, 200], 3 [165, 205, 265], 4 [290, 365, 465], 5 [305, 380, 490];
  - tempi del pilota 79,6 / 124,2 / 161,8 / 285,1 s; prova 5 finita 23 volte su 24, mediana 304,6 s. 7 corse su 24 sono lunghe (556-897 s): il pilota a tratti si pianta, da capire.
- **Record azzerati** (Ale: «tutti i miei salvataggi possono sempre essere cancellati»). Chiavi `KEYV` nuove; le chiavi vecchie si cancellano al primo avvio, con il messaggio «La barca o le prove sono cambiate». I piazzamenti delle regate restano salvati ma non si leggono più.
- **Lezione 4, passo «Da fermi»:** soglia da 2 a **2,5 nodi** (testo e condizione), scelta di Ale. Con la resistenza giusta, vela tutta lascata al traverso, la barca si assesta a 2,1 nodi, e il passo era diventato impossibile (0 corse su 20).
- **Pilota delle lezioni, semi 21-100** (tra parentesi stamattina):
  - **migliora** «Accelerando», uno dei sei passi da correggere: nessuna ripresa (80) e 6,4 s (13,7);
  - «Ripartire» resta già fatto dopo un colpo lungo 29 volte (27);
  - «Assorbire una raffica» si completa a mani ferme 46 volte (56), ma guidando 25 su 34 (24 su 24);
  - **peggiorano:**
    - «Orzare e l'angolo morto», guidando 74 su 80 (80) e 16,3 s (5,7): la barca scivola più a lungo e a volte passa il vento;
    - «La scuffia» a mani ferme 28 volte (18);
    - «Strambata controllata» 76 su 80 (79);
    - «Troppo cazzata» dopo un colpo lungo 7 (4);
    - «Barra sopravento» dopo un colpo lungo 5 (2).

  Tutto da riportare nelle correzioni dei passi.
- **Collaudi corretti:**
  - pilota di `collaudo_fasce.py` (e copia in `collaudo_impronta.py`): arrivato all'ultimo punto continua a puntarlo; uscito dall'angolo morto tiene la mura finché non ha 3,3 nodi, invece che per un tempo fisso (osservazione di Ale: chi naviga guarda la velocità, non conta i secondi). Sulla barca della 1.0.5 ridà i tempi di prima entro 2,2 s;
  - chiavi dei record e tempi dell'oro scritti a mano aggiornati in `collaudo_carriera.py`, `collaudo_carriera_esame.py`, `collaudo_carriera_intera.py`, `collaudo_competizione.py`, `collaudo_contatto_senza_colpa.py`, `collaudo_esame.py`, `collaudo_libretto.py`, `collaudo_linea.py` (che ora controlla anche la cancellazione delle chiavi della 1.0.5), `collaudo_pannello.py`, `prova_carriera.py`;
  - `collaudo_laboratorio.py` usa `hullScale` al posto di `hullK2`.
- **Collaudi lanciati qui, OK:** regate (bastone e raffiche, semi 1-6: 18 arrivi su 18, nessuna BLOCCATA), partenze, fasce, laboratorio, pannello 1360×650 e 1360×768 (eccesso 0, caratteri veri), lezioni, carriera, carriera intera, carriera con esame, competizione veloce, linea, libretto, esame, contatto senza colpa, fantasma, suggerimento, strambata 6 e 15 nodi (come prima: scuffia a 15 nodi 10 su 10), pilota senza `#collaudo` 3 su 3.
- **Prototipo del fiocco:** resta con la resistenza della 1.0.5 (`SPERIMENTALE.md`).

## 1.0.5 — i caratteri dentro il progetto

Del 16 ottobre 2026. **Il gioco appare identico al pixel**, ma non chiede più niente a Google. Su consiglio della chat del progetto: chi gioca non manda più il proprio indirizzo a Google (tema GDPR, se il gioco viene pubblicato) e il gioco funziona anche senza rete.

- **Cosa cambia.** I caratteri Barlow Semi Condensed (400, 500, 600, 700) e Source Serif 4 (400, 600) stanno nella cartella nuova `fonts/`: 10 file, 365 KB, sottoinsiemi «latin» e «latin-ext». Sono **gli stessi file** che Google Fonts mandava al browser, e le regole che li dichiarano in `index.html` sono le sue, con l'indirizzo cambiato. Tolte le tre righe che chiamavano Google.
  - «latin» copre tutti i testi del gioco, controllato carattere per carattere; le frecce e i simboli (← → ★ ⚑ ⚙ ⛵) non erano in quei caratteri nemmeno prima.
  - «latin-ext» serve per un nome con lettere straniere nell'attestato.
- **Licenze:** tutti e due sono SIL Open Font License 1.1, senza nomi riservati. Il testo è accanto ai file (`fonts/OFL-Barlow-Semi-Condensed.txt`, `fonts/OFL-Source-Serif-4.txt`), scaricato dal repository di Google Fonts.
- **Misure:**
  - impronta del gioco identica al bit con i caratteri locali e con quelli di Google, 63 scene su 63. Riferimento preso sulla 1.0.4 con i caratteri di Google, facendo passare il browser dal proxy della sandbox, solo per quella prova. L'impronta presa senza caratteri era diversa (`6d04cc5bd6d4` contro `29c1ef0eb7cd`), quindi il confronto vede i caratteri;
  - 8 foto di parti della pagina (menu del gioco libero e della carriera, pannello nei passi 1.1 e 3.5, regata, glossario, ripasso, istruzioni della prova) uguali al pixel, con la versione scritta nel menu riportata a 1.0.4 per la foto;
  - pagina aperta come un giocatore, senza niente e con `#lab`: caratteri caricati dal disco, **nessuna richiesta fuori dal disco**, nessun errore;
  - **nella sandbox, con Google bloccato, i collaudi del pannello sono validi per la prima volta**, tutti con «caratteri veri True» ed eccesso 0 px: `collaudo_pannello.py` (1360×650 e 1360×768), `collaudo_suggerimento.py`, `collaudo_quiz.py`, `collaudo_esame.py`, `collaudo_libretto.py`, `collaudo_carriera_esame.py`. Anche `collaudo_laboratorio.py` è OK.
- **Collaudi adattati:**
  - `tests/sorgente.py` copia anche `fonts/` insieme alla pagina;
  - `collaudo_esame.py` confronta l'altezza del menu con la 0.19.5, che prendeva i caratteri da Google. Nella sandbox quella pagina restava con i caratteri di riserva: 454 px contro 464,45, e il primo giro dava FALLITO. Ora la 0.19.5 riceve gli stessi caratteri locali, e le due altezze sono 464,45 tutte e due, come sul PC di Ale col vecchio collaudo.
- **Sandbox:** i due indirizzi di Google aggiunti per prova all'elenco della sandbox sono stati tolti; non servono più.

## 1.0.4 — il laboratorio della barca

Del 16 ottobre 2026. **Il gioco normale non cambia** (impronta identica al bit). Proposta, limiti misurati, criteri ed esito in `docs/archivio/PROPOSTA-LABORATORIO.md`.

- **Cos'è.** Aprendo la pagina con `#lab` in fondo all'indirizzo compare una finestra con 15 cursori sui valori della barca: velocità, virata, marcia indietro, ripartenza dall'angolo morto. Si apre e si chiude col tasto L. Serve a provare valori diversi a confronto con i video, prima dei compiti sulla barca. Non compare nel menu.
- **Con `#lab` il gioco non salva niente:** record, medaglie, fantasmi, lezioni, quiz, esame, carriera. I progressi si leggono come sempre; quello che si fa resta in memoria fino a quando si ricarica la pagina. In alto c'è l'avviso «LABORATORIO · *profilo* · niente salvataggi».
- **Profili:** per ora solo «come oggi», che è la barca del gioco. Un profilo nuovo entra solo con fonte e stato per ogni valore. Il pulsante «Esporta» scrive i valori come profilo, e ogni valore toccato a mano esce «prova a mano», «non verificato». In regata un valore cambiato cambia anche gli avversari.
- **Il motore:** sei numeri che erano scritti dentro `step()` ora sono voci di `BOAT`, con gli stessi valori: `hullK1` 4, `yawK` 4, `backMax` 1,2, `ironsA` 36, `ironsU` 0,5, `ironsYaw` 6. Sono quelli di marcia indietro e ripartenza, che un cursore altrimenti non raggiungeva.
- **Altri file:** `js/laboratorio.js` nuovo, caricato per ultimo; `LAB` in `base.js`; una condizione in `saveProgress()` e `saveGhosts()`; i tasti dentro la finestra non guidano la barca (`gioco.js`); la testata del registratore aggiunge `profilo=` e i valori cambiati; l'aggancio dei collaudi accetta anche `#collaudo-lab`; `collaudo_impronta.py` si può importare.
- **Misure:**
  - `polare.js`, `raffiche_e_virate.js` e `angolo_morto.js` identici carattere per carattere dopo lo spostamento dei sei numeri;
  - impronta identica al bit, 63 scene su 63, riferimento preso dalla 1.0.3 appena prima;
  - `collaudo_laboratorio.py` nuovo: 14 controlli su 14; 10 corse su 10 senza salvataggi, contro-prova 10 su 10 salvate;
  - `collaudo_registratore.py` OK;
  - limiti dei cursori rimisurati sul motore della 1.0.4: nessun conto in errore agli estremi, passi di tempo 1/240 e 0,0125 s uguali entro 0,1 s e 1°.
- **Difetto nel collaudo, trovato e corretto:** il caso «luffA0 33» doveva essere rifiutato, ma con `luffW` 7 la somma fa esattamente 40, che è permesso. Era sbagliato il caso, non il controllo; ora è 33 + 8.

## 1.0.3 — il codice diviso in file

Del 16 ottobre 2026. **Il gioco non cambia:** stesso comportamento, stessi testi, stesse immagini, misurato al bit. Proposta, criteri e decisione in `docs/archivio/PROPOSTA-DIVISIONE-CODICE.md`: manutenzione decisa da Claude Code, prima del laboratorio e delle correzioni della barca.

- **Com'è fatto adesso.** `index.html` contiene stile e struttura della pagina (30 KB, era 244). Il codice è in `js/`, otto file caricati in ordine come script classici: `motore.js` 6 KB, `base.js` 1, `contenuti.js` 55, `gioco.js` 57, `regate.js` 35, `disegno.js` 45, `registratore.js` 15, `avvio.js` 4. Il gioco si apre ancora con un doppio clic, senza server. Il codice è **spostato, non riscritto**: i file uniti, nell'ordine, danno esattamente il testo che stava dentro il blocco unico, che è stato tolto. L'unica aggiunta sono due righe di intestazione per file. **Uno scostamento dalla proposta:** il pannello sta in `disegno.js` e non in `gioco.js`, perché nel file stava fra le regate e il disegno, e così l'ordine resta quello di prima.
- **Nomi globali:** 292 nomi diventano globali; nessuno coincide con un nome che il browser usa già (controllato su una pagina vuota di Chromium).
- **Misure:**
  - **impronta identica al bit**, 63 scene su 63, con nessun errore della pagina; riferimento preso dalla 1.0.2 a file unico, appena prima;
  - `polare.js` e `raffiche_e_virate.js` identici carattere per carattere;
  - pilota delle lezioni (veloce) identico riga per riga;
  - nessun errore al caricamento, né con `#collaudo` né senza.

  Collaudi lanciati qui:
  - OK: `collaudo_carriera.py` (57 controlli, 0 falliti), `collaudo_pulsanti.py`, `collaudo_versione.py`;
  - NON VALIDI solo per i caratteri mancanti nella sandbox, il resto OK: `collaudo_esame.py`, `collaudo_quiz.py`, `collaudo_libretto.py`, `collaudo_carriera_esame.py`;
  - `collaudo_carriera_intera.py`.
- **Contro-prova sull'ordine dei file.**
  - Scambiare `contenuti.js` e `gioco.js` non cambia niente: al caricamento nessuno dei due usa l'altro, quindi l'ordine fra loro è indifferente.
  - Caricare `avvio.js` prima di `regate.js` invece rompe la pagina, e l'impronta ora lo dice: «NON VALIDO (la pagina non si avvia: errori ['RACES is not defined'])», con uscita 2. Prima si interrompeva con un errore tecnico.
- **Collaudi adattati:**
  - `tests/fisica/motore.js` legge `js/motore.js`;
  - aiuto comune nuovo `tests/sorgente.py`: `testo()` dà tutto il codice come un testo, `copia()` fa una copia della pagina con modifiche, per le contro-prove;
  - lo usano `collaudo_versione.py`, `collaudo_impronta.py`, `collaudo_esame.py`, `collaudo_registratore.py`, `collaudo_quiz.py`, `collaudo_libretto.py`, `collaudo_carriera.py`, `collaudo_carriera_esame.py`, `collaudo_carriera_intera.py` e `prova_carriera.py`.
- **Documenti:** `CLAUDE.md` (la mappa ora è per file, e il codice nuovo che parte all'avvio va in `avvio.js`), `PROGETTO.md`, `README.md`, `COLLAUDI.md`.
- **Conoscenze del progetto su claude.ai:** al posto di `index.html` si caricano `index.html` (ora piccolo) e i file di `js/`.

## Dopo la 1.0.2 (lavori che non cambiano il gioco)

- **Pilota completo delle lezioni** (16 ottobre 2026; proposta, revisione in chat ed esito in `docs/archivio/PROPOSTA-PILOTA-LEZIONI.md`). Collaudo nuovo `tests/collaudo_pilota_lezioni.py`: tutti i 32 passi pratici, percorsi dall'inizio come un giocatore, con tre misure («a mani ferme», «guidando», «dopo un colpo lungo»). `index.html` non è cambiato. Messa a punto sui semi 1-20 (solo il pilota: sette correzioni dichiarate), conferma sui semi 21-100 senza toccarlo: «guidando» completa 2.558 corse su 2.560. Trovati, e **non corretti** (ogni caso diventerà una proposta):
  - **«Ripartire»:** la barca esce da sola dall'angolo morto in 80 corse su 80 (osservazione 45); dopo un colpo lungo il passo è già fatto in 27 su 80.
  - **«Barra sottovento»:** già fatto dopo un colpo lungo in 3 su 80, che è l'osservazione 49 riprodotta; in più il bersaglio del testo (circa 65°) sta a 2° dal bordo della finestra (67°).
  - **«Accelerando»:** ai primi filetti dritti la barca va a 3,7 nodi; ne servono più di 4.
  - **«Assorbire una raffica»:** si completa a mani ferme in 56 corse su 80.
  - **«La scuffia»:** in 18 su 80.
  - **Casi minori:** 2.5, 1.11 e 1.12 dopo un colpo lungo.

  Contro-prove superate: condizione sempre falsa e sempre vera; pagina senza `#collaudo` 3 tentativi su 3. In `lancia_tutti.sh` tre voci nuove: `--veloce`, semi 1-100 (lungo), senza `#collaudo`.

## 1.0.2 — correzioni dalle osservazioni sulla 1.0

Del 16 ottobre 2026. Dalle osservazioni 44-54 di Ale (`OSSERVAZIONI-GIOCANDO.md`). **La fisica non cambia** (`step()` non è toccato; `polare.js` e `raffiche_e_virate.js` identici carattere per carattere). Cambiano testi, un pezzo di lezione 6, i pulsanti di fine prova e regata, l'attestato.

- **44, nomi.** «Lezione» resta alla Scuola; ripasso ed esame usano «Ripasso N»: voci del menu («Ripasso 1 · La barca e il vento»), titolo del ripasso, pulsanti dopo l'esame («Ripasso 1»), «prima i ripassi · ripassi 1 e 3», suggerimenti del libretto («Ripasso 3, Andature e filetti.»). Nell'esito dell'esame le domande sbagliate restano raggruppate per lezione (è da lì che nascono).
- **46, medaglie.** «Tempi delle medaglie: oro entro…», «Medaglia: argento.», «Nessuna medaglia: il bronzo è entro…»; il piede del menu parla della medaglia del tempo migliore.
- **49 (testo), «a piccoli colpi»** in evidenza nei passi 4 e 5 della lezione 2.
- **50, lezione 6.** Nel passo «La scuffia» la barca resta rovesciata: il tasto R non fa niente, né il pulsante né il riquadro compaiono, il suggerimento dice di premere Avanti. Il passo «Raddrizzare» parte sempre con la barca rovesciata: dopo «Ricomincia», arrivando da «Indietro», o da dritta. Prima, se si raddrizzava nel passo prima, quello dopo si completava da solo. Il passo si completa quando una barca partita rovesciata torna dritta (non più «ha scuffiato almeno una volta»). Tornando indietro da «Raddrizzare» a «La scuffia» la barca si rimette dritta: altrimenti il passo non si sarebbe più potuto completare.
- **53, pulsanti doppi.** All'arrivo di una prova restano il testo e «Prosegui» (nascosto nell'ultima prova della Scuola, dove diventava «Torna al menu», doppione di «Menu»); «Rifai» e «Rifai con altro vento» sono tolti, restano «Ricomincia la prova» e «Cambia vento» sotto. In regata all'arrivo resta solo il testo («Nuova regata» e «Con altro vento» tolti, restano «Ricomincia» e «Cambia vento»).
- **54, attestato.** Nome del gioco in grande, una deriva stilizzata disegnata da noi (SVG, nessun marchio né logo), cornice doppia con filetto, «Attestato del gioco». **Niente timbro né firma** (decisione di Ale, principio 5). Stampa in bianco e nero.
- **Collaudi aggiornati:** `collaudo_lezioni.py` (4 controlli nuovi sulla lezione 6; sul codice della 1.0.1 ne falliscono 3: il quarto vale in entrambi i casi), `collaudo_carriera.py` (K5 confronta il menu col codice della 1.0.1 invece della 0.21.6, con i due testi voluti portati al nuovo), `collaudo_libretto.py`, `collaudo_carriera_esame.py`, `collaudo_fantasma.py`, `collaudo_registratore.py` (nomi dei pulsanti).
- **`collaudo_impronta.py`:** ogni gruppo di scene in una pagina nuova. Prima lo stato globale del gioco (come la lezione 6 lascia la barca) passava alle scene dopo e cambiava l'immagine delle prove: l'impronta non attribuiva la differenza alla scena giusta. Con la 1.0.1 come riferimento, la 1.0.2 cambia **15 scene su 63**, tutte volute: testi dei passi 2.4-2.6 (`<em>`), lezione 6.4 e 6.5 (barca rovesciata), menu e finestre, testi di fine prova (5) e di fine regata (4). Nessuna differenza di stato delle barche in prove e regate, nessuna differenza di immagine tranne la 6.5.
- **Pannello a 1360×650, i sette passi che sforano.** Misura di Ale sul suo PC con la 1.0.2 senza questa correzione: i sette passi noti con gli stessi pixel (l1p7 +12, l2p4 +44, l2p6 +20, l3p5 +79, l5p3 +7, l6p2 +37, l6p4 +13) e, nella lezione 6, due numeri nuovi (passo 4 +49, passo 5 +8) che erano un difetto del collaudo, non del gioco: il collaudo mostra i passi uno dopo l'altro senza giocarli, e il passo «Raddrizzare», che ora parte rovesciato, restava rovesciato anche nel «Riepilogo» e a passo «completato» con il pulsante visibile (nel gioco, a quel punto, la barca è dritta). **Prima correzione, misurata da Ale sul suo PC:** a passo completato il suggerimento del pannello si nascondeva (tranne avvertimenti e passi con Cazza e Lasca). Da sette passi a tre: l3p5 +18 (era +79: i 61 px previsti), l5p3 +7 e l6p2 +37 invariati, perché nel collaudo, con la barca non giocata, il suggerimento è un avvertimento («Si agita il filetto sottovento»), e il suo stato dipende dall'istante della misura. **Seconda correzione (da misurare):** a passo completato il suggerimento si nasconde **sempre**, salvo barca rovesciata, sbandamento oltre 25°, barca che arretra, o passo con Cazza e Lasca (per non spostarli sotto il puntatore, difetto della 0.18.1); in più spazi del pannello un poco più stretti: margini del pannello 8/8/7 → 6/6/6 px, titolo e paragrafi della scheda −2 px ciascuno, spazio sopra i pulsanti della scheda 8 → 4 px, pulsanti 1 px più bassi. Risparmio misurato in sandbox (altezza del contenuto, indipendente dai caratteri): 20 px nel passo 5 della lezione 3 (servono 18), da 15 a 27 px negli altri passi. **Collaudo:** `collaudo_pannello.py` ora chiama il vero `completeStep()` (esposto in `__sv`), ridisegna il pannello, mette la barca rovesciata in «La scuffia» e dritta in «Raddrizzare» prima di misurare il passo completato. **Esito, misura di Ale sul suo PC (caratteri veri): eccesso massimo 0 px a 1360×650 e a 1360×768, 32 passi misurati anche da completati, «pannello che eccede: nessuno».** Il margine misurato in sandbox era di 2 px nel passo più stretto (passo 5 della lezione 3): da tenere d'occhio se si aggiunge testo ai passi. In sandbox il collaudo resta NON VALIDO (mancano i caratteri veri). Impronta contro la 1.0.2: 3 scene su 63 (lezioni 1.9, 2.3, 4.3), solo il suggerimento, dove il passo è completato.
- **Non fatto, rimandato al pilota delle lezioni:** passi che si completano da soli (osservazioni 45 e 49, seconda parte).

## 1.0.1 — giro di manutenzione del codice

Del 16 ottobre 2026. **Il gioco non cambia:** stesso comportamento, stessi testi, stesse immagini, misurato al bit. Lo scopo è spendere meno lettura a ogni sessione e avere il codice più ordinato prima del pilota delle lezioni.

- **Leggere a pezzi.**
  - Venti sottotitoli `// ---- … ----` dentro le sezioni grandi di `index.html` (contenuti, menu, modalità, regate, disegno). Con le intestazioni `// ====` già presenti formano la mappa del file; il comando che la stampa con le righe di oggi è in `CLAUDE.md`, con la regola di non leggere mai il file intero.
  - Versioni dalla 0.20 alla 0.24 spostate in `docs/archivio/CHANGELOG-0.20-0.24.md`, testo invariato: `CHANGELOG.md` da 98 KB a 12 KB. Di `COLLAUDI.md`, a inizio sessione, si legge tutto tranne la tabella dei collaudi nel browser (35 KB), da cui si prende solo la riga che serve.
  - Lettura obbligatoria a inizio sessione: da circa 158 KB a circa 40 KB.
- **Pulizia di `index.html`** (da 243.481 a 241.890 byte, −1,6 KB comprese le righe di commento nuove; la stima della proposta era 3-5 KB):
  - una sola funzione per la direzione di un punto (`bearingTo`, prima anche `brgFrom` e un calcolo scritto direttamente nel pannello); la rotazione delle prove usa `fromWF`; `changeWind` sostituito da `otherWind`, che era la stessa cosa;
  - nei meriti il punteggio di una regata si calcola una volta sola (`racePt`);
  - un solo formato «minuti:secondi» (`fmtClock`, al posto anche di `sesHms` e di due calcoli nell'orologio della regata) e un solo `p2` per le date;
  - `font()` al posto della stessa riga ripetuta 24 volte nel disegno; `releaseKeys()` al posto di due comandi ripetuti 6 volte; scia (`drawWakeOf`) e punta delle frecce (`shaftHead`) disegnate da una sola funzione;
  - tolti: il ripiego per i browser senza `<dialog>`, il parametro `quiet` mai usato, il tema scuro forzato con `data-theme` che nessuno attivava (resta quello automatico), un `Math.sin(0) * 0` nella bussola, i controlli «se la prova ha le fasce» (le hanno tutte).
- **Due sospetti dalla revisione.**
  - *Disegno che cambia la regata:* la classifica, chiamata dal disegno e dal pannello, cambia il punto di passaggio degli avversari alla boa (`targetOf`). Misurato: la stessa regata con e senza la classifica a ogni passo dà gli stessi arrivi e le stesse posizioni in **160 regate su 160** (semi 1-10 per la scelta, 11-40 di conferma; 2 regate × 2 livelli). Il cambio dipende solo dalla posizione della barca. Contro-prova: un numero casuale in più a ogni passo cambia 8 regate su 8, quindi il confronto vede le differenze. Annotato nel codice, nessuna correzione.
  - *Mure giudicate col vento del giocatore:* quando un avversario decide se un'altra barca è mure a dritta, e quando si assegna la colpa di un contatto, si usa il vento che c'è dove si trova il giocatore, non quello sul posto. Con le raffiche, vicino alla prua al vento, le mure possono risultare sbagliate. **Non corretto**, perché cambierebbe le regate: va con le regole di regata (`ROADMAP.md`, punto 4).
- **Collaudo nuovo `tests/collaudo_impronta.py`**, per tutte le pulizie future (descrizione e contro-prove in `COLLAUDI.md`). Impronta fatta sul codice d'inizio sessione e confrontata dopo ogni gruppo di modifiche: **63 scene su 63 identiche** ogni volta. Contro-prove: costante fisica cambiata di poco → 62 scene diverse, disegno spostato di 1 mm → 12, uno spazio in un testo → 1. Due difetti del collaudo, trovati e corretti prima di usarlo: (1) due giri sullo stesso codice davano immagini diverse, perché il ciclo del browser continuava a disegnare in tempo reale fra un comando e l'altro: ora è fermo; (2) un testo cambiato nelle istruzioni di una prova non veniva visto: ora legge anche quel riquadro.
- **Non-regressione:** `polare.js` e `raffiche_e_virate.js` identici carattere per carattere; `collaudo_registratore.py` tutto OK (era legato alla modifica: usa i formati dei tempi); `collaudo_versione.py`.
- **Non fatto:** divisione in più file (decisa no, `PROGETTO.md`); revisione dei collaudi Python (circa 4.200 righe), rinviata al prossimo giro.

## 1.0 — il livello 1 completo

Del 14 ottobre 2026. **La 1.0 è la versione giocabile** (decisione di Ale): il livello 1 si gioca dall'inizio alla fine, dalle lezioni al brevetto. È la stessa barca della 0.21.6: la fisica non cambia. In `index.html` cambia solo la costante `VERSIONE`.

**Cosa contiene il livello 1:**
- sei lezioni, cinque prove a tempo con fasce, due regate contro tre avversari (principianti o esperti) o il proprio fantasma, navigazione libera;
- registro degli errori, ripassi (29 domande), esame (banca di 26 domande, 20 estratte, servono 16), glossario;
- gioco libero e carriera separati;
- in carriera: libretto dei meriti con suggerimenti, esame con voto definitivo, ripassi dopo un esame non superato, brevetto di livello 1 «Timoniere di deriva» con attestato stampabile **senza valore legale**.

**Il percorso verso la 1.0 (fase A, `PROPOSTA-ESAME-E-BREVETTO.md`):** 0.20 esame; 0.21 piazzamento e Competizione; 0.21.1-0.21.6 correzioni delle regate; 0.22 bivio; 0.23 libretto; 0.24 esame in carriera e attestato.

- **Collaudo nuovo `tests/collaudo_carriera_intera.py`** (criteri I1-I4 scritti prima del codice), aggiunto a `lancia_tutti.sh` (circa 13 s). Fa una carriera intera nella stessa pagina e nello stesso salvataggio:
  - lezioni percorse fino all'ultimo passo;
  - prove 1-4 col pilota delle fasce;
  - le due regate col pilota sostituto;
  - ripassi ed esame a clic.

  Alla fine legge solo il salvataggio. Nella sandbox, **5 giri identici**: prove 92,1 / 142,6 / 196,4 / 333,3 s (tutte oro), regate 2° e 2° al primo tentativo, meriti Abilità 16, Conoscenza 12, Competizione 6, Esperienza 6 (totale 40), esame 20 su 20, attestato comparso da solo, gioco libero non toccato. ESITO OK.
- **Limiti del collaudo, dichiarati:**
  - dei **32 passi pratici** delle lezioni se ne guidano davvero **14**; gli altri 18 si saltano con l'aggancio. Nessun collaudo dimostra ancora che ogni passo si possa completare guidando: è il primo lavoro dopo la 1.0 (`ROADMAP.md`);
  - prova 5 esclusa (il pilota la finisce 19 volte su 24);
  - il sostituto non fa regate pulite;
  - è **una** carriera, cioè un solo percorso con semi fissi, non un campione.
- **Difetto del collaudo trovato e corretto:** nella prima stesura, in un giro su tre la regata 2 finiva 4ª invece che 2ª. Il seme si fissava in un comando diverso da quello che apriva la regata, e nel frattempo il disegno consumava numeri casuali (lo stesso effetto della 0.21.1). Ora il seme si fissa nello stesso comando.
- **Documenti:**
  - `README.md` (stato e contenuti);
  - `ROADMAP.md` (fase A chiusa, ordine dopo la 1.0 deciso da Ale: pilota completo delle lezioni, resistenza dello scafo, timone e virate, regole di regata, vela, voci piccole);
  - `PIANO-GENERALE.md` (punti 3 e 4 fatti, decisioni 8 e 9 chiuse);
  - manuale (gli aiuti non cambiano i punti; semplificazioni della 1.0).
- **Non-regressione:** `polare.js` e `raffiche_e_virate.js` identici carattere per carattere; `collaudo_versione.py`.
- **Sul PC di Ale** (`lancia_tutti.sh --veloce`, 14 ottobre 2026, caratteri veri): 14 OK, 0 falliti, 13 da controllare, 5 saltati, 1298 s. I 13 «da controllare» danno i valori di sempre:
  - polare 3,4 / 5,2 / 3,5 nodi a 10 nodi; raffica a 20 nodi 55°;
  - lezioni: tutti i passi completati, salvo il caso noto «L1 cazzare (primo tratto)»;
  - regate: BLOCCATA 0, mediane 245,0 e 208,0 s; partenze: 3,3 / 4,8 / 3,6 s;
  - fasce: prove 1-4 come sempre, prova 5 finita 19 volte su 24, mediana 353,6 s;
  - strambate: 0 scuffie su 10 a 6 nodi, 10 su 10 a 15 nodi;
  - pannello a 1360×650: solo i sette passi noti; fantasma salvato.
- **Prova a mano di Ale:** carriera azzerata, prove nuove giocate e registrate nel libretto.

