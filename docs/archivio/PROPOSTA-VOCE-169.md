# Voce 169 — Affidabilità dei collaudi (fermata 1)

*8 dicembre 2026, sera, Opus. Chiesta da Ale («ricontrolla i test, che siano affidabili, se c'è qualcosa da migliorare»). Misure con `tests/storia_esiti.py` sui giri scaricati (58 giri, 344 pezzi, 6881 esiti, 23 giri completi).*

## Cosa regge

- **Nessun collaudo instabile:** 24 casi in cui lo stesso collaudo è girato due volte in giri diversi con gioco, collaudi e patch identici: sempre lo stesso esito. Le differenze che sembravano instabilità venivano tutte da collaudi cambiati fra un giro e l'altro. Il campione è piccolo (24): si riguarda a ogni giro con lo stesso strumento.
- **I fallimenti noti sono severi:** valgono solo con le righe identiche; un numero diverso, anche in meglio, torna rosso.
- **I mutanti della giuria** (voce 115, 13) sono stati tutti presi; la 43.1(a) cieca è stata corretta allora.

## Cosa non va (in ordine di peso)

1. **Il giro completo è quasi sempre rosso: 2 verdi su 23.** I rossi abituali: `triangolo` (Firefox, 9 su 23, difetto vecchio dalla 1.3.87, non fra i noti), `avversari1b` (Firefox), i confronti al bit (`coach`, `storico_rivali`, `regole_15_16`, `freccia`, `invarianti`) rossi «attesi» a ogni cambio della guida dei rivali. Un rosso nuovo si perde fra quelli abituali; alla 1.4.11 il riferimento al bit non era stato spostato e nessuno se n'era accorto subito.
2. **Tre collaudi non danno mai un verdetto:** `collaudo_rotta`, `collaudo_fasce`, `collaudo_pilota_lezioni` (veloce) sono «da controllare» in 46 giri su 46: stampano numeri da confrontare a mano con `COLLAUDI.md`. Non se ne accorgerebbero di un errore.
3. **104 collaudi su 126 non hanno una controprova** (né in `controprove.py` né fra i mutanti): non sappiamo se cadrebbero davanti a un errore vero.
4. **La giuria della regola 18 ha un buco non coperto:** il caso del velista (voce 168, 18.1(a) con poggiata in boa) non è in nessun collaudo né nel banco dei casi.
5. **Tre voci dei noti erano vecchie** (passavano in tutti gli ultimi tre giri): **tolte subito** (`avversari_deriva` Chromium, `regola18` Firefox, `partenze` Firefox).

## Proposta

| Parte | Cosa | Criterio (atteso nostro) |
| --- | --- | --- |
| A | Nel riepilogo del giro una sezione **«CAMBIATI AL BIT»** separata dai rossi: un confronto al bit che cambia va lì, con la versione di riferimento; il giro è rosso solo se la voce del `CHANGELOG.md` della versione non lo dichiara (riga «cambia al bit: nomi»). | mutante: un cambio della guida non dichiarato fa rosso; dichiarato, no |
| B | `rotta`, `fasce`, `pilota_lezioni` (veloce): il confronto con l'atteso scritto in `COLLAUDI.md` diventa automatico, con le stesse soglie. | 3 mutanti (uno per collaudo) cadono; giro senza mutanti verde |
| C | `triangolo` T2b/D1: o si corregge il difetto (voce 105) o entra fra i noti con il via di Ale. | dopo C, sul gioco di oggi almeno 1 giro completo verde |
| D | Una controprova (mutante) per i 10 collaudi lunghi più usati che non ne hanno: `percorso_lungo`, `triangolo`, `non_partite`, `partenze`, `giri_avversari`, `regola18`, `allenamento`, `torneo`, `invarianti` (I3-I6), `coach_regata`. | ogni mutante cade nel suo collaudo |
| E | Con la 168: una scena della 18.1(a) alla boa nel banco dei casi. | dentro la 168 |

Costo stimato: A e B piccoli (solo `tests/`), D medio (10 giri mirati), C dipende dal difetto. Nessuna parte tocca `js/` o `index.html` (salvo C se si corregge il difetto).

## Serve da Ale

Il via («via 169»), e su C: correggere il triangolo o metterlo fra i noti.

## Esito (8 dic sera, via di Ale: «via 169, correggere triangolo»)

- **A fatta** (`tests/noti.py`, `tests/lancia_tutti.sh`): segno `[al bit]` nei cinque confronti al bit; sezione «CAMBIATI AL BIT» che non fa rosso solo con la dichiarazione «cambia al bit rispetto alla vX.Y.Z: nomi» nella prima voce del CHANGELOG. Provata su cinque uscite: non dichiarato → rosso; al bit più un fallimento vero → rosso; dichiarato → sezione a parte; dichiarato per un altro collaudo → rosso; riferimento diverso → rosso. Usata davvero con la 1.4.17 (coach, storico_rivali).
- **B fatta:** `rotta` (R0-R3), `fasce` (F0-F2: le fasce di tempo restano a `collaudo_medaglie`), `pilota_lezioni --veloce` (uscita 1 se c'è un caso da guardare) ora decidono da soli e sono «chiari» nel giro; mutanti presi 3 su 3, neutre verdi 3 su 3 (`controprove.py --solo rotta|fasce|pillez`). Restano «ambigui» `pilota_lezioni` semi 1-100, `competizione` (tastiera) e `partenze`: da fare come questi.
- **C fatta, 1.4.17:** la causa non era la misura del distacco (prima ipotesi provata e scartata: D1b dopo la boa 2 da 51/55 a 14/55) ma la rotta dei rivali all'arrivo del triangolo. Numeri nel `CHANGELOG.md`.
- **D fatta:** sette mutanti (`sperimentale/mutanti/d1-d7`), un giro mirato ciascuno (48159109284-48159150012). **Presi 7 su 7 in Chromium e 6 su 7 in Firefox:** d1 bolina 560 m → `percorso_lungo` P2 (vede i lati); d2 rivali dietro la linea → `non_partite`, tutte e quattro le regate; d3 giro dei rivali a metà → `giri_avversari` G1 (0 giri giusti su 258) e G4; d5 punti di chi non arriva → `torneo` C1 e C2; d6 distacco del Coach +3 s → `coach_regata` P2 (ma solo 3-5 commenti sul distacco controllati per giro: pochi); d7 distacco all'80% → `triangolo` D1 e D1b. **Cieco in Firefox:** d4 (vento dell'allenamento diverso dal torneo) passa in `allenamento`, perché in Firefox A1 è solo riportato (due pagine con lo stesso codice non vengono identiche: dichiarato nel collaudo). Da fare: un A1 per Firefox che confronti con una tolleranza invece che al bit.
- **Riferimento al bit portato alla v1.4.17**, controllo 48161314708 verde (coach, storico_rivali).
- **E:** con la voce 168.

## Seguito (8 dic notte): le cose piccole

- **`partenze` chiaro:** la seconda parte (ritardi e geometria) ha un esito P0-P6 con le soglie scritte in `lancia_tutti.sh` dal 13 ottobre (con 3 e 5 minuti ritardo mediano entro 12 s, distanza minima all'avvio 20 m, avvicinamento minimo 14 m, nessun non partito, da soli una barca, nessun errore). Sul gioco: OK (distanza minima 20,2 m, al limite). Il criterio (1) resta il noto già accettato. **Mutante (rivali dietro la linea dopo lo sparo) non visto dalla parte P:** mediana 2,1 s, nessun non partito, solo il massimo sale da circa 20 a 40 s; lo prende il criterio (4) dello stesso collaudo. La parte P è una rete larga, detto qui.
- **`competizione` (tastiera) chiaro:** «non valido» esce con 3, che il giro mette fra i NON VALIDI.
- **`pilota_lezioni` semi 1-100 chiaro:** i casi da guardare sono righe di fallimento (`NO  - …`); i tre di oggi (5.8 4, 6.2 2, 6.3 4 su 100, identici nei due browser in cinque giri) sono fra i noti riga per riga: un numero diverso o un caso nuovo fa rosso (provato su tre uscite).
- **`allenamento` A1i:** le impostazioni all'apertura (vento e forza, percorso, lati, giri, rivali, posizioni) identiche fra allenamento e torneo, in tutti e due i browser: in Firefox ora decide. Sul PC in Firefox 40 su 40, e anche al bit 40 su 40 (la differenza di Firefox che rendeva il bit solo riportato forse non c'è più: da guardare nel giro completo). Controprova col mutante d4: giro mirato.
- **`coach_regata` P2d:** almeno un commento sul distacco controllato (guardia contro lo zero; oggi 3-5 per giro).
- **Collaudi ancora «ambigui» nel giro: nessuno.**
