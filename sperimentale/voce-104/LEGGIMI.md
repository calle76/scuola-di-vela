# Voce 104 (docs/PROPOSTA-VOCE-104.md): misure

Patch sopra `main` (1.3.84, senza la 106): `v104-a.patch` (modello A), `v104-b2/b3/b5.patch` (modello B con `T_MEM` 2, 3, 5 s), `v104-ab.patch` (tutti e due, `T_MEM` 2). Tutte hanno `__sv.v104(M, T)` (M 0 spenta, 1 A, 2 B, 3 A+B) e il registro dei motivi dei cambi di idea (`R.cambi104`, solo `#collaudo`).
Banco: `tests/banco_precedenze.py --v104 M,T` (anche `--tappa 2`); ogni scena esce con `mot` = [t, barca, motivo]: «passa» (la previsione dice che passa), «altra» (cede a un'altra barca), «regola» (non deve più cedere), «accende», «accende-regola» (prima non doveva cedere, ora sì).
