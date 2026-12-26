# Voce 222: rivedere ogni manovra, a partire dalle strambate a vela aperta (26 dicembre 2026)

**Fermata 1: solo proposta, rivista dal revisore (§11).** Gioco e motore non toccati. Le uniche prove nuove sono quelle del revisore, su una copia dello strumento: §5. Numeri di oggi da `sperimentale/manovre/base.json` (versione 1.4.82, 3 prove per casella).

**In breve:** 27 manovre, una scheda ciascuna, in 7 gruppi. Prima le attese con la fonte, poi i numeri, poi un verdetto: giusto, dubbio, sbagliato, senza fonte. Le schede **misurano e basta**; ogni difetto trovato avrà la sua correzione a parte, una per volta.

## 1. Come si fa una scheda

1. **Attese:** che cosa deve succedere, da quale fonte, con quale soglia. Se la fonte dà solo il verso («più», «meno»), la soglia è nostra e si dice.
2. **Già visto:** i numeri della mappa che conoscevo prima di scrivere. Non valgono come conferma.
3. **Misura:** 9 prove per casella invece di 3, su 7 venti a mezzo nodo, da 6,5 a 18,5 ogni 2, che la mappa non ha. Sotto e sopra (2-4 e 22-30 nodi) valgono i numeri della mappa, solo riportati. Le due barche; giocatore e rivali dove la manovra esiste per tutti e due. **La forza del colpo avrà 9 valori diversi** (da 0,85 a 1,25): oggi sono 3, e 9 prove ne valgono circa 3.
4. **Prima di dare la colpa al gioco** si guarda chi guida la prova (due tracce passo per passo).
5. **Verdetto**, e revisore a contesto pulito (`REVISORE.md`) prima di passare al gruppo dopo.

| Verdetto | Quando |
|---|---|
| **giusto** | l'attesa ha una fonte che parla dello stesso caso, e passa |
| **dubbio** | fonti in disaccordo, fonte debole (video non visto, altra barca), o meno di 10 casi misurati |
| **sbagliato** | l'attesa ha una fonte che parla dello stesso caso, non passa, e la guida della prova è stata controllata |
| **senza fonte** | nessuna fonte: si riporta il numero e, se serve, si chiede al velista |

Vale anche per le caselle «bene»: per ognuna si guardano tempi e velocità, non solo se la barca resta dritta.

## 2. I gruppi, in ordine

| | Gruppo | Manovre | Fonti già in casa | Da aggiungere |
|---|---|---|---|---|
| A | Strambate a vela aperta | 8: tutta aperta, 50, 60, 70°, lenta, veloce, scotta forzata (rivali), subito al traverso | F237, F239, F240, F242 | barra dolce (§5) |
| B | Strambate controllate | 3: normale, con raffica, poi al traverso | F64, F65, F112, F237 | uscita al traverso col boma a 15° |
| C | Virate | 2: normale, con raffica | F4, F106, F109, F137, F243-F247 | virata lenta |
| D | Raffiche a rotta tenuta | 5 | F1, F22, F81, F82 | fiocco lasciato fermo |
| E | Poggiate e orzate | 4 | F38 | fiocco regolato male |
| F | Partenze da fermo e vele mollate | 4 | da cercare | |
| G | Due giri di penalità | 1 | F74 (nessun tempo) | |

**B viene subito dopo A** perché le due si spiegano a vicenda. **Le onde restano fuori:** sono ferme fino al Gennaker.

## 3. Gruppo A: che cosa succede oggi

Le 50 caselle «scuffia» fino a 20 nodi stanno **tutte** qui: in tutto il gruppo 152 prove rovesciate su 480 (143 in quelle caselle, 9 in caselle «difficile»). Col boma a 50 e 60° nessuna casella è «scuffia» (una prova su 3 a 60° e 20 nodi, per barca). Giocatore, scuffie su 3 prove:

| nodi | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|
| Deriva, vela tutta aperta (sbandamento dove non scuffia) | 0 (24°) | 0 (38°) | 2 | 3 | 3 | 3 | 3 |
| Fiocco, vela tutta aperta | 0 (24°) | 0 (34°) | 1 | 3 | 3 | 3 | 3 |
| Deriva, boma a 70° | 0 (14°) | 0 (22°) | 0 (33°) | 1 | 2 | 3 | 3 |
| Fiocco, boma a 70° | 0 (14°) | 0 (21°) | 0 (29°) | 0 (41°) | 1 | 2 | 3 |
| Deriva, controllata (40°), per confronto | 0 (1°) | 0 (1°) | 0 (2°) | 0 (3°) | 0 (4°) | 0 (5°) | 0 (7°) |

**Da dove viene, letto nel codice** (`js/gioco.js:1000`): quando il boma passa oltre i 45°, il gioco dà in un istante una spinta di sbandamento e toglie fino al 45% della velocità. Forza della spinta (260) ed esponente (1,6) sono **ipotesi nostre senza fonte**.

## 4. Gruppo A: le fonti contro i numeri già visti

| Che cosa dicono le fonti | Nel gioco | Per ora |
|---|---|---|
| Più si va forte, meno botta (F237, F242) | 12 nodi, Deriva: lenta 3 su 3, normale 2, veloce 1 | concorda, ma il verso è messo apposta nella formula (219, §23): non è una conferma |
| Qualche grado di scotta recuperato attenua (F240, video non visto) | da 85 a 70° le scuffie cominciano 2-4 nodi più su; i 15° sono una scelta nostra | concorda nel verso |
| Un esperto di Laser stramba col vento forte **senza cazzare prima** (F242; nodi non detti) | la Deriva da 14 nodi scuffia sempre; se è veloce, 2 su 3 a 14 e sempre da 16 | **non concorda** |
| Si scuffia andando al traverso con la vela **ancora cazzata**; si lasca appena il boma è passato (F237) | boma a 15° tenuto: a 20 nodi 7 su 27 Deriva, 4 su 27 Fiocco; lascando dopo, 0 (`dopo_strambata.txt`: due prove su tre con raffica del 30%, lascata a 2,5 volte le mani; da rifare nel gruppo B) | concorda nel verso, solo da 18-20 nodi (gruppo B) |
| Strambata di salvataggio: il boma passa quasi al traverso, la vela va in bandiera, poco rischio (F239, video non visto) | il boma passa a circa 158° dal vento e ci si rovescia come nella strambata a vela aperta | **non concorda**, in parte già dichiarato (219, §23) |
| Da quanti nodi ci si rovescia a vela aperta | da 12-14 | **nessuna fonte dà nodi** |

## 5. Gruppo A: le prove del revisore

Scuffie su 63 (7 venti da 6,5 a 18,5, 9 prove), giocatore, su una copia dello strumento. **Sono prove di orientamento:** lo script non è nel progetto, la scotta recuperata o lascata andava al doppio della velocità delle mani, e la barra dolce valeva per tutta la manovra.

| Prova | Deriva | Fiocco | Che cosa dice |
|---|---|---|---|
| Vela tutta aperta | 33 | 31 | confronto |
| Senza la spinta del boma | 0 | 0 | rovescia **solo** la spinta |
| Barra dolce (10° al massimo) | 33 | 27 | il mio sospetto sul timoniere brusco **non regge** |
| Boma a 70° | 18 | 15 | confronto per le tre righe sotto |
| Recupero fino a 70° mentre si gira | 18 | 12 | vale come averlo già a 70° |
| Boma a 70°, si lasca subito al passaggio | 17 | 15 | **quasi non serve** |
| Boma a 70°, si lasca 0,7 s dopo | 18 | 15 | **non serve** |
| Rivali con la scotta forzata, vela tutta aperta | 36 | 33 | come il giocatore |

**Conclusione per ora:** a vela aperta, nel gioco, la scuffia si decide al passaggio del boma. Contano vento, velocità e apertura **prima**; lascare la randa **dopo** (provato col boma a 70°) non cambia quasi niente. Timone e peso dopo il passaggio non sono provati. Con la randa cazzata e l'uscita al traverso, invece, lascare dopo serve (§4). F239 e F242 non concordano col gioco, ma sono fonti deboli o di un'altra barca: è un **dubbio**, non un difetto dimostrato.

## 6. Che cosa resta da misurare nel gruppo A

Le attese che avevo scritto prima erano quasi tutte già decise dal codice o da questi numeri: tolte. Restano:

| # | Scheda | Attesa | Passa se | Fonte |
|---|---|---|---|---|
| A1 | Veloce | col 25% di velocità in più **misurato al passaggio del boma**, meno scuffie che a velocità normale | almeno il 25% in meno, per barca; il verso lo dà la formula, si misura **quanto** | F237, F242 |
| A2 | Veloce, 12,5 e 14,5 nodi, barra dolce | la maggior parte riesce | almeno 10 su 18, per barca | F242 |
| A3 | Controllo dello strumento | tutte le righe del §5 si ripetono con lo strumento del progetto, 9 forze e gesti alla velocità delle mani (0,27 al secondo) | ogni riga entro 6 su 63 | nessuna |
| A4 | Tutta aperta, lenta, 50, 60, 70° e subito al traverso | solo riportati: secondi fino al boma e fino alla scuffia, velocità persa, sbandamento | — | nessuna, o video non visto |

- **A2, già visto:** a barra dolce, con la velocità in più svanita prima del boma, sono **riuscite** 3 su 18 nella Deriva e 9 su 18 nel Fiocco. Nel Fiocco è quindi quasi già decisa; nella Deriva è aperta.
- **Lenta, già vista:** nella mappa, fino a 20 nodi, 16 scuffie contro 14 (Deriva) e 15 contro 13 (Fiocco). Si riporta e basta.
- **Meno di 10 scuffie nella riga di confronto:** «non misurata», non «passa» (vale per A1).
- **Strumento da allargare** (`manovre.js`): limite di barra, velocità data al passaggio del boma, gesti legati al passaggio, 9 forze. Le opzioni nuove stanno spente nella mappa normale: `prova.js` deve dire ancora «NIENTE È CAMBIATO».
- **Quanto conta in regata:** quasi niente per i rivali (2 strambate a vela aperta nella Deriva e 16 nel Fiocco su 320 regate per barca, 219 §23). Conta per il giocatore.

**Se il velista conferma che c'è tempo per salvarsi,** la strada più semplice da studiare (**ipotesi**) è distribuire la spinta su un tempo breve. Serve una costante senza fonte, quindi una proposta a parte; tocca la lezione «Strambata violenta» (`js/contenuti.js:205`) e i rivali (`js/regate.js:1210`).

## 7. Domande per il velista (una fonte, non un verdetto)

1. Deriva singola in poppa, vela tutta aperta, il boma passa da solo: con quanti nodi un principiante si rovescia quasi sempre? E un esperto?
2. Ci si rovescia nell'istante in cui passa il boma, o dopo, quando la barca gira verso il vento? Da che lato?
3. Dopo il passaggio c'è il tempo di salvarsi? Con che gesto?
4. Con 15 nodi cazzi prima di strambare, o dai solo uno strappo mentre il boma passa?
5. Una strambata ben fatta con 15-20 nodi quanta velocità costa?

## 8. Fonti cercate oggi

- **Nessuna misura trovata** del colpo del boma, dello sbandamento o dei nodi di scuffia in strambata per una deriva.
- Southampton 2010 (doi 10.1016/j.proeng.2010.04.024): secondo il riassunto della ricerca misura in galleria uno **spinnaker** asimmetrico in modello, non un boma. La pagina rifiuta la lettura: non letto.
- Letti, ma senza niente sulle scuffie in strambata: ILCA «Lasers in Strong Wind» e «Capsizing and Recovery»; rapporto inglese sulla scuffia di Kielder (era di bolina). Il forum Y&Y citato dalla voce 85 non esiste più.

## 9. Rischi

- **Fonti deboli:** F239 e F240 sono video riassunti da Gemini, non visti; di F237 è stata aperta una sola pagina su tre; F242 è il parere di un esperto, su un Laser che plana (le nostre barche in poppa no). Per questo A2, se non passa, dà al massimo «dubbio».
- **Una barca sola, vento uniforme, niente onde né peso spostato apposta:** la tecnica vera di F242 (sbandare sopravento) il gioco non la permette.
- **Troppe schede insieme:** un gruppo per volta, chiuso e scritto qui prima di aprire il seguente.

## 10. Che cosa serve da Ale

- **Il via alle misure di tutti e 7 i gruppi,** un gruppo per volta: le attese di B-G le scrivo prima dei loro numeri nuovi. Il gioco non si tocca.
- Guardare la mappa (`sperimentale/manovre/`, online) e segnare le manovre che sembrano strane.
- Mandare al velista le domande del §7, quando capita.

## 11. Revisione (26 dicembre 2026, agente a contesto pulito)

Conteggi, tabella del §3, righe di codice e gruppi: ricontati, giusti. **Errori miei, corretti:**

1. **Grave:** 4 attese su 7 erano già decise dal codice o dai numeri visti (spinta tolta, boma a 70°, lascare dopo, «più vento più scuffie»). Le altre 3 le ha provate lui: ora sono «già viste» (§5).
2. **Grave:** davo un peso al timoniere brusco; con la barra dolce le scuffie restano 33 contro 33 nella Deriva e 27 contro 31 nel Fiocco (su 63).
3. **Grave:** confrontavo F237 (vela **cazzata**, al traverso) con la strambata a vela **aperta**. Nel suo caso il gioco concorda nel verso.
4. **Medi:** strumento da allargare, 9 prove che ne valgono 3, venti fuori fascia, schede senza attesa: sistemati ai §1 e §6.
5. **Secondo passaggio, sulla versione corretta:** la conclusione del §5 andava oltre i numeri; l'attesa sulla barca lenta era già vista (tolta); mancavano le condizioni della prova di F237. Corretti; queste ultime correzioni non sono state riviste.
