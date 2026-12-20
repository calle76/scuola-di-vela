# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 20 dicembre 2026 (gioco pubblicato alla **1.4.63**, tag `v1.4.63`; versione di prova con `?prova`). La pagina di prima del riordino: `archivio/STATO-28nov.md`.*

## Dove siamo

- **20 dic sera, voce 210 (studio, gioco non toccato; tutto in `PROPOSTA-VOCE-210.md`):** la partenza regge fino a 24 barche (Deriva confermata; Fiocco no, P5 a 12 e 16) con linea lunga 11,7 m a barca e conti a turno; il limite di una regata con una partenza sola sono le boe: già 8 barche non passano R2. Partenze a gruppi da 8 ogni 5 minuti: contatti quasi come oggi fino a 24 (primo giro, 36 regate), ma la Deriva scuffia di più a 14 nodi (causa da trovare). Ale: «in pratica sono regate da 8». **Prossimo: proposta «giro di boa in fila»** per i rivali, provata nella copia su 8, 12 e 16 barche con una partenza sola.
- **20 dic, 1.4.63 (voci 207-209):** i rivali non girano più addosso a chi devono lasciar passare (contatti di quel tipo −57% Fiocco, −52% Deriva; in tutto −8% e −11%) e la giuria in quei casi dà ragione al giocatore (resta sbagliato il caso ufficiale 92, voce 213); «stringi troppo» nel Fiocco; nodi di vento istantanei sul mare; istruzioni corte. 1.4.62 (200): virata del Fiocco come il 470 vero. 1.4.61: regate coi rivali, sempre sei barche. Il pannello (198) quando Ale può guardare le bozze.
- **19 dic, tutte passate dal revisore indipendente:** **1.4.48** (195 B: chi scansa resta esonerato per tutta l'accostata; rovesci a metà accostata −95%), **1.4.49** (Fiocco: la barra che dice quanto è cazzato o lascato), **1.4.50** (rotta ottimale mai più lenta della barca, boe sempre girate dal lato giusto; un criterio non passato, dichiarato).
- **114, parte delle boe: chiusa senza entrare** (19 dic). Dieci varianti, nessuna passa; l'ultima, con chi cede che rallenta: zig-zag −55%, ma contatti alla boa da 14 a 25 su 150 regate (soglia 16). La guida alla boa resta quella di prima (`PROPOSTA-VOCE-114-BOE.md`, in fondo: cosa servirebbe per riaprirla).
- **Fiocco nella prova** (`?prova`), storia nel `CHANGELOG.md` dalla 1.4.47: navigazione libera con E/D, F e C, prodiere al trapezio, filetti, rotta ottimale e layline sue, regate coi rivali. Fatte F1, F2.0, F2.1, F2.2 (`PROPOSTA-FIOCCO-F2.md`); restano F2.3 (il pannello, 198) e F3 (lezioni, carriera). Difetti noti: la virata data in fretta costa meno di quella accompagnata (nel 470 vero il contrario); qualche scuffia sottovento virando in raffica a 19-22 nodi. **193:** fuori solo P3 (vento forte). **Proposta pronta per il via:** 191 P2.
- **Il gioco:** Scuola chiusa; Deriva con lezioni 21-25, torneo con lo scarto, giornate di vento, regata leggera, cancello, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach (`IL-GIOCO.md`). Fermi: oss. 147 e 150, onde (88) fino al Gennaker.

## Cosa aspetta Ale

- **Il via** alla 191 P2 (arrivo di lato). Registri e allegati di GitHub: permesso dato il 18 dic (anche i server gemelli, `METODO.md`).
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

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 188), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F223), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
