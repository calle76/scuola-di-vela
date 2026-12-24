# Voce 218 §9.33: verdetto dell'anteprima dei rimedi prima del via (soglie scritte prima). Uso: leggi_via.py FILE [--rif srqvcka]
import collections as C, json, random, sys
A = sys.argv[1:]; RIF = A[A.index("--rif") + 1] if "--rif" in A else "srqvcka"; G = C.defaultdict(dict)
for l in open(A[0], encoding="utf8"):
    if l.startswith("{"): x = json.loads(l); assert (x["seme"], x["tws"]) not in G[x["var"]], "regata doppia"; G[x["var"]][x["seme"], x["tws"]] = x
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
    reg = None; oc = lambda q: lambda x: sum(t > q for t in ([c.get("anticipata", 0) for _, c in x["rt"]] if "rt" in x else x["oc"]))   # §9.36: rivali dalla parte sbagliata per piu' di q secondi (causa_via.py, fino a 90 s)
    if "i" in v and "i" not in RIF:
        casi = sum(oc(30)(B[k]) for k in com); r30 = pct("anticipate, fuori oltre 30 s", oc(30))[0]; a30, z30 = per(oc(30)); su30 = sorted(100 * (sum(z30[s] for s in q) / max(1, sum(a30[s] for s in q)) - 1) for q in L)[974]; r60 = pct("anticipate, fuori oltre 60 s", oc(60))[1]; pct("anticipate, fuori oltre 85 s", oc(85))
        intere = "rt" not in V[com[0]]   # conferma (§9.36): regate intere, regole piu' larghe sul rientro e guardie del §9.34
        reg = [("base con almeno 60 casi", casi >= 60), ("fuori oltre 30 s", r30 <= -20 and su30 < 0 if intere else r30 <= -30), ("fuori oltre 60 s non di piu'", r60 <= 0), ("contatti fra rivali", tut <= 5), ("oltre 30 s", tardi <= (.5 if intere else .3)), ("entro 15 s", e15 >= -1), ("anticipate", ant <= 1), ("colpe del pilota", col <= 10)] + ([("contatti col pilota", pil <= 10), ("pilota entro 15 s", p15 >= -3), ("zig-zag", zz <= 10), ("scuffie", sc <= 10)] if intere else [])
    if set(v) & set("uf") and not set(RIF) & set("uf"):   # §9.38, avvicinamento scaglionato
        buco = conta(lambda c: riv(c) and -60 <= c[0] < -40); nb = sum(buco(B[k]) for k in com); picco = pct("fra rivali da -60 a -40 s", buco)[0]
        reg = [("base con almeno 40 contatti da -60 a -40 s", nb >= 40), ("da -60 a -40 s almeno -30%", picco <= -30), ("prima del via almeno -10%", pre <= -10), ("fra rivali in tutto non di piu'", tut <= 0), ("oltre 30 s al piu' +0,5", tardi <= .5),
               ("entro 15 s", e15 >= -1), ("anticipate", ant <= 1), ("pilota entro 15 s", p15 >= -3), ("contatti col pilota", pil <= 10), ("colpe del pilota", col <= 10), ("zig-zag", zz <= 10), ("scuffie", sc <= 5)]
    if set(v) & set("xz") and not set(RIF) & set("xz"):   # §9.40, meno spazio a chi si cede fra il via e la linea
        nb = sum(sum(t is None or t > 30 for t in B[k]["taglio"]) for k in com); SEMI = range(221901, 222001) if "--conferma" in A else range(222001, 222061)   # revisore: semi, venti e campi vuoti controllati
        assert set(B) == set(V) == {(s, w) for s in SEMI for w in (6, 10, 14)} and not any(G2[k]["errori"] for G2 in (B, V) for k in com), "regate mancanti, di troppo o con errori"
        assert all(len(G2[k]["taglio"]) == n and sum(t is not None for t in G2[k]["taglio"]) > n / 3 and len(G2[k]["x"]) == len(G2[k]["cc"]) and None not in G2[k]["x"] and G2[k]["barca"] == "fiocco" and G2[k]["caso"] == "24:tutte" for G2 in (B, V) for k in com), "campi vuoti"
        pil0 = sum(conta(lambda c: not riv(c))(B[k]) for k in com); col0 = sum(B[k]["miaColpa"] for k in com)
        reg = [("base: contatti col pilota almeno 20, colpe almeno 10", pil0 >= 20 and col0 >= 10), ("base con almeno 300 partenze oltre 30 s", nb >= 300), ("oltre 30 s almeno -3 punti", tardi <= -3), ("fra rivali in tutto al piu' +5%", tut <= 5),
               ("entro 15 s", e15 >= -1), ("anticipate", ant <= 1), ("pilota entro 15 s", p15 >= -3), ("contatti col pilota", pil <= 10), ("colpe del pilota", col <= 10), ("zig-zag", zz <= 10), ("scuffie", sc <= 5)]
        if "--conferma" in A:   # §9.40, regate intere: regole scritte prima di lanciarla
            def su(f):   # fascia al 95%, limite basso: sopra zero = peggioramento dimostrato
                a, z = per(f); r = sorted(sum(z[s] for s in q) / max(1, sum(a[s] for s in q)) - 1 for q in L); return r[25], r[974], sum(a.values())
            assert all(k in B[com[0]] for k in ("fin", "boeMale", "arr")) and N == 300, "conferma incompleta"
            p60 = conta(lambda c: riv(c) and 0 <= c[0] < 60); boa = conta(lambda c: riv(c) and c[0] >= 60 and c[5] <= 40); dopo = conta(lambda c: riv(c) and c[0] >= 60)
            pct("fra rivali, primi 60 s dopo il via", p60); pct("fra rivali, dopo i 60 s", dopo); pct("fra rivali entro 40 m da una boa, dopo i 60 s", boa); pct("boe sbagliate", lambda x: x["boeMale"]); arr = pct("arrivati", lambda x: x["arr"])[0]
            fin = lambda G: (lambda K: sum(G[k]["fin"][i] for k, i in K) / len(K))([(k, i) for k in com for i in range(n) if B[k]["fin"][i] is not None and V[k]["fin"][i] is not None]); tf = 100 * (fin(V) / fin(B) - 1); print(f"  tempo d'arrivo, chi arriva in tutte e due: {tf:+.2f}%")
            lt = sorted(100 * sum(sum(t is None or t > 30 for t in V[s, w]["taglio"]) - sum(t is None or t > 30 for t in B[s, w]["taglio"]) for s in q for w in {k[1] for k in com}) / (len(q) * N / len(semi) * n) for q in L)
            reg = [reg[0], ("base con almeno 500 partenze oltre 30 s", nb >= 500), ("oltre 30 s almeno -3 punti, fascia sotto zero", tardi <= -3 and lt[974] < 0), ("fra rivali in tutto al piu' +5%", tut <= 5), ("primi 60 s: nessun peggioramento dimostrato, base almeno 50", su(p60)[0] <= 0 and su(p60)[2] >= 50),
                   ("vicino alle boe: nessun peggioramento dimostrato, base almeno 50", su(boa)[0] <= 0 and su(boa)[2] >= 50), ("boe sbagliate: nessun peggioramento dimostrato", su(lambda x: x["boeMale"])[0] <= 0), ("arrivati non meno di -0,5%", arr >= -.5), ("arrivo al piu' +2%", tf <= 2),
                   ("entro 15 s", e15 >= -1), ("anticipate", ant <= 1), ("pilota entro 15 s", p15 >= -3), ("contatti col pilota", pil <= 10), ("colpe del pilota", col <= 10), ("zig-zag", zz <= 10), ("scuffie", sc <= 10)]; [print("  " + ("ok       " if o else "NO       ") + q) for q, o in reg]
    g = "g" in v; w = "w" in v or "o" in v
    if reg is None:
        reg = ([("prima del via almeno -25%", pre <= -25), ("oltre 30 s al piu' +0,5", tardi <= .5)] if g else []) + ([("oltre 30 s almeno -3 punti", tardi <= -3), ("fra rivali in tutto al piu' +5%", tut <= 5)] if w else [])
        reg += [("entro 15 s", e15 >= -1), ("anticipate", ant <= 1), ("pilota entro 15 s", p15 >= -3), ("contatti col pilota", pil <= 10), ("colpe del pilota", col <= 10), ("zig-zag", zz <= 10), ("scuffie", sc <= 5)]
    print("  " + ("PASSA" if all(o for _, o in reg) else "NON PASSA: " + ", ".join(q for q, o in reg if not o)))
