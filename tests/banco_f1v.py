# Famiglia F1v del banco (voce 138, docs/PROPOSTA-VOCE-138.md §3-4): incrocio a mure diverse, la barca con la precedenza (A, mure a dritta) VIRA
# (3 semi su 4) o POGGIA (1 su 4, per controllo) a un istante sorteggiato mentre B (mure a sinistra) arriva. Barche guidate su rotte fisse con la scena
# di tests/banco_casi.py (la guida dei rivali non decide niente): si misura solo la giuria. Per ogni seme tre corse nella stessa pagina nuova:
#   «dritte» (nessuna manovra: la distanza minima vera fra gli scafi), «senza» (V138 spenta: il gioco della 1.3.95), «con» (V138 accesa).
# d: distanza fra le linee di chiglia (la misura di distScafi e di MARGINE_14) prevista a rotta e velocità costanti per T15 s dall'istante della manovra,
#    calcolata QUI in Python, non dal gioco (il metro non dipende da ciò che si misura).
# Parametri (ipotesi nostre): velocità 2,3 m/s ±10%; incrocio a dA = 8-20 m da A; B sfasata di s = -14..14 m (prima prova su 20 semi con -7..7: quasi tutte d = 0, allargata prima di misurare) lungo la sua rotta (s > 0: passerebbe davanti);
#    «passa» (metà dei semi): B in poppa passa sulla dritta di A a 1-6 m di lato (le occasioni di virarle addosso). Il resto: metà con B in POPPA mure a sinistra (prua 160-178° dal vento, 2,3-3,1 m/s, come la Rossa dell'oss. 158): con B di bolina chi vira si allontana
#    da lei e nel secondo giro sui semi di guardia non c'era nessun contatto dopo la virata con d > 2 m (T1 non passava; aggiunto e dichiarato);
#    manovra fra 4,5 s prima e 1,5 s dopo l'incrocio (primo giro sui semi di guardia con 0,5-4,5 s prima: nessun contatto dopo la virata con d > 2 m, T1 non
#    passava; allargata e dichiarata); virata a 20°/s fino a 45° sulle mure nuove con velocità all'80%; poggiata di 35° a 10°/s.
# Semi: 25501-26300 per guardare, 26301-27100 per la conferma (scritti nella proposta). Uso: python tests/banco_f1v.py --semi 25501-25600  (BROWSER=firefox)
import asyncio, json, math, os, pathlib, random, sys
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI))
import banco_casi as BC
from playwright.async_api import async_playwright
T15, HALF = 5.2, 2.1

def fwd(h): return (math.sin(math.radians(h)), math.cos(math.radians(h)))
def dpts(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)
def chiglia(p, h): f = fwd(h); return ((p[0] - f[0] * HALF, p[1] - f[1] * HALF), (p[0] + f[0] * HALF, p[1] + f[1] * HALF))
def dseg(s1, s2): return min(dpts(s1[0], *s2), dpts(s1[1], *s2), dpts(s2[0], *s1), dpts(s2[1], *s1))
def previsione(pa, ha, ua, pb, hb, ub):
    m = 1e9
    for i in range(int(T15 / 0.05) + 1):
        t = i * 0.05; fa, fb = fwd(ha), fwd(hb)
        m = min(m, dseg(chiglia((pa[0] + fa[0] * ua * t, pa[1] + fa[1] * ua * t), ha), chiglia((pb[0] + fb[0] * ub * t, pb[1] + fb[1] * ub * t), hb)))
    return m

def scena(seme):
    r = random.Random(seme)
    uA, uB, dA, s = 2.3 * r.uniform(0.9, 1.1), 2.3 * r.uniform(0.9, 1.1), r.uniform(8, 20), r.uniform(-14, 14)
    tipo = "poggia" if r.random() < 0.25 else "vira"; T = dA / uA; tm = max(0.3, T - r.uniform(-1.5, 4.5))
    q = r.random(); andB = "bolina" if q < 0.25 else "poppa" if q < 0.5 else "passa"; hB = r.uniform(160, 178) if andB != "bolina" else 45.0
    if andB != "bolina": uB = r.uniform(2.3, 3.1)
    fa, fb = fwd(-45), fwd(hB); X = (fa[0] * dA, fa[1] * dA); lb = uB * T - s
    pa, pb = (0.0, 0.0), (X[0] - fb[0] * lb, X[1] - fb[1] * lb)
    if andB == "passa":  # B in poppa passa sulla dritta di A a l = 1,5-4,5 m di lato, al traverso all'istante T; A manovra fra 3 s prima e 0,5 s dopo
        l = r.uniform(1.5, 4.5); Q = (X[0] + 0.7071 * l, X[1] + 0.7071 * l); pb = (Q[0] - fb[0] * uB * T, Q[1] - fb[1] * uB * T); tm = max(0.3, T - r.uniform(-0.5, 3.0)); s = l
    d = previsione((pa[0] + fa[0] * uA * tm, pa[1] + fa[1] * uA * tm), -45, uA, (pb[0] + fb[0] * uB * tm, pb[1] + fb[1] * uB * tm), hB, uB)
    man = [(tm, 45, 20, 0.8 * uA)] if tipo == "vira" else [(tm, -80, 10, None)]
    return {"seme": seme, "tipo": tipo, "andB": andB, "hB": hB, "uA": uA, "uB": uB, "dA": dA, "s": s, "tm": tm, "T": T, "d": round(d, 3), "pa": pa, "pb": pb, "man": man, "dur": T + 6}

def P_di(S, manovra, v138):
    bs = [{"nome": "A", "k": "A", "x": S["pa"][0], "y": S["pa"][1], "h": -45, "u": S["uA"], "prog": [list(q) for q in S["man"]] if manovra else []},
          {"nome": "B", "k": "B", "x": S["pb"][0], "y": S["pb"][1], "h": S["hB"], "u": S["uB"], "prog": []}]
    P = {"seme": S["seme"], "dur": S["dur"], "barche": bs, "rif": "largo"}
    if v138 is not None: P["v138"] = v138
    return P

async def main():
    a, z = (int(x) for x in BC.arg("--semi", "25501-25520").split("-"))
    async with async_playwright() as pw:
        b = await getattr(pw, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        pg = await b.new_page(); await pg.goto(BC.URL); await pg.wait_for_timeout(150); print("interruttore v138 nel gioco:", await pg.evaluate("!!__sv.v138"), flush=True); await pg.close()
        for seme in range(a, z + 1):
            S = scena(seme); out = {k: S[k] for k in ("seme", "tipo", "andB", "d", "tm", "T", "s", "dA")}
            for nome, man, v in (("dritte", False, 1), ("senza", True, 0), ("con", True, 1)):
                pg = await b.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(BC.SEME)
                await pg.goto(BC.URL); await pg.wait_for_timeout(150); ins = await pg.evaluate(BC.SCENA, [P_di(S, man, v)]); await pg.close()
                out[nome] = {"gap": ins["gapMin"][0], "cont": [[c["t"], "AB"[c["g"]], c["r"]] for c in ins["cont"]]}
            print("F1V " + json.dumps(out, separators=(",", ":")), flush=True)
        await b.close()
    print("errori pagina:", errs[:3]); sys.exit(1 if errs else 0)
if __name__ == "__main__": asyncio.run(main())
