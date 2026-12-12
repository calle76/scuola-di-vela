# Voce 180, parte 2: i revisori sugli esiti entrati (12 dicembre 2026)

Undici revisori a contesto pulito (Sonnet, istruzioni di `docs/REVISORE.md`), uno per esito, senza `STATO.md`. Qui i loro rapporti, riassunti; il giudizio di Claude è in `docs/PROPOSTA-VOCE-180.md`, «Esito parte 2».

## 4. By the lee (1.3.68 e seguiti, voce 86): nessun grave

1. **Medio:** il margine di 35° è stato scelto dopo aver visto i risultati (era 20°; dichiarato nel diario) e S5 (5.7 100/100, 5.8 96/100) è stato misurato sugli stessi semi che hanno guidato la scelta: manca la conferma su semi nuovi.
2. **Medio:** S2 (velocità entro ±3% di quella a 165-170°) è vera per costruzione, perché le forze usano |awa|; `tests/misura_strapoggio.py` stampa e basta, senza soglie. Oltre i 190° apparenti (Magnander) le forze simmetriche non hanno fonte e il diario non lo dice.
3. **Medio:** il consiglio sbagliato della 1.3.70 («se cazzi strambi») è uscito perché `collaudo_suggerimento` guarda testo e pixel, non l'esito guidando; le prove della 1.3.72 sono poche e a mano.
4. **Piccolo:** `collaudo_contatto_vero` allentato dopo il rosso (dichiarato), `moto_mare` rosso in Firefox, G12 con un caso escluso.
5. **Piccolo:** «il motore fa la cosa realistica» (1.3.72) senza fonte; «i rivali non vanno in by the lee» letto dal codice, non misurato.

## 8. Raffiche su tutto il campo (1.4.12, voce 165): nessun grave

1. **Medio:** P4 (bolina in raffica) allargato a 10-40% dopo il 18,5%, quindi non vede più il calo da 24 a 18; `DECISIONI.md` riga 305 dice ancora 12-40%.
2. **Medio:** il costo del disegno («stessa mediana») non ha un numero né un giro registrato; in Firefox la simulazione costa +37% (soglia ±20%).
3. **Medio:** la regola di scelta scritta («il valore più vicino a oggi dopo il via») non è stata seguita: r16 l'ha scelta Ale («come il mare»); A2 è la soglia più vicina a cedere.
4. **Piccolo:** l'arrivo del giocatore sale di circa 10 s (619 → 630) e il diario non lo dice.
5. **Piccolo:** A6 (fattore di raffica, NOAA) misurato in un punto fisso, non sul vento sentito dalle barche.

## 3. Barca ferma che torna indietro (1.3.63, voce 89): nessun grave

1. **Medio:** S4 non passa (6.3 guidando 16 su 99 contro 8 su 97) e la versione è uscita lo stesso; nella 1.3.65 «non più fallita» senza il numero.
2. **Medio:** a0 = 1° scelto dopo i numeri (dichiarato); l'«indietro» è misurato solo a 45°; a 55-60° la barca lascata avanza ancora e non è detto.
3. **Medio:** il rischio dichiarato dalla proposta (rivali che aspettano lascati prima del via, contatti, `misura_rivali_lunghe`) non è stato misurato; `rotta-dati.js` cambia fino a +7,8%.
4. **Piccolo:** il «prima» di F2 viene da un'altra versione; la bolina a 22 nodi sembra misurata una volta sola.
5. **Piccolo:** angolo morto 41 contro 172 presentato come guadagno, ma non viene da questa modifica.

## 10. Partenza, rivali che non si bloccano (1.4.25, voce 114 A): nessun grave

1. **Medio:** Z4 di `collaudo_regola18.py` allentato nella stessa versione (dichiarato; il difetto c'era già).
2. **Medio:** Firefox non misurato prima di entrare; dopo, `non_partite` 4 → 5 e `sei_barche` N2 13 contro 6 spiegati con «cambiano i numeri a caso», ipotesi non misurata.
3. **Medio:** contatti 738 → 696 e 370 → 344 sono dentro il rumore (1-1,5 deviazioni): «non peggiora», non «migliora». Non arrivati +3% senza soglia (col conto vecchio, vedi parte 1).
4. **Piccolo:** «1 lunghezza» decisa su F4 e F5 vicini alla soglia; 0,5 e 1,5 non provate.
5. **Piccolo:** correzione del Coach nella stessa versione.

## 6. Giuria 140 (1.3.97 e 1.4.0): nessun grave

1. **Medio:** la parte C (terza barca) corretta sulla scena c51c su cui poi è misurata (0/16 → 14/16); nelle 450 regate cambia 1 contatto su 501, il seme 5547 non risulta guardato a mano.
2. **Medio:** «sensibilità bassa» di T_REAZ vale sulle 6 scene; sulle registrazioni vere il passaggio 1 → 1,5 s insieme alla 138 cambia il colpevole in 7 contatti su 54, senza separare le due cause.
3. **Medio:** A4 («20 colpe cambiate da guardare a mano») non fatto; T_REAZ cambiato sugli stessi casi.
4. **Piccolo:** C1 e C3 solo in Chromium; C6 contato in modo indiretto (2 prove su 16 non trovano la terza barca).
5. **Piccolo:** testi: la 1.3.97 dice T_REAZ 1 s (oggi 1,5); «34» contro «35» scene.

## 2. Lasco (1.3.65, voce 93): nessun grave

1. **Medio:** L3 non passa (dichiarato): da 15% a 40% di lasco la velocità resta piatta; «da lì lascare fa solo guadagnare» vale dal 40%.
2. **Medio:** i rivali al lasco (`ai.trim`) non misurati: solo «8 corse su 25 diverse» in `impronta1b`.
3. **Medio:** la forma di CN viene da F146 (piastra di allungamento 6, Re basso, animali in volo), fuori dal campo di una vela; la proposta citava un plateau (Hoerner) che darebbe un altro L3. Ipotesi dichiarata, non provata.
4. **Piccolo:** L2 «`polare.js` identico» è quasi vuoto (la polare usa la regolazione migliore); il dato vero è `rotta-dati.js` (3 celle su 1088).
5. **Piccolo:** due tentativi, limite a 90° scelto dopo; 6.3 «16 su 99 → 0» sugli stessi semi 1-100.

## 5. Giuria 43.1(a), chi vira costretta (1.3.96, voce 138): nessun grave

1. **Medio:** G1 e G2 (35/35, 40/40) hanno un metro quasi circolare: `banco_f1v.py` calcola «si teneva lontana» con la stessa previsione a rotta dritta e lo stesso margine di 1 m del codice; provano che il codice segue la sua formula, non che la formula giudichi giusto. La zona 0,5-2 m (colpa all'altra 33 su 93) è solo riportata.
2. **Medio:** G4, il caso di Ale, resta «instabile» (9 su 14, margine 0,96 m contro 1 m): la 1.3.96 non garantisce la correzione del caso che l'ha fatta nascere.
3. **Medio:** `coach_regata` P2 corretto nel collaudo invece che nel Coach (il Coach dice «sei 2°» e un passo dopo si è 3°).
4. **Piccolo:** G6 solo riportato: 15 contatti su 540 cambiano colpevole e nessuno guardato a mano; regola 12 da 0 a 1.
5. **Piccolo:** la soglia di virata 4°/s (`W138`) è un'ipotesi senza misura di sensibilità; F1v solo in Chromium.

## 1. Barca nuova (1.3.59, voce 84, candidato M): nessun grave

1. **Medio:** fra 6 candidati a pari merito, la distanza da L con cui si è scelto M è stata definita dopo aver visto la tabella (dichiarato); con M5 B2 sarebbe passato.
2. **Medio:** B1 e B4 usano gli stessi dati di Day con cui si tara: «passa» per costruzione. Gli intervalli delle manopole e l'area 7,92 (la regola scritta dava 7,06) sono stati fissati dopo aver visto Binns (B2, B3): «coerente», non «confermato». Controlli davvero esterni: Semb a 14 nodi, regate GPS, B5.
3. **Medio:** non sono nel diario la virata a 18 nodi al 71% (misura 92%) e a 20 nodi ferma (3%); la riga «Semb 18» ripete l'etichetta dei 14 nodi. Corretto poi nella 1.3.60-1.3.61.
4. **Medio:** «come le regate GPS» senza soglia scritta: bolina +7% e +10% a 10 e 15 nodi su un dato che è un limite basso; la poppa sotto (6,28 contro 7,8) spiegata senza misura.
5. **Piccolo:** `rotta-dati.js` non rigenerato nella 1.3.59 e barca da ferma non provata (già corretto e già nella lista del cambio barca).

## 7. Chi non cede non ci guadagna (1.3.84, voce 105): nessun grave

1. **Medio:** «solo (B)» scelta dopo che la conferma aveva bocciato (A)+(B); la stessa conferma misura poi la sola (B): non è più un campione mai visto.
2. **Medio:** due rossi del giro completo (`coach_regata` P2, `triangolo` T2b 15/17) liquidati con «verdi sul PC con la 105 spenta», prova debole viste le differenze PC/GitHub.
3. **Medio:** le 16 fra rivali calano (12 → 4) perché la giuria non le assegna più, non perché i rivali si scontrino meno (contatti 37 → 38): va detto accanto.
4. **Piccolo:** `collaudo_giri` K1 da 1 a 4 su 30 senza causa spiegata (accettato da Ale).
5. **Piccolo:** riferimenti al bit di `coach` K1 e `storico_rivali` R3 rigenerati dall'uscita nuova; la regata 2604-0 (penalità spostata dal pilota a un rivale) non guardata a mano.

## 11. Rivale coperto (1.4.15 e 1.4.16, voce 167 A e B1): nessun grave

1. **Medio:** la 1.4.16 entrata (`v1416.patch`, riscritta: solo B1, senza `esce167`/`ing167`) non è il codice misurato (`b12.patch` con `--v167 1,0`); sul codice vero solo il confronto al bit con B1 spenta.
2. **Medio:** in `giri.txt` mancano i giri «spento» con i contatori nuovi di zig-zag e virate (aggiunti il 9 dic, dopo i giri base del §9): K4-K6 senza denominatore verificabile.
3. **Medio:** K3 su pochi contatti (49 → 45, 45 → 40, rumore ±15%): «non peggiora», non «−8% e −11%»; K2 cala per costruzione (la virata chiude l'episodio).
4. **Medio:** 1.4.15 cambia insieme caccia e distribuzione dei caratteri; A-K4 −17% e anticipate +10% attribuiti senza separare.
5. **Piccolo:** K1 non passa (26% contro 40%, dichiarato; «in bolina 42%» è lettura in più); T2b 14/16 contro 15/17 detto «difetto vecchio» su campioni minimi.

## 9. Salti più lenti e giornate di vento (1.4.26 e 1.4.27, voce 171): nessun grave

1. **Medio:** «16° → 9-10°» è una media: le regate oscillanti restano a 13,3° (Canet circa 3°); W1 (≤ 11°) passa perché una regata su tre ruota piano.
2. **Medio:** contatti alla boa: la stessa regola dà 18 e 30 su 900 regate in due gruppi di semi; il «30 → 17» della 1.4.27 è dentro questa oscillazione; nessuna soglia scritta per la boa nella 1.4.26.
3. **Medio:** G2 non passa per «gira» (spiegazione non provata); la frequenza di «gira» scende da 33% a 25% senza criterio; il guadagno di chi vira sugli scarsi «oggi» ha segni diversi in W2 e G2 (strumenti e semi diversi).
4. **Medio:** i 22 collaudi di `collaudi_da_lanciare.py v1.4.25 v1.4.27` non risultano nel diario; `registrazioni_ricche` allentato (6 → 24 regate, partenze minime 10 → 5) con una causa non provata.
5. **Piccolo:** G1 controlla che la patch faccia ciò che le si chiede, non il vento vero.
