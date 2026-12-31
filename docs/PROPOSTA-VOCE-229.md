# Voce 229 — Fare il prodiere sul Fiocco (proposta, 31 dicembre 2026)

**Pezzo 1 fatto nella 1.5.10** (via di Ale il 31 dicembre: «Ok»). Esito nel §8. I pezzi 2 e 3 hanno ognuno il suo via.

## 1. In breve

Oggi sul Fiocco fai le stesse cose della Deriva: timone e randa. Da prodiere le mani fanno altro: **regoli il fiocco, sposti il peso e rispondi al timoniere**. Timone e randa li porta il computer (divisione dei compiti: F206; decisa in `CARRIERA.md` §3).

**Si parte dalla navigazione libera**, non dall'allenamento come diceva la voce: si prova in un minuto, senza rivali, e se il timoniere guida male si vede subito.

## 2. Vale la pena? Misurato prima di proporre

Il dubbio era che da prodiere si contasse poco. Banco sulla barca della 1.5.9, rotta tenuta fissa, randa automatica, contro il prodiere automatico di oggi (`posta.js`, uscite intere in `posta.txt`):

| Vento | Rotta | Fiocco 10° troppo cazzato / lasco | Fiocco tutto mollato | Peso lasciato dentro |
|---|---|---|---|---|
| 6 nodi | 45° | −0,3% / −2,2% | −17,8% | −2,9% |
| 10 nodi | 45° | −1,3% / −1,3% | −9,5% | −6,6% |
| 10 nodi | 90° | −4,0% / −4,7% | −13,8% | −6,0% |
| 14 nodi | 45° | −3,5% / **+1,3%** | −9,8% | −19,4% |
| 14 nodi | 90° | −11,7% / −13,3% | −27,2% | −29,8% |
| 10 nodi | 150° | 0% / 0% | 0% | 0% |

- **Sì, si sente:** il peso soprattutto da 12 nodi in su, il fiocco soprattutto al traverso.
- **Cosa non convince, tre cose:**
  - Di bolina un fiocco sbagliato di 10° costa solo l'1-3%, e a 14 nodi lascarlo di 10° fa andare *più* forte dell'1,3%: l'automatico di oggi lì non è il meglio. Lo riporto, non lo correggo qui.
  - A 150° fiocco e peso non contano quasi niente: solo il fiocco cazzato a ferro (circa −2%) e il peso tutto fuori, che rovescia. In poppa restano la farfalla e la strambata: **sarà la parte più vuota.**
  - Con poco vento il peso conta poco: a 6 nodi 2-3%.
- **Il rischio vero è la scuffia sopravento**, cioè dalla parte dell'equipaggio: passa la raffica e tu sei ancora fuori. Raffica del 40% per 10 secondi, prodiere che si muove in ritardo (`verso.txt`): al traverso con 10 nodi, 1 s di ritardo dà 27° sopravento, 2 s dà scuffia; con 12 nodi scuffia a 3 s ma non a 4 (una prova per caso, quindi solo un ordine di grandezza); di bolina, da 10 a 14 nodi, nessuna. Limite: nel banco il timoniere non può né orzare né poggiare, quindi è probabilmente più severo del gioco.

## 3. Come si gioca

| Tasto | Cosa fa |
|---|---|
| <kbd>W</kbd> <kbd>S</kbd> (e <kbd>↑</kbd> <kbd>↓</kbd>) | cazzi e laschi il fiocco (deciso il 30 dicembre) |
| <kbd>←</kbd> <kbd>→</kbd> | sposti il peso verso il lato sinistro o destro della barca; lasci il tasto e resti dove sei. Il timone non è tuo, quindi le frecce sono libere |
| <kbd>E</kbd> | rispondi «Pronti!», e poi passi il fiocco |
| <kbd>F</kbd> | farfalla, come oggi |

<kbd>C</kbd> in questo ruolo non serve: se non passi il fiocco con <kbd>E</kbd>, resta a collo da solo. <kbd>D</kbd> resta libero per il gennaker.

**La virata:** il timoniere chiede «Pronti a virare?». Premi <kbd>E</kbd> («Pronti!») e lui vira. Tu passi col peso dall'altra parte con la freccia, premi <kbd>E</kbd> per passare il fiocco e lo rimetti a segno con <kbd>W</kbd>. Se lo passi tardi il fiocco è a collo e frena, col modello che c'è già. **La strambata** è uguale. Se non rispondi, il timoniere non manovra: va dritto e richiede ogni 5 secondi.

Nessun automatismo che finisce il lavoro per te (la tua obiezione alla voce 228). C'è però un **aiuto «peso automatico»**, spento all'inizio, per chi vuole imparare prima il solo fiocco.

**Il pannello cambia col ruolo:** al posto della barra c'è il peso, al posto della scotta della randa quella del fiocco. **Vanno riscritti i consigli:** oggi dicono «Poggia» o «Orza», che un prodiere non può fare; diventano «Lasca il fiocco», «Cazza il fiocco», «Rientra».

## 4. Il modello, il più semplice plausibile

- **Peso:** oggi un numero solo per tutti e due. Diventa 30% timoniere, automatico come oggi, e 70% prodiere, tuo.
- **Fiocco:** la scotta che c'è già nel motore, comandata da te invece che dall'automatico. Nessuna forza nuova.
- **Timoniere:** guida nuova e piccola, solo per la navigazione libera. Percorre un giro: bolina con due virate, traverso, poppa con una strambata, e ricomincia. Tiene l'angolo, regola la randa con la scotta automatica che c'è già, lasca se la barca sbanda.
- **Non uso subito la guida dei rivali:** è fatta per le regate e si porta dietro i difetti aperti (zig-zag, chi cede a catena). Serve nel pezzo 2.

| Costante nuova | Valore | Da dove viene |
|---|---|---|
| Quota di peso del prodiere | 0,7 | conto nostro su F4: 220 kgf·m col trapezio, 60 senza, quindi il trapezio ne fa almeno il 73%; arrotondato in giù. Una fonte, una barca |
| Dal centro a tutto fuori | 1 s | ipotesi nostra |
| Velocità della scotta del fiocco | quella della randa di oggi | ipotesi nostra |
| Il timoniere richiede ogni | 5 s | ipotesi nostra |

**Parole:** «Pronti all'abbattuta?» è di F61, fonte informale; «passa fiocco» di F271, barca grande. Come il timoniere parla al prodiere è già una domanda per il velista (D4), senza risposta.

## 5. Tre pezzi, ognuno con la sua fermata

1. **Navigazione libera** (`?prova`): scegli «Timoniere» o «Prodiere» e parti. **È il via che chiedo adesso.**
2. **Allenamento coi rivali:** il timoniere usa la guida dei rivali sulla tua barca. Esiste già come pilota dei collaudi, ma va adattata perché aspetti la tua risposta. Proposta a parte, dopo che hai giocato il pezzo 1.
3. **Carriera**, con le offerte da prodiere: dopo, e la carriera è ferma finché non la giochi.

## 6. Criteri del pezzo 1 (soglie: attese nostre, scritte prima)

Semi 1-20 per scegliere, 101-120 di conferma, a 6, 10 e 14 nodi: 60 giri per gruppo.

| # | Cosa | Soglia |
|---|---|---|
| T1 | Timoniere con equipaggio tutto automatico | 60 giri finiti su 60, al più 1 scuffia, nessuna virata fallita |
| T2 | Bolina del timoniere | strada verso il vento almeno il 95% della migliore della barca allo stesso vento |
| T3 | Prodiere-robot che copia l'automatico | tempo del giro entro l'1% |
| T4 | Conta quello che fai: fiocco e peso mai toccati | giro più lento di almeno il 5% a 10 nodi e l'8% a 14 |
| T5 | È giocabile: robot che preme i tasti veri con 0,7 s di ritardo | nessuna scuffia a 6 e 10 nodi, al più 3 su 20 a 14; tempo entro il 5% dell'automatico |
| T6 | Passare il fiocco 3 s tardi in virata | si perde strada in almeno 18 virate su 20, senza scuffie in più fino a 10 nodi |
| T7 | Da timoniere non cambia niente | Deriva, Fiocco e rivali identici al bit in 6 regate intere; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` verdi |
| T8 | Pagina vera, tasti veri, con e senza `#collaudo`, Chromium e Firefox | pannello a 1360x650 senza pixel in più, nessun errore, nessun consiglio che parla di timone |

Per ogni criterio il collaudo scrive anche quante prove ha contato davvero. Prima di pubblicare, un revisore indipendente.

**Se T5 non passa** la prima leva è la velocità con cui ti sposti, dichiarandolo; la quota 0,7 non si tocca per far tornare il numero.

## 7. Rischi

- **Troppo difficile** nelle raffiche al traverso (§2). Lo misura T5, ma solo la tua prova dice se è bello.
- **Noia in poppa:** non la risolvo qui. Lo spinnaker non c'è e il gennaker è della terza barca.
- **Timoniere che sembra stupido:** è il motivo per partire senza rivali.
- **Moviola e disegno** leggono il peso unico di oggi: devono leggere anche il tuo, se no il velista disegnato sta in un posto diverso da quello vero.
- **Il registratore** non scrive peso e scotta del fiocco: nel pezzo 1 non serve, prima del pezzo 2 sì.

## 8. Esito del pezzo 1 (1.5.10, 31 dicembre 2026)

`tests/collaudo_prodiere.py`, 20 giri per vento e per gruppo di semi.

| # | Semi 1-20 | Semi 101-120 | Passa |
|---|---|---|---|
| T1 timoniere | 60 giri su 60, 0 scuffie, 0 manovre fallite | uguale | sì |
| T2 bolina, 6/10/14 nodi | 97,1 / 99,3 / 97,9% | 97,3 / 99,4 / 97,9% | sì |
| T3 robot che copia | al più +0,01% | al più +0,32% | sì |
| T4 mani ferme | +4,8 / +7,9 / +20,8% | +5,4 / +7,6 / +25,0% | sì (a 6 nodi nessuna soglia) |
| T5 tasti con 0,7 s, giri con scuffia | 0 / 0 / 2 su 20; tempo al più +2,4% | 0 / 0 / 1; +3,5% | sì |
| T6 fiocco 3 s tardi | strada persa in 60 prime virate su 60: 0,7 / 1,2 / 1,7 m | 60 su 60: 0,8 / 1,2 / 1,8 m | sì |
| T7 | 6 regate col pilota (900 s ognuna, fermate lì: il pilota non era ancora arrivato) e 3 navigazioni da timoniere identiche al bit alla 1.5.9; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` verdi | | sì |
| T8 | Chromium e Firefox, con e senza `#collaudo` | | sì |

Tutti e due i gruppi sono misurati col codice finale.

**Cosa non convince:**

- **Il robot di T5 l'ho cambiato dopo averlo visto fallire.** Il primo teneva premuti i tasti e si rovesciava quasi sempre; quello finale muove il peso a colpetti e va al centro al «Viro!». Il gioco non è cambiato. Chi muove il peso di scatto si rovescia.
- **A 15 nodi i consigli del pannello non bastano:** un robot che fa solo quello che leggono (T9, aggiunto dopo la revisione) si rovescia in 13 giri su 20 sui semi 1-20 e in 16 su 20 sui 101-120. A 6 nodi mai, a 10 una volta su 20 nella conferma. Provate tre varianti dei testi, poi mi sono fermato. Il robot di T5, che dosa meglio il peso, a 15 nodi con raffiche forti si rovescia in 3 giri su 20.
- **Passare il fiocco tardi costa poco:** 1-2 metri per 3 secondi.
- **T3 è quasi un'identità:** prova che i segni sono giusti, non che si giochi bene.

**Revisione indipendente: cinque difetti veri, corretti.** Il consiglio di passare subito dall'altra parte rovesciava la barca in virata; «preparati a sporgerti» usciva anche in poppa; dopo due virate senza passare il fiocco questo finiva dal lato sbagliato; F dopo «Pronti!» saltava il passaggio del fiocco; col vento cambiato dalle impostazioni il timoniere virava senza chiedere. Sono i casi di T9 e T10.

**Aggiunto su domanda di Ale** («Che intenzioni ha?»): il pannello scrive dove va il timoniere e cosa vuole fare.

**Errore trovato da Ale il 31 dicembre, corretto nella 1.5.11: il timoniere non girava le boe** («non le gira ma ci passa sotto»). Nella 1.5.10: 0 su 150. Gli bastava arrivare a 16 metri. T1 diceva «giri finiti 60 su 60» perche' contava le boe con la stessa regola. Adesso `collaudo_boe_prodiere.py` guarda la scia: 90 su 90 lasciate a sinistra, mai a meno di 6 metri (6, 10 e 14 nodi, 3 semi).
