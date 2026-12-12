# Voce 183: classifica e distacchi che dicono la stessa cosa (proposta, fermata 1; 12 dicembre 2026, Opus)

**Richiesta di Ale (12 dic):** «a volte c'è confusione chi è davanti e quanti secondi».

## Diagnosi (misurata, il gioco non cambia)

Nel pannello della regata la **classifica** e il **distacco** («4 s avanti», «3 s dietro») si calcolano in due modi diversi (`js/regate.js`):
- l'**ordine della classifica** (`ranking()`) mette avanti chi ha girato più boe e, a parità, chi è **più vicino in linea d'aria** al prossimo bersaglio;
- il **distacco** (`distacco()`, dalla 1.0.33) misura la **strada fatta nella direzione del vento**: in bolina i metri saliti, in poppa i metri scesi. È il modo del tracciamento delle regate vere (`archivio/PROPOSTA-DISTACCHI.md`) ed è stato controllato con i tempi veri (`collaudo_distacchi.py` D1: entro 3 s nel 90% delle regate).

In bolina due barche su lati opposti del campo possono essere ordinate al contrario dai due conti: quella più alta può essere più lontana dalla boa in linea d'aria. Allora il pannello mette un rivale **sotto** di te e scrive che è **avanti**, o il contrario.

**Misura** (`sperimentale/voce-183/misura_distacchi.py`, giro 49013183417; 450 regate lunghe del torneo col pilota, semi 183001-183150, metà principianti e metà esperti, Chromium; nessun errore della pagina; una lettura ogni 2 s, da 30 s dopo il via all'arrivo del pilota):

| | Numero |
| --- | --- |
| Letture con il distacco noto | 392.734 |
| **Classifica e distacco in disaccordo di almeno 2 s** | **27.331 (7,0%)**; principianti 6,7%, esperti 7,2% |
| Regate con almeno un disaccordo | 433 su 450 |
| Dove (prime 3 per regata, 1291 casi) | 99% in bolina (1276), 1% in poppa e verso il disimpegno |
| Quanto (in quei casi) | distacco mediano 3 s, massimo 44 s; 36% dei casi 5 s o più |
| Distacco che salta di oltre 5 s in 2 s | 1521 (0,4%) |

Le penalità non c'entrano: nelle regate del torneo nessun rivale aveva penalità in secondi da scontare (0 letture).

## Il modello più semplice

**Un solo metro per tutti e due:** la classifica di una regata in corso ordina chi naviga secondo la stessa **strada fatta** del distacco (`strada()`): chi ha fatto più strada è sopra, e il suo distacco è «avanti». Prima del via, per chi è partito in anticipo e per chi non ha ancora una strada, l'ordine resta quello di oggi; per chi è arrivato, i tempi d'arrivo (come oggi). Nessuna costante nuova.

**Cosa cambia di riflesso** (usano la stessa classifica): il posto del giocatore nella moviola e il «momento decisivo», il Coach («sei 2°»), la fila provvisoria del torneo se il giocatore lascia la regata, l'orologio sopra la mappa. Diventano tutti coerenti col distacco. La simulazione non cambia: tempi d'arrivo e classifiche finali restano identici.

## Criteri (soglie scritte prima, attese nostre)

Semi nuovi: guardia 183151-183300 e conferma 183301-183450, mai guardati (i 183001-183150 sono serviti alla diagnosi). Regate lunghe del torneo, Chromium; conferma anche in Firefox.

- **C1, il metro è giusto (indipendente dai due conti):** per il pilota e un rivale sullo stesso lato, nei 60 s prima che il primo dei due giri la boa successiva (o tagli l'arrivo), si guarda se la classifica dice «avanti» chi poi gira per primo. Classifica nuova **non peggiore della vecchia di più di 1 punto** (percentuale di letture giuste) in guardia e in conferma; il numero di coppie guardate si scrive accanto (almeno 1000).
- **C2, disaccordo:** zero letture con classifica e distacco in disaccordo di almeno 2 s. Vale per costruzione: **non decide**, serve a vedere che la modifica è attiva. Controprova: lo stesso strumento sul gioco di oggi ne vede il 7%.
- **C3, sfarfallio:** i cambi di posto del pilota nella classifica (letture ogni 2 s) non aumentano più del 10%.
- **C4, niente cambia in acqua:** tempi d'arrivo e posti finali identici al bit su 450 regate (stesso strumento, stessi semi); `impronta1b.js`, `polare.js`, `raffiche_e_virate.js` identici.
- **C5, collaudi:** `collaudo_distacchi.py` (D1, D2), `collaudo_distacchi_testo.py`, più quelli che `collaudi_da_lanciare.py` sceglie (Coach, moviola, torneo), nei due browser; il pannello a 1360x650 senza pixel di eccesso.

## Rischi

1. **Il Coach e il momento decisivo** cambiano dove la classifica di oggi era incoerente: collaudi al bit da portare alla versione nuova, con i casi cambiati guardati a mano (3-4).
2. **In bolina la strada fatta guarda solo l'altezza:** una barca più alta ma molto fuori rotta (oltre la layline) risulta avanti, come nel tracciamento delle regate vere e come già nel distacco. C1 dice se questo sbaglia più della distanza in linea d'aria.
3. **Sul triangolo** la strada si misura lungo il lato (`stradaTri`, dalla 1.0.55): stessa logica, C1 si guarda anche lì (100 regate, solo riportato).

## Cosa serve da Ale

Il via.
