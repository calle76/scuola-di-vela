# Banco delle precedenze, tappa 2 (voce 102, docs/PROPOSTA-BANCO-PRECEDENZE.md, «Tappa 2: criteri scritti prima di misurare»). Lo usa
# tests/banco_precedenze.py con --tappa 2; da solo non si lancia. Famiglie per resto del seme diviso 6: F3 sorpasso da dietro (bolina, lasco, poppa),
# F4 virata davanti, F5 boa (2 o 3 barche, 70 s), G1 G2 G3 col giocatore (prua e scotta fisse, semaforo acceso).
# Le posizioni le calcola Python nel «sistema del vento»: x di lato (positivo a destra guardando il vento), y verso il vento, prue rispetto al vento
# (negative = mure a dritta), riferite alla boa (rif «boa») o al punto dell'arrivo di collaudo_regola17 (rif «arrivo»). Così specchio (c5) e passo in
# avanti (c4) sono solo conti sui parametri. Velocità di riferimento a 10 nodi (polare.js: 45° 5,2, 110° 6,0, 180° 4,5 nodi), nostre: bolina 2,3 m/s
# (come la tappa 1), lasco 3,1, poppa 2,3.
import json, math, random
U = {"bolina": 2.3, "lasco": 3.1, "poppa": 2.3}; HREL = {"bolina": -50, "lasco": -106, "poppa": -170}
L, ZONA, G17 = 4.2, 12.6, 5
FAM = ["F3", "F4", "F5", "G1", "G2", "G3"]
SCENA2 = """([P, solo]) => { const sv = __sv; sv.fast(0); __seed(P.seme); sv.openItem(["r", 2]); __seed(P.seme); sv.setShifts(null); if (P.v105 && sv.v105) sv.v105(...P.v105); if (P.v104 && sv.v104) sv.v104(...P.v104); sv.simTime = 0;
  const R = sv.R, D = Math.PI / 180, me = R.boats[0], av = R.boats.filter(b => !b.me), twd = sv.windAt(0, 0).twd, dt = 1 / 60;
  R.t = 120; R.phase = "race";
  const up = [Math.sin(twd * D), -Math.cos(twd * D)], lat = [Math.cos(twd * D), Math.sin(twd * D)], n1 = a => ((a % 360) + 540) % 360 - 180;
  const ref = P.rif === "boa" ? { x: R.mark.x, y: R.mark.y } : (([x, y]) => ({ x, y }))(sv.fromWF(av[0].startX * 0.8, 0));
  const W = (x, y) => ({ x: ref.x + lat[0] * x + up[0] * y, y: ref.y + lat[1] * x + up[1] * y });
  const slot = { A: av[0], B: av[1], C: av[2], G: me }, usati = P.barche.map(q => slot[q.k]);
  const put = (b, p, h, u, leg) => { Object.assign(b.S, { x: p.x, y: p.y, h: (h + 360) % 360, u, r: 0, heel: 0, capsized: false });
    Object.assign(b, { leg, ocs: false, goStart: true, fin: null, dnf: false, rnd: 0, side: Math.sign(n1(twd - h)), boardT: 0, boardMax: 999, virando: false });
    if (b.ctl){ b.ctl.sheet = 0.15; b.ctl.tiller = 0; } };
  let far = 1; for (const b of R.boats) if (!usati.includes(b)) put(b, { x: ref.x + 5000 + 300 * far++, y: ref.y + 5000 }, twd - 50, 0, 1);
  P.barche.forEach((q, k) => { const b = slot[q.k], leg = q.leg === "arrivo" ? R.marks.length + 1 : 1;
    if (solo && !solo.includes(q.k)){ put(b, { x: ref.x + 5000 + 300 * far++, y: ref.y + 5000 }, twd - 50, 0, 1); return; }
    put(b, W(q.x, q.y), twd + q.h, q.u, leg); if (q.vira) b.side = -b.side; });
  R.prec = {}; R.r16 = {}; R.contacts = {}; R.contLog = []; R.contColpa = {}; R.cambi104 = []; R.zzR = []; R.zona = {}; R.zonaFatta = {}; R.semUntil = 1e9; sv.ctl.tiller = 0; sv.ctl.sheet = 0.6;
  for (const b of R.boats){ for (const k of ["zr", "storiaH", "tkP", "virP", "sgV", "cedeA", "rottaU", "cedeDa", "tk18", "v183", "p2", "virT"]) delete b[k]; }
  const iG = P.barche.map(q => R.boats.indexOf(slot[q.k])), lab = i => iG.indexOf(i), coppie = [];
  for (let a = 0; a < usati.length; a++) for (let c = a + 1; c < usati.length; c++) coppie.push([a, c]);
  const g = P.barche.findIndex(q => q.k === "G"), gq = P.barche[g], semC = { verde: 1, rosso: 2, giallo: 3 };
  const rec = [], ogni = Math.round(1 / (dt * 10)), pen0 = R.penList.length;
  for (let n = 0; n * dt < P.dur + 1e-9; n++){
    if (g >= 0){ me.S.h = (twd + gq.h + 360) % 360; me.S.r = 0; if (gq.fu){ const o = slot[gq.fu]; me.S.u = o.S.u * gq.fu_k; } else me.S.u = gq.u; }
    if (n % ogni === 0){
      const riga = [+(n * dt).toFixed(2)];
      for (const b of usati){ const dx = b.S.x - ref.x, dy = b.S.y - ref.y;
        riga.push(+(dx * lat[0] + dy * lat[1]).toFixed(2), +(dx * up[0] + dy * up[1]).toFixed(2), +n1(b.S.h - twd).toFixed(1), +(b.S.u * 1.944).toFixed(2),
          b.cedeA ? usati.indexOf(b.cedeA) : -1, b.virando ? 1 : 0, tackOf(b), b.leg); }
      for (const [a, c] of coppie){ const ia = R.boats.indexOf(usati[a]), ic = R.boats.indexOf(usati[c]), key = Math.min(ia, ic) + "-" + Math.max(ia, ic), p = R.prec[key], z = R.zona[key];
        riga.push(p ? usati.indexOf(p.ha) : -1, p && p.t > -1e8 ? +(p.t - 120).toFixed(2) : null, p && p.autore ? usati.indexOf(p.autore) : -1, z ? usati.indexOf(z.deve) : -1); }
      riga.push(semC[R.sem] || 0); rec.push(riga); }
    sv.run(dt, 1);
  }
  const cont = R.contLog.filter(c => lab(c.i) >= 0 && lab(c.j) >= 0).map(c => Object.assign({ t: +(c.t - 120).toFixed(2), i: lab(c.i), j: lab(c.j), g: lab(c.g), r: c.r }, c.s114 ? { s114: c.s114, c114: c.c114 } : {})); /* 1.4.9 (voce 114): stati di i e j */
  const zr = (R.zzR || []).filter(z => lab(z[1]) >= 0).map(z => [+(z[0] - 120).toFixed(2), P.barche[lab(z[1])].k, z[2] || null]); /* 1.4.9 (voce 114): zig-zag di rotta */
  const mot = (R.cambi104 || []).filter(c => lab(c[1]) >= 0).map(c => [+(c[0] - 120).toFixed(2), P.barche[lab(c[1])].k, c[2]]); /* voce 104 */
  return { zr, mot, rec, cont, pen: R.penList.slice(pen0), car: usati.map(b => b.me ? "giocatore" : (b.char || "") + " " + Math.round((b.ai && b.ai.up) || 0)), nomi: usati.map(b => b.name) }; }"""

def fwd(h): return (math.sin(math.radians(h)), math.cos(math.radians(h)))
def sinistra(h): return (-math.cos(math.radians(h)), math.sin(math.radians(h)))  # lato sinistro della prua, nel sistema del vento

def parametri2(seme):
    r = random.Random(seme); fam = FAM[seme % 6]; q = r.random() < 0.2; P = {"seme": seme, "fam": fam, "tappa": 2, "pulita": False, "atteso": None}
    if fam == "F3":
        an = r.choice(["bolina", "lasco", "poppa"]); h = HREL[an]; u0 = U[an]
        # stretta dopo il gruppo di guardia (0 contatti su 200 con dietro 6-20 m, di lato ±8 m, A 50-90%, B 90-110%), dichiarato prima di rimisurare
        gap = r.uniform(6, 10) if q else r.uniform(3, 10); lt = r.uniform(-1, 1) if q else r.uniform(-5, 5); fA = r.uniform(0.5, 0.7) if q else r.uniform(0.5, 0.8); fB = r.uniform(0.95, 1.1)
        if an == "bolina": ax, ay, rif = r.uniform(-10, 10), -150.0, "boa"
        else: f = fwd(h); ax, ay, rif = -f[0] * 400, -f[1] * 400, "arrivo"
        f, s = fwd(h), sinistra(h)  # mure a dritta: il vento viene da destra, sottovento è a sinistra della prua
        bx, by = ax - f[0] * gap + s[0] * lt, ay - f[1] * gap + s[1] * lt; leg = "boa" if rif == "boa" else "arrivo"
        P.update(an=an, gap=round(gap, 2), lat=round(lt, 2), fA=round(fA, 3), fB=round(fB, 3), rif=rif, dur=40, f3s=0 <= lt <= 2 * L,
                 barche=[{"k": "A", "x": ax, "y": ay, "h": h, "u": fA * u0, "leg": leg}, {"k": "B", "x": bx, "y": by, "h": h, "u": fB * u0, "leg": leg}])
        P["pulita"] = 6 <= gap and abs(lt) <= 1 and fA <= 0.7; P["atteso"] = {"cede": "B", "r": [12]}
    elif fam == "F4":
        # minimo da 2-3 m a 4,5 m dopo il gruppo di guardia: sotto una lunghezza le barche si toccavano già messe in acqua (dichiarato)
        g_ = r.uniform(4.5, 10) if q else r.uniform(4.5, 30); lt = r.uniform(-1, 1) if q else r.uniform(-5, 5); dh = 0 if q else r.uniform(-10, 10)
        fA, fB = r.uniform(0.8, 1.1), r.uniform(0.8, 1.1); Qx = r.uniform(-10, 10); f, s = fwd(-50 + dh), sinistra(-50 + dh)
        P.update(g=round(g_, 2), lat=round(lt, 2), dh=round(dh, 1), fA=round(fA, 3), fB=round(fB, 3), rif="boa", dur=25,
                 barche=[{"k": "A", "x": Qx, "y": -150.0, "h": 50, "u": fA * U["bolina"], "leg": "boa", "vira": True},
                         {"k": "B", "x": Qx - f[0] * g_ + s[0] * lt, "y": -150.0 - f[1] * g_ + s[1] * lt, "h": -50 + dh, "u": fB * U["bolina"], "leg": "boa"}])
        P["pulita"] = 4.5 <= g_ <= 10 and abs(lt) <= 1 and dh == 0; P["atteso"] = {"cede": "A", "r": [13, 15]}
    elif fam == "F5":
        n = r.choice([2, 3]); a1 = r.uniform(15, 50); da = r.uniform(-4, 6); dl = r.uniform(4, 10); k1 = r.uniform(0.6, 1.2); bs = []
        for k, kk in enumerate("ABC"[:n]):
            a = a1 + k * da; bs.append({"k": kk, "x": a * math.tan(math.radians(50)) * k1 + k * dl, "y": -a, "h": -50, "u": r.uniform(0.8, 1.1) * U["bolina"], "leg": "boa"})
        P.update(n=n, a1=round(a1, 1), da=round(da, 2), dl=round(dl, 2), k1=round(k1, 3), rif="boa", dur=70, barche=bs)
    elif fam in ("G1", "G2"):
        dA = r.uniform(10, 30); s_ = r.uniform(-4, 4); fA, fB = r.uniform(0.8, 1.1), r.uniform(0.8, 1.1); e = r.uniform(-10, 10)
        uA, uB = fA * U["bolina"], fB * U["bolina"]; T = dA / uA; X = (e, -150.0); fs, fp = fwd(-50), fwd(50)
        dr = {"x": X[0] - fs[0] * dA, "y": X[1] - fs[1] * dA, "h": -50, "u": uA, "leg": "boa"}; sn = {"x": X[0] - fp[0] * (uB * T - s_), "y": X[1] - fp[1] * (uB * T - s_), "h": 50, "u": uB, "leg": "boa"}
        if fam == "G1": bs = [dict(dr, k="G"), dict(sn, k="B")]; P["atteso"] = {"cede": "B", "r": [10]}
        else: bs = [dict(sn, k="G"), dict(dr, k="B")]; P["atteso"] = {"cede": "G", "r": [10]}
        P.update(dA=round(dA, 2), s=round(s_, 2), fA=round(fA, 3), fB=round(fB, 3), rif="boa", dur=25, barche=bs, pulita=True)
    else:  # G3: il rivale B supera da sottovento il giocatore G al lasco, come collaudo_regola17 «dietro» ma entro 2 lunghezze di lato
        lt = r.uniform(1, 2 * L); gap = r.uniform(4, 12); conv = r.uniform(0, 5); fu = r.uniform(0.90, 0.97); h = HREL["lasco"]; f, s = fwd(h), sinistra(h)
        bx, by = -f[0] * 400, -f[1] * 400; gx, gy = bx + f[0] * gap - s[0] * lt, by + f[1] * gap - s[1] * lt
        P.update(lat=round(lt, 2), gap=round(gap, 2), conv=round(conv, 2), fu=round(fu, 3), rif="arrivo", dur=40, f3s=True,
                 barche=[{"k": "G", "x": gx, "y": gy, "h": h - conv, "u": 0.9 * U["lasco"], "fu": "B", "fu_k": fu, "leg": "arrivo"},
                         {"k": "B", "x": bx, "y": by, "h": h, "u": U["lasco"] * 1.0, "leg": "arrivo"}])
    return P

def specchio(P):  # c5: la scena specchiata, mure a sinistra
    Q = json.loads(json.dumps(P)); Q["specchio"] = True
    for b in Q["barche"]: b["x"], b["h"] = -b["x"], -b["h"]
    return Q
def passo(P):  # c4: la seconda barca avanti di un passo (1/60 s di strada lungo la sua prua)
    Q = json.loads(json.dumps(P)); Q["passo"] = True; b = Q["barche"][1]; f = fwd(b["h"]); b["x"] += f[0] * b["u"] / 60; b["y"] += f[1] * b["u"] / 60
    return Q

N1 = lambda a: (a + 540) % 360 - 180
def col(nb, k): return 1 + 8 * k
def cop(nb, a, c):
    cs = [(i, j) for i in range(nb) for j in range(i + 1, nb)]; return 1 + 8 * nb + 4 * cs.index((min(a, c), max(a, c)))

def misure2(P, ins, soli):
    rec, nb = ins["rec"], len(P["barche"]); K = [b["k"] for b in P["barche"]]; out = {k: v for k, v in P.items() if k != "barche"}
    out.update(zr=ins.get("zr", []), car=ins["car"], cont=[dict(c, i=K[c["i"]], j=K[c["j"]], g=K[c["g"]]) for c in ins["cont"]], pen=ins["pen"])
    ins_c = ins["cont"]; tf = rec[-1][0]
    if nb >= 2:
        c0 = cop(nb, 0, 1); d = [math.hypot(r[1] - r[9], r[2] - r[10]) for r in rec]; k = min(range(len(d)), key=d.__getitem__)
        tc = ins_c[0]["t"] if ins_c else rec[k][0]; out["dMin"], out["tCPA"] = round(d[k], 2), tc
        ha0 = next((r[c0] for r in rec if r[c0] >= 0), -1); out["ha0"] = K[ha0] if ha0 >= 0 else None
    B = {}
    for k in range(nb):
        c = col(nb, k); kk = K[k]; m = {}
        lento, pian = 0, 0
        for r in rec:
            lento = lento + 0.1 if r[c + 3] < 0.5 else 0
            if abs(lento - 5) < 1e-6: pian += 1
        m["piantate"] = pian
        tg = [r for a, r in zip(rec, rec[1:]) if a[c + 4] != r[c + 4]]; m["cambi"] = len(tg); zz = False
        for i in range(len(tg) - 2):
            if tg[i + 2][0] - tg[i][0] <= 10 and all(max(abs(N1(h[c + 2] - p[c + 2])) for h in rec if p[0] <= h[0] <= q_[0]) >= 10 for p, q_ in zip(tg[i:i + 2], tg[i + 1:i + 3])): zz = True; break
        m["zigzag"] = zz; m["zigzagR"] = sum(1 for z in ins.get("zr", []) if z[1] == kk); m["cede"] = any(r[c + 4] >= 0 for r in rec)
        if kk in soli:
            sol = soli[kk]["rec"]; sc = c  # nella corsa da sola le altre sono lontane ma registrate: stessa colonna
            m["scost"] = round(max(math.hypot(a[c] - b_[sc], a[c + 1] - b_[sc + 1]) for a, b_ in zip(rec, sol)), 1)
            dev = [abs(N1(a[c + 2] - b_[sc + 2])) for a, b_ in zip(rec, sol)]; m["devMax"] = round(max(dev), 1)
            if P["rif"] == "boa" and P["fam"] != "F5":
                pi, ps = rec[-1][c + 1] - rec[0][c + 1], sol[-1][sc + 1] - sol[0][sc + 1]
            else:  # verso il riferimento (arrivo o boa): distanza guadagnata
                dd = lambda R_, cc: math.hypot(R_[0][cc], R_[0][cc + 1]) - math.hypot(R_[-1][cc], R_[-1][cc + 1]); pi, ps = dd(rec, c), dd(sol, sc)
            m["perso"] = round((ps - pi) / (ps / tf), 2) if ps > 0.5 else None
            m["virIns"] = sum(1 for a, b_ in zip(rec, rec[1:]) if a[c + 6] != b_[c + 6]); m["virSola"] = sum(1 for a, b_ in zip(sol, sol[1:]) if a[sc + 6] != b_[sc + 6])
            m["_hsola"] = [b_[sc + 2] for b_ in sol]
        if P["fam"] == "F5":
            gir = next((r[0] for r in rec if r[c + 7] >= 2), None); m["girata"] = gir
            vic = [r for r in rec if r[c + 4] >= 0 and math.hypot(r[c], r[c + 1]) < 40 and r[c + 7] == 1]; m["cedeBoa"] = bool(vic)
            t0 = next((r[0] for r in rec if r[c + 4] >= 0 and math.hypot(r[c], r[c + 1]) < ZONA and r[c + 7] == 1), None)
            m["discesa"] = round(max([-r[c + 1] for r in rec if t0 is not None and r[0] >= t0 and r[c + 7] == 1] or [0]), 1) if t0 is not None else None
            t1 = next((r[0] for r in rec if math.hypot(r[c], r[c + 1]) < 15 and r[c + 7] == 1), None)
            m["lato"] = round(max([abs(r[c]) for r in rec if t1 is not None and r[0] >= t1 and r[c + 7] == 1] or [0]), 1) if t1 is not None else None
            sp = 0.0  # 49 B: ha diritto allo spazio e cede lo stesso a chi glielo deve
            for r in rec:
                for o in range(nb):
                    if o == k: continue
                    z = r[cop(nb, k, o) + 3]
                    if z == o and r[c + 4] == o: sp += 0.1
            m["cedeConSpazio"] = round(sp, 1)
        B[kk] = m
    out["barche"] = B
    ctl = []
    for ct in ins_c:
        g, o = ct["g"], ct["j"] if ct["g"] == ct["i"] else ct["i"]; cg, co = col(nb, g), col(nb, o); pr = cop(nb, ct["i"], ct["j"])
        prima = [r for r in rec if ct["t"] - 3 <= r[0] <= ct["t"]]
        if not prima: continue
        r = prima[-1]; hg = math.radians(r[cg + 2]); rx, ry = r[co] - r[cg], r[co + 1] - r[cg + 1]
        lungo, lato = rx * math.sin(hg) + ry * math.cos(hg), rx * math.cos(hg) - ry * math.sin(hg)
        dritta = max(abs(N1(q_[cg + 2] - prima[0][cg + 2])) for q_ in prima) < 5
        if r[cg + 6] == r[co + 6] and lungo < -L / 2 and abs(lato) < L: ctl.append({"c": "c1", "ok": not dritta, "t": ct["t"]})
        due = [q_ for q_ in rec if ct["t"] - 2 <= q_[0] <= ct["t"] and q_[pr] >= 0]
        if due and ct["r"] in (10, 11, 12, 13) and len({q_[pr] for q_ in due}) == 1: ctl.append({"c": "c2", "ok": due[0][pr] != g, "t": ct["t"]})
        if "G" in K and K.index("G") in (ct["i"], ct["j"]):  # c2 col semaforo vero
            sm = {q_[-1] for q_ in rec if ct["t"] - 2 <= q_[0] <= ct["t"]}
            if sm in ({1}, {2}): ctl.append({"c": "c2s", "ok": (K[g] == "G") == (sm == {2}), "t": ct["t"], "sem": "rosso" if sm == {2} else "verde"})
        if ct["r"] == 15:  # la registrazione è a 10 al secondo: un cambio nello stesso passo del contatto non si vede; si guarda la prima riga dopo il contatto
            ult = [q_[pr + 1] for q_ in rec if q_[0] <= ct["t"] + 0.1 and q_[pr + 1] is not None]
            ist = bool(ult) and ult[-1] > ct["t"] - 0.1
            ctl.append({"c": "c3", "ok": bool(ult) and ct["t"] - ult[-1] < 5.3, "t": ct["t"], "istante": ist})
        if P.get("f3s") and ct["r"] not in (18,):  # regola 17: la sottovento sopra la sua rotta da sola di più di G17 nei 3 s prima
            sv_ = "B"; kb = K.index(sv_); cb = col(nb, kb); hs = B.get(sv_, {}).get("_hsola")
            if hs:
                sopra = max(abs(hs[int(round(q_[0] * 10))]) - abs(q_[cb + 2]) for q_ in prima if int(round(q_[0] * 10)) < len(hs))
                ctl.append({"c": "r17", "cambia": sopra > G17 and K[g] != sv_, "sopra": round(sopra, 1), "t": ct["t"], "giocatore": K[g] == "G"})
    out["ctl"] = ctl
    for m in B.values(): m.pop("_hsola", None)
    return out

def file_scena2(cart, P, ins):
    import pathlib
    p = pathlib.Path(cart); p.mkdir(parents=True, exist_ok=True); K = [b["k"] for b in P["barche"]]; nb = len(K)
    righe = ["# banco delle precedenze, tappa 2: " + json.dumps({k: v for k, v in P.items() if k != "barche"}, ensure_ascii=False), "# barche: " + json.dumps(P["barche"]),
             "# B t barca x y prua(dal vento) nodi cede_a vira mure lato | E t testo; x, y in metri nel sistema del vento dal riferimento", "# " + json.dumps(list(zip(ins["nomi"], ins["car"])), ensure_ascii=False)]
    prima = None
    for r in ins["rec"]:
        for k in range(nb):
            c = col(nb, k); righe.append(f"B {r[0]} {K[k]} {r[c]} {r[c+1]} {r[c+2]} {r[c+3]} {K[r[c+4]] if r[c+4] >= 0 else '-'} {r[c+5]} {r[c+6]} {r[c+7]}")
        st = tuple(r[col(nb, k) + 4] for k in range(nb)) + tuple(r[1 + 8 * nb:])
        if st != prima: righe.append(f"E {r[0]} cede: " + ", ".join(f"{K[k]}→{K[r[col(nb, k) + 4]] if r[col(nb, k) + 4] >= 0 else '-'}" for k in range(nb)) + f" | coppie {r[1 + 8 * nb:]}"); prima = st
    for c in ins["cont"]: righe.append(f"E {c['t']} contatto {K[c['i']]}-{K[c['j']]}, colpa a {K[c['g']]}, regola {c['r']}")
    for t in ins["pen"]: righe.append("E # " + t)
    (p / f"scena-{P['seme']:05d}{'-specchio' if P.get('specchio') else ''}{'-passo' if P.get('passo') else ''}.txt").write_text("\n".join(righe) + "\n")
