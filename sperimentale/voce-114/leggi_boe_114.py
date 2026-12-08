# 8 dic 2026 (voce 114): legge l'uscita di misura_boe_114.py (misura-tutto/gioco.txt) e stampa, per zona, totali, media per regata e regate con almeno un caso,
# divisi per livello; poi i tempi di giro delle boe. Uso: python leggi_boe_114.py gioco.txt
import collections, json, math, statistics, sys
ZONE = ["pre", "via", "boa", "linea", "libera"]
NOMI = {"cont": "contatti (tutti)", "contRiv": "contatti fra rivali", "zz": "zig-zag di rotta", "cop": "coppie incollate", "fer": "fermi mentre cedono", "pia": "piantati 15 s"}
reg = []; giri = []; cont = []; fin = None
for r in open(sys.argv[1], encoding="utf-8"):
    if r.startswith("REG "): _, s, k, j = r.split(" ", 3); reg.append(json.loads(j))
    elif r.startswith("GIRO "): _, s, k, j = r.split(" ", 3); giri += [(g, int(s) % 2) for g in json.loads(j)]
    elif r.startswith("CONT "): _, s, k, j = r.split(" ", 3); cont.append(json.loads(j))
    elif r.startswith('{"semi"'): fin = json.loads(r)
print("regate:", len(reg), "errori pagina:", max((x["err"] for x in reg), default=0), "non arrivati:", sum(x["nonArr"] for x in reg))
for liv in ("tutti", "principianti", "esperti"):
    R = [x for x in reg if liv == "tutti" or x["liv"] == liv]
    if not R: continue
    print(f"\n== {liv}: {len(R)} regate")
    print(f"{'':24s}" + "".join(f"{z:>20s}" for z in ZONE))
    for c, nome in NOMI.items():
        celle = []
        for z in ZONE:
            v = [x["conta"][c][z] for x in R]
            celle.append(f"{sum(v):5d} {sum(v) / len(R):5.2f} {100 * sum(1 for q in v if q) / len(R):4.0f}%")
        print(f"{nome:24s}" + "".join(f"{q:>20s}" for q in celle))
    print("(per zona: totale, media per regata, % di regate con almeno un caso)")
print("\n== giri delle boe dei rivali (dall'entrata nei 40 m al cambio di tratto)")
for liv, nome in ((None, "tutti"), (1, "principianti"), (0, "esperti")):
    s = [g["s"] for g, l in giri if liv is None or l == liv]
    if s: print(f"{nome}: {len(s)} giri, mediana {statistics.median(s):.1f} s, 90° percentile {sorted(s)[int(0.9 * len(s))]:.1f} s, oltre 60 s {sum(q > 60 for q in s)} ({100 * sum(q > 60 for q in s) / len(s):.1f}%), oltre 120 s {sum(q > 120 for q in s)}")
print("\n== contatti in zona boa: regola, chi c'è, distanza minima dalla boa")
cb = [c for c in cont if c["z"] == "boa"]
print("regola:", collections.Counter(c["r"] for c in cb).most_common(), " fra rivali:", sum(c["riv"] for c in cb), "col giocatore:", sum(not c["riv"] for c in cb))
print("distanza dalla boa (m): <10", sum(c["dm"] < 10 for c in cb), " 10-20", sum(10 <= c["dm"] < 20 for c in cb), " 20-40", sum(20 <= c["dm"] < 40 for c in cb))
cp = [c for c in cont if c["z"] == "pre"]
print("contatti prima del via, regola:", collections.Counter(c["r"] for c in cp).most_common(), " fra rivali:", sum(c["riv"] for c in cp))
if fin: print("\nriga finale:", fin)

# ---- passo 0 delle boe (8 dic): tempo per zona (zig-zag al minuto) e cause degli zig-zag alla boa; 10 casi scelti col seme 114 ----
import random
tz = collections.Counter(); zzb = []; zz = collections.Counter()
for r in open(sys.argv[1], encoding="utf-8"):
    if r.startswith("TZ "): _, s, k, j = r.split(" ", 3); tz.update(json.loads(j))
    elif r.startswith("ZZB "): _, s, k, j = r.split(" ", 3); zzb.append((int(s), int(k), json.loads(j)))
    elif r.startswith("ZZ "): _, s, k, j = r.split(" ", 3); zz[json.loads(j)["z"]] += 1
if tz:
    print("\n== tempo dei rivali per zona (minuti) e zig-zag al minuto")
    for z in ["pre", "via", "boa", "linea", "libera"]:
        if tz[z]: print(f"  {z:7s} {tz[z] / 60:8.0f} min  zig-zag {zz[z]:5d}  al minuto {zz[z] / (tz[z] / 60):.3f}")
if zzb:
    C = collections.Counter(e["cl"] for s, k, e in zzb); n = len(zzb)
    print(f"\n== cause degli zig-zag alla boa: {n}")
    for c in ("C1", "C2", "C3", "C4"): print(f"  {c}: {C[c]} ({100 * C[c] / n:.0f}%)")
    print("  stato della guida:", collections.Counter(e["st"] for s, k, e in zzb).most_common())
    print("  tratto appena girato (dm dalla boa appena girata o verso cui va):", collections.Counter((e["cl"], e["dm"] < 15) for s, k, e in zzb).most_common())
    rnd = random.Random(114); casi = rnd.sample(zzb, min(10, n))
    print("\n== 10 casi (seme 114)")
    for s, k, e in casi:
        print(f"\n-- seme {s} regata {k} t={e['t']} barca {e['i']} tratto {e['leg']} stato {e['st']} classe {e['cl']} tog {e['tog']} on {e['on']} stessa {e['stessa']} lati {e['lati']} boe {e['mk']}")
        for f in e["tr"][::2]:
            b = f["b"][e["i"]]; altri = [(j, q) for j, q in enumerate(f["b"]) if j != e["i"] and q[6] and math.hypot(q[0] - b[0], q[1] - b[1]) < 40]
            print(f"   t={f['t']:6.1f}  io x{b[0]:7.1f} y{b[1]:7.1f} prua {b[2]:3d} {b[3]:.1f} m/s tratto {b[4]} cede a {b[5]:2d} | " + "  ".join(f"{j}: d{math.hypot(q[0] - b[0], q[1] - b[1]):4.0f} prua {q[2]:3d} tr {q[4]} cede {q[5]:2d}" for j, q in altri))
