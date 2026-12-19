# Voce 201: filetti sulle due vele del Fiocco

Fermata 1, 19 dicembre 2026. Nessun codice del gioco toccato. Chiesta da Massimo (oss. 174), solo per la barca a due: la Deriva resta com'è.

## Cosa si vede oggi
Due filetti sulla randa, vicino all'albero. Il fiocco non ne ha: non si capisce se è regolato bene.

## Cosa si vedrebbe
- **Fiocco:** due filetti vicino allo strallo (5-10 cm dall'inferitura, Massimo), uno per lato.
  - Dritti tutti e due: regolato.
  - Si agita quello sopravento: fiocco troppo lasco, o prua troppo al vento. Si cazza o si poggia.
  - Si agita quello sottovento: troppo cazzato. Si lasca o si orza.
- **Randa:** un filetto in fondo alla vela, sulla balumina.
  - Scorre indietro dritto: l'aria esce pulita.
  - Sparisce dietro la vela, sottovento: randa troppo cazzata, in stallo.
  - Vicino al limite va e viene.
  - Troppo lasca: il filetto scorre lo stesso; lo dice la vela che sbatte vicino all'albero, come oggi.
- **In poppa e al lasco largo** i filetti spariscono dietro la vela ed è normale: nessun consiglio.

- **L'ordine dei consigli** (Massimo): di bolina e al traverso prima il fiocco, finché i filetti scorrono lisci, poi la randa. Di poppa vele larghe.

## Fonti
- Posizione e lettura: F66, F67 (riletta), F222 (OneSails: di bolina con vento medio il filetto alto scorre circa metà del tempo), F223 (US Sailing, fiocco). Massimo, oss. 174 e 177, dice lo stesso, anche per la poppa (turbolenza).
- Nessuna parla di 420 o 470: barche a vela in generale.

## Modello (il più semplice)
Solo disegno: la fisica non cambia.
- Fiocco: si guarda l'angolo fra vento apparente e fiocco. Nel gioco la spinta massima è a 19° (F214). **Ipotesi nostre:** sotto 12° si agita il sopravento, sopra 23° il sottovento, in mezzo dritti (l'automatico tiene 17°).
- Randa: stesso limite di stallo di oggi (27°). **Ipotesi nostra:** fra 22 e 27° il filetto va e viene, sempre più spesso nascosto.

## Criteri (soglie nostre, scritte prima)
- **B1:** col fiocco automatico, da 45 a 110° e da 6 a 14 nodi, i filetti del fiocco sono dritti in almeno il 95% dei casi.
- **B2:** fiocco a mano tutto cazzato a 90°: si agita il sottovento; tutto lascato a 45°: il sopravento. 100% dei casi.
- **B3:** randa tutta cazzata a 90°: filetto nascosto; regolata bene: visibile almeno metà del tempo.
- **B4:** Deriva identica, pixel per pixel nelle stesse condizioni.
- **B5:** il disegno costa al più 0,3 ms in più a fotogramma.

## Rischi
- Filetti troppo piccoli da leggere: si guarda a schermo, e lo dicono Ale e Massimo giocando.
- I consigli scritti parlano di «filetto sopravento» della randa: per la barca a due vanno riscritti per le due vele.

## Dopo
Base e cunningham (voce 202): una regolazione alla volta.

## Esito (1.4.55, 19 dicembre 2026)
Soglie non cambiate. Chromium e Firefox.
- **B1 passa:** filetti del fiocco dritti il 100% del tempo in 278 casi (soglia 95%); altri 2 sono scuffiati in raffica e non contano.
- **B2 passa:** 100%, sui due bordi. **B3 passa:** randa tutta cazzata, filetto sempre nascosto; regolata, sempre visibile; a 24,5° il 50% del tempo.
- **B4 passa:** 72 immagini su 72. **B5 passa:** +0,08 ms in Firefox, -0,10 in Chromium, cioè niente di misurabile.
- **In più:** il consiglio «cazzando un po' la randa» esce solo quando fa guadagnare (247 casi, nessun peggioramento oltre 0,02 nodi). Due giri di revisione indipendente; i due difetti trovati altrove (Deriva, farfalla a 150°) sono corretti nella 1.4.56.
- **Non misurato:** se a schermo si leggono bene allo zoom normale. Lo dicono Ale e Massimo giocando.
