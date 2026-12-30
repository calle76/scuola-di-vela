# Revisione degli avvenimenti della carriera (voci 224 e 226)

**Notte del 29-30 dicembre 2026, versione 1.5.0.** Il gioco non è stato toccato. Appunti con ore, comandi e semi: `sperimentale/trama/APPUNTI-REVISIONE.md`; uscite intere: `sperimentale/trama/revisione/`.

**[M]** misurato · **[D]** dedotto leggendo codice e documenti · **[O]** opinione di Claude. Le soglie sono di Claude, scritte prima di misurare, tranne dove è detto.

## 1. In breve

- **Quello che c'è nel gioco regge come programma** [M]: 26 carriere intere coi pulsanti veri senza errori, salvataggi vecchi che si aprono. Restano difetti nei testi (§3).
- **Come storia è ancora quasi vuoto** [M]: nella stagione vera arrivano 1,15 scelte a stagione, e una stagione su tre non ne ha nessuna. Le simulazioni ne supponevano 4 o 5.
- **L'elenco intero, provato al computer, ha tre difetti che restano anche cambiando le probabilità** [M]: molti seguiti sono solo una frase, alcune frasi vengono smentite dai fatti, e chi dice sempre no arriva più spesso in finale.

## 2. Errori miei

1. **`confronto.py` era rotto dalla 1.5.0** e non me n'ero accorto: segnava diversi tutti i passi (0 uguali su 6.289). Corretto lo strumento.
2. **`collaudo_usura.py` era rosso in Firefox** per colpa della prova: non contava un urto vero nei primi 5 secondi. Il gioco contava giusto. Corretto, verde nei due browser.
3. **La tabella principale di `ESITO.md` era vecchia:** descriveva l'elenco di prima delle tue decisioni sulla seconda e terza carriera. Ora c'è l'avviso.
4. **«4-5 proposte a stagione» era un'ipotesi mia** (`pCoach`, `pAvv`), scritta in `ESITO.md` come risultato (T1).
5. **«Fallo per me» è da parte dal 28 dicembre, ma nell'elenco è rimasta attiva:** la vede il 58-69% delle persone simulate, quindi entra nei numeri di prima e in questi.
6. **In questa revisione** il revisore separato ha trovato quattro conclusioni sbagliate o troppo forti, e un «funziona» che non poteva fallire: §11. Qui sono già corrette.
7. La soglia di N6b sulla barca era troppo severa (riporto anche il conto senza soglia); N12 e N13 e il «N8 stretto» li ho scritti dopo aver letto dei racconti o visto dei numeri.

## 3. Il gioco vero

| Prova | Esito |
| --- | --- |
| Carriere intere, `?prova`, pulsanti veri, regate corse dal pilota, pagina ricaricata a caso (Chromium) | **18 su 18 finite** [M]: 74 stagioni, 760 regate, 175 ricariche tutte uguali, 0 errori, 0 finestre bloccate, 0 pixel di troppo. Dentro: 3 con una stagione lasciata, 2 con ritiri |
| Le stesse in Firefox | **8 su 8 finite** [M]: 32 stagioni, 342 regate, 92 ricariche uguali, 0 errori, 0 finestre bloccate; 41 scelte e 8 stagioni vuote. **2 carriere con una finestra troppo alta, 14 e 8 pixel** (sotto). Un primo giro di 12 non valeva: si era fermato il mio script |
| Salvataggi nati con 1.4.92, 94, 96, 97, 98, 99, aperti senza `#collaudo` | **30 su 30** [M]: nessun errore, nessun dato perso |
| Gioco contro 1.4.98, `confronto.py` | 28.670 passi su 28.670 uguali [M] |
| Frequenze del gioco contro l'elenco (V3, entro 5 punti) | 9 su 9 in un gruppo, 8 su 9 nell'altro: «sfida persa, il Faro manda un altro» −6,0, che a parità di situazione è −1,8 [M] |
| Collaudi avvenimenti, nuovo, tappa, diario, inverno, usura, due browser | verdi, l'usura dopo la correzione della prova [M] |
| S8, tappa di prova a 24 barche, semi nuovi | **non passa, e peggio di prima: 7 su 100** (prima 12, atteso 15-50) [M]; insieme 19 su 200. 5 regate su 200 non finite |
| Finestre guardate una per una (11 immagini, Chromium) | si leggono bene, niente tagliato [O] |

### Difetti trovati nel gioco (non corretti, come chiesto)

| Peso | Difetto | Come rifarlo |
| --- | --- | --- |
| **Medio** | **Il Coach dà la colpa a te anche se è l'altro a toccarti.** Hai promesso «nessun contatto con Valli», lui ti viene addosso e la moviola gli dà torto: a fine stagione leggi «1 contatto anche quest'anno. A Stefano Valli avevi detto un'altra cosa.» [M]. Col pilota 7 contatti su 24 erano colpa dell'altro (16 regate: pochi, il numero è indicativo) | «Chiarisco» d'inverno, poi un contatto segnato `s` (colpa sua). Causa, in due punti di `js/inverno.js`: `ivnContatti` e `toccati` (in `ivnRiga`) contano tutte le lettere, `t` e `s`. Quindi la storia **nasce** anche da colpe dell'altro |
| **Medio** | **Stagioni senza scelte:** 26 su 74, e nella seconda 12 su 18 [M] (24-26: in quattro carriere il programma si è fermato prima di aprire l'ultimo inverno). La storia dei contatti non può uscire due inverni di fila, e l'altra vale solo per chi è 2° o 3° in finale | qualunque carriera di 4 stagioni |
| **Medio** | **La carriera non finisce:** dopo la quarta stagione ne comincia una quinta. Manca il saluto [D] | finire quattro stagioni |
| Piccolo | **«Ha chiesto se vuoi correre insieme, un giorno»** e «non aspettarti proposte»: nel gioco non ne segue niente, mai [D] | storia dei contatti, un anno dopo |
| Piccolo | **«È passata da sola»** si legge anche se avevi detto no e non è successo niente: per la regola 6 il gioco dovrebbe tacere. E contraddice «Però se lo ricorda» [D] | «Lascio stare», poi una stagione senza contatti |
| Piccolo | **Finestra della tappa troppo alta in Firefox:** 14 pixel, si deve scorrere. Succede quando ci sono insieme l'obiettivo sulle penalità e la riga su Lunardi [M]. Anche la finale, 8 pixel; lì la causa non l'ho cercata. In locale, con l'altro obiettivo, 0 casi su 40 | `gioca_vero.py 20` e `26` in Firefox, giro 52657907653 |
| Piccolo | **«Davide Lunardi 2»** nella classifica della tappa di prova: con 24 barche i nomi non bastano e tre si ripetono col 2 [M] | aprire qualche tappa di prova |

## 4. L'elenco intero, giocato al computer

900 persone, tre carriere ciascuna; semi 1-300, poi conferma su 20001-20300, mai guardati. **I verdetti dei 28 criteri T, P e N1-N11 sono gli stessi nei due gruppi**, e ognuno è lo stesso in almeno 22 elenchi su 24 con le probabilità cambiate (metà, una volta e mezza, a caso). **Dipendono invece da quanto spesso arriva una proposta** (`pAvv`, `pausa`, ipotesi mie): la scelta più rara, i momenti pieni o attaccati, i seguiti insieme, le ripetizioni senza le fisse. Cinque errori messi apposta: trovati tutti.

I valori sono nell'ordine scarso / medio / forte.

### Funziona

| | Misura | Soglia |
| --- | --- | --- |
| Varietà | 13 / 14 / 15 scelte diverse nella prima carriera | passa |
| Due partite non si somigliano | storie in comune 43 / 36 / 29% | 60% |
| Non c'è una ricetta | chi ripete quello che gli è andato bene ha 4 / 2 / 5 punti in più | 15 |
| Seguiti su gente sparita | 0; lo garantisce la regola 11, che li fa tacere | 0 |
| Terza carriera senza storie | 8 / 9 / 6% delle stagioni, grazie alla parola data; senza era 37-60% | 20% |

### Non funziona, dal più grave

1. **Dire no costa poco e rende in finale** (N13). Sempre no contro sempre sì: in finale 8-11 punti in più il medio, 8 il forte. **Non è tutto guadagno:** chi dice no sale meno. Stagioni sul Gennaker, no contro sì: scarso 8 / 23%, medio 29 / 38%, forte 62 / 60%. Quindi per scarso e medio è uno scambio; **per il forte il no è meglio e basta.** La causa sulle finali è «salta una regata», il prezzo di 7 scelte: togliendolo la differenza va fra −2,8 e +0,4 punti. Regge con sei elenchi cambiati su sei. Il forte vince anche circa 0,2 barche in più, ma nelle prove del revisore questo dipende dalle probabilità (da −0,08 a +0,23).
2. **Frasi smentite dai fatti** (N12a). Leggi che resti senza posto, e poi resti dove sei: 61 / 52 / 33% delle volte. La frase peggiore è «il tuo posto va a un altro», del provino: smentita 17 volte su 20, 20 su 28, 14 su 25. Regge con sei elenchi su sei. Causa principale [M, dal revisore]: «a terra» sul Fiocco dalla seconda carriera non è definito, perché la Deriva non c'è più. Pochi casi sono legittimi: il circolo aveva una barca per te. «Ognuno per sé», e l'anno dopo hai lo stesso compagno: 28-40% [M, dal revisore; il mio 15-19% era troppo basso]. «C'è un posto», e non sali: 37 / 25 / 20%, ma togliendo due frasi che non promettono la barca sopra 37 / 20 / 9%: è un problema dello scarso.
3. **Tante scelte in media non spostano la carriera** (N6b, 600 persone per tipo, una risposta forzata). 14 schede su 40 spostano la media sopra le mie soglie; senza soglia di grandezza 24. È una media su 12 stagioni: un effetto buono e uno cattivo si annullano, e «sicura o aspetto» l'anno dopo cambia davvero la barca. Otto delle 14 spostano solo la fiducia, che serve solo a farsi chiedere altre parole. Il dato più solido è un altro: i seguiti che sono solo una frase sono 35 / 35 / 43%.
4. **Metà degli effetti sulla barca cade nel vuoto** (N3a): 47 / 53 / 57%. È l'ultima stagione, la barca è già decisa da un'altra scelta, o sei già in cima.
5. **Quasi nessun effetto dà qualcosa da fare** [D]. Il criterio N9a (48 / 60 / 69% nella stessa stagione) **misurava male:** contava quando leggi la frase, ma l'effetto quasi sempre decide la barca dell'anno dopo. Subito agisce solo la squalifica. Quindi la prima metà della regola 5 regge; la seconda, «e poi io che faccio?», non l'ho misurata, e leggendo l'elenco è quasi sempre una frase o una probabilità.
6. **Le scelte si legano poco** [D]. Nell'elenco ci sono solo il filo sfida, rancore, beneficenza, perdono, l'invito dell'altro circolo e due storie che nascono da una scelta di prima. Gli altri «fili lunghi» di `TRAMA.md` §6 mancano.
7. **Al rancore del circolo quasi non si rimedia** (N4b): l'occasione arriva nel 14 / 22 / 40% dei casi, il perdono nel 7 / 4 / 13%. L'unica porta è la beneficenza, che esce **una volta sola in tutte e tre le carriere**: quando nasce il rancore è già passata nel 60-86% dei casi.
8. **Coach, campo, sfida e regata dei migliori sono 51 / 51 / 55% delle proposte.**
9. **Ritmo** (N2): quattro momenti vuoti di fila nel 14 / 17 / 20% delle stagioni, quattro pieni nel 15 / 13 / 11%.
10. **Contraddizioni sulla stessa persona** (N8): 11 / 7 / 3% delle persone; contando solo le frasi dette nello stesso momento 6 / 4-5 / 1%. «Con T. Costa è passata» e «T. Costa corre contro di te».
11. **La parola data** è facile per i forti e dura per gli scarsi: mantenuta 34 / 51 / 74%, volevo 35-65.
12. **Chi scende dentro una carriera fatica a risalire:** ci riesce il 23-25% degli scarsi, il 51-55% dei medi, l'84-88% dei forti. (Il mio criterio N4a dava 100% perché guardava anche la carriera dopo, dove risali per regola.)
13. **Schede ovvie** (T3): 11 su 40. Che ce ne siano regge; *quali* siano dipende dalle probabilità, e nessuna lo è in tutti i 24 elenchi. Le più solide: parola al circolo 19 su 24, vai o resta 18, la squadra che chiude 17.

**I problemi che mi avevi dato da verificare:** S8 vedi §3; P2, P4 e P5 confermati (P5 non rifatto a parte: segue da P2 [D]); terza carriera povera: **non più**, con la parola data; beneficenza senza rischio per i forti: confermato (1 ultimo posto su 488, misura del 29 dicembre, non rifatta); storie 3 e 15 senza effetti, tappa di prova staccata, 24 barche contro 12, `CARRIERA.md` §2 vecchia: tutti confermati leggendo il codice. Regate che non finiscono: 5 su 200. In tutte il pilota era fra gli ultimi tre (22°-24°) e nessuno navigava più: si è chiusa la finestra d'arrivo, che è una regola del gioco e non un guasto [D].

### Letto da giocatore [O]

Nove persone, 27 carriere (`carriere.js --racconta`).
- **Ci si annoia** col forte sul Gennaker: Coach, campo, regata dei migliori e basta. E il Coach dice «coi numeri va meglio» 3-6 volte, uguale.
- **Non si capisce** «non hai mantenuto»: non dice cosa, né a chi. E cambi circolo senza che nessuno te lo chieda.
- **Si contraddice** nei casi dei punti 2 e 10.
- **Non lascia traccia** dire sì a «sicura», al testimone, alla beneficenza: per anni niente.
- **La storia più vincente delle nove** è quella di un forte che dice 24 no di fila. È una persona sola.
- **Quello che diverte:** il nuovo che cresce e ti toglie il posto; «maledetto quel giorno».

## 5. Ogni avvenimento, col verdetto

«La vedono» = persone su 100 (scarso / medio / forte), semi 20001-20300. «Sì−no» = seguiti buoni meno cattivi, sì contro no: vicino a 0 è una scelta vera, oltre 0,5 è ovvia. Il momento: T prima di una tappa, F fra le due regate, C finite le tappe, I inverno. Barche: D Deriva, F Fiocco, G Gennaker.

| Avvenimento | Stato | Dove | La vedono | Sì−no | Rischio col sì / col no | Cosa cambia davvero | Verdetto | Perché |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Il nuovo che ti segue | gioco | D, T | 96 / 98 / 93 | +0,46 | lui più forte o al Molo / uguale | un rivale molto più forte | **tenere** | tocca la barca di un altro, si vede l'anno dopo e porta qualcosa da fare. Debole: «ti ha perso» e «no» danno lo stesso |
| La sfida dell'altro circolo | gioco | DF, F | 100 / 100 / 100 | +0,36 | il Faro lo viene a sapere / niente | circolo, una regata col Fiocco, il posto ai migliori | **correggere** | sta fuori dalla stagione, torna troppo spesso e il no non pesa |
| Provare il campo | gioco | DFG, F | 100 / 100 / 100 | +0,45 | il Maestro sbaglia lato / niente | 2,5 posti nella regata dopo | **correggere** | aiuta davvero, ma subito e sempre uguale: meno spesso |
| Il Coach ti ha guardato | gioco | DFG, T | 100 / 100 / 100 | +0,53 | niente / niente | impari; nel gioco niente di automatico | **correggere** | va bene che sia senza rischio; non che dica sempre la stessa frase |
| La regata dei migliori | gioco | DFG, C | 32 / 93 / 100 | +0,82 | nessuno / niente | una coppa | **tenere** | premio meritato, deciso dalla classifica come volevi |
| Beneficenza | decisa | DFG, T | 100 / 100 / 100 | +0,50 | qualcuno ricorda che eri ultimo / il posto a uno che c'era | poco: nessun effetto oltre il caso | **correggere** | per il forte non c'è rischio |
| Le lamentele | idea | DF, T | 85 / 58 / 32 | +0,27 | la prende peggio, o uno dei tuoi si offende / protesta | fiducia | **tenere** | si perde qualcosa in tutti e due i casi. Prima va distinta la colpa nei contatti |
| Il testimone | idea | DF, T | 98 / 84 / 61 | +0,23 | l'altro circolo la racconta a modo suo / il compagno se la prende | fiducia | **correggere** | buona, ma sposta solo la fiducia |
| Fare flotta | idea | DF, T | 83 / 58 / 31 | +0,20 | squalifica / il circolo se la prende | quasi niente | **rifare** | ti chiede di barare; la squalifica pesa su quella stagione, il resto quasi niente |
| Vai o resta | idea | DF, I | 99 / 95 / 85 | +0,75 | resta, più forte / uguale | un rivale in più o in meno | **rifare** | il consiglio riguarda un altro: a te non cambia niente, e il sì è ovvio |
| Promessa pubblica | idea | DFG, T | 5 / 58 / 93 | −0,28 | offerte peggiori / niente | offerte | **togliere** | è un doppione della parola al giornalista |
| Doppio o niente | idea | DF, T | 98 / 87 / 60 | −0,80 | niente prove / niente | offerte, subito | **togliere** | riesce 0 volte su 100 allo scarso, 5 al medio, 32 al forte; e il no non ha seguito |
| La barca nuova | decisa | D, T | 4 / 23 / 28 | +0,67 | puntano su un altro / sale un altro | offerte | **correggere** | pochi la vedono, e il sì è ovvio |
| Il rivale dei contatti | gioco | DFG, I | 100 / 99 / 100 | +0,61 | solo una frase / solo una frase | niente nel gioco; fiducia nell'elenco | **rifare** | solo una frase, e dà la colpa a te anche quando è dell'altro |
| Per un punto | gioco | DFG, I | 0 / 43 / 88 | −0,58 | solo una frase / solo una frase | niente | **togliere** | zero effetti, misurato; e fa scegliere fra due obiettivi |
| Il titolo da difendere | idea | DFG, I | 0 / 13 / 94 | +0,00 | nessuno / nessuno | la barca, in modo certo | **rifare** | nessun seguito né col sì né col no |
| La stagione nera | idea | DFG, I | 96 / 21 / 0 | +0,00 | nessuno / dovresti scendere, ma nove volte su dieci resti dove sei | la barca, in modo certo | **rifare** | come il titolo |
| Parola al giornalista | decisa | DFG, T | 94 / 90 / 95 | +0,20 | te lo ricordano / chiede a un altro | fiducia | **correggere** | la promessa va misurata su chi gioca |
| Parola al rivale | decisa | DFG, T | 93 / 94 / 87 | +0,34 | te lo ricorda / dice che non te la sei sentita | quasi niente | **correggere** | la più equilibrata; manca un effetto oltre la fiducia |
| Parola al circolo | decisa | DFG, T | 66 / 65 / 74 | +0,91 | te lo ricordano / chiedono a un altro | fiducia | **correggere** | troppo facile: la più ovvia dell'elenco |
| Parola al compagno | decisa | FG, T | 99 / 98 / 100 | +0,49 | te lo ricorda / ci rimane male | fiducia, −1,2 per lo scarso e +1,8 per il forte | **correggere** | dura per lo scarso, regalata al forte |
| Parola al Maestro | decisa | DFG, T | 93 / 92 / 95 | +0,37 | te lo ricorda / non te lo chiede più | fiducia | **correggere** | come sopra |
| Parola allo sponsor | decisa | G, T | 2 / 36 / 72 | +0,74 | te lo ricorda / chiede a un altro | fiducia | **correggere** | chi la riceve è già forte: quasi sempre mantenuta |
| Un giorno a prua | idea | D, T | 62 / 53 / 33 | −0,32 | una regata persa / niente | un posto sul Fiocco; meno finali | **correggere** | «salta una regata» pesa troppo, soprattutto sul forte |
| Chiamata a metà stagione | decisa | DF, T | 0 / 8 / 4 | −0,29 | meno offerte, sempre / niente | la barca, subito | **correggere** | non la vede quasi nessuno, e la mezza stagione nuova non c'è |
| Corriamo insieme | idea | DF, I | 99 / 91 / 47 | +0,21 | non andate d'accordo / sale con un altro | barca e compagno | **tenere** | una delle poche che cambia la strada, e il no ha un seguito |
| Il provino di nascosto | idea | FG, T | 66 / 98 / 100 | −0,01 | lo scoprono / niente di male | offerte; meno finali | **correggere** | bel rischio, ma «il tuo posto va a un altro» spesso non è vero |
| Il compagno al timone | idea | FG, T | 100 / 100 / 100 | +0,06 | va male / se ne va | compagno; meno finali | **correggere** | buona, ma il prezzo è «salta una regata» |
| Il litigio | idea | FG, I | 100 / 72 / 1 | +0,49 | se ne va / se ne va più spesso | compagno | **correggere** | si contraddice con altre frasi sul compagno; il forte non la vede |
| Il matrimonio | idea | FG, T | 100 / 100 / 100 | −0,50 | regata persa / se ne va | meno finali | **correggere** | il dilemma c'è: col no il compagno se ne va 35 volte su 100, col sì mai. Il prezzo però è ancora «salta una regata» |
| La squadra che chiude | idea | FG, I | 55 / 59 / 59 | +0,80 | restate a terra / resti a terra | poco | **rifare** | «da solo non hai trovato posto», e corri ancora con lo stesso compagno |
| La squadra lasciata | idea | FG, I | 55 / 68 / 64 | +0,00 | l'obiettivo non c'è / niente | la barca, in modo certo | **correggere** | l'obiettivo duro è solo una frase, e il no non ha seguito |
| Sicura o aspetto | idea | FG, I | 48 / 100 / 100 | −0,01 | niente / resti a terra | barca | **correggere** | dilemma vero, ma «a terra» spesso non succede |
| Il favore al circolo | idea | FG, T | 100 / 98 / 100 | −0,23 | regata persa / la barca va a un altro | una barca se resti a terra; meno finali | **correggere** | «salta una regata»; il premio arriva troppo di rado |
| La regata che nessuno si aspettava | idea | DF, I | 2 / 10 / 9 | +0,00 | era un caso / niente | la barca, in modo certo | **rifare** | la vede uno su dieci o meno, e il no non ha seguito |
| Il favore sporco | idea | FG, T | 94 / 93 / 97 | +0,03 | squalifica / niente di male | offerte | **togliere** | un aiuto in cambio di un posto: contro la regola 9 |
| La prova dello sponsor | decisa | F, T | 24 / 56 / 44 | +0,19 | cercano ancora / sale un altro | offerte | **tenere** | equilibrata, e tutte e due le risposte hanno un seguito |
| Lo sponsor alla fiera | idea | G, T | 58 / 92 / 100 | +0,05 | regata persa / lo sponsor se la prende | rinnovo; meno finali | **correggere** | «salta una regata» di nuovo |
| Lo sponsor troppo presto | idea | G, I | 51 / 69 / 6 | −0,53 | il contratto finisce / a terra, certo | barca | **correggere** | col no resti a terra sempre: non è una scelta |
| Fallo per me | idea | DFG, T | 65 / 58 / 69 | −0,38 | regata persa / niente | meno finali | **togliere** | togliere dall'elenco finché è da parte |

**Conto:** tenere 5, correggere 23, rifare 7, togliere 5. I verdetti sono opinioni mie appoggiate ai numeri della riga.

**Storie di `TRAMA.md` senza scheda:** 2, 4, 6, 8, 14, 20 e 26 sono fra le otto «forse da togliere» (l'ottava è «per un punto»): confermo, **togliere** [O]. La protesta resta fuori dalla carriera. La riparazione, la riconsegna della barca e la regata di saluto sono decise ma non hanno una scheda.

## 6. Le 13 regole, una per una

| Regola | Esito | Violazioni e casi dubbi [D, salvo indicato] |
| --- | --- | --- |
| 1 una proposta, sì o no | **violata** | «Per un punto», il titolo, la stagione nera e «sicura o aspetto» fanno scegliere fra due strade. Il cambio di circolo per invito non chiede niente |
| 2 niente anticipato | **dubbia** | «Lascio stare» risponde subito «Però se lo ricorda». «Doppio o niente» dice già premio e castigo |
| 3 niente automatico | **violata** | effetti certi in titolo, nera, chiamata, «troppo presto», «corriamo insieme», la squadra lasciata, la regata che nessuno si aspettava, invito del circolo. E dove dopo una prova il risultato decide da solo: promessa, doppio, prua, provino, prova dello sponsor |
| 4 anche il no ha un seguito | **violata** | 10 schede su 40 senza: sfida, campo, coach, migliori, promessa, doppio, prua, lasciata, inattesa, fallo. `TRAMA.md` ne conta 13 perché mette anche titolo, nera e «troppo presto», dove il no ha un effetto certo ma nessun seguito. Per coach e campo va bene così [O] |
| 5 effetto grosso più avanti, con qualcosa da fare | **a metà** | il quando regge; il «qualcosa da fare» no: nel gioco lo porta solo Lunardi |
| 6 se non succede niente tace | **violata due volte** | «È passata da sola» e «Quest'anno tu e X non avete mai corso insieme» |
| 7 si può rimediare | **debole** [M] | una sola porta, una volta in tutto, 14-40% |
| 8 non sempre un avvenimento | rispettata, anche troppo [M] | nel gioco una stagione su tre vuota |
| 9 niente aiuti in cambio di favori | **violata** | «il favore sporco». Dubbia «fare flotta»: il favore lo chiede il circolo |
| 10 vento, giuria, rotture | rispettata | le rotture non ci sono ancora |
| 11 chi ha un conto aperto non sparisce | rispettata [M] | 0 casi; il 21-27% dei seguiti rimandati però non arriva mai |
| 12 in acqua nessuno ce l'ha con te | elenco e gioco a posto, **documenti no** | `TRAMA.md` §6 dice ancora che il rivale «ti marca»; `CARRIERA.md` §7 che i rivali veri «ti marcano». Dubbio «corre contro di te»: sembra vendetta, vuol dire solo che se n'è andato |
| 13 niente «ti offrono una barca» nelle storie nuove | **dubbia** | 17 schede su 40 hanno come premio un posto o una barca. Quasi tutte sono nate prima della regola |

## 7. Dove i documenti e il gioco dicono cose diverse [D]

1. **Barche e circoli:** `TRAMA.md` 24 barche, `CARRIERA.md` §2 18 iscritti e 6 barche, stagione vera 12 iscritti, 6 in acqua, 3 circoli, tappa di prova 24 e 6.
2. **La stagione:** 3 tappe, uno scarto e finale da 3 regate in `CARRIERA.md`; 4 tappe, nessuno scarto e finale da 4 nel gioco.
3. **Sfida, campo e Coach** in `TRAMA.md` §2 stanno in «Deriva, stagione 1»: nel gioco solo nella tappa di prova.
4. **Contatti e «per un punto»:** l'elenco ha probabilità; nel gioco decidono i contatti e i risultati veri. L'elenco dice «lo racconta in giro» (fiducia −1): nel gioco no.
5. **Contatti:** in `TRAMA.md` §8 è fra le scelte senza motivo di dire no; la versione riscritta (§3) non è nel gioco.
6. **Chiamata a metà stagione:** «meno offerte per circa due anni» in `TRAMA.md`, una stagione sola nell'elenco. E la mezza stagione sulla barca nuova non viene simulata.
7. **Provino:** «nei primi 9» in `TRAMA.md`, nei primi 12 nell'elenco. «A fine anno il posto va a un altro»: nell'elenco si legge subito.
8. **Corriamo insieme:** Fiocco in `TRAMA.md`, anche Deriva nell'elenco.
9. **Beneficenza:** «una stagione tranquilla» in `TRAMA.md`; nell'elenco basta essere dalla tappa 2.
10. **Lamentele, testimone, flotta, vai o resta, doppio:** `TRAMA.md` §4 le mette in Deriva, l'elenco anche sul Fiocco.
11. **Fallo per me:** da parte, ma attiva nell'elenco.
12. **Fine carriera:** 4 stagioni e saluto nei documenti, senza fine nel gioco.
13. **«A terra» sul Fiocco dalla seconda carriera:** non è scritto da nessuna parte cosa vuol dire.
14. **Circolo:** dopo un invito cambi circolo, ma nello strumento ogni carriera ricomincia dal Faro. Nei documenti non è deciso.

## 8. Cosa manca, nell'ordine in cui lo farei [O]

| | Cosa | Cosa lo blocca | A cosa serve |
| --- | --- | --- | --- |
| 1 | **Le scelte dentro la stagione vera.** Sfida, campo e Coach fuori dalla tappa di prova | niente: il Molo Lungo e i circoli ci sono già anche con 12 iscritti. Aspettare le 24 barche (221) non serve | senza, nessun effetto può arrivare «più avanti» |
| 2 | **Una memoria dei conti aperti** nel salvataggio: chi, cosa, quando | il punto 1 | oggi ricordano solo Lunardi e la storia d'inverno. Serve a quasi tutto l'elenco |
| 3 | **L'Affidabilità, prima dei quattro valori** | decidere cosa apre e cosa chiude | usura, parola data e offerte ci si appoggiano |
| 4 | **L'usura con un effetto:** riconsegna, poi riparazione a metà stagione che costa di più, poi la rottura | il punto 3 | oggi il tasto si guarda e basta |
| 5 | **La parola data, ritarata** su come vai tu, coi **giornalisti** come uno di quelli che la chiedono | i punti 2 e 3 | è la cosa che riempie di più, e si può giocare già in Deriva |
| 6 | **Le offerte d'inverno e gli altri tre valori,** con «a terra» definito | il punto 3 | senza offerte 17 schede non hanno premio |
| 7 | **La fine: quarta stagione e saluto** | il punto 5, per sapere chi viene sul molo | oggi la carriera non finisce |
| 8 | **Storie per il Fiocco e la terza barca,** senza «salta una regata» come prezzo | il Fiocco non è in carriera (F3), la terza barca non esiste | scriverle ora vuol dire provarle solo sulla carta |

Subito, senza aspettare niente: la colpa nella storia dei contatti (§3, in due punti), «Fallo per me» spenta, le due frasi «ti marca» nei documenti.

## 9. Idee nuove (cinque, mie, solo proposte)

1. **Il pontile.** Il circolo ce l'ha con te e una domenica rifà il pontile. Vai o no. Sì: forse si riparlano, oppure uno dice che vieni solo quando ti serve. No: nessuno dice niente, ma qualcuno ti aspettava. È una seconda porta per rimediare.
2. **Quel contatto non l'ha visto nessuno.** Era colpa tua e nessuno ha protestato. Lo ammetti e prendi la penalità, o taci. Chi hai toccato può ricordarsene anni dopo; se taci, può saltare fuori un video.
3. **La foto della scuffia.** Il giornale locale vuole la tua scuffia peggiore in prima pagina. Se dici sì ridono di te, o con te. Se dici no la pubblicano lo stesso, o la dimenticano.
4. **Il pezzo dell'altro.** Prima della finale vedi che al rivale sta cedendo una cima. Glielo dici o no, senza niente in cambio. Si lega all'usura.
5. **Lunardi chiede come fai.** Un anno dopo, prima della tappa, ti chiede la tua partenza. Se gliela spieghi migliora proprio lì; se no lo chiede al Molo.

## 10. Cosa non ho potuto verificare

- **Se le storie piacciono.** I giudizi su noia e chiarezza sono miei, su testi letti, non giocati.
- **Quante scelte vede una persona vera.** Le carriere le ha corse il pilota, che tocca gli altri più o meno di te: la storia dei contatti dipende da questo.
- **Il Fiocco e il Gennaker in carriera:** non esistono, quei numeri vengono solo dallo strumento.
- **La tappa di prova dentro una carriera intera:** i pulsanti li prova `collaudo_tappa.py`, le regate intere S8, mai le due cose insieme.
- **Le probabilità:** sono ipotesi mie, senza fonte. Cambiandole i verdetti reggono, i valori no; e alcuni verdetti dipendono da quanto spesso arriva una proposta (§4).

## 11. Il revisore separato

Un agente separato ha rifatto i conti da zero, anche su semi suoi (40001-40300 e 50001-50150), e ha letto il codice. I tre punti più pesanti che potevo rifare (sempre no, risalire, beneficenza) li ho ricontrollati io su altri 300 semi (60001-60300): aveva ragione. Uscite: `revisione/controllo-revisore.txt`, `revisione/smentite-sensibilita.txt`.

**Aveva trovato, e ho corretto:**
1. «Dire sempre no conviene» taceva il prezzo: chi dice no sale meno di barca.
2. «L'effetto grosso arriva subito» misurava quando si legge la frase, non quando agisce.
3. «Chi scende risale: 100%» non poteva fallire. Nella stessa carriera è molto meno.
4. Avevo scritto che frasi smentite e «sempre no» reggono con altre probabilità senza averlo provato. Ora è provato: reggono, i titoli del forte no.
5. La beneficenza esce una volta in tutto, non una per carriera.
6. Il difetto dei contatti sta in due punti del codice, non in uno.
7. Il numero sul compagno dopo «ognuno per sé» era troppo basso.
8. Tre motivi della tabella non erano veri (matrimonio, stagione nera, favore sporco): il verdetto sul matrimonio passa da rifare a correggere.
9. Imprecisioni minori: i ritiri erano 2 e non 3; regole 3, 4 e 6; quante schede spostano solo la fiducia.

**Ha trovato giusto:** le 40 righe della tabella §5 nei numeri, le quote delle proposte fisse e delle frasi, i conti a mano, le 14 differenze di §7, i difetti di §3 leggendo il codice, i 5 errori apposta su 5.

**Non ha controllato:** quello che chiede browser o rete, e `confronto.py`, di cui non avevo salvato l'uscita (ora c'è: `revisione/confronto-350000.txt` e `-360000.txt`).
