# Foto dell'equipaggio del Fiocco, prima e dopo la voce 203. Uso: python foto.py uscita.png
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).resolve().parents[2]
JS = """([kn, dal, on]) => { __sv.fast(0); __sv.v203(on); document.getElementById("menu").hidden = true; document.getElementById("game").hidden = false; resize(); freeEnv.tws = kn; freeEnv.gusts = 0; freeEnv.twd = 0; opt.autoSheet = true; startFree(true); S.boomSide = -1; zoomQ = 4; userZoom = 3;
 for (let i = 0; i < 1000; i++){ S.h = norm360(local.twd - dal); S.r = 0; ctl.tiller = 0; simulate(1 / 60, null); simTime += 1 / 60; if (i > 850) draw(1 / 60); }
 const C = document.getElementById("c"), k = document.createElement("canvas"); k.width = k.height = 300; k.getContext("2d").drawImage(C, C.width / 2 - 90, C.height / 2 - 45, 180, 180, 0, 0, 300, 300); return k.toDataURL(); }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); r = []
        for on in (False, True):
            for kn, dal in ((12, 45), (12, 90), (6, 170), (10, 170), (14, 170)):
                g = await b.new_page(viewport={"width": 1000, "height": 650}); await g.goto((D / "index.html").as_uri() + "?prova#collaudo"); await g.wait_for_function("window.__sv"); r.append((f"{'dopo' if on else 'prima'}: {kn} nodi, {dal} gradi", await g.evaluate(JS, [kn, dal, on]))); await g.close()
        g = await b.new_page(viewport={"width": 1520, "height": 660}); await g.set_content("<body style='margin:0;font:16px sans-serif;display:grid;grid-template-columns:repeat(5,304px)'>" + "".join(f"<div>{n}<br><img width=300 src='{u}'></div>" for n, u in r)); await g.wait_for_timeout(300); await g.screenshot(path=sys.argv[1]); await b.close()
asyncio.run(main())
