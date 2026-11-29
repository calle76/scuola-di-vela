# Voce 106: il secondo contatto fra le stesse due barche non conta

*Proposta (fermata 1), 29 novembre 2026, Opus. Nessun codice nel motore finché Ale non dà il via.*

## Cosa succede

Nella regata del 29/11 delle 9:30 (`registrazioni/regata-20261129-0930-intera.txt`, M5 e il commento di Ale):
1. A -2:31 Ale tocca la Rossa e prende la penalità (regola 11).
2. Le due barche restano vicine: i centri non vanno mai oltre 4,4 m.
3. A -2:17 Ale, che sta passando la Rossa quasi ferma, la tocca di nuovo. I centri sono a 1,3 m. Il gioco non fa suono e non dà penalità.

**Perché** (`contacts`, `js/regate.js`, dalla 1.0.41): dopo un contatto la coppia resta «in contatto» finché i centri non si allontanano di più di 8 m. Fino ad allora ogni tocco conta come lo stesso contatto: gli scafi si spingono fuori, ma niente suono, penalità o colpa. Serviva a non dare tre penalità per un solo urto quando gli scafi si strusciano. Ma un tocco 14 s dopo, con un'altra manovra, è un altro contatto.

## Modello più semplice

Per ogni coppia «in contatto» il gioco ricorda anche **l'ultimo istante in cui gli scafi si toccavano**.
- Se gli scafi restano senza toccarsi per `T_NUOVO` secondi, il contatto finisce. Il tocco dopo è un contatto nuovo, con suono, colpa e penalità come il primo.
- Il resto non cambia: finché gli scafi si toccano si spingono fuori, e oltre 8 m il contatto finisce comunque.
- Un interruttore `V106` per le misure (false = come fino alla 1.3.84).

## Costante nuova (ipotesi nostra)

**`T_NUOVO`:** secondi senza toccarsi dopo i quali un tocco è un contatto nuovo.
- Scelta fra 2, 3 e 5 s sul gruppo di guardia, confermata su semi mai visti.
- Non ho una fonte numerica: il regolamento non dice quando un urto finisce. Scelgo il valore più piccolo che non rimette le penalità doppie negli strusci (N3).

## Nel banco (richiesta di Ale): famiglia F7, «tocco e ritocco»

Scene di 30 s nella regata dei salti, come le altre del banco.
- **Due barche con le stesse mure, quasi affiancate e convergenti di 3-10°**, una più veloce dell'altra. Si toccano, si separano, e la più veloce continua a stringere e tocca di nuovo.
- **Una barca è un rivale o il giocatore** (prua e velocità fisse, come in G1-G3).
- **Si misurano:** quanti tocchi ci sono (scafi sovrapposti, letti dal banco senza il conteggio del gioco), quanto tempo passa fra uno e l'altro, e quanti contatti conta il gioco.
- **Una variante «struscio»:** due barche parallele a meno di 0,3 m fra gli scafi, che si toccano di continuo. Qui il gioco deve contare un contatto solo.
- **Ripasso della scena di Ale:** le posizioni del file, da -2:32 a -2:10, passate nella funzione dei contatti, come per l'oss. 155.

## Criteri (soglie scritte adesso, prima di misurare)

| | criterio | soglia |
| --- | --- | --- |
| N1 | scena di Ale ripassata: il tocco di -2:17 conta come contatto | sì |
| N2 | F7: tocchi separati da più di `T_NUOVO` + 1 s, contati dal gioco | almeno 9 su 10 |
| N3 | F7 «struscio» e tocchi a meno di `T_NUOVO` s l'uno dall'altro: contatti in più | 0 |
| N4 | regate intere (900, giro «Misura»): contatti in tutto, colpa del pilota | non più del 10% in più che a interruttore spento |
| N5 | regate intere: coppie con due contatti a meno di 10 s (penalità «doppie») | non più di 1 ogni 100 regate |
| N6 | banco tappe 1 e 2 sui semi della voce 105: contatti delle famiglie di prima | non più del 10% in più |

Un controllo con 0 casi non conta come passato.

**Non-regressione:**
- `polare.js`, `raffiche_e_virate.js`, `impronta1b.js`.
- I collaudi dei contatti e delle penalità: `collaudo_giri`, `collaudo_regole_15_16`, `collaudo_semaforo`, `collaudo_regola18`, `collaudo_regola21`, `collaudo_coach`.
- Il giro completo a fine blocco.
- La Scuola cambia anche lei, perché la funzione dei contatti è la stessa. Quindi si misurano anche le regate della Scuola: contatti e penalità non più del 10% in più.

## Rischi

1. **Più penalità al giocatore nella mischia prima del via:** è giusto se i tocchi sono davvero due. Lo controllano N4 e N5.
2. **Più debiti di giri:** più rossi in `collaudo_giri` K1, già oltre soglia (4 su 30). Lo riporto.
3. **Confronti al bit:** i collaudi che confrontano le regate con una versione di prima cambiano dove c'era un secondo tocco. Si aggiorna il riferimento solo dopo aver guardato i casi.

## Cosa serve da Ale

Il via. Non c'è niente di gusto da scegliere.
