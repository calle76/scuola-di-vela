# Il pulsante «Rotta ottimale» col calcolo un lato per volta (1.4.59, voce 199). Regate lunghe del torneo col pilota.
#   P1 doppio clic: scrive a che punto e', si apre una volta, il pulsante torna com'era, il risultato e' identico al calcolo tutto di seguito; P2 anche la migliore in assoluto (V)
#   P3 lasciando la regata a meta' calcolo (altra regata, lezione) niente rotta salvata e pulsanti liberi; P4 un errore nel calcolo: «non si puo' calcolare» e pulsante libero
#   P5 nessun errore di pagina. Uso: python tests/collaudo_rotta_pulsante.py   (BROWSER=firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parent.parent; A = {"__file__": str(R / "tests/collaudo_rotta_assoluta.py")}
exec((R / "tests/collaudo_rotta_assoluta.py").read_text().split("async def main")[0], A)
ko = 0
def chk(ok, t):
    global ko; print(("OK   " if ok else "NO   ") + t, flush=True); ko += not ok
STATO = "() => ({ on: rot.on, res: !!rot.res, calc: rot.calc, calcV: rot.calcV, t: document.getElementById('finRot').textContent, sp: document.getElementById('finRot').disabled, v: document.getElementById('movAss').textContent })"
LIBERO = dict(on=False, res=False, calc=False, calcV=False, t="Rotta ottimale", sp=False, v="Migliore in assoluto (V)")
async def main():
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); pg = await b.new_page(viewport={"width": 1360, "height": 650}); E = []; pg.on("pageerror", lambda e: E.append(str(e)))
        await pg.goto((R / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(400)
        await pg.evaluate("() => { __sv.lungo = true; window.__b = []; new MutationObserver(() => { const t = document.getElementById('finRot').textContent; if (__b.at(-1) !== t) __b.push(t); }).observe(document.getElementById('finRot'), { childList: true, characterData: true, subtree: true }); }")
        corri = lambda: pg.evaluate(A["CORSA"], [0, 2602, 0]); clic = "document.getElementById('finRot').click()"
        meta = lambda i: pg.wait_for_function(f"() => /%/.test(document.getElementById('{i}').textContent)", timeout=120000)
        await corri(); await pg.evaluate("() => { " + clic + "; " + clic + "; }"); await pg.wait_for_function("() => rot.on", timeout=180000)
        r = await pg.evaluate("() => ({ b: __b, ott: !!rot.res.ott, uguale: JSON.stringify(rotCalcola(0)) === JSON.stringify(rot.res.ott) })"); s = await pg.evaluate(STATO)
        chk(r["ott"] and r["uguale"] and sum("%" in x for x in r["b"]) >= 3 and r["b"][-1] == "Rotta ottimale" and not s["sp"] and not s["calcV"], f"P1 scritte {r['b']}, risultato uguale {r['uguale']}")
        await pg.keyboard.press("v"); await meta("movAss"); await pg.wait_for_function("() => rot.res.ass !== undefined", timeout=240000)
        chk(await pg.evaluate("() => !!rot.res.ass && JSON.stringify(rotAssoluta()) === JSON.stringify(rot.res.ass) && !rot.calc"), "P2 la migliore in assoluto, uguale al calcolo tutto di seguito")
        for nome, via in (("altra regata", "__sv.openItem(['r', 0])"), ("lezione", "__sv.openItem(['l', 1])")):
            await corri(); await pg.evaluate("() => { " + clic + "; }"); await meta("finRot"); await pg.evaluate("() => { " + via + "; }"); await pg.wait_for_timeout(5000)
            s = await pg.evaluate(STATO); chk(s == LIBERO, f"P3 {nome} a meta' calcolo: {s}")
        await corri(); await pg.evaluate("() => { const v = rot.reg; " + clic + "; rot.reg = null; window.__reg = v; }"); await pg.wait_for_function("() => rot.res", timeout=60000); await pg.evaluate("() => { rot.reg = __reg; }")
        s = await pg.evaluate(STATO); t = await pg.evaluate("() => [rot.res.ott, rot.res.testo]"); chk(not s["sp"] and not s["calcV"] and t[0] is None and "non si può" in t[1], f"P4 errore nel calcolo: {s}")
        chk(not E, f"P5 errori di pagina {E[:2]}"); await b.close()
asyncio.run(main()); print("ESITO:", "OK" if not ko else f"FALLITO ({ko})"); sys.exit(1 if ko else 0)
