# Simulazione d'insieme della carriera (27 dicembre 2026, chiesta da Ale: «che tenga conto un po' di tutto»)

`simula.js`: la stessa persona corre 3 carriere da 4 stagioni, con le regate, le offerte, la regata extra che fa saltare una regata, gli effetti delle 25 storie e i rivali che crescono dopo ogni titolo. Bravo e medio; tre modi di scegliere la barca (insegue i titoli, sale, a caso); quattro modi di rispondere alle proposte (sempre sì, sempre no, metà e metà, solo se è gratis).

## Criteri (scritti prima dei risultati)

| | Cosa | Soglia nostra |
| --- | --- | --- |
| G1 | storie già viste nella 3ª carriera | al massimo 10% |
| G2 | ogni storia esce, in 3 carriere, almeno al bravo o al medio | almeno 5% |
| G3 | dire sempre sì o sempre no non è la risposta giusta per tutti: finali e titoli | differenza al massimo 25% |
| G4 | la regata saltata costa la finale | 5-25% delle volte |
| G5 | la regatina «facile» del Maestro si vince | 40-80% |
| G6 | tre carriere con percorsi diversi | almeno 90% |
| G7 | tutti e tre i titoli dopo 3 carriere, per chi li insegue | bravo 20-60%, medio almeno 1% |
| G8 | terza carriera dal Gennaker, chi punta in alto | 20-80% |
| G9 | inverni con almeno 2 offerte diverse; regate a stagione | almeno 80%; al massimo 10 |

## Esito (conferma su semi 5001-5300, mai guardati; 7200 giocatori, 86 400 stagioni)

Taratura scelta sui semi 1-150: rivali **+5 per titolo** vinto nella carriera (provati 0, 2, 3, 4, 5), rivali della regatina a 38 (provati 36 e 38; un rivale normale vale 44). Con +2, la prima stesura, G7 non passava: il bravo aveva tutti i titoli nell'83% dei casi. Uscita intera: `conferma-5001-5300.txt`.

| | Bravo | Medio | |
| --- | --- | --- | --- |
| G1 già viste nella 3ª carriera | 1% | 1% | passa |
| G2 la storia più rara | 9% (stagione nera) | 14% (regata inattesa) | passa |
| G3 finali: sempre sì / sempre no | 82% / 87% | 59% / 65% | passa |
| G3 titoli a carriera: sempre sì / sempre no | 0,95 / 0,97 | 0,27 / 0,30 | passa |
| G4 la regata saltata costa la finale | 9% | 15% | passa |
| G5 regatina del Maestro vinta | 77% | 44% | passa |
| G6 percorsi diversi: insegue i titoli / sale / a caso | 95 / 97 / **89%** | 97 / 99 / **80%** | passa solo per chi sceglie |
| G7 tutti i titoli dopo 1 / 2 / 3 carriere | 3 / 33 / 55% | 0 / 0 / 1% | passa; il medio è al limite |
| G8 terza carriera dal Gennaker | 74% | 78% | passa, vicino al limite |
| G9 inverni con almeno 2 offerte diverse | 88% | **77%** | il medio non passa |
| G9 regate a stagione, massimo | 10 | 10 | passa |

## Cosa non regge (e nessun criterio lo chiedeva)

1. **Le proposte durante la stagione finiscono.** Le storie che nascono prima di una tappa sono solo 6 (4, 5, 12, 13, 21, 23). Stagioni senza una di queste: 44-47% nella 1ª carriera, 60% nella 2ª, **80% nella 3ª**. D'inverno invece una storia c'è sempre.
2. **Le scelte pesano poco sul risultato.** Fra dire sempre sì e sempre no i titoli sono gli stessi. Cambia la strada: stagioni sul Gennaker 39% contro 33% (bravo), 36% contro 25% (medio). È equilibrato, ma il «prezzo» si sente poco.
3. **Il medio vince poco:** meno di un titolo ogni 3 carriere.

## Limiti

Talento, frequenze ed effetti delle storie sono ipotesi di Claude. Il giocatore simulato non impara, se non con l'esperienza del modello. Non misura se una storia piace. Flotta da 18 in gruppi da 6: con 24 barche (voce 221) va rifatta.

## Seconda prova: con le sei storie durante la stagione (26-31)

Criterio scritto prima: **G10**, stagioni senza una storia in corsa nella 3ª carriera al massimo 55%. Il minimo possibile è 40%, perché una proposta arriva in 6 stagioni su 10 [ipotesi]. In più **G11**: accettare il favore sporco non deve convenire. Il favore scoperto (35% [ipotesi]) è una squalifica non scartabile. Gli altri criteri restano.

### Esito (conferma su semi 5301-5600, mai guardati; `conferma-5301-5600.txt`)

- **G10 passa:** stagioni senza storia in corsa 40 / 41 / 43% nelle tre carriere (prima 44 / 61 / 80%), uguale per bravo e medio. Le storie già viste restano all'1%.
- **G11 passa:** barare non conviene. Finale quest'anno 72% contro 88% di chi rifiuta (bravo), 47% contro 61% (medio); barca sopra l'anno dopo 28% contro 38% e 28% contro 29%. Sui semi 1-150 il medio che accettava saliva più spesso (33% contro 21%): non si è ripetuto, ma con 370 casi per gruppo il conto resta grossolano. Provate anche 50% e 65% di essere scoperti: si tiene 35%.
- **Ancora non passano:** il medio con almeno 2 offerte diverse (75%, soglia 80%) e i percorsi di chi sceglie a caso (89% e 77%, soglia 90%).
- **Le scelte pesano ancora poco sui titoli** (sempre sì 0,95 e 0,27; sempre no 0,95 e 0,29): le storie nuove non hanno cambiato questo.

## Terza prova: «sei scarso, hai offerte scarse» (Ale, 27 dic)

In Deriva, se dopo l'inverno c'è una sola offerta, ne arriva una seconda: prodiere sul Fiocco con un timoniere fra gli ultimi (forza 34, un rivale normale 44 [ipotesi]). Criteri scritti prima: **G9** almeno 80% anche per il medio; **G12** non è una scorciatoia: con la squadra debole meno finali della media, e le stagioni sul Gennaker del medio salgono al massimo di 5 punti. Chi insegue i titoli non la prende.

**Esito (conferma su semi 5601-5900, mai guardati; `conferma-5601-5900.txt`): tutti i criteri passano.**

- **G9:** inverni con almeno 2 offerte diverse dal 75 al 95% (medio), dall'85 al 96% (bravo).
- **G12:** con la squadra debole il medio va in finale nell'8% delle stagioni (74-79% la media di chi insegue i titoli nelle carriere 2-3, 37% nella prima) e chiude fra gli ultimi 6 nel 43%. Stagioni sul Gennaker dal 30 al 33%.
- **Al limite:** G8 del medio 80% (soglia 80) e G6 di chi sceglie a caso 90% (soglia 90).

## Quante carriere regge (27 dic, semi 5601-5800, stesse regole, 5 carriere di fila)

| | 1ª | 2ª | 3ª | 4ª | 5ª |
| --- | --- | --- | --- | --- | --- |
| Storie già viste, bravo / medio | 0 / 0% | 0 / 0% | 1 / 1% | 8 / 9% | 31 / 32% |
| Stagioni senza una storia in corsa, bravo / medio | 40 / 40% | 40 / 40% | 43 / 41% | 56 / 57% | 75 / 75% |
| Tutti e tre i titoli, chi li insegue, bravo / medio | 2 / 0% | 33 / 1% | 56 / 1% | 69 / 2% | 78 / 3% |

Regge bene fino alla terza; nella quarta comincia a svuotarsi, nella quinta si ripete. Ale: finisce alla terza.
