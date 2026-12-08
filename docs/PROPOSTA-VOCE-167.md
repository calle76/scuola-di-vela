# Voce 167 — Il carattere del rivale è della persona

*Proposta (fermata 1), 8 dicembre 2026, Claude (Opus); riscritta lo stesso giorno dopo le indicazioni di Ale. Parte A fatta (1.4.15, §8). Parte B: proposta intera al §4 (8 dic sera), base al §9; aspetta il via.*

## 1. Cosa chiede Ale

- 8 dic: «perché la Ferraresi una volta è aggressiva e l'altra no? potrebbe diventarlo se cerca punti o se cerca di marcarmi, ma se no è una caratteristica di una persona» (`DECISIONI.md`, 8 dic).
- 8 dic, dopo la prima stesura: «l'aggressività non deve aumentare gli scontri ma cercare un testa a testa, un inseguimento, una marcatura, virate che mettono nel cono d'ombra per rallentare. Non penalità, che penalizzerebbero proprio chi cerca di superare l'avversario.» E: «non deve esserci questo comportamento solo verso di me, ma anche tra due avversari. Così come potrei farlo io verso un avversario.»
- Ordine deciso: **A subito, B dopo la 114** (le boe).

## 2. Com'è oggi (letto nel codice, `js/regate.js`)

- **Il carattere conta solo prima del via.** Prudente: parte 1 s più tardi (riga 441). Aggressiva: punta le barche mure a sinistra fra 15 e 40 m (righe 495-507), cioè cerca l'incrocio stretto, proprio quello che Ale non vuole. Normale: niente. Dopo lo sparo i tre guidano uguale.
- **Si sorteggia a ogni torneo:** una sola aggressiva per flotta, solo con gli esperti; le altre prudenti o normali a testa o croce (`sorteggiaAggressiva`, `carattere`, righe 131-132).
- **I tratti invece sono già della persona** (`rivaleTr`, `progress.rivali[nome].tr`; con l'amico `S.gruppo`, dal codice).
- **Il cono d'ombra vale per tutti** (dalla 1.2.25, F75; righe 806 e `gioco.js` 1015): il giocatore può già coprire un rivale, un rivale può coprire un altro rivale. Ma **nessun rivale reagisce quando è coperto** (la guida non legge `b.cop`): oggi chi è coperto resta lì. Il Coach avvisa solo il giocatore («Sei nel cono d'ombra…», `rotta.js` 446).
- **La marcatura** (1.3.50, F115, F116) c'è solo nell'ultima regata, e solo di un rivale verso il giocatore.

## 3. Parte A — subito (una versione, piccola)

**A1. Carattere di base, uno per persona, per sempre.** Nasce coi tratti, nello stesso punto (`rivaleTr`), per tutto il gruppo e bilanciato, e si salva in `progress.rivali[nome].car`:

| Gruppo | Aggressivi | Prudenti | Normali | Aggressivi attesi in flotta |
| --- | --- | --- | --- | --- |
| Zonale (flotta di 3 rivali) | 3 | 3 | 4 | 0,9 |
| Nazionale (flotta di 5 rivali) | 2 | 4 | 4 | 1,0 |

Quote: **ipotesi nostra**, scelte perché la media resti circa quella di oggi (1 per flotta). Conto esatto: zonale 0 aggressivi nel 29% delle flotte, 1 nel 53%, 2 nel 18%, 3 nello 0,8%; nazionale 0 nel 22%, 1 nel 56%, 2 nel 22%. Il torneo libero a 6 barche coi nomi zonali ha media 1,5.

**A2. Via la caccia prima del via.** L'aggressivo smette di puntare le barche mure a sinistra (righe 495-507 spente; `AGGRO_OFF` resta solo se serve a B). Finché non c'è la parte B, in acqua **l'aggressivo guida da normale**; il prudente continua a partire 1 s più tardi. Così la domanda «flotte con due aggressivi o nessuno» in A non pesa: non cambia niente in acqua.

**A3. La scheda «I rivali»** dice il carattere della persona: «aggressiva: cerca il testa a testa con chi ha vicino» lo scrive solo quando c'è B; fino ad allora «aggressiva (in acqua si vedrà più avanti)» sarebbe una promessa vuota, quindi in A la riga resta quella del comportamento vero: prudente «si lancia verso la linea un secondo più tardi», normale e aggressiva «niente di particolare in partenza». Testo da rileggere con Ale.

**A4. Dove resta il sorteggio di oggi:** regate libere (Rossa, Verde, Blu, senza nomi). Allenamento, tornei, stagioni e finale usano il carattere della persona.

**A5. Salvataggi e amico.** Salvataggi vecchi: chi ha `tr` senza `car` lo riceve alla prima lettura, per tutto il gruppo. Un torneo in corso finisce coi caratteri che ha. Con l'amico il carattere esce dal codice coi tratti, uguale nelle due pagine; **`ST_FORMA` sale a 2**, le stagioni di forma 1 in corso tengono il sorteggio di oggi. La 82 (rivali che crescono) non tocca il carattere.

### Criteri di A (soglie dichiarate ora)

| # | Cosa | Soglia | Come |
| --- | --- | --- | --- |
| A-K1 | Stesso nome, stesso carattere | 100% in 30 carriere × 20 tornei (semi 1-30), con più di 1000 confronti contati | pagina |
| A-K2 | Mescolanza del gruppo | esattamente la tabella in 100 gruppi nati (semi 1-100) | pagina |
| A-K3 | Aggressivi per flotta esperti | media fra 0,8 e 1,2 su 1000 tornei a 4 barche e 1000 del nazionale; 6 barche riportato com'è | pagina |
| A-K4 | Contatti prima del via, tornei esperti | **non sopra la 1.4.14** (togliere la caccia deve toglierne, non aggiungerne); calo riportato | giro «Misura», ≥ 450 regate |
| A-K5 | Partenze anticipate e posto medio dei rivali | entro ±10% della 1.4.14 | stesso giro |
| A-K6 | Con l'amico | stessi caratteri e classifiche nelle due pagine; forma 1 identica al bit | pagina |
| A-K7 | Regate libere | identiche al bit (`collaudo_impronta.py`) | locale |
| A-K8 | Scheda dei rivali a 1360×650 | nessun pixel di eccesso, nome più lungo | Chromium e Firefox |

Sempre `polare.js` e `raffiche_e_virate.js`. Soglie su semi 1-500, conferma su 501-1000. Collaudi al bit sulle regate del torneo con la v1.4.14 diventano rossi apposta: elenco scritto prima del giro (lezione della 1.4.11). Da ritoccare: `collaudo_aggressiva.py` (oggi prova la caccia: va riscritto o messo da parte fino a B).

## 4. Parte B — proposta intera (fermata 1, 8 dicembre 2026, sera)

*Scritta sulla base misurata del §9. Nessuna riga di `js/` toccata. Quattro tappe, ognuna una versione con le sue due fermate; si parte dalla prima solo col via di Ale.*

**Idea (Ale, §1):** l'aggressività è pressione tattica dentro le regole, non contatto. Vale **fra tutte le barche**: rivale contro rivale, rivale contro giocatore, giocatore contro rivale (che deve accorgersene e reagire).

**Cosa dice la base (§9):** la copertura oggi c'è ma è casuale (3,9 episodi a regata, metà sotto 6 s) e **nessuno la cerca né se ne libera**: il coperto vira per uscirne meno di 1 volta su 5. Le occasioni di testa a testa ci sono (più di 20 a regata). Quindi prima va fatto il pezzo che manca a tutti (reagire), poi quello che fa l'aggressivo (cercare).

### 4.1 Modello, il più semplice plausibile

Tutto solo nel torneo e nell'allenamento (dove c'è il cono, `R.ombra`), **solo di bolina** (tratti `leg ≥ 1`, dopo il via), mai a meno di 30 m dalla boa (il «vicino» della guida di oggi), mai con giri da scontare, mai mentre la barca cede a qualcuno (`cedeA`): **le regole di precedenza vengono sempre prima** (F115: chi rompe un'altra regola mentre marca rompe anche la 2). **Nessun numero a caso nuovo** (lezione della A: così tutto il resto resta uguale al seme). Ogni tappa ha il suo interruttore; spento = 1.4.15 al bit.

**Tappa B1 — chi è coperto reagisce (tutti i rivali).** Se un rivale resta nel cono di un'altra barca (rivale o giocatore) con più del 10% di vento tolto per `T_REAZ` secondi di fila, **vira**, con la prova di oggi (`cambiaBordoGuarda`: solo se la rotta nuova è libera, altrimenti rimanda di 1 s). Se in `T_REAZ + 4` s non è riuscito a virare, **poggia** di `POGGIA_COP` gradi finché esce dal cono (al massimo 15 s), che è la seconda via d'uscita detta dal Coach al giocatore («vira o poggia», `rotta.js` 448). Dopo una virata così, il bordo nuovo non scade prima di 8 s (l'isteresi di oggi). Il carattere conta solo nella prontezza: il prudente reagisce 1 s prima. In poppa niente (il cono in poppa ha la sua domanda al velista, la 12).

**Tappa B2 — l'aggressivo copre.** Un rivale aggressivo, di bolina, **davanti** (più vicino alla boa) a un avversario dello stesso tratto, a meno di `ING_D`, entra nello stato **«copro X»** (si aggancia alla 114: `st114 = "copro"`, come «cedo a X»). In quello stato fa quello che fa oggi la marcatura (1.3.50, F116: «virare quando vira lui»), ma verso chiunque: niente virate a tempo, e quando X cambia mure lui vira sulle stesse mure dopo `MARCA_REAZ` s se la rotta nuova è libera. Scelta di X: il più vicino fra quelli dietro entro `ING_D`; se X è il giocatore o un rivale non fa differenza. **Esce** dallo stato quando X è oltre `ING_D`, quando X passa davanti, alla boa, o dopo `ING_MAX` s; con la stessa barca non rientra prima di `ING_PAUSA` s (isteresi: è il rischio della 104). **Prezzo vero (F116):** mentre copre X non guarda il lato né i cali, quindi gli altri possono passarlo.
- **Il prudente** fa l'opposto senza regole nuove: reagisce prima (B1) e non copre mai. **Il normale** non copre, salvo il gradino (B3).
- **La virata sotto la prua (F102) non si fa:** il nostro cono toglie vento solo sottovento e dietro a chi lo fa (F75); il vento deviato davanti alla prua non c'è nel modello. Semplificazione dichiarata; se un giorno il cono cambia, si riprende.

**Tappa B3 — il gradino con una ragione.** Nell'ultima regata del torneo un rivale sale di un gradino per quella regata (prudente → normale, normale → aggressivo; l'aggressivo resta) se **la sua classifica dipende da un solo avversario**: lo stesso conto di oggi (`marcaScelta`: arrivandogli subito davanti finisce la serie davanti, subito dietro finisce dietro), allargato a ogni coppia, giocatore compreso. Quell'avversario diventa il suo X preferito in B2 (lo copre anche se non è il più vicino, sempre entro `ING_D`). È lecito perché serve alla sua classifica (F115, caso 78). La marcatura di oggi verso il giocatore diventa un caso di questo. **Una riga prima della regata** solo per i rivali che marcano il giocatore (come oggi) più una riga sola «fra i rivali: X marca Y» se ce n'è; testo da rileggere con Ale.

**Tappa B4 — il Coach consiglia anche a te (B7, Ale 8 dic: «ora mi avvisa solo che un avversario potrebbe farlo a me»).** Tre momenti: (1) prima dell'ultima regata, solo quando il conto lo conferma (`marcaScelta` rovesciato: l'unico avversario che può ancora passarti), «ti basta arrivare davanti a X: marcala»; (2) in regata, davanti a quell'avversario, sulle stesse mure e entro `ING_D`, una frase breve come quella del cono (`rotta.js` 448), che si spegne con gli aiuti (principio 3); (3) a fine regata, nella moviola, «qui potevi coprirla» (con la voce 59, quindi forse più tardi). Viene dopo B1 e B2 e non prima: senza B1 un rivale coperto non si libera e il consiglio insegnerebbe una copertura troppo facile. Frasi solo da fonti (F116, F115; F102 dopo averla controllata sul video) e domanda al velista (B14 in `DOMANDE-AL-VELISTA.md`).

### 4.2 Costanti nuove (tutte ipotesi nostre, con due estremi principiante/esperto dove è abilità)

| Costante | Valore | Perché |
| --- | --- | --- |
| `COP_SOGLIA` | 10% di vento tolto | la stessa soglia della misura e della riga «coperta» del registratore |
| `T_REAZ` | principiante 8 s, esperto 4 s; prudente −1 s | la mediana di oggi è 5,7 s: l'esperto deve uscire prima che finisca da sé, il principiante dopo |
| `POGGIA_COP` | 8° | il cono è largo una lunghezza per parte (F75, Hooper): a 2 m/s, poggiando di 8° ci si sposta di lato di 0,28 m/s, fuori in 10-15 s; di più costa troppa strada |
| `ING_D` | 6 lunghezze (25 m) | a 6 lunghezze il cono toglie ancora circa il 16% sull'asse (F75 fino a 2 altezze d'albero, poi la nostra retta fino a zero a 10 lunghezze); più in là la copertura non serve |
| `MARCA_REAZ` | 3 s (già nel gioco, 1.3.50) | stesso numero della marcatura di oggi |
| `ING_MAX` | 90 s | circa metà di un bordo di bolina lungo; F116 non dà un tempo |
| `ING_PAUSA` | 60 s con la stessa barca | isteresi contro l'accendi-spegni della 104 |

### 4.3 Criteri (soglie dichiarate ora)

Misura: `misura_167b.py` con l'interruttore della tappa acceso e spento **nello stesso giro**, regate lunghe del torneo col pilota, 450 regate per gruppo. Si tarano le costanti sui semi di guardia **33001-33150**, si conferma sui semi **33151-33300** senza toccare niente; se serve una seconda taratura, conferma nuova su **33301-33450** (mai guardati). Prima del giro, alla misura si aggiungono due conti: virate dei rivali dopo i 30 s e zig-zag di rotta (stessa definizione di `misura_boe_114.py`); il lettore separa gli episodi per chi è coperto (rivale o pilota) e per chi copre. Il pilota non reagisce né copre: i suoi numeri si riportano a parte.

| # | Tappa | Cosa | Soglia |
| --- | --- | --- | --- |
| B1-K1 | B1 | rivali coperti che virano o poggiano per liberarsi | da 18% a **almeno 40%** degli episodi con un rivale coperto |
| B1-K2 | B1 | episodi con un rivale coperto oltre 20 s | **almeno −40%** (base 166 e 173, rivali e pilota insieme: il lettore li separa prima) |
| B1-K3 | B1 | contatti dopo i 30 s, tutte le barche | **non sopra** lo spento oltre +5% (rumore) |
| B1-K4 | B1 | zig-zag di rotta dei rivali | non sopra +10% (la soglia della 114) |
| B1-K5 | B1 | virate dei rivali per regata | non sopra +20%; riportato anche per carattere |
| B1-K6 | B1 | tempo d'arrivo dei rivali arrivati, e posto alla prima boa | riportati (atteso: un po' più veloci) |
| B2-K1 | B2 | secondi nel cono **causati**, per regata e per barca che copre: aggressive contro normali | aggressive **almeno 2 volte** le normali (oggi circa uguali: il conto per chi copre si fa nello spento) |
| B2-K2 | B2 | durata degli episodi coperti da un aggressivo, con un rivale coperto | mediana **non sopra 15 s**, 90% entro 40 s: ogni coperto ha un'uscita |
| B2-K3 | B2 | colpe dopo i 30 s: aggressive meno normali | **la differenza non cresce più di 0,010 a barca** rispetto allo spento (vedi sotto) |
| B2-K4 | B2 | contatti dopo i 30 s, tutte le barche | non sopra lo spento oltre +5% |
| B2-K5 | B2 | prezzo vero: posto alla prima boa e all'arrivo (arrivati) degli aggressivi rispetto ai normali | non migliore di **0,5 posti** rispetto allo spento (coprire non deve diventare un trucco per vincere); riportato com'è |
| B2-K6 | B2 | ingressi nello stato «copro» con la stessa barca entro 60 s | **0** (controllo del metro: più di 0 ingressi in tutto) |
| B2-K7 | B2 | zig-zag di rotta e virate | come B1-K4 e B1-K5 |
| B3-K1 | B3 | rivale col gradino e suo X | uguali al conto di classifica nel 100% dei casi, con più di 0 casi contati (500 tornei, pagina) |
| B3-K2 | B3 | righe prima della regata a 1360×650 | nessun pixel di eccesso, nomi più lunghi, Chromium e Firefox |
| B4-K1 | B4 | consiglio di marcare | giusto ogni volta che compare (conto rovesciato, 100% con più di 0 casi); quante volte compare, riportato |
| B4-K2 | B4 | chi lo segue guadagna | pilota che marca contro pilota che non marca, stessi semi: posti guadagnati riportati com'è |
| tutte | — | regate libere, Scuola, lezioni | identiche al bit (`collaudo_impronta.py`); sempre `polare.js` e `raffiche_e_virate.js` |

**B5 di prima, letto onestamente.** Il §4 di prima diceva «contatti e penalità degli aggressivi non sopra quelli dei normali». La base mostra che già oggi, con la stessa guida, gli aggressivi hanno più colpe (0,035 contro 0,030; 0,033 contro 0,020): quella soglia sarebbe rossa prima di cambiare una riga. La propongo come B2-K3 (la differenza non deve **crescere**). È un cambio di soglia fatto **prima** di misurare, e lo dico qui.

**Collaudi al bit:** le regate del torneo cambiano apposta. Prima del giro scrivo l'elenco di quelli che diventeranno rossi e la controprova con la patch all'indietro (come per la A, lezione della 1.4.11).

### 4.4 Ordine e lavoro

B1 → B2 → B3 → B4, una versione per tappa (1.4.16-1.4.19 se entrano tutte). Ogni tappa: patch in `sperimentale/voce-167/`, giro mirato su GitHub (spento e acceso, guardia), poi conferma, poi in `js/regate.js` (B4 in `rotta.js`) solo se passa. Opus per B1-B3, Sonnet per i testi di B3 e B4.

**Con la 114 ferma alle boe:** B si aggancia agli stati della 114 come etichetta (`st114`), senza aspettare che la 114 sia finita. Il rischio della 104 (stato che si accende e spegne) lo coprono `ING_PAUSA` e B2-K6, e gli zig-zag (B1-K4).

## 5. Rischi di B

1. **Virate in più = barche più lente:** reagire costa una virata (circa 2-3 lunghezze). B1-K5 e B1-K6 lo misurano; se i rivali arrivano più tardi lo riporto, non lo correggo di nascosto.
2. **Accendi-spegni (la 104):** lo stato «copro» potrebbe alternarsi con la virata a tempo. Coperto da `ING_PAUSA`, B2-K6, B1-K4.
3. **Più contatti:** due barche che virano insieme e vicine sono la scena delle virate convergenti del banco. Le precedenze restano prima di tutto; B1-K3 e B2-K4.
4. **Il giocatore coperto non ha aiuti nuovi:** la frase del Coach c'è già; il gioco diventa più difficile per chi resta nel cono. Da guardare nelle regate giocate.
5. **Fonti deboli sul quanto:** F116 dice quando conviene coprire, non per quanto; F102 è un riassunto di Gemini. I tempi sono ipotesi nostre; la domanda B14 al velista li controlla.

## 6. Cosa serve da Ale

1. Il via, tappa per tappa (si può dare a B1 e B2 insieme: sono la parte grossa).
2. Dire se va bene leggere B5 come «la differenza non cresce» (§4.3).
3. Se capita, la domanda B14 al velista.

## 7. Lavoro (fermata 2 di A, se c'è il via)

Una versione (1.4.15): `rivaleTr` → anche `car`; tornei, finale, finale con l'amico e allenamento leggono il carattere della persona; caccia prima del via spenta; scheda; `ST_FORMA` 2. Collaudi: A-K1, A-K2, A-K3, A-K6, A-K8 in pagina (uno per volta, col freno); A-K4, A-K5 in un giro «Misura» mirato; `collaudo_nomi_rivali.py`, `collaudo_impronta.py`, i collaudi dell'amico; polare e raffiche. Modello: Opus.

## 8. Esito della parte A (fermata 2, 8 dicembre 2026, 1.4.15)

Via di Ale l'8 dic («vai con la parte A»). Fatto come al §3, con due differenze dichiarate:
- **`ST_FORMA` resta 1** (la proposta diceva 2): il carattere con l'amico esce da un generatore suo (`stRnd(seme, 2)` zonale, `3` nazionale) e non entra nelle classifiche calcolate (`stOrdine` usa solo le doti); i file restano compatibili, e venti, doti e numeri di guida sono identici alla 1.4.14 (A-K6, 800 tornei su 800).
- **Il carattere nasce con un generatore suo** (seme dalle doti del gruppo) e il sorteggio di prima si fa ancora, scartato: così tutti gli altri numeri a caso restano quelli della 1.4.14 (la prima versione consumava Math.random: scartata prima di misurare il resto).
- **La caccia è spenta solo nel torneo** (`R.tor`, rivali con nome); nelle regate libere resta, perché il testo prima della regata la promette («aggressiva in partenza») e `collaudo_aggressiva.py` la misura lì. Si toglie del tutto con la parte B.

| # | Esito |
| --- | --- |
| A-K1 | 2002 confronti, 0 sbagliati (Chromium e Firefox). Controprova col sorteggio di prima: 2015 sbagliati |
| A-K2 | 200 gruppi su 200 con le quote giuste |
| A-K3 | torneo a 4 barche 0,94 (flotte con 0/1/2/3 aggressivi: 267, 538, 187, 8); nazionale 1,07 (213, 523, 247, 17: con 3 c'è il dodicesimo, che viene dallo zonale). Torneo libero a 6 barche non misurato (la pagina di collaudo non lo crea da sola): atteso 1,5 |
| A-K4 | banco F6L, regata lunga, semi 29001-30200 (giri 48034308326 e 48034314191): contatti prima del via esperti 368 → 304 (−17%). Passa |
| A-K5 | partenze anticipate esperti 301 → 270 (−10,3%): soglia ±10%, **fuori di 0,3 punti in meglio**, riportato com'è. Posto medio dei rivali non misurato (il banco non arriva in fondo). Principianti senza soglia: anticipate 287 → 315 (+10%), contatti 402 → 405 |
| A-K6 | 2200 confronti con l'amico, 0 sbagliati; 800 tornei identici alla 1.4.14 per venti e doti |
| A-K7 | `collaudo_impronta.py` contro la 1.4.14: regate libere uguali salvo l'immagine del mare, che cambia anche fra due copie identiche della 1.4.14 in cartelle diverse (difetto dello strumento); diversa la regata del torneo, come atteso |
| A-K8 | `collaudo_nomi_rivali.py` verde (pannello e scheda senza eccesso, testo nuovo) in Chromium; Firefox nel giro |

## 9. Parte B: com'è oggi la copertura (base misurata, 8 dic 2026, 1.4.15)

`sperimentale/voce-167/misura_167b.py` (definizioni in testa al file), lettore `leggi_167b.py`; 450 regate lunghe del torneo col pilota per gruppo, Chromium, 0 errori. Giri 48062557475 (guardia 33001-33150) e 48062574383 (conferma 33151-33300).

| | guardia | conferma |
| --- | --- | --- |
| episodi di copertura (più del 10% di vento tolto per almeno 2 s), a regata | 3,9 | 3,9 |
| durata: mediana; 90% entro; oltre 20 s | 5,7 s; 19,2 s; 166 | 5,7 s; 19,9 s; 173 |
| vento tolto medio nell'episodio | 18% | 18% |
| come finisce: si separano senza virate / il coperto vira / boa / vira chi copre | 74% / 18% / 5% / 2% | 74% / 19% / 4% / 2% |
| occasioni di testa a testa (stesso tratto, di bolina, entro 10 lunghezze; una per coppia ogni 30 s), a regata | 23,3 (fra rivali 11,4) | 22,5 (10,7) |
| secondi nel cono a regata: prudente / normale / aggressiva / pilota | 11,5 / 11,4 / 11,8 / 14,7 | 10,7 / 11,8 / 12,2 / 16,1 |
| colpe nei contatti dopo i 30 s, a barca: prudente / normale / aggressiva | 0,018 / 0,030 / 0,035 | 0,014 / 0,020 / 0,033 |

**Cosa dice:** oggi la copertura c'è ma è casuale: episodi brevi (metà sotto 6 s), quasi sempre finiti perché le barche si separano da sole; chi è coperto vira per liberarsi meno di una volta su cinque, e il carattere non cambia niente (stessi secondi nel cono per tutti). Le occasioni per un testa a testa sono tante (più di 20 a regata). Già oggi gli aggressivi hanno più colpe dei normali dopo il via (0,035 contro 0,030; 0,033 contro 0,020), pur guidando uguale dopo lo sparo: B5 («non sopra i normali») va letto contro questa differenza di partenza. Il posto medio dei rivali conta solo gli arrivati (circa due su tre): non usarlo come metro così.

## 10. Esito di B1 e B2 (fermata 2, 8 dicembre 2026, pomeriggio; gioco fermo alla 1.4.15)

Via di Ale («va bene così per tutto, procedi»). Patch `sperimentale/voce-167/b12.patch` (B1 e B2 con interruttori, `__sv.v167`), misura `misura_167b.py` con i conti nuovi del §4.3 decisi prima, lettore `criteri_167b.py`; giri in `sperimentale/voce-167/giri.txt`. 450 regate lunghe per giro, 0 errori in tutti. Il pilota dei collaudi usa la guida dei rivali: escluso da B1 e B2 (barca 0), resta il giocatore che non reagisce.

**B1 (chi è coperto reagisce), costanti mai cambiate:**

| # | Soglia | Guardia 33001-33150 | Conferma 33151-33300 | |
| --- | --- | --- | --- | --- |
| B1-K1 | rivali che si liberano ≥ 40% | 18,0 → **28,1%** | 17,6 → **26,4%** | **non passa** |
| | (solo bolina, dove B1 agisce: lettura in più, non la soglia) | 22,7 → 41,7% | 21,8 → 37,8% | |
| B1-K2 | episodi oltre 20 s, rivale coperto, ≤ −40% | 118 → 56 (−52,5%) | 117 → 65 (−44,4%) | passa |
| B1-K3 | contatti dopo 30 s ≤ +5% | 49 → 45 (−8%) | 45 → 40 (−11%) | passa |
| B1-K4 | zig-zag di rotta ≤ +10% | +0,6% | +2,7% | passa |
| B1-K5 | virate ≤ +20% | +0,9% | +1,0% | passa |
| B1-K6 | arrivo e posto alla prima boa (riportati) | arrivo −0,2%, arrivati 858 → 842 | +0,1%, 871 → 863 | |

K1 è scritto male, e lo dico dopo aver visto i numeri: conta tutti gli episodi, anche quelli in poppa (circa 4 su 10), dove B1 per scelta non agisce, e quelli più corti del tempo di reazione (mediana 5,6 s contro 4-8 s), che finiscono da soli. Ma anche contando solo la bolina la conferma resta sotto (37,8%). **B1 non entra secondo le soglie; decide Ale** (§11).

**B2 (l'aggressivo copre): non passa, tre varianti sui semi di guardia.**

| Variante | B2-K1 cono causato aggressive / normali (≥ 2) | note |
| --- | --- | --- |
| base (giro 1.4.15) | 1,01 | |
| b12, vira 3 s dopo X (come la marcatura) | 1,03 | 771 ingressi nello stato «copro», 0 rientri entro 60 s |
| b12 + virata «sulle vele» (`ATT_COP` 10 s) | 1,15 | colpe aggressive 0,035 → 0,025; contatti −12% |
| stessa, senza B1 (controllo) | 1,31 | B1 toglie un po' di copertura, ma non è la causa principale |
| b12t + copertura stretta (`TIENI_COP` 5°) | 1,11 | peggio |

Cosa si è visto: delle circa 720 coperture cominciate, solo il 38% mette davvero l'altro nel cono, e anche il pilota, che non reagisce mai, resta coperto 7 s di mediana, poi le barche si separano da sole (fine «altro»). Nel nostro modello il cono è stretto (una lunghezza per parte) e due barche di bolina sulle stesse mure si allontanano di lato per piccole differenze di velocità e di angolo: **tenere un'altra barca nel cono richiede una guida che oggi non c'è** (seguire la sua posizione, non solo le sue mure). Gli altri criteri di B2 andavano bene (B2-K2 90% entro 12,7 s, B2-K3 differenza −0,006, B2-K5 −0,12 posti, B2-K6 0 rientri). Nessuna variante entra; il gioco resta alla 1.4.15.

## 11. Cosa decide Ale

**Decisione di Ale (8 dic): «metti B1 e ferma B2».** B1 entra nella 1.4.16; B2, B3, B4 ferme.

1. **B1:** entra così (passa tutto tranne K1, che misura anche dove B1 non agisce), oppure resta fuori.
2. **B2:** ferma come le altre prove non entrate, oppure si riprova con una guida che segue la posizione dell'altra barca (lavoro più grosso: prima una scena di prova a due barche per vedere se la copertura riesce a tenere, poi il giro).
3. B3 e B4 dipendono da B2 (il gradino rende aggressivo; il Coach consiglia di coprire): fermi finché B2 non passa.
