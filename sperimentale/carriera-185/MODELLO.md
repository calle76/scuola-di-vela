# Simulazione della carriera «a numeri» (voce 185, §10 passo 1)

**Scritto il 13 dicembre 2026 (Opus) prima di lanciare la simulazione.** Script: `simula.py` (Python, fuori dal gioco). Criteri E1-E6 e soglie: `docs/archivio/PROPOSTA-CARRIERA-A-EVENTI-prima-forma.md` §6, **non si cambiano qui**. Qui sotto ci sono il modello, le ipotesi e la griglia da provare.

## Il mondo

- Tre barche: 0 Deriva, 1 Fiocco, 2 Gennaker. Ogni barca ha uno zonale da 12 (3 batterie da 4) e un nazionale da 12 (2 batterie da 6), come in `CARRIERA.md` §2.
- Stagione di 4 tappe da 4 regate con lo scarto. Le batterie si sorteggiano a ogni tappa e il circuito è la somma dei posti di batteria; chi manca una tappa prende «iscritti + 1» (come il DNC delle regole, A5). La finale si corre fra i primi 6 del nazionale, su 4 regate con lo scarto. Fra zonale e nazionale salgono 3 barche e ne scendono 3.
- **Rivali** (ipotesi): 24 per barca. Bravura iniziale nel nazionale N(55 + 5·barca, 7), nello zonale N(40 + 5·barca, 7); crescono di 1 a stagione; smettono dopo 5-10 stagioni. Al posto di chi smette arriva un nuovo nello zonale con N(35 + 5·barca, 6).
- **Regata:** il risultato è bravura + rumore N(0, 8) e si ordina (ipotesi).

## Il giocatore

- Bravura sulla barca b = talento + 15·(1 − e^(−E_b/40)), dove E_b = regate da timoniere su b + 0,5·regate da prodiere su b + 0,5·regate sulle altre barche (ipotesi: l'esperienza si accumula e in parte passa da una barca all'altra, F200).
- Talento (ipotesi): bravo 50, medio 40, scarso 30.
- Penalità per tappa (per l'invito): Poisson con media 0,5 (bravo), 1 (medio) e 1,5 (scarso).

## Gli eventi (proposta §3.1-3.2)

- Ci sono **finestre** a inizio stagione (solo per la sostituzione) e dopo le tappe 1, 2 e 3: al massimo un evento per finestra e due a stagione. Ogni evento registra il fatto che l'ha fatto nascere (E5).
- **Sostituzione** (finestra 0): ogni rivale della barca dopo si prende una pausa di una stagione con probabilità `p_pausa`. Il posto va al giocatore se l'anno prima è arrivato almeno al gradino `g_sost` sulla barca principale. Il giocatore corre la stagione al posto del rivale; la sua barca resta ferma e lui non perde il circuito.
- **Serve un prodiere** (finestre 1-3): ogni squadra della barca dopo resta senza prodiere per la tappa dopo con probabilità `p_inf` per tappa. Il posto va al giocatore se nella barca principale è fra i primi `k_prod` della classifica generale in corso, su 24 (nazionale sopra lo zonale). Si corre una tappa da prodiere (4 regate).
- **Prova sulla barca dello sponsor:** si apre con il gradino in corso ≥ `g_prova`, una sola volta a stagione. È un trofeo di 4 regate contro 3 rivali sorteggiati dal nazionale della barca dopo. È **buona** se si arriva primi o secondi.
- **Invito a un trofeo:** zero penalità nella tappa appena corsa. È un trofeo di 4 regate sulla propria barca contro 3 rivali del proprio circuito.
- **Il compagno cambia:** solo se la barca principale è a due (Fiocco, Gennaker), con probabilità 0,05 a finestra. Non costa regate.
- Priorità nella stessa finestra: prodiere, prova, compagno, invito.
- **Settimana della tappa** (ipotesi): prova, prodiere e invito cadono nella settimana della tappa dopo con probabilità 1/3. In quel caso accettarli vuol dire saltare la tappa (iscritti + 1).

## Il gradino e il contratto (CARRIERA.md §4 e proposta §3.4b)

- Gradino a fine stagione: **4** podio del nazionale o titolo in finale; **3** in finale; **2** nel nazionale e non fra gli ultimi 3; **1** promosso dallo zonale; **0** negli altri casi. Il «gradino in corso» delle finestre si calcola allo stesso modo sulla classifica parziale (senza finale).
- **Contratto sulla barca dopo (il passaggio vero):** gradino 4, oppure gradino ≥ 3 con una prova buona sulla barca dopo in questa stagione o nella precedente. Vale anche sulla barca della sostituzione: col gradino 4 o 3 + prova arriva il contratto lì. Si riparte dallo zonale della barca nuova.
- Contratto di 2 stagioni. Il rinnovo arriva col gradino ≥ 2 nell'ultima stagione. Senza rinnovo si torna alla barca di prima, nel circuito in cui si era.
- Arrivo: **contratto sul Gennaker da timoniere** (E4). Le carriere si fermano a 15 stagioni.

## Le scelte del giocatore (politiche)

`tutto` accetta tutto; `niente` rifiuta tutto, compresi i contratti; `prudente` accetta solo ciò che non fa saltare una tappa, e i contratti; `caso` accetta al 50% (seme fisso). **Prima di guardare** si è deciso che E1, E2, E4, E5 ed E6 si misurano con `tutto` ed E3 con `niente`, che è il caso più duro. Le altre politiche si riportano per il bilanciamento (rischio di §7).

## Cosa conta come cosa

- **Chiamata sul Fiocco (E1):** prima offerta che fa correre sul Fiocco (sostituzione, prodiere, prova o contratto), accettata o no. Si conta il numero di regate corse fino a quel momento, eventi compresi.
- **Regate (E4):** tutte le regate corse, eventi compresi, fino al contratto sul Gennaker. Chi non arriva in 15 stagioni conta come «infinito» nella mediana.
- **E6:** «una prova sul Fiocco» si legge come **un evento corso sul Fiocco** (prova, prodiere o sostituzione), entro le prime 4 stagioni. Interpretazione decisa prima di misurare.
- **E2:** contano i 5 tipi di evento (il contratto di fine stagione no). Le stagioni contate sono tutte quelle giocate fino all'arrivo o allo stop.
- **E3:** per ogni carriera si prende il primo rifiuto e si guarda se arriva un'altra chiamata (evento o contratto) entro la fine della seconda stagione dopo. Le carriere senza rifiuti non entrano nel conto (e si dice quante sono).

## La griglia (scelta sui semi 1-200, conferma sui 201-400)

| Parametro | Valori | Proposta |
| --- | --- | --- |
| `g_prova` | 2, 3 | 2 |
| `k_prod` | 6, 12 | 6 |
| `p_inf` | 0,01, 0,02 | 0,01 |
| `p_pausa` | 0,02, 0,04 | 0,02 |
| `g_sost` | 2, 3 | 3 |

Su 1-200 si sceglie la combinazione che passa più criteri; a parità, quella più vicina ai valori della colonna «Proposta» (meno parametri cambiati), poi l'ordine della griglia. Sui semi 201-400 si conferma senza cambiare niente.

## Esito (13 dicembre 2026, sera)

**Correzione prima della griglia:** il primo lancio si fermava per un errore (seme 76, scarso): quando nello stesso anno smettevano molti rivali, lo zonale restava vuoto e il nazionale non poteva riempirsi. Ora entrano prima i nuovi nello zonale. Non cambia nessuna regola del modello.

**Griglia sui semi 1-200** (`griglia-1-200.txt`, 32 combinazioni): tutte passano gli stessi 3 criteri su 6, cioè E2, E3 ed E5; **E1, E4 ed E6 non li passa nessuna**. Ne esce scelta la combinazione della proposta, l'unica senza parametri cambiati. Estremi nella griglia: E1 da 13,5% a 25,5% (soglia 80%), E4 da 196 a 212 regate (soglia 60-80), E6 da 1% a 15% (soglia 50%).

**Conferma sui semi 201-400** (`conferma-201-400.txt`, valori della proposta):

| | Criterio | Misurato | Soglia | |
|---|---|---|---|---|
| E1 | prima chiamata sul Fiocco fra 12 e 25 regate, bravo | 28,0% (mediana 28) | ≥ 80% | **no** |
| E2 | eventi per stagione | massimo 2; almeno uno nel 97,0% (bravo) e nell'89,0% (medio) | ≤ 2; ≥ 60% | sì |
| E3 | altra chiamata entro 2 stagioni dopo un rifiuto | 100% (bravo), 97,0% (medio), su 200 + 200 carriere | ≥ 90% | sì |
| E4 | regate fino al Gennaker da timoniere, bravo, mediana | **196** (25%: 168, 75%: 228) | 60-80 | **no** |
| E5 | eventi con la causa scritta | 43 676 su 43 676 | 100%, almeno 100 | sì |
| E6 | scarso con un evento sul Fiocco entro 4 stagioni | 6,5% | ≥ 50% | **no** |

**Diagnosi (fatta dopo la conferma, sui semi 1-200; le soglie restano quelle):**
- **Il traguardo 60-80 non regge nemmeno senza eventi.** Con la politica «oggi» (rifiuta gli eventi, accetta i contratti) il giocatore bravo del modello arriva al Gennaker in **148 regate** di mediana (8 stagioni: 2 nello zonale e 6 nel nazionale). Le 60-80 della proposta presuppongono un giocatore che arriva sul podio del nazionale al primo anno su ogni barca. Quanto è bravo il giocatore «bravo» è un'ipotesi del modello (talento, crescita): va confrontata con le stagioni vere di Ale.
- **Gli eventi allungano invece di accorciare:** bravo 148 → 164 (prudente) → 200 (tutto). Le cause sono tre: aggiungono regate (mediana 64 con «tutto»); fanno saltare tappe, che valgono «iscritti + 1»; contratti presi presto e poi non rinnovati fanno tornare giù di una barca (mediana una discesa a carriera).
- **E1:** gli inviti riempiono le due finestre del primo anno (8 regate in più) e la prova si apre solo nel nazionale.
- **E6:** tutte le chiamate dipendono dalla classifica, e lo scarso non ci arriva mai.

**Varianti esplorative** (sui semi 1-200, **non adottate**; servono a decidere):

| Variante | E1 | E4 (mediana) | E6 |
|---|---|---|---|
| proposta | 23,5% | 200 | 6,0% |
| v1: un invito a stagione, mai nella settimana di una tappa | 68,0% | 168 | 4,0% |
| v2: con 8 regate di esperienza sulla barca nuova si parte dal suo nazionale | 23,5% | 180 | 6,0% |
| v3: «serve un prodiere» aperto a tutti (non dipende dalla classifica) | 32,5% (mediana 16: arriva troppo presto) | 204 | 95,0% |
| tutte e tre | 56,0% | 172 | 95,5% |

E4 non passa con nessuna variante: per arrivare a 60-80 bisogna accorciare la struttura (meno regate per tappa o meno tappe, oppure il passaggio che salta lo zonale), oppure cambiare il traguardo. È una scelta di Ale (§9 della proposta).
