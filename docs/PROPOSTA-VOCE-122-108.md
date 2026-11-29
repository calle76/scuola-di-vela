# Proposta: voci 122 e 108 — quando un tocco è un contatto nuovo, e staccarsi dopo un contatto

**Fermata 1** (29 novembre 2026 sera, Opus): solo proposta, niente codice nel gioco. **Tempo che merita:** una giornata (due parti, misurate nello stesso giro).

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

**Parte B — tocco nuovo (voce 122, giuria in `contacts`).** Dopo il primo tocco il gioco si ricorda, per la coppia, la distanza più grande raggiunta fra gli scafi e la prua di ciascuna barca in quel momento. Un tocco dopo è un **contatto nuovo** (colpa, penalità, suono) se:
1. gli scafi si sono staccati di 2 m (come oggi), **oppure**
2. si sono staccati di almeno `D_MIN` = 0,5 m (più della spinta del gioco, 0,3 m) **e** dopo il momento del distacco più grande una delle due ha girato la prua verso l'altra di almeno `G_MANOVRA` gradi: è tornata sull'altra con una manovra, quindi il tocco non era inevitabile (F148).

Senza manovra (barche dritte che si riavvicinano per lo scarroccio o per la spinta) resta lo stesso incidente. La colpa del contatto nuovo si decide come sempre (`chiCede1516`).

**Costanti nuove, tutte ipotesi nostre:** `T_STACCO` 10 s, `ANG_STACCO` 30°, `D_MIN` 0,5 m (già provata nella 106 come stacco, qui serve solo insieme alla manovra), `G_MANOVRA` 10°. Interruttori `V108` e `V122` per misurare le due parti da sole e insieme.

## Criteri (attese nostre, scritte prima di misurare)

Misure su semi di guardia (regate 5001-5150, banco F7 1-600, banco precedenze come nella 106), poi conferma su semi mai guardati (regate 5151-5300, banco 601-1200) per le soglie che decidono.

| # | Criterio | Soglia |
| --- | --- | --- |
| S1 | Caso noto (oss. 157, M1-M4 di Ale) ripassato in `contacts()` come in `riproduci106.py` | **si riporta e basta** (Ale: «non ti accanire sul mio caso»); si dice quanti dei 4 diventano contatti nuovi e perché |
| S2 | 108: contatti prima del via con gli scafi sotto 0,5 m per più di 10 s (`misura_separazione.py`, semi 5301-5600) | da 145 su 598 a **al massimo 15** (parte A) |
| S3 | Distacco dopo un contatto (stessa misura): 90% delle coppie staccate di 0,5 m | da 17 s a **al massimo 8 s** |
| S4 | Contatti in tutto e colpa del pilota nelle regate (A+B contro il gioco com'è) | **al massimo +10%** ciascuno (come N4 della 106) |
| S5 | Coppie con due contatti a meno di 10 s con la stessa regola e la stessa barca in colpa (450 regate) | **al massimo 4** |
| S6 | Banco F7 (`banco_tocchi.py`): ritocchi dopo uno stacco di 0,5 m **con manovra** contati; struscio e ritocchi senza manovra contati in più | tutti contati; **0** in più |
| S7 | Banco delle precedenze (tappe 1 e 2, semi della 105): contatti per famiglia | **al massimo +10%** per famiglia, F5 alla boa compresa |
| S8 | Scuola: arrivi e contatti (regate di `regole_15_16` R3) | non peggiora: contatti non di più, arrivi entro 1 s |
| S9 | Invarianti (`collaudo_invarianti.py`) sulle regate della misura | 0 righe |
| S10 | Giocabilità: un rivale in «mi stacco» non tocca una terza barca più di prima | contatti con una terza barca nei 10 s dopo un contatto: **non di più** |

Un controllo con 0 casi non conta come passato.

## Rischi

- **Parte A** cambia la guida dei rivali: partenze dei rivali più lente (chi si stacca perde il posto sulla linea) e risultati del torneo diversi; da guardare il piazzamento medio dei rivali. Nei mucchi chi si stacca può finire su una terza barca (S10).
- **Parte B** legge la prua del giocatore: col timone mosso a piccoli colpi un giro di 10° arriva facile, e i ritocchi del giocatore potrebbero contare troppo (S4, colpa del pilota). Se succede, si prova 15-20° (dichiarato prima).
- I confronti al bit dei collaudi cambiano (contatti e guida): riferimenti da rifare alla versione nuova, dopo aver guardato le regate della Scuola diverse una per una.
- La 114 (guida come macchina a stati) rifarà la parte A in modo più pulito: qui si fa la versione semplice, che la 114 potrà assorbire come stato «mi stacco».

## Cosa serve da Ale

Il via (o no) alle due parti; se preferisce, solo la B (la giuria) e la A dopo con la 114.
