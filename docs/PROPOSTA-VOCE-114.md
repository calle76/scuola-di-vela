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

## Esito della tappa 0 (7 dicembre 2026, Opus; via di Ale «Via alle tappe»): entrata come 1.4.9

**Cosa è stato fatto, più piccolo di quanto scritto al §4:** la guida non è stata spostata in funzioni diverse; ogni rivale ha un'etichetta (`st114`) letta dai rami che `aiControl` già percorre, più il registro degli stati nei contatti e il metro dello zig-zag di rotta, tutto solo con `#collaudo`. Spostare il codice si fa nelle tappe 1 e 2, dove cambia davvero (scelta di Claude: lo stesso risultato per la sonda, a rischio zero). Il registratore delle regate non scrive ancora lo stato (rimandato: alla sonda basta `#collaudo`).

| # | Esito |
| --- | --- |
| N0 | `polare`, `raffiche_e_virate`, `impronta1b` identici: **sì** |
| N1 | identici tolti i campi nuovi, 0 righe diverse su 5367: banco tappa 1 (1000 scene, giro 47730121871), tappa 2 (1200, 47730125435), F6L (1200 regate, 47730128843), regate intere (450, 47730482926): **sì**. Non misurate F6 e F7 (dichiarato: F6L copre il prima del via, F7 ha prue fisse) |
| S1 | stato in 2016 contatti su 2016: **sì** |
| S2 | mutante «attesa scritta come avvicinamento»: la sonda cambia (7 su 9 contatti): **sì** |
| T1 | metro nuovo contro il vecchio in F2: 159 barche (soglia 100, sì), ritrova 94 dei 130 vecchi (72%, soglia 80%): **no**. Su 5 casi persi guardati a mano: 2 sono uno scarto solo seguito da «cede» che si accende e si spegne con la prua ferma entro 3-5° (il vecchio li conta, ma la barca non va di qua e di là), 3 al limite (11 s invece di 10, accostate di circa 10°, oscillazioni sotto 10°). Il metro non si ritocca per passare: si riportano tutti e due, decide Ale quale vale |

**Sonda:** prima del via (F6L) 934 contatti su 1531 con tutte e due le barche in attesa, 558 in avvicinamento; in 1003 una cedeva all'altra, in 202 a una terza, in 326 nessuna. Nelle regate intere (217 contatti fra rivali): 109 in avvicinamento, 33 rientrando, 31 in rotta, 23 alla boa; in 156 una cedeva all'altra. La causa sta dove la proposta la mette (lo stato «cedo» c'entra in due contatti su tre): si prosegue. In più: nelle regate intere l'attesa lunga quasi non c'è (1 contatto), il grosso è l'avvicinamento, che la tappa 2 non tocca.

## Tappa 1: una prova scartata prima di misurare (7 dicembre 2026)

La prima stesura (rotta di scarto fissata all'ingresso; uscita quando le barche si allontanano con gli scafi oltre 2 lunghezze) è stata provata sul PC su 40 scene del banco (semi 2001-2040): in F2 zig-zag 6 → 0, ma contatti 0 → 4 e tempo perso da chi cede 5,4 → 15,6 s. Due barche quasi parallele non si allontanano quasi mai, quindi si cedeva per tutti i 25 s, e la rotta fissa non seguiva l'altra barca. **Cambiata prima di ogni misura su GitHub (dichiarato):** lo scarto si sceglie a ogni passo come oggi; restano fissi solo l'altra barca e il «cedo»; si esce quando la rotta che il rivale vorrebbe tenere passa ad almeno `D_ESCI` lunghezze dall'altra barca (dopo `T_MIN_CEDO`). Varianti nello stesso giro: `t1` (`D_ESCI` 2 lunghezze, come l'entrata) e `t1b` (3). Sulle stesse 40 scene: `t1` zig-zag di rotta 8 → 4 barche, contatti 0 → 0, perso 5,4 → 5,9 s.

## Esito delle tappe 1 e 2 (7 dicembre 2026, Opus): non entrate, mi fermo come scritto al §6

Giri «Misura» contro il riferimento 1.4.9 (`tests/misure-salvate/v1.4.9/`), semi di guardia: `t1` banco tappa 1 47734215506, tappa 2 47734225170, regate 47734234769, F6L 47734244557; `t1b` banco 47734254111 e 47734263167; `t2` F6L 47734272557, regate 47734281338. Collaudi con patch: avversari 47734325674 (`t1`) e 47734347244 (`t2`), partenze 47734336929 (`t1`) e 47734357763 (`t2`). Lettore `sperimentale/voce-114/leggi_114.py`.

**Tappa 1 (`t1`, `D_ESCI` 2 lunghezze; `t1b` 3 lunghezze tra parentesi)**

| # | Soglia | 1.4.9 | t1 (t1b) | Esito |
| --- | --- | --- | --- | --- |
| Z1 zig-zag di rotta F2 | −60% | 159 barche | 162 (161) | **no** (il metro vecchio: 130 → 1, per costruzione) |
| Z2 zig-zag di rotta F3, G3 | −40% | 0 e 0 | 0 e 0 | non misurato: nessun caso nemmeno oggi |
| Z2 regate intere | −40% | 3694 | 2356 (−36%) | **no** |
| Z4 perso da chi cede F2 | +10% | 4,42 s | 6,71 (7,92) | **no** (+52%) |
| Z5 chi cede nelle scene pulite | uguale | — | 5 diverse su 105 in F2 (5) | **no** |
| C1 contatti fra rivali | +5% | F1 26, F2 11, F3 16, F4 7, F5 58, regate 481 | 27, 12, 14, 7, 30, 289 | F2 +1 contatto (+9%), il resto sì; regate −40%, boa F5 −48% |
| C2 colpe del pilota | +5% | 125 | 84 | sì (−33%) |
| C3 coppie dopo il via | +20% | 25 | 239 | **no** (×10; il metro conta chi «cede a X» da 10 s, e lo stato «cedo» dura di più per costruzione: in parte è il metro) |
| T2 arrivo mediano | ±1% | 595,0 s | 595,2 | sì |
| R1 distacco esperti | ±10% | −31,2 s | −33,7 (+8%) | sì |
| V1 caso 83, scenario 5 Firefox | verdi | noti | caso 83 noto in un browser; scenario 5 8 su 10 | **no** |
| partenze (`collaudo_partenze`) | verde | noto in Firefox | Chromium: 2 rivali non partiti entro 60 s | **no** |
| `giri_avversari` | verde | verde | G1: un giro di 355° su 296 (Firefox) | **no**, al limite |

**Cosa si impara (il dato più importante):** bloccare la decisione toglie i cambi di idea ma **non lo zig-zag della barca** (F2: 159 → 162). Lo zig-zag che si vede in acqua non nasce dal «cedo sì / cedo no» (l'ipotesi della 104, vista solo col metro che conta proprio quei cambi), ma da altro: la candidata più probabile, non verificata, è lo scarto scelto di nuovo a ogni passo fra 15°, 28°, 45° e 60° e fra i due versi. Effetti forti e utili: contatti nelle regate intere −40%, alla boa (F5) −48%, col giocatore (G3) 19 → 5, colpe del pilota −33%. Effetti cattivi: si cede più a lungo (perso +52%) e si parte peggio (F6L partite entro 15 s 81,0% → 73,3%, anticipate 13,1% → 18,1%).

**Tappa 2 (`t2` = attesa della `v114e` sopra la `t1`), criteri della 114 A §5**

| # | Soglia | 1.4.9 | t2 | Esito |
| --- | --- | --- | --- | --- |
| P1 contatti prima del via, principianti | −40% | 928 | 354 (−62%) | sì |
| P1 esperti | −40% | 603 | 388 (−36%) | **no** (con la sola v114e era −18%) |
| P1b esperti meno dei principianti | sì | sì | no (388 > 354) | **no** |
| P2 zig-zag prima del via | −60% | 5494 (di rotta 7196) | 1091 (1909) | sì (−80%, di rotta −73%) |
| P4 partite entro 15 s | non oltre −2 punti | 81,0% | 74,0% | **no** (−7,0) |
| P5 partenze anticipate | non oltre +3 punti | 13,1% | 24,0% | **no** (+10,9) |
| P6 `collaudo_partenze` | verde | — | ritardo mediano principianti 6,7-7,1 s, un rivale non partito | **no** |
| P7 poppa sopra 4 nodi | −80% | 42382 s-barca | 3918 | sì (−91%) |
| R1 distacco esperti | ±10% | −31,2 s | −36,1 (+16%) | **no** |
| Z2 regate intere | −40% | 3694 | 1691 (−54%) | sì |
| V1 caso 83 | verde | noto | verde in tutti e due i browser | sì; scenario 5 Firefox resta 8 su 10 |

Regate intere con `t2`: contatti 481 → 200 (−58%), colpe del pilota 125 → 60, coppie 25 → 213, arrivo mediano 594,7 s.

**Mi fermo qui** (§6: quinta prova della 114 A, P1 esperti e P4 non passano). Il gioco resta alla 1.4.9; le patch restano in `sperimentale/voce-114/`.

**Idee per riprovare (decide Ale), dalla più piccola:** (1) una sonda sugli istanti dello zig-zag di rotta (stato, scarto scelto, verso) per trovare la causa vera, prima di ogni altra guida; (2) lo stato «cedo» solo dopo lo sparo e lontano dalla partenza: la tappa 1 da sola peggiora già le partenze (−7,7 punti), mentre i suoi effetti buoni sono nelle regate e alla boa; (3) un metro delle coppie fatto solo dalla traiettoria, come per lo zig-zag, prima di giudicare C3.

## Idea 1: la sonda dello zig-zag (7 dicembre 2026, via di Ale «Ok con la 1»; il gioco non cambia)

Patch `sperimentale/voce-114/sonda.patch` (solo `#collaudo`): in ogni zig-zag di rotta si riassumono i 10 s prima (rotta voluta dalla guida prima del «cede», rotta finale, «cede» acceso o spento, scarto scelto, correzioni dopo). Classi e soglia scritte prima di misurare: 1 correzioni dopo (almeno il 20% del tempo), 2 guida di base (rotta prima del «cede» che varia di almeno 10°), 3 cede acceso e spento (almeno 2 volte), 4 scarto rifatto (cede attivo almeno l'80% del tempo e scarto cambiato almeno 2 volte), 5 altro; causa trovata se una classe fa almeno il 50% in F2. Controprova: con la `t1` la classe 3 deve crollare.

Giri «Misura» contro il riferimento 1.4.9: banco 47751821389, controprova `sonda-t1.patch` 47751830399, regate 47751839415. **La sonda non cambia la regata:** identici al bit (banco e regate alla 1.4.9, controprova alla `t1`). Lettore: `leggi_114.py zz`.

| Dove | zig-zag | 1 correzioni | 2 guida di base | 3 cede acceso e spento | 4 scarto rifatto | 5 altro |
| --- | --- | --- | --- | --- | --- | --- |
| F2, chi ha la precedenza | 175 | 0 | 0 | **167 (95%)** | 2 | 6 |
| F2, chi deve cedere | 123 | 8 | 0 | **99 (80%)** | 16 | 0 |
| F2 con la `t1`, chi ha la precedenza | 133 | 0 | 0 | **115 (86%)** | 15 | 3 |
| F2 con la `t1`, chi deve cedere | 71 | 8 | 0 | 1 | **58 (82%)** | 4 |
| regate, dopo il via | 2653 | 143 | 602 (23%) | **1687 (64%)** | 123 | 98 |
| regate, prima del via | 1041 | 156 | **547 (53%)** | 271 (26%) | 31 | 36 |

**Causa trovata (classe 3, 89% in F2), e sono due:**
1. **Chi ha la precedenza** (59% degli zig-zag in F2): scansa all'ultimo quando l'altra è a meno di `ULTIMO` (1,5 lunghezze) e smette appena la distanza risale, senza memoria (`cedeAvv1b`, «ha la precedenza: tiene la rotta fino a ULTIMO lunghezze»). La tappa 1 non lo toccava, ed è per questo che lo zig-zag non è sceso. È il campo della voce 105 A.
2. **Chi deve cedere** (41%): oggi cambia idea su chi cede; con la decisione bloccata (`t1`) la causa diventa lo scarto scelto di nuovo a ogni passo (58 su 71). Bloccando la decisione i suoi zig-zag scendono da 123 a 71 (−42%).

Prima del via la metà degli zig-zag nasce dalla guida generale che porta verso il punto d'attesa (classe 2), cioè quella che la tappa 2 sostituisce. Non ho distinto chi ha la precedenza nelle regate intere (il file non lo scrive): se servisse, la sonda può segnarlo.

**Proposta di Claude per il passo dopo (decide Ale):** prima chi ha la precedenza, la causa più grossa e la più semplice: uno scarto all'ultimo che, una volta cominciato, dura finché l'altra non è passata (si allontana con gli scafi oltre 2 lunghezze) o per al più `T_MIN_CEDO`; misurato da solo, senza la `t1`, con gli stessi criteri della tappa 1 (Z1, Z4, C1-C3, partenze). Poi, se serve, chi deve cedere: la `t1` più lo scarto tenuto fino a un evento.

## Memoria per chi ha la precedenza (7 dicembre 2026, via di Ale «Ok»): non entrata

Patch `h1.patch` e `h2.patch` (con la sonda): chi ha la precedenza e ha cominciato a scansare all'ultimo continua lo scarto, scelto a ogni passo come prima, finché non esce. Esce dopo `T_MIN_CEDO` (1,5 s principianti, 3 s esperti) e, in H1, quando la rotta che vorrebbe tenere passa ad almeno 2 lunghezze dall'altra; in H2, quando le due si allontanano con gli scafi oltre 2 lunghezze. Criteri della tappa 1, più **Z4b** scritto prima di misurare: tempo perso da chi ha la precedenza non oltre +10%. Giri contro il riferimento 1.4.9: H1 banco 47754371907, tappa 2 47754381937, regate 47754392734; H2 47754403688, 47754413861, 47754424221; collaudi H1 avversari 47754434452, partenze 47754445109; H2 47754455615, 47754465514.

| # | Soglia | 1.4.9 | H1 | Esito H1 |
| --- | --- | --- | --- | --- |
| Z1 zig-zag di rotta F2 | −60% | 159 barche | 34 (−79%); chi ha la precedenza 175 → 13 episodi | **sì** |
| Z2 regate intere | −40% | 3694 | 3210 (−13%; dopo il via −19%, prima del via fermo) | **no** |
| Z4 perso da chi cede F2 | +10% | 4,42 s | 3,55 | sì (meglio) |
| Z4b perso da chi ha la precedenza F2 | +10% | 1,95 s | 2,22 (+14%) | **no** |
| Z5 chi cede nelle scene pulite | uguale | — | 5 diverse su 105 | **no** per la lettera: in tutte e 5 oggi cedeva anche chi ha la precedenza, con H1 cede solo chi deve |
| C1 contatti | +5% | F1 26, F2 11, F3 16, F4 7, F5 58, regate 481 | 26, 11, 15, 7, 59, 451 | sì |
| C2 colpe del pilota | +5% | 125 | 124 | sì |
| C3 coppie dopo il via | +20% | 25 | 33 (+32%) | **no** (numeri piccoli) |
| T2 arrivo mediano | ±1% | 595,0 s | 594,7 | sì |
| R1 distacco esperti | ±10% | −31,2 s | −30,9 | sì |
| partenze | verde | noto in Firefox | verde | sì |
| `giri_avversari` | verde | verde | verde | sì |
| V1 scenario 5 Firefox, caso 83 | verdi | 8 su 10, noto | **5 su 10** (3 contatti, una piantata alla boa), caso 83 come oggi | **no**, peggio |

H2 dà gli stessi numeri sul banco, regate un po' peggio (zig-zag −10%, coppie 36) e cambia il noto delle partenze in Firefox.

**Cosa dice:** la memoria toglie quasi tutto lo zig-zag della famiglia F2 senza costi in contatti, colpe, tempi e partenze, ma nelle regate intere lo zig-zag cala solo del 13%: lì le cause sono anche altre (sonda: 25% guida di base dopo il via, 53% prima; il «cede acceso e spento» resta il 58% dopo il via, e non sappiamo ancora quanto è di chi deve cedere). E vicino alla boa (scenario 5) peggiora. **Non entra; il gioco resta alla 1.4.9.**

**Idee per riprovare (decide Ale):** (a) H1 solo lontano dalla boa e dalla linea (come la regola della voce 98, 40 m), per lo scenario 5; (b) H1 insieme alla `t1` (decisione bloccata per chi deve cedere), misurate insieme, perché nelle regate intere il «cede acceso e spento» di chi deve cedere sembra pesare; (c) prima, la sonda nelle regate intere che segni chi ha la precedenza, per sapere quale delle due pesa di più.

## Tappe 0, 1 e 2 del 7 dicembre (via di Ale «via tappa 0, 1 e 2 insieme»): non entrate

Patch `s2.patch` (sonda che segna se la barca, col «cede» acceso, crede di avere la precedenza), `h3.patch` (memoria per chi ha la precedenza solo oltre 40 m da boa e linea, come la regola della voce 98), `h3t1.patch` (H3 più la decisione bloccata della `t1`). Criteri scritti prima di misurare: S3 (il segno concorda con chi ha la precedenza a inizio scena in almeno l'80% degli zig-zag F2) e N1 per la sonda; per H3 e H3+T1 gli stessi della prova di prima. Giri: s2 banco 47760500536, regate 47760513201; H3 47760524516, 47760536561, 47760547606, collaudi 47760591658, 47760603057; H3+T1 47760559205, 47760569338, 47760581016, collaudi 47760614814, 47760625430.

**Tappa 0, la sonda.** N1: identici al bit (banco e regate). S3: 211 su 298, **71%, non passa**. I 5 discordanti guardati a mano sulle prime 40 scene sono tutti la barca che a inizio scena aveva la precedenza e che, nell'istante dello zig-zag, crede di dover cedere: la sonda segna bene quello che pensa la barca, ed è la barca che cambia idea. Il risultato che conta, nelle regate intere dopo il via:

| Chi fa lo zig-zag (crede di…) | zig-zag | di cui «cede acceso e spento» |
| --- | --- | --- |
| dover cedere | 2040 (77%) | 1382 (68%) |
| avere la precedenza | 534 (20%) | 305 (57%) |
| «cede» mai acceso | 79 (3%) | — |

Nelle regate intere il grosso è **chi deve cedere**, al contrario della famiglia F2 (dove era il 59% chi ha la precedenza). Questo spiega perché la memoria per chi ha la precedenza abbassa poco lo zig-zag delle regate.

| # | Soglia | 1.4.9 | H3 | H3+T1 |
| --- | --- | --- | --- | --- |
| Z1 zig-zag F2 | −60% | 159 | 34 (−79%) sì | 29 (−82%) sì |
| Z2 regate intere | −40% | 3694 | 3428 (−7%) **no** | 2320 (−37%) **no** |
| Z4 perso da chi cede F2 | +10% | 4,42 s | 3,55 sì | 6,21 (+40%) **no** |
| Z4b perso da chi ha la precedenza | +10% | 1,95 s | 2,22 (+14%) **no** | 3,22 (+65%) **no** |
| Z5 scene pulite | uguale | — | 5 su 105, tutte verso la regola | 5 su 105, idem |
| C1 contatti (F1-F5, regate) | +5% | 26, 11, 16, 7, 58, 481 | 26, 11, 15, 7, 57, 479 sì | 26, 12, 14, 7, 31, 294 sì (meglio) |
| C2 colpe del pilota | +5% | 125 | 131 (+4,8%) sì | 86 sì |
| C3 coppie dopo il via | +20% | 25 | 26 sì | 226 **no** |
| T2 arrivo mediano | ±1% | 595,0 s | 594,1 sì | 594,8 sì |
| R1 distacco esperti | ±10% | −31,2 s | −29,6 sì | −33,9 sì |
| collaudi avversari | verdi o noti | — | **sì** (scenario 5 in Firefox torna al noto) | **no** (scenario 5, `giri_avversari` in Firefox) |
| partenze | verdi o noti | — | sì | **no** (Chromium e Firefox) |

**Cosa dice:** H3 risolve lo scenario 5 e non costa niente su contatti, colpe, tempi, partenze e collaudi; ma da sola tocca il 20% dello zig-zag delle regate (−7%), e chi ha la precedenza perde il 14% di tempo in più. H3+T1 arriva vicino alla soglia sulle regate (−37%) e quasi dimezza contatti e colpe, ma rompe le partenze, fa esplodere le coppie e fa perdere più tempo a tutti, come la `t1` da sola. **Nessuna entra; il gioco resta alla 1.4.9.**

**Proposta di Claude per il passo dopo (decide Ale):** la causa grossa nelle regate è chi deve cedere che accende e spegne il «cede» (1382 zig-zag su 2653 dopo il via). La `t1` lo blocca ma rompe partenze e coppie. Provare la decisione bloccata **solo dopo il via e solo oltre 40 m da boa e linea** (come H3), insieme a H3, con gli stessi criteri; prima del via resta la guida di oggi (lì il grosso è la guida di base, tappa 2).

## H4 (7 dicembre, via di Ale «procedi come credi»): non entrata

Patch `h4.patch`: H3 più la decisione bloccata della `t1`, accesa solo dopo il via e oltre 40 m da boa e linea. Stessi criteri. Giri: banco 47765455781, tappa 2 47765466997, regate 47765478486, collaudi avversari 47765489743, partenze 47765501536.

| # | Soglia | 1.4.9 | H4 | Esito |
| --- | --- | --- | --- | --- |
| Z1 zig-zag F2 | −60% | 159 | 29 (−82%) | sì |
| Z2 regate intere | −40% | 3694 | 3101 (−16%) | **no** |
| Z4 perso da chi cede F2 | +10% | 4,42 s | 6,21 (+40%) | **no** |
| Z4b perso da chi ha la precedenza F2 | +10% | 1,95 s | 3,22 (+65%) | **no** |
| C1 contatti (F1-F5, regate) | +5% | 26, 11, 16, 7, 58, 481 | 27 (+4%), 12 (+9%), 14, 7, 54, 453 | **no** per F2 (un contatto in più su 11) |
| C2 colpe del pilota | +5% | 125 | 125 | sì |
| C3 coppie dopo il via | +20% | 25 | 106 | **no** |
| T2 arrivo mediano | ±1% | 595,0 s | 592,5 | sì |
| R1 distacco esperti | ±10% | −31,2 s | −32,0 | sì |
| collaudi avversari e partenze | verdi o noti | — | verdi o noti | sì |

Limitata a dopo il via e lontano dalle boe, la decisione bloccata non rompe più partenze e collaudi, ma nelle regate toglie poco (il «cede acceso e spento» di chi deve cedere scende da 1382 a 943) e porta i suoi costi: le coppie quadruplicano e in F2 chi cede e chi ha la precedenza perdono molto più tempo. **Non entra; il gioco resta alla 1.4.9.**

**Bilancio del giorno (Claude):** cinque varianti (t1, H1/H2, H3, H3+T1, H4), nessuna passa. Due cose risultano solide: H3 da sola non costa niente e sistema lo scenario 5, ma vale poco nelle regate; bloccare la decisione di chi cede riduce i contatti ma allunga i cedimenti e moltiplica le coppie, in ogni forma provata. Prima di un'altra variante della stessa famiglia conviene capire con una sonda perché le coppie crescono (chi blocca la decisione resta accanto all'altra più a lungo?) e ripensare il criterio Z2: −40% nelle regate intere chiede di toccare anche la guida di base (585 zig-zag dopo il via, mai toccata) e l'avvicinamento prima del via (tappa 2).

## 7 dicembre, seconda parte (via di Ale «prosegui pure, hai tutta la mattina per testare e cercare fonti»)

**1. Le coppie: il conto vecchio dipendeva da ciò che misura.** «Coppie dopo il via» conta un rivale che *sa di cedere* all'altra (`cedeA`) per 10 s accanto a lei: la decisione bloccata tiene acceso proprio `cedeA`, quindi le coppie crescevano per costruzione. Conto nuovo **coppieT** (`misura_114.py`, solo traiettorie: due rivali in regata dopo il via, a meno di 12,6 m e prue entro 20° per almeno 10 s), soglia C3T +20% scritta prima di misurare. Giri senza riferimento (ognuno misura anche la 1.4.9): H3 47769903271, H3+T1 47769914293, H4 47769924857.

| | coppie (vecchio) | coppieT | secondi affiancate oltre i 10 |
| --- | --- | --- | --- |
| 1.4.9 | 25 | 565 | 16854 |
| H3 | 26 | 621 (+10%) | 14696 |
| H3+T1 | 226 | 537 (−5%) | 12280 |
| H4 | 106 | 579 (+2%) | 13760 |
| H5 | 75 | 506 (−10%) | 12106 |

C3 resta bocciato com'era scritto; C3T passa per tutte. Le barche affiancate a lungo non aumentano: diminuisce anzi il tempo passato affiancate.

**2. Fonti (F181, nuova; F15 già in elenco).** Regolamento di regata (F15): chi ha la precedenza non deve manovrare finché non è chiaro che l'altra non si tiene discosta (regola 14), e se cambia rotta deve lasciarle spazio (16.1); tenersi discosta vuol dire che chi ha la precedenza può tenere la sua rotta senza manovrare. Regolamento per prevenire gli abbordi in mare (F181, buona pratica marinaresca, non regola di regata): chi deve manovrare lo fa presto e in modo deciso; **va evitata una serie di piccoli cambi di rotta** (regola 8(b)); l'effetto si controlla **finché l'altra non è definitivamente passata e lontana** (8(d)); chi ha la precedenza tiene rotta e velocità (17). Le fonti danno ragione alla direzione presa (memoria, scarto tenuto): uno zig-zag è proprio la «serie di piccoli cambi» da evitare. Non dicono quanto tempo costa cedere bene: la soglia Z4 (+10%) è nostra, e una manovra «decisa» costa probabilmente di più di quella di oggi.

**3. H5** (`h5.patch`): H4 più lo scarto di chi cede che, con la decisione bloccata, non si rimpicciolisce né cambia verso (regola 8(b)) finché ne basta uno così. Giri: banco 47770315589, tappa 2 47770329063, regate 47770342065, collaudi 47770354914 (avversari), 47770367765 (partenze).

| # | Soglia | 1.4.9 | H5 | Esito |
| --- | --- | --- | --- | --- |
| Z1 zig-zag F2 | −60% | 159 | 20 (−87%) | sì |
| Z2 regate intere | −40% | 3694 | 2986 (−19%) | **no** |
| Z4 perso da chi cede F2 | +10% | 4,42 s | 6,36 (+44%) | **no** |
| Z4b perso da chi ha la precedenza F2 | +10% | 1,95 s | 2,98 (+53%) | **no** |
| C1 contatti F1, F2, F3, F4, F5, regate | +5% | 26, 11, 16, 7, 58, 481 | 28, 12, 14, 7, 50, 447 | **no** per F1 e F2 (due e uno in più) |
| C2 colpe del pilota | +5% | 125 | 122 | sì |
| C3T coppie dalle traiettorie | +20% | 565 | 506 | sì |
| T2, R1 | ±1%, ±10% | 595,0 s, −31,2 s | 594,6, −31,8 | sì |
| partenze | verdi o noti | — | noti | sì |
| `avversari1b` scenario 5 | verdi o noti | Chromium 10/10, Firefox 8/10 | **8/10 e 7/10** | **no** |

Non entra.

**4. Dove nascono gli zig-zag che restano** (`h5s.patch`, solo sonda, identica al bit a H5; giro 47774650460; lettore `leggi_114.py dove`). Dei 1521 zig-zag dopo il via di chi deve cedere:

| | quanti |
| --- | --- |
| vicino a boa o linea (meno di 40 m), dove la decisione bloccata è spenta | **1170 (77%)** (cede acceso e spento 659, guida di base 374) |
| lontano, decisione bloccata | 286 (19%) |
| lontano, decisione libera | 65 (4%) |

**Cosa dice:** in acqua libera il lavoro è fatto (lo zig-zag F2 è sceso dell'87%); quello che resta nelle regate nasce **vicino alle boe e alla linea**, dove le regole sono altre (spazio alla boa, regola 18) e dove ogni memoria provata finora rompe lo scenario 5. Per arrivare al −40% bisogna lavorare lì, con un modello diverso, non allargare quello dell'acqua libera.

**Proposta di Claude per il passo dopo (decide Ale):**
- (a) dividere «vicino» in boa e linea (la sonda può dirlo) e guardare a mano una decina di zig-zag alla boa con la moviola, prima di scrivere una regola;
- (b) rivedere con Ale le soglie Z2 (−40% sulle regate intere: forse da dividere fra acqua libera e zona della boa) e Z4 (+10%: le fonti chiedono una manovra decisa, che costa tempo). Una soglia cambiata va confermata su semi mai guardati;
- (c) H3 da sola (la memoria per chi ha la precedenza lontano da boa e linea) è l'unica variante senza costi eccetto Z4b (+14%) e Z2: se Ale accetta Z4b, potrebbe entrare da sola come primo passo.

## 7 dicembre, terza parte (via di Ale «Ok procedi», poi «Prosegui proviamo»): dove stanno gli zig-zag, e la partenza

**Sonda s3** (`s3.patch`, solo `#collaudo`; regate identiche al bit alla 1.4.9; giri 47779311911 e 47780524009; lettore `leggi_114.py zona`). Zig-zag dopo il via nelle regate intere, per zona (40 m come la regola della voce 98):

| Zona | Zig-zag |
| --- | --- |
| entro 40 m dall'asse della linea | 984 (37%) |
| acqua libera | 911 (34%) |
| boa verso cui va | 403 (15%) |
| partita in anticipo negli ultimi 15 s | 245 (9%) |
| boa appena girata | 110 (4%) |

Per tempo: **1085 zig-zag su 2653 avvengono nei primi 30 s dopo il via** (193 di barche partite in anticipo). Con i 1041 prima del via, la partenza fa il 57% di tutti gli zig-zag delle regate intere.

**Sei casi ricostruiti** (`traccia_114.py`, che rigioca la regata con la sonda e registra ogni 0,5 s; casi scelti a caso col seme 114). *Correzione:* in un primo rapporto ad Ale avevo letto i quattro casi di partenza come barche partite in anticipo; avevo sbagliato il verso della linea (nel gioco il lato giusto ha y positivo). Sono barche **regolari**, 1,5-10 m dietro la linea e dentro gli estremi, quasi ferme allo sparo. La causa, letta nel codice: chi allo sparo non aveva ancora deciso di partire (aspettava che un'altra liberasse la rotta, `rinvioVia`) esce dal blocco della partenza, che vale solo prima del via o per chi è già partito (`(R.t < 0 || b.goStart)`), e passa alla guida generale; questa punta a un punto 25 m oltre la linea e spesso sceglie l'altra bolina, cioè di virare da ferma. Il blocco per poca velocità la fa prima poggiare, poi vira, poi incontra le altre e cede: lo zig-zag. I due casi alla boa sono invece un vero «cede acceso e spento»: la barca vuole virare per la boa, una rivale con la precedenza è a 15 m, e la guida passa a ogni istante da «cedo» a «non cedo».

**P1** (`p1.patch`): allo sparo chi è dietro la linea, regolare e dentro gli estremi, e non aveva ancora deciso di partire, parte subito con la rotta di partenza. Criteri scritti prima di misurare: **ZP** zig-zag nei primi 30 s dopo il via −40%; Z2 come sempre (−40% sulle regate intere, riportato com'è); C1 contatti +5%; C2 colpe del pilota +5%; C3T coppie dalle traiettorie +20%; T2 arrivo mediano ±1%; R1 ±10%; collaudi partenze e avversari verdi o noti. Prova sul PC (semi 5001-5003, 9 regate): zig-zag nei primi 30 s da 54 a 27.

**Esito di P1, P2, P1+P2, P3** (giri: P1 regate 47792660746, banco della partenza 47792673595, banco 47792689567, partenze 47792705659, avversari 47792719790; P2 47795500733, 47795514064, 47795526806, 47795542066; P1+P2 47795556319, 47795569328, 47795581931, 47795596897). Riferimento per le coppie dalle traiettorie: la 1.4.9 del giro 47769903271.

| # | Soglia | 1.4.9 | P1 | P2 | P1+P2 |
| --- | --- | --- | --- | --- | --- |
| ZP zig-zag nei primi 30 s | −40% | 1085 | 1089 (0%) **no** | 828 (−24%) **no** | 828 (−24%) **no** |
| Z2 zig-zag regate intere | −40% | 3694 | 3661 (−1%) **no** | 3632 (−2%) **no** | 3859 (+4%) **no** |
| C1 contatti regate | +5% | 481 | 467 sì | 442 sì | 436 sì |
| C2 colpe del pilota | +5% | 125 | 118 sì | 123 sì | 116 sì |
| C3T coppie dalle traiettorie | +20% | 565 | 574 sì | 665 (+18%) sì | 714 (+26%) **no** |
| T2 arrivo mediano | ±1% | 595,0 s | 595,5 sì | 593,2 sì | 599,8 sì |
| R1 distacco esperti | ±10% | −31,2 s | −30,8 sì | −33,4 sì | −31,4 sì |
| banco della partenza (F3-F5, G1-G3) | contatti +5% | | identici | identici | identici |
| partenze | verdi o noti | | sì | **no**: 4 barche dei principianti non partono entro 60 s (Chromium), 1 in Firefox | **no**, idem |
| avversari | verdi o noti | | sì | sì | sì |

P3 (`p3.patch`: il lato si aggiorna una volta sola, quando la barca taglia la linea) provata solo sul PC, semi 5001-5003 (9 regate): zig-zag nei primi 30 s da 54 a 50, contatti da 13 a 12; non mandata su GitHub perché non può avvicinarsi al −40%.

**Cosa dice:** nessuna entra; il gioco resta alla 1.4.9. P1 corregge un difetto vero (chi allo sparo stava aspettando non «partiva» più) ma pesa pochissimo nelle 450 regate: i tre semi provati sul PC (54 → 27) non erano rappresentativi, e il PC e GitHub danno lo stesso numero su quei semi. P2 toglie un quarto degli zig-zag dei primi 30 s ma ne fa nascere altrettanti dopo, e lascia ferme dietro la linea alcune barche dei principianti: il lato «vecchio» durante l'avvicinamento non era solo un difetto, serviva alla partenza. Lo zig-zag dei primi 30 s ha più cause (partenza ritardata, lato vecchio, virate appena tagliata la linea in mezzo alle altre, cedimenti con le barche vicine), nessuna da sola grande.

**Proposta di Claude per il passo dopo (decide Ale):** fermare qui la ricerca di varianti per lo zig-zag e decidere sui criteri. Il −40% sulle regate intere si è rivelato fuori portata per ogni correzione locale provata (otto varianti in un giorno, la migliore −37% con costi alti). Due strade: (a) riscrivere la soglia per zona (acqua libera, boa, partenza) con soglie scritte prima e confermate su semi nuovi, e far entrare le correzioni che la passano in acqua libera (H3, eventualmente P1 che non costa niente); (b) mettere la 114 in pausa e passare alla voce dopo di `DA-FARE.md`.

## Soglie per zona (7 dicembre 2026, scelta di Ale «Soglie divise per zona»)

**Perché e con quale onestà.** Z2 (−40% degli zig-zag sulle regate intere) era una soglia unica su tre problemi diversi: la sonda ha mostrato che la partenza fa il 57% degli zig-zag, le boe circa il 20%, l'acqua libera il resto, e le correzioni provate lavorano solo in acqua libera. Le soglie nuove sono scritte **dopo** aver visto i risultati sui semi di guardia (5001-5150, banco 2001-3000 e 12401-13600): per questo valgono solo sui semi di **conferma**, scritti in questa proposta dall'inizio e mai usati: regate intere 5601-5750, banco 4001-5000 e 14801-16000. Scelte da Claude; quello che non passa sui semi di conferma non entra, e si riporta.

**Zone** (`leggi_114.py zone`, dalla sonda s3; 40 m come la regola della voce 98):
- **partenza**: prima del via e primi 30 s dopo;
- **boe e linee**: dopo i primi 30 s, a meno di 40 m dalla boa verso cui va, da quella appena girata o dall'asse della linea;
- **acqua libera**: tutto il resto dopo i primi 30 s.

**Criteri** (base: la 1.4.9 con la sonda s3, sugli stessi semi):

| # | Cosa | Soglia |
| --- | --- | --- |
| ZL | zig-zag in acqua libera, regate intere | −40% |
| ZB | zig-zag a boe e linee | non oltre +10% |
| ZS | zig-zag in partenza | non oltre +10% |
| Z1 | zig-zag di rotta F2 (banco) | −60% |
| Z4, Z4b | tempo perso F2 da chi cede, da chi ha la precedenza | non oltre +10% (invariati) |
| C1 | contatti per famiglia del banco e regate | non oltre +5% (oltre a un contatto) |
| C2 | colpe del pilota | non oltre +5% |
| C3T | coppie dalle traiettorie | non oltre +20% |
| T2, R1 | arrivo mediano, distacco esperti | ±1%, ±10% |
| V | collaudi partenze e avversari | verdi o fallimenti noti |

Z2 si riporta ancora, com'è, senza soglia. C1 «oltre a un contatto» vuol dire che un solo contatto in più non basta a bocciare una famiglia piccola (F2 ha 11 contatti: +1 è +9%): aggiunta dichiarata ora, prima di misurare sui semi di conferma.

**Candidate** (scelte prima di misurare): H3 (`h3z.patch`: la memoria per chi ha la precedenza oltre 40 m da boa e linea, con la sonda per zona), P1 (`p1.patch`: chi aspettava parte allo sparo), H3+P1 (`h3p1.patch`).

**Esito sui semi di conferma** (regate 5601-5750, banco 4001-5000 e 14801-16000; giri: base s3 47801507074, H3 47801519276, P1 47801535592, H3+P1 47801549696; banco H3 47801563683, 47801578847; P1 47801595619, 47801609336; H3+P1 47801624075; collaudi H3+P1 partenze 47801655759 e avversari 47801670434, verdi; quelli di H3 e di P1 erano già verdi). La sonda non cambia la regata (N1 identici).

| # | Soglia | 1.4.9 | H3 | P1 | H3+P1 |
| --- | --- | --- | --- | --- | --- |
| ZL acqua libera | −40% | 996 | 783 (−21%) **no** | 925 (−7%) **no** | 720 (−28%) **no** |
| ZB boe e linee | +10% | 671 | 689 (+3%) sì | 728 (+8%) sì | 736 (+10%) sì, al limite |
| ZS partenza | +10% | 2216 | 2216 (0%) sì | 2301 (+4%) sì | 2300 (+4%) sì |
| Z2 (solo riportato) | — | 3883 | 3688 (−5%) | 3954 (+2%) | 3756 (−3%) |
| Z1 zig-zag F2 | −60% | 145 | 37 (−74%) sì | 145 | 37 (−74%) sì |
| Z4 perso da chi cede F2 | +10% | 4,69 s | 3,81 sì | 4,69 sì | 3,81 sì |
| Z4b perso da chi ha la precedenza F2 | +10% | 1,85 s | 2,11 (+14%) **no** | 1,85 sì | 2,11 (+14%) **no** |
| C1 contatti (F1, F2, F3, F4, F5, regate) | +5% | 16, 16, 8, 11, 58, 529 | 16, 16, 8, 11, 55, 515 sì | uguali, 505 sì | 16, 16, —, —, —, 499 sì |
| C2 colpe del pilota | +5% | 142 | 138 sì | 135 sì | 130 sì |
| C3T coppie dalle traiettorie | +20% | 590 | 624 (+6%) sì | 564 sì | 637 (+8%) sì |
| T2, R1 | ±1%, ±10% | 595,5 s, −30,6 s | 594,1, −29,4 sì | 595,5, −30,1 sì | 595,2, −30,8 sì |
| V collaudi | verdi o noti | | sì | sì | sì |

Il banco della partenza di H3+P1 (47801640560) non era ancora finito quando ho scritto: non cambia la conclusione.

**Cosa dice:** nessuna passa. H3 conferma sui semi nuovi quello che faceva sui semi di guardia (F2 −74%, nessun danno, Z4b +14%), ma in acqua libera toglie solo il 21%: il resto dell'acqua libera è di **chi deve cedere** (sonda del 7 dic: 626 su 911 in acqua libera), e l'unico modo provato per toglierlo (la decisione bloccata, H4 e H5) costa molto tempo (+40% e oltre a chi cede). P1 non serve: nella partenza non toglie niente.

**Decisione che spetta ad Ale** (è di gusto, non tecnica): quanto tempo può perdere una barca che cede per non zig-zagare. Le fonti (F181, COLREG 8 e 16) chiedono una manovra presto e decisa, e una manovra decisa costa tempo; la soglia Z4 (+10%) è nostra. Tre strade:
- (a) far entrare **H3 da sola** accettando Z4b +14% e un acqua libera −21% invece di −40%: meno zig-zag, nessun danno misurato;
- (b) provare H4 sui semi di conferma accettando un tempo perso più alto per chi cede (si scriverebbe prima la soglia nuova, per esempio +50%, e il motivo);
- (c) fermare la 114 qui.

**Decisione di Ale (7 dic):** strada (a), H3 da sola. Entrata nella **1.4.10** (versione pulita, senza sonda, identica al bit a `h3.patch` su 40 scene del banco e 15 regate intere; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici; pagina senza `#collaudo` aperta senza errori in Chromium e Firefox).

## Proposta M: memoria per chiunque faccia una manovra (7 dicembre 2026, Ale: «Deve avere memoria chiunque faccia una manovra»)

**Il modello più semplice plausibile.** La 1.4.10 dà memoria solo a chi ha la precedenza. M la dà anche a chi deve cedere, con le stesse regole di base:
1. **Quando comincia una manovra per un'altra barca la ricorda**: con chi (`o`), in che verso, di quanto, da quando.
2. **Finché la ricorda** non ridecide chi cede né contro chi, non cambia verso e non rimpicciolisce lo scarto; può allargarlo se non basta (F181, COLREG 8(b): niente serie di piccoli cambi; F15, regola 16.1 per chi ha la precedenza).
3. **La dimentica quando l'altra è passata, visto dalle traiettorie** (COLREG 8(d): «finché l'altra non è definitivamente passata e libera»): le due si allontanano (il punto di minima distanza è già alle spalle) **e** la rotta che vorrebbe tenere passa ad almeno 2 lunghezze. Più i casi di sempre: l'altra arriva o scuffia, è oltre la distanza di guardia, è passato il tempo massimo di uno scarto, almeno `T_MIN_CEDO` s.
4. **Novità rispetto alla `t1`, per le barche affiancate con le stesse mure**, che non si allontanano mai: chi deve cedere smette di scansare e **naviga parallela** all'altra (stessa prua) quando la distanza fra gli scafi resta di almeno `D_AFF` per `T_AFF` s di fila. È il modo vero di tenersi discosta (F15, definizione: l'altra può tenere la sua rotta senza manovrare). Ipotesi su cui si basa: il +40% di tempo perso della decisione bloccata (H4, H5) veniva soprattutto da qui, perché la rotta voluta di una barca affiancata non passa mai a 2 lunghezze e lo scarto durava fino al tempo massimo. L'ipotesi si controlla per prima, con la sonda (quanto dura la manovra di chi cede in F2 con la `t1`).
5. **Dove:** solo in acqua libera (dopo il via, oltre 40 m da boa e linea), come la 1.4.10. Boe e partenza restano fuori: lì ogni memoria provata ha fatto danni (scenario 5, barche ferme dietro la linea).

**Costanti nuove (ipotesi nostre):** `D_AFF` 1 lunghezza fra gli scafi, `T_AFF` 3 s. Riusate: `T_MIN_CEDO` [1,5; 3] s, 2 lunghezze, `SCARTO_MAX`, 40 m.

**Criteri** (base: la 1.4.10; soglie scelte da Claude, scritte prima di misurare):

| # | Cosa | Soglia |
| --- | --- | --- |
| ZL | zig-zag in acqua libera, regate intere | −25% rispetto alla 1.4.10 (circa −40% rispetto alla 1.4.9) |
| ZB, ZS | boe e linee, partenza | non oltre +10% |
| Z1 | zig-zag F2 | non peggio della 1.4.10 |
| Z4 | tempo perso F2 da chi cede | non oltre +15% (la manovra decisa costa qualcosa; la `t1` costava +40%) |
| Z4b | tempo perso F2 da chi ha la precedenza | non oltre +10% |
| C1 | contatti per famiglia e regate | non oltre +5% (oltre a un contatto) |
| C2 | colpe del pilota | non oltre +5% |
| C3T | coppie dalle traiettorie | non oltre +20% |
| T2, R1 | arrivo mediano, distacco esperti | ±1%, ±10% |
| V | collaudi partenze e avversari | verdi o noti |

**Semi:** si lavora sui semi di guardia (regate 5001-5150, banco 2001-3000 e 12401-13600); la conferma va su semi mai usati: regate 5901-6050, banco 7001-8000 e 16001-17200. Quello che non passa la conferma non entra.

**Ordine:** (0) sonda: durata delle manovre di chi cede in F2 con la `t1`, per controllare l'ipotesi del punto 4; (1) M senza il punto 4; (2) M con il punto 4; tutte e due misurate insieme sui semi di guardia; (3) la migliore sui semi di conferma.

**Rischi:** barche che restano affiancate a lungo (C3T); contatti se si smette troppo presto; chi deve cedere a una barca e ne incontra una terza mentre ricorda la prima (oggi la scelta della barca più vicina nel tempo si rifà a ogni passo; con la memoria no: si esce se una terza barca diventa più vicina nel tempo di metà).

**M1 e M1b sui semi di guardia** (giri: 1.4.10 con sonda `s4.patch` 47821758695 e banco 47821801222; M1 47821774660 e 47821816834; M1b 47821788173 e 47821834193). Controllo dell'ipotesi del punto 4, sul PC (40 scene) e su GitHub (1000): le manovre ricordate finiscono quasi tutte perché l'altra è passata (F1 591, F2 347), per tempo massimo solo 62 in F2: **ipotesi smentita**, il punto 4 (navigare paralleli) non si prova. M1b (scarto scelto ogni volta da capo) è peggio di M1 in tutto e si scarta.

| # | Soglia | 1.4.10 | M1 | Esito |
| --- | --- | --- | --- | --- |
| ZL acqua libera | −25% | 675 | 294 (−56%) | sì |
| ZB boe e linee | +10% | 629 | 574 (−9%) | sì |
| ZS partenza | +10% | 2124 | 2124 | sì |
| Z1 zig-zag F2 | non peggio | 34 | 20 | sì |
| Z4 perso da chi cede F2 | +15% | 3,55 s | 6,38 (+80%) | **no** |
| Z4b perso da chi ha la precedenza F2 | +10% | 2,22 s | 3,00 (+35%) | **no** |
| C1 contatti F1, F2, regate | +5% oltre un contatto | 26, 11, 479 | 28, 12, 443 | **no** per F1 (+2) |
| C2 colpe del pilota | +5% | 131 | 118 | sì |
| C3T coppie dalle traiettorie | +20% | 621 | 538 | sì |
| T2 arrivo mediano | ±1% | 594,1 s | 595,3 (+0,2%) | sì |
| R1 distacco esperti | ±10% | −29,6 s | −31,4 | sì |

Il tempo in più non viene da pochi casi: chi cede perde in media 1,7 s in più a manovra nelle scene senza uscita per tempo massimo, 2,4 in quelle con.

**Decisione di Ale (7 dic, presa dopo aver visto questi numeri):** «Se si riducono drasticamente gli zig-zag vale la pena tenerla. Se i tempi totali della regata non peggiorano significa che va bene.» Da qui Z4 e Z4b si riportano ma non bocciano; restano a bocciare T2 (arrivo mediano ±1%) e R1. C1 resta. Conferma di M1 su semi mai usati (regate 5901-6050, banco 7001-8000 e 16001-17200) e collaudi partenze e avversari in corso: giri 47832597401 (1.4.10), 47832614510, 47832629802, 47832645568, 47832660422, 47832676309.

**M1 ai collaudi e M1b sui semi di conferma** (7 dic, pomeriggio). M1 fa fallire lo scenario 5 di `collaudo_avversari1b.py` (8 su 10 in Chromium, 7 su 10 in Firefox; giro 47832676309): scartata, la sua conferma è stata annullata. M1b passa i collaudi dei rivali e delle partenze in tutti e due i browser (47836694715, 47836712215).

Conferma di M1b (base 1.4.10 con sonda: regate 47832597401, banco 47843233447 e 47843251971; M1b: 47836730980, 47836749363, 47836766997):

| # | Soglia | 1.4.10 | M1b | Esito |
| --- | --- | --- | --- | --- |
| ZL acqua libera | −25% | 620 | 383 (−38%) | sì |
| ZB boe e linee | +10% | 662 | 643 | sì |
| ZS partenza | +10% | 2281 | 2277 | sì |
| Z1 zig-zag F2 | non peggio | 35 | 20 | sì |
| Z4, Z4b (si riportano) | — | 3,85 / 2,20 s | 6,13 / 3,04 s | riportati |
| C1 contatti regate | +5% più uno | 528 | 501 | sì |
| C1 contatti F1, F2 | idem | 29, 8 | 29, 8 | sì |
| C1 contatti tappa 2 F3, F4, G1, G2, G3 | idem | 19, 7, 0, 142, 20 | 18, 7, 0, 142, 8 | sì |
| C1 contatti F5 (boa, 2-3 barche) | idem (al più 46) | 43 | **49** (13 in più, 7 in meno) | **no** |
| C2 colpe del pilota | +5% | 150 | 135 | sì |
| C3T coppie dalle traiettorie | +20% | 629 | 574 | sì |
| T2 arrivo mediano | ±1% | 596,5 s | 598,0 (+0,25%) | sì |
| R1 distacco esperti | ±10% | −29,0 s | −30,5 (+5%) | sì |

Chi cede secondo le regole cambia in 1 scena su 500 (F2). La tappa 2 sui semi di guardia non era stata misurata: F5 non era visibile prima.

## Proposta S: la memoria anche in partenza (7 dicembre 2026, Ale: «se funziona prova anche nelle partenze e poi boe»; «Ok»)

Dalla 1.4.11 la memoria (di chi ha la precedenza, 1.4.10, e di chi cede, 1.4.11) vale solo dopo lo sparo e oltre 40 m da boa e linea (`lontano98`). La partenza (prima del via e primi 30 s) fa ancora più della metà degli zig-zag. Due prove, una dentro l'altra:

- **S1** (`sp1.patch`): la memoria vale anche vicino alla linea di partenza nei primi 60 s dopo lo sparo (tratto 0 o 1, boa a oltre 40 m).
- **S2** (`sp2.patch`): S1 e in più prima dello sparo.

Niente costanti nuove oltre ai 60 s (ipotesi di Claude: copre il tratto in cui le barche sono ancora vicine alla linea). Base: la 1.4.11 con la sonda (`s5.patch`, la s4 portata sulla 1.4.11).

**Criteri** (soglie scelte da Claude, scritte prima di misurare; come la proposta M, con la decisione di Ale sul tempo perso):

| # | Cosa | Soglia |
| --- | --- | --- |
| ZS | zig-zag in partenza (prima del via e primi 30 s, regate intere) | −25% |
| ZF | zig-zag prima del via nel banco F6L | non peggio |
| ZL, ZB | zig-zag in acqua libera, boe e linee | al più +10% |
| C1 | contatti: regate, banco F1 F2, tappa 2 (F3 F4 F5 G1-G3), tappa 3 (F6 F3c F4c), F6L prima e dopo il via | ognuno al più +5% più un contatto |
| C2 | colpe del pilota | al più +5% |
| P1 | partenze anticipate (F6L) e «fuori» delle regate | al più +10% più una |
| P2 | rivali partiti entro 15 s (F6L) | al più −3 punti |
| P3 | piantati (regate) | al più uno in più |
| T2, R1 | arrivo mediano; distacco degli esperti | ±1%; ±10% |
| Z4 | tempo perso a manovra | si riporta, non boccia (Ale) |
| K | `collaudo_avversari1b`, partenze, `avversari_deriva` (caso 83 noto) | verdi in Chromium e Firefox |

**Semi nuovi** (controllati: mai usati): guardia regate 6701-6850, banco tappa 1 41001-42000, tappa 2 43001-44200, tappa 3 49001-49600, F6L 46001-47200; conferma regate 6851-7000, tappa 1 42001-43000, tappa 2 44201-45400, tappa 3 49601-50200, F6L 47201-48400. Sui semi di guardia si misurano tutte le famiglie, base e varianti lanciate insieme (lezione del 7 dic in `METODO.md`). Si conferma la migliore che passa sulla guardia; se nessuna passa, mi fermo e lo riporto.

**Rischi:** prima del via la memoria può tenere una barca in una manovra mentre dovrebbe andare alla linea (partenze in ritardo, P2); vicino alla linea dopo lo sparo può allungare le coppie incollate.

**S1 e S2 sui semi di guardia (7 dic sera): non passano.** `collaudo_partenze.py` fallisce con tutte e due in Chromium e Firefox (rivali non partiti entro 60 s, anticipate e non rientrate; giri 47860203166, 47860274073); `avversari1b` e `avversari_deriva` verdi. Misure del banco tappe 1-3 annullate (inutili con K già fallito); regate (base 47859813691, S1 47859933756, S2 47860055556) e F6L (47859907093, 47860030262, 47860155442):

| | 1.4.11 | S1 | S2 |
| --- | --- | --- | --- |
| ZS zig-zag in partenza (regate) | 2232 | 1816 (−19%) | 1749 (−22%) |
| ZL, ZB | 407, 579 | 398, 609 | 394, 572 |
| contatti regate | 437 | 397 | 306 (−30%) |
| colpe del pilota | 126 | 114 | 74 |
| F6L contatti prima del via; 0-15 s | 1569; 415 | 1569; 313 | 1167; 215 |
| F6L zig-zag prima del via | 5479 | 5479 | 3189 |
| P1 partenze anticipate F6L; «fuori» regate | 13,2%; 185 | 15,9%; 240 | 16,9%; 274 |
| P2 partite entro 15 s F6L | 81,9% | 75,0% | 74,5% |
| arrivo mediano | 595,4 s | 596,0 | 594,5 |

Lettura: la memoria toglie contatti e zig-zag, ma tiene la barca nella manovra quando dovrebbe andare alla linea o rientrare. **S3** (`sp3.patch`, stessi criteri e semi di guardia): come S2, ma la memoria si spegne a chi ha deciso di partire (`goStart`) e a chi è in anticipo (`ocs`), e dopo lo sparo vale vicino alla linea solo a chi l'ha già passata (tratto 1).

**S3 sui semi di guardia: non passa** (regate 47879636083, F6L 47879661129; collaudi 47879688338 partenze **rosso**: 2 rivali non partiti entro 60 s in Chromium, 2 in Firefox; `avversari1b` e `avversari_deriva` verdi). Contro la 1.4.11: zig-zag in partenza 2232 → 1868 (**−16%**, soglia −25%), contatti regate 437 → 369, colpe 126 → 100, «fuori» 185 → 209 (**+13%**, soglia +10% più uno), arrivo 595,4 → 597,2 s; F6L: contatti prima del via 1569 → 1175, da 0 a 15 s 415 → 357, zig-zag prima del via 5479 → 3254, anticipate 13,2% → 13,0%, partite entro 15 s 81,9% → 81,1%. Fuori soglia: ZS, P1 e K. Come scritto, mi fermo: nessuna delle tre passa; la conferma non si fa.

**Bilancio (Claude):** prima del via la memoria toglie un quarto dei contatti e quasi metà degli zig-zag senza toccare le partenze anticipate (S3); quello che resta rotto sono pochi rivali che non partono e lo zig-zag dei primi 30 s, dove la memoria accanto alla linea fa danni (S1, S2). La memoria da sola non sa quando la barca deve smettere di scansare per partire: è il lavoro della guida «a stati» (aspetto, mi avvicino, parto), più grosso.

## Proposta B: la memoria vicino alle boe (7 dicembre 2026, sera; Ale: «come credi meglio tu»)

Con la 1.4.11 i contatti nelle scene della boa con 2 o 3 barche (F5) sono saliti da 43 a 49: la memoria, accesa fino a 40 m dalla boa, cambia come le barche ci arrivano. Prima cosa della tappa: riportarli dove erano, senza perdere quello che la 1.4.11 ha dato. Due prove, che cambiano solo la distanza dalla boa sotto cui la memoria si spegne (la linea resta com'è):

- **B60** (`b60.patch`): 60 m. **B80** (`b80.patch`): 80 m. Ipotesi di Claude: una barca a 4-5 nodi fa 40 m in circa 8-10 s, il tempo in cui si decide l'avvicinamento alla boa.

**Criteri** (soglie di Claude, scritte prima di misurare; base: 1.4.11 con la sonda `s5`, e per F5 anche la 1.4.10 con la sonda `s4` sugli stessi semi):

| # | Cosa | Soglia |
| --- | --- | --- |
| B1 | contatti F5 | al più quelli della 1.4.10 sugli stessi semi, +5% più uno |
| ZB | zig-zag boe e linee (regate) | al più +10% sulla 1.4.11 |
| ZL | zig-zag in acqua libera | al più +10% sulla 1.4.11 |
| C1 | contatti: regate, F1 F2, tappa 2, tappa 3 | ognuno al più +5% più uno sulla 1.4.11 |
| C2, T2, R1 | colpe del pilota; arrivo mediano; distacco esperti | +5%; ±1%; ±10% |
| K | `avversari1b`, `avversari_deriva`, `giri_avversari` | verdi in Chromium e Firefox |

**Semi nuovi** (mai usati): guardia regate 7701-7850, banco tappa 1 53001-54000, tappa 2 51001-52200, tappa 3 55001-55600; conferma regate 7851-8000, tappa 1 54001-55000, tappa 2 52201-53400, tappa 3 55601-56200. Si conferma la migliore che passa; se nessuna passa mi fermo.

**B60 e B80 sui semi di guardia (letti il 7 dic, notte): non entrano.** Giri in `sperimentale/voce-114/giri_B.txt`; collaudi K (`avversari1b`, `avversari_deriva`, `giri_avversari`) verdi con tutte e due in Chromium e Firefox. Il giro della base 1.4.10 per B1 (`s4` t2, 47892488494) è fallito: `s4.patch` è scritta per la 1.4.10 e non si applica alla 1.4.11, quindi B1 non si può calcolare come scritto. Non serve rifarlo: **sugli stessi 200 scenari F5 la 1.4.11 fa 42 contatti, B60 44, B80 45**. Spegnere la memoria più lontano dalla boa non abbassa i contatti F5, li alza di poco. Il resto sta tutto in soglia, contro la 1.4.11:

| | 1.4.11 (s5) | B60 | B80 |
| --- | --- | --- | --- |
| contatti F5 (tappa 2) | 42 | 44 | 45 |
| ZB zig-zag boe e linee (450 regate) | 646 | 625 | 651 |
| ZL acqua libera | 440 | 439 | 464 (+5,5%) |
| contatti regate; colpe del pilota | 458; 123 | 462; 125 | 459; 124 |
| arrivo mediano; R1 | 591,5 s; −30,1 s | 593,6; −29,4 | 594,3; −28,6 |
| tappa 1 (F1, F2), tappa 3, F3 F4 G1-G3 | — | identici | identici |

Lettura (Claude): con 200 scenari F5 uno scarto di ±6 contatti è dentro il caso (la radice di 43 è 6,5). Il «43 → 49» che ha fatto nascere la B era sui semi di conferma della M1b, e sui semi di guardia nuovi la 1.4.11 fa 42. Il peggioramento di F5 dato alla 1.4.11 non si distingue dal caso. Consiglio: niente B; F5 si riguarda con la guida a stati alle boe.

## Misura prima della proposta delle boe (8 dicembre 2026, gioco 1.4.15)

Ale: «misura su GitHub, nelle regate intere, contatti e stranezze vicino alle boe per regata, confrontati con quelli prima del via». Strumento nuovo, senza patch: `sperimentale/voce-114/misura_boe_114.py` (zone e stranezze scritte in testa al file prima di misurare), lettore `leggi_boe_114.py`. Giro 48044820766: 450 regate lunghe del torneo col pilota, semi 32001-32150 (mai usati), Chromium, 0 errori della pagina. Zone: prima dello sparo; primi 30 s; boa (dopo, entro 40 m dalla boa verso cui si va o da quella appena girata); linea; acqua libera.

| per 450 regate (media per regata; % di regate con almeno un caso) | prima del via | primi 30 s | boe | acqua libera |
| --- | --- | --- | --- | --- |
| contatti, tutti | 172 (0,38; 31%) | 135 (0,30; 26%) | 25 (0,06; 5%) | 18 (0,04; 4%) |
| contatti fra rivali | 61 (0,14; 12%) | 46 (0,10; 10%) | 9 (0,02; 2%) | 9 (0,02; 2%) |
| zig-zag di rotta | 666 (1,48; 64%) | 865 (1,92; 62%) | 467 (1,04; 41%) | 452 (1,00; 46%) |
| coppie incollate (10 s) | 248 (0,55; 48%) | 83 (0,18; 17%) | 101 (0,22; 17%) | 369 (0,82; 40%) |
| fermi mentre cedono (5 s) | 144 (0,32; 30%) | 4 | 1 | 0 |

Linea dopo i 30 s: 3 contatti, 92 zig-zag, 16 coppie. Piantati 15 s: 0 ovunque (anche nelle misure di prima: il metro non vede niente, non dice che non succede). Giri delle boe dei rivali (dai 40 m al cambio di tratto): 1799, mediana 20,1 s, 90% entro 31,6 s, oltre 60 s 23 (1,3%), oltre 120 s 1. Contatti alla boa: 16 su 25 col pilota (il giocatore), regole 15 e 10 (8 ciascuna), 11 (5); 6 entro 10 m dalla boa. Principianti ed esperti quasi uguali (contatti alla boa 13 e 12).

**Cosa dice:** per regata, alla boa ci sono circa 7 volte meno contatti che prima del via (0,06 contro 0,38) e meno della metà degli zig-zag (1,04 contro 1,48); i fermi mentre cedono quasi solo prima del via. Il tempo passato nelle due zone non è lo stesso (prima del via 60 s con tutte le barche; alla boa circa 20 s a barca per giro), quindi il confronto è per regata, non per minuto.

**Le stesse cose nelle regate registrate** (Ale, 8 dic; `sperimentale/voce-114/leggi_boe_registrate.py`, solo lettura dei file). 87 regate intere; in 11 le boe non si stimano (in 9 la registrazione si ferma dopo 2-3 minuti, le partenze del 7-8 dic; le altre 2 non hanno rivali). Le boe non sono nel file: si stimano dai punti in cui i rivali cambiano tratto. «Boa» = entro 40 m da una boa qualsiasi (il tratto del giocatore non è nel file); linea e acqua libera insieme. Media per regata:

| | regate (rivali) | contatti prima / via / boa / resto | zig-zag prima / boa | giri boa: mediana, oltre 60 s |
| --- | --- | --- | --- | --- |
| fino alla 1.3.83 | 60 (3) | 0,43 / 0,15 / 0,18 / 0,08 | 2,88 / 1,13 | 22,3 s, 3,0% |
| 1.3.84 - 1.4.9 | 14 (4-5) | 3,50 / 0,71 / 0,21 / 0,36 | 9,50 / 3,43 | 19,9 s, 2,9% |
| dalla 1.4.10 | 2 (5) | 2,50 / 0,50 / 0,50 / 1,00 | 9,00 / 1,50 | 19,6 s, 0% |
| simulate 1.4.15 (sopra) | 450 (3) | 0,38 / 0,30 / 0,06 / 0,05 | 1,48 / 1,04 | 20,1 s, 1,3% |

Contatti alla boa in tutto: 11, 3 e 1. Dalla 1.4.10 ci sono solo 2 regate intere: non dicono niente. Le regate registrate dopo la 1.3.84 sono quasi tutte allenamenti con 5 rivali e 180 s di preparazione, quelle di prima tornei con 3 rivali e 60 s: i gruppi non si confrontano fra loro alla pari.
