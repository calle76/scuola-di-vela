# Voce 191: percorsi per barca e per giornata (15 dicembre 2026)

**Passo 1, ricerca: fatto. Passo 2, proposta: sotto (fermata 1, nessun codice).**

## Cosa dicono le fonti

**Tempo obiettivo del primo, in minuti**

| Barca | Olimpiadi 2024 (F207 §15.1) | Mondiale giovanile 2025 (F208 §14.1) | Finale olimpica (F207 §15.2) |
| --- | --- | --- | --- |
| Singolo (la nostra Deriva) | 45 | 35 | 20 |
| Doppio col fiocco | 45 | 30 | 20 |
| Doppio veloce col gennaker | 30 | 25 | 20 |

- **Le barche più veloci hanno un tempo più corto, non uguale.** Corregge quello che avevamo scritto il 14 («la durata resta»).
- **La finale è più corta** delle altre regate: 20 minuti per tutte.

**Più giri o lati più lunghi?** (domanda di Ale) **Prima di tutto i lati:** chi posa il campo sceglie la lunghezza secondo la velocità delle barche in quel vento (F163 §F.4.10), con la prima bolina più lunga che il campo e il tempo permettono (F210 §5.1-5.2). **I giri di norma sono due.** I disegni olimpici prevedono 2, 3 o 4 giri, quelli giovanili quasi sempre 2. La classe veloce col gennaker ne vuole idealmente 2, 3 secondo vento e spazio; il catamarano preferisce 2 giri più brevi a 3 giri col tempo pieno (F209).

**Vento leggero:** a regata partita il percorso non si accorcia (F207 §13.4, F208 §9.2): si posa più corto prima. Durante la regata un lato si cambia solo se il primo arriverebbe oltre il 20% fuori dal tempo obiettivo, e resta fra il 50 e il 150% di prima (F210 §12.2).

**Quali percorsi:** nessuna delle due manifestazioni lega nelle istruzioni un disegno a una barca: li sceglie il comitato col segnale. Ci sono bastone (L), con disimpegno (LA, il nostro), **bastone con l'arrivo di lato dopo l'ultima poppa** (LG e LR; col disimpegno LGA e LRA) e trapezio interno o esterno (I, O). Nel trapezio il lato al lasco è circa due terzi della bolina, a 110° dal vento per le barche senza spinnaker e 120° con (F210 §5.4-5.5). **Il triangolo non c'è** in nessuna delle due: il nostro resta un percorso plausibile da circolo, non olimpico.

**Limiti:** due manifestazioni di alto livello, più le linee guida di una classe. Non dicono cosa fa un circolo: lo chiede già la domanda C4 al velista.

## Proposta, in tre pezzi da fare uno alla volta

Il nostro tempo obiettivo in Deriva resta quello di oggi, **18 minuti** a 10-12 nodi (misurato 17,3-18,4).

1. **P1, lati più corti col vento leggero** (la B2 della 176). Oggi la bolina è di 480 m con ogni vento. Stima, non misura, dai tempi della 176: circa 24 minuti a 7 nodi e 26 a 6. Con la regola del 20% il primo deve stare sotto 21,6 minuti: servirebbero circa 430 m a 7 nodi e 390 m a 6. Si prende **il lato più lungo che ci sta**, perché coi lati corti si fanno meno manovre (Ale, 12 dic).
2. **P2, arrivo di lato** (LGA e LRA): stesse boe di oggi, cambia solo l'arrivo; l'ultima parte diventa poppa e poi lasco. È la varietà che costa meno. A sorteggio per tappa.
3. **P3, trapezio:** campo più largo, due boe in più, un lato al lasco vero. Dopo P1 e P2, e solo se la varietà non basta.

Per le barche dopo, in proporzione (Mondiale giovanile, 35 : 30 : 25): Fiocco circa 15 minuti, Gennaker circa 13. Sono ipotesi nostre, da rivedere quando le barche ci saranno.

**Criteri di P1** (attese nostre, scritte prima; semi nuovi 191001-191300, regate lunghe a bastone, Chromium e Firefox):

| # | Cosa | Soglia |
| --- | --- | --- |
| Q1 | Arrivo mediano del primo a 6, 7 e 8 nodi | non oltre 21,6 minuti (+20%), non sotto 16 |
| Q2 | A 10 e 12 nodi | regate identiche al bit a oggi |
| Q3 | Virate per bolina dei rivali col vento leggero | non oltre il 20% in meno di oggi |
| Q4 | Contatti per regata, barche fuori tempo | non oltre +10% di oggi; fuori tempo non oltre 0,5% |

Lunghezza scelta su altri semi (191301-191400) fra 360, 400, 440 e 480 m per ogni vento. **Rischio:** il lato più ventoso delle giornate leggere (voce 178) è tarato sui lati di oggi: da ricontrollare.

## Esito di P1 (18 dicembre 2026)

**Scelta** sui semi 191301-191400 (giro 50231531134, 800 regate, 0 errori), primo mediano in minuti:

| vento | 360 m | 400 m | 440 m | 480 m (oggi) |
| --- | --- | --- | --- | --- |
| 6 nodi | **20,3** | 22,3 | 23,8 | 25,9 |
| 7 nodi | 18,1 | 19,6 | **21,2** | 23,0 |
| 8 nodi | 16,6 | 18,0 | 19,6 | **20,9** |

Con la regola scritta prima (il lato più lungo sotto 21,6): 6 nodi 360 m, 7 nodi 440 m, 8 nodi come oggi. Patch `sperimentale/voce-191/v1446.patch` (interruttore `V191`; corregge anche `collaudo_percorso_lungo.py` P2, che si aspettava sempre 573 m).

**Conferma** sui semi 191001-191300, mai guardati (giri 50259671086 e 50259689196; 600 regate leggere e 120 forti per versione, 0 errori; il lato vero letto in ogni regata: 453, 533, 573 m):

| # | gioco com'è | con la patch | soglia | |
| --- | --- | --- | --- | --- |
| Q1 primo mediano 6 / 7 / 8 nodi | 26,0 / 23,1 / 21,0 | **20,4 / 21,3 / 21,0** | 16-21,6 | sì |
| Q2 10 e 12 nodi | | 120 su 120 identiche al bit | tutte | sì |
| Q3 virate per bolina 6 / 7 nodi | 9,07 / 8,29 | 7,20 / 7,65 | al più −20% | **6 nodi −20,6%: no**; 7 nodi −7,7% sì |
| Q4 contatti per regata 6 / 7 nodi | 0,385 / 0,360 | 0,295 / 0,330 | al più +10% | sì |
| Q4 fuori tempo | 0 | 0 | al più 0,5% | sì |

**Non passa per Q3 a 6 nodi, di 0,6 punti.** Detto, non deciso: la bolina è più corta del 25% e le virate calano del 20,6%, quindi le virate al metro crescono un poco (0,0189 → 0,0200); la soglia contava le virate per bolina e non al metro, e cambiarla adesso sarebbe cambiarla dopo il risultato. Decide Ale: (a) entra tutta, con Q3 a 6 nodi fuori dichiarato; (b) entra solo 7 nodi (440 m), 6 nodi resta a 480 m e 26 minuti; (c) 6 nodi a 400 m, da rimisurare (sui semi di scelta il primo ci mette 22,3 minuti: Q1 probabilmente no).

Non misurato: il rischio della voce 178 (il lato più ventoso tarato sui lati di oggi) e i collaudi del gioco con la patch.

**Ale (18 dic): (a), entra tutta, con Q3 a 6 nodi fuori dichiarato.** Controlli prima di pubblicare, soglie scritte prima di misurare:
- **L1, il lato più ventoso (voce 178) coi lati nuovi:** `sperimentale/voce-178/misura_lato_leggero.py`, semi nuovi 191401-191700, gioco e patch sugli stessi semi. Sulle regate a 6 e 7 nodi (le sole che cambiano), con la patch: chi fa la bolina nella metà forte batte chi la fa nella debole in almeno il 60% delle coppie (C7 della 178), con un guadagno fra il 2 e l'8%. Se C7 con la patch stesse sotto il 60% ma non più di 5 punti sotto il gioco com'è sugli stessi semi, lo si riporta (con circa 200 coppie lo scarto casuale è di circa 3,5 punti).
- **L2:** a 8 nodi le regate della misura identiche al bit fra gioco e patch.
- **K:** `collaudo_percorso_lungo` (P2 corretto per i lati nuovi), Chromium e Firefox; `polare.js`, `raffiche_e_virate.js`, `collaudo_versione`.

**Esito dei controlli (18 dic): passano tutti** (L1 64,2% e 3,2%; L2 400 su 400; K verdi). **P1 nel gioco con la 1.4.46.** Prossimo: P2, arrivo di lato.

## P2, l'arrivo di lato (proposta, 18 dicembre 2026; fermata 1, nessun codice)

**Cosa dicono le fonti** (F207, Addendum C, disegni LG, LR, LGA, LRA, guardati il 18 dic): dopo l'ultima poppa si gira una delle due boe del cancello, la sinistra (4s) per LG e la destra (4p) per LR guardando verso il basso del campo, e si va a una linea d'arrivo **posata di lato e più in basso della linea di partenza**, fra la barca giuria d'arrivo e una boa. Il lato d'arrivo nel disegno è un lasco largo, lungo circa una volta e mezza la distanza fra il cancello e la linea di partenza. Il disegno non dà le misure: sono stime nostre lette sul disegno.

**Modello più semplice:** nelle regate lunghe a bastone col disimpegno (il nostro LA), a sorteggio per tappa, metà dei tornei con l'arrivo di oggi e metà con l'arrivo di lato, sinistro o destro a sorte (LGA, LRA). Dopo l'ultima poppa si gira la boa del cancello dal lato dell'arrivo, poi si va alla linea d'arrivo nuova. Boe, linea di partenza e lunghezza della bolina (anche quella del P1) non cambiano.

**Costanti nuove (ipotesi nostre, dal disegno):** linea d'arrivo larga 40 m come il cancello, il suo centro 130 m dal centro del cancello, a 125° dal vento (lasco largo, fra i 110-120° dei trapezi di F210 §5.4-5.5 e la poppa), dal lato della boa girata.

**Criteri** (attese nostre, scritte prima; semi di scelta 191701-191800, conferma 191801-192100 mai usati; Chromium e Firefox):

| # | Cosa | Soglia |
| --- | --- | --- |
| R1 | Arrivo mediano del primo, arrivo di lato contro arrivo di oggi, stessi semi | entro ±10% (il P1 resta valido) |
| R2 | I rivali arrivano: non arrivati | non oltre +5% di oggi |
| R3 | Il giro della boa del cancello prima dell'arrivo: giri dei rivali oltre 60 s | non più di oggi |
| R4 | Contatti per regata | non oltre +10%; contatti sulla linea d'arrivo riportati a parte |
| R5 | La giuria della linea: chi taglia la linea nuova è arrivato, chi la taglia dal lato sbagliato no | un collaudo nuovo con 4 casi fatti a mano (giusto, al contrario, fuori dalle boe, girata la boa sbagliata), tutti giusti; controprova: col controllo spento almeno uno sbagliato |
| R6 | Arrivo di oggi | regate identiche al bit quando il sorteggio dà l'arrivo di oggi |
| R7 | Disegno: la linea d'arrivo nuova si vede sulla mappa e nella moviola | schermate guardate; pannello 1360x650 senza pixel di eccesso |
| K | `percorso_lungo`, `giri_avversari`, `regola18`, `avversari_deriva` (caso 83 noto) | verdi o noti |

**Rischi:** il pilota dei collaudi e la guida dei rivali conoscono solo l'arrivo sulla linea di partenza (da insegnare: rotta verso la linea nuova, layline del lasco); la registrazione e la moviola devono sapere dov'è la linea; la Coach e le lezioni che parlano dell'arrivo vanno rilette.

**Modello:** Opus. **Aspetta il via di Ale.**
