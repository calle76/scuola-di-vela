# Voce 210, 24 barche con una partenza sola (docs/PROPOSTA-VOCE-210.md, 21 dic): legge le uscite di misura_210.py coi casi w, k, a.
# Uso: leggi_24.py file1.txt [file2.txt ...]. Per caso: contatti per barca a regata (partenza fino a 30 s, entro 40 m da una boa, acqua libera, tutti),
# arrivo mediano dei rivali, ferme / scuffie / boe dal lato sbagliato ogni 100 barche, arrivati. Confronti (stessi semi): differenza % con fascia al 95% ricampionando i semi.
import collections, json, random, sys
X = [json.loads(l) for f in sys.argv[1:] for l in open(f, encoding="utf8") if l.startswith("{")]
G = collections.defaultdict(dict)
for x in X:
    k = (x["seme"], x["tws"]); g = G[x["barca"], x["caso"]]
    if k in g: raise SystemExit(f"regata doppia {x['barca']} {x['caso']} {k}")
    g[k] = x
print(f"regate {len(X)}, errori di pagina {sum(bool(x['errori']) for x in X)}")
FASI = {"partenza": lambda q: q[0] <= 30, "boe 40 m": lambda q: q[0] > 30 and q[5] is not None and q[5] < 40, "acqua libera": lambda q: q[0] > 30 and not (q[5] is not None and q[5] < 40), "tutti": lambda q: True}
def per_barca(V, f): n = V[0]["n"] + 1; return sum(2 * sum(1 for q in x["cc"] if f(q)) / n for x in V) / len(V)
def mediana(L): L = sorted(L); return L[len(L) // 2] if L else float("nan")
rnd = random.Random(210)
CONFRONTI = [("6wka", "6q"), ("6q", "6f"), ("12wka", "12q"), ("16wka", "16q"), ("24w", "24q"), ("24k", "24q"), ("24a", "24q"), ("24wka", "24q"), ("12wka", "6f"), ("16wka", "6f"), ("24wka", "6f"), ("24q", "6f")]
for b in sorted({k[0] for k in G}):
    casi = sorted((k[1] for k in G if k[0] == b), key=lambda c: (int("".join(ch for ch in c if ch.isdigit())), c))
    print(f"\n== {b}")
    print(f"{'caso':6} {'regate':>6} " + " ".join(f"{f:>12}" for f in FASI) + f" {'arrivo med':>10} {'ferme':>6} {'scuffie':>7} {'boe male':>8} {'arrivati':>8}")
    for c in casi:
        V = list(G[b, c].values()); nr = sum(x["n"] for x in V)
        print(f"{c:6} {len(V):6} " + " ".join(f"{per_barca(V, f):12.3f}" for f in FASI.values()) + f" {mediana([t for x in V for t in x['fin'] if t]):10.1f} {100 * sum(x.get('ferme', 0) for x in V) / nr:6.2f} {100 * sum(x['sc'] for x in V) / nr:7.2f} {100 * sum(x['boeMale'] for x in V) / nr:8.2f} {100 * sum(x['arr'] for x in V) / nr:7.1f}%")
    for c, r in CONFRONTI:
        if (b, c) not in G or (b, r) not in G: continue
        A, Z = G[b, r], G[b, c]; comuni = sorted(set(A) & set(Z)); semi = sorted({k[0] for k in comuni})
        if not semi: continue
        B = [[rnd.choice(semi) for _ in semi] for _ in range(1000)]
        def dif(L, f):
            ka = [k for s in L for k in comuni if k[0] == s]
            a, z = per_barca([A[k] for k in ka], f), per_barca([Z[k] for k in ka], f); return 100 * (z / a - 1) if a else float("nan")
        def med(L):
            ka = [k for s in L for k in comuni if k[0] == s]; a = mediana([t for k in ka for t in A[k]["fin"] if t]); z = mediana([t for k in ka for t in Z[k]["fin"] if t]); return 100 * (z / a - 1)
        righe = []
        for nome, f in FASI.items():
            e = dif(semi, f); fx = sorted(dif(L, f) for L in B); righe.append(f"{nome} {e:+.0f}% [{fx[25]:+.0f}, {fx[974]:+.0f}]")
        e = med(semi); fx = sorted(med(L) for L in B); righe.append(f"arrivo med {e:+.1f}% [{fx[25]:+.1f}, {fx[974]:+.1f}]")
        print(f"  {c} contro {r} ({len(comuni)} regate): " + "; ".join(righe))
