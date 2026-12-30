# Voce 224, criterio P7 (docs/PROPOSTA-TELAIO-CARRIERA.md): quanto vale sapere da che parte gira il vento nella regata 2 di una tappa della stagione (?prova): 6 barche, percorso lungo a triangolo (la regata 2 lo e' sempre: una bolina sola, 470 m), com'e' nel gioco.
# Come misura_vento.py (24 barche, un giro), di cui usa la copia col pilota che sceglie il lato: stessa regata (seme, vento, rivali) corsa in tre modi, che cambiano solo il primo bordo di bolina.
#   niente = il pilota di oggi     sa = va dal lato giusto     contro = va dal lato sbagliato     (chi sceglie alla cieca: la media di sa e contro)
# Uso: misura_posti.py --semi A-B [--k 3]        lettore: misura_vento.py --leggi file...
import asyncio, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from misura_vento import MODI, arg, copia
CORSA = """([seme, modo, K]) => { const sv = __sv, dt = 1 / 60; sv.lungo = true; window.confirm = () => true;
  const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  semina(seme * 1013 + 5); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null;
  const St = progress.stagione = ivnStagione(), T = tor = progress.torneo = torNuovo(St), lato = seme % 2 ? 1 : -1;
  St.tappe[0].po = { g: 'gira', v: lato, k: '', prove: [] }; T.ris = [[0, ...T.av].map((_, i) => ({ fin: 500 + i, pp: 0 }))];
  const cd = document.getElementById('cdSel'); cd.value = '180'; cd.dispatchEvent(new Event('change'));
  semina(seme * 7919 + 224); sv.simTime = 0; window.__V224 = null; openItem(["r", "t"]); const R = sv.R, me = R.boats[0];
  if (!R.tri || !T.lungo || R.boats.length !== 6 || giornata !== 'gira' || Math.sign(shiftSt.rate) !== lato) throw new Error('caso sbagliato ' + [R.tri, R.boats.length, giornata, shiftSt.rate, lato]);
  window.__V224 = modo === 'niente' ? null : { l: modo === 'sa' ? lato : -lato, K, n: 0 };
  let passi = 0, tb = null; const t0 = performance.now();
  while (R.t < 3600 && me.fin === null && !me.dnf){ sv.pilota(dt); sv.run(dt, 1); passi++; if (tb === null && me.leg > 1) tb = [+R.t.toFixed(1), 1 + R.boats.filter(b => !b.me && b.leg > 1).length]; }
  const prima = R.boats.filter(b => !b.me && b.fin !== null && !b.dsq && (me.fin === null || b.fin < me.fin)).length;
  return { lato, tws: T.regate[1].tws, fin: me.fin, posto: me.fin === null ? 6 : prima + 1, boa: tb, usato: window.__V224 ? window.__V224.n : 0, sc: S.capsizes, s: +((performance.now() - t0) / 1000).toFixed(1), passi }; }"""
async def corri(a, z):
    from playwright.async_api import async_playwright
    d = copia(); K = float(arg("--k", "3")); male = 0
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for m in MODI:
                errs = []; q = await br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e)))
                await q.goto((d / "index.html").as_uri() + "?prova#collaudo"); await q.wait_for_timeout(150)
                r = await q.evaluate(CORSA, [s, m, K]); await q.close(); male += bool(errs)
                print(json.dumps({"seme": s, "caso": "stagione, regata 2", "modo": m, "k": K, **r, "errori": errs[:2]}), flush=True)
        await br.close()
    shutil.rmtree(d); return 1 if male else 0
if __name__ == "__main__": sys.exit(asyncio.run(corri(*(int(x) for x in arg("--semi").split("-")))))
