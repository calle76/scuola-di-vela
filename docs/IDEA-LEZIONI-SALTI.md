# Idea: più lezioni sui salti di vento (voce 136)

*Idea di Ale, 30 novembre 2026. **Resta un'idea**, non è una proposta. Se partisse sarebbe un **fork** (Ale): una cosa a parte, staccata dal gioco, che dal gioco prende solo quello che serve (motore, vento, pannello).*

## La domanda di Ale

Ale sente l'«effetto orziera», Lucio sente lo scarso. Il vento cambia sempre in regata? Bisogna cambiare mure sempre o valutare? E se si valuta, senza aiuti, cosa si guarda sul pannello? Se la simulazione regge e gli strumenti ci sono: più lezioni, scenari da capire e spiegazioni su questa cosa fondamentale.

## Cosa fa oggi il gioco (letto nel codice il 30 nov, 1.3.93)

- Tutte le regate del torneo hanno salti (`regate.js`, `rc.shifts`): 2 su 3 **oscillanti**, 1 su 3 **persistenti** (`SALTI2`, `js/motore.js`).
- Oscillante: ±12-15° attorno al medio, da un estremo all'altro in 60-75 s (giro intero circa 2,5 min; periodo accorciato apposta rispetto al mare, dichiarato).
- Persistente: 3-6° al minuto dalla stessa parte, fino a 25°, più un'oscillazione di 3-5°; parte al via.
- Raffiche: piccolo spostamento di direzione ciascuna, più un ondeggiamento continuo di circa ±4° (`ventoDa`, `js/gioco.js`).
- In una bolina del torneo: 2-3 mezze oscillazioni, scarti fino a 25-30° fra scarso e buono.
- Lezione 11 (`js/contenuti.js`): regole opposte per oscillante (vira sugli scarsi) e persistente (non virare, vai verso il salto), vicino alla boa come persistente (fonte F41); Prua media, Rilevamento, Coach.
- Da verificare: se il gioco riproduce l'«orziera» sul buono (più angolo col vento, più sbandamento). Non misurato.

## Idea in due pezzi

1. **Misura prima** (giro «Misura» su GitHub): il pilota corre centinaia di boline del torneo in tre modi (vira sugli scarsi; non vira prima della layline; vira a caso) nei due tipi di vento; quanti secondi vale ogni modo. Risponde con i numeri a «serve davvero virare?».
2. **Lezioni e scenari brevi:** «che vento è?» (2 minuti di Prua, scegli oscillante o persistente); vira sullo scarso col punteggio dei secondi guadagnati; stesso vento corso due volte, virando e no, col fantasma della prima prova; il persistente che sembra un'oscillazione lunga; l'ultimo salto vicino alla boa; lo scarso dentro una raffica. Ognuna con spiegazione e fonte.

## Fonti lette (30 novembre)

Cornice per le lezioni: i tre tipi di lato di S. H. Walker riportati dalla dispensa Snipe (F161): oscillante, un lato chiaramente favorito, nessuno dei due. Dellenbaugh (F160): annotare la prua minima e massima su ogni mura, guardare gli angoli delle barche più avanti, l'acqua scura per la pressione; rischio e guadagno (tante mosse sicure invece di una scommessa sugli angoli).

