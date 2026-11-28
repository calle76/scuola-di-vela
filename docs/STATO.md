# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 28 novembre 2026 notte (gioco alla **1.3.83**, tag `v1.3.83`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **Notte del 28 (Opus): 1.3.83, voce 103 tappa (a)** (`PROPOSTA-CARRIERA-TAPPA-A.md`): tornei, tappe e finale di 4 regate lunghe con lo scarto; in carriera finale ai primi 6 del nazionale, subito, e offerte degli sponsor dopo (lasciarla vale 6°); senza di te finale «a numeri» e campione nell'albo. Collaudo nuovo `collaudo_finale_subito` verde in Chromium e Firefox; numeri nel `CHANGELOG.md`. Giro GitHub (run 46190942509): rossi solo due collaudi da aggiornare (`torneo --giocatore` diceva 3 regate; `registrazioni_ricche` H2 voleva rinvii in ogni regata), corretti e verdi in locale, più `avversari1b` in Firefox (noto, voce 92). Marcatura nella 4ª regata: 3 tornei su 3 (Chromium), 1 su 3 (Firefox). **Prossimo (`CARRIERA.md` §11): banco delle precedenze (voce 102).**
- **Sera del 28, brainstorming sulla carriera (Opus):** decisa la forma della carriera per tutti i livelli, in **`CARRIERA.md`** (una pagina; sulla carriera vale su `IL-GIOCO.md`): la classifica decide il circuito, lo sponsor il livello (scala a 4 gradini); trofei al posto del torneo singolo; finale coi primi 6 subito a fine stagione; 4 regate con lo scarto; curriculum a quattro valori al posto dei meriti, con domanda e manovra del Coach; ricambio dei rivali e nomi da liste; gioco libero come modalità di prova. Gioco invariato. Ordine dei lavori approvato (§11): **prossimo, sessione nuova con Opus: proposta (fermata 1) della tappa (a), 4 regate con lo scarto e finale nuova**; poi il banco (102).
- **Sera del 28 (correzione degli errori, Opus):** 1.3.82, voce 99 (oss. 155): la colpa per la 15 va a chi muove l'altra di lato, non alla più veloce (900 regate: colpa del pilota per la 15 −10%, contatti −1%); la Blu che scende 14 m sotto la boa dopo aver ceduto resta così (prova non passata). Voce 92: causa dello scenario 5 di `avversari1b` in Firefox trovata, correzione 9 su 10 ma rivali non arrivati +7/+4 su 900: decide Ale. Voce 100: la regola 17 cambierebbe la colpa in 1 contatto su 900 regate, mai del giocatore: non conviene. Prossimo: brainstorming sul seguito (sessione nuova, Opus).
- **Pomeriggio del 28:** 1.3.81 (scritta del vento); voce 92: corretti `moto_mare` e G12; dalle regate di Ale nascono oss. 155-156 e voci 99-101.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 3 regate lunghe, stagione, finale, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Ultime versioni:** 1.3.76-77 barca della giuria solida per tutti (`sperimentale/giuria/LEGGIMI.md`); 1.3.78-80 la Blu ora vede chi le sta quasi parallelo e ha la precedenza (voce 98, oss. 154; effetto piccolo nel torneo; regola 17 non entrata; `sperimentale/regola-17/LEGGIMI.md`).
- **Giro GitHub completo sulla 1.3.82** (run 46166677252, letto per intero): unico rosso `avversari1b` scenario 5 in Firefox (7 su 10, voce 92: ferma fino al banco, Ale). Da controllare, casi noti: C11 2,12 s e Q7 (tempi), lezioni 5.8 (4/100) e 6.2 (2/100). Verdi `moto_mare`, G12, `regola21`, `suoni_si_sentono`. Proposta nuova: banco delle precedenze (voce 102, con regola 17 e zig-zag dei rivali).
- **Riordino dei documenti (28 nov):** fatti lista, stato, proposte, `README.md` e documenti superati (ora in `archivio/`). Resta solo, volendo, il `CHANGELOG.md` vecchio in archivio. Chiuse le voci 8, 10 e 66.
- **Fermi o lasciati così (Ale):** oss. 147; oss. 150 (rara); voce 87 con la 88 (onde); partenze anticipate (fonte F147).

## Cosa aspetta Ale

- **Voce 82:** ordine e scala, ricambio dei rivali sì o no, 3 nomi, poi il via.
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti): tipo A bastone, sul punteggio, 4 barche, 2 a testa (voce 2); tipo B triangolo, giri, 6 barche, 3 a testa (regola 18, Z7). Tasto M sui momenti alla boa, scaricare dopo ogni regata (restano le ultime 5), a mano una riga per ogni M e chi ha giocato.
- **Lucio:** il finale dell'oss. 135 e rileggere la lezione 11 (testo del messaggio dato ad Ale il 28 nov).
- **Fonti:** le pagine utili di https://www.racingrulesofsailing.org/ (regole 11, 15, 16, 18) in `fonti-pdf/`.
- **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 25 nov).
- **Idea di Ale non in lista (25 nov):** i rivali guardano l'ingaggio, non solo la distanza, prima di virare.

## A inizio sessione

1. Leggere questa pagina e `DA-FARE.md`; `git status --short` (i file non tracciati dell'ambiente si lasciano fuori).
2. **Chiedere ad Ale se i crediti sono tornati:** da quello dipende se si parte da una voce grossa o da lavori leggeri.
3. Se ci sono regate nuove, o è passato tempo: ricordargli il disco esterno.
4. «Via già dato» = si esegue quando i crediti ci sono; senza il via si scrive solo la proposta.

## Come si lavora qui

- Due fermate per ogni compito (`METODO.md`, `CLAUDE.md`), soglie scritte prima. Commit e push li faccio io (file uno per uno, mai `git add -A` né `--force`). Le scelte tecniche le fa Claude e le dichiara. **Si fa il giro di tutta `DA-FARE.md`, poi si guarda cosa resta.**
- **Collaudo:** `.venv-collaudi/bin/python tests/freno.py 64 55 .venv-collaudi/bin/python tests/collaudo_nome.py` (Firefox: `BROWSER=firefox` davanti). Veloci: `node tests/fisica/polare.js`, `raffiche_e_virate.js`, `impronta1b.js`, `tests/collaudo_versione.py`, `tests/controllo_commenti.py`. In background con `run_in_background`, un comando per volta.
- Con `#collaudo` le regate restano corte (serve `--lungo`); apertura e corsa in un solo `evaluate`, pagina nuova per regata. Solo alcuni script accettano `RADICE=cartella` (copia del gioco); gli altri leggono `index.html` del repo.
- A ogni cambio della guida dei rivali i confronti al bit dei collaudi passano alla versione nuova (ora `v1.3.82`).
- **GitHub:** `gh workflow run collaudi.yml` (`allowed_domains` github.com e api.github.com); registri di un pezzo: `gh api --allow-escape-sequences repos/calle76/scuola-di-vela/actions/jobs/ID/logs`. Online: https://calle76.github.io/scuola-di-vela/
- Scrivere fuori dal repo solo con percorsi esatti e l'ok di Ale. Mai `//` a metà riga in `js/`.

## Decisioni di Ale ancora valide

- I «via» alle correzioni grosse si danno tutti insieme quando i crediti sono ripristinati. Con pochi crediti: testi, collaudi, proposte.
- Altre batterie del circuito: restano a sorteggio. «Rifai questo tratto» e domande sulle penalità: nel Coach dopo Deriva. Coach «scarso» = 6° (`DECISIONI.md`).

## Dove sta cosa

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 154), `COLLAUDI.md`, `FONTI-PUBBLICHE.md`, `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
