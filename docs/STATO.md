# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 1° dicembre 2026 (gioco alla **1.3.93**, tag `v1.3.93`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **30 nov (Opus):** 1.3.89-1.3.92 (nazionale e finale con un amico, voce 126; rivale in colpa che si stacca, voce 108; bacheca e momento decisivo, voce 128 pezzi 1-2); banco delle precedenze tappa 3 (voce 134 nuova); voci 129-133. Dettagli in `CHANGELOG.md`.
- **30 nov sera (Opus), ultima sessione:** **1.3.93**: Ale non trovava la finale con l'amico. Ora c'è «Con un amico» nella finestra della finale del gioco libero, e nella stagione anche col Nazionale scelto; corretto lo sforamento del pannello a finale con l'amico finita (K7 di `finale_amico` rosso dalla 1.3.92, non segnato fra i noti). `collaudo_finale_amico` OK sui 3 semi col nuovo K11; `stagione_amico` e `nazionale_amico` OK; controlli di GitHub verdi.
- **Vento (domande di Ale):** **idea 136** (lezioni sui salti; resta un'idea, se partisse sarebbe una cosa a parte dal gioco, `IDEA-LEZIONI-SALTI.md`). **Proposta 137 scritta** (Fermata 1, `PROPOSTA-VENTO-SUL-CAMPO.md`): tappa 1 cali, tappa 2 salto che arriva da sopravento, tappa 3 lato con più pressione; i rivali vedono quello che vedresti tu (§3 bis), nel torneo solo insieme alla loro parte. Fonti in quattro tornate (F150-F163); letti interi Speed & Smarts SE-001/002, dispensa Snipe, regole World Sailing sul vento: la tappa 2 non disegna segni nuovi sull'acqua (i salti si leggono dalle barche davanti, F160). **1° dic (Opus, lavoro leggero): lette intere tutte le fonti rimaste** (TNO, Larsén 2026, Chowdhuri 2025 nuova F164, manuale World Sailing nelle parti sul vento): proposta §9. Cambia poco: C11 diviso per vento (col vento leggero almeno 10%), C13 nuovo solo riportato (quanta variazione è lenta), `c` in tre varianti (0,7/0,8/1,0); salti di oggi confermati; profondità dei cali e anticipo del salto restano ipotesi nostre.
- **Domande di Ale su GitHub (risposte date):** il progetto è pubblico, si può copiare ma non modificare (scrive solo `calle76`, regola «proteggi-main»); nessuna notifica per fork o copie; al 30 nov 0 fork, 2 visitatori (Ale e Lucio con Claude). Consigliata la verifica in due passaggi sull'account GitHub.
- **Giro completo della 1.3.92** (46403170863): rossi noti più `allenamento` A7 S4 (corretto) e `finale_amico` K7 (corretto nella 1.3.93). **Giro completo della 1.3.93** (46520977957, letto intero il 1° dic): 3 rossi, tutti già in lista: `avversari1b` scenario 5 in Firefox 8 su 10 (voce 92), `coach_regata` P2 1 commento su 61 col posto sbagliato e `triangolo` T2b in Firefox 13 su 17 (voce 105; prima 15 su 17). Nessun rosso nuovo; `finale_amico` verde.
- **Prossimo:** crediti settimanali al 20% fino a venerdì 4 dicembre (Ale: il lavoro grosso da venerdì). Da venerdì: **voce 137 tappa 1** in una sessione nuova con Opus (il via non c'è ancora, va chiesto), oppure quello che decide Ale fra 128 pezzo 3 e 134. Idee proposte ad Ale e non ancora in lista: moviola che dice dove eri scarso o in un calo; collaudo che ogni funzione sia raggiungibile da una finestra.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, bacheca dei trofei, con un amico zonale, nazionale e finale col fantasma, stagione, finale, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147; oss. 150 (rara); voce 87 con la 88 (onde); partenze anticipate (fonte F147).

## Cosa aspetta Ale

- **Voce 82:** ordine e scala, ricambio dei rivali sì o no, 3 nomi, poi il via.
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti): tipo A bastone, sul punteggio, 4 barche, 2 a testa (voce 2); tipo B triangolo, giri, 6 barche, 3 a testa (regola 18, Z7). Tasto M sui momenti alla boa, scaricare dopo ogni regata (restano le ultime 5), a mano una riga per ogni M e chi ha giocato.
- **Lucio:** il finale dell'oss. 135 e rileggere la lezione 11 (testo del messaggio dato ad Ale il 28 nov).
- **Fonti:** le pagine utili di https://www.racingrulesofsailing.org/ (regole 11, 15, 16, 18) in `fonti-pdf/`.
- **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 29 nov, 18:49; dal 30 nov sera ci sono 8 PDF nuovi in `fonti-pdf/vento-137/`).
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
- A ogni cambio della guida dei rivali i confronti al bit dei collaudi passano alla versione nuova (ora `v1.3.88` per regole_15_16, regola18, coach, storico_rivali, freccia).
- **GitHub:** lettura di un giro intero: `bash tests/leggi_giro.sh ID NOME [--dettaglio]`; `gh workflow run collaudi.yml` (`allowed_domains` github.com e api.github.com); registri di un pezzo: `gh api --allow-escape-sequences repos/calle76/scuola-di-vela/actions/jobs/ID/logs`. Online: https://calle76.github.io/scuola-di-vela/
- Scrivere fuori dal repo solo con percorsi esatti e l'ok di Ale. Mai `//` a metà riga in `js/`.

## Decisioni di Ale ancora valide

- I «via» alle correzioni grosse si danno tutti insieme quando i crediti sono ripristinati. Con pochi crediti: testi, collaudi, proposte.
- Altre batterie del circuito: restano a sorteggio. «Rifai questo tratto» e domande sulle penalità: nel Coach dopo Deriva. Coach «scarso» = 6° (`DECISIONI.md`).

## Dove sta cosa

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 158), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F176), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
