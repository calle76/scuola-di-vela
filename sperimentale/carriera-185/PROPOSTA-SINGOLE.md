# Regate singole con un perché (voce 185, dopo le partite di carta)

Proposta del 13 dicembre 2026, sera (fermata 1), **riscritta dopo due risposte di Ale**. Cambia `corto.js` e quindi il prototipo; niente codice prima del via.

## Cosa ha detto Ale

1. «Se si trova il loro senso vanno bene. Sono un evento che mostra il livello successivo, che accelera l'entrata al livello successivo, che può produrre un errore in più abbandonando quello che stai facendo… se voglio passare prima al Fiocco devo osare… deve avere il suo perché e devo valutare. Non sono interessato, se sono nella stagione del Fiocco, a una proposta per una regata nel Fiocco… ma può inserirsi senza disturbare e farmi fare esperienza nell'altro ruolo.»
2. Sulla prima stesura (prova, prestito, esperienza nell'altro ruolo): «alla fine hanno tutte la valenza della 4» (il rimedio). **Vero:** nei numeri finivano tutte nella reputazione.
3. Sulla seconda (porta, albo, pratica): «non pratica, ma le altre proposte anche con ruolo annesso: non solo porta o albo, ma "finalmente faccio l'altro ruolo… ok, ce l'avrò nel curriculum"».

## Cosa c'è oggi in `corto.js`

| Tipo | Oggi | Il suo perché |
|---|---|---|
| prova | barca sopra, ruolo a caso, anche su una tappa | debole: anche arrivando primo cambia solo un po' la reputazione |
| prestito | da prodiere su qualunque barca diversa, anche quella sotto | nessuno verso il basso |
| trofeo | dove la reputazione è più alta | nessuno chiaro: non dà titoli |
| rimedio | stessa barca e stesso ruolo della stagione, fino a 4 all'anno | nessuno: è la stagione stessa |

## La proposta: due inviti, ognuno con un ruolo

Ogni invito ha **una barca e un ruolo**, e tre conseguenze dette prima di scegliere:

| Invito | Cosa apre | Il ruolo | Il rischio |
|---|---|---|---|
| **Porta:** prova sulla barca sopra | fra i primi 2 su 6 → l'anno dopo l'offerta su quella barca, **in quel ruolo**, arriva di sicuro | timoniere o prodiere; se non l'hai mai fatto, è la prima volta | può cadere nel giorno di una tappa: perdi posti, e sulla barca tua molli |
| **Albo:** trofeo sulla barca della stagione, **nell'altro ruolo** quando c'è (Fiocco e Gennaker; in Deriva da timoniere) | vincerlo va nell'albo e nel curriculum | l'altro ruolo, senza lasciare la stagione | nessuno: mai nel giorno di una tappa |

Spariscono: rimedio, prestito verso il basso, trofeo sulla barca sotto. Il prestito verso l'alto diventa una «porta» da prodiere.

**Il ruolo nel curriculum («ce l'avrò nel curriculum»):** una riga nuova, **Esperienza**, con le barche e i ruoli corsi almeno una volta, e i trofei vinti («Fiocco: timoniere 3 stagioni, prodiere 1 regata; trofei: 1»). Conseguenza nei numeri: chi ti cerca in un ruolo **che hai già corso** almeno una volta su quella barca ti considera di più.

## Costanti nuove (ipotesi di Claude)

| Costante | Valore | Perché |
|---|---|---|
| porta: fra i primi 2 → offerta sicura l'anno dopo | sì, stessa barca e ruolo | è il premio dell'osare, come «notato» dopo un titolo |
| porta: frequenza | come la prova di oggi (0,5 all'anno, con visibilità ≥ 30) più il prestito verso l'alto di oggi (0,3) | non cambia quante porte si aprono, cambia cosa danno |
| albo: frequenza | 0,4 all'anno, come il trofeo di oggi, in una finestra senza tappa (1, 3, 5, 6, 8, 10) | |
| ruolo già corso su quella barca | +5 alla visibilità per le offerte in quel ruolo | piccolo: deve contare, non decidere. S6 controlla che non sposti troppo |

## Criteri (soglie scritte prima; semi 1-200, conferma 201-400 e 401-600)

| | Criterio | Soglia |
|---|---|---|
| S1 | nessuna singola sulla barca della stagione nello stesso ruolo; nessuna sulla barca sotto; nessun albo nel giorno di una tappa | 0, e il controllo conta le singole guardate (più di 0 per tipo) |
| S2 | **osare rende:** medio che prende le porte anche sulle tappe contro medio che le prende solo senza tappe (stessi semi); anno della prima stagione sul Fiocco, mediana | chi osa arriva almeno 1 anno prima |
| S3 | **osare costa:** stessi profili, finali sulla Deriva prima di salire | chi osa ne ha meno (media) |
| S4 | **osare non è sempre giusto:** porte nel giorno di una tappa finite oltre il 2° posto | almeno il 40% |
| S5 | **l'altro ruolo arriva:** carriere di bravi e medi con almeno una regata nell'altro ruolo su Fiocco o Gennaker | almeno il 50% |
| S6 | l'anno resta corto e la carriera regge: singole all'anno fra 0,5 e 1,5; dei K1-K10 di `MODELLO-CORTO.md` nessuno di quelli che passano oggi smette di passare | come detto; i numeri cambiati si riportano |

## Rischi

- Togliere il rimedio (circa 5 per carriera) cambia tutti i numeri: per questo S6.
- L'offerta sicura dopo una porta può far salire troppo il medio (K3b: titolo sul Gennaker ≤ 10%).
- S2-S4 confrontano profili robot: dicono se il premio e il rischio esistono, non se la scelta è interessante. Quello lo dice Ale giocando di nuovo.
- Nel prototipo, il «+5 per il ruolo già corso» non si vede: si vede solo la riga Esperienza. Se Ale vuole sentirlo, l'invito potrà dire «ti cercano anche perché hai già fatto il prodiere».

## Esito (13 dicembre 2026, sera, dopo il via di Ale: «si»)

In `corto.js` dietro l'interruttore `singole: 2` (spento: uscita identica al bit a prima, controllata sui semi 201-400). Misura: `singole.js` (`singole-griglia-1-200.txt`, `singole-conferma-201-400.txt`). Il prototipo di carta **non** è ancora cambiato.

| | Semi 1-200 | Semi 201-400 | |
|---|---|---|---|
| S1 senza perché | 0 (porte 15 567, albo 16 852) | 0 | passa |
| S2 osare rende (anno della prima stagione sopra la Deriva, mediana, medio ambizioso) | osa 5, non osa 4 | 4 e 4 | **no** |
| S3 osare costa (finali in Deriva prima di salire) | 1,13 contro 1,61 | 1,03 contro 1,43 | passa |
| S4 osare non sempre giusto (porte sulle tappe finite oltre il 2°) | 83,7% | 81,2% | passa |
| S5 l'altro ruolo arriva | 93,5% | 93,7% | passa |
| S6 anno corto e K | 0,68 singole all'anno; nessun K perso | uguale | passa |

**S2 non passa, su tutti e due i gruppi.** Perché (guardato dopo, informazione):
- il medio sale comunque intorno al 4° anno con le offerte delle squadre; le porte sulle tappe si aggiungono a quelle che arrivano nei giorni liberi (6 finestre su 10), che anche chi non osa prende. Osare raddoppia le porte andate bene (1,01 contro 0,53 per carriera) ma anticipa la salita di 0,1 anni in media;
- **difetto della misura, dichiarato dopo aver visto i numeri:** l'ambizioso vuole prima il timone, e rifiuta 167 porte aperte su 202 quando sono da prodiere. Con l'audace (qualunque ruolo) le porte aperte si usano 82 volte su 123, ma osare anticipa sempre di poco (mediana 3 contro 3; media 3,04 contro 3,09). La soglia e il profilo ufficiale non cambiano: S2 resta «no».
- Vincere una porta è difficile per un medio (83% delle volte va male): il rischio c'è, il premio quasi no.

Il premio dell'osare oggi non c'è nei numeri: c'è il costo (S3), il rischio (S4), non il guadagno. Strade in fondo al rapporto in chat; decide Ale.

## Strada 1 (Ale: «scelgo la 1»), misurata il 13 dicembre sera

Interruttori nuovi in `corto.js`, spenti di base (uscita identica al bit, controllata): `peso_sotto` (quanto contano i risultati sulla barca sotto per le squadre della barca sopra; oggi 0,8) e `notato_rep` (la reputazione sulla barca sotto che fa chiamare al timone; oggi 80). Semi 1-200 (`singole-ps0.6-…`, `singole-ps0.5-…`).

| Prova | Medio ambizioso, prima stagione sopra la Deriva (mediana) osa / non osa | Esito S2 |
|---|---|---|
| peso 0,6 | 5 / 5 | no |
| peso 0,5 | 5 / 5 | no |
| peso 0,6 e notato solo col titolo (informazione) | 6 / 5 | no |
| audace e curioso (informazione), peso 0,6 | 4 / 4 (media 3,88 / 3,96) | no |

S1 e S3-S6 passano in tutte e due. **Perché la strada 1 non basta:** rallenta la salita di tutti allo stesso modo. Chi osa guadagna solo dalle porte nel giorno di una tappa: circa **2 in tutta la carriera** (368 su 200 carriere col peso 0,6), e un medio ne vince **1 su 6** (62 su 368). In media un terzo di porta riuscita per carriera: non può anticipare di un anno la mediana. Il conto è aritmetico, non un difetto del codice.

## Forma scelta (Ale: «ok» alla prova di strada 1 + porta ogni anno + podio), 13 dicembre sera

Provate sei combinazioni (semi 1-200 e 201-400). **Difetto della misura, dichiarato dopo aver visto i numeri:** il 70% delle porte riuscite è da prodiere e l'ambizioso le rifiuta (128 usate su 719); S2 si misura col medio **audace** (il criterio scritto diceva «medio», senza profilo). Con l'audace passa una sola combinazione su tutti e due i gruppi: **porte solo nel giorno di una tappa, la barca sotto conta 0,6 per le squadre, porta ogni anno, premio al podio (primi 3)**. Scelta dopo aver visto i numeri, quindi confermata su **semi 401-600 mai guardati** (`singole-scelta-audace-401-600.txt`): **S1-S6 passano tutti**; S2 3 contro 4 (anche l'ambizioso: 4 contro 5, che sui semi 1-200 era 5 contro 5).

Effetti sulla carriera (401-600, prima → dopo), nessun K perso:
- mollate per carriera 0,25 → **0,67**; K10 (3 anni di fila sotto 70 di affidabilità) 0,6% → **7,1%** (soglia 10%): osare sulla barca tua è mollare;
- K1 bravi in finale sul Gennaker 86,4% → 69,5% (soglia 50%); K3 medio in finale sul Fiocco 45,3% → 32,1% (soglia 20%); K7 57,4% → 45,0% (già fuori);
- regate singole all'anno 1,04 → 0,63.

Nel prototipo (`carta.js`, `CFG`): P1 4800/4800 con la forma nuova, e 2400/2400 con gli interruttori spenti; P2-P4 passano (anni con una scelta vera: bravo 91,5%, medio 89,9%); P5 in Chromium e Firefox. Curriculum con «Esperienza» (barche e ruoli corsi) e «Trofei».

## La fortuna diventa una regata (Ale, 13 dicembre sera)
Ale, al primo anno, ha preso la fortuna ed è finito una stagione intera sul Fiocco senza aver mai corso: «dovrebbe arrivare una regata come proposta per farmi notare per l'anno dopo, non una stagione nel Fiocco»; «un conto è UNA regata». Interruttore `fortuna_singola`: la fortuna è una regata sola sulla barca sopra, mai nel giorno di una tappa; fra i primi 3 su 6, il posto lassù l'anno dopo (come la porta). Semi 601-800, mai guardati (`singole-fortuna-audace-601-800.txt`): S1-S6 passano (S2: osa 4, non osa 5); nessun K perso; mollate per carriera 0,70, K10 6,5%. Prototipo: P1 4800/4800, P2-P5 passano.

## Una porta all'anno, promessa incerta (Ale, 13 dicembre sera)
Nella partita di Ale tre porte vinte sparivano in silenzio: per prenderle aveva mollato, e chi molla non riceve offerte. Ale: «se ho la reputazione ai minimi anche vincere una porta potrebbe rivelarsi controproducente. Potrebbe.» Interruttori `una_porta` (al massimo una porta all'anno) e `porta_affid` (con l'affidabilità sotto 70 la promessa vale con probabilità affidabilità/100: ipotesi di Claude). L'invito avvisa prima, il diario dice sempre se la promessa vale o no. Semi 801-1000, mai guardati (`singole-promessa-audace-801-1000.txt`): S1-S6 passano (S2: osa 4, non osa 5); nessun K perso; mollate per carriera 0,62, K10 4,9%. Prototipo: P1 4800/4800, P2-P5 passano.

## Revisione indipendente (14 dicembre 2026, notte; agente che non aveva visto il lavoro, nessun file cambiato)

**Regge:** spento identico al bit (2400 carriere su 2400, semi 401-500, contro la 356e939); i file `singole-promessa-…` e `singole-fortuna-…` si rifanno identici con la `CFG` della carta, quindi la forma confermata è quella del prototipo; P1 4800/4800 sui semi 1-200; regole uguali in `corto.js` e `carta.js`; sulle offerte (semi 801-1000) 0 porte fuori dalle tappe, 0 anni con due porte; promessa incerta che lavora (702 incerte, 346 negate). **S2 con la forma finale non dipende più dal profilo:** audace 4 contro 5, ambizioso 5 contro 6, su 1-200, 201-400 e 801-1000. K «nessuno perso» vero in tutti i file.

**Da decidere o correggere prima del gioco:**
1. **La fortuna va sopra la barca più alta mai corsa, non sopra la stagione** (`corto.js` e `carta.js`, `top + 1`; scelta di una revisione precedente, quando la fortuna era una stagione). Semi 801-1000: 1416 fortune su 4438 (32%) sono sul Gennaker mentre la stagione è in Deriva; 255 sul podio, 60 carriere passate dalla Deriva al Gennaker. `CARRIERA.md` dice «barca sopra». **Decide Ale** quale delle due.
2. **L'avviso della promessa incerta non c'è sempre:** compare solo con una barca tua sopra la Deriva, mai nella fortuna; 335 promesse incerte su 702 senza avviso. Al contrario avvisa anche quando una sola mollata lascia la promessa sicura.
3. **K8 peggiora e non era detto:** coppie di profili con le stesse stagioni nei primi 4 anni 46,0 → 61,5% (semi 801-1000; bravo 25,1 → 34,9, scarso 68,9 → 89,1), soprattutto per `fortuna_singola`. Anche K4 (scarso sul Gennaker 4,6 → 0,8%) e K1 (88,5 → 78,4%). K8 era già «no», ma va contro «diversa a ogni partita».

**Piccoli:** S4 conta «oltre il 2°» ma il premio è il podio (oltre il 3°: 67,1%, passa); due singole nella stessa finestra, se ne corre una (301 su 48 000 anni); porta vinta nell'ultimo anno (425 casi) senza un anno dopo: nel gioco col ritiro libero serve una regola; le sei combinazioni da cui è stata scelta la forma non hanno file d'uscita salvati.

**Misure deboli, esito confermato:** S3 cala da solo se si sale prima; rifatto per anno di Deriva il costo resta (audace 0,106 contro 0,486 finali per anno). S2 confronta «porte sì» con «porte mai»: chi non osa sale circa un anno più tardi di prima (da 4 a 5-6), scelta di disegno da far vedere ad Ale. S1 guarda le singole prese, non le offerte.

## Le decisioni del 14 dicembre nella carta (scritto prima di misurare, 14 dic)

Tre regole nuove, tutte dietro interruttori spenti di base (spenti: uscita identica al bit a oggi).

1. **Fortuna coi meriti** (`fortuna_meriti: 55`). La fortuna resta sopra la barca più alta mai corsa; ma se quella è **due barche sopra la stagione** (Gennaker stando in Deriva) serve un merito sulla barca in mezzo (il Fiocco): una finale corsa lì, oppure la reputazione migliore lì almeno 55 (la fascia «buona» del curriculum della carta). Senza merito la fortuna è sulla barca subito sopra la stagione. 55 è un'ipotesi di Claude, scelta prima di misurare.
2. **Singole verso il basso con un perché** (`giu: 0.3`). A chi corre la stagione sul Fiocco o sul Gennaker, con probabilità 0,3 all'anno (ipotesi, come il prestito di prima), arriva un invito sulla barca subito sotto, in un giorno libero (mai una tappa né la finale, mai nella finestra di un'altra singola). Due perché, mai tutti e due:
   - **richiesta** della tua squadra o sponsor, se la barca della stagione è tua: se la corri, quest'anno una stagione fra gli ultimi 3 non conta per perdere il posto («conta per il rinnovo»);
   - **consiglio** del Coach, se la barca non è tua: è un trofeo; vincerlo va nell'albo e nel curriculum (dove sei più forte dei rivali, si vince più spesso).
3. **Avviso della promessa giusto** (punto 2 della revisione, solo testi della carta): su ogni porta e ogni fortuna l'avviso «la promessa potrebbe non valere» compare **se e solo se** l'affidabilità prevista a inizio anno dopo, contando anche la mollata di questa scelta, è sotto 70. Due testi: «già adesso» (affidabilità bassa comunque) e «se molli per questa».

Il punto 3 della revisione (K8 peggiorato) non si corregge qui: si misura quanto viene da ogni interruttore e si riporta ad Ale.

### Criteri (soglie scritte prima; semi 1-200, conferma 201-400 e 1001-1200 mai guardati)

| | Criterio | Soglia |
|---|---|---|
| M1 | nessuna fortuna sul Gennaker con la stagione in Deriva senza merito sul Fiocco | 0, e contate quelle con merito (più di 0) |
| B1 | singole verso il basso: mai su una tappa o sulla finale, sempre sulla barca subito sotto, richiesta solo con la barca tua, consiglio solo senza | 0 sbagliate, più di 0 per tipo |
| B2 | il perché esiste: consiglio vinto (1° su 6) da bravi e medi; richiesta che salva il posto | consiglio ≥ 25% (a caso sarebbe 16,7%); posti salvati più di 0 |
| B3 | l'anno resta corto e la carriera regge: singole all'anno fra 0,5 e 1,5; S1-S6 passano ancora (S1 accetta i due tipi nuovi); nessun K che passa oggi smette | come detto |
| A1 | avviso della promessa nella carta (profilo «caso», 3 talenti) | 0 avvisi sbagliati (mancanti o di troppo), più di 0 sia con avviso sia senza |
| P | carta: P1 4800/4800 con la `CFG` nuova; P2 testi dei tipi nuovi non vuoti e visti; P5 Chromium e Firefox | come in `PROPOSTA-CARTA.md` |

**Cambio dichiarato prima della misura vera (14 dic):** su un controllo di 20 semi la regola scritta sopra non dava **nessun consiglio** (0 su 452 inviti): nel modello chi corre sul Fiocco o sul Gennaker ha quasi sempre la barca «sua». Nuova regola: con la barca tua, metà degli inviti sono richieste e metà consigli (ipotesi di Claude); senza barca tua, solo consigli. Soglie invariate.

### Esito (14 dicembre 2026, mattina)

Interruttori `fortuna_meriti: 55` e `giu: 0.3` in `corto.js` e `carta.js` (spenti: 9600 carriere su 9600 identiche al bit a prima, semi 201-400, forma del 13 dic e base); accesi nella `CFG` della carta. Misure: `decisioni14.js`, `singole.js`, `avviso_carta.js`, `k8.js`; uscite `dec14-*.txt`.

| | Semi 1-200 | 201-400 | 1001-1200 (mai guardati) | |
|---|---|---|---|---|
| M1 fortuna sul Gennaker dalla Deriva senza merito | 0 (35 con merito) | 0 (23) | 0 (37) | passa |
| B1 verso il basso fuori regola | 0 (richieste 2451, consigli 2361) | 0 | 0 | passa |
| B2 consigli vinti da bravi e medi; posti salvati | 44,7%; 403 | 45,0%; 372 | 41,6%; 356 | passa |
| B3 S1-S6, singole all'anno, K persi | tutti passano; 0,77; nessuno | 0,79; nessuno | 0,78; nessuno | passa |
| A1 avvisi sbagliati (profilo caso) | 0 su 2526 (prima: 26 mancanti, 363 di troppo) | 0 su 2571 | 0 su 2545 | passa |
| P1-P4 carta | P1 4800/4800, mutante trovato; P2 tipi nuovi letti (richiesta 2583, consiglio 2482, posto salvato 403); P3 mediana 4; P4 bravo 90,0% | | | passa |
| P5 pagina | Chromium e Firefox: 200 anni su 200, 0 errori, 0 pixel fuori (picco 39 °C) | | | passa |

Effetti (semi 1001-1200, forma del 13 dic → oggi): fortune sul Gennaker stando in Deriva da circa 1 su 3 a 37 su 5613; trofei per carriera dei bravi e medi 0,93 → 1,18; singole all'anno 0,67 → 0,78; S5 (l'altro ruolo) 79,2 → 84,9%; K1 78,1 → 77,5%; K10 5,4 → 5,6%. Bravi: 1,55 trofei per carriera.

**Punto 3 della revisione (K8), scomposto** (`dec14-k8-801-1000.txt`): prima delle singole 46,0%; con porte e podio 48,0%; **con la fortuna come regata 59,9%**; una porta e promessa incerta 61,5%; fortuna coi meriti 61,5%; verso il basso 61,3%. Il peggioramento viene quasi tutto dalla decisione «la fortuna è una regata, non una stagione» (Ale, 13 dic): prima la fortuna cambiava la stagione, ora la cambia solo l'anno dopo e solo se va bene. Non si corregge qui: è il prezzo di quella scelta, da far vedere ad Ale.

**Cosa non convince:**
- la regola del perché è stata cambiata dopo un controllo di 20 semi (scritto sopra, prima della misura vera);
- il consiglio si vince spesso (42-45%): la barca sotto è davvero più facile, ma per un bravo diventa un trofeo quasi sicuro ogni tre anni. Va bene come «perché»; se giocando sembra regalato, si abbassa la frequenza;
- i posti salvati dalla richiesta sono pochi (0,02-0,14 per carriera): il perché esiste, ma si sente di rado;
- A1 conta le mollate venute dopo l'invito a parte: con una porta all'anno e le altre singole fuori dalle tappe non ce ne sono (0), quindi il caso non è provato.

## Fortuna di stagione coi requisiti (Ale, 14 dicembre; scritto prima di misurare)

**Regola (interruttore `fortuna_stagione`).** Quando arriva la fortuna (come oggi, 0,15 all'anno), se la barca della stagione scorsa è la Deriva da almeno 2 stagioni (quindi dal 3° anno), o il Fiocco da almeno 1 (dal 2° anno lassù), **e** c'è un merito, la fortuna è **un'offerta di stagione** sulla barca subito sopra. Il merito: un titolo vinto sulla barca dove sei, **oppure esperienza sulla barca sopra** (almeno una regata corsa lassù: porta, fortuna di una regata, prestito). Senza requisiti, la fortuna resta una regata sola, come oggi. Non è automatica: la probabilità resta 0,15. Scelte di Claude: «esperienza» = almeno una regata; il titolo vale, la finale da sola no.

| | Criterio | Soglia |
|---|---|---|
| F1 | nessuna fortuna di stagione senza requisiti (prima del 3° anno in Deriva, prima del 2° sul Fiocco, senza merito) | 0, e contate quelle date (più di 0), sia per titolo sia per esperienza |
| F2 | non automatica: negli anni con i requisiti, quota con l'offerta | al più il 25% |
| F3 | le carriere si somigliano meno: K8 | sotto il 61,3% di oggi (semi 801-1000) |
| F4 | il resto regge: M1, B1, B2, S1-S6, nessun K perso, P1-P5 | come prima |

Semi 1-200, conferma 1201-1400 (mai guardati); K8 su 801-1000 come la scomposizione.

### Esito (14 dicembre, mattina)

| | Semi 1-200 | 1201-1400 (mai guardati) | |
|---|---|---|---|
| F1 senza requisiti | 0 su 2942 (per titolo 710, per esperienza 2232; prese 1306) | 0 su 3141 (683, 2458; 1353) | passa |
| F2 negli anni coi requisiti | 13,6% | 14,6% | passa |
| F3 K8 (semi 801-1000) | 61,3% → **57,6%** (bravo 34,8, medio 56,0, scarso 82,0) | | passa, di poco |
| F4 S1-S6, M1, B1, B2, K | tutti passano, nessun K perso; K4 scarso sul Gennaker 0,6 → 1,5% | uguale | passa |
| carta | P1 4800/4800 (mutante trovato), P2-P4 passano, A1 0 errori | | passa |

Spenta: 9600 carriere su 9600 identiche. Accesa nella `CFG` della carta. **Non convince:** le carriere si somigliano ancora molto (lo scarso resta in Deriva quasi sempre, ed è voluto); F1 controlla il titolo e gli anni dall'esterno, l'esperienza solo dall'interno (`R.fs`). Uscite `fs14-*.txt`.

## Sostituzione a metà stagione (Ale, 14 dicembre; scritto prima del codice)

Ale: «a metà stagione del terzo anno in Deriva, con passaggi e prove nel Fiocco, arriva "un marinaio si ritira a metà stagione, vuoi sostituirlo?": vorrebbe dire abbandonare a metà la stagione della Deriva e andare a metà stagione del Fiocco, con la conseguente situazione in classifica e conseguenze sulla mia credibilità»; «e può accadere se sono nel Fiocco per il passaggio al Gennaker».

**Regola (interruttore `sostituzione: 0.15`, scelte di Claude):**
- **Quando:** fra la 2ª e la 3ª tappa (finestra 5), con probabilità 0,15 all'anno, con gli stessi requisiti della fortuna di stagione: dal 3° anno in Deriva o dal 2° sul Fiocco (stagioni **già finite** su quella barca: 2 e 1), e un merito (un titolo lì, o almeno una regata corsa sulla barca sopra). Mai se la barca sopra è già tua.
- **Se accetti:**
  - **sulla barca sopra** prendi il posto di chi si ritira, nel suo ruolo (a sorte), **con i suoi punti**: sono barche a due, la barca resta in classifica e cambia l'equipaggio. Corri la 3ª e la 4ª tappa e, se ci arrivi, la finale; la barca diventa tua;
  - **sulla Deriva (o sul Fiocco) lasci la stagione:** le tappe che mancano valgono come saltate (5 punti ciascuna), la classifica finisce senza di te in acqua; il posto finale si scrive;
  - **credibilità:** lasciare a metà conta come **una mollata** (−25 di affidabilità, anche se la barca lasciata era quella del circolo); se la barca lasciata era tua, la perdi.
- **Se rifiuti:** niente.
- Robot: audace, ambizioso e curioso accettano; caso a metà; gli altri no.

| | Criterio | Soglia |
|---|---|---|
| X1 | mai senza requisiti, mai fuori dalla finestra 5 | 0; contate offerte e accettate (più di 0), da Deriva e da Fiocco |
| X2 | le conseguenze ci sono: chi accetta ha la mollata nell'anno e un posto finale sulla barca lasciata; la classifica di arrivo parte dai punti di chi si ritira | 100% dei casi accettati |
| X3 | la stagione sopra si finisce: posto finale sulla barca nuova; finale corsa se fra i primi 6 | 100% |
| X4 | non automatica | negli anni coi requisiti, offerte ≤ 25% |
| X5 | il resto regge: S1-S6, M1, B1, B2, F1, F2, nessun K perso; carta P1-P5 con la fermata nuova | come prima |

Semi 1-200 e conferma 1401-1600 (mai guardati).

### Esito della sostituzione (14 dicembre)

- **Spenta è identica al bit:** 9600 carriere su 9600.
- **X1-X4 passano** su 1-200 e 1401-1600:
  - offerte 2914 e 2882 (dalla Deriva 2338 e 2259, dal Fiocco 576 e 623), accettate 1358 e 1339, senza requisiti 0;
  - tutte le accettate hanno mollata, posto sulla barca lasciata e punti presi; posto medio sulla barca lasciata 15,1-15,2, all'arrivo lassù 8,3-8,6;
  - stagione finita sulla barca nuova sempre, finali corse lassù 367 e 269;
  - offerta nel 14,9% e 14,5% degli anni coi requisiti (soglia 25%).
- **Correzione della regola dopo la prima misura (dichiarata):** con la sostituzione accesa S1, S6, B1 non passavano più (373 singole «senza perché», 63 fuori regola). Causa: le singole dell'anno si mettono in calendario a inizio stagione, e dopo il cambio restavano quelle pensate per la barca lasciata (per esempio un invito sul Fiocco quando ormai corri sul Fiocco). Ora chi accetta perde gli inviti già in calendario per il resto dell'anno: entri in una squadra a metà stagione. Dopo la correzione S1, B1 passano (0 e 0).
- **Metro adattato (dichiarato):** A1 non riconosceva come mollata la frase nuova «Lasci a metà la stagione» (4 avvisi «mancanti»); ora la conta. Dopo: 0 mancanti, 0 di troppo.
- **Passano:** M1, B1, B2, S1-S5, carta P1-P4 sui due gruppi, A1.
- **Non passa, riportato così: S6 sui semi di conferma.** K10 (carriere con 3 anni di fila sotto 70 di affidabilità) vale 10,5%, soglia 10%; sui semi 1-200 è 10,0%, al limite. Prima della sostituzione era 7,1%. Le mollate per carriera vanno da 0,67 a 0,91: ogni sostituzione accettata è una mollata, e i robot audaci, ambiziosi e curiosi accettano sempre. **Da decidere (Ale):** si tiene così (sostituire costa caro), o la sostituzione costa mezza mollata (−12 invece di −25), o i robot accettano meno.
- **K8:** 57,6% → 55,7%. Per talento: bravo 34,8%, medio 54,5%, scarso 77,7%.
- **P5 passa** in Chromium e Firefox (200 anni, 0 errori, picco 36 °C); il collaudo ora conta le sostituzioni viste: 17 in Chromium.

## Eventi dell'anno: uno o due, ogni anno diversi; il compagno (fermata 1, 14 dicembre)

Ale, 14 dic: «un evento o due all'anno bastano: dà più varietà e meno regate da fare. Ogni anno hai un'occasione diversa: può aprire una porta, dare qualcosa al curriculum o accontentare sponsor o club per farti riconfermare»; «ci sta anche di correre con uno più bravo in barca: accumuli esperienza e il circolo vuole proporti al Fiocco, o uno sponsor per il Gennaker».

**Com'è oggi** (200 carriere a scelte casuali per talento, `corto.js` con tutto acceso): anni con 0/1/2/3 eventi 11-15% / 45-49% / 32-34% / 4-7%; quasi metà degli eventi sono porte, un quarto albo; un anno su quattro ha gli stessi tipi dell'anno prima (21-31%).

**Tre regole nuove (interruttori, scelte di Claude dove non c'è fonte):**

1. **Uno o due all'anno, diversi** (`eventi: 1`). Si preparano i candidati come oggi (porte, albo, fortuna, richiesta, consiglio, sostituzione, più i due nuovi qui sotto), poi: se non ce n'è nessuno se ne aggiunge uno di riserva (l'albo sulla barca della stagione, che c'è sempre); se ce ne sono più di due se ne tengono due a sorte, **preferendo i tipi che l'anno prima non c'erano**. Il «rimedio» (a metà stagione, se vai male) resta fuori dal conto: è una risposta a come va la stagione, non un'occasione.
2. **Un campione ti vuole a bordo** (`campione: 0.2`, idea di Ale). Un timoniere fra i migliori della barca sopra (Fiocco se sei in Deriva, Gennaker se sei sul Fiocco) ti chiama per una regata singola, da prodiere. Requisiti: almeno una stagione finita sulla barca della stagione. In barca il compagno è **il più bravo di quel campionato** (oggi il compagno è la media). Conta come esperienza sulla barca sopra. **Se finisci nei primi 3 su 6**, l'anno dopo con probabilità 0,6 arriva l'offerta di una stagione lassù: dal circolo per il Fiocco, da uno sponsor per il Gennaker. Non è automatica, e rispetta i tempi decisi: chiamata dal 2° anno in Deriva, offerta dal 3°.
3. **Il compagno non c'è** (`assente: 0.1`, solo nelle stagioni su barche a due). Prima di una tappa il compagno è malato o impegnato: corri con un sostituto (il 25° percentile del campionato invece della media) o salti la tappa (5 punti). Da timoniere il compagno pesa un quarto (ipotesi: oggi da timoniere il modello non lo guarda).

**Criteri (soglie nostre, scritte prima di misurare):**

| | Criterio | Soglia |
|---|---|---|
| R1 | anni con uno o due eventi | 100% dal 2° anno, contati gli anni guardati (più di 0); nel 1° anno al massimo uno |
| R2 | anni con gli stessi tipi dell'anno prima (fra anni con eventi) | ≤ 10% (oggi 21-31%) |
| R3 | nessun tipo oltre il 35% di tutti gli eventi | oggi porta circa 50% |
| C1 | campione: chiamate e offerte dopo contate (più di 0); offerta di stagione senza un buon risultato, o prima dei tempi, 0 | 0 |
| C2 | col campione si va meglio: posto medio nelle sue regate almeno mezzo posto migliore delle porte | 0,5 posti |
| C3 | compagno assente solo su barche a due; col sostituto la tappa va peggio in media | 0 casi fuori; peggio di più di 0 |
| C4 | il resto regge: S1-S5, M1, B1-B2, X1-X4, F1, A1, carta P1-P5; regate all'anno non più di oggi (mediana 9); K10 ≤ 11% (accettato 10,5% da Ale) | come detto |

Semi: scelta su 1-200, conferma su 1601-1800 (mai guardati). Spento tutto: identico al bit.

**Rischi:** con meno eventi le porte calano e si sale più tardi (S2 potrebbe cadere: «chi osa sale prima»). Il campione può diventare la strada più comoda per salire: lo dice C1 con le offerte contate. Il compagno che pesa un quarto anche da timoniere cambia una formula che c'è dalla prima carta: acceso solo con l'interruttore.

**Lasciati per dopo** (proposti il 14 dic, non scelti): la regata del club, la regata vetrina dello sponsor, aiutare un principiante, il percorso diverso nella regata dell'evento.

### Il Coach guarda il ritmo (Ale, 14 dic; scritto prima del codice)

Ale: «se uno tarda e fa il completista, dopo tre anni in Deriva con buoni risultati potrebbe arrivare il Coach a consigliare regate di prova sul Fiocco, e naturalmente le offerte che già arriveranno visti i risultati. Se uno va troppo veloce, il Coach potrebbe consigliare di rimanere dove si è, per avere risultati, esperienza e curriculum più utili».

**Regola (interruttore `ritmo: 0.7`, scelte di Claude):**
- **Chi tarda.** Dal 4° anno in Deriva (3 stagioni finite lì) o dal 3° sul Fiocco (2 stagioni), con buoni risultati sulla barca (almeno una finale, o un posto fra i primi 6 l'anno prima), e senza regate mai corse sulla barca sopra: con probabilità 0,7 il Coach consiglia **una regata di prova sopra** (`coach`), in una finestra libera, mai su una tappa. È un evento dell'anno e conta nell'uno o due. Le offerte di stagione restano quelle di oggi: vengono dai risultati.
- **Chi va veloce.** Nella prima stagione su una barca, se ci sei arrivato presto (meno di 2 stagioni in Deriva prima del Fiocco, nessuna sul Fiocco prima del Gennaker) e dopo la 2ª tappa sei oltre il 10° posto, a fine anno il Coach consiglia **di tornare un anno sulla barca sotto**. Non è un evento, è un consiglio: l'anno dopo l'offerta della barca sotto porta il segno «consigliata dal Coach». Robot: prudente, completista e stabile la seguono; gli altri no.

| | Criterio | Soglia |
|---|---|---|
| K11 | consiglio di prova solo con i requisiti; contati (più di 0) | 0 fuori |
| K12 | completista bravo: prima regata sopra la Deriva, anno mediano, almeno un anno prima che senza il Coach | 1 anno |
| K13 | consiglio di restare solo a chi è arrivato presto e va male; contati (più di 0) | 0 fuori |
| K14 | chi lo segue va meglio l'anno dopo (posto medio sulla barca sotto contro quello dell'anno del consiglio) | migliore |
| K15 | il resto regge come C4 | come detto |

### Esito degli eventi, del campione, del compagno e del ritmo (14 dicembre)

Tutto acceso (`eventi`, `campione: 0.2`, `assente: 0.1`, `ritmo: 0.7`), semi 1-200 (scelta) e 1601-1800 (conferma, mai guardati). Spento tutto: identico al bit (9600 su 9600).

- **Due correzioni della regola dopo le prime misure (dichiarate):**
  - Con lo stesso insieme di tipi dell'anno prima, un evento si cambia con un tipo nuovo possibile su quella barca. Prima della correzione R2 era al 19,8%: in Deriva c'erano solo porte e albo, sul Gennaker solo l'albo.
  - Quando gli eventi sono troppi, porte e albo cedono il posto agli eventi rari. Prima della correzione R3 era al 35,7%.
  - Soglie invariate.
- **R1 passa:** 48000 anni, sempre uno o due eventi (uno nel 1° anno).
- **R2 passa:** 3,6% e 3,8% (soglia 10%).
- **R3: passa sulla scelta, non sulla conferma.** Porte al 34,6% e al **35,0%**, contro una soglia del 35% (albo al 34,3-34,6%). Riportato così.
- **C1 passa:** il campione chiama 5260-5999 volte. Promesse 1898-2321, offerte di stagione arrivate 1222-1535; senza un buon risultato 0, prima del 3° anno 0.
- **C2 passa:** col campione posto medio 3,0, nelle porte 4,05 (un posto meglio).
- **C3 passa:** il compagno assente compare 1670-1735 volte, mai su una barca a un posto. Col sostituto la tappa costa in media 0,14 punti in più rispetto alla stessa batteria col compagno medio: pochi.
- **K11 passa:** 771-833 prove consigliate dal Coach, tutte coi requisiti.
- **K12 NON passa.** Il completista bravo corre sopra la Deriva già nel 1° anno (mediana), col Coach e senza, perché le porte lo portano lassù subito. Il criterio era sbagliato in partenza: chi tarda davvero è raro fra i bravi.
- **K13 e K14 passano:** il consiglio di restare arriva 62-105 volte, sempre a chi è arrivato presto e va male. Chi lo segue (23-34) l'anno dopo guadagna 8 posti in media, ma su una barca più facile.
- **Il resto (C4) passa:**
  - S1-S6, M1, B1, B2, X1-X4, F1, F2;
  - carta P1-P4 (4800 su 4800), A1, e P5 in Chromium e Firefox (16 sostituzioni e 8 compagni assenti visti);
  - regate all'anno: mediana 9, come prima;
  - K10 scende al 6,8% (era 10,5%): meno porte, meno mollate.
- **Metri adattati (dichiarati):**
  - S1 conosce i tipi «campione» e «coach»;
  - P2 cerca i testi nuovi;
  - per la carta, «consiglio seguito» vuol dire che l'offerta consigliata è stata scelta.
- **Da decidere (Ale):** R3 al limite (si tiene così, o porte e albo calano ancora); il compagno assente costa poco (0,14 punti): rendere il sostituto più debole?

## Proposte e consigli (Ale, 14 dic; via «fai tutto»; scritto prima del codice)

Ale: «le proposte mi fanno fare regate perché seguo il mio modo di giocare; i consigli vanno a vedere cosa si trascura o cercano di dare varietà: a volte spingono al completismo e a cercare trofei, a volte a provare cose nuove, a osare. A volte un consiglio ti dice cosa accettare nelle proposte: accetta se vuoi entrare nelle grazie di un club o sponsor, oppure hai un'opportunità ma hai già abbandonato troppe gare. Servono a poco ma danno narrazione».

**Regola (interruttore `consigli: 1`; solo parole, le carriere non cambiano).** Quando arriva un evento, il Coach può aggiungere una frase alla proposta, se nella carriera c'è un motivo vero:
- **trofeo** (su albo o trofeo consigliato): dal 3° anno, nessun trofeo vinto finora → «non hai ancora un trofeo: questo è il momento»;
- **osa** (su porta, campione, prova del Coach, fortuna, verso la barca sopra): dal 3° anno, mai una regata su quella barca → «non ci hai mai corso: provaci»;
- **grazie** (sulla richiesta della squadra): l'anno scorso la stagione è finita fra gli ultimi 3 → «accettala se vuoi tenerti la squadra»;
- **mollate** (su una proposta che cade nel giorno di una tappa, con la tua barca): hai già mollato 2 volte o più → «hai già mollato N volte: pensaci».
Al massimo **un consiglio per evento e uno per anno** (se più di uno, vale l'ordine mollate, grazie, osa, trofeo).

**Il sostituto più debole** (Ale, «fai tutto»): il compagno sostituto diventa il più debole del campionato (era il 25° percentile), perché col 25° costava solo 0,14 punti a tappa.

| | Criterio | Soglia |
|---|---|---|
| G1 | con i consigli accesi le carriere sono identiche a quelle senza (tolto l'elenco dei consigli) | 100% |
| G2 | ogni consiglio ha il suo motivo, ricontrollato dalla storia della carriera (trofei, regate corse, mollate, posto dell'anno prima) | 0 senza motivo; consigli contati per tipo, tutti più di 0 |
| G3 | non a ogni evento: eventi con un consiglio fra il 10% e il 40%; mai più di uno all'anno | come detto |
| G4 | il sostituto costa: punti in più nella tappa rispetto al compagno medio, stessa batteria | ≥ 0,3 |
| G5 | carta P1-P5, A1 come prima; il resto (R1-R2, C1-C3, S, B, X, F) non cambia oltre il sostituto | come prima |

### Esito di proposte e consigli (14 dicembre)

Semi 1-200 e 1601-1800, tutto acceso.
- **G1 passa:** carriere identiche coi consigli accesi, 4800 su 4800 sui due gruppi.
- **G2 passa:** circa 16500-16800 consigli, nessuno senza motivo nella storia della carriera. Per tipo: trofeo circa 10400, osa 5300-5600, grazie circa 370, mollate circa 460.
- **G3 passa:** il 25,6-26,4% degli eventi ha un consiglio; mai due nello stesso anno.
- **G4 NON passa:** il sostituto più debole costa 0,27 e 0,25 punti a tappa, contro una soglia di 0,3 (col 25° percentile costava 0,14). Riportato così: nel modello il compagno pesa metà da prodiere e un quarto da timoniere.
- **Carta:** P1-P4 e A1 passano sui due gruppi; P5 passa in Chromium e Firefox (0 errori; una pausa del freno per gruppo, picco 67 °C).
- **Da guardare:** il consiglio «trofeo» è i due terzi del totale e può stancare. Se succede, si mostra solo una volta ogni due anni.

## Ogni barca giocabile come la Deriva (Ale, 14 dic; scritto prima del codice)

Ale: «se in tre anni non si vince col Gennaker, entro i 6 che ci siamo dati, è un problema di giocabilità: sarà tarato su un livello come la Deriva».

**Oggi** (bravo, tutto acceso, semi 1-200): titolo entro le prime 3 stagioni su quella barca: Deriva 59%, Fiocco 28%, Gennaker 6%; medio 9%, 2%, 0%. Rivali: bravura media 47 + 5 per ogni barca sopra (scarto 9); il giocatore 50 (bravo) + fino a 15 con l'esperienza, e quella fatta su un'altra barca vale la metà.

**Due leve (interruttori, ipotesi senza fonte):**
- `passo`: quanto sono più forti i rivali della barca sopra (oggi 5);
- `trasf`: quanto vale sulla barca nuova l'esperienza fatta sulle altre (oggi 0,5). Saper portare una barca aiuta a portarne un'altra: più alto di 0,5 è plausibile, ma va dichiarato.
Si provano insieme su una griglia (passo 1-5, trasf 0,5-0,9) e si sceglie la combinazione più vicina ai criteri, che toccano meno numeri possibile.

| | Criterio | Soglia |
|---|---|---|
| T1 | bravo: titolo entro le prime 3 stagioni sul Fiocco e sul Gennaker | ognuno fra il 40% e il 75% (Deriva oggi 59%) |
| T2 | la Deriva non cambia molto per il bravo | titolo entro 3 stagioni fra il 50% e il 70% |
| T3 | il medio non diventa un campione | titolo entro 3 stagioni sul Gennaker ≤ 25% |
| T4 | la salita non accelera troppo | bravo: anno mediano del primo Gennaker non prima del 4° |
| T5 | il resto regge: S1-S5, R1-R2, C1-C3, X1-X4, F1, G1-G3, carta P1-P5 | come prima |

Scelta su 1-200, conferma su 2001-2200 (mai guardati).

### Esito (14 dic)

**Griglia sui semi 1-200** (bravo, titolo entro 3 stagioni; con `pari`: il compagno è del tuo livello invece che della media dei rivali, ipotesi di Claude aggiunta durante la prova e dichiarata qui):

| passo | trasf | Deriva | Fiocco | Gennaker | medio Gennaker | T1-T4 |
|---|---|---|---|---|---|---|
| 5 | 0,5 | 59 | 31 | 7 | 0 | T1 no |
| 3 | 0,9 | 58 | 49 | 20 | 0 | T1 no |
| 2 | 0,9 | 59 | 58 | 31 | 1 | T1 no |
| 1 | 0,9 | 59 | 63 | 41 | 4 | tutti sì |
| 0 | 0,9 | 59 | 68 | 52 | 5 | tutti sì |
| **0** | **0,5** | **59** | **61** | **47** | **4** | **tutti sì** |

Su 1-200 passo 1 con trasf 0,9 passava, ma non sui semi 2001-2200 (Gennaker 39%). **Scelta: `passo` 0, `trasf` 0,5 (come prima), `pari` acceso** (rivali della stessa bravura media su tutte le barche: ogni barca si gioca come la Deriva, come chiesto da Ale). La variante con trasf 0,9 è stata scartata perché faceva cadere K9 (stabile bravo sul Fiocco: mediana 1 stagione di fila).

**Conferma su 4001-4200 (mai guardati):** Deriva 59%, Fiocco 59%, Gennaker 46%, medio sul Gennaker 2%; primo Gennaker del bravo all'anno 5. T1-T4 passano.

**T5, batteria intera** (`tb14-*.txt`, semi 1-200 e 4001-4200): passano tutti tranne
- **K12** (già noto, come prima);
- **R3**: ora sfora l'albo, 35,7% e 36,0% (soglia 35%), porte al 32,2-32,3%. Prima sforavano le porte (35,0%): resta al limite, cambia solo chi sfora.
- Da notare, passano ma si muovono: K2 bravi che salgono con un titolo sul Gennaker 13% → 70%; K3 medio con titolo sul Gennaker 0% → 2-3%; K10 carriere con 3 anni sotto 70 di affidabilità 0,9% → 4,3-4,5% (soglia passata); K9 mediana 3 → 2.

La prima prova (`ta14-*.txt`, trasf 0,9, semi 1-200 e 3001-3200) resta come traccia della variante scartata.

**Decisa da Ale (14 dic): si tiene.** «Non posso migliorare oltre il livello di Deriva: il livello è quello, ma con una barca nuova da imparare.» R3 resta al limite.
