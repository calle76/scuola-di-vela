# Banco delle precedenze, tappa 3 (voce 102, docs/PROPOSTA-BANCO-PRECEDENZE.md, «Tappa 3: criteri scritti prima di misurare»). Lo usa
# tests/banco_precedenze.py con --tappa 3; da solo non si lancia. Famiglie per resto del seme diviso 3:
#   F6  partenza: 3 rivali nella fase prima del via (−45…−20 s), 8-40 m sotto la linea, posti di partenza vicini (scarto 0-8 m), guida vera fino a 15 s dopo il via;
#   F3c sorpasso convergente e F4c virata davanti convergente: le scene F3 e F4 della tappa 2 (stessa scena, stesse misure, banco_tappa2) con la barca B che punta
#       verso l'altra (F3c 5-20°, F4c 10-25°), perché i contatti veri ci siano.
import json, math, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import banco_tappa2 as T2
FAM = ["F6", "F3c", "F4c"]
L = 4.2

SCENA6 = """([P, solo]) => { const sv = __sv; sv.fast(0); __seed(P.seme); sv.openItem(["r", 2]); __seed(P.seme); sv.setShifts(null); sv.simTime = 0;
  const R = sv.R, D = Math.PI / 180, me = R.boats[0], av = R.boats.filter(b => !b.me), dt = 1 / 60, n1 = a => ((a % 360) + 540) % 360 - 180;
  const twd = sv.envTwd();
  R.t = P.t0; R.phase = "pre";
  Object.assign(me.S, { x: me.S.x + 5000, y: me.S.y + 5000, u: 0 }); me.leg = 0;
  P.barche.forEach((q, k) => { const b = av[k], [x, y] = sv.fromWF(q.x, q.y);
    Object.assign(b.S, { x, y, h: (twd + q.h + 360) % 360, u: q.u, r: 0, heel: 0, capsized: false });
    Object.assign(b, { leg: 0, ocs: false, goStart: false, fin: null, dnf: false, startX: q.sx, simT: 0, ripos: false, boardT: 0, side: Math.sign(n1(-q.h)) || 1 });
    for (const f of ["waitX", "stacca", "cedeA", "tGo", "abbrivio", "storiaH", "tkP", "virP", "sgV", "rottaU", "cedeDa", "tk18", "v183", "p2", "virT", "riposN", "rinvioVia"]) delete b[f];
    if (b.ctl){ b.ctl.sheet = 0.5; b.ctl.tiller = 0; } });
  R.prec = {}; R.r16 = {}; R.contacts = {}; R.contLog = []; R.contColpa = {}; R.zona = {}; R.zonaFatta = {};
  const gap = (A, B) => -polySep(hullWorld(A.S), hullWorld(B.S), A.S.x, A.S.y, B.S.x, B.S.y).pen;
  const rec = [], ogni = 6, aperti = [], fatti = [], ocs = new Set();
  for (let n = 0; R.t < 15; n++){
    sv.run(dt, 1);
    for (const b of av) if (b.ocs) ocs.add(av.indexOf(b));
    for (const c of R.contLog) if (!c._v){ c._v = 1; const i = av.indexOf(R.boats[c.i]), j = av.indexOf(R.boats[c.j]); if (i >= 0 && j >= 0) aperti.push({ t: +c.t.toFixed(2), i, j, g: av.indexOf(R.boats[c.g]), r: c.r, sep: undefined }); }
    for (const c of aperti) if (c.sep === undefined){ const g_ = gap(av[c.i], av[c.j]); if (g_ >= 0.5) c.sep = +(R.t - c.t).toFixed(2); else if (R.t - c.t > 60) c.sep = null; }
    if (n % ogni === 0){ const riga = [+R.t.toFixed(2)];
      for (const b of av){ const [wx, wy] = toWF(b.S.x, b.S.y); riga.push(+wx.toFixed(2), +wy.toFixed(2), +n1(b.S.h - twd).toFixed(1), +(b.S.u * 1.944).toFixed(2), b.leg, b.ocs ? 1 : 0, b.stacca ? 1 : 0); }
      rec.push(riga); }
  }
  for (const c of aperti) if (c.sep === undefined) c.sep = null;
  return { rec, cont: aperti, ocs: [...ocs], leg: av.map(b => b.leg), car: av.map(b => (b.char || "") + " " + Math.round((b.ai && b.ai.up) || 0)), nomi: av.map(b => b.name) }; }"""

def parametri6(seme):
    r = random.Random(seme); t0 = -r.uniform(20, 45); base = r.uniform(-15, 15); sc = r.uniform(0, 8); bs = []
    for k, kk in enumerate("ABC"):
        mure = r.choice([-1, 1]); bs.append({"k": kk, "x": round(base + r.uniform(-12, 12), 2), "y": round(r.uniform(8, 40), 2), "h": round(mure * r.uniform(45, 100), 1),
                                            "u": round(r.uniform(0.8, 2.2), 2), "sx": round(base + r.uniform(-sc, sc), 2)})
    return {"seme": seme, "fam": "F6", "tappa": 3, "t0": round(t0, 2), "base": round(base, 2), "scarto": round(sc, 2), "barche": bs, "pulita": False, "atteso": None}

def parametri3(seme):
    """F3c e F4c: le scene F3 e F4 della tappa 2 (stesse regole di posa) con B che punta verso l'altra barca; pulite senza convergenza."""
    r = random.Random(seme); fam = FAM[seme % 3]; q = r.random() < 0.2; U, HREL, fwd, sinistra = T2.U, T2.HREL, T2.fwd, T2.sinistra
    P = {"seme": seme, "fam": fam[:2], "var": fam, "tappa": 3, "pulita": False, "atteso": None}
    if fam == "F3c":
        an = r.choice(["bolina", "lasco", "poppa"]); h = HREL[an]; u0 = U[an]
        gap = r.uniform(6, 10) if q else r.uniform(3, 10); lt = r.uniform(-1, 1) if q else r.uniform(-5, 5); fA = r.uniform(0.5, 0.7) if q else r.uniform(0.5, 0.8); fB = r.uniform(0.95, 1.1)
        conv = 0.0 if q else r.uniform(5, 20) * (1 if lt >= 0 else -1)  # verso A: con B sottovento (lt > 0) la prua sale verso il vento di conv gradi
        if an == "bolina": ax, ay, rif = r.uniform(-10, 10), -150.0, "boa"
        else: f = fwd(h); ax, ay, rif = -f[0] * 400, -f[1] * 400, "arrivo"
        f, s_ = fwd(h), sinistra(h); bx, by = ax - f[0] * gap + s_[0] * lt, ay - f[1] * gap + s_[1] * lt; leg = "boa" if rif == "boa" else "arrivo"
        P.update(an=an, gap=round(gap, 2), lat=round(lt, 2), fA=round(fA, 3), fB=round(fB, 3), conv=round(conv, 1), rif=rif, dur=40, f3s=0 <= lt <= 2 * L,
                 barche=[{"k": "A", "x": ax, "y": ay, "h": h, "u": fA * u0, "leg": leg}, {"k": "B", "x": bx, "y": by, "h": h + conv, "u": fB * u0, "leg": leg}])
        P["pulita"] = q; P["atteso"] = {"cede": "B", "r": [12]}
    else:
        g_ = r.uniform(4.5, 10) if q else r.uniform(4.5, 12); lt = r.uniform(-1, 1) if q else r.uniform(-5, 5); fA, fB = r.uniform(0.8, 1.1), r.uniform(0.8, 1.1); Qx = r.uniform(-10, 10)
        conv = 0.0 if q else r.uniform(10, 25) * (1 if lt >= 0 else -1); f, s_ = fwd(-50), sinistra(-50)
        P.update(g=round(g_, 2), lat=round(lt, 2), dh=0, fA=round(fA, 3), fB=round(fB, 3), conv=round(conv, 1), rif="boa", dur=25,
                 barche=[{"k": "A", "x": Qx, "y": -150.0, "h": 50, "u": fA * U["bolina"], "leg": "boa", "vira": True},
                         {"k": "B", "x": Qx - f[0] * g_ + s_[0] * lt, "y": -150.0 - f[1] * g_ + s_[1] * lt, "h": -50 + conv, "u": fB * U["bolina"], "leg": "boa"}])
        P["pulita"] = q; P["atteso"] = {"cede": "A", "r": [13, 15]}
    return P

def misure6(P, ins):
    out = {k: v for k, v in P.items() if k != "barche"}; K = "ABC"
    cont = [dict(c, i=K[c["i"]], j=K[c["j"]], g=K[c["g"]] if c["g"] >= 0 else None) for c in ins["cont"]]
    out.update(cont=cont, car=ins["car"], ocs=[K[i] for i in ins["ocs"]], partite=sum(1 for x in ins["leg"] if x >= 1), ctl=[])
    rec = ins["rec"]; staccate = {K[k]: round(sum(0.1 for r in rec if r[1 + 7 * k + 6]), 1) for k in range(3)}; out["staccaS"] = staccate
    return out

def file_scena6(cart, P, ins):
    p = pathlib.Path(cart); p.mkdir(parents=True, exist_ok=True); K = "ABC"
    righe = ["# banco delle precedenze, tappa 3, F6 partenza: " + json.dumps({k: v for k, v in P.items() if k != "barche"}), "# barche: " + json.dumps(P["barche"]),
             "# B t barca x y prua(dal vento) nodi lato fuori_linea si_stacca | E t testo; x di lato, y sotto la linea, in metri", "# " + json.dumps(list(zip(ins["nomi"], ins["car"])), ensure_ascii=False)]
    for r in ins["rec"]:
        for k in range(3): c = 1 + 7 * k; righe.append(f"B {r[0]} {K[k]} {r[c]} {r[c+1]} {r[c+2]} {r[c+3]} {r[c+4]} {r[c+5]} {r[c+6]}")
    for c in ins["cont"]: righe.append(f"E {c['t']} contatto {K[c['i']]}-{K[c['j']]}, colpa a {K[c['g']] if c['g'] >= 0 else '-'}, regola {c['r']}, staccate a 0,5 m dopo {c['sep']} s")
    (p / f"scena-{P['seme']:05d}.txt").write_text("\n".join(righe) + "\n")
