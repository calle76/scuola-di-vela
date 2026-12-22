# Voce 216, passo B (docs/PROPOSTA-VOCE-216.md §7.3): legge le uscite di misura_216.py --var ... e dà B-1 e le guardie G-1...G-8 per ogni variante contro «0».
# Soglie copiate dalla proposta (scritte prima). B-1 con la fascia al 95% ricampionando i semi (1000 volte); le guardie col valore stimato.
# Prima del via 6q e 6vhsoy hanno lo stesso codice: B-1, G-2, G-3, G-4 su 6q, e si controlla che 6vhsoy dia gli stessi contatti prima del via.
# Uso: leggi_216b.py file...   (anche .gz)
import collections, gzip, json, random, sys
def righe(f):
    with (gzip.open(f, "rt", encoding="utf8") if f.endswith(".gz") else open(f, encoding="utf8")) as h:
        for l in h:
            if l.startswith("{"): yield json.loads(l)
FD = "--fascia-dopo" in sys.argv   # conferma di B4 (Ale, 22 dic): G-1 e boe sbagliate non passano solo se la fascia al 95% sta tutta sopra lo zero
X = [x for f in sys.argv[1:] if not f.startswith("--") for x in righe(f)]
G = collections.defaultdict(dict)
for x in X:
    k = (x["seme"], x["tws"])
    if k in G[x["barca"], x["caso"], x["var"]]: raise SystemExit(f"regata doppia {k}")
    G[x["barca"], x["caso"], x["var"]][k] = x
print(f"regate {len(X)}, errori di pagina {sum(bool(x['errori']) for x in X)}")
riv = lambda c: 0 not in (c[1], c[2])
def conta(g, f): return {k: sum(1 for c in x["cc"] if f(c)) for k, x in g.items()}
def rapporto(a, z): ta, tz = sum(a.values()), sum(z.values()); return 100 * (tz / ta - 1) if ta else float("nan")
def fascia(a, z, semi, rnd):
    r = []
    for _ in range(1000):
        L = [rnd.choice(semi) for _ in semi]; u = sum(a[k] for s in L for k in a if k[0] == s); v = sum(z[k] for s in L for k in z if k[0] == s)
        if u: r.append(100 * (v / u - 1))
    r.sort(); return r[25], r[974]
def esito(ok): return "passa" if ok else "NON PASSA"
for b in ("deriva", "fiocco"):
    for caso in ("6q", "6vhsoy"):
        rif = G.get((b, caso, "0"))
        if not rif: continue
        n = next(iter(rif.values()))["n"]; nr = len(rif)
        pre = conta(rif, lambda c: c[0] < 0 and riv(c))
        print(f"\n== {b} {caso}: {nr} regate; riferimento: contatti fra rivali prima del via {sum(pre.values())} ({sum(pre.values()) / nr:.2f} a regata)  G-6 {esito(sum(pre.values()) >= 300)} (almeno 300)")
        if caso == "6vhsoy" and G.get((b, "6q", "0")):   # controllo dello strumento: prima del via stesso codice
            for v in sorted({k[2] for k in G if k[0] == b}):
                p, q = G.get((b, "6q", v), {}), G.get((b, "6vhsoy", v), {})
                div = sum(1 for k in p if k in q and [c for c in p[k]["cc"] if c[0] < 0] != [c for c in q[k]["cc"] if c[0] < 0])
                print(f"   controllo: variante {v}, regate con contatti prima del via diversi fra 6q e 6vhsoy: {div} su {len(p)}")
        semi = sorted({k[0] for k in rif}); rnd = random.Random(216)
        for v in sorted(k[2] for k in G if k[0] == b and k[1] == caso and k[2] != "0"):
            g = G[b, caso, v]
            if set(g) != set(rif): print(f"   {v}: regate diverse dal riferimento ({len(g)} e {nr}), salto"); continue
            print(f"  -- variante {v}")
            tutto = True
            def riga(nome, val, ok, testo=""):
                global tutto
                tutto = tutto and ok; print(f"     {nome:62} {val}  {esito(ok)} {testo}")
            if caso == "6q":
                z = conta(g, lambda c: c[0] < 0 and riv(c)); e = rapporto(pre, z); lo, hi = fascia(pre, z, semi, rnd)
                riga("B-1 contatti fra rivali prima del via (-40%, fascia sotto -20%)", f"{e:+.1f}% [{lo:+.1f}, {hi:+.1f}]", e <= -40 and hi < -20)
                a, z = conta(rif, lambda c: c[0] < 0 and not riv(c)), conta(g, lambda c: c[0] < 0 and not riv(c)); e = rapporto(a, z)
                riga("G-2 contatti col pilota prima del via (non oltre +10%)", f"{e:+.1f}%", e <= 10)
                q15 = lambda gg: 100 * sum(t is not None and t <= 15 for x in gg.values() for t in x["taglio"]) / (len(gg) * n)
                an = lambda gg: 100 * sum(x["anticipo"] or 0 for x in gg.values()) / (len(gg) * n)
                d1, d2 = q15(g) - q15(rif), an(g) - an(rif)
                riga("G-3 rivali entro 15 s dal via (non meno di -3 punti)", f"{q15(rif):.1f} -> {q15(g):.1f} ({d1:+.1f})", d1 >= -3)
                riga("G-3 partenze anticipate (non oltre +2 punti)", f"{an(rif):.1f} -> {an(g):.1f} ({d2:+.1f})", d2 <= 2)
                zz = lambda gg: sum(x["zzPre"] for x in gg.values()); e = 100 * (zz(g) / zz(rif) - 1) if zz(rif) else float("nan")
                riga("G-4 zig-zag dei rivali prima del via (non oltre +10%)", f"{zz(rif)} -> {zz(g)} ({e:+.1f}%)", e <= 10)
                m15 = lambda gg: 100 * sum(x["mioT"] is not None and x["mioT"] <= 15 for x in gg.values()) / len(gg); d = m15(g) - m15(rif)
                riga("G-8 pilota parte entro 15 s (non meno di -3 punti)", f"{m15(rif):.1f} -> {m15(g):.1f} ({d:+.1f})", d >= -3)
            a, z = conta(rif, lambda c: c[0] >= 0 and riv(c)), conta(g, lambda c: c[0] >= 0 and riv(c)); e = rapporto(a, z)
            if FD:
                lo, hi = fascia(a, z, semi, rnd); riga("G-1 contatti fra rivali dopo il via (fascia non tutta sopra 0)", f"{sum(a.values())} -> {sum(z.values())} ({e:+.1f}% [{lo:+.1f}, {hi:+.1f}])", lo <= 0)
            else: riga("G-1 contatti fra rivali dopo il via (non oltre +10%)", f"{sum(a.values())} -> {sum(z.values())} ({e:+.1f}%)", e <= 10)
            ar = lambda gg: 100 * sum(x["arr"] for x in gg.values()) / (len(gg) * n); d = ar(g) - ar(rif)
            riga("G-5 rivali arrivati (non meno di -1 punto)", f"{ar(rif):.1f} -> {ar(g):.1f} ({d:+.1f})", d >= -1)
            bm = lambda gg: sum(x["boeMale"] > 0 for x in gg.values())
            if FD:
                dd = {k: (g[k]["boeMale"] > 0) - (rif[k]["boeMale"] > 0) for k in rif}; D = []
                for _ in range(1000):
                    L = [rnd.choice(semi) for _ in semi]; D.append(sum(dd[k] for sm in L for k in dd if k[0] == sm))
                D.sort(); riga("G-5 regate con boe dal lato sbagliato (fascia non tutta sopra 0)", f"{bm(rif)} -> {bm(g)} [{D[25]:+d}, {D[974]:+d}]", D[25] <= 0)
            else: riga("G-5 regate con boe dal lato sbagliato (non oltre +2)", f"{bm(rif)} -> {bm(g)}", bm(g) <= bm(rif) + 2)
            fe = lambda gg: sum(x["ferme"] for x in gg.values()); sc = lambda gg: sum(x["sc"] for x in gg.values())
            riga("G-7 rivali fermi oltre 10 s dopo il via (non oltre +5)", f"{fe(rif)} -> {fe(g)}", fe(g) <= fe(rif) + 5)
            riga("G-7 scuffie dei rivali (non oltre +5)", f"{sc(rif)} -> {sc(g)}", sc(g) <= sc(rif) + 5)
            tf = lambda gg: [t for x in gg.values() for t in x["fin"] if t is not None]; ta, tz = tf(rif), tf(g); e = 100 * (sum(tz) / len(tz) / (sum(ta) / len(ta)) - 1)
            riga("G-7 tempo d'arrivo medio dei rivali (non oltre +1%)", f"{sum(ta) / len(ta):.1f} -> {sum(tz) / len(tz):.1f} s ({e:+.2f}%)", e <= 1)
            mc = lambda gg: sum(x["miaColpa"] for x in gg.values()); e = 100 * (mc(g) / mc(rif) - 1) if mc(rif) else float("nan")
            riga("G-8 contatti per colpa del pilota (non oltre +10%)", f"{mc(rif)} -> {mc(g)} ({e:+.1f}%)", e <= 10)
            print(f"     => {b} {caso} {v}: {'TUTTO PASSA' if tutto else 'non passa'}")
