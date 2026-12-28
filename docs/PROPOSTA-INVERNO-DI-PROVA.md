# Un inverno di prova: il diario e tre storie (voce 141, fermata 1)

*27 dicembre 2026. Via di Ale lo stesso giorno; **1 (diario) fatto nella 1.4.90, 2 (stagione corta e inverno) nella 1.4.92; resta la 21.** Si costruisce nella versione di prova (`?prova`), in Deriva, dopo che la versione in corso (protesta, voce 223) è chiusa: tocca gli stessi file.*

**A cosa serve:** sapere se le storie **divertono**. Sulla carta e nelle simulazioni non si vede.

## 1. Cosa c'è già nel gioco (letto nel codice, 27 dic)

| Serve | C'è? |
| --- | --- |
| Posto, punti, giri di penalità e secondi alla linea di ogni regata | **Sì, ma si perdono:** stanno nel torneo, che si cancella quando ne comincia un altro |
| Incontri con ogni rivale: davanti, dietro, contatti e di chi è la colpa | **Sì, restano** (storico dei rivali), ma sono totali, non divisi per stagione |
| Distacco dalla rotta ottimale | **Solo se il giocatore apre la rotta:** il calcolo costa qualche secondo e parte dal pulsante |
| Registrazione di una regata per la moviola | **Non resta** nel salvataggio. I file interi arrivano a 15-18 MB: troppi da tenere nel browser |
| Saltare una regata | Solo tutta la tappa, col ritiro |
| Tornei da 2 regate | Il numero di regate è già un dato del torneo; lo scarto parte da 4 |
| Circuito con 6 barche in acqua e finale dei primi 6 | **Sì,** il nazionale |

Due conseguenze per il finale già scritto (`DIALOGHI-CARRIERA.md`): la riga «distacco dalla rotta ottimale» si mostra solo se ci sono abbastanza regate in cui è stato calcolato, e **la regata più bella per ora si racconta coi numeri, non si rivede**.

## 2. Cosa si costruisce

### A. Il diario (per primo)
Una riga per ogni regata di carriera, scritta quando la regata entra nel torneo: stagione, tappa, posto, barche in acqua, secondi alla linea, giri di penalità, ritiro, contatti con nome del rivale e colpa, distacco dalla rotta ottimale se calcolato. Più una riga per ogni scelta fatta nelle storie. Nel salvataggio della prova, mai cancellato dal torneo dopo.

Peso atteso: circa 150 caratteri a riga, quindi una trentina di KB per 12 stagioni [stima, da misurare].

### B. La stagione di prova
Il circuito nazionale com'è oggi (12 iscritti, 6 in acqua, 4 tappe, finale dei primi 6), con **due cambi solo qui**: tappe da **2 regate senza scarto** e niente sponsor. Sono 8 regate più le 4 della finale, invece di 16 più 4. Non è la stagione definitiva (voci 189 e 221): serve ad arrivare all'inverno in un tempo ragionevole.

### C. L'inverno
Dopo la finale, nella finestra della stagione: un riquadro del Maestro, una storia, due bottoni col prezzo. Poi «Inizia la stagione».

### D. Le tre storie
| Storia | Quando | Perché questa |
| --- | --- | --- |
| **21. Fallo per me** | prima di una tappa, dalla seconda in poi | idea di Ale; è l'unica con un prezzo vero in classifica |
| **3. Il rivale dei contatti** | inverno, se c'è stato un contatto con penalità | nasce da quello che hai fatto in acqua |
| **15. Per un punto** | inverno, se sei 2° o 3° in finale | dà uno scopo alla stagione dopo |

- Se valgono sia la 3 sia la 15, una a sorte. **Se non ne vale nessuna, l'inverno non ha storie** e il Maestro dice solo com'è andata: niente trame forzate.
- **La 21 nella prova arriva di sicuro** nella prima stagione. Nel gioco vero no: è una forzatura dichiarata, altrimenti Ale rischia di non vederla.
- Saltare la regata vale come non arrivare: 7 punti con 6 barche.
- La regatina è una regata sola da 6 coi rivali dello zonale, più deboli. Il passato del Maestro si sorteggia una volta e resta fisso.

### Cosa NON c'è
Offerte, Fiocco, altri Maestri, le altre 28 storie, il finale. Motore, guida dei rivali e giuria non si toccano.

## 3. Criteri (scritti prima; le soglie sono attese nostre)

| | Criterio | Soglia |
| --- | --- | --- |
| K1 | Il diario dice la verità: ogni riga confrontata coi dati della regata | 40 regate su 40, col pilota, semi fissi |
| K2 | Ogni numero nelle frasi (posto, distacco, contatti) è uguale a quello del diario | 100%, su almeno 20 casi per storia; se una storia ha meno casi si dice |
| K3 | Le storie non cambiano la regata: stesso seme con e senza | identica al bit, 10 su 10 |
| K4 | Tutti i rami: 4 passati, sì e no, ogni finale delle tre storie | tutti visti almeno una volta |
| K5 | Chiudere la pagina col riquadro aperto, o durante la regatina: alla riapertura niente doppioni e niente perso | 10 su 10 |
| K6 | Senza `?prova` non cambia niente, salvataggi compresi | identico |
| K7 | Salvataggi della prova già esistenti | si aprono senza errori |
| K8 | Riquadri a 1360x650, anche col testo più lungo | 0 pixel di eccesso |
| K9 | Peso del diario dopo 12 stagioni | sotto 100 KB |

Su Chromium e Firefox. In più `polare.js` e `raffiche_e_virate.js`, e una revisione indipendente prima di chiudere.

> **28 dicembre 2026:** Ale lascia la storia 21 fuori dalla prova. Il terzo pezzo non si costruisce, i suoi criteri non valgono più, e la prova è quella della 1.4.92. La prima domanda parlava della 21: ora parla della scelta dell'inverno (cambiata prima che Ale giocasse). La regola dei due sì resta.

## 4. La prova di Ale (quella che conta)

Una stagione, l'inverno, e almeno la prima tappa di quella dopo: **circa 15 regate**, in più giorni. Alla fine tre domande:

1. Quando in inverno il Coach ti ha fatto scegliere, ci hai pensato o hai cliccato e basta?
2. Nella stagione dopo ti sei ricordato della scelta dell'inverno?
3. Hai voglia di vedere l'inverno successivo?

**Regola decisa prima:** due sì su tre, si continua con altre storie. Uno solo, si cambia il modo di raccontarle prima di scriverne altre. Nessuno, ci si ferma: il problema non è il numero di storie.

## 5. In che ordine

1. **Il diario da solo.** Non si vede niente, ma da lì in poi le regate restano.
2. **Stagione di prova e inverno** con le storie 3 e 15.
3. ~~**La 21,** che è la più costosa (regata a parte, passati, regata saltata).~~ Fuori dalla prova (Ale, 28 dic).

Due versioni piccole, fatte (1.4.90 e 1.4.92). Ora gioca Ale.

## 6. Ipotesi e rischi

- **Ipotesi nostre, senza fonte:** 2 regate a tappa, la 21 sempre nella prima stagione, i rivali dello zonale come «più deboli».
- **I rivali nazionali sono forti:** se Ale resta fuori dai primi 6 non corre la finale e la 15 non nasce. La 3 può nascere lo stesso. Se non nasce nessuna delle due, la prova dell'inverno è vuota: si dice, e si gioca un'altra stagione.
- **Codice che forse si rifà:** la stagione vera avrà un'altra forma. Diario, riquadro e storie sono scritti per non dipendere dal numero di tappe.
- **Due chat sugli stessi file:** si parte solo a versione 1.4.89 chiusa e file puliti.

## Giudizio di Ale sulla 1.4.92 (28 dicembre 2026)

Ale ha cominciato la stagione corta ritirandosi dalle regate, non l'ha finita; le due storie le ha viste in fotografia (stagione inventata). Parole sue:

- «Mi sembra di dover giocare troppo per vedere una scritta.»
- «Non capisco se è solo nella prima stagione che non appare nulla durante le gare.» Nella prima stagione c'è solo la riga dopo un contatto, in fondo alla valutazione del Coach (rotta ottimale): facile non vederla.
- «Ci sarebbero le domande e i passaggi di regata da rifare, oggi non ci sono.» Sono nel disegno (`IDEE-CARRIERA-COACH.md` §5, «Manovra o domanda») e non nel gioco: la prova è partita dall'inverno.
- «Non capisco che senso abbia come obiettivo non scontrarsi con un altro.» Evitare i contatti è già una regola, e l'obiettivo non cambia niente.

**Direzione proposta da Claude, senza ancora il via di Ale:** il Maestro parla dopo le tappe già dalla prima stagione, con una domanda o un passaggio da rifare preso dalla regata appena corsa (al massimo uno per tappa); l'obiettivo sul rivale diventa arrivargli davanti. La proposta va scritta prima del codice.

**28 dicembre 2026, dopo il riesame:** la proposta nuova è `PROPOSTA-VOCE-224.md` e supera la «direzione» qui sopra: si parla dopo **ogni regata**, non dopo le tappe, e per primo si fa «Rifai la partenza». L'inverno viene per ultimo.
