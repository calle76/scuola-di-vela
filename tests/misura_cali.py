# Misura della voce 137, tappa 1 (i cali; docs/PROPOSTA-VENTO-SUL-CAMPO.md §13, criteri scritti prima). Non promuove né boccia: misura.
# Per seme una regata lunga del torneo (esperti, 4 barche, preparazione di 60 s) col pilota dei collaudi, pagina nuova, apertura e corsa in un evaluate.
# Dal via all'arrivo del pilota (al più 1500 s), ogni 0,5 s: vento sentito dal pilota (windAt), se è di bolina (meno di 70° dal vento), se sta in un calo o in una raffica
# (dentro la zona, qualunque intensità), e il vento su 16 punti fissi del campo (griglia di misura_raffiche_vere.py, per il fattore di raffica C2).
# Col gioco com'è (__sv.cali non c'è) misura il gioco di oggi; con la patch della tappa 1 accende i cali (--x moltiplicatore dell'intervallo, --riv 1 la regola dei rivali,
# --spento: patch caricata ma cali spenti, per il controllo «identico al bit»).
# Uso: python tests/misura_cali.py --semi 7001-7010 [--x 3] [--riv 1] [--spento]        python tests/misura_cali.py --leggi uscita.txt [altre]
import asyncio, json, os, pathlib, statistics, sys
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parent.parent)
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
X = float(arg("--x", "3")); RIV = int(arg("--riv", "0")); SPENTO = "--spento" in sys.argv
# 137 A (par. 15): --varianti s,0,1,2,3,4 corre ogni seme con ogni variante (s = cali spenti; numero = CALI_RIV), pagina nuova per regata
VAR = arg("--varianti", None)

CORSA = """async ([seme, acceso, x, riv]) => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  const patch = !!sv.cali; if (patch) sv.cali(acceso, x, riv);
  const avv = () => sv.R.boats.filter(b => !b.me);
  sv.fast(0); sel('aiLevel', 'esperti'); sel('cdSel', '60'); window.confirm = () => true; sv.lungo = true; sv.opt.coachReg = false;
  semina(); sv.torApri(); document.getElementById('torGo').click(); sv.rot.spento = true; semina(); sv.simTime = 0; sv.openItem(["r", "t"]);
  const R = sv.R, me = R.boats[0], dt = 1 / 60; R.tor = false; let acc = 0, passi = 0, ms = 0;
  const P = []; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) P.push(fromWF(-150 + i * 100, -R.up * (0.15 + 0.7 * j / 3)));
  const L = P.map(() => []), B = [], dentro = (g, s) => gustGeom(g, s.x, s.y) < 1 && g.life > 0.5;
  const AV = avv(), lato = AV.map(b => b.side), vir = AV.map(() => 0), ant = AV.map(() => 0), antT = AV.map(() => null), antHit = AV.map(() => 0);
  const aperti = () => (me.fin === null && !me.dnf) || AV.some(b => b.fin === null && !b.dnf);
  while (R.t < 1500 && aperti()){ if (me.fin === null && !me.dnf) sv.pilota(dt); const t0 = performance.now(); sv.run(dt, 1); ms += performance.now() - t0; passi++;
    if (R.t > 0) AV.forEach((b, i) => { if (b.fin !== null) return; const w = windAt(b.S.x, b.S.y);
      if (b.side !== lato[i] && Math.abs(norm180(w.twd - b.S.h)) < 70) vir[i]++; lato[i] = b.side;
      if ((b.cAnt || 0) > ant[i]){ ant[i] = b.cAnt; antT[i] = R.t; }
      if (antT[i] !== null && R.t - antT[i] < 60 && gusts.some(g => g.k < 0 && dentro(g, b.S))){ antHit[i]++; antT[i] = null; } });
    if (me.fin === null && R.t >= 0 && (acc += dt) >= 0.5){ acc = 0; P.forEach(([x, y], k) => L[k].push(+windAt(x, y).tws.toFixed(4)));
      const w = windAt(me.S.x, me.S.y), twa = Math.abs(norm180(w.twd - me.S.h));
      B.push([+w.tws.toFixed(4), twa < 70 ? 1 : 0, gusts.some(g => g.k < 0 && dentro(g, me.S)) ? 1 : 0, gusts.some(g => g.k > 0 && dentro(g, me.S)) ? 1 : 0]); } }
  const av = R.boats.filter(b => !b.me);
  return { patch, tws: env.tws, up: R.up, L, B, msPasso: ms / Math.max(1, passi), fin: me.fin, riv: av.map((b, i) => ({ i, up: +b.ai.up.toFixed(2), fin: b.fin, dnf: !!b.dnf, vir: vir[i], ant: b.cAnt || 0, rim: b.cRim || 0, antHit: antHit[i] })) }; }"""

def fattori(serie, n=240):   # intervalli di 2 minuti (240 letture), media mobile di 5 s (10 letture): come misura_raffiche_vere.py
    out = []
    for s in serie:
        for a in range(0, len(s) - n + 1, n):
            w = s[a:a + n]; m = sum(w) / n; out.append(max(sum(w[i:i + 10]) / 10 for i in range(n - 9)) / m)
    return out

def misure(seme, r):
    B, tw = r["B"], r["tws"]; bol = [q for q in B if q[1]]
    o = dict(seme=seme, patch=r["patch"], acceso=r["patch"] and not SPENTO, x=X, riv=RIV, var=("s" if SPENTO else RIV), tws=tw, nB=len(B), nBol=len(bol), msPasso=round(r["msPasso"], 4), fin=r["fin"])
    o["calo"] = round(sum(q[2] for q in bol) / max(1, len(bol)), 4)                        # C1
    o["sotto90"] = round(sum(1 for q in bol if q[0] < 0.9 * tw) / max(1, len(bol)), 4)
    mB = statistics.mean(q[0] for q in bol) if bol else 0                                   # C1 (definizione del 30 nov): sotto il 90% del vento medio sentito di bolina in quella regata
    o["sotto90m"] = round(sum(1 for q in bol if q[0] < 0.9 * mB) / max(1, len(bol)), 4)
    o["raff"] = round(sum(q[3] for q in bol) / max(1, len(bol)), 4)
    o["medio"] = round(statistics.mean(q[0] for q in bol) / tw, 4) if bol else None       # C3
    ev = []; ultimaR = None                                                                 # C10: da quando entra in una raffica a quando entra in un calo, di bolina
    for i in range(1, len(B)):
        if B[i][1] and B[i][3] and not B[i - 1][3]: ultimaR = i
        if B[i][1] and B[i][2] and not B[i - 1][2] and ultimaR is not None: ev.append((i - ultimaR) * 0.5); ultimaR = None
    o["rc"] = ev
    sd10 = []; sd1 = []                                                                     # C11 e C13: finestre di 10 minuti (1200 letture) e di 1 minuto, solo letture di bolina
    for a in range(0, len(B) - 1199, 1200):
        w = [q[0] for q in B[a:a + 1200] if q[1]]
        if len(w) >= 300: sd10.append(statistics.pstdev(w) / statistics.mean(w))
    for a in range(0, len(B) - 119, 120):
        w = [q[0] for q in B[a:a + 120] if q[1]]
        if len(w) >= 60: sd1.append(statistics.pstdev(w) / statistics.mean(w))
    o["sd10"] = [round(v, 4) for v in sd10]; o["sd1"] = round(statistics.mean(sd1), 4) if sd1 else None
    o["fatt"] = [round(v, 3) for v in fattori(r["L"])]                                       # C2
    riv = r["riv"]; arr = [x for x in riv if x["fin"] is not None and (r["fin"] is None or x["fin"] <= r["fin"])]  # come nel par. 14: i rivali arrivati prima del pilota                         # C8: vince il rivale che stringe di più (ai.up più basso)?
    o["forteVince"] = (min(arr, key=lambda x: x["fin"])["up"] == min(x["up"] for x in riv)) if arr else None
    o["riv"] = riv
    return o

async def corri(a, z):
    from playwright.async_api import async_playwright
    SEME = (pathlib.Path(__file__).resolve().parent / "esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        global SPENTO, RIV
        varianti = VAR.split(",") if VAR else [None]
        for seme in range(a, z + 1):
          for v in varianti:
            if v is not None: SPENTO, RIV = (v == "s"), (0 if v == "s" else int(v))
            errs = []; ctx = await br.new_context(); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(150)
            r = await pg.evaluate(CORSA, [seme, not SPENTO, X, RIV]); await ctx.close()
            m = misure(seme, r); m["errori"] = errs[-2:]
            print(json.dumps(m, ensure_ascii=False), flush=True)
        await br.close()

def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))] if v else float("nan")

def leggi(files):
    for f in files:
        S = [json.loads(x) for x in open(f, encoding="utf-8") if x.startswith("{")]
        if not S: continue
        nb = sum(s["nBol"] for s in S); F = [v for s in S for v in s["fatt"]]; rc = [v for s in S for v in s["rc"]]; sd10 = [v for s in S for v in s["sd10"]]
        lento = [s["tws"] for s in S]
        print(f"== {f}: {len(S)} regate ({min(s['seme'] for s in S)}-{max(s['seme'] for s in S)}), patch {S[0]['patch']}, cali accesi {S[0]['acceso']}, x {S[0]['x']}, rivali {S[0]['riv']}; errori della pagina {sum(1 for s in S if s['errori'])}")
        print(f"  C1 bolina sotto il 90% del medio sentito: {100 * sum(s['sotto90m'] * s['nBol'] for s in S) / nb:.1f}%")
        print(f"     dentro una zona di calo {100 * sum(s['calo'] * s['nBol'] for s in S) / nb:.1f}% (sotto il 90% del medio {100 * sum(s['sotto90'] * s['nBol'] for s in S) / nb:.1f}%; in una raffica {100 * sum(s['raff'] * s['nBol'] for s in S) / nb:.1f}%)")
        print(f"  C2 fattore di raffica (2 min): mediana {statistics.median(F):.3f}, 99° {q(F, .99):.3f}")
        print(f"  C3 vento medio sentito in bolina / nominale: {sum(s['medio'] * s['nBol'] for s in S if s['medio']) / nb:.4f}")
        print(f"  C10 da raffica a calo in bolina: {len(rc)} casi, media {statistics.mean(rc) if rc else float('nan'):.0f} s, mediana {q(rc, .5):.0f} s")
        for nome, G in (("tutti", S), ("sotto 8 nodi", [s for s in S if s["tws"] < 8 * 0.5144 + 1e-6]), ("da 8 nodi", [s for s in S if s["tws"] >= 8 * 0.5144 + 1e-6])):
            v = [x for s in G for x in s["sd10"]]
            if v: print(f"  C11 scarto tipo su 10 min ({nome}): {len(v)} finestre, mediana {100 * statistics.median(v):.1f}%, 10°-90° {100 * q(v, .1):.1f}-{100 * q(v, .9):.1f}%")
        s1 = [s["sd1"] for s in S if s["sd1"] is not None]
        if s1 and sd10: print(f"  C13 scarto tipo in 1 minuto (media) {100 * statistics.mean(s1):.1f}% contro 10 minuti {100 * statistics.median(sd10):.1f}%")
        fv = [s["forteVince"] for s in S if s["forteVince"] is not None]
        print(f"  C8 vince il rivale che stringe di più: {sum(fv)} su {len(fv)} ({100 * sum(fv) / max(1, len(fv)):.1f}%)")
        print(f"  C9 tempo per passo {statistics.mean(s['msPasso'] for s in S):.4f} ms; arrivo del pilota mediano {q([s['fin'] for s in S if s['fin']], .5):.0f} s")
        print(f"  venti nominali (m/s): {sorted(set(round(t, 2) for t in lento))}")

if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    else:
        a, z = (int(x) for x in arg("--semi", "7001-7002").split("-")); asyncio.run(corri(a, z))
