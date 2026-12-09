# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 9 dicembre 2026, mattina (gioco alla **1.4.17**, tag `v1.4.17`; oggi solo `tests/`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **9 dic mattina: voce 170 (controprove), passo 1 e gruppi a-b** (`PROPOSTA-VOCE-170.md` «Esito»; solo `tests/`, gioco invariato). Giro nuovo `controprove.yml` (un lavoro per collaudo e browser; prova dello strumento giusta). 17 collaudi con mutante e neutra: neutre tutte verdi; mutanti 30 su 34 (88%, sotto la soglia del 90%). **Trovato un difetto dei collaudi:** otto uscivano sempre con 0 anche con «FALLITO», e il giro li segnava OK; corretti. Solo uno nascondeva un rosso vero: `sei_barche` (N2, accettato da Ale alla 1.2.38; N4 tempo), ora fra i noti. Nuovo `controllo_uscite.py` fra i controlli di ogni push (sette). Non presi: `431a` (mutante equivalente: c'è anche la V138; un secondo mutante è preso) e `regola17` (non distingueva più la correzione della 98: **rinforzato** su richiesta di Ale, ora confronta col gioco a correzione spenta: 0 contatti contro 5, mutante preso).
- **8 dic sera:** 1.4.17 (rivali sul triangolo); 1.4.16 (167 B1, il rivale coperto vira o poggia); `triangolo` T2b/D1 difetto vecchio; da confermare prima di toglierli dai noti `avversari_deriva` (Chromium), `regola18` e `partenze` (Firefox). Voce 137 tappa 2 non entra (C6), sospesa (Ale).
- **Prima, 7-8 dic (dettaglio in `CHANGELOG.md` e nelle proposte):** 1.4.15 carattere del rivale della persona (167 A); 167 B2-B4 ferme; 1.4.13 rivali prima del via a stati, 1.4.14 pulizia; 1.4.10-1.4.11 memoria di chi ha la precedenza e di chi cede (114). **Boe della 114 ferme** (Ale, 8 dic: passo 1 «rallenta» non entrato, `PROPOSTA-VOCE-114-BOE.md`). **Aperto:** `collaudo_non_partite.py` regata 2, esperti, seme 12 (Firefox: la Rossa scarta 40 s fino a 120 m oltre lo spillo); suono H5 rosso una volta su due in Chromium (picco +1 dB). Da tenere d'occhio giocando: più rivali mure a dritta sulla linea.
- **Piano in fasi (Ale, 1° dic):** `DA-FARE.md`, dalla prima riga della prima fase aperta.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, bacheca, con un amico zonale, nazionale e finale col fantasma, stagione, finale, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147; oss. 150 (rara); voce 87 con la 88 (onde); partenze anticipate (fonte F147).
- **GitHub (risposte date il 30 nov):** progetto pubblico, si può copiare ma non modificare; nessuna notifica per fork o copie.

## Cosa aspetta Ale

- **Giro completo del 9 dic sera (48331805993, letto per intero):** un solo rosso, `sei_barche` in Chromium e Firefox (elenco dei noti N2 non stabile, vedi `DA-FARE.md`); gli altri pezzi verdi, noti come sempre; `riquadro_bandiere` Q7 (tempo) solo da controllare in Chromium.
- **`sei_barche` N2 sistemato (9 dic):** causa confermata (regate nella stessa pagina con `evaluate` separati); ora l'elenco è uguale in due giri su PC e in due su GitHub, in tutti e due i browser (7 regate su 200); noti riscritti. Gioco alla **1.4.18** (la registrazione scrive il marcatore assegnato); voce 171 nuova (prova con venti AROME/PredictWind, da verificare licenze); proposta `PROPOSTA-RIGIUDICA-VENTO-VERO.md` aspetta il via. Le regate di Ale del 9 dic (14:12, 14:32, 17:56, 18:19; quella delle 18:01 non è sua) sono lette in `OSSERVAZIONI-GIOCANDO.md`.
- **Voce 170 chiusa (9 dic):** gruppi c e d fatti, 29 collaudi su 29 vedono il mutante (`PROPOSTA-VOCE-170.md`); `esercizi_regata` rinforzato con R8. Risposte del velista alle domande 9, 10, 11, 13, 14 arrivate il 9 dic (da mettere in `DOMANDE-AL-VELISTA.md` con i chiarimenti su 10, 13, 14).
- **1.4.17 chiusa (voce 169 C, 8 dic sera):** sul triangolo i rivali puntano alla parte della linea d'arrivo vicina alla boa 2 (prima facevano fino al 40% di strada in più): `collaudo_triangolo` verde nei due browser, rivali circa 5 s più veloci sul triangolo, contatti invariati. Voce 169 A, B e D fatte (confronti al bit dichiarati nel CHANGELOG, tre collaudi con esito automatico, sette mutanti dei collaudi lunghi presi 7 su 7 in Chromium e 6 su 7 in Firefox); riferimento al bit `v1.4.17`. Nessun collaudo più «ambiguo». Giro completo della 1.4.17 (48177545748, letto per intero): rossi solo `pilota_lezioni` semi 1-100 (elenco dei noti incompleto, errore di Claude) e `etichette` (minimo del metro, i triangoli durano meno), corretti il 9 dic. Voce 137 sospesa (Ale, 8 dic sera).
- **Voce 168 (regola 18 alla boa, proposta scritta):** il via, e la risposta del velista alla domanda 15. Penalità ricontrollate l'8 dic sera: di Ale 7 giuste, 1 sbagliata (1° dic, già corretta dalla 1.3.96), 1 dubbia (4 dic); del velista 1 giusta e 1 probabilmente sbagliata (`OSSERVAZIONI-GIOCANDO.md`, fine).
- **Voce 137, tappa 2 (decisione):** non entra per C6 (§19). Due strade: un pilota che usa le barche davanti per aspettare invece che per anticipare (criterio nuovo, da scrivere prima), oppure la tappa 3 (lato con più pressione).
- **1.4.16 da provare giocando:** un rivale coperto (soprattutto esperto) dovrebbe virare o poggiare dopo pochi secondi. Nell'allenamento controllare la scelta «Rivali» prima di partire: ricaricando la pagina torna «principianti».
- **1.4.13 da provare giocando:** una regata a testa (Ale in Chromium, Lucio in Firefox): i rivali prima del via sono più ordinati? Risposta sulla poppa «noiosa» in `OSSERVAZIONI-GIOCANDO.md` (regata dell'8 dic 0:53): se vuoi, voce nuova «rivali che giocano la poppa».
- **1.4.12 da provare giocando:** una regata lunga a testa (Ale in Chromium, Lucio in Firefox): dire se scatta e se le raffiche sparse sembrano giuste.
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
- A ogni cambio della guida dei rivali i confronti al bit dei collaudi passano alla versione nuova (ora `v1.4.16` per coach, storico_rivali, regole_15_16, regola18, freccia).
- **GitHub:** lettura di un giro intero: `bash tests/leggi_giro.sh ID NOME [--dettaglio]`; `gh workflow run collaudi.yml` (`allowed_domains` github.com e api.github.com); registri di un pezzo: `gh api --allow-escape-sequences repos/calle76/scuola-di-vela/actions/jobs/ID/logs`. Online: https://calle76.github.io/scuola-di-vela/
- Scrivere fuori dal repo solo con percorsi esatti e l'ok di Ale. Mai `//` a metà riga in `js/`.

## Decisioni di Ale ancora valide

- I «via» alle correzioni grosse si danno tutti insieme quando i crediti sono ripristinati. Con pochi crediti: testi, collaudi, proposte.
- Altre batterie del circuito: restano a sorteggio. «Rifai questo tratto» e domande sulle penalità: nel Coach dopo Deriva. Coach «scarso» = 6° (`DECISIONI.md`).

## Dove sta cosa

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 159), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F176), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
