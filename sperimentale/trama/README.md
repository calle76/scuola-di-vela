# Centinaia di carriere: la trama torna? (voce 224)

**Idea di Ale, 29 dicembre 2026:** far giocare al computer centinaia di carriere, la prima, la seconda e la terza, col curriculum che passa dall'una all'altra, per vedere se trame e scelte tornano. Sostituisce `sperimentale/carriera-storie/` (27 dicembre), fatta con le regole di prima.

`carriere.js`: la stessa persona gioca 3 carriere da 4 stagioni con le regole di `docs/TRAMA.md`. **Niente barche:** l'ordine d'arrivo è sorteggiato secondo la forza. Tre giocatori (scarso, medio, forte), tre modi di rispondere (sempre sì, sempre no, a caso).

**Cosa non può dire:** se una storia piace. **Ipotesi di Claude:** quasi tutte le probabilità delle scelte che nel gioco non ci sono ancora, e quanto spesso arriva una proposta. Quelle del nuovo, della sfida e del campo partono dai numeri veri del gioco.

`avvenimenti.js` è l'elenco (una scheda per scelta), `mappa.js` disegna la pagina `mappa.html` dallo stesso elenco, `controllo.js` dice se l'elenco e il gioco hanno ancora gli stessi numeri (voce 226).

Uso: `node carriere.js 1 300`. Una carriera raccontata: `node carriere.js --racconta 7 medio caso`.

## Criteri, scritti prima di lanciare (soglie: attese nostre)

| | Domanda | Soglia |
| --- | --- | --- |
| T1 | le scelte non sono rare | stagioni senza nessuna proposta al massimo 5%; proposte a stagione, mediana fra 3 e 6 |
| T2 | tutte le storie escono | ognuna almeno al 5% delle persone, in tre carriere |
| T3 | nessuna scelta ovvia | rispondendo a caso, seguiti buoni meno cattivi: fra sì e no differenza al massimo 0,5; e nessuna risposta ha solo seguiti buoni |
| T4 | le scelte tornano da una carriera all'altra | almeno la metà delle persone rivede nella 2ª o 3ª carriera una scelta della carriera prima |
| T5 | nessuna contraddizione | seguiti che parlano di chi ha smesso, o corre su un'altra barca: 0 |
| T6 | le scelte hanno effetti | almeno la metà delle risposte ha un seguito che si vede; almeno un terzo dei seguiti arriva la stagione dopo o più tardi |
| T7 | non si ripete | nella 3ª carriera al massimo 25% di proposte già viste nella 2ª |
| T8 | le scelte cambiano la strada | stesso seme, sempre sì contro sempre no: barche o circoli diversi almeno nel 60% dei casi |
