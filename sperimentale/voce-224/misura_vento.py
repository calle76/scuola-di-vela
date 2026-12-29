# Voce 224, criterio S4 (docs/PROPOSTA-SCELTE-CARRIERA.md §7): quanto vale sapere prima del via il lato del vento. Allenamento di Deriva a 24 barche, «guardano tutte», in copia temporanea del gioco.
# STATO (29 dic 2026): corsa su GitHub, semi 224601-224700, casi gira:10 e gira:12, 600 regate. Esito in docs/PROPOSTA-SCELTE-CARRIERA.md §5, S4: passa.
# Stessa regata (seme, vento, rivali) corsa dal pilota dei collaudi in quattro modi, che cambiano solo il primo bordo di bolina dei lati 1 e 4:
# Percorso a un giro (bolina di 620 m, disimpegno, arrivo), quello pensato per la tappa di prova: con due giri il pilota impiega 22 minuti (seme 224001, 10 nodi).
#   niente  = il pilota di oggi     sa = va dal lato giusto     contro = va dal lato sbagliato     (chi sceglie alla cieca: la media di sa e contro)
# Il lato giusto: giornata «gira» = il lato verso cui gira il vento (F41, F114); vento leggero = il lato con piu' vento (campo.lato). K = quante volte allunga il bordo piu' lungo (ipotesi nostra).
# Uso: misura_vento.py --semi A-B [--casi gira:10,leggero:7] [--k 3]        lettore: misura_vento.py --leggi file...
import asyncio, json, os, pathlib, random, shutil, statistics, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]; ARG = sys.argv[1:]
def arg(n, d=None): return ARG[ARG.index(n) + 1] if n in ARG else d
MODI = ["niente", "sa", "contro"]
CORSA = """([seme, giorn, tws, modo, K]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true; sv.v176b(false); window.confirm = () => true;
  const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  const cd = document.getElementById('cdSel'); cd.value = '180'; cd.dispatchEvent(new Event('change'));
  semina(seme * 1013 + 5); Object.assign(allSel, { tri: false, giri: false, sei: true, chi: [], n: '24', guida: 'tutte' }); allFio = false; allen = allNuovo();
  Object.assign(allen.regate[0], { tri: false, giri: false, tws, wind: (seme % 8) * 45, giorn: giorn === 'leggero' ? 'oggi' : giorn, v214: true });
  semina(seme * 7919 + tws); sv.simTime = 0; window.__V224 = null; openItem(["r", "a"]); const R = sv.R, me = R.boats[0];
  if (R.canc) throw new Error('due giri'); const lato = giorn === 'gira' ? Math.sign(shiftSt.rate) : campo.lato; if (!lato || R.boats.length !== 24) throw new Error('caso sbagliato');
  window.__V224 = modo === 'niente' ? null : { l: modo === 'sa' ? lato : -lato, K, n: 0 };
  let passi = 0, x1 = null, tb = null; const t0 = performance.now();
  while (R.t < 3000 && me.fin === null && !me.dnf){ sv.pilota(dt); sv.run(dt, 1); passi++; if (R.t > 0 && me.leg === 1){ const x = toWF(S.x, S.y)[0] * lato; if (x1 === null || x > x1) x1 = x; } if (tb === null && me.leg > 1) tb = [+R.t.toFixed(1), 1 + R.boats.filter(b => !b.me && b.leg > 1).length]; }
  const prima = R.boats.filter(b => !b.me && b.fin !== null && !b.dsq && (me.fin === null || b.fin < me.fin)).length;
  return { lato, fin: me.fin, posto: me.fin === null ? 24 : prima + 1, boa: tb, latoMax: x1 === null ? null : Math.round(x1), usato: window.__V224 ? window.__V224.n : 0, tl: me.tLinea ?? null, sc: S.capsizes, ms: +((performance.now() - t0) / passi).toFixed(3) }; }"""
def copia():
    d = pathlib.Path(tempfile.mkdtemp(prefix="v224_")); shutil.copy(ROOT / "index.html", d); shutil.copytree(ROOT / "js", d / "js")
    for x in ROOT.iterdir():
        if x.is_dir() and x.name in ("font", "fonts", "img", "immagini", "assets"): (d / x.name).symlink_to(x)
    f = d / "js/regate.js"; s = f.read_text(encoding="utf8"); a = "      } else if (LATO_RIV && campo && campo.lato && (b.leg === 1"
    assert s.count(a) == 1
    f.write_text(s.replace(a, """      } else if (b === R.boats[0] && window.__V224 && (b.leg === 1 || (R.canc && b.leg === 4)) && b.latoFatto !== b.leg){ const V = window.__V224; V.n++; b.latoFatto = b.leg;
        const h = (twd - b.side * ai.up) * D2R, [x0] = toWF(s.x, s.y), [x1] = toWF(s.x + Math.sin(h), s.y - Math.cos(h));
        if (Math.sign(x1 - x0) === V.l) b.boardMax = Math.max(b.boardMax, b.boardT + ai.boardMax * V.K); else b.boardMax = Math.min(b.boardMax, b.boardT + 8);
""" + a), encoding="utf8")
    return d
async def corri(a, z):
    from playwright.async_api import async_playwright
    d = copia(); K = float(arg("--k", "3"))
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for c in arg("--casi", "gira:10,leggero:7").split(","):
                g, w = c.split(":")
                for m in MODI:
                    errs = []; q = await br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e)))
                    await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                    r = await q.evaluate(CORSA, [s, g, int(w), m, K]); await q.close()
                    print(json.dumps({"seme": s, "caso": c, "modo": m, "k": K, **r, "errori": errs[:2]}), flush=True)
        await br.close()
    shutil.rmtree(d)
def leggi(file):
    X = [json.loads(l) for f in file for l in open(f, encoding="utf8") if l.startswith("{")]; rnd = random.Random(224)
    print(f"regate {len(X)}, errori di pagina {sum(bool(x['errori']) for x in X)}, scelta mai usata {sum(x['modo'] != 'niente' and not x['usato'] for x in X)}")
    for c in sorted({x["caso"] for x in X}):
        G = {}
        for x in X:
            if x["caso"] == c: assert x["modo"] not in G.setdefault(x["seme"], {}), "regata doppia"; G[x["seme"]][x["modo"]] = x
        S = [g for g in G.values() if len(g) == 3]; print(f"\n{c}: {len(S)} terne; posto medio " + ", ".join(f"{m} {statistics.mean(g[m]['posto'] for g in S):.1f}" for m in MODI) + "; posto alla prima boa " + ", ".join(f"{m} {statistics.mean(g[m]['boa'][1] if g[m]['boa'] else 24 for g in S):.1f}" for m in MODI) + f"; non arrivato {sum(g[m]['fin'] is None for g in S for m in MODI)}")
        for nome, f in (("posti guadagnati sapendo, contro chi sceglie alla cieca", lambda g: (g["sa"]["posto"] + g["contro"]["posto"]) / 2 - g["sa"]["posto"]), ("contro il pilota di oggi", lambda g: g["niente"]["posto"] - g["sa"]["posto"]), ("lato giusto contro lato sbagliato", lambda g: g["contro"]["posto"] - g["sa"]["posto"])):
            V = [f(g) for g in S]; B = sorted(statistics.mean(rnd.choices(V, k=len(V))) for _ in range(2000)); print(f"   {nome}: mediana {statistics.median(V):+.1f}, media {statistics.mean(V):+.2f} [{B[50]:+.2f}, {B[1949]:+.2f}]")
if __name__ == "__main__":
    if "--leggi" in ARG: leggi(ARG[ARG.index("--leggi") + 1:])
    else: asyncio.run(corri(*(int(x) for x in arg("--semi").split("-"))))
