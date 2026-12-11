# Voce 175: schermata della barca in poppa appena entrata in una raffica (spinta alta), per vedere la schiuma. Uso: python foto.py uscita.png [seme]
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parents[2])
async def main():
    seme = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={"width": 1360, "height": 650})
        await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
        r = await pg.evaluate("""async (seme) => { const sv = __sv; let s = seme; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
          sv.fast(0); window.confirm = () => true; sv.lungo = true; sv.opt.coachReg = false; sv.torApri(); document.getElementById('torGo').click();
          const R = sv.R, me = R.boats[0], dt = 1 / 60; let best = 0;
          while (R.t < 1500 && me.fin === null){ sv.pilota(dt); sv.run(dt, 1);
            const w = sv.windAt(sv.S.x, sv.S.y), twa = Math.abs(sv.norm180(w.twd - sv.S.h));
            if (twa > 140 && sv.spinta > 0.8 && R.t > 60){ for (let k = 0; k < 90; k++){ sv.pilota(dt); sv.run(dt, 1); } sv.draw(0.016); return { t: R.t, spinta: sv.spinta, u: sv.S.u * 1.943844 }; } }
          return null; }""", seme)
        print(r); await pg.screenshot(path=sys.argv[1]); await br.close()
asyncio.run(main())
