# Voce 181: suoni stereo e suoni nuovi (proposta, fermata 1; 12 dicembre 2026, Opus)

**Richiesta di Ale (12 dic, `DECISIONI.md`):** suoni stereo (il vento dal suo lato, i rivali vicini, il gabbiano che passa) e altri suoni a scelta di Claude. La fisica non si tocca; tocca solo `js/suoni.js` più una riga nelle impostazioni.

## Da dove si parte (1.4.32)

- Tutti i suoni sono al centro, tranne i gabbiani, che hanno una posizione a caso fissa per tutto il verso (`sGabbiano`, pan fra −0,8 e +0,8).
- Il vento registrato è un giro unico (`sAmb.vento`) e il suo volume segue il vento apparente; i rivali non fanno nessun suono.
- I suoni non chiamano la simulazione e non usano `Math.random`: le regate a seme fisso restano identiche con i suoni accesi o spenti.

## Il modello più semplice

**(a) Il vento dal suo lato.** Uno *StereoPannerNode* dopo il giro del vento, con pan = `K_VENTO · sin(awa)` (awa = angolo del vento apparente sulla barca, + da dritta: vento da dritta, più forte a destra). Il riferimento è **la barca**, non lo schermo: chi gioca è il timoniere. Con «prua in alto» (la vista di partenza) barca e schermo coincidono; con «nord in alto» e la barca diretta a sud, il vento da dritta si sente comunque a destra. Il pannello stereo tiene costante la potenza (specifica Web Audio): il volume totale non cambia, cambia solo la ripartizione.

**(b) I rivali vicini.** Per i due rivali più vicini entro `D_RIV`: (1) **l'acqua sullo scafo**, un secondo giro della stessa registrazione dell'acqua (F43, CC0), partito da un punto diverso, con volume che cresce con la velocità del rivale e cala con la distanza; (2) **la vela che sbatte**, gli stessi colpi registrati del giocatore (F42, CC0) quando la vela del rivale sbatte (stessa prova del giocatore: vento apparente dentro l'angolo morto). Pan = `K_RIV · sin(rilevamento del rivale rispetto alla prua del giocatore)`. Solo destra e sinistra: davanti e dietro non si distinguono (lo stereo non lo permette).

**(c) Il gabbiano che passa.** Lo stesso verso di oggi, con il pan che scorre in modo lineare da un lato all'altro (da ±0,8 a ∓0,8) mentre dura il ritaglio.

**(e) Scelta di Claude: il contatto dal suo lato.** Il colpo di scafo contro scafo, e contro la boa, viene dal lato dove avviene (pan = `K_EVENTO · sin(rilevamento)`, più leggero perché è un segnale). La tromba resta al centro, perché è un segnale per tutti.

**(d) Le chiamate a voce: solo ricerca, nessun codice in questa voce.** Le regole prevedono alcune chiamate (protesta, 61.1(a); spazio per virare a un ostacolo, 20.1), ma oggi il gioco non ha né protesta né regola 20, quindi non ci sono momenti a cui legarle. In più servono le parole italiane da una fonte scritta (il nostro principio sui termini) e registrazioni a licenza libera: voci che gridano in italiano a licenza CC0 sono rare. **Proposta:** se Ale o Lucio registrano le chiamate con la propria voce, il problema della licenza sparisce; prima però le parole vanno trovate scritte nel testo italiano del regolamento o in un manuale con autore. Si riapre con la voce sulle regole, se ce ne sarà una.

**Interruttore:** una riga nelle impostazioni, «Suoni stereo» (acceso di partenza), come gli aiuti. Spento = suoni identici alla 1.4.32.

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

- **S1 vento dal suo lato:** awa +60° → banda del vento più forte a destra di almeno 3 dB; awa −60° → a sinistra di almeno 3 dB; awa 0° e 180° → differenza sotto 1 dB.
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

Il via. A parte, solo se gli interessa: registrare la propria voce per le chiamate (d), quando ci sarà una voce sulle regole.
