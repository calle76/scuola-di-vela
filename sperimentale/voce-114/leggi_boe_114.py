# 8 dic 2026 (voce 114): legge l'uscita di misura_boe_114.py (misura-tutto/gioco.txt) e stampa, per zona, totali, media per regata e regate con almeno un caso,
# divisi per livello; poi i tempi di giro delle boe. Uso: python leggi_boe_114.py gioco.txt
import collections, json, statistics, sys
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
