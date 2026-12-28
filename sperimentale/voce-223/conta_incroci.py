# Voce 223 (protesta), passo 0: quanti incroci «netti» senza contatto ci sono nelle regate registrate? Legge e basta: il gioco non è toccato.
# DEFINIZIONE, scritta prima di guardare i numeri (tranne il caso di Lucio, regata 0017 a 199 s, che ha dato l'idea). Regola 10, dopo il via:
#  P mure a sinistra, D mure a dritta; D è sulle sue mure da almeno 5,2 s (T15 del gioco: così la 15 non c'entra); P non è in virata (almeno 35 gradi dal vento);
#  D va dritta (meno di 5 gradi nell'ultimo secondo) e a rotte e velocità ferme gli scafi si toccherebbero entro 5,2 s;
#  poi D gira di almeno 10 gradi (G16 del gioco) prima del passaggio, P gira di meno di 10, e nel file non c'è un contatto della coppia nei 10 s dopo.
#  Entro 20 m da una boa (regola 18) si conta a parte. Un episodio per coppia ogni 10 s. Soglie nostre. Limite: non si sa PERCHÉ D ha girato.
# Controllo della misura: si contano anche i casi in cui P si è scansata (P gira almeno 10 gradi) e i contatti.
# Uso: python conta_incroci.py [file...] | --prova   (senza argomenti: registrazioni dal 5 dicembre 2026)
import collections, math, pathlib, re, sys
import bisect, statistics
from multiprocessing import Pool
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tests"))
import leggi_regate as L
DT, ORIZ, STAB, GIRO, DRITTA, BOA, AM = 0.2, 5.2, 5.2, 10, 5, 20, 35
# Definizione LARGA, aggiunta DOPO aver visto l'esito della stretta (--larga): vale anche se gli scafi passerebbero a meno di 1 m (Caso 50: basta il dubbio ragionevole) e
# anche se P gira, purché D abbia girato di 10 gradi PRIMA di lei (Caso 88: P si muove troppo tardi). La colonna si chiama «LARGO»; i netti di prima restano «NETTO» solo con --larga assente.
LARGA = "--larga" in sys.argv; MARG = 1.0 if LARGA else 0.0
FUORI = ("arr", "ocs", "scuf", "dsq", "dnf")
KN = 0.514444
def diff(a, b): return (a - b + 180) % 360 - 180

def leggi(righe):
    d = collections.defaultdict(list); cont = []; boe = collections.defaultdict(list); lati = []
    for r in righe:
        p = r.split()
        if len(p) < 4: continue
        try:
            if p[0] == "S" and len(p) > 8: d["Tu"].append((float(p[1]), float(p[2]), float(p[3]), float(p[4]), float(p[5]), float(p[7]), p[-1] != "SC"))
            elif p[0] == "B" and len(p) > 9: d[p[2]].append((float(p[1]), *map(float, p[3:8]), not any(k in p[9] for k in FUORI)))
            elif p[0] == "E" and p[2] == "contatto_barche": cont.append((float(p[1]), frozenset(p[3:5])))
            elif p[0] == "E" and p[2] == "avv_lato" and int(p[4]) > 1: lati.append((float(p[1]), p[3], p[4]))
            elif p[0] == "E" and p[2] == "lato" and int(p[3]) > 1: lati.append((float(p[1]), "Tu", p[3]))
        except (ValueError, IndexError): pass
    return d, cont, lati

def conta(righe, boe_note=None):   # boe_note: le posizioni vere, se si conoscono (collaudo_protesta.py); altrimenti dai cambi di lato
    d, cont, lati = leggi(righe)
    if len(d) < 2: return None
    tmax = max(v[-1][0] for v in d.values()); n = int(tmax / DT); N = {}; s = int(STAB / DT); uno = int(1 / DT)
    for nome, v in d.items():
        v = sorted({x[0]: x for x in v}.values()); T = [x[0] for x in v]; q = []; hp = v[0][3]; da = 0
        if len(v) < 20: continue
        for k in range(n):   # griglia di 0,2 s; prua «srotolata» (hp continua oltre 360)
            t = k * DT; i = min(bisect.bisect_left(T, t), len(v) - 1); j = max(0, i - 1); A, B = v[j], v[i]
            f = 0 if B[0] <= A[0] else min(1, max(0, (t - A[0]) / (B[0] - A[0]))); hp += diff(A[3] + f * diff(B[3], A[3]), hp)
            ok = T[0] <= t <= T[-1] and B[6] and abs(B[0] - t) < 1.5; da = da + 1 if ok and B[5] > 0 else 0
            dritta = k >= uno and abs(hp - q[k - uno][2]) < DRITTA; r = math.radians(hp); vv = (A[4] + f * (B[4] - A[4])) * KN
            q.append((A[1] + f * (B[1] - A[1]), A[2] + f * (B[2] - A[2]), hp, math.sin(r) * vv, -math.cos(r) * vv, B[5], ok, da > s and dritta))
        N[nome] = q
    P = collections.defaultdict(list)
    for t, x, l in lati:
        if x in N and t < tmax: P[l].append(N[x][min(int(t / DT), n - 1)][:2])
    boe = [(statistics.median(z[0] for z in v), statistics.median(z[1] for z in v)) for v in P.values()] if boe_note is None else boe_note
    out = []; cand = collections.defaultdict(list); passi = [DT * (i + 1) for i in range(int(ORIZ / DT + .5))]
    for k in range(n):
        dd = [(x, q[k]) for x, q in N.items() if q[k][7]]; pp = [(x, q[k]) for x, q in N.items() if q[k][6] and q[k][5] < -AM]
        for D, b in dd:
            for p, a in pp:
                X, Y = b[0] - a[0], b[1] - a[1]
                if X * X + Y * Y > 2025: continue
                vx, vy = b[3] - a[3], b[4] - a[4]; v2 = vx * vx + vy * vy or 1e-9; tm = min(ORIZ, max(0, -(X * vx + Y * vy) / v2))
                if math.hypot(X + vx * tm, Y + vy * tm) > 4.6 + MARG: continue
                for tc in passi:
                    x, y = X + vx * tc, Y + vy * tc
                    if x * x + y * y < (4.6 + MARG) ** 2 and L.sep(L.scafo(0, 0, a[2]), L.scafo(x, y, b[2])) >= -MARG: cand[(p, D)].append((k, tc)); break
    for (p, D), cc in cand.items():
        a, b = N[p], N[D]; gruppi = []
        for k, tc in cc:
            if gruppi and (k - gruppi[-1][-1][0]) * DT < 10: gruppi[-1].append((k, tc))
            else: gruppi.append([(k, tc)])
        for G in gruppi:
            k0, (k, tc) = G[0][0], G[-1]; e = min(n - 1, int(k + tc / DT + 1 / DT)); t = k * DT
            giraD = max(abs(b[z][2] - b[k0][2]) for z in range(k0, e + 1)); giraP = max(abs(a[z][2] - a[k0][2]) for z in range(k0, e + 1))
            urto = any(co == frozenset((p, D)) and k0 * DT - .5 <= tt <= t + 10 for tt, co in cont)
            q = min((-L.sep(L.scafo(*a[z][:3]), L.scafo(*b[z][:3])), z) for z in range(k0, min(n, e + 10)))
            boa = any(math.hypot(o[k][0] - bo[0], o[k][1] - bo[1]) < BOA for bo in boe for o in (a, b))
            tipo = "contatto" if urto else "P si scansa" if giraP >= GIRO else "NETTO" if giraD >= GIRO else "nessuna gira"
            if LARGA and not urto:
                tD = next((z for z in range(k0, e + 1) if abs(b[z][2] - b[k0][2]) >= GIRO), 1e9); tP = next((z for z in range(k0, e + 1) if abs(a[z][2] - a[k0][2]) >= GIRO), 1e9)
                if tD < 1e9 and tD < tP: tipo = "NETTO"   # = LARGO
            out.append(dict(t=round(t, 1), tc=round(tc, 1), P=p, D=D, tipo=tipo, boa=boa, giraD=round(giraD), giraP=round(giraP), minimo=round(q[0], 1), tmin=round(q[1] * DT, 1), twaP=round(a[k][5]), twaD=round(b[k][5])))
    return len(N), out, float(tmax), boe

def uno_file(f):
    try: r = conta(open(f, errors="ignore"))
    except Exception as e: return f, "ERRORE " + repr(e)
    return f, r

def scena(giraD=0, giraP=0, lato=0.0, stesse=False):
    """due barche a 90 gradi, 3 m/s, vento da nord, incrocio a t=20; chi gira lo fa 1,5 s prima"""
    o = []; pos = {"Tu": [-3 * 20 * .7071, 3 * 20 * .7071 + lato, 45], "Rossa": [3 * 20 * .7071, 3 * 20 * .7071, 315]}
    if stesse: pos["Rossa"] = [pos["Tu"][0] + 2, pos["Tu"][1], 45]
    for i in range(400):
        t = i / 10
        for n, q in pos.items():
            if abs(t - 18.5) < .4: q[2] += (giraP if n == "Tu" else -giraD) / 7
            h = math.radians(q[2]); q[0] += math.sin(h) * .3; q[1] -= math.cos(h) * .3; tw = -diff(q[2], 0)
            o.append(f"S {t} {q[0]} {q[1]} {q[2]} 5.83 0 {tw} 10 0 10 0 0 BS" if n == "Tu" else f"B {t} {n} {q[0]} {q[1]} {q[2]} 5.83 {tw} 1 -")
    return o
def prova():
    ok = True
    for nome, kw, vuole in (("D poggia di 40", dict(giraD=40), "NETTO"), ("P poggia di 40", dict(giraP=40), "P si scansa"), ("nessuna gira", {}, "nessuna gira"), ("passano a 15 m", dict(giraD=40, lato=-15), None), ("stesse mure", dict(giraD=40, stesse=True), None)):
        r = conta(scena(**kw))[1]; ha = r[0]["tipo"] if r else None; ok &= ha == vuole; print("OK" if ha == vuole else "NO", nome, "->", ha, r[:1])
    print("ESITO:", "OK" if ok else "NO"); return 0 if ok else 1

if __name__ == "__main__":
    if "--prova" in sys.argv: sys.exit(prova())
    F = [x for x in sys.argv[1:] if x != "--larga"] or [str(f) for f in sorted((ROOT / "registrazioni").glob("regata-*-intera.txt")) if f.name >= "regata-20261205"]
    tot = collections.defaultdict(collections.Counter); reg = collections.Counter(); per = collections.defaultdict(list)
    with Pool(4) as pool:
        for f, r in pool.imap(uno_file, F, chunksize=1):
            nome = pathlib.Path(f).name[7:20]
            if r is None or isinstance(r, str): print(nome, r or "senza avversari"); continue
            n, out, tm, _ = r; cl = 24 if n > 12 else n; reg[cl] += 1; c = collections.Counter()
            for x in out:
                chi = "Tu a sinistra" if x["P"] == "Tu" else "Tu a dritta" if x["D"] == "Tu" else "fra rivali"
                tot[cl][(chi, "boa" if x["boa"] else "aperto", x["tipo"])] += 1
                if x["tipo"] == "NETTO" and not x["boa"]: c[chi] += 1
                if "Tu" in (x["P"], x["D"]) and x["tipo"] == "NETTO": print("  ", nome, x)
            for chi in ("Tu a sinistra", "Tu a dritta", "fra rivali"): per[(cl, chi)].append(c[chi])
    for cl in sorted(tot):
        print(f"\n== {cl} barche, {reg[cl]} regate")
        for chi in ("Tu a sinistra", "Tu a dritta", "fra rivali"):
            v = per[(cl, chi)]; print(f"{chi}: NETTI in acqua aperta {sum(v)}, a regata media {sum(v) / len(v):.2f}, massimo {max(v)}, regate con almeno uno {sum(x > 0 for x in v)}")
            for z in ("aperto", "boa"): print("    ", z, {k[2]: q for k, q in sorted(tot[cl].items()) if k[0] == chi and k[1] == z})
