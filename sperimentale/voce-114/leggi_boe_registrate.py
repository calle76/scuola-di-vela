# 8 dic 2026 (voce 114; Ale: «passa le 87 regate intere divise per versione»). Le stesse zone e stranezze di misura_boe_114.py, lette dalle regate registrate
# (registrazioni/regata-…-intera.txt, formato 3, 10 righe al secondo). Solo lettura dei file, niente browser.
# Differenze dichiarate rispetto alla misura simulata:
#  - le boe non sono nel file: la boa k è la mediana dei punti in cui i rivali passano al tratto k+1 (E avv_lato nome k+1); servono almeno 2 rivali
#    (conta_boa_zona.py, 16 nov: così la boa sta a 1,8 m in mediana);
#  - zona «boa»: dopo i primi 30 s, a meno di 40 m da una boa qualsiasi (non solo quella verso cui si va o l'ultima girata: il tratto del giocatore non è nel file);
#  - niente zona «linea» (gli estremi non sono nel file): linea e acqua libera insieme in «resto»;
#  - zig-zag di rotta come zzRotta di js/regate.js (tre accostate alterne di almeno 10° in 10 s, stesse mure al primo e all'ultimo punto, un'altra barca entro 30 m),
#    ma sui campioni del file (10 al secondo invece di 60) e senza sapere quando un rivale sconta i giri;
#  - fermi mentre cedono: stato «cede:» e sotto 0,97 nodi (0,5 m/s) per 5 s di fila; coppie incollate come nella misura (12,6 m, 20°, 10 s, campioni ogni secondo).
# Uso: python3 -I leggi_boe_registrate.py registrazioni   (stampa i gruppi di versioni e, con --file, una riga per regata)
import collections, glob, math, re, statistics, sys
ZONE = ["pre", "via", "boa", "resto"]
GRUPPI = [("fino alla 1.3.83", (0,), (1, 3, 84)), ("1.3.84 - 1.4.9", (1, 3, 84), (1, 4, 10)), ("dalla 1.4.10", (1, 4, 10), (9,))]
NOMI = {"cont": "contatti (tutti)", "contRiv": "contatti fra rivali", "zz": "zig-zag di rotta", "cop": "coppie incollate", "fer": "fermi mentre cedono"}
n180 = lambda a: (a + 180) % 360 - 180

def leggi(f):
    fr = collections.OrderedDict(); ev = []; ver = tit = None
    for r in open(f, encoding="utf-8"):
        if r.startswith("# gioco") and ver is None:
            m = re.search(r"gioco ([0-9.]+).*«([^»]*)»", r); ver, tit = m.group(1), m.group(2)
        elif r.startswith("S "):
            p = r.split(); fr.setdefault(round(float(p[1]), 2), {})["Tu"] = (float(p[2]), float(p[3]), float(p[4]), float(p[5]), float(p[7]), "-")
        elif r.startswith("B "):
            p = r.split(); fr.setdefault(round(float(p[1]), 2), {})[p[2]] = (float(p[3]), float(p[4]), float(p[5]), float(p[6]), float(p[7]), p[9] if len(p) > 9 else "-")
        elif r.startswith("E "):
            p = r.split()
            if p[2] in ("contatto_barche", "avv_lato") and len(p) >= 5: ev.append((float(p[1]), p[2], p[3], p[4]))
    return ver, tit, fr, ev

def analizza(f):
    ver, tit, fr, ev = leggi(f)
    T = sorted(fr);
    if not T: return None
    pos = lambda t: fr[t]
    # boe stimate dai cambi di tratto
    giro = collections.defaultdict(list); legT = collections.defaultdict(list)
    for t, k, n, v in ev:
        if k != "avv_lato": continue
        legT[n].append((t, int(v)))
        if int(v) >= 2:
            q = fr.get(round(t, 2)) or fr[min(T, key=lambda u: abs(u - t))]
            if n in q: giro[int(v) - 1].append((q[n][0], q[n][1]))
    boe = {k: (statistics.median(x for x, y in p), statistics.median(y for x, y in p)) for k, p in giro.items() if len(p) >= 2}
    dboa = lambda q: min((math.hypot(q[0] - bx, q[1] - by) for bx, by in boe.values()), default=1e9)
    def zona(t, *qs):
        if t < 0: return "pre"
        if t < 30: return "via"
        return "boa" if any(dboa(q) < 40 for q in qs) else "resto"
    C = {c: collections.Counter() for c in NOMI}; out = {"giri": []}
    viva = lambda q: q[5].split(",")[0] not in ("arr", "dnf", "dsq", "scuf")
    # contatti
    for t, k, a, b in ev:
        if k != "contatto_barche": continue
        q = fr.get(round(t, 2)) or fr[min(T, key=lambda u: abs(u - t))]
        z = zona(t, *[q[n] for n in (a, b) if n in q])
        C["cont"][z] += 1
        if a != "Tu" and b != "Tu": C["contRiv"][z] += 1
    # zig-zag di rotta (rivali), campioni del file
    st = {}
    for t in T:
        Q = fr[t]
        for n, q in Q.items():
            if n == "Tu": continue
            if not viva(q): st.pop(n, None); continue
            m = 1 if q[4] > 0 else -1
            z = st.get(n)
            if z is None: st[n] = {"u": q[2], "p": q[2], "ext": q[2], "et": t, "em": m, "dir": 0, "tp": []}; continue
            z["u"] += n180(q[2] - z["p"]); z["p"] = q[2]
            def svolta():
                z["tp"].append((z["et"], z["em"])); z["tp"] = z["tp"][-3:]; z["ext"] = z["u"]; z["et"] = t; z["em"] = m
            if z["dir"] == 0:
                if abs(z["u"] - z["ext"]) >= 10: z["dir"] = 1 if z["u"] > z["ext"] else -1; svolta()
                else: continue
            elif (z["u"] - z["ext"]) * z["dir"] > 0: z["ext"] = z["u"]; z["et"] = t; z["em"] = m; continue
            elif (z["ext"] - z["u"]) * z["dir"] >= 10: z["dir"] = -z["dir"]; svolta()
            else: continue
            if len(z["tp"]) < 3: continue
            p0 = z["tp"][0]
            if t - p0[0] > 10 or p0[1] != m: continue
            if not any(o != n and viva(r) and math.hypot(r[0] - q[0], r[1] - q[1]) < 30 for o, r in Q.items()): continue
            C["zz"][zona(t, q)] += 1; z["tp"] = [z["tp"][2]]
    # campioni ogni secondo: coppie incollate e fermi mentre cedono
    cp = collections.Counter(); fe = collections.Counter(); fz = {}; ultimo = None
    for t in T:
        if ultimo is not None and math.floor(t) == math.floor(ultimo): continue
        ultimo = t; Q = fr[t]; R = sorted(n for n in Q if n != "Tu" and viva(Q[n]))
        for i, a in enumerate(R):
            for b in R[i + 1:]:
                qa, qb = Q[a], Q[b]; ok = math.hypot(qa[0] - qb[0], qa[1] - qb[1]) < 12.6 and abs(n180(qa[2] - qb[2])) < 20
                cp[a, b] = cp[a, b] + 1 if ok else 0
                if cp[a, b] == 10: C["cop"][zona(t, qa, qb)] += 1
        for n in [n for n in Q if n != "Tu"]:
            q = Q[n]
            if viva(q) and "cede:" in q[5] and q[3] < 0.97:
                if not fe[n]: fz[n] = zona(t, q)
                fe[n] += 1
            else:
                if fe[n] >= 5: C["fer"][fz[n]] += 1
                fe[n] = 0
    # giri delle boe dei rivali: dai 40 m della boa verso cui va al cambio di tratto
    for n, L in legT.items():
        L = sorted(L)
        for (t0, v0), (t1, v1) in zip(L, L[1:]):
            if v1 != v0 + 1 or v0 not in boe: continue
            bx, by = boe[v0]
            ent = next((t for t in T if t0 <= t <= t1 and n in fr[t] and math.hypot(fr[t][n][0] - bx, fr[t][n][1] - by) < 40), None)
            if ent is not None: out["giri"].append(round(t1 - ent, 1))
    return {"f": f.split("/")[-1], "ver": ver, "tit": tit, "boe": len(boe), "C": C, "dopo": max(0.0, T[-1]) / 60, "prima": max(0.0, -T[0]) / 60, "riv": len({n for t in T[:5] for n in fr[t]}) - 1, **out}

def vt(v): return tuple(int(x) for x in v.split("."))
files = sorted(glob.glob((sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "registrazioni") + "/regata-*-intera.txt"))
res = [r for r in (analizza(f) for f in files) if r]
print(f"file letti: {len(res)} su {len(files)}; senza boe stimate (meno di 2 rivali ai cambi di tratto): {sum(r['boe'] == 0 for r in res)}")
if "--file" in sys.argv:
    for r in res: print(r["f"], r["ver"], r["tit"], f"boe {r['boe']} rivali {r['riv']} min {r['dopo']:.1f}", {c: dict(v) for c, v in r["C"].items() if v})
for nome, da, a in GRUPPI:
    G = [r for r in res if da <= vt(r["ver"]) < a and r["boe"] > 0]
    if not G: continue
    tipi = collections.Counter(re.sub(r",.*|:.*", "", r["tit"]) for r in G)
    print(f"\n== {nome}: {len(G)} regate con boe stimate, {sum(r["dopo"] for r in G):.0f} minuti dopo il via, {sum(r["prima"] for r in G):.0f} prima; rivali per regata {statistics.median(r['riv'] for r in G)}; tipi {dict(tipi)}")
    print(f"{'':22s}" + "".join(f"{z:>18s}" for z in ZONE))
    for c, nm in NOMI.items():
        print(f"{nm:22s}" + "".join(f"{sum(r['C'][c][z] for r in G):5d} {sum(r['C'][c][z] for r in G) / len(G):5.2f} {100 * sum(1 for r in G if r['C'][c][z]) / len(G):3.0f}%" for z in ZONE))
    g = [x for r in G for x in r["giri"]]
    if g: print(f"giri delle boe dei rivali: {len(g)}, mediana {statistics.median(g):.1f} s, 90% entro {sorted(g)[int(0.9 * len(g))]:.1f} s, oltre 60 s {sum(x > 60 for x in g)} ({100 * sum(x > 60 for x in g) / len(g):.1f}%)")
print("(per zona: totale, media per regata, % di regate con almeno un caso)")
