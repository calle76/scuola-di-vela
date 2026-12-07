# Banco delle precedenze, tappa 1 (voce 102, docs/PROPOSTA-BANCO-PRECEDENZE.md, «Tappa 1 pronta per il via», 29 nov 2026). Non promuove né boccia:
# per ogni seme costruisce una scena di 25 s con due rivali guidati dalla loro guida, la corre insieme e con ciascuna barca da sola, e stampa una riga
# «SCENA {json}» con le misure; le legge tests/banco_leggi.py. Il gioco non cambia: legge solo ciò che il gioco tiene già (b.cedeA, R.prec, R.contLog).
#   Regata nei salti di Deriva (openItem ["r", 2]: regole 15, 16 e 18 accese), salti spenti, vento della regata (10 nodi da nord: i collaudi non lo cambiano,
#   dichiarato), giocatore e terzo rivale a 5 km. Seme fissato prima e dopo l'apertura (il carattere dei rivali si sorteggia lì, come collaudo_regola17).
#   I parametri della scena li sorteggia Python dal seme (uguali in ogni browser); il gioco usa __seed(seme).
#   F1 (semi dispari) incrocio con mure diverse, di bolina: A mure a dritta, B mure a sinistra, punto d'incontro a dA = 2-30 m da A, B sfasata di s = -8..8 m
#      lungo la sua rotta (s > 0: B passerebbe davanti), velocità 50-110% di U0.
#   F2 (semi pari) stesse mure a dritta affiancate, di bolina: B sottovento, A sopravento di g = 2-12 m, A avanti di a = -8..8 m, una delle due (sorteggiata)
#      converge verso l'altra di c = 0-20°, velocità 50-110% di U0. Il traverso della proposta passa alla tappa 2 (dichiarato prima di misurare): qui la boa
#      è di bolina e un rivale messo al traverso orzerebbe subito verso la boa, cioè un cambio di rotta che non fa parte della scena.
#   1 seme su 5 ha i parametri dentro le fasce delle scene pulite (aggiunto dopo le 20 scene di prova, prima di ogni misura: ne venivano 2 su 500 in F2).
#   Scene pulite (esito scritto ora dalle regole 10 e 11, F15 parafrasata): F1 con dA >= 10, |s| <= 3, velocità 80-110%: cede B (mure a sinistra, regola 10);
#      F2 con g 6-12, |a| <= 2, c <= 5, velocità 90-110% e differenza <= 10 punti: sta lontana A (sopravento, regola 11). Nessun contatto; se c'è, colpa a quella.
# Costanti nostre (ipotesi): DUR 25 s; U0 2,3 m/s (bolina, come collaudo_avversari1b); registrazione 10 al secondo.
# Uso: python tests/banco_precedenze.py --semi 1-20 [--file cartella] [--tappa 2] [--fam G2] [--v105 1,1,0.5] [--v104 1,2]   (tappa 2: tests/banco_tappa2.py)   (BROWSER=firefox; RADICE=copia del gioco)
#      --file: scrive un file per scena (righe B ed E, come le registrazioni ma più semplici) per guardare a mano i casi peggiori.
import asyncio, json, os, pathlib, random, sys
from playwright.async_api import async_playwright
RADICE = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parent.parent)
URL = (RADICE / "index.html").as_uri() + "#collaudo"
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
V105 = [float(x) for x in arg("--v105").split(",")] if arg("--v105") else None
V104 = [float(x) for x in arg("--v104").split(",")] if arg("--v104") else None  # --v104 M,T: voce 104 (PROPOSTA-VOCE-104.md), M 0 spenta, 1 A, 2 B, 3 A+B; T = T_MEM in s. Le scene escono con «mot»: i motivi dei cambi di idea  # --v105 A,B[,margine]: 0/1 la guida e la giuria della voce 105 (1.3.84), margine in metri
DUR, U0, HZ = 25, 2.3, 10
FAMIGLIA = arg("--fam")  # voce 124: per esempio --fam G2 (tappa 2) per lanciare solo quei semi
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
SCENA = """([P, solo]) => { const sv = __sv; sv.fast(0); __seed(P.seme); sv.openItem(["r", 2]); __seed(P.seme); sv.setShifts(null); if (P.v105 && sv.v105) sv.v105(...P.v105); if (P.v104 && sv.v104) sv.v104(...P.v104); sv.simTime = 0;
  const R = sv.R, D = Math.PI / 180, me = R.boats[0], av = R.boats.filter(b => !b.me), twd = sv.windAt(0, 0).twd, dt = 1 / 60;
  R.t = 120; R.phase = "race"; me.S.x += 5000; me.S.y += 5000;
  const up = [Math.sin(twd * D), -Math.cos(twd * D)], lat = [Math.cos(twd * D), Math.sin(twd * D)];
  const mk = R.mark, Pt = (a, l) => ({ x: mk.x - up[0] * a + lat[0] * l, y: mk.y - up[1] * a + lat[1] * l });
  const n1 = a => ((a % 360) + 540) % 360 - 180, fwd = h => [Math.sin(h * D), -Math.cos(h * D)], stb = h => [Math.cos(h * D), Math.sin(h * D)];
  const put = (b, p, h, u) => { Object.assign(b.S, { x: p.x, y: p.y, h: (h + 360) % 360, u, r: 0, heel: 0, capsized: false });
    Object.assign(b, { leg: 1, ocs: false, goStart: true, fin: null, dnf: false, rnd: 0, side: Math.sign(n1(twd - h)), boardT: 0, boardMax: 999, virando: false });
    if (b.ctl){ b.ctl.sheet = 0.15; b.ctl.tiller = 0; } };
  const [A, B, C] = av, lontano = (b, k) => put(b, { x: me.S.x + 300 * k, y: me.S.y }, twd - 50, 0);
  const hS = twd - 50, hP = twd + 50;
  if (P.fam === "F1"){
    const X = Pt(150, P.e), uA = P.fA * U0, uB = P.fB * U0, T = P.dA / uA, fs = fwd(hS), fp = fwd(hP);
    put(A, { x: X.x - fs[0] * P.dA, y: X.y - fs[1] * P.dA }, hS, uA);
    put(B, { x: X.x - fp[0] * (uB * T - P.s), y: X.y - fp[1] * (uB * T - P.s) }, hP, uB);
  } else {
    const Q = Pt(150, P.e), w = stb(hS), f = fwd(hS);
    put(B, Q, hS + (P.chi === "B" ? P.c : 0), P.fB * U0);
    put(A, { x: Q.x + w[0] * P.g + f[0] * P.a, y: Q.y + w[1] * P.g + f[1] * P.a }, hS - (P.chi === "A" ? P.c : 0), P.fA * U0);
  }
  lontano(C, 1); if (solo === "A") lontano(B, 2); if (solo === "B") lontano(A, 2);
  R.prec = {}; R.r16 = {}; R.contacts = {}; R.contLog = []; R.contColpa = {}; R.cambi104 = []; R.zzR = [];
  for (const b of R.boats){ delete b.zr; delete b.storiaH; delete b.tkP; delete b.virP; delete b.sgV; delete b.cedeA; delete b.rottaU; delete b.cedeDa; }
  const iA = R.boats.indexOf(A), iB = R.boats.indexOf(B), key = Math.min(iA, iB) + "-" + Math.max(iA, iB), pen0 = R.penList.length;
  const rec = [], ogni = Math.round(1 / (dt * HZ_)), Bs = [A, B];
  for (let n = 0; n * dt < DUR_ + 1e-9; n++){
    if (n % ogni === 0){ const p = R.prec[key];
      rec.push([+(n * dt).toFixed(2), ...Bs.flatMap(b => [+b.S.x.toFixed(2), +b.S.y.toFixed(2), +b.S.h.toFixed(1), +(b.S.u * 1.944).toFixed(2),
        b.cedeA === (b === A ? B : A) ? 1 : 0, b.virando ? 1 : 0, tackOf(b)]), p ? (p.ha === A ? 0 : 1) : -1, p && p.t > -1e8 ? +(p.t - 120).toFixed(2) : null,
        p && p.autore ? (p.autore === A ? 0 : 1) : -1]); }
    sv.run(dt, 1);
  }
  const cont = R.contLog.filter(c => (c.i === iA && c.j === iB) || (c.i === iB && c.j === iA)).map(c => Object.assign({ t: +(c.t - 120).toFixed(2), g: c.g === iA ? "A" : "B", r: c.r }, c.s114 ? { s114: c.i === iA ? c.s114 : c.s114.slice().reverse(), c114: c.i === iA ? c.c114 : c.c114.slice().reverse() } : {})); /* 1.4.9 (voce 114): stato di A e B nel contatto */
  const zr = (R.zzR || []).filter(z => z[1] === iA || z[1] === iB).map(z => [+(z[0] - 120).toFixed(2), z[1] === iA ? "A" : "B", z[2] || null]); /* 1.4.9 (voce 114): zig-zag di rotta; 1.4.10 il riassunto della sonda */
  const mot = (R.cambi104 || []).filter(c => c[1] === iA || c[1] === iB).map(c => [+(c[0] - 120).toFixed(2), c[1] === iA ? "A" : "B", c[2]]); /* voce 104 */
  return { zr, esM: R.esM || null, mot, rec, cont, pen: R.penList.slice(pen0), up, car: Bs.map(b => (b.char || "") + " " + Math.round((b.ai && b.ai.up) || 0)), nomi: Bs.map(b => b.name) }; }"""
SCENA = SCENA.replace("DUR_", str(DUR)).replace("HZ_", str(HZ)).replace("U0", str(U0))

def parametri(seme):
    r = random.Random(seme); P = {"seme": seme, "fam": "F1" if seme % 2 else "F2", "e": round(r.uniform(-10, 10), 2)}
    q = r.random() < 0.2  # 1 seme su 5 sorteggiato dentro le fasce pulite (aggiunto dopo le 20 scene di prova dello strumento, prima della misura: altrimenti F2 ne aveva 2 su 500)
    if P["fam"] == "F1":
        P.update(dA=round(r.uniform(10 if q else 2, 30), 2), s=round(r.uniform(-3, 3) if q else r.uniform(-8, 8), 2), fA=round(r.uniform(0.8 if q else 0.5, 1.1), 3), fB=round(r.uniform(0.8 if q else 0.5, 1.1), 3))
        P["pulita"] = P["dA"] >= 10 and abs(P["s"]) <= 3 and min(P["fA"], P["fB"]) >= 0.8; P["atteso"] = {"cede": "B", "r": 10}
    else:
        P.update(g=round(r.uniform(6 if q else 2, 12), 2), a=round(r.uniform(-2, 2) if q else r.uniform(-8, 8), 2), c=round(r.uniform(0, 5 if q else 20), 1), chi=r.choice("AB"),
                 fA=round(r.uniform(0.9 if q else 0.5, 1.1), 3))
        P["fB"] = round(min(1.1, max(0.9, P["fA"] + r.uniform(-0.1, 0.1))) if q else r.uniform(0.5, 1.1), 3)
        P["pulita"] = 6 <= P["g"] and abs(P["a"]) <= 2 and P["c"] <= 5 and min(P["fA"], P["fB"]) >= 0.9 and abs(P["fA"] - P["fB"]) <= 0.1; P["atteso"] = {"cede": "A", "r": 11}
    return P

N1 = lambda a: (a + 540) % 360 - 180
# colonne di rec: 0 t; A: 1 x 2 y 3 h 4 nodi 5 cede 6 vira 7 mure; B: 8-14 uguali; 15 ha (0 A, 1 B, -1 nessuna); 16 istante dell'ultimo cambio; 17 autore
COL = {"A": 1, "B": 8}

def misure(P, ins, soli):
    rec = ins["rec"]; out = {k: P[k] for k in P}; out["car"] = ins["car"]; out["cont"] = ins["cont"]; out["pen"] = ins["pen"]; out["zr"] = ins.get("zr", []); out["esM"] = ins.get("esM")  # voce 114, proposta M: perché finiscono le manovre ricordate (solo con la patch)
    d = [((r[1] - r[8]) ** 2 + (r[2] - r[9]) ** 2) ** 0.5 for r in rec]; k = min(range(len(d)), key=d.__getitem__)
    tc = ins["cont"][0]["t"] if ins["cont"] else rec[k][0]; out["dMin"] = round(d[k], 2); out["tCPA"] = tc
    ha0 = next((r[15] for r in rec if r[15] >= 0), -1); out["ha0"] = "AB"[ha0] if ha0 >= 0 else None
    up = ins["up"]; L = 4.2
    for x in "AB":
        c = COL[x]; o = COL["B" if x == "A" else "A"]; sol = soli[x]["rec"]
        prog = lambda R_: (R_[-1][c] - R_[0][c]) * up[0] + (R_[-1][c + 1] - R_[0][c + 1]) * up[1]
        pi, ps = prog(rec), prog(sol); vmg = ps / DUR if ps > 0.5 else None
        ced = [r[0] for r in rec if r[c + 4] and r[0] <= tc]
        lento, pian = 0, 0
        for r in rec:
            lento = lento + 1 / HZ if r[c + 3] < 0.5 else 0
            if abs(lento - 5) < 1e-6: pian += 1
        vir = lambda R_: sum(1 for a, b in zip(R_, R_[1:]) if a[c + 6] != b[c + 6])
        scost = max(((a[c] - b[c]) ** 2 + (a[c + 1] - b[c + 1]) ** 2) ** 0.5 for a, b in zip(rec, sol))
        dev = max([abs(N1(a[c + 2] - b[c + 2])) for a, b, dd in zip(rec, sol, d) if a[0] <= tc and dd < 15] or [0])
        tg = [r for a, r in zip(rec, rec[1:]) if a[c + 4] != r[c + 4]]  # cambi di idea: lo stato «cede all'altra» si accende o si spegne
        zz = False
        for i in range(len(tg) - 2):
            if tg[i + 2][0] - tg[i][0] <= 10:
                ok = True
                for p, q in zip(tg[i:i + 2], tg[i + 1:i + 3]):
                    hs = [r[c + 2] for r in rec if p[0] <= r[0] <= q[0]]; h0 = hs[0]
                    if max(abs(N1(h - h0)) for h in hs) < 10: ok = False
                if ok: zz = True; break
        out[x] = {"cede": len(ced) > 0, "anticipo": round(tc - ced[0], 1) if ced else None, "perso": round((ps - pi) / vmg, 2) if vmg else None,
                  "piantate": pian, "virIns": vir(rec), "virSola": vir(sol), "scost": round(scost, 1), "dev16": round(dev, 1), "cambi": len(tg), "zigzag": zz, "zigzagR": sum(1 for z in ins.get("zr", []) if z[1] == x)}
    # controlli c1-c3 su ogni contatto (ognuno dice se ha guardato un caso)
    ctl = []
    for ct in ins["cont"]:
        g, o = ct["g"], "B" if ct["g"] == "A" else "A"; cg, co = COL[g], COL[o]
        prima = [r for r in rec if ct["t"] - 3 <= r[0] <= ct["t"]]; r = prima[-1]
        import math
        hg = math.radians(r[cg + 2]); rx, ry = r[co] - r[cg], r[co + 1] - r[cg + 1]
        lungo, lato = rx * math.sin(hg) - ry * math.cos(hg), rx * math.cos(hg) + ry * math.sin(hg)
        dritta = max(abs(N1(q[cg + 2] - prima[0][cg + 2])) for q in prima) < 5
        if r[cg + 6] == r[co + 6] and lungo < -L / 2 and abs(lato) < L:  # c1: urtata da dietro con le stesse mure
            ctl.append({"c": "c1", "ok": not dritta, "t": ct["t"]})
        due = [q for q in rec if ct["t"] - 2 <= q[0] <= ct["t"] and q[15] >= 0]
        if due and ct["r"] in (10, 11, 12, 13):  # c2: precedenza di base stabile nei 2 s prima, colpa coerente
            has = {q[15] for q in due}
            if len(has) == 1: ctl.append({"c": "c2", "ok": "AB"[has.pop()] != g, "t": ct["t"]})
        if ct["r"] == 15:  # c3: la 15 solo entro T15 (5,2 s) da un cambio di precedenza
            ult = [q[16] for q in rec if q[0] <= ct["t"] and q[16] is not None]
            ctl.append({"c": "c3", "ok": bool(ult) and ct["t"] - ult[-1] < 5.2 + 0.1, "t": ct["t"]})
    out["ctl"] = ctl
    return out

def file_scena(cart, P, ins):
    p = pathlib.Path(cart); p.mkdir(parents=True, exist_ok=True)
    righe = ["# banco delle precedenze, tappa 1: " + json.dumps(P, ensure_ascii=False), "# B t barca x y prua nodi cede vira mure | E t testo",
             "# rivali: " + json.dumps(list(zip(ins["nomi"], ins["car"])), ensure_ascii=False)]
    prima = None
    for r in ins["rec"]:
        for x in "AB":
            c = COL[x]; righe.append(f"B {r[0]} {x} {r[c]} {r[c+1]} {r[c+2]} {r[c+3]} {r[c+4]} {r[c+5]} {r[c+6]}")
        st = (r[5], r[12], r[15])
        if st != prima: righe.append(f"E {r[0]} A cede {r[5]}, B cede {r[12]}, precedenza a {'AB'[r[15]] if r[15] >= 0 else '-'} dal {r[16]}"); prima = st
    for c in ins["cont"]: righe.append(f"E {c['t']} contatto, colpa a {c['g']}, regola {c['r']}")
    for t in ins["pen"]: righe.append("E # " + t)
    (p / f"scena-{P['seme']:05d}.txt").write_text("\n".join(righe) + "\n")

async def main():
    a, z = (int(x) for x in arg("--semi", "1-10").split("-")); cart = arg("--file"); tappa = int(arg("--tappa", "1"))
    if tappa >= 2:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import banco_tappa2 as T2
    if tappa == 3: import banco_tappa3 as T3  # 30 nov (voce 102, tappa 3): F6 partenza, F3c e F4c convergenti
    async with async_playwright() as pw:
        b = await getattr(pw, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        async def corri(P, solo, scena=SCENA):
            if V104: P = dict(P, v104=V104)
            if V105: P = dict(P, v105=V105)  # voce 105: interruttori della guida e della giuria (e margine), uguali in tutte le corse della scena
            pg = await b.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
            await pg.goto(URL); await pg.wait_for_timeout(150); r = await pg.evaluate(scena, [P, solo]); await pg.close(); return r
        for s in range(a, z + 1):
            if FAMIGLIA and FAMIGLIA != (("F2" if s % 2 == 0 else "F1") if tappa == 1 else T2.FAM[s % 6] if tappa == 2 else T3.FAM[s % 3]): continue  # --fam: solo i semi di una famiglia (voce 124)
            if tappa == 1:
                P = parametri(s); ins = await corri(P, None); soli = {"A": await corri(P, "A"), "B": await corri(P, "B")}
                if cart: file_scena(cart, P, ins)
                m = misure(P, ins, soli); m["mot"] = ins.get("mot", [])
                print("SCENA " + json.dumps(m, ensure_ascii=False, separators=(",", ":")), flush=True); continue
            if tappa == 3 and T3.FAM[s % 3] == "F6":
                P = T3.parametri6(s); ins = await corri(P, None, T3.SCENA6); out = T3.misure6(P, ins); out["mot"] = []
                if cart: T3.file_scena6(cart, P, ins)
                print("SCENA " + json.dumps(out, ensure_ascii=False, separators=(",", ":")), flush=True); continue
            P = T3.parametri3(s) if tappa == 3 else T2.parametri2(s); ins = await corri(P, None, T2.SCENA2); riv = [q["k"] for q in P["barche"] if q["k"] != "G"]
            soli = {k: await corri(P, [k], T2.SCENA2) for k in riv}
            out = T2.misure2(P, ins, soli); out["mot"] = ins.get("mot", [])
            if cart: T2.file_scena2(cart, P, ins)
            if ins["cont"]:  # c4 e c5: la stessa scena un passo avanti e, per F3, specchiata; si confronta il primo contatto della stessa coppia
                c0 = ins["cont"][0]
                prove = [("c4", T2.passo(P))] + ([("c5", T2.specchio(P))] if P["fam"] in ("F3", "G3") or tappa == 3 else [])
                for nome, Q in prove:
                    alt = await corri(Q, None, T2.SCENA2)
                    if cart: T2.file_scena2(cart, Q, alt)
                    c1 = next((c for c in alt["cont"] if {c["i"], c["j"]} == {c0["i"], c0["j"]} and abs(c["t"] - c0["t"]) <= 1), None)
                    if c1: out["ctl"].append({"c": nome, "ok": c1["g"] == c0["g"] and c1["r"] == c0["r"], "t": c0["t"], "altro": [P["barche"][c1["g"]]["k"], c1["r"]]})
                    else: out["ctl"].append({"c": nome, "caso": False, "t": c0["t"]})
            print("SCENA " + json.dumps(out, ensure_ascii=False, separators=(",", ":")), flush=True)
        await b.close()
    print("errori pagina:", errs[:3]); sys.exit(1 if errs else 0)
asyncio.run(main())
