# Voce 210, misure A (partenze: --solo-via) e B (regate intere). Stessa regata dell'allenamento di sperimentale/fiocco-f2/misura_rivali_fiocco.py, con N barche (copia.py).
# Uso: misura_210.py --semi 210001-210010 --casi 6f,8f,8p,10f,10p,12f,12p [--solo-via] [--prep 180] [--barche deriva,fiocco] [--vento 6,8,10,12,14]      f = 70 m, p = in proporzione, c = 35 m (controprova)
#      misura_210.py --leggi a.txt ...       --neutra (controprova 1: copia a 6 barche contro gioco vero)
import asyncio, collections, importlib.util, json, os, pathlib, random, re, shutil, sys
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI)); from copia import ROOT, copia, gruppi, linea
# caso = numero di barche + lettere: f 70 m, c 35 m, t 70 m coi turni; p in proporzione, q coi turni; e, coi turni e combinabili: l lati lunghi, b doppia boa di bolina, g partenze a gruppi
def pezzi(k): m = re.fullmatch(r"(\d+)([fcpt]|q|[lbgwkavhsoryz]+)", k); return int(m[1]), m[2]
def taglie(k): n, l = pezzi(k); return gruppi(n) if "g" in l else [n]
def lunga(k): n, l = pezzi(k); return linea(max(taglie(k)), {"f": "fissa", "t": "fissa a turni", "c": "corta"}.get(l, "in proporzione"))
def fai(k): n, l = pezzi(k); return copia(n, lunga(k), 0 if l in "fcp" else TURNI, LUNGHI if "l" in l else 1, "b" in l, taglie(k), "".join(x for x in l if x in "wkavhsoryz"))
LUNGHI = 1.5; TURNI = 200   # q, t: come p e f, coi conti dei rivali a turno (copia.py)
sp = importlib.util.spec_from_file_location("mrf", ROOT / "sperimentale/fiocco-f2/misura_rivali_fiocco.py"); mrf = importlib.util.module_from_spec(sp); sp.loader.exec_module(mrf); arg = mrf.arg; J = mrf.CORSA
def c(a, b):
    global J
    assert J.count(a) == 1, (a, J.count(a)); J = J.replace(a, b)
c("cd.value = '60'", "cd.value = 'PREP'"); c("let passi = 0, via = null;", "const CC = [], DOVE = [], ANT = [], rit = b => b.rit || 0; let passi = 0, via = null, anticipo = null; const INC = {}, INCR = []; const FER = [], FERN = [];")
c("sv.run(dt, 1); passi++;", """sv.run(dt, 1); passi++; { const L = R.contLog || []; while (CC.length < L.length){ const q = L[CC.length]; const a = rit(R.boats[q.i]), z = rit(R.boats[q.j]); CC.push([+(q.t - Math.max(a, z)).toFixed(1), q.i, q.j, q.r, Math.max(R.boats[q.i].leg, R.boats[q.j].leg), q.dm > 999 ? null : Math.round(q.dm), a === z ? 0 : 1, q.g === undefined ? null : q.g]); } }
    if (passi % 30 === 0 && R.t > 30){ const B = R.boats, LBm = LB; /* lunghezza della barca in gara */ for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++){ const a = B[i], z = B[j], k = i + '-' + j;
      if (a.fin !== null || z.fin !== null || a.dnf || z.dnf || a.S.capsized || z.S.capsized || R.t - rit(a) < 30 || R.t - rit(z) < 30){ delete INC[k]; continue; } const d = Math.hypot(a.S.x - z.S.x, a.S.y - z.S.y);
      if (INC[k]){ if (d > 3 * LBm) delete INC[k]; continue; } if (d >= 2 * LBm || tackOf(a) === tackOf(z)) continue;
      const [P, Q] = tackOf(a) === 1 ? [z, a] : [a, z], fx = Math.sin(Q.S.h * Math.PI / 180), fy = -Math.cos(Q.S.h * Math.PI / 180), lon = (P.S.x - Q.S.x) * fx + (P.S.y - Q.S.y) * fy; INC[k] = 1; INCR.push([+(R.t - rit(a)).toFixed(0), lon > LBm / 2 ? 1 : 0, P.me || Q.me ? 1 : 0]); } }
    riv.forEach((b, i) => { if (ANT[i] === undefined && R.t - rit(b) >= 0.2){ ANT[i] = b.ocs ? 1 : 0; anticipo = (anticipo || 0) + ANT[i]; } if (R.t - rit(b) > 30 && b.fin === null && !b.dnf && !b.S.capsized && b.S.u < 0.5){ FER[i] = (FER[i] || 0) + dt; if (FER[i] >= 10 && FER[i] - dt < 10) FERN[i] = (FERN[i] || 0) + 1; } else FER[i] = 0; });""")
c("return { n: riv.length,", "return { zz: (R.zzR || []).filter(z => z[0] >= 0).length, inc: INCR, n214: [R.n214 || 0, R.n214v || 0, R.n214f || 0, R.n214t || 0, R.n214i || 0, R.n214o || 0, R.n214y || 0], ferme: FERN.reduce((a, v) => a + (v || 0), 0), lenti: riv.reduce((a, b) => a + (b.lento210 || 0), 0), mioT: me.tLinea === undefined ? null : +me.tLinea.toFixed(1), miaColpa: (R.contLog || []).filter(q => q.g === 0).length, rinvii: riv.reduce((a, b) => a + (b.rinvioVia || 0), 0), ripos: riv.reduce((a, b) => a + (b.riposN || 0), 0), cc: CC, anticipo, nomi: new Set(riv.map(b => b.name)).size, linea: Math.hypot(R.pin.x - R.cb.x, R.pin.y - R.cb.y), n: riv.length,")
c("linea: Math.hypot", "giornata, up: +R.up.toFixed(1), fuoriPorta: riv.reduce((a, b) => a + (b.fuoriPorta || 0), 0), porta: [0, 1].map(k => riv.reduce((a, b) => a + (b.boePorta || []).filter(q => q === k).length, 0)), linea: Math.hypot")
if "--solo-via" not in sys.argv: c("R.t < 2400", "R.t < 3600 + Math.max(...R.boats.map(b => b.rit || 0))")   # coi lati lunghi e 6 nodi 40 minuti possono non bastare; uguale per tutti i casi
J = J.replace("PREP", arg("--prep", "60"))
c("if (b.S.capsized && !q.cap){", "if (b.S.capsized && !q.cap && b.fin === null){")   # 21 dic: R4 conta solo le scuffie prima dell'arrivo
c("q.dove.push([+R.t.toFixed(0),", "q.dove.push([+(R.t - rit(b)).toFixed(0), b.gruppo || 0,")   # dove: tempo dal proprio via e gruppo
TOGLI = ("pre", "regole", "via", "fuori") if "--dove" in sys.argv else ("dove", "pre", "regole", "via", "fuori")
async def corri(a, z):
    from playwright.async_api import async_playwright
    venti = [int(v) for v in arg("--vento", "6,8,10,12,14").split(",")]; barche = arg("--barche", "deriva,fiocco").split(","); neutra = "--neutra" in sys.argv
    casi = ["6f"] if neutra else arg("--casi").split(","); D = {k: fai(k) for k in casi}; diverse = fatte = 0
    if neutra: D = {"vero": ROOT, **D}
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in venti:
                for b in barche:
                    U = {}
                    for k, d in D.items():
                        q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e))); q.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                        await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                        r = await q.evaluate(J, [s, w, b == "fiocco", False, False, True, False]); await q.close()
                        if neutra: U[k] = {x: v for x, v in r.items() if x != "msPasso"}
                        else:
                            assert r["n"] == pezzi(k)[0] - 1 == r["nomi"], (k, r["n"], r["nomi"]); assert abs(r["linea"] - lunga(k)) < .01
                            print(json.dumps({"seme": s, "tws": w, "barca": b, "caso": k, **{x: v for x, v in r.items() if x not in TOGLI}, "errori": errs[:2]}), flush=True)
                    if neutra: fatte += 1; diverse += U["vero"] != U["6f"]
        await br.close()
    for k, d in D.items():
        if k != "vero": shutil.rmtree(d)
    if neutra: print(f"controprova 1: {fatte} regate, diverse dal gioco vero {diverse}"); sys.exit(bool(diverse) or not fatte)
# ---- lettura: per barca = 2 x contatti / barche; fascia ricampionando i semi (stessi semi nei due casi)
FASI = {"prima del via": lambda q, n: q[0] < 0, "0-30 s": lambda q, n: 0 <= q[0] <= 30, "del giocatore fino a 30 s": lambda q, n: q[0] <= 30 and q[1] == 0, "tutti": lambda q, n: True, "fra gruppi diversi": lambda q, n: len(q) > 6 and q[6] == 1,
        "bolina (dopo 30 s)": lambda q, n: q[0] > 30 and q[4] in (0, 1, 4) and not (q[5] is not None and q[5] < 20), "alle boe": lambda q, n: q[0] > 30 and q[5] is not None and q[5] < 20, "altri lati": lambda q, n: q[0] > 30 and q[4] not in (0, 1, 4) and not (q[5] is not None and q[5] < 20)}
SOGLIA = {"prima del via": 25, "0-30 s": 25, "del giocatore fino a 30 s": 25, "tutti": 25, "bolina (dopo 30 s)": 25, "alle boe": 50}
def leggi(file):
    X = [json.loads(l) for f in file for l in open(f, encoding="utf8") if l.startswith("{")]; G = collections.defaultdict(dict)
    for x in X:
        k = (x["seme"], x["tws"]); g = G[x["barca"], x["caso"]]
        if k in g: raise SystemExit(f"regata doppia {k}")
        g[k] = x
    print(f"regate {len(X)}, errori di pagina {sum(bool(x['errori']) for x in X)}"); rnd = random.Random(210)
    for b in sorted({k[0] for k in G}):
        casi = sorted((k[1] for k in G if k[0] == b), key=pezzi); rif = G[b, "6f"]
        for q in casi:
            if set(G[b, q]) != set(rif): raise SystemExit(f"{b} {q}: regate diverse da 6f ({len(G[b, q])} e {len(rif)})")
        semi = sorted({k[0] for k in rif}); B = [[rnd.choice(semi) for _ in semi] for _ in range(1000)]
        for q in casi:
            g = G[b, q]; V = list(g.values()); n = V[0]["n"] + 1; tg = [t if t is not None else 1e9 for x in V for t in x["taglio"]]; nr = len(tg)
            print(f"\n{b} {q}: {n} barche, linea {V[0]['linea']:.0f} m, {len(V)} regate | entro 15 s dal via {sum(t <= 15 for t in tg) / nr:.1%}, entro 30 s {sum(t <= 30 for t in tg) / nr:.1%}, taglio mediano {sorted(tg)[nr // 2]:.1f} s; anticipo {sum(x['anticipo'] or 0 for x in V) / nr:.1%} | arrivati {sum(x['arr'] for x in V) / nr:.1%}, scuffie {100 * sum(x['sc'] for x in V) / nr:.2f} e boe dal lato sbagliato {100 * sum(x['boeMale'] for x in V) / nr:.2f} ogni 100 barche, ms a passo {sorted(x['msPasso'] for x in V)[len(V) // 2]:.3f}")
            print(f"   giocatore: parte entro 15 s {sum(x['mioT'] is not None and x['mioT'] <= 15 for x in V) / len(V):.1%}, contatti per colpa sua a regata {sum(x['miaColpa'] for x in V) / len(V):.3f}; partenze rimandate di mezzo secondo, a rivale {sum(x['rinvii'] for x in V) / nr:.2f}; tornati al ritrovo {100 * sum(x['ripos'] for x in V) / nr:.1f}%" + (f"; doppia boa: {sum(x['porta'][0] for x in V)} a sinistra, {sum(x['porta'][1] for x in V)} a destra, girate senza passare in mezzo {sum(x['fuoriPorta'] for x in V)}, G1 {100 * sum(x['fuoriPorta'] for x in V) / sum(sum(x['porta']) for x in V):.1f}% {'passa' if sum(x['fuoriPorta'] for x in V) <= .02 * sum(sum(x['porta']) for x in V) else 'NON PASSA'}" if V[0].get("porta") and sum(V[0]["porta"]) else ""))
            if "giornata" in V[0]:   # revisore: col vento che gira la linea dei gruppi dopo il primo resta storta; dal vero il comitato la riallineerebbe
                pb = lambda W: sum(2 * len(x["cc"]) / n for x in W) / len(W) if W else float("nan"); gi = [x for x in V if x["giornata"] == "gira"]; no = [x for x in V if x["giornata"] != "gira"]; print(f"   contatti per barca in tutto: col vento che gira {pb(gi):.3f} ({len(gi)} regate), senza {pb(no):.3f} ({len(no)})")
            if q != "6f":   # P3, P4, P6, R3, R4: differenza contro le 6 barche, in punti (ogni 100 barche), con la fascia
                intere = any(x["arr"] for x in rif.values()); R34 = [("R4 scuffie", lambda x: x["sc"], 2), ("R4 boe dal lato sbagliato", lambda x: x["boeMale"], 2)]
                if intere: L3 = sorted(100 * sum(x["arr"] for s in L for w in venti for x in [g[s, w]]) / (len(L) * len(venti) * (n - 1)) for venti in [sorted({k[1] for k in g})] for L in B); e3 = 100 * sum(x["arr"] for x in V) / nr; print(f"   {'R3 arrivati':26} {e3:.1f}% [{L3[25]:.1f}, {L3[974]:.1f}]  {'passa' if L3[25] >= 98 else 'NON PASSA' if e3 < 98 else 'non dimostrato'}")
                for nome, val, so in [("P3 entro 15 s dal via", lambda x: sum(t is not None and t <= 15 for t in x["taglio"]), -5), ("P4 in anticipo", lambda x: x["anticipo"] or 0, 3), ("P6 giocatore entro 15 s", lambda x: x["mioT"] is not None and x["mioT"] <= 15, -10)] + (R34 if intere else []):
                    def quote(g):
                        d = collections.Counter()
                        for (s, _), x in g.items(): d[s] += val(x)
                        return d
                    a, z = quote(rif), quote(g); per = len(V) // len(semi); mio = "giocatore" in nome; dif = lambda L: 100 * (sum(z[s] for s in L) / (len(L) * per * (1 if mio else n - 1)) - sum(a[s] for s in L) / (len(L) * per * (1 if mio else 5))); r = sorted(dif(L) for L in B); e, lo, hi = dif(semi), r[25], r[974]
                    ok, no = (lo >= so, e < so) if so < 0 else (hi <= so, e > so); print(f"   {nome:26} {e:+.1f} punti [{lo:+.1f}, {hi:+.1f}]  {'passa' if ok else 'NON PASSA' if no else 'non dimostrato'}")
            for nome, fa in FASI.items():
                mio = "giocatore" in nome
                def perseme(g, n): 
                    d = collections.Counter()
                    for (s, _), x in g.items(): d[s] += sum(fa(c, n) for c in x["cc"]) * (1 if mio else 2 / n)
                    return d
                a, z = perseme(rif, 6), perseme(g, n); ta, tz = sum(a.values()), sum(z.values()); r = []
                if not ta and not tz: continue
                for L in B:
                    u = sum(a[s] for s in L); v = sum(z[s] for s in L)
                    if u: r.append(100 * (v / u - 1))
                r.sort(); e = 100 * (tz / ta - 1) if ta else float("nan"); lo, hi = (r[int(.025 * len(r))], r[int(.975 * len(r))]) if r else (0, 0); so = SOGLIA.get(nome)
                esito = "" if so is None or q == "6f" else "SENZA RIFERIMENTO" if sum(fa(c, 6) for x in rif.values() for c in x["cc"]) < 20 or len(r) < 1000 else "passa" if hi <= so else "NON PASSA" if e > so else "non dimostrato"
                print(f"   {nome:26} per barca a regata {tz / len(V):.3f} (contatti {sum(fa(c, n) for x in V for c in x['cc'])})" + ("" if q == "6f" else f"  {e:+.0f}% [{lo:+.0f}, {hi:+.0f}]  {esito}"))
if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    else: asyncio.run(corri(*(int(x) for x in arg("--semi").split("-"))))
