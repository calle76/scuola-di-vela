# Voce 175: far sentire la raffica in poppa (12 dicembre 2026, Opus, in autonomia; via di Ale dell'11 dic: «senza toccare la fisica della barca»)

## Il problema, letto nel codice

La fisica c'è: in poppa una raffica dà +17-18% di velocità entro 5 s (misura dell'11 dic). Ma i segni per chi gioca **sono già al massimo proprio alle velocità di poppa**:
- la **scia** è disegnata con trasparenza `min(1, u / 2)`: piena da 2 m/s (3,9 nodi); in poppa a 10 nodi la barca fa 4,5-4,7 nodi (polare), quindi la scia è già piena e la raffica non la cambia;
- i **baffi alla prua** si riempiono a 2,8 m/s (5,4 nodi): in poppa passano da circa 0,8 a circa 1, poco visibile;
- il **suono del vento** segue il vento apparente, che in poppa è il vento vero meno la velocità: 5-7 nodi, quindi un suono basso che cresce poco in valore assoluto;
- lo **sbandamento** (scricchiolii sopra 18°) in poppa non arriva.

## Modello più semplice plausibile (disegno e suono, non calcolo)

1. **Spinta** (`spinta`, da 0 a 1): quanto la barca sta accelerando rispetto alla sua velocità degli ultimi secondi: `uLento` segue la velocità con una costante di 3 s, `spinta = (u / uLento − 1) / 0,10`, fra 0 e 1. Si calcola nel passo del gioco ma non entra nella simulazione (solo letta da disegno e suoni). In bolina la raffica dà +2-5% e la spinta resta bassa; in poppa +17% la porta al massimo: mostra quello che fa la fisica, non lo inventa.
2. **Scia di spinta:** ogni punto della scia ricorda la spinta del momento; dove la spinta è alta la scia del giocatore è più bianca e un po' più larga (un tratto di schiuma). Gli avversari no (le loro barche non lo calcolano).
3. **Suono:** al vento si aggiunge un fruscio proporzionale a quanto il vento vero sulla barca supera quello medio (`g = (vento sulla barca / vento medio − 1) / 0,25`, fra 0 e 1): volume +0,15·g, filtro +900·g Hz. All'acqua si aggiunge +0,12·spinta (la barca che «parte»).

**Costanti nuove, tutte ipotesi nostre (gusto, nessuna fonte numerica):** 3 s, 10%, 25%, 0,15, 900 Hz, 0,12. **Semplificazione dichiarata:** in barca la raffica in poppa si sente sul corpo, sulla scotta e dall'accelerazione; nel gioco la rendiamo con suono e schiuma.

## Criteri (attese nostre, scritte prima; semi 1-12 di guardia, 13-24 di conferma mai guardati; regate lunghe del torneo col pilota, 6 a 10 e 6 a 12 nodi; ogni confronto **dentro lo stesso vento**)

- **K1** la fisica non cambia: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici; nelle stesse regate arrivi e posizioni finali identici al bit con e senza la modifica.
- **S1** in poppa (TWA > 140°) il volume del vento dentro una raffica (vento sulla barca ≥ 112% del medio, come `inGust`) è almeno **1,6 volte** quello fuori, per ciascun vento (10 e 12 nodi). Oggi va misurato prima (atteso circa 1,3).
- **S2** in bolina il volume del vento non supera mai 0,6 (niente fischio assordante).
- **V1** in poppa, nei primi 5 s dopo l'entrata in una raffica, spinta media **≥ 0,4**; in poppa fuori dalle raffiche, a più di 10 s da un'entrata o un'uscita, spinta media **≤ 0,1**.
- **V2** in bolina, nei primi 5 s dopo l'entrata in una raffica, spinta media più bassa che in poppa (la differenza fra andature resta visibile).
- **K7** pannello a 1360x650 invariato (non si tocca); `controllo_nomi`, `controllo_commenti`, `controllo_testi` verdi; collaudi scelti da `collaudi_da_lanciare.py`.

## Rischi

La schiuma potrebbe comparire anche all'uscita da una virata o da una strambata (la barca riaccelera): è giusto (accelera davvero), ma va guardato che non sia continua. Il fruscio della raffica c'è anche in bolina: lì è coerente (la raffica c'è) e S2 mette il tetto.

## Esito (12 dicembre 2026)

**Cambi di disegno fatti sui semi di guardia 1-4, prima di guardare la conferma (soglie invariate):**
- la **spinta** non si misura più contro la media degli ultimi 3 s (poi 20 s): le raffiche del gioco crescono piano (da 1,10 a 1,13 in 15 s), quindi non c'è uno scatto da vedere, e la media lunga accendeva la schiuma dopo ogni virata in bolina. Ora è **la velocità sopra la polare col vento medio a quell'angolo** (`rotVel`): da +4% (niente) a +10% (schiuma piena), lisciata su mezzo secondo;
- il **fruscio** parte dal 105% del vento medio ed è pieno al 125%, con peso 0,45; sparisce sopra 7 m/s di vento apparente (bolina), per S2;
- **tolto «acqua più forte con la spinta»**: copriva il suono delle onde (`collaudo_suoni_si_sentono`, onde +1,8 dB contro +2) senza servire ai criteri.
- `collaudo_suoni.py`: le formule del vento (G2) e la crescita col vento apparente (S3) ora contano il fruscio della raffica (`suoniVal.raffica`); il resto identico.

**Misura** (giro 48895332525, 24 regate lunghe del torneo col pilota, 6 a 10 e 6 a 12 nodi per gruppo; prima due giri falliti per lo strumento, che su GitHub non riusciva a stampare righe grandi):

| | 10 nodi, guardia | 12 nodi, guardia | 10 nodi, conferma | 12 nodi, conferma |
| --- | --- | --- | --- | --- |
| S1 vento in poppa, dentro / fuori (≥ 1,6) | oggi 1,24 → **2,43** | oggi 1,26 → **1,91** | oggi 1,42 → **2,82** | oggi 1,33 → **2,07** |
| S2 massimo in bolina (≤ 0,6) | 0,415 | 0,577 | 0,433 | 0,516 |
| V1 schiuma nei primi 5 s di raffica in poppa (≥ 0,4) / fuori (≤ 0,1) | **0,53** / 0,01 | **0,60** / 0,04 | **0,42** / 0,01 | **0,69** / 0,01 |
| V2 schiuma nei primi 5 s di raffica in bolina (< poppa) | 0,09 | 0,04 | 0,08 | 0,05 |

**K1:** 24 regate su 24 con arrivi e posizioni identici al bit; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` identici. **Collaudi** scelti da `collaudi_da_lanciare.py` (giro 48891392636, Chromium e Firefox): verdi. Schermata a 1360x650 guardata: la scia del giocatore più bianca e larga dietro la barca, senza eccessi. **Passa: entra nella 1.4.28.**

**Limiti:** la schiuma si vede anche quando la barca va più forte della polare per altri motivi (per esempio su un'onda, che oggi non c'è); il fruscio è un segno da gioco, non un suono misurato. Domanda C3 al velista: cosa si sente per primo in poppa quando arriva la raffica.

**Revisore a contesto pulito (12 dic), nessun grave; punti accolti:** V1 si regge su poche entrate in raffica in poppa (2, 9, 5 e 7 per cella; i campioni ogni 0,2 s sono ripetuti sulla stessa entrata), con 0,42 contro 0,4 in conferma a 10 nodi; S1 e V1 dicono che il segno si accende quando il vento sulla barca cresce, non che chi gioca lo senta (quello lo dice Ale giocando); S2 non è messo alla prova dalla modifica (il fruscio sparisce in bolina per costruzione: il massimo 0,577 è quello di prima); S3 ora esclude il fruscio, quindi controlla solo la parte di prima. **Deciso prima di guardare:** altri 48 semi mai guardati (25-72) solo per contare meglio V1; se in uno dei due venti V1 scende sotto 0,4, la 175 non entra.

**Prova in più, semi 25-72 mai guardati (giro 48896077826, 48 regate, 24 per vento):** S1 2,57 (10 nodi) e 1,93 (12 nodi); S2 massimo 0,490 / 0,560; **V1 in poppa 0,387 a 10 nodi (26 entrate)** e 0,608 a 12 nodi (28 entrate), fuori 0,011 / 0,015; V2 in bolina 0,086 / 0,050; K1 48 regate su 48 identiche. **Secondo la regola decisa prima, V1 è sotto 0,4 a 10 nodi: la 175 non entra nel gioco.** Il suono (S1) passa largo ovunque, la schiuma a 10 nodi no, per poco. Strada possibile (non provata, sarebbe una ritaratura da rifare con semi nuovi): schiuma piena già al +8% invece che al +10%, oppure solo il fruscio senza la schiuma. **Decisione per Ale.**

## Seconda prova: schiuma più sensibile (12 dicembre 2026, via di Ale)

**Unico cambio:** la schiuma è piena a +8% sopra la polare invece che a +10% (parte sempre da +4%); fruscio, suono e tutto il resto identici (`v175b.patch`, `v175b_con_collaudi.patch`). **Scritto prima di misurare, soglie invariate:**
- **Conferma** su 48 semi mai usati, **121-168** (24 a 10 nodi, 24 a 12): devono passare S1, S2, V1 (≥ 0,4 dentro, ≤ 0,1 fuori), V2 e K1 (arrivi identici al bit), **in tutti e due i venti**; con almeno 20 entrate in raffica in poppa per vento, altrimenti si allarga a 169-216 prima di concludere.
- I semi 1-72, già guardati, si rimisurano solo come controllo e non decidono.
- Poi collaudi scelti da `collaudi_da_lanciare.py` su GitHub, revisore a contesto pulito, e solo allora la versione.

**Esito della seconda prova (12 dic):**

| | 10 nodi | 12 nodi |
| --- | --- | --- |
| **Conferma 121-168** (decide; giro 48918383139): S1 (≥ 1,6) | 2,70 | 1,96 |
| S2 massimo in bolina (≤ 0,6) | 0,456 | 0,597 |
| V1 schiuma nei primi 5 s di raffica in poppa (≥ 0,4) / fuori (≤ 0,1) | **0,593** (24 entrate) / 0,009 | **0,857** (40 entrate) / 0,014 |
| V2 in bolina (< poppa) | 0,079 | 0,065 |
| Controllo 1-72 (già guardati, non decide; giro 48918386141): V1 | 0,541 (33 entrate) | 0,768 (44 entrate) |

K1: arrivi identici al bit in 48 + 72 regate. Collaudi scelti da `collaudi_da_lanciare.py` (giro 48918979435, Chromium e Firefox): verdi. **Passa.** S2 a 12 nodi è a 0,003 dal tetto, ma è il suono di prima (il fruscio sparisce in bolina): la modifica non lo tocca.

**Revisore a contesto pulito sulla seconda prova (12 dic): nessun grave; punti accolti.** (1) V1 a 10 nodi poggia su 24 entrate, appena sopra il minimo di 20 deciso prima; il margine (0,593 contro 0,4) è largo. (2) La schiuma dopo virate, strambate e boe non aveva un criterio: **misurata dopo, non decide**: in poppa fuori dalle raffiche, senza togliere i 10 s dai cambi, la schiuma supera 0,5 per il 2,4% del tempo a 10 nodi e il 6,7% a 12 (in tutta la poppa il 29,5% e il 38,3%): resta un segno della raffica. (3) La soglia del +8% è stata scelta dopo aver visto il fallimento sui semi 25-72: si può dire «passa su 48 semi nuovi», non «la taratura è robusta»; il controllo 1-72 non è indipendente. (4) S2 non è messo alla prova (uguale con e senza modifica, anche al traverso) e `collaudo_suoni.py` controlla la coerenza delle formule, non quanto si sente. (5) S1 e V1 dicono che il segno si accende, non che chi gioca lo noti: per questo restano la schermata, la prova di Ale giocando e la domanda C3 al velista. **Entra nella 1.4.28.**
