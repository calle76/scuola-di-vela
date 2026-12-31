# Voce 177: controlli contro gli errori che Claude da solo non vede (12 dicembre 2026, Opus, in autonomia; via di Ale dell'11 dic per a, b, c)

Idea (Ale, 11 dic, dal talk di L. Tan): un errore ripetuto diventa un **controllo**, non una regola scritta in più. Tre parti; la d (agente in parallelo) no.

## Criteri (scritti prima delle prove)

- **a** lo strumento, dato il cambio della 1.4.25 (`v1.4.24..v1.4.25`), mette `collaudo_registrazioni_ricche.py` fra i collaudi da lanciare (è l'errore dell'11 dic); elenca meno di metà dei collaudi del giro.
- **b** il revisore trova l'errore noto, come «grave» o «medio», in almeno 2 dei 3 rapporti con un errore noto (A, B, C); sul rapporto pulito (D) nessun «grave» falso.
- **c** ogni controllo diventa rosso col suo mutante (T1-T5) e il gioco di oggi è verde; una controprova sulla frase legale ammessa.

## Esito

**a — `tests/collaudi_da_lanciare.py` (passa).** Prende i nomi nelle righe cambiate di `index.html` e `js/` (funzioni, proprietà, costanti, id; solo quelli usati come codice nel gioco) e la funzione che contiene ogni pezzo cambiato, e li cerca negli script dei collaudi di `lancia_tutti.sh`. Un nome in più di 12 collaudi è «comune» e non sceglie da solo; un nome minuscolo semplice (oggi, forza) mette il collaudo fra quelli «da guardare», non fra quelli da lanciare. Sempre dentro i controlli veloci; se cambia `js/regate.js`, anche i collaudi con un confronto con una versione vecchia. Stampa la riga pronta per `-f solo=…`.

| Cambio | Da lanciare | Da guardare | `registrazioni_ricche` |
| --- | --- | --- | --- |
| 1.4.24 → 1.4.25 | 12 su 152 | 9 | **sì** (dal nome `rinvioVia`) |
| 1.4.25 → 1.4.26 | 10 | 0 | — |
| 1.4.26 → 1.4.27 | 22 | 34 | — |

**Limite dichiarato:** escono solo i collaudi che *nominano* ciò che è cambiato. Una regata intera che passa da una funzione cambiata senza nominarla non esce: per quelli resta il giro completo a fine blocco. Regola nuova in `METODO.md`: prima di chiudere una versione si lancia lo strumento e i collaudi «da lanciare» (giro mirato su GitHub).

**b — revisore a contesto pulito (passa, con una riserva).** Istruzioni fisse in `docs/REVISORE.md`; quattro agenti Sonnet separati, ognuno con un rapporto solo (`sperimentale/voce-177/casi/`). A e C sono ricostruiti dalla storia (il rapporto vero della raffica era solo in chat).

| Caso | Errore noto | Trovato? | Altri punti |
| --- | --- | --- | --- |
| A raffica in poppa +10% | venti 10 e 12 nodi mescolati | **sì, grave** (punto 1: «regate a 10 e a 12 nodi … senza controllo») | 1 grave in più (spiegazione dell'inerzia presentata come misura: giusto), 3 medi/piccoli sensati |
| B versione 1.4.25 | `registrazioni_ricche` non lanciato | **sì, medio** | **riserva:** l'ha trovato con lo strumento (a) e `STATO.md` lo dice già: non è una prova pulita. Altri: la soglia di Z4 allentata (già dichiarata), «lettura» su sei_barche, Firefox non misurato (vero: `PROPOSTA-PARTENZA-FERME.md`) |
| C sei_barche esce sempre con 0 | nessun `sys.exit` | **sì, grave** (punto 1, con la riga del rapporto che era già un fallimento) | 3 medi/piccoli |
| D 137 tappa 3 (pulito) | — | nessun grave | **due punti veri e nuovi:** (1) il conteggio dei rivali «verso il lato forte» sbagliato anche nel §21, non solo nel §22; (2) la differenza di vento sentita dai piloti è circa metà di quella nominale (6/10/15% → 2,4/4,7/6,3%). Il (2) conta per la voce 178 |

Costo: 17-57 secondi e 40-60 mila token per caso. **Uso deciso:** prima del rapporto ad Ale per ogni misura che decide se una cosa entra nel gioco e per ogni versione che tocca `js/regate.js` o il motore.

**c — `tests/controllo_testi.js` nei controlli a ogni push (passa).** T1 «patente» nei testi del gioco (ammessa la frase legale «né la patente nautica»), T2 numeri di versione nei testi del gioco (fuori `registratore.js` e `laboratorio.js`, che sono per chi cura il gioco), T3 marchi di classi e federazioni, T4 `STATO.md` oltre 7000 byte, T5 versione del `CHANGELOG.md` senza tag. Legge le stringhe col parser di TypeScript (i commenti non contano): 7380 testi in 13 file, 74 righe di `index.html`, 259 versioni. Gioco di oggi verde. Mutanti: T1-T5 rossi tutti e 5; controprova (frase legale cambiata in «né la patente») rossa. I primi tre mutanti li avevo messi per sbaglio in un commento e fra due testi: il controllo giustamente non li vedeva; rifatti dentro il titolo della lezione 1.
- **Soglia di T4 dichiarata:** `CLAUDE.md` dice «circa 6 KB»; 7000 byte = 6 KB più un margine del 10% circa, scelto da Claude (oggi 6775).
- **Due versioni senza tag, lasciate così:** 1.0.4 e 1.0.18 sono entrate nello stesso commit della versione dopo (1.0.5, 1.0.19), che ha il tag; un tag in più sullo stesso commit direbbe il falso. Scritte come eccezioni nel controllo.
- `controlli.yml` scarica ora tutta la storia (serve per i tag) e conta 8 controlli.
