# Terza barca (129): secondo modello delle velocità

Segue `PRIMO-MODELLO.md`. Codice: `modello_velocita_2.py`. Sempre un conto fermo, fuori dal gioco.

## Cosa cambia
- **Raddrizzamento, una regola per tutte le barche:** al trapezio il peso sta a mezza larghezza + 0,95 m; seduti fuori bordo a mezza larghezza + 0,35 m (ipotesi). Lo 0,95 viene da F281: 2 m su una barca larga 2,10. Per il 49er fa **2,40 m**, non i 2,0 indicati nel primo rapporto, che non tenevano conto delle ali.
- **Lasco della randa** (F17): di bolina si può ridurre l'angolo della randa, oltre a smagrire le vele.
- **Aria su scafo, albero e persone** calcolata dalla larghezza, come in F17 e nei documenti ORC, invece di un numero fisso.
- **Taratura:** ancora un solo numero (moltiplicatore della resistenza), sul 49er con F230 e con F287 fino a 13,5 nodi.
- Ipotesi sulle barche nuove: equipaggio 29er 130 kg (uno al trapezio, uno seduto), RS800 140 kg (due al trapezio); RS800 randa 11,8 e fiocco 4,2 (la fonte dà 16 in tutto), albero 7,0 m; braccio in proporzione all'altezza.

## Prova, scritta prima di calcolare e prima di aprire i grafici della 29er
| | Criterio (soglie nostre) |
|---|---|
| D1 | 29er, velocità misurate in acqua (Klampfer, tesi di Vienna 2018, figure 40, 42, 44, armo normale; centro dei punti): bolina a 7 e 9 nodi, poppa a 11. Scarto medio entro il 12%, nessuno oltre il 20%. Qui niente 95%: sono tratti senza manovre |
| D2 | Rapporto dei tempi su un bastone, vento 7 nodi, contro i compensi americani (F123, fascia 2): 29er/49er 1,217 e RS800/49er 1,113. Scarto entro l'8% tutti e due |
| D3 | 49erFX, stesse soglie di C1 e C2. **Non è una prova pulita:** l'abbiamo già guardata |
| D4 | Moltiplicatore fra 0,7 e 1,3, estremi esclusi |
| D5 | Angolo migliore in poppa fra 125° e 150° per 29er, RS800 e 49er |
