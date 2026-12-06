# Voce 119: errori dei giocatori salvati in automatico, e rifatti identici

*Proposta, 6 dicembre 2026 (Opus; via di Ale «vai con 118 e 119»: è la fermata 1, niente codice nel gioco finché Ale non dà il via).*

## Il problema

Quando qualcosa si rompe mentre si gioca, oggi il riquadro rosso dice «Errore interno: … [file.js:riga]» e, se c'è una regata registrata, il file ha una riga `X`. Non basta a rifare il caso:

1. **Fuori dai collaudi il caso non ha seme.** I venti, i caratteri dei rivali e i loro numeri di guida escono da `Math.random` senza seme (34 punti in `gioco.js`, `regate.js`, `avvio.js`; solo le tappe con un amico usano un seme, dalla 1.2.37).
2. **Il passo della simulazione segue il computer.** Ogni fotogramma avanza del tempo passato davvero (`dt`, al più 0,05 s): sullo stesso PC due regate con gli stessi tasti non sono uguali al bit.
3. **Il file della regata registra 10 righe al secondo,** non ogni fotogramma né ogni tasto all'istante giusto; e fuori dalle regate (lezioni, prove, navigazione) non c'è un file automatico.

Casi rimasti senza causa per questo: voce 22 («property "t"» in Firefox, Lucio), voce 17 (pilota incastrato prima del via), oss. 150 (rara). La 118 ha escluso che la 22 sia un nome sbagliato.

## Il modello più semplice plausibile: due parti

**Parte A, la fotografia dell'errore (piccola).** Al primo errore di ogni modo (regata, lezione, prova, navigazione), il gioco prepara un **file dell'errore** e lo tiene in memoria e in IndexedDB, **fuori dal giro delle ultime 5 regate** (si tengono gli ultimi 3 errori: ipotesi nostra). Dentro: versione, browser, messaggio e **pila completa** (`err.stack`, tutte le righe, non solo la prima), modo e istante, impostazioni, e lo stato delle barche (posizione, prua, velocità, sbandamento, mure, stato della guida dei rivali) all'istante dell'errore. Nel riquadro rosso compare un bottone **«Scarica il file dell'errore»**; lo stesso file sta anche nell'elenco delle registrazioni. Basta già a leggere *dove* e *in che situazione*.

**Parte B, il caso rifatto identico.**
- **Un seme in ogni modo.** All'apertura di regata, lezione, prova o navigazione il gioco estrae un seme e da lì in poi usa il generatore che c'è già (`stRnd`, mulberry32, lo stesso dei collaudi). Il gioco non cambia: cambia solo da dove escono i numeri a caso, non quanti né come si usano. Con `#collaudo` e `__seed` resta tutto come oggi.
- **Il tremolio dello schermo** (`disegno.js:180`) prende i suoi numeri da un generatore a parte, così il disegno non sposta i numeri della simulazione (oggi li consuma a ogni fotogramma con lo schermo che trema).
- **Il registro dei fotogrammi.** Per ogni fotogramma del modo in corso, in memoria: l'istante (`now`, il numero che riceve `tick`) e i cambi di tasti e di finestre (pausa, impostazioni, glossario) da un fotogramma all'altro. Circa 36 000 fotogrammi in 10 minuti; con i soli cambi, attese 0,5-1 MB in memoria (da misurare, R4). Va nel file dell'errore insieme al seme.
- **`tests/rifai_errore.py FILE`:** apre il gioco con `#collaudo`, riapre lo stesso modo con le stesse impostazioni e lo stesso seme, e chiama `tick` coi `now` e i tasti del file. Deve fermarsi sullo stesso errore, allo stesso fotogramma. Se nel modo si è cambiato qualcosa che il registro non sa rifare (per esempio un'impostazione cambiata a metà regata), lo dice e si ferma lì: non rifà un caso diverso.

## Criteri (soglie decise ora, prima di misurare: attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| R1 | **Rifatto identico senza errori:** 30 regate col pilota guidate dal vero ciclo dei fotogrammi (non `sv.fast`), con `dt` irregolari (da 8 a 50 ms a caso, seme fisso), scaricate e rifatte: posizioni di tutte le barche all'arrivo uguali al bit | 30 su 30, in Chromium e in Firefox |
| R2 | **Rifatto identico con l'errore:** 3 mutanti che lanciano un errore in un momento che dipende dallo stato (es. un rivale che cede da più di 4 s vicino alla boa), 10 regate ciascuno: lo stesso messaggio allo stesso fotogramma | 30 su 30 in tutti e due i browser; e il metro deve misurare: almeno 25 delle 30 regate arrivano davvero all'errore |
| R3 | **Anche fuori dalle regate:** una lezione e una navigazione libera con un errore finto | rifatte identiche, 5 su 5 ciascuna |
| R4 | **Costo:** tempo di un fotogramma e memoria del registro, su una regata lunga di 15 minuti | fotogramma +2% al più; registro sotto 2 MB |
| R5 | **Non-regressione:** `polare.js`, `raffiche_e_virate.js`, `impronta1b.js`; confronto al bit di `collaudo_coach_regata` e `collaudo_storico_rivali` con `__seed` (giro mirato su GitHub) | identici |
| R6 | **Pannello** a 1360x650 col riquadro rosso e il bottone, nel caso peggiore | nessun pixel di eccesso |
| R7 | **Partita vera:** una regata in una pagina caricata come la carica un giocatore (senza `#collaudo`), con un errore provocato a mano dalla console | il file si scarica, `rifai_errore.py` lo rifà |

## Costanti nuove (ipotesi nostre)

Errori tenuti: 3. Il registro dei fotogrammi copre tutto il modo in corso (nessun taglio), finché R4 regge; se non regge, gli ultimi 120 s più la fotografia di partenza del modo (da decidere dopo R4, dicendolo).

## Fonti

Nessuna fonte nautica: è uno strumento. È la pratica dei giochi con simulazione deterministica: seme più ingressi registrati, rigiocati coi passi uguali (la «moviola» dei giochi di corsa e di strategia). I semi e il generatore ci sono già (`stRnd`, `__seed`).

## Rischi

- **Altre fonti di caso nascoste:** `Date.now()` in `disegno.js:324` (scala della freccia, solo disegno: da controllare che non scriva nello stato), suoni (hanno già un generatore loro, `sRand`). R1 le trova: se una regata non torna al bit, si cerca la fonte prima di andare avanti.
- **Firefox arrotonda `performance.now()`** al millisecondo: non conta, perché si rifanno gli stessi `now` registrati, non i tempi veri.
- **Clic del mouse nei menu durante un modo:** la parte B rifà tasti e finestre; il resto lo dichiara non rifacibile (lo dice `rifai_errore.py`). Se nei casi veri capitasse spesso, è il passo dopo.
- **Il seme cambia i numeri a caso delle partite vere:** stessi valori possibili, stessa distribuzione; nessun collaudo usa partite senza `__seed`, quindi nessun confronto al bit si sposta (R5 lo controlla).

## Cosa serve da Ale

Il via. Se preferisce, si può dare il via alla sola parte A (mezza giornata, utile subito per Lucio in Firefox) e decidere la B dopo.
