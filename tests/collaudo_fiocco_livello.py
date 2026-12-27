# Livello Fiocco nella prova (1.4.47, docs/PROPOSTA-FIOCCO-NEL-GIOCO.md, tappa F1 essenziale). Guida davvero la barca a due nella pagina.
#   L1 senza ?prova il menu non ha il Fiocco; L2 con ?prova c'e' e apre la navigazione libera con la barca a due (S.fiocco)
#   L3 la barca va: dopo 20 s col fiocco automatico e la scotta automatica, piu' di 2 nodi; il fiocco ha un angolo e il fiocco automatico lo regola
#   L6 (1.4.49) barra del fiocco: visibile, segue automatico, tasti E e D e mouse; trascinata spegne l'automatico; assente con la Deriva; L7 pannello senza eccesso a 1360x650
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
            LEGGI = "({ vis: !document.getElementById('ctlJib').hidden && document.getElementById('jib').getBoundingClientRect().height > 10, val: +document.getElementById('jib').value, jib: ctl.jib * 100, sc: ctl.sheet, txt: document.getElementById('vJib').dataset.intero, riga: document.querySelector('#ctlJib label').getBoundingClientRect().height, rigaR: document.querySelector('#ctlSheet label').getBoundingClientRect().height, auto: S.fioccoAuto, est: [...document.querySelectorAll('#ctlJib .ends span')].filter(e => e.getBoundingClientRect().height > 8).map(e => e.textContent).join(' / '), ecc: (p => p.scrollHeight - p.clientHeight)(document.querySelector('.panel')) })"
            await pg.wait_for_timeout(150); m = await pg.evaluate(LEGGI); chk(m["vis"] and abs(m["val"] - m["jib"]) <= 1.5 and "a mano" in m["txt"], f"L6 dopo E la barra segue: {m}")
            await pg.keyboard.down("d"); await pg.wait_for_timeout(700); await pg.keyboard.up("d"); await pg.wait_for_timeout(150); d = await pg.evaluate(LEGGI)
            chk(d["val"] > m["val"] + 5 and abs(d["val"] - d["jib"]) <= 1.5, f"L6 dopo D la barra va verso lascata: {m['val']} -> {d['val']}")
            await pg.evaluate("S.fioccoAuto = true"); await pg.wait_for_timeout(200); a = await pg.evaluate(LEGGI); chk("automatico" in a["txt"] and abs(a["val"] - a["jib"]) <= 1.5, f"L6 automatico: {a}")
            q = await pg.locator("#jib").bounding_box(); await pg.mouse.click(q["x"] + q["width"] * 0.8, q["y"] + q["height"] / 2); await pg.wait_for_timeout(200); z = await pg.evaluate(LEGGI)
            chk(not z["auto"] and 70 <= z["jib"] <= 90, f"L6 col mouse all'80%: {z}")
            await pg.keyboard.down("ArrowUp"); await pg.wait_for_timeout(500); await pg.keyboard.up("ArrowUp"); await pg.wait_for_timeout(100); y = await pg.evaluate(LEGGI)
            chk(abs(y["jib"] - z["jib"]) < 0.5 and y["sc"] < z["sc"], f"L6 dopo il mouse le frecce muovono la randa, non il fiocco: fiocco {z['jib']:.0f} -> {y['jib']:.0f}, randa {z['sc']:.2f} -> {y['sc']:.2f}")
            chk(all(abs(x["riga"] - x["rigaR"]) <= 1 for x in (m, d, a, z, y)), f"L7 la scritta del fiocco sta su una riga sola: {a['riga']:.0f} px, quella della randa {a['rigaR']:.0f}")
            chk(max(x["ecc"] for x in (m, d, a, z, y)) <= 0, f"L7 pannello a 1360x650, eccesso massimo {max(x['ecc'] for x in (m, d, a, z, y))} px")
            chk(all(x["est"] == "cazzata / lascata" for x in (m, d, a, z, y)), f"L6 le scritte agli estremi della barra si vedono: {a['est']!r}")
            await pg.keyboard.press("f"); await pg.wait_for_timeout(100); ff = await pg.evaluate("S.farfalla"); chk(ff is True, f"L4 F: farfalla {ff}")
            await pg.evaluate("S.capsized = true"); await pg.wait_for_timeout(250); k = await pg.evaluate("({ sc: S.capsized, ecc: (p => p.scrollHeight - p.clientHeight)(document.querySelector('.panel')) })")
            chk(k["sc"] and k["ecc"] <= 0, f"L7 pannello a barca scuffiata: {k}"); await pg.evaluate("S.capsized = false")
            if hash_ == "#collaudo":
                (QUI / "output").mkdir(exist_ok=True); await pg.screenshot(path=str(QUI / "output" / "fiocco_livello.png"))
                h = await pg.evaluate("(() => { startFree(); return new Promise(r => setTimeout(() => r(document.getElementById('ctlJib').hidden), 200)); })()"); chk(h is True, f"L6 con la barca della Deriva la barra non c'e': nascosta {h}")
            await ctx.close()
        await b.close()
    chk(not errs, f"L5 errori di pagina: {errs[:3]}")
    print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
