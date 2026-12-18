# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 17 dicembre 2026 (gioco pubblicato alla **1.4.42**, tag `v1.4.42`; la 1.4.43 è scritta, non pubblicata; versione di prova con `?prova`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **DA FARE PER PRIMA COSA (17 dic): finire la 1.4.43** (velista, 194 pezzo 1; nei file di lavoro e in `sperimentale/voce-194/v1443.patch`, col viso e il cappellino chiesti da Ale, oss. 169; **prima di pubblicare: la prolunga del timone, oss. 170**). Il giro GitHub 49532089200 cade solo su M3 (identiche al bit 8 su 20 in Chromium, 13 in Firefox). Sul PC, con apertura e corsa in un solo `evaluate`, sono 20 su 20: il disegno non cambia le regate. Corretto così `collaudo_velista.py` (17 dic), **non ancora rilanciato**; che la causa su GitHub sia proprio quella è probabile, non provato (sul PC le chiamate separate danno 10 su 10). Resta: rilanciarlo su GitHub in Chromium e Firefox con la patch, completare «Misurato», commit, tag, push. Prima del commit: `git merge --ff-only origin/main` (voce 197, solo documenti).
- **Giro notturno 50004820165:** rosso solo per un crash di Chromium in `collaudo_timone2.py`, non per il gioco.
- **Regate fino al 16/12 riviste:** oss. 167 (rivali sopra la boa di bolina, 3 passaggi su 88; nessuna penalità nelle regate con punti) e 168 (scontri prima del via → 114). **Prossimo:** proposta sulle boe.
- **15 dic:** La 192 (giuria) non è entrata: rovesciava il verdetto a metà accostata → voce 195. **Fiocco (193):** trovati i numeri veri di una deriva a due (`RICERCA-FIOCCO-193.md`). `DA-FARE.md` accorciata. Regata di Ale letta (oss. 165-166): scontri al via evitabili (→ 114), cinque rivali tutti principianti (→ 196).
- **14 dic:** 1.4.39 versione di prova `?prova` (cantiere della carriera nuova); 1.4.40-1.4.41 vento e giornata nell'allenamento; **1.4.42** rivali misti nell'allenamento (voce 186). Carriera decisa momento per momento: sempre 6 barche, campionato da 18, 3 tappe da 2, finale ai primi 6, quattro Coach, 5-6 anni (`CARRIERA.md`, `DECISIONI.md`); simulata, passa coi rivali 3 punti più deboli (`carriera-185/PROPOSTA-SEMPRE-SEI.md`). 129 regate riviste (`STATISTICHE-REGATE.md`).
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, giornate di vento, regata leggera, cancello, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; onde (88) ferme fino al Gennaker, lezione delle S (87) tolta; 168 non entrata.

## Cosa aspetta Ale

- **Da guardare:** una virata e una strambata nella 1.4.43, quando esce: il movimento del velista piace? Poi i pezzi 2-3 della 194.
- **Via da dare, uno per volta:** 196 (rivali misti mai tutti uguali), 191 P1 (lati più corti col vento leggero), 193 (modello a due vele).
- **Da giocare:** l'allenamento coi rivali misti (1.4.42) (la carta non serve più: non dà il senso del gioco vero). La versione di prova resta un cantiere (Ale, 14 dic).
- **Da fare:** 12 volti dei quattro Coach (contento, serio, arrabbiato), quando vuoi.
- **Decise il 14 dic:** 105 A2 aspetta la 114; la 95 resta aperta (i rivali possono fare le manovre del giocatore).
- **Carriera aperta (185):** decisa in `CARRIERA.md`; simulazioni e prototipo di carta (`carta.html`) in `sperimentale/carriera-185/`; dubbi in `PROPOSTA-CARRIERA-APERTA.md` §23.
- **Da provare giocando:** il cancello (girarlo orzando con la scotta lascata: il pilota delle misure scuffia spesso lì); i suoni nuovi in cuffia, con «prua in alto» e «nord in alto»; la regata leggera; il rivale che non si ferma dopo la boa.
- **Regate registrate (Ale, 14 dic):** a ogni regata nuova Claude rilegge giuria e rivali e aggiorna `STATISTICHE-REGATE.md` (`tests/rivedi_regate.py`); i verdetti diversi si guardano a mano.
- **Velista:** domande C1-C5 in `DOMANDE-AL-VELISTA.md` (C5: raffiche da terra col vento leggero).
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti); tasto M sui momenti alla boa. **Lucio:** oss. 135 e lezione 11. **Disco esterno:** `bash tests/copia_su_disco.sh` da solo, senza altre parole dopo (ultima il 12 dic alle 19.21).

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
