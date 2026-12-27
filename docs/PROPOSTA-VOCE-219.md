# Voce 219: la fisica risponde bene? Deriva e Fiocco (24 dicembre 2026; via di Ale già dato)

Richiesta di Ale: per ogni vento e andatura la velocità è coerente con le vele? E quanto Deriva e Fiocco sono diversi: «mi sembrano troppo simili».
Qui il motore **non si cambia**: si misura, con le attese scritte prima. Se qualcosa non torna, la correzione è una voce a parte.

## 1. Come si misura
Banco senza browser, `tests/fisica/risposta_219.js`, sul motore vero (`js/motore.js`, `js/fiocco.js`): prua ferma, vento costante, 50 s di corsa e media degli ultimi 15.
Venti 6, 8, 10, 12, 14, 16, 18 e 20 nodi; angoli dal vento vero 45, 60, 75, 90, 110, 130, 150 e 170. Randa a 26 posizioni; nel Fiocco, fiocco automatico e a 6 posizioni fisse, farfalla da 140 gradi.

## 2. Attese, scritte prima di misurare
Le soglie sono **attese nostre**; dove c'è una fonte è scritta.

| # | Domanda | Passa se |
| --- | --- | --- |
| A1 | C'è una regolazione migliore sola? | lontano dal massimo la velocità scende sempre, da tutte e due le parti (risalite al più 0,05 nodi), in almeno il 95% dei casi |
| A2 | Più si scende dal vento, più la randa va lascata? | la scotta migliore non si stringe mai di più di 0,08 passando all'angolo più largo |
| A3 | Vele sbagliate costano? | randa lontana 20 gradi dal meglio, da ogni parte: mai più veloce, e perdita media di almeno il 3% |
| A4 | Troppo cazzata sbanda di più, lascata di meno? | in bolina e al traverso, da 10 nodi in su, in almeno il 95% dei casi |
| A5 | Più vento, più velocità? | con le vele giuste, mai più lenta di 0,05 nodi aggiungendo 2 nodi di vento |
| A6 | Il fiocco da solo conta? | fiocco tutto lascato o cazzato a ferro, con la randa giusta: mai più veloce di 0,05 nodi; di bolina il fiocco che sbatte costa almeno il 5% |
| A7 | Quanto ci mette a rispondere? | da vele mollate a giuste, al traverso con 10 nodi: 90% della velocità in 5-25 s |
| A8 | Dove il Fiocco va più forte? | F4, solo randa e fiocco: 75-85° dal vento con 5-7 m/s; accettiamo 70-95° |
| A9 | Scuffia | con le vele giuste nessuna, fino a 20 nodi |
| B1 | Quanto è più veloce il Fiocco? | giro di bolina e poppa di pari lunghezza, contro F123 (sotto): da 0 al valore della tabella più 3 punti |

**B1, la fonte.** Compensi americani ricavati da regate (F123): il Laser è più lento del 470 del 2,5% (forza 0-1), 4,4% (2-3), 7,1% (4), 7,4% (5 e oltre).
Il 470 vero ha anche lo **spinnaker**, il nostro no: perciò il valore atteso è sotto la tabella, non uguale.

**Già visto prima di scrivere le attese** (quindi non è una scoperta della misura): le tabelle di velocità della rotta ottimale (`js/rotta-dati.js`). Fino a 10 nodi le due barche stanno fra −1% e +2% verso il vento e fra +2% e +10% al traverso e al lasco.

## 3. Quanto si assomigliano per chi gioca (solo misura, nessuna soglia)
Oltre alla velocità: angolo di bolina, tempo di virata e metri persi, quanto si sente una vela sbagliata, vento a cui comincia a planare, sbandamento.
Alla fine una tabella leggibile con i casi strani in cima e una risposta chiara: simili per colpa nostra, o simili anche dal vero?

## 4. Rischi
- Prua ferma: non si vedono onde, raffiche e timone. Quelle prove ci sono già (`tests/fisica/`).
- Una curva liscia non è una curva vera: A1-A6 dicono che il motore è coerente, non che è esatto. L'esattezza si vede solo dove c'è una fonte (A8, B1, P3 della 193).

## 5. Esito della prima misura (24 dicembre 2026, `node tests/fisica/risposta_219.js`; motore non toccato)

**Non passano 8 controlli su 19.** (Corretto lo stesso giorno dopo il revisore indipendente: prima avevo scritto «6 su 21», col conto sbagliato e con A9 che non poteva fallire.) In ordine d'importanza:

1. **B1, Deriva e Fiocco con vento debole: Ale ha ragione.** Da 6 a 10 nodi il Fiocco sul giro è **più lento dello 0,8%** (bolina +0,6%, poppa −2,5%); il 470 vero, con lo spinnaker, è più veloce del 4,4%. Da 11 a 16 nodi +5,7% (vero 7,1%), da 17 a 20 +9,8% (vero 7,4%). Passano, ma da 17 a 20 **solo grazie ai 3 punti di tolleranza e per compensazione**: bolina +20,5%, poppa −7,7%, e a 45° con 20 nodi la Deriva crolla (5,0 contro 7,1: è il punto 4) e gonfia il vantaggio.
   - **In poppa il Fiocco è più lento della Deriva con tutti i venti** (−2,5%, −2,5%, −7,7%).
   - **In parte sono simili anche dal vero:** 4,4% è poco, e comprende lo spinnaker che noi non abbiamo. Quanto valga lo spinnaker da solo non lo sappiamo.
   - **In parte può essere il motore:** di bolina a 5 m/s il Fiocco fa 5,02 nodi e 3,51 verso il vento. La fascia di P3 (voce 193) è 4,90-5,80 e 3,15-4,20: è dentro, ma nella metà bassa. A 8 m/s è nella metà alta (4,37 su 3,55-4,60).
2. **A6, di bolina con vento forte il fiocco conta poco o al contrario:** tutto lascato fa andare **più forte** fino al 2,3% fra 16 e 20 nodi. Con meno vento lasciarlo sbattere costa al più il 7,2%, e il fiocco è il 28% della tela. È anche un motivo per cui le due barche sembrano uguali: la vela in più si sente poco proprio dove si passa più tempo.
3. **A2, randa a 150° dal vento:** la scotta migliore salta da tutta aperta a mezza, 16 casi, tutti a 150° e in tutte e due le barche. Causa vista a 10 nodi: fra 145 e 160° la velocità cambia di circa 0,1 nodi con quasi qualunque scotta, quindi il «meglio» salta per un niente. Il danno vero è un altro: **lì chi gioca non sente la regolazione**.
4. **A5, Deriva a 45°:** a 20 nodi va più piano che a 18 (−0,59 nodi). Un caso solo.
5. **A4, Fiocco:** 3 casi su 34, a 14-16 nodi verso il traverso: randa troppo cazzata sbanda **meno**. Lo stallo è un'ipotesi: non è verificato.
6. **A9, vele giuste con vento forte:** qualcuna regge sempre, ma a 20 nodi la regolazione migliore è a un passo dalla scuffia (Deriva a 45 e 60°, Fiocco a 45, 60 e 75°). Il controllo «a un passo» è aggiunto **dopo** aver visto i risultati, perché quello di prima passava sempre.

**Passano:** una sola regolazione migliore (A1), vele sbagliate che costano (A3: Deriva 32,5% in media, Fiocco 19,8%; la media della Deriva è alzata da casi in cui la barca va all'indietro, mediane 12-35%), tempo di risposta (A7: 6,4 e 5,1 s), andatura più veloce del Fiocco a 10-14 nodi (A8).

**Prossimo passo, voce a parte:** 1 e 2 insieme (il fiocco di bolina), perché sono la stessa domanda: quanto spinge il fiocco in bolina, col vento debole e col vento forte; e perché in poppa il Fiocco è più lento. Prima le fonti, poi la proposta. Ogni ritocco cambia la barca e obbliga a rifare la tabella della rotta e le misure dei rivali: **dopo la 218**.

## 6. Perché il fiocco si sente poco: la causa trovata (24 dicembre 2026)

**Di bolina il fiocco del gioco spinge quanto la sua tela, e niente di più.** `sperimentale/voce-219/quota_fiocco.js`, motore vero, scotta migliore, fiocco automatico, contro il calcolo di WB-Sails per il 470 (F234):

| 11,7 nodi (6 m/s), 42° dal vento | Gioco | F234 |
| --- | --- | --- |
| Vento apparente | 8,2 m/s a 27° | 8 m/s a 23° |
| Spinta avanti, tutta | 21,7 kgf | 22,0 |
| **Quota del fiocco** | **31%** | **48%** |
| Forza di lato, tutta | 72,0 kgf | 84,0 |
| Quota del fiocco | 31% | 34% |

- **Il totale torna, la divisione no.** La randa gira il vento a favore del fiocco e il fiocco glielo toglie: nel motore le due vele sono sommate senza questo scambio, tarate sul totale.
- **Nel gioco la quota è 31-32% da 6 a 12 nodi**, poi sale fino al 43% a 16 nodi, solo perché la randa si appiattisce.
- **Spiega A6 e la somiglianza fra le due barche:** regolare male il fiocco costa poco, perché porta poco.
- **Limiti:** F234 è un calcolo di chi vende vele, con un vento solo; l'angolo apparente è diverso di 4 gradi. Serve almeno un'altra fonte prima di toccare il motore.
- **Rimedio possibile, da scrivere in una proposta:** spostare la spinta dalla randa al fiocco a **totale invariato** con le vele giuste. Così la velocità con le vele giuste, e quindi la tabella della rotta e i rivali, cambierebbe poco, ma sbagliare il fiocco si sentirebbe. Non risolve da solo B1 (Fiocco lento con poco vento): lì è il totale che manca.

**Seconda fonte cercata lo stesso giorno: conferma il verso, non la misura.**
- **A favore, F216 (tesi di Gerhardt, già in casa):** calcolo in due dimensioni e senza attrito su randa e fiocco da Coppa America, vento apparente 20°. Portanza letta dai grafici (fig. 8.9): fiocco circa 2,35, randa circa 0,95. Lo scambio c'è (fig. A.2): il fiocco è spinto in avanti (resistenza −0,245), la randa è frenata (+0,18), e **la somma fa zero**: il totale non cambia, come nel rimedio pensato qui sopra. Conto nostro con quei numeri: il fiocco darebbe il 83% della spinta col 42% della corda. È un caso estremo (niente attrito, fiocco grande), non un numero da copiare.
- **A favore, solo a parole:** la stessa tesi cita Warner e Ober (1925), pressioni misurate in mare: il fiocco dà «una gran parte» della spinta. L'originale non l'abbiamo letto.
- **Contro, F215/F232 (ORC 2026, tabelle 5.2 e 5.5):** coi coefficienti separati di randa e fiocco e le aree del 470 viene **il 30%** (conto nostro, a 23° e a 27°), cioè il nostro 31%. Quelle curve servono a far tornare la barca intera; non abbiamo trovato scritto che la divisione fra le due vele sia stata misurata.
- **Quindi:** la quota vera è probabilmente più alta della tela, ma **quanto** lo dice solo F234 (48%). Nella proposta il numero sarà dichiarato come ipotesi con una fonte sola, e si proverà anche un valore di mezzo (40%).

## 7. Quanto si assomigliano per chi gioca (24 dicembre 2026, le misure del §3; nessuna soglia)

`sperimentale/voce-219/somiglianza.js` (vele giuste, prua ferma), `tests/fisica/costo_manovre.js` e `costo_manovre_fiocco.js`.

| | Deriva | Fiocco |
| --- | --- | --- |
| Bolina (45°), 6 / 10 / 14 / 18 nodi di vento | 3,7 / 5,2 / 5,4 / 5,6 nodi | 3,9 / 5,4 / 6,4 / 6,8 nodi |
| A 110°, 6 / 10 / 14 / 18 nodi | 4,1 / 6,0 / 8,6 / 11,2 | 4,5 / 6,2 / 8,5 / 13,6 |
| Salto di velocità a 110° (la planata) | graduale, da 12 nodi | netto fra 14 e 16 nodi (+2,9 nodi) |
| Secondi persi in una virata, 6 / 10 / 14 nodi | 1,5 / 1,0 / 1,2 | 2,9 / 1,2 / 1,0 |
| Sbandamento con le vele giuste | 1-4° | 1-4° |

- **Ale ha ragione fino a 10-12 nodi:** la velocità cambia di 0,2-0,4 nodi, la virata costa uguale (tranne a 6 nodi), lo sbandamento è lo stesso. Chi gioca con poco vento sente due barche quasi identiche.
- **Con vento forte sono diverse:** di bolina la Deriva si ferma a 5,4-5,6 nodi, il Fiocco continua; al lasco il Fiocco plana di colpo.
- **Simili per colpa nostra o dal vero?** Tutte e due le cose. Col vento debole anche la barca vera è poco più veloce (4,4% sul giro, con lo spinnaker). È nostro, invece, che il fiocco regolato male costi poco (§6): è la differenza che si dovrebbe sentire con le mani, e oggi manca.
- **Limite:** prua ferma e regolazione migliore. Non dice quanto è diverso il timone, né come sbandano nelle raffiche.

## 8. Correzione al §6: la quota da sola non basta (24 dicembre 2026)

**Errore mio di ragionamento.** Nel §6 avevo scritto che, spostando spinta dalla randa al fiocco a totale invariato, sbagliare il fiocco si sentirebbe di più. Non è detto: nella teoria di F216 la somma dello scambio è zero **sempre**, quindi se il fiocco sbatte la randa si riprende quello che gli cedeva. Il numero che conta per chi gioca non è la quota, ma **quanta velocità si perde regolando male il fiocco**.

Conto di quella perdita (`sperimentale/voce-219/fiocco_mollato.js`, bolina a 45°, fiocco tutto mollato):

| Vento, nodi | Nel gioco | A mano, togliendo il 31% della spinta | A mano, togliendo il 48% |
| --- | --- | --- | --- |
| 6 | 7,2% | 16,3% | 25,5% |
| 10 | 3,9% | 9,2% | 19,1% |
| 14 | 2,4% (1,3% rifacendo la randa) | 12,0% | 19,2% |

- **Nel gioco mollare il fiocco costa poco, anche meno di quanto dica la sua quota.** Il conto a mano però esagera: non sa che, rallentando, il vento apparente si allarga e la randa spinge di più, e che col vento forte senza fiocco la randa si può tenere più piena. Quanto pesi ciascuna cosa non l'ho separato.
- **Quindi la causa del §6 resta un'ipotesi, non «trovata».** Prima di toccare il motore serve una fonte su quanto rallenta una deriva a due col fiocco mollato o senza fiocco (prove in acqua, polari con sola randa, tabelle ORC con e senza fiocco). È la prima cosa da cercare; F234 e F216 parlano di forze, non di velocità.

## 9. La fonte che mancava: quanto si perde senza fiocco (F236, 24 dicembre 2026)

Gli abbuoni di regata di US Sailing (Portsmouth, tabella VI) hanno due voci per una deriva a due portata da una persona sola: con tutte le vele e con la sola randa. Il rapporto fra le due è il costo del fiocco, a parità di barca e di peso (rapporto calcolato da noi):

| Forza del vento | Tutte le vele | Sola randa | Tempo in più senza fiocco |
| --- | --- | --- | --- |
| 0-1 | 0,965 | 1,010 | 4,7% |
| 2-3 (4-10 nodi) | 0,970 | 1,015 | 4,6% |
| 4 (11-16 nodi) | 0,985 | 1,020 | 3,6% |
| 5 e oltre | 1,000 | 1,025 | 2,5% |

- **Il gioco è della stessa grandezza:** di bolina, col fiocco mollato, 7,2% a 6 nodi, 3,9% a 10, 2,4% a 14 (§8), e cala col vento come nella fonte.
- **Quindi l'ipotesi del §6 cade: non risulta che nel gioco il fiocco conti troppo poco, e il motore qui non si tocca.** La divisione della forza fra le due vele può essere sbagliata (F234, F216), ma sulla velocità non si vede.
- **Limiti:** la fonte vale per il giro intero, non per la sola bolina, e per tante classi insieme; sono abbuoni decisi da un comitato sui risultati delle regate, non misure. Fiocco tolto e fiocco che sbatte non sono la stessa cosa.
- **Restano aperti** gli altri controlli non passati del §5: Fiocco più lento della Deriva in poppa (con poco vento anche sul giro), il fiocco lascato che fra 16 e 20 nodi fa andare più forte fino al 2,3% (A6), la Deriva che a 45° con 20 nodi rallenta.
- **Lo spinnaker, dalla stessa tabella:** una barca nata per averlo e che non lo porta perde solo l'1,0% sul giro. L'attesa di B1 per il 470 **senza** spinnaker scende quindi da 4,4% a circa 3,4% con vento debole: il gioco (−0,8%) resta sotto.

## 10. In poppa la scotta conta troppo poco: difetto trovato (dubbio di Ale, 24 dicembre 2026)

Ale: «col vento in poppa regolare le vele fa poca differenza. Io metto tutto lasco ma vedo gli avversari che non lo sono mai». **Ha ragione su tutte e due le cose.**

- **Nel gioco** (`sperimentale/voce-219/poppa_scotta.js`, Deriva, 10 nodi, 150° dal vento): da boma quasi al centro (15°) a tutto fuori la velocità sta fra 4,61 e 4,71 nodi. Il Fiocco uguale: 4,78-4,87.
- **Causa** (`js/motore.js`): la portanza della vela in stallo non scende mai sotto un minimo (`CL`: 0,55, che diventa 0,49). Una vela di piatto al vento non ne ha più: la forza è perpendicolare alla vela, e a vela cazzata spinge quasi solo di lato. Con vento apparente a 135° e boma a 15° il gioco dà una spinta di 1,10; una piastra in stallo circa 0,37 (conto nostro). Vale per la randa di tutte e due le barche. È probabilmente anche la causa di A2.
- **Contro la misura** (F124, galleria del vento, randa sola, barca dritta, vento debole, media delle tre regolazioni del vang), spinta rispetto a quella col boma a 80°:

| Vento apparente | Boma a 60°: misura | Boma a 60°: gioco |
| --- | --- | --- |
| 150° | −12% | **+10%** |
| 180° | −9% | −17% |

  In galleria il meglio sta fra 80 e 90° a tutti gli angoli provati (150-190°): **tutto lasco è giusto**. Sotto i 60° F124 non misura: lì serve la piastra o un'altra fonte.
- **I rivali:** in `js/regate.js`, oltre 158° (`if (A > 158) sheet = Math.min(sheet, 0.42)`, «abbattuta controllata»), non aprono il boma oltre circa 41°. È un vecchio aiuto per non strambare male, non una scelta di vela. A 180° nel gioco costa circa il 10-12% di velocità; col motore corretto costerebbe di più. Va tolto insieme alla correzione, tenendolo solo al momento della strambata.
- **Rimedio da provare, proposta:** oltre lo stallo la portanza segue la piastra (zero a 90° d'incidenza, negativa oltre), tarata sulla spinta di F124 da 60 a 90° di boma. Soglie da scrivere prima della prova. Obbliga a rifare la tabella della rotta e tutte le misure dei rivali.
- **Ordine cambiato (scelta di Claude):** si fa **dopo la conferma dei ritardi già partita e prima** del numero di barche e del giro completo della 218, che con la barca corretta andrebbero rifatti.

## 11. Studio dedicato: tutte le regolazioni delle vele (chiesto da Ale il 24 dicembre 2026, da fare in una sessione nuova)

Ale: «Non fidarti. Prova tutte le regolazioni delle vele. Io non conosco il comportamento che deve avere, ho solo sospetti.» Quindi il giudizio non si chiede a lui e non si dà a occhio: lo danno le fonti e le leggi fisiche, con attese scritte **prima** di guardare i numeri.

**Perché il banco di oggi non basta.** `risposta_219.js` guarda la velocità finale, che nasconde gli errori (scafo ed equipaggio compensano), e quasi solo 20° attorno alla regolazione migliore. Il difetto della poppa era uscito come A2 e l'avevo messo fra i minori.

**Passo 1, le forze, senza barca.** Per ogni vento apparente da 0 a 180° (ogni 5°) e ogni boma da 9 a 85° (ogni 5°): portanza, resistenza, spinta avanti e di lato della randa; lo stesso per il fiocco (8-80°, stesso lato e farfalla) e per le due vele insieme. Controlli da scrivere prima, con la loro fonte:
- vela in stallo: forza quasi perpendicolare alla vela (piastra; `cnPiastra`, arXiv 2302.09602). È il controllo che oggi fallisce;
- vela che sbatte: niente spinta avanti;
- nessun salto fra una regolazione e la vicina;
- valori contro F124 (150-190° apparenti, boma 60-120°, sbandamenti e vang), F120, F121, Flay 1992, tabelle ORC (F232) e F214 per il fiocco; dove manca una misura si scrive «nessuna fonte».

**Passo 2, la barca.** Vento 4-22 nodi, da 30 a 180° dal vento, tutte le posizioni della randa e, per il Fiocco, tutte le coppie randa-fiocco: velocità, sbandamento, scarroccio, scuffia. Attese: una sola regolazione migliore; costo che cresce allontanandosi, con quanto deve costare preso da una fonte dove c'è; in poppa il meglio a boma 80-90°.

**Passo 3, chi le usa.** Dove tengono la randa e il fiocco i rivali, la scotta automatica, il pilota, il consiglio del pannello e i filetti, contro il meglio del passo 2. Già noto: rivali fermi a 41° oltre 158° (`js/regate.js`). Le lezioni che insegnano la regolazione in poppa vanno rilette.

**Passo 4, la prova al contrario.** Errori messi apposta in una copia (portanza minima in stallo, segno sbagliato, vela che spinge sbattendo): il banco deve trovarli tutti. Se ne perde uno, il banco non è finito.

**Consegna:** una tabella leggibile con gli errori in ordine di peso, e per ognuno se c'è una fonte. Poi revisore indipendente, e solo dopo la proposta di correzione, con le soglie. **Nello studio il motore non si tocca.**

**Già noto e da non rifare:** §5 (8 controlli su 19 non passano), §9 (senza fiocco si perde il giusto), §10 (poppa). Da ricontrollare, perché potrebbe avere la stessa causa: Fiocco più lento della Deriva in poppa.

## 12. Studio dedicato: attese scritte prima di misurare (24 dicembre 2026)

**Cosa sapevo già** scrivendole (quindi non sono scoperte): il §10, il codice di `js/motore.js` e `js/fiocco.js` letto, e un conto a mano (vento apparente 150°, boma 60°: spinta del gioco più alta di F124, forza di lato più bassa). Nessun banco nuovo lanciato. Le soglie sono **attese nostre**, le fonti sono accanto.

**Due letture nuove di fonti già in casa:**
- **F124, spinta e forza di lato insieme** (barca dritta, media dei tre vang, conto nostro): da 60 a 120° di boma e da 150 a 190° apparenti la forza totale resta fra 1,32 e 1,43 ed è **perpendicolare alla vela entro 5,4°**. Quindi la spinta va come il seno dell'angolo del boma.
- **F214 fig. 9, randa da sola fino a 90° d'incidenza** (galleria, letta a occhio, ±0,03): portanza 0,97 con resistenza 0,65; 0,83 con 0,95; 0,67 con 1,10; 0,47 con 1,17; 0,27 con 1,23; **0 con 1,26**. È la misura che mancava sotto i 60° di boma. La figura non scrive l'incidenza punto per punto.

**Passo 1, forze** (motore vero, barca ferma e dritta; coefficienti sulla tela 7,06 m² di F124 per la Deriva, 12,7 m² per le due vele)

| # | Attesa | Passa se | Fonte |
| --- | --- | --- | --- |
| F1 | Vela in stallo: forza perpendicolare alla vela | incidenza 40-90°: scarto al più 10° in ogni caso | F124, F214 fig. 9 e 16, F146 |
| F2 | Poppa, valori | 150-180° apparenti, boma 60, 70, 80°: spinta entro 10%, lato entro 0,15 | F124 |
| F3 | Poppa, quanto conta il boma | spinta a 60 e 70° rispetto a 80°: entro 5 punti da F124 | F124 |
| F4 | Curva portanza-resistenza oltre lo stallo | alle resistenze 0,65-1,26: portanza entro 0,15 | F214 fig. 9 |
| F5 | Vela che sbatte non spinge avanti | boma libero, apparente fino a 90°: spinta al più 0,02; oltre 90° al più 0,25 | F109, F131 |
| F6 | Nessun salto | 1° di boma o di vento: al più 0,15 | F214 (lo stallo vero fa circa 0,15 in 1°) |
| F7 | Un solo massimo di spinta | risalite al più 0,03 | F124, F214 |
| F8 | Dove sta il massimo | 40-100° apparenti: incidenza 15-30°; 150-180°: boma almeno 80° | F214, F128, F124 |
| F9 | Bolina e traverso, valori | 30° (boma 9): spinta 0,38, lato 1,55; 60° (boma 35): 0,97 e 1,07; entro 20% | F128 fig. 23-24 |
| J1 | Fiocco in stallo perpendicolare | come F1 | F214, F146 |
| J2 | Due vele, scotte per la spinta massima | 20-100° apparenti: spinta entro 0,10, lato entro 0,15 | F212 |
| J3 | Poppa a 160° | stesso lato 1,03 e farfalla 1,22, entro 12%; rapporto 1,05-1,35 | F214 fig. 10 |
| J4 | Fiocco: nessun salto, un solo massimo | come F6 e F7 | F214 |

J2 e J3 sono serviti in parte a tarare il Fiocco: se passano, valgono poco.

**Passo 2, la barca** (prua ferma; 4-22 nodi; 45-180° dal vento). Il confronto è con la stessa barca a cui si cambia solo la vela in stallo con quella misurata («vela di riferimento»: F214 fig. 16 fino a 40° d'incidenza, fig. 9 oltre). **Quanta velocità si perde con la scotta sbagliata: nessuna fonte diretta**, la dà questo conto.

| # | Attesa | Passa se | Fonte |
| --- | --- | --- | --- |
| B1 | In poppa il meglio è tutto fuori | 165-180° dal vento: a boma 85° si perde al più l'1% sul meglio | F124 |
| B2 | In poppa cazzare costa | 150-180°, 6-14 nodi, boma 15°: almeno il 30% di velocità; boma 40°: almeno il 10% | seno del boma (F124), conto nostro |
| B3 | Una sola regolazione migliore | risalite al più 0,05 nodi, almeno il 95% dei casi | F7 |
| B4 | Costo dell'errore come la vela di riferimento | boma 20 e 40° più cazzato del meglio: entro 5 punti, in media e in almeno l'80% dei casi | conto su F214 |
| B5 | Cazzare sbanda di più in poppa e al lasco | 120-150°, da 10 nodi: boma 40° sbanda più di 80° | F124 (lato) |
| B6 | Fiocco sbagliato, dal traverso alla bolina | mai più veloce di 0,05 nodi | F236, solo il verso |

**Passo 3, chi le usa:** velocità persa contro il meglio del passo 2. Rivali, scotta automatica, fiocco automatico: al più il 2% (attesa nostra). Consiglio del pannello: seguirlo non deve mai far perdere più dell'1%.

**Passo 4, prova al contrario:** ogni errore messo apposta deve far fallire almeno un controllo **che oggi passa**; e la vela di riferimento deve far passare F1-F4, se no il controllo è impossibile e non vuol dire niente.

## 13. Esito dello studio dedicato (24 dicembre 2026; motore non toccato)

Banchi in `sperimentale/voce-219/`: `banco_forze_vele.js` (forze), `banco_barca_vele.js` con `leggi_barca.js` e `leggi_consigli.js` (barca e chi la usa), `prova_al_contrario.js`. Uscite nei `.txt`. Numeri e testo corretti dopo due passate del revisore indipendente.

**In breve: il sospetto di Ale è giusto. Con le vele regolate bene la barca va quasi alla velocità giusta; con le vele sbagliate no.** Il paragone è con due vele misurate in galleria, che non concordano fra loro: dove ci sono due numeri, sono i due riferimenti (F124, F214).

| Peso | Errore | Quanto | Fonte |
| --- | --- | --- | --- |
| **1. Grave** | **Col vento da dietro la randa spinge nella direzione sbagliata.** Oltre lo stallo la portanza resta a 0,49 invece di scendere a zero e diventare negativa | **A 150-165° dal vento** cazzare costa quasi niente: randa cazzata di 20-40° oltre il giusto, media da 4 a 22 nodi, a 150° si perde lo **0,8%** invece del **10% o 8%**, a 165° l'1,0-1,4% invece del 5,5% o 4,1%. **A 180° è il contrario**, un po' troppo: 8,6-12,6% invece di 6,3-7,4%. A 120° **apparenti** da 19 a 74° di boma la spinta cambia meno del 2%; con le vele misurate il meglio è a 69-72° | F124, F214, F146 |
| **2. Grave** | **Da 60 a 135° dal vento è il contrario: la randa troppo cazzata frena troppo** | A 75° dal vento si perde il **70%** in media, dovrebbe essere il 36% o il 31%; a 90° il 44% invece del 30% o 26%; a 135° il 10% invece del 6% o 5% | F214 fig. 9 e 16 |
| **3. Grave** | **Fiocco automatico con vento forte: non si lasca** | A 60° dal vento costa l'**11%** a 20 nodi e il **17%** a 22; a 45 e 75° comincia a 22 nodi (10% e 8%). Fino a 18 nodi al più il 2,7% | nessuna: confronto dentro il gioco |
| **4. Medio** | **I rivali in poppa tengono la randa a 41°** oltre 158° dal vento | A 180° perdono il **16%** (Deriva) e il 12% (Fiocco), massimo 24%. Ma di solito scendono a 142-155°, dove la regola non scatta | confronto dentro il gioco |
| **5. Medio** | **Rivali e scotta automatica tengono la randa 3° troppo aperta** (incidenza 17° invece di circa 20°) | A 90-120° dal vento costa il 5-6% alla Deriva, il 2-4% al Fiocco. Vale per un rivale senza errore: con l'errore suo (fino a 6° più aperta) si arriva al 17-29% (conto del revisore). La punta a 20° è stretta; in F214 il massimo sta a 26-27° | F214 |
| **6. Medio** | **La randa del Fiocco si spegne con l'angolo morto della Deriva** (19-26° apparenti invece di 12-19°) | A 20° apparenti spinta 0 contro 0,19, lato 0,43 contro 1,25 | F212 |
| **7. Minore** | La vela tutta mollata spinge un po' al traverso | 0,12 a 87° apparenti (circa il 9% della spinta piena) | F109, F131; scelta nota della 1.3.63 |
| **8. Minore** | Vicino all'angolo morto la vela si spegne di colpo | 0,37 in un grado a 24° apparenti | nessuna; scelta della 1.3.61 |

**Cosa va bene.**
- **Velocità massima quasi giusta:** in media fra −1,0% e +2,6% rispetto alle vele misurate. A 165° il gioco è più veloce del 2,5%.
- **Il consiglio del pannello:** seguirlo fa perdere più dell'1% in 8 posizioni su 1796 nella Deriva e in 1 su 1964 nel Fiocco; porta alla scuffia in 7 e in 6. In 26 e 13 casi dice «va bene» a più del 5% dal meglio, nella Deriva quasi sempre (20) fra 90 e 120°: è la punta stretta della riga 5.
- La forma del fiocco in stallo e la farfalla.

**Fiocco più lento della Deriva in poppa: non ha la stessa causa.** Con la vela misurata resta −1,4%, −4,2% e −4,9% a 150, 165 e 180° (oggi −1,1, −4,4, −4,7). Causa non trovata, nessuna fonte.

**Attese non passate, per onestà.** Forze del gioco: non passano F1-F9, J2 e i nuovi F4b, F6b, F8b; passano J1, J3, J4 e F7b. Barca: passano B3 (95,0%, giusto sulla soglia) e B5; non passano B1, B2, B4, B6, né rivali e automatismi.
- **Alcune mie attese erano sbagliate:** F4, F6, F7, F8 e B3 non le passano nemmeno le vele misurate; F9 usa un boma a 5° che il gioco non ha; le soglie di B2 (30 e 10%) le passa in parte solo F124. F1-F3 li passa F124, non F214. Quindi il giudizio sulle righe 1 e 2 si regge sul confronto con le due vele, non sul «passa / non passa».
- **Controlli aggiunti dopo aver visto i numeri:** F4b, F6b, F7b, F8b.
- **F5 oltre 90° apparenti non ha casi:** non misurato.
- **J3 vale poco:** oggi passa, con le vele misurate no (0,90 invece di 1,03). il revisore non trova in F214 un punto a 160° per randa e fiocco dallo stesso lato; l'1,03 forse viene dallo spinnaker. Da ricontrollare.

**Prova al contrario:** trovati 12 errori su 12, ma non proprio come promesso: nove sono messi sulla vela di F124, non sul gioco, e «vela che spinge sbattendo» lo trova solo F7b, aggiunto dopo.

**Errori miei corretti strada facendo:** la scotta automatica senza la sicurezza sullo sbandamento (scuffie finte); i consigli del Fiocco letti con le soglie della Deriva; la farfalla data al «meglio» e non all'automatica; l'incidenza di F214, che si ricava dalla fig. 11.

**Limiti:** da 18 nodi in su scuffie e regolazione migliore dipendono in parte dalla velocità di partenza del banco (il revisore: 6 posizioni su 700 nella Deriva e 12 su 700 nel Fiocco cambiano esito; a 20 nodi e 75° la Deriva è sul filo). Dal confronto delle righe 1 e 2 sono esclusi per scuffia 11 casi (Deriva) e 8 (Fiocco). A 45 s qualche posizione molto sbagliata con vento debole si muove ancora (62 e 23 celle). Prua ferma, vento costante, niente raffiche, onde, strambate. Letture dai grafici a occhio (±0,03). Quanta velocità si perde con la scotta sbagliata non lo dice nessuna fonte: lo dice il nostro scafo con le forze misurate. Le medie della riga 2 comprendono barche quasi ferme.

**Lezioni in poppa:** le righe trovate cercando «boma», «poppa» e «lasca» nelle lezioni 3 e 5 (non le ho rilette intere) dicono già «vela tutta aperta» e boma a 45° solo per strambare: restano giuste.

## 14. Proposta di correzione (Fermata 1; fatta il 24 dic, esito al §15)

1. **Righe 1 e 2, una modifica sola in `vela84`:** oltre lo stallo portanza e resistenza dalle misure, a metà strada fra F124 e F214 (scelta di Claude: le due gallerie non concordano). Fino a 20° d'incidenza non cambia niente: con la vela regolata la bolina resta com'è; con la randa a ferro cambia.
2. **Riga 4:** i 41° solo mentre il rivale stramba davvero. **Insieme al punto 1:** da solo, il punto 1 farebbe perdere ai rivali a 165° il 7-11% invece del 2-3,5%.
3. **Riga 3:** il fiocco automatico si lasca quando l'equipaggio è al limite.
4. **Righe 5 e 6 dopo, a parte:** la 5 rende i rivali più veloci, la 6 tocca la bolina del Fiocco.

**Prima prova del revisore** (vela a metà, copia in memoria, solo prua ferma): le soglie che si possono misurare così passano. Per questo quelle qui sotto **non sono più «alla cieca»**: le ho strette o precisate dopo averla vista, dove lui ha trovato un buco.

**Soglie:**
- 150-180° apparenti, boma 60-80°: spinta entro il 10% e lato entro 0,20 da F124 (prova: 7,4% e 0,13);
- randa cazzata di 20 e 40° oltre il meglio del riferimento, perdita rispetto al proprio meglio: dentro la fascia dei due riferimenti, più o meno 3 punti, da 75 a 180° (a 60° quasi nessun caso). Una media ci cade quasi per forza: controlla che il codice sia scritto bene, non che la fisica sia giusta;
- velocità massima: in media entro il 3% a ogni angolo (prova: −2,6% a 165°); a 45° entro 0,02 nodi; caso singolo entro il 5% fino a 20 nodi;
- **scuffie, fino a 22 nodi, partendo a 1,5, 3 e 5 m/s, e con raffiche:** con le vele giuste nessuna in più di oggi. **Oggi questa soglia non passerebbe:** a 22 nodi e 75° la Deriva scuffia col boma che oggi è il migliore (29°), e la velocità migliore cala del 17,8%. È il punto da risolvere per primo;
- fiocco automatico: al più il 3% sotto il meglio a mano, da 45 a 75°, fino a 22 nodi, senza scuffie in più;
- rivali a 180°: al più il 3% sotto il meglio (prova: 0,2-0,3%); strambate violente non in aumento, stessi semi, 6 barche (non provate).

**Rischi:**
- **Due regolazioni «buone»:** una sola regolazione migliore in 88 casi su 100 invece di 95 (Deriva); la risalita peggiore passa da 0,09 a 0,58 nodi. Succede anche con le vele misurate.
- **Strambata:** a 150° e 20 nodi lo sbandamento passa da 7 a 15° col boma a 45° (la posizione insegnata) e da 3 a 33° col boma a 13°.
- **Ripartenza da fermi con la randa a ferro:** in 8 secondi, 10 nodi, a 45° 5,5 m invece di 7,9, a 60° 6,0 invece di 4,5. Con la vela regolata non cambia.
- **J3** non passerebbe più: prima va ritrovata la fonte dell'1,03, poi si decide se tenerlo.

**Costo:** rifare `rotta-dati.js`, `impronta1b`, `polare`, i banchi del Fiocco e le misure dei rivali.

## 15. Esito (Fermata 2, 24 dicembre 2026, versione 1.4.75)

**Via di Ale il 24 dic («vai avanti più che puoi»). Fatte le righe 1-4; la 5 e la 6 restano aperte.**

**Che cosa è cambiato nel codice**
- `js/motore.js`, `stallo219`: portanza e resistenza oltre i 30° d'incidenza a metà fra F124 e F214. **Diverso dalla proposta:** il passaggio va da 24 a 30° e non da 20 a 30, scelto dopo una prima prova che toglieva portanza dove F214 la misura (massimo a 26-27°) e faceva planare più tardi fra 90 e 105°.
- `js/regate.js`: i rivali cazzano solo per strambare. **Prima stesura bocciata:** col limite tolto e basta quasi tutte le strambate erano a boma aperto. Ora tengono la rotta finché il boma è sotto i 44° (circa mezzo secondo), poi passano.
- `js/fiocco.js`: incidenza dell'automatico 17° meno 15 volte quanto la randa è appiattita, mai sotto 12,5; poi un grado in meno per ogni grado di sbandamento oltre 12. Numeri nostri, scelti sulle prove.

**Soglie del §14** (`soglie_14.txt`, `scuffie_partenze.js`, `misura_rivali_219*.txt`)

| Soglia | Esito |
|---|---|
| Spinta entro il 10% e lato entro 0,20 da F124, in poppa | **passa** (7%, 0,13) |
| Perdita con la randa cazzata di 20-40° dentro la fascia ±3 punti | **passa** a tutti gli angoli, nelle due barche |
| Velocità massima: media 3%, caso singolo 5% fino a 20 nodi, 45° entro 0,02 nodi | **passa** a parità di fiocco (peggio −2,6% di media, −3,6%). Nella tabella il Fiocco risulta «non passa» perché ci entra anche l'automatico nuovo, che lo rende più veloce |
| Con le vele giuste nessuna scuffia in più fino a 22 nodi | **non passa:** Deriva, 22 nodi e 75°, boma a 29° (era già sul filo: 60° di sbandamento). Tutti i bomi insieme: Deriva 200 → 200 su 3000, Fiocco 180 → 98. Con la scotta automatica 2 → 0, raffiche comprese. Le raffiche con la vela a mano non sono provate |
| Fiocco automatico entro il 3% da 45 a 75° fino a 22 nodi | passa fino a 20 nodi; **non passa** a 22 nodi e 60° (6,9%, era 17,3) |
| Rivali a 180° entro il 3% | **passa** (0,3%) |
| Strambate violente non in aumento | **passa** (599 → 4 e 1420 → 5) |

- **Metro cambiato dopo i primi numeri:** «strambata violenta» ora guarda il boma al passaggio, come fa il gioco per il giocatore; prima prendevo il massimo nel secondo precedente, e contava ogni strambata cazzata in fretta.
- **Boe sbagliate, Deriva:** nelle prime due misure 1 regata su 320 contro 7; rifatto su 320 regate nuove 6 contro 6. In tutto 7 contro 13 su 640: può essere il caso, non lo escludo. I due episodi guardati passo per passo erano di bolina, dove la modifica non agisce.
- **J3** non passa più (0,90 contro 1,03), come previsto: la fonte dell'1,03 è ancora da ritrovare.
- **Ripartenza in poppa con la randa a ferro:** a 180° e 8 nodi in 60 s non arriva a 2 nodi (prima 10 s). Viene dalla forza che va a zero quando il vento arriva dalla balumina: non ho una misura per quegli ultimi 10°.

**Restano:** riga 5 (rivali e automatica a 17° d'incidenza invece di circa 20), riga 6 (randa del Fiocco spenta con l'angolo morto della Deriva), J3.

## 16. Riga 5: la scotta di rivali e automatica (via di Ale già dato, 24 dicembre 2026; versione a parte dopo la 1.4.75)

**Misura** (`incidenza_scotta.txt`, barca 1.4.75, prua ferma, 6-18 nodi): randa a 20° d'incidenza invece di 17.

| Dal vento | Deriva | Fiocco |
|---|---|---|
| 45-60° | da +0,3 a −4,1% (peggio col vento forte) | da +0,3 a −1,7% |
| 75° | da −1,4 a +2,7% | da −2,5 a +1,0% |
| 90-120° | da **+4,9 a +11,3%** | da −1,3 a **+8,7%** |
| 135-150° | da 0 a +6,0% | da 0 a +4,3% |

Oltre 20° si torna a perdere (a 21,5° quasi sempre peggio). Scuffie con raffica del 25% fino a 22 nodi: 0 su 30 con ogni valore.

- **Modifica:** 17° fino a 60° apparenti, 20° da 80° in su, passaggio liscio in mezzo (60 e 80 sono ipotesi nostre). In `sheetFor` (rivali), `autoSheet` (scotta automatica) e nella tabella della rotta se serve. L'errore personale dei rivali resta.
- **Soglie:** di bolina nessun cambio (entro 0,02 nodi a 45°); fra 90 e 120° almeno +3% di media nella Deriva e +2% nel Fiocco; scuffie, contatti e boe sbagliate dei rivali non in aumento, stessi semi, 6 barche; il consiglio del pannello non contraddice l'automatica; medaglie col pilota sempre raggiungibili.
- **Rischio:** al traverso i rivali tengono la randa giusta e vanno più forte (5-11% nella Deriva), quindi chi regola a mano perde un vantaggio; nei percorsi a bastone cambia poco. **Non è una scelta di difficoltà** (l'avevo scritta così, sbagliando): la barca è la stessa per tutti, è un difetto di guida.

**Aggiunta del 24 dicembre, sera, prima di misurare i rivali** (`incidenza_passaggio.txt`, `incidenza_errori.txt`):
- **Passaggio cambiato dopo una prova: 17° fino a 45° apparenti, 20° da 60°.** Quello scritto sopra (60-80) partiva tardi: a 90° dal vento l'apparente è circa 57° e non cambiava niente. Senza errore, media a 90-120°: Deriva +3,8% con 60-80, **+6,7% con 45-60**; Fiocco +2,0 e **+3,8%**. A 45-60° dal vento identico a prima. Scuffie con raffica 0 su 105.
- **Correzione di quanto detto ad Ale:** i rivali non guadagnano il 5-11%. Il loro errore va nei due versi: chi teneva la randa un po' più cazzata era già vicino al meglio. In media fra 75 e 135° gli esperti guadagnano circa il 3% (Deriva) e l'1,6% (Fiocco), i principianti il 2% e l'1%; chi sbaglia di 6° verso il cazzato perde circa il 3%. Il 5-11% vale per chi non ha errore, cioè per la scotta automatica.
- **Dopo la revisione indipendente** (`incidenza_limite.txt`): nel Fiocco, con l'equipaggio al limite, 20° sono troppi (a 22 nodi e 90° fino al 2,7% in meno: la media sopra lo nascondeva). Perciò nel Fiocco i 3° in più spariscono fra appiattimento 1 e 0,8. Contro i 17° fissi, 42 casi per barca da 6 a 22 nodi: Deriva +3,7% di media, peggiore −0,1%; Fiocco +2,2%, peggiore 0,0%. Scuffie con raffica 0 su 40. La Deriva resta a 20°: togliere i 3° anche lì faceva perdere fino al 5%.
- **Limiti trovati dal revisore:** nei tornei l'errore dei rivali arriva a 9°, non a 6; fra 90 e 135° circa il 30% dei principianti diventa più lento (42% nel Fiocco a 90°).
- **Soglie per i rivali, scritte prima di misurare** (160 regate a coppie per barca, 6 barche, 6-10-14-18 nodi, semi mai usati): scuffie, contatti, boe sbagliate e strambate a boma aperto **non passano** se la fascia al 95% sta tutta sopra lo zero. Se l'aumento è oltre il 10% ma la fascia tocca lo zero, si rifà su altrettante regate nuove e **vale il totale**: non passa se nel totale resta oltre il 10%. Dove i casi sono meno di 30 vale il numero: al più 8 in più. Tempo d'arrivo mediano: non più lento dello 0,5% a nessun vento, e nel complesso più svelto (se no non serve).

**Esito di V1 (24 dicembre, sera; giri Misura 51652732555 e 51654692297, 360 regate a coppie per barca; `misura_v1.txt`, `misura_v1b.txt`):**
- **Rivali: non passa, restano a 17°.** Tempo d'arrivo in tutto −0,10% (Deriva, fascia −0,38/+0,20) e −0,01% (Fiocco): nessun guadagno. Deriva a 18 nodi +1,04%, oltre il limite. Contatti 544 → 567 e 347 → 358, scuffie 297 → 260 e 10 → 5, boe sbagliate 8 → 13 e 11 → 14: dentro. Perché: l'errore dei rivali va nei due versi e nei percorsi a bastone il traverso si usa poco.
- **Errore di Claude:** il primo giro è partito coi venti sbagliati (6-14 invece di 6-10-14-18); rifatto coi venti scritti su semi nuovi.
- **Scotta automatica: si corregge,** perché non ha un errore suo: +3,7% di media nella Deriva e +2,2% nel Fiocco fra 60 e 135°, mai più lenta di oltre lo 0,1%.

## 17. Elenco da chiudere: vele e venti (Ale, 24 dicembre 2026: «sessioni solo per aggiustare queste vele e venti»)

Si prende la prima riga aperta; una versione per ogni cambio della barca o della guida, soglie scritte prima. Ordine di Claude: prima ciò che è già misurato, poi ciò che cambia la barca, poi ciò che manca di misura.

| # | Cosa | Stato |
|---|---|---|
| V1 | Randa di rivali e scotta automatica 3° troppo aperta | automatica nella 1.4.76; rivali: provato, non serve (§16) |
| V2 | Randa del Fiocco spenta fra 19 e 26° apparenti invece di 12-19 (F212) | **nel gioco nella 1.4.81 (§26-28)**; una casella della mappa peggiora a 20 nodi |
| V3 | Vicino all'angolo morto la vela si spegne di colpo (0,37 in un grado a 24°) | **chiusa senza cambiare (§28):** nessuna fonte per la Deriva; nel Fiocco cambia con V2 |
| V4 | Vela tutta mollata al traverso: spinge 0,12 | Deriva: resta 0,12, semplificazione dichiarata. Fiocco: **difetto trovato e corretto, V15, 1.4.81 (§27-28)**; al traverso solo ridotto |
| V5 | Deriva a 22 nodi e 75°: scuffia col boma a 29°; fiocco automatico a 22 nodi e 60° (6,9%) | **chiusa (§28):** la Deriva non scuffia più col boma migliore; fiocco automatico giusto fino a 20 nodi, a 22 perde l'8-11% |
| V6 | Fiocco regolato male: quanto rallenta; a 45° e 16 nodi il fiocco a 80° va 0,15 nodi più forte dell'automatico | **chiusa (§28):** misurata, nessuna fonte diretta |
| V7 | Poppa: fonte di J3 (randa e fiocco dallo stesso lato, 1,03); Fiocco più lento della Deriva | **chiusa (§28):** l'1,03 era un punto dello spinnaker |
| V8 | Mai provati: sotto 4 e sopra 22 nodi; farfalla col fiocco a mano; raffiche con le vele a mano; manovre | **chiusa (§25, §28)** raffiche col timone, orzate e poggiate; onde alla voce 88 |
| V10 | I rivali lascano troppo tardi in raffica | §20, in misura |
| V11 | **Strambata (dubbio di Ale, 24 dic): il colpo del boma c'è solo per il giocatore** (`js/gioco.js:1015`), i rivali non ce l'hanno: 0-2 scuffie su 4407 e 19825 strambate. Giocatore a boma aperto: 41° a 10 nodi, scuffia sempre da 14 (`strambata_scuffia.txt`). Inoltre col boma a 45° o meno non succede mai niente fino a 20 nodi, anche in raffica, e a 45° c'è uno scalino netto: tutto o niente | **Fatto nella 1.4.77 (§21).** Il «dopo strambata» c'è già: uscendo al traverso con la vela ferma a 15° la Deriva arriva a 45° a 18 nodi e 53° a 20, 9 scuffie su 54; lascando subito nessuna (`dopo_strambata.txt`, F237). Resta lo scalino a 45° |
| V12 | A 18 nodi i rivali della Deriva si rovesciano dopo l'arrivo (179 su 160 regate) | **chiusa: Ale, 25 dic, non conta per il gioco** |
| V13 | **I rivali muovono la scotta troppo in fretta** (revisore): da tutta aperta a 45° circa mezzo secondo, il giocatore 2 s. Per questo non strambano mai a vela aperta | dopo V11 |
| V14 | **Il colpo del boma non dipende da come si esce né dalla velocità.** F239 (video, dal riassunto mandato da Ale): uscendo subito quasi al traverso a vela mollata, la vela va in bandiera e la barca non si rovescia. Nel gioco è uguale: a 14 nodi Deriva 9 scuffie su 9 in tutti e due i casi, Fiocco 6 su 9 . **Differenza trovata (25 dic):** nel video il boma passa con la prua già quasi al traverso sulle nuove mure, e per questo la vela si trova in bandiera; nel gioco passa subito dopo la poppa, a circa 158° dal vento, dove la vela prende in pieno. Da provare: il colpo dipende da quanto la vela è in pressione dopo il passaggio (angolo della vela col vento apparente) e quindi anche dalla velocità della barca (F237, F239, F242). **F242 contraddice il gioco:** col vento forte un Laser stramba senza cazzare, veloce e piatto; nel gioco a vela aperta da 14 nodi scuffia sempre, qualunque sia la velocità. Due casi da riprodurre: F239, boma che passa quasi al traverso con la scotta mollata; F240, boma che passa vicino alla poppa dopo una sola bracciata di scotta: oggi oltre i 45° di boma il colpo è sempre intero, qualche grado in meno non cambia niente | dopo V13; insieme allo scalino a 45°. Due video concordi (F239, F240) ma senza misure: prima cercare le forze misurate (`LIBRERIA.md`) |
| V9 | Ripartenza in poppa con la randa a ferro (a 180° e 8 nodi non arriva a 2 nodi in 60 s) | **chiusa senza cambiare (§28):** nessun difetto visto, non verificato con misure |

## 18. V2: la randa del Fiocco vicino al vento (24 dicembre 2026; insieme alla scotta automatica, 1.4.76)

- **Causa:** `V84.a1 = 19` è uno solo per le due barche; il Fiocco ha già il suo angolo morto (`luffA0` 12°) ma vale solo per il fiocco. La randa resta spenta fino a 19° e porta del tutto a 26.
- **Banco** (`randa_angolo_morto.txt`, visto prima di scrivere le soglie): con 12-19° la forza a 20° apparenti va da 0,00/0,43 a **0,23/1,24** (spinta/lato; F212 0,19/1,25); a 25-40° cambia al più 0,05. La bolina migliore da 3 a 10 m/s è identica: sta a 26-34° apparenti.
- **Modifica:** `a1` preso dalla barca (Fiocco 12; `w1` resta 7 per tutte e due), Deriva invariata al bit.
- **Soglie:** J2 a 20° entro 0,10 e 0,15; bolina migliore entro 0,02 nodi; Deriva identica (`impronta1b`, `polare`); virate del Fiocco: velocità minima e tempo nella fascia dei banchi della 200, scuffie in virata non in aumento (stesso banco, raffiche a 16-22 nodi); barca ferma a 45° con le vele mollate: non va avanti; rivali: come §16.
- **Rischi:** virando le vele si riempiono prima, più sbandamento all'uscita; chi stringe troppo perde meno di oggi, quindi l'errore «troppo stretto» si sente meno; filetti e testo «sgonfia» già a 12° (`luffBarca`), ora coerenti.

**Banchi e revisione di V2 (24 dicembre, sera; codice ancora in una copia):**
- Passano: J2 a 20°, bolina migliore uguale, Deriva identica al bit, virate (G3 20 su 20, minimo 2,96 → 3,06 nodi, tempo perso mediano 1,2 → 1,1 s), ferma a vele mollate come prima.
- **Non passa «scuffie in virata non in aumento»:** con la scotta automatica 0 → 0 su 864, ma con **randa e fiocco tutti e due a ferro** in raffica il revisore trova 46 → 56 su 250 (13-20 nodi); col fiocco automatico no (3 → 3, 4 → 2, 1 → 0). Il mio banco lascava da solo e non poteva vederlo. Un angolo intermedio (14 o 16°) non aiuta. Si tiene 12°, perché è la forza misurata da F212, e si dichiara.
- Rivali del Fiocco in raffica a 22 nodi: 143 → 151 scuffie su 264 virate, fino a 20 nodi pari. Da misurare in regata.
- **Misura dei rivali, V2 da sola (giro 51657223783, 160 regate del Fiocco, semi 219481-520, `misura_v2.txt`): non passa.** Boe sbagliate **4 → 19** (limite: 8 in più); scuffie 10 → 15, contatti 153 → 161, fra rivali 87 → 99 (+13,8%, fascia −14/+50: da rifare); arrivo a 18 nodi +0,88%, oltre il limite di 0,5 (fascia −0,01/+1,71).
- **Causa delle boe** (`boa_bloccata.py`): due rivali su 800, a 18 nodi, 11 e 7 giri in tondo sotto la boa di disimpegno, mai arrivati. È il difetto della 218, corretto nella 1.4.74 solo per 24 barche (`DIS218`): la vela nuova cambia soltanto chi ci capita. Acceso per tutto il Fiocco, le due regate finiscono (890 e 887 s), 0 boe sbagliate, le altre barche come prima.
- **Regola della conferma, scritta prima** (V2 più il rimedio della boa, 320 regate nuove, semi 219521-600, stessi venti): valgono le soglie del §16 su queste regate; per contatti fra rivali e arrivo a 18 nodi vale il totale dei due giri. Nessun rivale che non arriva in più di oggi. Se non passa, V2 non entra e il rimedio della boa si misura da solo.
- **Conferma (giro 51658844536, 320 regate, `misura_v2b.txt`): non passa per le scuffie.** 13 → 22 (limite 8 in più); nel totale 23 → 37, fascia +4/+161%: effetto vero, quasi tutto a 18 nodi, virando o stretti al vento vicino alle boe. Tutto il resto passa: boe sbagliate 26 → 15, contatti 304 → 326, fra rivali nel totale +8,6%, arrivo a 18 nodi nel totale +0,45%, arrivati 1599 → 1600. **V2 non entra finché i rivali non lascano meglio (§20).**

## 19. V8: venti e casi mai provati (attese scritte prima di misurare, 24 dicembre 2026)

Barca della patch 1.4.76, prua ferma. Le soglie sono attese nostre; fonti dirette non ne ho.

| # | Attesa | Passa se |
|---|---|---|
| E1 | Vento debole, 2 e 3 nodi: la barca va in proporzione al vento | velocità divisa per il vento, contro quella a 6 nodi: fra 0,8 e 1,25, da 60 a 150° |
| E2 | Vento forte, 24-30 nodi: niente numeri assurdi | fra 90 e 150° con le vele migliori la velocità non cala di oltre il 10% rispetto a 22 nodi e non supera 22 nodi; a 45° non cresce di oltre il 10% |
| E3 | Vento forte: più si sale, più posizioni della randa fanno scuffiare | posizioni che scuffiano mai in calo di oltre 2 su 20 passando a un vento più forte |
| E4 | Farfalla: la posizione della scotta del fiocco non conta (è sul tangone) | velocità uguale entro l'1% a 165-180° |
| E5 | Raffica del 35% con le vele a mano ferme sul meglio: fino a 12 nodi di base non si scuffia | 0 scuffie |
| E6 | Dove tenendo le vele ferme si scuffia, lascare la randa di 25° entro 1 s salva | almeno il 90% dei casi |
| E7 | In raffica cazzare di 15° è peggio che stare fermi | scuffie non meno che tenendo ferme |

**Esito** (`casi_mai_provati.txt`):
- **Passano** E1 (2-3 nodi, le due barche), E3, E4, E5, E7; E2 nel Fiocco; E6 nel Fiocco, ma con 2 casi soli.
- **E2 non passa nella Deriva:** a 90° e 30 nodi −16% rispetto a 22 nodi. Causa vista: le posizioni che andrebbero più forte scuffiano (13 su 20) e resta la randa molto aperta. Non si corregge: è quello che fa il vento troppo forte. A 45° la Deriva da 28 nodi quasi si ferma (2 nodi).
- **E6 nella Deriva non è misurato:** 0 casi. A prua ferma una raffica del 35% non fa scuffiare nessuno fino a 20 nodi: in regata si scuffia perché la barca gira. Per provarlo serve il timone.
- **Restano in V8:** raffiche a vele a mano **col timone**, orzate e poggiate. Il vento sopra i 25 nodi circa nel gioco non capita (prove fino a 15 nodi, raffiche forti fino a +65%).

## 20. V10: i rivali lascano troppo tardi e tutto insieme (24 dicembre 2026)

- **Causa:** `js/regate.js` apre la randa di 15° in un colpo quando lo sbandamento supera 22°. In virata e in poggiata con raffica è tardi. (La regola nuova non lasca di più: fra 22 e 25° apre meno di prima; guadagna perché comincia da 15°.)
- **Banco** (`virate_rivali.txt`, 300 manovre per vento, raffiche 15-50%, errori dei rivali): da 15° di sbandamento, un grado e mezzo di boma in più per ogni grado (0,02 di scotta). Scuffie, oggi → nuova: Deriva in virata a 16-18-20 nodi 43 → 3, 163 → 46, 285 → 163; in poggiata a 18-20 nodi 111 → 0, 276 → 93; Fiocco a 22 nodi 191 → 5. Costo nella stessa prova di virata con raffica (non di bolina, come avevo scritto): Fiocco al più 0,3% fino a 18 nodi; Deriva 0,9% a 14, 2,1% a 16, 3,8% a 18. Di bolina col vento costante il revisore trova zero. Tutti gli errori della scotta sono da principianti.
- **Realismo:** lascare man mano che la barca sbanda è quello che le lezioni già insegnano. Soglia e quantità sono numeri nostri.
- **Misura:** stessi semi mai usati (219601-640), 160 regate per barca, 6-10-14-18 nodi. Versione A: 1.4.75 più lasco e rimedio della boa, due barche. Versione B: A più V2, solo Fiocco.
- **Soglie, scritte prima.** A contro il gioco: scuffie della Deriva almeno −30%, del Fiocco non in aumento; contatti, boe sbagliate e strambate a boma aperto con la regola del §16; arrivo mediano non più lento dello 0,5% a 6, 10 e 14 nodi e dell'1% a 18. B contro A: scuffie e boe sbagliate al più 8 in più, contatti con la regola del §16, arrivo entro lo 0,5% a ogni vento (V2 corregge una forza: non deve far arrivare prima). Chi non passa non entra; si rifà una volta sola, dove il §16 lo prevede.

**Primo esito (giri 51663200096 e 51663218238, `misura_v10.txt`):**
- **A, Fiocco: passa tutto.** Scuffie 6 → 0, contatti 174 → 153, boe sbagliate 15 → 8.
- **A, Deriva:** scuffie **284 → 77** (−73%), arrivati 753 → 799 su 800, arrivo a 18 nodi −1,64%, boe sbagliate 35 → 34. **Contatti fra rivali 164 → 192 (+17,1%, fascia −2,7/+42,7): da rifare** su 160 regate nuove (semi 219641-680), vale il totale. In tutto i contatti sono 272 → 288.
- **B contro A (V2): non passa.** Arrivo a 18 nodi +0,68% (limite 0,5; nei due giri prima +0,88 e +0,27). Scuffie 0 → 2 e boe 8 → 9 dentro il limite; contatti fra rivali 85 → 96. **V2 resta fuori dalla 1.4.76.** Rigirata insieme alla conferma solo per avere più dati.

**Revisione di V10 (24 dicembre, sera):**
- **Errore di Claude: «284 → 77» comprende le barche già arrivate** (179 → 37). Scuffie **in gara 88 → 33** (−62%), virando 46 → 6; prima del via 16 → 7. La soglia (−30%) passa comunque. Lo stesso conto era sbagliato per V1 e V2; il verso non cambia (V2 in gara 10 → 16 e 5 → 9). Lo strumento ora li separa.
- **Contatti fra rivali della Deriva:** l'aumento sta tutto a 18 nodi dopo il via (19 → 55); fino a 14 nodi 128 → 118. Motivo meccanico: a 18 nodi si ritiravano 46 rivali su 200, ora nessuno, quindi ci sono più barche e più vicine.
- Nella Deriva la virata in raffica è più lenta a 18 nodi (minimo 2,62 → 1,75 nodi); nessuna fallisce.
- **Nuovo, V12:** dopo l'arrivo a 18 nodi molti rivali della Deriva si rovesciano. Causa non cercata.

**Conferma di V10 (giri 51666141090 e 51666162194, semi 219641-680; totale 320 regate per barca, `misura_v10b.txt`): PASSA, entra nella 1.4.76.**

| Totale | Deriva, oggi → nuovo | Fiocco, oggi → nuovo |
|---|---|---|
| Scuffie in gara | 217 → 71 | 7 → 1 |
| Scuffie dopo l'arrivo | 388 → 75 | 2 → 0 |
| Contatti fra rivali | 347 → 356 (+2,6%) | 207 → 194 |
| Boe sbagliate | 39 → 37 | 18 → 15 |
| Arrivati su 1600 | 1513 → 1598 | 1599 → 1600 |
| Arrivo a 18 nodi | −2,13% | +0,37% |

A 6, 10 e 14 nodi l'arrivo cambia al più dello 0,23%.

**V2 sopra V10, totale:** scuffie 1 → 6, boe 15 → 17, contatti fra rivali 194 → 185, arrivo entro 0,4% a ogni vento. Il totale starebbe nei limiti, ma il primo giro non era passato e avevo già scritto che restava fuori: **non entra nella 1.4.76**. Per farla entrare serve una prova nuova, con soglie scritte prima e semi mai usati, sopra la 1.4.76.

## 21. V11: il colpo del boma in strambata anche ai rivali (24 dicembre 2026)

- **Modifica:** una funzione sola (`colpoBoma`) per giocatore e rivali, con le regole del giocatore: scatta quando il boma passa col vento da dietro e la scotta lascia andare il boma oltre 45°; velocità × 0,55 e la stessa spinta di sbandamento. Ai rivali senza numeri a caso (forza media, 1,05), così il resto della regata non si sposta.
- **Attesa:** effetto piccolo. Le strambate dei rivali a boma aperto sono 2 su 8633 nella Deriva e 13 su 13204 nel Fiocco (6 barche); in più i giri di penalità, dove il boma passa oltre i 45° (revisore).
- **Misura:** contro la 1.4.76, 160 regate per barca, semi mai usati (219681-720), 6-10-14-18 nodi, più 80 con i giri di penalità.
- **Soglie, scritte prima:** scuffie in gara al più 8 in più per barca; contatti, boe sbagliate e arrivi come al §20 (A). Controprova: strambando a boma aperto a 14 nodi il rivale scuffia come il giocatore. Se le scuffie salgono nei giri di penalità, i rivali devono cazzare anche lì: non si toglie il colpo.
- **Resta fuori:** lo scalino a 45° (tutto o niente). Nessuna misura trovata: è un'ipotesi del gioco, da dichiarare.

**Primo esito di V11 (giri 51701554744 e 51701572351, `misura_v11.txt`): da solo il colpo non passa.**
- Regate normali, 160 per barca: scuffie in gara Deriva 31 → 32, Fiocco 0 → 0; il resto quasi identico.
- **Con i giri di penalità, 80 per barca: scuffie in gara Deriva 33 → 367, Fiocco 0 → 264**; (**sono minimi:** lo strumento teneva il dettaglio di 6 scuffie per barca, l'ha visto il revisore; ora 200); arrivati su 400: 400 → 340 e 399 → 359. In tutto 54 → 3077 e 0 → 1893: i rivali girano a vela aperta (250 e 127 strambate col boma oltre 45° già oggi), si rovesciano, perdono il giro e lo rifanno. Era il caso previsto sopra.

**Seconda versione (`colpo-rivali-2.patch`):** nei giri di penalità la stessa strambata controllata del resto della regata (cazzano e passano quando il boma è rientrato). Prova piccola, 1 seme a 14 e 18 nodi: a 18 nodi scuffie Deriva 53 → 1 (oggi 4), Fiocco 49 → 0.

**Soglie, scritte prima della misura, contro la 1.4.76:** semi mai usati, giri di penalità 219721-740 (80 regate per barca), regate normali 219721-760 (160 per barca). Scuffie in gara al più 8 in più per barca in tutte e due le misure; coi giri le strambate a boma aperto almeno −80%, arrivati non meno dell'1%, contatti e boe sbagliate con la regola del §16, arrivo mediano entro l'1% a ogni vento.

**Revisione di V11 (25 dicembre):** niente che blocchi. Condizione del colpo uguale a quella del giocatore in 302 casi su 302; giocatore identico in navigazione libera, numeri a caso compresi (6 prove, 18 strambate violente); nei giri nessun blocco su 72, 0 strambate a boma aperto, due giri durano 1-2 s in più. I rivali prendono sempre un colpo medio (1,05), il giocatore da 0,85 a 1,25. Trovato V13 (§17).

**Esito della seconda versione (giri 51703989523 e 51704005647, `misura_v11b.txt`): non passa per le boe della Deriva coi giri di penalità, 1 → 15** (limite 8 in più). Il resto passa: scuffie in gara coi giri Deriva 25 → 28, Fiocco 0 → 0; regate normali 42 → 42 e 0 → 0; strambate a boma aperto coi giri 231 → 3 e 138 → 2; arrivati 399 → 398 e 399 → 400; arrivi uguali.
- **Causa trovata:** 12 delle 15 sono di un solo rivale (seme 219725, 18 nodi) che gira in tondo sotto la boa di disimpegno: il difetto corretto nel Fiocco e lasciato aperto nella Deriva. Col rimedio esteso alla Deriva: 12 → 0, e arriva (997 s).

**Terza versione (`colpo-rivali-3.patch`): la seconda più il rimedio della boa di disimpegno anche nella Deriva.** Cambia la guida della Deriva in tutte le regate con quella boa.
- **Soglie, scritte prima, contro la 1.4.76** (solo Deriva: il Fiocco è uguale alla seconda versione, che è passata): semi mai usati 219801-840, 160 regate coi giri e 160 senza. Scuffie in gara al più 8 in più in ciascuna; boe sbagliate non in aumento; contatti con la regola del §16; arrivati non in calo oltre l'1%; arrivo mediano entro l'1% a ogni vento.

**Esito della terza versione (giri 51706688156 e 51706703029, `misura_v11c.txt`, 160 regate ciascuno): entra nella 1.4.77, con una riga da dichiarare.**

| Deriva | Coi giri, oggi → nuovo | Senza giri, oggi → nuovo |
|---|---|---|
| Scuffie in gara | 42 → 37 | 37 → 34 |
| Strambate a boma aperto | 425 → 3 | 1 → 1 |
| Boe sbagliate | **2 → 5** | 28 → 4 |
| Contatti fra rivali | 149 → 155 (+4,0%) | 171 → 170 |
| Arrivati su 800 | 800 → 800 | 798 → 800 |

Arrivo mediano uguale a ogni vento. **Da dichiarare:** avevo scritto «boe sbagliate non in aumento» in ciascuna misura, e coi giri sono 3 in più: presa alla lettera quella riga non passa. Entra lo stesso perché nelle due misure insieme calano da 30 a 9 e 3 casi stanno nel limite del §16 (8). È una scelta fatta dopo aver visto i numeri.

## 22. La mappa delle manovre (Ale, 25 dicembre 2026)

Strumento per Claude, fuori dal gioco: `sperimentale/manovre/`. Fa fare al codice vero (giocatore con `simulate()`, rivali con `stepAI()`) 23 manovre con 13 venti, da 2 a 30 nodi, con le due barche: 936 caselle, 3744 prove, circa 80 s. `node sperimentale/manovre/prova.js` confronta con `base.json`; `--contro cartella` con un'altra versione; `--pagina file.html` scrive la pagina con la mappa e l'animazione (la versione didattica nel menu può aspettare).

- **Due revisioni** (la sesta e la settima): prima i rivali erano imitati; poi la bolina dei rivali non era quella scritta e la prima prova di ogni processo era diversa. Corretto. I due difetti messi apposta che ancora sfuggivano (soglia del colpo per il giocatore, colpo tolto ai rivali) ora cambiano 26 caselle ciascuno; dritta e sinistra uguali in tutte le caselle confrontate.
- **Limiti:** una barca sola, vento uniforme con una raffica di 5 s; niente boe, onde, ombra; bolina dei rivali fissa a 47°; il timoniere del giocatore è nostro. Dice come si comporta il gioco, non se è giusto. Le correzioni dopo la settima revisione non sono state riviste.
- **Da guardare:** giri di penalità dei rivali della Deriva, 57° di sbandamento a 20 nodi; virata della Deriva a 22 nodi in su, dove un esperto di Laser vira ancora con 25-30 (`SCHEDATURA-FONTI.md`).
- **Ordine dopo la 1.4.77:** V14 passa davanti a V13 (F237, F239, F242).

## 23. V14: il colpo del boma dipende dalla velocità e da quanto è aperta la vela (25 dicembre 2026, attese scritte prima del codice)

**Oggi:** oltre 45° di boma il colpo è intero, sotto non c'è; la forza dipende solo dal vento vero. **Le fonti:** più la barca va forte, meno la vela tira quando passa (F237, F239, F242); bastano alcuni gradi di scotta recuperati per una botta minore (F240); un Laser stramba col vento forte senza cazzare, se veloce (F242). Nessuna dà misure.

**Modello più semplice:** `colpo = oggi x g`, con al posto del vento vero il **vento apparente diviso 0,59**, e `g = (boma - 45) / (massimo - 45)`, da 0 a 1; anche la perdita di velocità (oggi 45%) si moltiplica per `g`. Lo 0,59 non è una fonte: è il rapporto fra apparente e vero che le barche del gioco hanno a 160° alla loro velocità normale (velocità prima di strambare nella mappa: 4,6 nodi con 10, 6 con 14, 8,9 con 20), così chi stramba a velocità normale prende lo stesso colpo di oggi. Esponente 1,6 e forza 260 restano. «Strambata violenta» si dice e si conta con `g` da 0,25 in su (boma oltre 55°): ipotesi nostra.

**Attese** (mappa delle manovre, 3 varianti, Deriva e Fiocco, 6-20 nodi; poi 9 varianti):

| | Attesa |
|---|---|
| A1 | Strambata a vela aperta a velocità normale: sbandamento entro 6° da oggi dove non si scuffia, stessi voti fino a 20 nodi salvo una casella per barca |
| A2 | Partendo lenti (metà velocità): sbandamento maggiore che a velocità normale a ogni vento da 6 a 10 nodi |
| A3 | Partendo veloci (+25%, uscendo da una raffica): a 12 nodi scuffie meno che a velocità normale. **Riportato, non soglia:** quante ne restano a 14-18 (F242 vorrebbe poche) |
| A4 | Boma a 50, 60, 70, 85°: sbandamento crescente senza scalini, a 10 nodi mai più di 15° fra un passo e il successivo |
| A5 | Strambata controllata e tutte le altre manovre: identiche |
| A6 | In regata (rivali): scuffie in gara e contatti non peggio di oggi oltre il 10%, perché strambano già a vela cazzata |

**Resta fuori, dichiarato:** la strambata di salvataggio di F239, dove il boma passa quasi al traverso: nel gioco passa a circa 158° e servirebbe cambiare `BOOM_ISTERESI`. **Rischio:** le lezioni che chiedono una strambata violenta (5.7).

**Prime misure** (prima patch, sostituita da `v14b.patch`; 9 varianti, 6-20 nodi). **Cambiato dopo aver visto i numeri, dichiarato:** lo 0,59 veniva dalle velocità della Deriva; col Fiocco, più lento in poppa, il colpo a velocità normale cresceva (10 nodi: 36 → 45°, A1 non passava). Ora è ricavato per ogni barca dalle sue velocità: 0,60 Deriva, 0,64 Fiocco.

- **A1 passa:** a 10 nodi Deriva 40,7 → 41,4°, Fiocco 35,9 → 37,8°; a 12 nodi scuffie Deriva 6 → 6 su 9, Fiocco 3 → 4.
- **A2 passa:** a metà velocità, a 10 nodi, 54° e 49° (oggi 41 e 36, come a velocità normale).
- **A3 passa di poco:** veloce a 12 nodi, scuffie Deriva 4 contro 6, Fiocco 3 contro 4. **A 14 nodi la Deriva scuffia ancora 9 su 9 e il Fiocco 6 su 9; da 16 tutti:** F242 non è riprodotta.
- **A4 non passa:** a 10 nodi Deriva 5, 14, 24, 41° col boma a 50, 60, 70, 85: l'ultimo passo è di 18° (Fiocco 16), limite 15. Lo scalino a 45° non c'è più.
- **Da fare:** A5, revisione, lezione 5.7, poi A6 in regata.

**Ottava revisione (25 dic): niente che blocchi nel codice.** Trovato: la taratura valeva solo a 8-10 nodi e a 14 il Fiocco a vela aperta passava da 6 a 9 scuffie su 9; la spinta di «lenta» e «veloce» quasi spariva prima del passaggio (+10% e −16%, non +25% e −50%), quindi A2 e A3 dicevano meno di quanto scritto; il messaggio di scuffia poteva sbagliare. A4: ogni 5° di boma i passi sono da 5 a 7°, non c'è uno scalino, ma la riga com'era scritta non passa. F242 non si raggiunge: in poppa le nostre barche fanno 8,6 nodi con 20, lontane dalla planata; resta fuori, dichiarata.

**Seconda versione, cambiata dopo aver visto i numeri:** rapporti presi a 12-14 nodi, 0,62 Deriva e 0,67 Fiocco; spinta data a 172° dal vento. **Conferma, scritta prima, su venti mai provati (9, 11, 13, 15 nodi, 9 varianti, 36 prove per riga):**
- B1: vela tutta aperta a velocità normale, scuffie entro 4 su 36 dalla 1.4.77 per ogni barca, e a 9 nodi sbandamento entro 5°.
- B2: lenta, più scuffie che a velocità normale; veloce, meno; per tutte e due le barche.
- B3: boma a 50, 60, 70, 85: scuffie che non calano mai aprendo.
- B4 (regata, `misura.yml`): scuffie in gara e contatti fra rivali non oltre il 10% sopra la 1.4.77; si riporta quanti colpi prendono i rivali.

**Esito della conferma** (`conferma_v14b.txt`): **B1 passa** (scuffie Deriva 18 e 18 su 36, Fiocco 15 e 15; a 9 nodi 32,9 → 30,2° e 29,3 → 27,8°). **B2 passa** (lenta 24 e 22, veloce 15 e 10). **B3 passa** (boma a 50, 60, 70, 85: 0, 0, 3, 18 Deriva; 0, 0, 3, 15 Fiocco). B4 in misura: semi 219901-940, 6-18 nodi, le due barche, senza e con i giri di penalità.

**B4 passa** (`misura_v14.txt`, giri 51736492271 e 51736495885, 320 regate per barca): scuffie in gara Deriva 69 → 69, Fiocco 3 → 2; contatti fra rivali 355 → 356 e 168 → 169. **Quasi a vuoto:** strambate dei rivali a vela aperta solo 2 (Deriva) e 16 (Fiocco).

**Difetto trovato prima di pubblicare** (giro 51736499672, `raddrizzata` rosso in un solo browser; ripetuto 60 volte: 14 fallimenti contro 0 della 1.4.77; trovato anche dal revisore). Chi si raddrizza dopo una scuffia sopravento cambia lato al boma da fermo, e il gioco lo contava come strambata a vela aperta. C'era già nella 1.4.77 (a 15 nodi il giocatore riscuffia); col vento apparente al posto del vero il colpo da fermi vale circa il doppio. Corretto: il boma va dal lato nuovo insieme alla prua. **La misura B4 è stata fatta senza questa correzione.** Patch da provare: `v14c.patch`.

## 24. V13: le mani dei rivali veloci come quelle del giocatore (25 dicembre 2026, attese scritte prima delle misure)

**Notato anche da Ale** guardando la mappa: con la stessa barca i rivali passano dove il giocatore scuffia. **Oggi:** la scotta dei rivali copre il 3 per uno al secondo di quello che manca (da aperta a metà in circa mezzo secondo), il giocatore 0,27 di corsa al secondo (2 s); la barra del rivale insegue con `react` da 3 a 5 al secondo, il giocatore la muove a 1,6 al secondo.

**Modello più semplice:** gli stessi conti di oggi, ma con un tetto alla velocità: 0,27 per la scotta e 1,6 per la barra, gli stessi numeri del giocatore. Niente costanti nuove (poi la patch tocca solo la scotta, vedi «Seconda versione»). Vale anche nelle previsioni (`startTime`, `glideY`, `fantasmi.js`), se no i rivali si aspettano manovre che non sanno fare.

**Attese** (mappa, poi regata 320 per barca, semi mai usati):
- C1: tempo di virata dei rivali a 10-18 nodi più vicino a quello del giocatore (oggi 2,0 contro 3,2 s Deriva, 1,8 contro 2,7 Fiocco): distanza almeno dimezzata.
- C2: scuffie in gara non oltre il 25% in più; contatti fra rivali non oltre il 5% in più; arrivati uguali entro 1%; boe sbagliate non oltre 5 in più per barca.
- C3: strambate a vela aperta sotto il 2% delle strambate: chi cazza più piano deve aspettare che il boma rientri, e la regola c'è già.
- C4: tempo d'arrivo entro il 2% (rivali un po' più lenti vanno bene, ma medaglie e record si basano su di loro).

Se C2 non passa: prima solo la scotta, poi solo la barra, per sapere quale delle due conta. **Alternativa**, da chiedere ad Ale perché è gusto: scotta del giocatore più veloce.

**Prima prova sulla mappa (3 varianti), e un errore di Claude trovato grazie ad Ale.** C1 **non passa**: con le mani del giocatore la virata dei rivali della Deriva a 14 nodi va da 2,0 a 2,2 s, non verso 3,2. La differenza veniva quasi tutta dal **pilota della mappa**, che per il giocatore non teneva la barra a fondo: corretto, 2,9 s; con la barra a 45° (Maiusc, come i rivali) 2,5 s. La C1 era quindi mal posta.
La scotta invece conta sullo **sbandamento**: dando al giocatore la scotta dei rivali, virata della Deriva a 20 nodi 45 → 31°, con raffica a 14 nodi 41 → 29°. Dando ai rivali la scotta del giocatore: Deriva, virata con raffica a 18 nodi da 0 a 2 scuffie su 3, e **due giri di penalità da 18 nodi in su quasi sempre scuffia**. La barra da sola cambia poco. Quindi C2 è a rischio nei giri: prima di misurare in regata serve che i rivali nei giri aspettino la scotta.

**Seconda versione** (`sperimentale/voce-219/v13.patch`, da applicare sopra la 1.4.78; provata solo sulla mappa). La barra resta com'è (da sola cambiava poco). Scotta dei rivali al più a 0,27 al secondo, anche nelle previsioni. **Nei giri di penalità la scotta si molla prima di poggiare:** le scuffie venivano dalla poggiata dopo la virata, con boma a 14-20°. Apertura almeno 0,40 della corsa, meno sotto gli 8 nodi di vento apparente e niente sotto 4. Scelta fra 0,25, 0,40 e 0,55, tutte senza scuffie: ipotesi nostra.

- **Giri** (9 prove per casella, Deriva, scuffie): 18 nodi oggi 0, solo scotta lenta 6, con questa 0; 22 nodi 6, 9, 0. Durano di più: a 10 nodi 20,7 → 25,3 s, a 18 17,6 → 19,7 s.
- **Mappa intera** (col 0,40 fisso, prima della correzione per il vento leggero): giocatore identico; rivali 23 voti peggiori e 9 migliori. Fino a 20 nodi peggiorano 7 caselle: orzata della Deriva a 18 e 20, virata con raffica della Deriva a 12 e 18 e del Fiocco a 16 e 18, giri del Fiocco a 4 (corretti dopo). La più seria: **Deriva, virata con raffica a 18 nodi, 2 scuffie su 3**.
- C1 com'era scritta non passa (era mal posta, vedi sopra). Sbandamento in virata, Deriva a 20 nodi: tu 46°, rivali da 40° a 46°.
- **Da misurare in regata, C2-C4, dopo la 1.4.78.** Le soglie restano quelle scritte sopra.
- **Osservazioni del revisore da provare prima della regata:** la scotta si molla già durante la virata e può togliere abbrivio: provare a mollarla solo da quando la prua ha passato il vento; contare i contatti prima e dopo il via (frenare aprendo la vela ora richiede oltre 3 s) e in poppa; C3 si conta sulle strambate.
- **Fonti nuove sulla virata (F244, F245, F246, con F243 e F247): in uscita la scotta si molla e si ricazza quando la barca torna dritta.** Quattro voci d'accordo, tutte di pratica; una sola dà un numero (25-38 cm di scotta), da non tradurre in gradi senza sapere i rinvii. Da provare, attese scritte prima: (a) sulla mappa, **giocatore** che molla la scotta appena la prua ha passato il vento e la ricazza sotto 15° di sbandamento: a 18-20 nodi, con e senza raffica, meno sbandamento di oggi (Deriva 43-58°) senza virare più lento di 0,5 s; (b) la stessa regola ai **rivali**, in virata e nei giri, al posto di «apertura 0,40 già durante la virata» (è anche l'osservazione del revisore). Se (a) non migliora, il motore va contro le fonti e si guarda perché. Nessun video risponde su giri di penalità, vele tutte mollate o raffica a metà virata: restano senza fonte.
- **Prova (a), fatta sulla mappa** (giocatore, 9 prove per casella, copia dello strumento, gioco non toccato; scotta aperta ad almeno 0,25 della corsa appena la prua ha passato il vento, ricazzata quando lo sbandamento, salito oltre 15°, torna sotto, al più dopo 3 s). Sbandamento massimo prima → dopo: Deriva 14 nodi 31 → 19°, 18 nodi 43 → 21°, 20 nodi 46 → 25°; con raffica 14 nodi 45 → 21°, 18 nodi 55 → 28°, 20 nodi 45 → 42°; Fiocco 20 nodi 28 → 20°, con raffica 29 → 23°. Tempo di virata mai più lento di 0,1 s. **L'attesa passa dai 14 ai 20 nodi, tranne la Deriva a 20 con raffica** (scuffie 2 → 3 su 9, tempo più corto). Prezzo: velocità minima più bassa, al più di 0,6 nodi fino ai 20. Con 0,40 sbanda di più e frena di più: 0,25 è meglio. **Il motore risponde come dicono F243-F246.** Quindi la virata che sbanda tanto veniva anche dal pilota della mappa e dalla scotta automatica, che in uscita non mollano. Da fare in V13: prova (b), rivali con 0,25 da quando la prua ha passato il vento; poi decidere se insegnarlo in una lezione e alla scotta automatica.

**Prova (b), fatta sulla mappa** (`v13b.patch`, che sostituisce `v13.patch`; gioco non toccato). Regola uguale alla prova (a), in virata e nei giri: scotta ad almeno 0,25 da quando la prua ha passato il vento, finché lo sbandamento, salito oltre 15°, non torna sotto, al più 3 s; meno sotto gli 8 nodi di vento apparente. «Aperta fino alla fine della poggiata» non cambia quasi niente e resta fuori.

**Errore di Claude, trovato dal revisore prima della regata:** nella prima stesura lo sbandamento era senza segno. Appena passata la prua la Deriva sbanda ancora dal lato vecchio, e la regola si spegneva dopo circa 1 s. Corretto; la tabella è della versione corretta. 9 prove per casella, rivali:

| | Oggi | `v13.patch` (0,40) | `v13b.patch` |
|---|---|---|---|
| Deriva, virata a 14, 18, 20 nodi, sbandamento | 28, 36, 40° | 29, 39, 46° | **20, 25, 26°** |
| Deriva, virata con raffica a 14, 18, 20 nodi, sbandamento | 39, 50, 43° | 44, 60, 47° | **26, 28, 32°** |
| le stesse, scuffie | 0, 0, 2 | 0, 5, 3 | **0, 0, 0** |
| Deriva, due giri a 18 nodi, sbandamento | 48° | 21° | 37° |
| Deriva, due giri a 22 nodi, scuffie | 6 | 0 | 0 |
| Deriva, due giri a 18 nodi, durata | 17,6 s | 19,7 s | 20,0 s |
| Fiocco, virata con raffica a 20 nodi, sbandamento | 38° | 44° | 25° |

- **Mappa intera** (3 prove per casella): giocatore identico; rivali 18 voti peggiori e 15 migliori (`v13.patch`: 23 e 9). Fino a 20 nodi peggiorano solo due caselle, l'orzata della Deriva a 18 e 20 nodi (32 → 39° e 35 → 42°, nessuna scuffia): viene dalle mani lente, non dalla regola nuova.
- **Da dichiarare:** i rivali strambano circa 1,5 s più tardi, a ogni vento; si fermano in 1,6 m in più (Deriva) e 2,8 (Fiocco) a 14 nodi. `uFr` e `FR_T` (`js/regate.js`) restano tarate sulla scotta veloce: da rifare solo se i contatti salgono. Il revisore, su 20 partenze della Deriva, ha contato contatti fra rivali 8 → 16: troppo poche per dirlo, da guardare.

**Misura in regata, scritta prima di lanciarla:** `v13b.patch` contro la 1.4.78, semi mai usati 222101-140, 6-10-14-18 nodi, le due barche, senza e con i giri di penalità: 320 regate per barca. Soglie C2-C4 qui sopra, invariate, sulle due misure insieme.
- **Come si legge:** passa se il numero sta nella soglia e la fascia del 95% non la supera. Se il numero ci sta ma la fascia la supera, «non si sa»: si aggiungono una volta sola i semi 222141-180 e si decide sul totale, col solo numero, dichiarando la fascia. Se il numero supera la soglia, non passa.
- **Solo riportati:** contatti prima del via, dopo e in poppa; sbandamento e velocità dopo ogni virata; non partiti a 30 s; tempo per scontare i giri; squalificati; e a parte 22 nodi coi giri, 40 regate per barca, stessi semi.

**Esito, primi 40 semi** (`misura_v13b.txt`, giri 51772711553 e 51772723962, 320 regate per barca):

| | Soglia | Deriva | Fiocco |
|---|---|---|---|
| Scuffie in gara | +25% | 87 → 38, **passa** | 1 → 2 (un caso) |
| Contatti fra rivali | +5% | 349 → 325, −6,9% [−19, +6]: **non si sa** | 172 → 189, **+9,9%** [−17, +43]: **non passa** |
| Boe sbagliate | +5 casi | 15 → 6, passa | 14 → 10, passa |
| Arrivati | 1% | 1599 → 1597, passa | 1600 → 1599, passa |
| C3, strambate a vela aperta | 2% | 0, passa | 2 su 13062, passa |
| C4, tempo d'arrivo | 2% | +0,7% (a 6 nodi +1,8%), passa | +0,8%, passa |

- **Riportati:** virate oltre 30° di sbandamento circa −80% per tutte e due; virate quasi ferme dopo 3 s più numerose nella Deriva (+34% senza giri, +28% coi giri); non partiti a 30 s Deriva 172 → 178, Fiocco 148 → 180.
- **A 22 nodi coi giri** (40 regate): scuffie in gara Deriva 873 → 104, Fiocco 23 → 22; scuffie prima del via del Fiocco 10 → 29.
- **Seguito, secondo la regola:** semi 222141-180 per decidere la Deriva. Il Fiocco non passa e non si ripesca con quei semi: se la Deriva passa, V13 entra solo lì.

**Esito sul totale, 80 semi** (`misura_v13b.txt`, altri giri 51775970665 e 51775983555, 640 regate per barca): **Deriva passa**, contatti fra rivali 706 → 641 (−9,2%, fascia da −19,6 a +2,9), scuffie in gara 182 → 70, boe sbagliate 26 → 7, tempo +0,85%. **Fiocco non passa**, contatti 338 → 387 (+14,5%, da −5,2 a +37,7); anche i soli semi nuovi vanno dalla stessa parte (+19,3%). V13 entra nella 1.4.80 solo per la Deriva (`R.fiocco` la spegne): mappa uguale alla patch misurata in 520 caselle su 520 della Deriva, uguale alla 1.4.79 in 520 su 520 del Fiocco. **Aperto:** perché nel Fiocco i contatti salgono; prima ipotesi, la frenata più lunga (2,8 m in più a 14 nodi) con `uFr` e `FR_T` tarate sulla scotta veloce.

**Giro completo della 1.4.80 (51778865865): rosso, da chiudere prima di pubblicare.** Attesi: i confronti al bit della Deriva. Da guardare: rivali che non partono (`non_partite`: «salti» 2 → 3 in Firefox, «giri» 0 → 2 in Chromium, stesso seme 6), `avanti` A1, `moviola_via` seme 3, `regola21` K4, `rotta_lenta` L2, `sei_barche` N2. Il confronto senza patch è il giro notturno 51918471451 (1.4.79).
- **Non partite, regola scritta prima di misurare:** semi 21-220, mai guardati, le quattro regate, 14400 barche con e altrettante senza patch, Chromium e Firefox. **Passa** se le non partite con la patch sono al più il 25% in più e al più 10 in più; se no la 1.4.80 non esce e si guarda perché restano ferme.
- **Esito (26 dic): passa.** 35 non partite senza la patch, 40 con (+5, +14%) su 14400 barche per versione. Giri 51922911826 e 51922858019 senza, 51922921774 e 51922869699 con. Il giro notturno della 1.4.79 non è stato usato per questo conto.
- **Partenze anticipate degli esperti (`partenze`, criterio 1), regola scritta prima di misurare.** Coi semi 1-20 in Chromium, bastone: esperti 11,7%, principianti 1,7% (7 e 1 partenze su 60); in Firefox 5,0% e 3,3%. Semi nuovi 21-100, Chromium, 240 partenze per regata e livello, con e senza patch. **Passa** se gli esperti con la patch restano sotto il limite di sempre (20%) in tutte e due le regate e salgono al più di 5 punti rispetto a senza patch; se no la 1.4.80 non esce e si guarda l'avvicinamento alla linea.
- **Esito (26 dic, giro 51932344813): passa.** Esperti senza → con patch: bastone 2,5% → 4,6%, raffiche 5,8% → 6,7%. Principianti: 4,2% → 3,3% e 6,7% → 5,0%. Con la patch gli esperti anticipano un po' più dei principianti, senza patch un po' meno: sono poche partenze (11 contro 8, 16 contro 12).

## 25. V8, seconda parte: raffiche col timone, orzate e poggiate (26 dicembre 2026, attese scritte prima di misurare)

**Come:** codice vero del giocatore, dalla mappa delle manovre (§22), gioco 1.4.80 non toccato. Raffica del 35% per 5 s; il timoniere reagisce dopo 0,7 s (ipotesi nostra) e muove scotta e barra alla velocità delle mani. Rotte 45, 60, 75, 90, 120, 135, 150° dal vento; 8-20 nodi ogni 2; tre timonieri (dolce, medio, brusco); le due barche. Sette reazioni: niente; lasca di 25°; cazza di 15°; orza di 15°; poggia di 15°; orza e lasca; poggia e lasca. Si confronta lo sbandamento massimo (scuffia = 60°), mediana dei tre timonieri. Soglie nostre, fonti solo per il verso.
**Cosa sapevo già:** il §19 (a prua ferma quasi nessuna scuffia). La mappa ha già raffiche a rotta tenuta, orzate e poggiate: i suoi numeri non li ho riguardati prima di scrivere.

| # | Attesa | Passa se | Fonte |
|---|---|---|---|
| R1 | Lascare raddrizza | dove senza far niente si sbanda oltre 15°: meno sbandamento in almeno il 95% dei casi, scuffie mai di più | F81, F82, F1 |
| R2 | Cazzare non aiuta | sbandamento non più basso di oltre 1° in almeno il 95% dei casi | F1 |
| R3 | Davanti al traverso (45-75°) orzare sbanda meno che poggiare | almeno il 90% dei casi oltre 15° | F22 |
| R4 | Dietro il traverso (120-150°) poggiare sbanda meno che orzare | almeno il 90% dei casi oltre 15° | F18, F20, F22 |
| R5 | Fino a 12 nodi chi lasca non scuffia | 0 scuffie | nostra |
| R6 | Dove senza far niente si scuffia, lascare più il timone giusto (orza fino a 75°, poggia da 90°) salva | almeno il 90%; con meno di 10 casi «non misurato» | F81, F22 |
| R7 | Poggiata 45 → 135° a scotta ferma: sbanda di più che lascando | da 10 nodi, almeno il 90% dei casi | F38 |
| R8 | Orzata 135 → 45° a scotta ferma: alla fine più lenta che cazzando | almeno il 95% dei casi senza scuffia | nostra (vela che sbatte) |

**Solo riportati:** al traverso (90°) orzare contro poggiare, dove le fonti non concordano; orzata brusca contro dolce; Fiocco con la scotta del fiocco ferma contro l'automatica.
**Se un'attesa non passa:** prima si guarda chi guida la prova, poi il gioco.

**Esito della prima misura** (`raffiche_timone.txt`; una correzione al conto R7 e una alla raffica servono, vedi sotto):

| # | Deriva | Fiocco |
|---|---|---|
| R1 | passa, 21 su 21 | **non passa**, 19 su 22 (sotto 1° di differenza) |
| R2 | **non passa**, 46 su 49 (1° in meno a 75°) | passa, 48 su 49 |
| R3 | **non passa**, 8 su 18 | **non passa**, 6 su 16 |
| R4 | non misurato (0 casi) | passa, ma 2 casi |
| R5 | passa, 21 | passa, 21 |
| R6 | non misurato (0 scuffie) | non misurato (0 scuffie) |
| R7 | **non passa**, 0 su 6 | **non passa**, 0 su 6 |
| R8 | passa, 7 | passa, 7 |

- **La prova era sbagliata, non (per ora) il gioco. Errori di Claude:** (1) la raffica saliva di colpo: a 14 nodi il massimo arriva a 1,2 s, mezzo secondo dopo la prima mossa, quindi tutte le reazioni danno lo stesso numero. Nel gioco una raffica sale in circa 2-3,5 s (raggio 9-20 m, `spawnGust`, conto nostro). (2) R7 contava anche lo sbandamento **sopravento**: lascando la barca si inclina di 10° sopravento, non sottovento. E F38 dice che poggiare sbandati carica il timone, non che si sbanda di più: la fonte non reggeva l'attesa.
- **Visto e tenuto da parte:** nel Fiocco, in raffica, lasciare ferma la scotta del fiocco invece di farla muovere all'automatico fa sbandare molto di più: a 75° e 14 nodi 50 contro 34°, a 90° e 16 nodi 59 contro 40°.

**Seconda misura, attese scritte prima di lanciarla.** Raffica che sale in 3 s, resta 5 s, scende in 3; forza 35% e 60%; 12-20 nodi ogni 2; stesse rotte, reazioni e timonieri. Si conta solo lo sbandamento **sottovento**. Le soglie di R1-R6 restano uguali e si chiamano S1-S6. S3 e S4 contano le coppie in cui almeno una delle due supera 15°. R7 non si rifà; R8 è chiusa.

## 26. V2 riprovata sopra la 1.4.80 (26 dicembre 2026, regola scritta prima di misurare)

**Perché ora:** V2 era fuori «finché i rivali non lascano meglio». Con V10 è successo, e sul totale di allora (§20) sarebbe stata nei limiti, ma quel totale comprendeva un giro già bocciato. Serve una prova nuova, su semi mai usati. La modifica è la stessa (`v2-1480.patch`: randa del Fiocco che porta da 12° apparenti, Deriva invariata).
**Misura:** solo Fiocco, 6-10-14-18 nodi, semi 222201-222240, senza e coi giri di penalità: 320 regate per versione. Si decide sulle due insieme.
**Passa se tutte:** scuffie in gara al più 8 in più; boe sbagliate al più 8 in più; contatti fra rivali al più +10%; arrivati al più 3 in meno su 1600; tempo d'arrivo mediano entro lo 0,5% in tutto ed entro l'1% a ogni vento (V2 corregge una forza, non deve cambiare le gare).
**Come si legge:** decide il numero, la fascia del 95% si dichiara. Una sola aggiunta (semi 222241-280, vale il totale), e solo se l'unica cosa che non passa sono i contatti con la fascia che tocca lo zero. Se non passa, V2 si chiude: resta la differenza con F212, scritta fra le semplificazioni.
**Prima di entrare nel gioco:** mappa delle manovre senza voti peggiori fino a 20 nodi, virate del Fiocco nella fascia della voce 200, Deriva identica al bit.

## 27. V15: il fiocco mollato porta ancora (26 dicembre 2026, attese scritte prima di provare il rimedio)

**Trovato cercando V4.** A vele tutte mollate, 10 nodi, dopo 60 s: a 60° dal vento la Deriva va a 0,5 nodi, il Fiocco a 2,1; a 75° 1,5 contro 3,0 (`fermi_v4_v9.txt`). **Causa** (`js/fiocco.js`, `fioccoNormale`): l'angolo del fiocco non supera mai «vento apparente meno 2», quindi anche mollato resta a 2° d'incidenza, dove la curva misurata (vela tesa) dà circa 0,5 di portanza. Il codice che spegne la portanza a incidenza negativa c'è già, ma non ci si arriva mai.
**Rimedio più semplice:** la forza si calcola con l'angolo dato dalla scotta, senza quel limite: 5° oltre il vento la portanza è zero (numero già nel codice) e resta la resistenza della vela che sbatte (0,1, già nel codice). Il disegno resta com'è. Nessuna costante nuova. Il fiocco automatico non cambia, perché tiene sempre 12-17° d'incidenza.
**Attese:** W1, fiocco mollato, spinta del solo fiocco fra 45 e 75° apparenti al più 0,02 (F109, F131); W2, vele mollate a 60°, 10 nodi, dopo 60 s: sotto 1 nodo; W3, fiocco automatico identico al bit; W4, i rivali quando frenano (mollano tutto) si fermano in meno metri di oggi. **Solo riportato:** quanto costa di bolina il fiocco mollato (oggi 7,2, 3,9 e 2,4% a 6, 10, 14 nodi).
**Perché conta per V13:** nel Fiocco le mani lente non erano entrate perché salivano i contatti, e il primo sospetto era la frenata lunga. I rivali frenano proprio mollando anche il fiocco.

**Esito di V2 riprovata (§26; giri 51950310244 e 51950313611, 320 regate, `misura_v2c.txt`): PASSA.** Scuffie in gara 2 → 4; boe sbagliate 15 → 6; contatti fra rivali 187 → 199 (+6,4%, fascia da −18 a +37: dentro il limite, ma non è una prova che non salgano); arrivati 1600 → 1600; tempo d'arrivo +0,36%, a 6 nodi +0,56, a 18 +0,69.

**Esito della prova di V15 su una copia** (`v15.patch`): W2 passa (a 60° e 10 nodi, dopo 60 s, da 2,1 a 0 nodi; a 75° da 3,0 a 1,0). W3 **non passa alla lettera**: col fiocco automatico la differenza è di 3 parti su 10 milioni, non zero. W1 e W4 da misurare. **Costo di bolina del fiocco mollato, ora 18,4, 9,4 e 10,2%** a 6, 10 e 14 nodi (prima 7,2, 3,9, 2,4). **Quindi il §9 va corretto:** la concordanza con F236 (4,6% e 3,6%) veniva in parte da questo difetto. F236 però parla di barca **senza** fiocco e di tutto il giro, non di fiocco che sbatte e di sola bolina.

**Misura in regata, regola scritta prima di lanciarla.** Fiocco, semi nuovi 222301-340, 6-10-14-18 nodi, senza e coi giri, 320 regate per versione.
- **A = V2 più V15 contro la 1.4.80:** stesse soglie del §26 (scuffie e boe sbagliate al più +8, contatti fra rivali al più +10%, arrivati al più −3, tempo ±0,5% in tutto e ±1% a ogni vento). Se non passa, entra V2 da sola, già passata, e V15 si guarda a parte.
- **B = A più V13 anche nel Fiocco, contro A:** le soglie del §24 (scuffie +25% o al più 8 casi, contatti fra rivali +5%, arrivati 1%, boe +5, strambate a vela aperta sotto il 2%, tempo 2%). Una sola aggiunta di semi (222341-380), solo se il numero sta nella soglia e la fascia la supera, come al §24. Se non passa, V13 nel Fiocco si chiude.

**Mappa delle manovre con V2 e V15 (26 dic): la condizione del §26 «nessun voto peggiore fino a 20 nodi» NON passa, per una casella.** Fiocco, giocatore, virata con raffica a 20 nodi: da «bene» a «difficile» (sbandamento 30 → 37°, il voto cambia a 35). Rifatta con tutte e 9 le prove, mediana senza → con: 12 nodi 25 → 21°, 14 25 → 19°, 16 26 → 26°, 18 25 → 29°, 20 29 → 33°, 22 31 → 26°. Zero scuffie su 54 prima e dopo. Viene da V2; V15 qui non cambia niente. Le altre caselle cambiate fino a 20 nodi sono soprattutto «vele mollate», cioè la correzione voluta.

## 28. Esiti di V3-V9 e revisione indipendente (26 dicembre 2026)

**V8, seconda misura** (`raffiche_timone2.txt`, 70 casi per barca, raffica in rampa):

| # | Deriva | Fiocco |
|---|---|---|
| S1 lascare raddrizza | passa, 31 su 31 | passa, 37 su 37 |
| S2 cazzare non aiuta | **non passa**, 50 su 70 | **non passa**, 47 su 70 |
| S3 davanti al traverso orzare di 15° sbanda meno | **non passa**, 12 su 19 (tutti i no a 75°) | passa, 26 su 26 |
| S4 dietro il traverso poggiare sbanda meno | passa, ma **1 caso**: quasi non misurato | passa, 5 casi |
| S5 a 12 nodi chi lasca non scuffia | passa, 14 | passa, 14 |
| S6 lascando si salva chi scuffierebbe | **non misurato**, 0 scuffie | **non misurato**, 0 scuffie |

- **S2, non è un difetto dimostrato.** Si parte già a 17-20° d'incidenza: 15° in più mandano la vela in stallo, e in più la barca rallenta. **La mia prima spiegazione era sbagliata per tre quarti:** allargando la punta della vela a 26°, come in F214, i casi giusti salgono solo da 50 a 55. Con la velocità bloccata il revisore arriva a 63 su 70 (Deriva) e 58 (Fiocco).
- **S3, attesa mal posta:** orzando di soli 15° la vela resta piena. Orzando di 25° orzare sbanda meno che poggiare in 9 casi su 10 (prova del revisore, fatta dopo aver visto i numeri). In parole semplici: orzare poco non basta, bisogna far sventare la vela.

**V5.** Deriva, 22 nodi e 75°: il boma migliore ora è 45° e non scuffia da nessuna delle tre partenze. Fiocco automatico contro il meglio a mano (`fiocco_a_mano.txt`): fino a 20 nodi perde al più l'1,3%; a 22 nodi perde l'8,2% a 45° e l'11,2% a 60°. Lascando da 8° di sbandamento invece che da 12 andrebbe a posto (`fiocco_auto_regole.txt`), ma lo usano anche i rivali e a 22 nodi costanti non si gareggia: non si cambia.
**V6.** Col boma giusto, 10 nodi e 60°: fiocco troppo cazzato (8°) −7%, tutto lasco −7%; a 90° −15% e −10%. Con V15 il lato «lasco» costerà di più. L'altra metà della riga (a 45° e 16 nodi il fiocco lasco più veloce dell'automatico) resta: 6,78 contro 6,70 nodi, l'1,1%.
**V7.** F214 fig. 10 riletta e confermata dal revisore: cerchi vuoti randa e fiocco, **pieni randa e spinnaker**, quadrati farfalla. A 160° dallo stesso lato non c'è nessun punto col fiocco. **L'1,03 della voce 193, e quindi J3 «stesso lato», non vale.** Dove il confronto c'è (`poppa_f214.txt`): 90-120° entro il 9%; a 135° il gioco dà 1,25 contro circa 1,01-1,02 (**+22%, un punto solo**); farfalla 165° −9%, 180° −12%. A 135° la misura fa pensare che la randa copra già tutto il fiocco, nel gioco succede a 150: un punto solo contro ORC, che non lo copre mai. Non si cambia, si dichiara.
**V9.** In poppa con la randa a ferro, 8 nodi: Deriva 1,8 nodi, Fiocco 1,4. Stesso ordine di grandezza del solo vento su scafo e velista (1,7-2,0, conto a mano con un'ipotesi nostra), ma sono due cose diverse: nessun difetto visto, non verificato.
**V3.** Per la Deriva nessuna fonte dice quanto in fretta si spegne la vela; il valore viene dalla taratura della 1.3.61.

**Revisione di V15 (nessun errore di calcolo, W1 e W4 passano), cose da sistemare:**
1. **L'attesa dei rivali era tarata sul difetto.** `FIOCCO_FERMA` 35° serviva perché a 45-55° il Fiocco mollato scivolava ancora. Con V15 a 35° **indietreggia**: a 10 nodi da −0,08 a −1,37, a 16 da −0,24 a −2,31. Sta fermo a circa 60°. Anche `FIOCCO_ABBRIVO`, `FIOCCO_CEDE` e `FIOCCO_PIANO` nascono da lì.
2. **Disegno:** un fiocco mollato resta disegnato gonfio; deve sbattere.
3. **V13 nel Fiocco (misura B):** `FR_TAB` e `FR_T` prevedono frenate più forti di quelle vere con le mani lente (6 nodi 0,48 contro 0,34 m/s, 14 nodi 1,30 contro 0,86). Se B non passa, non basta per chiudere V13.
4. Tabella della rotta del Fiocco sotto i 40° e due commenti (`fiocco.js` riga 67, `regate.js` riga 167).

**Variante A2, regola scritta prima di misurarla e prima di vedere l'esito di A** (`v2v15attesa.patch`). Banco `guida_bolina.js attesa`: con V15 il Fiocco a vele mollate va quasi come la Deriva (10 nodi: a 45° −0,9 e −0,9; a 60° 0,1 e 0,5). Perciò i rivali del Fiocco aspettano agli stessi angoli della Deriva (45, 55, 62°) e `FIOCCO_FERMA` sparisce. Dentro anche il fiocco disegnato che sbatte quando è mollato e i due commenti. `FIOCCO_ABBRIVO`, `FIOCCO_CEDE` e `FIOCCO_PIANO` restano (l'abbrivio più lungo del vero fa solo simulare da più lontano).
**Misura:** semi nuovi 222401-440, stessi venti, senza e coi giri, contro la 1.4.80. Soglie del §26, più una per la partenza: contatti prima del via al più +10% o al più 8 casi in più, non partiti a 30 s al più +10% o 8 in più. Si leggono anche A e A2 una accanto all'altra per queste due righe.
**Scelta:** A2 è la candidata, perché è quella coerente. Se A2 non passa e A sì, entra A. Se nessuna passa, entra V2 da sola. Una sola aggiunta di 40 semi (222441-480), solo se il numero che non passa ha la fascia che tocca lo zero.

**Esiti in regata (26 dic, Fiocco, 320 regate per versione ciascuna; giri 51953543355, 51953553105, 51953562659, 51953572251, 51954970351, 51954979464).** Fra parentesi la fascia del 95%.

| | A contro 1.4.80 | A2 contro 1.4.80 | B contro A |
|---|---|---|---|
| scuffie in gara | 3 → 6 | 1 → 2 | 6 → 3 |
| contatti fra rivali | 220 → 208, −5,5% (−27/+21) | 208 → 180, −13,5% (−34/+14) | 208 → 221, **+6,2%** (−15/+36) |
| di cui prima del via | 67 → 81, +21% (−17/+75) | 66 → 50, −24% (−52/+16) | 81 → 75 |
| non partiti a 30 s | 181 → 178 | 174 → 141, −19% (−36/+2) | 178 → 188 |
| boe sbagliate | 14 → 18 | 16 → 15 | 18 → 14 |
| arrivati su 1600 | uguali | 1600 → 1599 | uguali |
| tempo d'arrivo in tutto | −0,26% | +0,08% | +1,09% |
| tempo a 6, 10, 14, 18 nodi | **−1,36**, +0,04, −0,13, +0,31% | +0,31, +0,54, −0,17, −0,38% | +2,14, +0,75, +0,91, +1,02% |

- **A non passa** (a 6 nodi 1,36%, limite 1%). **A2 passa tutte le soglie**, anche le due della partenza: è la versione che entra. I valori stanno nelle soglie, ma la fascia dei contatti arriva a +14% (limite +10%): un peggioramento oltre il limite non è escluso, e un calo non è dimostrato. **Revisione dopo l'uscita:** trovato lo sbattere del fiocco sbagliato in moviola, corretto nella 1.4.82; i commenti di `FIOCCO_CEDE` e `FIOCCO_ABBRIVO` parlano di scivolate misurate prima di V15, da rimisurare.
- A e A2 hanno semi diversi: il meglio di A2 nella partenza va nel verso previsto dal revisore, ma non è un confronto diretto.
- **B non passa** (contatti +6,2%, limite 5%): per la regola scritta prima, **V13 nel Fiocco si chiude**. Resta scritto che B usava le tabelle di frenata vecchie, sbagliate con le mani lente (lo diceva il revisore prima dell'esito): riaprirla vuol dire una proposta nuova con le tabelle rifatte.
- **Condizione della mappa (§26) non passata per una casella** (virata con raffica a 20 nodi, giocatore). Scelta di Claude, dichiarata: A2 entra lo stesso, perché le scuffie sono 0 su 54 prima e dopo, a 12 e 14 nodi si sbanda meno e a 18 e 20 circa 4° in più. Non è una soglia passata.

## 29. Tabelle di rotta e di frenata dei rivali del Fiocco da rifare: criteri scritti prima (27 dicembre 2026, via di Ale; gioco non toccato)

**Difetto.** `ROT_POL_F` (`js/rotta-dati.js`: velocità e scarroccio per rotta ottimale, layline, poppa e previsioni dei rivali) è del 24 dicembre; dopo sono cambiate le vele del Fiocco (V2, V15). La frenata (`FR_TAB`, `FR_T`) è del 21 dicembre. La Deriva rifatta dà gli stessi numeri: non si tocca.

**Già visto prima di scrivere:** la frenata nuova del Fiocco (`frenata_rivali.js`, con le mani vere dei rivali): a 45° e 6 / 10 / 14 nodi 0,53 / 1,04 / 1,55 m/s persi in 3 s, in tabella 0,48 / 0,91 / 1,30. Quota persa mediana 36%, cioè `FR_T` 6,8 s invece di 5,9. **Rettifica al §28:** là si diceva che le tabelle prevedono frenate troppo forti; valeva per le mani lente, bocciate. Con le mani di oggi la frenata vera è più forte della tabella. La tabella della rotta nuova non è ancora stata vista.

**Correzione, nessuna costante a mano:** (a) `ROT_POL_F` rifatta con `polare_tabella_fiocco.js --scrivi`; (b) `FR_TAB.fiocco` dal banco; (c) `FR_T` 6,8 per il Fiocco, 5,9 per la Deriva. (b) e (c) contano solo con «guardano tutte».

| # | Passa se |
|---|---|
| T1 | `--verifica` della tabella nuova: R2 (mediana 2%, 95% entro 6%) e R6 (layline entro 3°) passano; si riporta la vecchia |
| T2 | Deriva identica: `ROT_POL` e `FR_TAB.deriva` uguali carattere per carattere, `impronta1b`, `polare`, `raffiche_e_virate` uguali |
| T3 | Regate a 6 barche, Fiocco, a coppie, 6-10-14-18 nodi, normali e coi giri, semi nuovi 223501-540 (320 regate): scuffie in gara e boe sbagliate al più +8, contatti fra rivali al più +10%, arrivati al più −3, tempo entro 0,5% in tutto e 1% a ogni vento |
| T4 | 24 barche, Fiocco, «guardano tutte», 6-10-14 nodi, semi nuovi 223501-520 (60 regate): contatti fra rivali al più +10%, boe sbagliate e scuffie al più +10% o 8 casi, arrivati non meno dell'1%, tempo mediano entro l'1% |

**Regola:** entra se passano tutti. Un'aggiunta sola (223541-580 per T3, 223521-540 per T4, vale il totale), solo se non passano i contatti e la fascia tocca lo zero. T4 misura anche per la prima volta le 24 barche col Fiocco dopo la 1.4.81. **Differenza da E9:** il limite dei 212 contatti sui semi 222901-940 (§21 della 222) vale anche qui e si misura se T3 passa.
**Che cosa mi aspetto:** effetto piccolo. È una correzione di coerenza, non un miglioramento promesso.

**Visto dopo i criteri, prima delle regate (27 dicembre 2026):** T2 passa. **La tabella della rotta era quasi giusta:** da 40° in su 483 numeri su 493 sono uguali (scarto mediano 0, massimo 4,7%), cambia sotto i 40°, dove si va più svelti del previsto fino a due volte ma nessuno naviga. La vecchia non passava R2 solo per quegli angoli (95% entro 6,47%, limite 6; mediana 0,13%). Quindi mi aspetto regate quasi tutte uguali: se T3 e T4 risultano identiche, «passa» vuol dire solo «non fa danni». Patch: `sperimentale/voce-219/tabelle.patch`.

### 29 bis. Revisione, prima di leggere qualunque regata (27 dicembre 2026, agente a contesto pulito)

**Errore grave mio: `FR_T` 6,8 si toglie, resta 5,9.** Con 24 barche i rivali del Fiocco frenano con un aiuto (`aiuto216`, tempo 2 s) che il mio banco non aveva: lì la frenata vera è molto più svelta sia di 5,9 sia di 6,8, e 6,8 sbaglia di più (3,03 m contro 2,78 in 3 s). Anche senza aiuto non è meglio (0,77 contro 0,66 m), e una costante sola mescola venti diversi (9,4 / 6,5 / 4,6 s a 6, 10, 14 nodi). **Aperto:** la previsione della frenata nel Fiocco a 24 barche dovrebbe contare l'aiuto; proposta a parte. Il giro T4 lanciato con quella patch (52114244396) è stato fermato senza leggerlo.

**Patch nuova:** `tabelle2.patch`, solo (a) e (b). `FR_TAB` decide solo se frenare vale la pena (almeno 0,5 m/s): cambia quasi solo a 6 nodi, dove si frena da 45 a 108° invece che da 47 a 98°. Con 6 barche e la guida di oggi `FR_TAB` non si usa: **T3, già in corso, vale anche per la patch nuova.**

**Criteri precisati:**
- T3 e T4: si riporta quante regate sono diverse; **sotto 20 regate diverse, «non misurato»** e non «passa».
- **T3 bis**, perché la layline salta di 4,3° solo fra 9,7 e 10,2 nodi: 9, 10 e 11 nodi, 6 barche, normali, semi 223601-640 (120 regate), stesse soglie di T3.
- T4: stesse soglie, semi e venti; «+10% o 8 casi» vuol dire il più largo dei due; fascia al 95% ricampionando i semi, come le altre misure.
- **Regola:** entra se nessuna soglia è superata. Se T3, T3 bis e T4 sono «non misurato», entra lo stesso come correzione di coerenza, detto così.

**Deriva, trovato e non toccato:** con le mani lente vere la sua tabella di frenata è troppo forte dell'11-13%. La frase del §29 «rifatta dà gli stessi numeri» vale solo aprendo la scotta di colpo. Voce a parte.

### 29 ter. Esiti (27 dicembre 2026)

- **T1 passa:** scarto mediano 0,09%, 95% entro 1,12% (la vecchia 6,47%, non passava). R6 passa. **T2 passa.**
- **T3 non misurato:** 0 regate diverse su 320 (giri 52114225686 e 52114235181). La patch era applicata: a 6 barche i rivali leggono la tabella solo in poppa, dove non è cambiata. **Errore mio al §29:** la layline dei rivali non viene dalla tabella (`LAY_MARG` è spento); la usano la rotta ottimale e il Coach.
- **T3 bis non misurato:** 0 regate diverse su 120 (giro 52116503556).
- **Primo T4 non valido, errore mio** (giro 52116499775): la variante `srqvckib` spegneva «i rivali guardano avanti», che nel gioco è acceso, sia nel gioco sia nella patch. 60 regate diverse su 60; scuffie, boe, tempi e contatti nell'insieme **non letti** (visto solo il riassunto della regata 223501 a 6 nodi). **Si rifà con `srqvckibalged`**, confrontata riga per riga col gioco: cambiano solo due righe di registrazione. Stessi semi (223501-520), venti e soglie. Finché non è letto il gioco non si tocca.

**Regola di Ale (27 dicembre 2026): le modifiche introdotte per ridurre gli scontri si tengono.** Quindi `aiuto216` (la frenata aiutata, 24 barche nel Fiocco) e le mani svelte restano. Se si riprende la previsione della frenata, si corregge la previsione, non l'aiuto.

**T4 rifatto, passa** (giro 52118862704, lettore `leggi_t4.py` scritto prima dei numeri; 58 regate diverse su 60; gioco / patch):

| | Gioco | Patch | Fascia 95% | Soglia | |
|---|---|---|---|---|---|
| Contatti fra rivali | 146 | 139 (−4,8%) | −23 / +16% | +10% | passa |
| Boe sbagliate | 9 | 15 | +7 / +250% | +8 casi | passa |
| Scuffie | 0 | 0 | | +8 casi | passa, senza casi |
| Arrivati | 1369 | 1373 | −0,3 / +1,0% | −1% | passa |
| Tempo mediano | | −0,06% | | 1% | passa |

**Non convince:** le boe sbagliate salgono e la fascia non tocca lo zero (la soglia era in casi, larga); i contatti prima del via passano da 53 a 70 (0 / +77%), compensati da meno contatti dopo (93 → 69). I secondi di frenata aiutata scendono del 7%. Da riguardare nella 218.

**Il limite dei 212 contatti** (semi 222901-940, 6 barche) non è stato rilanciato: con 6 barche 440 regate su 440 sono identiche, perché lì i rivali non leggono i numeri cambiati.

**Esito: entra nella 1.4.88.**
