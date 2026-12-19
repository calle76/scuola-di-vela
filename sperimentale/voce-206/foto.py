# Voce 206: fotografa le due bozze (bozza.js) su una regata vera del torneo col pilota. Uso: python sperimentale/voce-206/foto.py CARTELLA
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parents[2]; A = {"__file__": str(R / "tests/collaudo_rotta_assoluta.py")}
exec((R / "tests/collaudo_rotta_assoluta.py").read_text().split("async def main")[0], A)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1360, "height": 650}); E = []; pg.on("pageerror", lambda e: E.append(str(e)))
        await pg.goto((R / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(400)
        await pg.evaluate("() => { __sv.lungo = true; }"); await pg.evaluate(A["CORSA"], [0, 2602, 0])
        await pg.evaluate("() => { rotApri(); rot.res.ass = rotAssoluta(); $('movAss').hidden = true; rivPausa(); }"); await pg.add_script_tag(path=str(R / "sperimentale/voce-206/bozza.js"))
        async def foto(n): await pg.wait_for_timeout(300); await pg.screenshot(path=f"{sys.argv[1]}/{n}.png"); print(n, await pg.evaluate("() => [document.documentElement.scrollHeight - innerHeight, document.querySelector('.panel').scrollHeight - document.querySelector('.panel').clientHeight]"))
        await pg.evaluate("() => bozza('A')"); await foto("A1-tutto"); await pg.click('[data-t="0"]'); await foto("A2-bolina1")
        await pg.evaluate("() => { document.getElementById('bzA').remove(); bozza('B'); }"); await foto("B1-ottimale"); await pg.click('[data-t="0"]'); await pg.click('[data-l="fili"]'); await foto("B2-bolina1-fili")
        await pg.click('[data-l="fili"]'); await pg.click('[data-v="ass"]'); await pg.click('[data-t="2"]'); await foto("B3-assoluta-poppa1"); print("errori", E); await b.close()
asyncio.run(main())
