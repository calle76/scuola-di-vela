# Rivali misti nell'allenamento (proposta, 14 dicembre 2026; fermata 1, nessun codice)

**Ale (14 dic):** «nell'allenamento puoi inserire il fatto che ci siano avversari misti come sarà realmente nel gioco? non una opzione ma che sia così e basta. così mandiamo registrazioni su regate utili»; «se la stagione li mescola e può finire con percentuali diverse, fa' in modo che vengano scelti a caso». Solo l'allenamento della versione di oggi; torneo, stagioni, finale, regate con un amico e Scuola non cambiano.

## Cosa c'è oggi (letto nel codice)

- Nell'allenamento si sceglie «Rivali: principianti / esperti» (`ALL_SCELTE`, `js/regate.js`); il livello vale per tutta la regata (`T.liv`, poi `R.liv`).
- Il livello entra in due modi: **(1)** nei numeri di guida di ogni rivale (`aiTratti`: angoli, reazioni, partenza), già uno per rivale; **(2)** in cinque punti che leggono il livello della regata (`R.liv`): chi vede i cali di vento (`CALI_VISTA`), chi indovina il lato più ventoso (`LATO_VEDE`), quanto si sopporta la copertura (`T_COP`), la partenza a stati (`k114`) e quanto si tiene una manovra di precedenza (`T_MIN_CEDO`).

## Proposta

1. **Il livello diventa di ogni rivale**, sorteggiato a ogni allenamento nuovo: esperto con probabilità 1/2, ognuno per conto suo (con 3 rivali tutti uguali una volta su 4; con 5, una su 16). Ipotesi di Claude: metà e metà finché il campionato vero non dirà le sue quote.
2. **Il pulsante «principianti / esperti» sparisce.** Nella riga degli avversari e nelle schede «I rivali» si legge chi è esperto e chi no (serve a chi rilegge una registrazione); «Scegli i rivali» sceglie le persone, il livello resta a sorte.
3. **I cinque punti di (2) leggono il livello della barca** invece di quello della regata. Dove manca (torneo, stagioni, finale, Scuola) vale quello della regata, come oggi: lì non cambia niente.
4. **Il file della regata** scrive il livello accanto a ogni barca (riga «barche: … (normale, esperto)») e nell'intestazione «avversari=misti».
5. Il record del tempo resta per percorso e barche, come oggi (già non distingueva il livello).

È anche il primo pezzo della flotta mista decisa per il campionato nuovo (`PROPOSTA-CARRIERA-NEL-GIOCO.md`, «Rivali misti»): lo stesso cambio servirà lì.

## Criteri (soglie nostre, scritte prima)

| | Criterio | Soglia |
| --- | --- | --- |
| M1 | **niente cambia fuori dall'allenamento:** torneo, regate lunghe, finale, stagione con un amico, Scuola | `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` al bit; confronti al bit dei collaudi del torneo e dei rivali verdi |
| M2 | **il cambio da regata a barca è giusto:** con tutti i rivali forzati esperti (o principianti), solo per la misura, l'allenamento è identico al bit a quello della 1.4.41 con lo stesso seme | 20 regate su 20 per livello |
| M3 | **il sorteggio è a caso davvero:** 1000 allenamenti nuovi | esperti fra il 47 e il 53%; con 3 rivali visti tutti i casi da 0 a 3 esperti, con 5 da 0 a 5 |
| M4 | **la regata si legge:** registrazione di 20 allenamenti | livello di ogni barca scritto e uguale a quello in acqua, 20 su 20 |
| M5 | **la pagina regge:** 20 allenamenti col pilota, Chromium e Firefox; finestra dell'allenamento a 1360x650 | 0 errori, 0 pixel fuori |

Collaudi da adattare dicendolo: `collaudo_allenamento.py` e `collaudo_allenamento_vento.py` (se provano il pulsante del livello).

## Rischi

- I numeri a caso consumati in più cambiano vento e rivali di un allenamento a parità di seme: chi confronta un allenamento di prima con uno dopo vede regate diverse (non succede nel torneo).
- Esperti e principianti insieme non sono mai corsi nella stessa regata: possono uscire contatti o scene nuove. È proprio quello che le registrazioni devono far vedere; se escono errori della pagina, il file dell'errore li raccoglie.
- Un principiante in mezzo agli esperti segue la sua guida da principiante anche alla boa: niente regole nuove fra livelli diversi.

**Versione:** 1.4.42. Sonnet basta per il codice, Opus per il controllo M2. Lavoro: mezza sessione.

## Esito (14 dicembre 2026, 1.4.42)

- **M1 passa:** polare e raffiche identici carattere per carattere, `impronta1b.js` 25 corse identiche; giro mirato su GitHub con la patch (Chromium e Firefox): torneo (4 modi), storico dei rivali, Coach, freccia, avversari di Deriva, partenze, allenamento, vento dell'allenamento, versione del torneo: 18 esiti OK. Nel collaudo delle partenze la riga informativa «criteri della partenza» è FALLITO in Chromium (esperti 1,7% di richiami contro 0%): **uguale col gioco senza patch** (giro del 14 dic, solo partenze), quindi c'era già.
- **M2 passa:** con `__sv.misti` forzato, allenamento identico alla 1.4.41 (tag, livello col pulsante) 40 regate su 40 (semi 9101-9120, due livelli).
- **M3 passa:** 1000 allenamenti, esperti 2058 su 4000 (51,4%, soglia 47-53%); con 3 rivali visti 0-3 esperti, con 5 visti 0-5.
- **M4 passa:** 20 regate su 20 col livello in acqua uguale al rivale, scritto nella registrazione e nella riga degli avversari, senza pulsante, «avversari=misti».
- **M5 passa:** pannello e riquadro a 1360x650 e 768 senza eccessi (A5), in Chromium e Firefox.
- **Errore del metro, corretto:** la prima M4 dava 0 su 20 perché leggeva la registrazione prima del primo passo (si apre lì): ora fa un passo prima di leggere.

## Voce 196: mai tutti uguali (via di Ale, 18 dicembre 2026; criteri scritti prima del codice)

**Perché (oss. 166):** il sorteggio «ognuno per conto suo» ha dato cinque principianti su cinque (1 volta su 32).
**Regola nuova:** prima si sorteggia **quanti** esperti, poi **quali**. Con *n* rivali gli esperti sono *n*/2 arrotondato in giù o in su, a testa o croce (con 5: 2 o 3; con 3: 1 o 2); i posti degli esperti si mescolano a sorte. Chi entra scelto a mano prende il livello lasciato libero da chi esce, così il conto resta quello; chi resta in acqua tiene il suo (come nella 1.4.42). Numeri: ipotesi nostra, finché il campionato vero non dirà le sue quote.

| | Criterio | Soglia |
| --- | --- | --- |
| N1 | fuori dall'allenamento niente cambia | `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` al bit; `"misti"` si usa solo nell'allenamento (letto nel codice) |
| N2 | con il livello forzato (`__sv.misti`) l'allenamento è identico al bit a quello della 1.4.42 | A1, A2, A6, A7 di `collaudo_allenamento.py` verdi, 20 su 20 dove c'è il confronto |
| N3 | il conto: 1000 allenamenti a 6 barche e 1000 a 4 | esperti sempre 2-3 su 5 e 1-2 su 3; ognuno dei due casi fra il 45 e il 55%; ogni posto esperto fra il 45 e il 55% |
| N4 | scelte a mano: 200 allenamenti con 1-3 rivali scelti | conto ancora 2-3 su 5 (1-2 su 3) in almeno 195 su 200 (le eccezioni possibili: persone già in acqua che restano col loro livello); il livello in acqua uguale a quello scritto, 200 su 200 |

**Collaudi da adattare, dicendolo:** `collaudo_allenamento.py` A8 (M3 voleva visti tutti i casi da 0 a 5 esperti: ora 0, 1, 4, 5 non devono uscire mai).
