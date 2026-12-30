# Centinaia di carriere: la trama torna? (voce 224)

**Idea di Ale, 29 dicembre 2026:** far giocare al computer centinaia di carriere, la prima, la seconda e la terza, col curriculum che passa dall'una all'altra, per vedere se trame e scelte tornano. Sostituisce `sperimentale/carriera-storie/` (27 dicembre), fatta con le regole di prima.

`carriere.js`: la stessa persona gioca 3 carriere da 4 stagioni con le regole di `docs/TRAMA.md`. **Niente barche:** l'ordine d'arrivo è sorteggiato secondo la forza. Tre giocatori (scarso, medio, forte), tre modi di rispondere (sempre sì, sempre no, a caso).

**Cosa non può dire:** se una storia piace. **Ipotesi di Claude:** quasi tutte le probabilità delle scelte che nel gioco non ci sono ancora, e quanto spesso arriva una proposta. Quelle del nuovo, della sfida e del campo sono quelle del gioco.

L'elenco (una scheda per scelta) è `js/avvenimenti.js`, **lo stesso file che legge il gioco** (dalla 1.4.99, voce 226); `elenco.js` lo carica, `mappa.js` disegna la pagina `mappa.html`, `confronto.py` gioca le stagioni nel gioco vero e le confronta con la 1.4.98 e con lo strumento.

Uso: `node carriere.js 1 300`; solo quello che nel gioco c'è già: `node carriere.js 1 300 '{"solo":1}'`. Chi ha qualcosa in sospeso con te non sparisce (`TRAMA.md` §1, regola 11): è acceso di suo; com'era prima: `'{"tace":0,"resta":0,"aspetta":0}'`. Una carriera raccontata: `node carriere.js --racconta 7 medio caso`.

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

## La parola data: criteri scritti prima di lanciare (29 dicembre 2026)

Prova su semi 1-200, conferma su 7001-7300, risposte a caso.

| | Domanda | Soglia |
| --- | --- | --- |
| P1 | torna senza stancare | una promessa chiesta nel 50-90% delle stagioni; mai due nella stessa stagione, mai la stessa persona due volte di fila |
| P2 | né regalata né impossibile | mantenute fra 35 e 65% per ogni giocatore; per ogni persona che chiede, fra 25 e 75% |
| P3 | riempie la terza carriera | stagioni senza nessuna storia, promesse comprese: al massimo 20% per ogni giocatore |
| P4 | non è ovvia | sì meno no al massimo 0,5, come T3 |
| P5 | il molo non è solo per i campioni | alla fine, più mantenute che mancate almeno nel 30% dei giocatori scarsi |
| P6 | non rovina il resto | T1 fra 3 e 6; T5 zero |

## Strumenti della revisione (30 dicembre 2026)

Risultati in `docs/REVISIONE-AVVENIMENTI.md`, appunti in `APPUNTI-REVISIONE.md`, uscite in `revisione/`.

- `node revisione.js A B` (criteri e verdetti), `--sensibile A B` (24 elenchi con le probabilità cambiate), `--guasti A B` (cinque errori apposta)
- `node forzata.js A B > pezzo.json`, poi `--somma pezzi…`: cosa sposta una risposta sola
- `node smentite.js A B`: frasi smentite dai fatti, sempre no contro sempre sì (`GUASTO=1`: errore apposta)
- `python gioca_vero.py --semi A-B`: carriere intere nel gioco coi pulsanti veri; lento, su GitHub con `misura.yml`
- `python revisione/salvataggi_vecchi.py v1.4.99 …`: salvataggi delle versioni prima, aperti con quella di adesso
- `ELENCO=file` davanti a ogni `node`: prova una copia dell'elenco senza toccare il gioco
