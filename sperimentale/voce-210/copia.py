# Voce 210 (docs/PROPOSTA-VOCE-210.md): copia del gioco con N barche e una linea lunga LINEA metri. Il gioco vero non si tocca.
# Ogni sostituzione deve trovare il suo testo una volta sola, se no si ferma. Con 6 barche e 70 m la copia gioca regate identiche al gioco.
import pathlib, shutil, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]
A_BARCA = 70 / 6   # metri di linea a barca oggi
NUOVI = [("Arancio", "arancione", "#E07A1F"), ("Gialla", "gialla", "#B89B00"), ("Rosa", "rosa", "#D6589A"), ("Turchese", "turchese", "#1BA3A8"), ("Marrone", "marrone", "#7A4A21"), ("Nera", "nera", "#15181B")]
def linea(n, tipo): return 70.0 if tipo == "fissa" else 35.0 if tipo == "corta" else A_BARCA * n
def copia(n, metri):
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
    c("const pool = RIVALI_ZONALE.map(r => r[0]); return", "const pool = RIVALI_ZONALE.map(r => r[0]); if (n > 10) pool.push(RIVALI_NAZIONALE[Math.floor(Math.random() * 10)][0]); return")
    c("let X_RIPOS = -25,", f"let X_RIPOS = {-25 * h / 35!r},")   # revisore, 20 dic: restava a -25 m anche con la linea lunga
    c("allSel.sei || allFio ? 5 : AV_N", str(av)); f.write_text(s, encoding="utf8"); return d
