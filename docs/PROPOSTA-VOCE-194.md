# Voce 194 — Il velista si muove come a bordo (proposta, 15 dicembre 2026)

Ale: «si potrebbe migliorare il comportamento del velista? fargli fare più movimenti in modo da renderlo più simile a ciò che accade sulla barca?». **Fermata 1: niente codice.** Solo disegno: la barca va esattamente come prima.

## Oggi

Il velista (`js/disegno.js`, «timoniere seduto sopravento») sta sempre nello stesso punto, si sporge più o meno col vento e tiene la barra. In virata e strambata il boma attraversa piano, **lui salta dall'altra parte in un fotogramma**. In scuffia è un cerchietto.

## Cosa succede davvero

| Momento | Cosa fa | Fonte |
| --- | --- | --- |
| Virata | Passa quando la barca è con la prua al vento; prima sposta il peso indietro, poi si abbassa sotto il boma girandosi di lato. Con poco vento aspetta di più (la barca sbanda e poi la raddrizza), con tanto vento passa subito | F217 |
| Mani | Passa tenendo barra e scotta nelle stesse mani: arriva con la barra dietro la schiena, e le scambia **dopo**, a barca piatta | F217, F218 |
| Bolina, poco vento (sotto 8 nodi) | Seduto sul bordo, busto dentro | F219 (riassunto) |
| Bolina, vento medio | Fuori col busto; dritto nei cali, disteso nelle raffiche. Misurato su un atleta: busto inclinato in media di 43°, quasi sempre fra 35° e 55° | F219 |
| Poppa | Più avanti possibile, girato in avanti con poco vento; spesso tiene la scotta direttamente dal boma | F219 (riassunto) |

## Proposta, in tre pezzi

1. **Il passaggio da un lato all'altro** (il più visibile): quando il boma cambia lato il velista arretra un poco, si abbassa e attraversa in circa 1,2 s; arriva con la barra dietro la schiena e dopo circa mezzo secondo scambia le mani. Con poco vento parte più tardi, con tanto subito.
2. **Dove sta seduto:** con poco vento busto dentro e un po' più avanti; in poppa avanti e girato verso prua; col vento forte disteso. Nelle raffiche si distende e nei cali si raccoglie (lo fa già la fisica, oggi si vede poco).
3. **La scuffia:** al posto del cerchietto, una persona che nuota alla deriva, ci sale e rientra mentre la barca si raddrizza. Qui manca ancora una fonte: si cerca prima di farlo.

Vale per tutte le barche, rivali compresi, e per la moviola.

**Nel codice:** la posizione del velista è un dato del solo disegno (lato, avanti/indietro, mani), che insegue quella giusta nel tempo; non entra in `S` né nelle registrazioni. Se il tempo salta (moviola, ripresa dopo la pausa) va subito al posto giusto.

## Criteri (soglie nostre, scritte prima)

- **M1:** su 20 virate e 20 strambate col pilota, a 6, 10 e 14 nodi, il passaggio dura fra 0,8 e 2,0 s e la testa non si sposta mai più di 15 cm fra due fotogrammi a 60 al secondo. Oggi deve risultare FALLITO (controprova).
- **M2:** la barra è sempre in una mano; lo scambio avviene dopo l'arrivo sul lato nuovo.
- **M3:** regate identiche al bit con e senza il disegno nuovo (20 semi).
- **M4:** con 6 barche il disegno costa al più 0,3 ms in più a fotogramma, in Chromium e in Firefox (a Lucio non deve scattare).
- **M5:** a 6 nodi di bolina la testa resta dentro lo scafo o sul bordo; a 14 nodi sta fuori.
- **Gusto:** lo giudica Ale guardando una virata prima e dopo.

## Ipotesi nostre

1,2 s di passaggio, 0,5 s per lo scambio delle mani, quanto arretra e si abbassa: **nessuna fonte dà i secondi**. Si possono misurare da un video di virate in ILCA: se non ci riesco io, chiedo ad Ale di contarli.

## Rischi

La barca a schermo è piccola: i gesti minuti (le mani) potrebbero non vedersi. Per questo il pezzo 1 viene per primo e da solo, e si guarda prima di fare gli altri.

## Pezzo 1: via di Ale il 15 dicembre 2026, scritto ma NON ancora pubblicato

Patch della 1.4.43: `sperimentale/voce-194/v1443.patch` (anche nei file di lavoro, non committata). Collaudo `tests/collaudo_velista.py`, Chromium: M1 e M2 passano a 6 e 10 nodi (passaggio fra 0,82 e 1,72 s, testa al più 4,3 cm, 111 scambi di mani tutti dopo l'arrivo). Guardati i fotogrammi ingranditi di una virata e di una strambata: movimento leggibile. **Mancano:** 14 nodi, controprova, M3 (al bit), M4 (tempo), M6 (senza `#collaudo`), Firefox: giro GitHub lanciato a fine sessione. Se è verde: completare «Misurato» nel CHANGELOG, commit, tag, push.

## Pezzo 2: dove sta seduto (via di Ale, 18 dicembre 2026: «l'animazione per ora va bene; quando sarà completa in tutti i movimenti la miglioreremo nei particolari»)

**Cosa:** il posto del velista insegue, in circa 1 s, quello giusto per vento e andatura (F219, solo dal riassunto: è un'indicazione, non una misura):
- **avanti e indietro:** di bolina come oggi; dal traverso alla poppa si sposta avanti fino a 35 cm (in poppa «più avanti possibile»);
- **col vento leggero** (sotto 8 nodi veri, del tutto sotto 6) e senza bisogno di sporgersi, il busto sta **dentro** la barca: spalle 15 cm all'interno del bordo invece che fuori;
- **sporgersi:** resta quello della fisica (`S.hike`), che già si distende nelle raffiche e si raccoglie nei cali.
Numeri (35 cm, 15 cm, 1 s, le soglie di vento) **ipotesi nostre**. Solo disegno, come il pezzo 1.

**Criteri (scritti prima):**
- **M5** (già nella proposta): a 6 nodi di bolina la testa resta dentro lo scafo (|x| ≤ mezza larghezza dello scafo a quell'altezza − 5 cm; corretto prima del codice: con «+ 5 cm» passava già il pezzo 1, testa a 0,70 m contro un bordo a circa 0,66, e la controprova non avrebbe potuto cadere) in almeno il 95% dei fotogrammi senza manovra; a 14 nodi sta fuori in almeno il 95%.
- **M7:** in poppa (oltre 150° dal vento vero) i fianchi stanno almeno 25 cm più avanti che di bolina, a 6, 10 e 14 nodi.
- **M8:** il posto non salta: testa al più 15 cm fra due fotogrammi anche cambiando andatura (stessa soglia di M1), con M1-M4 e M6 ancora verdi.
- **Controprova:** col solo pezzo 1 (pezzo 2 spento) M5 a 6 nodi e M7 devono cadere.

## Pezzo 3: la scuffia (via di Ale, 18 dicembre 2026; fonte trovata: F220, solo dal riassunto della ricerca)

**Cosa dice la fonte:** si libera la scotta, si va in fretta alla deriva, ci si sale vicino allo scafo (non sulla punta), ci si sbilancia all'indietro tenendo il bordo; si entra mentre la barca torna su, oppure dopo, da poppa.
**Proposta (solo disegno, `drawCapsized`):** al posto del cerchietto, (1) appena scuffiata la persona è in acqua accanto al pozzetto e nuota fino alla deriva, disegnata come un rettangolo che esce dal fondo; (2) mentre la barca si raddrizza (i 10 s di oggi, `RADD2`) sta sulla deriva vicino allo scafo, sbilanciata all'indietro, sempre di più; (3) nell'ultimo terzo entra mentre la barca torna su, e finisce seduta sopravento dove la mette il disegno normale. Tempi a nuoto (2 s) e terzi: **ipotesi nostre**.

**Criteri (scritti prima):**
- **S1:** regate identiche al bit con e senza (come M3), niente di nuovo nello stato della barca.
- **S2:** dalla scuffia a 5 s dopo il raddrizzamento la testa non salta mai più di 15 cm fra due fotogrammi, compreso il passaggio al disegno normale; 20 scuffie con semi fissi, a 10 e 14 nodi. **Controprova:** col disegno di oggi S2 deve cadere (il cerchietto sta a 0,9 m dal centro e il velista seduto altrove).
- **S3:** l'ordine è sempre in acqua → sulla deriva → in barca, in tutte e 20.
- **S4:** M4 ancora verde (il disegno non costa più di 0,3 ms a fotogramma con 6 barche).

## Esito dei pezzi 2 e 3 (18 dicembre 2026): 1.4.45

Numeri in `CHANGELOG.md`, 1.4.45. Passano M7, M5 a 14 nodi, S1-S3, e restano verdi M1-M4 e M6, in Chromium e Firefox. **Non entra il «busto dentro col vento leggero»:** M5 a 6 nodi non passa, perché la fisica a 6 nodi di bolina tiene il velista sporto a metà (`S.hike` 0,48) e il disegno deve mostrare dove sta il peso. Se il velista vero col vento leggero stia dentro lasciando sbandare un poco è una domanda sulla fisica (voce nuova, da chiedere anche al velista). Restano i particolari, prolunga del timone compresa (oss. 170).
