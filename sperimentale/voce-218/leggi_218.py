# Voce 218: legge misura_218.py. Uso: leggi_218.py [--cause] [--rif 0] file...
# --cause: solo la variante di riferimento: S0 (in poppa, regola 10: chi cedeva aveva scelte permesse fra 10 e 3 s prima?) e il quadro dell'ultimo minuto prima del via e delle boe.
import collections as C, json, random, sys
A = sys.argv[1:]; RIF = A[A.index("--rif") + 1] if "--rif" in A else "0"; F = [a for i, a in enumerate(A) if not a.startswith("--") and (i == 0 or A[i - 1] != "--rif")]
G = C.defaultdict(dict)
for f in F:
    for l in open(f, encoding="utf8"):
        if l.startswith("{"): x = json.loads(l); G[x["barca"], x["caso"], x["var"]][x["seme"], x["tws"]] = x
riv = lambda c: 0 not in (c[1], c[2])
def fase(c):   # c = x218
    t, dm = c[0], c[5]
    return "prima di -60 s" if t < -60 else "ultimo minuto" if t < 0 else "primi 60 s" if t < 60 else "boa (40 m)" if dm <= 40 else "poppa R10" if c[3] == 10 and c[4] in (3, 6) else "bolina R10" if c[3] == 10 else "resto altro"
FASI = ["prima di -60 s", "ultimo minuto", "primi 60 s", "boa (40 m)", "poppa R10", "bolina R10", "resto altro"]
if "--cause" in A:
    for (b, k, v), g in sorted(G.items()):
        if v != RIF: continue
        X = [c for x in g.values() for c in x["x"] if c and riv(c)]; print(f"== {b} {k} {v}: {len(g)} regate, {len(X)} contatti")
        P = [c for c in X if fase(c) == "poppa R10"]; n = C.Counter()
        for c in P:
            q = [d for d in c[12] if 3 <= d[0] <= 10]; n["nessuna decisione nuova" if not q else "sempre senza scelte" if not any(d[1] for d in q) else "a volte senza scelte" if any(not d[1] for d in q) else "aveva sempre scelte"] += 1
        print("  S0 poppa R10:", len(P), dict(n))
        for nome in ("ultimo minuto", "boa (40 m)"):
            Q = [c for c in X if fase(c) == nome]; print(f"  {nome}: {len(Q)}")
            col = lambda c: c[1] if c[6] == c[1] else c[2]
            i_ = lambda c: 0 if c[6] == c[1] else 1
            print("    regola", C.Counter(c[3] for c in Q).most_common(7))
            print("    stato colpevole / altro", C.Counter((c[7][i_(c)], c[7][1 - i_(c)]) for c in Q).most_common(8))
            print("    il colpevole cedeva a:", C.Counter("proprio quella" if c[8][i_(c)] == c[2 - i_(c)] else "nessuno" if c[8][i_(c)] < 0 else "un'altra" for c in Q), "| l'altra cedeva a:", C.Counter("al colpevole" if c[8][1 - i_(c)] == c[6] else "nessuno" if c[8][1 - i_(c)] < 0 else "un'altra" for c in Q))
            print("    velocita' colpevole m/s", sorted(C.Counter(int(c[10][i_(c)] * 2) / 2 for c in Q).items()), "| altro", sorted(C.Counter(int(c[10][1 - i_(c)] * 2) / 2 for c in Q).items()))
            print("    virata <=10 s: colpevole", sum(c[9][i_(c)] <= 10 for c in Q), "altro", sum(c[9][1 - i_(c)] <= 10 for c in Q), "| stesse mure", sum(c[11][0] * c[11][1] > 0 for c in Q))
            print("    angolo colpevole (30 gradi)", sorted(C.Counter(abs(c[11][i_(c)]) // 30 * 30 for c in Q).items()), "| altro", sorted(C.Counter(abs(c[11][1 - i_(c)]) // 30 * 30 for c in Q).items()))
            print("    tempo", sorted(C.Counter(int(c[0] // 10 * 10) for c in Q).items())[:8] if nome == "ultimo minuto" else sorted(C.Counter(c[4] for c in Q).items()), "| metri dalla boa", sorted(C.Counter(c[5] // 10 * 10 for c in Q).items()))
    sys.exit()
for (b, k, v), g0 in sorted(G.items()):
    if v == RIF or (b, k, RIF) not in G: continue
    R0 = G[b, k, RIF]; com = sorted(set(R0) & set(g0)); R = {q: R0[q] for q in com}; g = {q: g0[q] for q in com}; semi = sorted({q[0] for q in com}); rnd = random.Random(218); n = g[com[0]]["n"]; N = len(com)
    print(f"\n== {b} {k}: {v} contro {RIF}, {N} regate in comune (rif {len(R0)}, variante {len(g0)}), errori {sum(bool(x['errori']) for x in g.values())}, strambate/mosse nuove a regata {sum(x['n218'] for x in g.values()) / N:.1f}")
    def riga(nome, val):
        a, z = C.Counter(), C.Counter()
        for q in com: a[q[0]] += val(R[q]); z[q[0]] += val(g[q])
        sa, sz = sum(a.values()), sum(z.values()); r = []
        for _ in range(1000):
            L = [rnd.choice(semi) for _ in semi]; u = sum(a[s] for s in L)
            if u: r.append(100 * (sum(z[s] for s in L) / u - 1))
        r.sort(); print(f"   {nome:34} {sa:7.0f} -> {sz:7.0f}  " + (f"{100 * (sz / sa - 1):+.1f}% [{r[int(.025 * len(r))]:+.1f}, {r[int(.975 * len(r))]:+.1f}]" if sa and r else ""))
    riga("CONTATTI FRA RIVALI", lambda x: sum(1 for c in x["x"] if c and riv(c)))
    for f in FASI: riga("  " + f, lambda x: sum(1 for c in x["x"] if c and riv(c) and fase(c) == f))
    for w in sorted({q[1] for q in com}): riga(f"  tutti a {w} nodi", lambda x: sum(1 for c in x["x"] if c and riv(c)) if x["tws"] == w else 0)
    riga("contatti col pilota", lambda x: sum(1 for c in x["x"] if c and not riv(c))); riga("colpe del pilota", lambda x: x["miaColpa"]); riga("zig-zag", lambda x: x["zz"] + x["zzPre"])
    riga("scuffie", lambda x: x["sc"]); riga("fermi", lambda x: x["ferme"]); riga("regate con boe sbagliate", lambda x: int(x["boeMale"] > 0)); riga("boe sbagliate", lambda x: x["boeMale"])
    pc = lambda gg, f: 100 * sum(f(t) for x in gg.values() for t in x["taglio"]) / (N * n)
    for nome, f in (("rivali entro 15 s", lambda t: t is not None and t <= 15), ("oltre 30 s o mai partiti", lambda t: t is None or t > 30)): print(f"   {nome:34} {pc(R, f):.1f} -> {pc(g, f):.1f} ({pc(g, f) - pc(R, f):+.1f} punti)")
    for nome, f in (("anticipate %", lambda gg: 100 * sum(x["anticipo"] or 0 for x in gg.values()) / (N * n)), ("pilota entro 15 s %", lambda gg: 100 * sum(x["mioT"] is not None and x["mioT"] <= 15 for x in gg.values()) / N), ("arrivati %", lambda gg: 100 * sum(x["arr"] for x in gg.values()) / (N * n)), ("ms a passo, mediana", lambda gg: sorted(x["msPasso"] for x in gg.values())[N // 2])): print(f"   {nome:34} {f(R):.2f} -> {f(g):.2f} ({f(g) - f(R):+.2f})")
    cp = [(p, q) for u in com for p, q in zip(R[u]["fin"], g[u]["fin"]) if p is not None and q is not None]
    if cp: print(f"   {'arrivo rivali, a coppie':34} {100 * (sum(q for _, q in cp) / sum(p for p, _ in cp) - 1):+.2f}% su {len(cp)}")
