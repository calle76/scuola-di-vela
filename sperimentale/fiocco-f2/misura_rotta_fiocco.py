# F2.1, criteri R3, R4, R5, R7 (docs/PROPOSTA-FIOCCO-F2.md): regate intere del torneo in cui la barca del giocatore e' la barca a due, guidata dal pilota (fiocco
# automatico, farfalla in poppa). A fine regata la rotta dal suo taglio della linea con la tabella del Fiocco e, per controprova, con quella della Deriva.
# I rivali restano Derive: qui non si guardano. Una riga JSON per regata.
# Uso: python sperimentale/fiocco-f2/misura_rotta_fiocco.py --semi 1-3 [--vento 6,8,10,12,14] [--k 0,2] [--bravo]   |   --leggi a.txt ...     (RADICE=copia del gioco, BROWSER=firefox)
import asyncio, json, os, pathlib, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; GIOCO = pathlib.Path(os.environ.get("RADICE", ROOT))
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
A_ = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec((ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0], A_)
C = A_["CORSA"]
def cambia(a, b):
    global C; assert C.count(a) == 1, a; C = C.replace(a, b)
cambia("T.regate[k] = { tws: seme % 2 ? 12 : 10,", "T.regate[k] = { tws: window.__tws,")
cambia("while (R.t < 1500 && R.phase !== 'done'){", """const S = sv.S; if (S !== R.boats[0].S) throw new Error('S non e la barca del giocatore'); S.fiocco = S.farfalla = S.fioccoAuto = true; sv.ctl.jib = 0.3;
  /* --bravo (aggiunto il 19 dic dopo la prima prova: il pilota principiante, tarato sulla Deriva, andava l'8-21% piu' piano della rotta e R3 diceva poco): angolo di bolina della tabella
     del Fiocco, nessun errore di scotta, bordi piu' lunghi, randa aperta in poppa quando non gira */
  const bravo = () => { const me = R.boats[0], ri = rotRiga(local.tws); let m = -1; if (!me.aiB) me.aiB = me.ai = Object.assign(aiParams('esperti'), { trim: 0, gain: 18, down: 155 });
    ROT_TWA.forEach((t, n) => { if (t > 90) return; const v = ri[n][0] * Math.cos((t + ri[n][1]) * D2R); if (v > m){ m = v; me.ai.up = t; } });
    if (Math.abs(norm180(local.twd - S.h)) > 140 && Math.abs(S.r) < 4 && info) ctl.sheet = clamp((Math.abs(info.awa) - 17 - BOAT.minBoom) / (BOAT.maxBoom - BOAT.minBoom), 0, 1); };
  while (R.t < 1800 && R.boats[0].fin === null && R.phase !== 'done'){""")
# --dt 1: passo della ricerca della rotta (senza, quello del gioco: 1,5 s nelle regate lunghe)
if "--bravo" in sys.argv: cambia("sv.pilota(dt); sv.run(dt, 1);", "{ sv.pilota(dt); bravo(); } sv.run(dt, 1);")
GIRO = (ROOT / "tests" / "misura_giro_boa.py").read_text().split("  const SUB = 60;")[1].split("\n", 1)[1].split("  const una =")[0]  # il metro del giro della boa: roundCheck del gioco
cambia("return { fin: R.boats[0].fin };", "const SUB = 60;\n" + GIRO + """const b = R.boats[0], o = rot.barche[0], gv = r => r ? giro(r, R.marks.slice(o.taglio.leg - 1)).every((g, j) => R.marks.slice(o.taglio.leg - 1)[j].g || g[0] === 1 && g[1] === 0) : null;
  rot.dt = DTM;
  if (!o.taglio) return { fin: null, scuffie: S.capsizes };
  /* barca a numeri (R3b): velocita' della tabella; lato per lato prova PIANI piani (mure di partenza e istanti delle virate a caso, seme fisso) e tiene il piu' veloce. Ogni piano naviga come
     si fa a mano: se il punto si raggiunge dritti ci va dritta, altrimenti stringe o poggia all'angolo migliore e cambia mure quando lo dice il piano. Non usa la ricerca della rotta */
  const PIANI = 150, memo = new Map(), ang = tws => { const q = Math.round(tws * 50); let a = memo.get(q); if (a) return a; const ri = rotRiga(tws); let mu = -1, md = -1; a = { ri };
    ROT_TWA.forEach((t, n) => { const c = t + ri[n][1], g = ri[n][0] * Math.cos(c * D2R); if (t <= 90 && g > mu){ mu = g; a.u = [c, ri[n][0], t]; } if (t > 90 && -g > md){ md = -g; a.d = [c, ri[n][0], t]; } }); memo.set(q, a); return a; };
  const numeri = () => { let sm = seme * 977 + k * 31 + 7; const caso = () => (sm = (sm * 16807) % 2147483647) / 2147483647, tg = o.taglio, w0 = rotVento(tg.x, tg.y, rotRaffiche(tg.t)), dt = 1;
    let p0 = { x: tg.x, y: tg.y, t: tg.t, s: norm180(tg.h - w0.twd) < 0 ? 1 : -1 }; const lati = [], canc = R.marks.slice(tg.leg - 1).map(mk => [rotCancDi(mk), mk]).concat([[rotCancArrivo(), null]]);
    for (const [c, mk] of canc){ let W; const cm = c.meta;
      if (mk && !mk.g){ const a = mk.out * D2R, ox = Math.sin(a), oy = -Math.cos(a), rx = -oy, ry = ox; W = [1, -1].map(q => ({ x: mk.x + ox * 5 + rx * 3 * q, y: mk.y + oy * 5 + ry * 3 * q })); }
      else { const [, yw] = toWF(p0.x, p0.y), [xm, ym] = toWF(cm.x, cm.y), q = fromWF(xm, ym + (yw < ym ? 4 : -4)); W = [{ x: q[0], y: q[1] }]; }
      const stima = Math.hypot(W[0].x - p0.x, W[0].y - p0.y) / 1.8; let best = null;
      for (let n = 0; n < PIANI; n++){ const V = []; for (let j = Math.floor(caso() * 6); j > 0; j--) V.push(p0.t + caso() * stima); V.sort((a, b) => a - b);
        let p = p0, t = p0.t, i = 0, s = n % 2 ? 1 : -1, v = 0, debt = 0; if (s !== p0.s) debt = rotTVir(); const lim = best ? best.t : p0.t + 900;
        for (; t < lim; t += dt){ if (i < W.length - 1 && Math.hypot(W[i].x - p.x, W[i].y - p.y) < 4) i++; while (v < V.length && t >= V[v]){ v++; s = -s; debt += rotTVir(); }
          const w = rotVento(p.x, p.y, rotRaffiche(t)), A = ang(w.tws), al = norm180(Math.atan2(W[i].x - p.x, -(W[i].y - p.y)) / D2R - w.twd), b = Math.abs(al); let co, u;
          if (b >= A.u[0] && b <= A.d[0]){ const sd = al < 0 ? 1 : -1; if (sd !== s){ s = sd; debt += b < 90 ? rotTVir() : T_ABB; }
            let n1 = 0; while (n1 < ROT_TWA.length - 2 && ROT_TWA[n1 + 1] + A.ri[n1 + 1][1] < b) n1++; const c0 = ROT_TWA[n1] + A.ri[n1][1], c1 = ROT_TWA[n1 + 1] + A.ri[n1 + 1][1], f = clamp((b - c0) / (c1 - c0), 0, 1); co = b; u = Math.min(A.ri[n1][0] * (1 - f) + A.ri[n1 + 1][0] * f, 99); }
          else [co, u] = b < 90 ? A.u : A.d;
          const g = (w.twd - s * co) * D2R, mv = Math.max(0, dt - debt); debt = Math.max(0, debt - dt); const q = { x: p.x + Math.sin(g) * u * mv, y: p.y - Math.cos(g) * u * mv }, fr = c(p, q);
          if (fr !== null){ const tf = t + dt * fr; if (!best || tf < best.t) best = { x: p.x + (q.x - p.x) * fr, y: p.y + (q.y - p.y) * fr, t: tf, s }; break; } p = q; } }
      if (!best) return null; lati.push(+best.t.toFixed(1)); p0 = best; }
    return { t: p0.t, lati }; };
  const tN = performance.now(); S.fiocco = false; const ND = numeri(); S.fiocco = true; memo.clear(); const N = [numeri()].filter(Boolean), msN = Math.round(performance.now() - tN), num = N.length ? +N[0].t.toFixed(1) : null;
  const una = f => { S.fiocco = f; const a = performance.now(), x = rotCalcola(0), ms = performance.now() - a; S.fiocco = true; return [x, Math.round(ms)]; };
  let F, D; if (seme % 2){ F = una(true); D = una(false); } else { D = una(false); F = una(true); }
  const L = rotLatiBarca(0).map(q => [+q.vero.toFixed(1), +q.ott.toFixed(1)]);
  return { num, msN, numD: ND && +ND.t.toFixed(1), lN: N[0] && N[0].lati, lF: F[0] && F[0].lati.map(x => +x.toFixed(1)), lND: ND && ND.lati, lD: D[0] && D[0].lati.map(x => +x.toFixed(1)), t0: o.taglio.t, fin: b.fin === null || b.dsq ? null : +b.fin.toFixed(1), pen: b.pen || 0, scuffie: S.capsizes, ott: F[0] ? +F[0].tempo.toFixed(1) : null, der: D[0] ? +D[0].tempo.toFixed(1) : null, giro: gv(F[0]), msF: F[1], msD: D[1], lati: L, up: R.up, tri: !!R.tri, canc: !!R.canc };""")
C = C.replace("DTM", arg("--dt", "undefined"))
async def corri(a, z):
    from playwright.async_api import async_playwright
    venti = [int(v) for v in arg("--vento", "6,8,10,12,14").split(",")]; ks = [int(v) for v in arg("--k", "0,2").split(",")]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in venti:
                for k in ks:
                    q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
                    await q.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); await q.evaluate("w => { __sv.lungo = true; window.__tws = w; }", w)
                    r = await q.evaluate(C, [k, s, 0]); await q.close(); print(json.dumps({"seme": s, "k": k, "tws": w, **r, "errori": errs[:2]}), flush=True)
        await br.close()
male = lambda t, v: t is None or t - v > 0.01 * v
def leggi(righe, dettagli=True):
    X = [json.loads(l) for l in righe if l.startswith("{")]; A = [x for x in X if x["fin"] is not None]; Z = [x for x in X if x.get("num")]; b3 = [x for x in Z if male(x["ott"], x["num"])]; b5 = [x for x in Z if male(x["der"], x["num"])]
    r3 = [x for x in A if male(x["ott"], x["fin"])]; r4 = [x for x in X if x.get("ott") is not None and not x["giro"]]; r5 = [x for x in A if male(x["der"], x["fin"])]
    if dettagli:
        n = lambda Q: [f"{x['seme']} k{x['k']} {x['tws']}n" for x in Q][:8]; lt = [l for x in A for l in x["lati"]]
        print(f"{len(X)} regate, arrivate {len(A)}, errori di pagina {sum(bool(x['errori']) for x in X)}, scuffie {sum(x['scuffie'] for x in X)}")
        print(f"R3 rotta mancante o piu' lenta della barca oltre l'1%: {len(r3)} su {len(A)} {n(r3)}"); print(f"R4 boe girate male: {len(r4)} su {sum(x.get("ott") is not None for x in X)} {n(r4)}")
        df = [abs(x["der"] / x["ott"] - 1) * 100 for x in A if x["der"] and x["ott"]]; print(f"R5 controprova, tabella della Deriva: {len(r5)} su {len(A)} {n(r5)}; tempo diverso di oltre l'1% in {sum(d > 1 for d in df)}")
        print(f"   lato per lato, dallo stesso punto e istante (solo riportato): rotta piu' lenta oltre l'1% in {sum(male(o, v) for v, o in lt)} lati su {len(lt)}; barca entro il 5% dalla rotta in {sum(v <= 1.05 * o for v, o in lt)}; piu' lenta di 2 s o piu' in {sum(o - v >= 2 for v, o in lt)}")
        if Z: print(f"R3b barca a numeri: rotta mancante o piu' lenta oltre l'1% {len(b3)} su {len(Z)} {n(b3)} (senza barca a numeri {len(X) - len(Z)}); la barca a numeri e' piu' lenta della rotta di {statistics.median((x['num'] / x['ott'] - 1) * 100 for x in Z if x['ott']):.1f}% (mediana), da {min((x['num'] / x['ott'] - 1) * 100 for x in Z if x['ott']):+.1f}%"); print(f"R5b controprova, tabella della Deriva: {len(b5)} su {len(Z)} (soglia almeno 10) {n(b5)}")
        if A: print(f"R7 tempo di calcolo Fiocco/Deriva, mediana {statistics.median(x['msF'] / max(1, x['msD']) for x in A):.2f} (soglia 1,25), {statistics.median(x['msF'] for x in A):.0f} ms")
        for w in sorted({x["tws"] for x in A}):
            B = [x for x in A if x["tws"] == w and x["ott"]]; print(f"   {w} nodi: {len(B)} arrivate, barca piu' lenta della rotta di {statistics.median((x['fin'] / x['ott'] - 1) * 100 for x in B):.1f}% (mediana), il caso piu' vicino {min((x['fin'] / x['ott'] - 1) * 100 for x in B):+.1f}%")
    return X, A, r3, r4, r5
if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi([l for f in sys.argv[sys.argv.index("--leggi") + 1:] for l in open(f)])
    elif "ROT_POL_F" not in (GIOCO / "js/rotta-dati.js").read_text(): print("gioco senza la tabella del Fiocco: niente da misurare")
    else: asyncio.run(corri(*(int(x) for x in arg("--semi").split("-"))))
