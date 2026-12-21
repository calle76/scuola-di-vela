# Voce 214, cause delle boe dal lato sbagliato (21 dic, dopo la conferma). Rigioca regate della conferma (copia di misura_210, casi 6q e 6v o varianti)
# e a ogni boa dal lato sbagliato di un rivale (k < 0 in roundCheck, come conta il gioco) scrive: tempo, barca, lato, distanza dalla boa, se negli
# ultimi 10 s la guida nuova ha deciso (e quante volte, con quale scarto dalla rotta voluta e se frenando), prua, velocita', rotta voluta, barca da evitare.
# Uso: python sperimentale/voce-214/diag_boe.py fiocco 6q,6v 214123:14 214144:10 ... [--semi A-B]  (su GitHub, giro Misura: --semi sceglie le corse del pezzo; righe sull'uscita)
import asyncio, json, pathlib, sys
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI.parent / "voce-210"))
SEMI = sys.argv[sys.argv.index("--semi") + 1] if "--semi" in sys.argv else None; ARG = [a for i, a in enumerate(sys.argv[1:], 1) if a != "--semi" and sys.argv[i - 1] != "--semi"]
sys.argv = [sys.argv[0], "--casi", ARG[1], "--prep", "180"]   # 3 minuti di preparazione, come la conferma (la prima versione girava con 60: regate diverse)
import copia as C
_v214 = C.v214
def v214(s, giro=""):   # strumenti solo per questa diagnosi: memoria delle decisioni e registro delle boe sbagliate
    s = _v214(s, giro)
    s = C._c(s, "    b.d214 = { h: sc.h,", "    (b.log214 || (b.log214 = [])).push([+R.t.toFixed(1), Math.round(norm180(sc.h - desired)), sc.fr ? 1 : 0, oc ? R.boats.indexOf(oc) : -1, ok.length ? 1 : 0]); if (b.log214.length > 60) b.log214.shift();\n    b.d214 = { h: sc.h,")
    return s
C.v214 = v214
_copia = C._copia
def _copia2(n, metri, turni, lato, m):
    d = _copia(n, metri, turni, lato, m); f = d / "js" / "regate.js"; s = f.read_text(encoding="utf8")
    s = C._c(s, "      if (k < 0){ b.wrongMarks = (b.wrongMarks || 0) + 1;", """      if (k < 0){ const mm = R.marks[b.leg - 1], L4 = (b.log214 || []).filter(x => x[0] >= R.t - 10); (R.wmLog || (R.wmLog = [])).push({ t: +R.t.toFixed(1), i: R.boats.indexOf(b), leg: b.leg, d: +Math.hypot(mm.x - s.x, mm.y - s.y).toFixed(1), h: Math.round(s.h), u: +s.u.toFixed(2), rnd: +(b.rnd || 0).toFixed(2), t214: b.t214 != null ? +(R.t - b.t214).toFixed(1) : null, dec: L4, cede: b.cedeA ? R.boats.indexOf(b.cedeA) : -1, virando: !!b.virando, stacca: !!b.stacca, giri: b.gCum != null }); }
      if (k < 0){ b.wrongMarks = (b.wrongMarks || 0) + 1;""")
    f.write_text(s, encoding="utf8"); return d
C._copia = _copia2
import misura_210 as M
M.copia = C.copia
M.c("return { zz:", "return { wm: R.wmLog || [], marks: R.marks.map(m => [Math.round(m.x), Math.round(m.y), m.out === undefined ? null : Math.round(m.out)]), zz:")
async def main():
    from playwright.async_api import async_playwright
    barca, casi = ARG[0], ARG[1].split(","); corse = [tuple(map(int, x.split(":"))) for x in ARG[2:]]
    if SEMI: a, z = map(int, SEMI.split("-")); corse = [c for c in corse if a <= c[0] <= z]
    D = {k: M.fai(k) for k in casi}; out = sys.stdout if SEMI else open(QUI / "diag" / f"boe_{barca}.jsonl", "a")
    async with async_playwright() as p:
        br = await p.chromium.launch()
        for s, w in corse:
            for k, d in D.items():
                q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                r = await q.evaluate(M.J, [s, w, barca == "fiocco", False, False, True, False]); await q.close()
                out.write(json.dumps({"seme": s, "tws": w, "caso": k, "boeMale": r["boeMale"], "zz": r["zz"], "marks": r["marks"], "wm": r["wm"], "errori": errs[:2]}) + "\n"); out.flush()
                print(s, w, k, "boe male", r["boeMale"], "registrate", len(r["wm"]), errs[:1], file=sys.stderr, flush=True)
        await br.close()
asyncio.run(main())
