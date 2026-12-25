# V2: rifa' una regata del giro (stesso seme) e segue i rivali che sbagliano la boa: posizione rispetto alla boa (assi del vento), prua dal vento, velocita', stato. Uso: RADICE=copia boa_bloccata.py seme vento [deriva] [giri]
import asyncio, json, pathlib, sys
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI.parent / "fiocco-f2")); s, w = int(sys.argv[1]), int(sys.argv[2]); FIO, GIRI = "deriva" not in sys.argv, "giri" in sys.argv; sys.argv = sys.argv[:1] + ["--sei", "--senza-rotta"]; import misura_rivali_fiocco as M
def c(a, b): assert M.CORSA.count(a) == 1, a; M.CORSA = M.CORSA.replace(a, b)
c("let passi = 0, via = null;", "const TR = riv.map(() => []), EV = []; let passi = 0, via = null;")
c("riv.forEach((b, i) => { const q = st[i];", """if (passi % 60 === 0) riv.forEach((b, i) => { if (b.fin !== null || b.dnf || R.t < 0) return; const e = sv.windAt(b.S.x, b.S.y), p = toWF(b.S.x, b.S.y), t = targetOf(b); TR[i].push([+R.t.toFixed(0), b.leg, +p[0].toFixed(0), +p[1].toFixed(0), Math.round(norm180(e.twd - b.S.h)), +(b.S.u * 1.944).toFixed(1), +(e.tws * 1.944).toFixed(0), Math.round(b.S.heel), b.st114 || 0, b.virando ? 1 : 0, b.S.capsized ? 1 : 0, b.wrongMarks || 0, Array.isArray(t) ? t.slice(0, 2).map(v => typeof v === 'number' ? +v.toFixed(0) : v) : 0]); });
    riv.forEach((b, i) => { const q = st[i];""")
c("return { n: riv.length,", "return { TR, chi: riv.map(b => [b.liv, b.wrongMarks || 0, b.ai && +b.ai.up.toFixed(1), b.ai && +b.ai.trim.toFixed(1), b.fin]), n: riv.length,")
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch(); q = await br.new_page(viewport={"width": 1360, "height": 650}); await q.goto((M.GIOCO / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
        r = await q.evaluate(M.CORSA, [s, w, FIO, False, GIRI, True, False]); await br.close()
        print("arrivi", r["fin"], "boe sbagliate", r["boeMale"], "chi [livello, sbagliate, up, trim, arrivo]", r["chi"])
        for i, x in enumerate(r["chi"]):
            if x[1] < 2: continue
            T = r["TR"][i]; k = next(j for j, t in enumerate(T) if t[11]); print("rivale", i + 1, "[t, lato, x, y, vento-prua, nodi, vento, sbandamento, stato, vira, scuffia, sbagliate, bersaglio]")
            for t in T[max(0, k - 50):k + 90:3]: print("  ", t)
asyncio.run(main())
