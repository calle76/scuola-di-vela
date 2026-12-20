# Voce 207, criteri W4-W6 (docs/PROPOSTA-VOCE-207.md): le stesse regate di sperimentale/fiocco-f2/misura_rivali_fiocco.py (sei barche, Fiocco e Deriva), con in piu':
#   addosso: contatti dopo lo sparo, stesse mure, in cui chi aveva la precedenza di base (10-13) ha girato di almeno 10 gradi verso l'altra nei 2 s prima (la prua viene da storiaS)
#   coppie: quante volte due barche con le stesse mure restano entro 3 lunghezze per almeno 10 s di fila, dopo lo sparo
# Uso: python sperimentale/voce-207/misura_207.py --semi 301-330 ; --confronta prima.txt dopo.txt
import asyncio, collections, importlib.util, json, pathlib, sys
QUI = pathlib.Path(__file__).resolve().parent
CAMPI = ("addosso", "stesse", "coppie", "cont", "contRiv", "sc", "arr", "n", "dnf", "dsq", "boeMale")
def somma(f):
    D = collections.defaultdict(collections.Counter); chi = collections.defaultdict(set); err = 0
    for l in open(f, encoding="utf8"):
        if l.startswith("{"):
            r = json.loads(l); k = (r["seme"], r["tws"])
            if k in chi[r["barca"]]: raise SystemExit(f"doppia {k}")
            chi[r["barca"]].add(k); err += bool(r["errori"]); D[r["barca"]].update({c: r[c] for c in CAMPI})
    return D, chi, err
if "--confronta" in sys.argv:
    (a, ca, ea), (b, cb, eb) = (somma(f) for f in sys.argv[sys.argv.index("--confronta") + 1:][:2])
    for k in sorted(a):
        assert ca[k] == cb[k], "regate diverse"; print(k, len(ca[k]), "regate a coppie, errori di pagina", ea, eb)
        for c in CAMPI: print(f"   {c:8} {a[k][c]:6} -> {b[k][c]:6}" + (f"  {100 * (b[k][c] / a[k][c] - 1):+.0f}%" if a[k][c] else ""))
    raise SystemExit
src = (QUI.parent / "fiocco-f2" / "misura_rivali_fiocco.py").read_text(encoding="utf8")
def cambia(a, b):
    global src
    assert src.count(a) == 1, (a, src.count(a)); src = src.replace(a, b)
cambia("let passi = 0, via = null;", """let passi = 0, via = null, visti = 0, addosso = 0, stesse = 0, coppie = 0; const TC = {};
  const guardaC = () => { for (const c of (R.contLog || []).slice(visti)){ visti++; if (c.t < 0) continue; const A = R.boats[c.i], B = R.boats[c.j], q = chiCede(A, B); if (tackOf(A) !== tackOf(B) || !(q.regola >= 10 && q.regola <= 13)) continue; stesse++;
      const K = q.cede, H = K === A ? B : A, s = (H.storiaS || []).find(z => R.t - z[0] <= 2); if (!s) continue; const d = norm180(H.S.h - s[3]), br = norm180(bearingTo(H.S, K.S) - s[3]); if (Math.abs(d) >= 10 && d * br > 0) addosso++; }
    if (R.t >= 0 && passi % 30 === 0) for (let i = 0; i < R.boats.length; i++) for (let j = i + 1; j < R.boats.length; j++){ const A = R.boats[i], B = R.boats[j], k = i + '-' + j, v = A.fin === null && B.fin === null && !A.dnf && !B.dnf && tackOf(A) === tackOf(B) && Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y) < 3 * LB;
      TC[k] = v ? (TC[k] || 0) + 1 : 0; if (TC[k] === 20) coppie++; } };""")
cambia("sv.run(dt, 1); passi++;", "sv.run(dt, 1); passi++; guardaC();"); cambia("return { n: riv.length,", "return { addosso, stesse, coppie, n: riv.length,")
sys.argv += ["--sei", "--senza-rotta"]
src = src.replace("pathlib.Path(__file__).resolve().parents[2]", f"pathlib.Path({str(QUI.parents[1])!r})"); exec(compile(src, "misura_rivali_fiocco.py", "exec"))
