# Voce 171, prima misura (11 dic 2026): il vento del gioco (regate lunghe del torneo) contro vento vero misurato ogni secondo.
# Dati: canet.json, anemometro di riferimento (vitREF m/s, dirREF gradi) da C. René, «All wind data from the field measurements at Canet-en-Roussillon», Zenodo 15422609, CC BY 4.0
#   (12 serie da 10 minuti, due giornate, date nei fogli; onshore = dal mare, offshore = da terra). Quota e posto dell'anemometro non scritti nella scheda: limite dichiarato.
# Regola scritta prima di misurare: per ogni misura, il gioco «somiglia» se la sua mediana sta fra il minimo e il massimo delle 6 serie dal mare; quelle da terra sono solo riportate.
# Uso: python sperimentale/vento-171/confronta.py [regate=30]
import asyncio, json, math, pathlib, statistics as st, sys
from playwright.async_api import async_playwright
Q = pathlib.Path(__file__).resolve().parent; ROOT = Q.parents[1]; N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
JS = """([seme, tws]) => { const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme * 7 + 1);
  sv.lungo = true; sv.fast(0); sel('aiLevel', 'principianti'); sel('cdSel', '60'); window.confirm = () => true; semina(); sv.torApri(); document.getElementById('torGo').click();
  const T = sv.tor; T.ris.length = 0; T.regate[0] = { tws, wind: (seme % 8) * 45 }; semina(); sv.simTime = 0; sv.openItem(['r', 't']); const R = sv.R, dt = 1 / 60, out = [];
  while (R.t < 0){ sv.pilota(dt); sv.run(dt, 1); }
  const m = R.marks[0], px = (R.pin.x + R.cb.x + 2 * m.x) / 4, py = (R.pin.y + R.cb.y + 2 * m.y) / 4; /* a meta' fra linea e prima boa */
  for (let n = 0; n < 36000; n++){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); if (n % 60 === 0){ const w = sv.windAt(px, py); out.push([w.tws, w.twd]); } }
  return { s: out, tws: out[0] }; }"""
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
    C = json.loads((Q / "canet.json").read_text()); M = {k: misure(v) for k, v in C.items()}; G = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for tws in (10, 16):
            for s in range(71001, 71001 + N):
                q = await b.new_page(); errs = []; q.on("pageerror", lambda e: errs.append(str(e))); await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                r = await q.evaluate(JS, [s, tws]); await q.close(); assert not errs, errs; assert len(r["s"]) == 600
                G.setdefault(tws, []).append(misure(r["s"]))
        await b.close()
    mare = [m for k, m in M.items() if k.startswith("onshore")]; terra = [m for k, m in M.items() if k.startswith("offshore")]
    print(f"gioco: {N} regate a 10 e {N} a 16 nodi; vero: {len(mare)} serie dal mare, {len(terra)} da terra")
    for k in mare[0]:
        f = lambda L: f"{min(x[k] for x in L):.2f} / {st.median(x[k] for x in L):.2f} / {max(x[k] for x in L):.2f}"
        si = lambda t: "si'" if min(x[k] for x in mare) <= st.median(x[k] for x in G[t]) <= max(x[k] for x in mare) else "NO"
        print(f"{k}: mare {f(mare)} | terra {f(terra)} | gioco 10 nodi {f(G[10])} {si(10)} | gioco 16 nodi {f(G[16])} {si(16)}", flush=True)
asyncio.run(main())
