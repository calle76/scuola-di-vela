# Rapporto (ricostruito il 12 dic 2026 dal racconto in METODO.md; il rapporto vero dell'11 dic era solo in chat)

**Domanda di Ale:** «non sento differenze se ho una raffica e vado di poppa».

**Misura:** 12 regate lunghe del torneo col pilota dei collaudi (semi 1-12; 6 a 10 nodi, 6 a 12 nodi), andatura di poppa (TWA > 140°).
Per ogni secondo di poppa ho segnato se la barca del giocatore era dentro una raffica (vento sentito sopra il 110% del vento della regata)
e la sua velocità sull'acqua 5 s dopo. Strumento: `misura_poppa.py` (sotto).

| | secondi | velocità media |
| --- | --- | --- |
| dentro una raffica | 412 | 4,03 nodi |
| fuori dalle raffiche | 2.890 | 3,66 nodi |

**Esito:** in poppa la raffica dà **+10%** di velocità. La fisica (polare) prevede di più, ma è un valore plausibile perché la barca
ha bisogno di tempo per accelerare. Quindi la raffica c'è e si sente poco perché vale poco: si potrebbe rinforzarla nel motore.

```python
# misura_poppa.py (estratto)
dentro, fuori = [], []
for reg in regate:                      # 6 a 10 nodi e 6 a 12 nodi
    for s in reg.secondi:
        if s.twa < 140: continue
        v5 = reg.vel_dopo(s.t, 5)
        (dentro if s.tws > 1.10 * reg.vento else fuori).append(v5)
print(len(dentro), mean(dentro), len(fuori), mean(fuori), mean(dentro) / mean(fuori) - 1)
```
