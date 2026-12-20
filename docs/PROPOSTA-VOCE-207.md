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
- **Seconda correzione (20 dicembre):** la giuria usa le prue vere di **tutte e due** le barche, non solo di chi ha la precedenza. Provata, tolta quando il caso 92 è peggiorato, e rimessa dopo un revisore indipendente dedicato: su 460 contatti costruiti in Node la versione col solo avente diritto dà torto ingiusto al giocatore 10 volte su 447, questa mai.
  - **Il motivo scritto all'inizio era sbagliato.** Il caso ufficiale 147 scendeva da 9 a 1 su 16 con la prima versione, ma nel banco le barche seguono un copione mentre la guida scrive lo stesso una rotta «in mente» che non seguiranno: senza quella rotta il 147 dà 9 anche con la giuria di prima. Il 146 (3 → 13) si sposta per la A, la guida, non per la giuria. Il banco quindi non sceglie fra le due versioni (trovato dal revisore).
  - **Sulle registrazioni le due versioni sono pari:** 175 contatti, gli stessi 3 verdetti cambiati. Prova debole: la rotta in mente non è nel file, è approssimata con la prua di 1,5 s dopo.
  - **Limite, che resta (voce 213):** chi sta già poggiando per passare dietro risulta ancora in rotta di collisione. Il caso ufficiale 92 passa da 16 a 0 giuste su 16. Secondo il revisore la scena del banco non è del tutto fedele (con S dritta P passa a meno di 1 m in 16 prove su 16), ma in 2 varianti fedeli il difetto c'è. Sbaglia anche contro il giocatore che cede poggiando bene (8 su 8 scene), come già prima della 207.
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

## Esito (1.4.63, 20 dicembre 2026)

| # | Misurato | Passa |
| --- | --- | --- |
| W1 | Blu: gira verso Ale in 17 varianti su 20 senza la correzione, 0 con (semi fissi; prima, senza seme, il numero ballava). La scena vale solo ridandole la memoria che il file mostra («sto cedendo a Tu»): senza, non si riproduceva. 20 varianti invece di 40 | sì |
| W2 | Grigia: 13 su 20 e 20 contatti senza, 0 e 0 con (semi fissi) | sì |
| W3 | Colpa: Ale 11 senza B, Blu 16 con B | sì |
| W4 | Contatti col rivale che gira addosso: Fiocco da 14 a 3 (−79%), Deriva da 24 a 14 (−42%) | sì |
| W5 | Semi 301-330: Fiocco 133 → 137 (+3%), Deriva 267 → 247 (−7%). Semi 331-360: Fiocco 120 → 134 (**+12%, non passa**), Deriva 234 → 199 (−15%). **Semi 361-660, solo Fiocco, 1500 regate: 1446 → 1329 (−8%, fascia da −205 a −29 contatti)**. Scuffie 3 → 2, arrivati 7495 → 7498 su 7500 | sì, sulla misura grande |
| W6 | Coppie: Fiocco da 1426 a 1439 (+1%), Deriva da 1570 a 1455 (−7%) | sì |
| W7 | Giuria in virata, semaforo e avversari: come prima. `regole_15_16`: scene giuste, regate della Scuola cambiate per la guida (dichiarato). Banco dei casi: il 92 peggiora (16 → 0), il 146 migliora (3 → 13), gli altri uguali | **no, per il caso 92** (voce 213) |
| W8 | 175 contatti veri rigiudicati: cambia il verdetto in 3, sempre da «Tu 11» a «rivale 16» (4/12 19:50 Verde, 10/12 18:47 Blu, 20/12 08:08 Blu). La rotta in mente del rivale non è nel file: approssimata con la sua prua di 1,5 s dopo | riportati |

**Rimisura sul codice definitivo, semi 331-360 (150 regate per barca):** addosso Deriva 30 → 12 (−60%), Fiocco 9 → 4 (−56%): W4 passa. Contatti Deriva 234 → 199 (−15%), **Fiocco 120 → 134 (+12%): W5 non passa**. Coppie −2% e +1%, scuffie 9 → 3 e 0 → 0, arrivati 750 su 750: W6 e il resto passano.

**Lo strumento non vede quella soglia.** Ricampionando le regate, i contatti del Fiocco hanno una fascia al 95% da −8% a +36% (sui semi 301-330, +3%, da −15% a +26%). Nemmeno il «sì» di prima quindi provava W5. **Regola scritta prima di guardare (20 dicembre):** solo Fiocco, semi nuovi 361-660 (1500 regate per versione), stessa soglia del +5% sui contatti, giudicata su quei semi soli. Se passa, la 1.4.63 esce; se non passa, la A nel Fiocco non esce così.

**Esito sui semi 361-660:** W5 passa (−8%). Regola 10 dopo lo sparo 396 → 410, differenza +14, fascia da −37 a +65: non cresce, l'ipotesi della terza barca cade e la guida resta così. Stesse mure 405 → 223.

**Controllo in più, scritto prima di vedere i semi 361-660 (20 dicembre, dopo un revisore indipendente).** Sulle 300 regate già fatte, nel Fiocco i contatti con le stesse mure dopo lo sparo calano (70 → 44) ma quelli per la **regola 10** salgono (63 → 98, differenza +35, fascia al 95% da +12 a +58; trovata guardando una decina di voci, quindi è un'ipotesi). Causa probabile: `addosso` guarda solo la barca a cui si cede, e chi non le gira più addosso può andare incontro a una **terza**. Sui semi 361-660 si contano i contatti con la regola 10 dopo lo sparo (`regole` meno `pre`): se la fascia al 95% della differenza sta tutta sopra zero, la A si corregge guardando anche le altre barche e si riprova su semi nuovi, **anche se W5 passa**.

- **Boe girate dal lato sbagliato:** da 42 a 3 (Deriva) e da 36 a 7 (Fiocco) sui semi 301-330, ma da 4 a 4 e da 7 a 9 sui semi 331-360: non si ripete. La differenza veniva da due regate sole (41 e 32 passaggi sbagliati, semi 323 e 325): non è un effetto dimostrato.
- **A e B non sono misurate separate:** la prova di B la usa anche la guida dei rivali.

**Le altre tre cose.**
- **Boe (183): fondata.** Nella regata del 20 dicembre tre passaggi dei rivali a meno di 0,9 m (il raggio della boa disegnata): Blu a 1007,2 s ci passa sopra, Viola a 0,6 m a 1308,3 s e a 0,9 m a 425,7 s. Per i rivali le boe non sono ostacoli: ci passano attraverso senza penalità. Voce 211.
- **Vele dei rivali in poppa (184): non confermata.** Dal codice, oltre circa 102 gradi di vento apparente i rivali lascano tutta la randa, come consiglia il pannello.
- **Da che parte scansarsi (188): non si fa.** Ale voleva solo capire come funziona il semaforo (20 dicembre); la voce 212 è tolta.
