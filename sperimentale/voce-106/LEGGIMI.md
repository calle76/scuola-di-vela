# Voce 106 (docs/PROPOSTA-VOCE-106.md): misure

`v106.patch` (sopra la 1.3.84): un contatto finisce anche dopo `T_NUOVO` s senza che gli scafi si tocchino (prima solo oltre 8 m fra i centri); `v106-t2.patch` e `v106-t5.patch` uguali con `T_NUOVO` 2 e 5 s (per le regate intere, che non hanno l'opzione). `__sv.v106(on, T)`; `R.tocchi` (solo `#collaudo`) per il banco.

- N1 (`riproduci106.py`, scena di Ale del 29/11 09:30 ripassata in `contacts()`): spenta un contatto (-150,45); accesa con 2, 3 e 5 s due (-150,45 e -137,97): **sì**.
- Banco F7 (`tests/banco_tocchi.py`, lettore `tests/banco_leggi106.py`): tutte e due le barche con prua e velocità fisse (con il rivale guidato i ritocchi erano rari), il giocatore sempre sottovento (sopravento lo scarroccio lo portava via), episodi = tocchi a meno di 1 s l'uno dall'altro: scelte dello strumento fatte su 12 semi di prova, prima delle misure.
