# Voce 210: quante barche in regata, 8, 10 o 12? (proposta dello studio, 20 dicembre 2026)

**Ale:** «fino a che punto possiamo spingerci, senza rallentare il gioco ma soprattutto senza avere scontri e peggiorando le cose»; poi, lo stesso giorno: «il punto critico è la partenza». È uno studio: **il gioco non si tocca**. Alla fine si dice quante barche reggono e che cosa servirebbe per averle.

## Cosa dice il codice, prima di misurare

- La linea è di 70 m. In sei sono **11,7 m a barca**. I cinque rivali hanno posti d'attesa ogni 14 m, scritti uno per uno: oltre cinque rivali il gioco di oggi non sa dove metterli.
- Le barche nascono in un riquadro largo 70 m, ad almeno 20 m l'una dall'altra. Provato con 1000 sorteggi (preparazione di 60 s): in 8 il posto non si trova 606 volte, in 10 e 12 mai. Allargando il riquadro in proporzione: 0, 0 e 7 volte.
- I colori delle barche sono cinque; i nomi del circuito zonale dieci.

## Cosa dicono le fonti sulla linea

F210 §6.2 (World Sailing, 2024): lunghezza = barche × lunghezza della barca × 1,5 per le derive come la nostra; può essere di più con vento forte. F210 §6.3: nelle finali a 10 barche, circa 100 m. F163 §L.3.1: da 1,5 a 3 volte.

| Barche | Regola 1,5: Deriva / Fiocco | Come nelle finali (10 m a barca) | Come oggi (11,7 m a barca) |
| --- | --- | --- | --- |
| 6 | 38 / 42 m | 60 m | **70 m** |
| 8 | 50 / 56 m | 80 m | 93 m |
| 10 | 63 / 71 m | 100 m | 117 m |
| 12 | 76 / 85 m | 120 m | 140 m |

Quindi 70 m bastano alla regola fino a 11 Derive o 9 Fiocchi, ma quella è una linea affollata. Si provano i due estremi: **70 m fissi** e **in proporzione** (11,7 m a barca).

**Ale, 20 dicembre, prima di ogni risultato: «la linea di partenza credo si possa allungare».** Quindi il caso che decide è la linea **in proporzione**; i 70 m fissi restano come confronto, per dire quanto serve allungarla.

## Il modello più semplice

Una copia del gioco fatta al momento dallo strumento (`sperimentale/voce-210/`), con: numero di barche; linea; posti d'attesa dei rivali ogni tanti metri uguali fra ±80% della mezza linea (come oggi); riquadro di nascita in proporzione alle barche, **uguale con le due linee**, così fra le due cambia solo la linea; sei colori in più. La guida dei rivali e la giuria non si toccano. Con 12 barche entra un rivale del circuito nazionale, perché i nomi zonali sono dieci.

## Le misure

- **A. Partenze** (decide per prima): da 60 s prima del via a 30 s dopo. 1500 per caso (semi 210001-210300, cinque venti da 6 a 14 nodi), Deriva e Fiocco, 6, 8, 10, 12 barche, due linee. **Con 3 minuti di preparazione, come parte il gioco, e con 60 s: devono passare tutte e due.**
- **B. Regate intere:** 300 per caso (semi 210301-210360).
- **C. Conferma** del numero di barche scelto contro le 6, su semi mai guardati (da 210501).
- **D. Tempo di calcolo** sul PC di Ale: simulazione, disegno e pannello, Chromium e Firefox.
- **E. Cosa si vede:** pannello, colori, nomi sopra le barche.

**Per barca** = due volte i contatti, diviso le barche: quante volte, in media, una barca si tocca con un'altra.

## Criteri (soglie: attese nostre, scritte prima di misurare)

| # | Cosa | Soglia, contro le 6 barche di oggi |
| --- | --- | --- |
| P1 | Contatti per barca prima del via | non oltre +25% |
| P2 | Contatti per barca nei primi 30 s dopo il via | non oltre +25% |
| P3 | Rivali che tagliano la linea entro 15 s dal via | non oltre 5 punti in meno |
| P4 | Rivali oltre la linea al via (partenza anticipata) | non oltre 3 punti in più |
| P5 | Contatti del giocatore (pilota) fino a 30 s dopo il via | non oltre +25% |
| P6 | Il giocatore (pilota) taglia la linea entro 15 s | non oltre 10 punti in meno |
| R1 | Contatti per barca in tutta la regata | non oltre +25% |
| R2 | Contatti per barca in bolina; alle boe (a meno di 20 m) | non oltre +25%; non oltre +50% (sono pochi) |
| R3 | Rivali arrivati | almeno 98% |
| R4 | Scuffie dei rivali; boe girate dal lato sbagliato, per 100 barche | non oltre +2; non oltre +2 |
| T1 | Tempo medio di un fotogramma (simulazione, disegno, pannello) | sotto 8 ms, metà dei 16,7 disponibili |
| T2 | Il fotogramma lento (uno su venti) | sotto 16,7 ms |
| T3 | Gli stessi due tempi **nell'ultimo minuto prima del via**, dove i rivali provano la propria partenza e il calcolo pesa di più (visto nella prova dello strumento) | come T1 e T2 |
| V1 | Pannello a 1360x650 | 0 px di eccesso |
| V2 | Colori: distanza fra i due più simili (CIELAB) | non meno di quella fra i cinque di oggi |
| V3 | Nomi sopra le barche resi trasparenti perché coperti | riportato, senza soglia |

**Come si legge:** ogni percentuale ha la sua fascia al 95% (ricampionando i semi). *Passa* se tutta la fascia sta sotto la soglia; *non passa* se la stima sta sopra; in mezzo è *non dimostrato*. Con meno di 20 contatti nelle 6 barche il confronto non si giudica. Dalle 1500 regate della 207: con 1500 partenze l'errore sui contatti prima del via è circa 7% (Deriva) e 11% (Fiocco); con 300 regate quello sul totale è 10-14%, sulle boe oltre il 30%: lì si può vedere solo un peggioramento grosso.

**Regola per scegliere:** il numero più alto che passa P1-P6, R1-R4 e T1-T3 con la linea in proporzione, per ciascuna barca. V1 e V2 non bocciano: dicono quanto lavoro servirebbe.

**Se non passa tutto:** un *non dimostrato* si misura con più semi, non si promuove. Se nessun numero passa tutto, si dice quale criterio lo ferma e di quanto. Se il numero scelto cade nella conferma C, si scrive «non confermato» e non si ripiega sul numero sotto senza una conferma sua.

**Controprove:** (1) con 6 barche e 70 m la copia deve dare regate identiche al gioco; (2) con 6 barche su 35 m P1 o P2 devono peggiorare, se no il metro non vede l'affollamento; (3) il tempo dello stesso codice misurato due volte deve essere uguale, e con un costo aggiunto deve salire.

**Che cosa può andare storto senza che i criteri lo vedano:** pochi contatti perché i rivali restano lontani dalla linea (lo guarda P3); barche ferme una accanto all'altra; una linea lunga col vento diverso ai due capi. Il pilota guida come un rivale: un giocatore vero può toccarsi di più o di meno.

**Revisore indipendente (20 dicembre, sullo strumento, prima di vedere i risultati; i primi tre giri sono stati annullati e rifatti).** Corretti: una distanza rimasta ferma (`X_RIPOS`, da dove chi scivola verso la boa torna indietro), ora in proporzione alla linea; la preparazione di 3 minuti, che mancava fra i casi che decidono; la soglia dei 20 contatti, che ne chiedeva 60; gli esiti di R3 e R4; il tempo del giocatore alla linea (P6). Da sapere: i posti d'attesa dei rivali non restano a 14 m ma scendono a 12,4, 11,7 e 11,2 m, quindi con la linea in proporzione la partenza è comunque un po' più fitta di oggi; chi parte in anticipo conta sia in P4 sia in P3.

**Conti a turno (Ale, 20 dicembre: «ok vai con i turni»; scritto prima di vedere qualunque risultato delle partenze).** Prima del via ogni rivale simula la propria partenza 4 volte al secondo e dove si fermerebbe 2 volte al secondo, tutto in un fotogramma. Nella copia i conti stanno in una fila sola, al più 200 passi simulati per fotogramma (ipotesi nostra; contati in passi, non in millisecondi, così la regata non dipende dal computer). Casi `6q, 8q, 10q, 12q`: linea in proporzione coi turni. Stesse soglie P1-P6 contro le 6 barche di oggi; `6q` dice se i turni da soli cambiano qualcosa. **Il numero di barche si sceglie sui casi coi turni**, e le regate intere (B) si fanno solo con quelli.

| Chromium, PC di Ale, Fiocco, prima del via | Oggi: uno su venti / peggiore | A turni |
| --- | --- | --- |
| 6 barche | 15,9 / 84 ms | 6,9 / 22 ms |
| 12 barche | 18,6 / 174 ms | 8,1 / 23 ms |

Un seme solo, 3600 passi per caso; il freno termico ha fatto 4 pause e i massimi sopra 1 s (8q, 10p) sono quelle.

**Ricerca del limite (Ale, 20 dicembre: «se tutto funziona bene spingiti oltre le 12 barche, vorrei capire il limite»; scritto prima dei risultati).** Solo partenze coi turni, 1 minuto di preparazione, 300 per caso (semi 210001-210060): 6, 8, 12, 16, 20 e 24 barche, linea 11,7 m a barca (187, 233 e 280 m). Serve a trovare la zona del limite, non a decidere: con 300 partenze l'errore è di 15-25%. Poi, attorno al limite, 1500 partenze con 3 minuti e con 1 minuto, su semi mai guardati, con le soglie P1-P6. Oltre 11 rivali entrano tutti i nazionali, più forti; oltre 20 i nomi zonali si ripetono.

**Regate intere per cercare il limite (scritto prima dei risultati):** coi turni, 6, 8, 10, 12, 16, 20 e 24 barche, venti 6, 10 e 14, semi 210301-210340, 120 regate per caso (errore sul totale circa 20%: anche questa cerca la zona, poi si conferma). Conferma delle partenze: 3 minuti, coi turni, 6, 12, 16 e 24 barche, semi mai guardati 210501-210600, 500 per caso.

**Lati più lunghi (scritto il 20 dicembre, prima di vedere qualunque regata coi lati lunghi; nasce dalle regate intere, dove i contatti crescono alla prima boa e nella poppa).** Casi `8l, 10l, 12l, 16l`: come `q`, con la bolina sopra il cancello lunga 1,5 volte (720 m invece di 480; 540 e 660 a 6 e 7 nodi). 1,5 è un'ipotesi nostra: abbastanza da vedere un effetto, se c'è. Confronto coi lati di oggi (`8q, 12q`) sugli stessi semi, mai guardati: 210401-210440, venti 6, 10 e 14, 120 regate per caso. Il rimedio **funziona** se i contatti per barca alle boe e in tutta la regata scendono di almeno il 20% in `12l` contro `12q`, per tutte e due le barche; un numero di barche **passa** solo con gli stessi R1-R4 di prima, contro le 6 di oggi. Da sapere: una regata più lunga dà più tempo per toccarsi, quindi il totale può anche salire; la regata durerebbe circa una volta e mezza.

**Soluzioni per il traffico (Ale, 20 dicembre: doppia boa di bolina, partenze a gruppi, ibride «se sono ufficiali», e il limite fino a 28-32 barche; scritto prima di vedere le regate che decidono).**

| Lettera | Che cosa | Fonte |
| --- | --- | --- |
| `l` | Lati lunghi una volta e mezza | Politiche di World Sailing 2024, 5.1 (primo lato più lungo possibile); D. Rose, Sailing World, 10 maggio 2002 (più la flotta è grande, più lungo il primo lato) |
| `g` | Partenze a gruppi di 8 al più, un via ogni 5 minuti, stessa linea | Manuale di World Sailing 2019, J.2 e J.4 (gruppi contro l'affollamento alla partenza e alle boe; al massimo quattro gruppi, detto per il trapezio); regola 26 (avviso 5 minuti prima del via). 8 a gruppo è un'ipotesi nostra |
| `b` | Doppia boa di bolina, larga 40 m come il cancello; niente boa di disimpegno | Il regolamento definisce il cancello senza dire dove sta, ma **nel manuale e nelle politiche di World Sailing quello di bolina non l'abbiamo trovato**: possibile, non standard |

Le lettere si sommano (`24bg`, `32lbg`). Nella copia i gruppi che aspettano stanno fermi fuori dal campo fino a un minuto dal loro via, e il giocatore è sempre nel primo gruppo: l'attesa vera non è simulata. I tempi di ogni barca contano dal proprio via.

**Primo giro, per cercare la zona (corretto dopo il revisore, prima di lanciarlo):** semi mai guardati 210901-210912, venti 6, 10 e 14, 36 regate per caso e per barca. Casi: 6 e 8 di confronto, 16 e 24 con `b` e con `g`, 20 e 28 con `g`, 24 con `bg` e `lbg`, 32 con `g`, `bg` e `lbg`. Con cosi' poche regate si guardano solo R1, R3, R4 e **G1** (barche che girano la doppia boa senza passarci in mezzo: non oltre il 2% dei giri), come stima e non come promozione; alle boe conta il valore assoluto contro `16q`, `20q` e `24q` del giro 50651488744, non la percentuale. Chi sta sotto +25% in R1, o ci va vicino, si conferma su altri semi con almeno 120 regate per barca e tutte le soglie. Se piu' soluzioni passano si sceglie la piu' semplice: prima `g`, poi `b`, poi le somme.

**Revisore indipendente (20 dicembre, sul codice delle soluzioni, prima del giro): nessun errore che falsi i conti.** Aggiunti: la giornata di vento nei risultati, perche' col vento che gira (una regata su quattro) i gruppi dopo il primo partono con la linea storta fino a 25 gradi, mentre dal vero il comitato la riallineerebbe: si leggono anche le regate senza quelle giornate; l'esito di G1; un tetto di tempo piu' lungo per i gruppi. Da sapere: con `b` manca la boa di disimpegno, quindi «alle boe» conta una boa in meno per giro e fa fede R1; a pari seme il vento puo' essere diverso fra un numero di barche e l'altro (rumore, non direzione).

## Risultati finora (20 dicembre, provvisori)

**Partenze con 3 minuti, senza turni** (720 per caso; giro 50640623984 interrotto per liberare GitHub, tenuti i 144 semi completi in tutti i casi). Contatti per barca contro le 6 di oggi, fino a 30 s dopo il via, Deriva / Fiocco:

| Barche | Linea in proporzione | Linea di 70 m |
| --- | --- | --- |
| 8 | +7% / +6% | +67% / +41% |
| 10 | +9% / +5% | +126% / +84% |
| 12 | +11% / +8% | +183% / +143% |

Coi 70 m P1, P2, P3 e P5 non passano con nessun numero di barche. Con la linea in proporzione nessun criterio è bocciato; restano non dimostrati P5 (8 e 12 barche Deriva, tutte Fiocco) e P2 (12 Deriva).

**Partenze con 1 minuto, coi turni, fino a 24 barche** (giro 50644729253 completo, 60 semi, 300 per caso). Contatti per barca in tutto, contro le 6 di oggi, per 8 / 12 / 16 / 20 / 24 barche: Deriva -7 / -9 / -8 / -8 / -19%, Fiocco +1 / +12 / +8 / -8 / +6%: nessuna crescita col numero di barche. Nessun criterio bocciato. Nella Deriva non dimostrato solo P5 a 12 e 16 (+17%); nel Fiocco restano non dimostrati quasi tutti i contatti (72 di riferimento prima del via: fasce larghe) e P6 a 20 e 24 (-3 e -6 punti, soglia -10). P1 nel Fiocco a 12 barche e' il valore piu' alto: +24% [-4, +65]; nella lettura parziale su 48 semi era +27%, sopra la soglia, quindi va guardato nella conferma. I turni da soli (6q): -3% e +4%.

**Regate intere coi turni** (giro 50651488744, 120 regate per caso, linea in proporzione, 0 errori di pagina). Contatti per barca a regata:

| Barche | Deriva, tutti | Deriva, alle boe | Fiocco, tutti | Fiocco, alle boe |
| --- | --- | --- | --- | --- |
| 6 | 0.46 | 0.06 | 0.33 | 0.06 |
| 8 | 0.59 (+30%) | 0.07 (+23%) | 0.42 (+28%) | 0.09 (+50%) |
| 10 | 0.58 (+28%) | 0.10 (+69%) | 0.48 (+49%) | 0.16 (+169%) |
| 12 | 0.75 (+66%) | 0.12 (+95%) | 0.56 (+72%) | 0.17 (+190%) |
| 16 | 1.01 (+122%) | 0.26 (+330%) | 0.83 (+156%) | 0.29 (+396%) |
| 20 | 1.14 (+150%) | 0.39 (+530%) | 1.12 (+244%) | 0.46 (+690%) |
| 24 | 1.37 (+201%) | 0.51 (+731%) | 1.52 (+367%) | 0.63 (+979%) |

Da 10 barche in su R1 e R2 (boe) non passano per nessuna delle due barche. Anche con 8 barche R1 non passa, di poco: Deriva +30% [+4, +67], Fiocco +28% [-3, +75], soglia +25%; alle boe non dimostrato (+23% e +50%). P1 nel Fiocco non passa a 8 (+28%) e a 24 (+27%), con 27 contatti di riferimento: fasce larghissime, decide la misura delle sole partenze. R4 (boe dal lato sbagliato) cade a 24 nella Deriva e a 10, 16, 20 e 24 nel Fiocco; P6 nel Fiocco a 20 e 24 (-15 e -18 punti). R3 passa sempre (almeno 99,5%). La bolina non si giudica: nelle 6 barche i contatti sono meno di 20. **Il limite e' il percorso, non la partenza**: i contatti crescono nella prima bolina con la sua boa e nella prima poppa. Conferma per 8 barche (scritta prima): casi 6f e 8q, semi mai guardati 210701-210820, venti 6, 10 e 14, 360 regate per caso, stesse soglie.

**Conferma delle partenze con 3 minuti, coi turni** (giro 50651491527, semi mai guardati 210501-210600, 500 per caso, 0 errori di pagina). **Deriva: 12, 16 e 24 barche passano tutti i criteri P1-P6** (contatti per barca in tutto +4, +1 e -5%). **Fiocco: non confermato.** P5 (contatti del giocatore) non passa a 12 (+38% [+20, +60]) e a 16 (+33% [+14, +57]); a 24 non dimostrato (+21% [+3, +41]). P1 non dimostrato a 12, 16 e 24 (+19, +19, +15%), P2 a 12 e 16, P6 a 16. I turni da soli (6q) passano tutto in tutte e due.

**8 barche in regata intera, percorso di oggi** (giro 50664156330 completo, semi mai guardati 210701-210820, 360 regate per caso). **Non passano R2:** alle boe +66% [+15, +142] Deriva e +110% [+51, +206] Fiocco (soglia +50%), in bolina +45% e +46% (soglia +25%). R1 non dimostrato: +14% [+1, +30] e +22% [+7, +38]. Le partenze passano o restano non dimostrate (P2 Deriva, P5 Fiocco). In assoluto i contatti alle boe restano pochi: da 0,04-0,05 a 0,07-0,10 per barca a regata.

**Lati lunghi** (giro 50664159609, semi 210401-210440, 120 regate per caso). Contatti per barca in tutto, lati di oggi -> lunghi: Deriva 8 barche 0,55 -> 0,57, 12 barche 0,72 -> 0,64 (-11%); Fiocco 8 barche 0,39 -> 0,39, 12 barche 0,62 -> 0,58 (-7%). Alle boe con 12 barche -45% Deriva e -17% Fiocco. **Il rimedio da solo non funziona** (soglia scritta prima: -20% sia in tutto sia alle boe, per tutte e due le barche); con 10, 12 e 16 barche coi lati lunghi R1 non passa (Deriva +42, +39, +95%; Fiocco +54, +92, +176%). La regata dura circa una volta e mezza.

**Calcolo coi gruppi, PC di Ale** (`tempi_210.py --casi`, Fiocco, 1 seme, 0 pause del freno, sola simulazione). Ultimo minuto prima del via di ogni gruppo, con gli altri gia' in regata, media / uno su venti: Chromium 24 barche insieme 6,4 / 9,0 ms, 24 a gruppi 4,3 / 8,3, 32 a gruppi 5,1 / 9,9; Firefox 10,8 / 16, **7,5 / 15** e 8,4 / 16. Con le soglie di T3 (8 e 16,7 ms) Firefox passa con 24 a gruppi e non con 32, per 0,4 ms di media. Oggi con 6 barche uno su venti e' 18 ms in Chromium e 31 in Firefox: i turni tolgono gli scatti che ci sono gia'. Controprova 6f bis uguale.

**Calcolo coi turni, PC di Ale** (0 pause del freno), Fiocco prima del via, media / uno su venti: Chromium 12 barche 4,1 / 7,8 ms, 24 barche 6,3 / 9,2; Firefox 8,4 / 14 e 10,8 / 16. T3 in media (8 ms) in Firefox col Fiocco non passa da 12 in su. Il disegno non è compreso: senza scheda video non si misura.

**Disegnare meno** (`disegno_210.py`, 0 pause): rivali senza marinai da -5% a +6%, lo stesso disegno ripetuto da 0 a +7%: nessun risparmio visibile. Senza le barche fuori schermo da -7% a +2%.

**Primo giro delle soluzioni** (giri 50669204698 Deriva e 50669207767 Fiocco, semi 210901-210912, venti 6, 10 e 14, 36 regate per caso: solo per cercare la zona). Contatti per barca in tutto contro le 6 di oggi (R1, soglia +25%), Deriva / Fiocco: 16b +38 / +67%; 16g +24 / +19%; 20g +3 / +7%; 24b +142 / +241%; 24g +44 / +14%; 24bg +21 / +18%; 24lbg +29 / +27%; 28g +24 / +44%; 32g +27 / +50%; 32bg +27 / +29%; 32lbg +25 / +40%; 8q +0 / -1%. Senza soluzioni (regate intere) erano 16q +122 / +156%, 24q +201 / +367%. Arrivati sempre 100% (32g Fiocco 99,9%). G1 passa con `bg` e `lbg` (0,9-1,8%), **non passa con la sola doppia boa a 24** (3,3% e 3,8%). Le barche di gruppi diversi si toccano: 0,07-0,17 contatti per barca a regata, quasi tutti nei lati che non sono bolina e boe. **Da capire prima della conferma: coi gruppi la Deriva scuffia di più, solo col vento a 14 nodi** (R4 non passa in 16g, 20g, 24g, 24bg, 24lbg, 28g, 32bg, 32lbg: da 2 a 5,3 scuffie ogni 100 barche, contro 0,56 di oggi; senza gruppi, 16b e 24b, no). Le barche in attesa non fanno conti (`continue` prima di `stepAI`), quindi non scuffiano mentre aspettano: la causa è in regata. Opzione `--dove` di `misura_210.py` (tempo dal proprio via e gruppo di ogni scuffia) per cercarla; **Causa trovata** (sul PC, 24g e 24b, Deriva, 14 nodi, semi 210901-210906, 0 pause del freno): in 24g 25 scuffie su 31 sono **dopo l'arrivo** (stato «arrivata»; in 24b 1 su 3): le barche dei primi gruppi restano in acqua fino a 15 minuti mentre finiscono gli altri, e lì scuffiano; in 24b la regata finisce con l'ultima barca. Difetto della misura, non della regata: per la conferma R4 conta solo le scuffie prima dell'arrivo (da correggere in `misura_rivali_fiocco.py` o nella copia, con `b.fin === null`). Nel gioco, coi gruppi, le barche arrivate andrebbero tolte dall'acqua o fermate.

**Cosa sono i gruppi (Ale, 20 dicembre: «in pratica sono regate da 8»).** Vero: con i gruppi il traffico vicino al giocatore resta quello di 8 barche, il limite di una regata con una sola partenza non si sposta, lo si aggira. Dal vero le flotte grandi di una classe si dividono in gruppi per le qualificazioni e poi in flotte oro e argento; la classifica unica a tempo dal proprio via non è una formula ufficiale per una classe sola. **Il limite di una partenza sola sono le boe** (e la prima bolina e poppa), non la partenza né il calcolo.

**Prossimo passo (scelto con Ale il 20 dicembre): giro di boa in fila.** Il giro di boa dei rivali è un pezzo a sé (`targetOf`, `js/regate.js`: tre punti, sotto la boa, oltre la boa, e uno per riprovare; uno spostamento `rOff` di pochi metri a barca): con 12-16 barche puntano tutte agli stessi punti. Idea: chi arriva all'esterno gira più largo, in base a quante barche ha dentro; chi ha una barca troppo vicina davanti alla boa rallenta e si mette in coda. Prima una proposta breve con criteri e soglie, poi la prova nella copia con una sola partenza. **Ale, 20 dicembre sera: «voglio partire alla prossima sessione studiando regate da 24»**: l'obiettivo è 24q (misurando anche 8q, 12q e 16q per vedere dove si ferma). Da sapere: con 16 barche i contatti crescono anche in bolina e in poppa (in tutto +122%, alle boe +330%), quindi le boe da sole potrebbero non bastare. Attenzione: la 114 «parte delle boe» (dieci varianti, nessuna passata) aveva già provato a cambiare la guida alla boa; rileggere `PROPOSTA-VOCE-114-BOE.md` in fondo prima di scrivere la proposta.

## Regate da 24 barche con una partenza sola (21 dicembre 2026; fermata 1, nessun codice)

**Ale, 20 dicembre sera:** «voglio partire alla prossima sessione studiando regate da 24». Obiettivo 24q; si misurano anche 12q e 16q per vedere dove si ferma.

**Dove si toccano oggi, con 24 barche** (rilettura del giro 50651488744, 120 regate per caso, nessuna regata nuova). Contatti per barca a regata, Deriva / Fiocco:

| | 6 barche | 16 barche | 24 barche |
| --- | --- | --- | --- |
| partenza (fino a 30 s dopo il via) | 0,32 / 0,18 | 0,37 / 0,19 | 0,28 / 0,19 |
| entro 40 m da una boa (dopo 30 s) | 0,08 / 0,08 | 0,39 / 0,41 | **0,74 / 0,92** |
| acqua libera (il resto) | 0,06 / 0,06 | 0,25 / 0,23 | **0,35 / 0,41** |
| tutti | 0,46 / 0,33 | 1,01 / 0,83 | 1,37 / 1,52 |

Con 24 barche, vicino alla prima boa ci sono da soli 0,43 / 0,57 contatti per barca: più della metà di quelli alle boe. Prevalgono la regola 10 (mure diverse), poi la 15 (chi prende la precedenza), poi la 16 e la 18. In acqua libera i contatti stanno nella prima bolina e nella poppa.

**Cosa vuol dire, prima di provare qualunque cosa:** la soglia R1 (+25% sulle 6 barche) è 0,57 nella Deriva e 0,41 nel Fiocco. **Anche togliendo tutti i contatti vicino alle boe, con 24 barche si resterebbe a 0,64 e 0,60: R1 non passa** (+40% e +85%). Lo stesso a 16 (+37% e +31%). A 12 basterebbero le boe (senza boe +23% e −4%). Quindi «giro di boa in fila» da solo non può portare a 24: servono insieme le boe (−75% circa) e l'acqua libera (−70% circa). Con la storia della 114 (dieci varianti alla boa, nessuna passata) mi aspetto che 24 non passi; lo studio dice di quanto manca e quale pezzo pesa.

**Il modello più semplice, tre pezzi separati** (nella copia, gioco non toccato; ognuno con la sua lettera, si sommano):

| Lettera | Che cosa | Da dove viene |
| --- | --- | --- |
| `w` | **Chi è all'esterno gira più largo:** entro 40 m dalla boa lo spostamento dei punti di giro (`rOff`, oggi da 0 a 6 m a caso) cresce di 2,5 m per ogni barca che ha dentro di sé, verso la boa, entro 20 m (al più 6). Niente previsioni: solo dove si punta | regola 18 (F15): chi è all'esterno dà spazio a chi è dentro |
| `c` | **Coda:** entro 40 m dalla boa, se una barca diretta alla stessa boa sta davanti entro 2 lunghezze e nel cono di ±30° della prua, si lasca per non avvicinarsi, mai sotto 1,2 m/s (la lezione della 114, variante i: chi si piantava veniva urtato) | regola 12 (F15): chi è libero dietro si tiene lontano |
| `a` | **Acqua libera affollata:** quando nessuno scarto lascia 2 lunghezze libere (oggi si prende «il meno peggio»), chi cede rallenta come in `c` invece di accostare comunque; solo oltre 40 m da boe e linea | regole 14 e 16 (F15); è il «rallenta» che nella 114 i aveva tolto un quarto dei contatti in più |

Costanti nuove, ipotesi nostre: 2,5 m per barca dentro, al più 6 barche, 20 m per contarle; ±30° e 2 lunghezze per la coda; 1,2 m/s (dalla 114). Non si tocca la decisione «chi cede»: è quello che la 114 aveva provato senza riuscirci.

**Le misure:** regate intere nella copia, coi turni, linea in proporzione, percorso di oggi. Casi: 6f (riferimento), 24q, 24w, 24c, 24a, 24wca, 16q, 16wca, 12q, 12wca e **6wca** (dice quanto i tre pezzi cambiano le regate a 6, se un giorno entrassero nel gioco). Semi mai usati 212001-212040, venti 6, 10 e 14: 120 regate per caso e per barca, Deriva e Fiocco. Un giro mirato su GitHub (22 casi, sotto i 20 lavori insieme a pezzi). R4 conta solo le scuffie prima dell'arrivo (difetto trovato coi gruppi).

**Criteri (scritti ora, prima di qualunque regata coi pezzi nuovi):**

| # | Cosa | Soglia |
| --- | --- | --- |
| E1 | `w` + `c` funzionano: contatti per barca entro 40 m dalle boe, 24wca contro 24q | almeno −50%, Deriva e Fiocco |
| E2 | `a` funziona: contatti per barca in acqua libera, 24wca contro 24q | almeno −40% |
| E3 | Non si rallenta troppo: arrivo mediano dei rivali, 24wca contro 24q | non oltre +3% |
| E4 | Nessuno si pianta: rivali sotto 0,5 m/s per più di 10 s dopo il via, per 100 barche | non oltre +1 su 24q |
| E5 | Con 6 barche (6wca contro 6f): contatti per barca in tutto | entro ±15% (con 120 regate si vede solo uno spostamento grosso) |
| — | Un numero di barche **passa** solo con R1-R4 contro le 6 di oggi, come prima | soglie di sopra, non cambiate |

Ogni pezzo da solo (24w, 24c, 24a) si legge come diagnosi, non si promuove. **Se E1 o E2 non passano** provo una variante sola per pezzo, sugli stessi semi, con la causa vista nelle scene (`traccia_boe.py`); se non passa neanche quella, si chiude e si dice quanto manca. **Se passano E1-E4 ma non R1 a 24**, si cerca il numero più alto che passa (16, 20) e si conferma su semi mai guardati (212101-212160).

**Rischi:** il giro largo può portare le barche esterne sulla boa di disimpegno o fuori dal cancello (si guarda R4, boe dal lato sbagliato); la coda può allungare il giro più di E3; rallentare in acqua libera può creare file di barche ferme in bolina (E4); con 24 barche nell'ombra delle vele chi rallenta resta coperto e va più piano ancora: è vela vera, ma allunga le regate.

**Una domanda per Ale (solo di gusto, non tecnica):** R1 chiede che ogni barca, con 24 in acqua, si tocchi al più un quarto di volte in più che con 6. Dal vero una flotta grande si tocca un po' di più, ma non so dire quanto (nessuna fonte trovata). La soglia resta questa; se un giorno volessi accettare di più con flotte grandi, va deciso prima di vedere i risultati del giro.

**Modello:** Opus. **Via di Ale, 21 dicembre: «Non guardiamo soglie guardiamo i risultati».** Quindi per i 24 si riportano i numeri, senza promuovere né bocciare; le soglie restano scritte qui come confronto. Nella copia la coda si chiama `k` (la `c` era già la linea di 35 m). Nella misura R4 conta ora solo le scuffie prima dell'arrivo, per tutti i casi, 6f compreso; E4 è `ferme` (rivali sotto 0,5 m/s per 10 s, dopo 30 s dal via, prima dell'arrivo). Revisore indipendente (21 dic, prima del giro): niente che falsi le misure; E5 si legge **6wka contro 6q** (6f non ha i turni né la stessa linea), quindi si aggiunge 6q; si lasca e si conta «lenti» solo fuori dalla poppa piena; la coda non guarda le barche scuffiate.

### Risultati con giro largo, coda e acqua libera (21 dicembre; giri 50690810340 Deriva e 50690813995 Fiocco, semi 212001-212040, venti 6, 10 e 14, 120 regate per caso, 0 errori di pagina)

Come ha chiesto Ale, si riportano i numeri senza promuovere né bocciare. Lettore: `sperimentale/voce-210/leggi_24.py`. Contatti per barca a regata, Deriva / Fiocco:

| Caso | partenza | entro 40 m da una boa | acqua libera | tutti | arrivo mediano |
| --- | --- | --- | --- | --- | --- |
| 6f (oggi) | 0,37 / 0,15 | 0,07 / 0,09 | 0,09 / 0,08 | 0,53 / 0,32 | 1145 / 1144 s |
| 12q | 0,32 / 0,15 | 0,22 / 0,28 | 0,18 / 0,18 | 0,73 / 0,60 | 1171 / 1168 s |
| 12wka | 0,33 / 0,14 | 0,15 / 0,18 | 0,16 / 0,14 | 0,64 / 0,46 | 1183 / 1173 s |
| 16q | 0,30 / 0,20 | 0,34 / 0,53 | 0,23 / 0,23 | 0,87 / 0,96 | 1192 / 1204 s |
| 16wka | 0,30 / 0,20 | 0,24 / 0,35 | 0,22 / 0,21 | 0,76 / 0,76 | 1197 / 1210 s |
| 24q | 0,29 / 0,15 | 0,73 / 0,92 | 0,39 / 0,36 | 1,41 / 1,43 | 1200 / 1209 s |
| 24wka | 0,29 / 0,15 | 0,46 / 0,61 | 0,41 / 0,34 | 1,15 / 1,10 | 1220 / 1231 s |

**Contro lo stesso numero di barche senza i pezzi** (fascia al 95%), Deriva / Fiocco:
- 24wka contro 24q: alle boe **−37% [−44, −29] / −33% [−40, −25]**; acqua libera +5% [−5, +15] / −6% [−20, +13]; tutti **−18% / −23%**; arrivo mediano +1,6% / +1,8%.
- Pezzo per pezzo, alle boe: giro largo `w` −12% / −15%; coda `k` −4% / −1% (niente); acqua libera `a` −17% / −16% alle boe, ma in acqua libera +13% [+1, +27] / +6%.
- 12wka e 16wka: alle boe da −31% a −36%; in tutto −12% e −13% Deriva, −24% e −21% Fiocco; arrivo da +0,4% a +1,0%.
- Con 6 barche (6wka contro 6q): in tutto −8% [−17, +3] / −4% [−24, +16], arrivo −0,8% / +0,2%: con 6 barche non cambia niente di visibile. 6q contro 6f: −1% / −8%.

**Contro le 6 barche di oggi**, contatti per barca in tutto: 12wka **+22% [−3, +54]** / +46%; 16wka +44% / +138%; 24wka **+119% / +247%** (24q era +168% / +350%).

**Il resto:** barche ferme oltre 10 s al più 0,25 ogni 100 barche in tutti i casi; arrivati almeno 99,4%; scuffie prima dell'arrivo da 0 a 1,0 ogni 100 barche (Deriva 24wka 1,01 contro 0,76 di 24q). **Boe dal lato sbagliato:** il numero è dominato da poche regate in cui un rivale conta decine di giri sbagliati alla stessa boa (fino a 44 in una regata, anche in 6q: seme 212035, 10 nodi, vento che gira). Più leggibile è quante regate ne hanno almeno una: Deriva 24q 27, 24wka 22; Fiocco 24q 35, 24wka 26; 6f una sola per barca. **Il rivale che gira a vuoto attorno a una boa c'è già nel gioco di oggi** (6q è il gioco con la linea di 70,2 m e i conti a turno): da guardare a parte, non nasce dai pezzi nuovi.

**Cosa dicono:**
1. I tre pezzi insieme tolgono un terzo dei contatti alle boe e un quinto del totale, allungando la regata di meno del 2%. Con 6 barche non si vedono.
2. **Con 24 barche e una partenza sola si resta a più del doppio dei contatti per barca di oggi** (Deriva 1,15 contro 0,53; Fiocco 1,10 contro 0,32). Con 12 barche la Deriva arriva vicino a oggi (+22%), il Fiocco no (+46%).
3. **La coda non serve:** alle boe le barche non si urtano arrivando una dietro l'altra. Il giro largo funziona solo in parte. Rallentare in acqua libera sposta i contatti invece di toglierli.
4. Quello che resta, alle boe e in acqua libera, è soprattutto la regola 10 (mure diverse) nella prima bolina e la poppa verso il cancello: barche che si incrociano, non barche in fila. **Prossima idea (non misurata):** guardare le scene dei contatti a 24wka con `traccia_boe.py` prima di provare altro; il pezzo che manca sembra il modo in cui chi ha le mure a sinistra passa dietro a una fila di barche mure a dritta sulla layline.

**Costanti nuove (ipotesi nostre):** 11,7 m a barca (la densità di oggi), posti a ±80% della mezza linea (come oggi), riquadro di nascita largo 11,7 m a barca.
