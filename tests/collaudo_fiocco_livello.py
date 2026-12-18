# Livello Fiocco nella prova (1.4.47, docs/PROPOSTA-FIOCCO-NEL-GIOCO.md, tappa F1 essenziale). Guida davvero la barca a due nella pagina.
#   L1 senza ?prova il menu non ha il Fiocco; L2 con ?prova c'e' e apre la navigazione libera con la barca a due (S.fiocco)
#   L3 la barca va: dopo 20 s col fiocco automatico e la scotta automatica, piu' di 2 nodi; il fiocco ha un angolo e il fiocco automatico lo regola
#   L4 E cazza il fiocco e spegne l'automatico; F mette la farfalla; L5 nessun errore di pagina, anche senza #collaudo
# Uso: python tests/collaudo_fiocco_livello.py   (BROWSER=firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; URL = (QUI.parent / "index.html").as_uri()
async def main():
    ko, errs = [], []
    def chk(ok, testo): print(("OK   " if ok else "NO   ") + testo); ok or ko.append(testo)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for prova, hash_ in ((False, "#collaudo"), (True, "#collaudo"), (True, "")):
            ctx = await b.new_context(viewport={"width": 1360, "height": 650}); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(URL + ("?prova" if prova else "") + hash_); await pg.wait_for_timeout(600)
            n = await pg.locator('#livSel button[data-v="fiocco"]').count()
            if not prova: chk(n == 0, f"L1 senza ?prova nessun bottone Fiocco ({n})"); await ctx.close(); continue
            chk(n == 1, f"L2 con ?prova il bottone Fiocco c'e' ({hash_ or 'senza #collaudo'})")
            await pg.click('#livSel button[data-v="fiocco"]'); await pg.wait_for_timeout(200); await pg.click("#goFreeF"); await pg.wait_for_timeout(300)
            for _ in range(3): await pg.keyboard.press("Enter"); await pg.wait_for_timeout(100)
            st = await pg.evaluate("({ f: !!S.fiocco, mode })"); chk(st["f"] and st["mode"] == "free", f"L2 navigazione libera con la barca a due: {st}")
            await pg.wait_for_timeout(20000)
            v = await pg.evaluate("({ u: S.u * 1.943844, ang: S.jibAng, auto: S.fioccoAuto, jib: ctl.jib, awa: info.awa })")
            chk(v["u"] > 2 and v["ang"] is not None and v["auto"], f"L3 dopo 20 s: {v['u']:.2f} nodi, fiocco a {v['ang'] if v['ang'] is None else round(v['ang'], 1)} gradi, automatico {v['auto']}, scotta {v['jib']:.2f}, vento apparente {v['awa']:.0f}")
            j0 = v["jib"]; await pg.keyboard.down("e"); await pg.wait_for_timeout(800); await pg.keyboard.up("e")
            w = await pg.evaluate("({ auto: S.fioccoAuto, jib: ctl.jib })"); chk(not w["auto"] and w["jib"] < j0, f"L4 E: automatico {w['auto']}, scotta da {j0:.2f} a {w['jib']:.2f}")
            await pg.keyboard.press("f"); await pg.wait_for_timeout(100); ff = await pg.evaluate("S.farfalla"); chk(ff is True, f"L4 F: farfalla {ff}")
            if hash_ == "#collaudo": await pg.screenshot(path=str(QUI / "output" / "fiocco_livello.png"))
            await ctx.close()
        await b.close()
    chk(not errs, f"L5 errori di pagina: {errs[:3]}")
    print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
