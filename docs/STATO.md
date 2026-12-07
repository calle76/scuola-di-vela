# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 7 dicembre 2026 (gioco alla **1.4.9**, tag `v1.4.9`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **6 dic notte, dopo (Opus; «vai con 118 e 119, dopo la 121», poi «via 119 A e 121, vedi tu se serve B»):** **118 chiusa:** `tests/controllo_nomi.js` nei controlli veloci di ogni push (9 mutanti su 10; nel gioco nessun nome sbagliato). **1.4.8: il file dell'errore** (119 A): scaricabile dal riquadro rosso e da «Regate registrate», ultimi 3 tenuti; `collaudo_errore_file.py` 26 su 26 in Chromium e Firefox, pannello senza eccesso. **119 B non ora** (decisione delegata: si fa se un file vero non basta). **121 provata: S1 e S2 non passano** (amplifica un difetto visto, non trova prima del caso quelli rari; ha sfruttato il secondo scartato dal lettore); `tests/banco_cerca.py` resta come amplificatore.
- **6 dic notte (Opus):** **1.4.7, i cali anche nel torneo** (Ale: «ok»; rivali come oggi). Giro completo: tre rossi, nessuno del gioco: durata del triangolo 11,1 min (Ale: «non accorciare niente», P4 ora 9-12 min), due difetti del metro del Coach corretti (confine del mezzo grado, 5 semi). **Domande al velista** pronte (`DOMANDE-AL-VELISTA.md`, pagina da compilare). Regata delle 19:08: solo 5 s, interrotta.
- **6 dic sera, tardi (Opus, «vai con la 3, poi la 1»):** **ricerca sulla profondità dei cali** (§16): nessuna misura diretta; con F157 il gioco sta già dove dice il mare aperto (sotto il 90% del medio il 14% del tempo, atteso circa 16%), i cali restano così. **137 A misurata** (§17): nessuna delle 4 regole per evitare i cali fa arrivare prima i rivali (da +1,3 a +4,0 s, 900 coppie), non entra. Regata di Ale delle 17:12 letta (terzo; momenti decisivi registrati: la 164 funziona).
- **6 dic sera, dopo:** regata di Ale delle 15:31 letta (quarto, nessun contatto suo; prima verifica in regata della 163: la 13 citata era giusta); momento decisivo mostrato: il salto di vento. **1.4.6:** il file della regata registra i momenti scelti (oss. 164).
- **6 dic sera (Opus, via di Ale «Via 162»):** **1.4.5: il momento decisivo più vario** (posti guadagnati o persi, salto di vento preso bene o male, la manovra pulita che ha deciso la regata, il giro di boa solo se è lei); metro **sulla flotta** invece che sulla rotta ottimale (costa 1 s di calcolo e c'è solo in Deriva: cambio dichiarato). Su 160 regate col pilota nessun tipo oltre il 58%; in Firefox la schermata finale ha solo 24 px liberi, quindi lì va una frase breve. Da sentire da Ale e Lucio se i momenti scelti convincono giocando.
- **6 dic pomeriggio (Opus, via di Ale «vai con la 163 e poi la 162»):** **1.4.4:** la regola 13 si cita solo per chi sta virando davvero (oss. 163): il confronto sbagliato decideva anche colpe e guida dei rivali (450 regate: la 13 da 83 a 45, contatti da 501 a 490). Corretti insieme due metri (Z3 di `collaudo_regola18`, K4 di `collaudo_regola21`); riferimento delle regate della Scuola ora `v1.4.4`. **162:** proposta in `PROPOSTA-VOCE-162.md`, aspetta il via.
- **6 dic (Opus, domande di Ale sulle 5 regate di allenamento del 5-6 dic):** **1.4.3:** in moviola le chiazze di raffiche e cali si muovono (oss. 160); il Coach dice «oltre la layline» solo se la virata lo è anche col vento con cui arrivi alla boa (oss. 161). Criteri tutti passati in Chromium e Firefox (la prima patch aveva un difetto, trovato dal collaudo: mancavano le raffiche nate fra due copie). **Giuria sui 9 contatti di Ale:** colpa giusta 9 su 9; in 2 la regola citata è la 13 invece della 10 (oss. 163, difetto piccolo del testo). **Oss. 162:** Ale ha scelto i tipi di momento decisivo (posti persi, salto di vento, manovra fatta meglio); proposta da scrivere.
- **5 dic (Opus, via di Ale «114 A prova terza strada, 137 ok tappa 1», il gioco non cambia):** **114 A terza strada non entrata** (i posti secondo dove si nasce non servono; esperti −15%, P4 −3,7 punti; la sonda indica la frenata che si annulla con una barca dietro entro `R_MAN`, il doppio per gli esperti): ferma, decide Ale. **137 tappa 1 misurata:** i cali passano tutti i criteri misurabili, in guardia e conferma, coi rivali come oggi; manca V (immagini in `sperimentale/voce-137/`); i rivali che evitano i cali diventano più facili del 20% in conferma (R1 no).
- **5 dic notte (Opus, in autonomia, il gioco non cambia):** **114 A passo 3, seconda versione (attesa su una mura sola, a dritta, F165) non entrata:** sui semi di guardia zig-zag −70%, poppa veloce −92%, contatti dei principianti −46%, ma esperti solo −15% (P1, P1b) e partite entro 15 s −4,8 punti (P4). Dopo due versioni mi sono fermato, come chiesto. Causa di fondo trovata: il posto sulla linea è sorteggiato senza guardare dove la barca nasce, e a −180 s mezza flotta attraversa il campo. Proposta di una terza strada in `PROPOSTA-VOCE-114A.md` (fine). **137:** tappa 1 pronta per il via (§13 della proposta: cali come zone in più, criteri riuniti). **88:** trovata una misura vera (F179, scafo di skiff in vasca con onde di 4 cm: +4-11%), stesso ordine del modello; quella che servirebbe (a vela, onde di 20-30 cm) non esiste in rete: la voce resta ferma.
- **Piano in fasi (Ale, 1° dic sera):** `DA-FARE.md` riscritta in ordine: 0 pulizia → 1 giuria (139, 138, 140) → 2 partenza (114 A) → 3 vento (137) → 4 onde (88, prima la ricerca di una misura) → 5 rivali (114…) → 6 strumenti in parallelo → 7 carriera e storia (103, 141…) → 8 abbellimenti (alla fine, se non sconvolgono il codice) → 9 chiusura di Deriva. Si lavora dalla prima riga della prima fase aperta, fino in fondo. Tolte 9 voci già assorbite in altre.
- **7 dic, voce 114 fino alla 1.4.10 (dettaglio in `PROPOSTA-VOCE-114.md`):** 1.4.9 = sonda dello stato della guida (solo `#collaudo`). Causa dello zig-zag: la guida non ha memoria. Provate e non entrate H1, H2, tappe 1-2, H4, H5, P1-P3; soglie per zona scritte prima. **1.4.10:** chi ha la precedenza tiene la manovra (F2 −74%, acqua libera −21%).
- **7 dic pomeriggio, 1.4.11 (Ale: «deve avere memoria chiunque faccia una manovra», poi «A»):** anche chi deve cedere tiene la manovra con la stessa barca (variante M1b; la M1 rompeva lo scenario 5). Conferma su semi mai usati: acqua libera −38%, contatti 528 → 501, arrivo +0,25%; **fuori soglia e accettati da Ale:** contatti alla boa F5 43 → 49 (soglia 46) e tempo perso a manovra da chi cede 3,9 → 6,1 s (decide il tempo totale, decisione di Ale). Giro completo della 1.4.10: rosso per due collaudi rimasti indietro (versione scritta fissa; riferimento v1.4.4), corretti, e `freccia` F1 in Firefox che fallisce ogni tanto (verde al secondo giro).
- **7 dic sera, memoria in partenza (proposta S): non entrata.** S1 (vicino alla linea nei primi 60 s), S2 (anche prima del via), S3 (prima del via, spenta a chi decide di partire o è in anticipo): tutte fanno fallire `collaudo_partenze.py` (rivali non partiti entro 60 s). S3: contatti prima del via −25%, zig-zag prima del via −41%, ma zig-zag in partenza solo −16% e «fuori» +13%. Serve la guida a stati, non la memoria da sola.
- **Prossimo (sessione nuova):** leggere i 19 giri della **proposta B** (memoria spenta a 60 o 80 m dalla boa invece che a 40; criteri e semi in `PROPOSTA-VOCE-114.md`, «Proposta B»), elencati in `sperimentale/voce-114/giri_B.txt` (variante, cosa, numero del giro). Lettori: `leggi_114.py zone|regate|banco` (base `s5`, per F5 anche `s4`); per F5 contare i contatti per famiglia dalle righe SCENA. Se una passa: conferma sui semi scritti, poi versione. Poi: file dell'errore da Lucio e Ale se compare il riquadro rosso; tappa 2 della 137 col via di Ale; risposte del velista.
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
