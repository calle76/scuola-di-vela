# Voce 224, le prove A, B e C rifatte a 24 barche, allenamento, «guardano tutte» (Ale, 28 dic: «saranno 24»). Una riga JSON per prova e per seme.
#  A: la copia e' fedele? copia a -58 s, 75 s di corsa, stessi numeri a caso: scarto in metri della barca piu' lontana.
#  B: la partenza rifatta: com = com'e' andata (guida in ritardo di 4-14 s), altra = stessa guida con altri numeri a caso, meglio = guida puntuale. Secondi alla linea, posto alla linea, contatti fino a 20 s.
#  C: la regata finita (percorso corto) resta intatta? Pagine gemelle, una fa anche la prova e torna: testo finale, classifica, penalita', film, rotta ottimale, salvataggio. Tutto in un solo evaluate.
# Uso: prova_24.py --semi A-B [--barca deriva|fiocco] [--prove ABC]. Su GitHub: gh workflow run misura.yml -f script=sperimentale/voce-224/prova_24.py -f argomenti="--barca fiocco" -f primo=.. -f ultimo=.. -f semi_per_pezzo=1
import argparse, asyncio, json, os, random, time
from playwright.async_api import async_playwright
from comune import pagina
APRE = "const dt = 1 / 60; opt.countdown = 60; __seed(seme); RIPapri(24, 12, lungo, fio, true); __seed(seme);"
A = "([seme, fio]) => { const lungo = true; " + APRE + """
  const diario = k => { const L = []; for (let i = 0; i < k; i++){ RIPpasso(dt, 0); if (i % 60 === 59) L.push(R.boats.flatMap(b => [b.S.x, b.S.y, b.S.h, b.S.u, b.leg, b.pp || 0])); } return L; };
  while (R.t < -58) RIPpasso(dt, 0);
  const t0 = performance.now(), F = RIP.foto(), t1 = performance.now(), rng = __rng(); const P = diario(75 * 60); __seed(rng); RIP.metti(F); const Q = diario(75 * 60);
  const sc = i => { let m = 0; for (let j = 0; j < P[i].length; j += 6) m = Math.max(m, Math.hypot(P[i][j] - Q[i][j], P[i][j + 1] - Q[i][j + 1])); return +m.toFixed(2); };
  let primo = null; for (let i = 0; i < P.length && primo === null; i++) if (P[i].some((x, j) => x !== Q[i][j])) primo = i + 1;
  return { prova: "A", seme, n: R.boats.length, uguale: primo === null, diversaDopo: primo, scarto15: sc(14), scarto75: sc(74), mio75: +Math.hypot(P[74][0] - Q[74][0], P[74][1] - Q[74][1]).toFixed(2), msFoto: +(t1 - t0).toFixed(1) }; }"""
B = "([seme, fio, tardi]) => { const lungo = true; " + APRE + """ RIPpasso(dt, tardi); const F = RIP.foto();
  const corri = (rng, ritardo) => { RIP.metti(F); __seed(rng); const me = R.boats[0], visti = new Set(Object.keys(R.contacts)); let mio = null, prima = 0, vel = null, mieiC = 0, rivC = 0; const passati = new Set();
    while (R.t < 90 && !(R.t > 20 && mio !== null)){ const p = R.t; RIPpasso(dt, ritardo); if (p < 0 && R.t >= 0) vel = me.S.u * KN;
      R.boats.slice(1).forEach((b, k) => { if (!passati.has(k) && b.leg >= 1 && !b.ocs) passati.add(k); });
      if (mio === null && me.leg >= 1 && !me.ocs){ mio = R.t; prima = passati.size; }
      if (R.t < 20) for (const k of Object.keys(R.contacts)) if (!visti.has(k)){ visti.add(k); if (k.startsWith("0-")) mieiC++; else rivC++; } }
    return { via: mio === null ? null : +mio.toFixed(1), posto: mio === null ? null : prima + 1, vel: +vel.toFixed(1), mieiC, rivC, ocs: !!me.ocs, sc: S.capsizes || 0 }; };
  return { prova: "B", seme, tardi, com: corri(__rng(), tardi), altra: corri(seme * 7919 + 13, tardi), meglio: corri(seme * 7919 + 13, 0) }; }"""
C = "([seme, fio, con]) => { const lungo = false; " + APRE + """ RIPpasso(dt, 9); const F = RIP.foto(), me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 900) RIPpasso(dt, 9); finShow();
  if (con){ RIP.comincia(F, { fatto: () => false, fallito: () => "", misura: null }); while (R.t < 25) RIPpasso(dt, 0); RIP.torna(); } else { if (typeof torChiudi === "function") torChiudi(); panel(); finShow(); }
  const fine = JSON.stringify([$("finText").textContent, $("finList").textContent, $("finPen").textContent, $("finOv").hidden, $("finDecTxt").textContent, riv.all.length, riv.segni, riv.all[riv.all.length - 1]]);
  const rotta = JSON.stringify(rotCalcola(), (k, v) => typeof v === "number" ? +v.toFixed(6) : v === undefined ? null : v); return { fin: me.fin, arrivate: R.boats.filter(b => b.fin !== null).length, t: +R.t.toFixed(0), pezzi: [fine, rotta || "", JSON.stringify(progress)] }; }"""
async def main():
    q = argparse.ArgumentParser(); q.add_argument("--semi", required=True); q.add_argument("--barca", default="deriva"); q.add_argument("--prove", default="ABC"); q = q.parse_args()
    da, a = [int(x) for x in q.semi.split("-")]; fio = q.barca == "fiocco"; t0 = time.time()
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        async def una(js, arg):
            ctx, pg = await pagina(b); pg.set_default_timeout(0); r = await pg.evaluate(js, arg); await ctx.close(); return r
        for s in range(da, a + 1):
            if "A" in q.prove: print(json.dumps({"barca": q.barca, **await una(A, [s, fio])}), flush=True)
            if "B" in q.prove: print(json.dumps({"barca": q.barca, **await una(B, [s, fio, round(random.Random(s).uniform(4, 14), 1)])}), flush=True)
            if "C" in q.prove:
                x, y = await una(C, [s, fio, False]), await una(C, [s, fio, True]); u = [i == j for i, j in zip(x["pezzi"], y["pezzi"])]
                print(json.dumps({"barca": q.barca, "prova": "C", "seme": s, "intatta": all(u), "finale": u[0], "rotta": u[1], "salvataggio": u[2], "lunghezze": [len(i) for i in x["pezzi"]], "mioArrivo": x["fin"], "arrivate": x["arrivate"]}), flush=True)
            print("#", s, f"{time.time() - t0:.0f} s", flush=True)
        await b.close()
asyncio.run(main())
