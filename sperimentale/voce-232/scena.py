# Voce 232, C1-C3 (docs/PROPOSTA-VOCE-232.md §4): la scena di traccia.py (una barca sola attorno alla boa di disimpegno, 10 partenze, fino a 240 s) con le varianti di varianti.patch. Il gioco non si tocca.
# Uso (giro «Misura», con e senza patch): scena.py --semi A-B [--vento 5,6,8] [--varianti oggi,A,B,C]      lettore: scena.py --leggi file...
import json, os, pathlib, re, statistics as st, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; ARG = sys.argv[1:]; VAR = {"oggi": (1.1, 0), "A": (1.25, 0), "B": (1.1, 15), "C": (1.25, 15), "D": (1.1, 15, 15), "E": (1.1, 0, 15)} # D ed E aggiunte dopo i semi 1-12 di A, B e C: presa la velocita' per virare, si vira
def arg(n, d): return ARG[ARG.index(n) + 1] if n in ARG else d
if "--leggi" in ARG:
    for f in ARG[ARG.index("--leggi") + 1:]:
        L = [json.loads(x) for x in open(f, encoding="utf8") if x.startswith("{")]; print(f, len(L), "pagine, errori", sum(bool(r["err"]) for r in L))
        for v in VAR:
            for w in sorted({r["tws"] for r in L}):
                Q = [(r["seme"], *q) for r in L if r["var"] == v and r["tws"] == w for q in r["q"]]
                if Q: lente = [(s, d, t) for s, d, t, _ in Q if t is None or t > 90]; print(f"  {v:5s} {w:g} nodi: {len(Q)} partenze, oltre 90 s {len(lente)} {lente[:5]}, boe sbagliate {sum(q[3] > 0 for q in Q)}, mediana {st.median(q[2] or 999 for q in Q)} s, media {st.mean(q[2] or 240 for q in Q):.1f} s")
    sys.exit(0)
from playwright.sync_api import sync_playwright
T = (ROOT / "tests/collaudo_avanti.py").read_text(); SEME = re.search(r'SEME = """(.*?)"""', T, re.S).group(1); BOA = re.search(r'BOA = """(.*?)"""', T, re.S).group(1)
for a, b in (("([tws, punti])", "([tws, punti, seme, v])"), ("__seed(77)", "if (v) V232 = { soglia: v[0], tiene: v[1], vira: v[2] || 0 }; __seed(seme)"), ("R.t < 290", "R.t < 440")):
    assert BOA.count(a) == 1, a; BOA = BOA.replace(a, b)
c = "let V232 =" in (ROOT / "js/regate.js").read_text(); P = [[x, y] for x in (-25, -10, 0, 10, 25) for y in (-6, 15)]; a, z = map(int, arg("--semi", "1-1").split("-"))
with sync_playwright() as p:
    b = getattr(p, os.environ.get("BROWSER", "chromium")).launch()
    for s in range(a, z + 1):
        for w in map(float, arg("--vento", "5,6,8").split(",")):
            for v in arg("--varianti", "oggi,B,D,E").split(",") if c else ["oggi"]:
                pg = b.new_page(viewport={"width": 1360, "height": 650}); err = []; pg.on("pageerror", lambda e: err.append(str(e))); pg.add_init_script(SEME); pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); pg.wait_for_timeout(300)
                r = pg.evaluate(BOA, [w, P, s, list(VAR[v]) if c else None]); assert len(r) == 10 and all(q["n"] == 24 and q["si"] for q in r), r[:1]
                print(json.dumps({"seme": s, "tws": w, "var": v, "q": [[q["da"], q["t"], q["w"]] for q in r], "err": err}), flush=True); pg.close()
    b.close()
