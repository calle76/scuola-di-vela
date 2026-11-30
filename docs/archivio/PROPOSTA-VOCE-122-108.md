# Proposta: voci 122 e 108 — quando un tocco è un contatto nuovo, e staccarsi dopo un contatto

**Fermata 1** (29 novembre 2026 sera, Opus; parte B riscritta la notte del 29 sui tempi del gioco): solo proposta, niente codice nel gioco. **Tempo che merita:** una giornata (due parti, misurate nello stesso giro).

## Il problema, in due pezzi che si tengono

- **Voce 122 (oss. 157, regata di Ale del 29/11 alle 18:12):** quattro tocchi nuovi dopo che gli scafi si erano staccati di 0,6-1,3 m. Sotto `D_STACCO` = 2 m (1.3.85) per il gioco sono lo stesso contatto: niente suono, niente penalità. Il suono solo con la penalità è già deciso (Ale, `DECISIONI.md`): il nodo è **quando un tocco è un incidente nuovo**.
- **Voce 108 (misura della voce 106, 900 regate, semi 5301-5600):** 145 contatti su 598 prima del via restano con gli scafi a meno di 0,5 m per più di 10 s (fino a 44 s), quasi tutti con le stesse mure; dopo il via 0 su 389. Chi deve stare lontano, lento o fermo, non si stacca: oggi nessuna riga della guida dei rivali dice «dopo un urto allontanati».
- **Perché insieme:** le barche che restano incollate sono proprio quelle che si ritoccano senza staccarsi davvero. Se chi ha la colpa si allontana (108), i ritocchi sotto 2 m che restano sono quasi solo quelli in cui una barca torna sull'altra con una manovra: quelli che le fonti chiamano incidenti nuovi (122).

## Cosa dicono le fonti (parafrasi)

- **F148, Appeal 65 di US Sailing:** il secondo fatto è un incidente a sé, con la sua penalità, se non era la conseguenza inevitabile del primo; contano cosa fa ogni barca, distanze e condizioni, non il tempo (vale anche a pochi secondi).
- **F149, forum con l'appello RYA 2003/3 citato in seconda mano:** collisioni legate da causa ed effetto possono essere un incidente solo; due tocchi con una manovra in mezzo sono due incidenti. Un parere: chi resta lì dopo il primo urto non sta facendo una penalità valida.
- **F15 regola 44.2 e F74 (Perry):** chi fa la penalità si allontana prima possibile dalle altre barche. **F15 regola 14:** evitare il contatto se ragionevolmente possibile, anche per chi ha la precedenza.

## Modello proposto (il più semplice plausibile)

**Parte A — staccarsi dopo un contatto (voce 108, guida dei rivali).** Dopo un contatto, il rivale **in colpa** (con il giocatore o con un altro rivale) passa per al massimo `T_STACCO` s in «mi stacco»: prua girata di `ANG_STACCO` gradi dalla parte opposta all'altra barca (poggiando o orzando, quella che lo allontana, senza virare né strambare) e scotta regolata per andare, finché gli scafi non sono a `D_STACCO` = 2 m. Poi torna alla guida di sempre. Vale prima e dopo il via. Se l'altra barca è il giocatore, il giocatore fa quello che vuole.

**Parte B — tocco nuovo (voce 122, giuria in `contacts`), riscritta il 29 nov notte (Ale: «coerente con quello che avviene nel gioco, dai il tempo per fare la manovra di allontanamento»).**

*Cosa dicono le fonti e cosa no.* F148 dà il criterio: il secondo tocco è un incidente nuovo se **non era la conseguenza inevitabile** del primo, cioè se si poteva evitare; contano cosa fanno le barche, non il tempo in sé. F149 (forum, pareri) aggiunge: urti legati da causa ed effetto possono essere uno solo; una manovra in mezzo fa due incidenti. **Nessuna fonte dà distanze o tempi:** quelli qui sotto vengono dal gioco, e la traduzione di «evitabile» in numeri è una semplificazione nostra, dichiarata (principio 4). Una prima versione di questa parte chiedeva una manovra verso l'altra barca; non bastava, perché anche chi resta lì e ci ricade addosso senza girare la prua poteva evitarlo allontanandosi.

*Quanto ci mettono le barche del gioco ad allontanarsi* (archivio della voce 106, giro 46253112961, 900 regate col pilota, 987 contatti; distacco = scafi a 0,5 m):

| | contatti | mediana | 75% | 90% | il più lento |
| --- | --- | --- | --- | --- | --- |
| dopo il via, colpa al pilota | 123 | 1,8 s | 2,6 s | 3,6 s | 8,7 s |
| dopo il via, colpa a un rivale | 266 | 1,8 s | 2,3 s | 3,4 s | 9,1 s |
| prima del via, colpa al pilota | 170 | 3,4 s | 9,5 s | 22,4 s | 42,0 s |
| prima del via, colpa a un rivale | 428 | 3,4 s | 9,5 s | 23,7 s | 44,1 s |

Dopo il via, quando le barche vanno, 9 su 10 si staccano entro 3,5 s e tutte entro 9 s: è il tempo che il gioco stesso mostra per una manovra di allontanamento. Prima del via i tempi lunghi sono il difetto della 108 (barche lente o ferme che non provano a staccarsi), non un limite delle barche: per questo non si usano come misura. Ritocchi dopo un distacco vero: 11 in tutto, da 1,9 a 57 s dopo il distacco.

*La regola.* Dopo un contatto, un tocco nuovo fra le stesse due barche è un **contatto nuovo** (colpa decisa come sempre, penalità, suono) se:
1. gli scafi si sono staccati di 2 m (come oggi); **oppure**
2. gli scafi si sono staccati di almeno 0,5 m (`D_MIN`: più della spinta del gioco dopo un urto, 0,3 m, quindi un distacco vero) **e** sono passati almeno `T_ALLONTANA` = 4 s dal contatto (il 90% dopo il via, arrotondato in su): la barca in colpa ha avuto il tempo di allontanarsi e il tocco si poteva evitare. Chi è tornato addosso, con una manovra o restando lì, lo dice poi la giuria.

Restano **lo stesso incidente**: i tocchi senza un distacco di 0,5 m (barche che strisciano o restano schiacciate: causa ed effetto, F149) e quelli entro 4 s dal contatto (rimbalzo, non c'era il tempo di fare niente). Niente angoli di prua da misurare: la condizione usa solo distanze e tempi che il gioco ha già.

*Col caso noto di Ale (oss. 157, si riporta e basta):* M1-M4 hanno distacchi di 0,61-1,33 m e ritocchi 4,6, 9, 10 e 19 s dopo il contatto: con questa regola diventano tutti e quattro contatti nuovi (M1 di poco: 4,6 s contro 4).

**Costanti nuove, tutte ipotesi nostre:** parte A `T_STACCO` 10 s (il distacco più lento dopo il via è 9,1 s), `ANG_STACCO` 30°; parte B `D_MIN` 0,5 m, `T_ALLONTANA` 4 s (dai dati del gioco qui sopra; se le misure lo chiedono si prova anche 3,5 s o 9 s, dichiarato prima). Interruttori `V108` e `V122` per misurare le due parti da sole e insieme.

## Criteri (attese nostre, scritte prima di misurare)

Misure su semi di guardia (regate 5001-5150, banco F7 1-600, banco precedenze come nella 106), poi conferma su semi mai guardati (regate 5151-5300, banco 601-1200) per le soglie che decidono.

| # | Criterio | Soglia |
| --- | --- | --- |
| S1 | Caso noto (oss. 157, M1-M4 di Ale) ripassato in `contacts()` come in `riproduci106.py`. **Ale (29 nov notte): in quelle regate puntava l'avversario e gli stava addosso, senza cercare di allontanarsi**: tocchi evitabili, quindi per le fonti incidenti nuovi | **4 su 4 contatti nuovi**; la colpa di ciascuno si riporta con la regola |
| S2 | 108: contatti prima del via con gli scafi sotto 0,5 m per più di 10 s (`misura_separazione.py`, semi 5301-5600) | da 145 su 598 a **al massimo 15** (parte A) |
| S3 | Distacco dopo un contatto (stessa misura): 90% delle coppie staccate di 0,5 m | da 17 s a **al massimo 8 s** |
| S4 | Contatti in tutto e colpa del pilota nelle regate (A+B contro il gioco com'è) | **al massimo +10%** ciascuno (come N4 della 106) |
| S5 | Coppie con due contatti a meno di 10 s con la stessa regola e la stessa barca in colpa (450 regate) | **al massimo 4** |
| S6 | Banco F7 (`banco_tocchi.py`): ritocchi dopo uno stacco di 0,5 m e oltre 4 s contati; struscio e ritocchi entro 4 s contati in più | tutti contati; **0** in più |
| S7 | Banco delle precedenze (tappe 1 e 2, semi della 105): contatti per famiglia | **al massimo +10%** per famiglia, F5 alla boa compresa |
| S8 | Scuola: arrivi e contatti (regate di `regole_15_16` R3) | non peggiora: contatti non di più, arrivi entro 1 s |
| S9 | Invarianti (`collaudo_invarianti.py`) sulle regate della misura | 0 righe |
| S11 | Regate vere di Ale e Lucio (`tests/leggi_regate.py`, 85 regate): ritocchi che diventerebbero contatti nuovi | **si riporta**, con i casi uno per uno |
| S10 | Giocabilità: un rivale in «mi stacco» non tocca una terza barca più di prima | contatti con una terza barca nei 10 s dopo un contatto: **non di più** |

Un controllo con 0 casi non conta come passato.

## Rischi

- **Parte A** cambia la guida dei rivali: partenze dei rivali più lente (chi si stacca perde il posto sulla linea) e risultati del torneo diversi; da guardare il piazzamento medio dei rivali. Nei mucchi chi si stacca può finire su una terza barca (S10).
- **Parte B** conta di più col giocatore: chi dopo un urto in colpa resta lì e ritocca dopo 4 s prende una penalità nuova. È quello che dicono le fonti, ma va misurato (S4, colpa del pilota al massimo +10%; S11 sulle regate vere).
- I confronti al bit dei collaudi cambiano (contatti e guida): riferimenti da rifare alla versione nuova, dopo aver guardato le regate della Scuola diverse una per una.
- La 114 (guida come macchina a stati) rifarà la parte A in modo più pulito: qui si fa la versione semplice, che la 114 potrà assorbire come stato «mi stacco».

## Cosa serve da Ale

Il via (o no) alle due parti; se preferisce, solo la B (la giuria) e la A dopo con la 114.
