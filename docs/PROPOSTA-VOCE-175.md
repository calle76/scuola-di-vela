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
