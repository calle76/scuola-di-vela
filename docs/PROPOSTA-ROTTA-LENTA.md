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
