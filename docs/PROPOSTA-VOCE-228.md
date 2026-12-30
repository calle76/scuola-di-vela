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

**Proposta:** metterlo con questi numeri, senza gonfiarli. Aspetta Ale.
