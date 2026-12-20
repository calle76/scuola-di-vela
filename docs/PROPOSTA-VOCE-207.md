# Voce 207: il rivale che per cedere ti viene addosso (proposta, 20 dicembre 2026)

Via di Ale il 20 dicembre 2026 («ok vai con 207, 208, 209»). Osservazioni 182, 183, 184 e 188, prima regata col Fiocco (`regata-20261220-0808-intera.txt`, 1.4.61).

## Cosa succede

- **613,9 s, Grigia.** Stesse mure, lei sottovento. Segnata «cede: Tu», nell'ultimo mezzo secondo gira da 327 a 312 gradi, **verso Ale**.
- **1062,4 s, Blu.** Stesse mure, lei sottovento. Ale tiene 31 gradi da tre secondi; Blu, «cede: Tu», gira da 30 a 85 gradi in due secondi **e gli attraversa la prua**. Colpa data ad Ale per la 11.
- **1314,5 s, Blu.** È Ale che le va incontro. Non c'entra la guida: riguarda l'oss. 188.

## Le due cause, dal codice

- **Guida** (`cedeAvv1b`). Con le stesse mure lo scarto si sceglie con `passaggio`: guarda la distanza fra i **centri** e conta la rotta nuova come già presa. Attraversare la prua dell'altro gli sembra la via più larga. Con mure diverse il difetto è già stato corretto nella 1.3.71 (`passaggioScafi`); estenderlo così com'era alle stesse mure faceva crescere le coppie (da 28 a 47).
- **Giuria** (`distScafi`, usata per la regola 43.1(a)). Per sapere se Ale «si teneva lontano» prevede Blu mentre gira verso la rotta che **ha in mente** (`ndCede`), cioè addosso a lui. Così risulta che era Ale a non tenersi lontano, e Blu è esonerata dalla 16. La regola chiede altro: se chi ha la precedenza può tenere la **sua rotta** senza dover scansare.

## Il modello più semplice

- **A, guida.** Dopo lo sparo, chi cede con le stesse mure scarta le rotte che, **contando il tempo per girare**, portano gli scafi più vicini di quanto lo sarebbero tenendo la prua, se sotto una lunghezza. La scelta fra le altre resta quella di prima. Se non ne resta nessuna, tiene la prua.
- **B, giuria.** In quella prova chi ha la precedenza si prevede con la prua che ha, non con quella che ha in mente.
- **Corretto dopo la revisione (20 dicembre, prima delle misure delle regate):** girare dalla parte opposta all'altra barca è sempre permesso. Nella prima stesura, con due barche affiancate sotto una lunghezza, ogni rotta sembrava peggiore (la poppa si sposta un po' verso l'altra) e chi cedeva restava fermo sulla prua. Le misure della prima stesura sono state fermate e non contano. Scena aggiunta: parallele a 3 m.
- Costante nuova: una lunghezza di scafo (ipotesi nostra). Valgono per tutte e due le barche; con la Deriva si misura a parte.

## Criteri (soglie: attese nostre, scritte prima di provare)

| # | Cosa | Soglia |
| --- | --- | --- |
| W1 | Scena vera di 1062,4 s: Ale rifà la rotta registrata, Blu la guida il gioco; 40 varianti (posizioni ±0,3 m, prue ±2°) | oggi Blu gira verso Ale in almeno 10 su 40 (se no la scena non misura); con A al più un quarto di oggi |
| W2 | Stessa cosa a 613,9 s con Grigia | come W1 |
| W3 | Giuria sul contatto di 1062,4 s, con la rotta in mente di Blu | oggi Ale 11, con B Blu 16 |
| W4 | Regate a coppie, sei barche, 150 col Fiocco e 150 con la Deriva, semi mai guardati 301-330: contatti in cui chi ha la precedenza ha girato di almeno 10 gradi verso l'altra nei 2 s prima, stesse mure | almeno un terzo in meno |
| W5 | Le stesse regate: contatti in tutto, scuffie, arrivati | contatti non oltre il 5% in più, scuffie non oltre +2, arrivati non meno di 1 punto in meno |
| W6 | Coppie che si tengono a lungo (10 s a meno di 3 lunghezze, stesse mure) | non oltre il 10% in più |
| W7 | `collaudo_regole_15_16`, `collaudo_giuria_virata`, `collaudo_avversari1b`, banco dei casi ufficiali, `collaudo_semaforo` | come oggi |
| W8 | Registrazioni vere rigiudicate | riportati tutti i verdetti che cambiano |

Se la Deriva non passa W5 o W6, A resta solo nel Fiocco.

## Le altre tre cose dentro la 207

- **Boe (183).** Si guarda sulla registrazione chi ha toccato o girato male una boa, poi si decide.
- **Vele dei rivali in poppa (184).** Si confronta l'angolo del boma dei rivali con quello che il pannello consiglia.
- **Da che parte scansarsi (188).** Si decide dopo A e B.
