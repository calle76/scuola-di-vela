# Voce 200: in virata lo sbandamento deve cambiare lato (proposta, 19 dicembre 2026)

**Via di Ale il 19 dicembre 2026, solo Fiocco;** la Deriva si corregge nel gioco nuovo, dove tutto è da tarare. Trovata dalla revisione indipendente della 1.4.51; riguarda **anche la Deriva**.

## Il problema

Sbandamento (`S.heel`) e peso del velista (`S.hike`) sono contati rispetto al lato sottovento. Quando in virata il vento passa dall'altra parte, il lato sottovento cambia ma i due numeri restano: in un istante la barca salta da sbandata a destra a sbandata a sinistra (circa 16° a 10 nodi) e il peso cambia bordo da solo.

## Il modello più semplice

- Al passaggio del vento `S.heel` e `S.heelRate` **cambiano segno**: la barca, sull'acqua, resta dov'era.
- Il peso resta sul bordo vecchio, quindi per un momento spinge dalla parte sbagliata, e passa di là in un tempo finito: 0,8 s, quello del velista disegnato nella 1.4.43.
- In strambata vale la stessa regola, al passaggio del boma.

Il solo cambio di segno non basta. Già provato nella revisione della 1.4.51, sulle 1296 virate di ognuna delle due griglie: Fiocco 170 e 198 scuffie, Deriva 0 e 16. Manca il velista che prepara la virata rientrando.

## Criteri (soglie: attese nostre, scritte prima)

| # | Cosa | Soglia |
| --- | --- | --- |
| H1 | Salto dello sbandamento sull'acqua in un passo, in virata e strambata | al più 1° (oggi circa 16°) |
| H2 | Scuffie nelle 1296 virate di S1 | Deriva 0; Fiocco al più 1% |
| H3 | Deriva dritta, senza manovre: polare e raffiche | identiche |
| H4 | Costo della virata della Deriva (tempo perso) | entro il 10% da oggi |
| H5 | Strambate: vento da cui si comincia a scuffiare | entro 1 nodo da oggi (11 nodi) |
| H6 | 150 regate della Deriva, stessi semi: scuffie e contatti dei rivali | non più del 10% in più |
| H7 | Velocità minima in virata del Fiocco | più vicina al 42-53% del 470 vero (oggi 49-62%); riportata |

## Cosa costa

- **La Deriva cambia in manovra.** Vanno rigenerati i riferimenti al bit (`impronta1b`, virate) e i confronti dei rivali, e rimisurate lezioni e medaglie che contano le virate.
- **Rischio:** i rivali virano con una guida tarata sulla barca di oggi. Se H6 non passa, la correzione resta solo al Fiocco.

## Cosa consiglio

**Prima solo al Fiocco**, poi la Deriva a parte. Il Fiocco non ha ancora regate, lezioni né medaglie: lì si prova senza rompere niente, e i rivali della F2.2 nascono già sulla barca giusta. Per la Deriva si decide coi numeri del Fiocco in mano.

**Deciso da Ale:** solo Fiocco.

## Esito (1.4.54, 19 dicembre 2026)

H1 passa (0,3°). H2 passa per il Fiocco (0 su 1296). H5 passa: le strambate cominciano a scuffiare sempre a 11 nodi (3 su 60, prima 15). H7 non passa (50-69% contro 42-53%). H3, H4 e H6 riguardano la Deriva, che non è toccata.

In più rispetto alla proposta: l'equipaggio si sporge anche in base allo sbandamento (5-15°), comincia a passare a 12° apparenti (solo sopra 1 m/s e girando oltre 25°/s, controlli H8 e H9), e il timone ha la resistenza di quello del 470 (F4). La prima stesura (sporgersi a 8-20°, timone della Deriva) faceva cadere G3 (16 su 20) e K3 (26 su 1296): prove in `sperimentale/voce-200/timone.js`.

# Seguito: la velocità persa in virata dal Fiocco (20 dicembre 2026, via di Ale)

**Da dove si parte** (1.4.61, `sperimentale/fiocco-collo/rotazione.js`, 6,5 m/s): nelle tre virate di F4 resta il 60% (rossa), 71% (blu) e 50% (verde) della velocità; nel 470 vero 43, 42 e 53% (fig. 5; nella fig. 6 44, 29 e 42%). La barca del gioco perde poco soprattutto quando la barra va in fretta: il contrario di F4.

## Il modello più semplice: due frenate che mancano, nessuna costante nuova

- **A, la pala.** Oggi frena con il quadrato dell'angolo fra pala e acqua, che mentre la barca gira cala molto. Ma la spinta dell'acqua è perpendicolare alla pala: tira indietro in proporzione a **quanto la pala è girata rispetto alla barca**. Quindi resistenza = forza della pala (angolo dell'acqua) × seno dell'angolo della barra. A barca dritta dà gli stessi numeri di oggi. F212 lo conferma: forza di lato 0,382 per radiante, resistenza 0,394 per radiante al quadrato, cioè forza × angolo. La pala non spinge mai in avanti (limite nostro: chi agita il timone non deve guadagnare).
- **B, la curva.** Per piegare la rotta serve una forza di lato, massa × velocità × rotazione, e la dà la deriva. Oggi è gratis. Si somma alla forza di lato delle vele nella resistenza indotta che c'è già (stessa formula, stesso tetto del 15%).
- Solo barca a due; la Deriva non cambia. Lo scarroccio in curva non si tocca (semplificazione dichiarata).

## Criteri (soglie: attese nostre, scritte prima di provare)

| # | Cosa | Soglia |
| --- | --- | --- |
| V1 | Velocità rimasta nelle tre virate di F4 | ognuna 37-58% (42-53% ± 5 di lettura), media 42-53% |
| V2 | Durata delle stesse virate | entro 1 s da F4 (3,4 / 2,9 / 5 s) |
| V3 | G3, 20 virate col pilota | 20 su 20 |
| V4 | Virate di S1 (1296): scuffie; non riuscite | al più 1%; non più di oggi + 1% |
| V5 | Velocità a prua ferma: tabella della rotta rifatta | identica |
| V6 | Deriva (`impronta1b`, `polare`, `raffiche_e_virate`) | identica |
| V7 | H1, H8, H9 e K2-K4 | passano ancora |
| V8 | Regate coi rivali, sei barche, 150 a coppie, semi mai guardati 271-300 | F2-F5 con le soglie di sempre |
| V9 | Strambata: secondi persi; vento da cui scuffia | riportati; entro 1 nodo da oggi |

Riportato: se la virata con la barra in fretta (blu) perde più della rossa, come dice F4.

## Esito (1.4.62, 20 dicembre 2026): A e B insieme, tutti i criteri passano

| # | Risultato | |
| --- | --- | --- |
| V1 | 50 / 55 / 46%, media 50 (prima 60 / 71 / 50, media 60). A da sola 55, B da sola 54: servono insieme | sì |
| V2 | 3,45 / 2,30 / 4,97 s | sì |
| V3 | 20 su 20 | sì |
| V4 | 0 scuffie e 0 non riuscite su 1296; anche nelle altre quattro griglie 0 scuffie su 5184 | sì |
| V5 | tabella della rotta rifatta: identica | sì |
| V6 | Deriva identica, e 170 regate su 170 | sì |
| V7 | H1, H8, H9, K2-K4 passano; K1 no, 0,13 s (non passava già prima, 0,11) | sì |
| V8 | 150 coppie, semi 271-300: arrivati 100%, scuffie 0 (Deriva 6), contatti 166 (Deriva 228; Fiocco di prima 180), distacco 12,9% (Deriva 11,2) | sì |
| V9 | strambata 0,1-0,4 s persi (prima 0-0,1); scuffia dagli stessi venti | sì |

- **Non torna ancora:** la virata in fretta (blu) perde meno della rossa, in F4 di più. Dopo la revisione si è visto che col freno della pala a 395 (il valore che nel motore la fa girare) invece di 184 si andrebbe più vicino, ma 184 ha una fonte e 395 è una taratura: resta 184.
- **Corretto dopo la revisione:** nel banco la barra saltava in un passo appena arrivata la prua; la barca vecchia sembrava al 54% invece che al 60. Criteri e modello non sono cambiati.
- **Effetti senza fonte, riportati:** strambata, resta l'84-86% della velocità (prima 93-94); due giri di penalità con 4 nodi circa 40 s invece di 30.
- `fiocco_banco.js` segna G1 fuori a 90 e 100 gradi: uguale al centesimo nella 1.4.61, non viene da qui.
