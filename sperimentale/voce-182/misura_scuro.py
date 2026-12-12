# Voce 182 (12 dic 2026): si riconosce il lato forte da una schermata? Regata leggera del torneo (6-8 nodi, lato acceso come nel gioco 1.4.30+),
# pilota dei collaudi fino a --t secondi, poi un disegno della pagina a 1360x650: luminosità mediana dell'acqua nella metà dello schermo verso il lato
# forte e in quella verso il lato debole. Stessa schermata ridisegnata con campo.lato = 0 solo durante il disegno (vento e fisica non toccati): il
# controllo, cioè cosa si vede senza la tinta (raffiche, barche). Non promuove né boccia.
# Uso: python sperimentale/voce-182/misura_scuro.py --semi 18201-18230 [--t 150]      (BROWSER=firefox)
import asyncio, json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A_ = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A_)
C = A_["CORSA"]
assert "T.regate[k] = { tws: seme % 2 ? 12 : 10," in C and "while (R.t < 1500 && R.phase !== 'done')" in C
C = C.replace("T.regate[k] = { tws: seme % 2 ? 12 : 10,", "T.regate[k] = { tws: 6 + seme % 3,")
C = C.replace("while (R.t < 1500 && R.phase !== 'done')", "while (R.t < TMID && R.phase !== 'done')")
C = C.replace("([k, seme, storta]) => {", "([k, seme, storta, TMID, FOTO]) => {")
i = C.index("  for (let j = 0; j < 30; j++)")
C = C[:i] + """  const misura = (lat) => { const keep = campo; campo = Object.assign({}, keep, { lato: lat }); draw(0); campo = keep;
    const cv = ctx.canvas, q = devicePixelRatio || 1, v = view(), D = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
    const th = -env.twd * D2R, ux = Math.cos(th) * keep.lato, uy = -Math.sin(th) * keep.lato;
    const [ax, ay] = toScreen(v, S.x, S.y), [bx, by] = toScreen(v, S.x + ux * 10, S.y + uy * 10), dx = bx - ax, dy = by - ay;
    const cx = cv.width / q / 2, cy = cv.height / q / 2, F = [], Wk = [];
    for (let y = 0; y < cv.height; y += 4) for (let x = 0; x < cv.width; x += 4){ const o = (y * cv.width + x) * 4, l = 0.299 * D[o] + 0.587 * D[o + 1] + 0.114 * D[o + 2];
      ((x / q - cx) * dx + (y / q - cy) * dy > 0 ? F : Wk).push(l); }
    const med = a => { a.sort((p, r) => p - r); return a.length ? +a[a.length >> 1].toFixed(2) : null; };
    return { forte: med(F), debole: med(Wk) }; };
  if (!campo || !campo.lato) return { lato: 0, t: R.t };
  const out = { lato: campo.lato, t: +R.t.toFixed(1), tws: +(env.tws * KN).toFixed(2), leg: R.boats[0].leg };
  for (const z of [1, 0.25]){ userZoom = camZoom = z; out['on' + z] = misura(campo.lato); out['off' + z] = misura(0); }
  userZoom = camZoom = 1; draw(0); if (FOTO) { userZoom = camZoom = 0.25; draw(0); }
  return out;
}"""
async def corri(a, z, tmid):
    from playwright.async_api import async_playwright
    os.set_blocking(sys.stdout.fileno(), True)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            q = await b.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
            await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); await q.evaluate("() => { __sv.lungo = true; }")
            r = await q.evaluate(C, [s % 4, s, 0, tmid, '--foto' in sys.argv])
            if "--foto" in sys.argv: await q.screenshot(path=str(ROOT / "sperimentale" / "voce-182" / f"foto-{s}.png"))
            await q.close(); print(json.dumps({"seme": s, **r, "errori": errs[:2]}), flush=True)
        await b.close()
def leggi(fs):
    for f in fs:
        X = [json.loads(l) for l in open(f) if l.startswith("{")]
        Y = [x for x in X if x.get("on1")]
        n = lambda k: sum(x[k]["forte"] < x[k]["debole"] for x in Y)
        d = lambda k: sorted(round(x[k]["debole"] - x[k]["forte"], 1) for x in Y)
        print(f"{f}: {len(X)} schermate, con il lato {len(Y)}, errori {sum(bool(x['errori']) for x in X)}")
        for z in ("1", "0.25"):
            print(f"   zoom {z}: lato forte piu' scuro con la tinta {n('on' + z)} su {len(Y)}, senza {n('off' + z)} su {len(Y)}")
            print(f"      differenza (debole - forte, su 255) con: {d('on' + z)}\n      senza: {d('off' + z)}")
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else:
    arg = lambda n, x: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else x
    asyncio.run(corri(*(int(x) for x in arg("--semi", "18201-18201").split("-")), float(arg("--t", "150"))))
