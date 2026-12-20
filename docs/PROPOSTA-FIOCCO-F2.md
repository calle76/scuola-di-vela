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

## F2.1: rotta ottimale e layline del Fiocco (19 dicembre 2026)

**Modello.** Una seconda tabella (`ROT_POL_F`, stesso formato, in `js/rotta-dati.js`), calcolata col motore del gioco: prua ferma, randa a 26 posizioni, fiocco automatico o a 6 posizioni fisse, farfalla provata da 140°. `rotRiga` sceglie la tabella dalla barca in gara (`S.fiocco`); rotta, layline e secondi persi del Coach la usano da soli. Costo di virata e strambata misurato come per la Deriva. Le regate del Fiocco non ci sono ancora (F2.2): nei collaudi la barca del Fiocco si mette da fuori in una regata del torneo.

**Criteri, scritti prima di misurare (soglie: attese nostre).**

| # | Cosa | Soglia |
| --- | --- | --- |
| R1 | Deriva: tabella e rotte sulle stesse regate, prima e dopo | identiche al bit |
| R2 | Tabella contro il motore in punti a caso fra le righe (forza e angolo), almeno 100 | scarto mediano entro 2%, 95% dei punti entro 6% |
| R3 | Regate del Fiocco col pilota, 6-14 nodi, semi scelti e poi semi mai guardati: rotta mancante o più lenta della barca oltre l'1% | 0 |
| R4 | Boe girate dal lato giusto nelle stesse rotte | tutte |
| R5 | Controprova: stesse regate con la tabella della Deriva | almeno 10 casi sbagliati, o rotta diversa in quasi tutte, detto com'è |
| R6 | Layline: angolo della tabella contro la miglior bolina cercata col motore a passi di 1°, 6-16 nodi | entro 3° |
| R7 | Tempo di calcolo della rotta, Fiocco contro Deriva | al più +25% |

**Aggiunta dopo la prima prova (13 regate), dichiarata:** R3 col pilota misura poco. Il pilota, tarato sulla Deriva, va l'8-21% più piano della rotta; uno più forte scuffia a 14 nodi e resta al 6-19%; la controprova R5 dà 0 casi. Criteri nuovi, scritti prima di misurarli:

| # | Cosa | Soglia |
| --- | --- | --- |
| R3b | «Barca a numeri»: va alla velocità della tabella, per ogni lato prova 150 piani di virate a caso e tiene il migliore; non usa la ricerca della rotta. (Prima stesura, scartata su 8 regate: sempre la direzione che avvicina di più; era il 10% più lenta della rotta e la controprova dava 0.) Rotta più lenta di lei oltre l'1%, o mancante | 0 |
| R5b | Controprova: la stessa barca contro la rotta con la tabella della Deriva | almeno 10 casi |

**Esito (19 dicembre 2026, 1.4.58).** Su GitHub 400 regate, semi 1-20 (giro 50522881431) e semi mai guardati 201-220 (50522885036), 6-14 nodi; 299 arrivate.

| # | Risultato | |
| --- | --- | --- |
| R1 | Tabella identica al bit; rotta, testi e fili identici alla 1.4.57 in 8 regate su 8 | sì |
| R2 | 120 punti: scarto mediano 0,07%, 95% entro 1,40% | sì |
| R3 | 0 su 299. Dice poco: la barca guidata è circa il 15% più lenta della rotta | sì |
| R4 | boe girate male 0 su 400 | sì |
| R5 | tabella della Deriva: 1 caso su 299 (soglia 10); tempo diverso di oltre l'1% in 247 | **no** |
| R6 | differenza massima 1,7° (10 nodi) | sì |
| R7 | 0,91 e 0,92 volte la Deriva | sì |
| R3b | barca a numeri più veloce della rotta di oltre l'1% in **143 su 400** (mediana 0,5%, al massimo 5,1%) | **no** |
| R5b | con la tabella della Deriva 315 su 400 | sì |

- **Perché entra con R3b fuori:** non è la tabella. Nelle stesse 400 regate, tutto con la Deriva (tabella sua, barca a numeri sua), i casi sono 127: il limite è nella ricerca della rotta e c'era già. Si perdono circa 5 s per bolina (mediana). Con passo di 1 s invece di 1,5 resta (4 regate). La causa precisa non è provata; sospetto: per ogni spicchio si tiene solo il punto più lontano. Va nella voce 199.
- **Costo delle manovre:** virata 0,5-1,5 s (mediana 0,6; la Deriva con lo stesso timoniere 1,0-1,5), strambata 0-0,1 s. Nella rotta contano 1 s tutte e due: ipotesi nostra, forse ottimista, perché nel gioco la virata costa poca velocità (voce 200) e il fiocco cambia lato subito. La Deriva resta a 2 s. **Dalla 1.4.62:** virata 1,0-2,9 s (mediana 1,2), strambata 0,1-0,4; nella rotta resta 1 s, ottimista con 6-8 nodi.
- **Revisione indipendente:** nessun errore grave. Chiedeva di provare che R3b non viene dalla tabella (fatto, qui sopra).
- **Per la F2.2:** la tabella si sceglie dalla barca del giocatore (`S.fiocco`) e vale anche per i rivali (`vmgPoppa`, `layLee`, `rotLatiBarca`). Va bene se in regata sono tutti con la stessa barca; con barche miste va passata la barca. Se cambia il motore del Fiocco, rifare la tabella (`polare_tabella_fiocco.js --scrivi`).

## F2.2: rivali con la barca a due (20 dicembre 2026)

**Modello.** Dal menu del Fiocco si apre lo stesso riquadro dell'allenamento («Regata del Fiocco»), con percorso, penalità, vento e rivali da scegliere (sempre sei barche); record a parte. La guida dei rivali è quella della Deriva. Cambia solo questo:

| Cosa | Numero | Da dove |
| --- | --- | --- |
| Lunghezza della barca in gara (distanze della guida, zona della boa, cono, scafo dei contatti, disegno) | 4,7 m invece di 4,2 | F212; larghezza in proporzione, ipotesi nostra |
| Angolo di bolina dei rivali | 2° più largo | `guida_bolina.js`, stessa guida sulle due barche, 6-14 nodi |
| Angolo in poppa | dalla tabella del Fiocco, a farfalla | F2.1 |
| Fiocco dei rivali | automatico; mollato quando è mollata la randa | ipotesi nostra |
| Attesa del via | a 35° dal vento invece di 45-55° | a 55° col fiocco mollato va ancora a 1-2 nodi |
| Regola «piantata nel vento» | 10° prima | differenza fra i due angoli morti (22° e 12°) |
| Simulazione di dove ci si ferma | da 40 m dalla linea invece di 20 | arriva più veloce; ipotesi nostra |
| Avvicinamento al via | 4 nodi al massimo (`FIOCCO_PIANO`) | scelto fra cinque varianti, semi 1-30 |
| Precedenze prima del via | si cede anche a vele mollate, sopra 1,5 nodi (`FIOCCO_CEDE`) | come sopra |
| Limite di scuffia in virata (voce 200) | 60° dai due lati | prima, fra 45 e 60°, scuffiava per il solo cambio di segno |

**Sei barche (Ale, 20 dic 2026: «le regate a 4 non ci saranno più»).** Scritto prima di avere i risultati della conferma a 4 barche: le regate del Fiocco si corrono sempre in 6. La conferma che decide è quella a 6 barche, semi **241-270** (mai usati), stessi venti e stesse soglie F1-F5, Deriva e Fiocco tutte e due con 6 barche; quella a 4 (semi 201-230), già partita, si riporta e basta. Le manopole della partenza sono state scelte con 4 barche (semi 1-30).

**Metro:** `sperimentale/fiocco-f2/misura_rivali_fiocco.py`: la stessa regata (seme, vento, rivali) con le due barche, bastone lungo, 4 barche, penalità sul punteggio; il giocatore è guidato dal pilota. **Semi scritti prima:** 1-30 per scegliere, 201-230 per confermare, ognuno a 6, 8, 10, 12 e 14 nodi (150 regate a coppie). Le soglie sono quelle di F1-F5, qui sopra. F4 conta tutti i contatti; quelli fra soli rivali si riportano. Prima di scrivere questa riga erano state viste solo poche regate dei semi 1-5 (per far funzionare la partenza).

### Esito della F2.2: F1-F5 passano (1.4.61)

| Prova (Deriva / Fiocco) | Arrivati (F2) | Scuffie (F3) | Contatti (F4) | Distacco dalla rotta (F5) |
| --- | --- | --- | --- | --- |
| Prima stesura, 4 barche, semi 1-30 | 100 / 100% | 7 / 3 | 98 / 129, **non passa** (+32%) | 11,3 / 11,7% |
| Stesura finale, 4 barche, semi 201-230 | 100 / 100% | 2 / 4, proprio sul limite | 95 / 47 | 11,9 / 12,1% |
| **Stesura finale, 6 barche, semi 241-270 (decide)** | 99,9 / 100% | 5 / 5 | 245 / 159 | 10,8 / 11,7% |
| Triangolo, giri, 6 barche, semi 231-240 (50 regate) | 98,8 / 99,2% | 3 / 5 | 58 / 53 | non misurato |

- **Taratura:** le due manopole dell'avvicinamento sono state scelte proprio sui contatti prima del via (63 -> 18 in 150 regate), quindi la prova di F4 sono solo i semi mai guardati.
- **F1:** Deriva identica in 350 regate su 350 (semi 201-270), e `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` uguali al riferimento.
- **Revisione indipendente:** niente di grave. Da qui la prova con triangolo e giri e il controllo della scuffia dai due lati. Lo scatto temuto a 35 gradi non avviene: 0 casi su 400 000 conti.
- **Non ricalcolate per 4,7 m:** le distanze della guida scritte in metri (posti al via, raggio alla boa, distanza a cui si guarda chi cede). Restano quelle della Deriva.
