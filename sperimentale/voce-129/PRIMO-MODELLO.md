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

## Risultati (1° gennaio 2027)
Criteri e codice sono nel commit `b4b6299`, prima del calcolo. Uscite: `modello_velocita.txt`, `diagnosi_modello.txt`, `confronto_tabella_classe.txt`.

Moltiplicatore regolato sul 49er: **0,70**.

| | Esito |
|---|---|
| C1 velocità utile 49erFX | **Non passa:** scarto medio 13,7%, massimo 27% |
| C2 velocità della barca 49erFX | **Non passa:** scarto medio 11,9%, massimo 34% |
| C3 angolo migliore in poppa | Passa, 5 su 5: 134-144° |
| C4 poppa piena più lenta | Passa, 5 su 5 |
| C5 moltiplicatore | Passa, ma **proprio sul limite** (0,70): lo scafo del modello frena troppo, o alle vele manca spinta |
| C6 ipotesi oltre 11 nodi | Passa: C1 e C2 non passano in nessuna delle due |

**Controprova sulla tabella della classe 49er (F287), trovata dopo e mai usata per regolare.** Nessuna soglia scritta prima: è un confronto, non un esame.

| Vento | Bolina, utile | Poppa, utile |
|---|---|---|
| 6,5 | −7% | −22% |
| 10 | +12% | −12% |
| 13,5 | 0% | −2% |
| 17 | −3% | +26% |

I venti 6,5, 10, 13,5 e 17 li abbiamo scelti noi dentro le fasce. Oltre i 15 nodi la classe scrive per la poppa la stessa velocità della fascia 12-15.

## Cosa si capisce
- **Poppa con vento leggero: troppo lento** (dal 9 al 22% in meno). Con un decimo di vento in più lo scarto si riduce molto, quindi può pesare anche l'incertezza sul vento misurato. Uno studio sul Laser (F17) trova lo stesso difetto con le stesse curve di vela, e là il vento non basta a spiegarlo.
- **Bolina con vento medio: troppo veloce,** soprattutto la 49erFX (+27% e +18%). Mettendo i velisti a 2,0 m dal centro invece che a 2,8 scende a +13% e +1%. Il 2,8 era un conto nostro; 2 m è la misura dello skiff di Torino (F281). È un indizio visto **dopo**, da provare su altri dati.
- **Poppa oltre 15 nodi: troppo veloce,** perché al modello mancano onde, prua che s'infila e prudenza. È anche la zona dove la resistenza è inventata.
- Non è la partenza da fermi: cercare un secondo pareggio più veloce non cambia la velocità utile in nessuno dei 10 casi.

## Prossimo passo
Seconda versione: velisti a 2,0 m, aria e scarico delle vele come in F17, spinta del gennaker confrontata con F4. La 49erFX ormai è stata guardata, quindi serve una prova nuova: un'altra barca col gennaker, con soglie scritte prima.
