# Proposta: la 43.1(a) anche per la regola 13 (voce 138)

*Fermata 1, 1° dicembre 2026 (Opus, in autonomia mentre Ale è assente). Nata dall'oss. 158 (regata del 1/12 alle 8:53, M1): Ale vira per evitare la Rossa che gli veniva addosso e prende la colpa per la 13. Ale: «metti in lista». Nessun codice nel gioco finché non c'è il via.*

## 1. Il caso e la regola

**Le regole (F15, testo ufficiale, parafrasato):**
- **13:** dopo aver passato la prua al vento una barca deve tenersi lontana dalle altre finché non è di bolina; in quel tempo 10, 11 e 12 non valgono.
- **Tenersi lontano** (definizione): chi ha la precedenza deve poter tenere la sua rotta **senza bisogno di manovrare per evitare l'altra**.
- **14:** chi ha la precedenza non deve fare niente finché non è chiaro che l'altra non si tiene lontana; poi deve evitare il contatto se ragionevolmente possibile.
- **43.1(a):** quando una barca, infrangendo una regola, **costringe** un'altra a infrangerne una, l'altra è esonerata.
- **F177, Caso 30 del Case Book (interpretazione ufficiale, il più vicino al caso di Ale):** una barca che non si teneva lontana (12) fa cambiare mure all'altra, che poi la urta: chi ha cambiato mure è **esonerata per la 43.1(a)** e la colpa resta a chi non si teneva lontana; l'infrazione comincia nel momento in cui l'altra ha bisogno per la prima volta di manovrare. È la versione A qui sotto.
- **F177, Caso 50:** in un incrocio a mure diverse mure a dritta non deve tenere la rotta fino all'urto per dimostrare che l'urto ci sarebbe stato; basta che, cambiando rotta, avesse un **timore ragionevole** che l'altra non passasse. È proprio il caso di Ale (scafi previsti a 0,3-0,4 m). **Caso 27** (il contrario): chi vira davanti a un'altra che si teneva lontana resta in colpa; la proposta lo rispetta perché l'esonero richiede che l'altra **non** si tenesse lontana prima della virata.
- **F167 (commento di Perry):** l'esonero vale solo se c'è costrizione; essere nel giusto non basta (esempio: chi viene spinto oltre la linea da una barca in torto deve tornare indietro lo stesso).

**Cosa fa il gioco oggi:** la 43.1(a) c'è dalla 1.3.84 (voce 105), ma **solo per la 16**: se chi ha la precedenza cambia rotta perché l'altra non si teneva lontana (scafi sotto `MARGINE_14` = 1 m, ipotesi nostra), la colpa resta a chi doveva cedere. Per la 13 niente: chi vira prende la colpa, sempre.

**Il caso di Ale, rimisurato con la sagoma degli scafi del gioco** (registrazione `regata-20261201-0853`):
- da −1:56 a −1:54,3 Ale è di bolina mure a dritta (precedenza per la 10); la Rossa scende in poppa mure a sinistra e cede alla Verde, non a lui;
- **se tutti e due tengono la rotta, gli scafi passano a 0,3-0,4 m** (da −1:55,2 in poi; a −1:56 1,1 m): per la definizione la Rossa non si tiene lontana da circa 1 s prima che Ale cominci a girare (sotto il margine di 1 m del gioco);
- Ale orza a −1:54,35 e passa la prua al vento a −1:52,8; contatto a −1:51,6, Ale ancora prua al vento: oggi colpa ad Ale (13).

Con la proposta qui sotto, **la colpa andrebbe alla Rossa (regola 10)**.

## 2. Il modello più semplice plausibile

**Versione A (consigliata).** Al contatto, se la colpa per la base è della 13 (chi vira), si guarda **l'istante in cui chi vira ha cominciato a girare** verso la virata, entro gli ultimi T15 s (5,2 s, la finestra che il gioco usa già per 15 e 16). Se in quell'istante:
1. chi vira aveva la precedenza sull'altra (10, 11 o 12), e
2. l'altra **non si teneva lontana**: con tutte e due sulla loro rotta e alla loro velocità, gli scafi sarebbero passati a meno di `MARGINE_14` (1 m, già nel gioco) entro T15 s,

allora la virata è **costretta**: chi vira è esonerato e la colpa va a chi doveva cedere, con la regola di allora (10, 11 o 12). È la stessa idea della 1.3.84, con la previsione sugli scafi (`passaggioScafi`, già nel gioco) invece della distanza del momento.

**Versione B (più severa).** In più, si esonera solo se **nessuna manovra più semplice** (tenere la rotta, poggiare) avrebbe evitato il contatto. Più vicina allo spirito di F167 (essere costretti), ma molto più cara (simulare le alternative) e con scelte nostre su quali manovre provare. Da fare solo se A desse esoneri che sembrano regalati.

**Limiti dichiarati:** la giuria vera giudica caso per caso; noi usiamo una previsione a velocità e rotta costanti e un margine nostro. Il giocatore che vira «per evitare» una barca che si teneva lontana resta in colpa (criterio G2).

**Costanti nuove: nessuna.** T15 (5,2 s, misurato) e `MARGINE_14` (1 m, ipotesi nostra della voce 105) ci sono già. **Interruttore `V138`, spento di partenza:** a interruttore spento il gioco resta identico al bit.

**Cosa cambia per i rivali:** solo la giuria (chi prende la colpa e i giri di penalità che ne seguono). La guida no.

**Testi:** le righe sulla 43.1 nelle lezioni delle regole (`js/contenuti.js`: 14-16 e 18) e la frase del Coach dopo un contatto con la 13 vanno rilette; nessuna frase nuova senza fonte.

## 3. Lo strumento

Una variante della famiglia F1 del banco (incrocio con mure diverse), **F1v**: la barca con la precedenza vira (o poggia, per controllo) a un istante sorteggiato mentre l'altra arriva; la distanza a cui passerebbero tenendo la rotta va da −1 m (si toccano) a +4 m. Semi nuovi: **25501-26300 per guardare, 26301-27100 per la conferma**. Più il caso di Ale ricostruito come scena (posizioni, prue e velocità del file a −1:56).

## 4. Criteri (soglie scritte ora, attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Interruttore spento: impronte, `polare.js`, `raffiche_e_virate.js` e confronti al bit | identici |
| T1 | Lo strumento vede: in F1v almeno 50 contatti con la 13 per gruppo, almeno 15 con l'altra in torto e 15 con l'altra che si teneva lontana | se no, F1v va rifatta |
| G1 | Contatti con la 13 in cui l'altra non si teneva lontana (scafi previsti sotto 0,5 m prima della virata) | colpa all'altra in almeno 9 su 10 |
| G2 | Contatti con la 13 in cui l'altra si teneva lontana (scafi previsti oltre 2 m) | colpa a chi vira in almeno 19 su 20 (niente esoneri regalati) |
| G3 | Fra 0,5 e 2 m | solo riportati (zona grigia, è dove sta il margine) |
| G4 | Il caso di Ale ricostruito | colpa alla Rossa |
| G5 | Coerenza della giuria del banco (c1, c4, c5) e collaudi delle regole (`regole_15_16`, `regola21`, `coach_regata`) | nessun peggioramento; i confronti al bit cambiano solo nelle regate con un contatto con la 13 |
| G6 | Contatti con la 13 esonerati nelle regate intere del giro «Misura» | solo riportato (quanto spesso succede davvero) |
| G7 | **Casi ufficiali ricostruiti come scene (F177, voce 139):** Caso 50 (mure a dritta manovra perché non è ragionevolmente sicura che l'altra passi: colpa a mure a sinistra), Caso 30 (chi cambia mure costretto è esonerata), Caso 6 (mure a sinistra aveva già poggiato per passare dietro, poi mure a dritta vira: nessuna esenzione da dare, e senza contatto nessuno è in colpa), Caso 27 (chi vira davanti a un'altra che si teneva lontana resta in colpa per la 13 e la 15) | la giuria decide come il caso in tutti e quattro |

## 5. Rischi

- **Esoneri sbagliati** se la previsione a rotta costante sbaglia (una barca che stava già girando per cedere): G2 lo guarda; il margine è quello della voce 105, che ha retto 254 casi su 254.
- **Il semaforo e il Coach** usano la stessa decisione di colpa: vanno controllati insieme.
- **Lega con la 114 A:** con i rivali che prima del via rallentano invece di girare, i casi come quello di Ale dovrebbero calare; le due voci si misurano separate.

## 6. Costo e ordine

Opus, costo basso-medio: la giuria ha già i pezzi (finestra T15, previsione sugli scafi, margine). Una sessione per codice e F1v, un giro «Misura» mirato, i collaudi delle regole. Si può fare prima o dopo la 114 A: sono indipendenti.

**Da Ale serve:** il via.

## 7. Dopo il banco dei casi ufficiali (4 dicembre 2026, voce 139)

Il banco (`tests/banco_casi.py`, esito in `PROPOSTA-VOCE-139.md`) misura già G7 per tre dei quattro casi: **6 e 27 concordano oggi** (16 prove su 16), **30 no** (colpa ad A per la 10 in 16 su 16; il caso la dà a B per la 12). Il caso 50 col contatto concorda (colpa a mure a sinistra); senza contatto il gioco non penalizza nessuno, e la 138 non lo cambia.

**Il caso 30 non lo copre la versione A com'è scritta:** A cambia mure **strambando** (in poppa, coperta dal vento di B), quindi al contatto la colpa di base è della **10**, non della 13. Proposta di allargamento (stessa costante, stessa finestra): il controllo si fa quando la colpa di base nasce da un **cambio di mure di chi la prende** negli ultimi T15 s (virata: 13 e poi 10; strambata: 10), guardando l'istante in cui ha cominciato a girare; se allora l'altra non si teneva lontana (scafi previsti sotto `MARGINE_14`), la colpa va all'altra con la regola di prima (nel caso 30: B, 12). Così il criterio G7 diventa misurabile tutto sul banco: **c30 deve passare a «concorda», c6, c27, c50c restare «concorda»**, e nessun'altra delle 31 scene deve cambiare (`tests/collaudo_casi.py`, K2: le scene cambiate devono essere solo quelle attese).

**Il caso 51 resta fuori:** lì la barca costretta (MW) non cambia mure, poggia perché una terza (W) le viene addosso, e tocca ML. Serve sapere chi ha spinto chi fra tre barche: è lavoro della 140.

**Il caso di Ale è nel banco** (scena `c158`, dal file `regata-20261201-0853` a −1:56; la Rossa avvicinata di 1 m perché il contatto, che fu di striscio, ci sia in tutte le varianti): oggi colpa ad Ale in 15 prove su 15 valide, **per la 13 in 11 e per la 16 in 4** (quando il contatto arriva prima della prua al vento, l'orzata di Ale verso la Rossa conta come 16; l'esonero della 1.3.84 non scatta perché guarda il primo istante della finestra di 5,2 s, quando la Rossa, tenendo la rotta, passava ancora oltre 1 m). G4 si misura qui: con la 138 deve uscire «colpa alla Rossa» anche nelle 4 prove della 16, cioè la 138 deve guardare l'istante in cui Ale **comincia** a manovrare, sia per la 13 sia per la 16.

**Da Ale serve:** il via alla 138 allargata (virate e strambate), oppure solo alla versione per la 13.
