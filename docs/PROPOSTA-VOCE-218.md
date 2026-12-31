# Voce 218: rivali che decidono a turni, secondo la precedenza (fermata 1, 22 dicembre 2026; nessun codice)

**Dopo il parere di quattro agenti (stessa sera) il piano è cambiato: vale il §9. I §4-§6 (annuncio e turni) restano come idea di partenza, non si costruiscono per primi.**

Idea di Ale: nei gruppi di barche vicine decide prima chi ha la precedenza, poi chi deve cedere, conoscendo i piani già scelti.

## 1. Cosa resta dopo la 1.4.66

Fiocco, 24 barche, 300 regate della conferma (semi 217101-217200): 1750 contatti fra rivali, 5,8 a regata.

| Fase | Contatti | Regola più frequente |
| --- | --- | --- |
| prima del via | 686 (39%) | 10 (mure opposte): 305 |
| primi 60 s | 101 (6%) | 10: 82 |
| entro 40 m da una boa | 496 (28%) | 10: 265 |
| resto della regata | 467 (27%) | **10: 388 (83%)** |

- **Dopo il primo minuto, 653 contatti su 963 sono incroci fra mure opposte.** È lì che la 218 deve servire.
- I contatti ripetuti dalla stessa coppia entro 30 s sono pochi (24 su 1750): sono quasi tutti incontri nuovi.
- **In 1951 decisioni nuove su 5460 a regata (36%) nessuna scelta rispetta tutti i divieti**, e il rivale prende la meno peggio.

## 2. Cosa sanno oggi i rivali l'uno dell'altro (letto nel codice)

- **Chi sta evitando annuncia già la prua**, non solo la frenata (`nd214`, `u214`, `ndCede`). In `DA-FARE.md` c'era scritto «oggi solo la frenata»: era sbagliato.
- **Chi non sta evitando non annuncia niente.** Gli altri lo prevedono dritto sulla prua di adesso, anche se sta per virare, strambare o girare la boa.
- **L'ordine delle decisioni è quello dell'elenco delle barche**, non della precedenza. Ognuno decide per 2 s, in momenti diversi: chi cede può scegliere su un piano che l'altro cambia subito dopo.
- **Le scelte della guida nuova sono solo sulle stesse mure:** chi deve cedere poggia, orza o frena, non vira. È un limite che i turni non tolgono.

## 3. Fonte

**F229** (Čáp e altri, 2015; letto solo il riassunto): pianificare in ordine di priorità funziona bene in pratica, ma **non garantisce una soluzione**: chi viene per ultimo può restare senza strada. La variante in cui ognuno decide per conto suo arriva comunque a una conclusione. Da noi l'ordine lo danno le regole di regata.

## 4. Modello più semplice plausibile: due pezzi separati

- **A, annuncio.** Ogni rivale pubblica sempre la prua che vuole tenere, anche quando non evita: virata, strambata e giro di boa compresi. Gli altri lo prevedono mentre gira verso quella prua.
- **T, turni.** Fra rivali vicini (entro 30 m, `D_CEDE`) si decide nello stesso passo, prima chi non deve cedere a nessuno, poi gli altri. Se il piano di chi ha la precedenza cambia di oltre 10°, chi cede rifà la scelta, al più una volta al secondo (contro il «balletto»).
- **Cerchi di precedenza** (A cede a B, B a C, C ad A): decide prima chi ha il contatto più lontano nel tempo; a parità, l'ordine dell'elenco.
- **Il giocatore** non annuncia niente: i rivali lo prevedono dalla prua che si vede, come oggi, e per loro ha sempre già deciso.
- **Costanti nuove, ipotesi nostre:** 10° e 1 s.
- **Da dichiarare nel gioco, se entra A:** i rivali conoscono le intenzioni l'uno dell'altro; in acqua si vedono e si chiamano, ma non sempre.

## 5. Passi

**Passo 0, la causa prima della cura** (solo strumento). Per ogni contatto di regola 10 dopo il primo minuto, negli ultimi 5 s: (a) chi aveva la precedenza ha cambiato prua di oltre 10° senza averlo annunciato; (b) chi cedeva non aveva scelte permesse; (c) chi cedeva usava la guida vecchia (entro 20 m dalla boa, o in virata); (d) cedevano tutti e due; (e) altro. 30 regate per barca.
**Se (a) e (d) insieme sono meno del 25%, A e T non si costruiscono** e si propone altro: per esempio lasciar virare chi cede.

**Passo 1, anteprima** (10 semi, venti 6, 10 e 14, 24 barche, Deriva e Fiocco, 3 minuti). Otto varianti sugli stessi semi: guida senza pacchetto, B4, F2d30, B4+F2d30, A, T, A+T, A+T col pacchetto. Risultati divisi per fase, come chiesto da Ale: prima del via, primi 60 s, boe, resto. Indica, non decide.

**Passo 2, giro grande e conferma** della sola variante migliore, 100 semi ciascuno, i secondi mai guardati.

## 6. Criteri (attese nostre, scritte ora)

- **Principale:** contatti fra rivali in tutta la regata **almeno −15%** sull'estremo della fascia al 95%. Fiocco contro la 1.4.66; Deriva contro la guida «guardano tutte» senza pacchetto. Con 300 regate la fascia è larga circa ±4-6 punti: serve una stima attorno a −20%.
- **Dove deve agire:** mure opposte dopo il primo minuto, almeno −20% nella stima.
- **Guardie della 216 (§9), uguali:** contatti e colpe del pilota, partenze, arrivati, tempo d'arrivo (+2%), scuffie, fermi; boe sbagliate sulla fascia.
- **Zig-zag:** non oltre +10% (è il «balletto»).
- **Tempo di calcolo:** non oltre +20% per passo a 24 barche nella mediana, e il caso peggiore misurato in Chromium e Firefox.
- **Decisioni di Ale da spuntare nel codice prima del primo giro:** nessun aiuto quando c'è di mezzo il giocatore; niente informazioni nascoste sul giocatore; spento dove non è confermato.

## 7. Rischi

- Può non servire: la 114 e le frenate nuove della 216 sembravano buone e hanno peggiorato. Per questo c'è il passo 0.
- Con l'annuncio chi cede può fidarsi di una virata che poi non parte: va contato quante volte succede.
- Vicino alle boe (entro 20 m) decide la guida vecchia: lì A e T agiscono poco. Le boe restano il punto debole.

## 8. Cosa serve da Ale

Il via al passo 0 e, se dà ragione all'idea, al passo 1. Il gioco non si tocca fino alla conferma.

## 9. Piano nuovo: prima la manovra che manca (22 dicembre, chiesto da Ale: «altri due, tre, quattro agenti»)

Quattro agenti, senza vedersi: coordinamento di robot, regatante e giudice, videogiochi di corse, investigatore scettico. Hanno solo letto; i loro modelli semplificati sono in `sperimentale/voce-218/` e **non sono il motore del gioco**.

**Su cosa concordano tutti e quattro: la poppa.** Ricontrollato da Claude sul codice e sui dati (300 regate, 1.4.66, solo rivali):
- Dopo il primo minuto e oltre 40 m dalle boe, i contatti di regola 10 sono **288 in poppa** e 98 in bolina; 208 dei 288 sono a 6 nodi.
- In poppa chi deve cedere **non può strambare** (le scelte sono solo sulle stesse mure, `js/regate.js:884` e `989`) e **non può frenare** (`frenaUtile` è falsa oltre 130° dal vento, riga 800). Può quasi solo orzare, cioè girare verso l'altra.
- L'aiuto della 1.4.66 lì non scatta, perché rinforza solo una frenata.

**Annuncio e turni non toccano questa causa.** Nel modello dello scettico, poppa a 6 nodi: 48 contatti oggi, 49 con l'annuncio, 49 con annuncio e turni. Con la strambata, da 28,7 a 9,0 ogni 100 incroci (altri semi: da 33,8 a 9,1).

**Su cosa non concordano:** quello dei videogiochi propone un «regista» unico che pianifica per tutti e stima −40% in totale; quello dei robot, con un modello suo, trova che il piano comune toglie quasi solo strambate superflue, non contatti. Nessuno promette zero.

### 9.1 Pezzo S: strambare per cedere
- **Quando:** guida `cede214`, dopo il via, rotta voluta oltre 130° dal vento, si deve cedere a una barca sulle mure opposte, oltre 40 m dalla boa, ultima strambata da almeno 4 s.
- **Cosa:** fra le scelte entra una prua sull'altra mura, all'angolo di poppa della barca, con un costo fisso in più (come 15° di deviazione). Si giudica con gli stessi divieti contro tutte le vicine, ricalcolando chi cede sulle mure nuove. Le scelte di oggi restano.
- **È una manovra vera, non un aiuto:** vale anche quando si cede al giocatore.
- **Da sistemare nel codice:** `GYBE_MIN` (riga 661) e il lato tenuto (`b.side`, `boardT`) non devono riportare indietro la barca; scotta regolata prima della strambata (rischio di scuffia).
- **Ipotesi nostre:** 130°, 40 m, 4 s, 15°. **Senza fonte diretta** che dica «in poppa mure a sinistra, stramba per cedere»: è dedotto da regola 10 e geometria. Domanda da aggiungere per il velista.

### 9.2 Prove e criteri (scritti ora)
- **S0, la causa:** nei contatti di regola 10 in poppa, chi cedeva aveva scelte permesse fra 10 e 3 s prima? **Se ne aveva in oltre metà dei casi, la causa è sbagliata e ci si ferma.**
- **S1, anteprima:** Fiocco, 24 barche, 30 semi, venti 6, 10 e 14, contro la 1.4.66. **Si ferma** se i contatti di regola 10 in poppa calano meno del 25%, o l'arrivo peggiora oltre il 2%, o le scuffie crescono di oltre 3.
- **S2, conferma:** 100 semi mai guardati. Regola 10 in poppa almeno −25% sull'estremo della fascia; contatti totali non in aumento (stima sotto zero); guardie del §6, zig-zag compreso.
- **Quanto può dare:** circa **−8% in tutto** (due stime indipendenti). Anche azzerandoli tutti, quei contatti sono il 16% del totale: la vecchia soglia del −15% non vale per questo pezzo da solo, ed è cambiata qui prima di qualsiasi misura.

### 9.3 Dopo, un pezzo per volta
1. **Ultimo minuto prima del via:** 447 contatti su 1750 (26%), il gruppo più grosso; lì B4 è spenta. Prima la causa, come in S0.
2. **Boe:** 496 (28%). Il «regista» si prova qui, dove serve un accordo fra più barche, partendo da 8 s prima di contatti veri col motore vero. Si ferma se ne evita meno del 60% o se ne crea oltre il 10% di nuovi.

### 9.4 Lavoro sul pezzo S (via di Ale per tutti i pezzi, 22 dicembre sera; scritto prima delle misure)
- **Varianti:** `s` (la strambata entra fra le scelte) e `sr`. **`r`** corregge un difetto trovato scrivendo il codice: chi in poppa vuole già strambare e deve cedere misurava gli scarti dalla **bolina stretta** (`cede214`, `rotta`), cioè poteva orzare moltissimo invece di restare in poppa.
- **Dopo la strambata** la guida tiene comunque le mure per 10 s (`GYBE_MIN`), quindi niente strambate a raffica.
- **Semi di scelta:** 218001-218030 (90 regate per variante), Fiocco, 24 barche, venti 6, 10 e 14. Fra `s` e `sr` si sceglie quella con meno contatti in tutto fra quelle che passano S1.
- **S0** si legge sulla variante «0» dello stesso giro, prima di guardare le altre.

### 9.5 Idea di Ale (22 dicembre, sera): i rivali corrono prima la loro regata
«Gli avversari giocano prima la loro corsa e io gioco contro i loro fantasmi, che però possono reagire e impattare.» Due forme:
- **Tutta prima:** regata dei soli rivali calcolata in anticipo; a ogni contatto si torna indietro di 10-15 s e si prova un'altra scelta. In gara seguono quella traccia e tornano alla guida viva quando il giocatore entra nella loro strada. Problema: chi devia non è più dove gli altri si aspettano, e lo scarto si allarga.
- **Sempre un po' avanti:** il gioco corre in anticipo di 10-15 s una copia dei rivali col motore vero; se vede un contatto riprova con un'altra scelta, e rifà il conto quando il giocatore cambia rotta. Non ha il problema degli scarti; da misurare il calcolo.
- **Prova comune a tutte e due, da fare con le boe (§9.3):** si torna a 10-15 s prima di contatti veri e si vede quanti si evitano cambiando la scelta di una barca sola, senza crearne altri. Stesse soglie: almeno 60% evitati, al più 10% di nuovi.

### 9.6 S0 e S1: risultato (giro 51188052516, semi 218001-218030, 90 regate per variante; variante «0» identica al gioco 6 su 6)
- **S0 passa:** dei 110 contatti di regola 10 in poppa, chi cedeva era sempre senza scelte permesse in 75, a volte in 30, mai in 5.
- **S1, contro la 1.4.66:**

| | `s` | `sr` |
| --- | --- | --- |
| regola 10 in poppa | **−74,5%** [−84, −63] | **−80,0%** [−87, −72] |
| contatti fra rivali in tutto | **−23,7%** [−30, −17] | −19,2% [−26, −12] |
| a 6 nodi | −46% | −39% |
| zig-zag | −1,5% | −7,5% |
| arrivo dei rivali, a coppie | +0,2% | −1,1% |
| scuffie | 1 → 0 | 1 → 0 |
| regate con boe sbagliate | **27 → 39** [+3%, +106%] | 27 → 23 |

- **Scelta:** la regola del §9.4 dà `s`; ma il peggioramento delle boe con `s` ha la fascia tutta sopra lo zero, cioè non passerebbe la guardia della conferma. **Cambio dichiarato, prima del giro:** si confermano tutte e due (semi mai guardati 218101-218200, 300 regate per variante) coi criteri S2; se passano tutte e due entra quella con meno contatti in tutto, se ne passa una sola entra quella.

### 9.7 Pezzo 2, la causa dell'ultimo minuto (stesse 90 regate, 125 contatti)
- Regola 15 in 44, 10 in 32, 11 in 29, 13 in 12, 16 in 8.
- **In 61 su 125 chi ha la colpa aveva cambiato mure da meno di 10 s**, e in 69 non stava cedendo a nessuno: si era appena messo vicino a un'altra barca.
- In 63 su 125 tutte e due sono nello stato «avvicinamento».

### 9.8 Pezzo P, prima del via (scritto prima delle misure)
- **`v`, guardare prima di cambiare mure:** prima del via, se la rotta nuova passa a meno di 2 lunghezze da qualcuno, il rivale tiene il bordo e aspetta, al più 6 s. Oggi questo controllo c'è solo per le virate a tempo.
- **`c`:** la guida `cede214` anche in «avvicinamento», fino a 15 s dal via (oggi B4 si ferma a 60 s).
- 6 s e 15 s: ipotesi nostre. Varianti `srv`, `src`, `srvc` contro `sr`.
- **Anteprima:** semi 218301-218360, venti 6, 10 e 14 (180 partenze per variante), solo fino a 30 s dopo il via.
- **Passa** se i contatti fra rivali prima del via calano almeno del 25% (stima) e restano le guardie: rivali entro 15 s non meno di −3 punti, oltre 30 s non oltre +3, anticipate non oltre +2, pilota entro 15 s non meno di −3. Poi regate intere e conferma su semi mai guardati.

### 9.9 Prova del tornare indietro (`indietro.py`; scritta prima delle misure)
- Per ogni contatto fra rivali oltre 30 s dal via (i primi 6 di ogni regata): si torna a 15, 10 e 6 s prima e si impone a una barca sola una mossa per 5 s (prua ±20°, ±40° o frenata). Risolto = quel contatto sparisce e fino a 8 s dopo non c'è nessuna coppia nuova.
- **Controllo:** rifacendo la finestra senza mossa il contatto deve tornare allo stesso istante; se no il caso non conta. Almeno il 90% deve tornare identico, altrimenti la prova non vale.
- **Semi** 218401-218410, venti 6, 10 e 14, base `sr`. **Buona se** almeno il 60% si risolve muovendo solo chi ha la colpa.
- **Limite:** qui il giocatore (il pilota) rifà le stesse cose, cioè è previsto alla perfezione. In gara no.

### 9.10 Dopo il revisore del pezzo S (scritto prima di vedere la conferma)
- **`q`, correzione:** strambando si può prendere la precedenza, ma la regola 15 chiede di dare prima spazio; la guida non lo sapeva. Ora la barca a cui si cedeva conta ancora fra quelle da lasciar passare. Niente strambate a meno di 40 m dall'arrivo.
- **Il rischio con `s` ha una spiegazione** (la strambata interrotta finisce verso la bolina), che `r` toglie: `sr` è la forma giusta.
- **Da non citare:** il «cancello mancato» nelle nostre uscite è uno zero finto (i campi non esistono nel gioco). E il pilota annuncia la sua prua ai rivali come un rivale, un giocatore vero no.
- **Confronto `srq` contro `sr`:** semi 218501-218530. `q` entra se i contatti in tutto non peggiorano oltre il 10% (è una correzione di regola, non deve guadagnare).
- **Conferma finale:** essendo cambiato il codice, la versione che entra nel gioco si conferma intera su altri semi mai guardati.

### 9.11 Risultati e prova «sempre un po' avanti» (scritta prima delle misure)
- **Pezzo S confermato** (giro 51196020179, semi 218101-218200, 300 regate): `sr` contro la 1.4.66, regola 10 in poppa **−76,7%** [−82, −71], contatti in tutto **−12,5%** [−16, −8], zig-zag −7%, arrivo −1,3%, tutte le guardie passano. Anche `s` passa (−14,3%); resta scelta `sr` per il motivo del §9.10 (cambio dichiarato rispetto alla regola del §9.4).
- **Pezzo P, anteprima** (giro 51209466406, 180 partenze): contatti prima del via `srv` −26%, `src` −19%, **`srvc` −37%** (441 → 279); rivali entro 15 s −2,7 punti (limite −3), oltre 30 s +1,5, anticipate +0,6. `srv` e `srvc` passano; va avanti `srvc`, con `srv` di riserva.
- **Tornare indietro** (giro 51209480240, 72 contatti in 30 regate, replica identica 72 su 72): risolti muovendo solo chi ha la colpa 100% a 10 e 15 s, 97% a 6 s. **Quasi ogni mossa va bene** (una singola dall'86 al 95%): i contatti sono coincidenze fragili. Ma lì il futuro era noto alla perfezione.
- **Prova onesta (`avanti.py`):** in regata intera, da 12 s dopo il via, ogni 2 s si corre 10 s avanti a passo grosso (1/20 s); giocatore previsto dritto, raffiche future non note; se due rivali si toccherebbero si cambia la mossa di uno (prima chi ha la colpa: ±20°, frenata, ±40°, per 5 s). Semi 218601-218610, venti 6, 10 e 14, con e senza.
- **Buona se:** contatti fra rivali dopo i 12 s almeno −40% (stima); arrivo non oltre +2%; zig-zag non oltre +10%; boe sbagliate senza peggioramento dimostrato. Solo dopo si guarda come farla stare nel tempo di calcolo.

### 9.12 `q` entra; correzioni del pezzo P dopo il secondo revisore (scritto prima delle misure)
- **`srq` contro `sr`** (giro 51209494927, 90 regate): contatti −2,6% [−10, +5], guardie a posto: `q` entra. Contro la 1.4.66 `srq` fa −16,5% [−23, −10].
- **`k`:** la prua tenuta durante il rinvio è quella dell'inizio; i 6 s non ripartono finché non si cambiano mure; fuori da `cede214` non resta la sua decisione vecchia.
- **`p`:** in avvicinamento le previsioni non superano i 4 nodi a cui la vela viene mollata.
- **Anteprima:** semi 218801-218860, solo partenze: `srq`, `srqvc`, `srqvck`, `srqvckp`. `k` entra se non peggiora i contatti prima del via oltre il 10% rispetto a `srqvc` (è una correzione); `p` solo se fa meglio di `srqvck`. Guardie del §9.8 contro `srq`.
- **Lasciato com'è, dichiarato:** dopo la strambata chi ha preso la precedenza può continuare a cedere più dei 5 s della regola 15 (prudente, può costare tempo).

### 9.13 Risultati di `k` e di «sempre avanti», e conferma finale (regola scritta prima di lanciarla)
- **Pezzo P** (giro 51223160108, 180 partenze per variante), contatti prima del via:

| variante | contatti prima del via | esito a rigore |
|---|---|---|
| `srq` | 466 | riferimento |
| `srqvc` | 287 (−38%) | **non passa**: pilota entro 15 s −4,4 punti (limite −3) |
| `srqvck` | 316 (−32%) | guardie a posto, ma +10,1% contro `srqvc` (limite 10%): **fuori di un soffio** |
| `srqvckp` | 324 | non meglio di `srqvck`: **`p` scartata** |

- **Eccezione dichiarata:** nessuna delle due passa a rigore. Le differenze stanno nel rumore (fascia di `k` da −5% a +28% sul totale), quindi si decide sulla conferma, non qui.
- **Conferma:** semi mai guardati 218901-219000, venti 6, 10 e 14, regate intere, varianti `0`, `srq`, `srqvc`, `srqvck`. Regola: `srq` entra se passa i criteri del §9.2 contro `0`. `srqvck` entra al suo posto se contro `srq` fa almeno −25% prima del via (estremo della fascia sotto zero) e passa le guardie del §9.8 e del §9.2; se non passa, si guarda `srqvc` con la stessa regola; se no resta `srq`.
- **«Sempre avanti»** (giro 51220330713, 30 regate a coppie): contatti fra rivali da 12 s in poi 60 → 6, **−90%** [−98, −80]; alle boe 40 → 3; zig-zag +1,2%, arrivo +0,7%, boe sbagliate 8 regate e 8. **Tutte le soglie passano.** Trova in media 4,8 contatti a regata e ne risolve 4,6.
- **Il costo:** sul PC di Ale 10 s avanti costano circa 1 s di calcolo e lo stato circa 150 ms: così com'è, ogni 2 s, la pagina andrebbe a scatti. Il peso dello stato è quasi tutto moviola e rotta (70 mila oggetti su 82 mila).

### 9.14 «Sempre avanti» in versione economica (scritta prima delle misure)
- **Modo `e`:** passo 1/10 s, uno sguardo di 10 s ogni 3 s (sul PC di Ale circa il 24% del tempo di calcolo, 7,2 ms a passo misurati, spezzettato nei fotogrammi; la prima stima, 17%, era sbagliata). La mossa parte solo quando il calcolo sarebbe davvero finito: 1,7 s per lo sguardo e 0,85 s per ogni tentativo.
- **Modo `v`:** lo stesso, già da 170 s prima del via.
- **Semi** mai guardati 218621-218630, venti 6, 10 e 14, base `srq`, a coppie con `no`.
- **`e` buona se** i contatti fra rivali da 12 s in poi calano almeno del 40% e passano le guardie del §9.11. **`v` buona se** in più quelli prima del via calano almeno del 25%, le partenze anticipate non salgono oltre 2 punti, chi parte entro 15 s non scende oltre 3 punti e chi parte oltre 30 s non sale oltre 3 punti.
- **Se passa:** si costruisce nel gioco con una copia della sola gara (10 mila oggetti), non dello stato intero.

### 9.15 «Sempre avanti» costruita nel gioco, spenta (`js/fantasmi.js`, lettera `a`; soglie scritte prima delle misure)
- **Cos'è:** una copia della sola gara avanza di 1 passo da 1/10 s a fotogramma (2 durante i tentativi), fino a 10 s avanti, ogni 3 s, da 12 s dopo il via. Senza giuria, suoni, messaggi, record e registratore. Solo Fiocco, 24 barche, «guardano tutte».
- **Col giocatore di mezzo non aiuta:** se il primo contatto previsto è col giocatore, non si tocca niente; una mossa che ne farebbe nascere uno col giocatore si scarta.
- **Già controllato** (seme 218601, vento 10, 45 s dopo il via, un solo caso): con la copia che gira ma senza applicare le mosse, la gara vera resta identica al bit.
- **Tempo per fotogramma sul PC di Ale** (senza il disegno, stesso caso, due prove insieme): mediana 2,9 → 3,9 ms, 90° percentile 4 → 11 ms, 99° 9 → 18 ms.
- **Prova:** `srqa` contro `srq`, semi mai guardati 219101-219130, venti 6, 10 e 14, regate intere. **Passa se** i contatti dopo i primi 60 s (boa, poppa, bolina e resto) calano almeno del 40%, con tutte le guardie del §9.2. Se passa: conferma su altri 100 semi, con quello che sarà entrato di P.
- **Alleggerimento dei conti** (`sim214`, `distScafi`): si salta la distanza fra gli scafi quando non può essere il minimo; stesso risultato al bit sul caso provato.

### 9.16 Dopo il terzo revisore: `js/fantasmi.js` corretto (scritto prima delle misure)
- Il giro 51241944715 (§9.15) è stato **annullato prima di dare numeri**: misurava la versione con i difetti qui sotto.
- **Difetto più serio:** durante la mossa il rivale non guardava più chi doveva evitare, giocatore compreso. Ora la mossa finisce appena il giocatore è entro 30 m, e il rivale torna alla guida normale.
- **Altri corretti:** la prua si fissa quando la mossa comincia (prima era quella di qualche secondo prima); non comincia se la barca ha cambiato lato o mure o sta virando; non dura oltre i 10 s provati; non si sceglie chi ha già una mossa in corso; la frenata si annuncia; si scarta la mossa che fa sbagliare una boa; nella copia c'è la barca del comitato; al più 3 passi per fotogramma; un errore nella copia spegne l'aiuto, non il gioco.
- **Dichiarato:** la copia conosce il prossimo salto di vento e la durata delle raffiche già in acqua. Del giocatore niente di nascosto.
- **Prova 1, risultato:** `srqa` contro `srq`, semi mai guardati 219201-219230, stesse soglie del §9.15.
- **Prova 2, identità:** variante `m` (la copia gira, la mossa non si applica) contro `srq`, semi 219231-219236, 18 regate intere: **18 su 18 identiche**, altrimenti ci si ferma.

### 9.17 Conferma finale: entra `srqvck` (1.4.67)
- **Giro 51228281465** (semi 218901-219000, 1.200 regate). `srq` contro la 1.4.66: contatti −15,6% [−20, −11], regola 10 in poppa −76,5%, guardie a posto: **S passa**.
- **`srqvck` contro `srq`:** contatti prima del via 692 → 465 (−33%; ultimo minuto [−48, −29], prima di −60 s [−35, −2]). Guardie: il pilota entro 15 s fa **−3,0 punti, esattamente il limite**; le altre passano. Per la regola del §9.13 **entra**. `srqvc` avrebbe fatto −26%, con il pilota a −1,7.
- Tutto insieme contro la 1.4.66: **−25,7%** [−31,5, −19,3]. Le boe non cambiano (483 → 478).
- **Copia fantasma, identità** (giro 51243033403): con la copia che gira e le mosse non applicate, 18 regate intere su 18 identiche.

### 9.18 «Sempre avanti»: risultati e conferma (regola scritta prima di lanciarla)
- **Economica, fuori dal gioco** (giro 51228607416, 30 regate a coppie): modo `e` contatti dopo 12 s 68 → 34, **−50%** [−74, −12], guardie a posto: **passa**. Modo `v` (anche prima del via): contatti prima del via −45%, ma zig-zag **+12,1%** (limite 10%) e contatti col pilota 17 → 27: **non passa**, si resta a dopo il via.
- **Costruita nel gioco** (`srqa` contro `srq`, giro 51243048413, 90 regate): contatti dopo i primi 60 s 224 → 105, **−53%**; alla boa 156 → 63, −60% [−72, −41]; in tutto −24% [−31, −17]; zig-zag +0,3%, arrivo +0,2%, scuffie 0 → 2, boe sbagliate 32 → 29 regate, col pilota 51 → 43. **Passa.**
- **Il costo si vede:** calcolo a passo 0,95 → 1,56 ms sui computer di GitHub. Sul PC di Ale, senza scheda video e col disegno (un caso solo, 14 s): fotogramma tipico Chromium 50 → 67 ms, Firefox 50 → 67 ms. Con la scheda video non è misurato. **Rimedio:** se i fotogrammi durano in media più di 25 ms la copia non parte; nelle misure (1/60 s) non cambia niente.
- **Conferma:** semi mai guardati 219301-219400, venti 6, 10 e 14, `srqvcka` contro `srqvck`. **Entra (1.4.68) se** i contatti dopo i primi 60 s fanno almeno −40% (stima), il totale ha la fascia tutta sotto zero e passano le guardie del §9.2.

### 9.19 La Deriva con 24 barche (Ale, 23 dic: «poi prova anche sulla Deriva»; soglie scritte prima delle misure)
- **Riferimento:** la Deriva della 1.4.67, 24 barche, «guardano tutte» (guida `vhsoy`, senza aiuto alla frenata e senza i pezzi prima del via).
- **Varianti:** `ad` «sempre avanti» (la stessa del Fiocco, in più scarta la mossa che fa scuffiare la barca), `t` la strambata per cedere, `adt` tutte e due.
- **Anteprima:** semi mai guardati 219501-219530, venti 6, 10 e 14, regate intere, 3 minuti di preparazione.
- **`ad` passa se** i contatti dopo i primi 60 s calano almeno del 40%; **`t` passa se** la regola 10 in poppa cala almeno del 25% e i contatti in tutto non salgono. **`adt`** va avanti al posto di `ad` solo se ha meno contatti in tutto e passa le guardie.
- **Guardie** (§9.2), con attenzione alle **scuffie**: al più 5 in più su 90 regate, che è dove cadde il pacchetto della 216.
- Chi passa va alla conferma su 100 semi mai guardati.

### 9.20 Il freno per i computer lenti (`b.patch`)
- La copia non parte se i fotogrammi durano in media più di 25 ms. Controllo: a 1/60 s le regate devono restare identiche a quelle della conferma del §9.18 (semi 219301-219302, 6 regate su 6).

### 9.21 Dopo il quarto revisore: codice definitivo e conferma rifatta (scritto prima di leggere quella del §9.18)
- **Corretto (`f.patch`):** la mossa finisce anche per chi si sta allontanando dopo un contatto o fa i giri di penalità; il freno ha due soglie (si ferma sopra 25 ms, riparte sotto 20); un errore nella copia si vede nella console.
- **Dichiarato:** vicino all'angolo morto la prua annunciata può essere più stretta di quella tenuta; sotto circa 40 fotogrammi al secondo l'aiuto non c'è; il pilota delle misure annuncia la sua rotta ai rivali, una persona no.
- **La conferma del §9.18 vale per il codice di prima.** Quella che decide è questa: semi mai guardati **219601-219700**, venti 6, 10 e 14, `srqvcka` con `f.patch` contro `srqvck`, stesse soglie del §9.18.

### 9.22 Quante barche col Fiocco: 24, 20, 18 o 16? (Ale, 23 dic: «se con 20 c'è un salto significativo scegliamo 20»; scritto prima delle misure)
- **Prova:** tutti i pezzi accesi a ogni numero di barche (`srqvckan`, `f.patch`), semi mai guardati 219701-219730, venti 6, 10 e 14, regate intere, stessi semi per tutti.
- **Metro:** contatti fra rivali **per rivale** a regata. In tutto calerebbero comunque, perché le barche sono meno.
- **Salto significativo:** almeno −25% per rivale contro 24 barche, con la fascia al 95% tutta sotto zero. Se 20 lo fa, si propone 20. Se lo fanno solo 18 o 16, lo si dice ad Ale coi numeri.
- **Da sapere:** oggi nel menù ci sono 16 e 24, non 18 e 20: andrebbero aggiunti. I pezzi della 1.4.66 e 1.4.67 nel gioco sono accesi solo a 24: per un altro numero serve la conferma a quel numero.

### 9.23 Regola aggiornata: il numero più alto che resta pulito, per tutte e due le barche (Ale, 23 dic; scritto prima di leggere le misure del §9.22)
- Ale: «Da 6 è già un salto enorme 18 barche… vorrei avere per entrambe le barche il numero più alto». Quindi si parte da 24 e si scende **solo se serve**, un gradino alla volta: 24, 20, 18, 16.
- **Pulita** (scelta nostra): contatti fra rivali per rivale a regata al più **1,5 volte** quelli delle regate a 6 barche con la guida di oggi, stessi semi e venti. Vale il numero più alto che ci sta; se nessuno ci sta, si portano i numeri ad Ale.
- Il salto del 25% del §9.22 resta come informazione, non decide più.
- **Riferimento a 6 barche:** semi 219701-219730, venti 6, 10 e 14, Fiocco e Deriva, guida di oggi.

### 9.24 «Sempre avanti» NON passa la conferma: più contatti col giocatore (scritto prima delle misure del rimedio)
- **Conferma del Fiocco** (giro 51255702038, 300 regate, codice `a.patch`): contatti fra rivali dopo i primi 60 s 693 → 369, −47%; alla boa −51%; in tutto −25,5% [−30, −21]. **Ma i contatti col pilota salgono da 175 a 209, +19,4% [+5, +38]: guardia fallita (limite +10%), non entra.** Colpe del pilota 96 → 109 (+13,5%). L'anteprima su 90 regate (51 → 43) non l'aveva visto.
- **Dove:** alla boa 54 → 82; per regola 16 6 → 21, regola 10 51 → 75; colpa del rivale 44 → 65, del pilota 49 → 62.
- **Ipotesi:** la mossa si interrompe a 30 m dal giocatore e il rivale torna sulla sua rotta cambiando prua vicino a lui.
- **Rimedio `l`:** niente mosse a un rivale con il giocatore entro 60 m; si scarta la mossa che nella copia lo porta entro 30 m dal giocatore.
- **Il giro 51262787959 (§9.21) è stato fermato**: misurava il codice che si sta cambiando. Aveva finito 73 regate a coppie: contatti fra rivali −21%, alla boa −51%, col pilota 39 → 37. L'aumento del 19% lì non si vede, ma sono poche regate: non lo smentisce e non si usa per decidere.
- **Scelta:** Fiocco, semi già visti 219301-219360, `srqvck`, `srqvcka`, `srqvckal` (`g.patch`), registrando se il rivale aveva una mossa negli ultimi secondi. `l` va avanti se i contatti col pilota sono al più +10% e quelli fra rivali dopo i primi 60 s calano almeno del 40%. Poi conferma su 100 semi **mai guardati**, dove la guardia sul pilota decide.

### 9.25 Deriva: risultato a 24 barche, e i pezzi prima del via (soglie scritte prima)
- **Giro 51262076647** (90 regate per variante), dopo i primi 60 s: `ad` 322 → 132 (**−59%**), scuffie 11 → 12; ma colpe del pilota 43 → 48 (+11,6%, limite 10%): **a rigore non passa**. `t` (strambata): regola 10 in poppa −81%, ma scuffie 11 → 26: **bocciata**. `adt`: scuffie 11 → 19: **bocciata**.
- **Tre contatti su quattro rimasti sono prima del via** (550 su 728). Variante `e`: i pezzi prima del via del Fiocco (voci 216 B4 e 218 P) anche alla Deriva, senza l'aiuto alla frenata.
- **Anteprima:** semi mai guardati 219801-219830, venti 6, 10 e 14, `srqvck`, `srqvckadl`, `srqvckadle`. `e` passa se i contatti prima del via calano almeno del 25% contro `srqvckadl`, con le guardie di partenza del §9.8 e scuffie al più +5; `adl` passa con le soglie del §9.19.

### 9.26 Quante barche: esito della regola del §9.23
- **Riferimento a 6 barche** (giro 51269019831, 90 regate per barca, guida di oggi), contatti fra rivali per rivale a regata: Fiocco 0,311 (limite 0,467), Deriva 0,347 (limite 0,520).
- **Fiocco** (giro 51267934649, 90 regate per numero, stessi semi, `srqvckan`): 24 barche **0,140**, 20 0,140, 18 0,113, 16 0,114. **A 24 è pulita: resta 24.** Dopo il via 0,076 contro 0,104 delle 6 barche; prima del via 0,064 contro 0,207.
- Scendere a 20 non toglie contatti in tutto (−0,2% [−17, +19]): meno dopo il via (−28%), di più prima (+33%).
- **Limite:** misurata con «sempre avanti» prima del rimedio `l`, che non è nel gioco: da ricontrollare col codice che entra. La sola 1.4.67 (giro 51255702038, altri semi) sta a 1333 / 300 / 23 = 0,193, sotto il limite anche lei. La misura non dice nulla dei contatti col giocatore.
- **Deriva a 24, solo indicazione** (giro 51262076647, altri semi): `ad` 728 / 90 / 23 = 0,352, sotto 0,520. Si decide col codice definitivo sugli stessi semi 219701-219730.

### 9.27 Il rimedio `l` non passa, e l'ipotesi del §9.24 era sbagliata (regole della prova nuova scritte prima di lanciarla)
- **Esito** (giro 51277307164, 180 regate a coppie, semi già visti 219301-219360), contro `srqvck`:

| | `a` senza rimedio | `l` col rimedio | soglia |
| --- | --- | --- | --- |
| Fra rivali, dopo i primi 60 s (425) | 226, −46,8% [−55, −37] | 297, **−30,1%** [−39, −20] | almeno −40% |
| Col pilota (116) | 138, **+19,0%** [+3, +40] | 124, +6,9% [−6, +23] | al più +10% |
| Colpe del pilota (66) | 75, +13,6% | 72, +9,1% | al più +10% |

- **Nessuna delle due passa.** `l` si abbandona: costa un terzo del guadagno.
- **L'ipotesi era sbagliata.** Dei 138 contatti col pilota di `a`, solo in 1 il rivale aveva una mossa nei 10 s prima e in 3 nei 20 s prima; dopo i primi 60 s, in 73 su 83 quel rivale non ne aveva mai avuta una. Il contatore funziona: fra rivali 35 contatti su 226 arrivano entro 5 s da una mossa.
- **Restano due spiegazioni:** (1) effetto indiretto: meno contatti, meno penalità, più rivali attorno al giocatore alle boe; (2) caso. Queste 180 regate sono una parte delle 300 della conferma: il +19% di qui **non** è una seconda prova.
- **Prova nuova:** semi **mai guardati 220001-220100**, venti 6, 10 e 14, `srqvck` contro `srqvcka` con `g.patch` (senza `l` è il codice definitivo del §9.21). In più `vic`: rivali entro 30 m e 10 m dal pilota, ogni mezzo secondo da 60 s dopo il via.
- **Entra solo se** passano tutte: (a) sui semi nuovi contatti e colpe del pilota al più +10%; (b) lo stesso **sommando la conferma fallita** (175 → 209 e 96 → 109), così non si riprova finché esce bene; (c) fra rivali dopo i primi 60 s almeno −40% e in tutto la fascia sotto zero; (d) le altre guardie del §9.2. Le 73 regate del giro fermato restano fuori, anche se erano favorevoli.
- **Se non passa,** `vic` dice perché: se i rivali vicini crescono quanto i contatti è affollamento, e si portano i numeri ad Ale; altrimenti si guardano le scene. Non si rilancia con altri semi.

### 9.28 Deriva: «sempre avanti» passa l'anteprima, i pezzi prima del via no per un decimo (prova nuova scritta prima di lanciarla)
- **Giro 51277321007** (90 regate per variante, semi 219801-219830), contro la 1.4.67 (`srqvck`):

| | `adl` | `adle` | soglia |
| --- | --- | --- | --- |
| Fra rivali, in tutto (932) | 757, −18,8% | 361, −61,3% | |
| Prima del via (551) | 551 | 151, **−72,6%** [−77, −68] | almeno −25% |
| Dopo i primi 60 s (331) | 159, **−52,0%** [−62, −40] | 170, −48,6% | almeno −40% |
| Scuffie (15) | 19 | 15 | al più +5 |
| Col pilota (107) / colpe (50) | 115 / 52 (+4,0%) | 63 / 31 | al più +10% |
| Rivali sulla linea entro 15 s | uguale | **−3,1 punti** | al più −3 |
| Oltre 30 s / anticipate | uguale | +1,3 / −1,2 punti | +3 / +2 |

- **`adl` passa** e va alla conferma. **`e` a rigore non passa**: la guardia dei 15 s è superata di un decimo di punto. La soglia resta −3.
- **Prova sulle sole partenze** (fino a 30 s dopo il via): `e` è fatto di tre pezzi, la guida nuova in arrivo e in attesa (sempre), `v` (aspetta a cambiare mure, fino a 6 s) e `c` (guida nuova in avvicinamento). Varianti `srqvcke` (tutto), `srqcke` (senza `v`), `srqvke` (senza `c`), `srqke` (senza tutti e due) contro `srqvck`. Semi mai guardati 220101-220160, venti 6, 10 e 14: 180 partenze per variante.
- **Si sceglie** quella con meno contatti prima del via fra quelle che calano almeno del 25% e passano **tutte** le guardie del §9.8. Se nessuna passa, si conferma `adl` da solo.
- **Poi la conferma** in regate intere su 100 semi mai guardati (220201-220300), dove le guardie decidono: né questa prova né l'anteprima bastano per entrare.

### 9.29 Fiocco: «sempre avanti» passa la conferma, entra nella 1.4.68
- **Giro 51309751239** (semi mai guardati 220001-220100, 300 regate a coppie, regole del §9.27): **(a)** contatti col pilota 189 → 164, −13,2% [−27, +2], colpe 95 → 79; **(b)** sommando la conferma fallita +2,5% e −1,6%; **(c)** fra rivali dopo i primi 60 s 703 → 369, **−47,5%** [−53, −41], alla boa −51,8%, in tutto 1344 → 983, **−26,9%** [−30, −23]. **Passano tutte.**
- **Perché il +19% di prima:** con ogni probabilità caso. I rivali entro 30 m dal pilota non crescono (−1,0% [−4, +2]), quindi l'affollamento non c'è, e sui semi nuovi il segno è opposto.
- **Guardie:** zig-zag −1,8%, arrivo −0,3%, regate con boe sbagliate 108 → 104 (boe sbagliate 482 → 561, fascia [−13, +61]: non dimostrato), scuffie 7 → 10.
- **Una guardia non è rispettata, ed era nota:** il §6 chiede al più +20% di tempo di calcolo per passo; qui è 0,99 → 1,63 ms, **+65%**. È la scelta dichiarata al §9.18: al suo posto c'è il freno, che spegne l'aiuto se i fotogrammi durano in media più di 25 ms.

### 9.30 Deriva: quali pezzi prima del via, e conferma (regole scritte prima di lanciarla)
- **Giro 51313857919** (180 partenze per variante, semi 220101-220160), contatti fra rivali prima del via contro `srqvck` (1131):

| | prima del via | entro 15 s | oltre 30 s | anticipate | pilota entro 15 s | scuffie (6) |
| --- | --- | --- | --- | --- | --- | --- |
| `srqvcke`, tutto | 365, **−67,7%** | −1,5 | +1,4 | −0,6 | −1,1 | 11 |
| `srqcke` | 369, −67,4% | −2,5 | +2,7 | +0,3 | −0,6 | 6 |
| `srqvke` | 546, −51,7% | −0,4 | −0,4 | −0,2 | +2,8 | 5 |
| `srqke` | 667, −41,0% | −2,0 | +0,7 | +0,6 | **−6,1** | 9 |

- **Per la regola del §9.28 va avanti `srqvcke`:** ha meno contatti e passa tutte le guardie del §9.8. Il −3,1 dell'anteprima qui è −1,5 [−3,5, +0,5]: è vicino al limite, decide la conferma. Le scuffie non erano fra quelle guardie: 6 → 11, da guardare.
- **Conferma:** semi mai guardati 220201-220300, venti 6, 10 e 14, regate intere, `srqvck`, `srqvckadl`, `srqvckadle`.
- **`srqvckadle` entra se** contro `srqvck`: prima del via almeno −25%; dopo i primi 60 s almeno −40%; in tutto la fascia sotto zero; partenze come al §9.8 (−3, +3, +2, −3 punti); contatti e colpe del pilota al più +10%; zig-zag al più +10%; arrivo al più +2%; boe sbagliate senza peggioramento dimostrato; **scuffie al più +10 su 300 regate** (scelta nostra, più stretta del +5 su 90 dell'anteprima). **Se cade su una guardia,** si guarda `srqvckadl` da solo con le stesse regole, tolte quelle di partenza che lì non cambiano. Non si rilancia con altri semi.
- **Poi** il numero di barche (§9.23) sui semi 219701-219730 col codice che entra.

### 9.31 Deriva: la conferma passa, entra nella 1.4.69
- **Giro 51330648432** (semi mai guardati 220201-220300, 300 regate per variante, regole del §9.30), `srqvckadle` contro `srqvck`: prima del via 1898 → 560, **−70,5%** (almeno −25); dopo i primi 60 s 1073 → 544, **−49,3%** (almeno −40); in tutto 3114 → 1212, **−61,1%** [−64, −58]. Rivali entro 15 s −2,0 punti (limite −3), oltre 30 s +0,8, anticipate −0,6, pilota entro 15 s +4,3. Col pilota 368 → 169, colpe 187 → 93. Scuffie 78 → 68 (limite +10). Zig-zag −1,3%, arrivo +0,1%, regate con boe sbagliate 83 → 89 (non dimostrato). **Passa tutto.**
- **Il sospetto sulle scuffie** (6 → 11 al §9.30) non si conferma: prima del via 9 → 11, in tutto calano.
- **Tempo di calcolo:** 0,78 → 1,38 ms per passo, +77%: come nel Fiocco, oltre il +20% del §6, col freno al suo posto (§9.18).
- **Revisore** (prima della versione): nessun difetto che blocchi. Corretti: `AV_LARGO` vale solo per la Deriva (`largo218`), lo strumento scrive sempre tutte le costanti, collaudo aggiornato. **Dichiarato:** una mossa da 20 o 40 gradi in poppa può anche far strambare; è nel codice misurato, non si cambia.
- **Freno:** sul PC di Ale (21 ms) «sempre avanti» non ripartiva più (oss. 189). Soglie da 25/20 a **30/25 ms**, ipotesi nostre. Nelle misure (1/60 s) non cambia niente; quanto toglie a 21 ms non è misurato.
- **Controlli prima di pubblicare** (scritti ora): codice della versione identico al misurato (Deriva `srqvckadle`, Fiocco `srqvcka`); identici alla 1.4.68 Fiocco 24 «tutte» e «di oggi», Fiocco 16 «tutte», Deriva 24 «di oggi», Deriva 16 «tutte»; collaudi della flotta e di «sempre avanti» in Chromium e Firefox.

### 9.32 Contatti e ritardi prima del via nel Fiocco (oss. 189-190): prima la causa (scritto prima di contare)
- **Misura:** `causa_via.py`, codice della 1.4.69 (`srqvcka`), semi 219301-219360 (già visti: servono a capire, non a decidere), venti 6, 10 e 14: 180 partenze. Legge soltanto; controllo: contatti e tagli identici a `misura_218.py` sugli stessi semi.
- **Contatti:** per ognuno una causa sola, la prima che vale: penalità o stacco in corso; cambio di mure negli ultimi 10 s; colpevole a vele mollate; cedeva proprio a quella da almeno 5 s; cedeva a un'altra; non cedeva a nessuno.
- **Ritardi:** per chi taglia oltre 30 s, dove va il tempo dal via al taglio (cede, ferma, in moto, anticipata, giri).
- **Regola:** il rimedio si scrive sulla causa più grossa. L'ipotesi dell'oss. 189 («cede a un'altra barca») vale solo se copre almeno un quarto dei contatti prima del via; altrimenti si lascia e si segue il conteggio.

### 9.33 Le cause contate, e tre rimedi (soglie scritte prima delle prove)
- **Giri 51380944090 (180 partenze) e 51384107121 (60, stessi semi):** lo strumento non cambia la gara (18 e 60 partenze confrontate, tutte uguali).
- **Contatti fra rivali prima del via, 329,** una causa sola: cedeva a un'altra 105 (32%); il colpevole aveva cambiato mure 75 (23%); non cedeva a nessuno 60 (18%); cedeva già a quella da almeno 5 s 48 (15%); penalità o stacco 15; a vele mollate 14; l'altra aveva cambiato mure 12.
- **L'ipotesi dell'oss. 189 supera il quarto fissato, ma spiega solo una parte.** 163 contatti nascono con la guida nuova, che guarda già tutte le barche: in 151 di questi, nei 10 s prima, a volte o sempre non c'era **nessuna rotta permessa**. Lì non sbaglia barca: se ne accorge quando è già chiusa. Con la guida vecchia, in 95 su 166 non cedeva a nessuno.
- **Partenze oltre 30 s: 688 su 4140 (16,6%;** a 6 nodi 23,8%). Una causa sola: lanciate dopo ma cedono per oltre 10 s 247 (36%); **partite in anticipo 215 (31%)**, e il 69% di chi anticipa ritarda; **lanciate appena si apre la finestra, a 28-30 s, 182 (26%)**: erano già lontane; altro 44.
- **Nel codice:** chi anticipa punta il **centro della linea**, 20 m dietro, anche da 100 m di lato. E la propria partenza si prova solo da 30 s dal via.
- **Rimedi, solo Fiocco a 24 barche (`x.patch`, spenti nel gioco):**
  - `w`: la propria partenza si prova da 45 s dal via (quando comincia l'avvicinamento);
  - `o`: chi ha anticipato torna dietro la linea nel punto più vicino;
  - `g`: «sempre avanti» anche prima del via, da 10 s dopo l'inizio della preparazione; si scarta la mossa che fa anticipare. Il modo `v` del §9.18 era caduto su zig-zag (+12,1%, limite 10%) e contatti col pilota (17 → 27 in 30 regate), ma non aveva ancora il divieto di muoversi vicino al giocatore né i pezzi `v`, `c`, `k`.
- **Anteprima:** semi mai guardati 220301-220360, venti 6, 10 e 14, fino a 30 s dopo il via, contro `srqvcka` (1.4.69): `srqvckaw`, `srqvckao`, `srqvckawo`, `srqvckag`, `srqvckawog`.
- **`w`, `o`, `wo` passano se** oltre 30 s calano di almeno **3 punti** e i contatti fra rivali, in tutto fino a 30 s dopo il via, non salgono oltre il 5%.
- **`g`, `wog` passano se** i contatti fra rivali prima del via calano almeno del **25%** e oltre 30 s **non salgono** (al più +0,5 punti). È il limite sui ritardi che mancava.
- **Guardie per tutte:** entro 15 s al più −1 punto; anticipate al più +1 punto; pilota entro 15 s al più −3 punti; contatti e colpe del pilota al più +10%; zig-zag al più +10%; scuffie al più +5.
- **Si sceglie** `wog` se passa tutte e due le regole; se no, il pezzo o la coppia che passa con meno ritardi. Poi conferma in regate intere su 100 semi mai guardati. Il tempo di calcolo si riporta: `g` lo aumenta prima del via.
- **Prova di funzionamento** (una partenza, PC di Ale, prima dell'anteprima): coi pezzi spenti identica al gioco; calcolo per passo 4,7 ms senza `g`, **11,6 ms con `g`**. Se `g` passa, va alleggerito prima di entrare.

### 9.34 Anteprima dei tre rimedi: i ritardi non calano, i contatti sì (e copia più leggera, regole scritte prima)
- **Giro 51386164162** (180 partenze per variante, semi 220301-220360), contro `srqvcka`:

| | prima del via (306) | oltre 30 s (17,4%) | entro 15 s | colpe del pilota (23) | esito |
| --- | --- | --- | --- | --- | --- |
| `w` | 308, +0,7% | +1,8 punti | −0,1 | 27, +17,4% | **non passa** |
| `o` | 306, uguale | +0,1 | +0,4 | 23 | **non passa** |
| `wo` | 308, +0,7% | +2,1 | −0,1 | 27, +17,4% | **non passa** |
| `g` | **165, −46,1%** [−55, −36] | +0,5 | +0,3 | 26, **+13,0%** [−21, +63] | **non passa**, solo per le colpe del pilota |
| `wog` | 170, −44,4% | +0,7 | −0,1 | 27, +17,4% | **non passa** |

- **I ritardi restano com'erano.** `w` e `o` si abbandonano: lanciarsi prima non basta a chi poi deve cedere, e il rientro più vicino non fa tagliare entro 30 s (di quanto accorci il rientro non è misurato: la prova finisce a 30 s). Resta la causa più grossa, chi cede dopo il lancio (36%), non ancora provata.
- **`g`, eccezione dichiarata:** a rigore non passa. Le colpe del pilota sono 3 in più su 23, i contatti col pilota calano (40 → 37), zig-zag −0,7%, anticipate +0,2. La soglia **non cambia**; con così pochi casi quella guardia si decide sulla conferma, in regate intere e su semi mai guardati. Se cade anche lì, `g` si abbandona.
- **Il calcolo raddoppia:** 1,88 → 4,29 ms per passo. Due modi più leggeri (`y.patch`): `h` nella copia non rifà il tempo per arrivare alla linea, tiene quello già calcolato dalla gara; `j` fa un terzo dei conti a turno.
- **Prova:** semi già visti 219301-219320, venti 6, 10 e 14, solo partenze: `srqvcka`, `srqvckag`, `srqvckagh`, `srqvckagj`, `srqvckaghj`. Va alla conferma la variante **più leggera** che tiene i contatti prima del via al più a +10% di `srqvckag` e almeno −25% contro `srqvcka`.
- **Conferma** (semi mai guardati 220401-220500, venti 6, 10 e 14, regate intere) contro `srqvcka`. **Entra se:** contatti fra rivali prima del via almeno −25%, in tutto la fascia sotto zero; oltre 30 s al più +0,5 punti, entro 15 s al più −1, anticipate al più +1, pilota entro 15 s al più −3; contatti e colpe del pilota al più +10%; zig-zag al più +10%; arrivo al più +2%; scuffie al più +10; boe sbagliate senza peggioramento dimostrato. Non si rilancia con altri semi.
- **Esito della copia leggera** (giro 51400613464, 60 partenze), contatti prima del via contro `srqvcka` (97) e ms per passo (1,60): `g` 55 e 3,81; `gh` 57 e 3,68; `gj` 59 e 3,14; **`ghj` 56 (−42,3%; +1,8% contro `g`) e 3,06**. Per la regola va alla conferma `srqvckaghj`.
- **Segno sgradito, da prima della conferma:** su queste 60 partenze oltre 30 s salgono di 0,9 punti [+0,0, +2,0] (limite +0,5) e anche entro 15 s esce dal limite. Nell'anteprima, 180 partenze, `g` faceva +0,5 e +0,3. Può cadere lì.

### 9.35 «Sempre avanti» prima del via passa la conferma, entra nella 1.4.71
- **Giro 51403879515** (300 regate a coppie, regole del §9.34), `srqvckaghj` contro `srqvcka`: prima del via 500 → 319, **−36,2%** [−43, −28]; in tutto 951 → 786, −17,4% [−24, −10]; oltre 30 s −0,0 punti, entro 15 s +0,4, anticipate +0,3, pilota entro 15 s +2,0; contatti col pilota 181 → 174, colpe 102 → 84 (l'eccezione dichiarata del §9.34 si scioglie qui); zig-zag −0,2%, arrivo −0,25%, scuffie 5 → 1. **Passa tutto.**
- **Non migliora:** primi 30 s dopo il via 451 → 467; alle boe 214 → 250, boe sbagliate 478 → 592: aumenti non dimostrati, ma è la seconda conferma in cui le boe sbagliate salgono (§9.29: 482 → 561). Da tenere d'occhio nella 211.
- **Controlli prima di pubblicare (scritti ora):** codice della versione identico al misurato (`srqvckag` con `v1.4.71.patch`, semi 220401-220404, 12 regate su 12); identici alla 1.4.70 Fiocco 24 «di oggi», Fiocco 16 «tutte» e Deriva 24 «tutte»; `collaudo_avanti.py` e collaudo della flotta in Chromium e Firefox; revisore.
- **Esito dei controlli:** codice della versione identico al misurato 12 su 12 (giro 51433043437; il primo, 51429150687, era fallito per un difetto dello strumento, senza misurare); fuori dal caso 36 su 36 identiche (51429156059); collaudi verdi in Chromium e Firefox (51429162077); revisore: niente che blocchi, due frasi del CHANGELOG corrette.

### 9.36 Chi parte in anticipo e non torna indietro (oss. 192): regole scritte prima della prova
- **Causa probabile:** in `cede214` chi deve cedere e vuole tornare sull'altra mura misura gli scarti dalla bolina stretta, quindi si allontana dalla linea finché ha una barca accanto.
- **Rimedio** (`i.patch`, sopra la 1.4.71, lettera `i`): chi è partito in anticipo e deve scendere (rotta voluta a più di 90° dal vento) misura gli scarti dalla sua rotta di ritorno, girata sulle mure che ha. Una riga, nessuna costante nuova oltre ai 90° (ipotesi nostra). Resta l'obbligo di cedere. Vale dove valgono i pezzi prima del via della 218 (Fiocco e Deriva a 24, «guardano tutte»); si prova prima sul Fiocco.
- **Metro:** `causa_via.py`, secondi «anticipata» di ogni rivale fino a 90 s dal via: quante restano dalla parte sbagliata oltre 30, 60 e 90 s. Il metro è lo stato della regola (`b.ocs`), non la guida che si cambia.
- **Anteprima:** 180 partenze (semi mai guardati 221301-221360, venti 6, 10 e 14), `srqvckagi` contro `srqvckag`. **Va alla conferma se:** oltre 30 s dalla parte sbagliata almeno −30%, e oltre 60 s non di più; contatti fra rivali fino a 90 s dal via al più +5%; tagliano dopo 30 s al più +0,3 punti; entro 15 s al più −1; anticipate al più +1; colpe del pilota al più +10%. **Non vale** se la base ha meno di 60 casi oltre 30 s.
- **Conferma:** regate intere, semi mai guardati 221401-221500, tutte le guardie del §9.34 più quella sul rientro (almeno −20%, fascia sotto zero). Non si rilancia con altri semi.
- **Esito dell'anteprima: passa** (giro 51436587642, 180 partenze). Dalla parte sbagliata oltre 30 s 121 → 32 (**−73,6%** [−82, −66]), oltre 60 s 42 → 3, oltre 85 s 6 → 0. Contatti fra rivali fino a 90 s 210 → 211, tagliano dopo 30 s 18,4% → 18,4%, entro 15 s −0,1 punti, anticipate uguali, colpe del pilota 20 → 20, zig-zag +2,1%.
- **Segno sgradito:** le barche tornano prima dietro la linea, ma **i ritardi non calano**: chi rientra riparte comunque dopo i 30 s. Corregge un difetto che si vede (Verde, oss. 192), non la percentuale dei ritardi.
- **Conferma, precisata prima di lanciarla:** il guadagno chiesto è solo quello del rientro (almeno −20%, fascia sotto zero, base con almeno 60 casi; oltre 60 s non di più). Il −25% prima del via del §9.34 riguardava un altro rimedio e qui non vale; al suo posto contatti fra rivali in tutto al più +5%. Restano: oltre 30 s al più +0,5 punti, entro 15 s −1, anticipate +1, pilota entro 15 s −3, contatti e colpe del pilota +10%, zig-zag +10%, arrivo +2%, scuffie +10, boe sbagliate senza peggioramento dimostrato.
- **Esito della conferma: passa** (giro 51441557591, 300 regate a coppie, 0 errori). Dalla parte sbagliata oltre 30 s 193 → 45 (**−76,7%** [−83,5, −69,3]), oltre 60 s 82 → 6, oltre 85 s 43 → 0. **Metro diverso dall'anteprima, non dichiarato prima** (revisore): qui si contano tutti i secondi oltre la linea fino a 180 s, scuffiate comprese (campo `oc`); l'anteprima si fermava a 90 s o al taglio. I due gruppi di numeri non si confrontano fra loro; 85 s al posto dei 90 scritti nella regola è solo informazione. Arrivo e boe sbagliate non sono nel «PASSA» automatico: controllati a mano sulle regole. Contatti fra rivali in tutto 765 → 758, tagliano dopo 30 s 16,4% → 16,1% [−0,7, +0,1], entro 15 s uguali, anticipate uguali, pilota entro 15 s +1 punto, contatti col pilota 176 → 165, colpe 88 → 83, zig-zag +1,0%, scuffie 6 → 7, arrivo +0,04%.
- **Segni sgraditi:** boe sbagliate 585 → 647 (+10,6% [−12, +38]) e contatti nei primi 60 s 69 → 78 (+13% [0, +29], al limite: la fascia tocca lo zero): nessuno dei due ferma la prova. Le boe sbagliate salgono per la terza conferma di fila: vanno guardate a parte. I ritardi non calano in modo dimostrato.
- **Nel gioco (1.4.73, `v1.4.73.patch`):** la condizione è ristretta al caso misurato, Fiocco 24 «guardano tutte» (`p216()`); `i.patch` l'accendeva anche nella Deriva a 24, mai misurata per questo.
- **Controlli prima di pubblicare (scritti prima):** codice della versione identico al misurato (`srqvckagi`, semi 221401-221404, 12 su 12); fuori dal caso identico alla 1.4.72 (Fiocco 24 «di oggi», Fiocco 16 «tutte», Deriva 24 «tutte», semi 221411-221414, 36 su 36); `collaudo_avanti` (A5 nuovo, che sulla 1.4.72 fallisce) e flotta verdi in Chromium e Firefox; revisore indipendente.
- **Revisore indipendente:** niente che blocchi. Corrette le frasi sul metro e sui contatti dei primi 60 s. Resta da tenere a mente: se nessuna prua è libera `cede214` passa a `cedeAvv1b`, che parte ancora dalla bolina stretta (102 passi, 1,7 s, in una partenza forzata su due).
- **Esito dei controlli:** identica al misurato 12 su 12 (giro 51463335244); fuori dal caso 36 su 36 identiche (51463340214); `collaudo_avanti` e flotta verdi in Chromium e Firefox (51463345298).

### 9.37 Boe sbagliate del Fiocco a 24: la causa contata, e il rimedio (regole scritte prima delle regate di prova)
- **Conto** (giro 51497807786, `causa_boe.py` e `leggi_boe.py`, codice della 1.4.73): le 106 regate della conferma del §9.36 con almeno una boa sbagliata, rigiocate, tutte identiche. 647 passaggi sbagliati, 174 episodi (una barca su un lato).
- **Dove:** al **disimpegno 583 su 647 (90%)**; alla boa di bolina 64. **38 barche ripetono lo stesso giro 5 volte o più e fanno il 72% del totale**: per questo il numero ballava tanto da una conferma all'altra. 24 barche il lato non lo finiscono mai.
- **Perché:** al disimpegno 110 episodi su 111 cominciano con la barca scesa **sotto** la boa, 99 dopo aver ceduto o fatto una mossa nei 20 s prima. Da lì `targetOf` punta subito il punto sopra la boa, che è controvento: la barca bordeggia e la passa a sinistra, cioè dal lato sbagliato. Il punto da cui riprovare è troppo vicino alla boa, e il giro ricomincia uguale. Alla boa di bolina una regola contro questo c'era (`sopraDaSinistra`), qui no.
- **Rimedio `b`** (`d.patch`, `DIS218`, solo Fiocco 24 «guardano tutte»): chi è sotto la boa, e risalendo la lascerebbe dalla parte sbagliata, va prima a destra finché con un bordo solo passa 7 m sopra. Chi è ancora a sinistra e non è sceso, prima scende. Ipotesi nostre: 5 gradi per lo scarroccio, 7 m sopra la boa, 8 sotto.
- **Revisore indipendente** (prima delle regate, chiesto da Ale): nel rimedio niente che blocchi, ma una regressione (chi risale mentre cerca il punto a destra passava la boa dal lato sbagliato) e il punto a destra troppo vicino alla boa di bolina: corretti. Nel lettore due difetti che avrebbero falsato il verdetto: regole che passavano con zero casi, e le barche che non finiscono il lato contate con 0 errori: corretti, e provati con sette file di dati finti (uno buono passa, sei rotti no).
- **Scena costruita** (`scena_boe.py`, una barca sola, 26 partenze per vento, comprese quelle del revisore), rimedio corretto: a 6 nodi le partenze che sbagliano o non girano entro 90 s passano da **14 a 2 su 26**; a 10 nodi col rimedio 2 su 26. Sono le due che partono 2 m sopra la boa e 3 a sinistra: a 6 nodi sbagliano anche oggi, ma **col rimedio ci mettono di più** (oltre 90 s contro 81 e 88).
- **Anteprima:** semi mai guardati 221501-221530, venti 6, 10 e 14, regate intere (90), `srqvckagib` contro `srqvckagi`. **Conferma:** 221601-221700, 300 regate. Non si rilancia con altri semi.
- **Regole** (`leggi_dis.py`): tutte le regate a coppie e senza errori; base con almeno 100 boe sbagliate, 50 al disimpegno; boe sbagliate almeno −50% con la fascia sotto zero; al disimpegno almeno −70%, e i rivali che lì sbagliano almeno −50%; rivali fermi su quel lato oltre 120 s non di più; boa di bolina senza peggioramento dimostrato e al più +50%; contatti fra rivali al più +5%, e vicino alle boe (40 m) senza peggioramento dimostrato; contatti e colpe del pilota al più +10%; zig-zag al più +10%; scuffie al più +5 (conferma +10); arrivati al più −0,5%; arrivo al più +2%.
- **Dichiarato:** le regole sono state scritte dopo aver letto 25 regate del conto, non tutte; col conto completo non sono cambiate. Dopo la revisione, e prima di qualunque regata di prova, sono state **strette**: numero minimo di casi, niente errori, contatti vicino alle boe.
- **Fuori da questo rimedio:** i 64 passaggi alla boa di bolina, quasi tutti uno per barca; e lo stesso difetto nella Deriva, con meno barche e con la guida «di oggi», dove il codice della boa è lo stesso (voce 211).
- **Anteprima di `b`** (giro 51505650005, 90 regate a coppie): **passa tutte e 15 le regole.** Boe sbagliate 226 → 26 (−88,5% [−93,5, −75,2]); al disimpegno **201 → 0**; rivali fermi lì oltre 120 s 36 → 9; bolina 25 → 26; contatti fra rivali 242 → 236, vicino alle boe 94 → 82, col pilota 51 → 43; colpe del pilota 30 → 28; zig-zag −2,6%; scuffie 0 → 1; arrivati 2043 → 2058; tempo d'arrivo −0,1%.
- **Conferma del revisore:** niente che blocchi. Due cose che restano: con 6 nodi, un principiante che bordeggia largo, il vento girato di 15° e una certa partenza, la boa si gira in 115 s invece dei 61 della prima stesura del rimedio; e con la partenza (−3, −2) si sbaglia ancora una volta. Il rimedio **non si ritocca** fra anteprima e conferma. Corretto solo il lettore: la regola sulla bolina passava anche con base zero (ora base almeno 5; l'anteprima passa lo stesso).
- **Esito della conferma: passa tutte e 15 le regole** (giro 51520125270, 300 regate a coppie, 0 errori). Boe sbagliate 567 → 91 (−84,0% [−89,6, −72,4]); al disimpegno **475 → 0**; rivali fermi lì oltre 120 s 99 → 36; bolina 92 → 91; contatti fra rivali 828 → 780, vicino alle boe 277 → 234, col pilota 147 → 145; colpe del pilota 89 → 90; zig-zag −0,5%; scuffie 10 → 11; arrivati 6808 → 6832; arrivo +0,0%. **Entra nella 1.4.74.**
- **Controlli della versione:** `js/regate.js` uguale riga per riga alla copia misurata; Fiocco 24 «di oggi», Fiocco 16 «tutte» e Deriva 24 «tutte» identici alla 1.4.73, 36 regate intere su 36 (giro 51542543117, semi 221411-221414); `collaudo_avanti.py` verde in Chromium (tutto) e in Firefox (A5 e A6); A6 fallisce sulla 1.4.73.

### 9.38 Il momento di −45 s (oss. 191): causa contata, e l'avvicinamento scaglionato (regole scritte prima delle prove)
- **Conto** (300 regate della conferma del §9.36, codice della 1.4.73, che ha già «sempre avanti» prima del via): fra −60 e −40 s ci sono **91 contatti fra rivali**, contro 14-43 in ogni altra fascia di 20 s da −140 s in poi. Metà e metà: 42 fra −60 e −45, in attesa e in arrivo; **49 nei 5 s dopo i −45**, quando tutte lasciano insieme la zona d'attesa.
- **Riempire il buco della guida (da −60 a −45) non si riprova:** nella 216 la guida nuova fino a −45 (B2) toglieva i contatti ma peggiorava le partenze (anticipate del Fiocco 124 → 246), ed è il motivo dei −60 s.
- **Rimedio** (`u.patch`, solo Fiocco 24 «guardano tutte»): l'avvicinamento comincia fra −57 e −45 s, non per tutte a −45. `u`: prima chi è più vicino alla linea; `f`: prima chi è più lontano. I 12 s sono un'ipotesi nostra.
- **Anteprima:** semi mai guardati 221701-221760, venti 6, 10 e 14, fino a 30 s dopo il via (180 partenze), `srqvckagiu` e `srqvckagif` contro `srqvckagi`.
- **Passa se** (`leggi_via.py`): base di almeno 40 contatti fra −60 e −40 s; lì almeno −30%; prima del via almeno −10%; fra rivali in tutto non di più; oltre 30 s al più +0,5 punti; entro 15 s al più −1; anticipate al più +1; pilota entro 15 s al più −3; contatti e colpe del pilota al più +10%; zig-zag al più +10%; scuffie al più +5. Se passano tutte e due, quella con meno contatti prima del via. Poi conferma in regate intere su semi mai guardati.

### 9.39 I due verdetti diversi della giuria (regate del 23 dicembre): casi sul filo
- **Prova** (`verdetti_filo.py`, 375 riletture per contatto: vento da −2 a +2 gradi, una barca spostata fino a 10 cm, fine della scena anticipata fino a 0,2 s).
- **Marrone-Nera** (2000, −40,29 s): in gara Marrone 15, riletta Nera 16. Il colpevole cambia per **5 cm**: 270 volte Nera 16, 105 Marrone 15.
- **Rosa-Barca13** (2016, 0,41 s): in gara Rosa 15, riletta Barca13 15. Il colpevole cambia per **1 grado di vento**: 225 volte Barca13 15, 150 Rosa 12.
- **Conclusione:** la differenza viene dagli arrotondamenti del file, non prova un errore della giuria; giuria non toccata. **Non spiegato:** «Rosa 15» non esce in nessuna rilettura (esce Rosa, ma per la 12).

### 9.40 Esito dello scaglionamento, e i ritardi: meno spazio a chi si cede fra il via e la linea (regole scritte prima delle prove)
- **Scaglionamento (§9.38): bocciato, tutte e due le forme** (giro 51520412258, 180 partenze). `u`, prima chi è vicino: da −60 a −40 s 45 → 31 (−31,1% [−54, +3]), ma prima del via solo −7,8% (serviva −10%) e pilota entro 15 s −7,2 punti (limite −3); primi 30 s dopo il via 24 → 37. `f`, prima chi è lontano: 45 → 44 e contatti col pilota 30 → 38. Il picco di −45 s resta: spostarlo sposta anche i contatti. `u.patch` si abbandona.
- **Conto dei ritardi** col codice della 1.4.73 (giro 51520891442, 180 partenze, semi già visti 221401-221460): oltre 30 s 694 rivali su 4140 (16,8%; a 6 nodi 27,2%, a 10 12,4%, a 14 10,7%). Allo zero sono già a 20 m dalla linea (mediana; chi è in orario 4 m) e il 95% è già lanciato. Dal via al taglio il 46% del tempo va a cedere, il 41% in moto libere, il 10% in anticipo.
- **Limite del conto:** mentre cedono il passaggio previsto è oltre 2 lunghezze nel 74% dei casi, ma **questo non prova che cedano troppo**: può essere l'effetto dell'aver già ceduto. Per saperlo si prova.
- **Rimedio** (`e.patch`, sopra la 1.4.74, solo Fiocco 24 «guardano tutte»): dal via al taglio della linea la guida nuova comincia a scansare un rivale solo se le due barche passerebbero a meno di 1,5 (`x`) o 1 (`z`) lunghezze, non 2. Fra quella misura e 2 decide la guida vecchia (`cedeAvv1b`), che cede in modo più semplice. (Frase corretta dopo il revisore: prima diceva «lascia meno spazio».) Mai col giocatore, mai a chi è in anticipo. Le misure sono ipotesi nostre.
- **Anteprima:** semi mai guardati 221801-221860, venti 6, 10 e 14, fino a 30 s dopo il via (180 partenze), `srqvckagibx` e `srqvckagibz` contro `srqvckagib`.
- **Passa se** (`leggi_via.py`): base di almeno 300 partenze oltre 30 s; oltre 30 s almeno −3 punti; contatti fra rivali in tutto al più +5%; entro 15 s al più −1 punto; anticipate al più +1; pilota entro 15 s al più −3; contatti e colpe del pilota al più +10%; zig-zag al più +10%; scuffie al più +5. Se passano tutte e due, quella con meno contatti fra rivali. Poi revisore e conferma in regate intere su semi mai guardati. **Se non passa nessuna, i ritardi si chiudono come limite dichiarato**: `w`, `o` e `i` non li hanno già spostati.
- **Prima anteprima, NON VALIDA** (giro 51549616687, 180 partenze a coppie; difetto trovato dal revisore, vedi sotto). Numeri lasciati per onestà, non contano: `z` passava, `x` no. `z` (una lunghezza): oltre 30 s 16,2% → 11,3% (**−4,9 punti** [−5,7, −4,1]), entro 15 s +5,0 punti, contatti fra rivali 220 → 220, primi 30 s dopo il via 36 → 36, col pilota 40 → 40, colpe 25 → 26, pilota entro 15 s +5,6 punti, zig-zag +1,4%, scuffie 3 → 1. `x` (una e mezza): −3,0 punti arrotondati, appena sotto la soglia di 3: per la regola non passa.
- **Cosa non dice l'anteprima:** si ferma a 30 s dal via. Se le barche più fitte si toccano dopo, o alla prima boa, lo vede solo la regata intera.
- **Il difetto:** in `bisogno214` avevo riscritto la prima riga e il controllo «barca entro 1,5 lunghezze che si avvicina» restava spento, nella base e nelle varianti insieme, e anche fuori dal caso (Deriva). Nel gioco pubblicato non c'è mai stato. Corretta la patch; ora con le due costanti spente è identica al bit alla 1.4.74 (Fiocco e Deriva a 24, fino a 75 s dal via), accesa è identica fuori dal caso (Deriva 24, Fiocco 16, Fiocco 24 «di oggi») e diversa nel caso. Un seme per caso.
- **Altre cose viste dal revisore:** fra 1 e 2 lunghezze non decide «meno spazio» ma la guida vecchia (`cedeAvv1b`), che continua a cedere sotto 2; il primo conto è fra i centri, non fra gli scafi. Il meccanismo è quindi «torna alla guida vecchia quando lo spazio c'è», non proprio quello scritto sopra. Lettore: ora controlla semi, venti, campi vuoti e numero minimo di contatti e colpe del pilota.
- **Indizio sgradito** (dati della prova non valida, numeri piccoli): contatti fra rivali con almeno una barca già oltre la linea 21 → 28, quelli prima della linea 15 → 8. Per questo la conferma guarda i primi 60 s. Nell'anteprima rifatta l'indizio quasi sparisce (18 → 19).
- **Anteprima rifatta:** semi mai guardati 222001-222060, stesse varianti, **stesse regole**.
- **Esito dell'anteprima rifatta** (giro 51560535324, 180 partenze a coppie, 0 errori): **`z` passa, `x` no.** `z`: oltre 30 s 15,4% → 11,5% (**−3,9 punti** [−4,7, −3,0]), entro 15 s +4,9 punti, contatti fra rivali 222 → 220, primi 30 s dopo il via 26 → 27, col pilota 32 → 28, colpe 17 → 15, pilota entro 15 s +6,1 punti, zig-zag +1,4%, scuffie 0 → 0. `x`: −2,0 punti (servivano 3) e colpe del pilota 17 → 19 (+11,8%, limite 10). I contatti prima del via cambiano di poco (196 → 193) perché «sempre avanti» guarda oltre il via.
- **Conferma di `z`:** semi mai guardati 221901-222000, venti 6, 10 e 14, regate intere (300), `srqvckagibz` contro `srqvckagib`. **Entra se** (`leggi_via.py --conferma`): 300 regate a coppie senza errori, base di almeno 500 partenze oltre 30 s; oltre 30 s almeno −3 punti con la fascia sotto zero; contatti fra rivali in tutto al più +5%; nei primi 60 s dopo il via, e poi entro 40 m dalle boe, nessun peggioramento dimostrato (base almeno 50); boe sbagliate senza peggioramento dimostrato; arrivati al più −0,5%; arrivo al più +2%; entro 15 s al più −1 punto; anticipate al più +1; pilota entro 15 s al più −3; contatti e colpe del pilota al più +10%; zig-zag al più +10%; scuffie al più +10; base di almeno 20 contatti col pilota e 10 colpe (minimi aggiunti dopo il revisore, a conferma già partita ma senza aver visto alcun risultato: possono solo bocciare). Non si rilancia con altri semi. **Limite dichiarato:** coi contatti dei primi 60 s così pochi (circa 80-100) un aumento anche del 25% può non essere «dimostrato»: si riporta il numero.

### 9.41 Esito della conferma di `z`: NON passa, i ritardi si chiudono (letto il 31 dicembre 2026)
- Giro 51565734123, del 24 dicembre e **mai letto fino a oggi**: 300 regate intere a coppie, semi 221901-222000, 0 errori, `leggi_via.py --conferma` con le regole del §9.40.
- **Cosa migliora:** partenze oltre 30 s 17,0% → 12,7% (**−4,3 punti** [−5,0, −3,6]); entro 15 s +5,3 punti; pilota entro 15 s +8,7 punti; pilota: contatti 143 → 145, colpe 77 → 76.
- **Due regole su 16 non passano:** contatti fra rivali in tutto 699 → 763, **+9,2%** [+1,4, +18,8] (limite +5%); primi 60 s dopo il via 62 → 86, **+38,7%** [+1,2, +98,1], peggioramento dimostrato.
- Boe sbagliate 69 → 81 e contatti vicino alle boe 203 → 240: in peggio, non dimostrato.
- **Quindi `e.patch` non entra** e, per la regola scritta prima (§9.40), i ritardi alla partenza col Fiocco a 24 barche restano un **limite dichiarato**. L'«indizio sgradito» del §9.40 (contatti oltre la linea) era vero.
- Misurato sulla 1.4.74: la barca e le tabelle dei rivali da allora sono cambiate (1.4.88, 1.5.6).
