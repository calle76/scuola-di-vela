# Voce 216, criterio A1b: lo strumento di misura_216.py contro scene con velocità d'urto nota. Scene F7s del banco dei tocchi (tests/banco_tocchi.py):
# G e B con prua e velocità fisse, G converge su B di «conv» gradi senza ondeggiare. Velocità d'avvicinamento di riferimento: dalla traiettoria che la scena
# registra (10 volte al secondo, al centimetro), velocità media di ciascuna barca nell'ultimo secondo prima del tocco, proiettata sulla perpendicolare alla
# prua di B. Soglia (scritta nella proposta): entro 0,05 m/s, su almeno 20 scene. (22 dic, dichiarato: il primo riferimento, u * sin(conv), ignorava lo
# scarroccio, che è diverso per le due barche, e stava 0,12 m/s sotto; lo scrive anche lo stesso banco dei tocchi. Soglia invariata.)
# Uso: banco_216.py --semi 4-400   (si usano solo i semi multipli di 4, cioè le scene F7s; il gioco del repo com'è, più l'aggiunta di misura_216.py)
import asyncio, json, math, os, pathlib, shutil, sys, tempfile
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]
src = (ROOT / "tests/banco_tocchi.py").read_text(encoding="utf8").split("\ndef episodi")[0]
ns = {"__file__": str(ROOT / "tests/banco_tocchi.py")}; exec(compile(src, "banco_tocchi", "exec"), ns)
sys.argv += [] ; import importlib.util
sp = importlib.util.spec_from_file_location("m216", QUI / "misura_216.py"); m216 = importlib.util.module_from_spec(sp); sp.loader.exec_module(m216)
SCENA = ns["SCENA7"].replace(" stacchi: window", " m216: (R.contLog || []).map(q => q.m216 || null), stacchi: window")
assert "m216:" in SCENA
async def main():
    a, z = (int(x) for x in ns["arg"]("--semi", "4-400").split("-"))
    d = pathlib.Path(tempfile.mkdtemp(prefix="b216_")); shutil.copy(ROOT / "index.html", d); shutil.copytree(ROOT / "js", d / "js")
    for x in ROOT.iterdir():
        if x.is_dir() and x.name in ("font", "fonts", "img", "immagini", "assets"): (d / x.name).symlink_to(x)
    m216.aggiungi(d); url = (d / "index.html").as_uri() + "#collaudo"
    from playwright.async_api import async_playwright
    righe = []
    async with async_playwright() as pw:
        b = await getattr(pw, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        for s in range(a, z + 1):
            P = ns["parametri7"](s)
            if P["fam"] != "F7s": continue
            pg = await b.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(ns["SEME"])
            await pg.goto(url); await pg.wait_for_timeout(150); r = await pg.evaluate(SCENA, [P, None]); await pg.close()
            u = P["barche"][1]["u"]; atteso = u * math.sin(math.radians(P["conv"])); m = [x for x in r["m216"] if x]
            T = m[0]["t0"] - 120 if m else None; prima = [x for x in r["rec"] if T is not None and T - 1.25 <= x[0] <= T]
            righe.append({"seme": s, "conv": P["conv"], "u": u, "atteso": round(atteso, 3), "primo": m[0] if m else None, "rec": prima})
            print(json.dumps(righe[-1]), flush=True)
        await b.close()
    shutil.rmtree(d)
    def vero(x):   # riga: [t, G: lat, up, h, nodi, ..., B da indice 9: lat, up, h, ...]
        a, z = x["rec"][0], x["rec"][-1]; dt = z[0] - a[0]; h = math.radians(z[11]); n = (math.cos(h), -math.sin(h))
        return abs(((z[1] - a[1]) - (z[9] - a[9])) / dt * n[0] + ((z[2] - a[2]) - (z[10] - a[10])) / dt * n[1])
    ok = [x for x in righe if x["primo"] and x["primo"]["vn"] is not None and len(x["rec"]) >= 8]; scarti = [abs(x["primo"]["vn"] - vero(x)) for x in ok]
    print(f"A1b: scene F7s {len(righe)}, con un primo tocco misurato {len(ok)}; scarto |vn - traiettoria|: massimo {max(scarti) if scarti else float('nan'):.3f} m/s, entro 0,05 m/s {sum(e <= 0.05 for e in scarti)} su {len(scarti)}; errori pagina {errs[:2]}")
    print("A1b " + ("PASSA" if len(ok) >= 20 and all(e <= 0.05 for e in scarti) else "NON PASSA" if len(ok) >= 20 else "POCHI CASI"))
asyncio.run(main())
