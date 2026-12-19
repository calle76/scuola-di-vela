# Rotta ottimale piu' lenta della barca vera (regata di Massimo del 18 dic 2026, 22:19, 7 nodi: rotta 22:33, lui 21:10). Regate lunghe del torneo, bastone col
# cancello, col pilota: per ogni barca arrivata si calcola la rotta dal SUO taglio della linea (rotCalcola(k)), che non puo' essere piu' lenta della barca.
# Una riga JSON per regata: per barca arrivo, tempo della rotta, scarto totale (> 0: la rotta e' piu' lenta) e tempo per lato di barca e rotta.
# Uso: python sperimentale/rotta-lenta/misura_rotta_lenta.py --semi 1-3 [--vento 6,7,8,10,12] [--k 0,2]   |   --leggi a.txt ...     (RADICE=copia del gioco)
import asyncio, json, os, pathlib, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; GIOCO = pathlib.Path(os.environ.get("RADICE", ROOT))
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
A_ = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec((ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0], A_)
C = A_["CORSA"]; V = "while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); }"
assert V in C and "T.regate[k] = { tws: seme % 2 ? 12 : 10," in C and "return { fin: R.boats[0].fin };" in C
C = C.replace("T.regate[k] = { tws: seme % 2 ? 12 : 10,", "T.regate[k] = { tws: window.__tws,").replace(V, V.replace("R.t < 1500", "R.t < 1800"))
GIRO = (ROOT / "tests" / "misura_giro_boa.py").read_text().split("  const SUB = 60;")[1].split("\n", 1)[1].split("  const una =")[0]  # il metro del giro della boa: roundCheck del gioco
C = C.replace("return { fin: R.boats[0].fin };", "const SUB = 60;\n" + GIRO + """const coa = x => { if (!x) return null; try { const F = coaFrasi(x, rotSpiega(x)); return F.map(f => f.tipo + ':' + Math.round(f.peso)).concat('volto:' + coaUmore(F, coaBravo())); } catch (e) { return ['errore ' + e.message]; } }, out = [], gv = (r, o) => { if (!r) return null; const M = R.marks.slice(o.taglio.leg - 1); return giro(r, M).every((g, j) => M[j].g || g[0] === 1 && g[1] === 0); }; R.boats.forEach((b, i) => { const o = rot.barche[i]; if (b.fin === null || b.dnf || b.dsq || !o || !o.taglio) return; const pr = rot.barche.length && typeof ROT_VIC === 'number'; let sp = null, r, ms, msSp = null; /* con la correzione: anche spenta, a ordine alternato, per V2-V4 */
    const una = sp => { rot.vicSpento = rot.settori = sp; const a = performance.now(), x = rotCalcola(i); rot.vicSpento = rot.settori = false; /* 1.4.59: spenta = la ricerca com'era prima della 1.4.50, spicchi compresi */ return [x, performance.now() - a]; };
    if (!pr) [r, ms] = una(false); else if (i % 2){ [sp, msSp] = una(true); [r, ms] = una(false); } else { [r, ms] = una(false); [sp, msSp] = una(true); }
    const mio = [o.taglio.t].concat(o.giri.map(g => g.t), [b.fin]), ott = r ? [r.t0].concat(r.lati) : null, d = a => a.slice(1).map((x, j) => +(x - a[j]).toFixed(1));
    out.push({ i, fin: +b.fin.toFixed(1), ott: r ? +r.tempo.toFixed(1) : null, scarto: r ? +(r.tempo - b.fin).toFixed(1) : null, mio: d(mio), lati: ott && d(ott), leg0: o.taglio.leg, giro: gv(r, o), ms: Math.round(ms), ...(pr ? { giroSp: gv(sp, o), spento: sp ? +sp.tempo.toFixed(1) : null, msSp: Math.round(msSp) } : {}), ...(i === 0 ? { coa: coa(r), coaSp: coa(sp) } : {}) }); });
  return { tipo: shiftSt ? (shiftSt.kind || shiftSt.tipo || Object.keys(shiftSt).join('/')) : null, up: R.up, canc: !!R.canc, out };""")
async def corri(a, z):
    from playwright.async_api import async_playwright
    venti = [int(v) for v in arg("--vento", "6,7,8,10,12").split(",")]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for tws, k in [(w, k) for w in venti for k in [int(v) for v in arg("--k", "0,2").split(",")]]:
                q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                await q.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); await q.evaluate("w => { __sv.lungo = true; window.__tws = w; }", tws)
                r = await q.evaluate(C, [k, s, 0]); await q.close(); print(json.dumps({"seme": s, "k": k, "tws": tws, **r, "errori": errs[:2]}), flush=True)
        await br.close()
def leggi(fs):
    X = [json.loads(l) for f in fs for l in open(f) if l.startswith("{")]; print(f"{len(X)} regate, errori {sum(bool(x['errori']) for x in X)}")
    for w in sorted({x["tws"] for x in X}):
        B = [(f"{x['seme']} k{x['k']} {x['tipo']}", b) for x in X if x["tws"] == w for b in x["out"]]; sc = [b["scarto"] for _, b in B if b["scarto"] is not None]
        if not sc: print(w, "nodi: nessuna barca"); continue
        print(f"{w} nodi: {len(B)} barche, senza rotta {len(B) - len(sc)}, rotta piu' lenta della barca {sum(v > 0 for v in sc)} (oltre 5 s {sum(v > 5 for v in sc)}, oltre 30 s {sum(v > 30 for v in sc)}), scarto mediano {statistics.median(sc):+.1f} s, peggiore {max(sc):+.1f} s, calcolo mediano {statistics.median(b['ms'] for _, b in B):.0f} ms")
        lente = [(s, b) for s, b in B if b["scarto"] is None or b["scarto"] > 0.01 * b["fin"]]; print(f"   V1: senza rotta o piu' lente oltre l'1%: {len(lente)} su {len(B)} {[s for s, _ in lente][:6]}")
        gk = [s for s, b in B if b.get("giro") is False]; print(f"   V7: boa girata male {len(gk)} su {len(B)} {gk[:6]}; con la correzione spenta {sum(b.get('giroSp') is False for _, b in B)}")
        P = [b for _, b in B if "spento" in b]
        if P:
            ko = sum(b["spento"] is None or b["spento"] - b["fin"] > 0.01 * b["fin"] for b in P); df = [b["ott"] - b["spento"] for b in P if b["ott"] is not None and b["spento"] is not None]
            print(f"   V2 (correzione spenta): {ko} su {len(P)}; V3 nuova meno vecchia: mediana {statistics.median(df):+.1f} s ({statistics.median([100 * (b['ott'] - b['spento']) / b['spento'] for b in P if b['ott'] and b['spento']]):+.2f}%), da {min(df):+.1f} a {max(df):+.1f}, oltre +5 s {sum(d > 5 for d in df)}; V4 tempo di calcolo {statistics.median(b['ms'] / max(b['msSp'], 1) for b in P):.2f} volte")
        K = [b for _, b in B if b.get("coa") and b.get("coaSp")]
        if K: con = lambda c, t: sum(any(f.startswith(t) for f in b[c]) for b in K); print(f"   Coach (giocatore = pilota, {len(K)} regate), spenta -> accesa: " + ", ".join(f"{t} {con('coaSp', t)} -> {con('coa', t)}" for t in ("clou", "affollato", "boa", "bene", "volto:contento", "volto:serio", "errore")) + f"; frasi diverse {sum([f.split(':')[0] for f in b['coa']] != [f.split(':')[0] for f in b['coaSp']] for b in K)}")
        for s, b in sorted(B, key=lambda q: -(q[1]["scarto"] if q[1]["scarto"] is not None else 1e9))[:4]: print("   seme", s, b)
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
