# 9 dic 2026 (voce 167 B, tappe B1 e B2): i criteri del §4.3 di docs/PROPOSTA-VOCE-167.md, gioco contro patch sugli stessi semi.
# Uso: python3 criteri_167b.py gioco.txt patch.txt   (uscite di misura_167b.py, giro «Misura»)
import collections, json, statistics, sys
def leggi(f):
    d = {"reg": 0, "err": 0, "cop": [], "car": [], "ing": []}
    for r in open(f, encoding="utf-8"):
        if r.startswith("REG "): d["reg"] += 1
        elif r.startswith(("COP ", "CAR ", "ING ")):
            s, k, j = r.split(" ", 3)[1:]; x = json.loads(j); x["reg"] = (int(s), int(k)); d[r[:3].lower()].append(x)
        elif r.startswith('{"semi"'): d["err"] += json.loads(r)["errori"]
    # posto alla prima boa, per regata
    per = collections.defaultdict(list)
    for x in d["car"]: per[x["reg"]].append(x)
    for xs in per.values():
        o = sorted((x["b1"], x["i"]) for x in xs if x["b1"] is not None)
        for n, (_, i) in enumerate(o): next(x for x in xs if x["i"] == i)["p1"] = n + 1
    return d
def numeri(d):
    C = d["cop"]; n = d["reg"]; riv = [e for e in C if e["ci"] != "pilota"]; R = [x for x in d["car"] if x["car"] != "pilota"]
    car = lambda c: [x for x in R if x["car"] == c]
    m = lambda xs, k: statistics.mean(x[k] for x in xs) if xs else float("nan")
    p1 = lambda c: statistics.mean(x["p1"] for x in car(c) if x.get("p1")); pa = lambda c: statistics.mean(x["posto"] for x in car(c) if x["posto"])
    ag = [e for e in riv if e["cd"] == "aggressiva"]; ds = sorted(e["d"] for e in ag)
    ing = collections.defaultdict(list)
    for e in d["ing"]: ing[(e["reg"], e["i"], e["o"])].append(e["t"])
    rientri = sum(1 for ts in ing.values() for a, b in zip(ts, ts[1:]) if b - a < 60)
    arr = [x["fin"] for x in R if x["fin"] is not None]
    return {
        "regate": n, "errori": d["err"],
        "B1-K1 rivali coperti che si liberano (vira+poggia) %": 100 * sum(e["fine"] in ("vira", "poggia") for e in riv) / len(riv),
        "   di cui poggia %": 100 * sum(e["fine"] == "poggia" for e in riv) / len(riv),
        "   episodi con rivale coperto": len(riv),
        "B1-K2 episodi rivale coperto oltre 20 s": sum(e["d"] > 20 for e in riv),
        "   episodi pilota coperto oltre 20 s": sum(e["d"] > 20 for e in C if e["ci"] == "pilota"),
        "   durata mediana rivale coperto s": statistics.median(e["d"] for e in riv),
        "B1-K3 contatti con colpa dopo 30 s (tutte)": sum(x["colpe"] for x in d["car"]),
        "B1-K4 zig-zag di rotta rivali": sum(x["zz"] for x in R),
        "B1-K5 virate di bolina per rivale a regata": m(R, "vir"),
        **{f"   virate {c}": m(car(c), "vir") for c in ("prudente", "normale", "aggressiva")},
        "B1-K6 arrivo medio rivali arrivati s": statistics.mean(arr), "   rivali arrivati": len(arr),
        **{f"   posto prima boa {c}": p1(c) for c in ("prudente", "normale", "aggressiva")},
        **{f"B2-K1 cono causato a regata {c} s": m(car(c), "inf") for c in ("prudente", "normale", "aggressiva")},
        "   rapporto aggressive/normali": m(car("aggressiva"), "inf") / m(car("normale"), "inf"),
        "   cono causato dal pilota s": m([x for x in d["car"] if x["car"] == "pilota"], "inf"),
        "B2-K2 episodi rivale coperto da aggressiva": len(ag),
        "   mediana s": statistics.median(ds) if ds else float("nan"), "   90% entro s": ds[int(0.9 * len(ds))] if ds else float("nan"),
        "   di cui voluti (stato copro)": sum(e["vol"] for e in ag), "   pilota coperto da copertura voluta": sum(e["vol"] for e in C if e["ci"] == "pilota"),
        **{f"   colpe a barca {c}": m(car(c), "colpe") for c in ("normale", "aggressiva")},
        "B2-K3 colpe aggressive - normali": m(car("aggressiva"), "colpe") - m(car("normale"), "colpe"),
        "B2-K5 posto prima boa aggressive - normali": p1("aggressiva") - p1("normale"),
        "   posto arrivo (arrivati) aggressive - normali": pa("aggressiva") - pa("normale"),
        "B2-K6 ingressi in tutto": len(d["ing"]), "   rientri con la stessa barca entro 60 s dall'ingresso prima": rientri,
    }
g, p = numeri(leggi(sys.argv[1])), numeri(leggi(sys.argv[2])) if len(sys.argv) > 2 else None
for k in g:
    a = g[k]; f = lambda v: f"{v:9.3f}" if isinstance(v, float) else f"{v:9d}"
    if p is None: print(f"{k:58s} {f(a)}")
    else:
        b = p[k]; r = f"{100 * (b - a) / a:+7.1f}%" if isinstance(a, (int, float)) and a else ""
        print(f"{k:58s} {f(a)} {f(b)} {r}")
