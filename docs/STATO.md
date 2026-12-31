# A che punto siamo

**Da leggere per primo, in ogni sessione.** **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Da fare: `DA-FARE.md`.

*Aggiornato: 31 dicembre 2026 (versione **1.5.10**, tag `v1.5.10`; prova: `?prova`).*

## Dove siamo

- **ORA: la strambata col tasto E (voce 228), 1.5.7-1.5.8: la provi Ale.** Se non chiami, il fiocco resta di là finché non premi E. 1.5.6: freno in virata (230), farfalla (227). **1.5.9: l'equipaggio va avanti e indietro (203), solo disegno.** **1.5.10: fare il prodiere (229), navigazione libera: la prova Ale;** poi l'allenamento, proposta. **Proposta 202 scritta (solo la base), aspetta il via.** **Giro 52927486123 (1.5.10): annullato a metà dal giro notturno**, 5 collaudi rossi: 4 sono rimasti indietro rispetto al pannello e ai testi della 1.5.7 e 1.5.10 (`chiamata_strambata` K5, `fiocco_livello` L6, `colonna_stretta`, `vento_istruzioni` W3), da aggiornare; `timone2` solo in Firefox, pagina interrotta all'apertura. **Prossimo:** leggere il giro notturno 52933892486 (stesso gioco), correggere i 4 collaudi, poi 218. Carriera ferma finché non la gioca.
- **Carriera, voci 224 e 226, solo `?prova`** (**tutto in `TRAMA.md`**; elenco in `js/avvenimenti.js`): **1.5.5: la sfida per il posto ai migliori e la promessa al giornale** (`js/giornale.js`), `PROPOSTA-STORIE-PEZZO-3.md`. **La prova Ale.**
- **1.4.89: la protesta** (223), solo allenamento, spenta all'inizio.
- **21-24 dic, 1.4.64-74 (voci 214, 216, 218):** allenamento fino a 24 barche con «guardano tutte» (non vale per il record); i rivali guardano avanti (`js/fantasmi.js`). **Aperto: ritardi alla partenza nel Fiocco 24, senza rimedio;** la conferma di `e.patch` (giro 51565734123, `PROPOSTA-VOCE-218.md` §9.40) è finita, **da leggere**.
- **1.4.88: tabelle dei rivali del Fiocco rifatte (219 §29).** 24 barche: contatti 146 → 139, ma boe sbagliate 9 → 15 e contatti prima del via 53 → 70 (nella 218); a 6 barche niente cambia. **3D (220): fermo, non proporlo, lo riapre Ale (31 dic).** **Dopo:** ritardi (218), dall'oss. 204; previsione della frenata con `aiuto216`; tattica (217), stagioni (221).  **Regate rilette il 27 dic:** oss. 210-212
- **Voce 210 (studio, `PROPOSTA-VOCE-210.md`):** la partenza regge fino a 24 barche.
- **Fiocco nella prova** (`?prova`), storia dalla 1.4.47: navigazione libera con F, C e E (strambata), prodiere al trapezio, filetti, rotta ottimale e layline sue, regate coi rivali. Fatte F1, F2.0, F2.1, F2.2 (`PROPOSTA-FIOCCO-F2.md`); F2.3 è la 198; resta F3 (lezioni, carriera). Difetti noti: la virata data in fretta costa meno di quella accompagnata (nel 470 vero il contrario); qualche scuffia sottovento virando in raffica a 19-22 nodi. **Pronta per il via:** 191 P2.
- **Il gioco:** Scuola chiusa; Deriva con lezioni 21-25, torneo con lo scarto, giornate di vento, regata leggera, cancello, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach (`IL-GIOCO.md`). Fermi: oss. 147 e 150, onde (88) fino al Gennaker.

## Cosa aspetta Ale

- **Da giocare: la tappa di prova** (`?prova`, Deriva, «Tappa di prova», 40 minuti) **e la stagione** (Lunardi, sfida o campo, le tre storie, i migliori). Poi §8, una domanda alla volta.
- **Da giocare:** Fiocco e Deriva, 24 barche, «guardano tutte»: i rivali sembrano naturali? La gara va liscia?
- **Da guardare:** il velista nella 1.4.45 (poppa e scuffia; i particolari dopo, prolunga compresa). **Da giocare:** il Fiocco (`?prova`): virate in raffica, tasto C, prodiere, **filetti (quello della randa, spostato nella 1.4.57, va bene?)**; allenamento coi rivali misti; cancello, suoni in cuffia, regata leggera.
- **Velista:** C1-C6 (`DOMANDE-AL-VELISTA.md`).
- **Da guardare:** il pannello stretto in regata (198).
- **Da giocare:** la protesta (allenamento, riga «Protesta»): P e G.
- **Carriera aperta (185):** decisa in `CARRIERA.md`; la prova resta un cantiere.
- **Regate di Ale e Lucio:** a ogni regata nuova Claude rilegge giuria e rivali. **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 26 dic). **Lucio:** oss. 135 e lezione 11.

**Mappe per Ale** (a ogni fine blocco): gioco https://claude.ai/artifact/FUqqri6oT1ZyJmGSst3HS4, avvenimenti https://claude.ai/artifact/RTKf8BDNZQ67tK1Zpp2jb3

## A inizio sessione

1. Leggere questa pagina e `DA-FARE.md`; `git status --short` (i file non tracciati dell'ambiente si lasciano fuori). **E `gh run list --workflow collaudi.yml -L 3`: un giro rosso si legge per intero prima di cominciare** (`METODO.md`, 14 dic).
2. **Chiedere ad Ale se i crediti sono tornati:** da quello dipende se si parte da una voce grossa o da lavori leggeri.
3. Se ci sono regate nuove: `tests/freno.py 64 55 .venv-collaudi/bin/python tests/rivedi_regate.py` (giuria e rivali in `STATISTICHE-REGATE.md`) e ricordargli il disco esterno.
4. «Via già dato» = si esegue quando i crediti ci sono; senza il via si scrive solo la proposta.

## Come si lavora qui

- Due fermate per ogni compito (`METODO.md`, `CLAUDE.md`), soglie scritte prima. Solo testi: controlli veloci (`DECISIONI.md`). Commit e push li faccio io (file uno per uno, mai `git add -A` né `--force`). Le scelte tecniche le fa Claude e le dichiara. **Si fa il giro di tutta `DA-FARE.md`, poi si guarda cosa resta.**
- **Collaudo:** `.venv-collaudi/bin/python tests/freno.py 64 55 .venv-collaudi/bin/python tests/collaudo_nome.py` (Firefox: `BROWSER=firefox` davanti). Veloci: `node tests/fisica/polare.js`, `raffiche_e_virate.js`, `impronta1b.js`, `tests/collaudo_versione.py`, `tests/controllo_commenti.py`. In background con `run_in_background`, un comando per volta.
- Con `#collaudo` le regate restano corte (serve `--lungo`); apertura e corsa in un solo `evaluate`, pagina nuova per regata. Solo alcuni script accettano `RADICE=cartella` (copia del gioco); gli altri leggono `index.html` del repo.
- A ogni cambio della guida dei rivali i confronti al bit dei collaudi passano alla versione nuova (quale: `RIF` in ogni file).
- **GitHub:** lettura di un giro intero: `bash tests/leggi_giro.sh ID NOME [--dettaglio]`; `gh workflow run collaudi.yml` (`allowed_domains` github.com e api.github.com); registri di un pezzo: `gh api --allow-escape-sequences repos/calle76/scuola-di-vela/actions/jobs/ID/logs`. Online: https://calle76.github.io/scuola-di-vela/
- Scrivere fuori dal repo solo con percorsi esatti e l'ok di Ale. Mai `//` a metà riga in `js/`.

## Decisioni di Ale ancora valide

- I «via» alle correzioni grosse si danno tutti insieme quando i crediti sono ripristinati. Con pochi crediti: testi, collaudi, proposte.
- Altre batterie del circuito: restano a sorteggio. «Rifai questo tratto» e domande: voce 224. Coach «scarso» = 6° (`DECISIONI.md`).

## Dove sta cosa

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 212), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F272), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
