# Voce 110: collaudi su GitHub anche per le modifiche non ancora entrate

*Proposta, fermata 1 (29 novembre 2026 sera, Opus). Non tocca il gioco: solo `.github/workflows/collaudi.yml`.*

## Perché

La regola è «si committa solo a collaudi verdi», ma il giro completo su GitHub prova solo quello che è già su `main`. Per una modifica del gioco restano due strade, tutte e due cattive:

- collaudi lunghi sul PC col freno (più di un'ora per la 106; il 29 nov sera Ale: «se i collaudi erano lunghi non doveva farli GitHub?»);
- commit prima e giro dopo, come per la 1.3.86: se il giro è rosso, su `main` resta per un po' una versione rotta.

«Misura» e `controlli.yml` (voce 117) accettano già una patch. Basta fare lo stesso col giro dei collaudi.

## Modello più semplice

1. `collaudi.yml` riceve un ingresso nuovo, `patch` (percorso nel repository; vuoto = come oggi). Se c'è, ognuno degli 8 pezzi la applica con `git apply` prima di `lancia_tutti.sh`.
2. Il criterio G6 («niente scritto nel repository») confronta lo stato prima e dopo i collaudi, come in `controlli.yml`, così la patch non risulta come «file cambiato».
3. **Come si lavora:** la modifica del gioco si scrive, si salva come patch in `sperimentale/voce-N/` (`git diff js/ > …`), si committano **solo la patch e i collaudi nuovi** (il gioco su `main` non cambia), si lancia `gh workflow run collaudi.yml -f patch=… [-f solo=…]`, si legge il giro per intero. Se è verde si applica la patch al gioco e si fa il commit della versione; il giro dopo il push è quello di `controlli.yml` (voce 117).
4. Il riepilogo del giro dice in cima quale patch ha provato, così un giro con la patch non si confonde con uno del gioco com'è.

## Criteri (soglie nostre, scritte adesso)

| # | Cosa | Soglia |
| --- | --- | --- |
| P1 | Senza patch il giro è identico a oggi: stessi collaudi, stessi esiti sullo stesso commit (confronto con il giro della 1.3.86) | stesso elenco di rossi e verdi |
| P2 | Con una patch che non cambia niente (solo un commento) il giro è verde come senza | sì |
| P3 | Con un mutante (`sperimentale/mutanti/i1.patch`, `-f solo=invarianti`) il collaudo giusto diventa rosso, in tutti e due i browser | 2 su 2 |
| P4 | Il riepilogo nomina la patch in cima | sì |
| P5 | G6 resta valido: con la patch applicata un file scritto da un collaudo si vede ancora (controprova: un collaudo finto che scrive un file, una volta) | rosso |

## Rischi

- **Patch vecchia:** se `main` cambia dopo che la patch è stata scritta, `git apply` fallisce e il giro diventa rosso subito, con un errore chiaro. Va bene: si rifà la patch.
- **Collaudi che leggono `git`:** quattro collaudi confrontano con versioni vecchie (`fetch-depth: 0`); la patch non tocca la storia, quindi non cambiano.

## Lavoro

Un'ora: dieci righe nel file, un giro senza patch (P1, si può usare il giro notturno), due giri corti con `solo` (P2, P3), la controprova di G6. Sonnet basta.

## Esito (29 novembre 2026 sera)

`collaudi.yml` accetta `-f patch=…` (con `solo` e `veloce`), il riepilogo nomina la patch in cima, G6 confronta lo stato prima e dopo i collaudi, e giri con patch diverse non si fermano a vicenda.

| # | Risultato |
| --- | --- |
| P1 | Da vedere sul primo giro notturno senza patch col file nuovo (il giro della 1.3.86, 46285105199, era ancora col file vecchio). Il giro mirato 46294250324 (senza patch, `solo=invarianti`) col file nuovo: verde |
| P2 | Patch che cambia solo un commento (46285317132): stessi rossi del giro senza patch (`avversari1b`, `registrazioni_ricche`, `triangolo` in Firefox, `coach_regata` in Chromium, `invarianti` per il criterio V2), più `suoni_si_sentono` che a volte cade da solo (nel giro senza patch era caduto `suoni_zoom`): **sì** |
| P3 | `i1.patch` con `solo=invarianti` (46285320888): rosso in Chromium e Firefox, con righe I1 (V4): **2 su 2** |
| P4 | nel registro di ogni pezzo c'è il `git diff --stat` della patch (letto): sì; la riga «Con la patch …» del riepilogo della pagina non l'ho letta (il riepilogo non si scarica coi registri): **in parte** |
| P5 | patch che fa scrivere un file a `collaudo_versione` (46285324131): G6 rosso nel pezzo 1 di tutti e due i browser, «?? tests/scritto_da_g6.txt»: **sì** |
