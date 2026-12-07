# Voce 114, tappa 0 (docs/PROPOSTA-VOCE-114.md §6, criterio N1): il gioco com'è (gioco.txt) e la tappa 0 (patch.txt) di un giro «Misura» devono dare
# le stesse righe, tolti solo i campi nuovi della tappa 0 (stato della guida e zig-zag di rotta). Ogni riga si confronta per intero: le righe JSON (anche dopo
# «SCENA», «CONT», «ZZ», «FIN» e simili) si leggono, si tolgono le chiavi nuove a ogni livello e si riscrivono; il resto deve essere uguale carattere per carattere.
# Uso: python3 confronta_t0.py gioco.txt patch.txt
import json, sys
NUOVE = {"s114", "c114", "zr", "zigzagR", "zzR", "stPre", "coppieT", "coppieT_s", "coppieT_cede"}

def pulisci(x):
    if isinstance(x, dict): return {k: pulisci(v) for k, v in x.items() if k not in NUOVE}
    if isinstance(x, list): return [pulisci(v) for v in x]
    return x

def norm(riga):
    riga = riga.rstrip("\n")
    for i, ch in enumerate(riga):
        if ch in "{[":
            try: return riga[:i] + json.dumps(pulisci(json.loads(riga[i:])), sort_keys=True)
            except ValueError: return riga
    return riga

def utili(f):  # le righe di avanzamento del freno, i tempi e le righe vuote non contano
    return [norm(r) for r in open(f, encoding="utf-8") if r.strip() and not r.startswith(("freno:", "#"))]

g, p = utili(sys.argv[1]), utili(sys.argv[2])
diverse = [(i, a, b) for i, (a, b) in enumerate(zip(g, p)) if a != b]
print(f"righe: gioco {len(g)}, tappa 0 {len(p)}; diverse {len(diverse)}")
for i, a, b in diverse[:5]: print(f"  riga {i}:\n    gioco {a[:300]}\n    t0    {b[:300]}")
print("N1:", "IDENTICI" if len(g) == len(p) and not diverse and g else "DIVERSI (o vuoti)")
