# Voci 122 e 108 (docs/PROPOSTA-VOCE-122-108.md): legge le righe CONT di sperimentale/voce-106/misura_separazione.py (giro «Misura», gioco.txt e patch.txt)
# e stampa i criteri S2, S3, S4, S5, S10 per ciascun file. sep: secondi dal contatto agli scafi a 0,5 m (null = mai entro 60 s).
# Uso: python3 -I sperimentale/voce-122-108/leggi.py gioco.txt patch.txt [--semi 5301-5450]
import json, sys
from collections import defaultdict
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
fs = [a for a in sys.argv[1:] if not a.startswith("--") and a != arg("--semi")]
lo, hi = (int(x) for x in arg("--semi", "0-99999999").split("-"))
def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))] if v else None
def leggi(f):
    R = defaultdict(list)
    for r in open(f, encoding="utf-8"):
        if r.startswith("CONT "):
            _, s, k, j = r.split(" ", 3)
            if lo <= int(s) <= hi: R[(int(s), int(k))].append(json.loads(j))
    return R
for f in fs:
    R = leggi(f); C = [c for v in R.values() for c in v]
    pre = [c for c in C if c["t"] < 0]; dopo = [c for c in C if c["t"] >= 0]
    incoll = [c for c in pre if c["sep"] is None or c["sep"] > 10]
    sepv = [c["sep"] for c in C if c["sep"] is not None]
    s5 = s10 = 0
    fuori = non_arr = 0
    for r in open(f, encoding="utf-8"):
        if r.startswith("{") and '"fuori"' in r:
            j = json.loads(r); fuori += j["fuori"]; non_arr += j["non_arrivati"]
    for v in R.values():
        v = sorted(v, key=lambda c: c["t"])
        for a in range(len(v)):
            for b in range(a + 1, len(v)):
                x, y = v[a], v[b]
                if y["t"] - x["t"] >= 10: break
                if {x["gn"], x["on"]} == {y["gn"], y["on"]} and x["r"] == y["r"] and x["gn"] == y["gn"]: s5 += 1
                if x["gn"] != "Tu" and x["gn"] in (y["gn"], y["on"]) and x["on"] not in (y["gn"], y["on"]): s10 += 1
    print(f"{f}: regate con contatti {len(R)}, contatti {len(C)} (prima del via {len(pre)}, dopo {len(dopo)}), colpa al pilota {sum(c['gn'] == 'Tu' for c in C)}")
    print(f"  S2 prima del via, scafi sotto 0,5 m per piu' di 10 s: {len(incoll)} su {len(pre)} (con un rivale in colpa, S2r: {sum(c['gn'] != 'Tu' for c in incoll)})")
    print(f"  S3 distacco di 0,5 m: mediana {q(sepv, .5)} s, 90% {q(sepv, .9)} s (prima del via 90% {q([c['sep'] for c in pre if c['sep'] is not None], .9)}, dopo {q([c['sep'] for c in dopo if c['sep'] is not None], .9)}), mai {sum(c['sep'] is None for c in C)}")
    print(f"  S5 coppie con due contatti a meno di 10 s, stessa regola e stessa colpa: {s5}")
    print(f"  S10 rivale in colpa che tocca una terza barca entro 10 s: {s10}")
    print(f"  fuori linea {fuori}, non arrivati {non_arr} (tutti i semi del file)")
