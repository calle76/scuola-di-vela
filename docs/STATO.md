# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 12 dicembre 2026, pomeriggio (gioco alla **1.4.29**, tag `v1.4.29`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **12 dic (pomeriggio):** **1.4.30** (voce 178, «sì certo» di Ale): nelle regate a 8,5 nodi o meno un lato del campo, sorteggiato, ha fino al 15% di vento in più; i rivali lo indovinano nel 55% (principianti) o 75% (esperti) dei casi. Chi sta sul lato giusto vince 61% delle coppie (guardia e conferma); rivali fuori tempo 0 → 0, contatti −11%. Giri mirati verdi.
- **Errore di misura trovato (§27 di `PROPOSTA-VENTO-SUL-CAMPO.md`):** gli strumenti delle regate intere si fermano all'arrivo del pilota, e il loro «non arrivati» contava i rivali **dietro al pilota**. Aveva bocciato la 178 (ora entrata) e la 176 A; lo stesso conto è in 92, giornate di vento, 114, 179: **si rivede nella voce 180, prossimo lavoro** (sessione nuova consigliata).
- **1.4.29** (voce 179): una regata su quattro del torneo lungo a 6-8 nodi. Giro completo verde. I controlli dopo il push erano rossi per quattro push (un dato scritto e mai letto): corretto, lezione in `METODO.md` (l'esito si legge subito).
- **137 chiusa nei fatti** (tappa 2 rifatta non entra, §26; tappa 3 = la 178, entrata). **171 chiusa** (Ale). **1.4.28** (voce 175): in poppa la raffica si vede e si sente.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, giornate di vento, regata leggera col lato più ventoso, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; voce 87 con la 88 (onde); 168 non entrata.

## Cosa aspetta Ale

- **Da provare giocando (1.4.27-1.4.30):** in poppa la raffica si vede e si sente? Giornate di vento si riconoscono? La regata leggera (6-8 nodi) è giocabile o troppo lenta e a caso? Nella regata leggera si sente che un lato va più forte?
- **137:** togliere la riga dalla lista (tappa 1 e tappa 3 nel gioco, tappa 2 non entrata)?
- **176:** aspetta la voce 180 (il numero che bocciava la A era sbagliato); poi boa di disimpegno e tappa B.
- **Velista:** domande C1-C3 in `DOMANDE-AL-VELISTA.md` (Ale le gira).
- **Dubbio per Opus:** K1 della marcatura (`PROPOSTA-VOCE-170-RESTO.md`, in fondo).
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti): tipo A bastone e tipo B triangolo come da voce 2; tasto M sui momenti alla boa, una riga a mano per ogni M.
- **Lucio:** il finale dell'oss. 135 e la lezione 11. **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 1° dic).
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

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 159), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F185), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
