# Oss. 173 (1.4.51, docs/PROPOSTA-SCUFFIA-FIOCCO-173.md): virando di bolina col Fiocco la barca non si rovescia sopravento. Pagina vera con ?prova, tasti del gioco, simulate() del gioco.
#   V1 144 virate (10, 12, 14, 16 nodi; col vento fermo e con una raffica di 3 nodi che entra 1,5 s prima; freccia e Maiusc + freccia; scotta 0, .05, .11; barra lasciata
#      30, 45, 60 gradi oltre il vento): nessuna scuffia, tutte virate davvero, sbandamento sopravento al piu' 31 gradi (criterio S3: i 21 della Deriva piu' 10)
#   V2 controprove: coi numeri di prima (rollDamp 520, senza hikeIn) almeno 20 scuffie; togliendo una sola delle due correzioni V1 cade (scuffie o piu' di 31 gradi).
#      Dalla 1.4.54 le controprove tolgono anche le correzioni della voce 200 (passaPeso, passaDa, fuori, resistenza del timone): da sole bastano a evitare quasi tutte queste scuffie. Soglie uguali; in piu' la 1.4.53 intera, che deve passare (le controprove cadono per le correzioni tolte, non per altro)
#   V3 la strambata con la vela aperta a 16 nodi sbanda in ogni prova fra 15 e 55 gradi senza scuffiare (20 su 20; fino alla 1.4.86 scuffiava sempre, voce 222 §24); V4 nessun errore di pagina. Con e senza #collaudo.
# Uso: python tests/collaudo_virata_fiocco.py   (BROWSER=firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
URL = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()
JS = """([vecchia, damp, rientro]) => { const B = FIOCCO.barca, tutta = { ...B }, drag = FIOCCO.rud2.dragK, DT = 1 / 60, rnd = Math.random; let seme = 173;
  Math.random = () => (seme = (seme * 16807) % 2147483647) / 2147483647;
  if (vecchia){ delete B.passaPeso; delete B.passaDa; delete B.passaU; delete B.passaR; delete B.fuori; FIOCCO.rud2.dragK = 117; }
  if (damp) B.rollDamp = 520; if (rientro) delete B.hikeIn;
  const inizia = (kn, h, sheet) => { startFree(true); if (vecchia) S.comp = undefined; /* 1.5.14: le controprove sono di prima del compagno; V1 lo prova col bravo, mai chiamato */ releaseKeys(); opt.helm = "barra"; opt.autoCenter = true; opt.autoSheet = false; setGusts(0); setShifts(null); env.twd = 0; env.tws = kn / KN; S.h = h; S.u = 2; ctl.sheet = sheet;
    for (let t = 0; t < 30; t += DT){ S.h = h; S.r = 0; ctl.tiller = 0; simulate(DT, null); } };
  const R = { n: 0, scuffie: 0, virate: 0, dritte: 0, sopra: 0, strN: 0, strSc: 0, strambate: 0, strH: [] };
  try {
    for (const kn of [10, 12, 14, 16]) for (const maiusc of [0, 1]) for (const sheet of [0, .05, .11]) for (const oltre of [30, 45, 60]) for (const raf of [0, 3]){
      inizia(kn, 45, sheet); if (S.capsized){ R.dritte++; continue; } R.n++; const v0 = S.tacks; let lasciata = false;
      if (raf){ const h = S.h; for (let t = 0; t < 1.5; t += DT){ env.tws = (kn + raf * t / 1.5) / KN; S.h = h; S.r = 0; simulate(DT, null); } if (S.capsized){ R.n--; R.dritte++; continue; } }
      keys.add("ArrowRight"); if (maiusc) keys.add("Shift");
      for (let t = 0; t < 10 && !S.capsized; t += DT){ if (!lasciata && norm180(-S.h) > oltre){ releaseKeys(); lasciata = true; } simulate(DT, null); if (S.capsized) break; R.sopra = Math.min(R.sopra, S.heel); }
      releaseKeys(); if (S.tacks > v0) R.virate++; if (S.capsized) R.scuffie++; }
    if (!vecchia) for (let k = 0; k < 20; k++){ inizia(16, 210, 1); if (S.capsized) continue; R.strN++; let hm = 0; const g0 = S.gybesV; keys.add("ArrowRight");
      for (let t = 0; t < 12 && !S.capsized; t += DT){ simulate(DT, null); if (S.gybesV > g0){ releaseKeys(); hm = Math.max(hm, S.heel); } } releaseKeys(); R.strH.push(Math.round(hm)); if (S.gybesV > g0) R.strambate++; if (S.capsized) R.strSc++; }
  } finally { Math.random = rnd; Object.assign(B, tutta); FIOCCO.rud2.dragK = drag; releaseKeys(); } return R; }"""
async def main():
    ko, errs = [], []
    def chk(ok, testo): print(("OK   " if ok else "NO   ") + testo, flush=True); ok or ko.append(testo)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for hash_ in ("#collaudo", ""):
            for caso, vecchia in (((False, False, False), False), ((False, False, False), True), ((True, True, True), True), ((True, True, False), True), ((True, False, True), True)):
                pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto(URL + "?prova" + hash_); await pg.wait_for_timeout(600); r = await pg.evaluate(JS, [vecchia, caso[1], caso[2]]); nome = hash_ or "senza #collaudo"
                det = f"scuffie {r['scuffie']} su {r['n']} virate (riuscite {r['virate']}, scuffiate gia' dritte {r['dritte']}), sbandamento sopravento fino a {-r['sopra']:.1f} gradi"
                if caso == (True, True, True): chk(r["scuffie"] >= 20, f"V2 {nome}, coi numeri di prima: {det}")
                elif vecchia and not caso[0]: chk(r["virate"] == 144 and r["scuffie"] == 0 and r["sopra"] >= -31, f"V2 {nome}, 1.4.53 intera: {det}")
                elif vecchia: chk(r["scuffie"] > 0 or r["sopra"] < -31, f"V2 {nome}, senza {'smorzamento' if caso[1] else 'rientro svelto'}: {det}")
                else:
                    chk(r["n"] == 144 and r["virate"] == 144 and r["scuffie"] == 0 and r["sopra"] >= -31, f"V1 {nome}: {det}")
                    chk(r["strN"] == 20 and r["strambate"] == 20 and r["strSc"] == 0 and all(15 <= h <= 55 for h in r["strH"]), f"V3 {nome}: strambate violente {r['strambate']} su {r['strN']}, scuffie {r['strSc']}, sbandamento da {min(r['strH'])} a {max(r['strH'])}")
                await pg.close()
        await b.close()
    chk(not errs, f"V4 errori di pagina: {errs[:3]}")
    print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
