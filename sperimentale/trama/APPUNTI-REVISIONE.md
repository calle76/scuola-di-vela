# Appunti della revisione degli avvenimenti (notte del 29-30 dicembre 2026)

Istruzioni: `docs/PROMPT-REVISIONE-AVVENIMENTI.md`. Rapporto finale: `docs/REVISIONE-AVVENIMENTI.md`. Qui, in ordine di tempo, tutto quello che ho provato, anche andato male. Il gioco (`index.html`, `js/`) non si tocca.

## 23:55 — Lettura

Letti: STATO, DA-FARE, TRAMA, CARRIERA, PROPOSTA-USURA, `js/avvenimenti.js`, `nuovo.js`, `inverno.js`, `tappa.js`, `diario.js`, `usura.js`, strumento, ESITO, DECISIONI del 29 dicembre.

**Già visto prima di scrivere i criteri** (lo dichiaro, perché non sono numeri «mai guardati»): ho rilanciato `node carriere.js 1001 1300` e l'ho confrontato con `conferma-1001-1300.txt`. **Il file salvato è vecchio:** ha `torna: 0.4`, cioè è di prima delle decisioni di Ale su seconda e terza carriera. Quindi la tabella principale di `ESITO.md` non descrive più l'elenco di oggi (es. scarso in Deriva 56% allora, 28% adesso; T7 senza fisse 27/34/58 allora, 15/24/46 adesso). I criteri T e P restano con le loro soglie.

## 00:20 — Criteri nuovi, scritti prima di misurarli

Le soglie sono attese mie, senza fonte. Prova: semi 1-300. Conferma: semi 20001-20300, mai usati da nessuno. Tre tipi, risposte a caso se non detto altro. T1-T8 e P1-P6 restano come in `README.md`.

| | Domanda | Soglia |
| --- | --- | --- |
| N1 | varietà | Coach, campo, sfida e regata dei migliori al massimo un terzo delle proposte; almeno 8 schede diverse a carriera (mediana), in ognuna delle tre |
| N2 | ritmo dentro la stagione (8 momenti in stagione, uno alla fine, uno d'inverno) | proposte attaccate a un'altra (momento prima) al massimo 40%; stagioni con 4 o più momenti di fila pieni al massimo 5%; stagioni con 4 o più momenti di fila senza proposte né seguiti al massimo 10%; stagioni con 3 o più seguiti nello stesso momento al massimo 5% |
| N3 | effetti a vuoto o che si annullano | seguiti sulla barca dell'anno dopo che non possono cambiare niente (sei già sulla barca più alta, è l'ultima stagione, la barca è già decisa da altro): al massimo 20%; stagioni con due o più spinte che si annullano (somma sotto 0,1): al massimo 10% di quelle che ne hanno due |
| N4 | strade senza uscita | chi scende di barca e ha ancora 4 stagioni davanti risale almeno nel 90% dei casi; dopo un rancore del circolo l'occasione per rimediare arriva almeno nel 50%; seguiti nati e mai detti (taciuti o ancora aperti alla fine) al massimo 10% di quelli rimandati |
| N5 | scelte che un tipo non vede mai | schede viste da meno del 5% delle persone di quel tipo: al massimo 2 per tipo |
| N6 | effetti veri | seguiti che sono solo una frase: al massimo un terzo; con la risposta a quella sola scheda forzata sì/no, almeno metà delle schede sposta qualcosa (barca, finali, titoli, circolo, fiducia) oltre il rumore |
| N7 | chi impara | chi ripete quello che gli è andato bene ha al massimo 15 punti in più di seguiti buoni di chi risponde a caso; schede con la stessa risposta migliore, netta (oltre 0,5), per tutti e tre i tipi: al massimo un quarto |
| N8 | contraddizioni sulla stessa persona nella stessa stagione | al massimo 1% delle persone; il controllo deve trovare un errore messo apposta |
| N9 | l'effetto grosso arriva più avanti (regola 5) | effetti grossi (barca decisa, spinta da 0,3 in su, squalifica, chi cresce o se ne va) nella stessa stagione: al massimo un terzo; schede il cui seguito dà qualcosa da fare: almeno metà |
| N10 | due partite non si somigliano | storie in comune fra due persone dello stesso tipo, prima carriera (comuni diviso totale): mediana al massimo 60% |
| N11 | scelte collegate fra loro | proposte che nascono da una scelta fatta prima: almeno un quinto |

**Sensibilità:** venti elenchi in cui ogni probabilità è moltiplicata a caso per 0,5, 1 o 1,5, più quattro tutti insieme (tutte a metà; tutte una volta e mezza; buone su e cattive giù; il contrario). Una conclusione **regge** se il verdetto è lo stesso in almeno 22 elenchi su 24; se no **dipende dai numeri**.

**Gioco vero:** G1 `confronto.py` tutto uguale e V3 entro 5 punti; G2 collaudi collegati verdi; G3 carriere intere coi pulsanti veri: 0 errori di pagina, 0 finestre senza uscita, dopo aver ricaricato la pagina stesso salvataggio e stessa finestra; G4 salvataggi delle versioni 1.4.92-1.4.99 aperti senza errori e senza perdere niente; G5 finestre a 1360x650 senza pixel di troppo.

## 00:45 — Criteri N, prova e conferma

`node revisione.js 1 300` e `20001 20300` (uscite in `revisione/`). **I verdetti sono gli stessi sui due gruppi.** Il controllo a `--guasti`: 5 errori messi apposta, 5 trovati.

- Passano: T1, T5, T7 senza fisse, N1 varietà, N2 attaccate, N2 seguiti insieme, N4a, N7a, N7b, N10.
- Non passano: T2 (chiamata 3-4%), T3, T6a, T6b, T7, P2, P4, N1 fisse (51-55%), N2 pieni (10-15%), N2 vuoti (14-21%), N3a (46-57% a vuoto), N3b, N4b (rimedio 14-40%), N4c (20-28%), N5 scarso (6 schede), N6a (35-43%), N8 (3-11%), N9a (48-71%), N11 (1%).
- **N8 è largo:** conta anche due fatti separati nella stessa stagione. Aggiunto dopo aver visto i numeri, e quindi dichiarato: solo quelle dette nello stesso momento, 6 / 4-5 / 1% (scarso / medio / forte). Resta sopra 1% per scarso e medio.
- N3a, perché a vuoto: ultima stagione della carriera 17-24%, barca già decisa da un'altra scelta 11-14%, spinta verso l'alto quando sei già sul Gennaker 3-19%, «a terra» sul Fiocco dalla seconda carriera 2-9% (nello strumento non scendi, perché la Deriva non c'è più).

## 00:55 — N6b, risposta forzata: soglie scritte prima di lanciare

600 persone per tipo (semi 30001-30600); per ogni scheda si forza solo quella risposta, sì o no, il resto a caso con gli stessi dadi. Conta chi la incontra. «Sposta» = differenza oltre 3,5 errori standard **e** oltre: barca media 0,1 gradini; finali 0,3 su 12 stagioni; barche con titolo 0,05; posto medio 0,3; circoli cambiati 0,15; fiducia 0,2.
