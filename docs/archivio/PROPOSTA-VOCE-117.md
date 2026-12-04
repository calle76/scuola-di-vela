# Voce 117: i controlli veloci partono da soli a ogni push

*Proposta, fermata 1 (29 novembre 2026, Opus). Non tocca il gioco: solo un file nuovo in `.github/workflows/`.*

## Perché

I cinque controlli veloci (`collaudo_versione.py`, `controllo_commenti.py`, `polare.js`, `raffiche_e_virate.js`, `impronta1b.js`) oggi li lancia Claude a mano, e se una sessione se ne dimentica nessuno se ne accorge fino al giro della notte. Nei progetti professionali questi controlli partono da soli a ogni commit («integrazione continua»): costano pochi secondi e fermano subito gli errori più banali.

`collaudi.yml` dice «non parte a ogni push» (Ale, 1 novembre): quella regola vale per il giro lungo di un'ora, non per questo, che dura un paio di minuti. Il giro lungo resta com'è.

## Modello più semplice

Un file nuovo, `.github/workflows/controlli.yml`, che parte **a ogni push su `main`** e anche a mano (`gh workflow run controlli.yml`). Ha due parti che girano insieme:

1. **Senza browser** (Node 20.19.2 e Python 3.13, come sul PC): `node tests/fisica/confronta.js polare.js`, `node tests/fisica/confronta.js raffiche_e_virate.js`, `node tests/fisica/impronta1b.js`, `python3 tests/controllo_commenti.py`. Sul PC durano 5 secondi in tutto (misurati oggi: 3,3 + 0,4 + 1,2 + meno di 1).
2. **Con Chromium** (Playwright 1.60.0): `tests/collaudo_versione.py`. Va avanti anche se la prima parte è rossa, così un solo giro dice tutto.

Ogni parte scrive l'esito nel riepilogo del giro. Il file non scrive niente nel repository e non usa chiavi né password (come `collaudi.yml`, criterio G6).

**Per provarlo** il file accetta anche un ingresso `patch`, come «Misura»: se lo si lancia a mano con una patch, la applica prima dei controlli. Serve solo per i mutanti qui sotto (e poi per la voce 115).

**Chi lo legge:** Ale non riceve notifiche (app tolta). Dopo ogni push Claude guarda l'esito con `gh run list --workflow controlli.yml -L 1` e lo scrive nel rapporto. In `CLAUDE.md` va una riga su questo.

## Criteri (soglie nostre, scritte adesso)

| # | Cosa | Soglia |
| --- | --- | --- |
| K1 | Parte da solo al push del commit che lo aggiunge, e sul `main` di oggi è verde in tutti e cinque i controlli | 5 su 5 verdi |
| K2 | Dura poco, dalla partenza alla fine del giro | meno di 5 minuti |
| K3 | **Diventa rosso quando deve** (il metro non deve dipendere da ciò che misura): tre mutanti lanciati a mano con la patch, ognuno deve far diventare rosso il suo controllo e solo quello: (a) una costante del motore cambiata in `js/motore.js` → `polare` o `impronta1b` rossi; (b) un `//` a metà riga con codice dopo in `js/gioco.js` → `controllo_commenti` rosso; (c) `VERSIONE` diversa dal `CHANGELOG.md` → `collaudo_versione` rosso | 3 su 3 |
| K4 | Ogni controllo dice cosa ha confrontato (la fine del registro nel riepilogo), non solo «passato» | 5 su 5 |
| K5 | Niente scritto nel repository dopo i controlli | sì |

## Costanti nuove

Nessuna nel gioco. Le versioni di Node, Python e Playwright sono quelle di `collaudi.yml`.

## Rischi

- **Minuti di GitHub:** se il repository è pubblico (lo è: il gioco è su GitHub Pages) i minuti non si pagano. Un push ne usa 2-3.
- **Rosso «da macchina»:** `polare` e `raffiche` si confrontano carattere per carattere, e una macchina diversa potrebbe stampare un decimale diverso. «Misura» gira già con la stessa versione di Node senza differenze, quindi è improbabile. Se capitasse si riporta e non si cambia il riferimento.
- **Rosso dopo un push già fatto:** il controllo arriva dopo il push, non prima (`main` non si blocca). Va bene così: l'importante è saperlo subito e correggere col commit dopo.

## Lavoro

Un'ora o meno: il file, la riga in `CLAUDE.md`, il push, il giro verde e i tre mutanti a mano. Sonnet basta.

## Esito (29 novembre 2026, fermata 2)

Fatta: `.github/workflows/controlli.yml`, mutanti in `sperimentale/mutanti/` (`k3a`, `k3b`, `k3c`), riga in `CLAUDE.md` (sezione Git).

| # | Risultato |
| --- | --- |
| K1 | partito da solo al push del commit 74723bc (giro 46283113829): **5 su 5 verdi** |
| K2 | da 53 s a 1 min 34 s per giro (sei giri): **sotto i 5 minuti** |
| K3 | **3 su 3 rossi dove dovevano**. Il primo lancio (46283127672-34863) si fermava al primo rosso (GitHub lancia bash con `-e`): corretto (un rosso ora non ferma i controlli dopo), rilanciati (46283369340, 72156, 75011). (a) massa 170 kg: rossi `polare`, `raffiche_e_virate` e `impronta1b` (atteso: `polare` o `impronta1b`; anche `raffiche` vede la barca, giusto così), verdi gli altri due. (b) `//` a metà riga: rosso `controllo_commenti` e **anche `collaudo_versione`**, perché il commento si mangiava una `}` e la pagina non partiva (menu assente): «solo quello» non è vero alla lettera, ma il secondo rosso è un difetto vero del mutante, non un falso allarme. (c) `VERSIONE` 1.3.86: rosso solo `collaudo_versione` |
| K4 | il riepilogo di ogni giro ha la tabella degli esiti e le ultime 4 righe di ogni controllo (per esempio «ESITO: OK, identico al riferimento (3 righe)») |
| K5 | «nessun file cambiato» in tutti e sei i giri |

Nota per leggere i registri: oltre a github.com e api.github.com servono gli indirizzi `productionresultssaN.blob.core.windows.net` (N cambia), da dichiarare in `allowed_domains`.
