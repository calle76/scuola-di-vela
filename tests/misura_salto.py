# Misura della voce 137, tappa 2 (il salto che arriva da sopravento; docs/PROPOSTA-VENTO-SUL-CAMPO.md §18, criteri scritti prima). Non promuove né boccia: misura.
# Per seme una regata lunga del torneo (esperti, 4 barche, preparazione di 60 s) col pilota dei collaudi, pagina nuova per regata, apertura e corsa in un evaluate.
# Ogni variante è una velocità del salto c in multipli del vento (0 = spento, il gioco di prima). Dal via all'arrivo del pilota (al più 1500 s), ogni 0,5 s:
# il salto senza raffiche in due punti dell'asse del campo a 300 m l'uno dall'altro lungo il vento (__sv.salSd, C4), la direzione del vento con le raffiche negli
# stessi punti, e la velocità del vento su 16 punti fissi (C2, C3: la velocità non deve cambiare). Alla fine: arrivo del pilota e dei rivali (R1, C8), tempo per passo (C9).
# Uso: python tests/misura_salto.py --semi 7001-7010 --varianti 0,0.8,1        python tests/misura_salto.py --leggi uscita.txt [altre]
import asyncio, hashlib, json, os, pathlib, statistics, sys
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parent.parent)
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
VAR = [float(v) for v in arg("--varianti", "0").split(",")]
DIST = 300

CORSA = """async ([seme, c, dist]) => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  const patch = !!sv.salto; if (patch) sv.salto(c);
  sv.fast(0); sel('aiLevel', 'esperti'); sel('cdSel', '60'); window.confirm = () => true; sv.lungo = true; sv.opt.coachReg = false;
  semina(); sv.torApri(); document.getElementById('torGo').click(); sv.rot.spento = true; semina(); sv.simTime = 0; sv.openItem(["r", "t"]);
  const R = sv.R, me = R.boats[0], dt = 1 / 60; R.tor = false; let fr = 0, passi = 0, ms = 0;
  const P = []; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) P.push(fromWF(-150 + i * 100, -R.up * (0.15 + 0.7 * j / 3)));
  const A = fromWF(0, -R.up * 0.85), B = fromWF(0, -R.up * 0.85 + dist);
  const L = P.map(() => []), SA = [], SB = [], WA = [], WB = [];
  const aperti = () => (me.fin === null && !me.dnf) || R.boats.some(b => !b.me && b.fin === null && !b.dnf);
  while (R.t < 1500 && aperti()){ if (me.fin === null && !me.dnf) sv.pilota(dt); const t0 = performance.now(); sv.run(dt, 1); ms += performance.now() - t0; passi++;
    if (me.fin === null && R.t >= 0 && ++fr % 30 === 0){ /* ogni 30 passi = 0,5 s esatti (sommando dt a 0,5 erano 31 passi: ritardi corti del 3%) */ P.forEach(([x, y], k) => L[k].push(+windAt(x, y).tws.toFixed(4)));
      if (patch){ SA.push(+sv.salSd(A[0], A[1]).toFixed(3)); SB.push(+sv.salSd(B[0], B[1]).toFixed(3)); }
      WA.push(+norm180(windAt(A[0], A[1]).twd - env.twd).toFixed(3)); WB.push(+norm180(windAt(B[0], B[1]).twd - env.twd).toFixed(3)); } }
  const av = R.boats.filter(b => !b.me);
  return { patch, tws: env.tws, up: R.up, L, SA, SB, WA, WB, msPasso: ms / Math.max(1, passi), fin: me.fin, riv: av.map(b => ({ up: +b.ai.up.toFixed(2), fin: b.fin, dnf: !!b.dnf })) }; }"""

def ritardo(a, b, maxlag=480):   # il ritardo (in letture da 0,5 s) per cui b somiglia di più ad a spostata in avanti: correlazione delle variazioni
    da = [a[i + 1] - a[i] for i in range(len(a) - 1)]; db = [b[i + 1] - b[i] for i in range(len(b) - 1)]
    best, bl = -2, None
    for L in range(0, min(maxlag, len(da) - 60)):
        x = da[:len(da) - L]; y = db[L:]
        mx, my = statistics.mean(x), statistics.mean(y); sx = sum((v - mx) ** 2 for v in x) ** .5; sy = sum((v - my) ** 2 for v in y) ** .5
        if sx == 0 or sy == 0: continue
        r = sum((p - mx) * (q - my) for p, q in zip(x, y)) / (sx * sy)
        if r > best: best, bl = r, L
    return (bl * 0.5 if bl is not None else None), round(best, 3)

def fattori(serie, n=240):
    out = []
    for s in serie:
        for a in range(0, len(s) - n + 1, n):
            w = s[a:a + n]; m = sum(w) / n; out.append(max(sum(w[i:i + 10]) / 10 for i in range(n - 9)) / m)
    return out

def misure(seme, c, r):
    o = dict(seme=seme, c=c, patch=r["patch"], tws=r["tws"], up=r["up"], msPasso=round(r["msPasso"], 4), fin=r["fin"], n=len(r["WA"]))
    o["atteso"] = round(DIST / (c * r["tws"]), 1) if c else 0
    o["rit"], o["corr"] = ritardo(r["SA"], r["SB"]) if r["SA"] else (None, None)          # C4 sul salto puro
    if c and r["SA"]:                                                                       # C4 esatto: il salto in B adesso = il salto in A «atteso» secondi fa
        k = o["atteso"] / 0.5; SA, SB = r["SA"], r["SB"]; e = []
        for i in range(int(k) + 2, len(SB)):
            j = i - k; j0 = int(j); e.append(abs(SB[i] - (SA[j0] + (SA[j0 + 1] - SA[j0]) * (j - j0))))
        o["scartoMax"] = round(max(e), 3) if e else None
    o["ritW"], o["corrW"] = ritardo(r["WA"], r["WB"])                                      # lo stesso con le raffiche
    o["hashL"] = hashlib.sha1(json.dumps(r["L"]).encode()).hexdigest()[:12]                # C2, C3: velocità del vento sui 16 punti
    F = fattori(r["L"]); o["fatt"] = [round(v, 3) for v in F]
    o["medioL"] = round(statistics.mean(v for s in r["L"] for v in s) / r["tws"], 4) if r["L"] and r["L"][0] else None
    riv = r["riv"]; o["riv"] = riv
    arr = [x for x in riv if x["fin"] is not None and (r["fin"] is None or x["fin"] <= r["fin"])]
    o["forteVince"] = (min(arr, key=lambda x: x["fin"])["up"] == min(x["up"] for x in riv)) if arr else None   # C8 come nel par. 14
    fr = [x["fin"] for x in riv if x["fin"] is not None]
    o["distacco"] = round(statistics.mean(fr) - r["fin"], 1) if fr and r["fin"] else None                        # R1: rivali − pilota
    return o

async def corri(a, z):
    from playwright.async_api import async_playwright
    SEME = (pathlib.Path(__file__).resolve().parent / "esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for seme in range(a, z + 1):
            for c in VAR:
                errs = []; ctx = await br.new_context(); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
                await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(150)
                r = await pg.evaluate(CORSA, [seme, c, DIST]); await ctx.close()
                m = misure(seme, c, r); m["errori"] = errs[-2:]
                print(json.dumps(m, ensure_ascii=False), flush=True)
                if not r["patch"]: break   # gioco senza la patch: le varianti sarebbero tutte uguali
        await br.close()

def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))] if v else float("nan")

def leggi(files):
    S = [json.loads(x) for f in files for x in open(f, encoding="utf-8") if x.startswith("{")]
    cs = sorted(set(s["c"] for s in S)); base = {s["seme"]: s for s in S if s["c"] == 0}
    print(f"== {len(S)} regate, semi {min(s['seme'] for s in S)}-{max(s['seme'] for s in S)}, varianti c = {cs}; errori della pagina {sum(1 for s in S if s['errori'])}")
    for c in cs:
        G = [s for s in S if s["c"] == c]
        print(f"-- c = {c} ({len(G)} regate)")
        if c:
            e = [(s["rit"] - s["atteso"]) / s["atteso"] for s in G if s["rit"] is not None]
            eW = [(s["ritW"] - s["atteso"]) / s["atteso"] for s in G if s["ritW"] is not None]
            print(f"  C4 ritardo misurato / atteso (salto puro): errore mediano {100 * statistics.median(e):+.1f}%, peggiore {100 * max(e, key=abs):+.1f}%, entro ±10% {sum(1 for v in e if abs(v) <= .1)} su {len(e)}; correlazione mediana {statistics.median(s['corr'] for s in G if s['corr'] is not None):.3f}")
            sm = [s["scartoMax"] for s in G if s.get("scartoMax") is not None]
            if sm: print(f"     salto in B adesso contro salto in A «atteso» secondi prima: scarto massimo {max(sm):.3f}° (prima della storia escluso)")
            print(f"     con le raffiche: errore mediano {100 * statistics.median(eW):+.1f}%, entro ±10% {sum(1 for v in eW if abs(v) <= .1)} su {len(eW)}")
        same = [s for s in G if s["seme"] in base]   # identica non può essere: le raffiche nascono attorno alla barca del giocatore, che col salto cambia strada
        if c: print(f"  C2-C3 serie della velocità del vento identica a c=0 (solo informazione): {sum(1 for s in same if s['hashL'] == base[s['seme']]['hashL'])} su {len(same)}")
        F = [v for s in G for v in s["fatt"]]
        if F: print(f"  C2 fattore di raffica: mediana {statistics.median(F):.3f}, 99° {q(F, .99):.3f}; C3 vento medio sui punti / nominale {statistics.mean(s['medioL'] for s in G if s['medioL']):.4f}")
        fv = [s["forteVince"] for s in G if s["forteVince"] is not None]
        print(f"  C8 vince il rivale che stringe di più: {sum(fv)} su {len(fv)} ({100 * sum(fv) / max(1, len(fv)):.1f}%)")
        d = [s["distacco"] for s in G if s["distacco"] is not None]
        print(f"  R1 distacco medio rivali − pilota: {statistics.mean(d):.1f} s (mediana {statistics.median(d):.1f}) su {len(d)} regate" if d else "  R1: nessun dato")
        print(f"  C9 tempo per passo {statistics.mean(s['msPasso'] for s in G):.4f} ms; arrivo del pilota mediano {q([s['fin'] for s in G if s['fin']], .5):.0f} s")

if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    else:
        a, z = (int(x) for x in arg("--semi", "7001-7002").split("-")); asyncio.run(corri(a, z))
