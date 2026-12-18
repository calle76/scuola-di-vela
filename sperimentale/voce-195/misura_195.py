# Voce 195 (docs/PROPOSTA-VOCE-195.md, N5, N6, N7): copia di sperimentale/voce-192/misura_192.py. Regate intere del torneo lungo col pilota, le stesse per
# ogni variante degli interruttori (spento, a1, a2, a3, b); sul gioco senza patch solo «gioco». In piu' (N7): a ogni passo, per ogni coppia con la memoria della
# 43.1(a), il risultato dell'esonero (esonero431a); un «rovescio» e' un cambio di quel risultato in un passo in cui chi ha la precedenza gira, nello stesso verso
# del passo prima, ad almeno 8 gradi/s in tutti e due (W_VERA del gioco, non W195: il metro non usa la soglia della correzione). Controprova: il gioco com'e'.
# Uso: python sperimentale/voce-195/misura_195.py --semi 195001-195003 [--varianti spento,b]   |   --leggi gioco.txt patch.txt
import asyncio, collections, json, os, pathlib, sys
RAD = pathlib.Path(__file__).resolve().parents[2]
exec((RAD / "sperimentale" / "voce-168" / "misura_intere.py").read_text().split("async def corri")[0])
C = C.replace("while (R.t < 1500", """const rov = { n: 0, cambi: 0, chiamate: 0 }, ult = {}, girP = new Map();
  const giro = () => { const g = new Map(); for (const b of R.boats){ const h0 = girP.get(b); g.set(b, { h: b.S.h, w: h0 === undefined ? 0 : norm180(b.S.h - h0.h) * 60 }); } return g; };
  const conta = () => { const g = giro();
    for (const k in R.prec){ const p = R.prec[k]; if (!p || !p.m14 || !p.ha) continue; const e = esonero431a(p); rov.chiamate++;
      if (k in ult && ult[k][0] === p.ha && ult[k][1] !== e){ rov.cambi++; const a = g.get(p.ha).w, b = ult[k][2]; if (Math.abs(a) >= 8 && Math.abs(b) >= 8 && Math.sign(a) === Math.sign(b)) rov.n++; }
      ult[k] = [p.ha, e, g.get(p.ha).w]; }
    for (const [b, x] of g) girP.set(b, { h: x.h }); };
  while (R.t < 1500""", 1).replace("sv.run(dt, 1); }", "sv.run(dt, 1); conta(); }", 1)
C = C.replace("return { fin: R.boats.map(b => b.fin),", "return { rov, fin: R.boats.map(b => b.fin),", 1)
assert "conta(); }" in C and "return { rov," in C
async def corri(a, z):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for v in (sys.argv[sys.argv.index("--varianti") + 1].split(",") if "--varianti" in sys.argv else ("spento", "a1", "a2", "a3", "b")):
                q = await b.new_page(); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                await q.goto((RAD / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
                c_e = await q.evaluate("v => { __sv.lungo = true; if (typeof V195A === 'undefined') return false; V195A = v[0] === 'a' ? +v[1] : 0; V195B = v === 'b'; return true; }", v)
                if not c_e and v != "spento": await q.close(); break
                r = await q.evaluate(C, [s % 4, s, 0]); await q.close(); print(json.dumps({"seme": s, "v": v if c_e else "gioco", **r, "errori": errs[:2]}), flush=True)
        await b.close()
def leggi(fs):
    G = collections.defaultdict(dict)
    for f in fs:
        for l in open(f):
            if l.startswith("{"): x = json.loads(l); G[x["v"]][x["seme"]] = x
    pul = lambda x: json.dumps({k: x[k] for k in ("fin", "cont", "nz")}); rif = G.get("gioco") or G["spento"]
    for v in ("gioco", "spento", "a1", "a2", "a3", "b"):
        X = G.get(v)
        if not X: continue
        c = [k for x in X.values() for k in x["cont"]]; riv = [k for k in c if 0 not in (k["i"], k["j"])]
        com = [s for s in X if s in rif]; ug = sum(pul(X[s]) == pul(rif[s]) for s in com)
        print(f"{v}: {len(X)} regate, errori {sum(bool(x['errori']) for x in X.values())}; contatti {len(c)} (fra rivali {len(riv)}); colpa al pilota {sum(k['g'] == 0 for k in c)} su {len(c) - len(riv)};"
              f" regole {dict(sorted(collections.Counter(k['r'] for k in c).items()))}; non arrivati {sum(t is None for x in X.values() for t in x['fin'])}; identiche al gioco {ug}/{len(com)};"
              f" N7 rovesci in accostata {sum(x['rov']['n'] for x in X.values())} (cambi dell'esonero {sum(x['rov']['cambi'] for x in X.values())}, controlli {sum(x['rov']['chiamate'] for x in X.values())})")
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
