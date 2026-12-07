# Voce 165: raffiche che nascono su tutto il campo (7 dicembre 2026)

**Domanda di Ale (7 dic sera):** «perché durante l'attesa del via c'è sempre una raffica? Non dico di eliminarla, ma nemmeno che ci sia SEMPRE»; poi «le raffiche non possono nascere dal mare?»; **via: «su tutto il campo e sempre».**

## Cosa succede oggi (misurato, non ricordato)

Nelle regate lunghe (gustZona) una raffica nasce ogni 17-39 s (`RAFF_INT`) 150-300 m sopravento a **una barca scelta a caso** (`updateGusts`, js/gioco.js), al massimo 12 in acqua. Le 4 iniziali nascono sopravento al giocatore. Prima del via le sei barche stanno nello stesso centinaio di metri, e così tutte le raffiche finiscono sulla linea.

Nelle 13 regate di Ale con raffiche dal 1° dic (`registrazioni/`, vento sulla barca del giocatore, «in raffica» = oltre +10% del medio; soglia di Claude): almeno una raffica di 5 s o più nei 3 minuti di attesa **in 13 su 13**; **in raffica il 61% del tempo prima del via e il 47% dopo** (primi 10 minuti), più ventoso prima in 11 su 13.

## Proposta

Le raffiche (e i cali) nascono **dal mare**: in punti a caso su tutto il campo, con la stessa densità ovunque, senza guardare dove sono le barche. Prima e dopo il via, nelle regate lunghe (torneo e allenamento di Deriva). Il resto del gioco (Scuola, lezioni, modalità libera) non cambia.

Il modello più semplice che dà una densità uguale dappertutto:

- **Campo:** un rettangolo nelle coordinate del vento: di traverso dalle boe e dalla linea più metà del lato (spazio per i bordi di bolina), in lunghezza da 150 m sopra la boa di bolina a 250 m sotto la linea (attesa prima del via). Si seguono le raffiche il cui centro sta nel campo allargato di 230 m per parte (la raffica più lunga arriva a 224 m dal centro).
- **Nascita:** con un ritmo costante per metro quadro dentro il campo allargato, più quelle che entrano dal bordo sopravento (nate più su, già in vita: età e durata estratte come le avrebbe una raffica nata sopravento). Così la densità è la stessa sulla linea, a metà bolina e alla boa. All'apertura il campo si riempie già con le raffiche «di regime», senza aspettare.
- Una raffica che esce sottovento dal campo allargato si toglie (non tocca più nessuno). Forza, raggio, durata, salto e velocità di deriva **restano quelli di oggi**; cambia solo dove nascono e quante sono in acqua insieme (non più il tetto di 12).
- **Cali:** stessa regola, `CALI_X` volte più radi.
- **Disegno:** le increspature guardano solo le raffiche vicine allo schermo, perché in acqua ce ne saranno di più (costo).

**Prova di funzionamento (7 dic, 2 semi fuori dai gruppi, 9000-9001, solo per vedere che lo strumento funziona):** gioco di oggi in raffica il 60% prima del via e il 38% dopo (la diagnosi torna); con `RAFF_RHO` 2·10⁻⁵ dopo il via 50%, troppo: i tre valori da provare diventano **1,0, 1,3 e 1,6·10⁻⁵** (`r10`, `r13`, `r16`). Raffiche in acqua: 9 oggi, circa 45 con 2·10⁻⁵; tempo per regata uguale (13 s).

**Costante nuova (ipotesi di Claude, da tarare):** `RAFF_RHO`, raffiche per metro quadro. Si sceglie fra tre valori, sui semi di scelta, quello che lascia dopo il via il tempo in raffica più vicino a oggi; si conferma su semi mai usati.

## Criteri (soglie di Claude, scritte prima di misurare)

Regate lunghe di allenamento col pilota (bastone e triangolo), vento letto su tutte le barche ogni secondo; base = gioco di oggi sugli stessi semi.

| # | Cosa | Soglia |
| --- | --- | --- |
| A1 | tempo in raffica (oltre +10%) prima del via, tutte le barche | entro 5 punti da quello dopo il via |
| A2 | regate in cui almeno una barca ha una raffica di 5 s o più prima del via | fra 30% e 95% (non sempre, non mai) |
| A3 | tempo in raffica dopo il via, tutte le barche | entro ±5 punti da oggi |
| A4 | bolina in raffica del giocatore (metro P4 di `collaudo_percorso_lungo.py`) | fra 20% e 40% (come oggi) |
| A5 | uniformità: tempo in raffica in 3 punti fissi (linea, metà bolina, boa) | i tre entro 8 punti l'uno dall'altro |
| A6 | fattore di raffica di 2 minuti (metro NOAA della voce 78) | mediana entro ±0,03 da oggi |
| A7 | raffiche in acqua insieme | si riporta (costo); fotogrammi: `collaudo_prestazioni` se c'è, altrimenti tempo per regata ±20% |
| K | `collaudo_raffiche_al_via.py`, `collaudo_percorso_lungo.py`, `collaudo_moviola_vento.py`; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici | verdi, Chromium e Firefox |

**Semi:** scelta 28001-28200, conferma 28201-28400 (controllati: nessun intervallo usato li tocca). Il gioco cambia anche per i rivali: le regate lunghe non saranno più uguali al bit alle versioni prima; i riferimenti dei confronti al bit delle regate lunghe passano alla versione nuova.

## Rischi

- Più raffiche in acqua: costo di calcolo nel vento di ogni barca e nel disegno (A7).
- Il campo è disegnato sul percorso: una barca molto fuori dal campo (oltre 230 m) non trova più raffiche. Si riporta quante volte succede.
- Le misure della voce 114 (giri B) sono fatte col vento di oggi: dopo questa voce la base delle misure della 114 cambia.

## Esito sui semi di scelta 28001-28200 (giro 47900887788, 7 dic notte)

200 regate per configurazione, Chromium. Con l'interruttore spento (`off`) la patch dà le stesse righe al bit del gioco di oggi (tempi esclusi).

| | oggi | r10 | r13 | r16 |
| --- | --- | --- | --- | --- |
| A1 in raffica prima / dopo il via | 60,7 / 45,1 (+15,6) | 21,2 / 22,6 | 28,0 / 27,8 | 33,9 / 32,9 (+0,9) |
| A2 regate con raffica prima del via (giocatore) | 100% (100%) | 84% (76%) | 94% (90%) | 95% (93%) |
| A3 dopo il via, scarto da oggi | — | −22,5 | −17,3 | **−12,2** (soglia ±5) |
| A4 bolina in raffica del giocatore | 23,9% | 12,2% | 15,5% | **18,5%** (soglia 20-40%) |
| A5 linea / metà / boa dopo il via | 40,9 / 38,5 / 18,5 | 22,7 / 23,6 / 23,7 | 27,3 / 27,6 / 27,5 | 32,9 / 33,3 / 32,8 |
| A6 fattore di raffica 2 min (metà bolina) | 1,142 | 1,127 | 1,136 | 1,142 |
| A7 raffiche in acqua (media, massimo); tempo per regata | 8,8, 15; 3,7 s | 23,5, 45; 3,9 s | 30,5, 55; 3,9 s | 37,9, 64; 3,9 s |
| arrivo del giocatore (mediana) | 619 s | 630 | 631 | 629 |

**Nessuna densità passa tutti i criteri.** A3 e A4 non passano con nessuna delle tre. Lettura (Claude): anche dopo il via le barche di oggi stanno in raffica più del mare intorno, perché le raffiche nascono sopravento a loro. Lo si vede dai punti fissi: 41% sulla linea, 38% a metà bolina, 18% alla boa, dove le barche passano poco. A3 e A4 erano scritti come «come oggi», quindi chiedono di tenere anche questo effetto. Il metro con una fonte (A6, il fattore di raffica confrontato con le stazioni NOAA della voce 78) con r16 è identico a oggi. Per far passare A3 e A4 servirebbe circa r24, ma allora la raffica prima del via ci sarebbe quasi sempre (A2 sopra il 95%) e il fattore di raffica salirebbe sopra quello di oggi. Le soglie non si cambiano: la scelta va ad Ale.

## Conferma sui semi 28201-28400 (r16, scelta di Ale; giro 47912441164, Chromium)

| | oggi | r16 | soglia | passa |
| --- | --- | --- | --- | --- |
| A1 in raffica prima / dopo il via | 62,6 / 45,9 (+16,7) | 30,9 / 32,7 (−1,9) | entro 5 punti | sì |
| A2 regate con raffica prima del via (giocatore) | 100% (100%) | **97%** (92%) | 30-95% | **no, di 2 punti** |
| A3, A4 | 45,9; 23,3% | 32,7; 18,9% | — | scelta di Ale (DECISIONI, 7 dic) |
| A5 linea / metà / boa dopo il via | 40,4 / 39,1 / 19,1 | 31,6 / 33,0 / 33,1 | entro 8 punti | sì |
| A6 fattore di raffica 2 min | 1,140 | 1,145 | ±0,03 | sì |
| A7 raffiche in acqua; tempo per regata | 8,8 (15); 3,4 s | 37,6 (64); 3,6 s | si riporta | — |

A2 conta «almeno una barca su sei ha 5 s di raffica in 3 minuti»: con raffiche uguali dappertutto e in raffica il 31% del tempo, quasi ogni partenza ne ha una per qualcuno. Per il giocatore è il 92%, e prima del via passa in raffica la metà del tempo di prima (31% contro 63%). Il numero si riporta com'è.

**Collaudi K** (giri 47912419033, 47912425617, 47912433137): `collaudo_raffiche_al_via` e `collaudo_moviola_vento` verdi in Chromium e Firefox. `collaudo_percorso_lungo` verde in Chromium, **rosso in Firefox**: P4 triangolo, bolina in raffica 5% su 5 regate (soglia 12%). Con le raffiche sparse su tutto il campo 5 regate sono poche: sui 400 di scelta e conferma, un gruppo di 5 regate resta sotto il 12% dal 3 al 8% delle volte. Per capire se Firefox va diverso, la conferma gira anche in Firefox (giro 47915666924).

**Conferma in Firefox** (stessi semi, giro 47915666924): oggi 60,1 / 45,1; r16 in raffica prima 31,9% e dopo 33,6% (A1 −1,7, sì); A2 94% (giocatore 89%, sì); A5 32,7 / 33,4 / 33,8 (sì); A6 1,144 contro 1,141 (sì); bolina in raffica 18,4%, come in Chromium. Firefox non va diverso. Il rosso di P4 è il caso su 5 regate: in Firefox un gruppo di 5 regate resta sotto il 12% dal 7 al 9% delle volte. **A7:** tempo per regata senza disegno 3,5 → 4,8 s in Firefox (+37%, oltre il ±20% scritto), 3,4 → 3,6 s in Chromium (+6%). Si misura il costo di un fotogramma con il disegno (sotto).
