# Voce 121: il banco cerca da solo i casi peggiori

*Proposta, 6 dicembre 2026 (Opus; via di Ale «dopo la 121»: è la fermata 1, niente codice finché Ale non dà il via). Il gioco non cambia: è uno strumento dei collaudi.*

## Il problema

Il banco delle precedenze (voce 102) sorteggia le scene a caso dentro fasce fisse. I difetti frequenti li trova (1 barca su 6 che non gira la boa, F5); quelli rari no, oppure li vede troppo poco per contarli. Esempi dalle tappe 2 e 3: contatti veri nei sorpassi e nelle virate davanti 6-9 su 400 scene (sotto la soglia di 10: «misurato poco»); giuria c1 sbagliata 0-1 volta su 1200; c5 con 3-8 casi. Per la 114 (rivali a stati) servirà proprio questo: trovare in pochi minuti la scena rara in cui un rivale zigzaga o tocca.

## Il modello più semplice plausibile

**Il genoma di una scena.** Oggi `parametri2(seme)` (e gli altri delle tappe 1 e 3) chiama `r.uniform(a, b)`, `r.choice(...)` e `r.random()` in un certo ordine. Al posto di `r` si passa un **dado truccato** che restituisce, alla chiamata *i*, il numero *u_i* (fra 0 e 1) di una lista data: `uniform(a, b)` diventa `a + u_i·(b − a)`, `choice` sceglie l'elemento `⌊u_i·n⌋`, `random()` dà `u_i`. La lista *u* è il genoma: spostandola, la scena cambia **restando sempre dentro le fasce di oggi** (nessuna scena assurda, nessuna regola nuova per i limiti), e il codice delle famiglie non si tocca. Con un *u* tirato a caso dal seme si ritrova esattamente il banco di oggi (criterio S3).

**La ricerca (algoritmo evolutivo, il più semplice).** Per una famiglia e un punteggio:
1. generazione 0: 40 scene a caso (semi del gruppo);
2. si tengono le 10 col punteggio più alto;
3. ognuna fa 3 figli: ogni *u_i* spostato di un numero a caso con scarto 0,1 (rimbalzando ai bordi 0 e 1), più 10 scene del tutto nuove a caso (per non chiudersi in un angolo);
4. 10 generazioni (400 scene in tutto, come un gruppo di una famiglia oggi).

Tutto col seme fissato: la ricerca rifatta dà le stesse scene al byte. Su GitHub (giro «Misura») ogni pezzo fa una ricerca indipendente con un seme diverso: 20 ricerche insieme, poi si guarda se finiscono negli stessi posti.

**I punteggi (dalle misure che il banco scrive già, `misure2` e `misure6`):** contatti veri dopo il primo secondo; numero di cambi di idea (zig-zag); secondi oltre i 60 senza girare la boa (F5); colpa diversa da quella attesa nelle scene di prova della giuria (c1, c4, c5). Un punteggio per ricerca, scelto all'avvio (`--cerca contatti|zigzag|boa|giuria`).

**Cosa esce:** le 20 scene peggiori di ogni ricerca, **raggruppate** (due scene stanno nello stesso gruppo se i loro *u* distano meno di 0,15: ipotesi nostra), con i parametri leggibili (distanze, angoli, velocità) e il file della scena (`--file`, già esistente) per guardarle a mano. Ogni gruppo nuovo e vero diventa una scena fissa di `tests/banco_casi.py` o una voce della lista: qui non si corregge niente.

## Criteri (soglie decise ora, prima di misurare: attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| S1 | **Trova più del caso:** F3c e F4c, punteggio «contatti»: scene con un contatto vero nelle ultime 3 generazioni, contro le 400 scene a caso della tappa 3 (6-9 su 400, circa 2%) | almeno il 20% (10 volte il caso), in almeno 16 ricerche su 20 |
| S2 | **Trova un difetto raro messo apposta:** mutante nuovo in cui un rivale non cede solo in una finestra stretta (distanza 6,0-6,5 m e angolo di incrocio 30-35°; con le scene a caso circa 1 su 1000, da misurare prima su 2000 scene) | la ricerca lo trova entro 400 scene in almeno 8 ricerche su 10; il caso, con 400 scene, in meno di 4 su 10 (misurato, non calcolato) |
| S3 | **Lo strumento non cambia il banco:** il dado truccato con *u* tirati dal seme; ricerca rifatta | 1200 scene di oggi uguali al byte; 2 ricerche rifatte uguali al byte |
| S4 | **I casi noti ritrovati:** casi 1-5 della tappa 2 (boa non girata, scende sotto la boa, troppo di lato, cede con diritto, zig-zag) | ciascuno fra i gruppi di almeno una ricerca col suo punteggio |
| S5 | **Gioco invariato** | `index.html` e `js/` non toccati; controlli veloci verdi |
| S6 | **Tempo:** una ricerca da 400 scene in un pezzo del giro «Misura» | entro 20 minuti (da misurare; se no, si riducono le generazioni dicendolo) |

## Costanti nuove (ipotesi nostre, senza fonte)

Popolazione 40, tenute 10, 3 figli ciascuna, 10 nuove per generazione, 10 generazioni; scarto della mutazione 0,1; distanza per i gruppi 0,15. Sono i valori di partenza più comuni negli algoritmi evolutivi semplici; se S1 non passa, una sola seconda prova con scarto 0,05 e 0,2 insieme (tutte le varianti nello stesso giro), poi ci si ferma.

## Fonti

Nessuna fonte nautica: è uno strumento. È la tecnica che nei collaudi del software si chiama ricerca guidata dei casi peggiori (search-based testing, fuzzing guidato): mutare gli ingressi che danno i risultati peggiori invece di sorteggiarne sempre di nuovi.

## Rischi

- **La ricerca trova sempre lo stesso difetto** (il più facile), non quelli diversi: per questo le 10 scene nuove a ogni generazione, le 20 ricerche indipendenti e i gruppi.
- **Trova scene «illegali»:** con il genoma dentro le fasce di oggi non succede; ma può trovare le barche messe in acqua sovrapposte (contatto nel primo secondo): quei contatti non contano nel punteggio, come oggi nel lettore.
- **Premia il rumore:** se una scena a volte tocca e a volte no, il punteggio la sopravvaluta. Il banco è deterministico (50 su 50 al byte, tappe 2 e 3), quindi qui no; se cambiasse, si rifà ogni scena tenuta.
- **Costo:** 20 ricerche da 400 scene sono 8000 scene, come un giro grosso di oggi: nel limite dei 20 lavori insieme.

## Cosa serve da Ale

Il via.

## Esito (6 dicembre 2026, notte, Opus; via di Ale «via 119 A e 121»)

Strumento: `tests/banco_cerca.py` (lettore `tests/banco_cerca_leggi.py`, S4 `sperimentale/voce-121/s4.py`), mutante `sperimentale/mutanti/m13-non-cede-finestra-stretta.patch`. Gioco 1.4.8, Chromium, giro «Misura» (uscite in `tests/output/giri/v121/`, fuori da git). Nessun errore di pagina in nessun giro.

| # | Esito | Numeri |
| --- | --- | --- |
| S1 | **non passa** | Prima prova (contatti dopo 1 s, giri 47699770937 e 47699774258): F3c 8 ricerche su 10 oltre il 20% nelle ultime 3 generazioni, F4c 4 su 10: **12 su 20** (soglia 16). Il caso, misurato nello stesso giro: 1,8% e 2,4%, come nella tappa 3. Ma 603 dei contatti F3c e 485 degli F4c cadono fra 1 e 2 s: **la ricerca ha imparato a mettere le barche quasi attaccate**, appena oltre il secondo che il lettore scarta. Seconda prova (contatti dopo 3 s, dichiarato dopo averlo visto, giri 47700764898 e 47700767929): F3c 7,6% nelle ultime 3 generazioni contro 0,08% del caso (circa 100 volte), ma 0 ricerche su 10 oltre il 20%; F4c 0 contatti dopo 3 s, né cercando né a caso (la famiglia non li produce). Prova permessa dalla proposta con scarto 0,05 e 0,2 (giri 47701702828 e 47701706388, F3c, dopo 3 s): 0,05 → 6 su 10 (20,2% in media), 0,2 → 0 su 10 (1,7%). Fermo qui, come scritto. |
| S2 | **non passa** | Mutante tarato prima (taratura dello strumento, non del criterio): 6,0-6,5 m e 12-13° dava il difetto nell'1,4% delle scene a caso, 12,0-12,5° nello 0,45%, 12,0-12,1° nello 0,15% (6 su 4000). Con quest'ultimo (giri 47702714316 e 47702718443): la ricerca lo trova in **6 ricerche su 10** (soglia 8), il caso in **5 su 10** (soglia: meno di 4). Sul gioco senza mutante 0 e 0 (il confronto funziona). La ricerca non lo trova prima del caso; quando lo trova lo moltiplica (ricerca 29: 57 scene nuove contro 1). |
| S3 | **passa** | Il dado rifà le 2400 scene delle tappe 2 e 3 identiche, in registrazione e rigiocate; 2 ricerche rifatte su GitHub uguali al byte (400 scene ciascuna). |
| S4 | **passa, ma è debole** | I 5 casi noti nei gruppi di 5 ricerche su 5 (F5 «boa», F3 «zigzag», giri 47703879541 e 47703882777); sono frequenti: anche il caso li trova (49-395 scene su 650). Il punteggio «zigzag» è positivo in quasi tutte le scene (conta anche i cambi di idea): non distingue. |
| S5 | **passa** | `index.html` e `js/` non toccati dalla 121 (il mutante si applica solo nei giri). |
| S6 | **passa** | Una ricerca da 400 scene: 4-10 minuti per pezzo, preparazione compresa. |

**Cosa vuol dire.** Lo strumento funziona come **amplificatore**: preso un difetto, ne produce molte scene (contatti F3c dopo 3 s circa 100 volte il caso; il mutante, una volta visto, 57 volte), e rifà tutto al byte. Come **cercatore** di difetti rari no: con un punteggio che conta solo l'esito (contatto sì o no) non sa in che direzione andare finché non ci inciampa, e sfrutta i bordi del metro (il secondo scartato). Lo spareggio sulla distanza minima non è bastato.

**Proposta per riprovare (non fatta):** un punteggio continuo vicino al difetto invece dell'esito (per esempio il margine con cui una barca che deve cedere passa, o il tempo in cui due barche restano sotto 1,5 lunghezze); e i contatti contati solo se le barche all'inizio erano ad almeno una lunghezza. Decide Ale; intanto lo strumento resta in `tests/` per amplificare i casi trovati (utile alla 114).
