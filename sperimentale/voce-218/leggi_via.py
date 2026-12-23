# Voce 218 §9.33: verdetto dell'anteprima dei rimedi prima del via (soglie scritte prima). Uso: leggi_via.py FILE [--rif srqvcka]
import collections as C, json, random, sys
A = sys.argv[1:]; RIF = A[A.index("--rif") + 1] if "--rif" in A else "srqvcka"; G = C.defaultdict(dict)
for l in open(A[0], encoding="utf8"):
    if l.startswith("{"): x = json.loads(l); G[x["var"]][x["seme"], x["tws"]] = x
riv = lambda c: c[1] and c[2]; conta = lambda f: lambda x: sum(1 for c in x["x"] if c and f(c))
for v in [k for k in G if k != RIF]:
    B, V = G[RIF], G[v]; com = sorted(set(B) & set(V)); semi = sorted({k[0] for k in com}); N = len(com); n = B[com[0]]["n"]
    rnd = random.Random(218); L = [[rnd.choice(semi) for _ in semi] for _ in range(1000)]
    print(f"\n== {v} contro {RIF}: {N} partenze a coppie, {len(semi)} semi, errori {sum(bool(g[k]['errori']) for g in (B, V) for k in com)}")
    def per(f):
        a, z = C.Counter(), C.Counter()
        for k in com: a[k[0]] += f(B[k]); z[k[0]] += f(V[k])
        return a, z
    def pct(nome, f):
        a, z = per(f); sa, sz = sum(a.values()), sum(z.values()); r = sorted(100 * (sum(z[s] for s in q) / u - 1) for q in L if (u := sum(a[s] for s in q))); d = 100 * (sz / sa - 1) if sa else 0
        print(f"  {nome:36} {sa:6.0f} -> {sz:6.0f} {d:+6.1f}%" + (f" [{r[int(.025 * len(r))]:+.1f}, {r[int(.975 * len(r))]:+.1f}]" if r else "")); return d, sz - sa
    def punti(nome, f, m=n):
        a, z = per(f); p = lambda q: 100 * sum(z[s] - a[s] for s in q) / (len(q) * (N / len(semi)) * m); r = sorted(map(p, L))
        print(f"  {nome:36} {100 * sum(a.values()) / (N * m):6.1f} -> {100 * sum(z.values()) / (N * m):6.1f} {p(semi):+6.1f} punti [{r[25]:+.1f}, {r[974]:+.1f}]"); return p(semi)
    pre = pct("fra rivali prima del via", conta(lambda c: riv(c) and c[0] < 0))[0]; pct("  prima di -60 s", conta(lambda c: riv(c) and c[0] < -60)); pct("  ultimo minuto", conta(lambda c: riv(c) and -60 <= c[0] < 0)); pct("  primi 30 s dopo il via", conta(lambda c: riv(c) and c[0] >= 0))
    tut = pct("fra rivali in tutto", conta(riv))[0]; pil = pct("contatti col pilota", conta(lambda c: not riv(c)))[0]; col = pct("colpe del pilota", lambda x: x["miaColpa"])[0]
    zz = pct("zig-zag", lambda x: x["zz"] + x["zzPre"])[0]; sc = pct("scuffie", lambda x: x["sc"])[1]
    tardi = punti("oltre 30 s", lambda x: sum(t is None or t > 30 for t in x["taglio"])); e15 = punti("entro 15 s", lambda x: sum(t is not None and t <= 15 for t in x["taglio"])); ant = punti("anticipate", lambda x: x["anticipo"] or 0)
    p15 = punti("pilota entro 15 s", lambda x: x["mioT"] is not None and x["mioT"] <= 15, 1); ms = lambda g: sorted(g[k]["msPasso"] for k in com)[N // 2]; print(f"  ms per passo, mediana {ms(B):.2f} -> {ms(V):.2f}")
    g = "g" in v; w = "w" in v or "o" in v
    reg = ([("prima del via almeno -25%", pre <= -25), ("oltre 30 s al piu' +0,5", tardi <= .5)] if g else []) + ([("oltre 30 s almeno -3 punti", tardi <= -3), ("fra rivali in tutto al piu' +5%", tut <= 5)] if w else [])
    reg += [("entro 15 s", e15 >= -1), ("anticipate", ant <= 1), ("pilota entro 15 s", p15 >= -3), ("contatti col pilota", pil <= 10), ("colpe del pilota", col <= 10), ("zig-zag", zz <= 10), ("scuffie", sc <= 5)]
    print("  " + ("PASSA" if all(o for _, o in reg) else "NON PASSA: " + ", ".join(q for q, o in reg if not o)))
