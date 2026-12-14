# Voce 105: chi ha la precedenza scansa all'ultimo e prende la 16

*Proposta (fermata 1), 29 novembre 2026, Opus. Solo nelle regate di Deriva, dopo lo sparo (la Scuola resta con le regole 10-13 e non cambia). Nessun codice nel motore finché Ale non dà il via.*

## Cosa succede (dal banco, voce 102)

- **Col giocatore (G2, tappa 2):** tu sei mure a sinistra e vai dritto, cioè non cedi. Il rivale mure a dritta, a circa una lunghezza e mezza (6,3 m), scansa e prende la colpa per la regola 16. Succede in 113 contatti su 124 nella guardia e in 123 su 140 nella conferma. La colpa per la regola 10 va a te solo 11 e 17 volte. **Chi non rispetta la precedenza ci guadagna.**
- **Fra rivali (F1, tappa 1):** metà dei contatti dell'incrocio (12 su 24 nella guardia, 22 su 37 nella conferma) sono una 16 alla mure a dritta. In tutti la mure a sinistra stava già cedendo.
- **Una scena rifatta a mano** (seme 10006, sul PC, uguale al giro GitHub):
  - A 3,2 s la Verde mure a dritta è a 5,9 m da te e tu vai dritto.
  - Tra 3,3 e 4,4 s poggia da 49° a 83° dal vento per passarti dietro.
  - A 3,7 s la sua guida si dà la 16 da sola e passa a «cedo».
  - Il semaforo passa da rosso a verde: per il gioco adesso la precedenza è tua.
  - A 4,43 s c'è il contatto e la colpa va alla Verde per la regola 16.

**Le cause sono due:**

1. **Nella guida** (`cedeAvv1b`, `js/regate.js`): a meno di `ULTIMO` lunghezze (1,5) chi ha la precedenza si scosta sempre, anche quando l'altra sta già cedendo e passerebbe. È il caso fra rivali.
2. **Nella giuria** (`chiCede1516`): chi ha la precedenza e gira la prua verso l'altra prende la 16 anche quando gira perché l'altra non si stava tenendo lontana. È il caso col giocatore.

## Cosa dice il regolamento (F15, regole 14, 16.1 e 43.1, parafrasate)

- **14:** ogni barca evita il contatto, se è ragionevolmente possibile. Chi ha la precedenza però non deve muoversi finché non è chiaro che l'altra non si sta tenendo lontana.
- **16.1:** chi ha la precedenza e cambia rotta deve lasciare all'altra lo spazio per tenersi lontana.
- **43.1(a):** se una barca, infrangendo una regola, costringe un'altra a infrangerne una, l'altra è esonerata. Chi scansa perché l'altra non cede non viola la 16: la colpa resta a chi doveva cedere (regola 10).
- **43.1(c):** chi ha la precedenza è esonerato dalla 14 se il contatto non fa danni. Il gioco lo dice già nella lezione 18.

Il gioco oggi fa tutto il contrario: chi ha la precedenza scansa anche quando non serve (contro la 14), e quando serve prende la colpa (contro la 43.1(a)).

## Modello più semplice (due correzioni, ciascuna con un interruttore per le misure)

Ci serve una sola misura nuova: **«l'altra non si tiene lontana»**.
- Si calcola tenendo dritte le due barche, ciascuna con la prua che ha adesso. Per un rivale che sta cedendo si usa invece la rotta su cui cede (`ndCede`), come fa già `passaggioScafi`.
- È vera se entro `T_CEDE` (15 s) gli scafi passano a meno di `MARGINE_14`.
- Il calcolo è quello di `passaggioScafi`, fatto per una coppia sola.

**(A) Guida (interruttore `V105A`).** A meno di `ULTIMO` lunghezze chi ha la precedenza si scosta solo se l'altra non si tiene lontana. Altrimenti tiene la rotta, come fa oltre `ULTIMO`. Il resto di `cedeAvv1b` non cambia: scarti, regola della voce 98, `SCARTO_MAX`.

**(B) Giuria (interruttore `V105B`), regola 43.1(a).**
- Per ogni coppia entro `PREC_VICINE` (40 m), `aggiornaPrecedenze` si ricorda ogni `PREC_PASSO` (0,25 s), per gli ultimi `T15` s, se l'altra si teneva lontana da chi ha la precedenza.
- In `chiCede1516` la 16 non vale, e resta la precedenza di base (10-13), se in quella memoria c'è un istante in cui l'altra non si teneva lontana preso quando chi ha la precedenza aveva ancora la prua entro `G16`/2 (5°) da quella di `T15` s prima, cioè era ancora sulla sua rotta.
- Il semaforo e il testo di fine regata usano la stessa funzione, quindi seguono da soli: nel seme 10006 il semaforo resterebbe rosso.
- La guida dei rivali chiede `chiCede1516(b, o, true)` e quindi smette di darsi da sola la 16 quando scansa per la 14.

Le regole 15 e 18 non cambiano. Nemmeno la semplificazione del 23 ottobre cambia: dentro la finestra della 15 la colpa resta di chi ha la precedenza. La 43.1(a) è una regola in più, che vale solo per la 16.

## Costanti nuove (ipotesi nostre)

- **`MARGINE_14`:** distanza fra gli scafi sotto la quale «l'altra non si tiene lontana». Scelta fra 0,5 e 1 m sul gruppo di guardia e confermata sull'altro gruppo (regola dei semi).
- **«Ancora sulla sua rotta» entro `G16`/2:** non è una costante nuova, è una scelta nostra e la dichiaro.

Nessuna fonte numerica per tutte e due: le scelgo io (memoria «scelte tecniche»).

## Criteri (soglie scritte adesso, prima di misurare)

Misura sul banco, con semi mai usati. Per ogni gruppo si corre la stessa scena due volte, con gli interruttori spenti e accesi, e si confrontano le coppie:
- guardia: tappa 1 semi 2001-3000, tappa 2 semi 12401-13600;
- conferma: tappa 1 semi 3001-4000, tappa 2 semi 13601-14800.

| | criterio | soglia |
| --- | --- | --- |
| K1 | G2 (tu non cedi): contatti con la colpa a te per la regola 10 | almeno 9 su 10 (oggi 1 su 10) |
| K2 | F1 fra rivali: contatti con la 16 alla mure a dritta | almeno 3 su 4 in meno che a interruttori spenti |
| K3 | F1: contatti in tutto | non più che a interruttori spenti |
| K4 | G1 (tu mure a dritta tieni la rotta): contatti | al massimo 2 per gruppo (oggi 0) |
| K5 | F2, F3, F4, G3: contatti; F5 alla boa: casi noti (1)-(4) e girate entro 60 s | non più del 20% peggio che a spenti |
| K6 | semaforo (c2s): contatti col semaforo rosso fisso nei 2 s prima e colpa al rivale | 0 |
| K7 | c4 (un passo avanti) e c2: falliti | al massimo 1% dei casi; c2 nessuno |
| K8 | regate di Deriva intere (giro «Misura» della voce 98, 450 regate per gruppo): coppie a contatto dopo il via, rivali non arrivati, penalità | non più del 20% peggio che a spenti |

Un controllo con 0 casi non conta come passato. Se K1 passa e K2 no, (B) si può tenere da sola e (A) torna in proposta.

**Non-regressione:**
- `polare.js`, `raffiche_e_virate.js`, `impronta1b.js`: identici, perché la Scuola non è toccata.
- Collaudi legati: `collaudo_semaforo`, `collaudo_regole_15_16`, `collaudo_regola17`, `collaudo_regola18`, `collaudo_regola21`, `collaudo_giri`, `collaudo_avversari_deriva`.
- A fine blocco il giro completo su GitHub.
- Versione 1.3.84.

## Rischi

1. **Rivali più duri:** con (A) la mure a dritta tiene la rotta più spesso. Se la previsione sbaglia (l'altra gira tardi), i contatti possono aumentare. Lo dicono K3 e K8.
2. **Giocatore che impara il trucco al contrario:** con (B) chi ha la precedenza che orza «per finta» verso di te è esonerato solo se tu non ti stavi tenendo lontano. Se cedevi, la 16 resta sua. Lo controlla c2.
3. **Collaudi delle regole 15 e 16:** qualche caso scritto con la colpa alla 16 può cambiare. Se succede lo riporto caso per caso, non cambio l'atteso senza dirlo.
4. **Lezioni:** la 18 e la 24 restano giuste perché non dicono il contrario. Si può aggiungere una riga sulla 43.1(a) nella 24, ma solo se Ale lo vuole (non serve al criterio).
5. **Coach:** i contatti «G2» oggi danno al giocatore un messaggio sbagliato («la Verde aveva la precedenza ma ha cambiato rotta»). Dopo la correzione il tipo «incrocio, regola 10» resta l'unico verificato. Il tipo 16 si riguarda col banco.

## Fonti

- F15, regole 14, 16.1, 43.1(a) e (c): rilette oggi sulla copia locale.
- Banco delle precedenze: `PROPOSTA-BANCO-PRECEDENZE.md`, «Esito» delle tappe 1 e 2.

## Cosa serve da Ale

Il via, oppure il no. Non c'è niente di gusto da scegliere. L'unica cosa nuova per il gioco è che **la giuria applica la 43.1(a)**: chi scansa perché tu non cedi non prende più la colpa. È il regolamento, ma cambia un esito che oggi i giocatori vedono.

## Esito (29 novembre 2026, Opus): la (B) entra nella 1.3.84, la (A) no

Misure e giri in `sperimentale/voce-105/LEGGIMI.md`. Margine scelto sulla guardia: 1 m (con 0,5 m più contatti). Due cambi dichiarati prima delle misure buone: la (A) solo lontano da boa e linea (alla boa i contatti salivano da 53 a 75); la 43.1(a) giudicata sul primo campione della finestra (con l'ultimo entro G16/2 si prendeva un istante già dentro l'orzata, `collaudo_regole_15_16` 16b).

| | guardia (A)+(B) | conferma (A)+(B) | conferma sola (B) |
| --- | --- | --- | --- |
| K1 tu non cedi: colpa a te per la 10 | 130 su 130 | 124 su 124 | 124 su 124 |
| K2 F1, 16 fra rivali | 12 → 3 | **15 → 9** | (15 → 9) |
| K3 F1 contatti | 27 → 26 | **37 → 38** | **37 → 38** |
| K4 G1 contatti | 1 | 0 | 0 |
| K5 F5 alla boa | 53 → 57 | 57 → 58 | 57 → 60 |
| K6 rosso con colpa al rivale | 0 su 55 | 0 su 55 | 0 su 55 |
| K7 c2 / c4 falliti | 0 / 1 su 195 | 0 / **2 su 185** | 0 / **2 su 184** |
| K8 regate intere: contatti | +2,0% | +4,8% | +3,1% e −2,1% |

K2 non passa nella conferma: come scritto qui sopra, (B) da sola e (A) torna in proposta. Con la sola (B) restano fuori K3 di un contatto, c4 (2 su 184 contro 1 su 183 del gioco di prima) e `collaudo_giri` K1 (4 su 30, soglia 3, tutti giri veri): Ale li ha accettati («si», 29 nov). Gli altri collaudi legati: verdi.

## Riproposta della (A) (14 dicembre 2026, fermata 1; nessun codice nel gioco)

**Da dove si riparte.** Nella conferma del 29 nov i 9 contatti con la 16 rimasti erano tutti scene in cui chi ha la precedenza scansa (giusto: l'altra cede tardi) ma **dalla parte sbagliata**, verso la rotta dell'altra (seme 3271). Riletto oggi `cedeAvv1b` (`js/regate.js`, righe 745-800 circa): per chi ha la precedenza
- il verso preferito è «via da dove l'altra è adesso» (`relB`, il rilevamento), non «via da dove sta andando»;
- lo scarto si giudica con `passaggio()`: distanza fra i **centri**, come se la rotta nuova fosse già presa. È lo stesso difetto che la 1.3.71 ha tolto a chi cede (caso 81: «a 2 s dall'incontro orzare e poggiare sembravano uguali»), ma solo per chi cede.

**Modello più semplice (A2).** Chi ha la precedenza e scansa all'ultimo, dopo lo sparo e lontano da boa e linea (`lontano98`, come la (A) di prima), giudica gli scarti con `passaggioScafi()` (accostata vera, distanza fra gli scafi), come chi cede con le mure diverse, e prova i due versi in ordine di distanza fra gli scafi invece che dal rilevamento. Più la (A) di prima: all'ultimo tiene la rotta se l'altra si tiene lontana (`MARGINE_14` 1 m, già nel gioco). Interruttore `V105A2`, spento = 1.4.41 al bit. **Nessuna costante nuova.**

**Criteri:** gli stessi K1-K8 della proposta (sopra), soglie invariate, sul banco con semi mai usati: guardia tappa 1 semi 4001-5000 e tappa 2 14801-16000, conferma tappa 1 5001-6000 e tappa 2 16001-17200; K8 sulle regate intere del giro «Misura» (450 regate per gruppo, semi 6001-6150 e 6151-6300). In più:
- **K9 zig-zag** (famiglia F2, misura della 114): non più del 20% peggio che a spenti (lo scarto nuovo non deve riaprire la 104);
- **K10** confronti al bit dei collaudi: cambiano solo quelli che passano da `cedeAvv1b` dopo lo sparo; si riportano uno per uno.

**Rischi.** (1) `passaggioScafi` costa di più: ogni passo di chi ha la precedenza vicino a un'altra barca fa fino a 6 prove con l'accostata (oggi 6 senza): da guardare sui PC di Ale e Lucio. (2) La 114 (macchina a stati) dovrebbe togliere questi difetti alla radice: se la 114 riparte, la A2 si butta. È piccola apposta. (3) Con le mure uguali la 1.3.71 aveva visto le coppie salire (28 → 47) usando `passaggioScafi`: la A2 la usa solo per chi ha la precedenza, ma K8 lo controlla.

**Cosa serve da Ale:** il via, oppure «aspetta la 114». Opus, circa 6 giri mirati su GitHub.
