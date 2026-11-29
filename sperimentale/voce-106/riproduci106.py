# Voce 106, criterio N1 (docs/PROPOSTA-VOCE-106.md): ripassa Tu e la Rossa del file 29/11 09:30 (da -152 a -128 s) dentro contacts(), istante per
# istante con le posizioni e le prue del file, e conta i contatti nuovi (R.contLog) con la voce 106 spenta e accesa (D_STACCO 0,5 e 1 m; prima, col modello a tempo, T_NUOVO 2-10 s).
# Atteso con la 106 accesa: il contatto di -150,75 (M4) e il tocco di circa -136,6 (M5) contati tutti e due. Il file sta fuori da git.
# Uso: python sperimentale/voce-106/riproduci106.py   (BROWSER=firefox; RADICE=copia del gioco)
import asyncio, os, pathlib
from playwright.async_api import async_playwright
ROOT = pathlib.Path(os.environ["RADICE"]).resolve() if os.environ.get("RADICE") else pathlib.Path(__file__).resolve().parents[2]
f = pathlib.Path(__file__).resolve().parents[2] / "registrazioni" / "regata-20261129-0930-intera.txt"
T0, T1 = -152.0, -128.0
S, B = {}, {}
for r in open(f, encoding="utf-8"):
    p = r.split()
    if len(p) < 7: continue
    if p[0] == "S" and T0 <= float(p[1]) <= T1: S[p[1]] = [float(p[2]), float(p[3]), float(p[4]), float(p[5])]
    if p[0] == "B" and p[2] == "Rossa" and T0 <= float(p[1]) <= T1: B[p[1]] = [float(p[3]), float(p[4]), float(p[5]), float(p[6])]
snap = [[float(t)] + S[t] + B[t] for t in sorted(S, key=float) if t in B]
JS = """([snap, conf]) => { const sv = __sv; sv.fast(0); sv.openItem(["r", 2]); if (conf) sv.v106(conf[0], conf[1]);
  const A = R.boats[0], B = R.boats[1]; R.boats.slice(2).forEach((b, k) => { b.S.x = 5000 + 300 * k; b.S.y = 5000; });
  R.phase = "race"; R.contacts = {}; R.contactsU = {}; R.contLog = []; R.prec = {};
  for (const s of snap){ R.t = s[0]; sv.simTime = 1000 + s[0];
    Object.assign(A.S, { x: s[1], y: s[2], h: s[3], u: s[4] * 0.5144 }); Object.assign(B.S, { x: s[5], y: s[6], h: s[7], u: s[8] * 0.5144 });
    aggiornaPrecedenze(); contacts(); }
  return R.contLog.filter(c => c.i === 0 && c.j === 1).map(c => +c.t.toFixed(2)); }"""
async def main():
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); pg = await br.new_page(viewport={"width": 1360, "height": 650})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
        print("istanti nel file:", len(snap))
        for conf in ([0, 0.5], [1, 0.5], [1, 1.0], [1, 2.0], [1, 3.0]):
            print("voce 106", "accesa, D_STACCO %s m" % conf[1] if conf[0] else "spenta", "-> contatti Tu-Rossa a", await pg.evaluate(JS, [snap, conf]))
        print("errori pagina", errs); await br.close()
asyncio.run(main())
