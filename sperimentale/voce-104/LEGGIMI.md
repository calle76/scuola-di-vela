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

### Gioco com'è (giri 46267778211 e 46267785744, letti il 29 nov)

- Z0: 125 barche a zig-zag in F2 (soglia almeno 100): la misura vale. Spenta = gioco com'è (stessi zig-zag nei due file): il registro dei motivi non cambia il gioco.
- Passo 0, motivi dei cambi di idea delle barche a zig-zag. Tappa 1: si spegne per «passa» 408 (61%) e per «regola» 262 (39%); si accende per pericolo 464 (67%) e per cambio di regola 232 (33%). Tappa 2 (F3, G3): passa 729, regola 427, accende 879, accende-regola 296. La causa letta nel codice è la principale, ma circa 4 cambi su 10 vengono dal cambio di chi deve cedere (sopravento e sottovento che si scambiano): il modello A ne colpisce solo una parte, le varianti B anche l'altra.
- Gli altri 21 giri erano ancora in coda dopo un'ora (circa 90 pezzi per giro del banco, metà per il gioco com'è): voce 109.

### Rilancio sulla 1.3.85 col riferimento (voce 109, 29 nov sera)

I 21 giri delle varianti in coda sulla 1.3.84 sono stati annullati (ognuno rimisurava il gioco com'è; la 1.3.84 è superata dalla 1.3.85). Gioco com'è sulla 1.3.85, una volta sola, da salvare con `tests/salva_riferimento.sh`: banco t1 2001-3000 46273512169, t2 12401-13600 46273517681, regate 5001-5150 46273523682; conferma t1 4001-5000 46273530103, t2 14801-16000 46273536517, regate 5601-5750 46273542476. Poi le 7 varianti (`v104-*-185.patch`, banco con `-185` di A e `--v104 M,T`) con `-f riferimento=...`.
- Riferimenti salvati in `tests/misure-salvate/v1.3.85/` (non `tests/riferimenti`: escluso dalle regole locali di git). Guardia delle 7 varianti col riferimento (banco t1, banco t2, regate, in quest'ordine per A, B2, B3, B5, A+B2, A+B3, A+B5): 46275439569 46275445256 46275451323 | 46275457996 46275464123 46275470514 | 46275477741 46275483942 46275490171 | 46275495921 46275502201 46275507777 | 46275513258 46275518334 46275523998 | 46275529337 46275535073 46275540545 | 46275546412 46275552294 46275558473. I 21 giri lanciati prima per errore senza riferimento (percorso vuoto) sono stati annullati.
- Lettura: spenta = riferimento (gioco.txt di ogni giro, uguale al file salvato); `banco_leggi104.py t1/gioco.txt t1/patch.txt t2/gioco.txt t2/patch.txt` (i motivi della spenta non ci sono: il passo 0 è quello della 1.3.84).

## Esito della guardia sulla 1.3.85 (letto il 29 nov sera; riferimento contro variante, `banco_leggi104.py`, `banco_voce105.py`, `regola-17/leggi.py`)

| | A | B2 | B3 | B5 | A+B2 | A+B3 | A+B5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Z1 zig-zag F2 (125; ≤ 31) | 135 | 260 | 236 | 209 | 221 | 217 | 210 |
| Z2 zig-zag F3 (99; ≤ 49) | 50 | 112 | 104 | 67 | 60 | 54 | 48 sì |
| Z2 zig-zag G3 (88; ≤ 44) | 82 | 101 | 93 | 86 | 89 | 85 | 79 |
| Z4 perso da chi cede F2 (4,32 s) | 5,51 | 6,34 | 6,07 | 6,00 | 6,24 | 6,15 | 6,40 |
| Z5 F1 / F2 chi cede | = / = | = / = | = / = | = / = | = / = | = / = | = / = |
| F5 contatti (64) | 62 | 46 | 35 | 30 | 48 | 34 | 29 |
| G3 contatti (18) | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Regate: contatti (521) | 526 | 458 | 440 | 443 | 460 | 446 | 462 |
| Regate: colpa del pilota (137) | 150 | 126 | 105 | 114 | 124 | 109 | 119 |
| Regate: coppie dopo il via (29) | 112 | 28 | 54 | 74 | 103 | 106 | 152 |
| Regate: arrivo mediano (586,45 s) | 587,0 | 592,05 | 586,6 | 590,45 | 590,0 | 586,5 | 588,45 |

**Nessuna variante passa (Z1 no per tutte, Z4 no per tutte).** Lo zig-zag in F2 cresce: cedere più a lungo allarga ogni scarto e i cambi di idea restano. Il modello A da solo quasi non cambia F2: la lettura della causa era incompleta (passo 0: circa 4 cambi su 10 vengono dal cambio di chi deve cedere). Effetti utili da ricordare: con B i contatti alla boa (F5) scendono fino a 29-30 su 64 e quelli delle regate del 12-15%; G3 da 18 a 5 in tutte le varianti. Effetto cattivo: con A le coppie appaiate dopo il via da 29 a 112.
Proposta ad Ale: fermare la 104 e unirla alla 114 (guida a stati), con questi numeri come base.
