# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 13 dicembre 2026, mattina (gioco alla **1.4.38**, tag `v1.4.38`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **1.4.34 (13 dic, voce 176 B, Ale: «accetto, chiudi»):** nelle regate lunghe a bastone il **cancello**: due giri, due boe larghe 40 m a 93 m dalla linea, boline di 480 m, regata di circa 17-18 minuti. Tre conferme su semi nuovi, nei due browser. Fuori soglia e accettati da Ale: la boa di destra la prende il 22-23% dei rivali (atteso 35-65%), contatti al cancello circa 2 volte quelli alla boa 1, virate per bolina un po' meno (boline più corte). Revisore fatto.
- **1.4.35 (13 dic, voce 181):** suoni stereo (vento, rivali, boa, barca giuria, contatti, gabbiano che passa) e suoni nuovi (mare che cambia e segue il vento, serie di onde, colpi di prua, scotta, acqua dei rivali). Nel menu: «stereo», «mono», «spenti». Fuori soglia e detti: M3 (il mare varia 8,8-9,7 dB, ma quello di prima da solo già 8,0-8,5), N1 (+6% sul passo), S2 (il metro balla di ±1,5 dB); limite del peso del file portato da 900 a 1400 KB, dichiarato dopo la misura.
- **1.4.36 (13 dic):** correzioni dopo il giro completo: finestra delle impostazioni che sforava (scelte dei suoni più corte), due collaudi adattati alle regate lunghe.
- **1.4.37 (13 dic):** la layline si vede anche nella seconda bolina delle regate col cancello (regata di Ale delle 8.15). **1.4.38 (voce 184, Ale «entra così»):** i rivali scelgono il lato forte anche nella seconda bolina; contatti +5,8% nella conferma (soglia +5%), accettato.
- **Onde (88), passo F, 13 dic:** velocità dell'acqua nell'onda, onde da più direzioni, 18 piloti a S, con 1, 5 e 50 km d'acqua libera: **le S non rendono in nessun caso** (da −1,5% a +0,1%, soglia +1%). F-a non rompe niente del passo E; F-b sì (O2). Il banco calcolava a 0,05 s e inventava una spinta all'indietro sulla barca ferma: col passo del gioco F0 passa 8 su 8. `PROPOSTA-ONDE-PASSO-F.md`, Esito.
- **1.4.31-1.4.33 (12 dic):** boa di disimpegno; il rivale non si ferma più a cedere dopo la boa; classifica e distacchi dicono la stessa cosa.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, giornate di vento, regata leggera, cancello, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; voce 87 con la 88 (onde); 168 non entrata.

## Cosa aspetta Ale

- **Da provare giocando:** il cancello (girarlo orzando con la scotta lascata: il pilota delle misure scuffia spesso lì); i suoni nuovi in cuffia, con «prua in alto» e «nord in alto»; la regata leggera; il rivale che non si ferma dopo la boa.
- **Da decidere (181):** con la scotta automatica il fruscio della scotta suona anche senza toccare i tasti (la scotta si muove davvero). Va bene così?
- **180, controlli facoltativi sulla giuria:** contatti veri nella zona 0,5-2 m della 138 e colpe cambiate dalla 140 con la giuria a posteriori. Li facciamo?
- **Da decidere (88):** le onde entrano nel gioco come fisica (consiglio: F-a, spazio d'acqua secondo la giornata da decidere a parte)? E la lezione delle S (87): con questa fisica non avrebbe niente da far vedere; il guadagno delle S andrebbe cercato nella voce 86 (rollio e vento apparente).
- **Velista:** domande C1-C3 in `DOMANDE-AL-VELISTA.md`. **Dubbio per Opus:** K1 della marcatura (`PROPOSTA-VOCE-170-RESTO.md`).
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti); tasto M sui momenti alla boa. **Lucio:** oss. 135 e lezione 11. **Disco esterno:** `bash tests/copia_su_disco.sh` da solo, senza altre parole dopo (ultima il 12 dic alle 19.21).
- **Idea di Ale non in lista (25 nov):** i rivali guardano l'ingaggio prima di virare.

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

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 159), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F199), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
