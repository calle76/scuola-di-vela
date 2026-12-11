# Voce 178: C7 diviso per vento (6, 7, 8 nodi) e regate scartate (pilota non arrivato). Uso: python per_vento.py patch.txt
import json, statistics as st, sys
S = [json.loads(x) for f in sys.argv[1:] for x in open(f) if x.startswith("{")]
T = {(s["seme"], s["v"]): s for s in S}
for nodi in (6, 7, 8, None):
    semi = sorted({s["seme"] for s in S if nodi is None or s["nodi"] == nodi})
    c = [(T[(k, "forte")], T[(k, "debole")]) for k in semi if (k, "forte") in T and (k, "debole") in T]
    ok = [(a, b) for a, b in c if a["fin"] and b["fin"]]
    if not ok: continue
    vinte = sum(a["fin"] < b["fin"] for a, b in ok); g = [(b["fin"] - a["fin"]) / max(1, (a["tBol"] + b["tBol"]) / 2) * 100 for a, b in ok]
    vf = st.mean(a["ventoBol"] for a, b in ok); vd = st.mean(b["ventoBol"] for a, b in ok)
    print(f"{'tutti' if nodi is None else str(nodi) + ' nodi'}: {len(c)} coppie, scartate {len(c) - len(ok)}; forte batte debole {vinte} su {len(ok)} ({100 * vinte / len(ok):.1f}%); "
          f"guadagno mediano {st.median(b['fin'] - a['fin'] for a, b in ok):.1f} s = {st.median(g):.1f}%; vento in bolina forte/debole {vf:.3f}/{vd:.3f} ({100 * (vf / vd - 1):+.1f}%)")
