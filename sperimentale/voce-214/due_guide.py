# Voce 214: guida «oggi» contro «tutte» sugli stessi semi, dai file di conta_211.py (giro «Misura»). Fascia al 95% ripescando i semi. Uso: due_guide.py file...
import collections, json, random, statistics as st, sys
X = {}
for f in sys.argv[1:]:
    for l in open(f, encoding="utf8"):
        if l.startswith("{"): x = json.loads(l); n, g = x["caso"].split(":"); X[(x["barca"], int(n), x["seme"], x["tws"], g)] = x
for b, n in sorted({k[:2] for k in X}):
    K = [k[2:4] for k in X if k[:2] == (b, n) and k[4] == "oggi" and (*k[:4], "tutte") in X]; S = collections.defaultdict(list); [S[s].append((s, w)) for s, w in K]; G = lambda g: [X[(b, n, *k, g)] for k in K]
    if not K: continue
    A, B = G("oggi"), G("tutte"); so = lambda L, c: sum(c(x) for x in L); print(f"\n{b} {n} barche, {len(K)} regate a coppie, errori {so(A + B, lambda x: bool(x['errori']))}")
    for nome, c in (("contatti fra rivali", lambda x: x["contRiv"]), ("contatti tutti", lambda x: x["cont"]), ("boe sbagliate", lambda x: x["boeMale"]), ("non arrivati", lambda x: x["n"] - x["arr"]), ("partiti oltre 60 s", lambda x: sum(t is None or t > 60 for t in x["taglio"])), ("scuffie", lambda x: x["sc"]), ("tocchi di boe", lambda x: len(x["tocchi"]))):
        d = {s: sum(c(X[(b, n, *k, "tutte")]) - c(X[(b, n, *k, "oggi")]) for k in v) for s, v in S.items()}; random.seed(1); L = list(d.values()); R = sorted(sum(random.choices(L, k=len(L))) for _ in range(4000))
        print(f"  {nome}: {so(A, c)} -> {so(B, c)}, differenza {sum(L):+d} [{R[100]:+d}, {R[3899]:+d}]")
    m = lambda L: st.median(v for x in L for v in x["fin"] if v is not None); print(f"  tempo mediano {m(A):.0f} -> {m(B):.0f} s ({100 * (m(B) / m(A) - 1):+.2f}%); ms a passo {st.median(x['msPasso'] for x in A):.2f} -> {st.median(x['msPasso'] for x in B):.2f}")
