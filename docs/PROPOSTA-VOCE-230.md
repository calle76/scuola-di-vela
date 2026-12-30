# Voce 230 — La barca del Fiocco: freno in virata e bolina col vento forte (proposta, 30 dicembre 2026)

**Fermata 1: niente codice nel gioco.** È il punto A di «Fiocco, prima di tutto» (`DA-FARE.md`). Banchi in `sperimentale/voce-230/`.

**In breve:** (1) in virata manca un freno, e ora c'è una fonte che dice quale: l'acqua che la barca sposta di lato. Si propone di aggiungerlo. (2) Col vento forte non c'è niente da correggere: era sbagliato il nostro metro.

## 1. Virata: che cosa manca

**Il difetto** (`PROPOSTA-VOCE-222.md` §28): con la barra veloce la barca scende al 58% della velocità, nel 470 misurato al 34-45%.

**Chi frena oggi** (`bilancio.txt`, 12,7 nodi, barra veloce, da 3,19 a 1,85 m/s): scafo 0,83 m/s, deriva 0,59, pala 0,30; le vele ne ridanno 0,38.

**Due idee nostre controllate e scartate:**

- **Il tetto alla resistenza della deriva** (`riMax`): non scatta mai, 0 passi su 432.
- **Il freno della pala a 395 invece di 184** (indizio della 222): 395 è il momento che fa girare la barca diviso per un braccio di 1,9 m, preso dalla Deriva. Nel foglio del 470 (F212) il braccio è 3,2 m, la forza della pala 190 e la sua resistenza 197. Il nostro 184 è giusto.

**Il pezzo che manca (F266, Masuyama e Fukasawa 2011, eq. 3 e 10, tabella 1).** Quando la barca gira scivola di lato, e con lei si muove l'acqua attorno a scafo, deriva e pala. Nella fonte questa acqua pesa nella frenata insieme alla barca: `(massa + acqua) × velocità di lato × rotazione`. Il nostro motore conta solo la massa della barca. È dello stesso autore dei dati del 470; le sue simulazioni sono confrontate con virate misurate di tre barche a chiglia. La forma della resistenza del timone nella fonte (eq. 8) è quella che usiamo dalla 1.4.62.

## 2. Modello più semplice

Una forza in più lungo la barca, solo nella barca a due: `− A × V × r`, con `r` rotazione e `V` velocità di lato, ricavata dalla stessa formula che il motore usa già per la resistenza della deriva. **Una costante sola: A = 100 kg.** Dritti (`r` = 0) non cambia niente. La Deriva non si tocca.

**Da dove viene 100 kg** (conto nostro col metodo della fonte; nessuna misura sul 470):

| Pezzo | Acqua o aria spostata |
|---|---|
| Deriva, 0,93 × 0,38 m | 95 kg |
| Pala, 0,675 × 0,25 m | 31 kg |
| Scafo, immerso 0,155 m, pienezza 0,45-1 | 84-187 kg |
| Vele | 24 kg |

La fonte conta solo il 30% di quella di scafo, deriva e pala (coefficiente 0,3, che lei stessa prende da un altro autore) e tutta quella delle vele: 87-118 kg. Si prende 100, **scelto prima di provare**. Nelle tre barche della fonte il valore netto è il 20-26% del peso, da noi il 36%: la nostra barca è molto più leggera per la sua deriva.

**Che cosa mi aspetto** (conto a mano, non provato): 4-5 punti in meno, cioè barra veloce dal 58% a circa il 54%. Vicino al 470, non in mezzo alla sua fascia.

## 3. Criteri (attese nostre, scritte prima di provare)

Gli stessi della voce 222 §27, con le stesse soglie: 12,2 e 13,2 nodi, tre barre.

| # | Passa se | Oggi |
|---|---|---|
| R1' | dall'80% in discesa al minimo 1,0-2,5 s, ognuna delle tre barre | veloce no (0,85) |
| **R2'** | velocità minima 34-56%, ognuna | **veloce no (58)** |
| R3' | 90% fra 4,9 e 10,2 s dal vento in prua, con ritardo dello strumento di 0, 0,5 e 1 s | veloce non deciso |
| R4 | secondi persi 1,3-3,1 ognuna, media 1,7-2,5 | sì (2,05) |
| R5 | metri persi: da 10 a 20 nodi dentro le fasce; a 6 nodi al più 0,2 lunghezze in più | sì |
| R6 | scuffie nelle griglie S1-S5 non più di oggi; G3 20 su 20; H8-H10, K2-K4; virate a 2-4 nodi riuscite quante oggi, tempi al più +10% | — |
| R7 | mappa delle manovre: nessun voto peggiore fino a 20 nodi; Deriva identica al bit; Fiocco dritto identico | — |
| R8 | regate Fiocco a coppie su GitHub, semi nuovi 223401-440, soglie di E9 (222 §21) | — |

Riportati senza soglia: i due giri di penalità a 4 nodi (oggi circa 40 s), la strambata, e le stesse virate con A = 80 e 125.

**Regola finale, decisa adesso:**

- **Entra** se nessun criterio che oggi passa smette di passare, se passano R6, R7 e R8, e se la barra veloce scende di almeno 2 punti a tutti e due i venti.
- Se entra ma R2' resta sopra 56, si scrive «migliorato, non risolto».
- **A non si ritocca** per far passare R2'. Questa regola è meno severa di quella della 222 (là dovevano passare tutti): là la costante non aveva fonte, qui sì.

**Ordine:** R1'-R5 sul PC, pochi secondi; se vanno, R6 e R7; R8 su GitHub solo alla fine.

## 4. Vento forte (P3): non si corregge

«A 10 m/s stringe troppo» era un risultato del banco di dicembre, non della barca del gioco. Misurata oggi, a 10 m/s (`bolina_forte.txt`):

| Prua | Gioco | Calcolo dell'autore del 470 (F213) | Verso il vento, gioco |
|---|---|---|---|
| 44° | 6,89 nodi | 7,42 | 4,54 |
| 48° | 7,42 | 7,87 | 4,56 |
| 54° | 8,44 | 8,57 | 4,57 |
| 58° | 9,29 | 9,05 | 4,56 |

- **Verso il vento va uguale da 44° a 58°**, 4,54-4,57 nodi. Il criterio prendeva la velocità «all'angolo migliore»: con una curva così piatta l'angolo esce quasi a caso (54°, 8,44 nodi, fuori dalla fascia 6,10-7,35).
- **All'angolo delle barche vere** (circa 52° con lo scarroccio, cioè 48° di prua) fa 7,42: fuori di 0,07. Questo confronto l'ho scelto **dopo** aver visto i numeri.
- Rispetto a F213 lo scarto va da −0,68 a +0,34 nodi, e la barca del gioco verso il vento è più lenta, non più veloce.
- F213 scrive che nel suo calcolo le onde mancano, e che contano da 6 m/s in su. Le onde sono la voce 88, ferma fino al Gennaker.

**Proposta:** P3 si chiude così, senza toccare il motore.

## 5. Trovato strada facendo: `fiocco_banco.js` oggi non passa

- **G1, 8 su 11** (vento 5 m/s): a 30° 2,48 nodi contro 3,98; a 90° 6,39 contro 6,85; a 100° 6,25 contro 6,66 (soglia 0,4). A 90 e 100° è così almeno dalla 1.4.62 ed era noto; al traverso è fuori soglia di pochi centesimi. A 30° la barca è troppo vicina al vento per andare: **causa non cercata**.
- **G6, 3 barche ferme su 140**, tutte a 4 nodi: in poppa con la randa cazzata a ferro (due, dalla 1.4.76) e al traverso con le vele tutte mollate (una, dalla 1.4.81). Sembrano casi giusti, vele regolate malissimo con poco vento, ma **non l'ho verificato** e nessuno l'aveva scritto.

Non le correggo qui: si guardano dopo la virata, se Ale vuole.

## 6. Rischi

- La fonte ha barche a chiglia da 1,4-4,4 tonnellate; portare il metodo su una deriva di 275 kg è un'ipotesi nostra, come la pienezza dello scafo.
- Il 470 misurato sono sei virate di un equipaggio solo.
- I rivali perdono un po' di più a ogni virata e nei giri di penalità: per questo c'è R8. Le tabelle dei rivali (1.4.88) valgono per la barca che va dritta e non cambiano; la previsione in virata va controllata.
- Chi agita il timone non deve guadagnare: si prova la barra a destra e a sinistra di continuo, la velocità non deve superare quella a barra ferma.

**Via di Ale il 30 dicembre 2026** («Si»), a tutti e due i punti: la virata e la chiusura di P3.

## 7. Revisione e correzioni (30 dicembre 2026, agente a contesto pulito; scritto prima di vedere le regate)

- **Errore mio, corretto:** andando all'indietro la velocità di lato aveva il segno sbagliato e il freno poteva spingere ancora più indietro (a 20 nodi −2,01 nodi invece di −1,93). In avanti non cambia una cifra. Le regate già partite sono state fermate e rifatte con la patch giusta.
- **Due pezzi della stessa equazione che non avevo nominato:** l'acqua mossa in avanti (`mx`, circa 10 kg, che toglie effetto) e quella mossa in verticale quando la barca è sbandata (`mz`, che ne aggiunge). Con la sola `mx` il calo sarebbe 1,4 punti e la regola dei 2 punti **non passerebbe**; con tutte e due sarebbe 2,7-2,8. `mz` per questa barca è una stima, quindi restano fuori tutte e due: **semplificazione dichiarata**.
- **La forchetta «87-118 kg» era un po' alta:** rifatto il conto, circa 80-118. I 100 kg restano, nella parte alta. Con 87 kg R2' non passerebbe a 12,2 nodi.
- **La mia stima era sbagliata:** mi aspettavo il 54%, viene il 55-56%.
- **Controllo di continuità della 222** (11,8, 12,7 e 13,6 nodi), che qui non avevo riscritto: 56,2, 55,6 e 55,0%. A 11,8 è fuori di 0,2.
- **R6, un caso letto in due modi:** con 3 nodi, barra a fondo ed entrata a un quarto della velocità, oggi la virata riesce in 15,5 s e con la patch no. La 222 contava le entrate al 100, 75 e 50%, dove riescono le stesse e i tempi salgono al più del 3%: per quella regola passa. La riga del §3, letta da sola, non esclude quel caso. È sul filo: la velocità minima d'entrata per riuscire passa dal 24,3 al 25,2%.

## 8. Esito (30 dicembre 2026, patch corretta): entra nella 1.5.6, mappa accettata da Ale («ok») dopo la revisione del §9

| Criterio | Oggi | Con l'acqua di lato | Passa |
|---|---|---|---|
| R1' barra veloce, dall'80% al minimo | 0,83 e 0,81 s | 0,87 e 0,84 s | **no, come prima** |
| R2' barra veloce, velocità minima | 58,4 e 57,8% | 55,9 e 55,3% | sì, al limite (56) |
| R3' barra veloce | non passa | sì a 12,2, «non deciso» a 13,2 | **a metà** |
| R4 lunghezze perse, media | 2,06 e 2,03 | 2,15 e 2,11 | sì |
| R5 metri persi | | 14 righe su 14 | sì |
| R6 poco vento e scuffie in virata | 24 casi | 17 casi | sì (vedi §7 per la virata a 3 nodi) |
| R7 mappa di 1092 caselle, fino a 20 nodi | | nessun voto peggiore; Deriva identica al bit | sì |
| R7 «Fiocco dritto identico» | | identico solo se la rotazione è zero; al traverso fino a 21 nodi differenze sotto 0,004 nodi, da 22 in su fino a 0,87 in un istante | **alla lettera no** (vedi §9) |
| Regola finale, almeno 2 punti in meno | | 2,54 e 2,50 | sì |

**R8, regate a coppie su GitHub.**

| Semi | Regate | Contatti fra rivali | Scuffie | Boe sbagliate | Tempo |
|---|---|---|---|---|---|
| 223401-440 | 320 | 205 → 230 (**+12,2%, fuori**) | 2 → 2 | 13 → 7 | +0,24% |
| 223441-480 (la sola aggiunta ammessa) | 320 | 201 → 183 (−9,0%) | 5 → 1 | 19 → 9 | +0,24% |
| **Totale 223401-480** | **640** | **406 → 413 (+1,7%, limite 10)** | **7 → 3 (limite +8)** | **32 → 16** | **+0,24% (limite 0,5)** |
| 222901-940 | 320 | 208 → 207 (limite 212) | 2 → 5 | 20 → 21 | +0,13% |

- Arrivati: 3200 → 3199. A 6 nodi il tempo sale dello 0,91%, vicino al limite dell'1%.
- **Il primo gruppo da solo non passava.** L'aggiunta era prevista prima di misurare: solo contatti fuori, e la fascia (da −9 a +39%) toccava lo zero. Vale il totale. I due gruppi vanno in versi opposti: su 320 regate i contatti ballano di circa il 10%.
- **Verdetto: migliorato, al limite della fascia, non risolto.** La virata data in fretta costa ancora poco.
- I risultati delle regate sono in `sperimentale/voce-230/regate/`.
- **Riportati senza soglia, come promesso nel §3:** giri di penalità del rivale a 4 nodi 40,7 → 42,4 s; strambata uguale (0,2 s persi); con A = 80 la barra veloce scende di 2,04 e 2,01 punti e R2' non passa a 12,2 nodi, con A = 125 di 3,18 e 3,12 e passa.

## 9. Seconda revisione: la mappa (30 dicembre 2026, chiesta da Ale)

Stavo per accettare la mappa con una casella peggiorata, senza averla spiegata. Ale mi ha fermato. Un agente a contesto pulito l'ha rifatta (`sperimentale/voce-230/revisione-156/`): **nessun errore nel motore, diversi nei documenti** (corretti qui sopra).

- **La casella:** Fiocco a 22 nodi, raffica al traverso con la scotta ferma, da «difficile» a «scuffia» (da 1 a 2 scuffie). Su 240 coppie: 67 scuffie prima, 71 dopo. Con la barca vecchia contro se stessa, partenza cambiata di 0,001 m/s, da 40 a 45 su 160: non si distingue dal caso. Un effetto di pochi punti può restare nascosto (margine circa ±4 punti).
- **Perché prima della raffica 12,5 → 12,0 nodi:** a 22 nodi la barca al traverso dondola da sola (sbandamento da 11 a 24 gradi in circa 5 s), anche nella 1.5.5, e la mappa legge la velocità in un istante solo. In media 12,126 → 12,120. Il freno lì vale al più 0,05 N contro 750 di spinta: sposta il momento del dondolio.
- **«Fiocco dritto identico» era scritto male da me:** una barca che va dritta ruota comunque di qualche decimo di grado. La mia prova l'aveva bloccata.
- **Energia:** 340 casi col timone che oscilla, il freno non aggiunge mai energia.
- **Giri di penalità più lunghi del 2,5-6%** a tutti i venti (a 6 nodi 29,9 → 31,7 s). Il voto «migliore» a 20 nodi è un confine attraversato di poco (35,3 → 33,9 gradi, limite 35), non un miglioramento.
- **Deriva identica al bit** (400 prove); con `acquaLat` = 0 il Fiocco è identico alla 1.5.5 (440 prove); l'animazione della farfalla non tocca la barca.
- **Non verificato:** la causa del dondolio.
