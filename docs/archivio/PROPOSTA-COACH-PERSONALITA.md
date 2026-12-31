# Proposta: il Coach ha un carattere, e lo porta lo sponsor (voce 141)

*Fermata 1, 1° dicembre 2026 (Opus), riscritta lo stesso giorno. Nata dalla regata di Ale delle 8:53: «ho vinto, ok qualche errore, ma il Coach è arrabbiato». Idea di Ale: «tre personalità di coach: uno permissivo, uno più contento dei successi, uno più scontento degli errori»; poi: «più legato allo sponsor, alla storia; se individui altre personalità mettile; la mia proposta è sempre da rivalutare: conosci il codice e sai dove ci si può spingere». Collegata alle voci 69 (espressioni), 103 (carriera: profili degli sponsor, curriculum), 74 e 101 (storia dei rivali). Nessun codice finché non c'è il via.*

**Superata il 27 dicembre 2026:** il Coach è uno solo, il Maestro (`CARRIERA.md` §6, `IDEE-CARRIERA-COACH.md`).

## 1. Com'è oggi

- **Il Coach** (`js/rotta.js`): a fine regata, nella moviola, al massimo 3 frasi con i numeri misurati e un volto; in regata (Deriva) circa 15 commenti, ognuno col suo volto (`crDi`). Volto di fine regata: **arrabbiato** con una penalità, una partenza anticipata o una scuffia, anche se hai vinto; **contento** col primo posto, il record o una regata quasi perfetta, se non c'è niente da arrabbiato; **serio** negli altri casi. Tre immagini di Ale (`img/coach-*.jpg`).
- **Gli sponsor** (`js/regate.js`, 1.3.9): 8 nomi inventati, 2 per gradino (1-2 zonale, 3-4 nazionale), contratti da 1 o 2 stagioni con 1-2 obiettivi (posto finale, podio di tappa, nessuna tappa lasciata, davanti al rivale dello sponsor concorrente). Una «storia» dei contratti è già salvata (`progress.sponsor.storia`).
- **Il disegno della carriera** (`archivio/CARRIERA-28nov.md` §4, deciso, da fare nella tappa b della voce 103): ogni sponsor avrà un **profilo**: chi cerca il **risultato**, chi la **correttezza**, chi l'**affidabilità**, chi lo **studio**; le offerte nascono dall'incontro fra il tuo curriculum (risultati, correttezza, costanza, preparazione) e i profili.

**L'idea:** il Coach è l'allenatore che lo sponsor ti mette accanto. Il suo carattere è il profilo dello sponsor: lo sponsor che cerca la correttezza ti dà un Coach che non perdona i contatti; quello che cerca il risultato, uno che guarda la classifica. Cambiando sponsor cambia il Coach, e la storia lo racconta.

## 2. I caratteri

L'analisi della regata resta quella di oggi (stesse frasi, stessi numeri, stesse fonti); cambiano **la regola del volto**, **la frase d'apertura** e **cosa guarda per primo**.

| Coach | Viene con | Contento | Serio | Arrabbiato | Guarda per primo |
| --- | --- | --- | --- | --- | --- |
| **Il Maestro** (paziente) | il circolo, prima di ogni sponsor; lo sponsor che cerca lo **studio** | migliori sulla regata prima (posto o tempo), o rivedi la moviola dopo un errore | penalità, scuffia | mai | l'errore che torna più spesso, con la lezione da ripassare |
| **L'Esigente** (correttezza) | lo sponsor che cerca la **correttezza** | regata pulita (nessun contatto con colpa, nessuna partenza anticipata), anche senza podio | vinci ma con tempo perso dalla rotta ottimale | ogni contatto con colpa, partenza anticipata o scuffia (com'è oggi) | i contatti e le regole |
| **L'Ambizioso** (risultato) | lo sponsor che cerca il **risultato** | podio, vittoria, posti guadagnati | arrivi sotto il posto che lo sponsor chiede | perdi posti per un errore evitabile (penalità, scuffia) | la classifica e i distacchi |
| **Il Metodico** (affidabilità) | lo sponsor che cerca l'**affidabilità** | regate tutte simili, nessuna tappa lasciata, nessun ritiro | un piazzamento molto peggiore della tua media | ritiro, squalifica, tappa lasciata | la costanza: il peggior piazzamento e perché |
| **L'Entusiasta** (contento dei successi) | il primo sponsor piccolo (gradino 1), che ti scopre | vinci, podio, record, posti guadagnati, anche con errori | una penalità ti ha fatto perdere posti | squalifica, partenza anticipata non rimediata | il risultato, poi un consiglio |

**Il caso di Ale delle 8:53** (primo, con una penalità per la 13): Maestro **serio** («bella regata, un contatto da rivedere»), Esigente **arrabbiato**, Ambizioso **contento** (ha vinto, la penalità non è costata posti), Metodico **contento** se è in linea con la sua media, Entusiasta **contento** («Primo! Il contatto ti è costato un punto: ripassa le precedenze»).

**Perché cinque e non tre:** i tre di Ale (permissivo, contento dei successi, scontento degli errori) sono il Maestro, l'Entusiasta e l'Esigente; l'Ambizioso e il Metodico vengono dagli altri due profili degli sponsor già decisi. Si può partire con tre e aggiungere gli altri quando arrivano i profili.

## 3. Come lo si collega alla storia (cosa permette il codice di oggi)

1. **Subito, senza aspettare i profili degli sponsor:** ognuno degli 8 sponsor ha un Coach fisso, scelto a mano (per esempio Ferramenta del Molo Nuovo → Entusiasta; Cartiera di Valle Ventosa → Maestro; Cantiere Due Delfini → Esigente…). Il contratto c'è già; basta una tabella sponsor → Coach. Prima del primo sponsor e senza contratto: il **Maestro del circolo**.
2. **Quando arrivano i profili (voce 103 b):** il Coach si deduce dal profilo, e i nomi degli sponsor nuovi si portano dietro il loro Coach.
3. **Nel gioco libero:** il Maestro, con la scelta nelle impostazioni per chi vuole provare gli altri (costa poco, serve anche ai collaudi e a Ale e Lucio per confrontarli).

**Momenti di storia che il codice permette già:**
- **La presentazione:** firmato il contratto, il nuovo Coach si presenta con due righe nel suo tono («Lo sponsor vuole un podio. Io voglio che tu smetta di toccare le boe.»).
- **Il commento sull'obiettivo:** dopo ogni tappa il giudizio dello sponsor esiste già (una riga per obiettivo, coi numeri); il Coach lo dice nel suo tono.
- **Il rivale dello sponsor concorrente** (1.3.75): l'Ambizioso lo nomina quando ti sta davanti.
- **Il saluto:** a fine contratto, se cambi sponsor, il vecchio Coach saluta con una frase sulla stagione (migliore regata, errore che è tornato).
- **La memoria:** il Coach ricorda le tue ultime regate (la storia è già salvata) e può dire «come alla seconda tappa, di nuovo il contatto in partenza».

## 4. Idee per dopo

- **Espressioni nuove** (voce 69), una per carattere quando un volto non basta: *fiero* (Entusiasta, Ambizioso), *incoraggiante* (Maestro), *deluso* (Esigente), *pensieroso* (Metodico). Il modello è pronto nella 69: un'immagine nuova più una riga; se l'immagine manca, il volto cade su «serio».
- **Volti diversi per ogni Coach:** cinque allenatori riconoscibili, le immagini le fa Ale, stesso formato di oggi, nessun marchio e nessuna persona vera; nomi inventati da cercare uno per uno, come per gli sponsor.
- **Il Coach che si fida di te:** dopo un certo numero di regate senza contatti l'Esigente si ammorbidisce; lega con il curriculum (voce 103 d).
- **Il Coach della squadra rivale** (con la storia, voce 101): l'allenatore del tuo rivale vero commenta a fine torneo.
- **Il Coach che dà i compiti:** il Maestro propone «rifai questo tratto» e la domanda sul contatto (voce 59), e conta per la Preparazione del curriculum.
- **Frasi variate:** per ogni carattere più frasi equivalenti, scelte col seme della regata, così il Coach non ripete sempre la stessa.

## 5. Criteri (soglie scritte ora)

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Con l'Esigente, volti e frasi identici a oggi nei collaudi del Coach (`collaudo_coach`, `collaudo_coach_regata`) | identici |
| P1 | Regate costruite con i fatti noti (posto, penalità sì/no e se è costata posti, scuffia, partenza anticipata rimediata o no, miglioramento sulla regata prima, media dei piazzamenti) | volto giusto in tutte, per ogni carattere |
| P2 | Il caso di Ale delle 8:53 | i volti del §2 |
| P3 | Carriera: firmato un contratto, il Coach è quello dello sponsor; senza sponsor il Maestro; dopo aver ricaricato la pagina resta lo stesso | sì |
| P4 | Presentazione e saluto compaiono una volta sola, al momento giusto | sì |
| K7 | Pannello e finestre a 1360x650, con la frase più lunga di ogni carattere | zero pixel in più |
| V | Ale legge le frasi e gioca una regata per carattere | «suonano giuste» |

## 6. Rischi e costo

- **Testi nuovi:** solo aperture, presentazioni e saluti, niente affermazioni nautiche nuove: i consigli restano quelli con le fonti di oggi.
- **Nessun Coach mente:** una penalità la dicono tutti, cambiano volto e tono.
- **Coerenza con la carriera:** finché i profili degli sponsor (103 b) non ci sono, la tabella sponsor → Coach è scelta a mano e dichiarata.
- **Costo:** primo passo (tre caratteri, tabella sponsor → Coach, presentazione) basso-medio, soprattutto testi: Sonnet. Ambizioso e Metodico, saluto e memoria, uno alla volta dopo.

**Da Ale serve:** il via; facoltativo, gli abbinamenti sponsor → Coach (altrimenti li sceglie Claude e li dichiara).
