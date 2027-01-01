# La base della randa sul Fiocco (voce 202, 1.5.11, docs/PROPOSTA-VOCE-202.md §7): js/tesabase.js, navigazione libera, solo ?prova. B1 (identico al bit) e' in sperimentale/voce-202/confronto.py.
#   Dalla 1.5.16 (§12-13): B2 di bolina tesa e con poco vento lasca, B11 in poppa lasca, B3 sbagliare si paga, B4 dimenticarla tesa si paga, B5 vantaggio sull'automatico, B6 raffiche, B7 virate e strambate, B8 robot che legge solo i consigli, B9 pagina vera coi tasti veri.
#   B2-B6 e B8: rotta tenuta fissa, scotta, fiocco e peso automatici.
# Uso: python tests/collaudo_base_randa.py [semi=1-20] [B2 B5 ...]   (BROWSER=firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
URL = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri(); BR = os.environ.get("BROWSER", "chromium")
a, b_ = next(([int(x) for x in v[5:].split("-")] for v in sys.argv[1:] if v.startswith("semi=")), (1, 20)); SEMI = list(range(a, b_ + 1))
SOLO = [v for v in sys.argv[1:] if v[0] == "B"] or ["B2", "B3", "B11", "B4", "B5", "B6", "B7", "B8", "B10", "B9"]
LIB = """window.requestAnimationFrame = () => 0; window.seme = n => { let s = n * 7919 + 13; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; };
window.apriB = (kn, base) => { keys.clear(); freeEnv.tws = kn; freeEnv.twd = 0; freeEnv.gusts = 0; baseAuto = base === null; startFree(true); opt.autoSheet = false; if (base !== null) S.base = base; };
/* rotta fissa: o.raff = raffiche del 40% a caso; o.robot = segue i consigli */
window.fissa = (kn, twa, base, o = {}) => { if (o.seme) seme(o.seme); apriB(kn, base); const w = { twd: 0, tws: kn / KN }, dt = 1 / 60, R = { v: 0, n: 0, cap: false, max: 0, detti: 0 }, T = o.T || 60; let g = 0, fino = 0, su = false, dec = 0, letto = null, coda = [];
  S.u = 2; info = { awa: twa };
  for (let t = 0; t < T; t += dt){ S.h = -twa; S.r = 0;
    if (o.raff){ if (t > fino){ su = !su; fino = t + (su ? 6 : 5) + Math.random() * 6; } g += clamp((su ? 1 : 0) - g, -dt, dt); w.tws = kn * (1 + 0.4 * g) / KN; }
    local.twd = 0; local.tws = w.tws; if (t > 0) ctl.sheet = autoSheet(true); ctl.jib = fioccoAuto(Math.abs(info.awa), S);
    if (o.robot){ if (t >= dec){ dec = t + 0.7; const c = baseConsiglio(); coda.push(c ? c[1] : ""); letto = coda.length > 1 ? coda.shift() : ""; if (letto) R.detti++; const vs = /tendi/.test(letto) ? 1 : /lasca/.test(letto) ? -1 : 0; if (vs && t > 5){ if (R.vs && vs !== R.vs) R.inv = (R.inv || 0) + 1; R.vs = vs; } } keys.clear(); if (t < dec - 0.4){ if (/tendi/.test(letto)) keys.add("b"); if (/lasca/.test(letto)) keys.add("n"); } basePasso(dt); }
    info = passoBarca(S, ctl, w, dt); if (scuffiaOra(S)){ R.cap = true; break; }
    if (t > T - 20){ R.v += S.u; R.n++; } if (t > 15 && base !== null && !o.robot){ basePasso(dt); R.nc = (R.nc || 0) + 1; if (baseConsiglio()) R.cons = (R.cons || 0) + 1; } if (t > 10) R.max = Math.max(R.max, Math.abs(S.heel)); }
  R.v = R.v / Math.max(1, R.n) * KN; R.base = S.base; R.heel = Math.abs(S.heel); return R; };
/* una virata o una strambata vera, col timone, nel simulatore del gioco con le raffiche della navigazione libera */
window.manovra = (kn, n, base, tipo) => { seme(n); apriB(kn, base); setGusts(1); const dt = 1 / 30, vir = tipo === "virata"; let lato = 1, t = 0, via = false, ok = false, h0 = S.y; S.h = norm360(-(vir ? 46 : 155)); S.u = 2.5;
  const parte = 15 + (n % 7);
  while (t < parte + 25){ const twa = norm180(local.twd - S.h), A = Math.abs(twa); if (S.capsized) return { cap: true, ok: false };
    if (!vir && t > parte - 3 && !via && !S.chiama && t < parte - 3 + dt) chiamaStrambata(); if (t > parte && !via){ via = true; lato = -1; }
    let d = twa - lato * (vir ? 48 : 155); if (!vir && via && Math.sign(twa) !== lato) d += twa > 0 ? -360 : 360;
    const v = clamp(-d / 22 + S.r * 0.035, -0.72, 0.72) * (S.u < -0.1 ? -1 : 1); ctl.tiller = clamp(ctl.tiller + clamp(v - ctl.tiller, -1.6 * dt, 1.6 * dt), -1, 1);
    let sc = autoSheet(true); if (!vir && t > parte - 5 && !(via && Math.sign(twa) === lato && S.boomSide === -lato)) sc = Math.min(sc, (36 - BOAT.minBoom) / (BOAT.maxBoom - BOAT.minBoom)); ctl.sheet += clamp(sc - ctl.sheet, -0.5 * dt, 0.5 * dt);
    const til = ctl.tiller, sh = ctl.sheet; tillerAim = null; simulate(dt, null); simTime += dt; if (!opt[centerKey()]) ctl.tiller = ctl.tiller; else ctl.tiller = til; ctl.sheet = sh; t += dt;
    if (via && Math.sign(norm180(local.twd - S.h)) === lato && Math.abs(Math.abs(norm180(local.twd - S.h)) - (vir ? 48 : 155)) < 12 && S.boomSide === -lato && t < parte + 20) ok = true; }
  return { cap: false, ok }; };"""
ko = []
def chk(ok, t): print(("OK   " if ok else "NO   ") + t, flush=True); ok or ko.append(t)
PASSI = [i / 8 for i in range(9)]; VENTI = [10, 12, 14, 16, 18, 20, 22, 25]; ROTTE = [45, 60, 70, 90, 120, 150]
async def main():
    errs = []
    async with async_playwright() as p:
        P = asyncio.Queue(); BB = [await getattr(p, BR).launch() for _ in range(int(os.environ.get("PAGINE", "3")))]
        for w in BB:
            pg = await w.new_page(viewport={"width": 1360, "height": 650}); pg.set_default_timeout(180000); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(URL + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv"); await pg.evaluate("() => { " + LIB + " }"); P.put_nowait(pg)
        async def ev(js, arg):
            pg = await P.get()
            try: return await pg.evaluate(js, arg)
            finally: P.put_nowait(pg)
        F = {}
        async def tab(kn, twa):
            r = await ev("([kn, twa, B]) => [fissa(kn, twa, null), ...B.map(b => fissa(kn, twa, b))]", [kn, twa, PASSI]); F[kn, twa] = r
        await asyncio.gather(*[tab(k, t) for k in VENTI for t in ROTTE])
        val = lambda x: -1 if x["cap"] else x["v"]; alto = {k: max(val(x) for x in r[1:]) for k, r in F.items()}; best = {k: next(i for i in range(9) if val(r[1 + i]) >= 0.999 * alto[k]) for k, r in F.items()}; sc = lambda k, i: 100 * (val(F[k][1 + i]) / F[k][0]["v"] - 1)
        for k in sorted(F, key=lambda k: (k[1], k[0])): print(f"     {k[1]:3d} gradi {k[0]:2d} nodi: auto {F[k][0]['v']:5.2f} nodi, base migliore {PASSI[best[k]]:.2f} |" + "".join(f"{sc(k, i):7.1f}/{F[k][1 + i]['heel']:.0f}" for i in range(9)))
        g = {kn: PASSI[best[kn, 45]] for kn in VENTI}
        if "B2" in SOLO: # 1.5.16 (§12 D1, D2): di bolina tesa, con poco vento lasca. Fino alla 1.5.15 chiedeva il contrario a 10 nodi: era sbagliato
            P2 = {k: await ev("([kn, B]) => B.map(b => fissa(kn, 45, b).v)", [kn, [0, 0.25, 0.5, 0.75, 1]]) for k in (4, 6) for kn in [k]}; gp = {k: [0, 0.25, 0.5, 0.75, 1][v.index(max(v))] for k, v in P2.items()}; chk(all(v >= 0.75 for v in g.values()) and all(v <= 0.25 for v in gp.values()), f"B2 base migliore a 45 gradi: {gp | g}")
        if "B3" in SOLO: L = {k: round(sc((k, 45), 0) - sc((k, 45), best[k, 45]), 1) for k in (10, 12, 14, 25)}; chk(all(v <= -1.5 for v in L.values()), f"B3 (D3) lasca di bolina rispetto alla migliore: {L}")
        if "B11" in SOLO: # 1.5.16 (§13 D4, D10): in poppa la base tesa si paga, lasca va come l'automatica
            T11 = {(k, t): await ev("([kn, t]) => [null, 0, 1].map(b => fissa(kn, t, b).v)", [k, t]) for k in (8, 10, 12, 14) for t in (120, 150, 165)}; d = {k: round(100 * (v[1] / v[2] - 1), 1) for k, v in T11.items() if k[1] >= 150}; u = max(abs(v[1] / v[0] - 1) for v in T11.values())
            chk(all(4 <= v <= 6 for v in d.values()) and u <= 0.001, f"B11 lasca contro tesa in poppa (nodi, gradi: %): {d}; lasca contro automatica al piu' {100 * u:.2f}%")
        if "B4" in SOLO: L = {k: round(sc((k, 120), 8), 1) for k in (10, 12, 14, 16, 18)}; chk(all(v <= -5 for v in L.values()), f"B4 tesa a 120 gradi: {L}")
        if "B5" in SOLO: m = max(((100 * (alto[k] / F[k][0]['v'] - 1), k, PASSI[best[k]]) for k in F)); chk(m[0] <= 3, f"B5 vantaggio massimo sull'automatico {m[0]:.1f}% (nodi, gradi {m[1]}, base {m[2]}), {len(F) * 9} prove")
        if "B6" in SOLO:
            R = {}
            async def raf(kn, twa, nome, base): R[kn, twa, nome] = await ev("([kn, twa, b, N]) => N.map(n => fissa(kn, twa, b, { seme: n, raff: true, T: 90 }))", [kn, twa, base, SEMI])
            await asyncio.gather(*[raf(k, t, n, v) for k in (14, 18, 22) for t in (45, 90) for n, v in (("auto", None), ("giusta", PASSI[best[k, t]]), ("lasca", 0))])
            for k in (14, 18, 22):
                for t in (45, 90): print(f"     raffiche {k} nodi {t} gradi: " + "; ".join(f"{n}: scuffie {sum(x['cap'] for x in R[k, t, n])}/{len(SEMI)}, sbandamento massimo {max(x['max'] for x in R[k, t, n]):.0f}" for n in ("auto", "giusta", "lasca")) + f" (giusta = {PASSI[best[k, t]]})")
            c = {n: sum(x["cap"] for (k, t, m), L in R.items() if m == n for x in L) for n in ("auto", "giusta", "lasca")}; chk(c["giusta"] <= c["auto"], f"B6 scuffie in raffica su {6 * len(SEMI)}: {c}")
        if "B7" in SOLO:
            M = {}
            async def man(kn, tipo, nome, base): M[kn, tipo, nome] = await ev("([kn, N, b, t]) => N.map(n => manovra(kn, n, b, t))", [kn, SEMI, base, tipo])
            await asyncio.gather(*[man(k, t, n, v) for k in (10, 14, 18) for t in ("virata", "strambata") for n, v in (("auto", None), ("giusta", PASSI[best[k, 45 if t == "virata" else 150]]))])
            q = {(t, n): (sum(x["ok"] for k in (10, 14, 18) for x in M[k, t, n]), sum(x["cap"] for k in (10, 14, 18) for x in M[k, t, n])) for t in ("virata", "strambata") for n in ("auto", "giusta")}
            chk(all(q[t, "giusta"][0] >= q[t, "auto"][0] and q[t, "giusta"][1] <= q[t, "auto"][1] and q[t, "auto"][0] >= 2 * len(SEMI) for t in ("virata", "strambata")), f"B7 (riuscite, scuffie) su {3 * len(SEMI)}: {q}")
        if "B8" in SOLO:
            K = [(k, t, z) for k in VENTI for t in (45, 70, 90, 120, 150) for z in (0, 0.5, 1)]; O = await asyncio.gather(*[ev("([k, t, z]) => fissa(k, t, z, { robot: true, T: 90 })", list(c)) for c in K])
            D = [(100 * (val(o) / max(val(x) for x in F[c[0], c[1]][1:]) - 1), c, round(o["base"], 2), round(o["heel"])) for c, o in zip(K, O)]; D.sort(); chk(D[0][0] >= -3 and sum(o["detti"] > 0 for o in O) > 20, f"B8 robot coi soli consigli (D6: entro il 3%), {len(D)} prove: peggiori {[(round(d[0], 1),) + d[1:] for d in D[:6]]}; fuori dal 2%: {sum(d[0] < -2 for d in D)}")
        if "B10" in SOLO: # aggiunto dopo la revisione: il consiglio sta zitto con la base migliore e non cambia idea di continuo
            Z = {k: F[k][1 + best[k]].get("cons", 0) / F[k][1 + best[k]]["nc"] for k in F}; zitti = sum(v < 0.05 for v in Z.values())
            I = {(k, t, z): (await ev("([k, t, z]) => fissa(k, t, z, { robot: true, T: 150 })", [k, t, z])).get("inv", 0) for k in (14, 16, 18, 22) for t in (45, 70, 90) for z in (0, 1)}
            J = {(k, t): (await ev("([k, t]) => fissa(k, t, 0.5, { robot: true, T: 150, raff: true, seme: 5 })", [k, t])).get("inv", 0) for k in (14, 18, 22) for t in (45, 90)}
            chk(zitti >= 0.9 * len(F) and max(I.values()) <= 2, f"B10 consiglio muto con la base migliore in {zitti} casi su {len(F)} (parlano: {[k for k, v in Z.items() if v >= 0.05]}); cambi d'idea in 150 s al piu' {max(I.values())} su {len(I)} prove; con le raffiche {J}")
        for w in BB: await w.close()
        if "B9" in SOLO:
            w = await getattr(p, BR).launch()
            for h in ("", "#collaudo"):
                pg = await w.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(URL + "?prova" + h); await pg.wait_for_function("typeof startFree === 'function'"); await pg.wait_for_timeout(400); await pg.click('#livSel button[data-v="fiocco"]'); await pg.click("#goFreeF"); await pg.wait_for_timeout(300)
                LEGGI = "() => { const p = document.querySelector('.panel'), v = i => !!document.getElementById(i).offsetParent; return { ecc: p.scrollHeight - p.clientHeight, pag: document.documentElement.scrollHeight - innerHeight, base: S.base, barra: v('ctlBase'), scelta: v('freeBase'), txt: document.getElementById('vBase').textContent, scritti: v('baseTxt') ? [...document.querySelectorAll('#baseTxt kbd')].map(e => e.innerText).join('') : '' }; }"
                await pg.keyboard.down("b"); await pg.wait_for_timeout(400); await pg.keyboard.up("b"); x = await pg.evaluate(LEGGI)
                chk(x["base"] is None and not x["barra"] and x["scelta"] and x["ecc"] <= 0 and x["pag"] <= 0, f"B9 {h or 'senza #collaudo'}: automatica, B non fa niente {x}")
                await pg.click("#baseAuto"); await pg.wait_for_timeout(150); await pg.keyboard.down("b"); await pg.wait_for_timeout(1200); await pg.keyboard.up("b"); await pg.wait_for_timeout(120); y = await pg.evaluate(LEGGI)
                chk(0.2 < y["base"] < 0.7 and y["barra"] and y["txt"].endswith("%") and y["ecc"] <= 0 and y["pag"] <= 0, f"B9 a mano, B tende {y}"); chk(y["scritti"] == "BN" and x["scritti"] == "", f"B9 i due tasti sono scritti nel pannello quando la base e' a mano, e solo allora: {y['scritti']!r}, {x['scritti']!r}")   # 1.5.13: Ale non li trovava; il collaudo li premeva e non guardava se erano scritti
                await pg.keyboard.down("n"); await pg.wait_for_timeout(2600); await pg.keyboard.up("n"); await pg.wait_for_timeout(120); z = await pg.evaluate(LEGGI); chk(z["base"] == 0 and z["txt"] == "lasca", f"B9 N lasca {z}")
                q = await pg.evaluate("() => { const o = [], p = document.querySelector('.panel'), msg = ['La barca sbanda: tendi la base della randa (B).', 'Sbandi troppo e la vela è già tutta lasca: prova a orzare un poco.', 'Raffica in arrivo: sfruttala per accelerare. Se sbandi troppo, lasca o orza un poco.']; for (const m of msg){ document.getElementById('hint').textContent = m; o.push(p.scrollHeight - p.clientHeight); } return o; }"); chk(max(q) <= 0, f"B9 pannello coi testi lunghi, pixel in piu' {q}")
                r = await pg.evaluate("() => { const v = i => !document.getElementById(i).hidden, o = []; startFree(); panel(); o.push([S.base === undefined, v('ctlBase'), v('freeBase')]); startFree(true, true); panel(); o.push([S.base === undefined, v('ctlBase'), v('freeBase')]); startRace(0, 0); panel(); o.push([S.base === undefined, v('ctlBase'), v('freeBase')]); return o; }")
                chk(r == [[True, False, False]] * 3, f"B9 Deriva, prodiere e regata: base automatica e niente barra {r}")
                if h == "": await pg.evaluate("() => { startFree(true); S.base = 0; }"); await pg.wait_for_timeout(500); await pg.screenshot(path=str(pathlib.Path(__file__).resolve().parent / "output" / f"base_randa_{BR}.png"))
                await pg.close()
            await w.close()
        chk(not errs, f"errori di pagina {errs[:3]}")
    print("ESITO: " + (f"FALLITO ({len(ko)})" if ko else "OK")); sys.exit(1 if ko else 0)
asyncio.run(main())
