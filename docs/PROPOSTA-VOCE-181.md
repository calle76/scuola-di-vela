# Voce 181: suoni stereo e suoni nuovi (proposta, fermata 1; 12 dicembre 2026, Opus)

**Richiesta di Ale (12 dic, `DECISIONI.md`):** suoni stereo (il vento dal suo lato, i rivali vicini, il gabbiano che passa) e altri suoni a scelta di Claude. La fisica non si tocca; tocca solo `js/suoni.js` più una riga nelle impostazioni.

## Da dove si parte (1.4.32)

- Tutti i suoni sono al centro, tranne i gabbiani, che hanno una posizione a caso fissa per tutto il verso (`sGabbiano`, pan fra −0,8 e +0,8).
- Il vento registrato è un giro unico (`sAmb.vento`) e il suo volume segue il vento apparente; i rivali non fanno nessun suono.
- I suoni non chiamano la simulazione e non usano `Math.random`: le regate a seme fisso restano identiche con i suoni accesi o spenti.

## Il modello più semplice

**(a) Il vento dal suo lato.** Uno *StereoPannerNode* dopo il giro del vento, con pan = `K_VENTO · sin(direzione da cui arriva il vento apparente, rispetto all'alto dello schermo)`. **Il riferimento è lo schermo** (Ale, 12 dic: «con nord in alto destra e sinistra potrebbero incrociarsi»): ciò che si vede a destra si sente a destra. Con «prua in alto» (la vista di partenza) schermo e barca coincidono. Con «nord in alto» il lato si calcola rispetto al nord: andando verso sud, il vento da dritta arriva da sinistra dello schermo e si sente a sinistra. Vale per tutti i suoni con un lato (vento, rivali, boa, giuria, contatto). Il pannello stereo tiene costante la potenza (specifica Web Audio): il volume totale non cambia, cambia solo la ripartizione.

**(b) I rivali vicini.** Per i due rivali più vicini entro `D_RIV`: (1) **l'acqua sullo scafo**, un secondo giro della stessa registrazione dell'acqua (F43, CC0), partito da un punto diverso, con volume che cresce con la velocità del rivale e cala con la distanza; (2) **la vela che sbatte**, gli stessi colpi registrati del giocatore (F42, CC0) quando la vela del rivale sbatte (stessa prova del giocatore: vento apparente dentro l'angolo morto). Pan = `K_RIV · sin(direzione del rivale rispetto all'alto dello schermo)`. Solo destra e sinistra: davanti e dietro non si distinguono (lo stereo non lo permette).

**(c) Il gabbiano che passa.** Lo stesso verso di oggi, con il pan che scorre in modo lineare da un lato all'altro (da ±0,8 a ∓0,8) mentre dura il ritaglio.

**(e) Scelta di Claude: il contatto dal suo lato.** Il colpo di scafo contro scafo, e contro la boa, viene dal lato dove avviene (pan = `K_EVENTO · sin(direzione sullo schermo)`, più leggero perché è un segnale). La tromba resta al centro, perché è un segnale per tutti.

**(d) Le chiamate a voce: solo ricerca, nessun codice in questa voce.** Le regole prevedono alcune chiamate (protesta, 61.1(a); spazio per virare a un ostacolo, 20.1), ma oggi il gioco non ha né protesta né regola 20, quindi non ci sono momenti a cui legarle. In più servono le parole italiane da una fonte scritta (il nostro principio sui termini) e registrazioni a licenza libera: voci che gridano in italiano a licenza CC0 sono rare. **Proposta:** se Ale o Lucio registrano le chiamate con la propria voce, il problema della licenza sparisce; prima però le parole vanno trovate scritte nel testo italiano del regolamento o in un manuale con autore. Si riapre con la voce sulle regole, se ce ne sarà una.

**Interruttore:** una riga nelle impostazioni, «Suoni stereo» (acceso di partenza), come gli aiuti. Spento = suoni identici alla 1.4.32.

## Aggiunte del 12 dicembre, sera (Ale: «sì sì aggiungi tutto»)

Oggi lo sciabordio è un solo giro di 20 s, con un volume che varia poco (0,10-0,18) e lo stesso carattere a ogni vento: Ale lo trova noioso. Barca giuria e boe vicine non fanno nessun suono; la tromba (da una piattaforma petrolifera, Freesound 131930) e il colpo alla boa (un parabordo) ci sono.

**(f) Il mare che cambia (per primo).** (1) Tre o quattro registrazioni di sciabordio, in alternanza con dissolvenza di 3-4 s, ripartendo ogni volta da un punto a caso: il giro non si riconosce più. (2) Il carattere segue il vento vero sulla barca: sotto 7 nodi il solo sciabordio leggero; da 10 nodi si aggiunge un secondo strato più pieno; da 14 nodi qualche spruzzo. (3) Serie di onde: il volume del mare sale e scende lentamente (periodo a caso fra 20 e 60 s, ±3 dB). (4) In bolina con vento da 12 nodi la prua che batte sull'onda: colpi più frequenti quanto più la barca va veloce. Fuori dalla fisica: le onde nel motore restano ferme (voce 88).

**(g) La scotta nel bozzello.** Quando la scotta si cazza o si lasca, un fruscio breve di cima che scorre, più rapido quanto più veloce è il movimento; si sente al centro (è la propria barca). È il ritorno sonoro alla regolazione della vela.

**(h) La boa vicina.** Sciabordio contro la boa, entro 15 m, dal suo lato sullo schermo. A 15 m la boa si vede già: il suono non dice dov'è (la regola dei gabbiani della 1.2.9 resta).

**(i) La barca giuria vicina.** Bandiere che sbattono e acqua contro lo scafo, entro 25 m, dal suo lato. Solo prima del via e all'arrivo, cioè quando la barca giuria è sul percorso.

**(j) I rivali che virano vicino.** Il boma che passa (lo stesso ritaglio della virata del giocatore), più piano, dal lato del rivale, entro `D_RIV`.

**Registrazioni nuove** (per f, g, h, i): da Freesound, solo CC0 o CC BY, come F42-F43; ognuna in `FONTI-PUBBLICHE.md` con autore, pagina, licenza, giorno e taglio. Prima del codice, una **pagina d'ascolto** con le candidate: sceglie Ale a orecchio (come per la 1.2.7). Le semplificazioni si dichiarano (nessuna è registrata su una deriva, salvo dove trovata).

**Criteri in più (soglie scritte prima):**
- **M1 il giro non si ripete:** in 10 minuti di gioco nessun tratto di 5 s del mare uguale a un altro (correlazione dei campioni sotto 0,9: con un solo giro di 20 s oggi è vicina a 1, che è la controprova).
- **M2 il mare segue il vento:** la banda alta dello sciabordio (2-6 kHz) a 15 nodi almeno 4 dB sopra quella a 6 nodi.
- **M3 serie di onde:** su 3 minuti, differenza fra il decimo più forte e il decimo più debole del volume del mare almeno 3 dB, ma non oltre 8.
- **M4 colpi di prua:** in bolina a 15 nodi almeno 10 colpi al minuto; in poppa e sotto 12 nodi nessuno.
- **G1 scotta:** un movimento di scotta fa partire il suono entro 0,1 s in 20 prove su 20; scotta ferma, nessun suono (controprova).
- **B1 boa e giuria:** a 10 m sul lato destro, banda del loro suono almeno 3 dB più forte a destra; a 30 m (boa) e 40 m (giuria) nessun aumento oltre 1 dB.
- **V1 viste:** con «nord in alto», rivale a destra sullo schermo → più forte a destra, per 8 direzioni della barca su 8.

## Costanti nuove (tutte ipotesi nostre, da regolare a orecchio)

| Costante | Valore | Perché |
| --- | --- | --- |
| `K_VENTO` | 0,35 | «leggero» (Ale): il vento non deve sparire da un orecchio |
| `D_RIV` / pieno a | 40 m / 5 m | circa 10 lunghezze e 1 lunghezza (scafo 4,2 m); volume in mezzo con il quadrato della vicinanza |
| `N_RIV` | 2 | «al più i due più vicini» (Ale) |
| volume dell'acqua di un rivale | al più 0,6 volte quella del giocatore alla stessa velocità | la propria barca si sente più delle altre |
| `K_RIV` | 0,8 | i rivali si devono localizzare |
| `K_EVENTO` | 0,5 | un segnale resta comprensibile anche da un orecchio solo |

Per i suoni nuovi c'è un generatore di numeri a caso **separato** da quello di oggi: gabbiani, scricchiolii e colpi del giocatore escono negli stessi istanti della 1.4.32.

## Criteri (soglie scritte prima, attese nostre)

Misura sull'uscita vera, prima delle casse, a due canali (come `collaudo_suoni_si_sentono.py`, Chromium; in Firefox senza schermo l'audio resta sospeso, quindi lì si controllano i valori calcolati in `suoniVal`). Ogni misura 3 volte.

- **S1 vento dal suo lato** (con «prua in alto»): awa +60° → banda del vento più forte a destra di almeno 3 dB; awa −60° → a sinistra di almeno 3 dB; awa 0° e 180° → differenza sotto 1 dB.
- **S2 volume invariato:** livello totale (destra più sinistra) del vento entro ±1 dB rispetto alla 1.4.32, alle stesse andature.
- **S3 rivali:** un rivale a 10 m sul lato destro alza la banda dell'acqua a destra di almeno 3 dB sopra la sinistra; a 60 m nessun aumento oltre 1 dB rispetto a «nessun rivale». Con 5 rivali entro 40 m suonano al più 2 voci (contatore in `suoniVal`, controprova: con 0 rivali vicini il contatore vale 0, con 1 vale 1).
- **S4 gabbiano:** su 20 gabbiani il pan all'inizio e alla fine hanno segno opposto in almeno 18 (valori registrati in `suoniReg`).
- **S5 contatto:** un contatto a destra esce più forte a destra di almeno 2 dB.
- **N0 interruttore:** con «Suoni stereo» spento i valori di `suoniVal` sono identici alla 1.4.32 su 3 minuti di gioco col pilota (stesso seme); `impronta1b.js` al bit (i suoni non toccano la simulazione); verdi `collaudo_suoni`, `collaudo_suoni_si_sentono`, `collaudo_suoni_zoom`.
- **N1 costo:** fotogramma mediano entro +5% con 5 rivali vicini (stesso computer, Chromium e Firefox).
- **N2 impostazioni** a 1360x650 senza pixel di eccesso, nel caso peggiore.

## Fonti

Le registrazioni sono quelle che abbiamo già (F42 colpi di vela, F43 acqua; CC0). Il pannello stereo è il nodo standard del browser (specifica Web Audio del W3C, legge a potenza costante). Nessuna affermazione nautica nuova: che il vento si senta da un lato è una scelta di gioco, non una misura; i valori sono ipotesi nostre.

## Rischi

1. **Il suono dei rivali dà un'informazione** che sullo schermo c'è già, ma lo stereo rende più facile accorgersi di chi arriva da un lato. In mare le barche vicine si sentono; si dichiara come semplificazione: solo destra e sinistra.
2. **Firefox:** la misura sull'uscita gira solo in Chromium; per Firefox restano i valori calcolati.
3. **Cuffie contro casse:** con le casse del PC lo stereo si sente poco. Per questo K_VENTO è basso e il gioco non dipende dallo stereo.
4. **Costo:** due giri d'acqua e fino a quattro nodi in più. N1 lo misura.

## Cosa serve da Ale

Il via alla ricerca delle registrazioni e alla pagina d'ascolto (non toccano il gioco); poi il via al codice. A parte, solo se gli interessa: registrare la propria voce per le chiamate (d), quando ci sarà una voce sulle regole.
