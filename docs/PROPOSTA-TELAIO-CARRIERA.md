# Proposta: cose fisse e posti vuoti (voce 224)

**30 dicembre 2026. Idea di Ale (`TRAMA.md` §7 bis), sì di Ale a scrivere questa proposta. Via di Ale al pezzo 1 lo stesso giorno («Si certo mettiamo eventi fissi»): 1.5.2.** Prende il posto dei pezzi 2 e 3 di `PROPOSTA-SCELTE-IN-STAGIONE.md`. Solo `?prova`; oggi solo Deriva.

## In breve

La stagione ha poche cose fisse, che danno il ritmo, e **cinque posti**: uno per tappa e uno d'inverno. Nei posti cade un evento a caso da una lista. Un evento uscito, che tu dica sì o no, si cancella e non torna più. Qualche posto resta vuoto.

**Il punto debole:** le storie nel gioco sono poche. Se la lista si consuma da subito, la quarta stagione resta senza storie tre volte su quattro (conto sotto). Quindi la lista si accende insieme alle prime storie nuove, non prima.

## La stagione

| Momento | Fisso | Posto |
| --- | --- | --- |
| Tappe 1, 2, 3 | due regate per tappa; **provare il campo**, se quel giorno il vento gira | uno per tappa |
| **Dopo la terza tappa** | **la regata dei migliori:** il primo di ogni circolo, con la classifica di quel momento | — |
| Tappa 4 | come le altre: ci si gioca l'ingresso in finale | uno |
| Dopo la quarta | la finale, per i primi 6 | — |
| Inverno | — | uno |

Fissa anche l'uscita con Lunardi, alla prima tappa della prima stagione (com'è oggi).

## Cosa cade in un posto, in quest'ordine

1. **Il campo,** se il vento gira: circa una tappa su quattro. Prende lui il posto, così resta la regola «una proposta per tappa».
2. **Una conseguenza che aspetta** e che ti dà qualcosa da fare. Passa davanti agli eventi nuovi.
3. **Un evento nuovo,** a caso fra quelli che hanno senso adesso: niente storia dei contatti se non hai toccato nessuno per colpa tua.
4. **Il Coach,** se il posto è rimasto vuoto e hai un difetto vero (almeno 2 delle ultime 3 regate). Al massimo una volta a stagione. Non si cancella: cambia col difetto.
5. **Niente.** Il gioco tace.

Le conseguenze che sono solo una frase non occupano posti. Il sorteggio si fa una volta e si salva: ricaricando non cambia.

## Le due carriere

- 4 stagioni l'una. Dopo la prima si può continuare: stessa persona, stessa lista già consumata, conti aperti che proseguono. Dopo la seconda la storia finisce.
- Resta deciso che dalla seconda si salta la Deriva. **La seconda barca c'è già** (Ale, 30 dicembre): il Fiocco si gioca nell'allenamento, manca la stagione col Fiocco. **La terza, per Ale, non è troppo diversa dal Fiocco:** cambiano le prestazioni, e c'è lo sponsor al posto del circolo (che forse resta, ma è una formalità). La prima versione di questa pagina diceva «non si può costruire»: era sbagliato.
- I tre titoli in due carriere: nel simulatore ci riesce il 31% dei forti, nessuno fra medi e scarsi. Da ritoccare quando ci saranno le barche, non adesso.

## Quante storie servono (`sperimentale/trama/posti.js`)

Conto senza barche: 2000 carriere da 4 stagioni per riga, semi 9001-11000, rifatto su 12001-14000 con gli stessi numeri entro 2 punti. Posto riempito 65 volte su 100, se c'è una storia adatta.

| Storie nella lista | Scelte a stagione | Posti vuoti su 5 | Stagioni senza storie, dalla 1ª alla 4ª |
| --- | --- | --- | --- |
| **3, quelle di oggi** | 2,4 | 3,0 | 8 / 20 / 50 / **75%** |
| 6 | 3,3 | 2,0 | 5 / 3 / 9 / 29% |
| **11** | 4,0 | 1,3 | 3 / 1 / 2 / 3% |
| 16 | 4,2 | 1,1 | 3 / 1 / 1 / 1% |

- **Per una carriera ne servono circa 11;** oltre cambia poco. Per due, circa il doppio, e la seconda metà va scritta per Fiocco e terza barca.
- «Scelte» comprende campo e migliori, non il Coach.
- **Ipotesi mie:** una storia ha le condizioni per uscire 6 volte su 10; una su due porta più avanti qualcosa da fare; il campo una tappa su quattro. Misurato nel gioco: ai migliori ci vai 3 stagioni su 10.
- Le 3 di oggi sono Lunardi, la sfida e i contatti. «Per un punto» è da togliere (`REVISIONE-AVVENIMENTI.md`: nessun effetto).

## In pezzi, ognuno si gioca da solo

| Pezzo | Cosa | Quanto si gioca per vederlo |
| --- | --- | --- |
| **1** | i cinque posti, la regata dei migliori dopo la terza tappa, il campo. **La sfida per ora continua a tornare** | il campo quando il vento gira, anche alla prima tappa; i migliori dopo 6 regate |
| **2** | la lista che si consuma, con le prime 3 storie: le lamentele, la beneficenza, la parola al rivale. I testi prima ad Ale | da una tappa in poi |
| **3** | altre 5 storie, per arrivare a 11, e il Coach nei posti vuoti | — |
| **4** | la fine della prima carriera e il passaggio alla seconda | aspetta il Fiocco in carriera |

## Cosa cambia per spostare i migliori

- La classifica che decide è quella dopo 3 tappe. La regata non dà punti, come oggi.
- **La sfida arriva solo alle tappe 1 e 2:** alla terza, il Faro lo verrebbe a sapere subito, e l'effetto deve arrivare più avanti (regola 5).
- Lunardi: il posto ai migliori ve lo giocate in tre tappe invece di quattro.
- Chi al momento dell'aggiornamento è oltre la terza tappa finisce la stagione col vecchio ordine.

## Criteri del pezzo 1, scritti prima (soglie di Claude)

Nel gioco vero col pilota, `gioca_vero.py`, 24 carriere da 4 stagioni su semi mai usati, metà in Firefox.

| | Cosa | Soglia |
| --- | --- | --- |
| P1 | la regata dei migliori | sempre dopo la terza tappa e prima della quarta, col primo di ogni circolo di quel momento, salvo l'eccezione della sfida; almeno 20 casi in cui tocca a te |
| P2 | proposte nella stessa tappa | mai più di una, contando campo, sfida, Lunardi e prova del Fiocco |
| P3 | scelte a stagione | in media da 2 a 4 (oggi 2,10) |
| P4 | stagioni senza nessuna scelta | al massimo 5 su 100 (oggi 5 su 98) |
| P5 | effetti della sfida | tutti almeno una tappa dopo; almeno 20 casi |
| P6 | giornate di vento, sorteggiate prima della domanda | stesse quote di oggi entro 3 punti, 2000 sorteggi |
| P7 | sapere il lato, con 6 barche | almeno mezzo posto di mediana, 200 coppie |
| P8 | pagina ricaricata in ogni momento; salvataggio della 1.5.1 a metà stagione, prima e dopo la terza tappa | stessa finestra, stesso esito, 0 errori |
| P9 | senza `?prova` | gioco identico al bit |
| P10 | finestre a 1360x650, Chromium e Firefox | 0 pixel di troppo, compresa la finale, che oggi in Firefox ne ha 8 |

Se piace, lo dice Ale giocando.

**Precisato prima di misurare (30 dicembre):**
- **P1-P5 su 48 carriere, non 24** (semi 5201-5248): la sfida ora arriva solo in due tappe, e 24 carriere rischiano di dare meno di 20 regate col Fiocco. Le soglie non cambiano.
- **P7 sulla regata 2 com'è nel gioco: un triangolo,** con una bolina sola di 470 metri. La misura di prima, 2,5 posti, era con 24 barche e una bolina di 620. Semi 225001-225200, tutti con vento che gira.

## Fonti

- **Provare il campo si fa davvero** (F262): uscire presto, risalire il vento, provare i due lati con un'altra barca; non oltre 4 minuti dalla partenza.
- **Non è vietato dalle regole di regata** (F263): la 23.1 chiede solo di non ostacolare chi è in regata, e si è in regata dal segnale preparatorio. Un bando può mettere limiti suoi: **non verificato**.
- **Semplificazione da dichiarare:** nel gioco il campo si prova fra le due regate, con «Risalire il vento», e il lato lo dice il Maestro.

## Rischi

- **Il campo torna spesso,** circa una volta a stagione, ed è sempre uguale. È una cosa fissa, quindi va bene che torni; se stanca, si propone meno.
- **Dopo 3 tappe la classifica è meno definita:** ai migliori può andarci chi poi non finisce primo. Per me è un pregio.
- **Scrivere 8 storie è il lavoro vero,** più del telaio.
- Con le 24 barche (221) vanno rifatti P3, P4 e P7.

## Decisioni di prima che questa cambia

| Prima | Con questa proposta |
| --- | --- |
| tre carriere, 12 stagioni (27 dicembre) | due carriere, 8 stagioni |
| i migliori dopo la quarta tappa (1.4.98) | dopo la terza |
| campo al massimo una volta a stagione (30 dicembre) | ogni volta che il vento gira |
| la parola data può tornare più volte (29 dicembre) | da decidere al pezzo 2; Claude propone: ogni persona te lo chiede una volta sola |

## Esiti del pezzo 1 (30 dicembre 2026, 1.5.2 e 1.5.3)

48 carriere col pilota (semi 5201-5248, metà Firefox): 200 stagioni, 2061 regate, 558 ricariche tutte uguali, 0 errori, 0 finestre senza uscita. Giri 52716498400 e 52716502666; P7: 52716507441.

| | Esito | Numeri |
| --- | --- | --- |
| P1 | passa | 192 regate dei migliori su 192 dopo la terza tappa, con chi doveva andarci; 53 volte tu. Le altre 8 stagioni erano lasciate a metà apposta |
| P2 | passa | mai più di una proposta, 350 tappe con una proposta |
| P3 | passa | 2,54 scelte a stagione (prima 2,10). **Ma una su tre è il campo** (176 su 509): senza, sono 1,67 |
| P4 | passa | 8 stagioni vuote su 200, 4 su 100 (prima 5) |
| P5 | passa, di poco | 21 regate col Fiocco (servivano 20), tutte una o due tappe dopo la sfida |
| P6 | passa | 25,1 / 31,4 / 28,7 / 14,9 su 100, contro 25 / 30 / 30 / 15 |
| P7 | **passa al limite** | mediana +0,5 posti, proprio la soglia; media +0,67 (da 0,54 a 0,79), 200 coppie. A 24 barche erano 2,5 |
| P8 | passa | 45 salvataggi della 1.5.1 su 45, 18 con la sfida ancora aperta |
| P9 | passa | regate, 18 stagioni intere e salvataggi identici alla 1.5.1 |
| P10 | **non passava nella 1.5.2**, passa nella 1.5.3 | la finale usciva di 8 px in Firefox in 2 carriere su 48; ora 0 px su 120 finali a caso, nei due browser |

**Cosa non convince:** il campo è la scelta più frequente ed è sempre uguale; con 6 barche e un triangolo sapere il lato vale poco. Il pezzo 2, le storie nuove, è quello che cambia le cose.
