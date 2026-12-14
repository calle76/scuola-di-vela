# La carriera, in una pagina

**Riscritta il 13 dicembre 2026, notte, con Ale (voce 185, carriera aperta).** Sostituisce la pagina del 28 novembre, che è in `archivio/CARRIERA-28nov.md`. Vale per Deriva, Fiocco e Gennaker (la Tattica sta dentro il Gennaker). **Sulla carriera vale questa pagina**, per il resto `IL-GIOCO.md`. Il perché di ogni scelta è in `PROPOSTA-CARRIERA-APERTA.md` §9-22 e in `DECISIONI.md`; i numeri vengono dalle simulazioni in `sperimentale/carriera-185/` (`corto.js`, `aperta.js`).

Accanto a ogni cosa:
- **[deciso]**: l'ha deciso Ale;
- **[proposta]**: l'ha proposta Claude e aspetta un sì;
- **[ipotesi]**: è un numero di Claude, da rifare quando le barche ci saranno;
- **[nel gioco]**: c'è già nel gioco di oggi.

## 1. Il principio [deciso]

La carriera è **diversa a ogni partita**. Non c'è un percorso giusto: accetti qualcosa, rifiuti altro, e la carriera si costruisce da sé. Essere bravi dà più scelte; volere completare una cosa vuol dire rinunciare ad altre. Chi non vince resta in Deriva. Salire o scendere, se si è bravi, è questione di gusto e di occasioni. **La carriera non finisce:** a fine anno c'è il riassunto, e dal 10° anno ci si ritira quando si vuole, con il curriculum scritto nell'albo.

## 2. L'anno [deciso]

| Pezzo | Cos'è |
| --- | --- |
| **Stagione** | **una sola all'anno**, su una barca e in un ruolo. Campionato unico da 16 (niente zonale e nazionale), 4 tappe da **2 regate senza scarto**, batterie da 4 rimescolate a ogni tappa |
| **Finale** | i primi 6 del campionato, **3 regate**, tutti in acqua. Si conquista solo con la classifica |
| **Regate singole** [deciso, 13 dic sera, dopo le partite di carta] | una regata sola da **6 barche**, ognuna con un perché da valutare (`sperimentale/carriera-185/PROPOSTA-SINGOLE.md`). **Porta:** regata di prova sulla barca sopra, sempre nel giorno di una tappa (si osa: salti la tappa, e sulla tua barca molli); fra i primi 3 su 6, l'anno dopo il posto lassù è tuo; al massimo una all'anno; se hai mollato, la promessa può non valere. **Albo:** trofeo sulla barca della stagione, nell'altro ruolo, mai su una tappa; vinto, va nell'albo. **Fortuna:** una regata sola sulla barca sopra (mai una stagione), mai su una tappa, con lo stesso premio della porta. Tolti rimedio, prestito e trofeo sulla barca sotto |
| **Regate lunghe** | restano quelle del gioco (Ale: «quelle rimangono») |

Il conto (simulazione `corto.js`, [ipotesi]): circa **10 regate all'anno**, 100 in dieci anni. Il bravo arriva alla finale del Fiocco al 3° anno e a quella del Gennaker al 6° (circa 62 regate). Il titolo del Gennaker è raro, ed è voluto: è la cima.

## 3. Le barche e i ruoli [deciso]

- **Deriva:** il circolo ti iscrive sempre ed è la rete sotto. **Fiocco:** circoli, squadre e timonieri che cercano il compagno. **Gennaker:** gli sponsor, la barca costosa.
- **Prodiere giocabile** (F206): regoli il fiocco, e in poppa spinnaker o gennaker, e sposti il peso; il timoniere guidato dal computer timona e regola la randa. Sul Gennaker il prodiere ha anche la tattica generale e i salti di vento; il timoniere si occupa delle altre barche. Da timoniere comandi il compagno.
- **Il compagno viene con l'offerta.** Se resti sulla barca e se ne va, scegli fra due.

## 4. Le offerte e la barca come casa [deciso]

- A inizio anno arrivano le offerte di stagione: il circolo, **la tua barca** (ti richiama nel ruolo dove sei più forte), squadre e sponsor secondo la reputazione, la chiamata al timone della barca sopra dopo un titolo. Ognuna ha **una causa detta**.
- **Si appartiene a un tipo di barca**, non a una squadra. Con una stagione da squadra, da sponsor o da colpo di fortuna, quella barca diventa tua; il ruolo e la squadra possono cambiare. I prestiti e le prove non bastano.
- **La barca si perde** con 2 stagioni di fila fra gli ultimi 3, con la sfortuna, oppure lasciandola tu, per salire o per scelta. La reputazione resta: chi aveva la barca per merito di solito la ritrova entro 2 anni.
- **Il mondo si muove:** i rivali crescono, smettono, salgono di barca, e dalla barca sotto arrivano giovani forti.
- **Fortuna e sfortuna** (Ale: «non tutto deve essere giusto») stanno nel mondo, mai nelle regate. Una squadra chiude, uno sponsor taglia il budget, un posto va a un altro; oppure un timoniere si ritira e chiamano te. Sono rare, e la causa è sempre detta. **La fortuna porta una regata sola, non una stagione** (Ale, 13 dic sera). Va sopra la barca più alta mai corsa; due barche sopra la stagione (il Gennaker stando in Deriva) solo con un merito sulla barca in mezzo: una finale o una reputazione «buona» (Ale, 14 dic). [ipotesi: «buona» = 55]
- **Regate singole anche verso il basso** (Ale, 14 dic): a chi corre sul Fiocco o sul Gennaker può arrivare un invito sulla barca sotto, mai nel giorno di una tappa, sempre con un perché: la squadra te lo chiede (se la corri, quest'anno una stagione storta non ti costa il posto) o il Coach te lo consiglia (un trofeo per l'albo). [ipotesi: 0,3 all'anno, metà e metà] Misure: `sperimentale/carriera-185/PROPOSTA-SINGOLE.md`, fine.
- **Affidabilità** (Ale: «se molli non se lo dimenticano»): mollare vuol dire saltare a metà stagione una tappa di una barca tua. Costa offerte su **tutte** le barche per circa due anni; lasciare a fine anno o rifiutare un'offerta non è mollare. [ipotesi: −25 a mollata, +10 a ogni anno pulito, sotto 70 niente offerte di posto]

## 5. Il curriculum [deciso a novembre, allargato]

Cinque valori, mostrati **a fasce** (scarsa, discreta, buona, ottima):

| Valore | Da cosa |
| --- | --- |
| **Risultati** | piazzamenti in stagione, finale e regate singole |
| **Correttezza** | penalità e contatti con colpa, ogni 10 regate |
| **Costanza** | quanto cambiano i piazzamenti fra una regata e l'altra |
| **Preparazione** | lezioni, quiz, medaglie, la domanda e la manovra del Coach |
| **Affidabilità** | le mollate (§4) |

Chi ti prende guarda il valore che cerca: c'è chi vuole i risultati, chi la correttezza, chi l'affidabilità, chi lo studio. Così le offerte non dipendono solo da quanto vai forte. [proposta]

## 6. Il Coach [proposta, dalla voce 141]

- **Il Coach lo porta chi ti prende.** Il circolo ha il Maestro; ogni squadra del Fiocco e ogni sponsor del Gennaker ha il suo carattere: l'Esigente, l'Ambizioso, il Metodico, l'Entusiasta (`PROPOSTA-COACH-PERSONALITA.md`). Si cambia barca o squadra, si cambia Coach.
- **Gli obiettivi dell'anno li dà il Coach, a modo suo:** l'Esigente li decide, l'Entusiasta ti fa scegliere fra tre, il Maestro propone, il Metodico pianifica, l'Ambizioso alza l'asticella. Gli obiettivi devono essere **raggiungibili e misurati su di te**, per esempio «meno penalità dell'anno scorso», mai «una stagione senza penalità». I numeri si fissano quando si potranno misurare in regata.
- **A fine regata** propone al massimo **una domanda** su un contatto («perché Rossi è stato punito?»), solo sui tipi che il banco delle precedenze ha verificato, e **una manovra da riprovare**: una situazione nuova dello stesso tipo, non una copia. Sono facoltative. Conta la quota di riuscite, non il numero.

## 7. I rivali [deciso]

- **Flotte miste su ogni barca**, con più esperti salendo di barca. Il giocatore diventa esperto giocando: l'esperienza non dà vantaggi finti. Quanti esperti su ogni barca lo sceglie Claude, quando le barche ci saranno, e lo dichiara.
- **Imparano dai propri errori** (2 dic): la crescita va soprattutto alla fase in cui hanno sbagliato di più (`PROPOSTA-RIVALI-CHE-IMPARANO.md`).
- **Ricambio:** chi smette lo annuncia il Coach e resta nell'albo. Nomi da due liste approvate da Ale. Volti: [proposta].
- **La storia** [proposta]: una lista fissa di fatti. I 2-3 rivali con la rivalità più alta sono i tuoi rivali veri, ti marcano (voce 101) e il Coach li commenta.

## 8. Gioco libero [deciso]

Nel gioco finito: la carriera e, per ogni barca aperta, l'**Allenamento** (regata su misura) e il ripasso di lezioni e prove. Il «tutto aperto» diventa una modalità di prova nascosta per Ale e Lucio.

## 9. Cosa cambia rispetto al gioco di oggi

| Oggi (pagina del 28 novembre, in parte nel gioco) | Con questa pagina |
| --- | --- |
| tappe da 4 regate con lo scarto [nel gioco] | tappe da 2 regate senza scarto |
| zonale da 12 e nazionale da 12, si sale con la classifica [nel gioco in parte] | un campionato unico da 16 |
| finale ai primi 6 del nazionale, 4 regate [nel gioco] | primi 6 del campionato, 3 regate |
| trofei come tornei da 4 regate | trofei come regate singole, insieme a prova, prestito, rimedio |
| uno sponsor per livello, scala a 4 gradini, lo sponsor decide il livello | sponsor solo sul Gennaker; si appartiene a una barca; offerte di circoli, squadre e sponsor |
| curriculum a quattro valori | cinque valori, più l'affidabilità |
| un Coach (l'Esigente) [nel gioco] | il Coach di chi ti prende, con il suo carattere |

## 10. Ancora da decidere

0. **Prima di tutto, un prototipo di carta** (Ale, 13 dic notte: «Ok»; **fatto il 13 dic** e giocato da Ale quattro volte: `sperimentale/carriera-185/carta.html`; da lì calendario della stagione, finale in vista, regate singole con un perché): una pagina in `sperimentale/` senza regate. Ogni anno le offerte con le cause, la scelta, i risultati dai numeri di `corto.js`; dieci anni in un quarto d'ora, da giocare per Ale (e Lucio). Serve a capire se le scelte sono interessanti prima del codice vero.
1. Come portare tutto questo nel gioco, e in che ordine. Proposta di Claude: prima la Deriva con l'anno nuovo (stagione corta, regate singole, curriculum, Coach); poi il Fiocco con il prodiere; poi il Gennaker con le onde (voce 88) e gli sponsor. Ogni passo ha la sua proposta e le due fermate.
2. Le voci del piano del 28 novembre ancora aperte (banco delle precedenze, regola 18 dei rivali, domanda del Coach, storia, manovra da riprovare): restano, nell'ordine di `DA-FARE.md`.
3. Le richieste degli sponsor del Gennaker, quando il Gennaker entra nel gioco.
4. Le liste dei nomi e i volti.
