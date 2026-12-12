# Voce 176 A (12 dic 2026): copia di sperimentale/voce-178/misura_intere_leggero.py col vento del torneo (10 o 12 nodi) e, se la pagina ha
# sv.disimpegno, la boa di disimpegno accesa. In piu': A0 (barche arrivate e boe del percorso), A2 (contatti a meno di 13,6 m dalla boa 1 o dal punto
# del disimpegno, misurati dalla posizione delle due barche, uguale con e senza boa), durata (arrivo del primo).
# Regate intere del torneo lungo col pilota, una riga JSON per seme: contatti (istante, coppia, colpa, regola, distanza dalla boa), arrivi. Serve alla voce 168
# (C4, C5: contatti con verdetto cambiato dalla memoria T181, solo con la patch) e alla 114 A (V5, V6). Non promuove né boccia.
# Uso: python sperimentale/voce-168/misura_intere.py --semi 80001-80003      (BROWSER=firefox)      |   --leggi gioco.txt patch.txt
import asyncio, collections, json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A_ = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A_)
C = A_["CORSA"]
assert "T.regate[k] = { tws: seme % 2 ? 12 : 10," in C and "semina(); sv.simTime = 0; sv.openItem" in C
C = C.replace("semina(); sv.simTime = 0; sv.openItem", "if (sv.disimpegno) sv.disimpegno(true); semina(); sv.simTime = 0; sv.openItem")
assert "const R = sv.R, dt = 1 / 60;" in C
C = C.replace("const R = sv.R, dt = 1 / 60;", """const R = sv.R, dt = 1 / 60; const zon = []; { const m = R.mark, a = m.out * Math.PI / 180, P = [[m.x, m.y], [m.x - 50 * Math.cos(a), m.y - 50 * Math.sin(a)]];
    const L = R.contLog = R.contLog || []; L.push = function(o){ zon.push(Math.min(...[o.i, o.j].map(i => Math.min(...P.map(p => Math.hypot(R.boats[i].S.x - p[0], R.boats[i].S.y - p[1])))))); return Array.prototype.push.call(this, o); }; }""")

C = C.replace("while (R.t < 1500", """const sos = []; if (typeof T181 !== 'undefined'){ const o0 = debito18; debito18 = (A, B) => { const r = o0(A, B); if (!r && R.zona){ const i = R.boats.indexOf(A), j = R.boats.indexOf(B), k = Math.min(i, j) + '-' + Math.max(i, j);
      if (R.zona[k] && !mureOpposteBolina(A, B)) sos.push([R.t, k]); } return r; }; }
  while (R.t < 1500""", 1)
C = C.replace("return { fin: R.boats[0].fin };", """return { fin: R.boats.map(b => b.fin), nz: R.nZona || 0, sos: sos.length, cont: (R.contLog || []).map(c => ({ t: +c.t.toFixed(2), i: c.i, j: c.j, g: c.g, r: c.r, g0: c.g0, dm: c.dm,
    c168: sos.some(x => Math.abs(x[0] - c.t) < 0.02 && x[1] === Math.min(c.i, c.j) + '-' + Math.max(c.i, c.j)) })) };""")
C = C.replace("return { fin: R.boats.map(b => b.fin),", "return { nm: R.marks.length, zon, legs: R.boats.map(b => b.leg), pos: R.boats.map(b => [Math.round(b.S.x), Math.round(b.S.y), b.rp || 0, b.rnd || 0]), mk: R.marks.map(m => [Math.round(m.x), Math.round(m.y)]), fin: R.boats.map(b => b.fin),")
assert "nm: R.marks.length" in C
async def corri(a, z):
    from playwright.async_api import async_playwright
    os.set_blocking(sys.stdout.fileno(), True)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            q = await b.new_page(); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
            await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); await q.evaluate("() => { __sv.lungo = true; }")
            r = await q.evaluate(C, [2 * ((s >> 1) % 2), s, 0]); await q.close(); print(json.dumps({"seme": s, **r, "errori": errs[:2]}), flush=True)
        await b.close()
def leggi(fs):
    for f in fs:
        X = [json.loads(l) for l in open(f) if l.startswith("{")]; c = [k for x in X for k in x["cont"]]; post = [k for k in c if k["t"] >= 0]; boa = [k for k in post if k["dm"] is not None and k["dm"] <= 13.6]
        tu = [k for k in c if k.get("g") == 0]; reg = collections.Counter(k["r"] for k in boa)
        if "zon" in X[0]:
            prima = [min((v for v in x["fin"] if v is not None), default=None) for x in X]; pr = [v for v in prima if v is not None]
            okA0 = sum(all(l == x["nm"] + 1 for l, v in zip(x["legs"], x["fin"]) if v is not None) for x in X)
            print(f"{f}: boe del percorso {collections.Counter(x['nm'] for x in X)}; A0 regate con tutte le arrivate oltre l'ultima boa {okA0} su {len(X)}; "
                  f"A2 contatti nella zona delle boe di bolina {sum(1 for x in X for z, k in zip(x['zon'], x['cont']) if k['t'] >= 0 and z <= 13.6)}; "
                  f"A1 arrivo del primo, media {sum(pr) / max(1, len(pr)):.1f} s; A4 pilota non arrivato {sum(x['fin'][0] is None for x in X)}")
        print(f"{f}: {len(X)} regate, errori {sum(bool(x['errori']) for x in X)}; contatti {len(c)} (prima {len(c) - len(post)}, dopo {len(post)}, alla boa {len(boa)} {dict(reg)}); colpa del giocatore {len(tu)} (prima {sum(k['t'] < 0 for k in tu)}); "
              f"debiti {sum(x['nz'] for x in X)}; verdetti cambiati dalla memoria {sum(k['c168'] for k in c)}; non arrivati {sum(v is None for x in X for v in x['fin'])}")
        for x in X:
            for k in x["cont"]:
                if k["c168"]: print("   ", x["seme"], k)
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
