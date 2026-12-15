# Voce 193 — La barca a due, randa e fiocco: modello di calcolo (proposta, 15 dicembre 2026)

**Fermata 1: niente codice.** Dati e fonti in `RICERCA-FIOCCO-193.md`. Il gioco non si tocca: si lavora in `sperimentale/voce-193/`.

## Perché ripartire e non aggiustare il prototipo

Il prototipo (`sperimentale/fiocco.html`) mette un fiocco sulla barca a una vela di ottobre: stesso scafo, stesso velista, 37% di vela in più. Il 4 ottobre l'avevamo lasciato così perché «non c'è fonte per la resistenza» di una barca a due. Ora c'è, e nel frattempo il motore della Deriva è diventato molto migliore. Conviene costruire la barca a due **dal motore di oggi, coi numeri del 470** (senza usarne il nome), e tenere dal prototipo i comandi e il pannello.

## Modello più semplice

1. **Due vele, ognuna con la sua scotta.** Ogni vela ha la sua curva misurata da sola (F214: il fiocco va in stallo a circa 19° e piano, la randa a circa 27° e di colpo). Le forze si sommano.
2. **La randa copre il fiocco in modo graduale,** come nella tabella ORC (F215), al posto del taglio fra 95° e 107°.
3. **Una sola correzione di insieme,** funzione del vento apparente, per arrivare alle forze misurate con le due vele (F212): la somma semplice è bassa di circa 0,25 fra 70° e 100°.
4. **Farfalla:** col fiocco sull'altro lato oltre circa 150° apparenti, niente ombra (F214).
5. **Fiocco a collo in virata:** finché resta dal lato vecchio dà il momento misurato (F216), in scala per questa barca. Non più due costanti senza fonte, come nel tentativo di ottobre.
6. **Scafo, deriva, timone e resistenza** dai numeri del 470 (F211, F212); peso 250-275 kg in due.
7. **Trapezio come numero:** quanto il peso va fuori bordo, da 0 a 1,7 m. Se nel gioco ci sarà lo decide Ale più avanti.

## Come si misura (soglie nostre, scritte prima)

Per tarare si usano **solo le forze** (P1). Velocità e virata sono dati diversi e servono da controllo: se non tornano lo si riporta, non si ritara su di loro.

| # | Cosa | Soglia |
| --- | --- | --- |
| P1 | Forze delle due vele insieme, da 20° a 100° apparenti, contro F212 | scarto medio al più 0,08 sulla spinta e 0,15 di lato |
| P2 | Velocità con 5 m/s, 11 andature da 30° a 130°, contro F211 | entro 0,4 nodi in ogni andatura |
| P3 | Bolina contro le barche **vere** (F213), a 5, 6, 8 e 10 m/s: velocità e velocità verso il vento | fra la media della flotta −0,4 nodi e il migliore +0,4 |
| P4 | Virata con 6-7 m/s contro le sei misurate (F4) | minimo fra 1,8 e 3,8 nodi; di nuovo al 90% della velocità entro 15 s |
| P5 | Fiocco a collo contro fiocco che sbatte, 20 virate per tipo | a collo gira più in fretta in almeno 18 coppie su 20 |
| P6 | Farfalla contro fiocco coperto, 160° apparenti | spinta con la farfalla 1,2 ± 0,15 |
| P7 | Vento forte, 80 kg al trapezio | vele piene a 6 m/s, da alleggerire a 8; senza trapezio, da alleggerire già a 5-6 |
| P8 | Barca della Deriva | identica al bit: il suo motore non si tocca |

**Controprova:** il prototipo di oggi, passato allo stesso metro, si riporta com'è.

## Ipotesi e rischi

- Galleria F214 e tabella ORC sono di barche a chiglia; la seconda anche più grandi. Il rapporto fra fiocco e randa però è quello del 470 (39%).
- Il momento del fiocco a collo viene da una barca da Coppa America: la scala è un'ipotesi nostra.
- P3: il vento della regata è misurato a 1 km dal campo, e con onda. Il calcolo della fonte stessa è alto di circa 0,3 nodi a 8 m/s e 0,9 a 10: **può non passare a 10 m/s**, e allora si cerca la causa.
- Di misurato in acqua abbiamo solo la bolina e le virate.
- Oltre 130° veri la fonte usa lo spinnaker: con solo randa e fiocco lì non c'è confronto.

**Aspetta il via di Ale.** È un lavoro di solo calcolo: niente da vedere finché i numeri non tornano, poi si passa al prototipo da provare.
