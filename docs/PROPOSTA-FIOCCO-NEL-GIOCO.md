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

## Esito F1 essenziale (1.4.47, 18 dicembre 2026, notte)

Via di Ale: «fai un livello con le cose essenziali per provarlo», solo nella versione di prova (`?prova`). Risposte ai tre punti: sì a tutte e tre le proposte.

| # | Risultato | |
| --- | --- | --- |
| G1 | 10 andature su 11; a 30° 2,25 nodi contro 3,98 | **no** (la sola bolina più stretta) |
| G2 | 6 su 6 a 5, 6 e 8 m/s; 10 m/s riportato (58°, 10,3 nodi) | sì |
| G3 | 20 su 20, virate vere (minimo 1,88-2,83 nodi, 90% in 6,7-12,2 s; dalla 1.4.51 3,10-3,75 nodi e 6,0-9,4 s) | sì |
| G4 | fiocco a collo non ancora nel gioco (dalla 1.4.52: 0,11 s, vedi in fondo) | **no** |
| G5 | farfalla: spinta +13%, velocità +5%; ombra cambiata dopo aver visto il 2,5% | sì, ma lo decide quasi l'ipotesi dell'ombra |
| G6 | 140 valutate su 160 (escluse 20 con randa tutta lascata sotto 70°), nessuna bloccata, nessuna scuffia; prua tenuta ferma | sì |
| G7 | Deriva identica (`impronta1b`, `polare`, `raffiche_e_virate`) | sì |
| G8 | pannello: non cambiato (il fiocco non ha ancora una sua riga) | sì |

**Ipotesi nuove, rispetto ai banchi:**
- angolo morto 12° (F212 spinge a 20° apparenti);
- ombra in poppa da 135° a 150°, poi totale;
- inerzia di rollio 450.

**Manca per F1 completo:** fiocco a collo, secondo velista disegnato, riga del fiocco nel pannello.

**Revisione indipendente (18 dic):** vedi la voce 1.4.47 del CHANGELOG; corretti l'avviso «la vela sbatte» sul Fiocco (usava l'angolo morto della Deriva), i numeri di G3 e G6 e le ipotesi non dichiarate. G1 (10 su 11) non passa: il livello esce nella prova lo stesso, come chiesto da Ale ("cose essenziali per provarlo").

## F1, seconda parte: fiocco a collo e secondo velista (19 dicembre 2026; via di Ale: «vai avanti»)

**Tasto:** <kbd>C</kbd> tenuto premuto (la proposta diceva <kbd>Q</kbd>, che è la vista). Il fiocco resta dal lato dov'era: passato il vento si trova sopravento, a collo. Se la barca è ferma con la prua nel vento, <kbd>C</kbd> lo porta sopravento subito. Lasciando il tasto il fiocco passa.

**Modello (F216, tab. 14):** differenza misurata fra fiocco a collo e fiocco che sbatte, a 0, 5, 15 e 20° apparenti: forza laterale, spinta e momento che gira la prua. **Ipotesi nostre:** scala 12,7 m² × 4,7 m (come il banco P5; poi corretta, vedi l'esito); oltre 20° restano i valori di 20° e cresce il freno, come una lastra; l'effetto si spegne fra 60 e 90°.

**Criteri, scritti prima di misurare (soglie: attese nostre):**

| # | Cosa | Soglia |
| --- | --- | --- |
| K1 (= G4) | 20 coppie di virate con la barra di F4 (8-35°/s), a collo fino a 30° oltre il vento | guadagno medio fra 0,2 e 1 s; mai più lenta |
| K2 | Ferma, prua a 0-10° dal vento, barra al centro, 6-16 nodi | a 45° dal vento prima che senza <kbd>C</kbd>, ogni volta |
| K3 | Le 1296 virate di S1 (oss. 173) tenendo <kbd>C</kbd> fino a 30° oltre | nessuna scuffia sopravento, in tutto al più 1% |
| K4 | <kbd>C</kbd> tenuto a lungo in bolina | la barca perde almeno il 20% della velocità: dimenticarselo costa |
| K5 | Senza <kbd>C</kbd> | barca a due identica al bit alla 1.4.51; Deriva identica |
| K6 | Pagina vera, con e senza `#collaudo`, tasto vero | a collo in virata, fiocco disegnato sopravento, scritta nel pannello |
| K7 | Secondo velista | a bordo su tutti e due i lati, al trapezio quando il peso è fuori; teste dei due mai a meno di 40 cm; nelle regate e nella Deriva non c'è |

**Primo giro (19 dicembre):** K2-K5 passano, **K1 no: 0,14 s** (soglia 0,2). Causa: nel gioco la barca a due gira col freno alla rotazione della Deriva, non con quello lineare tarato su F4 che il punto 2 di F1 prevedeva. **Variante, criteri scritti prima di provarla:** `yawRho` (freno lineare dello scafo, oggi 0) solo per la barca a due, tarato sulla virata rossa di F4 (3,4 s); blu (2,9 s) e verde (5 s) di controllo, entro 1 s (errore di lettura del grafico). Poi di nuovo K1-K4, G3, S1-S3 e S6 dell'oss. 173; la velocità persa si confronta con F4 (resta il 42-53%).

**Esito della variante: la causa scritta sopra era sbagliata.** (`sperimentale/fiocco-collo/rotazione.js`) Con `yawRho` 0 la barca vira già nei tempi di F4: rossa 3,32 s (3,4), verde 4,88 (5), blu 2,08 (2,9). Tarando sulla rossa viene 0,086: verde 5,05, blu 2,15, velocità rimasta 49-69% invece di 50-70%. Non cambia niente di utile: **`yawRho` resta 0**. K1 resta **non passato, 0,14 s**: il momento è quello misurato in F216 e non si alza per far passare il criterio. Il fiocco a collo serve soprattutto a uscire dal vento quando la barca è ferma (K2).

**Esito (1.4.52), dopo la revisione indipendente:**

| # | Risultato | |
| --- | --- | --- |
| K1 | guadagno medio 0,11 s, mediana 0,06, da 0,05 a 0,85; mai più lenta | **no** |
| K2 | 30 su 30: 2,7-11,3 s; senza <kbd>C</kbd> mai a 45° entro 60 s | sì |
| K2b | aggiunto: <kbd>C</kbd> premuto dopo 2, 4, 10 s, quando va già indietro: 224 volte su 224, in 1,7-10,5 s; altre 46 erano già ripartite da sole | sì |
| K3 | 0 scuffie su 1296, 20,8° sopravento al più | sì |
| K4 | 41%, 41%, 52% di velocità persa a 6, 10, 14 nodi, tenendo <kbd>C</kbd> dopo una virata | sì |
| K5 | 0 passi diversi su 192.000; Deriva identica | sì |
| K6, K7 | `collaudo_fiocco_collo.py`; teste a 86 cm di bolina, 72 in poppa | sì |

- **Trovato dal revisore:** <kbd>C</kbd> non funzionava da 14 nodi se la barca indietreggiava oltre 1 nodo (K2 premeva solo a velocità zero); momento alto del 32%, perché F216 divide per area^1,5 e non per area × lunghezza (errore del banco P5: con quella scala K1 dava 0,14 s); F216 è uno yacht di 70 piedi in scala 1:17, non una barca da Coppa America; salto di forza a 90°; due difetti di disegno e scritta.
- **Trovati prima:** il banco di K1 lasciava vuoti alcuni tempi (arrivo a 45° esatti, ora a 40°); premendo <kbd>C</kbd> appena ripartiti il lato si leggeva da un dato vecchio. In K2b non si contano le barche già uscite da sole (prua oltre 36° o almeno 0,5 m/s in avanti): nella prima stesura contavano come fallite.
- **Limite:** se si tiene <kbd>C</kbd> virando e la barca si ferma prima di passare il vento, il fiocco resta dal lato vecchio: bisogna lasciare e ripremere.
