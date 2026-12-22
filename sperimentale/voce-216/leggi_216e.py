# Voce 216, passo E (docs/PROPOSTA-VOCE-216.md §9, soglie scritte prima): legge misura_216.py --casi 24vhsoy --var b5,e1,e2.
# E1: contatti fra rivali in tutta la regata, estremo della fascia al 95% vicino allo zero <= -30%; E2 <= -70%. B5 solo informazione.
# Guardie del §9 e delle correzioni dopo il revisore. Contatti anche per fase: prima del via, primi 60 s, entro 40 m da una boa, resto.
# --fascia-boe (§10, decisione di Ale del 22 dic): le regate con boe sbagliate non passano solo se la fascia al 95% della differenza sta tutta sopra lo zero
# Uso: leggi_216e.py [--fascia-boe] file...
import collections, gzip, json, random, statistics, sys
def righe(f):
    with (gzip.open(f, "rt", encoding="utf8") if f.endswith(".gz") else open(f, encoding="utf8")) as h:
        for l in h:
            if l.startswith("{"): yield json.loads(l)
G = collections.defaultdict(dict)
for f in [a for a in sys.argv[1:] if a != '--fascia-boe']:
    for x in righe(f): G[x["barca"], x["caso"], x["var"]][(x["seme"], x["tws"])] = x
riv = lambda c: 0 not in (c[1], c[2])
FASI = (("prima del via", lambda c: c[0] < 0), ("primi 60 s", lambda c: 0 <= c[0] < 60), ("entro 40 m da una boa", lambda c: c[0] >= 60 and c[5] is not None and c[5] <= 40), ("resto", lambda c: c[0] >= 60 and (c[5] is None or c[5] > 40)))
def esito(ok): return "passa" if ok else "NON PASSA"
for (b, caso, v0), rif in sorted(G.items()):
    if v0 != "0": continue
    n = next(iter(rif.values()))["n"]; nr = len(rif); semi = sorted({k[0] for k in rif})
    print(f"\n== {b} {caso}: {nr} regate, {n} rivali; errori di pagina {sum(bool(x['errori']) for x in rif.values())}")
    tot = lambda gg, f=lambda c: True: {k: sum(1 for c in x["cc"] if riv(c) and f(c)) for k, x in gg.items()}
    print(f"   riferimento: contatti fra rivali {sum(tot(rif).values()) / nr:.2f} a regata; col pilota {sum(len(x['cc']) - sum(tot({0: x}).values()) for x in rif.values()) / nr:.2f}")
    for v in ("b5", "e1", "e2", "e3", "e4", "f4", "f2", "f2d", "b4f2d", "b4f2d30"):
        g = G.get((b, caso, v))
        if not g: continue
        comuni = set(g) & set(G[b, caso, "0"])   # pezzi fermati a meta' dal limite di 4 ore: si confrontano solo le regate presenti in tutte e due
        if len(comuni) < len(G[b, caso, "0"]) or len(comuni) < len(g): print(f"  {v}: regate in comune col riferimento {len(comuni)} (riferimento {len(G[b, caso, "0"])}, variante {len(g)})")
        g = {k: g[k] for k in comuni}; rif = {k: G[b, caso, "0"][k] for k in comuni}; nr = len(comuni); semi = sorted({k[0] for k in comuni})
        rnd = random.Random(216); tutto = True
        def riga(nome, val, ok=None):
            global tutto
            if ok is not None: tutto = tutto and ok
            print(f"     {nome:58} {val}  {'' if ok is None else esito(ok)}")
        def fascia(a, z):
            A = collections.Counter(); Z = collections.Counter()
            for k in a: A[k[0]] += a[k]; Z[k[0]] += z[k]
            r = []
            for _ in range(1000):
                L = [rnd.choice(semi) for _ in semi]; u = sum(A[s] for s in L)
                if u: r.append(100 * (sum(Z[s] for s in L) / u - 1))
            r.sort(); return r[25], r[974]
        print(f"  -- {v} (emergenza: {sum(x.get('em') or x.get('t216') or 0 for x in g.values()) / nr:.0f} s-barca a regata, episodi {sum(x.get('epEm') or 0 for x in g.values()) / nr:.0f}, virate {sum(x.get('giraEm') or 0 for x in g.values()) / nr:.0f}, quasi fermi {sum(x.get('fermoEm') or 0 for x in g.values()) / nr:.0f} s; episodio piu' lungo, mediana {statistics.median([x.get('maxEm') or 0 for x in g.values()]):.1f} s)")
        a, z = tot(rif), tot(g); e = 100 * (sum(z.values()) / sum(a.values()) - 1); lo, hi = fascia(a, z)
        soglia = {"e1": -30, "e2": -70, "e3": -30, "e4": -70, "f4": -30, "f2": -30, "f2d": -30, "b4f2d": -30, "b4f2d30": -30}.get(v)
        riga("contatti fra rivali in tutta la regata" + (f" (fascia sotto {soglia}%)" if soglia else " (informazione)"), f"{sum(a.values())} -> {sum(z.values())} ({e:+.1f}% [{lo:+.1f}, {hi:+.1f}])", hi <= soglia if soglia else None)
        for nome, f in FASI:
            a, z = tot(rif, f), tot(g, f)
            if sum(a.values()): lo, hi = fascia(a, z); riga(f"   {nome}", f"{sum(a.values())} -> {sum(z.values())} ({100 * (sum(z.values()) / sum(a.values()) - 1):+.1f}% [{lo:+.1f}, {hi:+.1f}])")
        if not soglia: continue
        pil = lambda gg: sum(sum(1 for c in x["cc"] if not riv(c)) for x in gg.values()); e = 100 * (pil(g) / pil(rif) - 1)
        riga("contatti col pilota (non oltre +10%)", f"{pil(rif)} -> {pil(g)} ({e:+.1f}%)", e <= 10)
        mc = lambda gg: sum(x["miaColpa"] for x in gg.values()); e = 100 * (mc(g) / mc(rif) - 1) if mc(rif) else float("nan")
        riga("colpe del pilota (non oltre +10%)", f"{mc(rif)} -> {mc(g)} ({e:+.1f}%)", e <= 10)
        pc = lambda gg, f: 100 * sum(f(t) for x in gg.values() for t in x["taglio"]) / (len(gg) * n)
        d = pc(g, lambda t: t is not None and t <= 15) - pc(rif, lambda t: t is not None and t <= 15)
        riga("rivali entro 15 s dal via (non meno di -3 punti)", f"{d:+.1f} punti", d >= -3)
        d = pc(g, lambda t: t is None or t > 30) - pc(rif, lambda t: t is None or t > 30)
        riga("rivali oltre 30 s o mai partiti (non oltre +3 punti)", f"{d:+.1f} punti", d <= 3)
        an = lambda gg: 100 * sum(x["anticipo"] or 0 for x in gg.values()) / (len(gg) * n); d = an(g) - an(rif)
        riga("partenze anticipate (non oltre +2 punti)", f"{an(rif):.1f} -> {an(g):.1f} ({d:+.1f})", d <= 2)
        m15 = lambda gg: 100 * sum(x["mioT"] is not None and x["mioT"] <= 15 for x in gg.values()) / len(gg); d = m15(g) - m15(rif)
        riga("pilota parte entro 15 s (non meno di -3 punti)", f"{m15(rif):.1f} -> {m15(g):.1f} ({d:+.1f})", d >= -3)
        ar = lambda gg: 100 * sum(x["arr"] for x in gg.values()) / (len(gg) * n); d = ar(g) - ar(rif)
        riga("rivali arrivati (non meno di -1 punto)", f"{ar(rif):.1f} -> {ar(g):.1f} ({d:+.1f})", d >= -1)
        cp = [(p, q) for k in rif for p, q in zip(rif[k]["fin"], g[k]["fin"]) if p is not None and q is not None]   # a coppie: stessa regata, stessa barca
        e = 100 * (sum(q for p, q in cp) / sum(p for p, q in cp) - 1); lim = 1 if v in ("e1", "e3") else 2
        riga(f"tempo d'arrivo dei rivali, a coppie (non oltre +{lim}%)", f"{e:+.2f}% su {len(cp)} coppie", e <= lim)
        sc = lambda gg: sum(x["sc"] for x in gg.values()); riga("scuffie dei rivali (non oltre +5)", f"{sc(rif)} -> {sc(g)}", sc(g) <= sc(rif) + 5)
        fe = lambda gg: sum(x["ferme"] for x in gg.values()); riga("rivali fermi dopo il via (non oltre +5)", f"{fe(rif)} -> {fe(g)}", fe(g) <= fe(rif) + 5)
        bm = lambda gg: sum(x["boeMale"] > 0 for x in gg.values()); 
        if "--fascia-boe" in sys.argv:
            D = collections.Counter()
            for k in rif: D[k[0]] += (g[k]["boeMale"] > 0) - (rif[k]["boeMale"] > 0)
            r = sorted(sum(D[rnd.choice(semi)] for _ in semi) for _ in range(1000)); riga("regate con boe sbagliate (fascia non tutta sopra lo zero)", f"{bm(rif)} -> {bm(g)} [{r[25]:+d}, {r[974]:+d}]", r[25] <= 0)
        else: riga("regate con boe sbagliate (non oltre +2)", f"{bm(rif)} -> {bm(g)}", bm(g) <= bm(rif) + 2)
        if v in ("e2", "e4"):
            md = statistics.median([x.get("maxEm") or 0 for x in g.values()]); riga("episodio d'emergenza piu' lungo, mediana (non oltre 10 s)", f"{md:.1f} s", md <= 10)
        print(f"     => {b} {caso} {v}: {'TUTTO PASSA' if tutto else 'non passa'}")
