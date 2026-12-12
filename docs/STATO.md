# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 12 dicembre 2026, sera tardi (gioco alla **1.4.33**, tag `v1.4.33`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **1.4.31 (12 dic, voce 176 A, Ale: «sì la voglio»):** nelle regate lunghe a bastone, dopo la boa di bolina, la **boa di disimpegno** 50 m più a sinistra. Tutte le barche girano le due boe (300/300 due volte), primo arrivo +2,2-2,5%, nessun rivale fuori tempo. Accettati da Ale: contatti alle boe 3 → 4 in un gruppo, giri lenti dei rivali nelle regate leggere 43 → 46 su 600 regate. Le situazioni di spazio alla boa crescono del 55-65% (le boe sono due).
- **1.4.32 (12 dic, voce 92, Ale: «sì ok»):** il rivale non si ferma più a cedere dopo la boa. Giri di boa lenti dei rivali 8 → 2 e 7 → 3 (Chromium), 7 → 1 (Firefox); collaudo dei rivali 10 su 10 nei due browser. Accettati i ritorni sotto la boa 24 → 39 su 600 regate (brevi). Revisore fatto.
- **1.4.33 (12 dic, voce 183, Ale: «confusione chi è davanti e quanti secondi»):** la classifica in regata ordina per strada fatta, come il distacco; a pari strada (alle boe) è avanti chi ci è arrivato prima, e il distacco non cresce più da solo vicino alle boe. Disaccordi fra classifica e distacco 7% → 0; la classifica indovina chi gira prima la boa 89,6 → 93,9%; in acqua niente cambia (identico al bit).
- **Voce 180 fatta (12 dic):** parte 1, il «non arrivati» rifatto con `sperimentale/voce-180/chiusa.py` (0 rivali fuori tempo su 3600 regate); parte 2, undici esiti entrati (barca, giuria, vento, rivali) riletti da undici revisori: **nessun errore grave**; la 1.4.16 entrata è identica al bit al codice misurato (450 regate, giro 49010082470). Dettagli: `PROPOSTA-VOCE-180.md`, «Esito parte 2».
- **Chiuse senza cambiare il gioco:** 182 (la tinta del lato forte non si riconosce; Ale: non deve rivelare il lato) e 137.
- **1.4.30** (178): nelle regate a 8,5 nodi o meno un lato ha fino al 15% di vento in più. **1.4.29** (179): una regata su quattro del torneo a 6-8 nodi.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, giornate di vento, regata leggera col lato più ventoso, boa di disimpegno, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; voce 87 con la 88 (onde); 168 non entrata.

## Cosa aspetta Ale

- **180, controlli facoltativi sulla giuria:** contatti veri nella zona 0,5-2 m della 138 e colpe cambiate dalla 140 guardati con la giuria a posteriori. Li facciamo?
- **176 B (cancello):** patch pronta (LA2, boline 480 m, circa 17½ minuti, scelta B di Ale), ancora applicata ai file di `js/` sul PC (non committata: è identica a `sperimentale/voce-176b/v176b.patch`). Alla prima conferma tre soglie fuori (contatti al cancello, un disaccordo, virate per bolina con 400 m). **Prossima sessione (Ale, 13 dic: «finisci con entrambe le cose»): chiudere il cancello e poi i suoni (181), tutti e due fino alla versione.** Si comincia leggendo il giro 49042022924. **181 (suoni):** via di Ale (13 dic), registrazioni scelte da Claude; pagina per Lucio pubblicata. Si fa dopo il cancello.
- **Da provare giocando:** la regata leggera (una su quattro): si sente che un lato va più forte? La boa di disimpegno e il rivale che non si ferma dopo la boa.
- **Velista:** domande C1-C3 in `DOMANDE-AL-VELISTA.md`. **Dubbio per Opus:** K1 della marcatura (`PROPOSTA-VOCE-170-RESTO.md`).
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti); tasto M sui momenti alla boa. **Lucio:** oss. 135 e lezione 11. **Disco esterno:** `bash tests/copia_su_disco.sh` da solo, senza altre parole dopo (ultima il 12 dic alle 19.21).
- **Idea di Ale non in lista (25 nov):** i rivali guardano l'ingaggio prima di virare.

**Mappa del gioco** (pagina per Ale, stesso link, si aggiorna a ogni fine blocco insieme a questa pagina): https://claude.ai/artifact/FUqqri6oT1ZyJmGSst3HS4

## A inizio sessione

1. Leggere questa pagina e `DA-FARE.md`; `git status --short` (i file non tracciati dell'ambiente si lasciano fuori).
2. **Chiedere ad Ale se i crediti sono tornati:** da quello dipende se si parte da una voce grossa o da lavori leggeri.
3. Se ci sono regate nuove, o è passato tempo: ricordargli il disco esterno.
4. «Via già dato» = si esegue quando i crediti ci sono; senza il via si scrive solo la proposta.

## Come si lavora qui

- Due fermate per ogni compito (`METODO.md`, `CLAUDE.md`), soglie scritte prima. Commit e push li faccio io (file uno per uno, mai `git add -A` né `--force`). Le scelte tecniche le fa Claude e le dichiara. **Si fa il giro di tutta `DA-FARE.md`, poi si guarda cosa resta.**
- **Collaudo:** `.venv-collaudi/bin/python tests/freno.py 64 55 .venv-collaudi/bin/python tests/collaudo_nome.py` (Firefox: `BROWSER=firefox` davanti). Veloci: `node tests/fisica/polare.js`, `raffiche_e_virate.js`, `impronta1b.js`, `tests/collaudo_versione.py`, `tests/controllo_commenti.py`. In background con `run_in_background`, un comando per volta.
- Con `#collaudo` le regate restano corte (serve `--lungo`); apertura e corsa in un solo `evaluate`, pagina nuova per regata. Solo alcuni script accettano `RADICE=cartella` (copia del gioco); gli altri leggono `index.html` del repo.
- A ogni cambio della guida dei rivali i confronti al bit dei collaudi passano alla versione nuova (ora `v1.4.16` per coach, storico_rivali, regole_15_16, regola18, freccia).
- **GitHub:** lettura di un giro intero: `bash tests/leggi_giro.sh ID NOME [--dettaglio]`; `gh workflow run collaudi.yml` (`allowed_domains` github.com e api.github.com); registri di un pezzo: `gh api --allow-escape-sequences repos/calle76/scuola-di-vela/actions/jobs/ID/logs`. Online: https://calle76.github.io/scuola-di-vela/
- Scrivere fuori dal repo solo con percorsi esatti e l'ok di Ale. Mai `//` a metà riga in `js/`.

## Decisioni di Ale ancora valide

- I «via» alle correzioni grosse si danno tutti insieme quando i crediti sono ripristinati. Con pochi crediti: testi, collaudi, proposte.
- Altre batterie del circuito: restano a sorteggio. «Rifai questo tratto» e domande sulle penalità: nel Coach dopo Deriva. Coach «scarso» = 6° (`DECISIONI.md`).

## Dove sta cosa

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 159), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F185), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
