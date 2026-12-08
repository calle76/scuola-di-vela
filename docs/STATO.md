# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 8 dicembre 2026 (gioco alla **1.4.15**, tag `v1.4.15`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **PER LA SESSIONE DI STANOTTE (Ale, 8 dic sera: «farai nella prossima sessione stanotte»), in ordine:**
  1. **Chiudere la 1.4.16 (167 B1, Ale: «metti B1 e ferma B2»).** Il codice è nel working tree, NON committato (`js/regate.js`, `js/avvio.js`, `js/gioco.js` VERSIONE, `CHANGELOG.md`, `docs/IL-GIOCO.md`); è identico a `sperimentale/voce-167/v1416.patch` (se il working tree fosse pulito: `git apply` di quella). Fatti: controlli veloci con la patch verdi (48094192935); controprova con B1 spenta = identica alla 1.4.15, verde (48094184952). **Da fare:** leggere per intero il giro completo **48094178335** (`bash tests/leggi_giro.sh 48094178335 giro-1416 --dettaglio`). Rossi attesi, scritti prima: confronti al bit con la v1.4.15 (`coach`, `storico_rivali`, forse `freccia`, `regola18`, `regole_15_16`). Rosso trovato non atteso: `collaudo_allenamento` A7 S4, rosso **già dalla 1.4.15** (il rivale nuovo si salva anche con `car`): collaudo corretto e committato, da riprovare (`gh workflow run collaudi.yml -f patch=sperimentale/voce-167/v1416.patch -f solo=allenamento`). **Giro completo LETTO (8 dic 18:35):** rossi attesi `coach` K1 e `storico_rivali` R3 (due browser); `allenamento` A7 S4 (collaudo, già corretto); **non atteso `triangolo` T2b/D1 in Chromium** (distacco 5 s prima dell'arrivo entro 3 s in 14 regate su 16, soglia 90%, peggiore 3,4 s; simile al noto in Firefox di DA-FARE 105). Erano noti e ora passano: `avversari_deriva` (Chromium), `regola18` (Firefox), `partenze` (Firefox): toglierli da `fallimenti_noti.txt` solo se confermati. **Giri mirati lanciati per stanotte:** 48119681993 (1.4.16, solo triangolo e allenamento) e 48119689359 (B1 spenta, solo triangolo): se con B1 spenta triangolo è verde e con B1 rosso, la 1.4.16 cambia le regate del triangolo e il criterio va guardato (decide Ale se accettarlo come noto); se rosso anche spenta, è il difetto vecchio. Ogni altro rosso: guardare la causa prima di chiudere. Poi: commit della versione (file uno per uno), tag `v1.4.16`, riferimenti al bit portati a `v1.4.16` (come per la 1.4.15, commit 3ed7738), push, controlli.
  2. **1.4.17: il registratore scrive il livello dei rivali** (Ale: «credevo lo vedessi»): riga nuova `# rivali: esperti|principianti` nell'intestazione (`js/registratore.js`, `regSigilla` e la sessione a riga 336, `R.liv`), NON dentro la riga `# barche:` (la leggono `collaudo_contatori.py` e `rigioca_regata.py` con un'espressione). Legenda del formato aggiornata; collaudi del registratore.
  3. **Voce 137, tappa 2** (salto che arriva da sopravento e si vede): **via di Ale (8 dic)**; proposta pronta in `PROPOSTA-VENTO-SUL-CAMPO.md` §18; si parte dalla fermata 2.
- **8 dic, pomeriggio: 167 B** (`PROPOSTA-VOCE-167.md` §10-11). **B1** (chi è coperto vira o poggia dopo 4-8 s): coperture lunghe −44/−52%, contatti −8/−11%, zig-zag e virate quasi uguali; K1 non passa (26-28% contro 40%: contava anche la poppa); **entra per decisione di Ale** (1.4.16, sopra). **B2** (l'aggressivo copre) ferma dopo tre varianti (1,03-1,15 contro 2); B3 e B4 ferme con lei. Regate di Ale dell'8 dic 15:20 e 16:10 lette (`OSSERVAZIONI-GIOCANDO.md`).
- **8 dic: misura prima della proposta delle boe** (voce 114, giro 48044820766, 450 regate lunghe, 1.4.15; `PROPOSTA-VOCE-114.md`, fine): per regata, contatti alla boa 0,06 contro 0,38 prima del via (25 contro 172 in tutto, 16 dei 25 col pilota), zig-zag 1,04 contro 1,48, coppie incollate 0,22 contro 0,55, giri della boa mediana 20 s (1,3% oltre 60 s). Nelle 87 regate registrate: alla boa 0,18-0,21 contatti per regata, prima del via 0,43-3,50; in 33 regate dalla 1.3.49 nessun contatto con un debito di spazio aperto (Z7 della 49 B: no). **Proposta delle boe** (`PROPOSTA-VOCE-114-BOE.md`): via di Ale, 49 B chiusa. **Passo 0 fatto:** alla boa 0,40 zig-zag al minuto contro 0,04 in acqua libera; 78% dal «cedo / non cedo» con una barca diretta alla stessa boa (10 casi letti: 6 sì, 2 in parte, 2 no); nel 20% le due barche cedono ciascuna all'altra. **Cessioni reciproche:** l'85% viene dalla memoria della 1.4.11; `canonico` (ordine della giuria) da sola non passa, `canonico-m` passa sui semi di conferma ma non sui semi di guardia (zig-zag in acqua libera +10/14%). **Passo 1 (`boa1.patch`, «rallenta») non entra:** zig-zag alla boa −27% su tutti e due i gruppi contro −50%. Gioco alla 1.4.15; decide Ale (`PROPOSTA-VOCE-114-BOE.md`, fine).
- **8 dic: 1.4.15, il carattere del rivale è della persona** (voce 167 A, `PROPOSTA-VOCE-167.md` §8): nasce una volta, bilanciato (zonale 3-3-4, nazionale 2-4-4), salvato col nome; nel torneo l'aggressiva non punta più nessuno. Collaudo nuovo verde in Chromium e Firefox; banco F6L: contatti prima del via esperti −17%, anticipate esperti −10,3% (soglia ±10%, fuori in meglio), principianti +10% anticipate (riportato). Collaudi al bit portati alla v1.4.15 dopo la controprova. Parte B (aggressività tattica fra tutte le barche, il Coach che consiglia di marcare, B7) dopo le boe della 114.
- **Errore della 1.4.11 trovato col giro completo:** cinque collaudi confrontavano al bit con la v1.4.10, che la 1.4.11 cambia apposta; erano rossi già sulla 1.4.11. Ora riferimento v1.4.11, verdi; lezione in `METODO.md`. `scuffia_arrivo` in Firefox: il pilota non arriva nel seme 907, la regata ora si sostituisce. Il suono H5 è rosso una volta su due in Chromium (picco +1 dB), da tenere d'occhio.
- **8 dic: 1.4.14** (pulizia: tolto `b.ps114`, controlli veloci di nuovo verdi). Giro completo della 1.4.13: Z4 della regola 18 in Firefox fra i noti (Ale); **resta aperto** `collaudo_non_partite.py` regata 2, esperti, 60 s, seme 12 (Firefox): la Rossa affiancata a 2-5 m alla barca del giocatore che va dritta, scarta 40 s fino a 120 m oltre lo spillo. Patch dello scatto (−55/−35 s) misurata e **scartata** da Ale (contatti +6/+10%). Partenze registrate da Ale l'8 dic: 6, lette (contatti fra rivali prima del via ~1,3 a partenza).
- **8 dic: 1.4.13, i rivali prima del via guidati a stati** (voce 114, `PROPOSTA-VOCE-114-PARTENZA.md` passo 2; `CHANGELOG.md`). Conferma su semi mai usati: contatti prima del via principianti −57%, esperti −42% (ora meno dei principianti), zig-zag −59,4% (accettato da Ale), poppa veloce −81%, partiti entro 15 s 80,8 → 83,9%; regate intere contatti 427 → 357. Due fallimenti noti nuovi accettati da Ale (`collaudo_partenze` (1) in Chromium, G12 1 su 152 in Firefox); `avversari_deriva` caso 83 tornato verde. **Prossimo nella 114: le boe** (alle boe prima F5 sotto 46 contatti). Da tenere d'occhio giocando: più rivali mure a dritta sulla linea.
- **7 dic, voce 114 fino alla 1.4.11** (dettaglio in `PROPOSTA-VOCE-114.md`): 1.4.10 chi ha la precedenza tiene la manovra; 1.4.11 anche chi cede (acqua libera −38%, contatti 528 → 501; F5 alla boa 43 → 49 accettato da Ale). Non entrate: memoria in partenza (proposta S, rompe le partenze), memoria più lontana dalla boa (proposta B, F5 42-45).
- **Piano in fasi (Ale, 1° dic):** `DA-FARE.md`, dalla prima riga della prima fase aperta.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, bacheca, con un amico zonale, nazionale e finale col fantasma, stagione, finale, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147; oss. 150 (rara); voce 87 con la 88 (onde); partenze anticipate (fonte F147).
- **GitHub (risposte date il 30 nov):** progetto pubblico, si può copiare ma non modificare; nessuna notifica per fork o copie.

## Cosa aspetta Ale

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
