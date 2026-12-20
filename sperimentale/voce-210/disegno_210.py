# Voce 210: quanto si risparmia a disegnare meno (Ale, 20 dic: «le animazioni dei marinai potrebbero essere tolte»). Solo disegno, la regata non cambia. Da lanciare DA SOLA.
# Cinque disegni dello stesso istante, alternati: oggi, oggi bis (controprova: deve dare zero), rivali senza marinai, senza le barche fuori schermo (margine 25 m, per le scie), tutte e due.
# Senza scheda video i tempi sono piu' alti che a schermo: contano le differenze in percentuale. Uso: python tests/freno.py 68 55 .venv-collaudi/bin/python sperimentale/voce-210/disegno_210.py
import asyncio, pathlib, shutil, statistics as st, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from copia import copia, linea
NOMI = ["oggi", "oggi bis", "senza marinai", "senza fuori schermo", "tutte e due"]
def prepara(n):
    d = copia(n, linea(n, "in proporzione"), 200)
    def c(f, a, b):
        s = (d / "js" / f).read_text(encoding="utf8"); assert s.count(a) == 1, (a, s.count(a)); (d / "js" / f).write_text(s.replace(a, b), encoding="utf8")
    c("disegno.js", "    const vel = velistaDi(S, -S.boomSide)", "    const senzaM = window.__noM && R && S !== R.boats[0].S; if (senzaM){ window.__tolti++; ctx.fill = ctx.stroke = () => {}; }\n    const vel = velistaDi(S, -S.boomSide)")
    c("disegno.js", "    if (S.fiocco) drawProdiere(vel, e, ch, lee * sinH);", "    if (S.fiocco) drawProdiere(vel, e, ch, lee * sinH);\n    if (senzaM){ delete ctx.fill; delete ctx.stroke; }")
    c("regate.js", "if (b.me) continue; drawWakeOf(b.wake, b.S.u);", "if (b.me) continue; if (window.__cull){ const [x, y] = toScreen(v, b.S.x, b.S.y), m = 25 * v.ppm; if (x < -m || y < -m || x > W + m || y > H + m) continue; } window.__fatte++; drawWakeOf(b.wake, b.S.u);")
    return d
JS = """([fio]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true; let s = 777; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const cd = document.getElementById('cdSel'); cd.value = '60'; cd.dispatchEvent(new Event('change')); allSel.sei = true; allSel.chi = []; allFio = fio; allen = allNuovo(); Object.assign(allen.regate[0], { tri: false, giri: false, tws: 10, wind: 45 }); openItem(["r", "a"]);
  const R = sv.R, g = document.getElementById("c").getContext("2d"), fine = () => g.getImageData(0, 0, 1, 1), T = [[], [], [], [], []], viste = []; window.__tolti = 0;
  for (const quando of [-20, -3, 20]){ while (R.t < quando){ sv.pilota(dt); sv.run(dt, 1); } for (let i = 0; i < 4; i++) sv.draw(dt); fine();
    for (let giro = 0; giro < 10; giro++) for (let k = 0; k < 5; k++){ const q = (k + giro) % 5; window.__noM = q === 2 || q === 4; window.__cull = q >= 3; window.__fatte = 0; const a = performance.now(); for (let i = 0; i < 4; i++) sv.draw(dt); fine(); T[q].push((performance.now() - a) / 4); if (q === 3 && !giro) viste.push(window.__fatte / 4); } }
  return { n: R.boats.length, T, viste, tolti: window.__tolti }; }"""
async def main():
    from playwright.async_api import async_playwright
    D = {n: prepara(n) for n in (12, 24)}
    async with async_playwright() as p:
        for nome in ("chromium", "firefox"):
            br = await getattr(p, nome).launch()
            for n in D:
                for fio in (False, True):
                    pg = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto((D[n] / "index.html").as_uri() + "#collaudo"); await pg.wait_for_function("window.__sv")
                    r = await pg.evaluate(JS, [fio]); await pg.close(); assert r["n"] == n and r["tolti"] > 0 and not errs, (r["n"], r["tolti"], errs); m = [st.median(t) for t in r["T"]]
                    print(f"{nome} {'fiocco' if fio else 'deriva'} {n} barche, rivali disegnati col taglio {r['viste']} su {n - 1}: " + "; ".join(f"{a} {x:.1f} ms" + ("" if not i else f" ({100 * (x / m[0] - 1):+.0f}%)") for i, (a, x) in enumerate(zip(NOMI, m))), flush=True)
            await br.close()
    for d in D.values(): shutil.rmtree(d)
asyncio.run(main())
