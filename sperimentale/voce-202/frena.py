# Voce 202: quanto deve frenare la base lasca a barca sbandata (TESA.frena, TESA.da) perche' nessuna base batta l'automatico di oltre il 3%, e quanto rendono i consigli (BASE.sbanda, BASE.dritta). Uso: python frena.py
import asyncio, pathlib, itertools
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parents[2]; src = (R / "tests/collaudo_base_randa.py").read_text(); LIB = src.split('LIB = """')[1].split('"""')[0]
JS = """([fr, da, C]) => { TESA.frena = fr; TESA.da = da; let mx = [-9], pg = [], cel = []; const z = {}, V = [10, 14, 16, 18, 20, 22, 25], T = [45, 60, 70, 90, 120];
 for (const k of V) for (const t of T){ const a = fissa(k, t, null, { T: 45 }).v; let b = -1; for (let i = 0; i <= 8; i++){ const r = fissa(k, t, i / 8, { T: 45 }), v = r.cap ? -1 : r.v; if (v > b) b = v; if (k === 25 && t === 45 && i === 0) z.lasca25 = +(100 * (v / a - 1)).toFixed(1); } const g = 100 * (b / a - 1); if (g > mx[0]) mx = [+g.toFixed(1), k, t]; cel.push([k, t, b]); }
 const O = C.map(([sb, dr]) => { BASE.sbanda = sb; BASE.dritta = dr; let n = 0, w = [0]; for (const [k, t, b] of cel) for (const s of [0, 1]){ const r = fissa(k, t, s, { robot: true, T: 70 }), q = 100 * ((r.cap ? -1 : r.v) / b - 1); if (q < -2) n++; if (q < w[0]) w = [+q.toFixed(1), k, t, s, +r.base.toFixed(2)]; } return [sb, dr, n, w]; });
 return { fr, da, mx, z, O }; }"""
async def main():
    async with async_playwright() as p:
        casi = list(itertools.product((0.15, 0.17), (3,))) ; sem = asyncio.Semaphore(3)
        async def uno(fr, da):
            async with sem:
                w = await p.chromium.launch(); pg = await w.new_page(); pg.set_default_timeout(300000); await pg.goto((R / "index.html").as_uri() + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv"); await pg.evaluate("() => { " + LIB + " }")
                r = await pg.evaluate(JS, [fr, da, [[8, 5], [7, 5], [7, 4.5], [6, 4.5], [8, 4.5]]]); print(r["fr"], r["da"], "vantaggio", r["mx"], "lasca a 25:", r["z"]["lasca25"], "| consigli [sbanda, dritta, fuori dal 2% su 70, peggiore]:", r["O"], flush=True); await w.close()
        await asyncio.gather(*[uno(*c) for c in casi])
asyncio.run(main())
