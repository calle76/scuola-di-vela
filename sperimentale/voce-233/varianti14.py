# Voce 233 pezzo 2: due scelte misurate su una virata, semi 1-6 (vento senza raffiche). Uso: python varianti14.py resta | rit
#   resta: quanto peso tiene fuori il prodiere fra «Pronto!» e la virata (COMPV.resta), virata chiamata; rit: secondi di ritardo di bravo, medio e scarso, virata NON chiamata
import asyncio, pathlib, statistics as st, sys
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parents[2]; ns = {"__file__": str(R / "tests/collaudo_compagno.py")}; exec((R / "tests/collaudo_compagno.py").read_text().rsplit("asyncio.run", 1)[0].replace("sys.argv[1:]", "[]"), ns)
RESTA = sys.argv[1] == "resta"; CASI = [0, .5, 1] if RESTA else [[.7, 1.5, 2.5], [.4, .8, 1.4]]
async def main():
    async with async_playwright() as p:
        async def uno(kn, v):
            b = await p.chromium.launch(); pg = await b.new_page(); await pg.goto((R / "index.html").as_uri() + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function'")
            await pg.evaluate("v => { COMPV.resta = v; }" if RESTA else "v => { COMP.bravo.rit = v[0]; COMP.medio.rit = v[1]; COMP.scarso.rit = v[2]; }", v); o = []
            for c in ("bravo", "medio", "scarso"): L = [await pg.evaluate(ns["VIRA"], [s, kn, c, RESTA]) for s in range(1, 7)]; o.append(f"{c} {st.mean(x['m'] for x in L):.1f} m {max(x['max'] for x in L):.0f} gradi scuffie {sum(x['cap'] for x in L)}")
            await b.close(); return f"{kn} nodi, {sys.argv[1]} {v} | " + " | ".join(o)
        S = asyncio.Semaphore(5)
        async def con(kn, v):
            async with S: return await uno(kn, v)
        for r in await asyncio.gather(*[con(kn, v) for kn in (10, 14, 18) for v in CASI]): print(r)
asyncio.run(main())
