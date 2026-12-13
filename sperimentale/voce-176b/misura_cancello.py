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
if "--leggero" in sys.argv: C = C.replace("T.regate[k] = { tws: seme % 2 ? 12 : 10,", "T.regate[k] = { tws: seme % 2 ? 7 : 6,")
C = C.replace("semina(); sv.simTime = 0; sv.openItem", "if (sv.v176b) sv.v176b(window.__acceso ?? true, window.__lato); semina(); sv.simTime = 0; sv.openItem")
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
    fin: R.boats.map(b => b.fin), dnf: R.boats.map(b => !!b.dnf), legs: R.boats.map(b => b.leg), gs: R.boats.map(b => b.gScelta ?? null),
    cont, bol, giri, scuf, tfin: R.t };
  { const dietro = R.boats.filter(b => !b.me && b.fin === null).length; sv.torChiudi(); Object.assign(window.__m, { dietro, dnfVeri: R.boats.filter(b => !b.me && b.dnf).length, finVera: R.boats.map(b => b.fin), lim: R.torLim ?? null }); }
""")
C = C.replace("return { fin: R.boats[0].fin };", "return { liv: R.liv, ...window.__m };")
async def corri(a, z):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for k in (0, 2):  # solo le regate a bastone (k dispari: triangolo, il cancello non c'e')
                q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                await q.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
                await q.evaluate("([a, l]) => { __sv.lungo = true; window.__acceso = a; window.__lato = l; }", ["--spento" not in sys.argv, int(arg("--lato", "0"))])
                r = await q.evaluate(C, [k, s, 0]); await q.close()
                print(json.dumps({"seme": s, "k": k, "tws": (7 if s % 2 else 6) if "--leggero" in sys.argv else (12 if s % 2 else 10), **r, "errori": errs[:2]}), flush=True)
        await br.close()
def leggi(fs):
    for f in fs:
        X = [json.loads(l) for l in open(f) if l.startswith("{")]
        pr = [min(v for v in x["fin"] if v is not None) for x in X if any(v is not None for v in x["fin"])]
        md = lambda v: statistics.median(v) if v else None
        out = {"regate": len(X), "errori": sum(bool(x["errori"]) for x in X), "boe": dict(collections.Counter(x["nm"] for x in X))}
        out["B0_cancello_saltato"] = sum(len(x.get("salti", [])) for x in X)
        out["B0_arrivate_oltre_ultima"] = f'{sum(all(l == x["nm"] + 1 for l, v in zip(x["legs"], x["fin"]) if v is not None) for x in X)} su {len(X)}'
        for tw in (12, 10, 7, 6):
            v = [min(w for w in x.get("finVera", x["fin"]) if w is not None) for x in X if x["tws"] == tw and any(w is not None for w in x.get("finVera", x["fin"]))]
            if v: out[f"B1_primo_mediana_{tw}kn_min"] = round(md(v) / 60, 2)
        S = [c for x in X for c in x["scelte"]]
        if S:
            pers = [c for x in X if x["tipo"] and "pers" in str(x["tipo"]) for c in x["scelte"]]; osc = [c for x in X if not (x["tipo"] and "pers" in str(x["tipo"])) for c in x["scelte"]]
            out["B2_osc_quota_destra"] = f'{sum(c["gk"] for c in osc) / max(1, len(osc)):.2f} su {len(osc)}'
            out["B2_pers_quota_piu_bassa"] = f'{sum(c["gk"] == c["basso"] for c in pers) / max(1, len(pers)):.2f} su {len(pers)}'
            out["B2_tutte_piu_bassa_se_dp_ge_4"] = f'{sum(c["gk"] == c["basso"] for c in S if abs(c["dp"]) >= 4)} su {sum(abs(c["dp"]) >= 4 for c in S)}'
        c1 = sum(1 for x in X for c in x["cont"] if c["d1"] <= 13.6); cg = sum(1 for x in X for c in x["cont"] if c["dg"] is not None and c["dg"] <= 13.6)
        g1 = sum(x["giri"]["m1"] for x in X); gg = sum(x["giri"]["g"] for x in X)
        out["B3_boa1"] = f"{c1} contatti su {g1} giri ({c1 / max(1, g1):.4f})"; out["B3_cancello"] = f"{cg} contatti su {gg} passaggi ({cg / max(1, gg):.4f})"
        sc = [c for x in X for c in x.get("scuf", [])]; out["scuffie_pilota_per_lato"] = dict(sorted(collections.Counter(c[1] for c in sc if c[0] == 0).items())); out["scuffie_rivali"] = sum(c[0] != 0 for c in sc)
        cgf = sum(1 for x in X for c in x["cont"] if c["dg"] is not None and c["dg"] <= 13.6 and 0 in (c["i"], c["j"]) and c["st"][0 if c["i"] == 0 else 1][6] < 0.7)
        cgr = sum(1 for x in X for c in x["cont"] if c["dg"] is not None and c["dg"] <= 13.6 and 0 not in (c["i"], c["j"])); c1r = sum(1 for x in X for c in x["cont"] if c["d1"] <= 13.6 and 0 not in (c["i"], c["j"]))
        out["B3_solo_riportato"] = f"cancello: {cgf} col pilota fermo, {cgr} fra soli rivali ({cgr / max(1, gg):.4f}); boa 1 fra soli rivali {c1r} ({c1r / max(1, g1):.4f})"
        out["contatti_dopo_il_via"] = sum(len(x["cont"]) for x in X)
        out["B4_verdetti_18_boe_diverse"] = f'{sum(x["b18c"] for x in X)} su {sum(x["b18i"] for x in X)} incroci'
        out["B5_rivali_fuori_tempo"] = f'{sum(x["dnfVeri"] for x in X)} su {3 * len(X)}'
        out["B6_disaccordi"] = f'{sum(x["dis"]["no"] for x in X)} su {sum(x["dis"]["n"] for x in X)}'
        mp = [x["man"][0] for x in X if x["fin"][0] is not None]; mr = [m for x in X for m, v in zip(x["man"][1:], x["fin"][1:]) if v is not None]
        out["B8_manovre_pilota_media"] = round(sum(mp) / max(1, len(mp)), 1); out["B8_manovre_rivali_media"] = round(sum(mr) / max(1, len(mr)), 1)
        nb = 2 if X[0]["nm"] == 5 else 1
        bp = [x["bol"][0] / nb for x in X if x["fin"][0] is not None]; br = [m / nb for x in X for m, v in zip(x["bol"][1:], x["fin"][1:]) if v is not None]
        out["B8_virate_per_bolina_pilota"] = round(sum(bp) / max(1, len(bp)), 2); out["B8_virate_per_bolina_rivali"] = round(sum(br) / max(1, len(br)), 2)
        print(f, json.dumps(out, ensure_ascii=False))
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(*(int(x) for x in arg("--semi").split("-"))))
