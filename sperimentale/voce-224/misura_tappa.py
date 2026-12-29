# Voce 224, criterio S8 (docs/PROPOSTA-SCELTE-CARRIERA.md §5): quante volte il pilota dei collaudi e' il primo dei suoi quattro nella tappa di prova (js/tappa.js), navigando per intero le due regate a 24 barche.
# Atteso [ipotesi nostra]: fra il 15 e il 50%, su 100 tappe. --pilota principianti e' il pilota di sempre (il criterio); esperti e' in piu', per sapere come va chi guida meglio.
# Una regata dura circa 4 minuti di calcolo: si lancia su GitHub, misura.yml. Uso: misura_tappa.py --semi A-B [--pilota principianti]        lettore: misura_tappa.py --leggi file...
import json, os, pathlib, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; ARG = sys.argv[1:]
def arg(n, d=None): return ARG[ARG.index(n) + 1] if n in ARG else d
APRI = """([seme, k, salvo]) => { const sv = __sv; sv.fast(0); window.confirm = () => true;
  const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  const cd = document.getElementById('cdSel'); cd.value = '180'; cd.dispatchEvent(new Event('change')); semina(seme * 1013 + k); setModo('carriera');
  if (k === 1) tpNuova(); else { progress.tp = JSON.parse(salvo); Object.assign(progress.tp, { f: 'r2', acc: 0, lato: 0 }); } semina(seme * 7919 + k); tpCorri('r' + k); return true; }"""
CORRI = """liv => { const sv = __sv, dt = 1 / 60, R = sv.R, me = R.boats[0], t0 = performance.now(); Object.assign(me, { ai: aiParams(liv), side: 1, boardT: 0, boardMax: 40, rOff: Math.random() * 6, char: 'normale', startX: toWF(S.x, S.y)[0] * 0.5, capW: 0 });
  while (me.fin === null && !me.dnf && R.t < 2400){ sv.pilota(dt); sv.run(dt, 1); } const t = progress.tp, p = torPunti(t.ris[t.ris.length - 1]);
  return { n: R.boats.length, fin: me.fin, posto: 1 + p.filter(x => x < p[0]).length, pp: me.pp || 0, tl: me.tLinea ?? null, tws: env.tws * KN, giornata, navigano: R.boats.filter(b => b.fin === null && !b.dnf).length, s: Math.round((performance.now() - t0) / 1000), salvo: JSON.stringify(t), primo: tpPrimo(t, 0) === 0, tappa: tpClass(t).findIndex(x => x.i === 0) + 1, miei: t.av.filter(a => a.c === 0).map(a => a.liv) }; }"""
def corri(a, z):
    from playwright.sync_api import sync_playwright
    liv = arg("--pilota", "principianti")
    with sync_playwright() as p:
        br = getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            salvo = ""; out = []; errs = []
            for k in (1, 2):
                q = br.new_page(viewport={"width": 1360, "height": 650}); q.set_default_timeout(0); q.on("pageerror", lambda e: errs.append(str(e)))
                q.goto((ROOT / "index.html").as_uri() + "?prova#collaudo"); q.wait_for_timeout(150); q.evaluate(APRI, [s, k, salvo]); r = q.evaluate(CORRI, liv); q.close(); salvo = r.pop("salvo"); out.append(r)
            print(json.dumps({"seme": s, "pilota": liv, "r": out, "err": errs[:2]}), flush=True)
        br.close()
def leggi(file):
    X = [json.loads(l) for f in file for l in open(f, encoding="utf8") if l.startswith("{")]
    for liv in sorted({x["pilota"] for x in X}):
        G = [x for x in X if x["pilota"] == liv]; n = len(G); u = [x["r"][1] for x in G]; tutte = [r for x in G for r in x["r"]]
        print(f"pilota {liv}: tappe {n}, errori di pagina {sum(bool(x['err']) for x in G)}, regate non a 24 barche {sum(r['n'] != 24 for r in tutte)}, non arrivato {sum(r['fin'] is None for r in tutte)}")
        print(f"   primo dei suoi quattro {sum(r['primo'] for r in u)} su {n} ({100 * sum(r['primo'] for r in u) / n:.0f}%); posto mediano in regata {statistics.median(r['posto'] for r in tutte):g}, nella tappa {statistics.median(r['tappa'] for r in u):g}; entro il 10° nella tappa {sum(r['tappa'] <= 10 for r in u)}; durata mediana {statistics.median(r['fin'] or 2400 for r in tutte) / 60:.1f} min; con penalità {sum(r['pp'] > 0 for r in tutte)} regate su {len(tutte)}; barche ancora in acqua, mediana {statistics.median(r['navigano'] for r in tutte):g}")
if __name__ == "__main__":
    if "--leggi" in ARG: leggi(ARG[ARG.index("--leggi") + 1:])
    else: corri(*map(int, arg("--semi").split("-")))
