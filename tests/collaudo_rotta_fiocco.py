# Rotta ottimale e layline della barca a due (F2.1, docs/PROPOSTA-FIOCCO-F2.md). Cinque regate intere col pilota (misura_rotta_fiocco.py) e due prove di layline.
#   F1 la rotta c'e', non e' piu' lenta della barca oltre l'1% e gira le boe dal lato giusto; F2 controprova: con la tabella della Deriva il tempo cambia di oltre l'1% in almeno 3 regate
#      (dal 20 dic 2026 su tutte le rotte calcolate, anche se la barca non arriva: contando solo le arrivate, 4 su 5, in Firefox scendeva a 2; su 120 regate 77 su 85, prima della 1.4.61 82 su 89)
#   F3 la layline disegnata usa la barca in gara: col Fiocco l'angolo e' quello della sua tabella, con la Deriva il suo, diversi con almeno un vento
#   F4 messa sulla layline a 150 m dalla boa, la barca a due col pilota di bolina passa entro 8 m (circa 3 gradi) dalla boa senza virare (6, 10 e 14 nodi, le due mure)
#   F5 nessun errore di pagina. Uso: python tests/collaudo_rotta_fiocco.py   (BROWSER=firefox)
import asyncio, os, pathlib, subprocess, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sperimentale/fiocco-f2"))
from misura_rotta_fiocco import leggi
ko = 0
def chk(ok, t):
    global ko; print(("OK   " if ok else "NO   ") + t, flush=True); ko += not ok
righe = []
for s, w, k in ((1, 6, 0), (2, 10, 2), (3, 14, 0), (4, 12, 2), (5, 8, 0)):
    o = subprocess.run([sys.executable, str(ROOT / "sperimentale/fiocco-f2/misura_rotta_fiocco.py"), "--semi", f"{s}-{s}", "--vento", str(w), "--k", str(k)], capture_output=True, text=True, env={**os.environ, "RADICE": os.environ.get("RADICE", str(ROOT))})
    if o.returncode: print(o.stderr[-800:]); sys.exit("ESITO: FALLITO (misura uscita con errore)")
    righe += o.stdout.splitlines()
X, A, r3, r4, r5 = leggi(righe); diversi = [x for x in X if x.get("der") and x.get("ott") and abs(x["der"] / x["ott"] - 1) > 0.01]
rotte = sum(x.get("ott") is not None for x in X); chk(len(A) >= 3 and rotte == 5 and not r3 and not r4, f"F1 rotte calcolate {rotte} su 5, arrivate {len(A)} (almeno 3), rotte lente o mancanti {len(r3)}, boe girate male {len(r4)}")
chk(len(diversi) >= 3, f"F2 con la tabella della Deriva il tempo cambia di oltre l'1% in {len(diversi)} regate (almeno 3)")
chk(not any(x["errori"] for x in X), "F5 regate senza errori di pagina")
LAY = """() => { const T = [6, 8, 10, 12, 14, 16], f = v => { S.fiocco = v; return T.map(k => { const w = { tws: k / 1.944, twd: 0 }, d = layDir(w); return [rotLay(w.tws), Math.abs(norm180(d[0] - 180)), Math.abs(norm180(d[1] - 180))]; }); };
  const atteso = P => T.map(k => { const i = P.tws.indexOf(k); let b = -1, a = 0; P.twa.forEach((t, j) => { if (t < 30 || t > 90) return; const c = t + P.lee[i][j], v = P.v[i][j] * Math.cos(c * D2R); if (v > b){ b = v; a = c; } }); return a; });
  const r = { fi: f(true), de: f(false), aFi: atteso(ROT_POL_F), aDe: atteso(ROT_POL) }; S.fiocco = undefined; return r; }"""
VAI = """([kn, mura]) => { const tws = kn / 1.944, s = { x: 0, y: 0, h: 0, u: 2, vl: 0, r: 0, fiocco: true }, c = { sheet: 0.2, tiller: 0, jib: 0.2 }, dt = 1 / 60; S.fiocco = true; const a = rotLay(tws), r = rotRiga(tws); S.fiocco = undefined;
  let prua = 45, m = -1; ROT_TWA.forEach((t, n) => { if (t <= 90){ const v = r[n][0] * Math.cos((t + r[n][1]) * D2R); if (v > m){ m = v; prua = t; } } });
  s.h = -mura * prua; let i = { awa: prua }, x0 = null, y0 = null, dmin = 1e9, giri = 0; const E = { twd: 0, tws }, sc = A => clamp((Math.max(BOAT.minBoom, A - 17) - BOAT.minBoom) / (BOAT.maxBoom - BOAT.minBoom), 0, 1);
  for (let t = 0; t < 200; t += dt){ c.tiller = clamp(norm180(s.h + mura * prua) / 25 + s.r * 0.03, -1, 1); i = passoBarca(s, c, E, dt); c.sheet = sc(Math.abs(i.awa)); c.jib = fioccoAuto(Math.abs(i.awa), s);
    if (t > 40){ if (x0 === null){ x0 = s.x + Math.sin(-mura * a * D2R) * 150; y0 = s.y - Math.cos(-mura * a * D2R) * 150; } dmin = Math.min(dmin, Math.hypot(s.x - x0, s.y - y0)); if (Math.sign(norm180(s.h)) !== -mura) giri++; } }
  return { a, prua, dmin, giri, heel: s.heel }; }"""
async def main():
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); pg = await b.new_page(viewport={"width": 1360, "height": 650}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto((pathlib.Path(os.environ.get("RADICE", ROOT)) / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(400)
        r = await pg.evaluate(LAY); pari = lambda x, y: all(abs(v - a) < 0.11 for q, a in zip(x, y) for v in q)
        chk(pari(r["fi"], r["aFi"]) and pari(r["de"], r["aDe"]) and any(abs(a - b) > 0.5 for a, b in zip(r["aFi"], r["aDe"])), f"F3 layline col Fiocco {[round(x[0], 1) for x in r['fi']]}, con la Deriva {[round(x[0], 1) for x in r['de']]} (6-16 nodi)")
        for kn in (6, 10, 14):
            for mura in (1, -1):
                v = await pg.evaluate(VAI, [kn, mura]); chk(v["dmin"] <= 8 and not v["giri"], f"F4 {kn} nodi, mure {'a dritta' if mura > 0 else 'a sinistra'}: layline {v['a']:.1f}°, prua {v['prua']}°, passa a {v['dmin']:.1f} m dalla boa (soglia 8)")
        chk(not errs, f"F5 errori di pagina {errs[:2]}"); await b.close()
asyncio.run(main()); print("ESITO:", "OK" if not ko else f"FALLITO ({ko})"); sys.exit(1 if ko else 0)
