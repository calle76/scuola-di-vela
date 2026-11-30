# Proposta: voce 128, trofei e proclamazione

**Pezzi 1 e 2 fatti nella 1.3.92 (30 nov); pezzo 3 (proclamazione) da fare** (Ale: «la proclamazione piace»). Il pezzo 2 è diventato un segno sulla moviola, non una moviola che parte da sola (Ale: «si può vedere o no»). Fermata 1 del 30 novembre 2026 (Opus): Idea di Ale (30 nov): «inserire momenti per i trofei, non solo una classifica», con una scena per il campione. **Tempo che merita:** due o tre giornate, in tre pezzi che si possono fare uno alla volta.

## Com'è oggi

Alla fine di un torneo, di una tappa o della finale c'è una tabella con i punti, il posto («2° su 6») e, per la finale, l'albo d'oro (`albTesto`, le ultime 5 finali). Niente scena e niente oggetti da conservare. Il gioco però registra già molto:
- la moviola (`js/moviola.js`) tiene tutta la regata di tutte le barche;
- le righe del torneo hanno i secondi alla linea (`l`), alla prima boa (`b`), i fuori linea (`x`) e i contatti (`c`);
- lo storico dei rivali sa chi ti ha battuto e quante volte.

## Il modello proposto, in tre pezzi

**Pezzo 1 — Bacheca e coppe (dati, nessuna scena).** Un riquadro «Bacheca» nel menu del torneo:
- **Coppe dei circuiti:** tappa dello zonale, circuito zonale, circuito nazionale, finale. Ognuna con nome inventato (per esempio «Coppa della Baia delle Sette Vele») e la data.
- **Coppa challenge della finale, che passa di mano:** ha i nomi dei vincitori incisi uno sotto l'altro. Se la vinci la tieni; alla finale dopo torna in palio, e se la perde la bacheca dice chi te l'ha tolta. L'albo d'oro di oggi diventa le sue incisioni.
- **Con l'amico:** una coppa vostra, per nome dell'amico, con la conta delle sfide (finali e nazionali con lui: quante a te e quante a lui).
- **Premi dai fatti,** che si possono vincere anche non arrivando primi:
  - «partenza perfetta»: sulla linea entro 1 s dal via;
  - «fair play»: nessun contatto con colpa in tutto il torneo;
  - «rimonta»: ultimo alla prima boa e poi sul podio;
  - «senza penalità»: un torneo intero senza punti di penalità né giri.

**Pezzo 2 — Il momento decisivo (moviola automatica).** A torneo o finale chiusi, si apre la moviola sui 25 s in cui il tuo posto è migliorato di più nella regata che ha deciso la classifica: per esempio il sorpasso alla boa o l'arrivo al fotofinish. Serve una riga in più nella registrazione: il tuo posto ogni secondo. Se non c'è un sorpasso, si mostrano i 20 s prima del tuo arrivo. Si salta con un tasto. Non c'è fisica nuova: è la moviola di oggi, aperta nel punto giusto.

**Pezzo 3 — La scena della proclamazione (idea di Ale).** Dopo la moviola, nel campo di regata: le altre barche in cerchio attorno al vincitore, che fa un giro lento in mezzo; bandiere sulla barca della giuria e tromba (il suono c'è già). Si salta con un tasto. Con l'amico la vedono tutti e due quando la finale si chiude nella propria pagina, quindi chi aspetta la vede quando carica l'ultimo file. Il vincitore può anche essere l'amico (il fantasma al centro) o un rivale.

**Ordine consigliato:** prima 1, poi 2, poi 3. Il pezzo 1 è solo dati e testo; il 2 usa la moviola; il 3 è il più lungo da fare bene a vedersi.

## Cosa dicono le fonti

Per bacheca, premi e coppe non servono fonti: sono invenzioni del gioco, con nomi inventati e senza titoli che sembrino ufficiali (principio 5: niente «campione italiano»). Tradizioni vere, come il vincitore buttato in acqua o il giro d'onore con le barche in fila: entrano solo con una fonte scritta o un video (principio 4). Finché non c'è, la scena si chiama «festa», non «tradizione».

## Criteri (attese nostre, scritte prima)

| # | Criterio | Soglia |
| --- | --- | --- |
| T1 | Premi calcolati giusti: tornei costruiti dal collaudo con i fatti noti (linea a 0,8 s e a 1,2 s, un contatto con colpa, rimonta) | tutti i casi giusti, almeno 20 |
| T2 | La coppa challenge passa di mano: 30 finali in fila a numeri | incisioni e detentore giusti in tutte |
| T3 | Il momento decisivo: regate costruite con un sorpasso noto | la moviola si apre entro 5 s dal sorpasso in almeno 9 casi su 10 |
| T4 | Salvataggi vecchi (senza bacheca) | si aprono, e la bacheca nasce vuota con l'albo d'oro di prima |
| T5 | Regate invariate | confronti al bit dei collaudi identici (niente cambia in acqua prima della fine) |
| T6 | Pannello 1360x650 e due browser | bacheca col caso peggiore senza eccesso; Chromium e Firefox |
| T7 | Scena saltabile e senza errori | 0 errori della pagina, tasto per saltare in ogni momento |

**Costanti nuove, tutte ipotesi nostre:** finestra della moviola 25 s (20 s di ripiego); «partenza perfetta» entro 1 s; «rimonta» dall'ultimo alla prima boa al podio.

## Rischi

- I premi dai fatti dipendono da dati che oggi si scrivono solo nelle righe del torneo: per le regate senza torneo non ci sono (vale solo per tornei, tappe e finale).
- Il salvataggio cresce: poco (righe di testo).
- La scena del pezzo 3 deve restare leggera a 1360x650 e sul PC di Ale; si misura il tempo di disegno.

## Cosa serve da Ale

Il via, pezzo per pezzo o tutto insieme. E una scelta di gusto: i nomi delle coppe, inventati da me o da lui.
