# Voce 218 §9.22: contatti fra rivali PER BARCA a seconda di quante barche corrono. Uso: leggi_barche.py file... [--rif 24]
import collections as C, json, random, sys
A = sys.argv[1:]; rif = A[A.index("--rif") + 1] if "--rif" in A else "24"; F = [a for a in A if a.endswith(".txt")]
G = C.defaultdict(dict)
for f in F:
    for l in open(f, encoding="utf8"):
        if l.startswith("{"): x = json.loads(l); G[x["barca"], x["var"], x["caso"].split(":")[0]][x["seme"], x["tws"]] = x
riv = lambda x, f=lambda q: True: sum(1 for q in x["x"] if q and q[1] and q[2] and f(q)) / x["n"]
parti = [("in tutto", lambda q: True), ("prima del via", lambda q: q[0] < 0), ("dopo il via", lambda q: q[0] >= 0), ("entro 40 m da una boa", lambda q: q[0] >= 60 and q[5] <= 40)]
rnd = random.Random(218)
for (barca, var, n), g in sorted(G.items(), key=lambda k: (k[0][0], k[0][1], -int(k[0][2]))):
    R = G.get((barca, var, rif), {}); K = sorted(set(g) & set(R)); semi = sorted({k[0] for k in K}); print(f"\n== {barca} {var}: {n} barche, {len(g)} regate, errori {sum(bool(x['errori']) for x in g.values())}, scuffie per 100 rivali {100 * sum(x['sc'] for x in g.values()) / sum(x['n'] for x in g.values()):.2f}, arrivati {100 * sum(x['arr'] for x in g.values()) / sum(x['n'] for x in g.values()):.1f}%")
    for nome, f in parti:
        m = sum(riv(x, f) for x in g.values()) / len(g); t = f"   {nome:24} {m:.3f} contatti per rivale a regata"
        if K and n != rif:
            a, z, r = C.Counter(), C.Counter(), []
            for k in K: a[k[0]] += riv(R[k], f); z[k[0]] += riv(g[k], f)
            for _ in range(1000):
                L = [rnd.choice(semi) for _ in semi]; u = sum(a[s] for s in L)
                if u: r.append(100 * (sum(z[s] for s in L) / u - 1))
            r.sort(); t += f"   contro {rif}: {100 * (sum(z.values()) / sum(a.values()) - 1):+.1f}% [{r[int(.025 * len(r))]:+.1f}, {r[int(.975 * len(r))]:+.1f}]" if r else ""
        print(t)
