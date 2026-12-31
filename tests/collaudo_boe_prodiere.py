# Il timoniere del prodiere gira davvero le boe? (1.5.11; Ale, 31 dic: «non le gira ma ci passa sotto»; nella 1.5.10: 0 su 150). Per ogni boa data per girata: la barca ha attraversato la linea che va dalla boa verso l'esterno del giro (entro 40 m), lasciandola a sinistra?
# Uso: python tests/collaudo_boe_prodiere.py [cartella del gioco] [semi=1-3] [-v]   (BROWSER=firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
AR = [x for x in sys.argv[1:] if x != "-v"]; V = pathlib.Path(next((x for x in AR if not x.startswith("semi=")), pathlib.Path(__file__).resolve().parents[1])).resolve(); SE = next((x[5:] for x in AR if x.startswith("semi=")), "1-3").split("-"); SEMI = range(int(SE[0]), int(SE[-1]) + 1); N = len(SEMI)
JS = """([seme, kn, dir]) => { let s = seme * 7919 + 13; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; window.requestAnimationFrame = () => 0;
 freeEnv.tws = kn; freeEnv.twd = dir; freeEnv.gusts = 1; prodAiuto = true; startFree(true, true); opt.autoSheet = false; const o = { giuste: 0, tot: 0, min: [], male: [], chi: [], tr: [], cap: 0, t: 0, giri: 0 }, dt = 1 / 30, n = curMarks.length; let ok = [false, false, false], dm = 1e9, b = S.prod.boa, attesa = [];
 const est = i => { const m = curMarks[i], v = curMarks[(i + 1) % n], q = curMarks[(i + n - 1) % n], x = m.x - (v.x + q.x) / 2, y = m.y - (v.y + q.y) / 2, l = Math.hypot(x, y); return [m, x / l, y / l]; };
 while (o.t < 900 && !(S.prod.giri >= 2)){ const P = S.prod, m = P.man; keys.clear(); if (S.capsized){ if (!S.righting){ o.cap++; rightBoat(); } } else { if (m && !m.pronto && !m.via) prodE(); if (S.fiLato && !(m && m.via && Math.abs(norm180(local.twd - S.h)) < 8)) prodE(); ctl.jib = fioccoAuto(Math.abs(info.awa), S); }
  const x0 = S.x, y0 = S.y; simulate(dt, null); simTime += dt; o.t += dt;
  for (let i = 0; i < n; i++){ const [k, ex, ey] = est(i), a0 = (x0 - k.x) * ex + (y0 - k.y) * ey, a = (S.x - k.x) * ex + (S.y - k.y) * ey, c0 = (x0 - k.x) * -ey + (y0 - k.y) * ex, c = (S.x - k.x) * -ey + (S.y - k.y) * ex; if (a > 0 && a < 40 && c0 > 0 !== c > 0) ok[i] = c < c0 ? 1 : -1; }
  { const c = Math.cos(freeEnv.twd * D2R), z = Math.sin(freeEnv.twd * D2R); if (Math.round(o.t * 30) % 30 === 0) o.tr.push([o.t, S.x * c + S.y * z, -S.x * z + S.y * c, P.boa, P.fase || 0, P.man ? P.man.tipo[0] + (P.man.via ? 1 : 0) : '-', norm180(S.h - freeEnv.twd), P.lato].map(q => typeof q === 'number' ? Math.round(q) : q)); }
  curMarks.forEach((k, i) => { const d = Math.hypot(S.x - k.x, S.y - k.y); if (d < 1.5 && !(o.t - (o.ch || -99) < 10)){ o.ch = o.t; o.chi.push([i, Math.round(o.t), +d.toFixed(1), P.fase]); } });
  dm = Math.min(dm, Math.hypot(S.x - curMarks[b].x, S.y - curMarks[b].y));
  if (P.boa !== b){ attesa.push({ i: b, t: o.t }); o.min.push(+dm.toFixed(1)); dm = 1e9; b = P.boa; }
  attesa = attesa.filter(q => { if (o.t - q.t < 25) return true; o.tot++; if (ok[q.i] === 1) o.giuste++; else o.male.push([q.i, Math.round(q.t), ok[q.i]]); ok[q.i] = false; return false; }); }
 o.giri = S.prod.giri || 0; return o; }"""
async def main():
    async with async_playwright() as p:
        P = asyncio.Queue(); W = [await getattr(p, os.environ.get('BROWSER', 'chromium')).launch() for _ in range(1)]; [P.put_nowait(w) for w in W]; R = {}
        async def uno(s, k, d):
            w = await P.get(); pg = await w.new_page(); pg.set_default_timeout(200000); await pg.goto((V / "index.html").as_uri() + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv"); R[s, k, d] = await pg.evaluate(JS, [s, k, d]); await pg.close(); P.put_nowait(w)
        await asyncio.gather(*[uno(s, k, d) for k in (6, 10, 14) for s in SEMI for d in ((0, 135) if s % 2 else (225, 90))])
        if '-v' in sys.argv:
            for q, r in R.items():
                if r['male'] or r['chi']: print(q, 'mancate', r['male'], 'vicine', r['chi']); [print('    boa', i, [x for x in r['tr'] if tt - 34 < x[0] < tt + 25 and x[0] % 2 == 0]) for i, tt, *_ in (r['male'] + r['chi'])[:2]]
        for k in (6, 10, 14): L = [r for q, r in R.items() if q[1] == k]; m = sorted(x for r in L for x in r["min"]); print(f"{k} nodi: boe girate davvero {sum(r['giuste'] for r in L)} su {sum(r['tot'] for r in L)}; distanza minima da una boa: da {m[0]} a {m[-1]} m; giri finiti {sum(r['giri'] >= 2 for r in L)}/{len(L)}, tempo medio {sum(r['t'] for r in L) / len(L):.0f} s, scuffie {sum(r['cap'] for r in L)}")
        G, T, F = (sum(f(r) for r in R.values()) for f in (lambda r: r["giuste"], lambda r: r["tot"], lambda r: r["giri"] >= 2)); vic = sum(len(r["chi"]) for r in R.values()); ok = T >= 25 * N and G >= 0.95 * T and F == len(R) and vic <= 0.02 * T
        print(("OK   " if ok else "NO   ") + f"boe girate lasciandole a sinistra {G} su {T} (soglia 95%), giri finiti {F} su {len(R)}; passaggi a meno di 1,5 m: {vic} (al piu' 2%)"); print("ESITO: " + ("OK" if ok else "FALLITO")); sys.exit(0 if ok else 1)
asyncio.run(main())
