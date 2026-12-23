# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 23 dicembre 2026 (ultima versione **1.4.70**, tag `v1.4.70`; versione di prova con `?prova`). La pagina di prima del riordino: `archivio/STATO-28nov.md`.*

## Dove siamo

- **21-22 dic, 1.4.64-65:** allenamento fino a 24 barche, «guardano tutte» (`vhsoy`); non vale per il record. Molte fuori tempo (215).
- **22 dic, 1.4.66 (voce 216):** Fiocco con 24 barche e «guardano tutte»: guida prima del via e frenata aiutata (dichiarata nel menù, mai vicino al giocatore): contatti fra rivali **−42,5%**. Deriva non confermata, resta com'è.
- **23 dic, 1.4.67 e 1.4.68 (voce 218), stesso caso:** strambano per cedere e prima del via non virano addosso (**−25,7%**); poi **«sempre avanti»**, idea di Ale (`js/fantasmi.js`): altri **−26,9%**, alle boe −52% (300 regate, §9.29). Si spegne sopra 30 ms a fotogramma (Ale: 21).
- **23 dic, 1.4.69: anche la Deriva con 24 barche**, contatti fra rivali **−61,1%** (§9.31). Poi numero di barche (§9.23), giro completo e mappa.
- **23 dic, 1.4.70:** le preferenze e le scelte dell'allenamento restano salvate (oss. 193).
- **In corso, Fiocco prima del via (oss. 189-190, §9.32-§9.34), gioco non toccato:** cause contate; «sempre avanti» anche prima del via fa −42/−46% di contatti nelle anteprime, ma a rigore non passa (colpe del pilota 23 → 26; ritardi al limite): decide la conferma, semi 220401-220500 (`leggi_via.py` e `leggi_218.py --rif srqvcka`). **Ritardi: nessun rimedio riuscito**; resta da provare chi cede dopo il lancio (36% dei ritardi).
- **Voce 210 (studio, `PROPOSTA-VOCE-210.md`):** la partenza regge fino a 24 barche; il limite è il percorso (più del doppio dei contatti per barca).
- **20 dic, 1.4.63 (207-209):** i rivali non girano più addosso a chi devono lasciar passare (−57% Fiocco, −52% Deriva).
- **114, parte delle boe: chiusa senza entrare** (19 dic), dieci varianti, nessuna passa (`PROPOSTA-VOCE-114-BOE.md`).
- **Fiocco nella prova** (`?prova`), storia nel `CHANGELOG.md` dalla 1.4.47: navigazione libera con E/D, F e C, prodiere al trapezio, filetti, rotta ottimale e layline sue, regate coi rivali. Fatte F1, F2.0, F2.1, F2.2 (`PROPOSTA-FIOCCO-F2.md`); restano F2.3 (il pannello, 198) e F3 (lezioni, carriera). Difetti noti: la virata data in fretta costa meno di quella accompagnata (nel 470 vero il contrario); qualche scuffia sottovento virando in raffica a 19-22 nodi. **193:** fuori solo P3 (vento forte). **Proposta pronta per il via:** 191 P2.
- **Il gioco:** Scuola chiusa; Deriva con lezioni 21-25, torneo con lo scarto, giornate di vento, regata leggera, cancello, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach (`IL-GIOCO.md`). Fermi: oss. 147 e 150, onde (88) fino al Gennaker.

## Cosa aspetta Ale

- **Il via** alla 191 P2 (arrivo di lato). Registri e allegati di GitHub: permesso dato il 18 dic (anche i server gemelli, `METODO.md`).
- **Da giocare:** Fiocco e Deriva, 24 barche, «guardano tutte» (1.4.69): i rivali che frenano o cambiano rotta sembrano naturali? La gara va liscia o a scatti?
- **Da guardare:** il velista nella 1.4.45 (poppa e scuffia; i particolari dopo, prolunga compresa). **Da giocare:** il Fiocco (`?prova`): virate in raffica, tasto C, prodiere, barra del fiocco, **filetti (posizione sul fiocco approvata da Ale; quello della randa spostato nella 1.4.57: va bene ora?)**; allenamento coi rivali misti; cancello, suoni in cuffia, regata leggera.
- **Da fare:** 12 volti dei quattro Coach, quando vuoi. **Velista:** domande C1-C5 (`DOMANDE-AL-VELISTA.md`).
- **Carriera aperta (185):** decisa in `CARRIERA.md`, prototipo in `sperimentale/carriera-185/`; la prova resta un cantiere.
- **Regate di Ale e Lucio:** a ogni regata nuova Claude rilegge giuria e rivali (`tests/rivedi_regate.py`, `STATISTICHE-REGATE.md`). **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 12 dic). **Lucio:** oss. 135 e lezione 11.

**Mappa del gioco** (pagina per Ale, stesso link, si aggiorna a ogni fine blocco insieme a questa pagina): https://claude.ai/artifact/FUqqri6oT1ZyJmGSst3HS4

## A inizio sessione

1. Leggere questa pagina e `DA-FARE.md`; `git status --short` (i file non tracciati dell'ambiente si lasciano fuori). **E `gh run list --workflow collaudi.yml -L 3`: un giro rosso si legge per intero prima di cominciare** (`METODO.md`, 14 dic).
2. **Chiedere ad Ale se i crediti sono tornati:** da quello dipende se si parte da una voce grossa o da lavori leggeri.
3. Se ci sono regate nuove: `tests/freno.py 64 55 .venv-collaudi/bin/python tests/rivedi_regate.py` (giuria e rivali in `STATISTICHE-REGATE.md`) e ricordargli il disco esterno.
4. «Via già dato» = si esegue quando i crediti ci sono; senza il via si scrive solo la proposta.

## Come si lavora qui

- Due fermate per ogni compito (`METODO.md`, `CLAUDE.md`), soglie scritte prima. Commit e push li faccio io (file uno per uno, mai `git add -A` né `--force`). Le scelte tecniche le fa Claude e le dichiara. **Si fa il giro di tutta `DA-FARE.md`, poi si guarda cosa resta.**
- **Collaudo:** `.venv-collaudi/bin/python tests/freno.py 64 55 .venv-collaudi/bin/python tests/collaudo_nome.py` (Firefox: `BROWSER=firefox` davanti). Veloci: `node tests/fisica/polare.js`, `raffiche_e_virate.js`, `impronta1b.js`, `tests/collaudo_versione.py`, `tests/controllo_commenti.py`. In background con `run_in_background`, un comando per volta.
- Con `#collaudo` le regate restano corte (serve `--lungo`); apertura e corsa in un solo `evaluate`, pagina nuova per regata. Solo alcuni script accettano `RADICE=cartella` (copia del gioco); gli altri leggono `index.html` del repo.
- A ogni cambio della guida dei rivali i confronti al bit dei collaudi passano alla versione nuova (quale: `RIF` in ogni file).
- **GitHub:** lettura di un giro intero: `bash tests/leggi_giro.sh ID NOME [--dettaglio]`; `gh workflow run collaudi.yml` (`allowed_domains` github.com e api.github.com); registri di un pezzo: `gh api --allow-escape-sequences repos/calle76/scuola-di-vela/actions/jobs/ID/logs`. Online: https://calle76.github.io/scuola-di-vela/
- Scrivere fuori dal repo solo con percorsi esatti e l'ok di Ale. Mai `//` a metà riga in `js/`.

## Decisioni di Ale ancora valide

- I «via» alle correzioni grosse si danno tutti insieme quando i crediti sono ripristinati. Con pochi crediti: testi, collaudi, proposte.
- Altre batterie del circuito: restano a sorteggio. «Rifai questo tratto» e domande sulle penalità: nel Coach dopo Deriva. Coach «scarso» = 6° (`DECISIONI.md`).

## Dove sta cosa

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 193), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F229), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
