# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 4 dicembre 2026 (gioco alla **1.4.0**, tag `v1.4.0`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **4 dic (Opus, voce 100 passo A, il gioco non cambia):** la Verde dell'oss. 159 **non aveva girato la boa** (lato 1 fino a 399 s): orzava verso la sua rotta propria, quindi la 17 non cambierebbe la colpa (resta ad Ale; Ale aveva poggiato di 28° verso di lei). «Cedendo» orza verso Ale perché chi cede prova gli scarti partendo dalla bolina (difetto della guida → 114). Terzo contatto: colpa giusta, citato 15 invece di 12 perché l'affiancamento nasce nell'istante dell'urto (D, piccola). Consiglio: richiudere la 100 senza B e C, fare D. Esito in `PROPOSTA-VOCE-100.md`.
- **4 dic (Opus, voce 100, fermata 1, il gioco non cambia):** riaperta dall'oss. 159 (altra sessione) e messa da Ale **prima della 114 A**. Proposta in `PROPOSTA-VOCE-100.md`: A cause nel banco (perché la Verde «cedendo» orza di 49° verso Ale; perché il terzo contatto è citato con la 15), B la 17 nella giuria con rotta propria stimata dalla boa, uguale per tutti, margine 10°, C i rivali non orzano oltre la rotta propria col vincolo, D testo della 12. Criteri T1, K1-K7.
- **4 dic (Opus, 114 A, fermata 1, il gioco non cambia):** Ale lascia la **144** così (resta l'idea per riprovare): **fase 1 chiusa**. Proposta della **114 A riscritta** sulla 1.4.0 (`PROPOSTA-VOCE-114A.md`): ogni costante con due estremi principiante/esperto (§3.1, finché non c'è la 82 dal livello), contatori degli errori per fase senza effetto in acqua (§3.2), partenze anticipate «contate, non cambiate» come consiglio (§3.3), frenata solo senza barche a poppavia (regola 12), criteri nuovi N0b, C1, P1b; tre passi, il primo (F6L e misura del gioco di oggi) non tocca il gioco.
- **4 dic, fasi 0 e 1 chiuse (Opus e Sonnet; dettagli nel `CHANGELOG.md` 1.3.96-1.4.0 e nelle proposte):** fase 0: 133, 131, 109 chiuse, 112 rimandata alla 114. Fase 1, giuria: **banco dei casi ufficiali** (`tests/banco_casi.py`, `collaudo_casi.py`; 38 scene, 30 concordano); **1.3.96** 43.1(a) per chi vira o cambia rotta costretta (138; il caso di Ale, oss. 158, resta sul margine); **1.3.97** «prova dello spazio» per la 16 e «la giuria esamina…» col perché (140 A; regola 16 nelle regate intere da 46 a 16 su 500); **1.3.98** giuria rivista sulle 127 registrazioni di Ale, un suono a ogni scontro; **1.3.99** alla boa esonerata solo chi naviga dentro lo spazio (140 B; B1 non raggiunto, 11 su 16); **1.4.0** chi tocca perché spinta da una terza è esonerata (140 C). **144** provata e non entrata (147 da 0 a 9 su 16, ma regola 16 da 21 a 40). Ultimo giro completo letto: solo rossi già noti in Firefox (`triangolo` T2b, `avversari1b` scenario 5).

- **Piano in fasi (Ale, 1° dic sera):** `DA-FARE.md` riscritta in ordine: 0 pulizia → 1 giuria (139, 138, 140) → 2 partenza (114 A) → 3 vento (137) → 4 onde (88, prima la ricerca di una misura) → 5 rivali (114…) → 6 strumenti in parallelo → 7 carriera e storia (103, 141…) → 8 abbellimenti (alla fine, se non sconvolgono il codice) → 9 chiusura di Deriva. Si lavora dalla prima riga della prima fase aperta, fino in fondo. Tolte 9 voci già assorbite in altre.
- **Prossimo:** decisione di Ale sulla **100** (richiuderla senza B e C, fare D?); poi la **114 A** (via e scelta sulle partenze anticipate). Idee non in lista: moviola che dice dove eri scarso o in un calo; collaudo che ogni funzione sia raggiungibile da una finestra.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, bacheca dei trofei, con un amico zonale, nazionale e finale col fantasma, stagione, finale, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147; oss. 150 (rara); voce 87 con la 88 (onde); partenze anticipate (fonte F147).
- **GitHub (risposte date il 30 nov):** progetto pubblico, si può copiare ma non modificare; nessuna notifica per fork o copie.

## Cosa aspetta Ale

- **Voce 82:** ordine e scala, ricambio dei rivali sì o no, 3 nomi, poi il via.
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
- A ogni cambio della guida dei rivali i confronti al bit dei collaudi passano alla versione nuova (ora `v1.3.99` per coach e storico_rivali, `v1.3.91` per regole_15_16, regola18, freccia).
- **GitHub:** lettura di un giro intero: `bash tests/leggi_giro.sh ID NOME [--dettaglio]`; `gh workflow run collaudi.yml` (`allowed_domains` github.com e api.github.com); registri di un pezzo: `gh api --allow-escape-sequences repos/calle76/scuola-di-vela/actions/jobs/ID/logs`. Online: https://calle76.github.io/scuola-di-vela/
- Scrivere fuori dal repo solo con percorsi esatti e l'ok di Ale. Mai `//` a metà riga in `js/`.

## Decisioni di Ale ancora valide

- I «via» alle correzioni grosse si danno tutti insieme quando i crediti sono ripristinati. Con pochi crediti: testi, collaudi, proposte.
- Altre batterie del circuito: restano a sorteggio. «Rifai questo tratto» e domande sulle penalità: nel Coach dopo Deriva. Coach «scarso» = 6° (`DECISIONI.md`).

## Dove sta cosa

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 159), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F176), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
