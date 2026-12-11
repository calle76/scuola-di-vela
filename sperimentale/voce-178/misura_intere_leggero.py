# Voce 178 (12 dic 2026): copia di sperimentale/voce-168/misura_intere.py con il vento a 6, 7 o 8 nodi (6 + seme % 3) e, se la pagina ha la patch
# del lato (sv.lato), il lato acceso: criterio W3 (contatti e non arrivati). Il resto identico.
# Regate intere del torneo lungo col pilota, una riga JSON per seme: contatti (istante, coppia, colpa, regola, distanza dalla boa), arrivi. Serve alla voce 168
# (C4, C5: contatti con verdetto cambiato dalla memoria T181, solo con la patch) e alla 114 A (V5, V6). Non promuove né boccia.
# Uso: python sperimentale/voce-168/misura_intere.py --semi 80001-80003      (BROWSER=firefox)      |   --leggi gioco.txt patch.txt
import asyncio, collections, json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A_ = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A_)
C = A_["CORSA"]
assert "T.regate[k] = { tws: seme % 2 ? 12 : 10," in C and "semina(); sv.simTime = 0; sv.openItem" in C
C = C.replace("T.regate[k] = { tws: seme % 2 ? 12 : 10,", "T.regate[k] = { tws: 6 + seme % 3,").replace("semina(); sv.simTime = 0; sv.openItem", "if (sv.lato) sv.lato(true); semina(); sv.simTime = 0; sv.openItem")
C = C.replace("while (R.t < 1500", """const sos = []; if (typeof T181 !== 'undefined'){ const o0 = debito18; debito18 = (A, B) => { const r = o0(A, B); if (!r && R.zona){ const i = R.boats.indexOf(A), j = R.boats.indexOf(B), k = Math.min(i, j) + '-' + Math.max(i, j);
      if (R.zona[k] && !mureOpposteBolina(A, B)) sos.push([R.t, k]); } return r; }; }
  while (R.t < 1500""", 1)
C = C.replace("return { fin: R.boats[0].fin };", """return { fin: R.boats.map(b => b.fin), nz: R.nZona || 0, sos: sos.length, cont: (R.contLog || []).map(c => ({ t: +c.t.toFixed(2), i: c.i, j: c.j, g: c.g, r: c.r, g0: c.g0, dm: c.dm,
    c168: sos.some(x => Math.abs(x[0] - c.t) < 0.02 && x[1] === Math.min(c.i, c.j) + '-' + Math.max(c.i, c.j)) })) };""")
async def corri(a, z):
    from playwright.async_api import async_playwright
    os.set_blocking(sys.stdout.fileno(), True)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            q = await b.new_page(); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
            await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); await q.evaluate("() => { __sv.lungo = true; }")
            r = await q.evaluate(C, [s % 4, s, 0]); await q.close(); print(json.dumps({"seme": s, **r, "errori": errs[:2]}), flush=True)
        await b.close()
def leggi(fs):
    for f in fs:
        X = [json.loads(l) for l in open(f) if l.startswith("{")]; c = [k for x in X for k in x["cont"]]; post = [k for k in c if k["t"] >= 0]; boa = [k for k in post if k["dm"] is not None and k["dm"] <= 13.6]
        tu = [k for k in c if k.get("g") == 0]; reg = collections.Counter(k["r"] for k in boa)
        print(f"{f}: {len(X)} regate, errori {sum(bool(x['errori']) for x in X)}; contatti {len(c)} (prima {len(c) - len(post)}, dopo {len(post)}, alla boa {len(boa)} {dict(reg)}); colpa del giocatore {len(tu)} (prima {sum(k['t'] < 0 for k in tu)}); "
              f"debiti {sum(x['nz'] for x in X)}; verdetti cambiati dalla memoria {sum(k['c168'] for k in c)}; non arrivati {sum(v is None for x in X for v in x['fin'])}")
        for x in X:
            for k in x["cont"]:
                if k["c168"]: print("   ", x["seme"], k)
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
