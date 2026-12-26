# Il fiocco si gonfia dalla parte giusta sui due bordi (1.4.83, oss. 206, trovato da Ale): con le vele a sinistra la pancia andava verso il vento.
#   P1 per 60, 90, 120 e 160 gradi dal vento, sui due bordi: la pancia del fiocco sta dalla stessa parte della pancia della randa (prodotto scalare delle due direzioni > 0) e il fiocco e' sottovento
#   P2 il disegno su un bordo e' lo specchio dell'altro, entro 1 cm; P3 controprova: con la riga della 1.4.82 P1 e P2 falliscono sulle vele a sinistra e basta
#   P4 a farfalla (160 gradi) la pancia va in avanti; a collo (45 gradi, tenuto dal lato del vento) va sottovento, verso l'albero; sui due bordi; controprova: con la 1.4.82 sbagliano
# Uso: [BROWSER=firefox] python tests/collaudo_pancia_fiocco.py [--foto file.png]
import asyncio, os, pathlib, shutil, sys, tempfile
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
GIUSTA, VECCHIA = "jn = [Math.cos(ja) * js * sp, -Math.sin(ja) * sp]", "jn = [Math.cos(ja) * js, -Math.sin(ja) * js]"
MISURA = """([twa, foto, modo]) => { document.getElementById("menu").hidden = true; document.getElementById("game").hidden = false; resize(); freeEnv.tws = 12; freeEnv.gusts = 0; freeEnv.twd = 0; opt.autoSheet = true; startFree(true);
  S.h = norm360(local.twd - twa); S.u = 2; S.boomSide = twa > 0 ? -1 : 1;
  for (let i = 0; i < 1500; i++){ S.h = norm360(local.twd - twa); S.r = 0; ctl.tiller = 0; simulate(1 / 60, null); simTime += 1 / 60; if (S.capsized) return { scuffia: true }; } S.heel = 0; S.farfallaOn = modo === 'farfalla'; if (modo === 'collo'){ S.collo = true; S.colloLato = -S.boomSide; S.jibAng = 25; S.jibSbatte = false; } else S.collo = false; if (modo === 'farfalla') S.jibAng = 90;
  const c = CanvasRenderingContext2D.prototype, q = c.quadraticCurveTo, m = c.moveTo, L = []; let p = null; c.moveTo = function(x, y){ p = [x, y]; return m.call(this, x, y); }; c.quadraticCurveTo = function(a, b, x, y){ L.push([p, [a, b], [x, y]]); p = [x, y]; return q.call(this, a, b, x, y); };
  try { drawBoat(); } finally { c.quadraticCurveTo = q; c.moveTo = m; } const pancia = l => [l[1][0] - (l[0][0] + l[2][0]) / 2, l[1][1] - (l[0][1] + l[2][1]) / 2], vic = (a, b) => a && Math.hypot(a[0] - b[0], a[1] - b[1]) < 0.02;
  const j = L.find(l => vic(l[0], [0, -2])), r = L.find(l => vic(l[0], [0, -0.95])); if (!j || !r) return { manca: [!!j, !!r] }; let img = null; if (foto){ zoomQ = 4; draw(1 / 60); const C = document.getElementById("c"); img = C.toDataURL(); }
  return { j: pancia(j), clew: j[2], r: pancia(r), lato: S.boomSide, jib: S.jibAng, img }; }"""
async def corri(b, dir, foto):
    out = {}
    for a, modo in ((60, ""), (90, ""), (120, ""), (160, ""), (160.5, "farfalla"), (45, "collo")):
        for s in (1, -1):
            g = await b.new_page(viewport={"width": 1000, "height": 650}); err = []; g.on("pageerror", lambda e: err.append(str(e))); await g.goto((dir / "index.html").as_uri() + "?prova#collaudo"); await g.wait_for_timeout(200)
            out[a * s] = await g.evaluate(MISURA, [a * s, foto, modo]); out[a * s]["err"] = err; await g.close()
    return out
def giudica(o):
    p1, p2 = [], []
    for k, x in o.items():
        if abs(k) in (45, 160.5): continue
        if "j" not in x or x["err"]: p1.append((k, x)); continue
        if x["j"][0] * x["r"][0] + x["j"][1] * x["r"][1] <= 0 or x["clew"][0] * x["lato"] <= 0: p1.append(k)
    for a in (60, 90, 120, 160):
        x, y = o[a], o[-a]
        if "j" not in x or "j" not in y or max(abs(x["j"][0] + y["j"][0]), abs(x["j"][1] - y["j"][1]), abs(x["clew"][0] + y["clew"][0]), abs(x["clew"][1] - y["clew"][1])) > 0.01: p2.append(a)
    return p1, p2
def speciali(o):
    # farfalla: pancia in avanti (y negativa: la prua e' in su); collo: bugna sopravento, pancia sottovento (dal lato del boma)
    f = [k for k in (160.5, -160.5) if "j" not in o[k] or o[k]["err"] or o[k]["j"][1] >= -0.02 or o[k]["clew"][0] * o[k]["lato"] >= 0]
    return f + [k for k in (45, -45) if "j" not in o[k] or o[k]["err"] or o[k]["j"][0] * o[k]["lato"] <= 0.02 or o[k]["clew"][0] * o[k]["lato"] >= 0]
async def main():
    src = (ROOT / "js/disegno.js").read_text(); assert src.count(GIUSTA) == 1, "la riga e' cambiata: aggiornare il collaudo"
    foto = "--foto" in sys.argv; ok = True
    with tempfile.TemporaryDirectory() as t:
        v = pathlib.Path(t); shutil.copy(ROOT / "index.html", v); shutil.copytree(ROOT / "js", v / "js"); (v / "js/disegno.js").write_text(src.replace(GIUSTA, VECCHIA))
        async with async_playwright() as p:
            b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); nuovo, vecchio = await asyncio.gather(corri(b, ROOT, foto), corri(b, v, foto))
            p1, p2 = giudica(nuovo); q1, q2 = giudica(vecchio); print("P1 pancia dalla parte della randa e sottovento:", "OK, 8 casi" if not p1 else f"FALLISCE {p1}"); print("P2 i due bordi sono lo specchio:", "OK, 4 andature" if not p2 else f"FALLISCE {p2}")
            sinistra = [k for k, x in vecchio.items() if x.get("lato") == -1]; contro = bool(q1) and bool(q2) and all(k in sinistra for k in q1); print("P3 controprova con la 1.4.82:", f"OK, sbagliati {q1}, specchio rotto {q2}" if contro else f"FALLISCE {q1} {q2}")
            s1, s2 = speciali(nuovo), speciali(vecchio); print("P4 a farfalla e a collo:", "OK, 4 casi" if not s1 else f"FALLISCE {s1} { {k: nuovo[k] for k in s1} }"[:600]); print("P4 controprova con la 1.4.82:", f"OK, sbagliati {s2}" if s2 else "FALLISCE")
            ok = not p1 and not p2 and contro and not s1 and bool(s2)
            if foto:
                g = await b.new_page(viewport={"width": 1240, "height": 900}); h = "<style>body{margin:8px;font:600 18px sans-serif}td{text-align:center}div{width:290px;height:380px;overflow:hidden;position:relative}img{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)}</style><table>"
                for nome, o in (("PRIMA", vecchio), ("ORA", nuovo)): h += "<tr>" + "".join(f"<td>{nome}, vele a {'sinistra' if o[k]['lato'] < 0 else 'destra'}, {abs(k)} gradi<div><img src='{o[k]['img']}'></div></td>" for k in (160, -160, 45, -45)) + "</tr>"
                await g.set_content(h); await g.screenshot(path=sys.argv[sys.argv.index("--foto") + 1])
            await b.close()
    print("ESITO:", "OK" if ok else "FALLISCE"); sys.exit(0 if ok else 1)
asyncio.run(main())
