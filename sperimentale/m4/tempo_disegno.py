# Voce M4: perche' il tempo del fotogramma di collaudo_velista (M4) salta da +0,0 a +3/+5 ms. Stessa pagina e stessi 60 blocchi da 20 disegni; "prima" = v194(false), "adesso" = v194(true).
# Casi: com'e'; finto (il disegno nuovo in tutti e due i posti: deve dare 0); svuotato (a fine blocco si legge un pixel, cosi' ogni blocco paga i propri comandi). Uso: .venv-collaudi/bin/python tempo_disegno.py [giri]
import asyncio, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tests"); sys.path.insert(0, R)
import types
F = os.path.join(R, "collaudo_velista.py"); cv = types.SimpleNamespace(); d = {"__file__": F}; exec(open(F, encoding="utf8").read().split("async def main")[0], d); cv.SEME, cv.APRI, cv.BASE = d["SEME"], d["APRI"], d["BASE"]  # solo le costanti: importarlo lo farebbe partire
from playwright.async_api import async_playwright
T = """([finto, svuota]) => { const sv = __sv, dt = 1 / 60, t = [[], []], g = document.getElementById("c").getContext("2d"); for (let i = 0; i < 1200; i++){ sv.pilota(dt); sv.run(dt, 1); sv.draw(dt); }
  if (svuota) g.getImageData(0, 0, 1, 1);
  for (let b = 0; b < 60; b++) for (const a of b % 2 ? [0, 1] : [1, 0]){ sv.v194(finto || !!a); const t0 = performance.now(); for (let i = 0; i < 20; i++) sv.draw(dt); if (svuota) g.getImageData(0, 0, 1, 1); t[a].push((performance.now() - t0) / 20); sv.run(dt, 1); }
  sv.v194(true); const q = (a, k) => [...a].sort((x, y) => x - y)[Math.floor(a.length * k)], m = a => a.reduce((x, y) => x + y, 0) / a.length;
  return t.map(a => [q(a, .1), q(a, .5), q(a, .9), m(a)]); }"""
async def main():
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for giro in range(int(sys.argv[1]) if len(sys.argv) > 1 else 5):
            for nome, f, s in (("com'e'", False, False), ("finto", True, False), ("svuotato", False, True), ("finto e svuotato", True, True)):
                pg = await b.new_page(viewport={"width": 1360, "height": 650}); await pg.add_init_script(cv.SEME); await pg.goto(cv.BASE + "#collaudo"); await pg.wait_for_function("window.__sv"); await pg.evaluate(cv.APRI, [1, 0])
                z = await pg.evaluate(T, [f, s]); await pg.close()
                print(f"{giro + 1} {nome:17s} prima mediana {z[0][1]:.2f} (10-90%: {z[0][0]:.2f}-{z[0][2]:.2f}, media {z[0][3]:.2f}) | adesso {z[1][1]:.2f} ({z[1][0]:.2f}-{z[1][2]:.2f}, media {z[1][3]:.2f}) | mediana {z[1][1] - z[0][1]:+.2f}, media {z[1][3] - z[0][3]:+.2f}", flush=True)
        await b.close()
asyncio.run(main())
