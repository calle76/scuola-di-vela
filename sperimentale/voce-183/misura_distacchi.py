# Voce 183 (Ale, 12 dic 2026: «a volte c'è confusione chi è davanti e quanti secondi»): diagnosi, il gioco non cambia.
# Stessa corsa di sperimentale/voce-167/misura_167b.py (torneo col pilota, --lungo = regate lunghe). Ogni 2 s, da 30 s dopo il via
# finché il pilota non arriva, per ogni rivale in acqua:
#   ORD  la classifica del pannello (ranking()) lo mette sopra o sotto il pilota, e il distacco (distacco(b)) dice «avanti» o «dietro»:
#        discordanza = sopra in classifica ma «dietro» di almeno 2 s, o sotto ma «avanti» di almeno 2 s (letture con distacco noto);
#   SAL  salti del distacco oltre 5 s in 2 s senza cambio di segno;
#   PEN  rivale «avanti» nel distacco di meno delle sue penalità (dopo l'arrivo, con le penalità, sarebbe dietro).
# Righe: REG (conti per regata), CASO (le prime 3 discordanze per regata, per guardarle).
# Uso: python misura_distacchi.py --semi 1-10 --lungo
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
GIOCO = pathlib.Path(os.environ.get("RADICE", ROOT))
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
a, b_ = arg("--semi", "1-2").split("-"); SEMI = range(int(a), int(b_) + 1)
LUNGO = "--lungo" in sys.argv
NK = 3 if LUNGO else 4
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A)
VECCHIO = "while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); }"
assert VECCHIO in A["CORSA"]
NUOVO = r"""
  const out = { n: 0, noti: 0, ord: 0, sal: 0, pen: 0, casi: [], penIn: 0 }, prev = new Map(); let ns = 0;
  const me = R.boats[0];
  while (R.t < 1500 && R.phase !== 'done'){
    if (me.fin === null) sv.pilota(dt); sv.run(dt, 1); ns++;
    if (R.t < 30 || me.fin !== null || ns % 120) continue;
    const rk = ranking(), im = rk.indexOf(me);
    for (const b of R.boats){ if (b.me || b.fin !== null || b.dnf) continue;
      out.n++; const s = distacco(b); if (s === null){ prev.delete(b); continue; } out.noti++;
      const sopra = rk.indexOf(b) < im, r = Math.round(s);
      if ((sopra && r <= -2) || (!sopra && r >= 2)){ out.ord++; if (out.casi.length < 3) out.casi.push({ t: +R.t.toFixed(0), b: b.name, sopra, dist: r, legMe: me.leg, legB: b.leg, pen: b.pen || 0,
        dMe: +Math.hypot(me.S.x - targetOf(me).x, me.S.y - targetOf(me).y).toFixed(0), dB: +Math.hypot(b.S.x - targetOf(b).x, b.S.y - targetOf(b).y).toFixed(0) }); }
      const p = prev.get(b); if (p !== undefined && (p >= 0) === (s >= 0) && Math.abs(s - p) > 5) out.sal++;
      prev.set(b, s);
      if ((b.pen || 0) > 0){ out.penIn++; if (s > 0 && s < b.pen) out.pen++; } }
  }
  window.__m = out;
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
                r = await pg.evaluate(CORSA, [k, s, 0]); await pg.close()
                casi = r.pop("casi")
                print("REG", s, k, json.dumps(r), flush=True)
                for c in casi: print("CASO", s, k, json.dumps(c), flush=True)
        print(json.dumps({"semi": f"{SEMI[0]}-{SEMI[-1]}", "regate": NK * len(SEMI), "lungo": LUNGO, "errori": len(errs), "primi_errori": errs[:3]}), flush=True)
        await br.close()
asyncio.run(main())
