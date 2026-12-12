# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 12 dicembre 2026 (gioco alla **1.4.28**, tag `v1.4.28`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **12 dic:** **1.4.28** (voce 175): in poppa la raffica si vede (schiuma nella scia, piena a +8% sopra la polare, seconda prova) e si sente (fruscio del vento); la fisica non cambia. Prima prova (+10%) non passata sui semi nuovi.
- **Giro completo sulla 1.4.28** (48922438427): verde salvo `collaudo_torneo` Chromium, browser chiuso a metà («Target closed», nessun numero fuori soglia); rilanciato da solo (48929658220) verde in tutti gli 8 pezzi. Gli altri: solo casi noti e misure di tempo (`sei_barche` N4).
- **177 a-c fatte:** `tests/collaudi_da_lanciare.py`, revisore a contesto pulito (`REVISORE.md`, usato su ogni esito: ha trovato punti veri ogni volta), `tests/controllo_testi.js` negli otto controlli a ogni push.
- **178 non entra** (§23 di `PROPOSTA-VENTO-SUL-CAMPO.md`): a 6-8 nodi il lato più ventoso conviene (C7 61%) ma i rivali non arrivati crescono del 9,3%. **176 A non entra** (`PROPOSTA-VOCE-176.md`): rivali non arrivati +13,7%; contatti alla boa di bolina quasi assenti già oggi (3 su 300 regate). Stesso nodo: la finestra d'arrivo scarta più rivali quando la regata si allunga.
- **Voci nuove (Ale, 12 dic):** 179 (una regata su quattro del torneo a 6-8 nodi, poi si riprova la 178), 180 (revisione all'indietro degli esiti, estesa se trova difetti), 181 (suoni stereo e suoni nuovi).
- **Lezioni nuove** in `METODO.md`: contare gli eventi, non i campioni; elenco fisso delle pratiche professionali da ripassare a fine sessione.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto e giornate di vento, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; voce 87 con la 88 (onde); 137 tappe 2 e 3 e 168 non entrate.

## Cosa aspetta Ale

- **1.4.28 e 1.4.27 da provare giocando:** in poppa la raffica si vede e si sente? Salti più lenti e giornate di vento si riconoscono?
- **176:** boa di disimpegno spenta o accettata per realismo? Tappa B (cancello) sì o no.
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
