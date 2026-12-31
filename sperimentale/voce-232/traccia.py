# Voce 232: una barca sola attorno alla boa di disimpegno (scena di collaudo_avanti A6), fino a 240 s. Il gioco non si tocca.
# Uso: python traccia.py VENTO SEMI(1-12) [freno|senza] [-v: traccia dei casi oltre 90 s]
import sys, re, pathlib, json
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]; T = (ROOT / "tests/collaudo_avanti.py").read_text()
SEME = re.search(r'SEME = """(.*?)"""', T, re.S).group(1); BOA = re.search(r'BOA = """(.*?)"""', T, re.S).group(1)
def cambia(s, a, b): assert s.count(a) == 1, a; return s.replace(a, b)
BOA = cambia(BOA, "([tws, punti])", "([tws, punti, seme, freno])"); BOA = cambia(BOA, "__seed(77)", "if (!freno) FIOCCO.barca.acquaLat = 0; __seed(seme)"); BOA = cambia(BOA, "R.t < 290", "R.t < 440")
BOA = cambia(BOA, "let f = null;", "let f = null, tr = [], k = 0, ten = [], era = false;")
BOA = cambia(BOA, "sv.run(dt, 1);", "sv.run(dt, 1); { const s = b.S, w = norm180(windAt(s.x, s.y).twd - s.h), A = Math.abs(w), lato = w >= 0 ? 1 : -1; if (k++ % 30 === 0) tr.push([+(R.t - 200).toFixed(0), +(s.u * KN).toFixed(1), Math.round(w), Math.round(Math.hypot(s.x - R.marks[1].x, s.y - R.marks[1].y)), b.abbrivio ? 'abbrivio' : '', b.viraPiano ? 'piano' : '', b.side]); if (A < 40 && !era){ era = true; ten.push([+(R.t - 200).toFixed(1), +(s.u * KN).toFixed(2), lato, null]); } if (era && A > 44){ era = false; ten[ten.length - 1][3] = lato !== ten[ten.length - 1][2]; } }")
BOA = cambia(BOA, "t: f,", "t: f, tr, ten,")
tws = float(sys.argv[1]); a, z = map(int, sys.argv[2].split("-")); fr = "senza" not in sys.argv; P = [[x, y] for x in (-25, -10, 0, 10, 25) for y in (-6, 15)]
with sync_playwright() as p:
    b = p.chromium.launch(); tot = []; 
    for s in range(a, z + 1):
        pg = b.new_page(viewport={"width": 1360, "height": 650}); pg.add_init_script(SEME); pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); pg.wait_for_timeout(200)
        for q in pg.evaluate(BOA, [tws, P, s if s else 77, fr]): tot.append((s, q))
        pg.close()
    b.close()
L = [(s, q) for s, q in tot if q["t"] is None or q["t"] > 90]; ten = [t for _, q in tot for t in q["ten"] if t[3] is not None]
print(f"vento {tws:g}, freno {'si' if fr else 'no'}: {len(tot)} partenze, oltre 90 s {len(L)}: {[(s, q['da'], q['t']) for s, q in L]}; mediana {sorted(q['t'] or 999 for _, q in tot)[len(tot)//2]} s; boe sbagliate {sum(q['w'] > 0 for _, q in tot)}")
for lo in [x / 4 for x in range(4, 24)]:
    g = [t for t in ten if lo <= t[1] < lo + .25]
    if g: print(f"  entra a 40 gradi con {lo:.2f}-{lo+.25:.2f} nodi: tentativi {len(g)}, riusciti {sum(t[3] for t in g)}")
if "-v" in sys.argv:
    for s, q in L[:2]:
        print("CASO", s, q["da"], q["t"], "tentativi", q["ten"]); print("  ".join("/".join(map(str, r)) for r in q["tr"][::2]))
