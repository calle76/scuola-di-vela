# Voce 191 P1 (docs/PROPOSTA-VOCE-191.md): copia di sperimentale/voce-176b/misura_cancello.py; vento 6, 7 o 8 nodi (seme % 3), --lati 360,400,440,480
# prova piu' lunghezze della bolina sopra il cancello (LATO_LA2) sullo stesso seme, scritte da fuori: va anche sul gioco senza patch. --vento 10,12: le forti.
# Sotto, il commento della 176:
# Voce 176 B (docs/PROPOSTA-VOCE-176.md, tappa B): regate lunghe del torneo col pilota, col cancello (percorso LA2) o senza (--spento: come la 1.4.33).
# Una riga JSON per regata: arrivi, lati, durata del primo, scelte al cancello (B2), contatti con la distanza dalla boa del lato e dalle boe del
# cancello (B3), verdetti della 18 fra barche dirette a boe diverse del cancello e incroci guardati (B4), disaccordi classifica/distacco (B6),
# cambi di lato del boma per barca, cioè virate più strambate (B8). Il riepilogo con --leggi.
# Uso: python misura_cancello.py --semi 186001-186010 [--spento] [--lato 480] [--leggero]      |   --leggi a.txt b.txt
import asyncio, collections, json, os, pathlib, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
GIOCO = pathlib.Path(os.environ.get("RADICE", ROOT))
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A_ = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A_)
C = A_["CORSA"]
V = "while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); }"
assert V in C and "T.regate[k] = { tws: seme % 2 ? 12 : 10," in C and "semina(); sv.simTime = 0; sv.openItem" in C
VENTI = [int(v) for v in arg("--vento", "6,7,8").split(",")]
TWS = lambda s: VENTI[s % len(VENTI)]
C = C.replace("T.regate[k] = { tws: seme % 2 ? 12 : 10,", "T.regate[k] = { tws: window.__tws,")
C = C.replace("semina(); sv.simTime = 0; sv.openItem", "if (window.__lato) LATO_LA2 = window.__lato; if (sv.v176b) sv.v176b(window.__acceso ?? true, window.__lato); semina(); sv.simTime = 0; sv.openItem")
C = C.replace(V, r"""
  const N = R.boats.length, man = R.boats.map(() => 0), lato = R.boats.map(b => b.S.boomSide), scelte = [], b18 = { cattivi: 0, incroci: new Set() }, dis = { n: 0, no: 0 };
  const tipo = shiftSt ? (shiftSt.kind || shiftSt.tipo || Object.keys(shiftSt).join('/')) : null;
  if (typeof cancScelta === 'function'){ const c0 = cancScelta; cancScelta = (b, gm) => { const r = c0(b, gm), w = windOf(b) * Math.PI / 180, ux = -Math.sin(w), uy = Math.cos(w);
      const p = gm.g.map(m => (m.x - gm.x) * ux + (m.y - gm.y) * uy); scelte.push({ i: R.boats.indexOf(b), t: +R.t.toFixed(1), gk: r, basso: p[1] > p[0] ? 1 : 0, dp: +(p[1] - p[0]).toFixed(2) }); return r; }; }
  const d0 = debito18; debito18 = (A, B) => { const r = d0(A, B); if (R.canc && A.leg === 3 && B.leg === 3 && mkOf(A) !== mkOf(B)){ const k = R.boats.indexOf(A) + '-' + R.boats.indexOf(B); b18.incroci.add(k); if (r) b18.cattivi++; } return r; };
  const nC = { v: 0 }, cont = [], bol = R.boats.map(() => 0), giri = { m1: 0, g: 0 }, legQ = R.boats.map(b => b.leg);
  const scuf = [], capP = R.boats.map(b => !!b.S.capsized); /* 13 dic: scuffie per barca e lato (il pilota scuffiava orzando al cancello) */
  let ns = 0; const fra = R.boats.map(() => false), legP = R.boats.map(b => b.leg), wyP = R.boats.map(b => null), salti = [];
  while (R.t < 2400 && R.phase !== 'done'){
    if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); ns++;
    if (R.canc) R.boats.forEach((b, i) => { const [wx, wy] = toWF(b.S.x, b.S.y); /* B0, controprova indipendente dal gioco: passata fra le boe del cancello, da sopravento, prima di lasciare il lato 3 */
      if (b.leg === 3 && wyP[i] !== null && wyP[i] < -CANC_G && wy >= -CANC_G && Math.abs(wx) < CANC_W / 2) fra[i] = true;
      if (legP[i] === 3 && b.leg !== 3 && !fra[i]) salti.push(i); legP[i] = b.leg; wyP[i] = wy; });
    R.boats.forEach((b, i) => { const cp = !!b.S.capsized; if (cp && !capP[i] && R.t >= 0) scuf.push([i, b.leg, +R.t.toFixed(1)]); capP[i] = cp; });
    R.boats.forEach((b, i) => { if (b.S.boomSide !== lato[i]){ if (R.t >= 0 && b.leg >= 1 && b.fin === null){ man[i]++; if (b.leg === 1 || (R.canc && b.leg === 4)) bol[i]++; } lato[i] = b.S.boomSide; }
      if (b.leg !== legQ[i]){ if (legQ[i] === 1 || (R.canc && legQ[i] === 4)) giri.m1++; if (R.canc && legQ[i] === 3) giri.g++; legQ[i] = b.leg; } });
    const CL = R.contLog || []; while (nC.v < CL.length){ const c = CL[nC.v++]; if (c.t < 0) continue; const P = [R.boats[c.i], R.boats[c.j]];
      const dd = q => Math.min(...P.map(b => Math.hypot(b.S.x - q.x, b.S.y - q.y)));
      cont.push({ i: c.i, j: c.j, g: c.g, r: c.r, st: P.map(b => { const [wx, wy] = toWF(b.S.x, b.S.y); return [Math.round(wx), Math.round(wy), Math.round(norm180(b.S.h - env.twd)), b.rp || 0, b.gk ?? -1, b.gPass ? 1 : 0, +b.S.u.toFixed(1)]; }), t: +c.t.toFixed(1), leg: P.map(b => b.leg), d1: +dd(R.mark).toFixed(1), dg: R.canc ? +Math.min(...R.canc.g.map(dd)).toFixed(1) : null }); }
    if (R.canc && !(ns % 30)) for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++){ const A = R.boats[i], B = R.boats[j];
      if (A.leg === 3 && B.leg === 3 && A.fin === null && B.fin === null && mkOf(A) !== mkOf(B) && Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y) < 2 * ZONA18) b18.incroci.add(i + '-' + j); }
    if (R.t < 0 || R.boats[0].fin !== null || ns % 120) continue;
    const rk = ranking(), me = R.boats[0], im = rk.indexOf(me);
    for (const b of R.boats){ if (b.me || b.fin !== null || b.dnf) continue; const d = distacco(b); if (d === null || Math.abs(d) < 2) continue; dis.n++; if ((d > 0) !== (rk.indexOf(b) < im)){ dis.no++; (dis.casi = dis.casi || []).push({ t: +R.t.toFixed(1), i: R.boats.indexOf(b), d: +d.toFixed(2), legs: [me.leg, b.leg], s: [strada(me), strada(b)].map(v => v === null ? null : +v.toFixed(2)), rk: [im, rk.indexOf(b)] }); } }
  }
  window.__m = { tipo, man, salti, fra, scelte, b18c: b18.cattivi, b18i: b18.incroci.size, dis,
    canc: R.canc ? { g: R.canc.g.map(m => [m.x, m.y]) } : null, m1: [R.mark.x, R.mark.y], nm: R.marks.length, up: R.up,
    fin: R.boats.map(b => b.fin), dnf: R.boats.map(b => !!b.dnf), legs: R.boats.map(b => b.leg), gs: R.boats.map(b => b.gk ?? null),
    cont, bol, giri, scuf, tfin: R.t };
  { const dietro = R.boats.filter(b => !b.me && b.fin === null).length; sv.torChiudi(); Object.assign(window.__m, { dietro, dnfVeri: R.boats.filter(b => !b.me && b.dnf).length, finVera: R.boats.map(b => b.fin), lim: R.torLim ?? null }); }
""")
C = C.replace("return { fin: R.boats[0].fin };", "return { liv: R.liv, ...window.__m };")
async def corri(a, z):
    from playwright.async_api import async_playwright
    lati = [int(x) for x in arg("--lati", "0").split(",")]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for lato in lati:
                for k in (0, 2):  # solo le regate a bastone
                    q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                    await q.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
                    await q.evaluate("([l, w]) => { __sv.lungo = true; window.__acceso = true; window.__lato = l; window.__tws = w; }", [lato, TWS(s)])
                    r = await q.evaluate(C, [k, s, 0]); up = await q.evaluate("() => typeof LATO_LA2 === 'number' ? LATO_LA2 : null"); await q.close()
                    print(json.dumps({"seme": s, "k": k, "tws": TWS(s), "lato": lato, "LA2": up, **r, "errori": errs[:2]}), flush=True)
        await br.close()
def leggi(fs):
    X = [json.loads(l) for f in fs for l in open(f) if l.startswith("{")]
    md = lambda v: round(statistics.median(v) / 60, 2) if v else None
    print("regate", len(X), "con errori", sum(bool(x["errori"]) for x in X), "lato letto nel gioco diverso da quello chiesto", sum(x["lato"] and x["LA2"] != x["lato"] for x in X))
    for tw in sorted({x["tws"] for x in X}):
        for la in sorted({x["lato"] for x in X}):
            Y = [x for x in X if x["tws"] == tw and x["lato"] == la]
            if not Y: continue
            pr = [min(w for w in x["finVera"] if w is not None) for x in Y if any(w is not None for w in x["finVera"])]
            nb = 2
            br = [m / nb for x in Y for m, v in zip(x["bol"][1:], x["fin"][1:]) if v is not None]
            print(f"{tw:>2} nodi, lato {la or 'gioco'}: regate {len(Y)}, primo mediana {md(pr)} min (q10 {round(sorted(pr)[len(pr) // 10] / 60, 2) if pr else None}, q90 {round(sorted(pr)[9 * len(pr) // 10] / 60, 2) if pr else None}), "
                  f"virate per bolina rivali {round(sum(br) / max(1, len(br)), 2)}, contatti per regata {round(sum(len(x['cont']) for x in Y) / len(Y), 2)}, "
                  f"rivali fuori tempo {sum(x['dnfVeri'] for x in Y)} su {sum(len(x['fin']) - 1 for x in Y)}, primo senza arrivo {len(Y) - len(pr)}")
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(*(int(x) for x in arg("--semi").split("-"))))
