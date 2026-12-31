# Voce 192: due dubbi sulla giuria, trovati guardando a mano i verdetti diversi (15 dicembre 2026)

**Fermata 1: proposta, nessun codice cambiato.** Nasce dai 5 colpevoli diversi fra regata e rigiudicatore (`STATISTICHE-REGATE.md`, versioni dalla 1.4.0).

## I 5 casi

| Regata e istante | Registrato | Rigiudicato | Perché |
| --- | --- | --- | --- |
| 5/12 17:38, 2,95 s | Grigia 12 | Verde 16 | **Limite dello strumento:** la colpa è di una terza barca che ha costretto la Verde (1.4.0); il rigiudicatore guarda solo le due che si toccano |
| 8/12 8:50, −25,11 s | Viola 10 | Rossa 15 | Lo stesso: terza barca |
| 9/12 17:56, 492,35 s | Verde 15 | Rossa 10 | **Limite dello strumento:** Rossa e Verde strambano nello stesso decimo di secondo; decide chi ha strambato per ultima, e il file (prue al grado) non lo dice. Col vento medio anche lo strumento dà Verde 15 |
| 9/12 17:56, 456,59 s | Verde 16 | Rossa 10 | Lo strumento non conosce la rotta verso cui la Rossa stava cedendo (nel file c'è «cede», non la rotta). Mettendola (3°, −5°, −15°) torna Verde 16; con 10° resta Rossa 10. **Ma il verdetto del gioco è dubbio: punto B** |
| 7/12 20:09, −163,65 s | Verde 11 | Rossa 15 | Chi è sopravento cambia 3 volte negli ultimi 0,6 secondi: **punto A** |

Nessuno dei 5 riguarda il giocatore. Due dubbi veri restano, e valgono anche per lui.

## A. Chi è sopravento dipende da quale barca si guarda

`chiCede(A, B)` decide la regola 11 guardando da che lato sta B **rispetto alla prua di A**, e A è sempre la barca col numero più basso (il giocatore, se c'è). Con prue molto diverse, B può essere sopravento vista da A e A sopravento vista da B. Già notato l'8 dicembre per la guida (`PROPOSTA-VOCE-114-BOE.md`, «Cessioni reciproche»); sulla giuria non era stato contato.

**Contato ora** su tutte le registrazioni (232 contatti con le due traiettorie; scafo come segmento di 4 m, quindi numeri indicativi): 93 con le stesse mure e affiancate; in **27 le due viste non concordano** (29% di quelli, 12% di tutti). Angolo fra le prue 32-141°, quasi sempre oltre 40°. In 11 il verdetto registrato è proprio la regola 11; 3 di questi sono col giocatore (29/11 18:12, 8/12 8:45, 10/12 18:47), e nell'ultimo la colpa è andata a lui.

La definizione (F15, *Leeward and Windward*) dice che è sottovento quella che sta dal lato sottovento dell'altra: con prue così diverse il testo non sceglie. Serve una convenzione nostra, e che almeno non dipenda dal numero della barca.

**Modello più semplice:** se le due viste concordano, come oggi. Se no, si guarda il lato rispetto alla **media delle due prue** (ipotesi nostra). Prima di misurare si cerca nel Case Book un caso con prue molto diverse (F177, casi con la 11).

## B. La 43.1(a) guarda 5,2 secondi prima, non quando la barca ha cominciato a girare

Se chi ha la precedenza gira verso l'altra, la colpa è sua (16), salvo che l'altra non si stesse tenendo lontana: allora è esonerata (1.3.84). Il gioco controlla questo **5,2 s prima del contatto**. Nel caso a 456,59 s in quel momento la Rossa stava cedendo; poi ha smesso ed è tornata verso la Verde. La Verde va dritta fino a 455,2 s, poi gira di 18°. A 455,2 s, con tutte e due dritte, gli scafi sarebbero passati a 0,03 m: il contatto c'era anche senza la sua accostata.

**Modello più semplice:** lo stesso controllo, ma all'inizio vero dell'accostata (`inizioVirata`, già nel gioco dalla 1.4.21). Se non si trova, come oggi. Limite da tenere d'occhio: un istante già dentro l'accostata esonera troppo (era il motivo della scelta dei 5,2 s: `collaudo_regole_15_16`, 16b).

## Criteri (attese nostre, scritte prima di misurare)

| # | Cosa | Soglia |
| --- | --- | --- |
| N1 | A: stesso verdetto di base scambiando l'ordine delle barche, sui contatti rigiudicati | 100% per la regola 11, con almeno 20 casi in cui oggi è diverso |
| N2 | Banco dei casi ufficiali (`collaudo_casi.py`) | nessuna scena che oggi concorda smette di concordare |
| N3 | `collaudo_regole_15_16.py`, 16b compreso | verde |
| N4 | B: il caso a 456,59 s | colpa alla Rossa; gli altri cambi di colpevole elencati e guardati uno per uno |
| N5 | Contatti per regata dei rivali (la guida usa la stessa regola) | non oltre +10% su 450 regate, semi nuovi |
| N6 | Interruttori spenti | regate identiche al bit alla 1.4.42 |

A e B si provano **separate**. N5 va su GitHub. Rischio principale: A cambia anche la guida dei rivali; se N5 non passa, si prova solo nella giuria al contatto, e lo si dice.

## Esito (15 dicembre 2026): non entra nessuna delle due

**B tolta all'ultimo controllo.** I criteri N1-N6 scritti qui sotto li passava, ma `collaudo_semaforo.py` (che N3 non nominava) è caduto in Chromium: seme 5 esperti, contatto Tu-Verde a −30,8 s, semaforo giallo (colpa tua) e un sessantesimo di secondo dopo colpa alla Verde. Con B spenta è verde. **Causa:** l'inizio vero dell'accostata si trova solo quando la barca ha già girato abbastanza; prima di allora vale il controllo vecchio, e in mezzo il verdetto si rovescia. Serve una B che dia lo stesso verdetto per tutta l'accostata. Patch: `sperimentale/voce-192/v1443.patch`. Torna in lista con A come voce 195.

| # | A (chi è sopravento) | B (esonero di chi scansa) |
| --- | --- | --- |
| N1 | passa: casi che cambiano scambiando le barche 23 → 0, su 81 di base 11 | – |
| N2 | passa (`c53c` resta concorde, cambia la regola in 4 prove su 16) | passa (`c147c`, già instabile, da 9 a 7 prove giuste su 16) |
| N3 | **non passa:** cadono 15g (la colpa passa all'altra barca) e 15h (stessa barca, regola 11 invece di 15) | verde, Chromium e Firefox |
| N4 | – | passa: la colpa va alla Rossa |
| N5 | 343 → 340 contatti | 343 → 342 contatti |
| N6 | passa, 450 su 450 | passa, 450 su 450 |

- **Perché A non entra:** il criterio chiedeva verde. In 15g le due viste si contraddicono e la media delle prue decide per 2 cm: quasi a testa o croce. Serve un'altra convenzione, che dia lo stesso verdetto scambiando le barche **e** rispetti 15g e 15h. Anche la Scuola cambiava (5 e 8 regate su 12 identiche). Torna in lista come voce 195.
- **Un errore mio, trovato prima di pubblicare:** la mattina avevo letto solo le ultime 15 righe dell'uscita di N3 e creduto che con A cadesse solo il confronto al bit. Le due scene cadevano già allora.
- **B, da sapere:** i verdetti di regola 16 scendono da 30 a 10 in 450 regate, perché quasi sempre il contatto ci sarebbe stato comunque (9 esoneri su 10 guardati a mano: rotte dritte a contatto entro 3 s). Nel decimo (seme 192072) il verdetto nuovo è discutibile: colpa a chi ha accostato, mentre a rotte dritte si arrivava a 1 m.
- **Sul contatto del 10/12 18:47**, citato sopra: la giuria dalla 1.4.21 dà già la colpa alla Blu, non a chi giocava; la 192 non lo cambia.
