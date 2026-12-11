# Voce 171: cambio del vento (G1, G5) in regate lunghe, un punto fisso; una riga JSON per seme (10 nodi, con g_leggero 8). Uso: --semi A-B
import asyncio, json, math, pathlib, statistics as st, sys
from playwright.async_api import async_playwright
Q = pathlib.Path(__file__).resolve().parent; ROOT = Q.parents[1]
JS = """([seme, tws]) => { const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme * 7 + 1);
  sv.lungo = true; sv.fast(0); sel('aiLevel', 'principianti'); sel('cdSel', '60'); window.confirm = () => true; semina(); sv.torApri(); document.getElementById('torGo').click();
  const T = sv.tor; T.ris.length = 0; if (tws) T.regate[0] = { tws, wind: (seme % 8) * 45 }; semina(); sv.simTime = 0; sv.openItem(['r', 't']); const R = sv.R, dt = 1 / 60, out = [];
  while (R.t < 0){ sv.pilota(dt); sv.run(dt, 1); }
  const m = R.marks[0], px = (R.pin.x + R.cb.x + 2 * m.x) / 4, py = (R.pin.y + R.cb.y + 2 * m.y) / 4; /* a meta' fra linea e prima boa */
  for (let n = 0; n < 36000; n++){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); if (n % 60 === 0){ const w = sv.windAt(px, py); out.push([w.tws, w.twd]); } }
  return { s: out, g: typeof giornata === 'undefined' ? '' : giornata, t: R.brief }; }"""
def unwrap(d):
    o = [d[0]]
    for x in d[1:]: o.append(o[-1] + (x - o[-1] + 180) % 360 - 180)
    return o
def blocchi(v, n): return [sum(v[i:i + n]) / n for i in range(0, len(v) - n + 1, n)]
def misure(S):
    v = [x[0] for x in S]; d = unwrap([x[1] for x in S]); m = st.mean(v); v10, v30, d30, d10 = blocchi(v, 10), blocchi(v, 30), blocchi(d, 30), blocchi(d, 10)
    s60 = [abs(d10[i + 6] - d10[i]) for i in range(len(d10) - 6)]
    return {"nodi medi": m * 1.944, "forza, scarto % (1 s)": 100 * st.pstdev(v) / m, "forza, scarto % (30 s)": 100 * st.pstdev(v30) / m, "raffica piu' forte 10 s / media": max(v10) / m, "calo piu' basso 10 s / media": min(v10) / m,
            "direzione, scarto gradi (1 s)": st.pstdev(d), "direzione, scarto gradi (30 s)": st.pstdev(d30), "direzione, da minimo a massimo (30 s)": max(d30) - min(d30), "cambio tipico in 60 s, gradi": st.median(s60)}
async def main():
    a, z = (int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for s in range(a, z + 1):
            q = await b.new_page(); errs = []; q.on("pageerror", lambda e: errs.append(str(e))); await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
            r = await q.evaluate(JS, [s, 0 if "--suo" in sys.argv else 10]); await q.close()
            print(json.dumps({"seme": s, "g": r["g"], "n": len(r["s"]), "t": r["t"][:330] if s % 10 == 1 else "", "errori": errs[:2], **misure(r["s"])}, ensure_ascii=False), flush=True)
        await b.close()
asyncio.run(main())
