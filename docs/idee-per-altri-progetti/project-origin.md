# Idee dalla Scuola di vela per Project Origin

*Scritta il 29 novembre 2026 da Claude nella sessione della Scuola di vela, su richiesta di Ale, dopo uno sguardo veloce alla cartella `project-origin` (solo lettura). **Sono proposte da valutare nella sessione di Origin, con le sue regole**: il MANIFESTO e le consegne congelate prevalgono. Niente qui va applicato senza passare da quei documenti.*

## Cosa abbiamo imparato oggi nella Scuola di vela

Lavorando sulle voci della guida dei rivali abbiamo misurato dove se ne andava il tempo: quasi tutto in attese (prove una dopo l'altra, misure ripetute, PC lento e caldo), non in lavoro. I rimedi qui sotto sono quelli dei professionisti, adattati.

## Cosa Origin fa già, e bene (da tenere)

- **L'oro:** misure di riferimento congelate, confronto bit per bit.
- **I mutanti** (`FASE_6_REGIME_ORO_NUOVO.md` §7): la Scuola di vela li ha presi da qui (voce 115).
- Soglie e decisioni scritte prima, congelati che si riaprono parlando.

## Idee da valutare per Origin

1. **Misure su GitHub invece che sul PC.** Un giro di GitHub Actions che lancia uno script su molti semi, divisi in pezzi che girano in parallelo, e raccoglie le uscite in un file per versione. Il PC resta libero e non scalda. Nella Scuola: `.github/workflows/misura.yml`.
2. **Tante varianti nello stesso giro.** Ogni costante da scegliere si prova con 3-7 valori (e le combinazioni) insieme, mai uno alla volta. In un motore dove i comportamenti devono emergere conta ancora di più: tanti semi e tanti valori per giro.
3. **Un banco fisso invece di script usa e getta.** Origin ha decine di `applica_…`, `misura_…`, `conferma_…`, `cattura_oro_…`. È lo stesso segnale che avevamo nella Scuola: ogni domanda col suo strumento. Meglio una **batteria fissa** di scenari e misure con un lettore unico, che a ogni fase si allarga invece di ricominciare.
4. **L'oro salvato una volta per versione, usato dai giri.** Il giro misura solo la variante e confronta con l'oro salvato, senza rimisurare il motore com'è: metà del lavoro.
5. **Pezzi grandi.** Su GitHub ogni pezzo spende circa un minuto a prepararsi (installare Python e le librerie). Con pezzi piccoli la preparazione si mangia due terzi del tempo: meglio pochi pezzi grandi.
6. **Tempo massimo per fase o compito.** Si scrive all'inizio quanto tempo merita; superato, ci si ferma e si decide.
7. **Documenti in contesto più leggeri.** Il `CLAUDE.md` di Origin carica oltre 150.000 caratteri a ogni sessione: ogni sessione parte lenta e costosa. Nella Scuola il riordino (17 novembre) ha portato lo stato a una pagina e il resto in archivio. Da valutare contro il «criterio dell'elenco» di Origin, che è una scelta voluta: va discusso lì, non cambiato di nascosto.

## Da dove cominciare (consiglio)

Il 2 e il 3 rendono di più. L'1 e il 4 sono la base tecnica per farli costare poco.
