# Proposta: rivali che non si bloccano a vicenda prima del via (voce 114 A, 11 dic 2026, fermata 1)

Il gioco non è cambiato. Via di Ale allo studio: «Si studia i venti e la partenza».

**Il fatto.** Con 5 rivali il 29% delle barche è sotto 1 nodo allo sparo. Chi deve partire guarda se c'è una barca entro 2 lunghezze dalla sua rotta di partenza e rimanda di mezzo secondo (1.3.11), **senza un massimo**: ferme vicine, si aspettano fino allo sparo.

**La modifica.** In `js/regate.js` quella distanza passa da 2 a **1 lunghezza** (ipotesi nostra), solo per la partenza. Patch `sperimentale/partenza-ferme/e3.patch`.

| | oggi | 1 lunghezza | soglia (`PIANO.md`, prima di misurare) | esito |
|---|---|---|---|---|
| F1 ferme, 5 rivali | 29,2% | **7,9%** | al più 15% | sì |
| F2 contatti prima del via | 738 | 696 (−6%) | +5% | sì |
| F3 contatti 0-15 s | 260 | 223 (−14%) | +10% | sì |
| F4 partite entro 15 s | 84,5% | 85,5% | non meno | sì |
| F5 anticipate | 12,6% | 14,4% | +3 punti | sì |
| F6 zig-zag | 2055 | 2111 (+3%) | +5% | sì |
| contatti nelle regate intere | 370 | 344 (−7%) | +5% | sì |

Conferma: 1200 partenze mai guardate (63001-64200, giro 48798487272) e 450 regate (82001-82450, giro 48798505426), Chromium. Scelta su 61001-61600: e1 (nessun rinvio) fuori per F6, e2 (al più 4 s) fuori per F4 (di 0,1 punti).

**Costi:** anticipate +1,8 punti; barche non arrivate nelle 450 regate 536 → 552 (soglia non scritta, riportato). **Non misurati:** Firefox e i collaudi della Scuola; la regola vale anche lì: si misurano dopo il via, o la si limita alle regate lunghe.

**Serve da Ale:** il via.

## Esito: entrata nella 1.4.25 (via di Ale, 11 dic)

Vale in tutte le regate di Deriva; la Scuola non ha questa regola. In Firefox, regata dei salti: 5 barche non partite su 1080 invece di 4.
