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

## Risultati finora (20 dicembre, provvisori)

**Partenze con 3 minuti, senza turni** (720 per caso; giro 50640623984 interrotto per liberare GitHub, tenuti i 144 semi completi in tutti i casi). Contatti per barca contro le 6 di oggi, fino a 30 s dopo il via, Deriva / Fiocco:

| Barche | Linea in proporzione | Linea di 70 m |
| --- | --- | --- |
| 8 | +7% / +6% | +67% / +41% |
| 10 | +9% / +5% | +126% / +84% |
| 12 | +11% / +8% | +183% / +143% |

Coi 70 m P1, P2, P3 e P5 non passano con nessun numero di barche. Con la linea in proporzione nessun criterio è bocciato; restano non dimostrati P5 (8 e 12 barche Deriva, tutte Fiocco) e P2 (12 Deriva).

**Partenze con 1 minuto, coi turni, fino a 24 barche** (giro 50644729253, primi 48 semi su 60, 240 per caso). In tutto: Deriva da -6% a -16%, Fiocco da -6% a +14%, senza una crescita col numero di barche. Unica bocciatura: P1 nel Fiocco a 12 barche, +27% [-1, +71], che a 16, 20 e 24 non c'è (+13%, -1%, +16%): con 56 contatti di riferimento la fascia è troppo larga per decidere. Il giocatore parte entro 15 s un po' meno spesso a 20-24 barche (da -5 a -7 punti, soglia -10: non dimostrato). I turni da soli (6q) non cambiano niente di visibile.

**Calcolo coi turni, PC di Ale** (0 pause del freno), Fiocco prima del via, media / uno su venti: Chromium 12 barche 4,1 / 7,8 ms, 24 barche 6,3 / 9,2; Firefox 8,4 / 14 e 10,8 / 16. T3 in media (8 ms) in Firefox col Fiocco non passa da 12 in su. Il disegno non è compreso: senza scheda video non si misura.

**Disegnare meno** (`disegno_210.py`, 0 pause): rivali senza marinai da -5% a +6%, lo stesso disegno ripetuto da 0 a +7%: nessun risparmio visibile. Senza le barche fuori schermo da -7% a +2%.

**Costanti nuove (ipotesi nostre):** 11,7 m a barca (la densità di oggi), posti a ±80% della mezza linea (come oggi), riquadro di nascita largo 11,7 m a barca.
