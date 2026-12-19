# F2: le regate del Fiocco (proposta, 19 dicembre 2026)

**Via di Ale il 19 dicembre 2026, nell'ordine in fondo. F2.0 fatta nella 1.4.53.** Viene da `PROPOSTA-FIOCCO-NEL-GIOCO.md` (tappa F2). Tutto resta nella versione di prova (`?prova`).

## Cosa cambia fra le due barche (misurato, `sperimentale/fiocco-f2/angoli.js`)

| Nodi | Bolina, prua: Deriva / Fiocco | Verso il vento (nodi) | Traverso (nodi) | Poppa, prua: Deriva / Fiocco |
| --- | --- | --- | --- | --- |
| 6 | 44° / 46° | 2,54 / 2,58 | 4,3 / 4,9 | 170° / 165° a farfalla |
| 8 | 42° / 46° | 3,12 / 3,16 | 5,1 / 5,7 | 170° / 165° a farfalla |
| 10 | 40° / 42° | 3,50 / 3,52 | 6,1 / 6,5 | 175° / 170° a farfalla |
| 12 | 42° / 46° | 3,62 / 3,85 | 7,4 / 7,6 | 170° / 175° a farfalla |
| 14 | 42° / 46° | 3,67 / 4,14 | 9,0 / 11,0 | 170° / 170° a farfalla |
| 16 | 46° / 48° | 3,72 / 4,29 | 10,1 / 14,0 | 170° / 170° a farfalla |

- **Il traverso col vento forte è troppo veloce** (misura qui sotto): da correggere prima dei rivali.
- In poppa le due barche vanno quasi uguali; la differenza sta nel tenere la farfalla.

## F2.0, prima misura: il traverso contro F4 (19 dicembre 2026)

`sperimentale/fiocco-f2/traverso.js`, prua a 90°, velocità in nodi. F4 è il 470 con randa e fiocco, figure 30 e 31: curve **calcolate** dagli autori, lette da noi sulla griglia (circa ±0,3 nodi).

| Vento, m/s (nodi) | 5 (9,7) | 6 (11,7) | 7 (13,6) | 8 (15,6) | 9 (17,5) | 10 (19,4) |
| --- | --- | --- | --- | --- | --- | --- |
| Gioco | 6,5 | 7,6 | 9,7 | 13,7 | 15,4 | 18,2 |
| F4 | 6,4 | 7,5 | 9,5 | 10,8 | 11,4 | 11,6 |
| Scarto | +0,1 | +0,1 | +0,2 | **+2,9** | **+4,0** | **+6,6** |

- Fino a circa 14 nodi di vento la barca torna; da 15-16 in su corre troppo.
- **Causa trovata (1.4.53): troppo poca forza di lato delle vele** fra 40 e 100° apparenti (`sperimentale/fiocco-f2/spinta.js`). Prima di misurare: Due sospetti: la resistenza dello scafo oltre 6 m/s, dove la tabella finisce e il gioco prolunga la retta; la spinta delle vele quando il peso è già tutto fuori (da 8 m/s).
- **Dopo la 1.4.53** (`tests/fisica/fiocco_traverso.js`): scarto al massimo 0,5 nodi a 90°. Al lasco resta veloce col vento forte: a 110° con 10 m/s 14,2 nodi, contro circa 12,9 di F4 e 13,4 dei 470 veri (F221, di solito con lo spinnaker).
- **Da sapere per i rivali (F2.2):** ora in raffica forte a scotta ferma la barca scuffia, come deve; i rivali devono lascare. Il criterio F3 lo misura.
- **Criterio della correzione (attesa nostra):** scarto entro 1 nodo a 90° da 5 a 10 m/s, con bolina e virata della 1.4.52 ancora dentro i loro criteri.

## I passi, ognuno una versione

| Passo | Cosa | Controllo principale |
| --- | --- | --- |
| **F2.0** | Correggere la velocità al traverso col vento forte e confrontare il lasco. Prima di tarare i rivali: se la barca cambia dopo, si rifà tutto | entro 1 nodo da F4 a 90° |
| **F2.1** | Tabella delle velocità del Fiocco accanto a quella della Deriva (`rotta-dati.js`): rotta ottimale e layline usano quella della barca in gara | rotta mai più lenta della barca, come nella 1.4.50 |
| **F2.2** | Rivali con la barca a due: angoli di bolina e poppa dalla tabella, fiocco automatico, farfalla in poppa. Una regata singola contro rivali, dal menu del Fiocco | F1-F5 qui sotto |
| **F2.3** | Pannello nuovo (voce 198), due o tre bozze fra cui scegli tu | nessun pixel di eccesso |

## Criteri della F2.2 (soglie: attese nostre, scritte prima)

| # | Cosa | Soglia |
| --- | --- | --- |
| F1 | Deriva: regate coi semi dei confronti al bit | identiche |
| F2 | 150 regate del Fiocco, 6-14 nodi: rivali arrivati | almeno il 95% |
| F3 | Scuffie dei rivali, per regata | non più del doppio della Deriva con gli stessi semi e venti |
| F4 | Contatti per regata | al più il 25% in più della Deriva, stessi semi |
| F5 | Rivale più forte contro la rotta ottimale del Fiocco | distacco in percentuale entro 3 punti da quello della Deriva |

## Rischi

- **La guida è tarata sulla Deriva** (attesa prima del via, giro della boa, chi cede). Con 4,7 m di barca e una virata diversa i contatti possono salire: per questo F4 si misura sugli stessi semi.
- **La lunghezza della barca** è scritta in molte costanti della guida (`BOAT.length`, 4,2 m) calcolate all'avvio: vanno fatte dipendere dalla barca in gara, senza cambiare la Deriva.
- **Voce 200** (lo sbandamento che non cambia lato in virata): se si corregge dopo, i rivali del Fiocco si ritarano. Conviene decidere prima della F2.2.

## Ordine consigliato

F2.0, poi la voce 200, poi F2.1 e F2.2. **Serve il via di Ale** sull'insieme; le scelte tecniche le faccio io.
