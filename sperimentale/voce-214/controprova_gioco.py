# Voce 214, 1.4.65: la «guardano tutte» del gioco (js/ del repo com'e', o con la patch nel giro Misura) deve dare le stesse regate della copia di studio col caso
# vhsoy, e la «di oggi» le stesse della copia senza lettere; tutte e due SENZA i conti della partenza a turni, perche' il gioco li fa solo con piu' di 6 barche
# (js/regate.js, conTurni) e la copia li fa coi casi q e v (prima versione di questa controprova: confrontava col caso 6q della conferma, che ha i turni: 0 su 12 anche con la guida di oggi).
# Stessa corsa di misura_210 (3 minuti di preparazione); la guida del gioco si accende con allen.regate[0].v214 come fa il menu'. Confronta tutti i campi tranne tempo per passo e contatori della guida.
# Uso: python sperimentale/voce-214/controprova_gioco.py --semi A-B deriva|fiocco [--vento 6,10,14]   (giro Misura: versione «patch» con sperimentale/voce-214/v1.4.65.patch)
import asyncio, json, pathlib, shutil, sys, tempfile
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]; sys.path.insert(0, str(QUI.parent / "voce-210"))
barca = "fiocco" if "fiocco" in sys.argv else "deriva"; a, z = map(int, sys.argv[sys.argv.index("--semi") + 1].split("-")); venti = [int(v) for v in (sys.argv[sys.argv.index("--vento") + 1] if "--vento" in sys.argv else "6,10,14").split(",")]
sys.argv = [sys.argv[0], "--casi", "6f", "--prep", "180"]
import misura_210 as M
M.TURNI = 0
M.c("Object.assign(allen.regate[0], { tri, giri, tws,", "Object.assign(allen.regate[0], { v214: !!window.__V214, tri, giri, tws,")
TOGLI = {"caso", "msPasso", "errori", "n214"} | set(M.TOGLI)
async def main():
    from playwright.async_api import async_playwright
    g = pathlib.Path(tempfile.mkdtemp(prefix="cp214_")); shutil.copy(ROOT / "index.html", g); shutil.copytree(ROOT / "js", g / "js")
    for x in ROOT.iterdir():
        if x.is_dir() and x.name in ("font", "fonts", "img", "immagini", "assets"): (g / x.name).symlink_to(x)
    C = {"oggi": M.copia(6, 70.0, 0, 1, False, [6], ""), "tutte": M.copia(6, 70.0, 0, 1, False, [6], "vhsoy")}
    uguali = tot = 0
    async with async_playwright() as p:
        br = await p.chromium.launch()
        async def corsa(d, s, w, v):
            q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
            await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
            await q.evaluate(f"() => {{ window.__V214 = {'true' if v else 'false'}; }}")
            r = await q.evaluate(M.J, [s, w, barca == "fiocco", False, False, True, False]); await q.close()
            return {k: x for k, x in r.items() if k not in TOGLI}, errs
        for s in range(a, z + 1):
            for w in venti:
                for guida in ("oggi", "tutte"):
                    A, ea = await corsa(g, s, w, guida == "tutte"); B, eb = await corsa(C[guida], s, w, False)
                    ok = A == B and not ea and not eb and A["n"] == 5; tot += 1; uguali += ok
                    print(json.dumps({"seme": s, "tws": w, "barca": barca, "guida": guida, "uguale": ok, "diversi": [k for k in B if A.get(k) != B[k]][:8], "errori": (ea + eb)[:2]}), flush=True)
        await br.close()
    for d in [g, *C.values()]: shutil.rmtree(d)
    print(f"controprova {barca} semi {a}-{z}: {uguali} su {tot} uguali alla copia di studio"); sys.exit(uguali != tot or not tot)
asyncio.run(main())
