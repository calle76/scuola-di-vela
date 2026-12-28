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

## 12. Esito del gruppo A (26 dicembre 2026, via di Ale; `sperimentale/voce-222/gruppo_a.txt`)

Codice 1.4.82, gioco non toccato. Le opzioni nuove dello strumento sono spente nella mappa: `prova.js` dà «NIENTE È CAMBIATO» su 1040 caselle. Scuffie su 63 prove:

| Prova | Deriva | Fiocco |
|---|---|---|
| Tutta aperta | 34 | 31 |
| Senza la spinta | 0 | 0 |
| Barra dolce | 33 | 29 |
| Boma a 70 / 60 / 50° | 18 / 0 / 0 | 14 / 0 / 0 |
| Recupero a 70° girando | 19 | 14 |
| Boma a 70°, lasca subito / dopo 0,7 s | 17 / 18 | 14 / 14 |
| Subito al traverso | 34 | 32 |
| Veloce (+25% al boma) | 24 | 24 |
| Lenta (metà velocità al boma) | 47 | 42 |
| Dolce e veloce | 24 | 21 |
| Rivali, scotta forzata | 36 | 33 |

- **A1, veloce: Deriva passa (−29%), Fiocco non passa (−23%, soglia 25%).**
- **A2, veloce e dolce a 12,5 e 14,5 nodi: passa**, riuscite 12 e 14 su 18. **Avevo previsto di no per la Deriva: sbagliato.** Ma a 14,5 nodi la Deriva riesce solo 3 volte su 9, e da 16,5 quasi mai nessuna delle due barche (1 su 36). La velocità in più è **imposta dallo strumento** fino al passaggio del boma: dice che cosa farebbe il colpo, non che in gioco ci si arrivi.
- **A3, strumento: passa**, ogni riga entro 2 dalle prove del revisore.
- **A4, riportati:** la scuffia arriva da 0,1 a 1,0 s dopo il passaggio, sempre dal lato nuovo del boma (è la costruzione della spinta, non una scoperta; per i rivali il lato non è misurato). A vela tutta aperta il boma passa dopo 1,2-1,3 s (barra dolce 3,1-3,3) e la scuffia di solito 0,3 s dopo; a 6,5 e 8,5 nodi si sbanda di 21° e la velocità si dimezza.

| Scheda | Verdetto | Perché |
|---|---|---|
| Tutta aperta | **dubbio** | nessuna fonte dà i nodi; da 16,5 nodi non riesce quasi neanche veloce e dolce, F242 dice che un esperto ci riesce (nodi non detti, Laser che plana, girando col peso: il nostro timoniere non lo sposta) |
| 50, 60, 70° | **dubbio** | il verso è quello di F240, video non visto; quanto, nessuna fonte |
| Lenta, veloce | **dubbio** | il verso è messo apposta nella formula; quanto, nessuna fonte. A1 non passa nel Fiocco, ma il 25% è una soglia nostra |
| Subito al traverso | **dubbio** | F239 dice poco rischio (video non visto); nel gioco è come la vela tutta aperta |
| Scotta forzata (rivali) | **senza fonte** | controllo interno: come il giocatore |

**Nessuna scheda è «sbagliato», nessuna «giusto».** Manca una fonte sui nodi e sul tempo dopo il boma; il velista può darne una (§7). Le due tracce passo per passo del §1 non le ho guardate: servono solo per dire «sbagliato». Revisione fatta: niente di grave, cinque correzioni di testo, applicate.

## 13. Gruppi B-G: attese, scritte tutte insieme prima dei numeri nuovi (26 dicembre 2026)

Stessi 7 venti, da 6,5 a 18,5. Tre timonieri (dolce, medio, brusco); con le raffiche anche tre momenti d'arrivo, quindi 9 prove. Senza raffica 9 prove sarebbero copie: se ne fanno 3. Soglie nostre, salvo i numeri delle fonti. Valori: mediana.

**Già visto prima di scrivere:** la mappa (voti, tempi e velocità del gruppo B), `STUDIO-BARCA.md` (virata della Deriva di novembre: minima 42-55%, persi circa 3 m a 10 nodi), 219 §25 e §28 (raffiche e orzate).

| # | Attesa | Passa se | Fonte |
|---|---|---|---|
| B1 | Boma a 15°, uscita al traverso, scotta **tenuta**: quasi certa la scuffia o la barca che si traversa | a 16,5 e 18,5 nodi almeno metà delle prove scuffia | F237 (nodi non detti) |
| B2 | Stessa uscita, **lascando** appena passa il boma, alla velocità delle mani | a 14,5-18,5 nodi sbandamento massimo almeno il 25% in meno | F237 |
| C1 | Virata, Fiocco: velocità minima | fra 29 e 53% dell'entrata, a 12,5 e 14,5 nodi | F4, 470 misurato |
| C2 | Virata, Fiocco: da 40° a 40° | fra 2,9 e 5 s, a 12,5 e 14,5 nodi | F4 |
| C3 | Virata, Fiocco: torna al 90% | fra 8 e 12 s dall'inizio, a 12,5 e 14,5 nodi | F4 (circa 10 s) |
| C4 | Virata, Deriva, 18 nodi: torna all'80% dell'entrata | fra 1,5 e 3,7 s dopo la prua al vento | F137, velista d'élite |
| C5 | Virata, Deriva, 18 nodi: 5 s dopo la prua al vento | almeno l'80% dell'entrata (misurato 92%) | F137 |
| C6 | Virata, Deriva, 11 nodi: metri persi verso il vento | fra 2,2 e 6,6 (misurato 4,4, virata piatta) | F109 |
| E1 | Poggiata a scotta ferma: più lenta ad arrivare sulla rotta che lascando | da 12,5 nodi, almeno il 90% dei casi | F38 (dice «carica il timone», non i secondi) |

**Solo riportati, senza fonte coi numeri:** strambata controllata (velocità persa), virata lenta (metà velocità in entrata, barra a 10°), raffiche con la scotta e col fiocco fermi, orzate, fiocco tutto aperto o tutto cazzato in poggiata e in orzata, partenze da fermo (secondi per arrivare al 90% della velocità finale), vele mollate, due giri di penalità.
**Gruppo D:** il verso è già misurato nella 219 §28; qui si aggiunge solo il fiocco fermo.
**Mi aspetto che non passino** B1, C2 (la barca gira in fretta) e C4-C5 (un velista d'élite contro il nostro timoniere).

## 14. Esito dei gruppi B-G (26 dicembre 2026; `gruppi_bg.txt`, `virata_470.txt`)

Mappa ricontrollata dopo le ultime aggiunte allo strumento: «NIENTE È CAMBIATO». Fino a 18,5 nodi si scuffia in 2 prove sole: virata della Deriva con raffica a 16,5 nodi, giocatore.

| # | Deriva | Fiocco |
|---|---|---|
| B1, boma a 15° tenuto al traverso: scuffia almeno metà | | **non passa**, 0 su 6 per barca (sbanda di 19-30° la Deriva, 13-17° il Fiocco) |
| B2, lascando si sbanda almeno il 25% in meno | **passa** (11 → 5, 19 → 7, 30 → 10°) | **non passa** (11 → 9, 13 → 12, 17 → 15°) |
| C1, velocità minima 29-53% | | **non passa**, 59 e 58% |
| C2, da 40 a 40° in 2,9-5 s | | **sul filo, non deciso**: 2,8 s con lettura ogni 0,2; rivali 2,0, non passano |
| C3, 90% dopo 8-12 s | | **non passa**, 6,2 e 5,8 s |
| C4, 80% entro 3,7 s dalla prua al vento | **non passa**, 6,8 s; rivali 4,8 | |
| C5, dopo 5 s almeno l'80% | **non passa**, 55%; **rivali passano**, 87% | |
| C6, metri persi 2,2-6,6 | **non passa per poco**, 2,1; rivali 2,9, passano | |
| E1, scotta ferma più lenta | passa, 12 su 12 | passa, 12 su 12; ma sono al più 0,2 s (Deriva) e 0,1 (Fiocco) |

**Chi guida la prova, controllato:**
- **Fiocco (C1-C3):** ho ridato la virata con la barra del 470 misurato (gioco contro 470):

| Barra | Velocità minima | Da 40 a 40° | 90% |
|---|---|---|---|
| 45° a 14°/s | 53-56 contro 43-44% | 2,6-3,2 contro 3,4 s | 4,8-7,6 contro circa 10 s |
| 45° a 35°/s | 57-59 contro 29-42% | 1,8-2,2 contro 2,9 s | 4,8-6,2 contro circa 10 s |
| 30° a 8°/s | 47-50 contro 42-53%: **dentro** | 3,6-4,0 contro 5 s | 6,4-7,2 contro circa 10 s |

  **La ripartenza è svelta con tutte e tre**, quindi non è solo la guida. La fonte però ha una o due virate per caso, lette da un grafico (±1 s), su un'altra barca.
- **Deriva a 18 nodi (C4, C5):** C5 dipende dal vento: a 18 non passa (55%), a 14,5 passa (83%), e il vento di F137 sta probabilmente fra 14 e 18 (`RICERCA-K.md` §15). C4 non passa comunque (4,8 s a 14,5). I rivali lascano in uscita e girano il timone in altro modo; quale delle due cose conti non l'ho separato. Il revisore ha provato a far lascare il giocatore, senza ricazzare: non riparte meglio.
- **Metri persi (C6):** contati dall'inizio della virata a 15 s dopo la prua al vento; F109 parte 15 s prima.
- **Barra a 10° in virata:** la barca si pianta o quasi. È una prova mia troppo dolce (il 470 usa almeno 25-30°), non dice niente sul gioco.

**Verdetti**

| Scheda | Verdetto | Nota |
|---|---|---|
| Strambata controllata, con raffica, al traverso | **dubbio** | nessuna scuffia; costa fino al 21% di velocità (rivali del Fiocco). F237 dice «quasi certa» la scuffia **o la traversata** a vela cazzata, senza nodi; nel gioco la scuffia non c'è fino a 18,5. La traversata non è misurata: il nostro timoniere tiene la rotta |
| Virata, Fiocco | **dubbio, verso chiaro** | riparte presto anche con la barra vera (C3); è un'altra barca (470) e i casi sono pochi |
| Virata, Deriva | **dubbio** | i rivali stanno con F137 e F109 tranne C4; il giocatore senza lascare no |
| Virata con raffica | **senza fonte** | |
| Virata dei rivali con 2-3 nodi | **difetto della guida**, non della barca | §15 |
| Raffica di bolina e al traverso, lascando | **giusto nel verso** | F81, F82; misura della 219 §28, già vista (31 su 31 e 37 su 37): qui nessuna attesa nuova |
| Raffica al lasco | **dubbio** | 219 §28: 1 e 5 casi soli |
| Poggiata e orzata, anche a scotta ferma | **senza fonte** | F38 non dà secondi: E1 passa ma conta poco |
| Partenze da fermo, vele mollate, due giri | **senza fonte** | 90% della velocità in 2,4-13,8 s; mollate, dopo 25 s ancora 1,5-4,1 nodi; giri 16-30 s |

**Pochi casi:** senza raffica le prove sono 3 per vento e cambia solo il timoniere: meno di 10 per attesa, quindi al più «dubbio».

**Fiocco regolato male** (18,5 nodi): in poggiata cazzato si arriva a 7,9 nodi invece di 9,8, aperto non cambia (9,7); in orzata cazzato 6,3 e aperto 6,5 invece di 6,9. Lasciato fermo in raffica di bolina sbanda fino a 30° invece di 23.

**Revisione dei §14-15:** sei punti, nessuno grave da rifare; applicati.

## 15. Difetto trovato da Ale: con 2-3 nodi i rivali non virano (26 dicembre 2026)

**Visto da Ale nella mappa:** a 2 nodi giocatore e rivale girano da lati opposti. **Misurato** (3 prove per caso, 40 s, Deriva e Fiocco, 2 e 3 nodi): il giocatore vira in 5,5-8,8 s; il rivale poggia a 95° e resta lì, 0 virate su 12 (`virata_2nodi.txt`).
**Causa** (`js/regate.js:693`): sotto 1,1 m/s (2,1 nodi) il rivale che deve virare prende abbrivio, e smette solo a `U_ABBRIVIO` = 1,6 m/s (3,1 nodi). Con quel vento non ci arriva mai. La soglia è un'ipotesi nostra. **Provato dal revisore:** senza questa regola i rivali virano in 4,3-6,2 s; abbassare soltanto la soglia a 1,1 non basta (1 virata su 12).
**Correzione da proporre a parte, coi suoi criteri:** virare comunque quando la velocità non cresce più.
**Errore mio:** la casella «non riesce» era nella mappa dal 25 dicembre e nel §3 non l'ho segnalata.

### Correzione provata su una copia (26 dicembre 2026, `vira-piano.patch`; gioco non toccato)

**Modello:** il rivale prende abbrivio come prima, ma se per 4 s non guadagna almeno 0,02 m/s vira comunque; durante quella virata la soglia della barca «piantata» scende da 0,6 a 0,2 m/s finché passa il vento, al più per 15 s. Quattro costanti, **ipotesi nostre**. La prima stesura, senza la seconda parte, a 2 nodi virava 1 volta su 6.
**Banco:** 2 e 3 nodi, 12 virate su 12 (10,5-13,8 s; il giocatore 5,5-8,8, perché il rivale prima prova a prendere velocità). Mappa intera: cambiano 5 caselle su 1040, tutte a 2 nodi; nessun voto peggiora.
**Soglie in regata, scritte prima di misurare:** contro la 1.4.82, semi mai usati 222501-540, 6 barche, 6-10-14-18 nodi, Deriva e Fiocco, regate normali e coi giri di penalità. Per barca: scuffie in gara al più 8 in più; contatti fra rivali, contatti prima del via, non partiti a 30 s e boe sbagliate al più +10% o al più 8 casi in più; arrivati non meno dell'1%; tempo mediano entro l'1% a ogni vento. Si aggiungono semi (222541-580) una volta sola, se il numero che non passa ha la fascia che tocca lo zero; vale il totale. **Mi aspetto differenze piccole:** da 6 nodi in su la regola nuova dovrebbe scattare di rado. Se le regate risultano tutte identiche, la misura non ha provato la regola e si dice.

**Esito in regata (26 dicembre 2026, GitHub, giri 51986284535 e 51986296230; 640 regate per versione, semi 222501-540): tutte le soglie passano, senza semi aggiunti.** Gioco / corretto:

| | Deriva | Fiocco | Deriva coi giri | Fiocco coi giri |
|---|---|---|---|---|
| Regate cambiate | 4 su 160 | 16 su 160 | 5 su 160 | 18 su 160 |
| Scuffie in gara | 19 / 19 | 0 / 0 | 17 / 16 | 1 / 1 |
| Contatti fra rivali | 175 / 175 | 84 / 90 | 186 / 188 | 93 / 95 |
| di cui prima del via | 66 / 65 | 30 / 31 | 71 / 70 | 27 / 28 |
| Non partiti a 30 s | 99 / 101 | 82 / 80 | 105 / 107 | 84 / 81 |
| Boe dal lato sbagliato | 4 / 4 | 6 / 5 | 4 / 5 | 4 / 6 |
| Arrivati su 800 | 800 / 800 | 800 / 800 | 799 / 800 | 799 / 799 |

Tempo mediano +0,00% a ogni vento. **Limite:** la regola ha cambiato solo 43 regate su 640 (24 a 6 nodi), quindi la misura dice che non fa danni, non che in regata migliori qualcosa. I contatti del Fiocco salgono un poco (177 / 185 in tutto), entro la soglia; la fascia tocca lo zero.

**Il revisore ha trovato un errore grave nella patch appena misurata (26 dicembre 2026):** il limite di 15 s si riaccendeva da solo al passo dopo, quindi un rivale fermo teneva la soglia bassa quasi sempre; inoltre i contatori restavano vecchi dopo un abbrivio riuscito, una scuffia o i giri. **Corretto:** scaduti i 15 s (o passato il vento, o cominciati i giri, o dopo una scuffia) tutto si azzera e la barca riprende abbrivio prima di riprovare. Controllo fisso nuovo, `tests/fisica/virata_poco_vento.js`: la versione di adesso passa, la prima stesura e la 1.4.82 falliscono. Virate a 2-3 nodi: 12 su 12, tempi uguali a prima.
**La misura in regata si rifà**, perché il codice è cambiato: stesse soglie di sopra, semi nuovi 222601-640 (aggiunta, se serve, 222641-680). La tabella di sopra vale solo per la prima stesura.

**Esito della patch corretta (26 dicembre 2026, giri 51989533112 e 51989548270, semi 222601-640, 640 regate per versione): una soglia non passa, si aggiungono i semi.** Regate cambiate 59 su 640. Gioco / corretto, regate normali e coi giri sommate:

| | Deriva | Fiocco |
|---|---|---|
| Scuffie in gara | 39 / 40 | 8 / 9 |
| Contatti fra rivali | 310 / 312 | 174 / 187 (+7,5%) |
| **di cui prima del via** | 100 / 100 | **63 / 72 (+14%, 9 in più): non passa** (limite +10% o 8 casi) |
| Non partiti a 30 s | 181 / 175 | 171 / 174 |
| Boe dal lato sbagliato | 8 / 8 | 11 / 13 |
| Arrivati su 1600 | 1597 / 1597 | 1599 / 1600 |

Tempo mediano +0,00% a ogni vento. Contando separate le regate normali (33 / 37) e coi giri (30 / 35) passerebbero tutte e due; la soglia però era scritta «per barca», quindi vale la somma. Le fasce toccano lo zero: come scritto prima, si aggiungono una volta sola i semi 222641-680, solo Fiocco, e vale il totale dei due gruppi.

**Coi semi aggiunti (giri 51992570675 e 51992584116, Fiocco, 222601-680, 640 regate per versione): passa.** Contatti prima del via 147 / 152 (+3,4%; il secondo gruppo da solo 84 / 80), contatti fra rivali 376 / 390 (+3,7%), scuffie in gara 10 / 11, non partiti 352 / 350, boe 28 / 29, arrivati 3197 / 3198 su 3200. Tutte le soglie passano per le due barche: la patch corretta va nella 1.4.83.

## 16. Giro della mappa con Ale, solo Deriva (26 dicembre 2026)

Righe 1-15 guardate da Ale, 16-27 misurate da Claude (9 prove per vento). Il Fiocco è da fare. **Da correggere a fine giro, tutto insieme** (niente di questo è nel gioco):

1. **Pilota di prova, virata:** richiude la vela troppo presto. Aprendola una volta sola (28° o 22°, opzione `esceMolle`, spenta) la Deriva migliora fino a 16 nodi, da 18 non basta, il Fiocco peggiora.
2. **Pilota di prova, vento forte:** da 21-22 nodi di bolina e da 25 al traverso ondeggia già prima della manovra, e l'esito dipende dal momento (poggiata a scotta ferma: 45° a 22 nodi; a 25, 46° una volta su tre e 6° le altre). Usa la scotta automatica vera del gioco, mossa alla velocità delle mani: **la causa è lo strumento, non il gioco** (domanda di Ale): la regola lasca quando la barca passa i 12° e ricazza quando si raddrizza; nel gioco è istantanea e al traverso sta ferma (38° a 25 nodi), rallentata alle mani arriva sempre in ritardo e va da 38 a 60° (sbandamento 7-26°). Il rivale al traverso tiene la vela ferma a 46° (sbandamento 4°; apre solo oltre 15°, §18). Il pilota va rifatto: vela un po' più aperta e ferma. Nella raffica di bolina a 30 nodi scuffia 6 su 9, con la scotta ferma 0 su 9.
3. **Colore della mappa:** usa il caso di mezzo; giallo anche se una sola prova passa i 35°. Far partire la manovra in più momenti.
4. **Strambata controllata:** il pilota parte con la vela già a 40°, il rivale tutta aperta; metterli alla pari.
5. **Rivale del Fiocco:** muove la scotta più in fretta del giocatore (`muoviScotta`; V13 non passava i contatti, 338 / 387).
6. **Rivale a 30 nodi:** non riesce a poggiare (0 su 9, il pilota 9 su 9) e non finisce i giri; causa da provare: vela poco aperta e barca molto sbandata. A 2 nodi non finisce i due giri in 60 s.
7. **Per il velista:** da quanti nodi si scuffia strambando a vela aperta; se orzare subito al traverso salva; se a 30 nodi una deriva riesce ancora a virare; quanto cammina al traverso una deriva con la vela tutta mollata (nel gioco 2,2 nodi con 10 di vento, 3,6 con 18, 5,3 con 30).
8. **Giri di penalità con 2-3 nodi (visto da Ale, `momento1.png` e `momento2.png`):** il rivale fa tre quarti di giro, arriva vicino al vento, scende sotto 0,6 m/s e torna indietro (`js/regate.js`, `giroAI`, `s.u < 0.6`), poi ricomincia: a 2 nodi non finisce mai, neanche in 120 s; col Fiocco nemmeno a 3. Stesso difetto dell'oss. 205, dentro i giri. Su una copia, soglia 0,3 m/s: 3 su 3 a 2, 3 e 4 nodi con le due barche (a 2 nodi 64-69 s), da 6 a 25 nodi tempi uguali al secondo; con 0,4 a 2 nodi non basta. La soglia era messa perché una barca restava ferma 26 s vicino al vento: va ricontrollato in regata coi giri. **Prossima versione, dopo la 1.4.83**, con soglie scritte prima, semi nuovi e revisore.
9. **Strambata a vela aperta, la sequenza (F248, 26 dic):** un velista dice che di solito la scuffia non è immediata: prima la straorza, la barca al traverso, la sbandata. Nel gioco la Deriva si rovescia mezzo secondo dopo il colpo, ancora a 145 gradi dal vento. Da confrontare con le fonti scritte (F237, F242); poi, se serve, proposta a parte.
10. **Virata con 2-3 nodi (F248):** «critica, può non riuscire»; nel gioco riesce sempre. Da 25 nodi in su, invece, «con le derive non si esce»: il punto 6 a 30 nodi scende in fondo.

## 17. Giri di penalità con 2-3 nodi: soglie prima della misura (26 dicembre 2026)

Patch `sperimentale/voce-222/giri-piano.patch`: `GIRO_AI_FERMA` da 0,6 a 0,3 m/s (scelta sul banco del §16.8; 0,4 non basta, 0,2 uguale a 0,3). **Misura:** solo regate coi giri, contro la 1.4.83, semi mai usati 222701-740, 6-10-14-18 nodi, Deriva e Fiocco. **Soglie per barca:** scuffie in gara al più 8 in più; contatti fra rivali, prima del via, non partiti a 30 s, boe sbagliate al più +10% o 8 casi in più; arrivati non meno dell'1%; tempo mediano entro l'1% a ogni vento; **giri: penalità scontate non meno del 5% in meno, tempo mediano dalla penalità ai giri finiti non più lungo del 5%; squalificati al più 2 in più.** Se un numero non passa e la fascia tocca lo zero, si aggiungono una volta 222741-780 e vale il totale. **Controllo fisso** da aggiungere: due giri finiti a 2, 3 e 4 nodi entro 90 s, le due barche; la 1.4.83 deve fallire.

## 18. Pilota di prova rifatto e righe del Fiocco (26 dicembre 2026; gioco non toccato)

**Strumento:** la vela del pilota segue la stessa regola dei rivali (vento apparente meno 17°, oltre 15° di sbandamento apre 1,5° per grado; nella Deriva molla in uscita di virata) alla velocità delle mani; le strambate controllate partono a vela aperta per tutti e due; la manovra comincia in tre momenti diversi; gialla anche con una sola prova oltre 35°; sotto i 4 nodi la prova dura 30 s. **Rettifica al §16.2:** anche il rivale apre la vela quando sbanda, oltre 15° (prima stava scritto di no). **Le misure del pilota nei §12-16 sono dello strumento vecchio.**

**Effetto:** 57 caselle su 1040 cambiano colore: 41 peggio, 16 meglio, quasi tutte per la regola nuova del giallo. Deriva, pilota e rivale ora quasi uguali fino a 18 nodi: virata a 12 nodi 19° e 19° (prima 26°), a 18 nodi 24° e 25° (prima 43°); strambata controllata, passaggio della vela a 2,9 e 2,7 s. **Rettifica (§20):** le scuffie del pilota in virata da 22 nodi venivano da due regole mancanti nel pilota, non dalla barra a fondo.

**Fiocco, dubbi** (non è il giro riga per riga, che resta da fare: Ale, 27 dic)**:**
1. **Virata con 5-7 nodi: piega più che con 12** (23° contro 15°, rivale 18° e 13°). L'equipaggio comincia a passare 12° prima del vento (`passaDa`); a 6 nodi la barca gira piano, i due arrivano di là prima della prua e la rovesciano verso il lato nuovo. Non scuffia. Da valutare: far partire il passaggio in base al tempo e non all'angolo.
2. **Rivale più svelto in ogni strambata** (1,2 s contro 2,9 a 12 nodi): sono le mani più veloci del §16.5.
3. **Raffica al traverso da 22 nodi:** il pilota arriva a 49-60°, il rivale a 38-41°. Forse ancora le mani: non provato.
4. Vele mollate: come la Deriva (2,3 nodi con 10, 4,0 con 18 dopo 20 s).

**Esito del §17 (26 dicembre 2026, giro 52000665755, semi 222701-740, 320 regate a coppie coi giri): le soglie passano tutte.** Deriva: scuffie in gara 19 → 25 (limite 8 in più), contatti fra rivali 166 → 171, prima del via 60 → 61, non partiti 77 → 79, boe 3 → 5, arrivati 800 → 797 (-0,4%), penalità scontate 180 → 182, dalla penalità ai giri 61,6 → 58,2 s. Fiocco: 4 → 4, 90 → 91, 30 → 30, 85 → 85, 13 → 12, 800 → 800, 111 → 111, 49,5 → 49,2 s. Squalificati 0, tempi mediani uguali. **Non piace:** nella Deriva a 18 nodi le scuffie totali vanno da 48 a 63 (dopo l'arrivo 28 → 37; fascia da -2 a +78%): non era fra le soglie, si riguarda nel §19.

## 19. Correzione della 1.4.83 e misura nuova (26 dicembre 2026, prima dei numeri)

**Errore nostro nella 1.4.83:** i «10-14 s» a 2-3 nodi valevano per un solo momento di partenza. Coi momenti diversi del §18, a 3 nodi il rivale della Deriva vira anche dopo 29 s (9 volte su 36): la velocità cresce di un filo alla volta e ogni 0,02 m/s in più fanno ripartire l'attesa. **Correzione:** `ABB_CRESCE` da 0,02 a 0,04 m/s (0,06 e 0,08 danno gli stessi numeri): 0 su 36, il resto del banco uguale. Il controllo `virata_poco_vento.js` prova ora 18 virate per vento; nuovo `giri_poco_vento.js`. La 1.4.83 li fallisce entrambi.

**Errore di metodo:** il commit della mappa (ebe257d) è partito col controllo rosso, perché il comando guardava l'uscita di `tail` e non quella del controllo.

**Misura:** `sperimentale/voce-222/v1484.patch` (le due correzioni insieme) contro la 1.4.83, semi mai usati 222801-840, regate normali e coi giri, stessi venti e barche. **Soglie:** quelle del §17 per barca, sommando normali e giri (tempi per tipo di regata). **In più, scritta dopo aver visto 48 → 63 e quindi più severa:** scuffie totali per barca, la fascia al 95% non deve stare tutta sopra lo zero, né nelle regate coi giri né in quelle normali. Se un numero non passa e la fascia tocca lo zero, si aggiungono una volta 222841-880 e vale il totale.

**Esito del §19 (giri 52002934813 e 52002938171, 640 regate a coppie): passano tutte le soglie.** Normali e giri sommati, 1.4.83 → patch. Deriva: scuffie in gara 33 → 34, totali 139 → 139 (normali 61 → 57, coi giri 78 → 82, fascia da -23 a +45%), contatti fra rivali 339 → 345, prima del via 132 → 133, non partiti 228 → 229, boe 6 → 5, arrivati 1597 → 1600; penalità scontate 168 → 172, tempo ai giri finiti 60,0 → 61,0 s. Fiocco: 4 → 5, 7 → 8, 183 → 184, 69 → 69, 193 → 192, 11 → 10, 1598 → 1598; 96 → 97, 50,7 → 50,7 s. Squalificati 2 → 2, tempi mediani uguali.

## 20. Revisione della 1.4.84 e pilota corretto (26 dicembre 2026)

**Revisore: niente di grave nella patch, un errore grave nel pilota di prova.** Gli mancava la regola «piantata» dei rivali (sotto 0,6 m/s e vicino al vento: tutta la vela) e, trovato dopo, teneva la barra dalla stessa parte anche andando indietro. Aggiunte tutte e due: virata della Deriva a 22 nodi da 9 scuffie su 9 a 0, 37° come il rivale; con raffica uguale. A 25 e 30 nodi la Deriva non finisce la virata (9 su 9; il rivale 2 su 9 a 25): priorità bassa, il velista dice che con quel vento non si esce. Dopo il secondo revisore poggia sempre, come i rivali, non solo in virata. **14 caselle del pilota cambiano: 10 meglio, 4 peggio** (Deriva: parte-bolina 22, raf-bolina 25 e poggiata 30 da bene a difficile, raf-bolina-f 30 da difficile a ferma). Rispetto alla mappa della 1.4.83 le caselle cambiate sono 70, 45 verso il peggio, quasi tutte per la regola del giallo.

**Altri rilievi:** `giri_poco_vento.js` non era in nessuna lista, aggiunto. Da ferma, il rivale vira in 37-49 s con 2-3 nodi e in 25-38 con 4: il pilota, che non prende abbrivio, con 2-3 nodi non ci riesce mai; si lascia così. Il primo revisore ha visto, a 25 nodi nei giri, 3 casi su 72 passare da «mai finito» a scuffia; il secondo, con altre 72 prove, nessuna differenza: non confermato.

**Mappa, giri di penalità:** sotto i 4 nodi la prova dura 90 s invece di 60: con 2 nodi i giri finiscono in 64-73 s e la casella restava «non riesce» solo per il tempo.

## 21. Proposta: i due dubbi del Fiocco (26 dicembre 2026, da approvare; gioco non toccato)

Due correzioni separate, una per volta: prima l'equipaggio, poi le mani. La Deriva non cambia in nessuna delle due.

### A. L'equipaggio in virata

**Che cosa succede** (`peso_virata.js`, 9 prove per vento, `peso_virata.txt`). Peso: 1 tutto fuori sul bordo vecchio, 0 al centro, −0,5 mezzo fuori dall'altra parte. Sbandamento: + verso il lato sottovento vecchio, − dall'altra parte. Pilota:

| nodi | parte prima del vento | peso all'inizio | peso quando passa il vento | sbandamento massimo |
|---|---|---|---|---|
| 5 | 0,75 s | 0,19 | −0,23 | +20° |
| 6 | 0,63 s | 0,28 | **−0,50** | **+23°** |
| 8 | 0,50 s | 0,48 | −0,50 | +17° |
| 10 | 0,43 s | 0,69 | −0,50 | −14° |
| 12 | 0,37 s | 0,95 | −0,23 | −15° |
| 16 | 0,33 s | 1,00 | −0,03 | −22° |
| 20 | 0,30 s | 1,00 | +0,09 | −28° |

I rivali uguale: +22° a 5 nodi, −13° a 12.

**Rettifica al §18.1.** Il solo tempo non basta a spiegarlo: con poco vento i due sono già quasi al centro, eppure il codice li sposta lo stesso fino a mezzo peso oltre. Partendo a 6 nodi 0,33 s prima, come a 14, arriverebbero comunque a −0,5. **Controprova su una copia:** senza la partenza anticipata a 6 nodi si resta entro 7°. Toglierla del tutto però non si può: serve contro le scuffie in raffica (voce 200).

**Fonte sul lato:** F109 (misure in acqua, Laser) descrive la virata rollata: un po' di sbandamento sottovento all'inizio, poi la barca si inclina molto, oltre 60° con poco vento, **dal lato opposto** a quello del gioco. È una barca singola e lì il rollio è voluto: dice il verso, non quanto. Quando debba partire un equipaggio di due non lo dice nessuna fonte che abbiamo.

**Modello più semplice, nessuna costante nuova:** l'equipaggio parte in tempo per essere **al centro quando passa il vento**, e lì aspetta. Il tempo che gli serve lo dà il numero che c'è già (`passaPeso`, 0,8 s da un bordo all'altro): da tutto fuori 0,4 s, a 6 nodi 0,11 s. Parte quando «angolo dal vento diviso velocità di rotazione» scende sotto quel tempo, e mai prima dei 12° di oggi. Sparisce il «mezzo peso oltre». `passaU` e `passaR` restano per prudenza: con la regola nuova i casi per cui erano nati non scuffiano più neanche senza (revisore).
**Dal vento di 14 nodi in su mi aspetto quasi niente di diverso:** lì il limite dei 12° arriva prima.

| # | Passa se | Oggi |
|---|---|---|
| E1 | a 5, 6, 7 e 8 nodi, pilota e rivali, lo sbandamento massimo di ogni prova è al più 12° | fino a 23° |
| E2 | a 10-20 nodi sbandamento massimo (mediana) entro 3° da oggi | 14-15° a 10-12 |
| E3 | scuffie nelle cinque griglie S1-S5: in nessuna più di oggi | 0, 6, 0, 1, 17: 24 su 6480 |
| E4 | H1, H8, H9, G3 20 su 20, K2-K4: passano. Le controprove di H8 e H9 si fanno con la regola vecchia, e devono ancora scuffiare | passano; controprove 16 e 28 scuffie |
| E5 | tempo di virata entro 0,2 s, velocità minima entro 0,3 nodi, a ogni vento da 5 a 20 | 3,4 s e 2,4 nodi a 6 |
| E6 | virate di F4: velocità rimasta entro 2 punti da oggi, ognuna | 54 / 57 / 49%, media 53: V1 **non passa già oggi** (alla 1.4.62 50 / 55 / 46) |
| E7 | Deriva identica; tabella della rotta del Fiocco identica | — |
| E8 | mappa: nessun voto peggiore fino a 20 nodi | — |
| E9 | regate, Fiocco, 6-10-14-18 nodi, normali e coi giri, semi nuovi 222901-940, 320 per versione: scuffie in gara al più +8, boe sbagliate al più +8, contatti fra rivali al più +10%, arrivati al più −3, tempo entro 0,5% in tutto e 1% a ogni vento (soglie del 219 §26) | — |

E9: una sola aggiunta (222941-980, vale il totale), solo se non passano i soli contatti e la fascia tocca lo zero. Anche se l'effetto vero fosse zero, E9 boccerebbe per caso circa una volta su cinque.

**Soglie cambiate dopo aver visto dei numeri, e perché.** Il revisore ha provato A su una copia. Due mie soglie erano sbagliate: E3 chiedeva zero scuffie quando oggi sono 24, ed E6 usava i numeri della 1.4.62. Le ho rifatte come «non peggio di oggi». E2 è stata stretta (20° era troppo largo), E4 precisata.
**Quindi il banco di A è già visto, non è più una prova:** sbandamento massimo a 6 nodi da 23 a 7° (pilota) e da 18 a 6° (rivali), caso peggiore fra 5 e 8 nodi 9,4°; dai 14 nodi in su uguale; griglie identiche a oggi; tempi e velocità minima entro 0,1; G3 e K2-K4 passano; mappa delle virate senza voti cambiati. **Restano da vedere davvero E7, il resto di E8 e soprattutto E9.**
Togliere del tutto l'anticipo, invece, porta le scuffie nelle griglie da 24 a 129: serve, e A lo conserva.

**Esito di E9 (27 dicembre, giri 52039857456 e 52039860695, 320 regate a coppie): passa.** Scuffie in gara 7 → 2, boe 18 → 20, contatti fra rivali 193 → 208 (+7,8%, fascia da −11 a +28%), arrivati 1600 → 1599, non partiti 212 → 194, tempo +0,12% (−0,12, −0,16, +0,17, +0,41%).

**Gli scontri si sommano da una versione all'altra? (domanda di Ale, 27 dicembre).** La soglia confronta solo con la versione prima: cinque +5% di fila passerebbero tutti e farebbero +28%. **Misura aggiunta, soglia scritta prima dei numeri:** stesse regate di E9 con la 1.4.74 (prima della vela nuova) e la 1.4.80 (`ritorno-1474.patch`, `ritorno-1480.patch`). Contatti fra rivali della versione con A **al più +10% rispetto a ognuna delle due**. Se non passa, A non entra senza una decisione di Ale.
**Esito (giri 52042336928, 52042340124, 52042343099, 52042346243): passa.** Contatti fra rivali, stesse 320 regate: 1.4.74 **240**, 1.4.80 **237**, 1.4.84 **193**, con A **208**. Cioè −13,3% (fascia da −32 a +10%) e −12,2% (da −34 a +17%). Le scuffie in gara: 59, 0, 7, 2. Riportato: non partiti a 30 s 196, 171, 212, 194. Il calo non è dimostrato (le fasce contengono lo zero) e la 1.4.74, con 59 scuffie, è un'altra barca: una somma non si vede, ma non è esclusa. **D'ora in poi, solo Fiocco:** limite del +10% anche rispetto alla versione **col numero più basso** sulle stesse regate, oggi la 1.4.84 (193, quindi al più 212 coi semi 222901-940). Partire dalla 1.4.80 non basterebbe (revisore): 193 → 212 → 233 → 256 passerebbe. A ne ha già usati 7,8 punti.

**Esito degli altri criteri.** E1 passa (peggiore 9,4° fra 5 e 8 nodi), E2, E3 (24 su 6480, uguale), E4 (K1 non passava già), E5, E6 (54 / 57 / 49%) passano; E7: Deriva identica, tabella della rotta identica con e senza A (quella nel gioco è già diversa da quella rifatta oggi: voce 219).
**E8 non passa per una casella:** rivale del Fiocco, giri di penalità a 20 nodi, da «bene» a «difficile». Lo sbandamento massimo va da 34,9 a 35,3° e il confine del giallo è 35 (`giri_molti.js`: 108 prove per vento, 16-22 nodi: mediane entro 0,5°, scuffie 0 su 648 con tutte e due; a 20 nodi oltre 35° 0 prove su 108 prima, **36 su 108** con A). **Scelta di Claude, dichiarata: A entra lo stesso.** Non è una soglia passata.
**Revisore: nessun errore nel codice del gioco.** Il controllo non si accorgeva del difetto: aggiunta la prova H10 con tre controprove; corretti i commenti di `passaPeso`, `passaDa`, `passaU`, `passaR`. Precisazione sua: a 5-6 nodi il meglio viene soprattutto dall'aver tolto l'anticipo vecchio, la partenza calcolata lì scatta di rado.

### B. Le mani dei rivali del Fiocco — CHIUSA (27 dicembre 2026, decisione di Ale: resta com'è)

**Non si fa e non si ripropone.** Ale: gli avversari possono avere una guida diversa dal giocatore, se serve a ridurre gli scontri. Le mani svelte sono rimaste solo nel Fiocco proprio per questo: con quelle lente i contatti fra rivali salivano (+14,5% e +6,2%, limite 5%). È una semplificazione dichiarata. Quello che segue resta come storia; le misure M1-M6 non sono state fatte.

**Oggi:** strambata controllata, il boma passa dopo 1,2 s (rivali) e 2,9 s (pilota) a 12 nodi; Deriva 2,7 e 2,9. Il giocatore muove la scotta a 0,27 della corsa al secondo, i rivali del Fiocco coprono il triplo al secondo di quello che manca.

**Non è la prima volta.** Le mani lente nel Fiocco non sono passate due volte, sempre per i contatti fra rivali: 338 → 387 (+14,5%) e 208 → 221 (+6,2%, limite 5%). Per regola la voce è chiusa: riaprirla vuole un fatto nuovo.

**Fatto nuovo 1: la frenata si allungava per colpa del fiocco, non della randa** (`frena_mani.js`, `frena_mani.txt`). Nel codice il fiocco dei rivali si molla solo quando la randa è già aperta oltre 0,9. Con le mani lente vuol dire 3 s dopo, e intanto tira. Metri per scendere sotto 1,2 m/s, di bolina (45°):

| nodi | oggi | B, mani lente come provate | **D, fiocco lento ma mollato insieme alla randa** |
|---|---|---|---|
| 6 | 8,0 | 10,5 | 8,7 |
| 10 | 10,6 | 14,4 | 11,5 |
| 14 | 10,4 | 15,3 | 11,4 |
| 18 | 9,4 | 14,8 | 10,1 |

A 60° è uguale nel verso (14 nodi: 16,1, 21,3 e 17,3 m). D usa per il fiocco la stessa velocità dei tasti E e D del giocatore. Il banco prova solo la frenata a rotta tenuta, non la ripartenza.

**Fatto nuovo 2: la spiegazione scritta nel 219 §28 era sbagliata.** Lì si dava la colpa anche alle tabelle di frenata vecchie (`FR_TAB`, `FR_T`). Quelle le usa solo la guida «guardano tutte», che in quelle misure era spenta: non c'entravano. **Che la frenata lunga sia la causa dei contatti resta un'ipotesi.**

**Modello più semplice, nessuna costante nuova:** `muoviScotta` vale anche per il Fiocco (0,27 al secondo), con la mollata in uscita di virata già usata dalla Deriva; quando la scotta **voluta** supera 0,9 il fiocco comincia ad aprirsi subito, a 0,27 al secondo, senza aspettare la randa. Sono gli stessi casi di oggi (attesa, barca piantata, frenate, forte sbandamento): cambia solo che si guarda la scotta voluta e non quella raggiunta. Quando il rivale smette di mollare, il fiocco torna subito automatico, come oggi. Vale anche nelle previsioni (`startTime`, `glideY` e le due a turno), se no i rivali contano su frenate che non fanno; `fantasmi.js` copia già tutta la gara.

| # | Passa se |
|---|---|
| M1 | strambata controllata a 6-18 nodi: il boma passa entro 0,5 s dal pilota |
| M2 | mappa: nessuna scuffia nuova fino a 20 nodi; gli altri voti peggiori si riportano |
| M3 | regate: scuffie in gara al più +25% o +8 casi; boe sbagliate al più +5; arrivati entro 1%; tempo entro 2%; strambate a vela aperta sotto il 2% (soglie del 219 §24) |
| M4 | **contatti fra rivali: numero al più +5%, e fascia del 95% tutta sotto +20%** (la seconda condizione aggiunge poco: decide il numero) |
| M5 | contatti prima del via al più +10% o +8 casi; non partiti a 30 s al più +10% o +8 |
| M6 | 24 barche con «guardano tutte»: contatti al più +10%, arrivati entro 1% |

**Misura M3-M5:** Fiocco, stessi venti, normali e coi giri, contro la versione che esce da A, semi nuovi 223001-160: **1280 regate per versione**, quattro volte l'ultima. Con 320 la fascia era larga da −15 a +36%: non distingueva un +5% da niente. Con 1280 mi aspetto circa ±14. **Nessuna aggiunta di semi.** Anche se il vero effetto fosse zero, M4 boccerebbe per caso circa una volta su quattro: lo so prima e lo accetto.
**M6:** 40 regate a coppie, semi 223201-240. Qui le tabelle di frenata si usano davvero e con D la frenata di bolina è circa 1 m più lunga: prima della misura si rifanno col banco, stesso metodo. Se passa tutto tranne M6, le mani lente entrano solo con la guida normale.
**Se M4 non passa, le mani restano come oggi e si chiude:** la differenza si scrive fra le semplificazioni.

### Rischi

- **A cambia la barca anche per il giocatore**, solo in virata e soprattutto sotto i 12 nodi.
- **D rende il fiocco dei rivali un numero con memoria:** nelle previsioni oggi si ricalcola a ogni passo, va copiato in tutte. Dimenticarne una non dà errore: serve un controllo apposta.
- Il fiocco automatico, dei rivali e del giocatore, resta istantaneo quando si ricazza: non è tutta parità.
- Controlli al bit dei rivali del Fiocco da spostare alla versione nuova, una volta per correzione.

### Revisione (26 dicembre 2026, agente a contesto pulito)

Due errori gravi, tutti e due nelle soglie di A (E3; E4 ed E6): corretti, e i numeri di oggi ricontrollati da me (griglie e `freno.js oggi`). Punti medi e piccoli su B, M6 e bocciature per caso: applicati. Confermati: numeri delle tabelle, segno dello sbandamento, uso di F109, `FR_TAB` estraneo alle misure della 219. Il testo corretto non è stato rivisto una seconda volta.

### Che cosa serve da Ale

**Aggiornato il 27 dicembre:** B è chiusa. Resta il via ad A (equipaggio in virata), che non riguarda gli scontri: vale anche per la barca del giocatore. Le misure di A si confrontano con la 1.4.84.

## 22. Fiocco, giro della mappa riga per riga: attese scritte prima dei numeri (27 dicembre 2026)

Barca 1.4.85, gioco non toccato. Tutte le 27 righe, 13 venti (2-30 nodi), pilota e rivale dove la riga esiste per tutti e due, **9 prove per casella**. Script: `sperimentale/voce-222/giro_fiocco.js`. I numeri dei §12-14 (pilota vecchio) non si usano.

**Già visto prima di scrivere, quindi non è una conferma:** §18 e §21 (Fiocco, pilota nuovo: sbandamento in virata, strambata controllata a 12 nodi, raffica al traverso da 22 nodi 49-60° e 38-41°, vele mollate a 10 e 18 nodi); i §12-14, col pilota vecchio; la scuffia a vela aperta della Deriva mezzo secondo dopo il boma (F248); la formula del colpo del boma (§3). La mappa della 1.4.85 per il Fiocco non l'ho aperta.

**Tre fasce di vento, tre verdetti separati:** poco (2 e 4), uso (6-20), forte (22, 25, 30). Per il vento forte l'unica fonte è F248 («con le derive non si resta dritti»): priorità bassa. Verdetti come al §1. Soglie nostre, salvo i numeri delle fonti. Le righe con raffica si provano anche con la raffica che sale in 3 s: a gradino la raffica arriva prima di ogni reazione (lezione della 219).

| # | Riga | Che cosa ci si aspetta | Passa se | Fonte |
|---|---|---|---|---|
| 1a | Virata | velocità minima, barra data come nel 470 misurato | a 12, 13 e 13,5 nodi, in ognuna delle tre virate, 29-53% dell'entrata | F4, 470 misurato |
| 1b | | tempo da 40 a 40°, stesse prove | 3,4 / 2,9 / 5 s, ±1 | F4 |
| 1c | | torna al 90% | 8-12 s, stesse prove | F4 |
| 1d | | metri persi contro andare dritti, in lunghezze (4,7 m) | acqua piatta: 6 nodi 0; 10-14 0,5; 16-20 1; margine nostro ±0,5; contati fino a 15 s dopo la prua al vento | F106 (stima di un allenatore, 420 fra le barche) |
| 1e | | con 2 nodi è critica e può non riuscire | almeno una prova su 9 non riesce in 60 s, pilota e rivale contati a parte | F248 |
| 1f | | velocità di bolina prima della virata, a 9,7 / 11,7 / 15,6 / 19,4 nodi | 4,9-5,8 / 5,2-6,25 / 5,7-6,9 / 6,1-7,35 (media della flotta −0,4, migliore +0,4) | F213, misurata; la barca è costruita sui numeri della stessa serie |
| 2 | Virata con raffica | sbanda almeno quanto senza | mediana, 6-20 nodi, in almeno 7 venti su 8 | nessuna |
| 3a | Strambata controllata | recuperare la scotta attenua la botta | stessa uscita (125°): meno scuffie, o a pari scuffie meno sbandamento, in ogni vento da 8 a 20 | F237, F65; F64 e F242 dicono di non cazzare |
| 3b | | non è una manovra senza rischio col vento forte | solo riportato | F237, nodi non detti |
| 4 | Controllata, raffica | sbanda almeno quanto senza | come la 2 | nessuna |
| 5a | A vela aperta | prima la straorza, poi la scuffia: la barca arriva verso il traverso | mediana dell'angolo dal vento alla scuffia al più 110° | F248 |
| 5b | | la scuffia non è immediata | mediana almeno 2 s dopo il boma | F248 («non subito»; i 2 s sono nostri) |
| 6-7-8 | Boma a 50, 60, 70° | meno è aperta, meno botta | 50 ≤ 60 ≤ 70 ≤ aperta: prima le scuffie, poi lo sbandamento di chi resta dritto (margine 1°), ogni vento da 8 a 20 | F240, video non visto |
| 9 | Aperta, barca lenta | più botta che a velocità normale | scuffie da 8 a 20 nodi non meno | F237, F242; verso già nella formula |
| 10 | Aperta, barca veloce | meno botta | scuffie da 8 a 20 nodi almeno il 25% in meno | come la 9 |
| 11 | Scotta forzata (rivale) | come il pilota a vela aperta | scuffie entro il 15% delle prove | controllo interno |
| 12 | Aperta, subito al traverso | F239: poco rischio; F248: domanda senza senso | solo riportato | in disaccordo |
| 13 | Controllata e poi al traverso | a vela cazzata si scuffia o ci si traversa, lascando appena passa il boma no | 13a: boma tenuto a 15°, a 16-20 nodi scuffia almeno metà delle prove; 13b: stessa strambata lascando appena passa il boma, da 14 a 20 nodi almeno il 25% di sbandamento in meno | F237 |
| 14-15 | Poggiata, lascando e a scotta ferma | a scotta ferma si poggia peggio: più sbandata e più lenta ad arrivare | sbandamento sottovento a scotta ferma non minore, e almeno 0,2 s in più, in ogni vento da 12 a 20 | F38 (barca singola, senza numeri) |
| 16 | Orzata | alla fine va come in bolina dopo 15 s | velocità finale entro il 10% di quella della riga 1f, 6-20 nodi | F213, indiretta |
| 17 | Orzata a scotta ferma | la vela sbatte, la barca rallenta | finale più bassa che cazzando a ogni vento | nostra, già vista (219, R8) |
| 18-19 | Raffica di bolina, lascando e a scotta ferma | lascare raddrizza | dove a scotta ferma si superano i 15°: meno sbandamento in almeno il 95% delle prove (raffica in 3 s) | F1, F81, F82 |
| 19b | | oltre i 25° la spinta che raddrizza cala: senza far niente da lì si torna su di rado | a scotta ferma, prove che superano 40° e non scuffiano: riportate | F4, calcolata |
| 20-21 | Raffica al traverso, lascando e a scotta ferma | come 18-19 | come 18-19 | F1, F81, F82 |
| 22 | Raffica al lasco | non scuffia, la barca accelera | velocità massima in raffica più alta di prima, 6-20 nodi | nessuna |
| 23-25 | Partenze da fermo di bolina, al traverso, in poppa | tempi: nessuna fonte. Velocità dopo 25 s | al traverso, a 9,7 nodi, 6,85 ± 0,4; il resto riportato | F211 (calcolata, e la barca è tarata lì) |
| 26 | Vele mollate | non si ferma subito, rallenta, si raddrizza | a ogni vento da 6 a 20: dopo 3 s ancora almeno il 50% della velocità, dopo 20 s meno del 60%, sbandamento sotto 5° | F248 |
| 27 | Due giri di penalità | nessuna fonte dà secondi | 12-30 s da 6 a 20 nodi (soglia già usata per i rivali) | F74 per la manovra; tempi nostri |

**Controlli uguali per tutte le righe, per trovare le strane** (dicono dove guardare, non danno un verdetto): fuori dal gruppo della vela aperta, una scuffia o una manovra non riuscita fino a 20 nodi; una prova oltre 35° fino a 20 nodi; pilota e rivale diversi di oltre 10° di sbandamento o di oltre 1,5 s e metà del tempo; sbandamento che con più vento scende di oltre 5°; i due lati della barca diversi. Per ogni strana, due tracce passo per passo prima di dare la colpa al gioco.

**Mi aspetto che non passino:** 1a con la barra svelta, 1c, 1e, 5a, 5b.
**Ricerca di oggi:** nessuna fonte trovata coi secondi di una partenza da fermo, di due giri di penalità o di una strambata a due vele.

### Revisione delle attese, prima dei numeri (27 dicembre 2026, agente a contesto pulito)

Tre punti gravi, tutti corretti **prima di misurare**: la riga 13 confrontava due strambate diverse; i confronti fra sbandamenti passavano anche quando scuffiavano tutte; a 2 nodi la prova finiva troppo presto e «non riesce» poteva venire dalla finestra. Corretti anche F106 (il secondo numero vale con le onde, che nel gioco non ci sono) e la durata uguale con e senza raffica. **Lettura fissata ora** (`giro_fiocco_leggi.js`): conta la mediana delle 9 prove, pilota e rivale a parte; con meno di 10 casi, o se scuffiano tutte, «non misurato».

**Non sono prove nuove**, perché il numero o qualcosa di molto vicino era già noto: 13 (§14, B1 e B2), 14-15 (§14, E1), 17, 26 (§18), 27 (§14). **Non possono diventare «giusto»**, perché manca la fonte o perché la barca è tarata lì: 1f, 2, 4, 9, 10, 11, 16, 17, 22, 23-25, 27. Nelle partenze da fermo le 9 prove sono 3 diverse, ripetute.

## 23. Fiocco, giro della mappa riga per riga: esito (27 dicembre 2026, barca 1.4.85, gioco non toccato)

773 caselle, 6957 prove, più quelle allo specchio (`giro_fiocco.txt`); controlli di chi guida in `giro_fiocco_controlli.txt`. Non valide 54 prove, tutte a 30 nodi al traverso: la barca si rovescia prima di cominciare. Lati uguali in tutte le righe.
**Fino a 20 nodi, fuori dalle strambate a vela aperta (anche a 60 e 70°): nessuna scuffia e nessuna manovra non riuscita**, pilota e rivale.

| # | Riga | Verdetto fino a 20 nodi | Che cosa è uscito |
|---|---|---|---|
| 1 | Virata | **dubbio, verso chiaro** | con la barra del 470 misurato: velocità minima 54-58% dell'entrata con le due virate a 45° (470: 29-53%, non passa) e 49-50% con quella a 30° (passa); da 40 a 40° passano due su tre (2,8 e 2,2 s; 3,6-3,8 contro 5 no); **90% della velocità dopo 5,0-6,4 s invece di 8-12: non passa mai**. Persa circa mezza lunghezza da 10 a 20 nodi: come F106 fino a 14, sotto da 16 (F106 dice 1; passa solo col margine nostro); a 6 nodi 0,7 invece di 0 (non passa). Con 2 nodi riesce sempre, 9 su 9 per tutti e due (F248: può non riuscire). Velocità di bolina dentro F213 |
| 2 | Virata con raffica | senza fonte | sbanda più che senza, come atteso. A 20 nodi fino a 44° il pilota e 37° il rivale con la raffica in 3 s; 57 e 49° col gradino |
| 3 | Strambata controllata | dubbio | sempre meno botta che a vela aperta, 7 venti su 7 (a 20 nodi 12°, stessa uscita). F64 e F242 però dicono di non cazzare prima |
| 4 | Controllata, raffica | senza fonte | più sbandata che senza, come atteso |
| 5 | **A vela aperta** | **dubbio, il più forte** | 37 scuffie su 63 fra 8 e 20 nodi, da 12 in su. **Arrivano 0,25 s dopo il boma, ancora a 147° dal vento;** F248 dice prima la straorza e la barca al traverso, poi la scuffia. Rivale con la scotta forzata uguale |
| 6-7-8 | Boma a 50, 60, 70° | dubbio | meno è aperta, meno botta: 7 venti su 7. Scuffie da: mai, 20, 16 nodi |
| 9 | Aperta, lenta | dubbio | 45 scuffie contro 37, nel verso atteso (già nella formula) |
| 10 | Aperta, veloce | dubbio | 33 contro 37: −11%, **non passa** il 25% |
| 11 | Scotta forzata (rivale) | senza fonte | 36 contro 37: come il pilota |
| 12 | Aperta, subito al traverso | dubbio | 39 contro 37: non salva e non peggiora |
| 13 | Controllata, poi al traverso | dubbio | boma tenuto a 15°: 0 scuffie a 16-20 nodi (**13a non passa**; si rovescia solo a 30). Lascando si sbanda 14 invece di 16° a 18 nodi (**13b non passa**, soglia 25%). F237 non dice con quanti nodi |
| 14-15 | Poggiata, lascando e a scotta ferma | dubbio | sbandamento quasi uguale (al più 0,7° di più a scotta ferma), secondi uguali: **la parte sui secondi non passa**. F38 non dà numeri ed è una barca singola |
| 16, 17 | Orzata, anche a scotta ferma | senza fonte | finisce alla velocità di bolina, 8 venti su 8; a scotta ferma più lenta, 8 su 8 |
| 18-19 | Raffica di bolina | giusto nel verso, con riserva | lascando meno sbandata: col gradino 45 su 45; con la raffica in 3 s 9 su 9, cioè **non misurato** (servono 10 casi) |
| 20-21 | Raffica al traverso | giusto nel verso | passa: 36 su 36 con la raffica in 3 s, 45 su 45 col gradino |
| 22 | Raffica al lasco | senza fonte | accelera, 4° di sbandamento al massimo |
| 23, 25 | Da fermo, di bolina e in poppa | senza fonte | 90% della velocità in 5-16 e 2,4-11 s |
| 24 | Da fermo, al traverso | dubbio | 6,2 nodi con 9,7 di vento invece di 6,85 (F211): **non passa**. Ma F4 dice 6,4. Le due fonti non concordano; già noto (`fiocco_banco.js`, `fiocco_traverso.js`), uguale almeno dalla 1.4.62 |
| 26 | Vele mollate | dubbio, concorda | rallenta e si raddrizza come dice F248 (una persona, barca non detta). **Non passa a 16-20 nodi:** dopo 3 s resta il 46% della velocità, la soglia (nostra) era 50 |
| 27 | Due giri di penalità | senza fonte | 30 s a 6 nodi, 16 a 20 |

**In tutto: giusto 4 (solo nel verso), dubbio 14, sbagliato 0, senza fonte 9.**

**Raffiche (18-21).** Fino a 20 nodi il verso è giusto, ma il pilota lasca pochissimo (0,02 di scotta per grado oltre i 15°), quindi la differenza è piccola: al traverso circa 3°, di bolina meno di 1. Controllo aggiunto **dopo aver visto i numeri**: lascando davvero di 25° si sbanda meno in 126 prove su 126, da 12 a 25 nodi (di bolina a 14 nodi da 13 a 5°, al traverso a 20 da 16 a 9°). **Da 22 a 30 nodi il criterio non passa** (raffica in 3 s: 3 su 18 di bolina, 8 su 18 al traverso): lì la regola del pilota sbanda più della scotta ferma, a 25 nodi di bolina 48 contro 40°.

**Pilota e rivale, differenze:** le strambate del rivale sono più svelte (1,4 contro 3,0 s a 12 nodi): mani veloci, chiuso (§21 B). A 2 nodi il rivale vira in 13,8 s e il pilota in 7,2: prende prima abbrivio (§15). Da 22 nodi al traverso in raffica il pilota sbanda di più (34 contro 13°): a scotta ferma farebbe 23, quindi una parte viene **dalla regola del pilota**, non dalla barca. Strambata controllata con raffica a gradino, 20 nodi: 22° il pilota, 8° il rivale (con la raffica in 3 s 14 e 8).

**Poco vento (2 e 4 nodi):** nessuna scuffia; tutte le manovre riescono. L'unica fonte è F248 sulla virata.
**Vento forte (22-30), priorità bassa per F248:** di bolina a 25 nodi la barca va più piano che a 22 (6,2 contro 7,2) e in raffica passa i 40°; a 30 il pilota al traverso si rovescia prima di cominciare e in poggiata scuffia 6 volte su 9, il rivale 2.
**Le altre scuffie da 22 nodi, fuori dalle vele aperte** (su 9): virata con raffica, pilota 1 a 22, rivale 3 a 30; raffica di bolina, pilota 3 a 25 e 2 a 30, rivale 1 a 30; raffica al traverso, pilota 2 a 25, a scotta ferma 2 a 22 e 6 a 25; a 30 nodi strambata controllata con raffica 5 (3 con la raffica in 3 s), controllata e poi al traverso 6, poggiata a scotta ferma 9, boma a 15° 9, partenza al traverso 9 (pilota), partenza di bolina 3 (rivale), giri di penalità 6 su 6 (rivale).
**Da sapere:** a scotta ferma, 23 prove di bolina e 11 al traverso passano i 40° e tornano su da sole (quasi tutte da 22 nodi). Nel 470 la spinta che raddrizza cala già oltre i 25° (F4, calcolata): da riguardare insieme alla strambata.

**Quelle strane, in ordine:** (1) la scuffia a vela aperta è istantanea e senza straorza: **prossimo lavoro**; (2) in virata la barca riparte troppo presto; (3) a 2 nodi la virata riesce sempre; (4) boma a 15° tenuto uscendo al traverso: con 20 nodi non succede quasi niente. Nessuna correzione senza il via di Ale.

**Revisione (27 dicembre 2026, agente a contesto pulito, numeri rifatti dal grezzo con uno script suo).** Due errori gravi miei, corretti: nelle raffiche avevo mescolato le fasce di vento e scritto «non passa» anche fino a 20 nodi, dove passa; e avevo spiegato i «no» con una ragione falsa (il pilota ai 15° ci arriva, ma lasca poco). Corretti anche le scuffie col vento forte taciute, F106 e il numero della riga 3. Gli altri numeri sono confermati. Il testo corretto non è stato rivisto una seconda volta. Le tracce passo per passo le ho guardate solo per la raffica al traverso e il boma a 15°, non per ogni riga strana come promesso al §22.

## 24. Proposta: strambata a vela aperta, un colpo del boma meno esagerato (27 dicembre 2026, da approvare; gioco non toccato)

**Fermata 1.** Vale per Deriva e Fiocco, giocatore e rivali: il colpo del boma è uno solo (`colpoBoma`, `js/gioco.js`). Terza stesura, dopo due revisioni (in fondo).

**Il risultato principale, e non è quello cercato:** la straorza spontanea di F248, cioè la barca che orza da sola, arriva al traverso e scuffia, **non sono riuscito a riprodurla** senza spegnere il timone. Il modello qui sotto corregge un'altra cosa: la spinta troppo grande.

**Che cosa succede oggi.** Quando il boma passa, il gioco dà in un istante una spinta di sbandamento. La scuffia arriva 0,2-0,7 s dopo (mediane), a 143-151° dal vento. A 12 nodi quella spinta vale quanto tutta la forza della randa messa di traverso per 3,5 s (Deriva) o 4,5 s (Fiocco; circa 3 contando anche il fiocco): conto nostro. **È troppo grande per venire dalla vela in un istante.** Era già dichiarata ipotesi senza fonte (§3).

**Le fonti.** Nessuna dà nodi, gradi o secondi misurati.

| Fonte | Che cosa dice | Quanto vale qui |
|---|---|---|
| F248, un velista | di solito non subito: botta sull'albero, oppure straorza, barca al traverso, sbandata e scuffia; a lui «credo» da 10 nodi | **l'unica sulla sequenza a vela aperta**; una persona, barca non detta |
| F237 (SailBetter) | si scuffia dopo, girando fino al traverso con la vela ancora **cazzata**; mentre passa il boma si corregge col timone di 5-10° | la vela è cazzata, non aperta; dice che **il timone lì funziona** |
| Wikipedia, «Jibe» (letta da un agente) | una deriva può scuffiare «poco dopo», per esempio orzando troppo di colpo | parte senza citazioni: debole |
| F242, esperto di Laser | col vento forte stramba senza cazzare, in planata, girando col peso | le nostre barche non planano così: appoggio debole |

**Modello E: tre pezzi, solo per 5 s dopo una strambata col boma oltre i 45°.** Contano poco col boma a 50°, tutto col boma a 85 (gradualità scelta da noi). Il timone non si tocca. Si azzerano quando la barca viene raddrizzata.

| Pezzo | Valore | Da dove viene |
|---|---|---|
| 1. Spinta di sbandamento ridotta | un quarto di oggi | taratura nostra |
| 2. **Il boma tocca l'acqua:** a barca sbandata non può aprirsi oltre, e la vela non si scarica più | altezza / lunghezza del boma = 0,25 | geometria; il rapporto è una stima (a boma tutto aperto tocca già a 14° di sbandamento) |
| 3. Chi orza di colpo si inclina in fuori | altezza 0,7 m | meccanica (forza centrifuga); l'altezza è una stima |

La perdita di velocità del colpo (fino al 45%) resta: anche quella è senza fonte.

**Che cosa fa:** se dopo il boma il timoniere **orza forte**, la barca scuffia verso il traverso dopo circa un secondo, invece che subito. Se corregge, di solito si salva. **Se lascia la barra al centro, la barca non orza da sola.**

**Prova su una copia** (`strambata_prova.js`; `strambata_errore.txt`, `strambata_pezzi.txt`; 9 prove per casella: scuffie, secondi dal boma e angolo dal vento, mediane; fra parentesi lo sbandamento dove non si scuffia). «Orza troppo»: il pilota punta **apposta** a 60° dal vento. «Corregge»: punta a 125. «Barra al centro»: la lascia lì per 5 s (`strambata_centro.txt`).

| nodi | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|
| Deriva oggi, orza troppo | 6: 0,7 s, 143° | 9: 0,4 s, 143° | 9: 0,3 s, 145° | 9: 0,2 s, 146° | 9: 0,2 s, 147° |
| Deriva E, orza troppo | 0 (14°) | 0 (36°) | 2: 2,4 s, 69° | 9: 1,3 s, **93°** | 9: 0,9 s, **107°** |
| Deriva E, corregge | 0 (13°) | 0 (21°) | 0 (34°) | 1: 1,4 s, 125° | 6: 1,1 s, 131° |
| Deriva E, barra al centro | 0 (12°) | 0 (18°) | 0 (28°) | 0 (40°) | 3: 1,1 s, **145°** |
| Fiocco oggi, orza troppo | 3: 0,4 s, 140° | 9: 0,4 s, 141° | 9: 0,3 s, 144° | 9: 0,2 s, 145° | 9: 0,2 s, 147° |
| Fiocco E, orza troppo | 0 (13°) | 0 (17°) | 0 (26°) | 0 (40°) | 3: 0,9 s, **109°** |
| Fiocco E, corregge | 0 (12°) | 0 (16°) | 0 (23°) | 0 (32°) | 0 (43°) |
| Fiocco E, barra al centro | 0 (12°) | 0 (17°) | 0 (24°) | 0 (29°) | 0 (39°) |

**Cercata la straorza spontanea:** aggiunta la forza della randa aperta tutta da un lato, che nella realtà fa orzare (braccio 1,2 m, poi il doppio), barra al centro. La Deriva orza un po' da sola (a 18 nodi fino a 90°, col braccio doppio a 16 fino a 85°), ma lì non scuffia; le scuffie, a 20 nodi, restano a 133-139°. Il Fiocco quasi non orza.

Strambata controllata: uguale a oggi a 12, 16, 18 e 20 nodi. **Un pezzo tolto alla volta** (orza troppo): senza il boma in acqua nessuna scuffia; senza la centrifuga ne restano 8, solo Deriva a 20 nodi. Boma a 70° che orza troppo: una scuffia sola, Deriva a 20 nodi (oggi Deriva da 14, misura del revisore, e Fiocco da 16). Boma a 50°: sbandamento uguale nella Deriva, 3-4° in più nel Fiocco.

**Il prezzo, da sapere prima.**
- **Si scuffia da 16-18 nodi (Deriva) e 20 (Fiocco) invece che da 12.** F248 dice «credo da 10»: sui nodi ci si allontana dall'unica voce che abbiamo.
- Con la spinta a 0,4: Deriva da 16 nodi (1,1 s, 110°), Fiocco da 18 (0,8 s, 130°): più vicino sui nodi, sequenza peggiore. Nessuna versione provata dà insieme il traverso e i 12 nodi.
- **Fino a 14 nodi la strambata a vela aperta perde gran parte del pericolo:** a 10 nodi la barca sbanda di 9° invece di 35-39; a 12 di 12-13°, dove oggi scuffia 3 (Fiocco) o 6 (Deriva) volte su 9.
- A 20 nodi la Deriva che corregge scuffia comunque 6 volte su 9, a 131°: lì la straorza non c'è.

**Consiglio: aspettare, e prima fare due domande al velista** (E1-E2 in `DOMANDE-AL-VELISTA.md`): che cosa fa il timone nella straorza, e se si scuffia davvero già a 10-12 nodi. A favore di E c'è un motivo solido, la spinta di oggi è troppo grande. Contro: allontana le scuffie dai nodi dell'unica voce che abbiamo e non dà la straorza. Con la risposta si sceglie fra E, un modello col timone che cede (la prima stesura) e lasciare com'è.

**Criteri per E, scritti ora, se si farà.** I venti pari sono già visti e non provano niente. Conferma su **15, 17, 19 e 21 nodi, mai guardati con nessuna versione del modello**, 9 prove per vento: 36 per barca. Soglie nostre, scelte conoscendo i venti pari.

| # | Passa se | Mi aspetto |
|---|---|---|
| S1 | orza troppo: angolo dal vento alla scuffia, mediana per barca, al più 110° (soglia del §22). Con meno di 8 scuffie su 36 è «non misurato» | Deriva passa; Fiocco al limite o non misurato. Misura in buona parte la rotta data al pilota: non prova la straorza |
| S1b | barra al centro: scuffie, tempi e angoli | solo riportato |
| S2 | scuffia almeno 2 s dopo il boma, mediana (soglia del §22) | **non passa: circa 1 s.** Non abbasso la soglia |
| S3 | chi corregge scuffia al più la metà di chi orza troppo, per barca; stesso minimo di 8 per chi orza troppo | **incerto**: a 21 nodi possono scuffiare quasi tutti |
| S4 | strambata controllata e tutte le manovre senza boma oltre 45°: identiche a oggi, tracce comprese | passa |
| S5 | a ogni vento, boma a 50, 60, 70, 85°: scuffie mai in calo aprendo; a 50° sbandamento al più 5° sopra oggi. Con meno di 8 scuffie in tutto, per barca, la parte sulle scuffie è «non misurata» | passa |
| S6 | rivale con la scotta forzata contro giocatore, rotta 125° tutti e due: scuffie entro 6 su 36 per barca. Con meno di 8 in tutto è «non misurato» | passa nella Deriva |
| S7 | appena raddrizzata il timer è zero, e una raffica con orzata nei 5 s dopo dà la stessa traccia di oggi; giocatore **e rivale** (nella copia oggi si azzera solo per il giocatore: `js/regate.js` da fare) | passa |
| S8 | regate a coppie, semi nuovi, 320 per barca: scuffie in gara al più +8, contatti fra rivali al più +10%, arrivati al più −3; con meno di 30 colpi del boma per barca è «non misurato» | quasi a vuoto: i rivali strambano già a vela cazzata |
| S9 | lezione «Strambata violenta» completata 9 volte su 9 col vento della lezione; il testo si rilegge, perché la barca si inclinerà meno | da vedere |

**Regola finale, scritta prima.** E entra se nella Deriva passano S1 e S3, se nel Fiocco S1 e S3 passano o sono «non misurati», e se passano S4, S7 e S9; S5, S6 e S8 devono passare o essere «non misurati». **Se nel Fiocco S1 e S3 sono tutti e due «non misurati», sul Fiocco non c'è nessuna prova: entra solo nella Deriva.** **S2 non blocca:** so già che non passa e resterebbe scritta fra le semplificazioni. Se un altro criterio non passa, E non entra e te lo riporto.

**Rischi.** Tre numeri nuovi senza una misura dietro. Quanto spesso una persona orzi così forte dopo il boma non lo so. I danni all'albero restano fuori.

**Che cosa serve da Ale.** Portare le due domande al velista. Oppure, se preferisci non aspettare, il via a E. Senza il via non si tocca il gioco.

**Prima stesura, bocciata (27 dicembre 2026, revisore a contesto pulito).** Il modello C aveva cinque pezzi e dava la straorza anche a chi correggeva, ma **solo perché spegneva del tutto il timone per 2,5 s**, freno della pala compreso, e io avevo scritto «tiene poco». SailBetter dice il contrario. Inoltre un pezzo non serviva a niente, gli effetti partivano interi appena sopra i 45° di boma e restavano dopo la raddrizzata, e avevo contato F237 come seconda fonte della sequenza. Rifatto sui venti pari: se la pala continua a frenare la rotazione, la barca non arriva più al traverso; con la leva la Deriva a 18 nodi ci passa ancora, senza scuffiare (`strambata_prova.txt`; il modello C è la riga «B senza freno, con la leva»). Da lì il modello E.

**Seconda stesura, corretta (stesso revisore).** Cifre e script giusti, frase centrale falsa: avevo scritto «chi lascia orzare la barca arriva al traverso e scuffia», ma il mio pilota orzava apposta. Con la barra al centro non succede. Corretti anche S5-S9 e la regola finale, che faceva entrare E nel Fiocco senza prove. Questa terza stesura non è stata riletta.

**Le risposte del velista (F249, 27 dicembre 2026): il consiglio qui sopra è superato.**
- **Con 10-12 nodi non ci si rovescia** (420, cabinati, catamarani). Il prezzo più grosso di E, cioè niente scuffie a 12 nodi, diventa un punto a favore. F248 diceva «credo da 10»: le due risposte non vanno d'accordo, e la seconda è la più precisa.
- **Nella straorza il timone non risponde.** È quello che faceva la prima stesura, bocciata perché nessuna fonte lo diceva e SailBetter (F237) diceva il contrario. Il contrasto può essere solo apparente: SailBetter parla del momento in cui passa il boma, a vela cazzata; F249 della straorza già partita, a vela aperta. Questa lettura è nostra.
- **Sotto i 5 s, quasi istantaneo:** S2 (almeno 2 s) non ha più appoggio. Il risultato di E, circa 1 s, sta dentro quello che dice. La soglia cambia dopo aver visto i numeri, e lo dichiaro: la cambia una fonte, non il risultato.

**Che cosa danno le prove già fatte** (`strambata_prova.txt`, pilota che corregge verso 125°, spinta a un quarto e timone che non risponde, senza leva della randa / con la leva):

| nodi | 12 | 16 | 18 | 20 |
|---|---|---|---|---|
| Deriva | 0 / 0 su 9 | 0 / 0 | 5 a 105° / 7 a 88° | 9 a 111° / 9 a 105° |
| Fiocco | 0 / 0 su 9 | 0 / 0 | 0 / 0 | 1 a 103° / 3 a 100° |

Scuffie 0,8-1,4 s dopo il boma. È la sequenza descritta da F249, anche se il timoniere corregge. **Ma la straorza esce perché spegniamo il timone: resta un'ipotesi con una fonte sola, non una prova.**

**Provato poi il timone che cede: vedi §24 bis. Non basta, si torna al modello E.**

### 24 bis. Il timone che cede (modello F): provato su una copia e non proposto (27 dicembre 2026; gioco non toccato)

F è il modello E con due pezzi in più, nei 5 s dopo la strambata a vela aperta: il timone perde presa quando la barca è sbandata (da niente a 15° a tutto a 30°), e la randa tutta fuori fa orzare (braccio 1,2 m). Che il timone non risponda e che la randa porti all'orza lo dice F249; **che dipenda dallo sbandamento, i gradi, i secondi e il braccio sono ipotesi nostre.**

**Errori miei nella prima versione di questo paragrafo, trovati dal revisore.** Avevo scritto «c'è la sequenza di F249», ed era falso. E non avevo scritto che, quando il timone cede, nel modello sparisce anche il freno della pala alla rotazione: lo stesso difetto della prima stesura bocciata.

**Conti rifatti** (`strambata_prova.js 16,18,20 pala`, `strambata_pala.txt`; 9 prove, il pilota corregge verso 125°; scuffie con angolo dal vento mediano; fra parentesi quante prove arrivano al traverso e, di queste, quante scuffiano):

| nodi | 16 | 18 | 20 |
|---|---|---|---|
| Deriva E | 0 (0, 0) | 1 a 125° (2, 0) | 6 a 131° (3, 0) |
| Deriva F, la pala non frena più | 0 (9, 0) | 4 a 106° (6, **1**) | 9 a 112° (0, 0) |
| Deriva F, la pala frena | 0 (2, 0) | 0 (9, 0) | 6 a 135° (3, 0) |
| Fiocco E | 0 (0, 0) | 0 (0, 0) | 0 (0, 0) |
| Fiocco F, la pala non frena più | 0 (1, 0) | 0 (7, 0) | 1 a 104° (8, 0) |
| Fiocco F, la pala frena | 0 (0, 0) | 0 (0, 0) | 0 (0, 0) |

- **La barca può orzare da sola, ma non scuffia al traverso:** in F 1 scuffia su 14 arriva dopo il traverso. Chi ci arriva di solito si salva e continua a orzare. F249 dice il contrario: è al traverso che la vela prende di più.
- Le scuffie vicino al traverso dipendono dal togliere il freno della pala, e «duro e non risponde» non dice questo.
- Quanto orza il Fiocco a 18 nodi dipende molto dai gradi scelti: fino a 121°, 65° o 50° dal vento (`strambata_cede.txt`).
- A 12 e 14 nodi nessuna scuffia per nessuna versione.

**Consiglio: il modello E, senza la straorza.** Corregge le due cose che ora hanno un appoggio: la spinta troppo grande (conto nostro) e le scuffie a 12 nodi (F249: con 10-12 non ci si rovescia). Aggiunge meno ipotesi. **Resta sbagliato, e andrebbe scritto fra le semplificazioni:** il timone risponde sempre, la straorza spontanea non c'è, e quando la Deriva scuffia a 20 nodi lo fa a 131° e non al traverso.

**Criteri:** quelli di E nel §24, con la stessa regola finale e i venti 15, 17, 19 e 21 ancora mai guardati. Due note: S2 (almeno 2 s) non ha più appoggio ma già non bloccava, resta solo riportato; S3 (chi corregge si salva di più) non va d'accordo con F249, che dice che la straorza non si controlla: resta com'è, perché in E la straorza non c'è. S9 misura poco: la lezione conta le strambate violente, non quanto sbanda la barca; quello che serve è rileggerne il testo.

**Via di Ale il 27 dicembre 2026.**

### 24 ter. Esito: modello E nel gioco, solo nella Deriva (1.4.86)

Conferma in `strambata_conferma.txt` (venti 15, 17, 19, 21, aperti una volta sola; prima controllato sui venti pari che il gioco desse i numeri della copia) e `strambata_uguali.txt`.

| # | Deriva | Fiocco |
|---|---|---|
| S1 | passa, 101,6° (27 scuffie) | non misurato: 7 scuffie, minimo 8 (104°) |
| S1b, riportato | barra al centro: 7 su 36, a 143° | 0 su 36 |
| S2 | **non passa**, 1,1 s | non misurato |
| S3 | **passa per un soffio:** 13 contro 27 | non misurato: 2 contro 7 |
| S4 | passa, 768 tracce identiche (2 prove su 9, 6 venti) | passa |
| S5 | passa | scuffie non misurate; a 50° passa |
| S6 | passa, 13 contro 15 | non misurato |
| S7 | passa, 6 su 6, anche contro la 1.4.85 | non serve |
| S8 | **non misurato:** 0 strambate a vela aperta in 320 regate, tutto identico (giri 52090282390 e 52090285586, semi 223301-340) | non lanciato |
| S9 | lezione completata 100 su 100; testo riletto e cambiato | uguale |

**Regola finale applicata:** nel Fiocco S1 e S3 sono tutti e due non misurati, quindi E entra solo nella Deriva. Manca una scuffia sola al minimo: la regola resta quella. Il Fiocco continua a scuffiare da 12 nodi, contro F249, che nomina proprio il 420.

**Errori miei trovati dal revisore:** la prova di S7 poggiava invece di orzare (rifatta); non avevo aggiornato `collaudo_strambata.py`.

### 24 quater. Prova nuova per il Fiocco: criteri scritti prima dei numeri (27 dicembre 2026, via di Ale)

Stesso modello E, stessi numeri della Deriva (spinta un quarto, 5 s, 0,25, 0,7 m), su una copia del gioco. Nessun ritocco per il Fiocco.

**Perché si può rifare:** la prima conferma non è andata male, aveva pochi casi (7 scuffie, minimo 8). **Che cosa so già:** coi venti da 12 a 21 nodi, chi orza scuffia 3 volte su 9 a 20 e 7 su 9 a 21, a 104-109° dal vento; chi corregge 2 su 9 a 21. Quindi non è una prova alla cieca: sono nuovi i venti e i timonieri.

**Prove:** 19,5, 20,5, 21,5 e 22,5 nodi, **mai guardati**; 18 timonieri nuovi (prontezza, momento e forza del colpo diversi dai 9 di prima): 72 prove per riga.

| # | Passa se | Mi aspetto |
|---|---|---|
| Q1 | a 10, 11, 12 e 13 nodi nessuna scuffia, chi orza e chi corregge (F249: 420, 10-12 nodi); la 1.4.86 nelle stesse prove deve scuffiare almeno 8 volte, se no la prova non vede | passa |
| Q2 | chi orza: angolo dal vento alla scuffia, mediana, al più 110° (soglia di S1); minimo 16 scuffie, il doppio di prima perché le prove sono il doppio | al limite |
| Q3 | chi corregge scuffia al più la metà di chi orza (S3); stesso minimo | incerto: a 22,5 nodi possono scuffiare quasi tutti |
| Q4 | S4, tutte le altre manovre identiche; S7, raddrizzata | passa |
| Q5 | S5 (più il boma è aperto, più si scuffia; a 50° al più 5° sopra oggi) e S6 (rivale e giocatore entro 12 su 72): passano o «non misurati» sotto 16 scuffie | S6 incerto |
| Q6 | 320 regate a coppie, semi 223341-380, soglie di S8 | identiche, «non misurato» |

**Regola finale:** E entra nel Fiocco se passano Q1, Q2, Q3 e Q4, e se Q5 e Q6 passano o sono «non misurati». Se Q2 o Q3 non passano **o restano «non misurati»**, non entra e **non faccio una terza prova**. Il tempo fra boma e scuffia si riporta (S2 non ha più appoggio).

**Esito (`fiocco_conferma.txt`, `fiocco_uguali.txt`): E entra nel Fiocco, 1.4.87.**

| # | Esito |
|---|---|
| Q1 | passa: 0 scuffie su 144, la 1.4.86 ne dà 36 |
| Q2 | **passa sul filo:** 107,5°, 45 scuffie |
| Q3 | passa: 12 contro 45 |
| Q4 | passa: 768 tracce identiche, raddrizzata 12 su 12 |
| Q5 | S5: scuffie non misurate, a 50° passa; S6 passa, 12 contro 6 |
| Q6 | **non misurato:** 6 strambate col boma appena oltre 45° in 320 regate; scuffie in gara 6 e 6, contatti fra rivali 230 e 230, arrivati 1600 e 1600 (giri 52098674011 e 52098677139) |

**Limite della prova, visto dopo:** prontezza e momento del timoniere cambiano l'angolo di 1-2°, conta solo la forza del colpo. I «18 timonieri» sono 2 casi per vento, e le 45 scuffie 5 casi: anche il minimo di 16 garantiva poco. Con 12 forze (`fiocco_forze.txt`, controllo aggiunto dopo) la mediana è 109,7° e Q3 fa 8 contro 31; il revisore ha 110,7° con 6 forze (non passerebbe) e 109,0° con 16. Da 22 nodi l'angolo supera 110°, da 23 Q3 non vale più. Lo stesso limite vale per la conferma della Deriva, che con 12 forze dà 101,7° e 16 contro 36.

## 25. La farfalla nella mappa (oss. 208): attese scritte prima dei numeri (27 dicembre 2026, via di Ale; solo strumento, gioco non toccato)

Barca 1.4.87, solo Fiocco. **Righe nuove**, tutte a 170° dal vento vero: mettere la farfalla, toglierla (solo il pilota: il rivale la tiene sempre pronta), strambata a farfalla da 170 a −170° (tutti e due). 170 e non 160: nel gioco la farfalla parte oltre 150° di vento **apparente**, e a 160 dal vento vero, con una barca a circa metà della velocità del vento, l'apparente dovrebbe stare verso i 140 (conto a mano). Venti gradi in tutto sono anche la strambata di F250. **Pilota:** farfalla sempre pronta, come `fioccoRivale` nel gioco. **Voto:** se la farfalla non è come la riga la vuole, prima e alla fine, la casella è «non riesce», così una farfalla mai partita non passa per buona.

**Già noto prima di scrivere, quindi non è una conferma:** a 160° apparenti la farfalla dà +13% di spinta e +5% di velocità, deciso quasi tutto dalla nostra ipotesi sull'ombra (`PROPOSTA-FIOCCO-NEL-GIOCO.md`, G5); l'angolo migliore in poppa è 165-175° a farfalla (F2); farfalla −9/−12% contro F214 (219). Nel codice la farfalla scatta in un istante, senza tempo per montarla. Nessun numero delle righe nuove visto.

Fasce: poco 2-4, uso 6-20, forte 22-30 nodi; i criteri valgono per 6-20, il resto si riporta. 9 prove per casella. Ogni riga in poppa si fa due volte, **le stesse prove con la farfalla e senza** (`sperimentale/voce-222/farfalla.js`): i numeri del §23 sono della 1.4.85 e non servono da confronto.

| # | Che cosa | Che cosa ci si aspetta | Passa se | Fonte |
|---|---|---|---|---|
| W1 | Mettere la farfalla a 170° | la barca accelera | velocità finale più alta di prima in 8 venti su 8 | F91 («salta su»), F251 (verso, modellino) |
| W2 | | di quanto | fra +2 e +16% da 6 a 14 nodi (radice del rapporto di spinta 1,05-1,35) | F214 e ORC: **la barca è costruita lì, non può diventare «giusto»** |
| W3 | | quanto ci mette | solo riportato: chi la mette fa quattro gesti e per un momento poggia; nessuna fonte dà secondi | F91 |
| W4 | Toglierla | torna alla velocità di chi non l'aveva | entro il 2% della velocità senza, 8 su 8 | controllo interno |
| W5 | Tenerla | non fa sbandare di più | sbandamento massimo al più 1° sopra la barca senza farfalla, 8 su 8 | F91 («stabilità» col tangone), senza numeri |
| W6 | Strambata a farfalla | si fa anche col vento forte | nessuna scuffia e nessuna non riuscita da 6 a 20 nodi, pilota e rivale | F250: 420, FJ e Snipe a farfalla anche col vento forte; nodi della strambata non detti |
| W7 | | il fiocco: o si sposta prima della randa e resta pieno (F91), o la farfalla si rimette dopo, con la barca di nuovo piatta (F250, barche piccole) | fra il boma che passa e il fiocco dal lato nuovo passano almeno 0,5 s, prima o dopo (soglia nostra) | F91, F250: due modi diversi |
| W8 | | quanta velocità si perde | solo riportato, contro la stessa strambata senza farfalla | nessuna |
| R1 | Strambata controllata, da 160° (righe 3, 4, 13) | la farfalla entra solo mentre passa la poppa: quasi niente cambia | nessuna scuffia da 6 a 20 nodi; sbandamento entro 2° dalla stessa prova senza farfalla, 8 su 8 | verso: nessuna; §23 |
| R2 | A vela aperta e le sue varianti (5-10, 12) | comanda il colpo della randa: il fiocco conta poco | scuffie entro 3 su 63 (8-20 nodi) dalla stessa riga senza farfalla | nessuna |
| R3 | | la barca arriva verso il traverso, poi la scuffia | mediana al più 110° (come S1); con meno di 10 scuffie «non misurato» | F248, F249 |
| R4 | | con 10-12 nodi non ci si rovescia | 0 scuffie a 10 e 12 nodi | F249 |
| R5 | Boma a 50, 60, 70° | meno è aperta, meno scuffie | 50 ≤ 60 ≤ 70 ≤ aperta, 7 su 7 | F240, video non visto |
| R6 | Aperta, lenta e veloce | lenta non meno scuffie, veloce non di più | sulle somme 8-20 nodi; sotto 10 scuffie «non misurato» | F237, F242 |
| R7 | Scotta forzata (11) | rivale come il pilota | entro 9 scuffie su 63 | controllo interno |
| R8 | Partenza da fermo in poppa (25) | con la farfalla finisce più veloce | 8 su 8 | F91, come W1 |
| P1 | Pilota alla pari | stessa farfalla e stessa velocità del rivale | partenza in poppa: velocità finale entro il 3%, farfalla alla fine uguale, 8 su 8 | controllo interno |
| P2 | Il resto non cambia | la farfalla non c'entra | righe di bolina, al traverso, raffica al lasco e **tutta la Deriva**: identiche alla mappa di prima | controllo interno |
| D1 | Disegno | farfalla dal lato opposto al boma, se no dallo stesso; pancia in avanti; uguale dai due lati | ogni fotogramma delle righe in poppa, e fotografie guardate | F91, oss. 206 e 208 |

**Mi aspetto che non passi:** W7 (nel gioco il fiocco cambia lato insieme al boma). **Incerti:** W2 a 6 nodi, R3.
**Nessuna correzione al gioco**, qualunque cosa esca.

### 25 bis. Esito (27 dicembre 2026, barca 1.4.87, gioco non toccato)

`farfalla.txt` (4420 prove), `farfalla_uguali.txt`, mappa rifatta (1092 caselle). **Le 9 prove di una casella a rotta ferma danno quasi sempre lo stesso numero:** nelle righe nuove 72 prove sono in pratica 8 casi, uno per vento.

| # | Esito |
|---|---|
| W1 | passa, 8 venti su 8 |
| W2 | passa: da +4,0% (12 nodi) a +6,6% (20) |
| W3 | la farfalla si mette in un istante: nel gioco non c'è il tempo della manovra |
| W4, W5 | passano: tolta, entro lo 0,4%; nessuno sbandamento in più |
| W6 | passa: 0 scuffie e 0 non riuscite su 72, pilota e rivale (anche a 22-30 nodi) |
| W7 | **non passa, come atteso: fiocco e boma cambiano lato nello stesso istante.** Le fonti dicono prima il fiocco (F91) o fiocco rimesso dopo (F250) |
| W8 | velocità minima 88-90% di quella prima, con e senza farfalla (87-89): strambare a farfalla non costa niente in più |
| R1 | strambata controllata e «poi al traverso» passano. **Con raffica non passa a 20 nodi:** con la farfalla sbanda 19,4° invece di 21,8 (di meno, non di più). Nessuna scuffia |
| R2, R5, R6, R7 | **non misurati:** dalla 1.4.87 a vela aperta fino a 20 nodi non si scuffia quasi più (al più 3 su 63 per riga). Lo sbandamento con e senza farfalla differisce di 3° al massimo, e cresce con l'apertura del boma (a 20 nodi 14, 18, 23, 41°) |
| R3 | non misurato: 0 scuffie da 8 a 20 nodi |
| R4 | passa: 0 scuffie a 10 e 12 nodi (F249) |
| R8 | passa: partenza in poppa più veloce, 8 su 8 (a 12 nodi 5,05 contro 4,87) |
| P1 | passa: pilota e rivale uguali allo 0,0%; senza farfalla il pilota era del 3,5-6,2% più lento |
| P2 | passa: 897 caselle identiche, tutta la Deriva compresa; cambiano solo le righe in poppa del pilota |
| D1 | 0 fotogrammi sbagliati su 417 mila, **ma vale poco: il lato è calcolato con la stessa regola che si controlla.** Vale di più l'immagine, guardata sui due bordi: fiocco opposto al boma, pancia in avanti |

**Che cosa ho sbagliato.** (1) Mi aspettavo che partendo da 160° la farfalla non ci fosse: nella mappa da 12 a 25 nodi c'è già. La mia prima spiegazione («col vento più forte la barca va meno, in proporzione») era **falsa**, l'ha trovato il revisore: **dipende da come la prova lancia la barca.** Parte a 1,5 m/s, cioè lenta: il vento apparente supera i 150° e la farfalla si apre; poi resta, perché si chiude solo sotto i 145. Lanciata alla velocità giusta (`farfalla_lancio.txt`, 3 prove per casella) prima della manovra non c'è mai. (2) Il lettore dava «passa» a R5 e R7, e in quasi tutte le R2, con zero scuffie: corretto in «non misurato» dopo aver visto i numeri, cioè più severo del §25.

**Quanto conta il lancio.** Nelle righe da 160°, da 12 a 25 nodi, la velocità «prima» della mappa è più alta fino a 0,9 nodi. Lo sbandamento cambia di 3° al massimo; le scuffie del pilota sono uguali, quelle del rivale con la scotta forzata a 22 nodi passano da 0 a 2 su 3. Fino a 20 nodi nessuna scuffia, nei due modi. Le righe nuove, a 170°, non ne dipendono: chi mette la farfalla parte senza, chi la tiene ce l'ha comunque. La mappa resta lanciata come prima, per non cambiare tutte le righe: **è un limite dichiarato**.

**Da sapere.** A 160° con lo stesso vento la barca ha due velocità possibili, con e senza farfalla (a 20 nodi 8,1 e 7,5), secondo com'è arrivata lì: è la regola 145-150 del gioco (1.4.56). Per questo da 20 a 25 nodi il pilota, che strambando va oltre la rotta e la perde, nella mappa finisce più piano del rivale; col lancio giusto succede solo a 22 e 25.
**Il pilota è alla pari sulla farfalla, non in tutto.** Con la scotta oltre 0,9 il rivale molla anche il fiocco, il pilota no: nel gioco il fiocco automatico del giocatore fa così (`js/gioco.js`), quindi resta. Pesa soprattutto su «subito al traverso»: con la regola del rivale finirebbe a 3,2 nodi invece di 5,8 (14 di vento; misura del revisore).
**Da 22 nodi:** a vela aperta il pilota scuffia 3, 8 e 9 volte su 9 (22, 25, 30 nodi), senza farfalla 4, 9 e 9.

**Verdetti:** mettere la farfalla **dubbio**. Il verso concorda con F91 e F251 solo col vento medio, e quanto si guadagna viene dalla nostra ipotesi sull'ombra. **Agli estremi le fonti dicono altro:** col vento forte tenere il fiocco sottovento è «altrettanto veloce» (F91), e qui la farfalla dà +6,6% a 20 nodi e circa +9-10% a 22-25; con poco vento è spesso troppo lenta (F250), e qui dà +6,5% a 6 nodi. Toglierla **senza fonte**. Strambata a farfalla **dubbio** e non «sbagliato», anche se W7 non passa: le due fonti descrivono due modi diversi, i 0,5 s sono nostri e i casi veri sono 8, meno dei 10 del §1. Le righe vecchie in poppa restano come al §23, tranne quelle a vela aperta, dove fino a 20 nodi la scuffia immediata non c'è più (1.4.87).
**Difetto possibile del gioco, da decidere:** la farfalla non costa tempo né a metterla né a strambarla, per te e per i rivali. Nessuna fonte dà i secondi: domanda per il velista.

**Revisione (27 dicembre 2026, agente a contesto pulito, numeri rifatti dal grezzo con uno script suo).** Un errore grave, il lancio, corretto e ricontrollato da me; tre medi (avvertenze delle fonti taciute, regola del fiocco del pilota, verdetto della strambata non motivato), scritti qui sopra; piccoli corretti nella pagina e nel confronto. Tutti i numeri rifatti tornano. Provato che la casella diventa «non riesce» se la farfalla non parte: 3 su 3. Il testo corretto non è stato rivisto una seconda volta. Se la mappa mostrerà il fiocco a collo, la sua pancia andrà girata (oggi non capita).

## 26. Virata con 2-3 nodi, forse troppo facile: attese scritte prima dei numeri (27 dicembre 2026, via di Ale; gioco non toccato)

**Già visto:** §15 (il giocatore vira in 5,5-8,8 s, 12 su 12), §22 (9 su 9 a 2 nodi). Con una barca vecchia (prima della 1.3.59) la Deriva perdeva 2,2-2,7 m con 3,2 nodi contro 0,67 di F109 (voce 73): quindi mi aspetto che P1 passi.

**Causa possibile, dal codice:** sotto 0,5 m/s la prua gira in proporzione alla velocità (`turnLen`); vale però solo per chi entra lento, perché a 2-3 nodi la barca entra a 0,8-1,1 m/s. Soprattutto, la mappa fa partire ogni virata a velocità piena, con vento costante e senza onde. «Riesce sempre» può quindi venire dalla prova e non dalla barca.

**Le due fonti non dicono la stessa cosa.** F248 (un velista): «critica, può non riuscire», 3-5 s indicativi. F109 (Laser misurato in acqua con 3,2 nodi): le virate riescono e quella piatta costa solo 0,67 m. La misura pesa di più del parere, ma sono virate di prova fatte bene.

| # | Che cosa | Passa (non è troppo facile) se | Fonte |
|---|---|---|---|
| P1 | Metri persi, 3,2 nodi, Deriva, da 15 s prima a 15 s dopo il vento in prua, contro andare dritti | almeno 0,2 m (0,67 meno mezzo metro nostro) | F109 |
| P2 | Da 40 a 40° con 2 e 3 nodi, barra della tastiera, due barche | non meno di 3 s | F248 |
| P3 | Dipende da come la si fa: entrata al 100, 75, 50, 25% della velocità, barra a fondo (35°) o dolce (15°), 2 e 3 nodi, due barche; una prova per caso (niente è casuale) | in ognuna delle quattro coppie vento-barca: a velocità piena e barra a fondo riesce, almeno 1 delle altre 7 no | F248 («può»); la griglia è nostra |

**Riesce** = la prua passa il vento entro 20 s senza andare all'indietro. **Regola finale:** se passano tutti e tre il gioco non si tocca. Se P1 o P2 non passano, si propone una correzione. Se non passa solo P3, la virata lenta è troppo facile e si propone una correzione per quella.

**Revisione prima dei numeri (agente a contesto pulito).** Corretti: il banco `virata_lenta.js` sbagliava il conto dei metri; P3 era ambiguo. Le virate si provano con la barra data a mano, non col pilota della mappa, che quasi fermo poggia da solo. **P1 e P2 sono controlli a un lato solo, non prove nuove**, e il revisore, provando il banco, ha già visto i numeri: P1-P3 non sono più alla cieca. P3 è facile da passare: basta un «no» quasi da fermi.

## 27. Virata del Fiocco e 470: la causa, e criteri scritti prima di provare la correzione (27 dicembre 2026, via di Ale)

### Errori nostri trovati cercando la causa

1. **«8-12 s» è una lettura troppo stretta di F4.** Le curve di velocità lette ora punto per punto (`leggi_f4.py`) danno, dall'inizio della virata al 90%: 10,5 / 12,6 / 9,5 s (fig. 5) e 7,0 / 8,7 / 9,2 (fig. 6). Dal minimo al 90%: 7,1 / 8,7 / 3,3 e 3,6 / 3,3 / 3,1. Lo stesso equipaggio su un bordo riparte due volte più in fretta che sull'altro, e l'autore avverte che prima e dopo la virata le condizioni cambiano.
2. **Il nostro banco poggiava troppo.** Con la barra «rossa» e «verde» tornava al centro piano come era andata, e la barca finiva a 60-76° dal vento, dove corre: il 90% arrivava finto. Nel 470 la barra torna in circa 1 s. Aggiunto `barraTorna` (50°/s, letto dalla fig. 5). I numeri 1a-1c del §23 e la tabella «barra» del §14 per rosso e verde valgono poco.
3. L'inizio della virata non è lo stesso nei due casi: si conta **dal vento in prua**.

### Confronto rifatto (`virata_curve.js`, 12,2 e 13,2 nodi)

| Dal vento in prua | 470, sei virate | Gioco: rosso, blu, verde |
|---|---|---|
| Velocità minima | 34-56% (45, 45, 56, 34, 43, 44) | 54, 57-59, 49-51% |
| **Quando arriva il minimo** | **1,3-2,5 s** | **0,6, 0,4, 0,7-0,8 s** |
| 90% | 4,9-10,2 s (mediana 5,7) | 5,0-5,2, 4,6-4,8, 5,8-5,9 s |
| Secondi persi in tutto (velocità che manca, fino a 12 s dopo) | 1,3-3,1 (media 2,1) | 2,0, 1,6-1,7, 2,5 |

**Quindi «riparte troppo presto» è vero solo a metà.** La strada persa è nella fascia vera e dal minimo la barca non accelera più in fretta del 470. Nel 470 il minimo arriva più tardi rispetto al vento in prua (rettifica nella revisione, sotto).

**Causa possibile nel codice:** appena il vento apparente supera i 12-19° dall'altra parte, randa e fiocco riprendono a portare (`luffA0`, `a1`, `fioccoNormale`), e il fiocco automatico è già cazzato sul lato nuovo nello stesso istante. In barca il prodiere molla una scotta, cambia lato e cazza l'altra.

### Modello più semplice

Dopo il passaggio del vento in prua la forza della vela risale da zero a piena in **T** secondi, in modo lineare; intanto la vela sbatte (la resistenza che c'è già). **Una sola costante, ipotesi nostra: nessuna fonte dà i secondi.** Due varianti: **J** solo il fiocco (quello che si passa a mano), **V** anche la randa. Non vale col fiocco a collo, né in strambata.

**Scelta:** T fra 1, 1,5, 2 e 2,5 s. Si prende la prima che passa R1-R4 a 12,2 e 13,2 nodi, prima J e poi V, T dal più piccolo. **Conferma** a 11,8, 12,7 e 13,6 nodi, mai guardati, una volta sola.

| # | Passa se | Oggi |
|---|---|---|
| R1 | minimo fra 1,3 e 2,5 s dopo il vento in prua, ognuna delle tre barre a ogni vento | no, mai |
| R2 | velocità minima 34-56%, ognuna | no con la blu (57-59) |
| R3 | 90% fra 4,9 e 10,2 s dopo il vento in prua, ognuna | no con la blu (4,6-4,8) |
| R4 | secondi persi 1,3-3,1 ognuna, media delle tre barre 1,7-2,5 | sì (media 2,1) |
| R5 | metri persi (F106, §22 1d): da 10 a 20 nodi dentro le stesse fasce; a 6 nodi, già fuori, al più 0,2 lunghezze in più | sì da 10 a 14, a 16-20 sul margine |
| R6 | scuffie nelle griglie S1-S5 non più di oggi (24); G3 20 su 20; H8-H10, K2-K4 passano; virate a 2-4 nodi riuscite quante oggi | — |
| R7 | mappa: nessun voto peggiore fino a 20 nodi; Deriva identica | — |
| R8 | regate Fiocco a coppie, 6-10-14-18 nodi, normali e coi giri, semi nuovi 223401-440: soglie di E9 (§21); in più, sui semi 222901-940, contatti fra rivali al più 212 (§21) | — |

**Regola finale:** entra solo se passano tutti. R8 si lancia solo se passano R1-R7. Aggiunta di semi una volta, come E9. **R4 passa già oggi:** è un vincolo a non rovinare, e il rischio vero è proprio lì, perché ogni ritardo aggiunge strada persa.
**Limite:** sei virate, una barca, un equipaggio; il vento in prua letto a occhio (±0,3 s); R1 a 1,3 s dipende da una virata sola.

### Revisione, prima di provare la correzione (27 dicembre 2026, agente a contesto pulito): criteri cambiati

**La causa scritta sopra non è dimostrata, e R1 com'era non va usato.**
- **Ritardo del GPS.** F4, nella parte sull'alta velocità (fig. 36), dice che la velocità misurata arriva in ritardo per l'uscita del GPS e risponde 2-3 s dopo anche per l'inerzia della barca. Per le fig. 5-6 non lo dice, ma lo strumento è probabilmente lo stesso (**non verificato**). Infatti la curva del 470 è in ritardo di circa 0,7 s sul gioco **già prima** del vento in prua, uguale con le tre barre: un ritardo delle vele, che comincia dopo, non può spiegarlo. Spostando il gioco di 1 s il minimo cade nella fascia senza toccare la barca.
- **Confronto che non dipende dal ritardo:** secondi da quando la velocità scende sotto l'80% fino al minimo. 470: 1,5 / 1,25 / 2,5 / 1,0 / 2,35 / 2,15. Gioco: rosso 1,25, verde 1,75-1,8 (dentro), **blu 0,85 (fuori di poco)**.
- **Resta una differenza che un ritardo non spiega:** con la barra veloce (blu) la velocità scende solo al 57-59%, nel 470 al 45 e 34%. Il 34 è una punta di pochi decimi: senza, 44. È il difetto già noto dalla voce 200.
- Nel momento del minimo le vele danno meno della metà del cambio di forza: il resto è pala, deriva e scafo che smettono di frenare.
- **Quanto si poggia dopo conta moltissimo:** uscendo a 59-72° il 90% arriva in 2,3-2,8 s. La prua d'uscita del banco resta 45°.

**La correzione si prova lo stesso su una copia** (via di Ale), con questi criteri al posto di R1-R3, scritti prima di provarla:

| # | Passa se | Oggi |
|---|---|---|
| R1' | dall'80% in discesa al minimo 1,0-2,5 s, ognuna delle tre barre | rosso e verde sì, blu no |
| R2' | velocità minima 34-56%, ognuna | blu no |
| R3' | 90% fra 4,9 e 10,2 s dal vento in prua, ognuna, **con ritardo aggiunto di 0, 0,5 e 1 s**. Se l'esito cambia col ritardo: «non deciso» | blu: no con 0, sì con 0,5 e 1: non deciso |

R4-R8 restano, con queste precisazioni: a 2-4 nodi (R6) contano anche le entrate al 75 e 50% di velocità e i secondi, al più +10%; la conferma a 11,8, 12,7 e 13,6 nodi è solo un **controllo di continuità**, non una prova indipendente; in R8 il limite di 212 lascia 4 contatti di margine e può bocciare per caso quasi una volta su due. **Regola finale:** «non deciso» vale «non passa»: il gioco non si tocca.

## 28. Esito delle due virate (27 dicembre 2026, barca 1.4.87, gioco non toccato)

### Virata con 2-3 nodi (`virata_lenta.txt`): nessuna prova che sia troppo facile, si chiude

| # | Esito |
|---|---|
| P1 | passa: la Deriva perde 1,72 m con 3,2 nodi (barra dolce 3,39), il Laser misurato 0,67. A 3,2 nodi il gioco costa **più** del vero; nello stesso file, a 11 nodi, costa meno della metà (1,91 m contro 4,39): differenza già nota dalla voce 73 |
| P2 | passa: 8,8 e 6,5 s (Deriva, 2 e 3 nodi), 8,6 e 6,2 (Fiocco); il velista diceva 3-5 |
| P3 | passa: con 2 nodi e barra dolce si vira solo a velocità piena; al 25% di velocità non si riesce, tranne il Fiocco a 3 nodi con la barra a fondo |

**Causa del «riesce sempre»:** la mappa parte ogni volta a velocità piena, con barra a fondo e vento costante. Con la barra a fondo si vira sempre, da metà velocità in su (12 su 12). P1 e P2 erano già visti (§26). Onde (non ci sono nel gioco) e buchi di vento a 2-3 nodi **non sono provati**: il caso del velista può essere quello. La riga 1e del §23 va letta così: chiedeva un fallimento a una prova fatta bene.

### Virata del Fiocco e 470 (`vele_tardi.txt`): nessuna variante passa, il gioco resta com'è

Otto varianti (J e V, T 1, 1,5, 2 e 2,5 s), 12,2 e 13,2 nodi, tre barre.

| | Oggi | J (fiocco), 2,5 s | V (fiocco e randa), 2 s | V, 2,5 s | Soglia |
|---|---|---|---|---|---|
| R1' blu: dall'80% al minimo | 0,85 s | 0,90 | 1,20 | 1,35 | 1,0-2,5 |
| R2' blu: velocità minima | 58% | 57-58 | 57-58 | **56,4 e 57,0** | 34-56 |
| R3' blu: 90% dal vento | 4,6-4,9 s | 4,8-4,9 | 4,9-5,1 | 5,2-5,4 | 4,9-10,2 |
| R4 persi, media delle tre | 2,05 s | 2,10 | 2,11 | 2,20 | 1,7-2,5 |

- **R2' non passa mai a tutti e due i venti**, quindi per la regola non entra niente. R5-R8 non lanciati. Non provo T più lunghi: sarebbe scegliere la costante per far passare la prova.
- V a 2,5 s manca di un punto solo. Ma un ritardo di 2,5 s su tutte e due le vele non ha nessuna fonte.
- **Il fiocco passato a mano, da solo, con questo modello conta poco:** al più 0,2 s sul 90%.
- **Che cosa resta vero:** «riparte troppo presto» era in buona parte un errore nostro di lettura e di banco (§27). La strada persa sta nella fascia del 470. Resta che con la barra veloce la barca rallenta troppo poco (58% contro 34-45%): l'ipotesi più probabile, **non dimostrata**, è che manchi freno mentre si gira. Indizio del revisore, su una copia e visto dopo: col freno della pala a 395 invece di 184 la blu scende al 51-52% e R1'-R4 passano (R1' proprio sul bordo). Ma 184 ha una fonte e 395 è una taratura (voce 200): non si cambia qui. Anche un ritardo delle vele di 4 s la porterebbe al 55%, uscendo però da R4.
- **Verdetto della riga 1 del §23:** resta «dubbio», ma non più «verso chiaro».

**Revisione dell'esito (27 dicembre 2026, agente a contesto pulito):** numeri rifatti con un banco suo (32 caselle su 32), regola finale applicata giusta. Quattro frasi erano dette troppo forte: corrette qui sopra.

## 29. La farfalla: risposta del velista (F252, 28 dicembre 2026), gioco non toccato

- **Metterla in un istante va bene:** resta com'è. Il «difetto possibile» del §25 bis è chiuso.
- **Strambarla** resta «dubbio»: la risposta («non serve per strambare») non dice se si sposta prima il fiocco o la randa. Non si aggiunge un tempo: nessuna fonte dà i secondi, e nella mappa strambare a farfalla costa quanto strambare senza (W8).
- **A fil di ruota:** il verso è quello del gioco (oltre 150° apparenti). I gradi restano ipotesi nostra.
- Restano aperti i due punti che la risposta non tocca: quanto si guadagna col vento forte e col vento debole (§25 bis).
