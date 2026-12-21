# Voce 214, passo 1 (docs/PROPOSTA-VOCE-214.md): legge le uscite di sperimentale/voce-210/misura_210.py coi casi q e v. Non promuove ne' boccia: numeri e confronti.
# Uso: leggi_214.py file1.txt [file2.txt ...]. Per caso: contatti per barca a regata (partenza fino a 30 s, entro 40 m da una boa, acqua libera, tutti), zig-zag e incroci ravvicinati
# per barca, quanti incroci con chi ha le mure a sinistra davanti, arrivo mediano dei rivali, ferme / scuffie / boe dal lato sbagliato ogni 100 barche (e regate con almeno una boa male),
# colpe per regola, scelte della guida nuova tutte vietate e frenate. Confronti sugli stessi semi: differenza % con fascia al 95% ricampionando i semi (1000 volte).
# Condizione per il passo 3 (scritta nella proposta prima del giro): per Deriva e Fiocco, 24v almeno -20% di contatti per barca in tutto contro 24q, e 6v non oltre +20% contro 6q.
import collections, json, random, sys
X = [json.loads(l) for f in sys.argv[1:] for l in open(f, encoding="utf8") if l.startswith("{")]
G = collections.defaultdict(dict)
for x in X:
    k = (x["seme"], x["tws"]); g = G[x["barca"], x["caso"]]
    if k in g: raise SystemExit(f"regata doppia {x['barca']} {x['caso']} {k}")
    g[k] = x
print(f"regate {len(X)}, errori di pagina {sum(bool(x['errori']) for x in X)}")
FASI = {"partenza": lambda q: q[0] <= 30, "boe 40 m": lambda q: q[0] > 30 and q[5] is not None and q[5] < 40, "acqua libera": lambda q: q[0] > 30 and not (q[5] is not None and q[5] < 40), "tutti": lambda q: True}
ALTRE = {"zig-zag": lambda x: x["zz"], "incroci": lambda x: len(x["inc"])}
def per_barca(V, f): n = V[0]["n"] + 1; return sum(2 * sum(1 for q in x["cc"] if f(q)) / n for x in V) / len(V)
def per_barca_x(V, f): n = V[0]["n"] + 1; return sum(f(x) / n for x in V) / len(V)
def mediana(L): L = sorted(L); return L[len(L) // 2] if L else float("nan")
rnd = random.Random(214)
CONFRONTI = [("6v", "6q"), ("12v", "12q"), ("24v", "24q"), ("24wkav", "24wka"), ("24wka", "24q"), ("12v", "6q"), ("24v", "6q")] + [(v, r) for v in ("6vh", "6vs", "6vhs", "6vhso", "6vhsor", "6vhsoz", "6vhsoy") for r in ("6q", "6v", "6vhs")]   # isteresi (21 dic)
for b in sorted({k[0] for k in G}):
    casi = sorted((k[1] for k in G if k[0] == b), key=lambda c: (int("".join(ch for ch in c if ch.isdigit())), c))
    print(f"\n== {b}")
    print(f"{'caso':7} {'regate':>6} " + " ".join(f"{f:>12}" for f in FASI) + f" {'zig-zag':>8} {'incroci':>8} {'davanti':>8} {'arrivo':>7} {'ferme':>6} {'scuffie':>7} {'boe male':>8} {'reg boe':>7} {'arrivati':>8} {'vietate':>7} {'frenate':>7}")
    for c in casi:
        V = list(G[b, c].values()); nr = sum(x["n"] for x in V); inc = [i for x in V for i in x["inc"]]; n2 = [sum(x["n214"][k] for x in V) for k in range(3)]
        print(f"{c:7} {len(V):6} " + " ".join(f"{per_barca(V, f):12.3f}" for f in FASI.values()) + f" {per_barca_x(V, ALTRE['zig-zag']):8.3f} {per_barca_x(V, ALTRE['incroci']):8.3f} {100 * sum(i[1] for i in inc) / max(1, len(inc)):7.0f}%"
              + f" {mediana([t for x in V for t in x['fin'] if t]):7.1f} {100 * sum(x.get('ferme', 0) for x in V) / nr:6.2f} {100 * sum(x['sc'] for x in V) / nr:7.2f} {100 * sum(x['boeMale'] for x in V) / nr:8.2f} {sum(x['boeMale'] > 0 for x in V):7} {100 * sum(x['arr'] for x in V) / nr:7.1f}%"
              + (f" {100 * n2[1] / n2[0]:6.0f}% {100 * n2[2] / n2[0]:6.0f}%" if n2[0] else f" {'-':>7} {'-':>7}"))
        reg = collections.Counter(q[3] for x in V for q in x["cc"]); print(f"        regola dei contatti: " + ", ".join(f"{r}: {n}" for r, n in sorted(reg.items(), key=lambda z: str(z[0]))))
    for c, r in CONFRONTI:
        if (b, c) not in G or (b, r) not in G: continue
        A, Z = G[b, r], G[b, c]; comuni = sorted(set(A) & set(Z)); semi = sorted({k[0] for k in comuni})
        if not semi: continue
        B = [[rnd.choice(semi) for _ in semi] for _ in range(1000)]
        def ka(L): return [k for s in L for k in comuni if k[0] == s]
        def dif(L, f, x=False):
            K = ka(L); g = per_barca_x if x else per_barca; a, z = g([A[k] for k in K], f), g([Z[k] for k in K], f); return 100 * (z / a - 1) if a else float("nan")
        def med(L):
            K = ka(L); a = mediana([t for k in K for t in A[k]["fin"] if t]); z = mediana([t for k in K for t in Z[k]["fin"] if t]); return 100 * (z / a - 1)
        righe = []
        for nome, f in FASI.items():
            e = dif(semi, f); fx = sorted(dif(L, f) for L in B); righe.append(f"{nome} {e:+.0f}% [{fx[25]:+.0f}, {fx[974]:+.0f}]")
        for nome, f in ALTRE.items():
            e = dif(semi, f, True); fx = sorted(dif(L, f, True) for L in B); righe.append(f"{nome} {e:+.0f}% [{fx[25]:+.0f}, {fx[974]:+.0f}]")
        e = med(semi); fx = sorted(med(L) for L in B); righe.append(f"arrivo {e:+.1f}% [{fx[25]:+.1f}, {fx[974]:+.1f}]")
        print(f"  {c} contro {r} ({len(comuni)} regate): " + "; ".join(righe))
    t = lambda c, r: (lambda K: 100 * (per_barca([G[b, c][k] for k in K], FASI["tutti"]) / per_barca([G[b, r][k] for k in K], FASI["tutti"]) - 1))(sorted(set(G[b, c]) & set(G[b, r]))) if (b, c) in G and (b, r) in G else None
    a, z = t("24v", "24q"), t("6v", "6q")
    if a is not None and z is not None: print(f"  condizione per il passo 3: 24v contro 24q {a:+.0f}% (serve -20% o meno), 6v contro 6q {z:+.0f}% (serve +20% o meno) -> {'si' if a <= -20 and z <= 20 else 'no'}")
