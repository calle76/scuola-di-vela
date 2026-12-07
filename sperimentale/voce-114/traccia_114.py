# Voce 114 (7 dic 2026): ricostruisce uno zig-zag di una regata di misura_114.py. Rigioca la stessa regata (stesso seme, stessa regata k, configurazione m4 --lungo)
# e registra ogni 0,5 s, fra T-20 e T+5 s, posizione, prua, velocità, tratto e stato della guida di tutte le barche, più le boe e il vento.
# Va lanciato con la sonda applicata (sperimentale/voce-114/s3.patch), che non cambia la regata (identica al bit).
# Uso: python3 sperimentale/voce-114/traccia_114.py SEME K T [BARCA]  -> stampa una riga JSON (righe «TR»), una per istante
import asyncio, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
s, k, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
src = (ROOT / "sperimentale" / "voce-114" / "misura_114.py").read_text().split("\nasync def main")[0]
sys.argv = [sys.argv[0], "--semi", f"{s}-{s}", "--conf", "m4", "--lungo"]
A = {"__file__": str(ROOT / "sperimentale" / "voce-114" / "misura_114.py")}; exec(src, A)
REG = ("if (R.t >= " + str(T - 20) + " && R.t <= " + str(T + 5) + " && Math.round((R.t + R.cd) * 60) % 30 === 0) (window.__tr = window.__tr || []).push({ t: +R.t.toFixed(2), twd: +sv.envTwd().toFixed(1), "
       "b: R.boats.map(b => [b.name, +b.S.x.toFixed(1), +b.S.y.toFixed(1), Math.round(b.S.h), +b.S.u.toFixed(2), b.leg, b.cedeA ? b.cedeA.name : null, b.m114 ? [Math.round(b.m114[0]), Math.round(b.m114[1]), Math.round(b.m114[2]), b.m114[3], b.m114[5]] : null, b.sc114 == null ? null : b.sc114, b.virando ? 1 : 0, b.fin !== null ? 1 : 0, b.goStart ? 1 : 0, b.st114 || null, b.ocs ? 1 : 0, b.preDesired == null ? null : Math.round(b.preDesired)]) });")
CORSA = A["CORSA"]
P = "sv.pilota(dt); sv.run(dt, 1);"
assert CORSA.count(P) == 1, CORSA.count(P)
CORSA = CORSA.replace(P, P + " " + REG).replace("return { finP:", "return { tr: window.__tr || [], mk: R.marks.map(m => [+m.x.toFixed(1), +m.y.toFixed(1)]), finP:")

async def main():
    async with A["async_playwright"]() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
        await pg.evaluate("v => { __sv.lungo = v; }", True); await pg.evaluate("() => { " + A["imposta"]("m4") + " }")
        r = await pg.evaluate(CORSA, [k, s, 0]); await br.close()
        print("MK", json.dumps(r["mk"]))
        for q in r["tr"]: print("TR", json.dumps(q))
        print("ZR", json.dumps(r["zr"])); print("ERR", errs)
asyncio.run(main())
