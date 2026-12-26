# Voce 219 §24: le soglie C2-C4 sulle misure senza e con i giri insieme, per barca. Uso: totale_v13.py cartella_senza cartella_giri [altre coppie]   (in ogni cartella gioco.txt e patch.txt)
import json, random, statistics, sys
X = [{}, {}]
for i, d in enumerate(sys.argv[1:]):
    for v, n in enumerate(("gioco", "patch")):
        for l in open(f"{d}/{n}.txt", encoding="utf8"):
            if l.startswith("{"): x = json.loads(l); X[v][(x["barca"], x["seme"], i % 2, x["tws"])] = x
F = {"scuffie in gara": lambda x: sum(d[0] >= 0 and d[2] != "arrivata" for d in x["dove"]), "contatti fra rivali": lambda x: x["contRiv"], "  prima del via": lambda x: sum(c[1] > 0 and c[0] < 0 for c in x["ct"]), "  dopo il via": lambda x: sum(c[1] > 0 and c[0] >= 0 for c in x["ct"]),
     "arrivati": lambda x: x["arr"], "boe sbagliate": lambda x: x["boeMale"], "strambate": lambda x: len(x["str"]), "  a vela aperta": lambda x: sum(s[2] > 45 for s in x["str"]), "non partiti a 30 s": lambda x: sum(t is None or t > 30 for t in x["taglio"])}
for b in ("deriva", "fiocco"):
    K = sorted(k for k in set(X[0]) & set(X[1]) if k[0] == b); semi = sorted({k[1] for k in K})
    if not K: print(f"\n{b}: nessuna regata"); continue
    print(f"\n{b}: {len(K)} regate, {len(semi)} semi")
    for n, f in F.items():
        S = [{s: sum(f(m[k]) for k in K if k[1] == s) for s in semi} for m in X]; a, c = (sum(q.values()) for q in S); rnd = random.Random(219); D = []
        for _ in range(4000):
            q = rnd.choices(semi, k=len(semi)); u, w = (sum(z[s] for s in q) for z in S); D.append(100 * (w / u - 1) if u else 0)
        D.sort(); print(f"  {n}: {a} -> {c}" + (f"  ({100 * (c / a - 1):+.1f}%, fascia 95% da {D[100]:+.1f} a {D[3899]:+.1f}%)" if a else ""))
    for w in sorted({k[3] for k in K}) + [None]:
        r = [q / p for k in K if w in (None, k[3]) for p, q in zip(X[0][k]["fin"], X[1][k]["fin"]) if p and q]; print(f"  tempo d'arrivo {w or 'tutti'}: {100 * (statistics.median(r) - 1):+.2f}% ({len(r)})")
