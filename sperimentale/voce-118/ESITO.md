# Voce 118: controllore del codice, prova ed esito (6 dicembre 2026)

**Domanda:** uno strumento già fatto (ESLint, controllo dei tipi di TypeScript) trova errori come «property "t"» della voce 22?

**Prova (file uniti nell'ordine di `index.html`, gioco 1.4.7):**

| Strumento | Segnalazioni | Errori veri | Mutanti di proprietà (6) | Mutanti di nomi (3) | `Math.mx` |
| --- | --- | --- | --- | --- | --- |
| ESLint 6.4, regole raccomandate (`conta.py`) | 7 (5 falsi: `SUONI_DATI` è nel file escluso; 2 variabili inutilizzate) | 0 | 0 | 3 | no |
| TypeScript 6.0.3, controllo dei tipi (`tipi.js`) | 269 (234 «proprietà inesistente»: elementi della pagina e proprietà facoltative delle lezioni) | 0 | **0** | 3 | sì |
| Controllo dei nomi su misura (`nomi.js`, poi `tests/controllo_nomi.js`) | 5 letti-mai-scritti + 11 scritti-mai-letti, tutti guardati e giusti (letti dai collaudi, data-rq, file dei suoni, browser vecchi) | 0 | **6** | 3 (parte A, da TypeScript) | no (`mx` esiste già nel gioco) |

TypeScript non vede gli errori di battitura sulle proprietà perché non conosce la forma degli oggetti del gioco (`R`, `S`, `b` sono «qualsiasi cosa»): 269 segnalazioni e il mutante `R.mraks` non visto. Due righe dubbie lette a mano: `regate.js:1226` (`sg !== 0` sempre vero: `sgn` dà solo ±1; tocca solo il conteggio di virate dei rivali nei giri, innocuo) e `regate.js:1661` (`if` vuoto voluto, commentato).

**Adottato:** `tests/controllo_nomi.js` (tre parti: A nomi inesistenti, B proprietà lette e mai scritte, C proprietà scritte e mai lette né dal gioco né da `tests/`), 6-7 s sul PC, nei controlli veloci di ogni push (`controlli.yml`). Mutanti `k3d-nome-proprieta.patch` e `k3e-nome-funzione.patch`. Limite dichiarato: un errore che coincide con un nome già usato altrove non si vede.

**Errori veri trovati nel gioco: nessuno.** L'errore «property "t"» della voce 22 resta senza causa: non è un nome sbagliato (lo si sarebbe visto), più probabilmente un oggetto che manca in un momento preciso (voce 119).
