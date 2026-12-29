# Voce 224, criterio S7 (docs/PROPOSTA-SCELTE-CARRIERA.md §5): la sfida a inseguimento della tappa di prova (js/tappa.js). Il pilota dei collaudi con la guida degli esperti contro il migliore del Molo, esperto anche lui.
# Atteso [ipotesi nostra]: vince fra il 40 e il 60% delle volte, su 100 sfide. Si prova con piu' vantaggi (--vant 12,20,30), stessi semi: il vantaggio si sceglie su un gruppo di semi e si conferma su un altro mai guardato.
# Uso: misura_sfida.py --semi A-B [--vant 12,20] [--lenta 0,4]        lettore: misura_sfida.py --leggi file...
import json, os, pathlib, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; ARG = sys.argv[1:]
def arg(n, d=None): return ARG[ARG.index(n) + 1] if n in ARG else d
APRI = """([seme, vant, lenta]) => { const sv = __sv; sv.fast(0); window.confirm = () => true;
  const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  semina(seme * 1013 + 5); setModo('carriera'); TP_VANT = vant; TP_LENTA = lenta; const t = tpNuova(), r = t.av.findIndex(a => a.c === 1 && a.liv === 'esperti') + 1; if (!r) throw new Error('nessun esperto nel Molo');
  t.f = 'sf'; t.acc = 1; t.sf = { r }; t.ris = [[{ fin: 600, pp: 0 }, ...t.av.map((a, i) => ({ fin: i + 1 === r ? 500 : 601 + i, pp: 0 }))]]; semina(seme * 7919 + 224); tpCorri('sf'); return true; }"""
CORRI = """([seme, vant]) => { const sv = __sv, dt = 1 / 60, R = sv.R, me = R.boats[0], b = R.boats[1], ai = aiParams('esperti'); let boa = null, boaB = null, vicino = 1e9;
  Object.assign(me, { ai, side: 1, boardT: 0, boardMax: 40, rOff: Math.random() * 6, char: 'normale', startX: 0, capW: 0 });
  while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); sv.run(dt, 1); if (boa === null && me.leg > 1) boa = +R.t.toFixed(1); if (boaB === null && b.leg > 1) boaB = +R.t.toFixed(1); vicino = Math.min(vicino, Math.hypot(b.S.x - me.S.x, b.S.y - me.S.y)); }
  return { n: R.boats.length, rivale: b.name, fin: me.fin, finB: b.fin, dsq: !!me.dsq, dsqB: !!b.dsq, boa, boaB, giri: R.need, vicino: +vicino.toFixed(1), errori: regTotal(), vinta: progress.tp.sf.ok, fase: progress.tp.f, tws: env.tws * KN, giornata, sc: S.capsizes }; }"""
def corri(a, z):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for v, l in ((v, l) for v in map(float, arg("--vant", "20").split(",")) for l in map(float, arg("--lenta", "4").split(","))):
                errs = []; q = br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e)))
                q.goto((ROOT / "index.html").as_uri() + "?prova#collaudo"); q.wait_for_timeout(150); q.evaluate(APRI, [s, v, l]); r = q.evaluate(CORRI, [s, v]); q.close()
                print(json.dumps({"seme": s, "vant": v, "lenta": l, **r, "err": errs[:2]}), flush=True)
        br.close()
def leggi(file):
    X = [json.loads(l) for f in file for l in open(f, encoding="utf8") if l.startswith("{")]
    print(f"sfide {len(X)}, errori di pagina {sum(bool(x['err']) for x in X)}, non a due barche {sum(x['n'] != 2 for x in X)}, pilota non arrivato {sum(x['fin'] is None for x in X)}")
    for v, l in sorted({(x["vant"], x.get("lenta", 0)) for x in X}):
        G = [x for x in X if (x["vant"], x.get("lenta", 0)) == (v, l)]; D = [x["fin"] - x["finB"] for x in G if x["fin"] and x["finB"]]
        N = [x for x in G if not x["dsq"]]; print(f"vantaggio {v:g} m, rivale piu' largo di {l:g} gradi: senza le squalifiche del pilota (non sa fare i giri) {sum(x['vinta'] for x in N)} su {len(N)} ({100 * sum(x['vinta'] for x in N) / max(1, len(N)):.0f}%); vinte {sum(x['vinta'] for x in G)} su {len(G)} ({100 * sum(x['vinta'] for x in G) / len(G):.0f}%); durata mediana {statistics.median(x['fin'] or 1500 for x in G):.0f} s; pilota con giri {sum(x['giri'] > 0 for x in G)}, squalificato {sum(x['dsq'] for x in G)}, rivale squalificato {sum(x['dsqB'] for x in G)}; distacco mediano quando arriva dopo {statistics.median([d for d in D if d > 0] or [0]):.0f} s")
if __name__ == "__main__":
    if "--leggi" in ARG: leggi(ARG[ARG.index("--leggi") + 1:])
    else: corri(*map(int, arg("--semi").split("-")))
