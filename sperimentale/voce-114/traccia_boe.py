# Voce 114, boe (19 dic 2026): ricostruisce scene alla boa di una regata di misura_boe_114.py (stesso seme, stessa regata). Ogni secondo, fra T-PRIMA e T+DOPO, per le barche entro 60 m
# dalla boa: posizione rispetto alla boa, prua, velocita', tratto, mure, a chi cede, decisione della coppia (R.copB), se rallenta (frB).   Uso: RADICE=copia traccia_boe.py SEME:K:T [...] [--prima 25] [--dopo 8]
import asyncio, json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; GIOCO = pathlib.Path(os.environ.get("RADICE", ROOT)).resolve()
arg = lambda n, d: float(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else d
PRIMA, DOPO = arg("--prima", 25), arg("--dopo", 8); SC = [q.split(":") for q in sys.argv[1:] if ":" in q]
av = sys.argv; sys.argv = [av[0], "--semi", "1-1", "--lungo"]
A = {"__file__": str(ROOT / "sperimentale/voce-114/misura_boe_114.py")}; exec((ROOT / "sperimentale/voce-114/misura_boe_114.py").read_text().split("\nasync def main")[0], A); sys.argv = av
P = "sv.pilota(dt); sv.run(dt, 1); acc += dt; ns++;"; assert A["CORSA"].count(P) == 1
REG = """ if (ns % 60 === 0 && R.t >= window.__T0 && R.t <= window.__T1){ (window.__tr = window.__tr || []).push({ t: +R.t.toFixed(0), twd: Math.round(sv.envTwd ? sv.envTwd() : 0), cop: Object.entries(R.copB || {}).map(([k, c]) => k + (c.dietro ? 'D' : 'd') + R.boats.indexOf(c.cede)), b: R.boats.map((b, i) => { const m = M[Math.min(Math.max(b.leg, 1), M.length) - 1]; return [i, Math.round(b.S.x - m.x), Math.round(m.y - b.S.y), Math.round(b.S.h), +b.S.u.toFixed(1), b.leg, tackOf(b) > 0 ? 'dr' : 'sn', b.cedeA ? R.boats.indexOf(b.cedeA) : '-', b.frB ? 'F' : '', b.virando ? 'V' : '']; }) }); }"""
C = A["CORSA"].replace(P, P + REG)
async def main():
    async with A["async_playwright"]() as p:
        br = await p.chromium.launch()
        for s, k, T in SC:
            pg = await br.new_page(viewport={"width": 1360, "height": 650}); await pg.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
            await pg.evaluate("([a, b]) => { __sv.lungo = true; window.__T0 = a; window.__T1 = b; }", [float(T) - PRIMA, float(T) + DOPO]); await pg.evaluate(C, [int(k), int(s), 0])
            print(f"== {s} k{k} t{T}   (barca: est, nord dalla boa, prua, m/s, tratto, mure, cede a, F rallenta, V vira)")
            for q in await pg.evaluate("window.__tr || []"): print(q["t"], "v" + str(q["twd"]), ",".join(q["cop"]), " | ".join(f"{b[0]}: {b[1]},{b[2]} h{b[3]} {b[4]} L{b[5]}{b[6]} >{b[7]}{b[8]}{b[9]}" for b in q["b"] if abs(b[1]) + abs(b[2]) < 80))
            await pg.close()
        await br.close()
asyncio.run(main())
