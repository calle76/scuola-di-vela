import asyncio, base64, sys, pathlib
from playwright.async_api import async_playwright
D, O = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
JS = """() => { document.getElementById("menu").hidden = true; document.getElementById("game").hidden = false; resize(); freeEnv.tws = 10; freeEnv.gusts = 0; freeEnv.twd = 0; opt.autoSheet = true; startFree(true); const out = [];
 const passo = () => { S.h = norm360(local.twd - 172); S.r = 0; ctl.tiller = 0; simulate(1 / 60, null); simTime += 1 / 60; draw(1 / 60); }; zoomQ = 4; userZoom = 3; for (let i = 0; i < 1200; i++) passo();
 const foto = n => { const C = document.getElementById("c"), k = document.createElement("canvas"); k.width = k.height = 300; k.getContext("2d").drawImage(C, C.width / 2 - 75, C.height / 2 - 30, 150, 150, 0, 0, 300, 300); out.push([n, S.farfV, S.farfallaOn, S.jibAng, k.toDataURL()]); };
 foto("prima"); S.farfalla = true; for (let i = 1; i <= 132; i++){ passo(); if (i % 20 === 0) foto("apre " + (i / 60).toFixed(2)); } S.farfalla = false; for (let i = 1; i <= 132; i++){ passo(); if (i % 40 === 0) foto("chiude " + (i / 60).toFixed(2)); } return out; }"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); g = await b.new_page(viewport={"width": 1000, "height": 650}); g.on("pageerror", lambda e: print("ERRORE", e))
        await g.goto((D / "index.html").as_uri() + "?prova#collaudo"); await g.wait_for_timeout(300); r = await g.evaluate(JS)
        for x in r: print(x[:4])
        await g.set_content("<body style='margin:0;font:16px sans-serif;display:grid;grid-template-columns:repeat(5,200px)'>" + "".join(f"<div>{x[0]}<br><img width=196 src='{x[4]}'></div>" for x in r)); await g.wait_for_timeout(300); await g.screenshot(path=str(O)); await b.close()
asyncio.run(main())
