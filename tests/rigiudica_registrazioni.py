# Rigiudica i contatti VERI delle registrazioni di Ale (registrazioni/regata-*.txt) con la giuria di adesso, accendendo e spegnendo le voci 138 e 140 A.
# Non è un collaudo: è il controllo A4 della voce 140 (docs/PROPOSTA-VOCE-140.md), chiesto da Ale il 4 dic. Nessuna barca guida: le due barche del contatto
# rifanno le posizioni registrate (righe B ogni ~0,1 s, S per il giocatore) nei 14 s prima del contatto (8 s fino al 4 dic: la correzione della 1.3.98 guarda più indietro), e la giuria (chiCede1516) guarda solo quelle.
# Semplificazioni dichiarate: vento costante, la media della direzione vera registrata (prua + twa) delle due barche negli 8 s; la scena è ruotata
# nel vento della pagina attorno al punto del contatto. Regola 18 spenta (le boe della regata registrata non ci sono): i contatti registrati con la 18
# (o 21, 14, …) sono contati a parte e non rigiudicati. La giuria registrata è quella della versione del file (1.3.63-1.3.95): il metro è il
# confronto «base» (138 e 140 spente) contro il verdetto registrato; dove non coincide, la scena non dice niente e si riporta.
# Uso: .venv-collaudi/bin/python tests/rigiudica_registrazioni.py [--dettaglio]   (BROWSER=firefox per l'altro browser)
import asyncio, collections, glob, math, os, pathlib, re, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
KN = 1.943844; FIN = 14.0   # 14 s: la giuria della 1.3.98 guarda fino a 2 x 5,2 s prima del contatto
RIGIUDICABILI = {10, 11, 12, 13, 15, 16}

def leggi(f):
    righe = open(f, encoding="utf-8", errors="replace").read().split("\n")
    inizio = next((re.search(r"inizio ([0-9/]+ [0-9:]+)", l).group(1) for l in righe if l.startswith("# gioco") and "inizio" in l), None)
    ver = next((l.split()[2] for l in righe if l.startswith("# gioco")), "?")
    tr = collections.defaultdict(list); ev = []
    for l in righe:
        p = l.split()
        if not p: continue
        try:
            if p[0] == "B" and len(p) >= 8: tr[p[2]].append((float(p[1]), float(p[3]), float(p[4]), float(p[5]), float(p[6]) / KN, float(p[5]) + float(p[7])))
            elif p[0] == "S" and len(p) >= 8: tr["Tu"].append((float(p[1]), float(p[2]), float(p[3]), float(p[4]), float(p[5]) / KN, float(p[4]) + float(p[7])))
            elif p[0] == "E" and len(p) >= 5 and p[2] == "contatto_barche":
                m = re.search(r"colpa (\S+) regola ([0-9.]+)", l); ev.append((float(p[1]), p[3], p[4], m.group(1) if m else None, float(m.group(2)) if m else None))
        except ValueError: pass
    return inizio, ver, tr, ev

def interp(T, t):  # T ordinata per tempo
    import bisect
    i = bisect.bisect_left([q[0] for q in T], t)
    if i <= 0 or i >= len(T): return None
    a, b = T[i - 1], T[i]
    if b[0] - a[0] > 0.6: return None
    f = (t - a[0]) / (b[0] - a[0]); dh = ((b[3] - a[3] + 540) % 360) - 180
    return (a[1] + f * (b[1] - a[1]), a[2] + f * (b[2] - a[2]), (a[3] + f * dh) % 360, a[4] + f * (b[4] - a[4]))

def media_ang(v):
    s = sum(math.sin(math.radians(x)) for x in v); c = sum(math.cos(math.radians(x)) for x in v); return math.degrees(math.atan2(s, c)) % 360

def vento_a(T1, T2, q, mezza=0.5):
    # direzione vera del vento all'istante q: media circolare di prua + twa (colonna 5) delle due barche nei campioni entro ± mezza secondi (arrotondata a 1°: la media li liscia)
    v = [r[5] for T in (T1, T2) for r in T if abs(r[0] - q) <= mezza]
    return media_ang(v) if v else None

def scena(tr, t, n1, n2, vero=False):
    T1, T2 = sorted(tr.get(n1, [])), sorted(tr.get(n2, []))
    if not T1 or not T2: return None, None
    passi = [round(t - FIN + 0.1 * k, 2) for k in range(int(FIN / 0.1) + 1)]
    S = []
    for q in passi:
        a, b = interp(T1, q), interp(T2, q)
        if a is None or b is None: return None, None
        S.append([q, *a, *b] + ([vento_a(T1, T2, q)] if vero else []))
        if vero and S[-1][-1] is None: return None, None
    tw = media_ang([r[5] for r in T1 if t - FIN <= r[0] <= t] + [r[5] for r in T2 if t - FIN <= r[0] <= t])
    return S, tw

CASO = """([snap, twR, conf, spost]) => { const sv = __sv; sv.fast(0); sv.openItem(["r", 3]); sv.r18(false); if (conf === 0){ sv.v138(false); sv.v140(false); } else if (conf === 1){ sv.v138(true, 4, false); sv.v140(true, 1); } else { sv.v138(true, 4, true); sv.v140(true, 1.5); }
  V173 = conf === 3;   /* voce 173 (1.4.21): solo la quarta colonna */
  const A = R.boats[0], B = R.boats[1]; R.boats.slice(2).forEach((b, k) => { b.S.x = 5000 + 300 * k; b.S.y = 5000; });
  const twP = sv.windAt(0, 0).twd, d = (twP - twR) * Math.PI / 180, c = Math.cos(d), s = Math.sin(d), x0 = snap[snap.length - 1][1], y0 = snap[snap.length - 1][2];
  const rot = (x, y) => [x0 + (x - x0) * c - (y - y0) * s, y0 + (x - x0) * s + (y - y0) * c];
  const vero = snap[0].length > 9; if (vero) shiftSt = {};   /* vento vero: il vento di ogni passo = twP + (vento registrato - twR) */
  R.prec = {}; R.phase = "race"; for (const b of R.boats){ delete b.storiaH; delete b.storiaS; delete b.tkP; delete b.virP; delete b.sgV; b.virando = false; b.ocs = false; b.sconta = false; }
  for (const q of snap){ R.t = q[0]; if (vero) shiftDeg = ((q[9] - twR + 540) % 360) - 180 + spost; const [ax, ay] = rot(q[1], q[2]), [bx, by] = rot(q[5], q[6]);
    Object.assign(A.S, { x: ax, y: ay, h: (q[3] + twP - twR + 720) % 360, u: q[4] }); Object.assign(B.S, { x: bx, y: by, h: (q[7] + twP - twR + 720) % 360, u: q[8] });
    aggiornaVirate(); aggiornaPrecedenze(); }
  const r = chiCede1516(A, B); if (vero){ shiftSt = null; shiftDeg = 0; } sv.r18(true); sv.v138(true, 4, true); sv.v140(true, 1.5); V173 = true;
  return { g: r.cede === A ? 0 : 1, r: r.regola, e138: !!r.e138, e140: !!r.e140 }; }"""

def geom(S, tw, n1, n2):
    # prue rispetto al vento (gradi, + = mure a dritta... come norm180(h - tw)) a -5, -3, -1 s e al contatto; distanza fra i centri a -5, -3, -1, 0 s
    n = lambda a: ((a + 540) % 360) - 180
    out = []
    for dt in (5, 3, 1, 0):
        q = S[len(S) - 1 - int(dt * 10)]
        out.append(f"{-dt:+d}s {n1} {n(q[3] - tw):+.0f}° {n2} {n(q[7] - tw):+.0f}° d {math.hypot(q[1] - q[5], q[2] - q[6]):.1f}")
    return "\n      " + " | ".join(out)

async def main():
    det = "--dettaglio" in sys.argv
    SPOSTA = float(sys.argv[sys.argv.index("--sposta") + 1]) if "--sposta" in sys.argv else 0.0   # solo per provare che il vento arriva alla giuria (V3): gradi aggiunti al vento di ogni passo
    VERO = "--vento-vero" in sys.argv   # 9 dic 2026 (docs/PROPOSTA-RIGIUDICA-VENTO-VERO.md): il vento di ogni istante, letto dal file, invece della media
    FILTRO = sys.argv[sys.argv.index("--file") + 1] if "--file" in sys.argv else ""   # solo i file il cui nome contiene questo testo
    visti = {}; dati = {}
    for f in sorted(glob.glob(str(ROOT / "registrazioni" / "regata-*.txt"))):
        if FILTRO and FILTRO not in f: continue
        inizio, ver, tr, ev = leggi(f)
        for e in ev:
            k = (inizio, round(e[0], 1), tuple(sorted(e[1:3])))
            if k in visti: continue
            S, tw = scena(tr, e[0], e[1], e[2], VERO)
            if S is None: continue
            visti[k] = (pathlib.Path(f).name, ver, e); dati[k] = (S, tw)
    tot_ev = len(visti)
    print(f"contatti distinti con le traiettorie di tutte e due le barche: {tot_ev}", flush=True)
    cont = collections.Counter(); righe = []
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda x: errs.append(str(x)))
        await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
        for k, (nome, ver, e) in sorted(visti.items(), key=lambda kv: (kv[0][0] or "", kv[0][1])):
            t, n1, n2, colpa, reg = e
            if reg is not None and int(reg) not in RIGIUDICABILI: cont["non rigiudicati (regola registrata " + str(reg) + ")"] += 1; continue
            S, tw = dati[k]; out = []
            r3 = await pg.evaluate(CASO, [S, tw, 3, SPOSTA]); r2 = await pg.evaluate(CASO, [S, tw, 2, SPOSTA])   # voce 173: con e senza
            cont["voce 173: confrontati con e senza"] += 1
            if (r3["g"], r3["r"]) != (r2["g"], r2["r"]):
                cont["voce 173: verdetto diverso"] += 1
                righe.append(f"V173 {nome[7:20]} v{ver} t={t:7.2f} {n1}-{n2}: registrato {colpa} {reg} | 1.4.20 {(n1, n2)[r2['g']]} {r2['r']} | voce 173 {(n1, n2)[r3['g']]} {r3['r']}")
            for conf in (0, 1, 2):
                r = await pg.evaluate(CASO, [S, tw, conf, SPOSTA]); out.append(((n1, n2)[r["g"]], r["r"], r["e138"], r["e140"]))
            base, v96, v97 = out   # base: 138 e 140 spente (1.3.95); v96: la 1.3.97 (138 senza il controllo della 1.3.98, reazione 1 s); v97: la 1.3.98
            if reg is None:   # file vecchi (prima della 1.3.46): nessun verdetto registrato, nessun metro
                cont["senza verdetto registrato (file prima della 1.3.46), rigiudicati"] += 1
                if v96[0] != v97[0]: cont["  senza verdetto: colpevole diverso fra 1.3.97 e 1.3.98"] += 1
                if (base[0], base[1]) != (v97[0], v97[1]) or v96[0] != v97[0]:
                    cont["  senza verdetto: cambia con 138+140"] += 1; cont["  senza verdetto: cambia colpevole"] += base[0] != v97[0]
                    righe.append(f"{nome[7:20]} v{ver} t={t:7.2f} {n1}-{n2}: (non registrato) | base {base[0]} {base[1]} | 1.3.97 {v96[0]} {v96[1]}{' (43.1a)' if v96[2] else ''}{' (16.1 spazio)' if v96[3] else ''} | 1.3.98 {v97[0]} {v97[1]}{' (43.1a)' if v97[2] else ''}{' (16.1 spazio)' if v97[3] else ''}" + geom(S, tw, n1, n2))
                continue
            ok_metro = base[0] == colpa and base[1] == int(reg)
            vo = ((n1, n2)[r3["g"]], r3["r"]); ok_oggi = vo[0] == colpa and vo[1] == int(reg)   # 15 dic 2026: la giuria di oggi è la colonna con tutto acceso (conf 3); fino ad allora era quella della 1.4.20, senza la voce 173
            cont["giuria di oggi = registrato"] += ok_oggi
            if not ok_oggi and (det or "--elenco" in sys.argv): righe.append(f"  OGGI DIVERSO {nome[7:20]} v{ver} t={t:7.2f} {n1}-{n2}: registrato {colpa} {reg:g} | oggi {vo[0]} {vo[1]}")
            cont["rigiudicati"] += 1; cont["base = registrato" if ok_metro else "base diverso dal registrato"] += 1
            cambia = (base[0], base[1]) != (v97[0], v97[1]) or (v96[0], v96[1]) != (v97[0], v97[1])
            if ok_metro and v96[0] != v97[0]: cont["colpevole diverso fra 1.3.97 e 1.3.98 (metro buono)"] += 1
            if ok_metro and cambia: cont["diverso dalla base nella 1.3.98, o fra 1.3.97 e 1.3.98 (metro buono)"] += 1
            if ok_metro and base[0] != v97[0]: cont["  di cui cambia colpevole"] += 1
            if ok_metro and base[0] != v97[0] and "Tu" in (n1, n2): cont["  di cui col giocatore"] += 1
            if det or cambia or not ok_metro:
                righe.append(f"{nome[7:20]} v{ver} t={t:7.2f} {n1}-{n2}: registrato {colpa} {reg:g} | base {base[0]} {base[1]} | 1.3.97 {v96[0]} {v96[1]}{' (43.1a)' if v96[2] else ''}{' (16.1 spazio)' if v96[3] else ''}"
                             f" | 1.3.98 {v97[0]} {v97[1]}{' (43.1a)' if v97[2] else ''}{' (16.1 spazio)' if v97[3] else ''}{'' if ok_metro else '   [metro: base diverso dal registrato]'}" + (geom(S, tw, n1, n2) if cambia else ""))
        await b.close()
    for l in righe: print(l)
    print()
    for k, v in cont.items(): print(f"{k}: {v}")
    print("errori pagina:", errs[:3])
asyncio.run(main())
