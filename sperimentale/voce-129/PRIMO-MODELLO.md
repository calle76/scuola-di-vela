# Terza barca (129): primo modello delle velocità

Conto fermo in `modello_velocita.py`: a ogni vento e a ogni angolo cerca la velocità a cui spinta e freno si pareggiano. Non è il gioco: niente manovre, onde, raffiche o rovesciate. Via di Ale, 1° gennaio 2027.

## Com'è fatto
- **Vele:** curve di randa, fiocco e gennaker sulla linea di mezzo dei documenti ORC 2026 (tabelle 5.2, 5.5, 5.9), più il freno dovuto alla portanza. Se la barca sbanda troppo si scaricano le vele.
- **Scafo:** resistenza misurata di uno skiff (F179), in proporzione al peso e alla lunghezza. **Oltre 5,7 m/s (11 nodi) è un'ipotesi**: si allunga in linea retta e, per controllo, col quadrato della velocità.
- **Raddrizzamento:** equipaggio al trapezio a 2,8 m dal centro (conto nostro su F280), braccio 3,66 m.
- **Ipotesi nostre:** randa e fiocco del 49er 15,0 e 6,2 m² (la fonte dà solo 21,2 in tutto); altezza vele 49er 7,8 m; equipaggi 150 e 130 kg, più 15 kg di vestiti e attrezzi; deriva e timone; aria su scafo e persone; media del lato uguale al 95% della velocità ferma, per manovre e boe.

## Prova, scritta prima di calcolare
Misure: F230, GPS in regata. Vento: il mezzo di ogni fascia, tagliata sul vento che c'era davvero. 49er 6,75 e 9,8 nodi; 49erFX 6,2, 10 e 12,4.
**Un solo numero si regola** (il moltiplicatore della resistenza), solo sul 49er. Poi si calcola la 49erFX senza toccare niente.

| | Criterio (soglie nostre) |
|---|---|
| C1 | 49erFX, 6 velocità utili (verso il vento o sottovento): scarto medio entro il 10%, nessuno oltre il 20% |
| C2 | 49erFX, 6 velocità della barca: stesse soglie |
| C3 | Angolo migliore in poppa col gennaker fra 125° e 150° dal vento vero, per tutti e 5 i casi |
| C4 | In poppa piena si scende più piano che all'angolo migliore, in tutti e 5 i casi |
| C5 | Il moltiplicatore regolato sta fra 0,7 e 1,3: fuori, il modello sbaglia qualcos'altro |
| C6 | Con l'altra ipotesi sopra gli 11 nodi C1 e C2 non cambiano esito |
