# Prova A: la copia e' fedele? Si copia la regata a un certo momento, si corre avanti, si torna alla copia, si rimettono gli stessi numeri a caso e si ricorre: le due corse devono essere uguali fino all'ultima cifra.
# Uso: prova_a.py '[[barche, secondo della copia, secondi da correre, primo seme, ultimo seme, fiocco 0/1, guardano tutte 0/1], ...]'
import asyncio, json, os, sys, time
from playwright.async_api import async_playwright
from comune import pagina
CORSA = """([seme, n, tFoto, dur, fio, tutte]) => { const dt = 1 / 60; opt.countdown = 60; __seed(seme); RIPapri(n, 0, true, fio, tutte); __seed(seme); 
  const diario = k => { const L = []; for (let i = 0; i < k; i++){ RIPpasso(dt, 0); if (i % 60 === 59) L.push([R.t, shiftDeg, ...R.boats.flatMap(b => [b.S.x, b.S.y, b.S.h, b.S.u, b.leg, b.pp || 0]), R.penList.length]); } return L; };
  while (R.t < tFoto) RIPpasso(dt, 0);
  const t0 = performance.now(), F = RIP.foto(), t1 = performance.now(), rng = __rng();
  const A = diario(dur * 60); __seed(rng); const t2 = performance.now(); RIP.metti(F); const t3 = performance.now(); const B = diario(dur * 60), t4 = performance.now();
  let primo = null; for (let i = 0; i < A.length && primo === null; i++) for (let j = 0; j < A[i].length; j++) if (A[i][j] !== B[i][j]){ primo = [A[i][0], j, A[i][j], B[i][j]]; break; }
  const fineA = A[A.length - 1], fineB = B[B.length - 1]; let sc = 0; for (let j = 2; j < 2 + 6 * R.boats.length; j += 6) sc = Math.max(sc, Math.hypot(fineA[j] - fineB[j], fineA[j + 1] - fineB[j + 1]));
  return { scarto: +sc.toFixed(2), seme, n: R.boats.length, righe: A.length, uguale: primo === null, primo, msFoto: +(t1 - t0).toFixed(2), msMetti: +(t3 - t2).toFixed(2), pen: A[A.length - 1][A[0].length - 1], up: R.up, brief: briefing, veloce: +(dur * 1000 / (t4 - t3)).toFixed(0) }; }"""
async def main():
    casi = json.loads(sys.argv[1]); t0 = time.time()
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for n, tf, dur, da, a, fio, tutte in casi:
            ris = []
            for s in range(da, a + 1): ctx, pg = await pagina(b); ris.append(await pg.evaluate(CORSA, [s, n, tf, dur, bool(fio), bool(tutte)])); await ctx.close()
            print(f"{'Fiocco' if fio else 'Deriva'}{', guardano tutte' if tutte else ''}, barche {ris[0]['n']}, copia a {tf} s, corse {dur} s: {sum(r['uguale'] for r in ris)} su {len(ris)} identiche; copia {max(r['msFoto'] for r in ris)} ms al peggio, ritorno {max(r['msMetti'] for r in ris)} ms; scarto massimo alla fine {[r['scarto'] for r in ris]} m; velocita' x{ris[0]['veloce']}; {time.time()-t0:.0f} s", flush=True)
            for r in ris:
                if not r["uguale"]: print("  diversa dal seme", r["seme"], r["primo"])
        await b.close()
asyncio.run(main())
