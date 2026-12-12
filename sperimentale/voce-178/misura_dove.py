# Voce 178 dopo la 179 (12 dic 2026; punto del revisore a contesto pulito: «che i non arrivati in più siano rivali fuori dalla finestra è una lettura,
# non una misura»). Stesse regate intere di misura_intere_leggero.py (6, 7 o 8 nodi, 6 + seme % 3; lato acceso se la pagina ha la patch), e in più,
# per ogni rivale nell'istante in cui diventa «non arrivato»: tempo, lato del percorso (leg), distanza dalla prossima boa o dall'arrivo, giri di penalità
# da fare, scuffia, partenza anticipata, boa girata male, bordo verso il lato forte o no (latoV), lato forte del campo. Non promuove né boccia.
# Uso: python sperimentale/voce-178/misura_dove.py --semi 9001-9010      |   --leggi gioco.txt patch.txt
import asyncio, collections, json, os, pathlib, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "sperimentale" / "voce-178" / "misura_intere_leggero.py").read_text().split("async def corri")[0]
A_ = {"__file__": str(ROOT / "sperimentale" / "voce-178" / "misura_intere_leggero.py")}; exec(src, A_)
C = A_["C"]
assert C.count("while (R.t < 1500") == 1 and C.count("return { fin: R.boats.map(b => b.fin),") == 1
C = C.replace("while (R.t < 1500", """const dove = [], visti = new Set(), lim = () => R.torLim || null;
  const guarda = () => { for (const b of R.boats){ if (b.me || !b.dnf || visti.has(b)) continue; visti.add(b); const tg = targetOf(b);
      dove.push({ i: R.boats.indexOf(b), t: +R.t.toFixed(1), lim: lim() && +lim().toFixed(1), leg: b.leg, nleg: R.tri ? 3 : 2, d: tg ? Math.round(Math.hypot(b.S.x - tg.x, b.S.y - tg.y)) : null,
        giri: b.giri || 0, scuffia: !!b.S.capsized, ocs: !!b.ocs, rnd: b.rnd, latoV: b.latoV || 0, u: +b.S.u.toFixed(2) }); } };
  while (R.t < 1500""", 1)
C = C.replace("sv.run(dt, 1); }", "sv.run(dt, 1); guarda(); }", 1)
# Dopo l'arrivo del pilota la regata si chiude come nel gioco (torChiudi: le barche ancora in acqua arrivano o restano fuori dalla finestra). «fin» resta
# quello di misura_intere*.py (arrivi quando arriva il pilota), «finVera» è quello del gioco, «dnfVeri» i rivali davvero fuori dalla finestra.
C = C.replace("return { fin: R.boats.map(b => b.fin),", """const fin0 = R.boats.map(b => b.fin); sv.torChiudi(); guarda();
  return { dove, lato: sv.latoC || 0, liv: R.liv, tri: !!R.tri, finVera: R.boats.map(b => b.fin), dnfVeri: R.boats.filter(b => !b.me && b.dnf).length, fin: fin0,""")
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
        X = [json.loads(l) for l in open(f) if l.startswith("{")]; D = [dict(d, seme=x["seme"], liv=x["liv"], tri=x["tri"]) for x in X for d in x["dove"]]
        print(f"== {f}: rivali senza arrivo quando arriva il pilota (il conto di misura_intere*.py) {sum(v is None for x in X for v in x['fin'][1:])}; "
              f"davvero fuori dalla finestra dopo la chiusura come nel gioco {sum(x['dnfVeri'] for x in X)}")
        print(f"== {f}: {len(X)} regate, errori {sum(bool(x['errori']) for x in X)}, lato acceso in {sum(1 for x in X if x['lato'])}; rivali non arrivati {len(D)}")
        if not D: continue
        print("   per livello:", dict(collections.Counter(d["liv"] for d in D)), " per percorso:", dict(collections.Counter("triangolo" if d["tri"] else "bastone" for d in D)))
        print("   lato del percorso alla chiusura (leg/n):", dict(sorted(collections.Counter(f"{d['leg']}/{d['nleg']}" for d in D).items())))
        ult = [d["d"] for d in D if d["leg"] == d["nleg"] and d["d"] is not None]
        if ult: print(f"   nell'ultimo lato: {len(ult)}, distanza dall'arrivo mediana {statistics.median(ult):.0f} m, sotto 50 m {sum(v < 50 for v in ult)}, sotto 100 m {sum(v < 100 for v in ult)}")
        print(f"   con giri da fare {sum(d['giri'] > 0 for d in D)}, scuffiati {sum(d['scuffia'] for d in D)}, partenza anticipata {sum(d['ocs'] for d in D)}, boa girata male {sum(d['rnd'] is not None and d['rnd'] < 0 for d in D)}")
        print("   primo bordo verso il lato scelto (latoV):", dict(collections.Counter(d["latoV"] for d in D)))
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
