# Voce 104 (docs/PROPOSTA-VOCE-104.md): misure

Patch sopra `main` (1.3.84, senza la 106): `v104-a.patch` (modello A), `v104-b2/b3/b5.patch` (modello B con `T_MEM` 2, 3, 5 s), `v104-ab.patch` (tutti e due, `T_MEM` 2). Tutte hanno `__sv.v104(M, T)` (M 0 spenta, 1 A, 2 B, 3 A+B) e il registro dei motivi dei cambi di idea (`R.cambi104`, solo `#collaudo`).
Banco: `tests/banco_precedenze.py --v104 M,T` (anche `--tappa 2`); ogni scena esce con `mot` = [t, barca, motivo]: «passa» (la previsione dice che passa), «altra» (cede a un'altra barca), «regola» (non deve più cedere), «accende», «accende-regola» (prima non doveva cedere, ora sì).

## Guardia lanciata il 29 nov (commit b6d4921; tutte le configurazioni nello stesso momento)

Banco (patch `v104-a.patch`, `--v104 M,T`), tappa 1 semi 2001-3000 e tappa 2 semi 12401-13600:
- 0,0 (spenta, = gioco com'è, coi motivi): 46267778211, 46267785744
- 1,2 (A): 46267792623, 46267799499
- 2,2 (B 2 s): 46267807017, 46267814259
- 2,3 (B 3 s): 46267821720, 46267828428
- 2,5 (B 5 s): 46267835442, 46267842126
- 3,2 (A+B): 46267848793, 46267855373

Regate intere (m4, lungo, semi 5001-5150): A 46267861857, B2 46267868255, B3 46267875210, B5 46267881505, A+B 46267887701.
- Aggiunte subito dopo (Ale: «più varianti»): A+B 3 s banco 46268585137 (t1), 46268591144 (t2), regate 46268596817 (`v104-ab3.patch`); A+B 5 s banco 46268602513, 46268607824, regate 46268613673 (`v104-ab5.patch`).

**Base della conferma:** la guardia gira sulla 1.3.84 (i giri usano il commit del lancio). Dopo l'uscita della 1.3.85 (voce 106) le patch sono rifatte sopra di essa: `v104-*-185.patch` (stesse 7 varianti); la conferma si lancia con queste, e i confronti si fanno sulla 1.3.85.
