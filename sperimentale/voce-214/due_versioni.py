# Voce 214: il gioco contro la patch sugli stessi semi, dai due file di conta_211.py (giro «Misura»). Fascia al 95% ripescando i semi. Uso: due_versioni.py gioco.txt patch.txt
import collections, json, random, statistics as st, sys
X = [{(x["barca"], x["caso"], x["seme"], x["tws"]): x for x in map(json.loads, (l for l in open(f, encoding="utf8") if l.startswith("{")))} for f in sys.argv[1:3]]
for c in sorted({k[:2] for k in X[0]}):
    K = [k for k in X[0] if k[:2] == c and k in X[1]]; A, B = [[Y[k] for k in K] for Y in X]; so = lambda L, f: sum(f(x) for x in L)
    print(f"\n{c[0]} {c[1]}: {len(K)} regate a coppie su {sum(k[:2] == c for k in X[0])} e {sum(k[:2] == c for k in X[1])}, rivali {so(A, lambda x: x['n'])}, errori {so(A + B, lambda x: bool(x['errori']))}, regate identiche {sum(a['taglio'] == b['taglio'] and a['fin'] == b['fin'] for a, b in zip(A, B))}")
    for nome, f in (("contatti fra rivali", lambda x: x["contRiv"]), ("contatti tutti", lambda x: x["cont"]), ("partiti oltre 60 s", lambda x: sum(t is None or t > 60 for t in x["taglio"])), ("boe sbagliate", lambda x: x["boeMale"]), ("non arrivati", lambda x: x["n"] - x["arr"]), ("scuffie", lambda x: x["sc"]), ("tocchi di boe", lambda x: len(x["tocchi"]))):
        d = collections.Counter(); [d.update({k[2]: f(X[1][k]) - f(X[0][k])}) for k in K]; L = list(d.values()); random.seed(1); R = sorted(sum(random.choices(L, k=len(L))) for _ in range(4000)); print(f"  {nome}: {so(A, f)} -> {so(B, f)}, differenza {sum(L):+d} [{R[100]:+d}, {R[3899]:+d}]")
    m = lambda L: st.median(v for x in L for v in x["fin"] if v is not None); print(f"  tempo mediano {m(A):.1f} -> {m(B):.1f} s ({100 * (m(B) / m(A) - 1):+.2f}%)")
