# Vento in moviola e layline col senno di poi (1.4.3; oss. 160 e 161 di docs/OSSERVAZIONI-GIOCANDO.md, criteri scritti prima del codice, 6 dic 2026).
# V1 a moviola aperta le chiazze dell'acqua (rivRaffiche) sono quelle dell'istante rivisto: dopo il via (+60 s e +120 s) ogni chiazza viva in quell'istante
#    (copiata durante la regata) ha in moviola una chiazza entro 1 m, e viceversa; almeno 1 chiazza per caso. V2 lo stesso prima del via (-30 s).
# V3 il disegno le usa: a moviola aperta, stessa scena con rivRaffiche spenta, i pixel cambiano. V4 a moviola chiusa rivRaffiche è null; nessun errore.
# L1 vento fermo: metri uguali a prima (rot.laySenno false) entro 1 m. L2 salto di 20° verso la barca da 40 s dopo la virata fino alla boa: nessuna frase.
# L3 salto di 20° dall'altra parte: la frase resta, coi metri della virata. L4 salto di 10 s a metà, finito prima degli ultimi 30 s: la frase resta.
# L5 regate col pilota (lay.oltre dei lati di bolina): frasi della layline con la regola nuova sottoinsieme delle vecchie; quante spariscono si riporta. Uso: collaudo_moviola_vento.py [semi=10]
import asyncio, pathlib, sys, os
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = open(ROOT / "tests/collaudo_moviola.py").read(); SEME = src.split('SEME = """')[1].split('"""')[0]
RUN = """async (seme) => {
  const sv = __sv, dt = 1 / 60; sv.simTime = 0; __seed(seme);
  document.getElementById("torGo").click();
  const R = sv.R, me = R.boats[0], vere = {}, tempi = [-30, 60, 120]; let n = 0;
  while (R.t < 1500 && me.fin === null && !me.dnf){ sv.pilota(dt); sv.run(dt, 1); n++;
    for (const T of tempi) if (!vere[T] && R.t >= T) vere[T] = gusts.filter(g => g.life > 0.05).map(g => [g.x, g.y]); }
  racePanel(); const chiusa = rivRaffiche(); rivApri();
  const casi = [];
  for (const T of tempi){ if (!vere[T]) continue; riv.pos = rivPosDi(T); rivApplica();
    const Q = rivRaffiche(), mv = Q.gs.filter(g => g.life > 0.05).map(g => [g.x, g.y]), d = (a, L) => Math.min(1e9, ...L.map(b => Math.hypot(a[0] - b[0], a[1] - b[1])));
    const peggio = Math.max(0, ...vere[T].map(a => d(a, mv)), ...mv.map(a => d(a, vere[T])));
    casi.push({ T, n: vere[T].length, nm: mv.length, peggio: +peggio.toFixed(2) }); }
  /* V3: pixel con e senza le raffiche della moviola, stesso istante */
  riv.pos = rivPosDi(60); rivApplica(); riv.playing = false;
  const px = async () => { await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); const c = document.querySelector('canvas'); return c.getContext('2d').getImageData(0, 0, c.width, c.height).data; };
  const a = await px(); const vera = window.rivRaffiche; window.rivRaffiche = () => null; const b = await px(); window.rivRaffiche = vera;
  let diff = 0; for (let i = 0; i < a.length; i += 4) if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 6) diff++;
  /* V3b (11 dic 2026, voce 170): V3 da sola era vera anche col mare che mostra le raffiche sbagliate (cambiano le frecce, e l'acqua e' animata): qui si conta che il disegno
     del mare legga davvero le raffiche di rivRaffiche, con le frecce tenute ferme */
  const fr0 = window.rotVentoMoviola, fisso = fr0(S.x, S.y, S.h, S.u); let letti = 0; window.rotVentoMoviola = () => fisso;
  window.rivRaffiche = () => { const Q = vera(); return Object.assign({}, Q, { gs: Q.gs.map(g => new Proxy(g, { get: (o, k) => { letti++; return o[k]; } })) }); };
  await px(); window.rivRaffiche = vera; window.rotVentoMoviola = fr0;
  /* L5: frasi della layline con e senza la regola nuova */
  let l5 = null; const ott = rotCalcola(0);
  if (ott){ const fr = () => rotSpiega(ott).lati.map(L => L.lay ? L.lay.oltre : null).filter(x => x !== null);
    rot.laySenno = false; const v = fr(); rot.laySenno = true; const nu = fr(); l5 = { vecchie: v, nuove: nu }; }
  rivChiudi(); return { chiusa: chiusa === null, dopo: rivRaffiche() === null, casi, diff, letti, l5 };
}"""
LAY = """() => { const sv = __sv; sv.setGusts(0); sv.setShifts(null);
  const mk = R.marks[0], W = env.twd, lay = rotLay(env.tws), out = {};
  const ang = (W + 180 + lay + 10) * D2R, f = { x: mk.x + Math.sin(ang) * 200, y: mk.y - Math.cos(ang) * 200, t: 50 };   /* 10° oltre, 200 m: circa 35 m */
  const prova = sdi => { rot.reg = []; for (let t = 0; t <= 400; t++) rot.reg.push({ t, sim: 0, sd: sdi(t), g: [] }); return rotOltreVirata(mk, f, 300); };
  const vecchio = sdi => { rot.laySenno = false; const m = prova(sdi); rot.laySenno = true; return m; };
  out.L1 = [prova(t => 0), vecchio(t => 0)];
  out.L2 = [prova(t => t >= 90 ? 20 : 0), vecchio(t => t >= 90 ? 20 : 0)];
  out.L3 = [prova(t => t >= 90 ? -20 : 0), vecchio(t => t >= 90 ? -20 : 0)];
  out.L4 = [prova(t => t >= 150 && t < 160 ? 20 : 0), vecchio(t => t >= 150 && t < 160 ? 20 : 0)];
  return out; }"""
async def main():
    br = os.environ.get("BROWSER", "chromium"); ko = []; nsemi = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    def chk(c, m):
        if not c: ko.append(m); print("  NO ", m, flush=True)
    async with async_playwright() as p:
        b = await getattr(p, br).launch(); tot = {"sparite": 0, "vecchie": 0, "nuove": 0}
        for seme in range(1, nsemi + 1):
            pg = await b.new_page(viewport={"width": 1360, "height": 650}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.add_init_script(SEME); await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(200)
            await pg.evaluate("() => { __sv.fast(0); __sv.store = 'scuolaVelaSim.v1'; __sv.torApri(); }")
            r = await pg.evaluate(RUN, 8000 + seme); print(br, "seme", seme, {k: v for k, v in r.items() if k != "l5"}, flush=True)
            chk(r["chiusa"] and r["dopo"], f"V4 seme {seme}: non null a moviola chiusa")
            for c in r["casi"]:
                chk(c["n"] >= 1 and c["peggio"] <= 1, f"V{'2' if c['T'] < 0 else '1'} seme {seme} t={c['T']}: {c}")
            chk(len(r["casi"]) == 3, f"V1/V2 seme {seme}: istanti misurati {len(r['casi'])} su 3")
            chk(r["diff"] > 0, f"V3 seme {seme}: pixel uguali con e senza le raffiche della moviola")
            chk(r["letti"] > 0, f"V3b seme {seme}: il mare non disegna le raffiche dell'istante rivisto")
            l5 = r["l5"]
            if l5:
                print("   L5 vecchie:", l5["vecchie"], " nuove:", l5["nuove"], flush=True)
                chk(all(v > 0 or n == 0 for v, n in zip(l5["vecchie"], l5["nuove"])), f"L5 seme {seme}: frase nuova che prima non c'era {l5}")
                tot["vecchie"] += sum(1 for v in l5["vecchie"] if v > 0); tot["nuove"] += sum(1 for v in l5["nuove"] if v > 0)
            chk(not errs, f"errori seme {seme}: {errs[:2]}")
            if seme == 1:
                L = await pg.evaluate(LAY); print("   L:", L, flush=True)
                chk(L["L1"][0] > 10 and abs(L["L1"][0] - L["L1"][1]) <= 1, f"L1 {L['L1']}")
                chk(L["L2"][0] < 10 and L["L2"][1] >= 10, f"L2 {L['L2']}")
                chk(L["L3"][0] >= 10 and abs(L["L3"][0] - L["L3"][1]) <= 1, f"L3 {L['L3']}")
                chk(L["L4"][0] >= 10 and abs(L["L4"][0] - L["L4"][1]) <= 1, f"L4 {L['L4']}")
            await pg.close()
        pg = await b.new_page(viewport={"width": 1360, "height": 650}); e2 = []; pg.on("pageerror", lambda e: e2.append(str(e)))
        await pg.goto((ROOT / "index.html").as_uri()); await pg.wait_for_timeout(500)
        chk(not e2 and await pg.evaluate("() => typeof window.__sv") == "undefined", f"V4 pagina senza #collaudo: {e2[:2]}")
        await b.close()
    print("L5 frasi della layline: prima", tot["vecchie"], "ora", tot["nuove"], flush=True)
    print("ESITO", br, "FALLITO (" + str(len(ko)) + ")" if ko else "OK"); sys.exit(1 if ko else 0)
asyncio.run(main())
