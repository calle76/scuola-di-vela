# Voce 211: segue un rivale alla partenza, un secondo per volta: posizione nel vento, velocita', angolo, stato, rotta voluta prima e dopo largo211. Uso: RADICE=copia traccia_211.py seme nodi barca rivale [da] [a]
import asyncio, os, pathlib, sys
Q = pathlib.Path(__file__).resolve().parent; A = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path.insert(0, str(Q.parent / "fiocco-f2")); import misura_rivali_fiocco as M
da, a = (float(A[4]), float(A[5])) if len(A) > 5 else (-20, 100)
C = M.CORSA.replace("R.t < 2400", f"R.t < {a}").replace("TMAX", str(a))
for x, y in (("allSel.sei = sei;", "allSel.sei = true; allSel.n = '6'; allSel.guida = 'oggi';"), ("let passi = 0, via = null;", "const TR = []; let U = -1e9; let passi = 0, via = null;"),
    ("riv.forEach((b, i) => { const q = st[i];", "{ const b = R.boats[IDX], s = b.S; if (R.t >= DA && R.t - U >= 1){ U = R.t; const [x, y] = toWF(s.x, s.y), w = sv.windAt(s.x, s.y); TR.push([R.t.toFixed(0), x.toFixed(1), y.toFixed(1), (s.u * 1.944).toFixed(1), Math.round(norm180(w.twd - s.h)), b.st114, 'lato ' + b.side, 'leg ' + b.leg, b.ocs ? 'FUORI' : '', b.cedeA ? 'cede' : '', 'n211 ' + (b.n211 || 0), b.abbrivio ? 'abbrivio' : ''].join(' ')); } } riv.forEach((b, i) => { const q = st[i];".replace("IDX", A[3]).replace("DA", str(da))),
    ("return { n: riv.length,", "return { tr: TR, n: riv.length,")):
    assert C.count(x) == 1, x; C = C.replace(x, y)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); q = await b.new_page(viewport={"width": 1360, "height": 650}); await q.goto((pathlib.Path(os.environ.get("RADICE", Q.parents[1])) / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
        r = await q.evaluate(C, [int(A[0]), int(A[1]), A[2] == "fiocco", False, False, True, False]); print("\n".join(r["tr"])); await b.close()
asyncio.run(main())
