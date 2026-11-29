# Banco delle precedenze, famiglia F7 «tocco e ritocco» (voce 106, docs/PROPOSTA-VOCE-106.md, richiesta di Ale). Usa la scena della tappa 2
# (tests/banco_tappa2.py, SCENA2): il giocatore G accanto a un rivale B con le stesse mure di bolina, TUTTI E DUE con prua e velocità fisse (si misura il
# conteggio dei contatti, non la guida: con B guidato dal gioco dopo il primo contatto si scostava e i ritocchi erano rari, prova su 8 semi).
#   F7  G ondeggia (prua ± A gradi con periodo P s) e converge un poco su B: tocchi separati da qualche secondo
#   F7s «struscio»: G converge di 2-5° su B senza ondeggiare, alla stessa velocità: tocchi continui, deve restare un contatto solo
# Misura non invasiva: i tocchi (scafi sovrapposti) li segna il gioco in R.tocchi (solo #collaudo, dalla 1.3.85), i contatti contati in R.contLog.
# Un episodio di tocco = istanti di tocco a meno di 1 s l'uno dall'altro; per ogni episodio dopo il primo: secondi senza toccarsi dal precedente e se il
# gioco ha contato un contatto nuovo (entro 0,1 s dall'inizio dell'episodio).
# 29 nov: «stacco» = fra un episodio e il successivo gli scafi sono arrivati ad almeno 0,5 m (la regola di D_STACCO, misurata qui col contorno degli scafi, polySep).
# 29 nov: --stacco D (default 0,5) misura lo «stacco» a D m, per provare la regola con D_STACCO 1 e 2 m (con 0,5 lo stacco era più piccolo di quello che la regola chiede).
# Uso: python tests/banco_tocchi.py --semi 1-200 [--v106 1,0.5] [--stacco 0.5]   (BROWSER=firefox; RADICE=copia del gioco). Lettore: tests/banco_leggi106.py
import asyncio, json, math, os, pathlib, random, re, sys
from playwright.async_api import async_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import banco_tappa2 as T2
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
RADICE = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parent.parent)
URL = (RADICE / "index.html").as_uri() + "#collaudo"
SEME = re.search(r'SEME = """(.*?)"""', (pathlib.Path(__file__).resolve().parent / "banco_precedenze.py").read_text(encoding="utf-8"), re.S).group(1)
V106 = [float(x) for x in arg("--v106").split(",")] if arg("--v106") else None
STACCO = float(arg("--stacco", "0.5"))
SCENA7 = (T2.SCENA2
    .replace("me.S.h = (twd + gq.h + 360) % 360;", "me.S.h = (twd + gq.h + (gq.osc ? gq.osc[0] * Math.sin(2 * Math.PI * n * dt / gq.osc[1]) : 0) + 360) % 360;")
    .replace("sv.run(dt, 1);\n  }", "for (const q of P.barche) if (q.fisso){ const o = slot[q.k]; o.S.h = (twd + q.h + 360) % 360; o.S.r = 0; o.S.u = q.u; }\n    sv.run(dt, 1); { const A = slot.G, B = slot.B, g = -polySep(hullWorld(A.S), hullWorld(B.S), A.S.x, A.S.y, B.S.x, B.S.y).pen; if (g >= " + str(STACCO) + " && !window.__st){ window.__st = 1; (window.__stacchi = window.__stacchi || []).push(+(R.t - 120).toFixed(3)); } else if (g < " + str(STACCO) + ") window.__st = 0; }\n  }")
    .replace("if (P.v105 && sv.v105) sv.v105(...P.v105);", "if (P.v106 && sv.v106) sv.v106(...P.v106);")
    .replace("R.contacts = {}; R.contLog = [];", "R.contacts = {}; R.contactsU = {}; R.tocchi = []; R.contLog = [];")
    .replace("return { rec, cont,", "return { stacchi: window.__stacchi || [], tocchi: (R.tocchi || []).filter(c => lab(c[1]) >= 0 && lab(c[2]) >= 0).map(c => +(c[0] - 120).toFixed(3)), rec, cont,"))
assert SCENA7.count("gq.osc") == 3 and "q.fisso" in SCENA7 and "R.tocchi = []" in SCENA7 and "tocchi:" in SCENA7 and "sv.v106" in SCENA7

# 29 nov (voce 106, dopo la prima guardia, dichiarato): periodo dell'ondeggiamento da 3-12 a 3-25 s: con T_NUOVO 10 la guardia non aveva episodi oltre 11 s (N2 con 0 casi)
def parametri7(seme):
    r = random.Random(seme); fam = "F7s" if seme % 4 == 0 else "F7"; h = -45.0; u = T2.U["bolina"]
    # sempre sottovento di B: sopravento lo scarroccio diverso delle due barche la portava via (da 2,1 a 4,5 m in 30 s, seme 1)
    lat = r.uniform(1.5, 2.3); back = r.uniform(-2, 2); lato = -1; r.random(); f = T2.fwd(h); dx = (math.cos(math.radians(h)), -math.sin(math.radians(h)))  # destra della prua
    bx, by = r.uniform(-10, 10), -150.0; gx, gy = bx + lato * lat * dx[0] - back * f[0], by + lato * lat * dx[1] - back * f[1]
    if fam == "F7": conv, osc, k = r.uniform(0, 1.5), [round(r.uniform(6, 12), 1), round(r.uniform(3, 25), 1)], 1.0
    else: conv, osc, k = r.uniform(1, 3), None, 1.0
    g = {"k": "G", "x": gx, "y": gy, "h": h - lato * conv, "u": u * k, "leg": "boa"}
    if osc: g["osc"] = osc
    return {"seme": seme, "fam": fam, "tappa": 106, "lat": round(lat, 2), "back": round(back, 2), "lato": lato, "conv": round(conv, 2), "osc": osc, "k": round(k, 3),
            "rif": "boa", "dur": 30, "barche": [g, {"k": "B", "x": bx, "y": by, "h": h, "u": u, "leg": "boa", "fisso": True}]}

def episodi(tt):  # istanti di tocco a meno di 1 s l'uno dall'altro: lo stesso episodio (strusciando gli scafi si staccano 0,1-0,25 s a ogni spinta del gioco)
    E = []
    for t in sorted(tt):
        if E and t - E[-1][1] <= 1.0: E[-1][1] = t
        else: E.append([t, t])
    return E

async def main():
    a, z = (int(x) for x in arg("--semi", "1-10").split("-"))
    async with async_playwright() as pw:
        b = await getattr(pw, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        for s in range(a, z + 1):
            P = parametri7(s)
            if V106: P["v106"] = V106
            pg = await b.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
            await pg.goto(URL); await pg.wait_for_timeout(150); r = await pg.evaluate(SCENA7, [P, None]); await pg.close()
            E = episodi(r["tocchi"]); cont = [c["t"] for c in r["cont"]]
            ep = [{"t": round(e[0], 2), "dur": round(e[1] - e[0], 2), "gap": round(e[0] - E[k - 1][1], 2) if k else None, "stacco": bool(k) and any(E[k - 1][1] < x < e[0] for x in r["stacchi"]),
                   "contato": any(abs(c - e[0]) <= 0.1 for c in cont)} for k, e in enumerate(E)]
            out = {k: P[k] for k in ("seme", "fam", "tappa", "lat", "back", "lato", "conv", "osc", "k")}
            out.update(ep=ep, cont=r["cont"], pen=r["pen"])
            print("SCENA " + json.dumps(out, ensure_ascii=False, separators=(",", ":")), flush=True)
        await b.close()
    print("errori pagina:", errs[:3]); sys.exit(1 if errs else 0)
asyncio.run(main())
