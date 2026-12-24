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
