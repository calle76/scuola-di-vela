# Statistica delle regate registrate (giuria e rivali)

## Contatti per versione nelle regate registrate (2 gennaio 2027, Ale)

`python3 tests/conta_contatti_registrati.py` (solo lettura, si rilancia quando arrivano regate nuove). 191 registrazioni, 143 contate: tolte 4 forzate per provare la giuria (29 novembre; regola: almeno 3 contatti del giocatore prima del via) e 44 non finite.

- **4-6 barche, Deriva e Scuola, contatti fra rivali a regata:** 0,39 (fino alla 1.2, 31 regate), 0,19 (1.3.0-1.3.45, 26), 1,05 (1.3.46-1.3.99, 21), 1,77 (1.4.0-1.4.41, 30), 0,71 (1.4.42-1.4.67, 14), 0 (1.5.x, 4). Le regate si sono allungate da 3 a 17 minuti e le barche in certe sono 6 invece di 4: le fasce non si confrontano alla pari.
- **24 barche, Fiocco, conta la guida dei rivali scelta nell'allenamento:** «di oggi» 4, 19, 22 e 25 contatti fra rivali (4 regate finite, 3 di Lucio); «guardano tutte» dalla 1.4.68 in poi 14 in 6 regate (2,3 l'una).
- Poche regate nelle fasce nuove: servono regate giocate per dire di più.

## Regata per regata

Aggiornata da `tests/rivedi_regate.py` a ogni regata nuova (Ale, 14 dic 2026). **Giuria:** i contatti rigiudicati con la giuria di oggi e il vento vero del file (`rigiudica_registrazioni.py --vento-vero`; regola 18 e altre non rigiudicabili contate a parte). **Rivali:** episodi del lettore (`leggi_regate.py`): Z zig-zag, I barche incollate, S1 cede ma si avvicina, S2 curva grande per cedere, S3 contatto cedendo, S4 contatto senza che nessuno ceda, S8 coppia che si tiene, T tocco senza contatto. Un verdetto diverso non prova che sbagli il gioco: si guarda a mano.

**Colonne della giuria:** Contatti = contatti con le traiettorie di tutte e due le barche; Con verdetto = rigiudicati e confrontabili col verdetto registrato; Uguali = stesso verdetto della giuria in regata; Colpevole diverso / Solo regola = verdetti diversi (stesso colpevole con un'altra regola, o colpevole cambiato); Senza verdetto = file prima della 1.3.46, rigiudicati ma senza niente da confrontare; Non rigiudicabili = regole che il rigiudicatore non rifà (18, 21, 14…). Contatti = Con verdetto + Senza verdetto + Non rigiudicabili, controllato a ogni riga. **Una differenza fra versioni diverse è attesa** (la giuria è cambiata, voci 138 e 140): da guardare sono i colpevoli diversi nelle regate della versione di oggi.

| Regata | Versione | Giocatore | Contatti | Con verdetto | Uguali | Colpevole diverso | Solo regola | Senza verdetto | Non rigiudicabili | Z | I | S1 | S2 | S3 | S4 | S8 | T |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261030-1636 | 1.0.64 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
| 20261104-2112 | 1.2.12 | ? | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 5 | 2 | 11 | 2 | 3 | 2 | 2 | 1 |
| 20261106-1036 | 1.2.12 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261106-1550 | 1.2.14 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 9 | 4 | 0 | 0 | 1 | 0 |
| 20261106-1602 | 1.2.14 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261106-1721 | 1.2.14 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 20261106-1758 | 1.2.14 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261106-1759 | 1.2.14 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 4 | 0 | 5 | 3 | 1 | 0 | 1 | 1 |
| 20261106-1833 | 1.2.14 | ? | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 0 | 5 | 4 | 2 | 0 | 1 | 0 |
| 20261107-1642 | 1.2.15 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 10 | 1 | 19 | 4 | 0 | 1 | 7 | 2 |
| 20261107-1655 | 1.2.15 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 7 | 1 | 10 | 3 | 1 | 0 | 2 | 1 |
| 20261107-1707 | 1.2.15 | ? | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 5 | 2 | 12 | 5 | 2 | 1 | 3 | 5 |
| 20261107-1725 | 1.2.15 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 8 | 0 | 7 | 5 | 1 | 1 | 2 | 2 |
| 20261108-0910 | 1.2.15 | ? | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 7 | 0 | 13 | 4 | 2 | 0 | 3 | 0 |
| 20261108-0927 | 1.2.15 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 20261108-0955 | 1.2.15 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 7 | 5 | 0 | 0 | 2 | 0 |
| 20261108-1003 | 1.2.15 | ? | 6 | 0 | 0 | 0 | 0 | 6 | 0 | 14 | 0 | 14 | 12 | 5 | 1 | 2 | 1 |
| 20261108-2152 | 1.2.18 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 16 | 0 | 22 | 15 | 1 | 0 | 2 | 1 |
| 20261108-2200 | 1.2.18 | ? | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 12 | 1 | 21 | 16 | 4 | 0 | 8 | 5 |
| 20261108-2207 | 1.2.18 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 5 | 0 | 6 | 2 | 0 | 1 | 1 | 0 |
| 20261108-2214 | 1.2.18 | ? | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 6 | 1 | 6 | 5 | 2 | 0 | 3 | 0 |
| 20261108-2221 | 1.2.18 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 4 | 0 | 15 | 9 | 1 | 0 | 5 | 0 |
| 20261108-2233 | 1.2.18 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 5 | 0 | 8 | 3 | 0 | 1 | 2 | 0 |
| 20261109-2148 | 1.2.23 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 6 | 0 | 9 | 3 | 1 | 0 | 0 | 0 |
| 20261109-2153 | 1.2.23 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 11 | 0 | 12 | 1 | 1 | 0 | 1 | 1 |
| 20261109-2201 | 1.2.23 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 2 | 1 | 0 | 0 | 0 | 0 |
| 20261109-2204 | 1.2.23 | ? | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 7 | 2 | 10 | 2 | 2 | 1 | 1 | 2 |
| 20261109-2221 | 1.2.24 | ? | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 12 | 1 | 11 | 7 | 1 | 2 | 4 | 1 |
| 20261109-2239 | 1.2.24 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 4 | 0 | 5 | 4 | 1 | 0 | 0 | 0 |
| 20261109-2249 | 1.2.24 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 6 | 3 | 0 | 0 | 1 | 1 |
| 20261109-2300 | 1.2.24 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 10 | 3 | 0 | 0 | 1 | 1 |
| 20261111-1436 | 1.2.27 | ? | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 14 | 0 | 15 | 3 | 2 | 0 | 3 | 1 |
| 20261111-1745 | 1.2.27 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 7 | 0 | 6 | 5 | 1 | 0 | 2 | 0 |
| 20261111-1810 | 1.2.27 | ? | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 1 | 0 | 4 | 1 | 2 | 1 | 1 | 0 |
| 20261111-1822 | 1.2.27 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 5 | 3 | 0 | 0 | 1 | 0 |
| 20261111-1949 | 1.2.27 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 4 | 0 | 2 | 6 | 0 | 1 | 1 | 0 |
| 20261112-2248 | 1.2.29 | ? | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 10 | 0 | 19 | 9 | 0 | 1 | 6 | 0 |
| 20261114-1315 | 1.2.33 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 4 | 1 | 0 | 0 | 1 | 0 |
| 20261115-1716 | 1.3.10 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 7 | 1 | 0 | 0 | 3 | 0 |
| 20261116-1025 | 1.3.13 | Callle76 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 1 | 3 | 1 | 0 | 1 | 1 | 0 |
| 20261116-1034 | 1.3.13 | Callle76 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 7 | 2 | 1 | 0 | 0 | 0 |
| 20261116-1041 | 1.3.13 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 5 | 1 | 0 | 0 | 0 | 0 |
| 20261116-1047 | 1.3.13 | Callle76 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 3 | 2 | 1 | 0 | 0 | 0 |
| 20261116-1246 | 1.3.14 | Callle76 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 7 | 0 | 6 | 0 | 1 | 0 | 3 | 1 |
| 20261116-1254 | 1.3.14 | Callle76 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 20261116-1302 | 1.3.14 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 8 | 1 | 0 | 0 | 2 | 0 |
| 20261116-1307 | 1.3.14 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 4 | 0 | 0 | 0 | 1 | 0 |
| 20261116-1745 | 1.3.17 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 7 | 6 | 0 | 0 | 0 | 0 |
| 20261116-2100 | 1.3.17 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 8 | 2 | 0 | 0 | 1 | 0 |
| 20261116-2109 | 1.3.17 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 0 | 11 | 3 | 0 | 0 | 1 | 0 |
| 20261116-2120 | 1.3.17 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 2 | 1 | 0 | 0 | 0 | 0 |
| 20261117-2030 | 1.3.22 | Callle76 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 0 | 2 | 2 | 1 | 0 | 1 | 0 |
| 20261117-2037 | 1.3.22 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 0 | 0 | 0 | 1 | 0 |
| 20261117-2044 | 1.3.22 | Callle76 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 4 | 0 | 5 | 0 | 0 | 1 | 0 | 0 |
| 20261120-2259 | 1.3.31 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 10 | 6 | 0 | 0 | 2 | 1 |
| 20261120-2341 | 1.3.31 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 7 | 1 | 0 | 0 | 3 | 0 |
| 20261121-2203 | 1.3.37 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 10 | 7 | 0 | 0 | 0 | 1 |
| 20261121-2226 | 1.3.37 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 8 | 1 | 0 | 0 | 2 | 0 |
| 20261121-2252 | 1.3.37 | Callle76 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 9 | 0 | 7 | 4 | 0 | 1 | 2 | 0 |
| 20261121-2255 | 1.3.37 | LucioDodicesimo | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 6 | 0 | 7 | 2 | 1 | 0 | 1 | 0 |
| 20261121-2309 | 1.3.37 | Callle76 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 5 | 0 | 7 | 2 | 0 | 2 | 1 | 0 |
| 20261121-2323 | 1.3.37 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 8 | 3 | 0 | 0 | 0 | 0 |
| 20261122-1617 | 1.3.42 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 13 | 5 | 0 | 0 | 1 | 0 |
| 20261125-1431 | 1.3.56 | Calle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 | 29 | 11 | 0 | 0 | 2 | 1 |
| 20261126-2044 | 1.3.59 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 20261126-2207 | 1.3.62 | LucioDodicesimo | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 12 | 0 | 7 | 7 | 1 | 0 | 5 | 0 |
| 20261126-2254 | 1.3.61 | Callle76 | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 4 | 0 | 9 | 3 | 2 | 0 | 0 | 0 |
| 20261127-0058 | 1.3.63 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 5 | 0 | 5 | 1 | 1 | 0 | 2 | 0 |
| 20261127-1030 | 1.3.69 | Callle76 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 11 | 0 | 12 | 1 | 1 | 1 | 1 | 0 |
| 20261127-1048 | 1.3.69 | Callle76 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 12 | 1 | 1 | 0 | 0 | 0 |
| 20261127-1711 | 1.3.71 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 2 | 0 | 0 | 0 | 0 |
| 20261127-1723 | 1.3.71 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 |
| 20261127-1803 | 1.3.74 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 8 | 0 | 6 | 1 | 1 | 0 | 2 | 0 |
| 20261127-1906 | 1.3.75 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| 20261127-1935 | 1.3.75 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 9 | 0 | 6 | 2 | 1 | 0 | 0 | 0 |
| 20261128-0005 | 1.3.77 | LucioDodicesimo | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 0 | 5 | 2 | 0 | 1 | 2 | 2 |
| 20261128-1345 | 1.3.80 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 6 | 4 | 0 | 0 | 2 | 0 |
| 20261128-1400 | 1.3.80 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 8 | 6 | 1 | 0 | 2 | 0 |
| 20261128-1434 | 1.3.80 | Callle76 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 16 | 0 | 16 | 9 | 2 | 0 | 3 | 1 |
| 20261128-1524 | 1.3.81 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 5 | 3 | 1 | 0 | 0 | 0 |
| 20261129-0920 | 1.3.84 | Callle76 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 9 | 7 | 1 | 3 | 0 | 1 |
| 20261129-0930 | 1.3.84 | Callle76 | 8 | 8 | 8 | 0 | 0 | 0 | 0 | 2 | 0 | 5 | 4 | 3 | 5 | 1 | 4 |
| 20261129-1749 | 1.3.86 | Callle76 | 9 | 9 | 6 | 3 | 0 | 0 | 0 | 23 | 0 | 13 | 2 | 3 | 6 | 0 | 2 |
| 20261129-1812 | 1.3.86 | Callle76 | 15 | 15 | 14 | 1 | 0 | 0 | 0 | 10 | 5 | 17 | 11 | 5 | 11 | 4 | 5 |
| 20261201-0853 | 1.3.93 | Callle76 | 5 | 5 | 2 | 2 | 1 | 0 | 0 | 13 | 0 | 16 | 14 | 4 | 2 | 6 | 0 |
| 20261201-2322 | 1.3.95 | LucioDodicesimo | 5 | 5 | 4 | 0 | 1 | 0 | 0 | 11 | 0 | 11 | 9 | 4 | 1 | 0 | 0 |
| 20261201-2350 | 1.3.95 | LucioDodicesimo | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 10 | 0 | 19 | 5 | 1 | 0 | 0 | 0 |
| 20261202-1321 | 1.3.95 | Callle76 | 8 | 8 | 4 | 1 | 3 | 0 | 0 | 17 | 0 | 21 | 8 | 5 | 3 | 2 | 0 |
| 20261204-1950 | 1.4.0 | Callle76 | 3 | 3 | 2 | 0 | 1 | 0 | 0 | 7 | 0 | 10 | 8 | 2 | 1 | 0 | 0 |
| 20261205-1436 | 1.4.2 | ? | 9 | 9 | 9 | 0 | 0 | 0 | 0 | 11 | 0 | 28 | 18 | 8 | 1 | 5 | 1 |
| 20261205-1524 | 1.4.2 | ? | 6 | 6 | 6 | 0 | 0 | 0 | 0 | 25 | 0 | 30 | 13 | 3 | 3 | 3 | 0 |
| 20261205-1738 | 1.4.2 | ? | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 14 | 0 | 21 | 7 | 2 | 0 | 7 | 0 |
| 20261206-0444 | 1.4.2 | ? | 5 | 5 | 4 | 0 | 1 | 0 | 0 | 9 | 0 | 20 | 13 | 3 | 2 | 3 | 0 |
| 20261206-0812 | 1.4.2 | ? | 4 | 4 | 1 | 0 | 3 | 0 | 0 | 21 | 0 | 21 | 12 | 2 | 2 | 6 | 0 |
| 20261206-1531 | 1.4.5 | Callle76 | 5 | 5 | 4 | 0 | 1 | 0 | 0 | 24 | 0 | 31 | 10 | 4 | 1 | 7 | 0 |
| 20261206-1712 | 1.4.6 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 20 | 15 | 0 | 0 | 5 | 0 |
| 20261206-1908 | 1.4.6 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-1953 | 1.4.11 | Callle76 | 6 | 6 | 6 | 0 | 0 | 0 | 0 | 9 | 1 | 24 | 10 | 5 | 1 | 10 | 0 |
| 20261207-2009 | 1.4.11 | Callle76 | 9 | 9 | 8 | 1 | 0 | 0 | 0 | 28 | 0 | 30 | 17 | 8 | 1 | 2 | 0 |
| 20261208-0053 | 1.4.12 | Callle76 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 10 | 0 | 16 | 10 | 3 | 0 | 5 | 0 |
| 20261208-0839 | 1.4.13 | Callle76 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 7 | 0 | 17 | 8 | 1 | 0 | 2 | 1 |
| 20261208-0845 | 1.4.13 | Callle76 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 6 | 0 | 18 | 5 | 2 | 0 | 6 | 1 |
| 20261208-0850 | 1.4.13 | Callle76 | 5 | 5 | 2 | 1 | 2 | 0 | 0 | 10 | 0 | 16 | 4 | 5 | 0 | 4 | 2 |
| 20261208-0857 | 1.4.13 | Callle76 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 7 | 0 | 19 | 5 | 3 | 1 | 1 | 0 |
| 20261208-0907 | 1.4.13 | Callle76 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 4 | 0 | 15 | 11 | 2 | 0 | 3 | 0 |
| 20261208-0913 | 1.4.13 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 10 | 0 | 23 | 6 | 0 | 1 | 1 | 1 |
| 20261208-1520 | 1.4.15 | ? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 8 | 1 | 0 | 0 | 1 | 1 |
| 20261208-1610 | 1.4.15 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 14 | 0 | 31 | 6 | 1 | 0 | 7 | 0 |
| 20261208-1851 | 1.4.15 | Massimo | 5 | 4 | 4 | 0 | 0 | 0 | 1 | 5 | 0 | 11 | 2 | 2 | 3 | 0 | 0 |
| 20261208-1906 | 1.4.15 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 20261209-1412 | 1.4.17 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 12 | 0 | 13 | 5 | 1 | 0 | 2 | 1 |
| 20261209-1432 | 1.4.17 | Callle76 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 7 | 0 | 8 | 7 | 2 | 2 | 2 | 0 |
| 20261209-1756 | 1.4.17 | Callle76 | 3 | 3 | 1 | 2 | 0 | 0 | 0 | 4 | 1 | 12 | 8 | 3 | 0 | 4 | 0 |
| 20261209-1801 | 1.4.17 | ? | 6 | 6 | 4 | 0 | 2 | 0 | 0 | 9 | 0 | 17 | 2 | 5 | 1 | 5 | 0 |
| 20261209-1819 | 1.4.17 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 2 | 0 | 0 | 2 | 0 |
| 20261210-0918 | 1.4.19 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 6 | 0 | 0 | 3 | 0 |
| 20261210-0933 | 1.4.19 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 5 | 5 | 0 | 0 | 1 | 0 |
| 20261210-1427 | 1.4.19 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 8 | 7 | 0 | 0 | 1 | 0 |
| 20261210-1442 | 1.4.19 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 12 | 3 | 0 | 0 | 3 | 0 |
| 20261210-1501 | 1.4.19 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 8 | 2 | 1 | 0 | 1 | 0 |
| 20261210-1831 | 1.4.19 | Callle76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 5 | 0 | 0 | 2 | 0 |
| 20261210-1847 | 1.4.19 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 8 | 5 | 1 | 0 | 0 | 0 |
| 20261210-1927 | 1.4.19 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 3 | 2 | 1 | 0 | 1 | 0 |
| 20261210-2225 | 1.4.19 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 14 | 3 | 0 | 0 | 2 | 0 |
| 20261212-1254 | 1.4.30 | Callle76 | 2 | 2 | 1 | 0 | 1 | 0 | 0 | 8 | 0 | 10 | 2 | 2 | 0 | 2 | 0 |
| 20261213-0815 | 1.4.36 | Callle76 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 9 | 0 | 28 | 10 | 2 | 0 | 6 | 1 |
| 20261214-1109 | 1.4.42 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 2 | 1 | 0 | 0 | 0 |
| 20261214-1220 | 1.4.42 | ? | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 14 | 0 | 26 | 19 | 1 | 0 | 4 | 1 |
| 20261214-1929 | 1.4.42 | Massimo | 4 | 3 | 3 | 0 | 0 | 0 | 1 | 7 | 1 | 15 | 11 | 3 | 1 | 1 | 1 |
| 20261215-1038 | 1.4.42 | Callle76 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 10 | 0 | 23 | 7 | 3 | 0 | 2 | 0 |
| 20261215-2034 | 1.4.43 | Callle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 12 | 0 | 24 | 7 | 1 | 0 | 7 | 1 |
| 20261215-2152 | 1.4.42 | LucioDodicesimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 27 | 6 | 0 | 0 | 6 | 0 |
| 20261216-2016 | 1.4.43 | Callle76 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 15 | 0 | 33 | 9 | 1 | 0 | 12 | 2 |
| 20261218-2153 | 1.4.46 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 5 | 2 | 0 | 0 | 1 | 0 |
| 20261218-2203 | 1.4.46 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 0 | 0 | 0 |
| 20261218-2219 | 1.4.46 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 14 | 8 | 0 | 0 | 1 | 0 |
| 20261218-2259 | 1.4.46 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 26 | 5 | 0 | 0 | 3 | 0 |
| 20261219-2106 | 1.4.54 | Massimo | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 10 | 5 | 1 | 0 | 1 | 0 |
| 20261220-0808 | 1.4.61 | Calle76 | 3 | 3 | 2 | 1 | 0 | 0 | 0 | 18 | 0 | 24 | 8 | 3 | 0 | 10 | 2 |
| 20261220-0844 | 1.4.61 | Massimo | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 12 | 0 | 18 | 6 | 0 | 1 | 6 | 0 |
| 20261221-1954 | 1.4.64 | Calle76 | 11 | 10 | 9 | 0 | 1 | 0 | 1 | 205 | 3 | 172 | 115 | 8 | 3 | 41 | 1 |
| 20261221-2041 | 1.4.54 | Massimo | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 15 | 0 | 13 | 3 | 1 | 0 | 3 | 0 |
| 20261221-2058 | 1.4.54 | Massimo | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 5 | 0 | 8 | 1 | 1 | 0 | 0 | 0 |
| 20261221-2137 | 1.4.64 | Massimo | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 206 | 0 | 128 | 120 | 4 | 0 | 21 | 0 |
| 20261222-0036 | 1.4.65 | Calle76 | 11 | 11 | 9 | 2 | 0 | 0 | 0 | 131 | 0 | 169 | 162 | 6 | 5 | 37 | 0 |
| 20261223-1454 | 1.4.68 | Calle76 | 5 | 5 | 5 | 0 | 0 | 0 | 0 | 42 | 0 | 101 | 58 | 5 | 0 | 28 | 0 |
| 20261223-2214 | 1.4.71 | Calle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 45 | 0 | 82 | 50 | 1 | 0 | 29 | 0 |
| 20261223-1541 | 1.4.70 | Lucio | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 114 | 0 | 154 | 177 | 1 | 0 | 46 | 0 |
| 20261223-1953 | 1.4.69 | Calle76 | 11 | 11 | 7 | 0 | 4 | 0 | 0 | 56 | 0 | 107 | 28 | 11 | 0 | 15 | 0 |
| 20261223-2000 | 1.4.69 | Calle76 | 8 | 8 | 7 | 1 | 0 | 0 | 0 | 48 | 2 | 112 | 27 | 5 | 3 | 22 | 7 |
| 20261223-2009 | 1.4.69 | Calle76 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 47 | 0 | 93 | 57 | 2 | 0 | 38 | 1 |
| 20261223-2016 | 1.4.69 | Calle76 | 3 | 3 | 2 | 1 | 0 | 0 | 0 | 41 | 0 | 81 | 51 | 3 | 0 | 26 | 0 |
| 20261206-0040 | 1.4.2 | ? | 5 | 5 | 5 | 0 | 0 | 0 | 0 | 12 | 0 | 17 | 13 | 4 | 1 | 3 | 0 |
| 20261224-0026 | 1.4.73 | LucioDodicesimo | 20 | 20 | 20 | 0 | 0 | 0 | 0 | 171 | 0 | 271 | 85 | 15 | 5 | 36 | 0 |
| 20261224-1029 | 1.4.74 | Callle76 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 107 | 0 | 153 | 137 | 1 | 0 | 35 | 0 |
| 20261225-1102 | 1.4.78 | ? | 9 | 9 | 7 | 1 | 1 | 0 | 0 | 148 | 0 | 201 | 189 | 6 | 3 | 80 | 2 |
| 20261225-1155 | 1.4.78 | ? | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 115 | 0 | 134 | 150 | 2 | 0 | 40 | 0 |
| 20261225-1906 | 1.4.79 | ? | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 79 | 0 | 147 | 99 | 2 | 1 | 39 | 1 |
| 20261225-2017 | 1.4.79 | ? | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 58 | 0 | 83 | 92 | 2 | 0 | 12 | 0 |
| 20261226-0730 | 1.4.79 | ? | 4 | 4 | 3 | 1 | 0 | 0 | 0 | 108 | 0 | 109 | 123 | 4 | 0 | 28 | 0 |
| 20261226-1203 | 1.4.80 | Calle76 | 5 | 5 | 5 | 0 | 0 | 0 | 0 | 107 | 0 | 121 | 152 | 4 | 1 | 31 | 0 |
| 20261226-1747 | 1.4.64 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 1 | 0 | 0 | 2 | 0 |
| 20261226-1807 | 1.4.82 | Massimo | 6 | 6 | 5 | 1 | 0 | 0 | 0 | 119 | 0 | 146 | 181 | 6 | 0 | 30 | 0 |
| 20261226-1816 | 1.4.82 | Calle76 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 86 | 0 | 90 | 137 | 1 | 0 | 20 | 0 |
| 20261226-2359 | 1.4.85 | LucioDodicesimo | 23 | 22 | 18 | 2 | 2 | 0 | 1 | 145 | 2 | 188 | 50 | 21 | 2 | 29 | 0 |
| 20261227-0017 | 1.4.85 | LucioDodicesimo | 25 | 24 | 20 | 4 | 0 | 0 | 1 | 122 | 0 | 182 | 120 | 22 | 3 | 16 | 0 |
| 20261227-1715 | 1.4.88 | Calle76 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 74 | 0 | 105 | 104 | 3 | 0 | 15 | 0 |
| 20261230-1436 | 1.5.2 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 13 | 3 | 0 | 0 | 4 | 0 |
| 20270101-1951 | 1.5.14 | Massimo | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 99 | 0 | 128 | 99 | 3 | 0 | 49 | 0 |
| 20270101-2038 | 1.5.14 | Massimo | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 4 | 2 | 1 | 0 | 1 | 0 |
| 20270101-2053 | 1.5.14 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 20270101-2137 | 1.5.14 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 |
| 20270101-2226 | 1.5.14 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| 20270101-2253 | 1.5.14 | Massimo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 3 | 0 | 0 | 1 | 0 |
| 20270102-0852 | 1.5.14 | Massimo | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 0 | 4 | 1 | 1 | 0 | 0 | 0 |
| 20270102-1039 | 1.5.14 | Massimo | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 1 | 8 | 2 | 1 | 0 | 2 | 1 |

## Verdetti diversi da guardare
- **Guardati a mano il 15 dic, i 5 colpevoli diversi dalla 1.4.0** (5/12 2,95 s; 7/12 −163,65 s; 8/12 −25,11 s; 9/12 456,59 e 492,35 s): tre sono limiti del rigiudicatore (terza barca due volte, strambate nello stesso istante), due aprono un dubbio sulla giuria (`PROPOSTA-VOCE-192.md`).
- 20261126-2254: OGGI DIVERSO 20261126-2254 v1.3.61 t= -44.69 Verde-Blu: registrato Blu 16 | oggi Verde 11
- 20261126-2254: OGGI DIVERSO 20261126-2254 v1.3.61 t= 481.90 Tu-Verde: registrato Verde 16 | oggi Tu 10
- 20261127-1030: OGGI DIVERSO 20261127-1030 v1.3.69 t= 424.98 Rossa-Blu: registrato Blu 16 | oggi Rossa 10
- 20261127-1048: OGGI DIVERSO 20261127-1048 v1.3.69 t= -31.99 Verde-Blu: registrato Verde 15 | oggi Blu 12
- 20261128-1434: OGGI DIVERSO 20261128-1434 v1.3.80 t= 397.48 Tu-Blu: registrato Tu 15 | oggi Blu 11
- 20261129-1749: OGGI DIVERSO 20261129-1749 v1.3.86 t=-112.66 Tu-Blu: registrato Tu 16 | oggi Blu 10
- 20261129-1749: OGGI DIVERSO 20261129-1749 v1.3.86 t=   4.88 Rossa-Verde: registrato Verde 16 | oggi Rossa 11
- 20261129-1749: OGGI DIVERSO 20261129-1749 v1.3.86 t= 148.11 Rossa-Verde: registrato Verde 16 | oggi Rossa 11
- 20261129-1812: OGGI DIVERSO 20261129-1812 v1.3.86 t=-146.84 Tu-Rossa: registrato Tu 11 | oggi Rossa 15
- 20261201-0853: OGGI DIVERSO 20261201-0853 v1.3.93 t=-119.78 Blu-Viola: registrato Blu 16 | oggi Viola 13
- 20261201-0853: OGGI DIVERSO 20261201-0853 v1.3.93 t=-111.60 Tu-Rossa: registrato Tu 13 | oggi Rossa 10
- 20261201-0853: OGGI DIVERSO 20261201-0853 v1.3.93 t= -25.57 Rossa-Blu: registrato Rossa 15 | oggi Rossa 12
- 20261201-2322: OGGI DIVERSO 20261201-2322 v1.3.95 t= -26.66 Blu-Viola: registrato Viola 11 | oggi Viola 12
- 20261202-1321: OGGI DIVERSO 20261202-1321 v1.3.95 t=-156.31 Tu-Verde: registrato Verde 16 | oggi Tu 13
- 20261202-1321: OGGI DIVERSO 20261202-1321 v1.3.95 t=-136.11 Blu-Viola: registrato Blu 15 | oggi Blu 12
- 20261202-1321: OGGI DIVERSO 20261202-1321 v1.3.95 t= -36.28 Blu-Viola: registrato Viola 15 | oggi Viola 12
- 20261202-1321: OGGI DIVERSO 20261202-1321 v1.3.95 t= -15.29 Verde-Blu: registrato Verde 11 | oggi Verde 12
- 20261204-1950: OGGI DIVERSO 20261204-1950 v1.4.0 t= -29.44 Rossa-Viola: registrato Rossa 15 | oggi Rossa 12
- 20261205-1738: OGGI DIVERSO 20261205-1738 v1.4.2 t=   2.95 Rossa-Verde: registrato Grigia 12 | oggi Verde 16
- 20261206-0444: OGGI DIVERSO 20261206-0444 v1.4.2 t= -30.12 Verde-Grigia: registrato Verde 11 | oggi Verde 12
- 20261206-0812: OGGI DIVERSO 20261206-0812 v1.4.2 t=-165.10 Tu-Blu: registrato Blu 13 | oggi Blu 10
- 20261206-0812: OGGI DIVERSO 20261206-0812 v1.4.2 t= -49.27 Tu-Blu: registrato Blu 13 | oggi Blu 10
- 20261206-0812: OGGI DIVERSO 20261206-0812 v1.4.2 t=   7.82 Blu-Grigia: registrato Blu 11 | oggi Blu 12
- 20261206-1531: OGGI DIVERSO 20261206-1531 v1.4.5 t= -36.61 Verde-Grigia: registrato Grigia 15 | oggi Grigia 12
- 20261207-2009: OGGI DIVERSO 20261207-2009 v1.4.11 t=-163.65 Rossa-Verde: registrato Verde 11 | oggi Rossa 15
- 20261208-0839: OGGI DIVERSO 20261208-0839 v1.4.13 t=  -8.65 Viola-Grigia: registrato Viola 10 | oggi Viola 13
- 20261208-0850: OGGI DIVERSO 20261208-0850 v1.4.13 t= -25.11 Rossa-Verde: registrato Viola 10 | oggi Rossa 15
- 20261208-0850: OGGI DIVERSO 20261208-0850 v1.4.13 t=  -8.69 Blu-Viola: registrato Viola 15 | oggi Viola 12
- 20261208-0850: OGGI DIVERSO 20261208-0850 v1.4.13 t=   0.59 Verde-Blu: registrato Blu 11 | oggi Blu 12
- 20261209-1756: OGGI DIVERSO 20261209-1756 v1.4.17 t= 456.59 Rossa-Verde: registrato Verde 16 | oggi Rossa 10
- 20261209-1756: OGGI DIVERSO 20261209-1756 v1.4.17 t= 492.35 Rossa-Verde: registrato Verde 15 | oggi Rossa 10
- 20261209-1801: OGGI DIVERSO 20261209-1801 v1.4.17 t=  -6.60 Rossa-Grigia: registrato Rossa 11 | oggi Rossa 12
- 20261209-1801: OGGI DIVERSO 20261209-1801 v1.4.17 t=  -3.40 Blu-Viola: registrato Viola 11 | oggi Viola 12
- 20261212-1254: OGGI DIVERSO 20261212-1254 v1.4.30 t=  -6.64 Verde-Blu: registrato Verde 11 | oggi Verde 12
- 20261216-2016: OGGI DIVERSO 20261216-2016 v1.4.43 t=-107.89 Rossa-Verde: registrato Verde 11 | oggi Verde 12
- 20261220-0808: OGGI DIVERSO 20261220-0808 v1.4.61 t=1062.39 Tu-Blu: registrato Tu 11 | oggi Blu 16
- 20261221-1954 (Fiocco, 24 barche, **guida «guardano tutte» della 1.4.64, senza isteresi**: lo dice Ale, il file non lo registra; spiega Z alto, circa 9 zig-zag per barca): stesso colpevole, cambia solo la regola. 20261221-1954: OGGI DIVERSO 20261221-1954 v1.4.64 t= -72.91 Turchese-Nera: registrato Nera 11 | oggi Nera 12
- 20261221-2041: OGGI DIVERSO 20261221-2041 v1.4.54 t= -20.85 Verde-Blu: registrato Blu 11 | oggi Blu 12
- 20261221-2137 (Fiocco, Massimo, 1.4.64, **guida «guardano tutte» della 1.4.64, senza isteresi**: lo dice Ale il 22 dic, il file non lo registra; 206 zig-zag, 4 contatti): nessun verdetto diverso.
- 20261222-0036: OGGI DIVERSO 20261222-0036 v1.4.65 t=-103.61 Marrone-Barca20: registrato Marrone 16 | oggi Barca20 10
- 20261222-0036: OGGI DIVERSO 20261222-0036 v1.4.65 t= 376.45 Rosa-Barca16: registrato Barca16 16 | oggi Rosa 10
- 20261223-1953: OGGI DIVERSO 20261223-1953 v1.4.69 t= -53.22 Barca15-Barca22: registrato Barca22 15 | oggi Barca22 12
- 20261223-1953: OGGI DIVERSO 20261223-1953 v1.4.69 t= -22.13 Barca15-Barca22: registrato Barca22 16 | oggi Barca22 15
- 20261223-1953: OGGI DIVERSO 20261223-1953 v1.4.69 t=   6.19 Blu-Barca14: registrato Blu 11 | oggi Blu 12
- 20261223-1953: OGGI DIVERSO 20261223-1953 v1.4.69 t=  21.94 Arancio-Barca18: registrato Arancio 11 | oggi Arancio 12
- 20261223-2000: OGGI DIVERSO 20261223-2000 v1.4.69 t= -40.29 Marrone-Nera: registrato Marrone 15 | oggi Nera 16. **Guardato il 24 dic: caso sul filo.** Affiancate quasi di prua, il lato cambia segno negli ultimi 2 s; con 5 cm di spostamento la rilettura dà il verdetto della gara (`verdetti_filo.py`: 72% Nera 16, 28% Marrone 15 su 375). Nessun difetto dimostrato.
- 20261223-2016: OGGI DIVERSO 20261223-2016 v1.4.69 t=   0.41 Rosa-Barca13: registrato Rosa 15 | oggi Barca13 15. **Guardato il 24 dic: caso sul filo.** Rosa arriva da dietro, veloce il doppio, girando; con 1° di vento in più la colpa torna a Rosa (60% Barca13 15, 40% Rosa 12 su 375). **Non spiegato:** la regola 15 a carico di Rosa, come in gara, non esce mai nella rilettura.
- 20261224-1029: OGGI DIVERSO 20261224-1029 v1.4.74 t= 567.54 Barca20-Barca22: registrato Barca22 10 | oggi Barca20 16
- 20261225-1102: OGGI DIVERSO 20261225-1102 v1.4.78 t= -44.74 Marrone-Barca24: registrato Marrone 15 | oggi Marrone 12
- 20261225-1102: OGGI DIVERSO 20261225-1102 v1.4.78 t= 421.76 Gialla-Marrone: registrato Gialla 16 | oggi Marrone 10
- 20261225-2017: OGGI DIVERSO 20261225-2017 v1.4.79 t=   4.12 Rossa-Turchese: registrato Rossa 10 | oggi Turchese 16
- 20261226-0730: OGGI DIVERSO 20261226-0730 v1.4.79 t= 318.60 Blu-Barca16: registrato Barca16 16 | oggi Blu 10
- 20261226-1807: OGGI DIVERSO 20261226-1807 v1.4.82 t= 469.38 Barca18-Barca24: registrato Barca24 16 | oggi Barca18 10
- 20261226-2359: OGGI DIVERSO 20261226-2359 v1.4.85 t=-143.80 Grigia-Barca17: registrato Grigia 16 | oggi Barca17 10
- 20261226-2359: OGGI DIVERSO 20261226-2359 v1.4.85 t=-103.48 Barca14-Barca15: registrato Barca15 11 | oggi Barca15 12
- 20261226-2359: OGGI DIVERSO 20261226-2359 v1.4.85 t= -36.55 Rossa-Blu: registrato Blu 15 | oggi Blu 12
- 20261226-2359: OGGI DIVERSO 20261226-2359 v1.4.85 t= 383.95 Rossa-Barca24: registrato Marrone 11 | oggi Rossa 16
- 20261227-0017: OGGI DIVERSO 20261227-0017 v1.4.85 t= 303.70 Viola-Barca18: registrato Barca18 15 | oggi Viola 15
- 20261227-0017: OGGI DIVERSO 20261227-0017 v1.4.85 t= 316.43 Viola-Turchese: registrato Viola 16 | oggi Turchese 10
- 20261227-0017: OGGI DIVERSO 20261227-0017 v1.4.85 t= 333.47 Turchese-Nera: registrato Nera 16 | oggi Turchese 12
- 20261227-0017: OGGI DIVERSO 20261227-0017 v1.4.85 t= 340.25 Grigia-Arancio: registrato Arancio 10 | oggi Grigia 15
