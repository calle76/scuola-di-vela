# Voce 233 pezzo 2: le 144 virate di tests/collaudo_virata_fiocco.py V1 (tasti veri, 10-16 nodi) col compagno: chiamato, non chiamato, e senza compagno. Scuffie per vento. Uso: python virata_di_colpo.py [js da eseguire prima [prodieri separati da virgole, solo non chiamato [tutti: anche chiamato]]]
import asyncio, pathlib, re, sys
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parents[2]; ns = {"__file__": str(R / "tests/collaudo_virata_fiocco.py")}; exec((R / "tests/collaudo_virata_fiocco.py").read_text().rsplit("asyncio.run", 1)[0], ns); JS = ns["JS"].replace("if (vecchia) S.comp = undefined; ", "")
JS = JS.replace("([vecchia, damp, rientro]) => {", "([chi, chiama]) => { const vecchia = false, damp = false, rientro = false, V = {}; if (chi !== 'nessuno') compChi = chi;").replace("startFree(true);", "startFree(true); if (chi === 'nessuno') S.comp = undefined;")
JS = JS.replace('keys.add("ArrowRight"); if (maiusc)', 'if (chiama){ compChiama(); for (let t = 0; t < 8 && !compPronto() && !S.capsized; t += DT){ S.h = 45; S.r = 0; simulate(DT, null); } } keys.add("ArrowRight"); if (maiusc)').replace("if (S.capsized) R.scuffie++; }", "if (S.capsized){ R.scuffie++; V[kn] = (V[kn] || 0) + 1; } }", 1).replace("k < 20", "k < 0").replace("return R; }", "R.V = V; return R; }")
CASI = [("nessuno", False)] + [(c, x) for c in ("bravo", "medio", "scarso") for x in (True, False)]
if len(sys.argv) > 2: CASI = [(c, x) for c in sys.argv[2].split(",") for x in ((True, False) if "tutti" in sys.argv[3:] else (False,))]
async def main():
    async with async_playwright() as p:
        S = asyncio.Semaphore(1 if len(sys.argv) > 2 else 3)
        async def uno(c, x):
            async with S:
                b = await p.chromium.launch(); pg = await b.new_page(); await pg.goto((R / "index.html").as_uri() + "?prova#collaudo", timeout=180000); await pg.wait_for_timeout(500)
                if len(sys.argv) > 1: await pg.evaluate(sys.argv[1])
                r = await pg.evaluate(JS, [c, x]); await b.close(); return f"{c:8} {'chiamato' if x else 'non chiamato':13} scuffie {r['scuffie']:3} su {r['n']}, per vento {r['V']}, sopravento fino a {-r['sopra']:.0f} gradi"
        for r in await asyncio.gather(*[uno(*c) for c in CASI]): print(r)
asyncio.run(main())
