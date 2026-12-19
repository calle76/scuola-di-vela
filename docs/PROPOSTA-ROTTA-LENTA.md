# Rotta ottimale più lenta della barca (19 dicembre 2026; difetto chiaro, si corregge subito)

**Da dove viene.** Regata di Massimo del 18 dicembre, 22:19, vento 7 nodi: la «rotta ottimale» ci mette 22:33, lui 21:10. Non andava più forte della tabella delle velocità (prima bolina: 3,90 nodi contro 3,96): sbaglia la strada calcolata.

**Quanto succede** (`sperimentale/rotta-lenta/misura_rotta_lenta.py`, giro 50424999415, semi 1-40, 6-7-8 nodi, 698 barche arrivate): rotta più lenta della barca in 9, nessuna rotta in 9. Tutte col salto di vento che gira sempre dalla stessa parte.

**Causa** (seme 25, 6 nodi, barca 1, rotta stampata punto per punto): `rotLato` tiene per ogni settore di 2° e per mure il solo punto più lontano dall'origine del lato. Col vento girato di 25-30° l'ultimo pezzo per girare la boa è quasi di traverso e non allontana dall'origine: quei punti perdono contro chi tira dritto. La rotta è alla boa a 300 s, la supera di quasi 200 m e la gira a 474 s.

**Correzione:** entro `ROT_VIC` (40 m) dal centro di boa, cancello o arrivo si tengono anche i punti di una griglia di `ROT_CELLA` (4 m), uno per cella, mure e stato del giro. Le due misure sono ipotesi nostre. `rot.vicSpento` la spegne (controprova).

**Criteri, scritti prima di misurare la correzione:**

| # | Cosa | Soglia |
| --- | --- | --- |
| V1 | Semi 1-40 e semi nuovi 101-140, 6-7-8 nodi: rotta più lenta della barca oltre l'1% (tolleranza già in uso, voce 66), o nessuna rotta | 0 |
| V2 | Controprova sugli stessi semi, correzione spenta | almeno 10 casi sui semi 1-40 |
| V3 | Rotta nuova contro vecchia, barca per barca | mai più lenta di oltre 5 s; mediana della differenza entro ±0,5% |
| V4 | Tempo di calcolo | mediana al più +25% |
| V5 | Vento 10-12 nodi, semi 101-120 | come V1 e V3 |
| V6 | Collaudi della rotta, del Coach e della moviola | verdi, o cambiati al bit e dichiarati |

## Prima misura (giri 50427420998, 50427424023, 50427426988; 1549 barche)

| # | Risultato | |
| --- | --- | --- |
| V1 | 0 su 1549 rotte più lente oltre l'1% o mancanti | sì |
| V2 | correzione spenta: 16 casi sui semi 1-40 (29 in tutto) | sì |
| V3 | mediana −0,8 / −1,1% (circa 10 s più veloce: anche le boe girate bene si giravano un po' larghe); **20 su 1549 più lente di 5-12 s** | **no** |
| V4 | tempo di calcolo 1,14-1,19 volte | sì |

**Perché 20 sono più lente:** il calcolo procede lato per lato e tiene un numero limitato di punti; con punti in più cambiano anche quelli che restano. Guardate 10 regate: la differenza nasce quasi tutta in una bolina, poi si trascina.

**Difetto trovato controllando V3, che i criteri non guardavano:** 2 rotte su 31 (fra i casi peggiori) passavano **dentro** la boa, a meno di 1 m dal centro, e la giravano dal lato sbagliato. Correzione: nessun passo a meno di `ROT_BOA` (2 m) dal centro della boa. **Criterio nuovo, V7** (dichiarato dopo la prima misura): boe girate dal lato giusto in tutte le rotte, col metro di `misura_giro_boa.py` (la regola del gioco). Semi di conferma mai guardati: 201-240.

## Seconda misura, sul codice definitivo (giri 50445103341, 50445105935, 50445108558; 1557 barche, 19 dic)

| # | Risultato | |
| --- | --- | --- |
| V1 | 0 su 1557 rotte più lente oltre l'1% o mancanti (semi 1-40, 201-240; 10-12 nodi 101-120) | sì |
| V2 | correzione spenta: 16 casi sui semi 1-40 | sì |
| V3 | mediana da −0,65 a −1,00% (7-12 s più veloce); **42 su 1557 più lente di oltre 5 s, la peggiore +23,7 s** (in 6 la rotta vecchia girava male la boa, quindi il suo tempo non vale; nelle altre la peggiore è +18,0 s) | **no, tutte e due le parti** |
| V4 | 1,13-1,18 volte | sì |
| V5 | 10-12 nodi: V1 sì, V3 no come sopra | in parte |
| V7 | boe girate male: 0 su 1557; con la correzione spenta **113** | sì |

**Perché entra con V3 fuori:** il criterio presumeva che la rotta vecchia fosse giusta. Girava male la boa in 113 casi su 1557 e quelle giuste si giravano larghe. Nessuna rotta nuova è più lenta della barca vera, che era il difetto. Resta vero che 36 rotte peggiorano di 5-18 s rispetto a una vecchia valida: il calcolo non trova sempre la rotta migliore.

**Dalla revisione indipendente (19 dic):** la distanza di 2 m vale per la boa che si sta per girare, non per quella appena girata: quando dopo la boa si torna giù la rotta può passarle sopra (17 percorsi corti su 18; anche prima, 16 su 18). Difetto vecchio, voce 199.
