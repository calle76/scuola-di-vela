# Proposta: la guida dei rivali come macchina a stati (voce 114)

*Fermata 1, 7 dicembre 2026 (Opus, gioco alla 1.4.8). Dentro ci sono la 114 A (attesa prima del via, patch `sperimentale/voce-114a/v114e.patch`), la 104 (zig-zag) e i due rossi accettati il 6 dic (`avversari_deriva` caso 83, `avversari1b` scenario 5 in Firefox). Nessun codice nel gioco finché non c'è il via.*

## 1. Perché una voce a sé, dopo 11 prove andate male

- **104 (29 nov):** 7 toppe sulla previsione di chi cede, nessuna passa; gli zig-zag in F2 crescono (125 → 135-260). Causa trovata allora: circa **4 cambi di idea su 10 vengono da chi deve cedere che si scambia** (sopravento/sottovento), non dalla previsione.
- **114 A (4-5 dic):** 4 guide nuove dell'attesa, nessuna passa: esperti −15/−18% di contatti contro −40% chiesto, partenze −3,4/−3,7 punti. Tutte tolgono zig-zag (−73/−75%) e poppa veloce (−92%).
- **Cosa hanno in comune:** ogni prova era una riga in più dentro `aiControl` (`js/regate.js`), una funzione di circa 150 righe dove la rotta voluta passa per 12 correzioni una dopo l'altra (partenza, aggressiva, strambate, `cedeAvv1b`, `staccaAvv`, giri, angolo morto, abbrivio, piantata, giuria…), **rifatte da zero a ogni passo**. Una decisione presa al passo prima non esiste: per questo una barca cede, smette, ricede. E nessuno strumento dice **in che fase della guida** era una barca quando ha toccato: le cause le abbiamo indovinate (e due volte sbagliate, `METODO.md` 5 dic).

**Quindi l'ordine proposto è il contrario delle prove fatte:** prima si dà alla guida una forma a stati **senza cambiare niente in acqua** (identica al bit), e se ne ricava la sonda; poi si cambia **un solo stato per volta**, misurato.

## 2. Com'è oggi (letto in `aiControl`, `cedeAvv1b`, `staccaAvv`, 1.4.8)

Gli stati ci sono già, ma impliciti, sparsi in campi della barca (`goStart`, `ripos`, `ocs`, `cedeA`, `cedeDa`, `rottaU`, `stacca`, `gDebt`, `aggiraT`, `fin`):

| Stato di fatto | Come si riconosce oggi | Si decide |
| --- | --- | --- |
| verso la zona d'attesa (−180 → −45 s) | `leg 0`, `far`, guida generale verso il punto 6 lunghezze dietro | a ogni passo |
| attesa vicino alla linea / riposizionamento | `hold`, `ripos` | a ogni passo (ripos con memoria) |
| partenza | `goStart` | evento (simulazione), con memoria |
| rientro dopo anticipo, fuori dagli estremi | `ocs`, `fuori` | a ogni passo |
| in rotta: bolina, lasco, poppa | angolo del bersaglio | a ogni passo, bordi a tempo |
| vicino alla boa | `near` (30 m), `boa` (40 m) | a ogni passo |
| cedo a X | `cedeA` | **a ogni passo**: previsione e «chi cede» rifatti |
| mi stacco dopo un contatto (108) | `stacca` | evento, con memoria |
| giri di penalità | `giroAI` | evento, con memoria |
| arrivata | `fin` | evento |

Le parti che già funzionano bene sono proprio quelle con memoria (partenza, stacco, giri). Quelle che fanno zig-zag e confusione sono quelle rifatte a ogni passo (cedo, attesa lontana).

## 3. Il modello più semplice plausibile

Ogni rivale ha **uno stato con nome** (`b.st`) e cambia stato **solo per eventi scritti**; dentro uno stato le decisioni prese all'ingresso restano (isteresi). Stati:

1. **ATTESA** (da −180 s a −T_AVV): la zona d'attesa di `v114e` (a dritta, piano, niente virate).
2. **AVVICINAMENTO** (da −T_AVV allo sparo simulato): come oggi.
3. **PARTENZA** (`goStart` fino al taglio): come oggi.
4. **RIENTRO** (anticipo o fuori dagli estremi): come oggi.
5. **IN ROTTA** (bolina, lasco, poppa): come oggi.
6. **BOA** (dentro i 40 m della boa da girare fino a 40 m dopo): come oggi; diventerà stato vero in una tappa dopo (§7).
7. **CEDO a X**: stato sovrapposto agli altri (si torna a quello di prima). **Si entra** quando la previsione dice contatto entro T_CEDE e chi cede sono io; **all'ingresso si fissano** l'altra barca, la regola per cui cedo e la rotta di scarto (scelta come oggi, una volta). **Si esce** solo per un evento: l'altra è passata (distanza in aumento e scafi oltre 2 lunghezze) o T_MAX scaduto (oggi `SCARTO_MAX` 25 s). Dentro lo stato **non si ricalcola chi cede**: è la causa dei 4 cambi su 10 della 104. Si cambia lo scarto solo se la distanza prevista scende sotto D_EMERG (allora lo scarto più largo, una volta).
8. **STACCO** (108), **GIRI**, **ARRIVATA**: come oggi.

**Esperti e principianti (regola del 2 dic):** ogni costante nuova ha due estremi. Nuove sono solo T_MIN_CEDO (tempo minimo nello stato, principiante 1,5 s, esperto 3 s, come T_ISTERESI della 114 A) e D_EMERG (1 lunghezza per tutti, come D_GIRA). Ipotesi nostre; le altre costanti sono quelle di oggi.

## 4. Le tappe (ognuna con la sua fermata 2 e il suo interruttore)

| Tappa | Cosa | Effetto in acqua | Tempo massimo |
| --- | --- | --- | --- |
| **0** | `aiControl` riscritta a stati, uguale a oggi; `b.st` e i cambi di stato registrati (solo `#collaudo`); il registratore scrive lo stato di ogni barca a ogni contatto; il lettore delle regate li conta | **nessuno** (al bit) | mezza giornata |
| **1** | CEDO come stato con isteresi (§3, punto 7), in tutte le fasi | sì | una giornata |
| **2** | ATTESA come stato (dalla `v114e`, sopra la tappa 1) | sì, solo prima di −45 s | una giornata |
| 3 | BOA come stato (avvicinamento, zona, giro, uscita; regola 18 nella guida, 92, 105 A) | sì | criteri da scrivere dopo la tappa 2, coi numeri della sonda |

Superato il tempo massimo di una tappa ci si ferma e decide Ale. Dopo la tappa 2, la pulizia degli interruttori (voce 112). **Prima di scrivere il codice della tappa 1 e della 2**, la sonda della tappa 0 su 40 semi di guardia dice in che stato erano le due barche nei contatti e negli zig-zag (lezione del 5 dic): se la causa principale non è dove la proposta la mette, mi fermo e lo dico invece di provare.

## 5. Il metro: non deve dipendere da ciò che si misura

Lo zig-zag oggi si conta dai cambi di `cedeA` (`leggi_regate.py`, banco tappa 1). La tappa 1 congela proprio `cedeA`: lo zig-zag sparirebbe dal metro anche se la barca continuasse a girare di qua e di là. **Metro nuovo, scritto ora, solo dalla traiettoria** (file della regata, non dalla guida): **«zig-zag di rotta» = tre accostate di almeno 10° di verso alterno in 10 s, con un'altra barca entro 30 m** (D_CEDE), fuori dalle virate e strambate (cambio di mure) e dai giri di penalità. Prima di usarlo (criterio T1): sul gioco di oggi deve trovare almeno l'80% degli zig-zag del metro vecchio sugli stessi semi, e almeno 100 casi in F2 (se no si rifà prima di misurare). Il metro vecchio si riporta accanto, non decide.

## 6. Criteri (soglie scritte ora, attese nostre)

Semi: banco tappa 1 e 2 **guardia** 2001-3000 e 12401-13600, **conferma** 4001-5000 e 14801-16000 (quelli della 104, così i numeri di allora sono confrontabili); F6L guardia 23001-24200, conferma 24201-25400 (114 A); regate intere del giro «Misura» 5001-5150 guardia, 5601-5750 conferma. Tutto contro il riferimento della 1.4.8 salvato (voce 109), mai contro numeri vecchi.

**Tappa 0**

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | `impronta1b.js`, `polare.js`, `raffiche_e_virate.js` | identici |
| N1 | 450 regate del giro «Misura», banco F1-F7 e F6L (semi di guardia) | identici al bit alla 1.4.8 |
| S1 | La sonda misura: stato registrato in ogni contatto fra rivali e il controllo `stato != null` vero in tutti; almeno 200 contatti guardati | 100%, ≥ 200 |
| S2 | Mutante: uno stato sbagliato apposta (per esempio PARTENZA scritto come ATTESA) deve far cambiare il conteggio della sonda | visto |

**Tappa 1** (CEDO)

| # | Cosa | Soglia |
| --- | --- | --- |
| Z1 | zig-zag di rotta in F2 | almeno −60% (la 104 chiedeva −75% sul metro vecchio e non ci si è avvicinata: −60% su un metro nuovo è la nostra attesa, scritta ora) |
| Z2 | zig-zag di rotta in F3, G3 e nelle regate intere | almeno −40% |
| Z4 | secondi persi da chi cede in F2 | non più di oggi +10% (la 104 lo peggiorava del 27-48%) |
| Z5 | chi cede in F1 e F2 (scene pulite) | uguale a oggi |
| C1 | contatti fra rivali: banco F1-F5 e regate intere | non più di oggi +5% |
| C2 | colpe del giocatore nelle regate intere | non più di oggi +5% (con la 104 A erano +9%) |
| C3 | coppie appaiate dopo il via (regate intere) | non più di oggi +20% (la 104 A le portava da 29 a 112) |
| T2 | arrivo mediano nelle regate intere | entro ±1% |
| R1 | torneo: distacco medio pilota-rivali esperti | entro ±10% |
| V1 | `avversari_deriva` caso 83 e `avversari1b` scenario 5 (Firefox), oggi noti | tornano verdi, o almeno non peggiorano (si riporta) |

**Tappa 2** (ATTESA): i criteri P1-P8 di `PROPOSTA-VOCE-114A.md` §5, invariati, misurati sopra la tappa 1; in più Z1 sul banco F6L. Se P1 esperti e P4 non passassero ancora, **mi fermo dopo questa prova** (sarebbe la quinta) e porto i numeri della sonda, senza altre varianti.

Tutte le tappe: i collaudi delle regate e delle partenze verdi o noti; `collaudo_partenze.py` (P5, P6) dalla tappa 1. Le soglie non si cambiano dopo aver visto i numeri senza dirlo.

## 7. Rischi

- **La tappa 0 non resta al bit:** l'ordine delle 12 correzioni conta e qualche campo è letto da altre funzioni (`ndCede` da `passaggioScafi`, `cedeA` dal registratore e dal Coach). Se dopo mezza giornata N1 non è identico, mi fermo; nessun cambio in acqua «per comodità».
- **Rivali più rigidi:** con lo scarto fissato all'ingresso una barca può non reagire a una terza che arriva. D_EMERG e C1 lo guardano.
- **Il Coach e il registratore leggono `cedeA`:** dalla tappa 1 cambia quando si accende e si spegne; `coach_regata` e i lettori vanno rifatti girare (giro mirato).
- **Tutti i confronti al bit delle regate cambiano** dalla tappa 1: riferimenti nuovi per i collaudi delle regate e misure salvate nuove (voce 109).
- **La 114 A ha già fallito quattro volte:** la tappa 2 è la quinta. La differenza vera stavolta è la sonda per stato e la tappa 1 sotto; se non basta, il limite è scritto sopra.

## 8. Cosa serve da Ale

Il via alla **tappa 0** (riscrittura a stati senza effetti, più la sonda). Le tappe 1 e 2 hanno criteri scritti qui e partono dopo che Ale ha visto la sonda; se Ale preferisce dare il via a 0, 1 e 2 insieme (regola dei «via» grossi), la fermata dopo la sonda resta solo se la causa non è dove la proposta la mette.
