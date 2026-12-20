# Voce 210 (docs/PROPOSTA-VOCE-210.md): copia del gioco con N barche e una linea lunga LINEA metri. Il gioco vero non si tocca.
# Ogni sostituzione deve trovare il suo testo una volta sola, se no si ferma. Con 6 barche e 70 m la copia gioca regate identiche al gioco.
import colorsys, pathlib, shutil, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]
A_BARCA = 70 / 6   # metri di linea a barca oggi
NUOVI = [("Arancio", "arancione", "#E07A1F"), ("Gialla", "gialla", "#B89B00"), ("Rosa", "rosa", "#D6589A"), ("Turchese", "turchese", "#1BA3A8"), ("Marrone", "marrone", "#7A4A21"), ("Nera", "nera", "#15181B")]
NUOVI += [(f"Barca{k}", f"numero {k}", "#%02X%02X%02X" % tuple(int(255 * v) for v in colorsys.hsv_to_rgb(k * .37 % 1, .8, .5))) for k in range(13, 25)]   # oltre le 12: colori qualunque, conta solo la partenza
def linea(n, tipo): return 70.0 if tipo in ("fissa", "fissa a turni") else 35.0 if tipo == "corta" else A_BARCA * n
def copia(n, metri, turni=0, lato=1):   # lato: quante volte piu' lunga la bolina sopra il cancello (tutte e due le boline e la poppa)
    d = pathlib.Path(tempfile.mkdtemp(prefix=f"v210_{n}_")); shutil.copy(ROOT / "index.html", d); shutil.copytree(ROOT / "js", d / "js")
    for x in ROOT.iterdir():   # caratteri e immagini, se ci sono
        if x.is_dir() and x.name in ("font", "fonts", "img", "immagini", "assets"): (d / x.name).symlink_to(x)
    f = d / "js" / "regate.js"; s = f.read_text(encoding="utf8")
    def c(a, b):
        nonlocal s
        if s.count(a) != 1: raise SystemExit(f"sostituzione: {s.count(a)} volte: {a[:70]}")
        s = s.replace(a, b)
    av, h, xh = n - 1, metri / 2, 35 * n / 6; passo = 0.8 * metri / (av - 1)
    c("const LINE_HALF = 35,", f"const LINE_HALF = {h!r},")
    c('sailor: "#555B63" }\n  ];', 'sailor: "#555B63" }' + "".join(f',\n    {{ name: "{a}", hull: "#E6E6E6", sail: "#EFEFEF", sailor: "{z}" }}' for a, _, z in NUOVI) + "\n  ];")
    c('"viola", "grigia"];', '"viola", "grigia", ' + ", ".join(f'"{b}"' for _, b, _ in NUOVI) + "];")
    c("xh = larga ? LINE_HALF : 30;", f"xh = larga ? {xh!r} : 30;")
    c("x: -35 + Math.floor(k / 2) * (70 / ", f"x: -{xh!r} + Math.floor(k / 2) * ({2 * xh!r} / ")
    c("nAv > 3 ? [-28, -14, 0, 14, 28].slice(0, nAv)", f"nAv > 3 ? Array.from({{ length: nAv }}, (_, k) => {-0.4 * metri!r} + k * {passo!r})")
    c("passo = nAv > 3 ? 14 : 24", f"passo = nAv > 3 ? {passo!r} : 24")
    c("const pool = RIVALI_ZONALE.map(r => r[0]); return", "const pool = RIVALI_ZONALE.map(r => r[0]); if (n === 11) pool.push(RIVALI_NAZIONALE[Math.floor(Math.random() * 10)][0]); else if (n > 11) pool.push(...RIVALI_NAZIONALE.map(r => r[0])); if (n > 20) pool.push(...RIVALI_ZONALE.map(r => r[0] + ' 2')); return")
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
