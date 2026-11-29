# Voce 115: i mutanti (errori finti) per controllare i controlli

*Proposta, fermata 1 (29 novembre 2026). Nessuna riga di codice nel gioco finché Ale non dà il via. Idea presa da Project Origin (`FASE_6_REGIME_ORO_NUOVO.md` §7: quattordici mutanti del motore, nessuno cieco).*

## Perché

Il banco, i collaudi e le regate col seme dicono «tutto bene» quando non trovano difetti. Ma non sappiamo se **saprebbero** trovarli: un controllo che non guarda il punto giusto è verde lo stesso. È la nostra regola «il metro non deve dipendere da ciò che si misura», portata fino in fondo.

Il metodo dei professionisti si chiama «mutation testing»: si rompe il gioco apposta, con un errore piccolo e plausibile (un **mutante**), e si guarda se almeno un controllo diventa rosso. Se nessuno se ne accorge, quel pezzo del gioco non è sorvegliato e serve un controllo nuovo.

## Modello più semplice

Ogni mutante è una **patch piccola** in `sperimentale/mutanti/`, di una o due righe. Si lancia col giro «Misura» come una variante qualsiasi, con le misure salvate della versione (voce 109): costa solo la metà «patch». Lo stesso vale per i collaudi, quando ci sarà la voce 110.

**Mutanti di partenza** (12, scelti da Claude fra le regole e le guide più toccate in novembre):

| # | Errore finto | Chi dovrebbe accorgersene |
| --- | --- | --- |
| M1 | La giuria dà la colpa della regola 10 a chi ha la precedenza | banco F1, G2; `collaudo_regole_15_16` |
| M2 | Regola 16 spenta | banco F1 (c2), `collaudo_semaforo` |
| M3 | 43.1(a) spenta (`V105B` false) | banco G2 (K1) |
| M4 | Un contatto non finisce mai (prima della 1.0.41) | banco F7, regate (N4) |
| M5 | `D_STACCO` 0,1 m (un contatto per ogni spinta) | banco F7 (N3) |
| M6 | I rivali non cedono mai | banco F1-F2 (chi doveva cedere), regate (contatti) |
| M7 | Chi cede poggia dalla parte sbagliata | banco F1, F3 |
| M8 | Zona della boa di 2 lunghezze invece di 3 | banco F5, `collaudo_regola18` |
| M9 | Il giro di penalità vale anche se fatto a metà (180°) | `collaudo_giri` |
| M10 | Partenza anticipata non vista | `collaudo_regola21`, regate (fuori linea) |
| M11 | Penalità di 5 s invece di 15 nella Scuola | regate col seme della Scuola (R3) |
| M12 | Il semaforo mostra verde a chi deve cedere | `collaudo_semaforo` |

## Criteri (soglie nostre, scritte adesso)

| # | Cosa | Soglia |
| --- | --- | --- |
| U1 | Ogni mutante fa diventare rosso almeno un controllo (criterio del banco, collaudo o regate) | 12 su 12 |
| U2 | Per ogni mutante si scrive **quali** controlli l'hanno visto, come la tabella di Origin | tutti |
| U3 | Un mutante «cieco» non si nasconde: diventa una voce nuova (un controllo che lo veda), non un cambio di soglia | — |
| U4 | Il gioco senza mutanti resta verde negli stessi controlli (altrimenti il rosso non dice niente) | sì |

## Cosa ne resta dopo

L'elenco dei mutanti diventa parte del **banco completo** (voce 102): a ogni versione nuova, o con una barca nuova, si rilanciano anche i mutanti per sapere che il banco vede ancora quello che deve vedere. È la regola di Origin «un ramo che gira non è un ramo che l'oro vede».

## Rischi

1. **Mutanti troppo grossi** («i rivali spariscono») li vede chiunque e non insegnano niente: vanno scelti piccoli e plausibili, come difetti veri.
2. **Collaudi lunghi:** finché non c'è la 110, i collaudi coi mutanti girano sul PC. Si parte da quelli che vanno nel giro «Misura» (banco e regate).
3. **Tempo:** stima una giornata per i 12 mutanti e la tabella (regola del tempo massimo, `METODO.md`).

## Cosa serve da Ale

Il via; se vuole, mutanti da aggiungere fra i difetti visti giocando.
