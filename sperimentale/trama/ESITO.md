# Cosa dicono 900 persone e 2700 carriere (29 dicembre 2026)

Conferma su semi 1001-1300, mai guardati prima: 300 persone per tipo (scarso, medio, forte), risposte a caso. Uscite intere: `conferma-1001-1300.txt` (coi rimedi) e `conferma-senza-rimedi-1001-1300.txt`. Una carriera raccontata: `racconto-1007.txt`. Le prove per scegliere i rimedi: semi 1-200.

**Un errore mio, corretto a metà:** T8 come l'avevo scritto non misura niente. Rispondendo diversamente cambia anche la fortuna, quindi le strade divergono comunque: nel giocatore forte 93% fra sì e no, ma 92% fra no e no con un altro seme. L'ho sostituito con T8b, **aggiunto dopo aver visto i primi numeri**.

| | Scarso | Medio | Forte | |
| --- | --- | --- | --- | --- |
| T1 stagioni senza proposte / proposte a stagione | 0% / 4 | 0% / 4 | 0% / 4 | passa |
| T2 storie che non escono mai | nessuna | | | passa; la più rara è la chiamata a metà stagione, 5% delle persone, sul limite |
| T3 scelte ovvie | 7 «ovvie»; 5 risposte con solo seguiti buoni | | | **non passa** |
| T4 rivede una scelta di una carriera prima | 82% | 83% | 81% | passa; ma sono solo 6 seguiti su 100 |
| T5 seguiti che non tornano, **senza rimedi** | 9% | 9% | 9% | **non passa** |
| T5 coi tre rimedi | 0 | 0 | 0 | passa |
| T6 risposte con un seguito (soglia 50%) | 44% | 47% | 47% | **non passa, di poco** |
| T6 seguiti che arrivano l'anno dopo o più tardi (soglia 33%) | 35% | 33% | 28% | il forte non passa |
| T7 proposte già viste, 3ª carriera (soglia 25%) | 68% | 63% | 69% | **non passa** |
| T7 tolti Coach, campo e sfida | 27% | 27% | 38% | **non passa** |
| T8b sempre sì contro sempre no: stagioni in finale | 0 / 1% | 24 / 40% | 84 / 98% | le scelte pesano: chi dice sempre sì sale prima e vince meno |

## Cosa non torna nella trama

1. **Un seguito su undici parla di qualcuno che non c'è più:** ha smesso, corre su un'altra barca, o non è più il tuo compagno. Tre rimedi, provati: chi ha un conto in sospeso con te non smette; se corre altrove, il seguito aspetta che vi ritroviate; se non può più tornare, il gioco tace.
2. **Coach, campo e sfida sono metà di tutte le proposte,** e sono sempre uguali. È la causa principale delle ripetizioni.
3. **Sul Gennaker ci sono poche storie:** il giocatore forte ci passa metà delle stagioni e rivede le stesse.
4. **Troppo facile dire sì:** beneficenza, lamentele, vai o resta, il rivale dei contatti, la squadra che chiude. Il sì non ha un prezzo.
5. **Troppo facile dire no:** «doppio o niente», perché arrivare nei primi due su 24 riesce 10 volte su 100. Anche il matrimonio pende verso il no.
6. **Senza seguito:** «il titolo da difendere» e «la stagione nera» decidono la barca, ma in `TRAMA.md` nessuno ha scritto cosa ne viene dopo.
7. **Il no non ha mai un seguito** in 12 scelte su 32, contro la regola 4 di `TRAMA.md`.

## Lo strumento era già sbagliato in un punto

`controllo.js` confronta le schede coi numeri del gioco. Al primo lancio ha trovato un errore mio: nella sfida persa l'elenco dava +20 a chi è fra i primi 10, il gioco no. Veniva da una frase imprecisa in `TRAMA.md`, corretta. I numeri qui sopra sono quelli dopo la correzione; 13 confronti su 13 tornano.

## Cosa non dice

- Se una storia piace.
- **Quasi tutte le probabilità sono ipotesi mie:** i punti 4 e 5 giudicano le mie ipotesi, non un gioco che esiste. Dicono dove la trama scritta non dà un motivo per esitare. I punti 1, 2, 3, 6 e 7 dipendono molto meno dai numeri.
- Il giocatore scarso, con queste forze, non vince mai un titolo: non so se è realistico.
- Niente barche: il pezzo sul gioco vero (stagioni in Deriva) è il passo dopo.
