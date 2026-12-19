# F2.2: cosa fanno i rivali nell'ultimo minuto prima del via, secondo per secondo. Uso: python traccia_via.py SEME VENTO deriva|fiocco [RIVALE] ; senza RIVALE solo le posizioni al via
import asyncio, sys, pathlib
sys.argv, A = [sys.argv[0]], sys.argv[1:]
G = {"__file__": str(pathlib.Path(__file__).resolve().parent / "misura_rivali_fiocco.py"), "__name__": "x"}; exec(open(G["__file__"]).read(), G)
C = G["CORSA"]; a, z = C.index("  const t0 = performance.now()"), len(C)
JS = C[:a] + """  const O = []; let p = 0; while (R.t < 1){ sv.pilota(dt); sv.run(dt, 1); if (p++ % 60 === 0) O.push([+R.t.toFixed(0), ...riv.map(b => { const [x, y] = toWF(b.S.x, b.S.y); return [b.st114 + (b.goStart ? '*' : ''), +x.toFixed(0), +y.toFixed(1), Math.round(norm180(sv.windAt(b.S.x, b.S.y).twd - b.S.h)), +(b.S.u * 1.944).toFixed(1), +b.ctl.sheet.toFixed(2), b.S.fiocco ? +b.ctl.jib.toFixed(2) : 0, b.cedeA ? 'cede' : '', b.S.capsized ? 'SCUFFIA' : ''].join(' '); })]); } return O; }"""
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch(); q = await br.new_page(viewport={"width": 1360, "height": 650}); await q.goto((G["GIOCO"] / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
        for r in await q.evaluate(JS, [int(A[0]), int(A[1]), A[2] == "fiocco", False, False, False, False]):
            if r[0] >= -50: print(r[0], " | ".join([r[int(A[3])]] if len(A) > 3 else r[1:]))
        await br.close()
asyncio.run(main())
