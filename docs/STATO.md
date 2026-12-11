# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 11 dicembre 2026 (gioco alla **1.4.27**, tag `v1.4.27`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **11 dic, giornata intera sul vento e sulla partenza:** 1.4.24 (momento decisivo), **1.4.25** (i rivali non si bloccano prima del via), **1.4.26** (salti più lenti nelle regate lunghe), **1.4.27** (giornate di vento: dal mare, da terra, come oggi, che gira; testo prima della regata). Misure su tre posti veri (F183-F185): `PROPOSTA-VENTO-VERO.md`, `PROPOSTA-GIORNATE-DI-VENTO.md`.
- **137 tappa 3 (lato con più vento) chiusa, non entra** (§21-22 di `PROPOSTA-VENTO-SUL-CAMPO.md`): né le raffiche spostate né un lato col 6-15% di vento in più danno un vantaggio (C7 49-56% contro 60). Causa letta: di bolina a 10-12 nodi più vento dà solo +2-5% di velocità e il pilota non stringe di più. **Domanda aperta per la fisica e il velista:** la pressione di bolina vale di più nelle derive vere?
- **Raffica in poppa** (domanda di Ale): misurata, +17-18% di velocità entro 5 s, come la fisica; non si sente perché la barca sbanda poco (voce 175). Il primo numero (+10%) era un mio errore (venti mescolati): lezione in `METODO.md`.
- **Voci nuove:** 175 (far sentire la raffica in poppa), 176 (cancello di poppa e boa di disimpegno), 177 (controlli contro gli errori che Claude non vede, dal talk di L. Tan). **Prossima: 177**, poi 175 e 176 (Ale, 11 dic).
- **Collaudo `registrazioni_ricche`:** era rosso dalla 1.4.25 e non lanciato; corretto nella 1.4.26 (24 regate, minimo 5 partenze rinviate).
- **Regate di Ale del 10 dic** (1° in tutte e cinque): giuria giusta (`OSSERVAZIONI-GIOCANDO.md`, fine). Pagina per il velista: https://calle76.github.io/scuola-di-vela/domande-velista.html
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; voce 87 con la 88 (onde); 137 tappe 2 e 3 non entrate; 168 non entrata.

## Cosa aspetta Ale

- **1.4.27 da provare giocando:** una regata lunga a testa: i salti più lenti e le giornate (dal mare, da terra) si riconoscono? i rivali partono meglio?
- **Da segnalare:** in `OSSERVAZIONI-GIOCANDO.md` (riga ~370) e `PROPOSTA-VOCE-168.md` c'è il nome di giocatore del velista, in un repo pubblico: toglierlo?
- **Dopo l'11 dic non c'è stato un giro completo:** farlo a fine blocco (l'ultimo, 9 dic sera, 48331805993).
- **Premi del torneo:** Ale continua a guardarli (mancanza del 9 dic non riprodotta).
- **Dubbio per Opus:** K1 della marcatura (`PROPOSTA-VOCE-170-RESTO.md`, in fondo).
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti): tipo A bastone, sul punteggio, 4 barche, 2 a testa (voce 2); tipo B triangolo, giri, 6 barche, 3 a testa (regola 18, Z7). Tasto M sui momenti alla boa, scaricare dopo ogni regata (restano le ultime 5), a mano una riga per ogni M e chi ha giocato.
- **Lucio:** il finale dell'oss. 135 e rileggere la lezione 11 (testo del messaggio dato ad Ale il 28 nov).
- **Fonti:** le pagine utili di https://www.racingrulesofsailing.org/ (regole 11, 15, 16, 18) in `fonti-pdf/`.
- **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 1° dic, 9:21, con `fonti-pdf/`; dopo ci sono i PDF di `fonti-pdf/vento-137b/` e `partenze-114a/`).
- **Idea di Ale non in lista (25 nov):** i rivali guardano l'ingaggio, non solo la distanza, prima di virare.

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
