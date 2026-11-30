# Proposta: voce 126, nazionale con un amico e l'amico in acqua come fantasma

**Fermata 1** (30 novembre 2026, Opus): solo proposta, niente codice nel gioco. Idea di Ale (30 nov). **Tempo che merita:** parte 1 una giornata; parte 2 due o tre giornate (il vento uguale per tutti e due è la parte grossa).

## Com'è oggi (letto nel codice, `js/regate.js`, sezione «stagione»)

- **Zonale con un amico** (1.2.37): un codice (`7K2M9Q-E`) dà a tutti e due le stesse tappe, gli stessi rivali con le stesse doti e gli stessi venti di partenza. Siete in 12: **tre batterie** (tu e 3 rivali, l'amico e 3 rivali, 4 rivali a numeri). **Ognuno corre la sua batteria**, quando vuole, e non incontra mai l'altro in acqua. Dopo ogni tappa vi mandate il file del risultato e la classifica del circuito vi mette insieme.
- **Nazionale:** solo da soli (`PROPOSTA-NAZIONALE.md`: «con un amico per ora no», dichiarato). 12 regatanti: tu, 10 nazionali e il dodicesimo dello zonale; due batterie da 6, la tua corre tornei a 6 barche.
- **Finale:** un torneo di 4 regate a 6 barche, sempre da soli: tu e i 5 rivali meglio piazzati del nazionale.
- **Fantasma che esiste già:** quello dei record delle lezioni (`recSample`/`ghostAt`): la tua rotta di prima, un punto ogni 0,2 s, nelle coordinate del vento. Non tocca niente e nessuno lo vede.

Correzione alla riga 126 di `DA-FARE.md`: oggi nello zonale **non** si corre la stessa regata; ognuno corre la sua batteria.

## Parte 1: il nazionale con un amico (come lo zonale)

- Il codice dice anche il circuito: `…-EN` / `…-PN` per il nazionale. I codici dello zonale restano identici, e i file vecchi continuano a valere (`ST_FORMA` resta 1 per lo zonale).
- 12 regatanti: **tu, l'amico e i 10 nazionali** (niente dodicesimo dallo zonale: l'amico prende il suo posto). Due batterie da 6: tu con 5 nazionali, l'amico con gli altri 5; a ogni tappa batterie nuove, sorteggiate dal codice come nello zonale. Doti dei rivali dal codice (`S.gruppo`), come nello zonale.
- File, «Salva il mio risultato», «Carica quello dell'amico» e classifica: come nello zonale.
- **Solo nel gioco libero** (principio 2). In carriera il nazionale lo apre lo sponsor, e una stagione col codice non può controllare la carriera dell'amico: si guarda dopo, se serve.
- **Finale:** con la sola parte 1 ognuno corre la sua finale da solo, come oggi; la finale insieme arriva con la parte 2. Una finale insieme senza fantasma sarebbe solo un'estrazione a numeri, non una regata.

## Parte 2: l'amico in acqua come fantasma (nazionale e finale)

**Dove:** solo dove le regate sono già a 6 barche, cioè nel nazionale con un amico e nella finale. Lo zonale con le sue tre batterie da 4 resta com'è, perché per mettervi insieme in acqua bisognerebbe rifare le batterie.

**Come si corre una regata:**
1. Nel nazionale tu e l'amico siete nella **stessa batteria**: tu, l'amico e 4 nazionali; l'altra batteria corre a numeri. In finale: tu, l'amico e i 4 rivali meglio piazzati.
2. **A turno uno corre per primo**: A le regate 1 e 3 di ogni tappa, B la 2 e la 4. Chi è primo corre con i 4 rivali, e il gioco registra la sua rotta come il fantasma dei record. Il file della regata la contiene: circa 3.000 punti in 10 minuti, meno di 100 KB.
3. **Chi è secondo** carica il file e corre con i 4 rivali più il fantasma dell'amico, che rifà la sua rotta istante per istante.
4. **Vale la regata del secondo:** l'ordine d'arrivo è il suo; il fantasma arriva quando era arrivato l'amico (stesso tempo dal via, con le sue penalità già dentro). Chi ha corso per primo vede la sua posizione quando carica il file di ritorno.

**Il fantasma è trasparente** (scelta tecnica, la più semplice onesta): niente contatti, niente regole di precedenza, niente vento sporco, e i rivali non lo vedono. Una barca che non può reagire non può né cedere né avere la precedenza, quindi qualsiasi regola fra voi due sarebbe ingiusta per uno dei due. Semplificazione dichiarata (principio 4): non si può marcare l'amico né prendergli il vento, solo vederlo e batterlo sul tempo.

**Il vento deve essere lo stesso per tutti e due.** Oggi non lo è: raffiche e salti del vento usano lo stesso generatore di numeri a caso dei rivali e nascono attorno alla barca del giocatore (`spawnGust` in `js/gioco.js`). Con due giocatori diversi, il vento si separa dopo pochi secondi. Serve:
- un generatore suo per il vento, che esce dal codice e dal numero della regata, senza dipendere da cosa fanno le barche;
- raffiche che nascono sul campo di regata, non attorno alla barca del giocatore.

Vale solo nelle regate con l'amico. Le altre restano identiche al bit, collaudi compresi.

**Cosa resta diverso fra le due regate:** i rivali reagiscono a chi è in acqua, quindi nella regata del primo e in quella del secondo non fanno le stesse cose. Per questo vale una sola delle due, e si alterna chi è secondo.

## Criteri (attese nostre, scritte prima)

| # | Criterio | Soglia |
| --- | --- | --- |
| K1 | Zonale con un amico invariato | `collaudo_stagione_amico` OK, codici e classifiche identici |
| K2 | Nazionale col codice: due pagine con lo stesso codice (A e B) | stesse tappe, batterie, rivali e doti; stessa classifica dopo lo scambio dei file, su 20 codici |
| K3 | Vento uguale: stessa regata dello stesso codice corsa da due piloti diversi | raffiche e salti identici al bit per tutta la regata, su 20 regate |
| K4 | Il fantasma rifà la rotta | entro 0,5 m e 2° dalla rotta registrata, in ogni istante, su 20 regate |
| K5 | Il gioco senza amico non cambia | `impronta1b.js`, `polare.js`, `raffiche_e_virate.js` e i confronti al bit dei collaudi identici |
| K6 | Ordine d'arrivo col fantasma | uguale, in 20 regate, all'ordine ricostruito a mano dai tempi dal via |
| K7 | File e pannello | file di una tappa sotto 1 MB; pannello 1360x650 senza eccesso; Chromium e Firefox |

Un controllo con 0 casi non conta come passato.

## Rischi

- **Vento:** è la parte grossa. Se il vento delle regate con l'amico viene diverso da quello solito (raffiche sul campo e non attorno alla barca), quelle regate si giocano un po' diversamente dalle altre. Si misura (K3) e si dichiara.
- **Vantaggio di chi è secondo:** vede il fantasma e sa quanto deve fare. L'alternanza lo divide a metà, ma non lo toglie.
- **Versioni:** tutti e due devono avere la stessa versione del gioco; con versioni diverse il file viene rifiutato, come succede già oggi per la forma della stagione.
- **Attesa:** chi è secondo aspetta il file dell'amico prima di correre, e chi è primo aspetta il file di ritorno per sapere il risultato.

## Cosa serve da Ale

Il via, alla parte 1 sola o a tutte e due. E tre scelte di gusto:

1. Fantasma solo nel nazionale e nella finale, con lo zonale che resta a batterie separate: va bene?
2. Alternare chi corre primo a ogni regata o a ogni tappa?
3. Fantasma trasparente, solo da vedere: va bene?
