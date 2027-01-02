# Voce 214/216: chi parte oltre 60 s dal via e chi non arriva, uno per uno, con la guida della 1.5.18. Il gioco non si tocca: si registra lo stato di ogni rivale ogni 2 s (partenza) e ogni 20 s (regata intera).
# Uso (giro «Misura»): partenze_tardi.py --semi A-B [--casi deriva:6,fiocco:6,deriva:24,fiocco:24] [--vento 6,10,14] [--via 200: si ferma a 200 s dal via]      lettore: partenze_tardi.py --leggi file...
# Riga per barca in ritardo: [barca, taglio, scuffie, passi]; passo = [t, x, y (y > 0 dietro la linea), nodi, angolo al vento, stato, lato, ocs, cede a, giri da scontare, rotta voluta rispetto al vento]
import asyncio, collections, json, os, pathlib, sys
QUI = pathlib.Path(__file__).resolve().parent; ARG = sys.argv[1:]; ROOT = pathlib.Path(os.environ.get("RADICE", QUI.parents[1]))
def arg(n, d=None): return ARG[ARG.index(n) + 1] if n in ARG else d
def perche(b):
    """quota dei passi dal via al taglio per motivo, in ordine di precedenza"""
    c = collections.Counter(); P = [p for p in b["passi"] if 0 <= p[0] and (b["taglio"] is None or p[0] < b["taglio"])]
    for t, x, y, kn, twa, st, lato, ocs, ced, giri, *_ in P:
        c["scuffiata" if st == "scuffiata" else "giri di penalita'" if giri else ("oltre la linea, cede" if ced is not None else "oltre la linea") if ocs else ("dietro, cede" if ced is not None else "dietro, ferma" if kn < 1 else "dietro, naviga")] += 1
    return c, max(1, len(P))
if "--leggi" in ARG:
    X = [json.loads(l) for f in ARG[ARG.index("--leggi") + 1:] for l in open(f, encoding="utf8") if l.startswith("{")]; print(len(X), "regate, errori di pagina", sum(bool(x["errori"]) for x in X))
    for c in sorted({(x["barca"], x["n"]) for x in X}):
        L = [x for x in X if (x["barca"], x["n"]) == c]; T = [(x, b) for x in L for b in x["tardi"]]; tot = collections.Counter(); primo = collections.Counter()
        print(f"\n{c[0]}, {c[1] + 1} barche: {len(L)} regate, {c[1] * len(L)} rivali, in ritardo {len(T)}, anticipi {sum(x['fuori'] for x in L)}, non arrivati {sum(len(x['persi']) for x in L)}")
        for x, b in T:
            q, n = perche(b); m = q.most_common(1)[0] if q else ("-", 0); primo[m[0]] += 1; tot.update(q)
            print(f"   seme {x['seme']} {x['tws']} nodi, barca {b['i']}: taglia a {b['taglio']}, " + ", ".join(f"{k} {100 * v / n:.0f}%" for k, v in q.most_common(3)))
        s = sum(tot.values()) or 1; print("  motivo piu' lungo, barche:", dict(primo.most_common())); print("  tempo di tutte insieme:", {k: f"{100 * v / s:.0f}%" for k, v in tot.most_common()})
        for x in L:
            for b in x["persi"]: print(f"   NON ARRIVATA seme {x['seme']} {x['tws']} nodi, barca {b['i']}: ultimi passi {[(p[0], p[11], p[1], p[2], p[3], p[5]) for p in b['passi'][-6:]]}")
    sys.exit(0)
sys.path.insert(0, str(QUI.parent / "fiocco-f2")); import misura_rivali_fiocco as M
def c(a, b):
    assert M.CORSA.count(a) == 1, (a, M.CORSA.count(a)); M.CORSA = M.CORSA.replace(a, b)
VIA = arg("--via")
c("allSel.sei = sei;", "allSel.sei = true; allSel.n = String(window.__N);"); c("cd.value = '60'", "cd.value = window.__N > 6 ? '180' : '60'")
if VIA: assert M.CORSA.count("2400") == 1; M.CORSA = M.CORSA.replace("2400", VIA)
c("let passi = 0, via = null;", """const A1 = riv.map(() => []), A2 = riv.map(() => []); let u1 = -1e9, u2 = -1e9; const foto = b => { const s = b.S, [x, y] = toWF(s.x, s.y), w = sv.windAt(s.x, s.y); return [Math.round(R.t), +x.toFixed(1), +y.toFixed(1), +(s.u * 1.944).toFixed(1), Math.round(norm180(w.twd - s.h)), b.st114, b.side, b.ocs ? 1 : 0, b.cedeA ? R.boats.indexOf(b.cedeA) : null, b.gDebt || 0, b.nd214 == null ? null : Math.round(norm180(w.twd - b.nd214)), b.leg]; };
  let passi = 0, via = null;""")
c("riv.forEach((b, i) => { const q = st[i];", """if (R.t > -30 && R.t - u1 >= 2){ u1 = R.t; riv.forEach((b, i) => { if (b.leg === 0) A1[i].push(foto(b)); }); } if (R.t >= 0 && R.t - u2 >= 20){ u2 = R.t; riv.forEach((b, i) => { if (b.fin === null) A2[i].push(foto(b)); }); }
    riv.forEach((b, i) => { const q = st[i];""")
c("return { n: riv.length,", """const TARDI = riv.map((b, i) => ({ i: i + 1, taglio: b.tLinea === undefined ? null : +b.tLinea.toFixed(1), sc: st[i].sc, char: b.char, passi: A1[i] })).filter(b => b.taglio === null || b.taglio > 60), PERSI = INTERA ? riv.map((b, i) => ({ i: i + 1, dsq: !!b.dsq, passi: A2[i] })).filter((b, i) => riv[i].fin === null) : [];
  return { tardi: TARDI, persi: PERSI, v214: !!R.v214, n: riv.length,""".replace("INTERA", "false" if VIA else "true"))
async def main():
    from playwright.async_api import async_playwright
    a, z = map(int, arg("--semi").split("-"))
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in map(int, arg("--vento", "6,10,14").split(",")):
                for k in arg("--casi", "deriva:6,fiocco:6,deriva:24,fiocco:24").split(","):
                    barca, n = k.split(":"); errs = []; q = await br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e))); await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
                    await q.evaluate(f"() => {{ window.__N = {int(n)}; }}"); r = await q.evaluate(M.CORSA, [s, w, barca == "fiocco", False, False, True, False]); await q.close()
                    assert r["n"] == int(n) - 1 and r["v214"], (k, r["n"], r["v214"]); print(json.dumps({"seme": s, "tws": w, "barca": barca, **{x: r[x] for x in ("n", "tardi", "persi", "fuori", "taglio", "contRiv", "contRivPre")}, "errori": errs[:2]}), flush=True)
        await br.close()
asyncio.run(main())
