# Scuola di vela — istruzioni per Claude Code

Progetto personale e non commerciale: un simulatore didattico di vela, in un'unica pagina (`index.html` più i file di `js/`, dalla 1.0.3), da giocare sul computer con la tastiera. Chi lavora con te non è né un velista né un programmatore di professione: spiega in italiano semplice, riporta i numeri così come escono (anche quelli sgraditi) e non chiedergli di giudicare la plausibilità nautica; la giudicano le fonti scritte e i video (`docs/FONTI-PUBBLICHE.md`). Dal 6 dicembre 2026 c'è anche un velista esperto (trovato da Ale): le sue risposte valgono come **una fonte** in più, non come verdetto (`docs/DOMANDE-AL-VELISTA.md`).

## Da leggere prima di lavorare

- Sempre, per primi: `docs/STATO.md` (a che punto siamo, una pagina, aggiornata a ogni fine lavoro) e `docs/DA-FARE.md` (le cose da fare, nell'ordine deciso da Ale: si prende la prima). Poi, se il compito lo richiede: `docs/IL-GIOCO.md` (com'è fatto il gioco, una pagina; dal 6 novembre 2026 vale su tutti gli altri), `docs/CARRIERA.md` (la carriera per tutti i livelli, una pagina; dal 28 novembre 2026 sulla carriera vale anche su `IL-GIOCO.md`), `docs/TRAMA.md` (dal 29 dicembre 2026: ogni scelta della carriera, dove, quando, come e con quali conseguenze; ogni idea nuova di Ale sulla storia entra prima lì) e `docs/PROGETTO.md` (principi). **Non si leggono interi:** `CHANGELOG.md` (441 KB: solo le prime 30 righe per le ultime versioni, il resto con `grep -n "^## 1.3.x"`; la storia fino alla 0.24 è in `docs/archivio/`) e `docs/COLLAUDI.md` (115 KB: solo con `grep -n "collaudo_nome" docs/COLLAUDI.md`, mai la tabella «Browser» intera). La storia giorno per giorno è in `docs/archivio/STATO-storico-novembre.md`: da aprire solo se serve.
- **Il codice non si legge mai tutto.** Dalla 1.0.3 è diviso: `index.html` (stile e struttura) e `js/` (`motore.js`, `base.js`, `contenuti.js`, `gioco.js`, `regate.js`, `fantasmi.js` (dalla 1.4.68: i rivali guardano avanti), `protesta.js` (dalla 1.4.89), `diario.js` (dalla 1.4.90: il diario della carriera, solo nella prova), `avvenimenti.js` (dalla 1.4.99: l'elenco di tutte le scelte della carriera, con le probabilità; lo leggono anche `sperimentale/trama/` e la mappa), `inverno.js` (dalla 1.4.92: la stagione corta e l'inverno, solo nella prova), `tappa.js` (dalla 1.4.96: la tappa di prova con le scelte, solo nella prova), `nuovo.js` (dalla 1.4.97: il nuovo che ti segue, solo nella prova), `usura.js` (dalla 1.5.0: la barca che si consuma, solo nella prova), `conti.js` (dalla 1.5.1: i conti aperti e la sfida nella stagione, solo nella prova), `posti.js` (dalla 1.5.2: un posto per tappa e il campo da provare, solo nella prova), `storie.js` (dalla 1.5.4: le lamentele, la beneficenza e la cena, solo nella prova), `disegno.js`, `registratore.js`, `moviola.js`, `suoni-dati.js` (dalla 1.2.7: suoni registrati in base64, non si apre), `suoni.js`, `avvio.js`, `laboratorio.js`, caricati in quest'ordine; la prima riga di ogni file dice cosa contiene). Si apre solo il file che serve, e dentro si legge prima la mappa:
  `grep -nE "^  // ([A-ZÀ-Ú]{4,}|-{3,})" js/nome.js`
  Le intestazioni `// ====` (sezioni) e `// ---- … ----` (sottosezioni) sono la mappa: chi aggiunge una parte nuova le aggiorna. Una riga eseguita al caricamento di un file non vede le funzioni dei file caricati dopo: il codice nuovo che deve partire all'avvio va in `avvio.js`.
- Sul metodo: `docs/METODO.md` (fasi, traguardi, revisione a fine tappa; **una lezione a ogni voce chiusa**, applicata subito); `docs/DECISIONI.md` (decisioni prese e quanto costa cambiarle) prima di aprire un livello o una proposta grossa, e ogni decisione nuova di Ale ci va con una riga.
- Sul prototipo del fiocco: `docs/SPERIMENTALE.md`, `docs/FISICA-E-TARATURE.md`, `docs/FONTI-PUBBLICHE.md`, `docs/CONTENUTI-DA-VERIFICARE.md`.
- Su livelli e ruoli vale `docs/IL-GIOCO.md`; sulla carriera (stagioni, sponsor, trofei, curriculum, rivali) `docs/CARRIERA.md`. Il disegno di prima, superato in parte, è in `docs/archivio/` (`VISIONE-LIVELLI-E-CARRIERA.md`, `ROADMAP.md`): si apre solo per le idee sui livelli futuri.
- Lo stato corrente sta nei documenti, non qui: non fidarti di quello che ricordi.
- **Tenere brevi i file che si leggono all'inizio** (Ale e Claude, 17 novembre 2026): a fine lavoro **si sostituisce** la sezione «Dove siamo» di `docs/STATO.md` (una pagina, circa 6 KB) invece di aggiungere paragrafi in cima; le voci chiuse di `docs/DA-FARE.md` si tolgono e vanno in `docs/archivio/`; una voce è una riga, il dettaglio sta nella proposta o nell'osservazione.

## Principi (da `docs/PROGETTO.md`)

1. Simulatore prima che gioco: la fisica deve essere plausibile.
2. Tutto sempre giocabile in modalità libera.
3. Gli aiuti si possono disattivare.
4. Onestà sui contenuti: ogni affermazione nautica va verificata e le semplificazioni si dichiarano.
5. Nessun marchio di classi o costruttori nel gioco, nessun titolo che sembri ufficiale (il logo e il nome «Scuola Vela FIV» sono marchi registrati). Dati esterni solo con licenza libera e citazione (eccezione dal 16 ottobre 2026: valori numerici misurati, letti da pubblicazioni scientifiche e citati, si possono usare nel motore). Si parafrasa, non si copiano testi o tabelle delle fonti. «Brevetto», mai «patente»; sempre «nessun valore legale».
6. Solo computer con tastiera.

## Come si lavora

- **Due fermate per ogni compito.** Fermata 1: scrivi una proposta (modello più semplice plausibile, criteri misurabili con soglie dichiarate come attese nostre, costanti nuove con quali sono ipotesi, fonti, rischi) e fermati, senza codice nel motore. Fermata 2: solo dopo il via implementa, misura e riporta, poi fermati.
- **Le soglie non si cambiano dopo aver visto i risultati** senza dirlo. Un numero fuori fascia si riporta com'è.
- **Un solo tentativo non basta**, nemmeno per dire che una cosa non succede: molti tentativi con semi fissi, e dì quanti.
- **Il metro di misura non deve dipendere da ciò che si misura.** Un controllo scritto come «nessun caso sbagliato» è vero anche con zero casi: verifica che abbia misurato davvero.
- **Collauda guidando davvero la barca** (pilota automatico, aggancio `#collaudo`) e anche in una pagina caricata come la carica un giocatore, senza `#collaudo`.
- **Non-regressione.** Dalla 1.1.0 (pulizia del codice, ramo `pulizia`) il gioco ha solo la barca dell'1b: `polare.js` e `raffiche_e_virate.js` (carattere per carattere col riferimento) e `impronta1b.js` (al bit) misurano quella. Il prototipo del fiocco si confronta con la barca a una vela della 1.0.78, congelata in `tests/fisica/motore1a.js` (`MOTORE=1a node polare.js` dà le uscite di prima): la sua barca senza fiocco deve restare identica a quella (oggi non lo è già più dalla tappa C: scarto fino a 2,73 nodi, `CHANGELOG.md` 1.1.0).
- **Pannello** a 1360x650 senza pixel di eccesso, anche nel caso peggiore.
- **A ogni versione del gioco aggiorna la costante `VERSIONE` (in `js/gioco.js`) e la voce del `CHANGELOG.md`**; `tests/collaudo_versione.py` controlla che coincidano.
- **A ogni versione chiusa, il tag annotato `vX.Y.Z`** sul commit della versione (`git tag -a vX.Y.Z -m "Versione X.Y.Z"`); a fine lavoro `git push origin main --tags` (lo fa Claude, vedi «Git»). Dall'8 novembre 2026 ci sono i tag di tutte le versioni dalla 0.18 (prima la costante `VERSIONE` non c'era).
- **Ogni versione aggiorna `CHANGELOG.md`.** I prototipi non sono versioni: stanno in `sperimentale/`, non toccano `index.html` né `js/`, e vanno sotto «Sperimentale».
- Nei prototipi segna ogni riga cambiata con `// FIOCCO`. A ogni compito chiuso aggiorna i documenti in `docs/`.
- **Risparmio di crediti.** Lancia solo i collaudi direttamente legati alla modifica; i controlli veloci di non-regressione (`polare.js`, `raffiche_e_virate.js`) restano sempre da lanciare. Non aspettare la suite completa né i collaudi lunghi. **I giri completi girano su GitHub, li lancia Claude** (dal 27 novembre 2026: `gh workflow run collaudi.yml`, completo solo a fine blocco di lavoro, `-f veloce=true` quando serve; poi legge il giro per intero e lo riporta). Mai «lancia `tests/lancia_tutti.sh` sul tuo PC». **Giri mirati** (Ale, 29 novembre 2026): una modifica o un mutante si prova con `-f patch=… -f solo=…` sui soli collaudi che la riguardano più un confronto al bit; GitHub fa girare circa 20 lavori insieme (un giro intero sono 8), quindi niente decine di giri interi in parallelo. Se un collaudo è indispensabile per capire se la modifica funziona, lancialo tu, **uno per volta e col freno termico** (`python3 tests/freno.py 64 55 comando…`: il PC è arrivato a 85 °C).

## Git

- **Commit e push li fai tu** (Ale, 27 novembre 2026; dal 17 ottobre il push lo faceva lui). Paletti: si pusha solo `main` e i tag (`git push origin main --tags`), solo dopo un commit a collaudi verdi; **mai `--force`, mai altri rami**; su GitHub `main` è protetto contro sovrascrittura e cancellazione. Il push e `gh` escono dalla sandbox (`allowed_domains` github.com, api.github.com). Si committa solo a collaudi verdi e versione chiusa, aggiungendo i file **uno per uno** e dicendo sempre quali sono entrati e con che messaggio. Prima di committare, `git status --short` per controllare che non entri niente dell'ambiente.
- **A ogni push partono da soli i controlli veloci** (`controlli.yml`, voce 117; sette dal 9 dic, con `controllo_uscite.py`): dopo il push Claude guarda l'esito con `gh run list --workflow controlli.yml -L 1` e lo scrive nel rapporto; se è rosso, si corregge col commit dopo.
- **Mai `git add -A` né `git add .`**: i file `.gitmodules`, `.bashrc` e `.mcp.json` e la cartella `.codex/` li monta l'ambiente e vanno lasciati fuori.
- Prima di chiudere, controlla che `index.html` e `js/` non risultino modificati nelle sessioni sul prototipo.

## Stile

Rispondi in italiano. Rapporti brevi e chiari: cosa hai fatto, cosa hai misurato (con i numeri), cosa non convince, cosa serve da lui. Niente giri di parole.

**Essere onesto nelle risposte** (Ale, 22 dicembre 2026): gli errori propri si dicono subito e per primi; i risultati che non passano si riportano come sono; quello che non si sa o non si è verificato si dice («non lo so», «non verificato»); niente frasi che fanno sembrare un risultato migliore di quanto sia.
