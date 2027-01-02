# A che punto siamo

**Da leggere per primo, in ogni sessione.** **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`; prima di oggi: `archivio/STATO-lungo-31dic.md`). **Sotto 5 KB.** Da fare: `DA-FARE.md`.

*Aggiornato: 2 gennaio 2027 (versione **1.5.19**, tag `v1.5.19`; prova: `?prova`).*

## Dove siamo

- **Ultima versione, 1.5.19** (solo `?prova`, Fiocco, da timoniere): «Pronto!» entro 1 secondo; chi non è avvisato resta fuori e passa in ritardo, e da 12 nodi in su virando di colpo ci si rovescia spesso (`PROPOSTA-VOCE-233.md` §14). **1.5.18:** una guida sola per i rivali, «guardano tutte». **1.5.16:** base della randa a mano, **provata da Ale: ok**. **1.5.15:** da prodiere niente sosta al centro. In regata E è ancora quello vecchio.
- **Rivali in ritardo alla partenza (214):** causa trovata, variante misurata, **entra in Deriva con la 211** (`PROPOSTA-VOCE-214.md`, in fondo).
- **PRIMA COSA nella sessione nuova: la 211, via già dato.** Si parte da `PROPOSTA-VOCE-211.md` §8.
- **Aspetta il via:** il prototipo della terza barca (`PROPOSTA-TERZA-BARCA.md`).
- **Terza barca (129), ultimo lavoro:** fonti F277-F289 e due modelli delle velocità, nessuno passa tutto (`sperimentale/voce-129/SECONDO-MODELLO.md`).
- **Il gioco:** Scuola chiusa; Deriva completa (`IL-GIOCO.md`); Fiocco solo nella prova, manca F3 (lezioni, carriera).
- **Carriera** (`TRAMA.md`): nella prova fino alla 1.5.5. Per il Fiocco: il CV del compagno (deciso) e il compagno che cresce (idea, da decidere), `TRAMA.md` §6.
- **Difetti noti del Fiocco:** virata in fretta costa meno di quella accompagnata; qualche scuffia sottovento virando in raffica a 19-22 nodi.
- **Fermi:** 3D (220: non proporlo), oss. 147 e 150, onde (88).

## Cosa aspetta Ale

- Link di video e articoli: `SITI-DA-GUARDARE.md`.
- **Da giocare, per prima: la 1.5.19 da timoniere** (Fiocco, 10 e 14 nodi, virate con E e senza: la punizione è troppo dura?). Poi la 1.5.15 da prodiere.
- **Poi:** tappa di prova e stagione (`?prova`, Deriva); 24 barche (sembrano naturali? va liscia? anche Lucio); la protesta (allenamento, P e G); il pannello stretto in regata (198); virate in raffica e filetti del Fiocco; rivali misti, cancello, suoni in cuffia, regata leggera.
- **Velista:** C1-C6, I1-I4 (`DOMANDE-AL-VELISTA.md`). **Lucio:** oss. 135 e lezione 11.
- **Regate nuove:** Claude rilegge giuria e rivali. **Disco esterno:** `bash tests/copia_su_disco.sh` (ultima il 26 dic).

**Mappe per Ale** (a ogni fine blocco): gioco https://claude.ai/artifact/FUqqri6oT1ZyJmGSst3HS4, avvenimenti https://claude.ai/artifact/RTKf8BDNZQ67tK1Zpp2jb3

## A inizio sessione

1. Leggere questa pagina e `DA-FARE.md`; `git status --short` (i file non tracciati dell'ambiente si lasciano fuori). **E `gh run list --workflow collaudi.yml -L 3`: un giro rosso si legge per intero prima di cominciare; lo stesso con `misura.yml`, un giro finito non resta «da leggere»**.
2. **Chiedere ad Ale se i crediti sono tornati:** da quello dipende se si parte da una voce grossa o da lavori leggeri.
3. Se ci sono regate nuove: `tests/freno.py 64 55 .venv-collaudi/bin/python tests/rivedi_regate.py` (giuria e rivali in `STATISTICHE-REGATE.md`) e ricordargli il disco esterno.
4. «Via già dato» = si esegue quando i crediti ci sono; senza il via si scrive solo la proposta.

## Come si lavora qui

- Regole in `CLAUDE.md` e `METODO.md`; solo testi: controlli veloci. Le scelte tecniche le fa Claude e le dichiara. Si fa il giro di tutta `DA-FARE.md`, poi si guarda cosa resta. I «via» grossi tutti insieme quando tornano i crediti.
- **Collaudo:** `python3 tests/freno.py 64 55 .venv-collaudi/bin/python tests/collaudo_nome.py` (Firefox: `BROWSER=firefox` davanti), al più due insieme. Rotture finte: `tests/controprove.py --solo NOME`, mai senza `--solo`.
- Con `#collaudo` le regate restano corte (serve `--lungo`); apertura e corsa in un solo `evaluate`, pagina nuova per regata. Se cambia la guida dei rivali, il riferimento al bit (`RIF`) passa alla versione nuova.
- **GitHub:** `gh workflow run collaudi.yml -f patch=… -f solo=nome,nome` (niente spazi); lettura: `bash tests/leggi_giro.sh ID NOME [--dettaglio]`. Online: https://calle76.github.io/scuola-di-vela/

## Dove sta cosa

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 217), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F289), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
