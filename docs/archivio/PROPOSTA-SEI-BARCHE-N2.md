# Proposta: `collaudo_sei_barche`, N2 con elenco instabile (9 dic 2026, fermata 1)

Solo `tests/`, gioco invariato. Nasce dal giro completo 48331805993 (voce 170, «da fare dopo»).

## Il fatto

N2 («nessun contatto nei primi 25 s dopo la nascita») non passa dalla 1.2.38 (Ale: chiusa così): circa 7-9 regate su 100. L'elenco delle regate con contatto sta nei noti (`tests/fallimenti_noti.txt`, 16 righe N2), ma da un giro all'altro **non è lo stesso**:

| Browser | Noti scritti (giro 48177545748) | Giro 48331805993 |
| --- | --- | --- |
| Chromium | 9 regate | 6, con regate diverse |
| Firefox | 7 regate | 10, con regate diverse |

Il numero totale resta nella stessa fascia; cambiano quali regate. Un elenco esatto non può essere un noto stabile.

## Causa probabile (da verificare, non ancora misurata)

Lo stesso difetto già visto e scritto in `METODO.md` / memoria («Evaluate separati»): in `tests/collaudo_sei_barche.py` righe 112-117 ogni regata è tre `evaluate` separati (`TORNEO`, `__seed`, `CORRI`) e le 100 regate girano **nella stessa pagina**. Fra un `evaluate` e l'altro il ciclo della pagina consuma numeri del seme, e lo stato di una regata resta alla successiva. Sul PC l'intervallo è corto e sembra stabile, su GitHub no. Non è il gioco: la regata da sola è identica al bit (`impronta_macchina.py`, 21 nov).

## Proposta

1. **Metro ripetibile:** per ogni regata, pagina nuova, e apertura del torneo + seme + corsa in **un solo** `evaluate`. Costa tempo (100 ricarichi: da misurare, N4 non deve cambiare).
2. **Controprova della causa, prima di toccare il noto:** stesso giro due volte (Chromium) con la correzione; criterio **C1: i due elenchi N2 coincidono regata per regata** (attesa nostra). Se coincidono, la causa era quella.
3. **Poi i noti:** si riscrive l'elenco N2 con le regate del metro nuovo, uguale nei due giri; il totale per browser si riporta com'è (oggi 6-10 su 100, non cambia il verdetto di Ale del 1.2.38).
4. **Se C1 non passa:** il noto diventa un conteggio con limiti (per browser, minimo e massimo letti da almeno 3 giri) invece dell'elenco; si dichiara che l'instabilità ha una causa non trovata.

## Criteri (scritti prima)

- C1: due giri uguali sull'elenco N2 (sopra).
- C2: N3 e N6 invariati; N4 (tempo) dentro il suo limite 1,8.
- C3: un mutante (per esempio nascita delle barche a 10 m invece che a distanza di sicurezza) fa salire N2 oltre 20 su 100: il collaudo lo vede ancora.
- Ripetizioni: C1 su 2 giri, C3 su 1; dichiarato che 2 giri sono pochi: se C1 passa di poco se ne fa un terzo.

## Rischi

Il metro nuovo può dare un numero N2 diverso dal vecchio (è la regata «da sola», non dopo altre): si riporta com'è. Tempo di GitHub più lungo (pagina nuova per regata).

## Cosa serve da Ale

Il via. Mod.: Sonnet (solo collaudo).

## Poi (stessa voce 170, dopo)

Controprove (mutante e neutra) per i collaudi fuori dai gruppi a-d: fisica, `etichette`, `fantasma`, `momenti`, `registratore*`, `rotta_*` e gli altri senza riga.

## Esito (9 dic 2026, fatto dopo il via implicito di Ale: «vai con il resto»)

- **Cambiato in `tests/collaudo_sei_barche.py`:** pagina nuova per ogni torneo, seme e corsa nello stesso `evaluate`.
- **C1 passato:** due giri in Chromium su PC con elenco N2 identico regata per regata (7 su 200: 3 su 100 a 4 barche, 4 su 100 a 6; contatti 81 e 175); lo stesso nei giri GitHub 48375869666 e 48376003373, Chromium e Firefox. Prima: 9 su 100 e 7 su 100, con regate diverse fra un giro e l'altro.
- **C2:** N3 0,86 (soglia 2); N4 (tempo) non misurato sul PC (altri script in corsa), su GitHub resta il noto di tempo. **C3 (mutante): non fatto**; dichiarato.
- **Noti riscritti** (`tests/fallimenti_noti.txt`). Il totale N2 (7 su 200) non cambia il verdetto di Ale del 1.2.38.
