# Voce 219 §14, riga 2: i rivali con la vela nuova e senza il limite fisso dei 41 gradi. La regata e' quella di sperimentale/fiocco-f2/misura_rivali_fiocco.py (sei barche, regata intera, stessi semi);
# in piu', per ogni strambata dei rivali prima dell'arrivo (il boma cambia lato oltre 90 gradi dal vento): boma al passaggio (come la strambata violenta del giocatore, js/gioco.js: oltre 45 gradi), sbandamento massimo nei 5 s dopo, scuffia entro 5 s;
# e in poppa piena (oltre 165 gradi) i secondi in tutto e quelli col boma sotto 45 gradi.
# Uso (giro «Misura», gioco e patch): misura_rivali_219.py --semi A-B [--vento 6,10,14,18] [--barche deriva,fiocco]      --leggi gioco.txt patch.txt
import asyncio, json, os, pathlib, random, statistics, sys
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI.parent / "fiocco-f2")); import misura_rivali_fiocco as M
def c(a, b):
    assert M.CORSA.count(a) == 1, (a, M.CORSA.count(a)); M.CORSA = M.CORSA.replace(a, b)
c("let passi = 0, via = null;", "const G = riv.map(() => ({ lato: 0, b: [], ap: null, poppa: 0, stretto: 0 })), STR = [], CT = [], VT = [], GD = []; let nc = 0, passi = 0, via = null;")
c("riv.forEach((b, i) => { const q = st[i];", """{ const L = R.contLog || []; while (nc < L.length){ const k = L[nc++], v = [k.i, k.j].map(n => { const s = R.boats[n].S; return Math.round(Math.abs(norm180(sv.windAt(s.x, s.y).twd - s.h))); }); CT.push([+k.t.toFixed(1), k.i, k.j, ...v]); } } /* V13: ogni contatto con gli angoli dal vento delle due barche */
    riv.forEach((b, i) => { const g = G[i], s = b.S;
      { const q = norm180(sv.windAt(s.x, s.y).twd - s.h), m = Math.sign(q); if (g.v){ g.v[2] = Math.max(g.v[2], s.heel); if (s.capsized) g.v[4] = 1; if (g.v[3] === null && R.t - g.v[0] >= 3) g.v[3] = s.u * 1.944; if (R.t - g.v[0] > 5 || g.v[4]){ VT.push(g.v.map(x => x === null ? null : +x.toFixed(1))); g.v = null; } }
        if (s.capsized || b.fin !== null || b.dnf) g.m = 0; else { if (m && g.m && m !== g.m && Math.abs(q) < 90 && !g.v) g.v = [R.t, sv.windAt(s.x, s.y).tws * 1.944, s.heel, null, 0]; if (m) g.m = m; }
        const d = b.gDebt || 0; if (d > (g.d || 0)) g.dt = R.t; if (g.d > 0 && d === 0 && b.fin === null) GD.push(+(R.t - g.dt).toFixed(1)); g.d = d; } /* V13: virate [quando, vento, sbandamento massimo in 5 s, nodi dopo 3 s, scuffia]; secondi dalla penalita' ai giri finiti */
      if (b.fin !== null || b.dnf || R.t < 0){ g.lato = 0; g.ap = null; return; } const w = sv.windAt(s.x, s.y), A = Math.abs(norm180(w.twd - s.h));
      if (g.ap){ g.ap[3] = Math.max(g.ap[3], Math.abs(s.heel)); if (s.capsized) g.ap[4] = 1; if (R.t - g.ap[0] > 5 || g.ap[4]){ STR.push(g.ap.map(v => +v.toFixed(1))); g.ap = null; } }
      if (s.capsized){ g.lato = 0; g.b = []; return; } if (g.lato && s.boomSide !== g.lato && A > 90 && !g.ap) g.ap = [R.t, w.tws * 1.944, g.b.length ? g.b[g.b.length - 1] : 0, Math.abs(s.heel), 0, A, Math.max(0, ...g.b)]; g.lato = s.boomSide; g.b.push(s.boom); if (g.b.length > 60) g.b.shift();
      if (A > 165){ g.poppa += dt; if (s.boom < 45) g.stretto += dt; } });
    riv.forEach((b, i) => { const q = st[i];""")
c("return { n: riv.length,", "return { str: STR, ct: CT, vt: VT, gd: GD, poppa: +G.reduce((a, g) => a + g.poppa, 0).toFixed(1), stretto: +G.reduce((a, g) => a + g.stretto, 0).toFixed(1), n: riv.length,")
def leggi(fa, fb):
    L = [{(x["seme"], x["tws"], x["barca"]): x for x in (json.loads(l) for l in open(f, encoding="utf8") if l.startswith("{"))} for f in (fa, fb)]
    for bar in ("deriva", "fiocco"):
        K = sorted(k for k in set(L[0]) & set(L[1]) if k[2] == bar)
        if not K: print(bar, "NESSUNA REGATA"); continue
        print(f"\n{bar}: {len(K)} regate a coppie (gioco / patch), errori di pagina {sum(bool(m[k]['errori']) for m in L for k in K)}")
        semi = sorted({k[0] for k in K}); rnd = random.Random(219)
        def conta(nome, f):
            S = [{s: sum(f(m[k]) for k in K if k[0] == s) for s in semi} for m in L]; a, b = (sum(q.values()) for q in S); D = []
            for _ in range(2000):
                q = rnd.choices(semi, k=len(semi)); u, v = (sum(z[s] for s in q) for z in S); D.append(100 * (v / u - 1) if u else 0)
            D.sort(); print(f"  {nome}: {a:.0f} / {b:.0f}" + (f"  ({100 * (b / a - 1):+.1f}%, fascia 95% da {D[50]:+.1f} a {D[1949]:+.1f}%)" if a else ""))
        conta("strambate", lambda x: len(x["str"])); conta("strambate con boma oltre 45 gradi", lambda x: sum(s[2] > 45 for s in x["str"])); conta("strambate con sbandamento oltre 30 gradi", lambda x: sum(s[3] > 30 for s in x["str"]))
        conta("scuffie entro 5 s dalla strambata", lambda x: sum(s[4] for s in x["str"])); conta("scuffie", lambda x: x["sc"]); conta("  senza dettaglio (non contate nelle due righe sotto)", lambda x: x["sc"] - len(x["dove"])); conta("  di cui in gara, dal via all'arrivo", lambda x: sum(d[0] >= 0 and d[2] != "arrivata" for d in x["dove"])); conta("  di cui dopo l'arrivo", lambda x: sum(d[2] == "arrivata" for d in x["dove"])); conta("contatti", lambda x: x["cont"]); conta("contatti fra rivali", lambda x: x["contRiv"])
        if all("ct" in m[k] for m in L for k in K):
            for n, g in (("prima del via", lambda c: c[0] < 0), ("dopo il via", lambda c: c[0] >= 0), ("dopo il via, tutte e due in poppa (oltre 120 gradi)", lambda c: c[0] >= 0 and min(c[3:]) > 120)): conta("  di cui " + n, lambda x: sum(c[1] > 0 and g(c) for c in x["ct"]))
        if all("vt" in m[k] for m in L for k in K):
            conta("virate", lambda x: len(x["vt"])); conta("virate con sbandamento oltre 30 gradi", lambda x: sum(v[2] > 30 for v in x["vt"])); conta("scuffie entro 5 s dalla virata", lambda x: sum(v[4] for v in x["vt"])); conta("virate sotto 1 nodo dopo 3 s", lambda x: sum(v[3] is not None and v[3] < 1 for v in x["vt"]))
            conta("non partiti a 30 s dal via", lambda x: sum(t is None or t > 30 for t in x["taglio"])); conta("scuffie prima del via", lambda x: x["scPre"]); conta("squalificati", lambda x: x["dsq"]); conta("penalita' scontate coi giri", lambda x: len(x["gd"]))
            for n, m in zip(("gioco", "patch"), L):
                g = [s for k in K for s in m[k]["gd"]]; print(f"  dalla penalita' ai giri finiti, {n}: " + (f"mediana {statistics.median(g):.1f} s ({len(g)})" if g else "nessuno"))
        conta("rivali arrivati", lambda x: x["arr"]); conta("boe dal lato sbagliato", lambda x: x["boeMale"]); conta("secondi in poppa piena", lambda x: x["poppa"]); conta("  di cui col boma sotto 45 gradi", lambda x: x["stretto"])
        for w in sorted({k[1] for k in K}):
            r = [f1 / f0 for k in K if k[1] == w for f0, f1 in zip(L[0][k]["fin"], L[1][k]["fin"]) if f0 and f1]; print(f"  {w} nodi: tempo d'arrivo dei rivali, patch su gioco, mediana {100 * (statistics.median(r) - 1):+.2f}% ({len(r)} rivali); scuffie {sum(L[0][k]['sc'] for k in K if k[1] == w)} / {sum(L[1][k]['sc'] for k in K if k[1] == w)}")
if "--leggi" in sys.argv: leggi(*sys.argv[sys.argv.index("--leggi") + 1:][:2])
else: sys.argv += [x for x in ("--sei", "--senza-rotta") if x not in sys.argv]; asyncio.run(M.corri(*(int(x) for x in M.arg("--semi").split("-"))))
