# Prova D: rifare un minuto a meta' bolina. Copia a T secondi, poi 60 s tre volte con la stessa guida e numeri a caso diversi: quanto cambia da solo il cammino verso la boa? Uso: prova_d.py primo_seme ultimo_seme T
import asyncio, json, os, sys, time, statistics as st
from playwright.async_api import async_playwright
from comune import pagina
CORSA = """([s, T]) => { const dt = 1 / 60; __seed(s); setModo('libero'); opt.countdown = 60; const n = RIPapri(6, 12, true); __seed(s); const me0 = R.boats[0];
  while (R.t < T && me0.fin === null) RIPpasso(dt, 4); if (R.boats[0].leg !== 1 || R.boats[0].S.capsized) return { s, salto: 1, leg: R.boats[0].leg };
  const f = RIP.foto(), mk = R.marks[0], dist = () => Math.hypot(R.boats[0].S.x - mk.x, R.boats[0].S.y - mk.y);
  const minuto = seme => { RIP.metti(f); __seed(seme); const me = R.boats[0], d0 = dist(), c0 = (me.toccate || '').length, h0 = me.S.h; let vir = 0, v = 0, k = 0, mure = Math.sign(me.S.awa || me.S.heel || 1); const t1 = R.t + 60;
    while (R.t < t1 && me.leg === 1){ RIPpasso(dt, 0); v += R.boats[0].S.u; k++; } return { m: +(d0 - dist()).toFixed(1), v: +(v / k).toFixed(3), leg: R.boats[0].leg, x: +R.boats[0].S.x.toFixed(1), y: +R.boats[0].S.y.toFixed(1), c: (R.boats[0].toccate || '').length - c0 }; };
  return { s, T, d: +dist().toFixed(0), a: minuto(s * 7 + 1), b: minuto(s * 7 + 2), c: minuto(s * 7 + 3) }; }"""
async def main():
    da, a, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); t0 = time.time(); out = []
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(da, a + 1):
            ctx, pg = await pagina(b)
            r = await pg.evaluate(CORSA, [s, T]); out.append(r); print(json.dumps(r), f"{time.time()-t0:.0f} s", flush=True); await ctx.close()
        await b.close()
    P = [r for r in out if not r.get("salto") and all(r[k]["leg"] == 1 for k in "abc")]
    d = [abs(r[x]["m"] - r[y]["m"]) for r in P for x, y in ("ab", "ac", "bc")]
    if d: print(len(P), "semi buoni;", len(d), "confronti; cammino mediano in 60 s: %.0f m; scarto fra due volte: mediano %.1f m, massimo %.1f, oltre 10 m in %d" % (st.median(r[k]["m"] for r in P for k in "abc"), st.median(d), max(d), sum(x > 10 for x in d)))
asyncio.run(main())
