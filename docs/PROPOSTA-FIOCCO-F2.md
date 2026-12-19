# F2: le regate del Fiocco (proposta, 19 dicembre 2026)

**Fermata 1: niente codice nel gioco.** Viene da `PROPOSTA-FIOCCO-NEL-GIOCO.md` (tappa F2). Tutto resta nella versione di prova (`?prova`).

## Cosa cambia fra le due barche (misurato, `sperimentale/fiocco-f2/angoli.js`)

| Nodi | Bolina, prua: Deriva / Fiocco | Verso il vento (nodi) | Traverso (nodi) | Poppa, prua: Deriva / Fiocco |
| --- | --- | --- | --- | --- |
| 6 | 44° / 46° | 2,54 / 2,58 | 4,3 / 4,9 | 170° / 165° a farfalla |
| 8 | 42° / 46° | 3,12 / 3,16 | 5,1 / 5,7 | 170° / 165° a farfalla |
| 10 | 40° / 42° | 3,50 / 3,52 | 6,1 / 6,5 | 175° / 170° a farfalla |
| 12 | 42° / 46° | 3,62 / 3,85 | 7,4 / 7,6 | 170° / 175° a farfalla |
| 14 | 42° / 46° | 3,67 / 4,14 | 9,0 / 11,0 | 170° / 170° a farfalla |
| 16 | 46° / 48° | 3,72 / 4,29 | 10,1 / 14,0 | 170° / 170° a farfalla |

- **Da guardare prima:** il traverso a 14-16 nodi (11 e 14 nodi) sembra molto per una deriva a due senza spinnaker. Nessun banco lo ha confrontato con una fonte: la 193 si ferma a 5 m/s, circa 10 nodi.
- In poppa le due barche vanno quasi uguali; la differenza sta nel tenere la farfalla.

## I passi, ognuno una versione

| Passo | Cosa | Controllo principale |
| --- | --- | --- |
| **F2.0** | Velocità al traverso e al lasco da 12 a 16 nodi contro una fonte. Prima di tarare i rivali: se la barca cambia dopo, si rifà tutto | scarto dalla fonte, dichiarato |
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
