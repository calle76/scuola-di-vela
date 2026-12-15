# Voce 192 (docs/PROPOSTA-VOCE-192.md, N5 e N6): regate intere del torneo lungo col pilota, le stesse per ogni combinazione degli interruttori V192A e V192B (00, 10, 01, 11);
# sul gioco senza patch solo «gioco». Una riga JSON per seme e variante: contatti (istante, coppia, colpa, regola), arrivi. Riusa sperimentale/voce-168/misura_intere.py.
# Uso: python sperimentale/voce-192/misura_192.py --semi 192001-192003   |   --leggi gioco.txt patch.txt
import asyncio, collections, json, os, pathlib, sys
RAD = pathlib.Path(__file__).resolve().parents[2]
exec((RAD / "sperimentale" / "voce-168" / "misura_intere.py").read_text().split("async def corri")[0])
async def corri(a, z):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for v in ("00", "10", "01", "11"):
                q = await b.new_page(); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                await q.goto((RAD / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
                c_e = await q.evaluate("v => { __sv.lungo = true; if (typeof V192A === 'undefined') return false; V192A = v[0] === '1'; V192B = v[1] === '1'; return true; }", v)
                if not c_e and v != "00": await q.close(); break
                r = await q.evaluate(C, [s % 4, s, 0]); await q.close(); print(json.dumps({"seme": s, "v": v if c_e else "gioco", **r, "errori": errs[:2]}), flush=True)
        await b.close()
def leggi(fs):
    G = collections.defaultdict(dict)
    for f in fs:
        for l in open(f):
            if l.startswith("{"): x = json.loads(l); G[x["v"]][x["seme"]] = x
    pul = lambda x: json.dumps({k: x[k] for k in ("fin", "cont", "nz")}); rif = G.get("gioco") or G["00"]
    for v in ("gioco", "00", "10", "01", "11"):
        X = G.get(v)
        if not X: continue
        c = [k for x in X.values() for k in x["cont"]]; post = [k for k in c if k["t"] >= 0]; riv = [k for k in c if 0 not in (k["i"], k["j"])]
        com = [s for s in X if s in rif]; ug = sum(pul(X[s]) == pul(rif[s]) for s in com)
        print(f"{v}: {len(X)} regate, errori {sum(bool(x['errori']) for x in X.values())}; contatti {len(c)} (prima {len(c) - len(post)}, dopo {len(post)}, fra rivali {len(riv)}); colpa al pilota {sum(k['g'] == 0 for k in c)} su {len(c) - len(riv)};"
              f" regole {dict(sorted(collections.Counter(k['r'] for k in c).items()))}; non arrivati {sum(t is None for x in X.values() for t in x['fin'])}; regate identiche al gioco {ug}/{len(com)}")
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
