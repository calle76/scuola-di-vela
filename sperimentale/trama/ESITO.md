# Cosa dicono 900 persone e 2700 carriere (29 dicembre 2026)

> **Attenzione (30 dicembre):** la prima tabella è vecchia, è di prima delle decisioni di Ale su seconda e terza carriera. E «proposte a stagione» (T1) non è un risultato: dipende da `pCoach` e `pAvv`, ipotesi di Claude. Nel gioco vero sono 1,15. I numeri di oggi: `docs/REVISIONE-AVVENIMENTI.md`.

Conferma su semi 1001-1300, mai guardati prima: 300 persone per tipo (scarso, medio, forte), risposte a caso. Uscite intere: `conferma-1001-1300.txt` (coi rimedi) e `conferma-senza-rimedi-1001-1300.txt`. Una carriera raccontata: `racconto-1007.txt`. Le prove per scegliere i rimedi: semi 1-200.

**Un errore mio, corretto a metà:** T8 come l'avevo scritto non misura niente. Rispondendo diversamente cambia anche la fortuna, quindi le strade divergono comunque: nel giocatore forte 93% fra sì e no, ma 92% fra no e no con un altro seme. L'ho sostituito con T8b, **aggiunto dopo aver visto i primi numeri**.

**Rifatta la sera stessa con l'elenco del gioco (1.4.99):** due scelte in più (la regata dei migliori, «per un punto»), Lunardi sempre alla prima tappa, e «il circolo manda un altro» solo se il posto era tuo (trovato dal revisore: lo strumento lo diceva a tutti, 541 volte su 703 a torto). Stessi semi, stesse soglie; i numeri si sono mossi poco.

| | Scarso | Medio | Forte | |
| --- | --- | --- | --- | --- |
| T1 stagioni senza proposte / proposte a stagione | 0% / 4 | 0% / 5 | 0% / 5 | passa |
| T2 la storia più rara (soglia 5%) | chiamata a metà stagione, 5% | | | passa, sul limite |
| T3 scelte ovvie | 10 «ovvie»; 6 risposte con solo seguiti buoni | | | **non passa** |
| T4 rivede una scelta di una carriera prima | 80% | 81% | 82% | passa; ma sono solo 6 seguiti su 100 |
| T5 seguiti che non tornano, **senza rimedi** | 10% | 9% | 7% | **non passa** |
| T5 coi tre rimedi | 0 | 0 | 0 | passa |
| T6 risposte con un seguito (soglia 50%) | 43% | 47% | 48% | **non passa, di poco** |
| T6 seguiti che arrivano l'anno dopo o più tardi (soglia 33%) | 37% | 34% | 27% | il forte non passa |
| T7 proposte già viste, 3ª carriera (soglia 25%) | 67% | 64% | 75% | **non passa** |
| T7 tolti Coach, campo e sfida | 27% | 34% | 58% | **non passa**; nel forte pesa la regata dei migliori, che torna ogni volta che sei primo |
| T8b sempre sì contro sempre no: stagioni in finale | 0 / 1% | 23 / 40% | 83 / 98% | le scelte pesano: chi dice sempre sì sale prima e vince meno |

**Solo quello che nel gioco c'è già** (`solo-gioco-1001-1300.txt`): nessuna stagione vuota, 3 proposte a stagione, ma Coach, campo e sfida sono 56-79 su 100.

## Cosa non torna nella trama

1. **Quasi un seguito su dieci parla di qualcuno che non c'è più:** ha smesso, corre su un'altra barca, o non è più il tuo compagno. Tre rimedi, provati: chi ha un conto in sospeso con te non smette; se corre altrove, il seguito aspetta che vi ritroviate; se non può più tornare, il gioco tace.
2. **Coach, campo e sfida sono 40-52 proposte su 100,** e sono sempre uguali. È la causa principale delle ripetizioni.
3. **Sul Gennaker ci sono poche storie:** il giocatore forte ci passa metà delle stagioni e rivede le stesse.
4. **Troppo facile dire sì:** beneficenza, lamentele, vai o resta, la barca nuova, il rivale dei contatti, il Coach, la regata dei migliori (questa è un premio meritato: può andare bene così). Il sì non ha un prezzo.
5. **Troppo facile dire no:** «doppio o niente», perché arrivare nei primi due su 24 riesce 10 volte su 100. Anche il matrimonio e «per un punto» pendono verso il no.
6. **Senza seguito:** «il titolo da difendere» e «la stagione nera» decidono la barca, ma in `TRAMA.md` nessuno ha scritto cosa ne viene dopo.
7. **Il no non ha mai un seguito** in 13 scelte su 34, contro la regola 4 di `TRAMA.md`.

## Lo strumento era già sbagliato in un punto

`controllo.js` (tolto nella 1.4.99: gioco e strumento leggono lo stesso file) confrontava le schede coi numeri del gioco. Al primo lancio ha trovato un errore mio: nella sfida persa l'elenco dava +20 a chi è fra i primi 10, il gioco no. Veniva da una frase imprecisa in `TRAMA.md`, corretta.

## Cosa non dice

- Se una storia piace.
- **Quasi tutte le probabilità sono ipotesi mie:** i punti 4 e 5 giudicano le mie ipotesi, non un gioco che esiste. Dicono dove la trama scritta non dà un motivo per esitare. I punti 1, 2, 3, 6 e 7 dipendono molto meno dai numeri.
- Il giocatore scarso, con queste forze, non vince mai un titolo: non so se è realistico.
- Niente barche. Il gioco vero comandato da un programma: `confronto.py`.

## Cambi provati dopo

Stesse soglie, numeri scelti prima di lanciare, prova su semi 1-200 e conferma su 3001-3300, mai guardati prima.

- **Beneficenza, si può fare brutta figura** (Ale, 29 dicembre): sì meno no da +0,72 a +0,45 (soglia 0,5: passa di poco), e il sì non ha più solo seguiti buoni. Arriva ultimo il 42% dei giocatori scarsi, l'11% dei medi, quasi nessuno dei forti (1 su 488): **per chi è forte il rischio non c'è.** Gli altri criteri non si sono mossi di più di 2 punti.
- **Lamentele, uno dei tuoi può prenderla male** (Ale, 29 dicembre). Primo tentativo, 40 su 100: +0,45 sui semi 1-200 ma +0,52 nella conferma 4001-4300, **non passa**. Secondo, 50 su 100: +0,36 sui semi 1-200 e **+0,40 nella conferma 5001-5300** (prima del cambio, stessi semi: +0,77). Il resto si muove al massimo di 3 punti; «chiamata a metà stagione» era sul limite del 5% (T2) e in questo gruppo va appena sotto.
- **T5 non guardava i circoli** (errore di Claude): contava solo le persone sparite, non le frasi su un circolo che hai lasciato. Senza rimedi sono 186 su 28.824 seguiti (semi 5001-5300). Ora hanno il segno `casa` e aspettano che ci torni; coi rimedi, 0. Resta senza segno «va forte, nel tuo circolo» del nuovo.

## Le storie bastano per tre carriere? No

Con le regole di Ale del 29 dicembre (dalla seconda carriera niente Deriva, storie mai ripetute, quello che è aperto continua): 900 persone, semi 6001-6300; sui semi 1-200 lo stesso quadro. Contate senza Coach, campo, sfida e regata dei migliori, che sono circa 10 a carriera.

| | 1ª carriera | 2ª | 3ª |
| --- | --- | --- | --- |
| storie per carriera (scarso / medio / forte) | 9,7 / 10,1 / 10,5 | 7,7 / 8,6 / 7,8 | **2,8 / 3,5 / 2,1** |
| stagioni senza nemmeno una storia | 4 / 2 / 3% | 12 / 8 / 13% | **49 / 37 / 60%** |

Per averne una decina a carriera ne mancano circa 9 a persona; siccome non tutte escono a tutti, ne servono di più (stima di Claude: una quindicina), per il Fiocco e la terza barca. Una cosa rimasta aperta continua nella carriera dopo circa due volte su tre a persona.

## La parola data: funziona a metà

Criteri P1-P6 scritti prima (`README.md`). Primo tentativo sui semi 1-200: troppo facile (forte 80% mantenute; compagno 84%, sponsor 86%). Cambiate tre promesse; conferma su 7001-7300, 300 persone per tipo:

| | Scarso | Medio | Forte | |
| --- | --- | --- | --- | --- |
| P1 stagioni con una promessa (50-90%) | 53% | 53% | 60% | passa; mai due a stagione, mai la stessa persona di fila |
| P2 mantenute (35-65%) | 34% | 52% | 71% | **non passa** per lo scarso (di poco) e il forte; per persona da 44 a 73%, passa |
| P3 terza carriera senza storie (20%) | 8% | 7% | 7% | passa (prima 37-60%) |
| P4 non ovvia (0,5) | | | | 4 su 6; **non passano** circolo +0,76 e sponsor +1,01 |
| P5 più mantenute che mancate (30% degli scarsi) | 18% | 41% | 66% | **non passa:** il molo pieno resta per i bravi |
| P6 il resto | | | | T1 4-5, T5 zero: passa |

Da rifare: promesse misurate su chi gioca, non uguali per tutti. Tolto dall'elenco e dallo strumento il rivale che marca per rancore (regola 12 di `TRAMA.md`): chi se la prende lo racconta in giro.
