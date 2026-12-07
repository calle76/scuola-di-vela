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
