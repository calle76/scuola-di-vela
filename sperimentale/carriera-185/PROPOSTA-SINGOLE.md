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
