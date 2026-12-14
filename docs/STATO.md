# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 14 dicembre 2026, sera (gioco alla **1.4.42**, tag `v1.4.42`; versione di prova con `?prova`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **13 dic:** 1.4.34-1.4.38 (cancello nelle regate lunghe, suoni stereo, layline nella seconda bolina, rivali sul lato forte). Onde (88): le S non rendono, ferme fino al Gennaker.
- **14 dic:** 1.4.39 versione di prova `?prova` (la carriera nuova si sviluppa lì); 1.4.40-1.4.41 vento e giornata nell'allenamento; **1.4.42** rivali misti nell'allenamento (voce 186). Carta della carriera: fortuna coi meriti, singole verso il basso, sostituzione a metà stagione (K10 10,5%, accettato); **ogni barca giocabile come la Deriva** (decisa da Ale): bravo col titolo entro 3 stagioni Deriva 59%, Fiocco 59-61%, Gennaker 46-47% (era 6%); R3 al limite (albo 36,0%) (`carriera-185/PROPOSTA-SINGOLE.md`).
- **14 dic sera (solo documenti, crediti al 10%):** il gioco momento per momento deciso con Ale: **sempre 6 barche**, campionato da 18, 3 tappe da 2 regate con uno scarto, regata extra che costa una regata, finale ai primi 6, quattro Coach coi loro volti, curriculum di 4 voci con pesi, carriera di 5-6 anni con obiettivo e saluto (`DECISIONI.md`, `CARRIERA.md`; voci 189 e 190). Lista riordinata: 97, 121, 177 d, 144, 2, 7, 188 in `archivio/DA-FARE-tolte-14dic.md`. Simulazione della carriera rifatta con le regole nuove: passa tutto con i rivali 3 punti più deboli; 6-9 regate all'anno; un bravo arriva al Gennaker nell'89% dei casi (`sperimentale/carriera-185/PROPOSTA-SEMPRE-SEI.md`). Prossimo: allineare la pagina della carta.
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, giornate di vento, regata leggera, cancello, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; onde (88) ferme fino al Gennaker, lezione delle S (87) tolta; 168 non entrata.

## Cosa aspetta Ale

- **Da giocare:** l'allenamento coi rivali misti (1.4.42) e la carta (`sperimentale/carriera-185/carta.html`, da «bravo»): ora c'è anche «ti chiamano sul Fiocco a metà stagione». La versione di prova resta un cantiere (Ale, 14 dic).
- **Da fare:** 12 volti dei quattro Coach (contento, serio, arrabbiato), quando vuoi.
- **Da decidere:** carta, R3 al limite (l'albo al 36,0%, soglia 35%): si tiene così? (K10, taratura, finale da 3, Deriva superata, 181 e 187: decisi il 14 dic, `DECISIONI.md`; i percorsi per barca stanno nella voce 188.)
- **Decise il 14 dic:** 105 A2 aspetta la 114; la 95 resta aperta (i rivali possono fare le manovre del giocatore).
- **Carriera aperta (185):** decisa in `CARRIERA.md`; simulazioni e prototipo di carta (`carta.html`) in `sperimentale/carriera-185/`; dubbi in `PROPOSTA-CARRIERA-APERTA.md` §23.
- **Da provare giocando:** il cancello (girarlo orzando con la scotta lascata: il pilota delle misure scuffia spesso lì); i suoni nuovi in cuffia, con «prua in alto» e «nord in alto»; la regata leggera; il rivale che non si ferma dopo la boa.
- **180, controlli facoltativi sulla giuria:** contatti veri nella zona 0,5-2 m della 138 e colpe cambiate dalla 140 con la giuria a posteriori. Li facciamo?
- **Velista:** domande C1-C5 in `DOMANDE-AL-VELISTA.md` (C5: raffiche da terra col vento leggero).
- **Regate di Ale e Lucio** (Deriva, Allenamento, rivali esperti); tasto M sui momenti alla boa. **Lucio:** oss. 135 e lezione 11. **Disco esterno:** `bash tests/copia_su_disco.sh` da solo, senza altre parole dopo (ultima il 12 dic alle 19.21).
- **Idea di Ale non in lista (25 nov):** i rivali guardano l'ingaggio prima di virare.

**Mappa del gioco** (pagina per Ale, stesso link, si aggiorna a ogni fine blocco insieme a questa pagina): https://claude.ai/artifact/FUqqri6oT1ZyJmGSst3HS4

## A inizio sessione

1. Leggere questa pagina e `DA-FARE.md`; `git status --short` (i file non tracciati dell'ambiente si lasciano fuori). **E `gh run list --workflow collaudi.yml -L 3`: un giro rosso si legge per intero prima di cominciare** (`METODO.md`, 14 dic).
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
