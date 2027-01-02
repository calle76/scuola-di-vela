# Voce 211: quante volte un rivale tocca una boa che in quel momento conta (boeCheConta, le stesse che danno un giro al giocatore), quante volte ci passa proprio sopra, e quante le gira attorno a vuoto. Il gioco non si tocca.
# tocco: il contorno dello scafo arriva al bordo della boa disegnata (BOA_R); si riarma oltre BOA_LIBERA m, come per il giocatore. sopra: il centro della boa sta dentro lo scafo. La barca del comitato non si conta (e' gia' un ostacolo).
# vuoto: entro 40 m dalla boa che deve girare, senza debito di giri, la prua gira di oltre 450 gradi nello stesso verso da quando e' entrata (un passaggio normale ne fa al piu' circa 200: attese nostre). tanto: oltre 90 s di fila li' dentro.
# Uso (giro «Misura»): conta_211.py --semi A-B [--casi deriva:6:oggi,fiocco:6:oggi,deriva:24:tutte,fiocco:24:tutte] [--vento 6,10,14]      lettore: conta_211.py --leggi file...
import asyncio, collections, json, os, pathlib, statistics as st, sys
QUI = pathlib.Path(__file__).resolve().parent; ARG = sys.argv[1:]; ROOT = pathlib.Path(os.environ.get('RADICE', QUI.parents[1]))
def arg(n, d=None): return ARG[ARG.index(n) + 1] if n in ARG else d
if "--leggi" in ARG:
    X = [json.loads(l) for f in ARG[ARG.index("--leggi") + 1:] for l in open(f, encoding="utf8") if l.startswith("{")]; print(len(X), "regate, errori di pagina", sum(bool(x["errori"]) for x in X))
    for c in sorted({(x["barca"], x["caso"]) for x in X}):
        L = [x for x in X if (x["barca"], x["caso"]) == c]; n = sum(x["n"] for x in L); T = [t for x in L for t in x["tocchi"]]; V = [v for x in L for v in x["vuoto"]]; W = [v for x in L for v in x["tanto"]]
        print(f"\n{c[0]} {c[1]}: {len(L)} regate, {n} rivali. Tocchi {len(T)} ({100 * len(T) / n:.1f} ogni 100 rivali, {len(T) / len(L):.2f} a regata), di cui sopra la boa {sum(t[5] for t in T)}; regate con almeno uno {sum(bool(x['tocchi']) for x in L)}; boe girate dal lato sbagliato {sum(x['boeMale'] for x in L)}")
        print("  per boa", dict(collections.Counter(t[2] for t in T)), "| stava cedendo", sum(t[6] for t in T), "| altra barca entro 8 m", sum(t[7] < 8 for t in T), "| boa appena girata (non la prossima)", sum(t[8] for t in T), "| nodi mediani", st.median(t[4] for t in T) if T else "-")
        for w in sorted({x["tws"] for x in L}): print(f"    {w} nodi: tocchi {sum(len(x['tocchi']) for x in L if x['tws'] == w)}, a vuoto {sum(len(x['vuoto']) for x in L if x['tws'] == w)}, oltre 90 s {sum(len(x['tanto']) for x in L if x['tws'] == w)}")
        print(f"  giri a vuoto {len(V)}; oltre 90 s vicino alla boa {len(W)}; esempi [seme, nodi, secondo, barca, lato] {[(x['seme'], x['tws'], *v) for x in L for v in x['vuoto']][:6]}")
    sys.exit(0)
sys.path.insert(0, str(QUI.parent / "fiocco-f2")); import misura_rivali_fiocco as M
def c(a, b):
    assert M.CORSA.count(a) == 1, (a, M.CORSA.count(a)); M.CORSA = M.CORSA.replace(a, b)
c("allSel.sei = sei;", "allSel.sei = true; allSel.n = String(window.__N); allSel.guida = window.__G;"); c("cd.value = '60'", "cd.value = window.__N > 6 ? '180' : '60'")
c("Object.assign(allen.regate[0], { tri, giri, tws,", "Object.assign(allen.regate[0], { v214: window.__G === 'tutte', tri, giri, tws,")
c("let passi = 0, via = null;", "const TOC = [], VUO = [], TAN = [], FER = [], G = riv.map(() => ({ on: {}, gz: null, f0: null })); let passi = 0, via = null;")
c("riv.forEach((b, i) => { const q = st[i];", """if (R.t >= 0) riv.forEach((b, i) => { const g = G[i], s = b.S; if (b.fin !== null || b.dnf || s.capsized){ g.gz = null; return; }
      const L = boeCheConta(b); for (const [k, m, r] of L){ if (k === 'cb') continue; const D = Math.hypot(s.x - m.x, s.y - m.y); if (D > 9){ delete g.on[k]; continue; } const d = distScafoPunto(s, m.x, m.y), e = g.on[k];
        if (e){ if (d === 0) e[5] = 1; if (d > r + BOA_LIBERA) delete g.on[k]; } else if (d <= r || (b.urtoBoa && b.urtoBoa[k])){ /* con la boa solida (passo B) lo scafo e' gia' stato spinto fuori */ const o = Math.min(...R.boats.filter(x => x !== b && x.fin === null && !x.S.capsized).map(x => Math.hypot(x.S.x - s.x, x.S.y - s.y)), 999), pros = b.leg >= 1 && b.leg <= R.marks.length && (x => x && Math.hypot(x.x - m.x, x.y - m.y) < 1)(mkOf(b)); TOC.push(g.on[k] = [+R.t.toFixed(1), i + 1, k, b.leg, +(s.u * 1.944).toFixed(1), d === 0 ? 1 : 0, b.cedeA ? 1 : 0, Math.round(o), b.leg >= 1 && !pros ? 1 : 0, b.rp || 0, b.diretto ? 1 : 0, Math.round(norm180(sv.windAt(s.x, s.y).twd - s.h)), ...(([x, y], [X, Y]) => [+(x - X).toFixed(1), +(y - Y).toFixed(1)])(toWF(s.x, s.y), toWF(m.x, m.y)), b.st114, b.gDebt || 0]); } }
      { const vic = s.u * 1.944 < 0.5 && L.some(([k, m, r]) => k !== 'cb' && Math.hypot(s.x - m.x, s.y - m.y) < 8 && distScafoPunto(s, m.x, m.y) < r + 1.5); if (!vic) g.f0 = null; else if (g.f0 === null) g.f0 = R.t; else if (g.f0 >= 0 && R.t - g.f0 > 10){ FER.push([+R.t.toFixed(0), i + 1, b.leg]); g.f0 = -1e9; } }
      const m = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null; if (!m || b.gDebt || Math.hypot(s.x - m.x, s.y - m.y) > 40){ g.gz = null; return; }
      if (!g.gz || g.gz.leg !== b.leg) g.gz = { leg: b.leg, t: R.t, h: s.h, a: 0, v: 0, n: 0 }; const z = g.gz; z.a += norm180(s.h - z.h); z.h = s.h; if (Math.abs(z.a) > 450 && !z.v){ z.v = 1; VUO.push([+R.t.toFixed(0), i + 1, b.leg]); } if (R.t - z.t > 90 && !z.n){ z.n = 1; TAN.push([+R.t.toFixed(0), i + 1, b.leg]); } });
    riv.forEach((b, i) => { const q = st[i];""")
c("return { n: riv.length,", "return { fermi: FER, tocchi: TOC, vuoto: VUO, tanto: TAN, v214: !!R.v214, n: riv.length,")
TIENI = ("n", "arr", "tocchi", "vuoto", "tanto", "boeMale", "cont", "contRiv", "fin", "taglio", "sc", "fermi", "msPasso")
async def main():
    from playwright.async_api import async_playwright
    a, z = map(int, arg("--semi").split("-"))
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in map(int, arg("--vento", "6,10,14").split(",")):
                for k in arg("--casi", "deriva:6:oggi,fiocco:6:oggi,deriva:24:tutte,fiocco:24:tutte").split(","):
                    barca, n, guida = k.split(":"); errs = []; q = await br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e))); await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
                    await q.evaluate(f"() => {{ window.__N = {int(n)}; window.__G = '{guida}'; }}"); r = await q.evaluate(M.CORSA, [s, w, barca == "fiocco", False, False, True, False]); await q.close()
                    assert r["n"] == int(n) - 1 and r["v214"] == (guida == "tutte"), (k, r["n"], r["v214"]); print(json.dumps({"seme": s, "tws": w, "barca": barca, "caso": f"{n}:{guida}", **{x: r[x] for x in TIENI}, "errori": errs[:2]}), flush=True)
        await br.close()
asyncio.run(main())
