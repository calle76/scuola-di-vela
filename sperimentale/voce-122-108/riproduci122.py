# Voce 122, criterio S1 (docs/PROPOSTA-VOCE-122-108.md): ripassa Tu e il rivale dei quattro M della regata di Ale del 29/11 alle 18:12 (oss. 157) dentro
# contacts(), istante per istante con posizioni, prue e velocità del file, e dice quali tocchi il gioco conta come contatti (R.contLog), con colpa e regola.
# Ale: «puntavo l'avversario e gli stavo addosso»: atteso con la voce 122 accesa 4 M su 4 contati come contatti nuovi. Il file sta fuori da git.
# Uso: python sperimentale/voce-122-108/riproduci122.py   (BROWSER=firefox; RADICE=copia del gioco con la voce 122)
import asyncio, os, pathlib
from playwright.async_api import async_playwright
ROOT = pathlib.Path(os.environ["RADICE"]).resolve() if os.environ.get("RADICE") else pathlib.Path(__file__).resolve().parents[2]
f = pathlib.Path(__file__).resolve().parents[2] / "registrazioni" / "regata-20261129-1812-intera.txt"
# M, rivale, finestra (s): dal contatto prima del M (oss. 157) a poco dopo il M
CASI = [("M1 -4:44", "Rossa", -300.0, -282.0), ("M2 -2:17", "Rossa", -150.0, -135.0), ("M3 -1:37", "Verde", -110.0, -95.0), ("M4 -0:27", "Viola", -50.0, -25.0)]
righe = [r.split() for r in open(f, encoding="utf-8")]
def snap(nome, t0, t1):
    S, B = {}, {}
    for p in righe:
        if len(p) < 7: continue
        if p[0] == "S" and t0 <= float(p[1]) <= t1: S[p[1]] = [float(x) for x in p[2:6]]
        if p[0] == "B" and p[2] == nome and t0 <= float(p[1]) <= t1: B[p[1]] = [float(x) for x in p[3:7]]
    return [[float(t)] + S[t] + B[t] for t in sorted(S, key=float) if t in B]
JS = """([snap, on]) => { const sv = __sv; sv.fast(0); sv.openItem(["r", 2]); sv.v122(on, false);
  const A = R.boats[0], B = R.boats[1]; R.boats.slice(2).forEach((b, k) => { b.S.x = 5000 + 300 * k; b.S.y = 5000; });
  R.phase = "race"; R.contacts = {}; R.contInfo = {}; R.contLog = []; R.prec = {}; let dmin = 1e9;
  for (const s of snap){ R.t = s[0]; sv.simTime = 1000 + s[0];
    Object.assign(A.S, { x: s[1], y: s[2], h: s[3], u: s[4] * 0.5144 }); Object.assign(B.S, { x: s[5], y: s[6], h: s[7], u: s[8] * 0.5144 });
    aggiornaPrecedenze(); contacts(); }
  return R.contLog.filter(c => c.i === 0 && c.j === 1).map(c => [+c.t.toFixed(2), c.g === 0 ? "Tu" : "rivale", c.r]); }"""
async def main():
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); pg = await br.new_page(viewport={"width": 1360, "height": 650})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
        for nome, riv, t0, t1 in CASI:
            sn = snap(riv, t0, t1)
            print(f"{nome} con la {riv}, istanti {len(sn)}: voce 122 spenta {await pg.evaluate(JS, [sn, False])}; accesa {await pg.evaluate(JS, [sn, True])}")
        print("errori pagina", errs); await br.close()
asyncio.run(main())
