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

## Esito (12 dicembre 2026, sera; via di Ale: «ok»)

**Seconda falla trovata da C2, corretta e dichiarata.** La prima stesura (solo la classifica per strada fatta) lasciava 54 disaccordi su 78.805 letture (giro 49016849671; il gioco di oggi 4513). Guardati i casi: tutti con le due barche all'altezza di una boa, dove la strada fatta si ferma (in bolina è al più l'altezza della boa) ed è **uguale per tutte e due**. Lì la classifica teneva l'ordine com'era, e il distacco contava i secondi da quando il rivale era arrivato a quell'altezza: **cresceva di 1 s al secondo** (nei casi: 5, 7, 9, 11, 13 s). È un difetto del distacco della 1.0.33, non della modifica. **Correzione, decisa dopo aver visto C2 (lo dico):** a pari strada è avanti chi ci è arrivato prima, nella classifica e nel distacco, che diventa la differenza fra i due istanti di arrivo a quell'altezza. Le soglie non cambiano; C1 e C2 rimisurati su semi nuovi.

| Criterio | Soglia | Guardia 183151-183300 (prima stesura) | Conferma 183301-183450 (prima stesura) | **Versione finale**, semi nuovi 183631-183780 e 183781-183810 |
| --- | --- | --- | --- | --- |
| C1 classifica giusta su chi gira prima la boa | nuova ≥ vecchia − 1 punto | 89,29 → 93,43% (+4,1), 81.551 letture | 89,51 → 93,01% (+3,5), 81.108 | **89,60 → 93,94% (+4,3)**, 81.630 letture, 450 regate |
| C2 disaccordi di almeno 2 s | 0 (non decide) | — | — | **0 su 78.735** (gioco di oggi sugli stessi semi: 5391) |
| C3 cambi di posto del pilota | ≤ +10% | −43,5% | −41,4% | **−44,5%** (5360 → 2974) |
| C4 niente cambia in acqua | identico al bit | — | — | **4160 righe su 4160** (450 regate, semi 183451-183600, giro 49018423824), 0 errori della pagina |

Giri: 49015252576 (guardia), 49015667915 (conferma), 49017705515 (C1 finale), 49018420557 (C2 finale). Salti del distacco oltre 5 s in 2 s: 285 → 288 su circa 78.700 letture (solo riportato). `impronta1b.js`, `polare.js`, `raffiche_e_virate.js` identici. Firefox: vedi i collaudi.

**Revisore** (Sonnet, `REVISORE.md`): nessun punto grave. Cosa ne è venuto:
- **C4 dice solo che la simulazione non cambia** (lo strumento non legge né classifica né distacco). Quello che cambia davvero (Coach, moviola, torneo provvisorio) l'hanno controllato i collaudi: `coach_regata`, `storico_rivali` e `torneo` sono verdi in Chromium, senza confronti al bit cambiati.
- **C1 regata per regata** (semi 183631-183780, versione finale): meglio in 313 regate, peggio in 58, uguale in 79; media +4,6 punti per regata, errore standard 0,35.
- **C1 a metà lato**, dove c'erano i disaccordi (finestra da 60 a 240 s prima del giro di boa; semi nuovi 183811-183910, 300 regate, giro 49020789762): vecchia 81,9%, nuova 84,8% (+2,9 punti), meglio in 188 regate e peggio in 87.
- **Semi:** i 54 casi del C2 della prima stesura venivano dai semi 183601-183630 (giro 49016849671): quei semi non si sono più usati. Il C2 finale è su 90 regate.
- **Triangolo:** promesso «solo riportato» nei rischi, **non misurato** (lo strumento corre solo il torneo a bastone).
- **Distacco vuoto a pari strada:** se manca la storia di una delle due barche il distacco resta vuoto per un istante; letture note 78.739 → 78.735 (4 in meno su circa 78.700).

**Collaudi:** giri mirati 49019270141 e 49020529625 (18 collaudi, due browser): tutti verdi. In Firefox `storico_rivali` R3 e `regola18` Z1 sono cambi al bit già dichiarati nella 1.4.32 (uguali col gioco senza patch, giri 49022722297 e 49022725368), riportati nella voce della 1.4.33.
