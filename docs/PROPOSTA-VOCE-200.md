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
