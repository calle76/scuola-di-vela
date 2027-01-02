# A che punto siamo

**Da leggere per primo, in ogni sessione.** **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`; prima di oggi: `archivio/STATO-lungo-31dic.md`). **Sotto 5 KB.** Da fare: `DA-FARE.md`.

*Aggiornato: 2 gennaio 2027 (versione **1.5.18**, tag `v1.5.18`; prova: `?prova`).*

## Dove siamo

- **Ultima versione, 1.5.18:** una guida sola per i rivali, «guardano tutte», in allenamento, tornei e carriera (`PROPOSTA-VOCE-214.md`, in fondo). **Subito dopo:** perché più rivali partono tardi e a 24 qualcuno non arriva. **1.5.17:** i rivali del Fiocco con poco vento riescono a virare (232). **1.5.16** (solo `?prova`, navigazione libera col Fiocco): base della randa a mano, tesa di bolina e lasca in poppa (`PROPOSTA-VOCE-202.md` §14). **1.5.15:** da prodiere niente sosta al centro e «VIRO!» (`PROPOSTA-VOCE-233.md` §13). Da timoniere vale la 1.5.14 (§11); in regata E è ancora quello vecchio.
- **Prossimi, aspettano il via:** la 211, boe: si rifà a 24 barche con zero contatti in più (§7); il prototipo della terza barca (`PROPOSTA-TERZA-BARCA.md`).
- **Terza barca (129), ultimo lavoro:** fonti F277-F289 e due modelli delle velocità, nessuno passa tutto (`sperimentale/voce-129/SECONDO-MODELLO.md`).
- **Il gioco:** Scuola chiusa; Deriva completa (`IL-GIOCO.md`); Fiocco solo nella prova, manca F3 (lezioni, carriera).
- **Carriera** (`TRAMA.md`): nella prova fino alla 1.5.5. Per il Fiocco: il CV del compagno (deciso) e il compagno che cresce (idea, da decidere), `TRAMA.md` §6.
- **Difetti noti del Fiocco:** virata in fretta costa meno di quella accompagnata; qualche scuffia sottovento virando in raffica a 19-22 nodi.
- **Fermi:** 3D (220: non proporlo), oss. 147 e 150, onde (88).

- **PRIMA COSA nella sessione nuova:** 4 registrazioni da leggere (01/01 22:26 e 22:53, 02/01 08:52 e 10:39, versioni prima della 1.5.18) e le risposte alle domande, che Ale porta in chat.

## Cosa aspetta Ale

- Link di video e articoli: `SITI-DA-GUARDARE.md`.
- **Da giocare, per prima: la 1.5.15 da prodiere**, a 10 e 14 nodi. Poi da timoniere: la base a mano (B di bolina, N in poppa) e, con 14 nodi, virate con E e senza, col bravo e con lo scarso.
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

- `IL-GIOCO.md`, `PROGETTO.md`, `METODO.md`, `DECISIONI.md`, `OSSERVAZIONI-GIOCANDO.md` (ultima: 216), `COLLAUDI.md`, `FONTI-PUBBLICHE.md` (ultima: F289), `LIBRERIA.md` (libri e articoli citati che non abbiamo: si aggiorna a ogni ricerca), `CONTENUTI-DA-VERIFICARE.md`.
- Proposte: in `docs/` solo quelle di voci aperte; le altre in `archivio/`, elenco in `archivio/INDICE-PROPOSTE.md`.
- **Registrazioni delle regate** (`regata-….txt`): `registrazioni/`, fuori da git. Le 8 intere di `tests/rigioca_regata.py`: 04/11 21:12; 06/11 15:50, 17:59, 18:33; 07/11 16:42, 16:55, 17:07, 17:25.
