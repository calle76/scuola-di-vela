# La farfalla che passa (voce 227, docs/PROPOSTA-VOCE-228.md): solo disegno, 2 secondi, e la barca non deve cambiare.
#   A1 col tasto F si apre e si richiude in 2 s (+-0,1), la bugna finisce dall'altro lato e non salta mai (al piu' 25 cm fra due fotogrammi), sui due bordi
#   A2 F ripremuto a meta' torna indietro senza salti, in circa lo stesso tempo; A3 un bordo e' lo specchio dell'altro, entro 1 cm
#   A4 in pausa (tempo fermo) resta dov'e'; A5 la barca e' identica al bit con e senza animazione
#   A6 nella moviola vera di una regata: a farfalla fatta e' tutta aperta, il passaggio dura 2 s, un salto del cursore non la fa scattare
#   Controprova: senza l'animazione A1 trova il salto; con l'orologio del gioco nella moviola A6 fallisce
# Uso: [BROWSER=firefox] [RADICE=copia del gioco] python tests/collaudo_farfalla_animata.py
import asyncio, os, pathlib, shutil, sys, tempfile
from playwright.async_api import async_playwright
ROOT = pathlib.Path(os.environ.get("RADICE", pathlib.Path(__file__).resolve().parent.parent))
CHIAMA, OROLOGIO = "const fa = passaFarfalla(t, bs)", "if (riv.on) t = rivT0() + riv.pos;"
COMUNE = """const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  const bugna = () => { const c = CanvasRenderingContext2D.prototype, q = c.quadraticCurveTo, m = c.moveTo; let p = null, o = null; c.moveTo = function(x, y){ p = [x, y]; return m.call(this, x, y); };
    c.quadraticCurveTo = function(a, b, x, y){ if (!o && p && p[0] === 0 && p[1] === -2) o = [x, y]; p = [x, y]; return q.call(this, a, b, x, y); }; try { drawBoat(); } finally { c.quadraticCurveTo = q; c.moveTo = m; } return o; };
  const salto = L => Math.max(...L.slice(1).map((p, i) => Math.hypot(p[0] - L[i][0], p[1] - L[i][1])));
"""
LIBERA = "([bordo, premi]) => { " + COMUNE + """__sv.fast(0); semina(227); document.getElementById("menu").hidden = true; document.getElementById("game").hidden = false; resize(); freeEnv.tws = 10; freeEnv.gusts = 0; freeEnv.twd = 0; opt.autoSheet = true; startFree(true);
  S.boomSide = -bordo; const L = [], B = [], fatti = [];
  const passo = () => { S.h = norm360(local.twd - bordo * 172); S.r = 0; ctl.tiller = 0; simulate(1 / 60, null); simTime += 1 / 60; const p = bugna(); B.push([S.x, S.y, S.h, S.u, S.heel, S.hike].join()); return p; };
  for (let i = 0; i < 1200; i++) passo();
  for (let i = 0; i < 420; i++){ if (premi.includes(i)) dispatchEvent(new KeyboardEvent("keydown", { key: "f" })); L.push(passo()); fatti.push([S.farfV, S.farfallaOn]); }
  const f0 = S.farfV; S.farfalla = !S.farfalla; for (let i = 0; i < 30; i++) passo(); const f1 = S.farfV; for (let i = 0; i < 60; i++) bugna(); const f2 = S.farfV;
  const tempi = premi.map((a, k) => { const on = fatti[Math.min(a + 5, 419)][1] ? 1 : 0; let i = a; while (i < 420 && fatti[i][0] !== on) i++; return i < 420 ? (i - a) / 60 : null; });
  return { L, B, tempi, salto: salto(L), lato: S.boomSide, inizio: L[0], aperta: L[premi.length ? premi[0] + 125 : 0], fine: L[419], pausa: [f0, f1, f2] }; }"""
MOVIOLA = "() => { " + COMUNE + """const sv = __sv; sv.fast(0); sv.lungo = true; semina(7); allSel.tri = false; allSel.giri = false; allSel.sei = false; allSel.chi = []; allFio = true; allen = allNuovo(); Object.assign(allen.regate[0], { tws: 10, wind: 0 });
  sv.simTime = 0; openItem(["r", "a"]); const R = sv.R, me = R.boats[0]; if (!S.fiocco) throw new Error("barca sbagliata");
  let n = 0; while (n++ < 90000 && !(S.farfallaOn && R.t > 0 && (S.durF = (S.durF || 0) + 1) > 300) && me.fin === null){ sv.pilota(1 / 60); sv.run(1 / 60, 1); }
  if (!S.farfallaOn) return { mai: true, t: R.t };
  rivApri(); if (!riv.on) return { chiusa: true }; const T = riv.all.map(f => f.b[0][12]); let k = T.length - 1; while (k > 0 && T[k]) k--; const ts = riv.all[k + 1].t - rivT0();
  riv.pos = Math.max(0, ts - 1.5); riv.playing = true; riv.speed = 1; bugna(); const V = [];
  for (let i = 0; i < 270; i++){ rivTick(1 / 60); bugna(); V.push([S.farfallaOn, S.farfV]); } const a = V.findIndex(v => v[0]), z = V.findIndex(v => v[0] && v[1] === 1);
  riv.pos = Math.max(0, ts - 1.5); rivApplica(); bugna(); const indietro = [S.farfallaOn, S.farfV]; riv.pos = Math.min(rivDur(), ts + 4); rivApplica(); bugna(); const avanti = [S.farfallaOn, S.farfV];
  return { a, dura: z < 0 ? null : (z - a) / 60, indietro, avanti, passi: n }; }"""
async def pagina(b, dir, js, arg=None):
    g = await b.new_page(viewport={"width": 1000, "height": 650}); err = []; g.on("pageerror", lambda e: err.append(str(e))); await g.goto((dir / "index.html").as_uri() + "?prova#collaudo"); await g.wait_for_timeout(200)
    r = await g.evaluate(js, arg); r["err"] = err; await g.close(); return r
def buonaMov(m): return not m["err"] and m.get("a", -1) > 0 and m.get("dura") is not None and abs(m["dura"] - 2) <= 0.1 and m["indietro"] == [False, 0] and m["avanti"] == [True, 1]
async def main():
    src = (ROOT / "js/disegno.js").read_text(); assert src.count(CHIAMA) == 1 and src.count(OROLOGIO) == 1, "le righe sono cambiate: aggiornare il collaudo"
    esiti = []
    def di(nome, ok, testo): esiti.append(ok); print(f"{nome}: {'OK' if ok else 'FALLISCE'}, {testo}")
    with tempfile.TemporaryDirectory() as t:
        copie = {}
        for n, a, z in (("senza", CHIAMA, "const fa = null"), ("orologio", OROLOGIO, "")):
            v = copie[n] = pathlib.Path(t) / n; v.mkdir(); shutil.copy(ROOT / "index.html", v); shutil.copytree(ROOT / "js", v / "js"); (v / "js/disegno.js").write_text(src.replace(a, z))
        async with async_playwright() as p:
            b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
            X = {s: await pagina(b, ROOT, LIBERA, [s, [30, 200]]) for s in (1, -1)}; M = {s: await pagina(b, ROOT, LIBERA, [s, [30, 90]]) for s in (1, -1)}
            for s, x in X.items():
                lati = x["inizio"][0] * x["lato"] > 0.5 and x["aperta"][0] * x["lato"] < -1 and x["fine"][0] * x["lato"] > 0.5
                di(f"A1 bordo {s:+d}", not x["err"] and all(d is not None and abs(d - 2) <= 0.1 for d in x["tempi"]) and x["salto"] <= 0.25 and lati, f"apre e chiude in {x['tempi']} s, passo piu' lungo della bugna {x['salto']:.3f} m, bugna {x['inizio'][0]:.2f} -> {x['aperta'][0]:.2f} -> {x['fine'][0]:.2f} {x['err']}")
            for s, x in M.items():
                d = x["tempi"][1]; di(f"A2 bordo {s:+d}", not x["err"] and d is not None and abs(d - 1) <= 0.1 and x["salto"] <= 0.25 and x["fine"][0] * x["lato"] > 0.5, f"ripremuto dopo 1 s, torna in {d} s, passo piu' lungo {x['salto']:.3f} m {x['err']}")
            sp = max(max(abs(p[0] + q[0]), abs(p[1] - q[1])) for p, q in zip(X[1]["L"], X[-1]["L"])); di("A3 specchio", sp <= 0.01 and X[1]["lato"] == -X[-1]["lato"], f"scarto massimo {sp:.4f} m su {len(X[1]['L'])} fotogrammi")
            f = X[1]["pausa"]; di("A4 pausa", f[0] == 0 and 0.1 < f[1] < 0.4 and f[1] == f[2], f"{f}")
            V = {s: await pagina(b, copie["senza"], LIBERA, [s, [30, 200]]) for s in (1, -1)}; di("A5 barca identica al bit", all(V[s]["B"] == X[s]["B"] and len(V[s]["B"]) > 1600 for s in V), f"{len(V[1]['B'])} passi per bordo")
            di("Controprova A1", all(v["salto"] > 1 for v in V.values()), f"senza animazione la bugna salta di {V[1]['salto']:.2f} m")
            m, c = await pagina(b, ROOT, MOVIOLA), await pagina(b, copie["orologio"], MOVIOLA); di("A6 moviola", buonaMov(m), str(m)); di("Controprova A6", c.get("a", -1) > 0 and not buonaMov(c), str(c)); await b.close()
    ok = all(esiti); print("ESITO:", "OK" if ok else "FALLISCE"); sys.exit(0 if ok else 1)
asyncio.run(main())
