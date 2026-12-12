# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 12 dicembre 2026 (gioco alla **1.4.27**, tag `v1.4.27`, invariato). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **12 dic, lavoro da solo (via di Ale dell'11):** nessuna versione nuova; il gioco resta la 1.4.27.
- **177 a-c fatte:** `tests/collaudi_da_lanciare.py` (sceglie i collaudi dal diff), revisore a contesto pulito (`REVISORE.md`, trova errori veri nei casi passati e in quelli nuovi), `tests/controllo_testi.js` negli otto controlli a ogni push. La d resta in lista.
- **175 non entra, per poco** (`PROPOSTA-VOCE-175.md`): fruscio del vento nella raffica in poppa passa largo; schiuma nella scia 0,387 contro 0,4 a 10 nodi su 26 entrate mai guardate (regola scritta prima). Le modifiche sono in `sperimentale/voce-175/v175.patch`.
- **178 non entra** (§23 di `PROPOSTA-VENTO-SUL-CAMPO.md`): a 6-8 nodi il lato più ventoso conviene (C7 60,9% e 61,6% in conferma) ma i rivali non arrivati crescono del 9,3% (soglia 5%). Nel gioco non ci sono regate sotto gli 8 nodi.
- **176 solo fonti e proposta** (`PROPOSTA-VOCE-176.md`, F186-F187): disimpegno a 50 m (tappa A), cancello di 40 m con due giri (tappa B).
- **Lezione nuova** in `METODO.md`: contare gli eventi, non i campioni.
- **Giro completo del 12 dic** (48896783916, sulla 1.4.27): un solo rosso, `collaudo_registro` caso «contatto» in Firefox (non deterministico, già descritto in `COLLAUDI.md`); rilanciato da solo (48907119995) verde in Chromium e Firefox. Gli altri rossi sono noti o solo misure di tempo.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto e giornate di vento, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; voce 87 con la 88 (onde); 137 tappe 2 e 3 e 168 non entrate.

## Cosa aspetta Ale

- **Albero di lavoro:** le modifiche della 175 sono ancora nei file `js/` e in `tests/collaudo_suoni.py`, senza commit (il ripristino automatico non è stato permesso). Per toglierle: `git checkout -- CHANGELOG.md js/ tests/collaudo_suoni.py`.
- **175:** ritarare la schiuma (piena al +8%) e riprovare su semi nuovi, oppure tenere solo il fruscio?
- **176:** via alla tappa A (boa di disimpegno)? Per la B: cancello o no, quante regate.
- **178:** si vogliono regate a 6-8 nodi nel torneo? Solo allora ha senso riprovarla.
- **1.4.27 da provare giocando:** salti più lenti e giornate di vento si riconoscono?
- **Velista:** domande C1-C3 in `DOMANDE-AL-VELISTA.md` (cancello, raffica in poppa).
- **Dubbio per Opus:** K1 della marcatura (`PROPOSTA-VOCE-170-RESTO.md`, in fondo).
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti): tipo A bastone e tipo B triangolo come da voce 2; tasto M sui momenti alla boa, una riga a mano per ogni M.
- **Lucio:** il finale dell'oss. 135 e la lezione 11. **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 1° dic).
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
