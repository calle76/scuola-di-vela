# Proposta: da quando si conta il tempo di reazione nella «prova dello spazio» (voce 173, 11 dic 2026, fermata 1)

Nessun codice cambiato. Riguarda solo `provaSpazio` (`js/regate.js`, voce 140 A): chi ha la precedenza gira verso l'altra, e la giuria rifà gli ultimi secondi per dire se l'altra poteva scansarsi.

## Il fatto (regata di Ale del 10 dic, 18:47, contatto a 628,89 s, colpa data ad Ale per la regola 11)

Blu, sottovento, orza da 272° a 216° fra 627,2 e 628,84 s. La giuria fa partire il tempo di reazione (1,5 s) dal **primo** campione con la prua a 2° (`DH140`) da quella di 5,2 s prima: circa 624,7 s, una correzione di 3°. Così Ale «doveva» reagire a 626,2 s, un secondo **prima** dell'orzata. Rifatto fuori dal gioco: distanza minima 2,28 m con l'inizio della giuria (quindi «aveva spazio», colpa sua), 0,00 m con l'orzata vera (colpa della Blu).

## Modello più semplice

L'inizio è la **virata vera**: dal contatto si torna indietro finché la prua di chi ha girato continua a muoversi dalla stessa parte di almeno `W_VERA` gradi al secondo; quello è `c0`. Se nessun tratto arriva a `W_VERA`, l'inizio resta quello di oggi.

- **`W_VERA` = 8°/s: ipotesi nostra** (la correzione di Blu a 624,7 s era di circa 2-3°/s, l'orzata di circa 34°/s). Le altre costanti non si toccano.
- Fonte: F15, 16.1 e definizione di «spazio» (chi cambia rotta deve dare all'altra il tempo di tenersi lontana **da quel cambio**); F177, casi 25 e 75, dove il tempo si conta dall'orzata.

## Criteri (attese nostre, scritti prima di misurare)

- **J1** il contatto delle 18:47 passa da Ale a Blu (regola 16).
- **J2** tutti i contatti registrati (`tests/rigiudica_registrazioni.py`): si elencano **tutti** i verdetti che cambiano; nessuno deve cambiare se chi aveva la precedenza non ha girato di almeno 10° negli ultimi 5,2 s.
- **J3** i casi ufficiali (`tests/collaudo_casi.py`): nessuno di quelli che oggi concordano smette di concordare (21 su 31 scene al 4 dic).
- **J4** `V173` spento: regate identiche al bit.

## Rischi

- Più colpe a chi orza tardi: è la direzione giusta per la 16.1, ma anche i rivali prenderanno più penalità (si conta).
- Un'orzata lenta e continua (sotto 8°/s) resta giudicata come oggi.
- Il rigiudicatore non è un riferimento esatto (33 disaccordi su 153): si guardano le **differenze** fra prima e dopo, non i totali.

**Nello stesso momento, a parte:** Blu risultava «cede a Tu» mentre orzava addosso ad Ale. Causa probabile, letta nel codice e non misurata: la memoria di chi cede (`b.cm`, 1.4.11) tiene Blu «cede» anche quando la giuria dice il contrario (`devo = b.cm ? true : …`). È guida, non giuria: se J1-J4 passano, si misura dopo.

## Esito (11 dic 2026): entrata nella 1.4.21

J1, J2, J3 passano; J4 passa ma prova poco (la modifica non capita in quelle regate). Condizione dei 10° aggiunta dopo aver visto i risultati (CHANGELOG 1.4.21). Nella 1.4.22 il verso è quello dell'ultima virata (la 1.4.21 saltava da un passo all'altro): 5 verdetti cambiati, caso 147c da 0 a 9 su 16. Resta Blu che «cede» mentre orza.
