# Voce 218 §9.11 (idea di Ale): i rivali corrono sempre un po' avanti. Prova in regata intera, col motore vero: ogni OGNI s si salva lo stato, si corre in avanti OLTRE s (passo 1/20 s),
# e se due rivali si toccherebbero si riprova cambiando la mossa di una barca sola (prima chi ha la colpa); la prima mossa senza contatti si applica davvero, poi si torna al presente.
# Onesta' della previsione: il giocatore va dritto alla velocita' che ha (nessuna informazione nascosta), e i numeri a caso del futuro sono altri (raffiche nuove non note).
# Modi (--modi): no; si = passo 1/20 s, ogni 2 s, risposta immediata; e = economica: passo 1/10 s, ogni 3 s, la mossa comincia solo quando il calcolo spezzettato
#   nei fotogrammi sarebbe finito davvero (uno sguardo 1,7 s, ogni tentativo 0,85 s in piu'); v = come e, ma gia' da 170 s prima del via.
# Uso: avanti.py --semi A-B [--vento 6,10,14] [--modi no,si] [--fine 3600]     lettura: avanti.py --leggi file...
import asyncio, collections as C, json, os, random, shutil, sys
A = sys.argv[1:]
def arg(n, d=None): return A[A.index(n) + 1] if n in A else d
if "--leggi" in A:
    X = [json.loads(l) for f in A[A.index("--leggi") + 1:] for l in open(f, encoding="utf8") if l.startswith("{")]; G = C.defaultdict(dict)
    for x in X: G[x["modo"]][x["seme"], x["tws"]] = x
    X0 = G; R = G["no"]
    for modo in [m for m in G if m != "no"]:
     V = G[modo]; K = sorted(set(R) & set(V)); semi = sorted({k[0] for k in K}); rnd = random.Random(218); print(f"\n== {modo}: regate a coppie {len(K)} (no {len(R)}, si {len(V)}), errori {sum(bool(x['errori']) for x in X)}")
     def riga(n, f):
         a, z = C.Counter(), C.Counter()
         for k in K: a[k[0]] += f(R[k]); z[k[0]] += f(V[k])
         sa, sz, r = sum(a.values()), sum(z.values()), []
         for _ in range(1000):
             L = [rnd.choice(semi) for _ in semi]; u = sum(a[s] for s in L)
             if u: r.append(100 * (sum(z[s] for s in L) / u - 1))
         r.sort(); print(f"   {n:36} {sa:6.0f} -> {sz:6.0f}  " + (f"{100 * (sz / sa - 1):+.1f}% [{r[int(.025 * len(r))]:+.1f}, {r[int(.975 * len(r))]:+.1f}]" if sa and r else ""))
     dopo = lambda x, f=lambda c: True: sum(1 for c in x["c"] if c[0] >= 12 and c[1] and c[2] and f(c))
     riga("TUTTI I CONTATTI FRA RIVALI", lambda x: sum(1 for c in x["c"] if c[1] and c[2])); riga("  prima del via", lambda x: sum(1 for c in x["c"] if c[0] < 0 and c[1] and c[2])); riga("rivali partiti in anticipo", lambda x: x.get("ant", 0)); riga("rivali partiti entro 15 s", lambda x: sum(1 for t in x.get("via", []) if t is not None and t <= 15)); riga("rivali oltre 30 s o mai", lambda x: sum(1 for t in x.get("via", []) if t is None or t > 30)); riga("contatti fra rivali prima di 12 s", lambda x: sum(1 for c in x["c"] if c[0] < 12 and c[1] and c[2])); riga("CONTATTI FRA RIVALI da 12 s in poi", dopo); riga("  entro 40 m da una boa", lambda x: dopo(x, lambda c: c[5] <= 40)); riga("  altrove", lambda x: dopo(x, lambda c: c[5] > 40))
     riga("contatti col pilota", lambda x: sum(1 for c in x["c"] if not (c[1] and c[2]))); riga("zig-zag", lambda x: x["zz"]); riga("scuffie", lambda x: x["sc"]); riga("regate con boe sbagliate", lambda x: int(x["boe"] > 0)); riga("boe sbagliate", lambda x: x["boe"]); riga("arrivati", lambda x: x["arr"])
     cp = [(p, q) for k in K for p, q in zip(R[k]["fin"], V[k]["fin"]) if p and q]
     if cp: print(f"   arrivo a coppie {100 * (sum(q for _, q in cp) / sum(p for p, _ in cp) - 1):+.2f}% su {len(cp)}")
     for n in ("visti", "risolti", "tentativi", "guardate"): print(f"   {n} a regata: {sum(V[k][n] for k in K) / len(K):.1f}")
    sys.exit()
import indietro as I
Q = I.Q
JS = I.JS.replace("([seme, tws, nomi, MAX, FINE]) =>", "([seme, tws, nomi, MODO, FINE]) =>"); JS = JS[:JS.index("  const FOTO = []")] + r"""
  const SI = MODO !== 'no', ECO = MODO === 'e' || MODO === 'v', DT2 = ECO ? 1 / 10 : 1 / 20, OLTRE = 10, OGNI = ECO ? 3 : 2, TIENI = 5, via = R.boats.map(() => null), MOSSE = [20, -20, 'frena', 40, -40]; let visti = 0, risolti = 0, tentativi = 0, guardate = 0, prossimo = MODO === 'v' ? -170 : 12, sc = 0; const cap = new Set();
  const avanti = (F, mossa) => { torna(F); window.__rs = (F.rs ^ 0x5bd1e995) | 0; guardate++; if (mossa) mossa();
    const s = me.S, h = s.h, u = s.u, fx = Math.sin(h * D2R) * u, fy = -Math.cos(h * D2R) * u, gara = me.fin === null && !me.dnf && !s.capsized, n0 = (R.contLog || []).length, stop = F.t + OLTRE;
    while (R.t < stop && (R.contLog || []).length === n0){ const x = s.x, y = s.y; sv.run(DT2, 1); if (gara && me.fin === null){ s.h = h; s.u = u; s.x = x + fx * DT2; s.y = y + fy * DT2; } }
    return (R.contLog || []).slice(n0).map(c => ({ i: c.i, j: c.j, g: c.g, t: c.t })); };
  const nA = () => R.boats.forEach((b, i) => { if (via[i] === null && b.leg >= 1) via[i] = +R.t.toFixed(1); }) || R.boats.forEach((b, i) => { if (b.S.capsized){ if (!cap.has(i)){ cap.add(i); if (i && b.fin === null) sc++; } } else cap.delete(i); });
  while (R.t < FINE && R.boats.some(b => b.fin === null && !b.dnf)){
    if (SI && R.t >= prossimo){ prossimo = R.t + OGNI; const F = foto(), P = avanti(F, null).find(c => c.i > 0 && c.j > 0); let scelta = null;
      if (P){ visti++; let k9 = 0; fuori: for (const i of [P.g, P.g === P.i ? P.j : P.i]) for (const m of MOSSE){ const lat = ECO ? 1.7 + 0.85 * ++k9 : 0; if (P.t < F.t + lat + 0.5) break fuori; const f = () => { const b = R.boats[i]; b.f218 = { h: norm360(b.S.h + (m === 'frena' ? 0 : m)), fr: m === 'frena', da: R.t + lat, fino: R.t + lat + TIENI }; };
          tentativi++; if (!avanti(F, f).length){ scelta = f; break fuori; } } }
      torna(F); if (scelta){ scelta(); risolti++; } }
    passo(); nA(); }
  return { c: (R.contLog || []).map(c => [+c.t.toFixed(1), c.i, c.j, c.r, Math.max(R.boats[c.i].leg, R.boats[c.j].leg), Math.round(Math.min(999, c.dm))]), zz: (R.zzR || []).length, sc, boe: R.boats.slice(1).reduce((a, b) => a + (b.wrongMarks || 0), 0), arr: R.boats.slice(1).filter(b => b.fin !== null).length, fin: R.boats.slice(1).map(b => b.fin), via: via.slice(1), ant: R.boats.slice(1).filter(b => b.fuori).length, visti, risolti, tentativi, guardate, fino: Math.round(R.t) }; }"""
async def main():
    from playwright.async_api import async_playwright
    a, z = map(int, arg("--semi").split("-")); d = Q.copia(arg("--var", "sr")); f = d / "js/regate.js"; s = f.read_text(encoding="utf8"); k = "    if (R.fiocco && hold && pre && R.t < 0"; assert s.count(k) == 1
    f.write_text(s.replace(k, "    if (b.f218 && R.t >= b.f218.da && R.t < b.f218.fino){ desired = b.f218.h; b.frena214 = b.f218.fr; b.nd214 = desired; } /* prova 218: mossa imposta */\n" + k), encoding="utf8"); N = I.nomi(d)
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in map(int, arg("--vento", "6,10,14").split(",")):
                for modo in arg("--modi", "no,si").split(","):
                    errs = []; q = await br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e)))
                    await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                    r = await q.evaluate(JS, [s, w, N, modo, float(arg("--fine", "3600"))]); await q.close(); print(json.dumps({"seme": s, "tws": w, "modo": modo, **r, "errori": errs[:2]}), flush=True)
        await br.close()
    shutil.rmtree(d)
if __name__ == "__main__": asyncio.run(main())
