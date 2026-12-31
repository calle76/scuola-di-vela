# Voce 170 — Controprove per i collaudi che non ne hanno (fermata 1)

*9 dicembre 2026, Opus. Chiesta da Ale dopo la 169 («quando li testerai?»); ordine deciso da Ale: prossima sessione, prima della 168.*

**Perché:** dopo la 169 circa 90 collaudi (quasi tutti brevi) non sono mai stati provati con un errore messo apposta: sappiamo che passano, non che cadrebbero.

**Come:**
1. **Giro su GitHub per `tests/controprove.py`** (nuovo, piccolo): lancia le righe della tabella a gruppi (`--solo`), un lavoro per gruppo e browser, sotto i 20 lavori insieme. Nasce con la sua prova: una riga mutante che deve risultare presa e una neutra che deve restare verde, più una riga sbagliata apposta (mutante che non cambia niente) che deve risultare «non presa».
2. **Una riga mutante e una neutra per collaudo**, scritte prima di lanciarle partendo dai criteri in testa al collaudo, non da come è fatto. Ordine: (a) salvataggi e carriera (ricarica, carriera, carriera_file, carriera_intera, medaglie, libretto, stagione, bacheca, nazionale); (b) punti e regole (giri, penalità, linea, segnali, regola17, 431a, cono, layline, distacchi); (c) lezioni ed esami; (d) disegno, schermate, suoni, menu.
3. Quelli non presi si elencano, uno per uno: rinforzare il collaudo o accettarlo dichiarandolo.

**Criteri (attese nostre):** mutanti presi almeno 90%; neutre rimaste verdi 100%; il gioco (`js/`, `index.html`) non cambia.

**Modello:** Opus per il punto 1 e per i gruppi (a) e (b); Sonnet per (c) e (d).

## Esito (9 dicembre 2026, Opus; fermata 2)

**Passo 1 fatto.** `.github/workflows/controprove.yml`: un lavoro per collaudo e browser (mutante e neutra insieme), al massimo 18 insieme; `tests/controprove.py` ha `--matrice` (i collaudi di un gruppo, anche più inizi separati da virgole) e `--prova`. **Prova dello strumento** (giro 48256318527): mutante vero preso, neutra verde, mutante finto (un commento) «non preso»: lo strumento distingue.

**Gruppo a** (salvataggi e carriera, 9 collaudi; giri 48256318527 e 48261311063): neutre **18 su 18** verdi; mutanti **12 su 18** al primo giro, **18 su 18** dopo la correzione qui sotto.
- Presi subito: `ricarica` (Suoni non ricordato), `carriera` (stesso salvataggio: cade su K2), `carriera_file` (C1 fantasmi persi), `carriera_intera` (I1 voto 19), `medaglie` (M3d 0 su 6), `libretto` (L2 10 punti invece di 9).
- **Difetto dei collaudi trovato:** `bacheca`, `stagione` e `nazionale` vedevano il mutante (righe «NO», «ESITO: FALLITO») ma uscivano con 0, e il giro decide i collaudi «chiari» solo dal codice d'uscita. Stesso difetto in altri cinque: `finale_amico`, `nazionale_amico`, `sei_barche`, `stagione_amico`, `scheda_rivali` (questo non è nel giro). Corretti tutti e otto (`sys.exit(1 if errori else 0)`). Nei giri vecchi era tutto OK davvero, tranne **`sei_barche`: falliva di nascosto dalla nascita** (14 nov; N2, contatti nei primi 25 s, criterio non passato e 1.2.38 chiusa così da Ale; nei giri notturni 48-65 regate su 100 a novembre, 9 su 100 nella 1.4.17; più N4, il tempo di calcolo, 1,84-2,28 contro 1,8 in Firefox su GitHub). Ora è fra i noti (`fallimenti_noti.txt`: N2 «==» per browser, N4 «~~» di tempo); `noti.py` sa combinare le due voci nello stesso collaudo (controprova: una riga N2 cambiata, una riga in più o una in meno danno rosso).
- **Perché non si ripeta:** `tests/controllo_uscite.py` (fra i controlli di ogni push, ora sette): ogni collaudo chiaro del giro deve avere un'uscita diversa da 0. Controprova: sulla versione di ieri trova i sette del giro, su una copia rotta apposta trova quello rotto.

**Gruppo b** (punti e regole, 8 collaudi; giro 48261743319): neutre verdi in tutti; mutanti presi in `cono` (K1), `distacchi_testo` (D1), `layline` (P2), `linea` (tempo non interpolato), `penalita_testo` (P1), `distacchi` (vedi sotto), in tutti e due i browser. **Non presi:**
- `431a` con la sola giuria della 43.1(a) della voce 105 spenta (`V105B`): uscita identica (22 su 22), perché dalla 1.3.96 la stessa colpa la dà anche l'esonero della voce 138 (`V138`). Mutante equivalente, non collaudo cieco. Un secondo mutante, **scritto dopo aver visto il giro (dichiarato)**, spegne tutte e due: preso (colpa giusta 1 su 23 in Firefox, 2 su 22 in Chromium; giro 48263811004). Nota per la voce 112 (interruttori): su queste scene `V105B` non serve più.
- **`regola17`: il collaudo non distingueva più la correzione della voce 98** (con `V98` spenta 2 contatti su 20, soglia «al massimo 2»; alla 1.3.78 erano 14). **Rinforzato (Ale, 9 dic: «rinforzalo»):** ogni variante si gioca anche su una copia del gioco con `V98` spenta; criteri scritti prima di misurare: R0 almeno 4 contatti senza la correzione (sotto, NON VALIDO), R1 come prima (al massimo 2 ogni 20 varianti), R2 con la correzione al massimo la metà dei contatti senza; varianti 0-39. Giro 48269926191: collaudo verde, con la correzione 0 contatti su 80 e senza 5 (Chromium: 1 dietro, 4 affiancata; Firefox: 0 e 5), **R0 passa di poco (5 contro 4)**; mutante preso nei due browser (Chromium R2: 5 contro 5; Firefox R1: 5 su 40 nella scena affiancata).

**Criteri:** mutanti presi almeno 90%: gruppi a e b insieme, sui primi mutanti scritti, 18 su 18 (a, dopo la correzione dell'uscita) e 12 su 16 (b, distacchi compreso): 30 su 34, **88%, sotto la soglia** (i 4 non presi sono `431a` e `regola17` nei due browser). Dopo il secondo mutante della `431a` e il rinforzo di `regola17`: 34 su 34. Neutre verdi **100%**. Gioco (`js/`, `index.html`) **non cambiato**.

## Esito dei gruppi c e d (9 dicembre 2026, Sonnet; fermata 2)

**Fatto:** 29 collaudi con un mutante e una neutra (`v170c-`: quiz, rivedere, esame_nuove, carriera_esame, esercizi_regata, lezione_salti, stare_fermi, ordine_scuola, ricomincia; `v170d-`: schermate, riquadro_regata, riquadro_bandiere, suoni, suoni_si_sentono, suoni_zoom, menu, menu_livelli, nomi, pulsanti, vista, campo_q, freccia, segnali_deriva, scuffia_arrivo, orologio_giri, errore_file, nomi_rivali, suggerimento, laboratorio). Mutanti scritti dai criteri in testa, controllati che si applichino (uno no, corretto prima del lancio). Giri: 48273752469 (c), 48279032086 e 48281017533 (d), 48300730369 e 48300737659 (rifacimenti), 48322959363. Fuori dai gruppi, di proposito: `etichette` (metro sul numero di disegni, 10 minuti), `fantasma` (nessun criterio scritto), i collaudi di fisica; `lezioni`, `esame`, `deriva_lezioni`, `pannello_lezioni`, `pilota_lezioni`, `pannello`, `moviola` avevano già le righe.

**Neutre:** verdi in tutti, nei due browser (`suoni_si_sentono` solo Chromium: in Firefox senza schermo l'audio resta sospeso), dopo la correzione qui sotto.

**Mutanti presi:** 27 collaudi su 29 al primo mutante buono, nei due browser. Non presi:
- **`lezione_salti`** (mutante 1: limite di virate in `fatto` a 99): **mutante incompleto, non collaudo cieco.** La bocciatura di chi vira sugli scarsi sta in tre punti (`fatto`, `es.prima`, «Hai virato più di 2 volte» in `saltoEsFallito`). Il mutante 2 ne spegneva due. Il **3 (scritto dopo aver visto i giri, dichiarato)** cambia la costante `virate` e spegne `es.prima`: preso nei due browser (L1, pilota B).
- **`esercizi_regata`** (C1 «Parti veloce», soglia 3,5 nodi tolta in `fatto` e in `fallito`, mutante 1 e 2): **non preso in nessuno dei due browser, in tutti e due i mutanti. Il collaudo non vede il mutante.** Causa: il pilota che sbaglia C1 («tardi») sbaglia sul tempo (taglia dopo 5 s, 0 su 10), non sulla velocità; chi completa è sempre veloce (R6 controlla la velocità solo su di loro). Nessun pilota taglia la linea in tempo ma piano.

**Proposta per rinforzare `esercizi_regata`** (da approvare, non fatta): un pilota «piano» per C1 che parte vicino alla linea e cazza solo al via (come dice l'intestazione, E2), oppure, più semplice e deterministico, un controllo diretto di `esercizio.fatto` con un `es` costruito a mano (taglio a 3 s e 2 nodi → falso; a 3 s e 4 nodi → vero). Soglia: boccia il mutante 1 e il 2 in tutti e due i browser.

**Difetto dello strumento trovato (e corretto):** `riquadro_bandiere`, `campo_q` e `freccia` confrontano con una versione vecchia con `git archive` dalla cartella della copia, che sta dentro `tests/output/`: l'archivio dava vuoto, e anche la neutra cadeva. Ora `controprove.py` lancia i collaudi con `GIT_DIR` del repository. Un mio errore nel mezzo (un commento a metà riga che si mangiava il codice) ha fatto fallire subito un giro intero (nessun risultato): corretto, riprovato in locale.

**Rinforzo fatto (Ale: «fallo qui», 9 dic):** `collaudo_esercizi_regata.py` ha il controllo **R8**: il criterio di C1 su 6 casi costruiti a mano (2 e 3,4 nodi: no; 6 s: no; in anticipo: no; 4 nodi a 3 s e 3,6 a 5 s: sì); passa sul gioco vero. Giro 48328771212: mutante 1 e 2 **presi** nei due browser (R8), neutra verde. **Criteri finali: mutanti 29 collaudi su 29 (100%) dopo i secondi mutanti dichiarati; neutre verdi 100%.** Voce 170 chiusa.

**Criteri:** mutanti presi almeno 90%: 28 su 29 collaudi (97%); neutre verdi 100%. Gioco (`js/`, `index.html`) non cambiato.

