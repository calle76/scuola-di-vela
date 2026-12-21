# Voce 214, passo 0, controprove 3 e 4 (docs/PROPOSTA-VOCE-214.md): scene costruite, guida di oggi (copia «6q») contro la guida nuova («6v»). Non promuove ne' boccia da sola: stampa i numeri.
#  Scena 3: A mure a dritta (precedenza), B mure a sinistra che passerebbe davanti o addosso (s = 0..6 m davanti al punto d'incontro), di bolina, 150 m sotto la boa. Attesa: B passa di poppa ad A, nessun contatto.
#  Scena 4: la stessa con C mure a dritta sottovento ad A (6-10 m di lato, -4..4 m avanti), parallela. Attesa: A non accosta verso C (poggia al piu' POGGIA_MAX gradi), nessun contatto; B passa di poppa a tutte e due.
#  Scena 5 (aggiunta dopo i primi risultati, perche' nella 4 C ha la precedenza su A per la regola 11, mentre la proposta chiede una barca che deve tenersi lontana da chi ha la precedenza):
#    C mure a dritta sottovento ad A di 2-5 m e libera dietro (8-14 m indietro: regola 12, deve tenersi lontana da A). Attesa: A non poggia verso C oltre POGGIA_MAX gradi, nessun contatto.
#  Costruzione presa da tests/banco_precedenze.py (famiglia F1). Giocatore e altri rivali a 300 m. Costanti delle scene: ipotesi nostre.
# Uso: .venv-collaudi/bin/python sperimentale/voce-214/scene_214.py --n 30 [--casi 6q,6v]
import asyncio, json, os, pathlib, random, shutil, sys
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI.parent / "voce-210")); from copia import copia, linea
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
DUR, U0, POGGIA_MAX = 25, 2.3, 5
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
SCENA = """(P) => { const sv = __sv; sv.fast(0); __seed(P.seme); sv.openItem(["r", 2]); __seed(P.seme); sv.setShifts(null); sv.simTime = 0;
  const R = sv.R, D = Math.PI / 180, me = R.boats[0], av = R.boats.filter(b => !b.me), twd = sv.windAt(0, 0).twd, dt = 1 / 60;
  R.t = 120; R.phase = "race"; me.S.x += 5000; me.S.y += 5000;
  const up = [Math.sin(twd * D), -Math.cos(twd * D)], lat = [Math.cos(twd * D), Math.sin(twd * D)];
  const mk = R.mark, Pt = (a, l) => ({ x: mk.x - up[0] * a + lat[0] * l, y: mk.y - up[1] * a + lat[1] * l });
  const n1 = a => ((a % 360) + 540) % 360 - 180, fwd = h => [Math.sin(h * D), -Math.cos(h * D)], stb = h => [Math.cos(h * D), Math.sin(h * D)];
  const put = (b, p, h, u) => { Object.assign(b.S, { x: p.x, y: p.y, h: (h + 360) % 360, u, r: 0, heel: 0, capsized: false });
    Object.assign(b, { leg: 1, ocs: false, goStart: true, fin: null, dnf: false, rnd: 0, side: Math.sign(n1(twd - h)), boardT: 0, boardMax: 999, virando: false });
    if (b.ctl){ b.ctl.sheet = 0.15; b.ctl.tiller = 0; } };
  const [A, B, C] = av, hS = twd - 50, hP = twd + 50;
  const X = Pt(150, P.e), uA = P.fA * U0, uB = P.fB * U0, T = P.dA / uA, fs = fwd(hS), fp = fwd(hP);
  put(A, { x: X.x - fs[0] * P.dA, y: X.y - fs[1] * P.dA }, hS, uA);
  put(B, { x: X.x - fp[0] * (uB * T - P.s), y: X.y - fp[1] * (uB * T - P.s) }, hP, uB);
  if (P.scena >= 4){ const w = stb(hS); put(C, { x: A.S.x - w[0] * P.g + fs[0] * P.a, y: A.S.y - w[1] * P.g + fs[1] * P.a }, hS, uA); }
  else put(C, { x: me.S.x + 300, y: me.S.y }, hS, 0);
  av.slice(3).forEach((b, k) => put(b, { x: me.S.x + 600 + 300 * k, y: me.S.y }, hS, 0)); if (av.length < 3) throw new Error("servono 3 rivali, ce ne sono " + av.length);
  R.prec = {}; R.r16 = {}; R.contacts = {}; R.contLog = []; R.contColpa = {}; R.zzR = [];
  for (const b of R.boats){ delete b.zr; delete b.storiaH; delete b.tkP; delete b.virP; delete b.sgV; delete b.cedeA; delete b.rottaU; delete b.cedeDa; delete b.d214; delete b.rel214; }
  const idx = b => R.boats.indexOf(b), pen0 = R.penList.length; const TR = [], LATI = {}, PASSA = {}; let poggiaA = 0, minAC = 1e9, minAB = 1e9, minBC = 1e9, dietro = null, dietroC = null, frB = 0, n = 0;
  for (; n * dt < DUR + 1e-9; n++){
    sv.run(dt, 1);
    poggiaA = Math.max(poggiaA, n1(hS - A.S.h)); /* mure a dritta: poggiare = prua che scende (h piu' piccolo) */
    const dAB = Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y); if (dAB < minAB){ minAB = dAB; const f = fwd(A.S.h); dietro = (B.S.x - A.S.x) * f[0] + (B.S.y - A.S.y) * f[1] < -2.1; /* dietro la poppa: mezza barca (4,2 m, Deriva) */ }
    if (P.scena >= 4){ const dAC = Math.hypot(A.S.x - C.S.x, A.S.y - C.S.y); minAC = Math.min(minAC, dAC); const dBC = Math.hypot(B.S.x - C.S.x, B.S.y - C.S.y); if (dBC < minBC){ minBC = dBC; const f = fwd(C.S.h); dietroC = (B.S.x - C.S.x) * f[0] + (B.S.y - C.S.y) * f[1] < -2.1; /* dietro la poppa: mezza barca (4,2 m, Deriva) */ } }
    for (const [K, nome] of [[A, "A"], [C, "C"]]){ if (nome === "C" && P.scena < 4) continue; /* dove B attraversa la rotta di K: dietro la poppa, davanti alla prua o a contatto */
      const f = fwd(K.S.h), dx = B.S.x - K.S.x, dy = B.S.y - K.S.y, lato = Math.sign(dx * f[1] - dy * f[0]), lon = dx * f[0] + dy * f[1];
      if (LATI[nome] !== undefined && lato !== LATI[nome] && lato !== 0 && PASSA[nome] === undefined) PASSA[nome] = lon < -2.1 ? "poppa" : lon > 2.1 ? "prua" : "addosso"; if (lato) LATI[nome] = lato; }
    if (B.frena214) frB++;
    if (P.traccia && n % 15 === 0) TR.push([+(n * dt).toFixed(2), ...[A, B, C].flatMap(b => [+n1(b.S.h - twd).toFixed(0), +b.S.u.toFixed(2), b.nd214 == null ? null : +n1(b.nd214 - twd).toFixed(0), b.frena214 ? 1 : 0, b.cedeA ? R.boats.indexOf(b.cedeA) : -1]), +Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y).toFixed(1)]);
  }
  const cont = R.contLog.map(c => ({ t: +(c.t - 120).toFixed(2), i: [c.i, c.j].map(k => k === idx(A) ? "A" : k === idx(B) ? "B" : k === idx(C) ? "C" : "?"), colpa: c.g === idx(A) ? "A" : c.g === idx(B) ? "B" : c.g === idx(C) ? "C" : c.g, r: c.r }));
  return { cont, pen: R.penList.length - pen0, poggiaA: +poggiaA.toFixed(1), minAB: +minAB.toFixed(2), minAC: P.scena >= 4 ? +minAC.toFixed(2) : null, minBC: P.scena >= 4 ? +minBC.toFixed(2) : null, dietro, dietroC, frB: +(frB * dt).toFixed(1), passa: PASSA, n214: R.n214 || 0, n214v: R.n214v || 0, n214f: R.n214f || 0, idx: [A, B, C].map(idx), TR }; }""".replace("DUR", str(DUR)).replace("U0", str(U0))
def parametri(seme, scena):
    r = random.Random(seme * 10 + scena); P = {"seme": seme, "scena": scena, "e": round(r.uniform(-10, 10), 2), "dA": round(r.uniform(10, 30), 2), "s": round(r.uniform(0, 6), 2), "fA": round(r.uniform(0.9, 1.1), 3), "fB": round(r.uniform(0.9, 1.1), 3)}
    if scena == 4: P.update(g=round(r.uniform(6, 10), 2), a=round(r.uniform(-4, 4), 2))
    if scena == 5: P.update(g=round(r.uniform(2, 5), 2), a=round(r.uniform(-14, -8), 2))
    return P
async def main():
    from playwright.async_api import async_playwright
    casi = arg("--casi", "6q,6v").split(","); D = {k: copia(6, linea(6, "p"), 200, giro="" if k == "6q" else k[1:]) for k in casi}; N = int(arg("--n", "30"))
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for scena in (3, 4, 5):
            for seme in ([int(arg("--traccia"))] if arg("--traccia") else range(214501, 214501 + N)):
                if arg("--scena") and scena != int(arg("--scena")): continue
                P = parametri(seme, scena); P["traccia"] = bool(arg("--traccia"))
                for k, d in D.items():
                    q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                    await q.add_init_script(SEME); await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                    r = await q.evaluate(SCENA, P); await q.close()
                    print(json.dumps({"caso": k, **P, **r, "rivali": None, "errori": errs[:2]}), flush=True)
        await br.close()
    for d in D.values(): shutil.rmtree(d)
if __name__ == "__main__": asyncio.run(main())
