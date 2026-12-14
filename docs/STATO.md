# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 14 dicembre 2026, pomeriggio (gioco alla **1.4.41**, tag `v1.4.41`; versione di prova con `?prova`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **1.4.34-1.4.38 (13 dic):** cancello nelle regate lunghe, suoni stereo, layline nella seconda bolina, rivali sul lato forte anche lì (contatti +5,8%, accettato).
- **14 dic (giorno):** **1.4.42** rivali misti nell'allenamento (voce 186: ognuno esperto o principiante a sorte, metà e metà, senza pulsante; M1-M5 passano). Carta della carriera: fortuna coi meriti, singole verso il basso, fortuna di stagione coi requisiti, **sostituzione a metà stagione** (Deriva→Fiocco e Fiocco→Gennaker): X1-X4 passano, K10 10,5% sui semi di conferma (soglia 10%), riportato (`carriera-185/PROPOSTA-SINGOLE.md`). **Pomeriggio:** carta ritarata, ogni barca giocabile come la Deriva (rivali della stessa forza su tutte le barche, compagno del tuo livello): bravo col titolo entro 3 stagioni Deriva 59%, Fiocco 59-61%, Gennaker 46-47% (era 6%); medio sul Gennaker 2-4%; confermata su semi mai guardati; R3 resta al limite (albo 36,0%).
- **Onde (88), passo F (13 dic):** le S non rendono; onde ferme fino al Gennaker.
- **Notte del 14 dic:** revisione delle singole e proposta carriera nel gioco. **1.4.39:** versione di prova `?prova` (o `prova/`), salvataggi a parte; la carriera nuova si sviluppa lì e diventa pubblica coi tre livelli. **1.4.40-1.4.41:** nell'allenamento si scelgono vento e giornata («oscilla», non «oggi»); leggero + mare spento. `suoni_stereo` S2 rifatto (oscillava per il vento simulato, non per l'audio).
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, giornate di vento, regata leggera, cancello, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; onde (88) ferme fino al Gennaker, lezione delle S (87) tolta; 168 non entrata.

## Cosa aspetta Ale

- **Da giocare:** l'allenamento coi rivali misti (1.4.42) e la carta (`sperimentale/carriera-185/carta.html`, da «bravo»): ora c'è anche «ti chiamano sul Fiocco a metà stagione». La versione di prova resta un cantiere (Ale, 14 dic).
- **Da decidere:** K10 con la sostituzione (10,5%): si tiene così, o la sostituzione costa mezza mollata, o i robot accettano meno? Carta: R3 al limite (ora l'albo, 36,0%; la taratura «ogni barca come la Deriva» decisa da Ale), G4 (sostituto 0,25-0,27, soglia 0,3). **Percorsi (domanda del 14 dic):** proposta di percorsi per barca (vedi rapporto), da mettere in lista?
- **Da decidere (altre voci):** 105 A2 (via o «aspetta la 114»); 95 (chiuderla?).
- **Carriera aperta (185):** decisa in `CARRIERA.md`; simulazioni e prototipo di carta (`carta.html`) in `sperimentale/carriera-185/`; dubbi in `PROPOSTA-CARRIERA-APERTA.md` §23.
- **Da provare giocando:** il cancello (girarlo orzando con la scotta lascata: il pilota delle misure scuffia spesso lì); i suoni nuovi in cuffia, con «prua in alto» e «nord in alto»; la regata leggera; il rivale che non si ferma dopo la boa.
- **Da decidere (181):** con la scotta automatica il fruscio della scotta suona anche senza toccare i tasti (la scotta si muove davvero). Va bene così?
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
