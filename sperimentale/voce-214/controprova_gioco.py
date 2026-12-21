# Voce 214, 1.4.65: la «guardano tutte» del gioco (js/ del repo, com'e' ora) deve dare le stesse regate del caso 6vhsoy della copia misurata nella conferma
# (sperimentale/voce-214/boa-y2/conferma_*.txt.gz, giri 50889615208 e 50889628613), e la «di oggi» le stesse del caso 6q. Stessa corsa di misura_210 (3 minuti di preparazione),
# la guida accesa con allen.regate[0].v214 come fa il menu'. Confronta tutti i campi tranne il tempo per passo e il nome del caso.
# Uso: python sperimentale/voce-214/controprova_gioco.py deriva|fiocco primo ultimo [venti, es. 6,10,14]
import asyncio, gzip, json, pathlib, shutil, sys, tempfile
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]; sys.path.insert(0, str(QUI.parent / "voce-210"))
barca, a, z = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); venti = [int(v) for v in (sys.argv[4] if len(sys.argv) > 4 else "6,10,14").split(",")]
sys.argv = [sys.argv[0], "--casi", "6q", "--prep", "180"]
import misura_210 as M
M.c("Object.assign(allen.regate[0], { tri, giri, tws,", "Object.assign(allen.regate[0], { v214: !!window.__V214, tri, giri, tws,")
RIF = {(x["seme"], x["tws"], x["caso"]): x for x in (json.loads(l) for l in gzip.open(QUI / f"boa-y2/conferma_{barca}.txt.gz", "rt") if l.startswith("{"))}
TOGLI = {"caso", "msPasso", "errori", "n214"}
async def main():
    from playwright.async_api import async_playwright
    d = pathlib.Path(tempfile.mkdtemp(prefix="cp214_")); shutil.copy(ROOT / "index.html", d); shutil.copytree(ROOT / "js", d / "js")
    for x in ROOT.iterdir():
        if x.is_dir() and x.name in ("font", "fonts", "img", "immagini", "assets"): (d / x.name).symlink_to(x)
    uguali = tot = 0
    async with async_playwright() as p:
        br = await p.chromium.launch()
        for s in range(a, z + 1):
            for w in venti:
                for guida, caso in (("oggi", "6q"), ("tutte", "6vhsoy")):
                    q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                    await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                    await q.evaluate(f"() => {{ window.__V214 = {'true' if guida == 'tutte' else 'false'}; }}")
                    r = await q.evaluate(M.J, [s, w, barca == "fiocco", False, False, True, False]); await q.close()
                    ref = RIF[(s, w, caso)]; A = {k: v for k, v in r.items() if k not in TOGLI and k not in M.TOGLI}; B = {k: v for k, v in ref.items() if k not in TOGLI and k not in ("seme", "tws", "barca")}
                    ok = A == B and not errs; tot += 1; uguali += ok
                    print(s, w, guida, "uguale" if ok else "DIVERSA", [k for k in B if A.get(k) != B[k]][:6], errs[:1], flush=True)
        await br.close()
    shutil.rmtree(d)
    print(f"controprova: {uguali} su {tot} uguali alle regate misurate"); sys.exit(uguali != tot or not tot)
asyncio.run(main())
