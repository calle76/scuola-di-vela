# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 30 novembre 2026 (gioco alla **1.3.93**, tag `v1.3.93`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **30 nov (Opus):** **1.3.89** nazionale con un amico; **1.3.90** finale con l'amico come fantasma, anche dal «Codice per la finale» (voce 126); **1.3.91** il rivale in colpa si stacca dopo un contatto (voce 108, «margine 1»: coppie incollate da circa 100 a 13, partenze fuori linea dei rivali da 16 a 18 su 100, accettate da Ale; due fallimenti noti nuovi); **1.3.92** bacheca dei trofei e momento decisivo come segno sulla moviola (voce 128, pezzi 1 e 2). Voce 127 chiusa (collaudo dei suoni sulla mediana). **Banco delle precedenze, tappa 3** fatta: partenza misurata, voce 134 nuova. Voci 129-133 dalla rilettura dei documenti (Gennaker e Tattica, manuale, testi delle 4 regate, idea dell'ingaggio, ordine).
- **30 nov, dopo la chiusura:** **1.3.93** (Ale non trovava la finale con l'amico): pulsante «Con un amico» nella finestra della finale del gioco libero, e nella stagione anche col Nazionale scelto; corretto lo sforamento del pannello a finale con l'amico finita (rosso `finale_amico` K7 dalla 1.3.92, non segnato fra i noti). `collaudo_finale_amico` OK sui 3 semi con il nuovo K11.
- **30 nov sera, domande di Ale sul vento:** idea 136 (lezioni sui salti, resta un'idea: se partisse, una cosa a parte dal gioco, `IDEA-LEZIONI-SALTI.md`); **proposta 137 scritta** (vento diverso sul campo: cali, salto che arriva, lato con più pressione; `PROPOSTA-VENTO-SUL-CAMPO.md`). Consiglio: tappa 1 in una sessione nuova con Opus quando tornano i crediti (al 30 nov sera ne resta il 20% della settimana); ricerca delle fonti fatta in quattro tornate (F150-F163; PDF da leggere interi in `fonti-pdf/vento-137/`, elenco nella proposta §7).
- **Mappa del gioco** aggiornata al 30 nov (link sotto).
- **Giro completo della 1.3.92** (46403170863, letto per intero): rossi noti (scenario 5 in Firefox, triangolo T2b in Firefox, Coach P2, tempi C11 e Q7) più `allenamento` A7 S4 in Firefox, causato dalla 108 (pilota fuori dalla finestra d'arrivo dopo due contatti, seme 8501): corretto il controllo, che ora accetta la regata chiusa dalla finestra (dichiarato in `COLLAUDI.md`).
- **Prossimo (sessione chiusa il 30 nov su richiesta di Ale, crediti settimanali all'80%: tenerli per lavori pensati apposta):** decide Ale fra la proclamazione (128, pezzo 3), la voce 134 (virate addosso prima del via, trovata dal banco) e il resto della lista. Aperti per il banco: sorpassi e virate fra rivali poco misurati (servono alla domanda del Coach, voce 59).
- **29 nov notte:** 1.3.87 (voce 123, spinte ripetute nei mucchi; I1 da 22 regate su 1200 a 0), voce 124 (`collaudo_431a.py`), strumenti `lancia_tutti.sh --solo a,b,c` e `banco_precedenze.py --fam`. Giro completo della 1.3.87 letto: solo rossi noti più `freccia` F5 (riferimento corretto).
- **29 nov sera (Opus):** chiuse 117, 116 (1.3.86, invarianti), 110 (giri con patch), 111 (lettore delle regate), 115 (mutanti); dettagli in `CHANGELOG.md` e `archivio/DA-FARE-archivio-17nov.md`.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, bacheca dei trofei, con un amico zonale, nazionale e finale col fantasma, stagione, finale, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147; oss. 150 (rara); voce 87 con la 88 (onde); partenze anticipate (fonte F147).

## Cosa aspetta Ale

- **Voce 82:** ordine e scala, ricambio dei rivali sì o no, 3 nomi, poi il via.
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti): tipo A bastone, sul punteggio, 4 barche, 2 a testa (voce 2); tipo B triangolo, giri, 6 barche, 3 a testa (regola 18, Z7). Tasto M sui momenti alla boa, scaricare dopo ogni regata (restano le ultime 5), a mano una riga per ogni M e chi ha giocato.
- **Lucio:** il finale dell'oss. 135 e rileggere la lezione 11 (testo del messaggio dato ad Ale il 28 nov).
- **Fonti:** le pagine utili di https://www.racingrulesofsailing.org/ (regole 11, 15, 16, 18) in `fonti-pdf/`.
- **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 29 nov, 18:49: controllata il 30, 114 file identici).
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

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 154), `COLLAUDI.md`, `FONTI-PUBBLICHE.md`, `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
