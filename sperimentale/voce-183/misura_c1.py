# Voce 183, criteri C1 e C3 (docs/PROPOSTA-VOCE-183.md): nella stessa regata, classifica di oggi (ranking()) e classifica nuova
# (strada fatta, la stessa del distacco) calcolate insieme: la simulazione è una sola, il confronto è a coppie.
#   C1  per il pilota e un rivale sullo stesso lato (dopo il via), nei 60 s prima che il primo dei due finisca quel lato (boa girata
#       o arrivo), la classifica dice «avanti» chi lo finisce per primo? Letture ogni 2 s, giuste con la classifica vecchia e con la nuova.
#   C3  cambi di posto del pilota (letture ogni 2 s, dal via al suo arrivo), con la vecchia e con la nuova.
# Dalla 1.4.33 (interruttore V183) vecchia e nuova sono quelle del gioco (V183 spento e acceso); prima rankNuovo() qui sotto.
# Righe REG con i conti di ogni regata. Uso: python misura_c1.py --semi 183151-183160 --lungo
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
GIOCO = pathlib.Path(os.environ.get("RADICE", ROOT))
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
a, b_ = arg("--semi", "1-2").split("-"); SEMI = range(int(a), int(b_) + 1)
LUNGO = "--lungo" in sys.argv
F0, F1 = [int(x) for x in arg("--finestra", "0,60").split(",")]  # revisore 12 dic: finestra prima del giro di boa, in s (0,60 = gli ultimi 60 s)
NK = 3 if LUNGO else 4
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A)
VECCHIO = "while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); }"
assert VECCHIO in A["CORSA"]
NUOVO = r"""
  const me = R.boats[0], letture = [], fineLato = R.boats.map(() => ({})), legPrima = R.boats.map(b => b.leg);
  const rankNuovo = () => { const k = b => { if (b.dsq || b.dnf) return -2e6; if (b.fin !== null) return 1e7 - b.fin; if (b.ocs) return -1e6;
      const s = strada(b); return s !== null ? 1e6 + s : b.leg * 1e4 - Math.hypot(b.S.x - targetOf(b).x, b.S.y - targetOf(b).y); };
    return [...R.boats].sort((x, y) => k(y) - k(x)); };
  let ns = 0, pv = null, pn = null; const out = { cambiV: 0, cambiN: 0 };
  while (R.t < 1500 && R.phase !== 'done'){
    if (me.fin === null) sv.pilota(dt); sv.run(dt, 1); ns++;
    R.boats.forEach((b, i) => { if (b.leg !== legPrima[i] || (b.fin !== null && fineLato[i][b.leg] === undefined)){ fineLato[i][legPrima[i]] = fineLato[i][legPrima[i]] ?? R.t; if (b.fin !== null) fineLato[i][b.leg] = fineLato[i][b.leg] ?? R.t; legPrima[i] = b.leg; } });
    if (R.t < 0 || me.fin !== null || ns % 120) continue;
    let rv, rn; if (typeof V183 !== 'undefined'){ V183 = false; rv = ranking(); V183 = true; rn = ranking(); } else { rv = ranking(); rn = rankNuovo(); }
    const iv = rv.indexOf(me), inn = rn.indexOf(me);
    if (pv !== null){ out.cambiV += iv !== pv; out.cambiN += inn !== pn; } pv = iv; pn = inn;
    R.boats.forEach((b, i) => { if (b.me || b.fin !== null || b.dnf || b.leg !== me.leg || me.leg < 1 || b.ocs || me.ocs) return;
      letture.push([+R.t.toFixed(1), i, me.leg, rv.indexOf(b) < iv ? 1 : 0, rn.indexOf(b) < inn ? 1 : 0]); });
  }
  let n = 0, gV = 0, gN = 0;
  for (const [t, i, leg, v, nw] of letture){ const tm = fineLato[0][leg], tb = fineLato[i][leg]; if (tm === undefined || tb === undefined) continue;
    if (t < Math.min(tm, tb) - __F[1] || t >= Math.min(tm, tb) - __F[0]) continue; const vero = tb < tm ? 1 : 0; n++; gV += v === vero; gN += nw === vero; }
  window.__m = { ...out, n, gV, gN };
"""
CORSA = A["CORSA"].replace(VECCHIO, NUOVO).replace("return { fin: R.boats[0].fin };", "return { liv: R.liv, ...window.__m };")
assert "window.__m" in CORSA

async def main():
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        for s in SEMI:
            for k in range(NK):
                pg = await br.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
                await pg.evaluate("v => { __sv.lungo = v; }", LUNGO)
                await pg.evaluate("f => { window.__F = f; }", [F0, F1])
                r = await pg.evaluate(CORSA, [k, s, 0]); await pg.close()
                print("REG", s, k, json.dumps(r), flush=True)
        print(json.dumps({"semi": f"{SEMI[0]}-{SEMI[-1]}", "regate": NK * len(SEMI), "lungo": LUNGO, "errori": len(errs), "primi_errori": errs[:3]}), flush=True)
        await br.close()
asyncio.run(main())
