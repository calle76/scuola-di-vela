# Voci 227 e 228 — Farfalla animata e chiamata per la strambata (30 dicembre 2026)

## 1. Farfalla animata (227): **fatta nella 1.5.6**, collaudo passato su Chromium e Firefox

`sperimentale/voce-227/farfalla-animata.patch`, fotogrammi in `fotogrammi.png`. Con F, in 2 secondi (Ale): il fiocco si sgonfia e passa davanti all'albero, il prodiere va al centro e mette il tangone, poi lo spinge fuori. Per toglierla, al contrario.

- **Solo disegno:** la spinta cambia subito, come oggi. Semplificazione dichiarata: il velista (F252) ha detto che metterla senza tempo va bene.
- **Prima di entrare:** collaudo nuovo (dura 2 s ± 0,1; a metà strada se si ripreme F torna indietro senza salti; la moviola e la pausa non la fanno scattare; i due bordi sono uno lo specchio dell'altro; posizione della barca identica al bit con e senza), Chromium e Firefox, e `collaudo_pancia_fiocco.py`.

## 2. Come si attiva la strambata (228): via di Ale il 30 dicembre, 1.5.7

**Tasti, decisi da Ale il 30 dicembre:** **E** chiama la strambata (no a R, scomodo; no ad A, che raddrizza). **D** resta per il gennaker o lo spinnaker. **W e S regolano la vela del tuo ruolo:** la randa se sei timoniere, il fiocco se sei prodiere (è la regola del 17 ottobre, «comando principale di ogni ruolo su W S», e la divisione dei compiti di F206).

Come la applico: oggi sul Fiocco sei sempre timoniere, quindi W e S restano la randa come adesso. Il fiocco lo regola il prodiere, cioè il fiocco automatico di prima; via anche il cursore (Ale: «Togli comandi fiocco. O si è randiere o prodiere»). F e C restano: sono richieste al prodiere. Il fiocco su W e S arriva col ruolo di prodiere (voce 229).

**Niente manovra automatica:** la barca la porti sempre tu, con timone e scotta. Il tasto serve a parlare col prodiere, come a bordo.

1. In poppa premi **E**, una volta. Il timoniere chiede: «Pronti all'abbattuta?»
2. Il prodiere rientra al centro e, se c'è la farfalla, toglie il tangone. Quando ha finito risponde: «Pronti!» (circa 1,5 s, 2 in più con la farfalla).
3. Tu cazzi la randa e poggi. Quando passa il boma: «Abbatto!», e i due cambiano lato insieme.
4. Rimetti la prua in rotta e laschi. Per la farfalla premi di nuovo F.

La chiamata scade dopo 10 secondi. Se orzi, si annulla.

**Se non chiami** la strambata si fa lo stesso, ma il prodiere non se l'aspetta e passa in ritardo (circa 1 s): la barca sbanda di più. Con poco vento non succede quasi niente, con vento forte rischi. I rivali chiamano sempre.

**Fonti:** le parole vengono da una fonte sola e informale (F61). I secondi e il ritardo non hanno fonte: ipotesi nostre.

**Criteri (attese nostre):** chiamando, la strambata è identica a quella di oggi; senza chiamare, fino a 10 nodi nessuna scuffia nuova e a 14-18 nodi lo sbandamento massimo sale di 5-15°; rivali identici al bit; pannello senza pixel in più.

**Si vede subito:** in navigazione libera col Fiocco, in un minuto.

## 3. Esito della strambata (30 dicembre 2026)

| Criterio | Misura | Passa |
|---|---|---|
| Chiamando, identica a prima | 143 caselle della mappa su 143 uguali alla 1.5.6 | sì |
| Senza chiamare, fino a 10 nodi nessuna scuffia nuova | 0 su 72 prove | sì |
| Senza chiamare, a 14-18 nodi da 5 a 15° in più | strambata controllata da 1,0 a 1,7°; a vela aperta da 1,1 a 6,0° | **no** (solo a 18 nodi e a vela aperta) |
| Pannello | nessun pixel in più | sì |

**Il terzo criterio non passa:** chi stramba bene, con la randa cazzata, quasi non si accorge di non aver chiamato. Si sente da 18 nodi in su, a vela aperta (a 20 nodi 1 scuffia su 9, prima 0). Non ho allungato il ritardo per far tornare il numero: la fascia era una mia ipotesi senza fonte. Banco: `sperimentale/voce-228/muta.js`.

**Seconda revisione (agente a contesto pulito, 30 dicembre 2026):** nessun errore grave; Deriva, rivali e pilota identici al bit in 6 regate intere su 6. Difetti corretti prima di pubblicare: a farfalla chiamare costava da 0,35 a 0,80 m e non chiamare niente (ora senza chiamata la farfalla cade); F durante la chiamata; prodiere al centro nella moviola; messaggio sbagliato se il boma passa prima di «Pronti!».

**Perché l'effetto è piccolo:** in poppa il peso è già quasi al centro. Ale: «18 nodi non li incontro mai mi sa», ed è vero (navigazione libera al massimo 15, regate intorno a 10-14).

## 4. Il fiocco in ritardo se non chiami: quanto si perde (30 dicembre 2026)

Ale: «Si ma cerca online per capire quanto si perde». **Cercato: nessuna misura pubblicata trovata** di quanto costa un prodiere in ritardo. Le fonti (F267) dicono solo chi fa cosa: il prodiere molla il fiocco e lo riprende dal lato nuovo mentre passa il boma.

Conto con la barca del gioco (`sperimentale/voce-228/quota_fiocco.js`): il fiocco non spinge per 2 secondi, poi torna normale. 10 nodi di vento.

| Rotta dopo la strambata (dal vento vero) | Quota di spinta del fiocco | Velocità persa | Strada persa |
|---|---|---|---|
| 170°, poppa piena | 0% | 0% | 0 m |
| 160° | 11% | 1,8% | 0,15 m |
| 150°, lasco | 29% | 5% | 0,4 m |
| 130° | 37% | 8% | 0,6 m |
| 120° | 37% | 9% | 0,7 m |

- **In poppa piena non si perde niente:** la randa copre il fiocco. E un fiocco rimasto dall'altro lato è una farfalla, che una dispensa consiglia di fare apposta prima di strambare. Avevo detto ad Ale che si sarebbe sentito sempre: era sbagliato.
- **Uscendo al lasco si sente:** 5-9%, da 40 a 70 cm.
- Non contato: il fiocco tenuto dal lato sbagliato può anche frenare, non solo non spingere. I 2 secondi sono un'ipotesi nostra.

## 5. La strambata come la descrive Ale (30 dicembre 2026): sostituisce la proposta del §4

Parole sue: «Il timoniere chiama la strambata, chi è alla randa si prepara. È lento e non è come la virata che è veloce, perché si vede il fiocco che perde potenza e si scarica, si chiama la randa al centro e si vede che cambia mura e si lasca. Il prodiere chiama fiocco e lo mette a segno. 5 secondi.» Da chi viene (Ale o il velista) è da chiedere: conta come una fonte.

**Sequenza proposta:**

1. E: «Pronti all'abbattuta?», «Pronti!» (come nella 1.5.7).
2. Poggi e porti la randa al centro. Il fiocco perde forza e si vede che si svuota.
3. La randa cambia lato: «Abbatto!». Tu laschi.
4. Il prodiere passa il fiocco dal lato nuovo e lo mette a segno, senza voce (vedi sotto). Solo allora spinge di nuovo.

**Cosa cambia rispetto alla 1.5.7:** oggi il fiocco passa nell'istante in cui passa il boma, anche ai rivali. Così invece costa un po' anche a chi chiama. Deve valere anche per i rivali, se no il giocatore è svantaggiato: quindi servono le regate a coppie su GitHub, con le soglie della voce 230 §3 (R8).

**Senza chiamare:** la stessa cosa, ma il prodiere comincia più tardi (2 secondi, ipotesi nostra).

**«Chiamare»:** Ale non sa se vuol dire dire qualcosa o muovere. Lettura nostra, non verificata: «chiama la strambata» è la voce; «si chiama la randa al centro» e «chiama fiocco» sono probabilmente tirare la scotta. Finché non è chiaro, nel gioco nessuna voce «Fiocco!».

**Da chiarire:** i 5 secondi sono tutta la manovra o solo il fiocco? Nel gioco la scotta ci mette da sola circa 3,4 s a portare la randa da tutta aperta al centro, e altrettanto a lascarla.

**Video cercati il 30 dicembre 2026 (nessuno visto né letto da Claude):** YouTube dà titoli e descrizioni, ma non le trascrizioni (tornano vuote). Da leggere, se Ale incolla la trascrizione:

1. «How to Gybe a two person sailboat», sailaboattv, 8 minuti, https://www.youtube.com/watch?v=K0HDXDZfjQ8 (barca a due, passo per passo; sottotitoli scritti a mano)
2. «2H How to Gybe, Part 4 of 5: Common Mistakes», sailaboattv, https://www.youtube.com/watch?v=fSTXj4ygPcg (gli errori)
3. «Virata e strambare, una lezione di Roberto Ferrarese», SVN, 12 minuti, https://www.youtube.com/watch?v=64ugcdFh2UI (in italiano: come si usa «chiamare»)

## 6. Cosa dicono le due trascrizioni (30 dicembre 2026): corregge il §5

Lette le trascrizioni incollate da Ale (F268, F269); il terzo video resta da leggere. **Nessuna dice quanti secondi il fiocco resta scarico, né quanta velocità si perde.**

- **Deriva a due (F268), la più vicina al nostro Fiocco:** quando il timoniere avvisa, il prodiere prende in mano la scotta nuova e risponde; poi passa il fiocco **mentre passa il boma**. Quindi il gioco di oggi (fiocco insieme al boma, se chiami) è vicino alla fonte. Nel §5 il fiocco restava scarico 5 secondi anche chiamando: la fonte non lo sostiene.
- **Barca grande (F269):** lenta e morbida, randa al centro e poi lascata poco a poco, come la descrizione di Ale. Circa 30 secondi in tutto. Può darsi che la descrizione di Ale valga per barche così: ipotesi nostra.
- **A cosa serve chiamare:** il prodiere non avvisato non ha la scotta nuova in mano. È il motivo scritto per farlo arrivare tardi (deduzione nostra: F268 non parla di strambate senza avviso).

**Proposta nuova, al posto del §5:**

1. Chiami con E: resta come nella 1.5.7.
2. Non chiami: dopo il boma il fiocco non spinge per 2 secondi (ipotesi nostra, senza fonte), si vede sbattere, poi va a segno. Perdita attesa a 10 nodi di vento: tabella del §4 (niente in poppa piena, 5% e 0,4 m a 150°, 9% e 0,7 m a 120°).
3. Rivali e pilota dei collaudi chiamano sempre: identici al bit, quindi niente regate a coppie.
4. A farfalla non cambia niente.

Criteri: strambate chiamate identiche alla 1.5.7; senza chiamare, a 6, 10 e 14 nodi e a 120, 150 e 170°, perdita entro ±30% del conto del §4 (dove il conto dà zero, sotto 0,1 m); nessuna scuffia in più a 6-14 nodi. Revisore indipendente prima di pubblicare; mappa delle manovre rifatta.

## 7. Terza trascrizione (31 dicembre 2026, F270)

- **Coincide quasi punto per punto con la descrizione di Ale (§5):** avviso, lenta, randa al centro, il fiocco crolla, si cambia mura, si lasca la randa. I 5 secondi non ci sono.
- **«Chiamare» è dare un ordine a voce**, almeno per la randa. La nostra lettura del §5 (tirare la scotta) era probabilmente sbagliata. Che il prodiere dica «Fiocco!» non è scritto.
- **Il fiocco crolla anche quando si chiama, col vento dritto da dietro.** Le forze del gioco lo fanno già: da 150° di vento apparente la randa copre il fiocco e la spinta è zero. **Il disegno no:** la pancia del fiocco è calcolata dal carico della randa (`js/disegno.js`, `load`), quindi non segue la sua spinta.
- Resta valida la proposta del §6. **Si aggiunge un punto 5, solo disegno:** il fiocco si affloscia quando la randa lo copre (stessa curva `fiOmbra`) e si rigonfia quando torna a prendere vento. Criterio: forze e regate identiche al bit; a farfalla e a collo il disegno non cambia.

## 8. Quarta trascrizione (31 dicembre 2026, F271)

- **«Chiamare» è un ordine a voce anche per il fiocco:** «passa fiocco», ma lo dice il comandante, non il prodiere. Su barca grande.
- **Le fonti non dicono la stessa cosa su quando passa il fiocco.** Deriva a due (F268): mentre passa il boma. Barca grande (F271): dopo, apposta. Per il nostro Fiocco vale la prima, perché è la barca più vicina.
- **Un fiocco in ritardo non è solo un danno:** con vento forte, tenuto a collo, F271 dice che aiuta a non straorzare. Quindi se non chiami si perde strada, ma non aggiungiamo rischio di scuffia per colpa del fiocco: lo tiene già il peso del prodiere in ritardo (1.5.7). L'aiuto contro la straorza non è nel modello: semplificazione dichiarata.
- Nessuna delle quattro trascrizioni dà secondi per il fiocco o velocità persa: i 2 secondi restano ipotesi nostra. Proposta: §6 più il punto 5 del §7.
- **Usura:** F271 dice anche che il fiocco avvolto allo strallo si consuma. L'idea è in `TRAMA.md` §6, per una stagione col Fiocco: non entra nella 1.5.8.

## 9. Obiezione di Ale ai 2 secondi (31 dicembre 2026): sostituisce il punto 2 del §6

Ale: «Io più che ritardo credo non si possa proprio effettuare la strambata, farla ritardare di 2 secondi fa andare il gioco in automatico per completarla». **Ha ragione sull'automatico:** passati i 2 secondi il fiocco andrebbe a posto da solo, senza che il giocatore faccia niente.

**Vietare la strambata del tutto, però, no:** se si poggia oltre il vento dritto da dietro, il boma passa comunque, chiamato o no. È la strambata involontaria (F271 la nomina). Bloccare il boma o il timone vorrebbe dire una barca che non ubbidisce al vento (principio 1).

**Proposta (aspetta Ale): non chiamata, la strambata resta a metà finché non la finisci tu.**

1. Poggi senza premere E: il boma passa da solo, come nella 1.5.7, col prodiere in ritardo sul peso.
2. **Il fiocco resta dal lato vecchio e non spinge, senza limite di tempo.** Scritta: «Strambata senza chiamare: il fiocco è rimasto di là. Premi E».
3. Premi E: «Passa il fiocco!» (l'ordine di F271) e il prodiere lo porta dal lato nuovo. In questo caso E vale a ogni andatura, non solo oltre i 110°.
4. Se orzi fino alla bolina senza averlo passato, il fiocco è a collo e frena, col modello che c'è già (tasto C). Se strambi di nuovo tornando indietro, il fiocco è già dal lato giusto.
5. In poppa piena il fiocco rimasto di là somiglia a una farfalla, ma senza tangone non lo facciamo spingere (ipotesi nostra): se no non chiamare converrebbe.

**Così spariscono i 2 secondi:** quanto si perde dipende da quanto ci mette il giocatore. Dal conto del §4-5, a 10 nodi: poppa piena niente; a 150° 5% dopo 2 s e 8% dopo 5 s; a 120° 9% e 11-12%.

Restano validi il punto 5 del §7 (il fiocco che si affloscia, solo disegno), i rivali che chiamano sempre e i criteri del §6, col fiocco passato con E dopo 2 e dopo 5 secondi. In più: senza E il fiocco non torna mai a posto da solo in 60 secondi, a 120, 150 e 170°.

## 10. Esito (31 dicembre 2026, 1.5.8; Ale: «ok»)

Banco `sperimentale/voce-228/rimasto.js`, codice vero del gioco: la barca tiene la rotta, il fiocco resta di là, E dopo 2 o 5 secondi.

| Vento | Rotta | Dopo 2 s | Conto | Dopo 5 s | Conto |
|---|---|---|---|---|---|
| 6 nodi | 150° | 3,3%, 0,25 m | 3,3%, 0,25 m | 6,1%, 0,64 m | 6,1%, 0,64 m |
| 6 nodi | 120° | **7,5%, 0,72 m** | 5,7%, 0,53 m | 12,7%, 1,80 m | non fatto |
| 10 nodi | 150° | 5,2%, 0,40 m | 5,2%, 0,40 m | 8,0%, 1,06 m | 8,0%, 1,06 m |
| 10 nodi | 120° | 9,1%, 0,77 m | 8,6%, 0,72 m | 11,5%, 1,86 m | 11,5%, 1,79 m |
| 14 nodi | 150° | 6,6%, 0,49 m | 6,6%, 0,49 m | 8,1%, 1,27 m | non fatto |
| 14 nodi | 120° | 12,2%, 1,51 m | 12,3%, 1,31 m | 14,9%, 3,37 m | non fatto |

A 170° zero ovunque, come nel conto. **Perdita entro ±30%: non passa in una casella** (6 nodi, 120°: +32% e +36%): l'apparente è a 76° e sotto i 90 agisce il modello a collo, che frena. Non corretto: è il comportamento voluto. **Resta di là 60 secondi su 60** in tutte e nove. **Scuffie in più a 6-14 nodi: nessuna** (`muta.js`, 9 prove per vento). **Strambate chiamate, rivali e Deriva:** identici alla 1.5.7 (revisore: 8 corse casuali da 400 s e una regata intera a 6).

Farfalla chiamata tardi: se il boma passa entro 1,4 secondi da E, il fiocco non è ancora passato davanti all'albero ed è già dal lato giusto, quindi non resta di là. `registratore.js` non scrive il fiocco di là: nelle registrazioni si vedono solo i messaggi.

## Risposte H1-H3 (31 dicembre 2026, F272)

Chiudono i dubbi del §5: i 5 secondi sono di una barca grande e di tutta la manovra, quindi non entrano nel gioco; nessuna voce «Fiocco!», come già adesso. Novità: strambare senza avvisare è grave per il **boma in faccia** al prodiere, non per il fiocco. Oggi il gioco non lo dice: Ale lo vuole nella lezione sulla strambata a due, non come avviso in navigazione (31 dicembre; `DA-FARE.md`, blocco C).
