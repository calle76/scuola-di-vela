# Fiocco a collo e prodiere nella pagina vera (1.4.52, docs/PROPOSTA-FIOCCO-NEL-GIOCO.md, K6 e K7), con e senza #collaudo, tasti veri.
#   C1 virata di bolina tenendo C: passato il vento il fiocco e' a collo, il pannello lo scrive; lasciato C torna normale
#   C2 ferma nel vento a 10 nodi, e a 14 con C premuto dopo 4 s mentre la barca va gia' indietro: la prua arriva a 45 gradi entro 15 s; C3 con la barca della Deriva il tasto C non fa niente e il prodiere non c'e'
#   C4 il prodiere: sopravento su tutti e due i lati, al trapezio col vento forte e a bordo col vento leggero, testa mai a meno di 40 cm da quella del timoniere
#   C5 pannello a 1360x650 senza eccesso con «a collo»; C6 nessun errore di pagina.   Uso: python tests/collaudo_fiocco_collo.py   (BROWSER=firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; URL = (QUI.parent / "index.html").as_uri()
PREP = """([kn, h, u]) => { startFree(true); S.comp = undefined; /* 1.5.14: senza il compagno, come in regata: qui si vira senza chiamarlo */ opt.helm = "barra"; opt.autoCenter = true; opt.autoSheet = false; setGusts(0); setShifts(null); env.twd = 0; env.tws = kn / KN; S.h = h; S.u = u; ctl.sheet = 0.02; userZoom = 3;
  window.__t = { n: 0, min: 9, sopra: 0, tr: 0, collo: 0, testo: "", ecc: -9 }; if (!window.__w){ window.__w = 1; const f = () => { const v = velisti.get(S), T = window.__t; if (v && v.p && !S.capsized && Math.abs(v.c) <= 1){ T.n++;
    T.min = Math.min(T.min, Math.hypot(v.p.x - v.hx, v.p.y - v.hy)); if (Math.abs(v.c) === 1 && Math.sign(v.p.x) === -S.boomSide) T.sopra++; if (Math.abs(v.c) === 1) T.fermo = (T.fermo || 0) + 1; T.tr = v.p.tr; }
    if (S.collo){ T.collo++; T.testo = document.getElementById("vJib").textContent; const p = document.querySelector(".panel"); T.ecc = Math.max(T.ecc, p.scrollHeight - p.clientHeight); } requestAnimationFrame(f); }; f(); } }"""
async def main():
    ko, errs = [], []
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        async def giro(hash_):
            nome = hash_ or "senza #collaudo"
            def chk(ok, testo): print(("OK   " if ok else "NO   ") + nome + ": " + testo, flush=True); ok or ko.append(testo)
            pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); pg.set_default_timeout(20000)
            await pg.goto(URL + "?prova" + hash_); await pg.wait_for_function("typeof startFree === 'function'"); await pg.wait_for_timeout(400)
            await pg.click('#livSel button[data-v="fiocco"]'); await pg.click("#goFreeF"); await pg.wait_for_timeout(200)
            for _ in range(3): await pg.keyboard.press("Enter")
            await pg.evaluate(PREP, [12, 315, 2.5]); await pg.wait_for_timeout(3000); tr = await pg.evaluate("window.__t.tr")
            await pg.evaluate("S.h = 315; S.r = 0"); await pg.keyboard.down("c"); await pg.keyboard.down("ArrowLeft" if await pg.evaluate("norm180(env.twd - S.h) < 0") else "ArrowRight")
            # la barra dal lato sottovento: se la prua si allontana dal vento si usa l'altra freccia
            a0 = await pg.evaluate("Math.abs(norm180(env.twd - S.h))"); await pg.wait_for_timeout(500)
            if await pg.evaluate("Math.abs(norm180(env.twd - S.h))") > a0:
                for k in ("ArrowLeft", "ArrowRight"): await pg.keyboard.up(k)
                await pg.evaluate("S.h = 315; S.r = 0; ctl.tiller = 0"); await pg.keyboard.down("ArrowLeft")
            await pg.wait_for_function("S.collo && norm180(env.twd - S.h) < -12 || S.capsized", polling=30)
            (QUI / "output").mkdir(exist_ok=True); await pg.screenshot(path=str(QUI / "output" / f"fiocco_collo{'_c' if hash_ else ''}.png"))
            for k in ("ArrowLeft", "ArrowRight", "c"): await pg.keyboard.up(k)
            await pg.wait_for_function("!S.collo"); await pg.wait_for_timeout(2500); t = await pg.evaluate("({ ...window.__t, cap: S.capsized, txt: document.getElementById('vJib').textContent, tacks: S.tacks })")
            chk(t["collo"] > 0 and t["testo"] == "a collo" and t["txt"] != "a collo" and not t["cap"] and t["tacks"] >= 1, f"C1 {t}")
            chk(t["ecc"] <= 0, f"C5 eccesso del pannello {t['ecc']} px")
            await pg.screenshot(path=str(QUI / "output" / f"fiocco_prodiere{'_c' if hash_ else ''}.png"))
            chk(t["fermo"] > 50 and t["sopra"] >= t["fermo"] * 0.98 and t["min"] >= 0.4 and tr > 0.5, f"C4 sopravento {t['sopra']} fotogrammi su {t['fermo']}, distanza minima fra le teste {t['min']:.2f} m, trapezio a 12 nodi {tr:.2f}")
            for kn, dopo in ((10, 0), (14, 4000)):
                await pg.evaluate(PREP, [kn, 355, 0]); await pg.wait_for_timeout(dopo); u0 = await pg.evaluate("S.u * KN"); await pg.keyboard.down("c"); ok = True
                try: await pg.wait_for_function("Math.abs(norm180(env.twd - S.h)) >= 45", timeout=15000, polling=50)
                except Exception: ok = False
                await pg.keyboard.up("c"); chk(ok and (not dopo or u0 < -0.97), f"C2 {kn} nodi, C premuto dopo {dopo / 1000:.0f} s a {u0:.2f} nodi: prua a {await pg.evaluate('Math.abs(norm180(env.twd - S.h))'):.0f} gradi")
            await pg.evaluate(PREP, [12, 190, 2]); await pg.evaluate("ctl.sheet = 1"); await pg.wait_for_timeout(2500); m = await pg.evaluate("window.__t.min"); chk(m >= 0.4, f"C4 in poppa: distanza minima fra le teste {m:.2f} m")
            await pg.evaluate(PREP, [5, 270, 1.5]); await pg.wait_for_timeout(3000); tl = await pg.evaluate("window.__t.tr"); chk(tl < 0.5, f"C4 col vento di 5 nodi trapezio {tl:.2f}")
            await pg.evaluate("startFree()"); await pg.keyboard.down("c"); await pg.wait_for_timeout(400); d = await pg.evaluate("({ c: keys.has('c'), collo: !!S.collo, p: !!(velisti.get(S) || {}).p })"); await pg.keyboard.up("c"); chk(not any(d.values()), f"C3 Deriva: {d}")
            await pg.close()
        await asyncio.gather(giro("#collaudo"), giro("")); await b.close()
    print(("OK   " if not errs else "NO   ") + f"C6 errori di pagina: {errs[:3]}"); n = len(ko) + (1 if errs else 0)
    print("ESITO:", "OK" if not n else f"FALLITO ({n})"); sys.exit(1 if n else 0)
asyncio.run(main())
