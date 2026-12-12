# Controprova di misura_dove.py (12 dic 2026): un rivale non ancora arrivato spostato di 3 km all arrivo del pilota deve risultare fuori dalla finestra. Uso: python sperimentale/voce-178/controprova_dove.py CARTELLA_DEL_GIOCO
import asyncio, json, os, pathlib, sys
ROOT = pathlib.Path(sys.argv[1]); M = {"__file__": str(ROOT / "sperimentale/voce-178/misura_dove.py"), "__name__": "x"}
src = (ROOT / "sperimentale/voce-178/misura_dove.py").read_text().split('if "--leggi"')[0]; exec(src, M)
C = M["C"]; assert C.count("const fin0") == 1
C = C.replace("const fin0", "for (const b of R.boats) if (!b.me && b.fin === null){ b.S.x += 3000; break; } const fin0")
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for s in (9001, 9003):
            q = await b.new_page(); await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); await q.evaluate("() => { __sv.lungo = true; }")
            r = await q.evaluate(C, [s % 4, s, 0]); await q.close(); print(s, "dnfVeri", r["dnfVeri"], "dove", r["dove"])
        await b.close()
asyncio.run(main())
