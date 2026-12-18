# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 18 dicembre 2026 (gioco pubblicato alla **1.4.46**, tag `v1.4.46`; versione di prova con `?prova`). La pagina di prima del riordino: `archivio/STATO-28nov.md`.*

## Dove siamo

- **18 dic, via di Ale a tutto** («vai con tutti i numeri»; `DECISIONI.md`). Pubblicate: **1.4.43** (velista che passa da un lato all'altro), **1.4.44** (196: rivali misti sempre 2-3 esperti su 5), **1.4.45** (194 pezzi 2-3: velista avanti in poppa, scuffia disegnata). **Non tutte verdi, visto dopo dal revisore indipendente:** dalla 1.4.44 il confronto al pixel della schermata di regata (`riquadro_bandiere` Q6b) era rosso, cambio voluto dei rivali misti mai dichiarato; sistemato nella 1.4.47. Non entrato il «busto dentro col vento leggero»: la fisica a 6 nodi tiene il velista sporto a metà (domanda sulla fisica, voce nuova).
- **1.4.46 (191 P1):** col vento leggero bolina più corta (360 m a 6 nodi, 440 a 7): primo arrivato in 20-21 minuti invece di 23-26. Accettato da Ale un numero fuori: virate per bolina −20,6% a 6 nodi. Prossimo: P2, arrivo di lato.
- **195 B, quarta prova (non ancora nel gioco):** la terza sbagliava un contatto vero (29/11, Verde che orza addosso alla Rossa); la quarta lo rimette a posto. Manca la misura dei rovesci (giro 50323425219: GitHub rifiuta ora il download, lo scarica Ale) e il rosso di `collaudo_momenti`. Pronta in `sperimentale/voce-195/v1447.patch`. **1.4.47 pubblicata: livello Fiocco nella prova** (`?prova`): navigazione libera con la barca a due, E/D fiocco, F farfalla; Deriva identica. **193:** banchi fatti, fuori P3 (vento forte). **Proposte pronte per il via:** 191 P2, 114 boe.
- **Il gioco:** Scuola chiusa; Deriva con lezioni 21-25, torneo con lo scarto, giornate di vento, regata leggera, cancello, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach (`IL-GIOCO.md`). Fermi: oss. 147 e 150, onde (88) fino al Gennaker.

## Cosa aspetta Ale

- **Il via** alle proposte 191 P2 (arrivo di lato) e 114 boe (decisione unica per la coppia, passa dietro). Registri e allegati di GitHub: permesso dato il 18 dic (anche i server gemelli, `METODO.md`).
- **Da guardare:** il velista nella 1.4.45 (poppa e scuffia; i particolari dopo, prolunga compresa). **Da giocare:** allenamento coi rivali misti; cancello, suoni in cuffia, regata leggera.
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

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 170), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F219), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
