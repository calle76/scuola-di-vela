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

## Esito (29 novembre 2026 sera)

Dodici mutanti in `sperimentale/mutanti/m01-m12` (una o due righe di `js/regate.js` ciascuno), lanciati col giro dei collaudi con la patch (voce 110), **veloce**, Chromium e Firefox (giri 46285466525-46285501457). **Cambio dichiarato:** banco e regate del giro «Misura» non sono stati lanciati; solo i collaudi. Il rumore da togliere: `collaudo_invarianti` era rosso anche sul gioco com'è per il criterio V2 sbagliato (corretto dopo), e i collaudi dei suoni cadono a volte da soli. Qui sotto, per ogni mutante, i collaudi che lo vedono **per quello che controllano** e, a parte, i soli confronti al bit (`coach`, `storico_rivali`: vedono qualunque cambio delle regate, non dicono cosa è rotto).

| Mutante | Lo vedono | Solo confronti al bit? |
| --- | --- | --- |
| m01 regola 10 rovesciata | `regole`, `regole_15_16`, `contatto_senza_colpa`, `avversari_deriva`, `freccia`, `partenze`, `giri_avversari`, `storico_frase`, invarianti I1 | no |
| m02 regola 16 spenta | `regole_15_16`, `avversari_deriva`, `giri_avversari` (Chromium), invarianti I1 (1 riga) | no |
| m03 43.1(a) spenta | **solo `coach` e `storico_rivali`** (più `timone2` in Firefox, che non c'entra) | **sì: cieco** ai controlli della regola |
| m04 contatto senza fine | `regola21`, `regole_15_16`, `freccia`, `giri`, `deriva_superata` (Firefox) | no |
| m05 stacco 10 cm | `contatto_vero` (Firefox), `contatto_senza_colpa`, `giri`, `giri_avversari`, `regole_15_16`, `freccia`, `moviola`, `partenze`, `storico_frase`, invarianti I1 | no |
| m06 i rivali non cedono | `avversari_deriva`, `regole_15_16`, `freccia`, `giri_avversari`, `storico_frase` | no |
| m07 scansa dalla parte sbagliata | `regole_15_16`, `freccia`, `partenze` e `giri_avversari` (Firefox) | no |
| m08 zona di 2 lunghezze | **nessuno nel giro veloce**; giro mirato `solo=regola18` con la patch (46300719192): `collaudo_regola18` rosso, casi C9, C12, C13 (chi deve lo spazio alla boa) | no, ma solo da un collaudo lungo, fuori dal giro veloce |
| m09 giro di penalità a 180° | `giri`, `storico_frase` | no |
| m10 anticipo non visto | `segnali`, `segnali_deriva`, `riquadro_bandiere`, `suoni`, `freccia`, `storico_frase` | no |
| m11 penalità di 5 s | `regole_15_16`, `freccia`, invarianti I2 (80 righe) | no |
| m12 semaforo verde a chi cede | `semaforo`, `regole_15_16` | no |

**U1:** 12 su 12 visti da almeno un collaudo (m08 solo da un collaudo lungo). **U2:** tabella qui sopra. **U3:** m03 (43.1(a)) è visto solo dai confronti al bit: serve un controllo che guardi la regola (il banco G2, criterio K1 della voce 105, non è nel giro dei collaudi): **voce 124**. **U4:** il gioco senza mutanti, nello stesso giro, ha solo i rossi noti (giro della 1.3.86).

**Lezione di metodo:** 12 giri interi in parallelo sono 96 lavori e tre ore di coda; d'ora in poi un mutante si prova sui collaudi che lo riguardano più un confronto al bit (`CLAUDE.md`, `METODO.md`).
