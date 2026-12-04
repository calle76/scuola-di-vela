# Banco della giuria coi casi ufficiali (voce 139, docs/PROPOSTA-VOCE-139.md; F177, World Sailing Case Book 2025-2028, mappa in docs/CASE-BOOK-MAPPA.md).
# Le barche di un caso, in una regata di Deriva (regole 15, 16 e 18 accese), guidate su ROTTE FISSE: prua, velocità e manovre scritte per ogni barca
# (la guida dei rivali e la fisica non decidono niente: ogni passo la barca è rimessa dove la scena la vuole). Si misura solo la giuria: a ogni contatto
# chi prende la colpa e con che regola, e ogni 0,1 s chi deve cedere (chiCede1516, la funzione del semaforo). Le scene sono in tests/banco_casi_scene.py.
# Ogni scena: 8 varianti (la 0 senza scostamenti) e ognuna anche specchiata = 16 prove. Criteri e soglie nella proposta, scritti prima di misurare.
# Uso: python tests/banco_casi.py [--scene c7,c30] [--varianti 8] [--senza-specchio] [--dettaglio] [--v138 0] [--v140 1,1,15,40]   (BROWSER=firefox; RADICE=copia del gioco)
#      --righe: stampa anche le righe registrate ogni 0,5 s. --dettaglio: per ogni prova la riga con contatti, distanza minima fra gli scafi e fasi (serve a costruire le scene).
import asyncio, json, math, os, pathlib, re, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI))
import banco_casi_scene as SC
RADICE = pathlib.Path(os.environ.get("RADICE") or QUI.parent)
URL = (RADICE / "index.html").as_uri() + "#collaudo"
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
SEME = re.search(r'SEME = """(.*?)"""', (QUI / "banco_precedenze.py").read_text(encoding="utf-8"), re.S).group(1)
HZ = 10
# La scena nel gioco. P.barche: { k (slot A B C G), x, y (m, sistema del vento: x a destra guardando il vento, y verso il vento), h (gradi dal vento,
# negativi = mure a dritta), u (m/s), prog: [[t, h, w, u], ...] (da t: prua verso h a w gradi/s, velocità verso u a ACC m/s²; null = invariato) }
SCENA = """([P]) => { const sv = __sv; sv.fast(0); __seed(P.seme); sv.openItem(["r", 2]); __seed(P.seme); sv.setShifts(null); sv.simTime = 0; if (P.v138 !== undefined && sv.v138) sv.v138(P.v138); if (P.v140 && sv.v140) sv.v140(...P.v140); /* voce 140: --v140 acceso,T_REAZ,W_MAN,G_MAX */ /* voce 138: --v138 0 spegne l'esonero nuovo */
  const R = sv.R, D = Math.PI / 180, me = R.boats[0], av = R.boats.filter(b => !b.me), twd = sv.windAt(0, 0).twd, dt = 1 / 60;
  R.t = 120; R.phase = "race";
  const up = [Math.sin(twd * D), -Math.cos(twd * D)], lat = [Math.cos(twd * D), Math.sin(twd * D)], n1 = a => ((a % 360) + 540) % 360 - 180;
  const ref = P.rif === "boa" ? { x: R.mark.x, y: R.mark.y } : P.rif === "cb" ? { x: R.cb.x, y: R.cb.y } /* 139c: barca giuria della partenza, ostacolo vero */ : P.rif === "boa2" ? (() => { const m2 = { x: R.mark.x - up[0] * 300, y: R.mark.y - up[1] * 300, out: (twd + 180) % 360, round: true }; R.marks = [R.mark, m2]; return { x: m2.x, y: m2.y }; })() : { x: R.mark.x - up[0] * 400, y: R.mark.y - up[1] * 400 }; /* 139b: rif «boa2», una boa di poppa 300 m sotto quella di bolina, da lasciare a sinistra (come la seconda del triangolo); le barche sono sul lato 2 */ /* rif «boa»: scene della regola 18, origine nella boa di bolina (da lasciare a sinistra) */
  const W = (x, y) => ({ x: ref.x + lat[0] * x + up[0] * y, y: ref.y + lat[1] * x + up[1] * y });
  const slot = { A: av[0], B: av[1], C: av[2], G: me }, usati = P.barche.map(q => slot[q.k]);
  const put = (b, p, h, u) => { Object.assign(b.S, { x: p.x, y: p.y, h: (h + 360) % 360, u, r: 0, heel: 0, capsized: false });
    Object.assign(b, { leg: P.rif === "boa2" ? 2 : 1, ocs: false, goStart: true, fin: null, dnf: false, rnd: 0, side: Math.sign(n1(twd - h)), boardT: 0, boardMax: 999, virando: false });
    if (b.ctl){ b.ctl.sheet = 0.15; b.ctl.tiller = 0; } };
  let far = 1; for (const b of R.boats) if (!usati.includes(b)) put(b, { x: ref.x + 5000 + 300 * far++, y: ref.y + 5000 }, twd - 50, 0);
  const st = P.barche.map(q => ({ x: q.x, y: q.y, h: q.h, u: q.u, ht: q.h, w: 0, ut: q.u, k: 0 }));
  P.barche.forEach((q, i) => put(slot[q.k], W(q.x, q.y), twd + q.h, q.u));
  R.prec = {}; R.r16 = {}; R.contacts = {}; R.contLog = []; R.contColpa = {}; R.zona = {}; R.zonaFatta = {}; R.semUntil = 1e9; sv.ctl.tiller = 0; sv.ctl.sheet = 0.6;
  for (const b of R.boats){ for (const k of ["storiaH", "tkP", "virP", "sgV", "cedeA", "rottaU", "cedeDa", "tk18", "v183", "p2", "virT", "stacca"]) delete b[k]; }
  const iG = usati.map(b => R.boats.indexOf(b)), lab = i => iG.indexOf(i), coppie = [];
  for (let a = 0; a < usati.length; a++) for (let c = a + 1; c < usati.length; c++) coppie.push(iG[a] < iG[c] ? [a, c] : [c, a]);
  const rec = [], ogni = Math.round(1 / (dt * HZ_)), pen0 = R.penList.length, gapMin = coppie.map(() => 1e9);
  for (let n = 0; n * dt < P.dur + 1e-9; n++){
    const t = n * dt;
    P.barche.forEach((q, i) => { const s = st[i];
      while (s.k < (q.prog || []).length && q.prog[s.k][0] <= t + 1e-9){ const [, h, w, u] = q.prog[s.k++]; if (h !== null){ s.ht = h; s.w = w; } if (u !== null) s.ut = u; }
      const dh = n1(s.ht - s.h), pas = s.w * dt; s.h = Math.abs(dh) <= pas ? s.ht : s.h + Math.sign(dh) * pas;
      const du = s.ut - s.u, pu = ACC_ * dt; s.u = Math.abs(du) <= pu ? s.ut : s.u + Math.sign(du) * pu;
      if (n > 0){ s.x += Math.sin(s.h * D) * s.u * dt; s.y += Math.cos(s.h * D) * s.u * dt; }
      const b = slot[q.k], p = W(s.x, s.y); Object.assign(b.S, { x: p.x, y: p.y, h: (twd + s.h + 360) % 360, u: s.u, r: 0, heel: 0, capsized: false });
      if (b.ctl){ b.ctl.tiller = 0; } if (b.me){ sv.ctl.tiller = 0; } });
    sv.run(dt, 1);
    coppie.forEach(([a, c], k) => { const A = usati[a], B = usati[c]; if (Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y) < 12){ const g = -polySep(hullWorld(A.S), hullWorld(B.S), A.S.x, A.S.y, B.S.x, B.S.y).pen; if (g < gapMin[k]) gapMin[k] = g; } });
    if ((n + 1) % ogni === 0){
      const riga = [+((n + 1) * dt).toFixed(2)];
      for (const b of usati){ const dx = b.S.x - ref.x, dy = b.S.y - ref.y; riga.push(+(dx * lat[0] + dy * lat[1]).toFixed(2), +(dx * up[0] + dy * up[1]).toFixed(2), +n1(b.S.h - twd).toFixed(1), b.virando ? 1 : 0); }
      for (const [a, c] of coppie){ const A = usati[a], B = usati[c], d = Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y);
        if (d > 40){ riga.push(-1, 0); continue; } const cc = chiCede1516(A, B); riga.push(usati.indexOf(cc.cede), cc.regola); }
      for (const b of usati) riga.push(b.leg);
      for (const [a, c] of coppie){ const ia = iG[a], ic = iG[c], z = (R.zona || {})[Math.min(ia, ic) + "-" + Math.max(ia, ic)]; riga.push(z ? usati.indexOf(z.deve) : -1); }
      rec.push(riga); }
  }
  const cont = R.contLog.filter(c => lab(c.i) >= 0 && lab(c.j) >= 0).map(c => ({ t: +(c.t - 120).toFixed(2), i: lab(c.i), j: lab(c.j), g: lab(c.g), r: c.r }));
  const zona = Object.values(R.zona || {}).map(z => [lab(R.boats.indexOf(z.deve)), +(z.t - 120).toFixed(2), !!z.r183]);
  return { zona, nZona: R.nZona || 0, rec, cont, coppie, gapMin: gapMin.map(g => +g.toFixed(2)), pen: R.penList.slice(pen0) }; }"""
SCENA = SCENA.replace("HZ_", str(HZ)).replace("ACC_", str(SC.ACC))

def giudica(S, P, ins):
    """Una prova: valida? colpa giusta? regola giusta? fasi giuste? Tutto per nome delle barche della scena."""
    K = [b["nome"] for b in P["barche"]]; out = {"cont": [dict(c, i=K[c["i"]], j=K[c["j"]], g=K[c["g"]]) for c in ins["cont"]], "gap": {}}
    for (a, c), g in zip(ins["coppie"], ins["gapMin"]): out["gap"][K[a] + "-" + K[c]] = g
    att = S["atteso"]; cont = [c for c in out["cont"] if c["t"] >= 1]
    if att.get("contatto") is None:  # scena fedele senza contatto: vale se non ce ne sono
        out["valida"] = not cont; out["colpa"] = None if not cont else cont[0]["g"]; out["ok"] = out["valida"]; out["okR"] = out["valida"]
    else:
        cp = set(att["contatto"]); c0 = next((c for c in cont if {c["i"], c["j"]} == cp), None)
        out["valida"] = c0 is not None
        if c0:
            out["colpa"], out["regola"], out["tc"] = c0["g"], c0["r"], c0["t"]
            out["ok"] = c0["g"] == att["colpa"]; out["okR"] = c0["r"] in att["r"]
    fasi = []
    ncop = len(ins["coppie"]); nb = len(K)
    for f in S.get("fasi", []):
        k = next(k for k, (a, c) in enumerate(ins["coppie"]) if {K[a], K[c]} == set(f["coppia"]))
        col = 1 + 4 * nb + 2 * k; camp = [r for r in ins["rec"] if f["da"] <= r[0] <= f["a"]]
        buoni = [r for r in camp if r[col] >= 0 and (f.get("cede") is None or K[r[col]] == f["cede"]) and r[col + 1] in f["r"]]
        fasi.append({"n": len(camp), "ok": len(buoni), "visti": sorted({(K[r[col]] if r[col] >= 0 else "-") + str(r[col + 1]) for r in camp})})
    out["fasi"] = fasi
    return out

async def main():
    nomi = arg("--scene"); nvar = int(arg("--varianti", "8")); specchi = [False] if "--senza-specchio" in sys.argv else [False, True]
    scene = [s for s in SC.SCENE if not nomi or s["id"] in nomi.split(",")]
    async with async_playwright() as pw:
        b = await getattr(pw, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        for S in scene:
            prove = []
            for sp in specchi if S.get("specchio", True) else [False]:
                for v in range(nvar if S.get("specchio", True) and len(specchi) == 2 else len(specchi) * nvar):
                    P = SC.costruisci(S, v, sp); P.update({"v138": int(arg("--v138"))} if arg("--v138") else {}); P.update({"v140": [float(x) for x in arg("--v140").split(",")]} if arg("--v140") else {}); pg = await b.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
                    await pg.goto(URL); await pg.wait_for_timeout(150); ins = await pg.evaluate(SCENA, [P]); await pg.close()
                    g = giudica(S, P, ins); g.update(v=v, sp=sp); prove.append(g)
                    if "--righe" in sys.argv:  # le righe registrate ogni 0,5 s: t, per barca x y prua virata, per coppia chi cede e regola, lati, debiti della 18
                        for r in ins["rec"][4::5]: print("   ", r)
                    if "--dettaglio" in sys.argv:
                        print(f"  {S['id']} v{v}{' sp' if sp else ''}: zona {ins['nZona']} {ins['zona']} valida {g['valida']}, contatti {[(c['t'], c['i'] + '-' + c['j'], c['g'], c['r']) for c in g['cont']]}, gap {g['gap']}, fasi {g['fasi']}", flush=True)
            print("CASO " + json.dumps({"id": S["id"], "caso": S["caso"], "atteso": S["atteso"], "lacuna": S.get("lacuna"), "prove": prove}, ensure_ascii=False, separators=(",", ":")), flush=True)
        await b.close()
    print("errori pagina:", errs[:3]); sys.exit(1 if errs else 0)
if __name__ == "__main__": asyncio.run(main())
