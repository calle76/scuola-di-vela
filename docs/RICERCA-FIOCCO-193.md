# Ricerca sul fiocco (voce 193) — prima tornata, 15 dicembre 2026

Chiesta da Ale: «ampia ricerca sulla fisica delle prossime barche. partirei dal fiocco», insistendo oltre le prime ricerche. Qui: cosa abbiamo trovato per ognuno dei buchi, con i numeri, e cosa resta. Nessun codice del gioco toccato. Copie dei testi in `fonti-pdf/fiocco-193/` (fuori da git).

**In breve:** cercando in giapponese è uscito quello che in inglese non c'era: i coefficienti **in numeri** di una vera deriva a due (il 470), con randa e fiocco insieme, lo scafo, il timone e le velocità attese per ogni andatura (F211-F213), e una galleria del vento con **fiocco da solo, randa da sola, tutte e due, e a farfalla** (F214). Finora avevamo solo grafici da leggere a occhio (F4).

| Buco di partenza | Trovato | Numeri | Stato |
| --- | --- | --- | --- |
| Forze delle due vele insieme | F212 (foglio di calcolo), F214 (galleria) | Spinta 0,19 a 20° apparenti, 0,41 a 30°, 0,85 a 50°, 1,32 a 80-90°, 1,27 a 100°. Forza di lato 1,25 a 20°, massimo 1,51 a 40°, 0,62 a 100° | **chiuso** |
| Una vela per volta | F214, fig. 15 e 16 (letti dal grafico) | Fiocco: portanza massima 1,56 a 19° (pancia 14%), poi cala piano. Randa: 1,22 a circa 27°, poi scende di colpo a circa 1,0 | **chiuso** |
| Ombra della randa sul fiocco | F215 (tabella ORC), F4 | Portanza del fiocco 1,45 a 50°, 1,25 a 60°, 0,40 a 100°, 0 a 150° apparenti: un calo **graduale**, non un taglio. Barche a chiglia | **buono**; il prototipo spegne tutto fra 95° e 107° |
| Farfalla | F214, fig. 10 | Spinta circa 1,2 fra 150° e 180°, con un'asta che tiene fuori il fiocco | **chiuso** (una fonte) |
| Centro velico | F212, F213 | Di bolina circa 10 cm più avanti e 20-30 cm più in basso del centro geometrico; dal traverso si sposta indietro | **chiuso** |
| Scarroccio e timone | F212 | Con 5 m/s di vento: scarroccio 4,6° a 30°, 3,5° a 50°, 1,6° a 90°; timone sotto 1° a barca dritta, 4-5° con 20° di sbandamento | **chiuso** |
| Resistenza in due | F211, F212 (tre prove di traino) | 5,3 kg a 2 m/s, 18 a 3, 37 a 4, 48 a 5. Spostare l'equipaggio avanti o indietro cambia poco | **chiuso** |
| Velocità attese | F211-F213 | Con 5 m/s: 4,9 nodi a 40°, 6,2 a 60°, 6,85 a 90°, 5,9 a 120°. In bolina, il meglio verso il vento è a 40-42° | **chiuso** (calcolate) |
| Velocità misurate in acqua, bolina | F213, fig. 6 e 7 (letti dal grafico) | Regata di Enoshima 2004, media della flotta / uno dei migliori, in nodi: 5,3 / 5,4 a 5 m/s, 5,6 / 5,85 a 6, 6,1 / 6,5 a 8, 6,5 / 6,95 a 10. Verso il vento: 3,55 / 3,8, 3,7 / 3,95, 3,95 / 4,2, 4,1 / 4,35. Angolo col vento del migliore, scarroccio compreso: da 44° a 4 m/s a 52° a 11. Vento misurato a 1 km dal campo | **chiuso** (calcolo alto da 8 m/s in su) |
| Virata misurata | F4, fig. 5 e 6 (letti dal grafico) | Sei virate di un 470 vero con 6-7 m/s: da circa 6,5 nodi a un minimo fra 2 e 3,5, poi circa 10 s per tornare vicino alla velocità di prima | **chiuso** |
| Raddrizzamento in due | F4, fig. 4 (calcolato) | Senza trapezio al più circa 60 kg·m, a 30° di sbandamento; col trapezio circa 220, a 20-25° | **chiuso** |
| Vento forte | F213 | 80 kg al trapezio a 1,7 m: vele piene fino a 6 m/s, all'80% a 8, al 65% a 10 | **chiuso** (ipotesi loro sul calo) |
| Virata col fiocco a collo | F216 (tesi, tabella 14) | Momento che gira la barca, fiocco che sbatte / a collo: +0,12 / −0,13 a 15° apparenti, +0,06 / −0,19 a 5°, +0,01 / −0,21 a 0° (il segno meno aiuta la virata). Spinta quasi uguale: −0,11 / −0,12 a 5°, −0,20 / −0,16 a 0° | **chiuso** per barche da Coppa America; per una deriva va riportato in scala |

## Due controlli fatti (`sperimentale/voce-193/verifica_470.py`)

- **I dati sono letti bene.** Dalle sole tabelle rifacciamo le loro velocità a 11 andature: scarto 0,27 nodi a 30°, 0,22 a 40°, sotto 0,2 da 50° in su. Di bolina stretta loro smussano la curva della spinta, noi andiamo dritti fra i punti.
- **Sommare la curva della randa e quella del fiocco basta in bolina, non al traverso.** Con le curve ORC la spinta torna entro 0,06 fra 20° e 50° apparenti, ma è più bassa di 0,22-0,26 fra 70° e 100° (misurato 1,24-1,32, somma 1,02-1,08), e la forza di lato è più bassa da 30° in su (fino a 0,44). Le curve ORC sono di barche a chiglia e senza lo scafo, che nella galleria invece c'era: non è la prova che manchi un effetto fra le vele.

## Cosa cambia per il prototipo

1. **Un bersaglio vero:** il modello a due vele si può tarare sulle forze misurate di un 470 (F212), e poi si controlla sulle velocità, che sono un dato diverso.
2. **L'ombra va resa graduale:** oggi il fiocco si spegne fra 95° e 107°, per colpa del limite della scotta che non ha fonte.
3. **Il fiocco va in stallo prima e più dolcemente della randa** (19° contro 27°): oggi non sappiamo se il prototipo lo fa.
4. **La farfalla si può fare** con un numero misurato.
5. **Anche il fiocco a collo:** tenerlo a collo in virata conviene quasi sempre rispetto a lasciarlo subito (F216), se l'equipaggio lo tiene bene. È la differenza fra le due vele che chi gioca sentirebbe di più.

## Cosa resta da cercare

Velocità misurate al traverso e in poppa (di misurato abbiamo solo la bolina); poi le barche dopo il fiocco (gennaker, trapezio, catamarano).

**Passo dopo:** una proposta per il modello a due vele con criteri e soglie, prima di toccare il prototipo.
