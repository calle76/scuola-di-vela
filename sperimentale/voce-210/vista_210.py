# Voce 210, misura E: pannello (V1), colori (V2), nomi coperti (V3), con 6, 8, 10, 12 barche e linea in proporzione.
# Uso: python sperimentale/voce-210/vista_210.py      (foto in tests/output/v210_*.png)
import asyncio, itertools, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from copia import ROOT, copia, linea, NUOVI
def lab(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)); f = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4; r, g, b = f(r), f(g), f(b)
    X, Y, Z = (.4124 * r + .3576 * g + .1805 * b) / .9505, .2126 * r + .7152 * g + .0722 * b, (.0193 * r + .1192 * g + .9505 * b) / 1.089; q = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    return 116 * q(Y) - 16, 500 * (q(X) - q(Y)), 200 * (q(Y) - q(Z))
def colori():
    oggi = re.findall(r'name: "(Rossa|Verde|Blu|Viola|Grigia)".*?sailor: "(#\w+)"', (ROOT / "js/regate.js").read_text()); assert len(oggi) == 5; tutti = oggi + [(a, z) for a, _, z in NUOVI]
    d = lambda L: sorted((sum((x - y) ** 2 for x, y in zip(lab(a[1]), lab(b[1]))) ** .5, a[0], b[0]) for a, b in itertools.combinations(L, 2)); m = d(oggi)[0]
    print(f"V2 oggi la coppia piu' simile: {m[1]}-{m[2]} {m[0]:.0f}")
    for n in (7, 9, 11): q = d(tutti[:n])[0]; print(f"V2 {n + 1} barche: {q[1]}-{q[2]} {q[0]:.0f}  {'passa' if q[0] >= m[0] else 'NON PASSA'}")
JS = """() => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true; let s = 210; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const cd = document.getElementById('cdSel'); cd.value = '60'; cd.dispatchEvent(new Event('change')); allSel.sei = true; allSel.chi = []; allFio = false; allen = allNuovo(); Object.assign(allen.regate[0], { tri: false, giri: false, tws: 10, wind: 45 }); openItem(["r", "a"]);
  const R = sv.R, e = { via: [0, 0], dopo: [0, 0] }; let k = 0;
  while (R.t < 120){ sv.pilota(dt); sv.run(dt, 1); if (++k % 30 === 0){ sv.draw(dt); const v = view(), sc = R.boats.map(b => hullWorld(b.S).map(([x, y]) => toScreen(v, x, y)));
      R.boats.forEach((b, i) => { if (b.me || !b.etq) return; const [x, y] = toScreen(v, b.S.x, b.S.y); if (x < 0 || y < 0 || x > W || y > H) return; const w = (b.etich || b.name).length * 7.5 + 10, g = 40, yy = b.etq.su ? y - g - 18 : y + g, z = e[R.t < 10 ? 'via' : 'dopo']; z[1]++; if (sc.some((P, j) => j !== i && rettTocca(x - w / 2, yy, w, 18, P))) z[0]++; }); } }
  R.boats.forEach((b, i) => { b.pp = i % 3 ? 1 : 2; }); panel(); racePanel(); return e; }"""
PH = "() => { const p = document.querySelector('.panel'); return [p.scrollHeight - p.clientHeight, document.documentElement.scrollHeight - innerHeight, document.querySelectorAll('#standings li').length]; }"
async def main():
    from playwright.async_api import async_playwright
    colori(); D = {n: copia(n, linea(n, "in proporzione")) for n in (6, 8, 10, 12)}; out = ROOT / "tests/output"; out.mkdir(exist_ok=True)
    async with async_playwright() as p:
        for nome in ("chromium", "firefox"):
            br = await getattr(p, nome).launch()
            for n, d in D.items():
                q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e))); await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(400); await q.evaluate("document.fonts.ready")
                await q.evaluate("() => { allSel.sei = true; allApri(); }"); dl = await q.evaluate("() => { const r = document.getElementById('torDlg'), b = document.getElementById('torBody'); return Math.max(r.scrollHeight - r.clientHeight, b.scrollHeight - b.clientHeight); }"); await q.evaluate("() => document.getElementById('torDlg').close()")
                e = await q.evaluate(JS); h = await q.evaluate(PH); assert h[2] == n, h; await q.screenshot(path=str(out / f"v210_{nome}_{n}.png"))
                print(f"{nome} {n} barche: V1 pannello {h[0]} px di eccesso, pagina {h[1]}, riquadro dell'allenamento {dl}; V3 scritte sopra uno scafo: alla partenza {e['via'][0]} su {e['via'][1]} ({100 * e['via'][0] / max(1, e['via'][1]):.0f}%), dopo {e['dopo'][0]} su {e['dopo'][1]} ({100 * e['dopo'][0] / max(1, e['dopo'][1]):.0f}%); errori {errs[:2]}", flush=True); await q.close()
            await br.close()
    for d in D.values(): shutil.rmtree(d)
asyncio.run(main())
