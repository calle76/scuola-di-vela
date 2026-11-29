# Voce 105 (docs/PROPOSTA-VOCE-105.md): misure

`v105.patch` (sopra la 1.3.83): correzioni (A) guida, chi ha la precedenza scansa all'ultimo solo se l'altra non si tiene lontana (regola 14), e (B) giuria, regola 43.1(a) sulla 16; `__sv.v105(A, B, margine)` per le misure, `--v105 A,B,margine` nel banco.

Precisazione dichiarata prima di misurare (29 nov): per la 43.1(a) conta l'**ultimo** campione in cui chi ha la precedenza era ancora sulla sua rotta (la proposta diceva «un istante»): è il momento in cui decide di muoversi, regola 14. Uno scarto cominciato per la (A) si finisce (non si ricontrolla a ogni passo, per non fare zig-zag).

## Gruppo di guardia con `v105.patch` (29 nov; giri 46223410512, 46223413172 margine 0,5; 46223415646, 46223418037 margine 1)

Margine 1 m: K1 130 su 130, K2 12 -> 0, K3 27 -> 27, K4 1, K6 0 su 55; **K5 F5 alla boa 53 -> 75 (+42%), non passa** (regola 11 da 19 a 33: chi ha la precedenza vicino alla boa non scansa più); K7 c2 1 fallito su 228, c4 4 su 207 (nel gioco com'è 4 su 197). Margine 0,5: F5 53 -> 85, K3 27 -> 29. Si sceglie 1 m.
**Cambio dichiarato dopo aver visto la guardia:** `v105-b.patch`, la (A) solo lontano da boa e linea (`lontano98`, 40 m, come la voce 98). Si rifà la guardia con la (A)+(B) e con la sola (B), poi la conferma su semi mai visti.

**Secondo cambio dichiarato (29 nov, da `collaudo_regole_15_16`, caso 16b, non dal banco):** con l'ultimo campione entro G16/2 da h0 si prendeva un istante già dentro l'orzata (la sottovento che orza di 30° verso la sopravento affiancata veniva esonerata). `v105-c.patch`: conta il primo campione della finestra di T15 s, quello della prua h0 con cui si giudica la 16. I giri della guardia con `v105-b.patch` (46225329953, 46225332516, 46225334734) servono solo per la (A) vicino alla boa; la guardia si rifà con `v105-c.patch`.
