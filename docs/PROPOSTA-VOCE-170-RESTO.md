# Proposta: il resto della voce 170, controprove dei collaudi fuori dai gruppi a-d (9 dic 2026, fermata 1)

Solo `tests/`, gioco invariato. Segue `PROPOSTA-VOCE-170.md` (gruppi a-d fatti: 29 collaudi su 29 vedono il mutante; metodo e strumenti: `tests/controprove.py`, `.github/workflows/controprove.yml`).

## Il conteggio (9 dic 2026, fatto con uno script, numeri così come escono)

- I collaudi sono **126** (`tests/collaudo_*.py`). **75** compaiono nella tabella di `controprove.py`; **51 no**.
- Dei 51, **20** hanno un mutante citato in un altro documento (le voci 169, 74, 162, `CHANGELOG.md`: `casi`, `coach_regata`, `competizione`, `etichette`, `fantasma`, `finale_amico`, `invarianti`, `nazionale_amico`, `non_partite`, `percorso_lungo`, `regate`, `registratore_barche`, `regola18`, `regole_15_16`, `scheda_rivali`, `sei_barche`, `stagione_amico`, `storico_rivali`, `triangolo`, `versione`). Il controllo è lasco (la parola «mutante» sulla stessa riga del nome): è un massimo, non una garanzia; alcune di quelle righe dicono «non preso».
- **31 senza nessuna prova trovata:** `aggressiva aiuto_scarso avversari1b avversari_deriva boma2 boma_poppa cambia_vento carattere contatori finale_subito frecce_moviola guardiano_avversari impronta marcatura momenti moto_mare moviola_vento raddrizzata raffiche_al_via registratore registrazione registrazioni_ricche ritiro_provvisorio rotta_assoluta rotta_leggibile salti2 scotta_automatica storico_frase timone2 torneo_versione virate2`.

## Proposta

Gli stessi passi dei gruppi a-d (un mutante scritto dai criteri in testa al collaudo, non dal codice del collaudo; una neutra; giro `controprove.yml`, un lavoro per collaudo e browser, al massimo 18 insieme), per i 31, in **quattro gruppi**:

| Gruppo | Collaudi | Perché insieme |
| --- | --- | --- |
| e — barca e livello 2 (13) | `boma2 boma_poppa timone2 salti2 virate2 scotta_automatica raddrizzata moto_mare raffiche_al_via cambia_vento moviola_vento frecce_moviola aiuto_scarso` | guidano la barca col pilota, soglie sulla fisica del livello 2 e dei salti |
| f — rivali (5) | `aggressiva avversari1b avversari_deriva carattere guardiano_avversari` | soglie sulla guida dei rivali (attenzione: `avversari_deriva` e `avversari1b` hanno rossi noti) |
| g — registrazione e momenti (11) | `registratore registrazione registrazioni_ricche momenti marcatura storico_frase torneo_versione finale_subito ritiro_provvisorio rotta_assoluta rotta_leggibile` | leggono i file e le schermate di fine regata |
| h — strumenti (2) | `contatori impronta` | `contatori` è rosso già prima (C1, 2 rivali su 8 con contatori diversi dal file): prima la causa; `impronta` non ha un criterio da rovesciare, si prova che cada se si cambia un valore del motore |

## Criteri (scritti prima, attese nostre)

- **M1:** almeno il **90%** dei collaudi di un gruppo vede il suo mutante, in tutti e due i browser (come nei gruppi a-d).
- **M2:** neutre verdi 100%.
- **M3:** un mutante «non preso» non si ritira: si riporta come difetto del collaudo (o del mutante, se incompleto: lezione di `lezione_salti`) e, se serve, se ne scrive un secondo **dichiarato** dopo aver visto il giro.
- **M4:** ogni collaudo con uscita 0 anche in caso di «FALLITO» si corregge (c'è già `tests/controllo_uscite.py`, che deve restare verde).
- Ripetizioni: un giro per gruppo, un secondo solo per i non presi; dichiarato che un solo giro è poco per i collaudi con numeri a caso (semi fissi).

## Costi e rischi

- Circa 31 × 2 browser × (mutante + neutra) = 124 lavori brevi, divisi in 4 gruppi sotto i 20 lavori insieme.
- I collaudi lunghi (`avversari_deriva`, `registrazioni_ricche`) possono sforare il tempo del lavoro: si fa una variante `--veloce` solo se esiste già.
- Il lavoro di Claude (scrivere 31 mutanti dai criteri) è la parte lunga; Sonnet basta, con revisione di Opus solo per il gruppo f.

## `collaudo_contatori`: la causa (9 dic 2026, letta, non rimisurata)

Non è una regressione: già alla 1.4.1 (4 dic) il C1 «non passato per gli zig-zag» è dichiarato nel `CHANGELOG.md` e in `PROPOSTA-VOCE-114A.md` (totali uguali, 363 contro 363; 23 rivali su circa 190 con uno zig-zag in più o in meno). Il 9 dic: 8 regate, contatti, partenze anticipate e zig-zag prima del via nei totali 39 (gioco) contro 36 (file); 2 rivali su 8 diversi (zzPre 3 contro 2, zz 5 contro 3). **Causa probabile (da misurare):** il gioco conta i cambi di «cede a X» a ogni passo di 1/60 s, il lettore dal file li conta sulle righe B (una al secondo per barca): due tempi di campionamento diversi danno episodi un po' diversi ai bordi della finestra di 10 s. Non è in nessun giro, quindi nessuno l'ha mai visto rosso. **Proposta (non fatta, la soglia non si cambia senza dirlo):** C1 resta «uguali» per contatti e partenze anticipate; per gli zig-zag il criterio diventa «totale entro ±10% e ogni rivale entro ±2» (**soglia nuova, scelta dopo aver visto 39/36 e 3/2, 5/3**), oppure il gioco conta sullo stesso campionamento del file. Se l'esito è rimandato, il collaudo va nei noti come «accettato» con questa riga. Decide Ale quale delle due.

## Cosa serve da Ale

Il via c'è (Ale, 9-10 dic: «fai la 170 finché puoi»). Niente altro, salvo la risposta di Opus al dubbio sul K1 della marcatura (sezione in fondo).

## Esito parziale (9-10 dic 2026, Sonnet; giri `controprove.yml` 48402602203, 48433016555 e 48433673058)

- **Fatti 4 collaudi su 31:** `ritiro_provvisorio`, `storico_frase`, `rotta_leggibile` (gruppo `v170f`, giro 48433016555) e `marcatura` (`v170e`, giro 48433673058). **Mutanti presi 4 su 4 in Chromium e Firefox; neutre verdi; prova dello strumento verde.** Mutanti, scritti dai criteri in testa ai collaudi: ritiro non registrato alla riapertura (P1); frase dello storico con 3 regate con contatto invece di 2 (R7); fili della rotta ottimale ogni 90 s invece che a minuto pieno (L1/L2); frase della marcatura con la barca sbagliata (K9).
- **Il primo tentativo sulla marcatura (48402602203) non era un collaudo cieco:** la riga lanciava il «banco» senza la «somma», quindi il controllo K1 non poteva cadere. **Fatto vero e rimasto:** il giro esegue solo la parte `altri` di `collaudo_marcatura` (K2, K7, K8, K9); **K1 (chi marca è giusto) sta nel banco di 36 minuti, fuori da ogni giro: non lo vede nessuno.** Il mutante che sceglie il candidato più lontano resta non provato; K1b (solo informazione, nel codice) conterà i tornei con due candidati a distanze diverse quando qualcuno lancerà il banco. Da decidere (Ale): far girare il banco ogni tanto su GitHub, oppure lasciarlo.
- **Gruppo `v170g` (10 dic, giro 48438302822): altri 3, mutanti presi 3 su 3 in Chromium e Firefox, neutre verdi, prova dello strumento verde.** `carattere` (nel gruppo zonale nascono 2 prudenti e 5 normali invece di 3 e 4: A-K2), `momenti` («giro di boa» a rovescio: D5), `aiuto_scarso` (l'aiuto compare anche nel torneo con «regate»: S3). Tempi dei lavori: da 1 a 4 minuti per `carattere` e `momenti`; `aiuto_scarso` 14 minuti in Firefox e circa 40 in Chromium (20 regate col pilota, due volte: mutante e neutra), dentro il limite di 60.
- **Giro 48445844773 (10 dic): altri 2, mutanti presi 2 su 2 in Chromium e Firefox, neutre verdi.** `registrazione` (righe S e B a 5 al secondo invece di 10) e `registrazioni_ricche` (registrazione chiusa 5 s dopo l'arrivo invece di 60: G4). `impronta` e `contatori` (gruppo h) restano fuori: non stanno in nessun giro (`impronta` vuole un riferimento salvato, `contatori` è tra i noti).
- **Giri 48470767475 e 48470772045 (10 dic): altri 2, mutanti presi 2 su 2 in Chromium e Firefox, neutre verdi.** `timone2` (la sola freccia porta la barra a 30° invece di 35°) e `raddrizzata` (la barca si raddrizza dopo 6 s invece di 10: R1).
- **Giri 48471225025 e 48471229176 (10 dic): altri 2, mutanti presi 2 su 2 in Chromium e Firefox, neutre verdi.** `salti2` (vento che gira di 5-8° invece di 12-15°) e `cambia_vento` («Cambia vento» presente anche nel torneo).
- **In tutto 13 su 31; restano 18** (nell'ordine consigliato h, g, e, f). Per ognuno serve leggere i criteri in testa al collaudo e trovare la riga del gioco da rovesciare; per `torneo_versione` e `finale_subito` la riga non è immediata e non è stata scritta a caso.

## Dubbio per Opus (10 dic 2026, chiesto da Ale)

**Il controllo K1 della marcatura (chi deve marcare) non gira in nessun giro.** Sta nel «banco» di `collaudo_marcatura.py` (36 minuti i tornei corti, di più i lunghi); i giri eseguono solo la parte `altri` (K2, K7, K8, K9). Quindi se la scelta del marcatore si rompesse, nessun giro lo direbbe, e la controprova sulla scelta non è misurabile oggi. Aggiunto K1b (solo informazione): conta i tornei con almeno 2 candidati a distanze diverse; il giro `collaudo_marcatura` del 10 dic non ne ha stampato il numero che io abbia letto, quindi **non so quanti tornei mettano alla prova la regola «meno punti di differenza»**.
Domande per Opus: (1) conviene far girare il banco ogni tanto su GitHub (costa tempo, non crediti), o ridurlo a pochi tornei scelti con 2+ candidati e metterlo in un giro? (2) un solo mutante sulla scelta (più lontano invece che più vicino) basta, o serve anche uno sul caso «nessun candidato»?

## Per la prossima sessione (stato al 10 dic 2026, sera)

**Fatti 13 su 31, mutanti presi 13 su 13 in Chromium e Firefox** (righe in `tests/controprove.py`: gruppi `v170e-`, `v170f-`, `v170g-`). **Restano 18:**

- **e (8):** `boma2` (BOMA2.angle, il boma spinto resta a 80°), `boma_poppa`, `virate2` (virata «oltre» la bolina `ai.up` di più di 15°), `scotta_automatica`, `moto_mare` (solo disegno: la riga è in `disegno.js`), `raffiche_al_via`, `moviola_vento`, `frecce_moviola` (disegno e moviola).
- **f (4):** `aggressiva`, `avversari1b`, `avversari_deriva` (rossi noti), `guardiano_avversari`.
- **g (4):** `registratore`, `torneo_versione`, `finale_subito`, `rotta_assoluta` (per le prime due la riga da rovesciare non è immediata: non scritta a caso).
- **h (2):** `contatori` (tra i noti) e `impronta` (vuole un riferimento salvato, non sta in nessun giro): probabilmente restano fuori, da dire ad Ale.

**Come si fa (metodo di questi giri):** leggere i criteri in testa al collaudo; trovare con `grep -c` una riga del gioco che compaia una sola volta e rovesciarla; aggiungere in `tests/controprove.py` la riga `-mut` e la `-neu` (neutre: `NEUTRA_JS` per `js/regate.js`, `NEUTRA_MOTORE` per `js/motore.js`); push; `gh workflow run controprove.yml -f gruppo=<prefisso>`; leggere l'esito con `gh run view ID --json jobs`. Due giri insieme vanno bene (gruppi con prefissi diversi). `aiuto_scarso` dura circa 40 minuti: non è bloccato.

**Da ricordare:** una controprova che non prende il mutante si riporta, non si toglie. Il K1 della marcatura non gira in nessun giro (dubbio per Opus sopra).

## Esito finale (11 dic 2026, Opus; giri 48717852205, 48717856242 e 48719597131)

- **14 collaudi in più, in tutto 27 su 31.** Primo giro: 12 mutanti presi su 14, in Chromium e Firefox. Neutre tutte verdi, salvo `avversari1b` in Firefox (rosso noto, scenario 5).
- **Non preso 1, `moviola_vento` (V3): collaudo cieco.** Confrontava i pixel con e senza le raffiche, ma cambiano anche le frecce e l'acqua animata. Aggiunto V3b (il mare legge davvero le raffiche dell'istante rivisto, con le frecce ferme): mutante preso in tutti e due i browser.
- **Non preso 2, `aggressiva`:** togliere la distanza a cui smette di puntare (15 m) non cambia l'esito. Secondo mutante, dichiarato dopo (non si scansa neppure): preso in Firefox, **non in Chromium**. M1 per il gruppo f: 2 su 3, **sotto il 90%**. Pesa poco: dalla 1.4.15 l'aggressiva non punta nessuno nel torneo.
- **4 senza controprova, per come sono fatti:** `virate2` (è sempre rosso e i suoi noti accettano qualunque numero: **un peggioramento non lo vedrebbe nessuno**), `guardiano_avversari` (solo informativo, esce sempre con 0), `contatori` (sempre rosso, tra i noti), `impronta` (vuole un riferimento salvato).

## Risposta al dubbio per Opus (14 dic 2026, notte)

**Né banco su GitHub né tornei scelti: K1 a tavolino.** La scelta del marcatore (`marcaScelta`) dipende solo dalla classifica prima dell'ultima regata, non da come si va in acqua. Quindi si prova senza far correre le barche: 1500 classifiche inventate (semi fissi; 4 e 6 barche, arrivi a pari tempo, non arrivati, penalità), la scelta del gioco contro `marcatore()` riscritto nel collaudo. Gira in pochi secondi ed entra nella parte `altri`, cioè nel giro. Soglie scritte prima: 0 scelte diverse; almeno 300 tornei con 2 o più candidati a distanze diverse, 100 con uno solo, 100 senza.
- **Esito sul PC, col freno:** 0 diverse su 1500, in Chromium e Firefox; candidati a distanze diverse 570, uno solo 524, nessuno 317 (la regola «meno punti di differenza» ora è messa alla prova 570 volte).
- **Controprove (domanda 2: servono tutti e due i mutanti, e sono presi):** «il candidato più lontano» → 570 scelte diverse; «senza candidati marca la barca 1» → 317. Sono esattamente i tornei di quei due tipi: il metro vede ogni caso che deve vedere.
- Il banco di 36 minuti resta per K3-K6 (cosa fa il marcatore in acqua), da lanciare solo quando si cambia la guida del marcatore.
