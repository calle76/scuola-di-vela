# Voce 121, criterio S4: i casi noti della tappa 2 del banco fra le scene a capo dei gruppi di ogni ricerca.
# Casi (misure di banco_tappa2.misure2, soglie del lettore della tappa 2): 1 ha ceduto alla boa e non gira entro 60 s; 2 ha ceduto e scende oltre 10 m
# sotto la boa; 3 oltre 40 m di lato andando alla boa; 4 ha diritto allo spazio e cede lo stesso (>= 1 s); 5 zig-zag (F3).
# Uso: python s4.py FILE_F5 FILE_F3
import json, sys, collections
def leggi(f):
    sc, gr = [], {}
    for l in open(f, encoding="utf-8"):
        if l.startswith("SCENA "): sc.append(json.loads(l[6:]))
        elif l.startswith("GRUPPI "): g = json.loads(l[7:]); gr[g["ricerca"]] = g["gruppi"]
    capi = collections.defaultdict(list)
    for rid, gs in gr.items():
        for g in gs:
            s = next((s for s in sc if s["ricerca"] == rid and s["seme"] == g["seme"] and s["gen"] == g["gen"] and s["punti"] == g["punti"]), None)
            if s: capi[rid].append(s)
    return sc, capi
casi = {1: lambda m: m.get("cedeBoa") and (m.get("girata") is None or m["girata"] > 60), 2: lambda m: (m.get("discesa") or 0) > 10,
        3: lambda m: (m.get("lato") or 0) > 40, 4: lambda m: (m.get("cedeConSpazio") or 0) >= 1, 5: lambda m: bool(m.get("zigzag"))}
sc5, capi5 = leggi(sys.argv[1]); sc3, capi3 = leggi(sys.argv[2])
for k, f in casi.items():
    capi = capi3 if k == 5 else capi5; tutte = sc3 if k == 5 else sc5
    ric = sorted(rid for rid, ss in capi.items() if any(f(m) for s in ss for m in (s.get("b") or {}).values()))
    caso = [s for s in tutte if s["padre"] is None]; nc = sum(any(f(m) for m in (s.get("b") or {}).values()) for s in caso)
    print(f"caso {k}: nei gruppi delle ricerche {ric} ({len(ric)} su {len(capi)}); nelle scene a caso {nc} su {len(caso)}")
print("capi guardati:", sum(len(v) for v in capi5.values()), "(F5)", sum(len(v) for v in capi3.values()), "(F3)")
