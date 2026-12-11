## 20. Tappa 3 pronta per il via: il lato con più vento (11 dicembre 2026; scelta di Ale «b»; fermata 1, il codice non cambia)

**Modello più semplice plausibile.** In ogni regata lunga un lato del campo, sinistro o destro guardando il vento e sorteggiato, ha **più raffiche e meno cali**. Si fa spostando dove nascono raffiche e cali di traverso al vento (`campoNasce`, voce 165), senza cambiarne il numero né la forza: il vento medio del campo resta quello di oggi, cambia solo dove sta.
- `PRESS_LATO` = 0,65: quota delle raffiche nate nella metà forte (oggi 0,5); i cali al contrario (0,35). **Ipotesi nostra**: le fonti (F102, F173, F180) dicono che il lato con più vento esiste e va scelto, non quanto pesa.
- Il lato si vede **solo dall'acqua** (raffiche più scure, già disegnate): nessuna scritta e nessun avviso del Coach.
- Vale in tutte le giornate di vento (1.4.27); nella Scuola niente.

**Rivali (§3 bis, la tappa entra solo con la loro parte).** Prima del via ogni rivale conta le raffiche che vede entro `VISTA` (60 m principianti, 150 esperti) a sinistra e a destra della boa, e se una parte ne ha almeno una in più fa più lungo il primo bordo verso quella. Conta solo quello che vedrebbe un velista, mai il vento di tutto il campo. Da leggere nel codice alla fermata 2: come oggi il rivale sceglie il primo bordo e quanto lo tiene.

**Criteri (attese nostre, scritte ora; semi di guardia 7001-7300, conferma su 7301-7600 mai guardati):**
- **C7** il pilota che va verso il lato forte batte quello che va dall'altra parte in almeno 60 regate su 100, con un guadagno mediano fra il 2 e l'8% del tempo di bolina.
- **C8** fra rivali con le stesse doti, le regate vinte dal più forte non più di 10 punti sotto il valore di oggi.
- **R1** col pilota dei collaudi contro gli esperti, il distacco medio entro ±10% di quello di oggi (i rivali non diventano più facili).
- **C3** vento medio sentito in bolina entro ±5%.
- **W3** su 900 regate intere: contatti e non arrivati non oltre +5%.
- **N0, C9, K7** come sempre: interruttore spento = gioco identico al bit, calcolo non oltre +10%, pannello a 1360x650.

**Rischi.** Se il lato forte pesa troppo la regata si decide al primo bordo (C7 ha anche il tetto dell'8%); se i rivali non lo vedono, gli esperti diventano più facili (R1). Con le giornate «dal mare» i salti sono piccoli e il lato può contare più dei salti: è plausibile, ma va guardato.

**Serve da Ale:** il via.

## 21. Tappa 3: esito sui semi di guardia (11 dicembre 2026; via di Ale; il gioco non cambia)

Patch `sperimentale/voce-137/lato.patch` (accesa: `lato_on.patch`), strumento `misura_lato.py`. Giro 48864076284 (semi 7001-7300, 4 varianti) e 48864093668 (900 regate intere, 86001-86900).

| # | Soglia | Misura | Esito |
| --- | --- | --- | --- |
| **C7** | forte batte debole in almeno 60 su 100, guadagno 2-8% | **143 su 286 (50%)**, guadagno mediano 0,1 s (0,0%) | **non passa** |
| C3 | vento in bolina entro ±5% | 1,0712 → 1,0727 (+0,1%); il pilota nella metà forte sente 1,0856, in quella debole 1,0494 (+3,4% fra le due) | passa |
| C8 | non più di 10 punti sotto | 43,0% → 44,3% | passa |
| R1 | distacco entro ±10% | −21,2 → −22,7 s (+7%) | passa |
| W3 | contatti e non arrivati non oltre +5% | contatti 629 → **681 (+8,3%)**, alla boa 12 → 18; non arrivati 908 → 913 | **non passa** |
| C9 | non oltre +10% | 0,069 → 0,077 ms per passo (+12%) | **non passa** (di poco, misura di tempo) |
| — | rivali | verso il lato forte 319, verso l'altro 302, nessuna scelta 279 su 900: **contando le raffiche non lo riconoscono** | |

**Perché (lettura):** spostare il 65% delle raffiche su una metà dà solo il 3,4% di vento in più a chi ci sta; e in bolina la raffica aggiunge appena il 2-5% di velocità (misura dell'11 dic, voce 175), quindi il guadagno sparisce nel rumore dei salti. Anche i rivali, che contano poche raffiche entro 60-150 m, sbagliano quasi una volta su due. **La tappa così non entra.** Una variante più forte (per esempio una differenza fissa di vento fra i due lati, come i 5 nodi di Sydney, F173) sarebbe una proposta nuova, da scegliere su questi semi e confermare su 7301-7600: decide Ale.

## 22. Tappa 3, seconda prova: un lato col vento medio più forte (11 dicembre 2026; «sì» di Ale; il gioco non cambia)

Patch `lato2_06/10/15.patch`: raffiche come oggi (LATO_P 0,5), vento medio più forte da un bordo all'altro del campo del 6, 10 o 15% (±150 m dall'asse, F173); i rivali indovinano il lato con probabilità 0,55 (principianti) e 0,75 (esperti), ipotesi nostre. Giri 48870122968, 48870141658, 48870158817 (semi 7001-7300).

| Differenza | vento in bolina, forte / debole | C7 forte batte debole (≥ 60%) | guadagno mediano (2-8%) | C8 (≥ 33%) | R1 (±10%, −21,2 s) |
| --- | --- | --- | --- | --- | --- |
| 6% | 1,082 / 1,057 | 140 su 287 (48,8%) | −0,5 s (−0,1%) | 37,3% | −22,1 s |
| 10% | 1,095 / 1,046 | 159 su 285 (55,8%) | +2,6 s (0,7%) | 42,7% | −22,3 s |
| 15% | 1,102 / 1,037 | 151 su 284 (53,2%) | +2,3 s (0,6%) | 44,3% | −22,1 s |

**Nessuna variante passa C7: la tappa 3 non entra e non si fa la conferma.** Il conteggio «rivali verso il lato forte» di `misura_lato.py` è sbagliato (conta se il primo bordo andava già dalla parte scelta, non se la parte scelta è quella forte): non si usa.

**Perché (lettura, non misura nuova):** anche con il 6% di vento in più fra i due piloti il guadagno è di 2-3 s su circa 380 s di bolina. Nel gioco, di bolina a 10-12 nodi, più vento dà poca velocità in più (raffica +24% → +2-5%, voce 175; polare 10 → 15 nodi a 45°: 5,2 → 5,5 nodi) e il pilota tiene sempre lo stesso angolo dal vento, quindi non stringe di più nella pressione. Se nelle derive vere, con 10-12 nodi, la pressione valga di più di bolina (velocità e angolo), è una domanda per la fisica (`FISICA-E-TARATURE.md`, confronto con Day 2017) e per il velista, non per questa voce.
