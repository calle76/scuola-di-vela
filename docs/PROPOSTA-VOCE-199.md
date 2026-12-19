# Voce 199: la «rotta ottimale» non è sempre la migliore (19 dicembre 2026; via di Ale lo stesso giorno)

**Due difetti.** (a) Una barca a numeri, che prova 150 piani di virate a caso per lato, batte la rotta di oltre l'1% in 127 regate su 400 con la Deriva e in 143 col Fiocco (`PROPOSTA-FIOCCO-F2.md`, R3b). (b) Dopo la boa la rotta può passare sopra quella appena girata (17 percorsi corti su 18).

**Causa di (a), misurata** (`sperimentale/voce-199/prova_ricerca.py`, 6 regate, semi 2-4, 8 e 14 nodi, Deriva): per ogni spicchio di 2° il calcolo tiene solo il punto più lontano dall'inizio del lato. Di bolina il fronte è una linea quasi dritta, quindi nello spicchio vince sempre il punto più esterno, non quello più avanti: la rotta scivola verso i lati del campo. Con spicchi più stretti migliora, ma il calcolo dura 2 e 4 volte tanto.

| Ricerca | Rotta contro barca a numeri, sei regate | Tempo di calcolo |
| --- | --- | --- |
| oggi, spicchi di 2° | da −1,6 a +1,8% (più lenta in 5) | 4,9-7,4 s |
| spicchi di 0,5° | da −2,6 a −0,3% | 17-25 s |
| strisce di 10 m | da −3,5 a −0,4% | 1,4-1,7 s |
| **strisce di 5 m** | da −3,9 a −0,5% | 2,2-3,6 s |

**Correzione.** (a) Strisce larghe `ROT_STR` = 5 m parallele alla retta inizio del lato-boa; in ognuna si tiene il punto più avanti. La griglia vicino alla boa resta. (b) Nessun passo a meno di `ROT_BOA` (2 m) dal centro della boa appena girata. `rot.settori = true` rimette tutto com'era (controprova). Larghezza scelta sui semi 2-4: ipotesi nostra.

**Criteri, scritti prima di misurare la correzione** (semi mai guardati 301-340, Deriva e Fiocco, 6-14 nodi):

| # | Cosa | Soglia |
| --- | --- | --- |
| S1 | Rotta più lenta della barca a numeri oltre l'1%, o mancante | al più 1% delle rotte, Deriva e Fiocco |
| S2 | Controprova, `rot.settori` acceso, stesse regate | almeno 20% |
| S3 | Rotta più lenta della barca guidata oltre l'1%, o mancante | 0 |
| S4 | Boe girate dal lato giusto | tutte |
| S5 | Passaggi a meno di 2 m dalla boa appena girata | 0; con `rot.settori` almeno 10 |
| S6 | Rotta nuova più lenta della vecchia di oltre 5 s | al più 1% delle rotte |
| S7 | Tempo di calcolo, mediana | non più di oggi |
| S8 | Arrivi, penalità e posizioni delle regate | identici (la rotta si calcola a regata finita) |
| S9 | Collaudi di rotta, Coach e moviola | verdi, o cambiati e dichiarati |

## Prima misura, strisce di 5 m (giro 50528716127, semi 301-340, 400 regate; collaudi 50528719475 verdi)

| # | Deriva | Fiocco | |
| --- | --- | --- | --- |
| S1 | 22 su 400 (5,5%) | 3 su 400 (0,8%) | **no** |
| S2 | 137 (34,2%) | 148 (37,0%) | sì |
| S3 | non misurato | 0 su 285 | sì |
| S4 | 0 boe girate male | 0 | sì |
| S5 | 0, vecchia 87 su 1600 giri | 0, vecchia 96 | sì |
| S6 | 12 su 400, la peggiore +13,2 s | 6 su 400, +19,3 s | **no** |
| S7 | 0,49 | 0,53 | sì |

Mediana: rotta 20 s più veloce della vecchia (2%). Non pubblicata: prima una variante.

**Variante, scelta su cinque dei casi falliti** (307, 312, 314, 320, 321; si perdono 10-17 s quasi sempre nella seconda bolina): strisce di 3, 2,5, 2 e 1 m, confini spostati a ogni passo, passo di 1 e 0,5 s. Con **1 m** la rotta batte la barca a numeri in 5 casi su 5 (da −0,3 a −3,0%). Il calcolo, alleggerito a parità di risultato, dura 1,6-1,9 volte il vecchio (circa 10 s sul PC di Ale).

**S7 tolto, decisione di Ale** (19 dic: «non importa se ci mette un po' a calcolarla, l'importante è che funzioni bene»): il tempo si riporta soltanto. Dal pulsante il calcolo va un lato per volta e scrive a che punto è, così la pagina non resta bloccata. Gli altri criteri e le soglie non cambiano. **Semi di conferma mai guardati: 401-440.**

## Esito: 1.4.59, strisce di 1 m (giro 50535613218, semi 401-440 mai guardati, 400 regate; collaudi 50535617268 verdi)

| # | Deriva | Fiocco | |
| --- | --- | --- | --- |
| S1 | 0 su 400 | 0 su 400 | sì |
| S2 | vecchia 120 (30,0%) | vecchia 134 (33,5%) | sì |
| S3 | non misurato | 0 su 302 | sì |
| S4 | 0 boe girate male | 0 | sì |
| S5 | 0, vecchia 104 su 1600 giri | 0, vecchia 122 | sì |
| S6 | 0 su 400, la peggiore 3,7 s più veloce | 0 su 400, 7,4 s più veloce | sì |
| S7 (solo riportato) | 1,73 volte | 1,86 volte | tolto |

Mediana: rotta più veloce della vecchia di 27,8 s (2,70%) con la Deriva e 27,2 s (2,85%) col Fiocco; al massimo 86,9 e 103,5 s. S8 e S9: collaudi scelti verdi in Chromium e Firefox (un «noto» già dichiarato).

**Dopo la misura, dal revisore** (niente di grave): se a metà calcolo si lascia la regata, il calcolo si abbandona; se c'è un errore il pulsante si libera; la strada veloce chiede sempre anche la semiretta della boa. Nuovo `collaudo_rotta_pulsante.py`. Con queste correzioni i collaudi di rotta, Coach, moviola e layline sono verdi nei due browser (giro 50541122620). La rotta non cambia: strada veloce e strada lunga identiche punto per punto in 8 regate su 8 (semi 451-452, Deriva e Fiocco).

**Limite:** la barca a numeri prova 150 piani a caso per lato: dice che la rotta non perde da quella, non che sia la migliore possibile.
