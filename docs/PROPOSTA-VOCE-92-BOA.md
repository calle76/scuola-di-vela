# Voce 92: lo scenario 5 di `collaudo_avversari1b` in Firefox (un rivale non gira la boa)

28 novembre 2026. Via di Ale nella richiesta della sessione. Criteri scritti **prima** di cambiare il codice.

## Riproduzione (fatta)

Gioco 1.3.81 (copia da `git archive`), Firefox: 7 su 10 come nel giro GitHub (varianti 1, 2 e 3 con una barca su tre senza giro). Anche con la correzione (a) della voce 99: 7 su 10.

**Causa (traccia della variante 1, Blu, secondo per secondo):** a 31 s la Blu è a sinistra della boa e sotto (`sopraDaSinistra`): va al punto 2 e a 34 s riparte verso il punto 0, segnando `b.p2`. Poi cede alla Rossa, che scende dopo il giro, e finisce 27 m a sinistra e quasi all'altezza della boa. Da lì la retta verso il punto 0 passa **sopra** la boa: la Blu la attraversa da sinistra a destra 1,3 m sopra (51 s), nel verso sbagliato, e il conto del giro si annulla; rientra, rifà il giro e a 70 s non ha ancora finito. Con `b.p2` la regola «da sinistra della boa» non può più scattare: è stata spenta così nella 1.2.27 (`archivio/PROPOSTA-BOA-PIANTATA.md` §12) per un rimbalzo fra punto 2 e punto 0 con la retta appena dentro il margine `PASSO_SX` (3 m).

## Correzione

Dopo il punto 2 (`b.p2`) la regola torna a valere, ma con margine 0 invece di `PASSO_SX`: solo se la retta verso il punto 0 passa sopra il centro della boa. Il rimbalzo del §12 (retta 0-3 m sotto la boa) resta escluso. Interruttore `V92` (false = come fino alla 1.3.81). Nessuna costante nuova.

## Criteri (soglie nostre)

- **C1** `collaudo_avversari1b.py` scenario 5 in Firefox: almeno 9 su 10.
- **C2** `collaudo_avversari1b.py` intero, Chromium e Firefox: tutti gli scenari almeno 9 su 10.
- **C3** il caso del §12 (seme 28, regata 2, esperti, Chromium, `tests/esplora.py 28 28`): la Verde arriva.
- **C4** torneo lungo, giro «Misura», stessi semi della voce 99: rivali non arrivati non in aumento, arrivo mediano entro ±2 s.

## Esito (28 nov 2026): non adottata (C4 non passa)

- **C1** Firefox scenario 5: 9 su 10 (prima 7). La variante 2 resta senza giro per un'altra causa: per scendere al punto 2 la guida usa il ramo «bersaglio in poppa» con le abbattute a tempo, e nel collaudo il bordo non scade mai (`boardMax` 999): la Blu va di lasco fino a 40 m a sinistra prima di tornare.
- **C2** `collaudo_avversari1b.py` intero: Chromium 10/10 in tutti gli scenari; Firefox 10/10, scenario 5 9/10.
- **C3** `esplora.py 28 28`: la Verde della regata 2 arriva.
- **C4** giro «Misura» (run 46165684057 e 46165691339, insieme alla correzione (a) della voce 99, contro la 1.3.81): rivali non arrivati **507 → 514 e 466 → 470** (soglia: non in aumento), **non passa**; arrivo mediano +1,6 e +1,0 s, contatti −1,8% e −0,4%. Con la sola (a) (voce 99, A5): 507 → 513 e 466 → 464; la parte della voce 92 aggiunge +1 e +6.
- Il codice è in `sperimentale/voce-99/v99-e-92.patch` (con la (a)). Scelta per Ale: lasciarla così (scenario 5 rosso in Firefox, 7 su 10) o accettare il piccolo aumento dei non arrivati.

## Ripresa (12 dicembre 2026, Ale: «sì riprendi la 92»)

Il C4 di allora contava i rivali dietro al pilota al suo arrivo, non quelli fuori tempo (voce 180, `PROPOSTA-VOCE-180.md`): il «non passa» non era una misura. La parte della voce 99 (a) è già nel gioco; resta la riga di `sopraDaSinistra` con `V92`, riportata senza cambiarla sulla 1.4.31: `sperimentale/voce-92/v92_1431.patch` (spenta: `v92_1431_n0.patch`).

**Criteri (scritti prima di misurare; soglie di allora dove c'erano):**
- **N0** `V92` false: arrivi identici al bit al gioco su 30 regate (92601-92630).
- **C1** `collaudo_avversari1b.py` scenario 5 in Firefox: almeno 9 su 10. **C2** `collaudo_avversari1b.py` intero, Chromium e Firefox: ogni scenario almeno 9 su 10.
- **C4** regate intere del torneo lungo, `sperimentale/voce-180/chiusa.py --da sperimentale/voce-168/misura_intere.py --giri`, guardia 92001-92300, conferma 92301-92600 (mai guardati): rivali davvero fuori dalla finestra non in aumento; arrivo mediano dei rivali entro ±2 s; contatti non oltre +5%.
- **C5** (il difetto) giri di boa dei rivali oltre 60 s (da 20 m dalla boa a quando la girano): non più del gioco di oggi in tutti e due i gruppi; riportati anche quelli oltre 120 s.
- C3 di allora (scena di `esplora.py 28 28` sulla 1.3.81) non si rifà: il gioco è cambiato, la scena non è più quella.

**Esito della ripresa (12 dic, sulla 1.4.31; giri 48994249229 guardia, 48994256775 conferma, 48994264664 N0, 48994272710 collaudo):**
- **N0** 30 regate su 30 con arrivi identici al bit (cambia solo il nome del pezzo): passa.
- **C1** scenario 5 in Firefox 10 su 10 (col gioco di oggi 7 su 10, noto); **C2** tutti e cinque gli scenari 10 su 10 in Chromium e in Firefox: passano. `avversari1b` cambia al bit (atteso: la patch cambia la guida).
- **C4** rivali davvero fuori dalla finestra 0 → 0 e 0 → 0; arrivo mediano dei rivali 623,4 → 622,3 s (−1,1) e 622,7 → 622,8 s (+0,1); contatti 216 → 221 (+2,3%) e 205 → 204: passa.
- **C5** giri di boa dei rivali oltre 60 s 8 → 2 e 7 → 3 su 1800; oltre 120 s 1 → 0 e 0 → 0; mediana 9,1 s uguale: passa.
- Conto vecchio (rivali dietro al pilota), solo per riferimento: 317 → 315 e 297 → 298.

Prima di entrare nel gioco: revisore a contesto pulito (`docs/REVISORE.md`, tocca `js/regate.js`) e giro mirato dei collaudi scelti da `collaudi_da_lanciare.py`. **Decide Ale.**

**Revisore (12 dic, Sonnet, contesto pulito): nessun punto grave; quattro medi.** Risposte:
- (1) *La causa non è provata*: confronto seme per seme coi dati già scaricati. Dei 15 giri oltre 60 s del gioco, 11 con la patch tornano sotto 60 s (stessa barca, stessa regata: per esempio 164,5 → 35,7 s), 3 restano lenti, 1 è identico (92359: 83,2 s, la riga non scatta). Con la patch nascono 2 giri lenti nuovi (92501: 53,1 → 89,3 s; 92521: 49,3 → 67,7 s).
- (2) *Solo Chromium*: la guardia rifatta in Firefox (giro 49002148484). Criteri, scritti prima: gli stessi di C4 e C5.
- (3) *Rimbalzi*: `chiusa.py --giri` conta ora ogni volta che un rivale torna a puntare il punto 2 sotto la boa, e se c'era già passato. Giro 49002259830, semi 92001-92600. Soglia, scritta prima (attesa nostra): giri di boa con un ritorno dopo il punto 2 non oltre quelli del gioco + 10%, o + 3 se sono meno di 30.
- (4) *C4 non discrimina*: vero, 0 → 0; il giudizio poggia su C5, arrivo mediano e contatti.
- (5) *Collaudi del giro di boa*: `collaudo_boa.py` e `collaudo_giro_boa.py` lanciati con la patch (giro 49002141534).

**Esito dei controlli del revisore (12 dic):**
- (2) **Firefox**, guardia 92001-92300 (giro 49002148484): fuori tempo 0 → 0; giri oltre 60 s **7 → 1**; arrivo mediano 619,6 → 619,5 s; contatti 197 → 197. Passa.
- (3) **Rimbalzi** (giro 49002259830, 600 regate, Chromium): giri di boa in cui un rivale torna al punto 2 dopo esserci già passato **24 → 39** (soglia ≤ 27: **non passa**). Riportato com'è. Cosa c'è dentro: nel gioco quei 24 giri sono proprio i lenti (mediana 62,7 s, 13 oltre 60 s, massimo 164,5 s); con la patch sono di più ma brevi (mediana 36,3 s, 4 oltre 60 s, massimo 89,3 s); 2 giri su 39 con due ritorni, nessuno con tre. Il ritorno al punto 2 dopo esserci passati è il meccanismo stesso della correzione: il contatore scelto misura quante volte scatta, non se costa tempo. Nella stessa misura: giri oltre 60 s 15 → 5, oltre 120 s 1 → 0, contatti 421 → 425, arrivo mediano 623,0 → 622,5 s.
- (5) `collaudo_boa.py` e `collaudo_giro_boa.py` con la patch (giro 49002141534): verdi nei due browser.
- **Giro mirato della 1.4.32** (giri 49001977500 e 49001985957; 7 collaudi scelti da `collaudi_da_lanciare.py`, più torneo, stagione, finale, Deriva superata, avversari di Deriva, giri degli avversari, regate, esercizi di regata, con le varianti): Chromium tutto verde. Firefox: `avversari1b` era un fallimento noto e ora passa; cambiano al bit `regola18` Z1 (11 regate della Scuola su 12 identiche) e `storico_rivali` R3 (18 su 20), come atteso quando cambia la guida dei rivali; `giri_avversari` G12 è il noto di sempre (stesso segmento, seme 12, −45,08°, 0,46 m/s), con 157 segmenti invece di 156.

**Decide Ale** sul punto (3).
