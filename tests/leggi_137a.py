# Lettore della voce 137 A (docs/PROPOSTA-VENTO-SUL-CAMPO.md §15, criteri scritti prima): R1, R2, R3, C8 e la sonda, dalle uscite di misura_cali.py --varianti.
# Variante «s» = cali spenti (riferimento di R1), «0» = cali senza regola (riferimento di R2 e R3), 1 = regola del §14, 2-4 = A1-A3.
# Uso: python3 -I tests/leggi_137a.py FILE [altri]   (righe JSON, una per seme e variante; le righe «##» e il resto si saltano)
import json, statistics, sys
from collections import defaultdict
D = defaultdict(dict)                                    # D[var][seme] = riga
for f in sys.argv[1:]:
    for l in open(f, encoding="utf-8"):
        if l.startswith("{"):
            d = json.loads(l); D[str(d["var"])][d["seme"]] = d
def r1(rig):                                             # come nel §14: media (arrivo rivale - arrivo pilota) sui rivali arrivati prima del pilota
    v = [x["fin"] - d["fin"] for d in rig for x in d["riv"] if d["fin"] is not None and x["fin"] is not None and x["fin"] <= d["fin"]]
    return statistics.mean(v) if v else float("nan"), len(v)
S, Z = D.get("s", {}), D.get("0", {})
r1s = r1(list(S.values()))[0] if S else float("nan")
print(f"semi: {sorted(set(k for v in D.values() for k in v))[:1]}-{max(k for v in D.values() for k in v)}; varianti: {sorted(D)}; righe con errori della pagina: {sum(1 for v in D.values() for d in v.values() if d['errori'])}")
for var in sorted(D):
    G = D[var]; m, n = r1(list(G.values()))
    fv = [d["forteVince"] for d in G.values() if d["forteVince"] is not None]
    riga = f"[{var}] {len(G)} regate | R1 {m:+.1f} s su {n} rivali ({100 * (m / r1s - 1):+.0f}% sui cali spenti) | C8 {100 * sum(fv) / max(1, len(fv)):.1f}%"
    if var not in ("s", "0") and Z:
        semi = [k for k in G if k in Z]
        dif = [G[k]["riv"][i]["fin"] - Z[k]["riv"][i]["fin"] for k in semi for i in range(len(G[k]["riv"]))
               if G[k]["riv"][i]["fin"] is not None and Z[k]["riv"][i]["fin"] is not None]
        v1 = sum(x["vir"] for k in semi for x in G[k]["riv"]); v0 = sum(x["vir"] for k in semi for x in Z[k]["riv"])
        scatta = sum(1 for k in semi if any(x.get("ant", 0) + x.get("rim", 0) > 0 for x in G[k]["riv"]))
        ant = sum(x.get("ant", 0) for k in semi for x in G[k]["riv"]); rim = sum(x.get("rim", 0) for k in semi for x in G[k]["riv"]); hit = sum(x.get("antHit", 0) for k in semi for x in G[k]["riv"])
        if var == "1": riga += "  (la regola del §14 non conta i propri scatti: «scatta» resta 0)"
        riga += (f"\n      R2 arrivo dei rivali con la regola - senza: media {statistics.mean(dif):+.2f} s, mediana {statistics.median(dif):+.2f} s su {len(dif)} rivali;"
                 f" la regola scatta in {scatta} regate su {len(semi)} ({100 * scatta / max(1, len(semi)):.0f}%)"
                 f"\n      R3 virate di bolina {v1} contro {v0} ({100 * (v1 / max(1, v0) - 1):+.1f}%) | sonda: anticipate {ant} (in un calo entro 60 s: {hit}), rimandate {rim}")
    print(riga)
