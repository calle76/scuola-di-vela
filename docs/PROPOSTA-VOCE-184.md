# Proposta: i rivali scelgono il lato anche nella seconda bolina (voce 184, fermata 1)

Scritta il 13 dicembre 2026 (Opus), su richiesta di Ale («vai con la proposta degli avversari che scelgono il campo solo nella prima bolina»). **Solo proposta: il codice non cambia.** L'ho trovata cercando le condizioni sul numero del lato dopo il difetto della layline nel secondo giro (1.4.37).

## Com'è oggi (letto nel codice, 1.4.37)

- **Il lato forte** (voce 178, nel gioco dalla 1.4.30): solo nelle regate leggere (vento fino a 8,5 nodi), a ogni regata si sorteggia un lato del campo, sinistro o destro, con più raffiche e meno cali (`campo.lato`, `js/gioco.js`). Resta lo stesso per tutta la regata. (La tinta più scura della voce 182 non è entrata: Ale, 12 dicembre, `DECISIONI.md`.)
- **La prima bolina** (`latoScelta`, `js/regate.js`): al primo bordo il rivale «indovina» il lato forte con probabilità 55% (principianti) o 75% (esperti), ipotesi nostre del §22 di `PROPOSTA-VENTO-SUL-CAMPO.md`. Se il bordo va da quella parte lo tiene di più (1,5 volte il bordo più lungo), altrimenti vira presto. Poi segna `latoFatto` e non sceglie più.
- **La seconda bolina** (lato 4, solo nelle regate col cancello, 1.4.34): la condizione è `b.leg === 1`, quindi **nessuna scelta**. Il rivale fa i bordi come in una regata senza lato forte: vira quando il bordo ha raggiunto la sua lunghezza sorteggiata, quando lo chiede una regola o una barca sulla strada, o per uscire dal cono d'ombra. La guarda sui cali (`CALI_RIV`) è spenta.
- **Perché è così:** la scelta del lato è entrata il 12 dicembre (1.4.30), un giorno prima del cancello (1.4.34, 13 dicembre), quando le regate avevano una bolina sola. Non è una scelta di Ale, è rimasto indietro come la layline.

## Il modello (il più semplice)

**A (consigliato): la stessa scelta anche al primo bordo del lato 4.** Stessa funzione, stesse probabilità (55% / 75%), stesso lato forte del primo giro. Nessuna costante nuova. In codice: la condizione diventa «lato 1, oppure lato 4 col cancello», e la scelta si segna per lato e non una volta sola.

**B (solo idea, non da fare ora): il rivale si ricorda del primo giro.** Un velista che ha visto il lato forte nella prima bolina lo sa meglio nella seconda. Servirebbe una probabilità nuova senza fonte; è materia della voce 82 (rivali che imparano), e lì va.

**Perché le stesse probabilità nei due giri:** la stessa persona guarda la stessa acqua. Se nel secondo giro fosse più brava, sarebbe una scelta nuova (B).

## Criteri (attese nostre, scritte prima)

Regate intere del torneo lungo col cancello, vento 6-8 nodi (lato acceso), pilota dei collaudi: lo strumento `sperimentale/voce-178/misura_intere_leggero.py`, con il tetto delle regate a 2100 s (oggi 1500: le regate col cancello durano 17-18 minuti). Giro «Misura» su GitHub, semi di guardia 18401-18700 per la misura e 18701-19000 per la conferma, mai guardati.

| | Criterio | Soglia | Perché |
|---|---|---|---|
| N0 | Interruttore spento | gioco identico al bit (`impronta1b.js`, `polare.js`, `raffiche_e_virate.js` e 3 regate intere) | non-regressione |
| N1 | Regate non leggere (sopra 8,5 nodi) | identiche al bit con l'interruttore acceso, su 30 semi | il lato forte lì non c'è |
| L1 | **I rivali vanno davvero verso il lato forte nella seconda bolina** | quota del tempo del lato 4 passata dai rivali nella metà forte: almeno 5 punti sopra oggi | il metro deve vedere la scelta; se è uguale a oggi, la modifica non fa niente |
| L2 | Le due boline si somigliano | la quota del lato 4 entro ±5 punti da quella del lato 1 con la patch | stessa persona, stessa acqua |
| R1 | Gli esperti non diventano più facili né impossibili | distacco medio del pilota dagli esperti entro ±10% di oggi | come la 178 |
| C8 | Fra rivali uguali vince ancora il più forte | regate vinte dal più forte non più di 10 punti sotto oggi | come la 178 |
| W3 | Regate pulite | contatti e non arrivati non oltre +5% (oggi), contatti al cancello e alla boa di bolina contati a parte | nel secondo giro le barche arrivano alla boa da direzioni nuove |
| C9 | Calcolo | non oltre +10% | come sempre |

**Lettura scritta prima.** Se L1 non passa, la modifica non entra: vuol dire che nel secondo giro i bordi sono già decisi da altro (cono d'ombra, regole, barche vicine). Se passa L1 e non W3, si riporta e decide Ale.

## Rischi

- **Più barche dalla stessa parte** nel secondo giro, quindi più incroci e contatti alla boa di bolina: lo guarda W3.
- **Il pilota dei collaudi non sceglie il lato:** R1 lo confronta con rivali più bravi di prima. Se il distacco cresce di poco, va bene: è la voce che lo vuole.
- Dentro la guida dei rivali c'è la 114 (macchina a stati) ancora aperta: questa modifica tocca una sola riga e non ne cambia la struttura.
- **Collaudi da spostare:** dopo un cambio della guida i confronti al bit (coach, storico_rivali, regole_15_16, regola18, freccia) passano alla versione nuova, ma solo se cambiano le regate leggere: quei collaudi usano 10-12 nodi, quindi probabilmente non cambiano (N1 lo dice).

## Costo

Codice piccolo (due righe in `js/regate.js` più l'interruttore per le misure). Misura: un giro «Misura» di 600 regate intere più la conferma, circa mezz'ora su GitHub. Mod.: Opus (guida dei rivali).

## Cosa serve da Ale

Il via ad A (misura sul banco, poi nel gioco se i criteri passano).
