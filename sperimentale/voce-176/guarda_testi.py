# Voce 176 A (12 dic 2026, punto 4 del revisore): in una regata lunga a bastone del torneo col pilota, i testi della boa di disimpegno:
# testo prima della regata, avvisi del giro, pannello, nomi dei lati in «dove hai perso»; foto a 1360x650 quando si va verso la 1a.
# Uso: python sperimentale/voce-176/guarda_testi.py [seme]      (BROWSER=firefox)
import asyncio, json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A_ = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A_)
C = A_["CORSA"]
w = "while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); }"
assert w in C
C = C.replace(w, """const testi = { intro: R.brief, boe: R.marks.length, dis: !!R.dis, toast: [], pannello: new Set() };
  let fatto = false;
  while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1);
    const t = sv.toast; if (t && !testi.toast.includes(t)) testi.toast.push(t);
    for (const b of R.boats) testi.pannello.add(legName(b));
    if (!fatto && R.boats[0].leg === 2){ fatto = true; sv.frame(1 / 60); testi.freccia = frNome(); break; } }""")
C = C.replace("return { fin: R.boats[0].fin };", "testi.pannello = [...testi.pannello]; return testi;")
async def main(seme):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        q = await b.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
        await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); await q.evaluate("() => { __sv.lungo = true; }")
        r = await q.evaluate(C, [0, seme, 0])
        await q.screenshot(path=str(ROOT / "sperimentale" / "voce-176" / f"foto-{seme}.png"))
        dove = await q.evaluate("() => document.getElementById('panel') ? document.getElementById('panel').scrollHeight + ' ' + document.getElementById('panel').clientHeight : null")
        print(json.dumps({**r, "pannello_altezza": dove, "errori": errs[:3]}, ensure_ascii=False, indent=1))
        await b.close()
asyncio.run(main(int(sys.argv[1]) if len(sys.argv) > 1 else 4))
