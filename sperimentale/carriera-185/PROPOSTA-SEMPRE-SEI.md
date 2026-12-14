# La carta con le regole del 14 dicembre sera (voce 189)

*Scritta il 14 dicembre 2026, sera, prima di misurare. Regole: `docs/CARRIERA.md` §1-2, `docs/DECISIONI.md` (14 dic sera). Si cambia solo la simulazione (`corto.js`), dietro l'interruttore `sei`: senza, tutto resta come prima al bit. La pagina giocabile (`carta.js`) si allinea dopo, se i numeri reggono.*

## Cosa cambia nella simulazione (con `sei: 1`)

- **18 per barca**, te compreso; a ogni tappa 3 gruppi da 6 sorteggiati.
- **3 tappe** (finestre 3, 6, 9 dell'anno), **2 regate per tappa**; punti = posto nel gruppo in ogni regata; **uno scarto** sulle 6 regate; regata non corsa 7 punti.
- **Pari merito:** A8.1, A8.2, poi chi ha battuto l'altro in acqua (somma degli scontri diretti), poi sorteggio.
- **Finale** ai primi 6, 3 regate (come prima).
- **Regata extra:** al massimo una all'anno, nessuna d'obbligo (prima: «almeno una, al massimo due»); cade sempre nel giorno di una tappa e fa saltare **una regata** (la seconda), senza mollata. Porta e fortuna: premio ai primi 2 (`porta_premio` 2, prima 3). Compagno assente e sostituzione a metà stagione restano come prima (non sono regate extra).
- **Chi accetta** [ipotesi di Claude]: ogni regata extra ora costa una regata. Prudente, stabile, completista e derivista accettano tutto tranne la porta (prima rifiutavano solo ciò che cadeva su una tappa, cioè di fatto la porta); ambizioso e audace tutto; curioso le barche e i ruoli mai provati, e tutto tranne la porta; caso a metà.
- **6 anni** invece di 10.
- Fuori dalla misura: gratitudine dei favori, pesi del curriculum, Coach (la carta non li simula).

## Criteri (soglie scritte ora, attese nostre)

Semi: scelta su **1-200**, conferma su **6001-6200** (mai usati). Tre talenti, otto profili.

| # | Cosa | Soglia |
| --- | --- | --- |
| E1 | Senza `sei`, i numeri di prima | `taratura14.js` 1-200 e `controllo_carta.js` uguali a prima, al bit |
| E2 | Regate all'anno | mediana fra 6 e 10, massimo 10 |
| E3 | Il Gennaker si raggiunge in 6 anni | bravi che salgono (5 profili): almeno una stagione sul Gennaker entro il 6° anno ≥ 50%; una finale sul Gennaker ≥ 25% |
| E4 | Ogni barca giocabile come la Deriva | bravo col titolo nelle prime 3 stagioni su quella barca: Deriva 50-70%, Fiocco e Gennaker 40-75% (le soglie T1-T2 di prima; dove le carriere con 3 stagioni sono meno di 100 si riporta il numero senza giudicare) |
| E5 | Il medio non vince facile in alto | medio col titolo sul Gennaker nelle prime 3 stagioni lassù ≤ 25% (T3) |
| E6 | Il sorteggio decide poco | il 6° posto della finale deciso a sorte in ≤ 2% delle stagioni; si riporta anche quante volte è pari merito e quale passo lo scioglie |
| E7 | Regata extra | al massimo una all'anno in tutte le carriere (controllo: contate le stagioni con una); si riporta quanti anni ne hanno una e quante porte vanno bene |
| E8 | Lo scarto | si riporta quante volte lo scarto è la regata saltata per la regata extra |
| E9 | Affidabilità | carriere con 3 o più anni di fila sotto 70 ≤ 10% (K10) |
| E10 | Lo scarso resta giù | stagioni dello scarso sul Gennaker ≤ 10% (K4) |

Un criterio che non passa si riporta com'è; le soglie non si cambiano dopo.

## Esito (14 dicembre 2026, sera)

**E1 passa:** senza `sei` i numeri sono uguali al bit (`taratura14.js` 1-200, `corto.js` 1-100, `controllo_carta.js` 1-100: tutto passa come prima). Misuratore: `sei14.js`.

**Prima misura, rivali come prima** (`sei14-griglia-1-200.txt`, conferma `sei14-conferma-6001-6200.txt`): passano E2, E3, E6, E7, E9, E10; **E4 no**: un bravo vince il titolo nelle prime 3 stagioni su quella barca nel 48% dei casi in Deriva, nel 36-42% sul Fiocco, nel 30-33% sul Gennaker (prima 59/61/47). Con 18 barche invece di 16 la finale ai primi 6 è più difficile.

**Taratura (scelta di Claude, regola dei semi):** la manopola nuova `dm` abbassa la bravura media di tutti i rivali, su tutte le barche; provati −1, −2, −3, −4 sui semi 1-200 (`sei14-dm-*-1-200.txt`). Passano tutti; scelto **−3** (bravura media del mondo da 47 a 44): è il primo con margine su tutte e tre le barche (con −1 il Fiocco è a 44 contro 40, con −2 il Gennaker a 43). **Conferma su 6001-6200** (`sei14-dm-3-conferma-6001-6200.txt`):

| # | Esito | Numeri |
| --- | --- | --- |
| E2 | passa | regate all'anno: mediana 6, massimo 9 |
| E3 | passa | bravi che salgono: una stagione sul Gennaker 88,7% (primo anno lassù: mediana il 5°), una finale lassù 85,4%, un titolo lassù 33,2% |
| E4 | passa | titolo nelle prime 3 stagioni: Deriva 59%, Fiocco 59%, Gennaker 52% |
| E5 | non giudicato | medio col titolo sul Gennaker 27%, ma su 11 carriere sole (sotto 100) |
| E6 | passa | 6° e 7° a pari punti nel 33% delle stagioni; li separa A8.1 (83%) o A8.2 (17%); scontri diretti mai, sorteggio 0 volte su 28 800 |
| E7 | passa | al massimo una regata extra all'anno; anni con una 61,5%; porte andate bene (1°-2°) 33,7% |
| E8 | informazione | lo scarto del giocatore è la regata saltata nel 61% delle stagioni |
| E9 | passa | 0% di carriere con 3 anni sotto 70 di affidabilità |
| E10 | passa | scarso sul Gennaker 0,5% delle stagioni |

**Cose da sapere:**
- **Le regate all'anno sono al massimo 9, non 10:** la regata extra prende il posto di una regata di tappa. Senza finale: 6; con la finale: 9.
- **Il medio vince di più in Deriva:** titolo almeno una volta in 6 anni nel 30% delle carriere (prima della taratura 13%); sul Fiocco 9%, sul Gennaker 0,6%. È l'effetto dei rivali più deboli; il controllo di prima (K3: medio in finale sul Fiocco ≥ 20%, titolo sul Gennaker ≤ 10%) resta rispettato (42% e 0,6%).
- **Revisione indipendente (14 dic sera), punti accettati:** (1) **E9 non è confrontabile** col 10,5% di prima: con 6 anni invece di 10 tre anni di fila sotto 70 sono molto più difficili; E2 non poteva fallire sotto 6 per costruzione, E6 è quasi vuoto perché A8.2 scioglie sempre: «tutto passa» è una conferma più debole di come suona. (2) **Il criterio «margine su tutte e tre le barche»** con cui ho scelto −3 fra −1…−4 (che passavano tutti) non era scritto prima; i semi di conferma erano già stati usati una volta con `dm` 0 (stesso esito di 1-200, non hanno guidato la scelta). (3) Le soglie e l'esito sono entrati nello stesso commit: il repo non prova che le soglie fossero scritte prima. (4) Con la taratura un bravo che sale vince il titolo sul Gennaker nel 33% delle carriere: il «titolo del Gennaker raro» del 13 dic è superato dalla decisione del 14 dic (ogni barca giocabile come la Deriva).
- **Gli scontri diretti non servono mai** come spareggio: A8.2 separa sempre prima. Tolti il 14 dic sera (Ale: come propone Claude); conferma rifatta dopo, uguale al bit (`sei14-dm-3-conferma-6001-6200.txt`). Il sorteggio è servito 1 volta su 28 800 stagioni senza taratura, 0 con.
- **La pagina giocabile (`carta.js`, `carta.html`) resta con le regole di prima** (Ale, 14 dic sera: «giocare così non dà il senso del gioco vero»).
