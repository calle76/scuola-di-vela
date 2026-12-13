# Modello dell'anno corto (voce 185, terza forma della simulazione)

Scritto il 13 dicembre 2026 a notte, **prima di lanciare**. Decisioni di Ale:
- «200 regate sono tante», scelta (a): tappe da 2 regate, finale da 3, 1-2 regate singole;
- «togliere il torneo… stagione unica»: niente zonale e nazionale;
- «regate singole per motivi vari»;
- «le regate da 17 minuti rimangono»: nel gioco, non qui.

Riusa le regole già decise nella carriera aperta (`MODELLO-APERTA.md`): la barca come casa, il mondo che si muove, fortuna e sfortuna, l'affidabilità, il prodiere giocabile, il compagno che viene con l'offerta, gli sponsor solo sul Gennaker. File: `corto.js`, separato da `aperta.js` perché la struttura dell'anno cambia.

## L'anno

- **Una stagione sola**, su una barca e in un ruolo, scelta a inizio anno fra le offerte. **Campionato unico da 16**: il giocatore prende il posto del rivale più debole. 4 tappe, nelle finestre 2, 4, 7 e 9; a ogni tappa le batterie da 4 si rimescolano. Ogni tappa sono **2 regate senza scarto**, e conta la somma dei posti nelle 2 regate dentro la batteria. La classifica della stagione è la somma dei posti di batteria delle 4 tappe.
- **Finale** (finestra 11): i primi 6 del campionato, **3 regate** tutti insieme. Il titolo va al primo.
- **Regate singole**: una regata sola contro 5 rivali presi a caso (6 barche come nel gioco; fino al 13 dic sera erano 7, ma il gioco non ha regate da 8: Ale) dal campionato di quella barca. Ognuna ha una finestra fra 1 e 10; se cade su una finestra di tappa, la si gioca saltando la tappa. I tipi:
  - **prova** sulla barca sopra la più alta della stagione (Ale: «accetti una regata di prova nel Fiocco?»): arriva se la visibilità su quella barca è almeno 30, con probabilità 0,5 all'anno;
  - **prestito** («serve un prodiere») sul Fiocco o sul Gennaker, da prodiere: per ogni barca, probabilità 0,3 all'anno, se la visibilità da prodiere è almeno 20;
  - **trofeo** sulla barca e nel ruolo dove la reputazione è più alta: probabilità 0,4 all'anno, con reputazione almeno 25;
  - **rimedio**: dopo una tappa finita fra gli ultimi 4 del campionato, con probabilità 0,5, una regata singola sulla stessa barca per farsi notare (Ale: «se il torneo va male»).
- Ogni regata singola sposta la reputazione di quella barca e di quel ruolo con peso 0,15, la metà di una tappa. Un piazzamento fra i primi 2 su 6 vale come «notato» per il curriculum.

## La bravura e la reputazione

- Bravura del giocatore = talento (bravo 50, medio 40, scarso 30) + 15 × (1 − e^(−E/τ)). E sono le regate corse sulla barca e nel ruolo, più metà di quelle nell'altro ruolo e metà di quelle sulle altre barche, come prima. **τ è nuovo:** con circa 10 regate all'anno invece di 25, il bravo deve arrivare in cima in 4-5 anni. Griglia τ {12, 20}, consiglio 12.
- Una regata: bravura + rumore gaussiano di 8, come prima.
- Reputazione per barca e ruolo. Dopo ogni tappa: rep += 0,3 × (prestazione − rep), con prestazione = 100 − 70 × (posto in batteria − 1) / 3. Finale: il titolo vale 100, gli altri 100 − 70 × (posto − 1) / 5. Senza lo zonale non c'è più il tetto a 50.
- Da prodiere la barca va con (compagno + bravura del giocatore) / 2, e il compagno vale la media del campionato. La reputazione segue la regata rifatta con la bravura del giocatore (a2).

## Le offerte di stagione (a inizio anno)

- **Il circolo** offre sempre la Deriva da timoniere: è la rete sotto.
- **La tua barca**: per ogni barca tua, l'offerta nel ruolo dove la reputazione è più alta. Non arriva se l'affidabilità è sotto 70.
- **Squadra o sponsor** su Fiocco e Gennaker, per ruolo: visibilità + gauss(0, 8) ≥ soglia + (100 − affidabilità) × 0,5. Soglie: prodiere 55, timoniere 65, sponsor (Gennaker timoniere) 75. Visibilità = max(rep sulla barca e nel ruolo; 0,8 × rep nell'altro ruolo; 0,8 × la reputazione migliore sulla barca sotto).
- **Notato**: un titolo sulla barca sotto l'anno prima, o reputazione ≥ 80 lì, porta l'offerta da timoniere sulla barca sopra (non sotto affidabilità 70).
- **Fortuna** (probabilità 0,15 all'anno): un'offerta di stagione sulla barca sopra la più alta mai provata, in un ruolo a caso, che non dipende dal merito.
- **Sfortuna** (probabilità 0,05 all'anno per barca tua): la barca viene tolta, con la causa detta.

## La barca come casa

- Correre una stagione su Fiocco o Gennaker con un'offerta di squadra, di sponsor o di fortuna la rende tua.
- Si perde con **2 stagioni di fila fra gli ultimi 3 del campionato**, con la sfortuna, o lasciandola: una stagione su un'altra barca vuol dire lasciarla, oppure «salito» se l'altra è sopra.
- **Affidabilità**: mollare vuol dire saltare una tappa della stagione su una barca tua (Fiocco o Gennaker) per una regata singola. Costa 25 punti, e ne torna 10 per ogni anno senza mollate.

## Il mondo

- 16 rivali per barca con bravura gauss(47 + 5k, 9): l'insieme del vecchio zonale e del vecchio nazionale. Ogni anno crescono di 1.
- Smettono dopo 5-10 anni. Al loro posto arriva chi viene dalla barca sotto, con bravura gauss(45 + 5k, 6). Con probabilità 0,5 all'anno il migliore di una barca sale a quella sopra, al posto del più debole.

## I profili

| Profilo | Come sceglie la stagione | Regate singole |
|---|---|---|
| ambizioso | **il timone prima**: la barca più alta dove gli offrono il timone, altrimenti la più alta | prende quelle più in alto anche saltando una tappa |
| audace | la barca più alta offerta, in qualunque ruolo | come l'ambizioso |
| prudente | come l'ambizioso, ma sale solo se la sua bravura supera la media del campionato della barca sopra | solo senza scontri |
| stabile | resta sulla barca sua finché non vince un titolo lì, poi sale di una | solo senza scontri |
| completista | resta finché non arriva in finale lì, poi sale di una | solo senza scontri |
| curioso | prima una barca o un ruolo mai provati, poi la più alta | le prende se sono nuove, anche con scontro |
| caso | a caso fra le offerte | ognuna con probabilità 0,5 |
| derivista | sempre la Deriva | solo senza scontri |

I «furbi» non ci sono più. Le regole dei profili sono ipotesi di Claude.

## Criteri (soglie scritte prima di lanciare; 10 anni per carriera)

| | Criterio | Soglia |
|---|---|---|
| K1 | **in cima in 50-60 regate (scelta (a))**: regate fino alla prima finale sul Gennaker, mediana fra i bravi che ci arrivano (ambizioso, audace, stabile, completista, curioso) | fra 35 e 80, con almeno metà di loro che ci arriva |
| K2 | il titolo sul Gennaker si può vincere: carriere del bravo (stessi profili) con un titolo sul Gennaker | ≥ 25% |
| K3 | il medio sale ma non domina: finale sul Fiocco | ≥ 20% delle carriere del medio |
| K3b | | titolo sul Gennaker ≤ 10% delle carriere del medio |
| K4 | lo scarso resta in basso: stagioni sul Gennaker | ≤ 10% delle sue stagioni |
| K5 | il bravo emerge anche con stagioni corte: prima stagione in Deriva, posizione media nel campionato del bravo almeno 3 posti meglio di quella del medio, e del medio almeno 2 meglio dello scarso | tutte e due |
| K6 | l'anno è corto: regate all'anno, tutti i profili | mediana fra 8 e 14; 90° percentile ≤ 17 |
| K7 | primi contatti subito: bravi e medi con una regata (singola o di stagione) su Fiocco o Gennaker entro il 2° anno | ≥ 60% |
| K8 | sentieri diversi: coppie di profili diversi con lo stesso seme e la stessa sequenza di barche e ruoli di stagione nei primi 4 anni | ≤ 20% delle coppie |
| K9 | si appartiene a una barca: stabile bravo, stagioni di fila sul Fiocco (mediana) | ≥ 2 |
| K10 | mollare si sente ma non chiude: carriere con 3 o più anni di fila sotto 70 di affidabilità | ≤ 10% |

Informazione, senza soglia: regate e anni alla prima finale e al primo titolo su ogni barca, per tipo e profilo; quante regate singole per tipo; sfortune e fortune; barche perse.

**Griglia sui semi 1-200:** τ {12, 20}, consiglio 12. Poi conferme sui semi 201-400 e 401-600, e un revisore indipendente prima di fidarsi dei numeri.

**Frequenze di base** (lezione di `METODO.md`): si contano su 30 semi prima del lancio e si scrivono qui sotto. Le soglie qui sopra **non** si cambiano.

### Frequenze di base (semi 1-30, τ 12, prima della correzione dei profili)
- **Errore trovato contando:** ambizioso e audace avevano la stessa regola, quindi carriere identiche. Corretto prima del lancio: l'ambizioso vuole prima il timone. Questo gonfiava K8.
- Regate all'anno: mediana 10, 90° percentile 12; regate singole 1,0 all'anno; regate in 10 anni circa 100.
- **Bravo:**
  - Deriva: finale nel 90% delle carriere, al 1° anno; titolo nel 57%, alla 23ª regata.
  - Fiocco: finale nel 78%, al 3° anno, alla 29ª regata; titolo nel 30%, al 6° anno.
  - Gennaker: finale nel 73%, al 7° anno, alla 65ª regata; titolo nel 5%, al 10° anno.
- **Medio:** finale della Deriva nell'87% delle carriere, del Fiocco nel 46%, del Gennaker nel 9%; nessun titolo sul Gennaker.
- **Scarso:** finale della Deriva nel 42% delle carriere, del Fiocco nel 5%.
- Prima stagione in Deriva, posizione media: bravo 5,2, medio 11,5, scarso 14,7.
- Su questi semi K2 (titolo sul Gennaker, 6%), K7 (53%) e K8 (49%) sono sotto soglia. **Le soglie non cambiano.**

### Revisione indipendente e correzioni (13 dic, notte)
Il revisore ha trovato due errori che spostano i numeri, più qualche scarto dalla specifica. I file `corto1-…` sono del codice di prima; si rifà tutto come `corto2-…`.
- **Pari merito in classifica decisi dall'ordine dell'elenco** (pesava su finali, rimedio, storte e K5: la finale sul Fiocco del medio andava dal 36% al 51% a seconda dell'ordine). Ora si decidono a sorte, con un flusso del mondo.
- **Prudente:** sceglieva come l'audace; ora come l'ambizioso (prima il timone), con il suo filtro.
- **Fortuna:** offriva il Gennaker anche a chi l'aveva già provato. Ora no.
- **Notato:** chiedeva sempre una regata sulla barca sotto l'anno prima; ora segue la specifica.

Dichiarati:
- il compagno del prodiere vale la media del campionato senza il rivale tolto, quindi un po' più forte;
- quando il giocatore salta una tappa, l'ultima batteria è da 3;
- il curioso prende anche regate singole già note, se non c'è scontro;
- l'ambizioso non fa mai stagioni da prodiere, perché il circolo offre sempre il timone;
- il rimedio è la regata singola più frequente, circa 5 per carriera;
- **K8 è falso per costruzione finché lo scarso resta in basso.** Lo scarso ha quasi solo l'offerta del circolo, e tutti i suoi profili fanno sempre la Deriva (74% di coppie uguali). Sul solo bravo il valore è intorno al 21-23%. La soglia non cambia; si stampano, come informazione, i valori per tipo.

### Esito, codice corretto (`corto2-…`)
Griglia 1-200: τ 12 e 20 passano gli stessi 7 su 10, resta il consiglio (12). Conferme (201-400; 401-600): **7 su 10**, su tutti e due i gruppi.
- **K1 sì:** l'84% (86%) dei bravi che salgono arriva in finale sul Gennaker, di solito alla 61ª (62ª) regata, al 6° anno.
- **K2 no:** il titolo sul Gennaker lo vince solo il 6,6% (10,1%) dei bravi che salgono, contro il 25% atteso; arriva intorno alla 81ª-89ª regata.
- **K3 sì:** il medio arriva in finale sul Fiocco nel 47% (45%) delle carriere e non vince mai sul Gennaker. **K4 sì:** lo scarso corre sul Gennaker il 5% delle sue stagioni.
- **K5 sì:** prima stagione in Deriva, posizione media 5,6 per il bravo, 11,3 per il medio, 14,7 per lo scarso (5,5; 10,6; 14,3).
- **K6 sì:** 10 regate all'anno (90° percentile 12); in 10 anni circa 100 regate; 1 regata singola all'anno.
- **K7 no, di poco:** il 59,6% (57,6%) di bravi e medi corre su Fiocco o Gennaker entro il 2° anno, contro il 60% atteso.
- **K8 no, per costruzione:** 45% di coppie uguali (bravo 21-23%, scarso 67-69%).
- **K9 sì:** lo stabile bravo resta 3 stagioni di fila sul Fiocco. **K10 sì:** 0,6%.
- Bravo: finale sul Fiocco nell'82% delle carriere al 3° anno; titolo sul Fiocco nel 39-44% al 5° anno.
