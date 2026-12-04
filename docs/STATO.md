# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 4 dicembre 2026 (gioco alla **1.3.99**, tag `v1.3.99`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **4 dic (Opus, voce 144, il gioco non cambia):** provata e non entrata: il caso 147 sale da 0 a 9 su 16 (soglia 14), ma la regola 16 raddoppia nelle regate intere (21 → 40) e la colpa del pilota sale (182 → 185). La scena del 146 è sbagliata (W troppo vicina), la parte B non si è potuta misurare.
- **4 dic (Opus, 139c, il gioco non cambia):** banco con la barca giuria: caso 146 instabile (la prova dello spazio non vede la barca giuria), 147 non concorda (da capire). Lacune nella nuova voce **144**. Banco: 38 scene, 30 concordano.
- **4 dic (Opus, 1.4.0, voce 140 C):** chi tocca un'altra barca perché costretta da una terza è esonerata e la penalità va alla terza (43.1(a), caso 51: da 0 a 14 su 16). Nelle 450 regate cambia 1 contatto su 501. **Voce 140 chiusa.**
- **4 dic (Opus, 139b, il gioco non cambia):** boa di poppa nel banco dei casi: scene 75, 2 e 59 **concordano** tutte; 25 (tocca il boma), 12 (serve il disegno) e 63 (nessun contatto) non entrate. Banco: 35 scene, 28 concordano. Giro completo della 1.3.99 letto: solo rossi già noti e due confronti al bit portati alla 1.3.99.
- **4 dic (Opus, 1.3.99, voce 140 B):** alla boa, chi ha diritto allo spazio è esonerata solo se naviga dentro lo spazio (43.1(b), caso 93): se gira verso l'altra e lontano dalla boa, la colpa è sua. Caso 93 alla boa da 1 a 11 prove su 16 giuste; **criterio B1 («concorda») non raggiunto**: nelle altre 5 il contatto arriva mentre la barca orza ancora verso la boa. Collaudi verdi.
- **4 dic (Opus, 1.3.98):** la giuria nuova **rivista sui contatti veri delle registrazioni** di Ale (`tests/rigiudica_registrazioni.py`, 127 contatti, 54 confrontabili col verdetto registrato): corretto un difetto della 138 (esonerava chi aveva appena virato vicino all'altra, 4 casi su 54); reazione della prova dello spazio da 1 a 1,5 s (Ale; F178). Ora 3 colpevoli diversi dalla giuria di prima su 54, fra cui il caso di Ale. **Un suono a ogni scontro**, anche i ritocchi (Ale). Giro completo della 1.3.97 letto: solo rossi già noti in Firefox (`triangolo` T2b, `avversari1b` scenario 5).
- **4 dic (Opus, 1.3.97, voce 140 A; via di Ale):** **la prova dello spazio**: quando la colpa sarebbe per la 16, la giuria rifà gli ultimi secondi con l'altra barca che reagisce dopo 1 s girando via a 15°/s fino a 40°; se così si teneva lontana, la colpa è sua (16.1, casi 25 e 75), tranne quando passa a poppa a mure diverse (16.2). Casi 13, 46 e 105 ora concordano; nelle regate intere i contatti con la 16 scendono da 46 a 16 su 500. **La giuria esamina**: col giocatore «la giuria esamina…» e dopo 2,5 s il verdetto col perché (penalità contata subito). Le colpe cambiate sono state riviste sulle registrazioni nella 1.3.98.
- **4 dic (Opus, 1.3.96, voce 138; via di Ale):** la giuria esonera chi vira, stramba o cambia rotta perché l'altra non si teneva lontana (43.1(a), casi 30 e 50): colpa all'altra con la regola di prima. Banco F1v nuovo (`tests/banco_f1v.py`), conferma su 800 semi mai guardati: 35/35 colpe all'altra quando non si teneva lontana, 40/40 a chi vira quando si teneva lontana. Caso 30 ora concorda. **Il caso di Ale (oss. 158) resta incerto**: alla sua orzata la previsione dà 0,96 m, sul margine di 1 m (colpa alla Rossa in 9 prove su 14). Regate intere: ~15 contatti su 540 cambiano colpevole. Collaudo del Coach corretto (pari distanza alla boa).
- **4 dic (Opus, fase 1, voce 139 fatta; il gioco non cambia):** **banco della giuria coi casi ufficiali** (`tests/banco_casi.py`, scene in `banco_casi_scene.py`): le barche di 24 casi del Case Book di World Sailing guidate su rotte fisse, si guarda solo la giuria; 31 scene × 16 prove, Chromium e Firefox identici. **21 concordano**, **5 no** (13, 30, 51, 23 al giardinetto rovescio, 93 alla boa), **3 no perché il gioco giudica solo i contatti** (50, 88, 46), **2 instabili** (46 col contatto, 105). Cause: la 16 del gioco è più severa del regolamento (un'orzata di 10° negli ultimi 5,2 s basta a dare la colpa a chi ha la precedenza; nei casi 25 e 75 orzate di 30° in due lunghezze e 45° in tre «lasciano spazio») → **140**; la 43.1(a) manca per 10 e 11 → **138**; la 18 col debito aperto non guarda se l'altra naviga dentro lo spazio → 140. Nuovo `tests/collaudo_casi.py` (riferimento `tests/casi_rif.json`, fra i lunghi di `lancia_tutti.sh`). Mutanti: m01 visto in 8 scene su 8, m02 visto. Correzione dello strumento dopo il primo giro, dichiarata: specchio solo a mure uguali. Esito: `PROPOSTA-VOCE-139.md`. Aggiunta anche la scena della regata di Ale (oss. 158, `c158`): oggi colpa ad Ale (13, o 16 se il contatto arriva prima della prua al vento) → materiale per la 138, la cui proposta ha ora il §7 col banco. Resta la **139b** (casi della boa di poppa, sul triangolo).

- **4 dic (Sonnet, fase 0 del piano, nessun codice nel gioco):** **133** fatta (6 proposte e `PIANO-CHIUSURA-DERIVA.md` in `archivio/`, riferimenti e indice aggiornati; la 92-BOA resta, la voce 92 è aperta). **131** già fatta nella 1.3.83 (lezione 21, finestra, glossario parlano di quattro regate; il «tre regate» che resta serve ai tornei vecchi già cominciati). **109** chiusa: la 1.3.85 rimisurata su un'altra macchina di GitHub (giro 47267183770, al tag `v1.3.85`, semi 5001-5150) dà **gli stessi numeri** del file salvato: 450 regate `BOL`, 311 `CONT`, 29 `EP`, 6 `FERMO`, tutte identiche (il tag stampa meno campi, `sep` e `rit`, tolti nel confronto). **112** rimandata alla 114 (scelta di Claude): gli interruttori V106/V122/V108 servono a `banco_tocchi.py` e a quattro mutanti, toglierli vorrebbe dire una versione nuova senza cambiare il gioco.


- **Piano in fasi (Ale, 1° dic sera):** `DA-FARE.md` riscritta in ordine: 0 pulizia → 1 giuria (139, 138, 140) → 2 partenza (114 A) → 3 vento (137) → 4 onde (88, prima la ricerca di una misura) → 5 rivali (114…) → 6 strumenti in parallelo → 7 carriera e storia (103, 141…) → 8 abbellimenti (alla fine, se non sconvolgono il codice) → 9 chiusura di Deriva. Si lavora dalla prima riga della prima fase aperta, fino in fondo. Tolte 9 voci già assorbite in altre.
- **Prossimo:** decisione di Ale sulla **144** (riprovare con l'idea dell'esito, o lasciarla) e poi fase 2, partenza (**114 A**). Idee non in lista: moviola che dice dove eri scarso o in un calo; collaudo che ogni funzione sia raggiungibile da una finestra.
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

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 158), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F176), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
