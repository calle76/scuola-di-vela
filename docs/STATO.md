# A che punto siamo

**Da leggere per primo, in ogni sessione e in ogni chat.** Una pagina. **A fine lavoro si SOSTITUISCE «Dove siamo», non si aggiunge sopra** (la storia sta in `CHANGELOG.md` e in `archivio/`). Le cose da fare sono in `DA-FARE.md`.

*Aggiornato: 14 dicembre 2026, notte (gioco alla **1.4.38**, tag `v1.4.38`). La pagina di prima del riordino, intera: `archivio/STATO-28nov.md`.*

## Dove siamo

- **1.4.34-1.4.36 (13 dic):** cancello nelle regate lunghe (176 B); suoni stereo e nuovi (181); correzioni dopo il giro completo.
- **1.4.37 (13 dic):** la layline si vede anche nella seconda bolina delle regate col cancello (regata di Ale delle 8.15). **1.4.38 (voce 184, Ale «entra così»):** i rivali scelgono il lato forte anche nella seconda bolina; contatti +5,8% nella conferma (soglia +5%), accettato.
- **Onde (88), passo F, 13 dic:** velocità dell'acqua nell'onda, onde da più direzioni, 18 piloti a S, con 1, 5 e 50 km d'acqua libera: **le S non rendono in nessun caso** (da −1,5% a +0,1%, soglia +1%). F-a non rompe niente del passo E; F-b sì (O2). Il banco calcolava a 0,05 s e inventava una spinta all'indietro sulla barca ferma: col passo del gioco F0 passa 8 su 8. `PROPOSTA-ONDE-PASSO-F.md`, Esito.
- **Notte del 14 dic (gioco non toccato):** revisione indipendente di porte e albo (`sperimentale/carriera-185/PROPOSTA-SINGOLE.md`, in fondo): la forma regge, 3 punti medi (fortuna che porta fino al Gennaker, avviso della promessa incerta che manca, K8 peggiorato e non detto). Proposta per portare la carriera nel gioco: `PROPOSTA-CARRIERA-NEL-GIOCO.md` (fermata 1). Giro automatico del 13 dic rosso e mai letto: riferimenti al bit spostati alla 1.4.38, `virate2` con un tetto al noto, K1 della marcatura a tavolino nel giro (giri mirati verdi); resta `suoni_stereo` rosso in Chromium: **è la misura che oscilla, non il gioco** (S2 sullo stesso codice +1,06, +1,61, −1,69, +1,23 dB e una volta dentro ±1; in `suoni.js` dalla 1.4.35 solo contatori mai letti tolti; giri 49173011280, 49173015028, 49173018380, e 49171347222 col gioco della 1.4.35). Da decidere con Ale: più ripetizioni nella misura di S2 (la soglia resta).
- **Il gioco:** Scuola chiusa come contenuti; Deriva con lezioni 21-25, torneo di 4 regate lunghe con lo scarto, giornate di vento, regata leggera, cancello, bacheca, con un amico, nazionale, finale, stagione, sponsor, regole 15-16 e 18, Coach. Com'è fatto: `IL-GIOCO.md`.
- **Fermi o lasciati così (Ale):** oss. 147 e 150; onde (88) ferme fino al Gennaker, lezione delle S (87) tolta; 168 non entrata.

## Cosa aspetta Ale

- **Da decidere (185, notte del 14 dic):** (1) la fortuna va una barca sopra la stagione o sopra la più alta mai corsa (oggi la seconda: 32% delle fortune sul Gennaker mentre sei in Deriva)? (2) Le tre domande di `PROPOSTA-CARRIERA-NEL-GIOCO.md` §5: cosa vuol dire «Deriva superata» senza il Fiocco; singola in Deriva sì o no; D1 per primo. Da sapere: con la sola Deriva la carriera nel gioco è più ordinata ma non ancora «aperta», le scelte della carta arrivano col Fiocco.
- **Carriera aperta (185):** decisa con Ale il 13 dicembre e riscritta in **`CARRIERA.md`** (la pagina del 28 nov è in archivio). Contiene: carriera diversa a ogni partita e senza fine; anno corto (una stagione da 4 tappe di 2 regate, finale da 3, regate singole); barca come casa; fortuna e sfortuna; affidabilità; prodiere giocabile (F206); sponsor solo sul Gennaker; flotte miste; Coach portato da chi ti prende; curriculum a cinque valori. Simulazioni in `sperimentale/carriera-185/` (`corto.js`: 7 su 10; K2 chiuso da Ale, K7 fuori di poco, K8 falso per costruzione). **Prototipo di carta pronto da giocare:** `sperimentale/carriera-185/carta.html` (doppio clic; Ale da medio, numeri nascosti; P1-P5 passano, `PROPOSTA-CARTA.md`). Dopo quattro partite di Ale le dinamiche restano così (Ale, 13 dic sera, «collaudi permettendo»): calendario della stagione, finale in vista, porte, albo, fortuna di una regata (`PROPOSTA-SINGOLE.md`). Prossimo: revisione indipendente di porte e albo, poi il conto del codice e la proposta per portare la carriera nel gioco (`CARRIERA.md` §10 punto 1). Dubbi e buchi: `PROPOSTA-CARRIERA-APERTA.md` §23.
- **Da provare giocando:** il cancello (girarlo orzando con la scotta lascata: il pilota delle misure scuffia spesso lì); i suoni nuovi in cuffia, con «prua in alto» e «nord in alto»; la regata leggera; il rivale che non si ferma dopo la boa.
- **Da decidere (181):** con la scotta automatica il fruscio della scotta suona anche senza toccare i tasti (la scotta si muove davvero). Va bene così?
- **180, controlli facoltativi sulla giuria:** contatti veri nella zona 0,5-2 m della 138 e colpe cambiate dalla 140 con la giuria a posteriori. Li facciamo?
- **Velista:** domande C1-C3 in `DOMANDE-AL-VELISTA.md`. **Dubbio per Opus:** K1 della marcatura (`PROPOSTA-VOCE-170-RESTO.md`).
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
