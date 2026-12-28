# Prova B: rifare la partenza da 60 s prima dello sparo. Per ogni seme: com = la regata com'e' andata (guida del giocatore in ritardo di 4-14 s); altra = la stessa guida con altri numeri a caso
# (quanto balla la misura da sola); meglio = una guida puntuale (il miglioramento si vede?). Contatti miei e fra rivali fino a 20 s dopo lo sparo. Uso: prova_b.py barche primo_seme ultimo_seme
import asyncio, json, os, random, sys, time, statistics as st
from playwright.async_api import async_playwright
from comune import pagina
CORSA = """([seme, n, tardi]) => { const dt = 1 / 60; opt.countdown = 60; __seed(seme); RIPapri(n); __seed(seme); RIPpasso(dt, tardi);
  const F = RIP.foto();
  const corri = (rng, ritardo) => { RIP.metti(F); __seed(rng); const me = R.boats[0], c0 = R.contLog ? R.contLog.length : 0, P0 = R.penList.length; const riv = R.boats.slice(1).map(() => null); let mio = null, vel = null, mieiC = 0, rivC = 0; const visti = new Set(Object.keys(R.contacts));
    while (R.t < 60 && !(R.t > 20 && mio !== null)){ const p = R.t; RIPpasso(dt, ritardo);
      if (p < 0 && R.t >= 0) vel = me.S.u * KN;
      if (mio === null && me.leg >= 1 && !me.ocs) mio = R.t;
      R.boats.slice(1).forEach((b, k) => { if (riv[k] === null && b.leg >= 1 && !b.ocs) riv[k] = R.t; });
      if (R.t < 20) for (const k of Object.keys(R.contacts)) if (!visti.has(k)){ visti.add(k); if (k.startsWith("0-")) mieiC++; else rivC++; } }
    return { via: mio === null ? null : +mio.toFixed(1), vel: +vel.toFixed(1), mieiC, rivC, ocs: !!me.ocs, sc: S.capsizes || 0, riv: riv.map(x => x === null ? null : +x.toFixed(1)) }; };
  const uguale = corri(__rng(), tardi), altra = corri(seme * 7919 + 13, tardi), meglio = corri(seme * 7919 + 13, 0);
  return { seme, tardi, com: uguale, altra, meglio }; }"""
async def main():
    n, da, a = [int(x) for x in sys.argv[1:4]]; t0 = time.time(); D = []
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(da, a + 1):
            ctx, pg = await pagina(b, ""); D.append(await pg.evaluate(CORSA, [s, n, round(random.Random(s).uniform(4, 14), 1)])); await ctx.close(); print(json.dumps(D[-1]), flush=True)
        await b.close()
    v = lambda r, k: r[k]["via"]; tre = ("com", "altra", "meglio"); P = [r for r in D if all(v(r, k) is not None for k in tre)]; print(len(D), "semi,", len(P), "con la linea tagliata entro 60 s in tutte e tre")
    if not P: return
    d = [abs(v(r, "com") - v(r, "altra")) for r in P]; print("secondi alla linea, mediane:", {k: st.median(v(r, k) for r in P) for k in tre}, "| stessa guida: scarto mediano %.1f, entro 3 s %d, massimo %.1f" % (st.median(d), sum(x <= 3 for x in d), max(d)))
    for s in (3, 5): print(f"soglia {s} s: falsi miglioramenti {sum(v(r, 'com') - v(r, 'altra') >= s for r in P)}, veri {sum(v(r, 'com') - v(r, 'meglio') >= s for r in P)}, peggio con la guida puntuale {sum(v(r, 'meglio') - v(r, 'com') >= s for r in P)}, su {len(P)}")
    print("contatti miei:", {k: sum(r[k]["mieiC"] for r in D) for k in tre}, f"{time.time()-t0:.0f} s")
asyncio.run(main())
