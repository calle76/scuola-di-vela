# Voce 224 — La carriera fuori dalla regata: riesame e disegno nuovo

*Fermata 1 (28 dicembre 2026). Nel gioco non è cambiata nessuna riga. Nasce dal giudizio di Ale sulla 1.4.92 (`PROPOSTA-INVERNO-DI-PROVA.md`, ultima sezione) e dalla sua richiesta: riesaminare tutto quello che sta fuori dalla regata, criticando anche le idee sue e le mie. Strumenti e bozze: `sperimentale/voce-224/`.*

## In breve

1. **Oggi la carriera parla solo quando la regata è lontana.** La prima scelta arriva dopo 12 regate, circa 3 ore (8 regate e 2 ore per chi non va in finale). In acqua non dice quasi niente, in nessuna stagione.
2. **Avevo cominciato dalla parte sbagliata:** l'inverno, la cosa più lontana da chi gioca.
3. **Rifare un passaggio è più facile di quanto credessi:** una copia della regata riparte dal punto voluto, uguale o quasi. Il difficile è scegliere il punto e dire se è andata meglio.
4. **Disegno nuovo:** ogni regata lascia **una cosa sola, subito**, nella schermata finale. L'inverno viene per ultimo.
5. **Primo pezzo: «Rifai la partenza»** (§7). Si prova in una regata di allenamento.

## 1. Cosa vede chi gioca, momento per momento

Versione di prova 1.4.92, Deriva. Finestre percorse una per una a 1360x650: prima tappa corsa dal computer su un percorso corto, le altre con risultati inventati. I minuti vengono dalle regate registrate dalla 1.4.36: bastone 19 (21 regate, da 15 a 23), triangolo 9 (9 regate, da 8 a 13), più un minuto di conto alla rovescia (coi tre minuti di partenza le 3 ore diventano 3 e 25).

| Momento | Giocato fin lì | Cosa si vede | Lascia qualcosa? |
| --- | --- | --- | --- |
| Entrare | 0 | sei clic. La stagione è il terzo pulsante di una finestra che parla di un altro torneo | no |
| Finestra della tappa | 0 | undici righe di regole, punti e nomi, uguali ogni volta | no |
| Regata 1, bastone | 0 | il Coach commenta la regata; della carriera non dice niente | no |
| Arrivo | 20 min | posto, classifica, penalità, momento decisivo. **Il Coach non c'è:** le sue frasi stanno dietro «Rotta ottimale» | poco |
| Regata 2, triangolo, e fine tappa | 30 min | «3° su 6», «Meriti di Competizione: 3», «sei 6° su 12», una tabella, i premi vinti. **Se sei sul podio dei 12 vinci una coppa, ma nessuno te lo dice** | poco |
| Fra una tappa e l'altra | 30 min | il menu. Fino a tre frasi sui rivali, solo se si apre «Il circuito» | poco |
| Tappe 2, 3 e 4 | da 30 min a 2 ore | uguali alla prima, con altri rivali | no |
| Fine del circuito | 2 ore | il posto su 12; i primi 6 vanno in finale | sì |
| Finale, 4 regate | da 2 a 3 ore | come una tappa, con lo scarto; coppa per i primi 3, nome nell'albo a chi vince | sì, sul podio |
| Inverno | 3 ore | un riquadro del Coach con al massimo **una domanda e due pulsanti** | la prima scelta |
| Seconda stagione | da 3 a 6 ore | stessi rivali, stessi posti, stesse finestre, più **una riga** con l'obiettivo dell'inverno | una riga |

**Dove non succede niente:** in acqua (o quasi), fra le due regate, fra una tappa e l'altra. E ogni tappa è uguale a quella prima.

**«È solo nella prima stagione che non appare nulla durante le gare?» (Ale)** No, è così sempre. Prima del via il Coach può dire due cose: chi ti ha già toccato due volte (7 regate di torneo registrate su 42) e, nell'ultima regata, chi ti marca (5 su 42). Nella versione pubblica ricorda anche l'obiettivo dello sponsor. Nella prova ho tolto gli sponsor e non ho messo niente al loro posto.

**Difetti trovati guardando** (da correggere col primo pezzo, §7):
- **Con 24 barche la schermata finale si apre in fondo:** il tuo risultato resta sopra, fuori vista, in Chrome e in Firefox. Con 8 penalità si vedono 6 righe di classifica su 24 e l'elenco delle colpe degli altri.
- Con 6 barche una penalità vale 1,4 punti, ma la schermata finale scrive «+1 punto».
- Nella stagione corta esce **una regata leggera ogni due**, invece di una ogni quattro (regola del 12 dicembre). Errore mio della 1.4.92: ho dimezzato le regate della tappa e non il sorteggio.
- L'obiettivo «nessun contatto con Marchi. Finora 0» compare anche nelle tappe in cui Marchi non corre.
- **La coppa di tappa entra in bacheca in silenzio:** 6 volte su 6 la finestra non la nomina. Dal codice, lo stesso vale per quella del circuito.

Il primo, il secondo e l'ultimo stanno nel codice comune: si correggono anche nella versione pubblica.

## 2. Ogni cosa: tenere, cambiare, togliere

| Cosa | Cambia qualcosa per chi gioca? | Verdetto |
| --- | --- | --- |
| **Coach in regata** | sì | **tenere**, con una sola frase di carriera (§5) |
| **Coach dopo la regata** | poco: in 65 regate su 76 la prima frase è «Qui hai perso di più: fra X e Y…», senza niente da fare | **cambiare:** un fatto e una cosa da provare, in cima alla schermata finale |
| **Momento decisivo, «Guardalo»** | sì | **tenere** |
| **Elenco delle penalità** | le tue sì, quelle degli altri no | **cambiare:** in vista le tue, le altre dietro un pulsante |
| **Domande** | non ci sono | **fare:** secondo pezzo |
| **Passaggi da rifare** | non ci sono | **fare:** primo pezzo |
| **Schede e storico dei rivali** | poco: stanno dietro un pulsante | **tenere**, e portare fuori una riga |
| **Marcatura** | quasi mai: annunciata in 5 regate di torneo su 42, vista in acqua in 2 | **tenere**, senza contarci |
| **Obiettivi dell'inverno** | no (§3.3) | **togliere** «nessun contatto» e «meno regate con penalità»; al loro posto un rivale da battere |
| **Diario** | no: non si vede da nessuna parte | **tenere**, come memoria del Coach (§3.4) |
| **Inverno** | una scelta che in acqua non cambia niente | **rifare per ultimo**, una schermata sola |
| **Stagione corta** | dà un ordine alle regate | **tenere per ora**; la forma con 24 barche è la voce 221 |
| **Batterie a sorteggio** | tolgono la rivalità: lo stesso rivale c'è al massimo in 2 tappe su 4 | da decidere con la 221 |
| **Finestra prima della tappa** | no | **accorciare** a tre righe, il resto dietro «Regole» |
| **Fine tappa** | poco | **cambiare:** una riga sul duello |
| **«Meriti», Libretto, «Deriva superata»** | no: nella prova non portano a niente | **togliere dalla prova** |
| **Sponsor** (solo pubblica) | sì | **fermi**; il loro obiettivo «davanti a X» si riusa |
| **Coppe, bacheca, quattro premi, albo** | un po', quando vinci | **tenere**, e dire quando arriva una coppa. Niente premi nuovi |
| **Curriculum** | non c'è nel gioco | **non farlo** finché in carriera non c'è una seconda barca: serve solo a decidere le offerte |
| **Colloquio, quattro passati, 31 storie, tre carriere** | non ci sono nel gioco | **fermi** finché una stagione non diverte da sola |

## 3. Cosa manca

### 3.1 Rifare un passaggio: quanto è difficile

Ho provato fuori dal gioco una **copia della regata** (barche, vento, raffiche, punti), presa a un certo momento e rimessa in acqua dopo.

| Domanda | Risposta |
| --- | --- |
| La copia è fedele? | Con gli stessi numeri a caso riparte **identica**: Deriva 6 barche 21 su 21 (15 alla partenza, 6 in bolina), Fiocco 6 barche 4 su 4, Fiocco 24 «guardano tutte» 3 su 3, su 10 s. **Deriva a 24 barche no, 0 su 3**, ma lo scarto è al massimo 1,1 m dopo 15 s |
| Rallenta il gioco? | No: una copia sola a regata, da 3 a 7 millesimi di secondo (Chromium; Firefox non misurato) |
| La regata finita resta intatta? | Sì, 11 su 11: risultato, moviola, rotta ottimale e salvataggio. Provato solo con la Deriva a 6 barche |
| E se si chiude la pagina a metà? | Nella prima stesura contava come ritiro nella regata dopo. Corretto, provato due volte |
| La partenza rifatta è uguale a quella vera? | No, e va bene: rivali e raffiche scelgono di nuovo. La stessa guida taglia la linea con 1,2 s di differenza (mediana), ma in 7 casi su 29 con più di 3 |
| Un miglioramento si vede? | Sì: una guida puntuale guadagna 9,7 s (mediana), almeno 3 s in 23 casi su 29. **In 3 casi va peggio** di 5 s o più, e una trentesima volta non ha tagliato la linea entro un minuto. Il perché non l'ho guardato |
| E un minuto di bolina? | La stessa guida rifà lo stesso cammino: 0,4 m di differenza su 106, al massimo 3,8 (48 confronti) |

Ripartire da un punto qualunque costa quindi uguale. **Il difficile è altro:** scegliere un punto che valga la pena e dire se è andata meglio.

| Passaggio | Regate che lo offrono* | Come si giudica | Difficoltà |
| --- | --- | --- | --- |
| **Partenza** in ritardo di 5 s o più | 50 su 76 | secondi e velocità sulla linea | bassa: **si comincia da qui** |
| **Contatto per colpa tua** | 12 su 76 | toccato o no | bassa |
| **Scuffia** | 25 su 76 | scuffiato o no | bassa |
| **Il minuto dove hai perso di più** | 76 su 76 | metri verso la boa in quel minuto | media |
| **Layline superata** | 21 su 76 | spesso non si può: se il vento gira, chi l'ha superata aveva ragione (oss. 161) | alta: per ultima |

*\*Regate lunghe registrate con la rotta ottimale aperta, dalla 1.3.31. La difficoltà è una stima mia: ho provato davvero solo la partenza e il minuto di bolina, e con una guida del computer, non con una persona.*

### 3.2 Le domande

- **Casi ce ne sono.** Un contatto fra due rivali di regola 10 (mure) o 11 (sopravento) c'è in 14 regate su 24 a sei barche e in 13 su 14 a 24 barche.
- **All'inizio solo quelle due regole.** Sulle altre conta il tempo di reazione, e la giuria del gioco ha ancora un dubbio aperto (oss. 212).
- **Il difficile è non dare la risposta prima.** Oggi il colpevole si legge in tre posti: la scritta sul mare, l'elenco delle penalità, la moviola. Per il contatto scelto vanno nascosti finché non si risponde, come fa già la protesta.

### 3.3 Un obiettivo che abbia senso

Ale ha ragione su «nessun contatto». Tre motivi, coi numeri:
- **Si raggiunge senza fare niente.** Con 0,67 contatti a regata divisi su cinque rivali, in una stagione non tocchi quel rivale 6-8 volte su 10 (stima, non misura).
- **Metà delle volte la colpa è sua.**
- **Lui corre con te al massimo in 2 tappe su 4.**

Al suo posto: **«arriva davanti a Marchi»**, il rivale appena sopra di te in classifica, fra quelli in acqua quel giorno. Si vede mentre corri e si giudica da solo. Il codice c'è già: è l'obiettivo degli sponsor.

### 3.4 La memoria

Niente dice se stai migliorando. Il diario ha già i secondi sulla linea di ogni regata di carriera: basta una riga, «Le tue ultime partenze: 14, 9, 11, 6, 5 s».

## 4. Critiche

### Alle mie idee

- **Ho costruito l'inverno per primo,** e chiedevo ad Ale circa 15 regate prima di tre domande.
- **«Nessun contatto» va contro `CARRIERA.md` §6,** scritto da me: mai obiettivi del tipo «una stagione senza penalità».
- **Troppa carta prima di una cosa giocabile:** 31 dialoghi, quattro passati, simulazioni di carriere intere. Le simulazioni contavano quante volte una storia si ripete, non se diverte.
- **La scelta dell'inverno non cambiava niente in acqua.** In un gioco fatto di regate vuol dire che non conta. Vento, barche e giuria restano veri, ma chi ritrovi in regata può cambiare.
- **Costruire ogni volta una scena nuova** era il modo mio, e complicato, di fare quello che Ale aveva chiesto il 29 ottobre: ripetere un passaggio «nelle stesse condizioni ma non esatte» (`PROPOSTA-COACH-REGISTRATORE.md`). L'avevo scelto perché credevo che la copia intera non si potesse fare. Si può, ed è proprio quello: stesso momento e stesse barche, ma rivali e raffiche scelgono di nuovo. Niente scene da costruire, e il confronto fra «prima» e «adesso» regge.
- **«Al massimo una domanda o manovra a tappa»** l'avevo aggiunto io: vorrebbe dire circa una ogni mezz'ora. Lo ritiro.
- **Un'ipotesi sbagliata in questo riesame:** pensavo che nessuno aprisse i commenti del Coach. Ale e Lucio li aprono 61 volte su 63; Massimo 3 su 15.

### Alle idee di Ale

- **«Una sola, e nemmeno sempre» contro «troppo giocare per una scritta».** Le due cose tirano in direzioni opposte. Terrei «una sola», ma **sempre lì**, corta e facoltativa. Quello che varia è cosa propone.
- **«Dopo le tappe».** Meglio dopo ogni regata: a fine tappa la prima partenza è già di mezz'ora prima.
- **«Se il gioco esplicita che ogni scelta è importante…»** Dirlo non basta. Una scelta conta quando ne vedi l'effetto nella regata dopo; se no è un pulsante.
- **Tre carriere da quattro stagioni.** Sono da 17 a 26 ore di sole regate. Tutte le regate lunghe che avete registrato in tre, in 38 giorni, sono 20 ore. Prima va resa bella una tappa.
- **La carriera con 6 Derive non è quello che giocate adesso.** Nelle regate registrate nella prova dal 20 al 27 dicembre, 23 su 25 sono a 24 barche e nessuna è di torneo (la stagione corta provata il 28 non è registrata). Per questo il primo pezzo deve funzionare anche nell'allenamento a 24.

## 5. Il disegno nuovo

**Una regola sola: ogni testo nasce da un fatto della regata appena corsa, oppure cambia quello che fai nella prossima. Se no si toglie.**

| Momento | Cosa c'è | Da dove viene |
| --- | --- | --- |
| **Prima del via** | una frase del Coach: «Marchi ti sta davanti di 2 punti» | obiettivo degli sponsor, classifica |
| **In acqua** | il nome di Marchi evidenziato, nella colonna e sulla barca | colonna e scritte di oggi |
| **All'arrivo** | il Coach in cima: **un fatto e una cosa sola** (rifare un punto, oppure una domanda) | da fare |
| **Fine tappa** | una riga sul duello: «Marchi 14, tu 12. Vi ritrovate alla tappa 3» | frasi del circuito, oggi nascoste |
| **Fine stagione** | una schermata: cosa è migliorato, e una scelta che cambia chi ritrovi in acqua | diario |

Vale dalla prima regata della prima stagione. Vento, barche e giuria restano veri, come deciso. Tutto vale con qualunque numero di barche, quindi non aspetta la voce 221.

## 6. L'ordine dei lavori

| # | Pezzo | Quanto si gioca per vederlo |
| --- | --- | --- |
| **1** | Coach in cima alla schermata finale e **«Rifai la partenza»**, coi cinque difetti del §1 | un allenamento |
| **2** | **La domanda** su un contatto fra due rivali | un allenamento a 24 barche |
| **3** | **«Rifai questo punto»:** contatto tuo, scuffia, minuto perso | uno o due allenamenti |
| **4** | **Il rivale da battere:** prima del via, in acqua, a fine tappa. Dalla prova si tolgono le cose inutili | una tappa, mezz'ora |
| **5** | **La memoria** e la schermata di fine stagione | qualche regata |
| **6** | **L'inverno** | una stagione |

Ogni pezzo ha la sua proposta e il suo via, e dopo ognuno decide Ale. La **voce 218** viene dopo questo riesame: consiglio di farla mentre Ale prova il pezzo 1, perché toccano parti diverse del gioco.

## 7. Il primo pezzo: «Rifai la partenza»

![Schermata finale](../sperimentale/voce-224/bozza-1.jpg)
![In acqua, durante la prova](../sperimentale/voce-224/bozza-2.jpg)
![Il confronto](../sperimentale/voce-224/bozza-3.jpg)

*Bozze disegnate sopra la pagina vera; i numeri sono di una regata corta guidata dal computer. Due cose sono ancora come oggi: le penalità degli altri in vista, e il «+2 pt» sbagliato.*

**Cosa succede**
1. All'arrivo, in cima, il Coach dice com'è andata la partenza: secondi dopo lo sparo e velocità.
2. **«Rifai la partenza»:** sei di nuovo un minuto prima dello sparo, nello stesso posto, con gli stessi rivali. In alto resta scritto «Prova della partenza: non conta».
3. Poco dopo la linea la prova si ferma, e il Coach mette i due numeri uno sotto l'altro. «Ancora», oppure avanti come sempre.

**Regole**
- **Solo nella prova** (`?prova`), tranne i tre difetti comuni del §1. Deriva e Fiocco; allenamento, torneo, stagione e finale. Per ora non con un amico né con la protesta accesa.
- **Non cambia niente:** risultato, punti, record, medaglie, diario. Nel torneo, se gli altri stanno ancora navigando, la regata si chiude prima della prova, come fa già il pulsante della classifica.
- **Il pulsante c'è sempre;** le parole cambiano fra partenza buona, in ritardo e anticipata.
- **Il Coach dà solo numeri:** niente «bravo» e niente consigli. Una prova sola può ingannare: con la stessa guida, 5 volte su 29 sembrava meglio di almeno 3 s.
- **Schermata finale:** si apre dall'alto. Con tante barche la classifica è corta come nella colonna di destra (i primi tre, tu, tre davanti e tre dietro). Il resto della classifica e le penalità degli altri stanno dietro un pulsante.

**Costanti, tutte ipotesi nostre**

| Costante | Valore |
| --- | --- |
| Da dove si riparte | 60 s prima dello sparo |
| Fine della prova | 4 s dopo la linea, o 40 s dopo lo sparo |
| «Buona partenza» | entro 3 s |
| «In ritardo» | da 5 s. F166 dice di non superare i 5 s, ma parla di regate a due barche |

**Fonti:** F25, le partenze si allenano con esercizi a conto alla rovescia (articolo di rivista, firma non confermata); F166. Il pezzo non insegna niente di nuovo: mostra due numeri.

**Criteri (attese nostre, scritti prima)**

| # | Cosa si misura | Soglia |
| --- | --- | --- |
| R1 | Copia fedele, 60 s prima dello sparo e 75 s di corsa, a 6 barche | identica 30 su 30 (15 Deriva, 15 Fiocco) |
| R2 | Come R1 a 24 barche, 15 s di corsa | scarto entro 3 m, 10 su 10 |
| R3 | Regata finita intatta contro una pagina gemella senza prova: allenamento a 6, tappa, Fiocco a 24 | 30 su 30 (10 per tipo) |
| R4 | Pagina chiusa a metà della prova | 10 su 10: la regata c'è una volta sola, la successiva non è toccata |
| R5 | Tre varianti rotte apposta: copia senza raffiche, copia senza giuria, chiusura senza protezione | tutte e tre scoperte da R1-R4 |
| R6 | Secondi e velocità mostrati, contro quelli ricalcolati dalle posizioni | 30 su 30, entro 0,1 s e 0,1 nodi |
| R7 | Risultato, riquadro e pulsanti visibili all'apertura, a 6 e 24 barche, con 0 e 40 penalità | sempre, senza scorrere |
| R8 | Tempo di una copia a 24 barche | sotto 16 millesimi (un fotogramma) |
| R9 | Chi non preme il pulsante gioca la regata di prima | 10 regate identiche alla 1.4.92; `polare.js`, `raffiche_e_virate.js` e `impronta1b.js` verdi |

Su Chromium e Firefox, semi nuovi, con una revisione indipendente prima di chiudere. Le soglie di R2 e R8 le ho scelte sapendo già i numeri del prototipo (1,1 m e 7 millesimi).

**La prova di Ale:** una o due regate, anche di allenamento. Poi tre domande:
1. Hai rifatto la partenza perché ne avevi voglia, o solo per provarla?
2. Il confronto ti ha detto qualcosa che non sapevi?
3. Alla regata dopo, prima del via, ci hai ripensato?

**Regola decisa prima:** due sì, si va alla domanda. Un sì, si cambia passaggio prima di andare avanti. Nessuno, ci si ferma: il problema non sono i passaggi da rifare. In più il gioco conta quante volte si preme il pulsante: sotto 2 volte nelle prime 6 regate vuol dire che non serve (attesa nostra).

**Rischi**
- **Fine regata può essere tardi:** la partenza è di venti minuti prima. In allenamento il pulsante potrebbe stare anche subito dopo il via; la copia è la stessa. Si decide dopo la prova.
- **Non sempre c'è qualcosa da rifare:** nelle ultime 20 partenze col nome di Ale, 10 sono da 5 s in su e 8 sotto i 3.
- **La copia può invecchiare:** se un giorno la regata ha un dato nuovo e la copia non lo sa, sbaglia in silenzio. R1 entra nei controlli che partono a ogni push.

## 8. Cosa non so

- **Se rifare la partenza insegni a partire meglio.** Chi parte entro 3 s batte in media il 77% delle barche, chi parte dopo 12 s il 50% (91 regate, con giocatori e barche mescolati). Non prova che la causa sia la partenza.
- **Se diverta.** Lo dice solo la prova di Ale.
- **Se l'inverno funzioni.** Ale l'ha visto solo in immagini: so che arriva troppo tardi, non se è fatto male.
- **La versione pubblica** l'ho letta nel codice, non percorsa finestra per finestra.

## 9. Cosa cambierebbe nelle decisioni già prese

Solo se il primo pezzo piace: si riparte dallo stesso momento, invece che da una «situazione nuova dello stesso tipo» (14 e 27 dicembre); riquadro sempre presente invece di «nemmeno sempre» (27 dicembre); la prova non dà punti alla Preparazione (14 dicembre), perché si potrebbe ripetere all'infinito.

**Cosa serve da Ale:** il via al pezzo 1. Gli altri avranno la loro proposta.
