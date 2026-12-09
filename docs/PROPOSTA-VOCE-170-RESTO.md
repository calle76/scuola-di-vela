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

Il via, dopo i fix già in corso. Ordine consigliato: h (con la causa di `contatori`), poi g, e, f.

## Esito parziale (9 dic 2026, sera, Sonnet; giro `controprove.yml` 48402602203, gruppo `v170e`)

- **`marcatura`: mutante NON preso, in tutti e due i browser** (neutra verde). Mutante: `marcaScelta` sceglie fra i candidati quello con **più** punti di differenza invece che con meno. Il collaudo (K1) non lo vede. **Causa probabile, non misurata:** i due scelgono lo stesso rivale quando c'è un solo candidato che decide la classifica; la differenza compare solo con due o più candidati, che nei 20+20 tornei del collaudo possono mancare. Da fare: contare nel collaudo quanti tornei hanno almeno 2 candidati (se zero, il K1 non misura la regola «meno punti di differenza»), poi un secondo mutante o tornei costruiti. **Non si ritira**: riga lasciata in `controprove.py` come difetto del collaudo da correggere.
- Gli altri 30 collaudi del resto non sono stati toccati (crediti finiti la sera del 9 dic); ordine consigliato: h, g, e, f.
