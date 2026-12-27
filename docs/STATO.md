# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Da fare: `DA-FARE.md`.

*Aggiornato: 27 dicembre 2026 (ultima versione **1.4.88**, tag `v1.4.88`; versione di prova con `?prova`).*

## Dove siamo

- **21-24 dic, 1.4.64-74 (voci 214, 216, 218):** allenamento fino a 24 barche con «guardano tutte» (non vale per il record); i rivali guardano avanti (`js/fantasmi.js`). **Aperto: ritardi alla partenza nel Fiocco 24, nessun rimedio riuscito;** la conferma di `e.patch` (giro 51565734123, `PROPOSTA-VOCE-218.md` §9.40) è finita, **da leggere**.
- **24-26 dic, 1.4.75-81 (voce 219): vele e venti, elenco chiuso** (attesa dei rivali del Fiocco non misurata con 24 barche).
- **Manovre, voce 222: chiusa, tranne la farfalla** (`PROPOSTA-VOCE-222.md` §22-28). 1.4.83-87: rivali che virano e finiscono i giri con 2-3 nodi, equipaggio del Fiocco in virata, colpo della strambata più piccolo. **Due virate studiate, gioco non toccato (§26-28):** a 2-3 nodi nessuna prova che sia troppo facile; il Fiocco non riparte troppo presto, ma con la barra veloce rallenta troppo poco (58% contro 34-45%).
- **1.4.88: tabelle dei rivali del Fiocco rifatte (219 §29).** 24 barche: contatti 146 → 139, ma boe sbagliate 9 → 15 e contatti prima del via 53 → 70 (nella 218); a 6 barche niente cambia. **ORA:** 3D (220, `sperimentale/altura-3d/`): mare liscio da Ale (58 fps); aspetto Lucio e Massimo. **Dopo:** carriera e Coach, decise il 27 dic (`IDEE-CARRIERA-COACH.md`): tre dialoghi in bozza, poi proposta; previsione della frenata con `aiuto216`; ritardi (218), dall'oss. 204; tattica (217), stagioni (221). Le modifiche contro gli scontri si tengono (Ale).
- **Tre regate rilette il 27 dic (oss. 210-212):** una barca manca la prima boa perché lei e un'altra cedono a vicenda (218); il gioco non dice niente se un rivale deve scansarsi per il giocatore.
- **Voce 210 (studio, `PROPOSTA-VOCE-210.md`):** la partenza regge fino a 24 barche; il limite è il percorso.
- **Fiocco nella prova** (`?prova`), storia nel `CHANGELOG.md` dalla 1.4.47: navigazione libera con E/D, F e C, prodiere al trapezio, filetti, rotta ottimale e layline sue, regate coi rivali. Fatte F1, F2.0, F2.1, F2.2 (`PROPOSTA-FIOCCO-F2.md`); restano F2.3 (il pannello, 198) e F3 (lezioni, carriera). Difetti noti: la virata data in fretta costa meno di quella accompagnata (nel 470 vero il contrario); qualche scuffia sottovento virando in raffica a 19-22 nodi. **193:** fuori solo P3 (vento forte). **Proposta pronta per il via:** 191 P2.
- **Il gioco:** Scuola chiusa; Deriva con lezioni 21-25, torneo con lo scarto, giornate di vento, regata leggera, cancello, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach (`IL-GIOCO.md`). Fermi: oss. 147 e 150, onde (88) fino al Gennaker.

## Cosa aspetta Ale

- Registri e allegati di GitHub: permesso dato il 18 dic (`METODO.md`).
- **Da giocare:** Fiocco e Deriva, 24 barche, «guardano tutte»: i rivali sembrano naturali? La gara va liscia?
- **Da guardare:** il velista nella 1.4.45 (poppa e scuffia; i particolari dopo, prolunga compresa). **Da giocare:** il Fiocco (`?prova`): virate in raffica, tasto C, prodiere, barra del fiocco, **filetti (posizione sul fiocco approvata da Ale; quello della randa spostato nella 1.4.57: va bene ora?)**; allenamento coi rivali misti; cancello, suoni in cuffia, regata leggera.
- **Velista:** domande C1-C6, e G1-G2 sulla farfalla (`DOMANDE-AL-VELISTA.md`).
- **Da decidere:** un avviso quando un rivale con la precedenza deve scansarsi per il giocatore, anche senza contatto? (oss. 210)
- **Carriera aperta (185):** decisa in `CARRIERA.md`, prototipo in `sperimentale/carriera-185/`; la prova resta un cantiere.
- **Regate di Ale e Lucio:** a ogni regata nuova Claude rilegge giuria e rivali (`tests/rivedi_regate.py`, `STATISTICHE-REGATE.md`). **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 26 dic). **Lucio:** oss. 135 e lezione 11.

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

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 212), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F251), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
