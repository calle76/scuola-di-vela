# Voce 179, criterio L1 (docs/PROPOSTA-VOCE-179.md): su 1000 tornei lunghi sorteggiati (semi 9001-10000) quante regate a 6-8 nodi per torneo e con che vento.
# Controllo che il metro misuri: stessi tornei col gioco senza la patch (deve dare 0). Uso: RADICE=cartella python sperimentale/voce-179/misura_l1.py
import asyncio, collections, json, os, pathlib
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parents[2])
J = """() => { const sv = __sv; sv.lungo = true; const out = [];
  for (let seme = 9001; seme <= 10000; seme++){ let s = seme; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
    const T = sv.st.torNuovo(undefined); out.push([T.n, T.regate.map(g => g.tws), T.regate.map(g => g.wind), T.av.map(a => a.nome + JSON.stringify(a.ai))]); }
  return out; }"""
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); q = await b.new_page(); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
        await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(300)
        X = await q.evaluate(J); await b.close()
    if os.environ.get("DUMP"): json.dump(X, open(os.environ["DUMP"], "w"))
    per = collections.Counter(sum(1 for v in w if v <= 8) for n, w, *_ in X); nodi = collections.Counter(v for n, w, *_ in X for v in w)
    lev = sum(nodi[v] for v in (6, 7, 8))
    print(json.dumps({"tornei": len(X), "regate_per_torneo": dict(per), "nodi": dict(sorted(nodi.items())), "quota_6_7_8": {v: round(100 * nodi[v] / max(1, lev), 1) for v in (6, 7, 8)}, "errori": errs[:2]}))
asyncio.run(main())
# Con DUMP=file salva i tornei, per confrontare quello che non deve cambiare (direzioni, rivali, forza delle regate non leggere)
