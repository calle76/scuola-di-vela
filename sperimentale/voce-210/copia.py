# Voce 210 (docs/PROPOSTA-VOCE-210.md): copia del gioco con N barche e una linea lunga LINEA metri. Il gioco vero non si tocca.
# Ogni sostituzione deve trovare il suo testo una volta sola, se no si ferma. Con 6 barche e 70 m la copia gioca regate identiche al gioco.
import colorsys, os, pathlib, re, shutil, subprocess, tempfile
GIOCO = os.environ.get("V210_GIOCO", "v1.4.63")
ROOT = pathlib.Path(__file__).resolve().parents[2]
A_BARCA = 70 / 6   # metri di linea a barca oggi
NUOVI = [("Arancio", "arancione", "#E07A1F"), ("Gialla", "gialla", "#B89B00"), ("Rosa", "rosa", "#D6589A"), ("Turchese", "turchese", "#1BA3A8"), ("Marrone", "marrone", "#7A4A21"), ("Nera", "nera", "#15181B")]
NUOVI += [(f"Barca{k}", f"numero {k}", "#%02X%02X%02X" % tuple(int(255 * v) for v in colorsys.hsv_to_rgb(k * .37 % 1, .8, .5))) for k in range(13, 33)]   # oltre le 12: colori qualunque, conta solo il traffico
PORTA_W, PORTA_M, INTERVALLO, GRUPPO = 40, 120, 300, 8   # doppia boa di bolina larga come il cancello (10 lunghezze); la boa si sceglie a 120 m; 5 minuti fra un via e l'altro; gruppi di 8 al piu' (120 m e 8: ipotesi nostre)
def gruppi(n): g = -(-n // GRUPPO); return [n // g + (k < n % g) for k in range(g)]
def linea(n, tipo): return 70.0 if tipo in ("fissa", "fissa a turni") else 35.0 if tipo == "corta" else A_BARCA * n
def copia(n, metri, turni=0, lato=1, porta=False, taglie=None, giro=""):   # metri: la linea del gruppo piu' grande; porta: doppia boa di bolina; taglie: partenze a gruppi; giro: lettere w, k, a (24 barche con una partenza sola), v (voce 214)
    d = _copia(n, metri, turni, lato, max(taglie or [n]))
    if porta or (taglie and len(taglie) > 1) or giro:
        f = d / 'js' / 'regate.js'; s = f.read_text(encoding='utf8'); s = doppia(s) if porta else s; s = a_gruppi(s, taglie, metri) if taglie and len(taglie) > 1 else s; s = in_fila(s, giro) if giro else s; f.write_text(s, encoding='utf8')
    return d
def _copia(n, metri, turni, lato, m):   # lato: quante volte piu' lunga la bolina sopra il cancello (tutte e due le boline e la poppa)
    d = pathlib.Path(tempfile.mkdtemp(prefix=f"v210_{n}_"))
    # 21 dic: lo studio resta sulla versione GIOCO (1.4.63, prima dell'allenamento con piu' barche, che cambia i testi sostituiti qui); V210_GIOCO="" = il gioco del repo com'e'
    if GIOCO and subprocess.run(["git", "-C", str(ROOT), "rev-parse", "-q", "--verify", GIOCO + "^{commit}"], capture_output=True).returncode:   # 21 dic: su GitHub la copia del repo non ha i tag
        subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "--depth=1", "origin", "tag", GIOCO], check=True)
    if GIOCO: subprocess.run(f"git -C {ROOT} archive {GIOCO} index.html js | tar -x -C {d}", shell=True, check=True)
    else: shutil.copy(ROOT / "index.html", d); shutil.copytree(ROOT / "js", d / "js")
    for x in ROOT.iterdir():   # caratteri e immagini, se ci sono
        if x.is_dir() and x.name in ("font", "fonts", "img", "immagini", "assets"): (d / x.name).symlink_to(x)
    f = d / "js" / "regate.js"; s = f.read_text(encoding="utf8")
    def c(a, b):
        nonlocal s
        if s.count(a) != 1: raise SystemExit(f"sostituzione: {s.count(a)} volte: {a[:70]}")
        s = s.replace(a, b)
    av, h, xh = n - 1, metri / 2, 35 * m / 6; passo = 0.8 * metri / (m - 2)
    c("const LINE_HALF = 35,", f"const LINE_HALF = {h!r},")
    c('sailor: "#555B63" }\n  ];', 'sailor: "#555B63" }' + "".join(f',\n    {{ name: "{a}", hull: "#E6E6E6", sail: "#EFEFEF", sailor: "{z}" }}' for a, _, z in NUOVI) + "\n  ];")
    c('"viola", "grigia"];', '"viola", "grigia", ' + ", ".join(f'"{b}"' for _, b, _ in NUOVI) + "];")
    c("xh = larga ? LINE_HALF : 30;", f"xh = larga ? {xh!r} : 30;")
    c("x: -35 + Math.floor(k / 2) * (70 / ", f"x: -{xh!r} + Math.floor(k / 2) * ({2 * xh!r} / ")
    c("nAv > 3 ? [-28, -14, 0, 14, 28].slice(0, nAv)", f"nAv > 3 ? Array.from({{ length: nAv }}, (_, k) => {-0.4 * metri!r} + k * {passo!r})")
    c("passo = nAv > 3 ? 14 : 24", f"passo = nAv > 3 ? {passo!r} : 24")
    c("const pool = RIVALI_ZONALE.map(r => r[0]); return", "const pool = RIVALI_ZONALE.map(r => r[0]); if (n === 11) pool.push(RIVALI_NAZIONALE[Math.floor(Math.random() * 10)][0]); else if (n > 11) pool.push(...RIVALI_NAZIONALE.map(r => r[0])); if (n > 20) pool.push(...RIVALI_ZONALE.map(r => r[0] + ' 2')); if (n > 30) pool.push(...RIVALI_NAZIONALE.map(r => r[0] + ' 2')); return")
    c("let X_RIPOS = -25,", f"let X_RIPOS = {-25 * h / 35!r},")   # revisore, 20 dic: restava a -25 m anche con la linea lunga
    if n > 21:   # oltre 20 rivali i nomi finiscono: una seconda copia degli zonali, con le stesse doti
        c("  function rivaleTr(nome){\n", '  function rivaleTr(nome){ nome = nome.replace(/ 2$/, "");\n')
        c("return progress.rivali[nome].car;", 'return progress.rivali[nome.replace(/ 2$/, "")].car;')
    if turni:   # i conti che i rivali fanno prima del via (startTime, glideY) in una fila sola, al piu' TURNI passi simulati per fotogramma: contati in passi, non in millisecondi, cosi' la regata non dipende dal computer
        c("  function startTime(b, d, w, tMax){", f"""  const TURNI = {turni};
  function turni(){{ if (R.turnoT === R.t) return; R.turnoT = R.t; const q = R.fila || (R.fila = []); for (let n = TURNI; n > 0 && q.length;){{ const r = q[0].g.next(); if (r.done){{ const f = q.shift().f; f(r.value); }} else n--; }} }}
  function turnoVia(b, d, w, tMax){{ if (b.viaJ === 2){{ b.viaJ = 0; return true; }} if (!b.viaJ){{ b.viaJ = 1; (R.fila || (R.fila = [])).push({{ g: startTime(b, d, w, tMax), f: v => {{ b.viaT = v; b.viaJ = 2; }} }}); }} return false; }}
  function* startTime(b, d, w, tMax){{""")
        c("      if (toWF(s.x, s.y)[1] <= 0) return t;", "      yield; if (toWF(s.x, s.y)[1] <= 0) return t;")
        c("if (b.simT <= 0){ b.simT = 0.25; const T = startTime(b, lineAim, w, -R.t + 2);", "if (b.simT <= 0 && turnoVia(b, lineAim, w, -R.t + 2)){ b.simT = 0.25; const T = b.viaT;")
        c("    b.glAt = R.t;\n    const s = Object.assign({}, b.S)", """    if (!b.glJ){ b.glJ = 1; (R.fila || (R.fila = [])).push({ g: glideG(b, w), f: v => { b.glY = v; b.glAt = R.t; b.glJ = 0; } }); }
    return b.glAt !== undefined && R.t - b.glAt < 2 ? b.glY : by0;
  }
  function* glideG(b, w){
    const s = Object.assign({}, b.S)""")
        c("      const y = toWF(s.x, s.y)[1];\n      if (y <= LB || s.u < 0.05) return b.glY = y;", "      yield; const y = toWF(s.x, s.y)[1];\n      if (y <= LB || s.u < 0.05) return y;")
        c("    return b.glY = toWF(s.x, s.y)[1];", "    return toWF(s.x, s.y)[1];")
        c("  function aiControl(b, dt){\n", "  function aiControl(b, dt){\n    turni();\n")
    if lato != 1: c("CANC_G + latoLA2(g.tws)", f"CANC_G + {lato!r} * latoLA2(g.tws)")
    c("allSel.sei || allFio ? 5 : AV_N", str(av)); f.write_text(s, encoding="utf8"); return d

def _c(s, a, b):
    if s.count(a) != 1: raise SystemExit(f"sostituzione: {s.count(a)} volte: {a[:70]}")
    return s.replace(a, b)
# ---- doppia boa di bolina: due boe in alto larghe PORTA_W; si passa in mezzo dal basso e se ne gira una (la sinistra a sinistra, la destra a dritta). Senza boa di disimpegno: i lati 2 e 5 si saltano.
# La guida e' quella di oggi per la boa sinistra, specchiata per la destra. A PORTA_M metri ogni barca prende la boa del proprio lato del campo, o l'altra se sulla propria ce ne sono gia' due in piu'.
def doppia(s):
    s = _c(s, "    campoApri(); /* 1.4.12", f"""    if (R.canc){{ R.porta = [-1, 1].map(q => {{ const [x, y] = fromWF(q * {PORTA_W / 2}, -up); return {{ x, y, out: env.twd, sb: q > 0 }}; }}); }}
    campoApri(); /* 1.4.12""")
    s = _c(s, "  function mkOf(b){ const m = R.marks[b.leg - 1];", """  const suPorta = b => !!R.porta && (b.leg === 1 || b.leg === 4);
  function portaScelta(b){ const wx = toWF(b.S.x, b.S.y)[0], k = wx > 0 ? 0 : 1, n = [0, 0]; for (const o of R.boats) if (o !== b && o.fin === null && !o.dnf && suPorta(o) && o.bk !== undefined) n[o.bk]++; return n[k] - n[1 - k] >= 2 ? 1 - k : k; }
  function mkOf(b){ if (suPorta(b)) return R.porta[b.bk !== undefined ? b.bk : toWF(b.S.x, b.S.y)[0] > 0 ? 1 : 0]; const m = R.marks[b.leg - 1];""")
    s = _c(s, "      const gm = R.marks[b.leg - 1];\n      if (gm.g){ /* voce 176 B: al cancello si punta", f"""      const gm = R.marks[b.leg - 1], bp = suPorta(b);
      if (bp && b.bk === undefined){{ if (Math.hypot(b.S.x - gm.x, b.S.y - gm.y) < {PORTA_M}) b.bk = portaScelta(b); else return {{ x: gm.x, y: gm.y, kind: "mark" }}; }}
      const sp = bp && b.bk ? -1 : 1, bx0 = bp ? (b.bk ? {PORTA_W / 2} : {-PORTA_W / 2}) : 0;
      if (gm.g){{ /* voce 176 B: al cancello si punta""")
    s = _c(s, "      const [wx, wy] = toWF(b.S.x, b.S.y), o = b.rOff, due = b.leg === 2", "      const [wx0, wy] = toWF(b.S.x, b.S.y), wx = sp * (wx0 - bx0), o = b.rOff, due = b.leg === 2")
    s = _c(s, "wx > 0 && norm180(b.S.h - windOf(b)) < 0 &&", "wx > 0 && sp * norm180(b.S.h - windOf(b)) < 0 &&")
    s = _c(s, "const hh = (windOf(b) - b.ai.up - 3) * D2R;", "const hh = (windOf(b) - sp * (b.ai.up + 3)) * D2R;")
    a = 'b.p2 = true; } // 1.2.27'; i = s.index(a); t = 'const [x, y] = fromWF(P[b.rp || 0][0], P[b.rp || 0][1]);'; j = s.index(t, i); s = s[:j] + 'const [x, y] = fromWF(bx0 + sp * P[b.rp || 0][0], P[b.rp || 0][1]);' + s[j + len(t):]
    s = _c(s, "      const k = roundCheck(b, s.x, s.y, R.marks[b.leg - 1]), ultima", f"""      const bp = suPorta(b), mB = bp ? mkOf(b) : R.marks[b.leg - 1]; let k = 0;
      if (bp && prev > -R.up && wy <= -R.up && Math.abs(wx) < {PORTA_W / 2}) b.inPorta = true;
      if (!bp) k = roundCheck(b, s.x, s.y, mB);
      else if (b.bk !== undefined){{ if (mB.sb){{ b.rnd = -(b.rnd || 0); k = -roundCheck(b, s.x, s.y, mB); b.rnd = -b.rnd; }} else k = roundCheck(b, s.x, s.y, mB); }}
      const ultima""")
    s = _c(s, "        if (b.leg === 1) b.tBoa1 = R.t;", "        if (b.leg === 1) b.tBoa1 = R.t; if (bp){ b.boePorta = (b.boePorta || []).concat(b.bk); if (!b.inPorta) b.fuoriPorta = (b.fuoriPorta || 0) + 1; b.inPorta = false; b.bk = undefined; b.leg++; }")
    return _c(s, "  function boaConta(out, k){ const m = R.marks[k];", "  function boaConta(out, k){ if (R.porta && k % 3 === 0){ out.push(['b0', R.porta[0], BOA_R], ['b1', R.porta[1], BOA_R]); return; } if (R.porta && k % 3 === 1) return; const m = R.marks[k];")
# ---- partenze a gruppi: stessa linea (lunga per il gruppo piu' grande), un via ogni INTERVALLO secondi. Il tempo che conta per partire e' ora(b), quello del proprio gruppo; gli altri conti restano sul tempo della regata.
# Fino a un minuto (R.cd) dal proprio via il gruppo sta fermo fuori dal campo (400 m sotto la linea per gruppo), poi compare ai posti di oggi: dal vero aspetterebbe fuori dalla zona di partenza. Il giocatore e' nel primo gruppo.
def a_gruppi(s, taglie, metri):
    s = _c(s, "const spots = startSpots(liv === \"nessuno\" ? 1 : 1 + nAv, cd);", f"const GR = {taglie!r}, GRK = GR.flatMap((z, g) => Array(z).fill(g)), spots = GR.flatMap(z => startSpots(z, cd));")
    i = s.index("    const slots = (nAv > 3 ?"); j = s.index("\n", i)
    s = s[:i] + f"    const slots = GR.flatMap((z, g) => {{ const q = g ? z : z - 1; return Array.from({{ length: q }}, (_, k) => {-0.4 * metri!r} + k * {0.8 * metri!r} / (q - 1)).sort(() => Math.random() - 0.5); }});" + s[j:]
    s = _c(s, "      R.boats.push(b);\n    });", f"""      b.gruppo = GRK[k + 1]; b.rit = b.gruppo * {INTERVALLO}; if (b.rit){{ b.casa = [bs.x, bs.y]; [bs.x, bs.y] = fromWF(spot.x, spot.y + 400 * b.gruppo); }}
      R.boats.push(b);
    }});""")
    s = _c(s, "  function targetOf(b){", "  const ora = b => R.t - (b.rit || 0); /* il tempo del proprio via */\n  function targetOf(b){")
    def ore(s, da, a):
        i = s.index(da); j = s.index(a, i); t = s[i:j]; t, n1 = re.subn(r"-R\.t\b", "-ora(b)", t); t, n2 = re.subn(r"(?<![-\w])R\.t (<|>=|>) (?=-?\d|-FUORI_T)", r"ora(b) \1 ", t); assert n1 + n2, da; return s[:i] + t + s[j:]
    s = ore(s, "  function targetOf(b){", "  // avversari: tre punti"); s = ore(s, "  function aiControl(b, dt){", "  // prua d'attesa rispetto al vento"); s = ore(s, "  function raceLegs(b){", "  // ---- sagoma degli scafi")
    s = _c(s, "b.tLinea = R.t;", "b.tLinea = ora(b);"); s = _c(s, "b.fin = R.t + b.pen;", "b.fin = ora(b) + b.pen;")
    s = _c(s, "    for (const b of R.boats){ if (!b.me) stepAI(b, dt); raceLegs(b); }", """    for (const b of R.boats){
      if (b.casa){ if (ora(b) < -R.cd) continue; [b.S.x, b.S.y] = b.casa; b.casa = null; b.prevWY = toWF(b.S.x, b.S.y)[1]; }
      if (b.rit && prevT - b.rit < 0 && ora(b) >= 0 && toWF(b.S.x, b.S.y)[1] <= 0){ b.ocs = true; errDi(b).ocs++; }
      if (!b.me) stepAI(b, dt); raceLegs(b); }""")
    return _c(_c(s, "    if (R.t < R.torLim) return;\n", ""), "for (const b of R.boats) if (b.fin === null && !b.dnf){ b.dnf = true; if (b.me) toast(\"Finestra", "for (const b of R.boats) if (b.fin === null && !b.dnf && ora(b) >= R.torLim){ b.dnf = true; if (b.me) toast(\"Finestra")
# ---- 24 barche con una partenza sola (docs/PROPOSTA-VOCE-210.md, 21 dic). w: chi e' all'esterno gira piu' largo, W_M m per ogni barca dentro di se' (piu' vicina alla boa, entro W_R m), al piu' W_N;
# k: coda, entro 40 m dalla boa chi ha davanti (+-K_A gradi, 2 lunghezze) una barca dello stesso lato piu' vicina alla boa lasca; a: in acqua libera chi cede e non trova uno scarto con 2 lunghezze libere lasca.
# Si lasca solo sopra U_MIN m/s (dalla 114, variante i: chi si piantava veniva urtato). Niente numeri a caso: a pari seme le regate restano confrontabili. Costanti: ipotesi nostre.
W_M, W_R, W_N, K_A, U_MIN = 2.5, 20, 6, 30, 1.2
def in_fila(s, giro):
    s = _c(s, "  function targetOf(b){", f"""  function rOffW(b){{ /* voce 210 w */
    const m = mkOf(b); if (!m) return b.rOff; const db = Math.hypot(b.S.x - m.x, b.S.y - m.y); if (db >= 40) return b.rOff; let n = 0;
    for (const o of R.boats) if (o !== b && o.fin === null && !o.dnf && o.leg === b.leg && Math.hypot(o.S.x - b.S.x, o.S.y - b.S.y) < {W_R} && Math.hypot(o.S.x - m.x, o.S.y - m.y) < db) n++;
    return b.rOff + {W_M} * Math.min({W_N}, n); }}
  function coda210(b){{ /* voce 210 k */
    const m = mkOf(b); if (!m) return false; const db = Math.hypot(b.S.x - m.x, b.S.y - m.y); if (db >= 40) return false;
    return R.boats.some(o => o !== b && o.fin === null && !o.dnf && !o.S.capsized && o.leg === b.leg && Math.hypot(o.S.x - b.S.x, o.S.y - b.S.y) < 2 * LB && Math.abs(norm180(bearingTo(b.S, o.S) - b.S.h)) <= {K_A} && Math.hypot(o.S.x - m.x, o.S.y - m.y) < db); }}
  function targetOf(b){{""")
    if "w" in giro:
        i = s.index("  function targetOf(b){"); j = s.index("  // ---- guida degli avversari ----", i); t = s[i:j]; assert t.count("o = b.rOff") == 2; s = s[:i] + t.replace("o = b.rOff", "o = rOffW(b)") + s[j:]
    if "a" in giro:
        s = _c(s, "    let best = null, bt = 1e9;\n", "    let best = null, bt = 1e9; b.stretto = false;\n")
        s = _c(s, "    return scelta === null ? (addosso(desired) ? s.h : desired) : scelta;", "    b.stretto = devo && R.t >= 0 && lontano98 && meglio < 2 * L; /* voce 210 a */\n    return scelta === null ? (addosso(desired) ? s.h : desired) : scelta;")
        s = _c(s, "    const ai = b.ai;\n    let desired, hold = false;\n", "    const ai = b.ai; b.stretto = false;\n    let desired, hold = false;\n")
    lenti = (["(b.stretto && !hold)"] if "a" in giro else []) + (["(b.leg >= 1 && coda210(b))"] if "k" in giro else [])
    if lenti: s = _c(s, "    if (A > 158) sheet = Math.min(sheet, 0.42); // abbattuta controllata", f"    if (s.u > {U_MIN} && A <= 158 && ({' || '.join(lenti)})){{ sheet = 1; b.lento210 = (b.lento210 || 0) + 1; }} /* voce 210 */\n    if (A > 158) sheet = Math.min(sheet, 0.42); // abbattuta controllata")
    if "v" in giro: s = v214(s, giro)
    return s
# ---- voce 214 (docs/PROPOSTA-VOCE-214.md): lettera v, rivali che guardano tutte le barche insieme (sperimentale/voce-214/cede214.js). V214_BIS (lunghezze, 0 = mai bisogno: controprova 2) e V214_PESOFR dall'ambiente
def v214(s, giro=""):   # h, s: isteresi; o: niente prue che passano la boa dal lato sbagliato; r: nella previsione si gira senza passare col vento in prua; z, y: vicino alla boa (21 dic)
    import os
    j = (ROOT / "sperimentale/voce-214/cede214.js").read_text(encoding="utf8").replace("__ISH__", str(int("h" in giro))).replace("__ISS__", str(int("s" in giro))).replace("__LATO__", str(int("o" in giro))).replace("__GIRA__", str(int("r" in giro))).replace("__VIC__", "1" if "z" in giro else "2" if "y" in giro else "0").replace("__BIS__", os.environ.get("V214_BIS", "2")).replace("__PESOFR__", os.environ.get("V214_PESOFR", "0.2"))
    s = _c(s, "  function cedeAvv1b(b, desired, twd, side, ai){\n", j + "  function cedeAvv1b(b, desired, twd, side, ai){\n")
    s = _c(s, "if (!hold){ const nd = cedeAvv1b(b, desired, twd, side, ai),", "if (!hold){ const nd = (R.t >= 0 && b.fin === null && !b.stacca && b.gCum == null ? cede214 : cedeAvv1b)(b, desired, twd, side, ai),")
    s = _c(s, "let pre = false; b.att114 = false;", "b.frena214 = false; b.nd214 = null; b.u214 = null; let pre = false; b.att114 = false;")
    return _c(s, "    if (b.stacca && b.stacca.piano) sheet = 1;", "    if (b.stacca && b.stacca.piano) sheet = 1;\n    if (b.frena214 && gm === null && s.u > UMIN214) sheet = 1; /* voce 214: frenata, solo fino a FR_ANG gradi dal vento */")
