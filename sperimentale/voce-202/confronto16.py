# Voce 202, D8 (voce 202 §12-13, 1.5.16): la 1.5.15 e questa copia, 3 regate intere di Fiocco e 3 di Deriva col pilota, piu' la Deriva e il Fiocco da timoniere in navigazione libera: identiche al bit? Uso: python confronto16.py CARTELLA_1.5.15 [Fiocco|Deriva|libera|timoniere|prodiere]
import asyncio, importlib.util, pathlib, re, sys
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parents[2]; V = pathlib.Path(sys.argv[1]).resolve()
sp = importlib.util.spec_from_file_location("ce", R / "tests/collaudo_equipaggio_fiocco.py"); src = (R / "tests/collaudo_equipaggio_fiocco.py").read_text().rsplit("asyncio.run", 1)[0]; ce = {"__file__": str(R / "tests/collaudo_equipaggio_fiocco.py")}; exec(src, ce); ce["REGATA"] = ce["REGATA"].replace("if (n % 12 === 0) draw(1 / 60); ", "") # il disegno non entra nella fisica e rallenta molto
LIB = "([seme]) => { let s = seme * 7919; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; freeEnv.tws = [8, 11, 14][seme % 3]; startFree(true); opt.autoSheet = false; let h = 0, n = 0; for (let t = 0; t < 400; t += 1/30){ keys.clear(); const r = Math.random(); if (Math.floor(t) % 7 < 2) keys.add(Math.floor(t / 7) % 2 ? 'ArrowLeft' : 'ArrowRight'); if (Math.floor(t) % 5 === 1) keys.add(Math.floor(t / 5) % 2 ? 'ArrowUp' : 'ArrowDown'); if (n % 700 === 9) chiamaStrambata(); if (S.capsized) rightBoat(); simulate(1/30, null); simTime += 1/30; for (const v of [S.x, S.y, S.h, S.heel, S.u, ctl.jib]) h = (Math.imul(h, 31) + (new Int32Array(new Float64Array([v]).buffer)).reduce((a, b) => Math.imul(a, 17) + b | 0, 7)) | 0; n++; } keys.clear(); return { h, n, x: S.x, cap: S.capsizes }; }"
async def main():
    async with async_playwright() as p:
        async def uno(rad, js, arg):
            b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.set_default_timeout(400000)
            await pg.goto((rad / "index.html").as_uri() + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv"); r = await pg.evaluate(js, arg); await b.close(); return r
        ok = 0; casi = [("Fiocco" if f else "Deriva", ce["REGATA"], [f, s, True]) for f in (True, False) for s in (1, 2, 3)] + [("libera", LIB.replace("startFree(true)", "startFree(false)").replace("if (n % 700 === 9) chiamaStrambata();", ""), [s]) for s in (1, 2, 3)] + [("timoniere", LIB.replace("if (n % 700 === 9) chiamaStrambata();", "if (n % 700 === 9) compChiama();"), [s]) for s in (1, 2)] + [("prodiere", LIB.replace("startFree(true)", "startFree(true, true)").replace("if (n % 700 === 9) chiamaStrambata();", ""), [s]) for s in (1, 2)]
        casi = [c for c in casi if len(sys.argv) < 3 or c[0] in sys.argv[2:]]; sem = asyncio.Semaphore(1)
        async def caso(n, js, arg):
            async with sem: x, y = await asyncio.gather(uno(V, js, arg), uno(R, js, arg))
            u = x == y; print("OK  " if u else "NO  ", n, arg, {k: v for k, v in y.items() if k in ("t", "h", "n", "cap")} , flush=True); return u
        r = await asyncio.gather(*[caso(*c) for c in casi]); print(f"identiche {sum(r)} su {len(r)}"); sys.exit(0 if all(r) else 1)
asyncio.run(main())
