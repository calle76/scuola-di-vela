# Voce 216, la patch NEL GIOCO (docs/PROPOSTA-VOCE-216.md §10): corre l'allenamento del gioco del repo com'e' (o con v1.4.66.patch nel giro Misura), non la copia di studio.
# Stessa corsa di misura_210 (pilota al posto del giocatore, 180 s di preparazione); barche e guida come le mette il menu' (allSel.n, allen.regate[0].v214).
# «var» esce dal gioco: b4f2d30 se js/regate.js ha aiuto216, se no 0; cosi' leggi_216e.py legge insieme i due file del giro.
# Uso: misura_gioco_216.py --semi A-B [--casi fiocco:24:tutte,...] [--vento 6,10,14]     confronto al bit: --uguali gioco.txt patch.txt
import asyncio, json, os, pathlib, sys
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]; ARG = sys.argv[1:]
def arg(n, d=None): return ARG[ARG.index(n) + 1] if n in ARG else d
def uguali(a, b):
    L = [{(x["barca"], x["caso"], x["seme"], x["tws"]): {k: v for k, v in x.items() if k not in ("msPasso", "var", "t216")} for x in map(json.loads, (l for l in open(f, encoding="utf8") if l.startswith("{")))} for f in (a, b)]
    casi = {}
    for k in set(L[0]) | set(L[1]): u = casi.setdefault(k[:2], [0, 0]); u[1] += 1; u[0] += k in L[0] and k in L[1] and L[0][k] == L[1][k]
    for k, (u, t) in sorted(casi.items()): print(*k, f"identiche {u} su {t}")
    if not casi: sys.exit("nessuna regata")
if "--uguali" in ARG: uguali(*ARG[ARG.index("--uguali") + 1:][:2]); sys.exit()
sys.path.insert(0, str(QUI.parent / "voce-210")); sys.argv = [sys.argv[0], "--casi", "6f", "--prep", "180"]
import misura_210 as M
M.c("allSel.sei = sei;", "allSel.sei = true; allSel.n = String(window.__N); allSel.guida = window.__G;")
M.c("Object.assign(allen.regate[0], { tri, giri, tws,", "Object.assign(allen.regate[0], { v214: window.__G === 'tutte', tri, giri, tws,")
M.c("return { zz:", "return { t216: Math.round(R.t216 || 0), v214: !!R.v214, zzPre: (R.zzR || []).filter(z => z[0] < 0).length, zz:")
VAR = "b4f2d30" if "aiuto216" in (ROOT / "js/regate.js").read_text(encoding="utf8") else "0"
async def main():
    from playwright.async_api import async_playwright
    a, z = map(int, arg("--semi").split("-"))
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in map(int, arg("--vento", "6,10,14").split(",")):
                for c in arg("--casi", "fiocco:24:tutte").split(","):
                    barca, n, guida = c.split(":"); errs = []
                    q = await br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e))); q.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                    await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                    await q.evaluate(f"() => {{ window.__N = {int(n)}; window.__G = '{guida}'; }}")
                    r = await q.evaluate(M.J, [s, w, barca == "fiocco", False, False, True, False]); await q.close()
                    assert r["n"] == int(n) - 1 and r["v214"] == (guida == "tutte"), (c, r["n"], r["v214"])
                    print(json.dumps({"seme": s, "tws": w, "barca": barca, "caso": f"{n}:{guida}", "var": VAR, **{k: v for k, v in r.items() if k not in M.TOGLI}, "errori": errs[:2]}), flush=True)
        await br.close()
asyncio.run(main())
