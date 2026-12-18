# La barca a fiocco nel gioco, livello Fiocco aperto a tutti (proposta, 18 dicembre 2026)

**Fermata 1: niente codice nel gioco.** Ale, 18 dic sera: «metti nel gioco aprendo Fiocco così la usano tutti». La fisica viene dai banchi della voce 193 (`PROPOSTA-VOCE-193.md`): passano tutti tranne P3 (a 10 m/s la barca stringe troppo, dichiarato). La barca della Deriva non si tocca (P8).

## Cosa si fa, in tre tappe

| Tappa | Cosa | Chi la vede |
| --- | --- | --- |
| **F1** | La barca a due nel gioco libero, livello **Fiocco** nel menu, aperto a tutti senza sblocchi: andare in giro e girare le boe da soli | tutti |
| **F2** | Regate del Fiocco coi rivali sulla stessa barca (stessa guida dei rivali, rotta ottimale e layline rifatte per la barca nuova) | tutti |
| **F3** | Lezioni del fiocco (cosa fa il fiocco, farfalla, fiocco a collo in virata), quiz, medaglie, e il Fiocco nella carriera (`CARRIERA.md`) | tutti |

Ogni tappa è una versione a sé, con le due fermate.

## F1 in dettaglio

1. **Motore nuovo in un file a parte**, `js/motore-fiocco.js`: non tocca `js/motore.js`, la Deriva resta identica al bit (`impronta1b`, `polare.js`, `raffiche_e_virate.js`).
2. **Fisica dai banchi della 193:**
   - curve delle due vele (F214) con la correzione d'insieme (F212);
   - ombra in poppa con la forma ORC;
   - scafo, deriva e timone di F212;
   - virata con lo smorzamento lineare tarato su F4;
   - fiocco a collo (F216);
   - farfalla col fiocco su tangone (ORC);
   - vento forte alleggerito alla maniera ORC.
   Il banco è a regime. Nel gioco servono in più il moto di lato, lo sbandamento e la scuffia. Si prendono dal motore della Deriva (stessa struttura) e si misurano di nuovo.
3. **Comandi**, come nel prototipo di ottobre: <kbd>←</kbd><kbd>→</kbd> barra, <kbd>A</kbd><kbd>D</kbd> randa (oltre a <kbd>↑</kbd><kbd>↓</kbd>), <kbd>Q</kbd><kbd>E</kbd> fiocco. **Aiuto «fiocco automatico»**, acceso all'inizio e disattivabile (principio 3): il prodiere regola il fiocco da solo.
4. **Pannello**: una lancetta in più per il fiocco. Controllo a 1360×650 senza pixel di eccesso.
5. **Farfalla** con un tasto (<kbd>F</kbd>, ipotesi), solo oltre circa 150° dal vento apparente; **fiocco a collo** tenendo <kbd>Q</kbd> in virata.

## Come si misura F1 (soglie nostre, scritte prima)

Guidando la barca col pilota automatico (`#collaudo`) e in una pagina senza `#collaudo`.

| # | Cosa | Soglia |
| --- | --- | --- |
| G1 | Velocità a regime del gioco contro il banco P2, 5 m/s, 11 andature | entro 0,4 nodi in ogni andatura |
| G2 | Bolina a 5, 6, 8 m/s contro le barche vere (F213), come P3 | dentro la fascia; 10 m/s si riporta |
| G3 | Virata a 6-7 m/s, 20 virate col pilota | minimo 1,8-3,8 nodi, 90% entro 15 s (come P4) |
| G4 | Fiocco a collo contro fiocco lasciato | guadagno medio fra 0,2 e 1 s (il banco dà 0,5-0,7) |
| G5 | Farfalla contro fiocco dallo stesso lato, 160° | rapporto 1,05-1,35 |
| G6 | Partenza da ferma a ogni angolo, 4-20 nodi, vele cazzate e lascate (lista del cambio di barca) | nessuna barca bloccata |
| G7 | Deriva | identica al bit (`impronta1b` 25 su 25, `polare.js`, `raffiche_e_virate.js`) |
| G8 | Pannello 1360×650, caso peggiore | zero pixel di eccesso |

## Cosa serve da Ale (gusto e priorità; le scelte tecniche le faccio io)

1. **Trapezio:** nel 470 vero c'è. Il banco dice che col trapezio le vele restano piene fino a 6 m/s; senza, si alleggerisce già a 5. Proposta: **in F1 il trapezio c'è, sempre «uscito» quando serve** (lo fa il prodiere), come numero e non come comando. In seguito, se vuoi, diventa un comando del prodiere.
2. **Il prodiere:** in F1 è automatico (regola il fiocco se l'aiuto è acceso, sta al trapezio). Giocarlo come ruolo (decisione 185-2) resta per dopo.
3. **Disegno:** in F1 la barca si disegna come quella della Deriva, col fiocco e il secondo velista, prendendo dal prototipo quello che c'è. L'animazione fine viene dopo (come per la 194).

## Rischi

- Il motore della Deriva ha avuto molte correzioni giocando (barca bloccata da ferma, angolo morto, vento forte). La barca nuova le avrà di nuovo: per questo c'è G6, ma qualcosa lo troverete giocando tu e Lucio.
- **F2 è la tappa più lunga:** la guida dei rivali è tarata sulla Deriva (layline, rotta ottimale, `js/rotta-dati.js`) e va rifatta.
- Il livello del Fiocco nella carriera (sponsor, circoli, prodiere) è deciso in `CARRIERA.md`, ma lo si attacca solo in F3.

**Aspetta il via di Ale**, e le risposte ai tre punti sopra.
