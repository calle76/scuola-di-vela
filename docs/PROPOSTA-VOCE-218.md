# Voce 218: rivali che decidono a turni, secondo la precedenza (fermata 1, 22 dicembre 2026; nessun codice)

Idea di Ale: nei gruppi di barche vicine decide prima chi ha la precedenza, poi chi deve cedere, conoscendo i piani già scelti.

## 1. Cosa resta dopo la 1.4.66

Fiocco, 24 barche, 300 regate della conferma (semi 217101-217200): 1750 contatti fra rivali, 5,8 a regata.

| Fase | Contatti | Regola più frequente |
| --- | --- | --- |
| prima del via | 686 (39%) | 10 (mure opposte): 305 |
| primi 60 s | 101 (6%) | 10: 82 |
| entro 40 m da una boa | 496 (28%) | 10: 265 |
| resto della regata | 467 (27%) | **10: 388 (83%)** |

- **Dopo il primo minuto, 653 contatti su 963 sono incroci fra mure opposte.** È lì che la 218 deve servire.
- I contatti ripetuti dalla stessa coppia entro 30 s sono pochi (24 su 1750): sono quasi tutti incontri nuovi.
- **In 1951 decisioni nuove su 5460 a regata (36%) nessuna scelta rispetta tutti i divieti**, e il rivale prende la meno peggio.

## 2. Cosa sanno oggi i rivali l'uno dell'altro (letto nel codice)

- **Chi sta evitando annuncia già la prua**, non solo la frenata (`nd214`, `u214`, `ndCede`). In `DA-FARE.md` c'era scritto «oggi solo la frenata»: era sbagliato.
- **Chi non sta evitando non annuncia niente.** Gli altri lo prevedono dritto sulla prua di adesso, anche se sta per virare, strambare o girare la boa.
- **L'ordine delle decisioni è quello dell'elenco delle barche**, non della precedenza. Ognuno decide per 2 s, in momenti diversi: chi cede può scegliere su un piano che l'altro cambia subito dopo.
- **Le scelte della guida nuova sono solo sulle stesse mure:** chi deve cedere poggia, orza o frena, non vira. È un limite che i turni non tolgono.

## 3. Fonte

**F229** (Čáp e altri, 2015; letto solo il riassunto): pianificare in ordine di priorità funziona bene in pratica, ma **non garantisce una soluzione**: chi viene per ultimo può restare senza strada. La variante in cui ognuno decide per conto suo arriva comunque a una conclusione. Da noi l'ordine lo danno le regole di regata.

## 4. Modello più semplice plausibile: due pezzi separati

- **A, annuncio.** Ogni rivale pubblica sempre la prua che vuole tenere, anche quando non evita: virata, strambata e giro di boa compresi. Gli altri lo prevedono mentre gira verso quella prua.
- **T, turni.** Fra rivali vicini (entro 30 m, `D_CEDE`) si decide nello stesso passo, prima chi non deve cedere a nessuno, poi gli altri. Se il piano di chi ha la precedenza cambia di oltre 10°, chi cede rifà la scelta, al più una volta al secondo (contro il «balletto»).
- **Cerchi di precedenza** (A cede a B, B a C, C ad A): decide prima chi ha il contatto più lontano nel tempo; a parità, l'ordine dell'elenco.
- **Il giocatore** non annuncia niente: i rivali lo prevedono dalla prua che si vede, come oggi, e per loro ha sempre già deciso.
- **Costanti nuove, ipotesi nostre:** 10° e 1 s.
- **Da dichiarare nel gioco, se entra A:** i rivali conoscono le intenzioni l'uno dell'altro; in acqua si vedono e si chiamano, ma non sempre.

## 5. Passi

**Passo 0, la causa prima della cura** (solo strumento). Per ogni contatto di regola 10 dopo il primo minuto, negli ultimi 5 s: (a) chi aveva la precedenza ha cambiato prua di oltre 10° senza averlo annunciato; (b) chi cedeva non aveva scelte permesse; (c) chi cedeva usava la guida vecchia (entro 20 m dalla boa, o in virata); (d) cedevano tutti e due; (e) altro. 30 regate per barca.
**Se (a) e (d) insieme sono meno del 25%, A e T non si costruiscono** e si propone altro: per esempio lasciar virare chi cede.

**Passo 1, anteprima** (10 semi, venti 6, 10 e 14, 24 barche, Deriva e Fiocco, 3 minuti). Otto varianti sugli stessi semi: guida senza pacchetto, B4, F2d30, B4+F2d30, A, T, A+T, A+T col pacchetto. Risultati divisi per fase, come chiesto da Ale: prima del via, primi 60 s, boe, resto. Indica, non decide.

**Passo 2, giro grande e conferma** della sola variante migliore, 100 semi ciascuno, i secondi mai guardati.

## 6. Criteri (attese nostre, scritte ora)

- **Principale:** contatti fra rivali in tutta la regata **almeno −15%** sull'estremo della fascia al 95%. Fiocco contro la 1.4.66; Deriva contro la guida «guardano tutte» senza pacchetto. Con 300 regate la fascia è larga circa ±4-6 punti: serve una stima attorno a −20%.
- **Dove deve agire:** mure opposte dopo il primo minuto, almeno −20% nella stima.
- **Guardie della 216 (§9), uguali:** contatti e colpe del pilota, partenze, arrivati, tempo d'arrivo (+2%), scuffie, fermi; boe sbagliate sulla fascia.
- **Zig-zag:** non oltre +10% (è il «balletto»).
- **Tempo di calcolo:** non oltre +20% per passo a 24 barche nella mediana, e il caso peggiore misurato in Chromium e Firefox.
- **Decisioni di Ale da spuntare nel codice prima del primo giro:** nessun aiuto quando c'è di mezzo il giocatore; niente informazioni nascoste sul giocatore; spento dove non è confermato.

## 7. Rischi

- Può non servire: la 114 e le frenate nuove della 216 sembravano buone e hanno peggiorato. Per questo c'è il passo 0.
- Con l'annuncio chi cede può fidarsi di una virata che poi non parte: va contato quante volte succede.
- Vicino alle boe (entro 20 m) decide la guida vecchia: lì A e T agiscono poco. Le boe restano il punto debole.

## 8. Cosa serve da Ale

Il via al passo 0 e, se dà ragione all'idea, al passo 1. Il gioco non si tocca fino alla conferma.
