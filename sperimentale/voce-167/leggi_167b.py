# 8 dic 2026 (voce 167 B): legge l'uscita di misura_167b.py. Uso: python3 leggi_167b.py gioco.txt [patch.txt]
import collections, json, statistics, sys
def leggi(f):
    d = {"reg": 0, "tt": 0, "ttRiv": 0, "cop": [], "car": [], "err": 0}
    for r in open(f, encoding="utf-8"):
        if r.startswith("REG "): j = json.loads(r.split(" ", 3)[3]); d["reg"] += 1; d["tt"] += j["tt"]; d["ttRiv"] += j["ttRiv"]
        elif r.startswith("COP "): d["cop"].append(json.loads(r.split(" ", 3)[3]))
        elif r.startswith("CAR "): d["car"].append(json.loads(r.split(" ", 3)[3]))
        elif r.startswith('{"semi"'): d["err"] += json.loads(r)["errori"]
    return d
def riassunto(f):
    d = leggi(f); C = d["cop"]; n = d["reg"]
    print(f"== {f}\nregate {n}, errori {d['err']}; occasioni di testa a testa {d['tt']} ({d['tt'] / n:.1f} a regata; fra rivali {d['ttRiv']})")
    print(f"episodi di copertura (>10% per almeno 2 s): {len(C)} ({len(C) / n:.1f} a regata); durata mediana {statistics.median(e['d'] for e in C):.1f} s, 90% entro {sorted(e['d'] for e in C)[int(0.9 * len(C))]:.1f} s, oltre 20 s {sum(e['d'] > 20 for e in C)}; vento tolto medio {statistics.mean(e['med'] for e in C):.2f}")
    print("  coperto:", collections.Counter(e["ci"] for e in C).most_common(), " chi copre:", collections.Counter(e["cd"] for e in C).most_common())
    print("  come finisce:", collections.Counter(e["fine"] for e in C).most_common())
    for chi in ("pilota", "rivale"):
        E = [e for e in C if (e["ci"] == "pilota") == (chi == "pilota")]
        if E: print(f"  coperto {chi}: {len(E)}, durata mediana {statistics.median(e['d'] for e in E):.1f} s, finisce virando {sum(e['fine'] == 'vira' for e in E)} ({100 * sum(e['fine'] == 'vira' for e in E) / len(E):.0f}%)")
    print("  rivali per carattere: secondi nel cono a regata, colpe nei contatti dopo i 30 s a regata, posto medio (arrivati)")
    for c in ("prudente", "normale", "aggressiva", "pilota"):
        R = [x for x in d["car"] if x["car"] == c]
        if R: P = [x["posto"] for x in R if x["posto"]]; print(f"    {c:10s} {len(R):5d} barche: cono {statistics.mean(x['sec'] for x in R):5.1f} s, colpe {sum(x['colpe'] for x in R) / len(R):.3f}, posto {statistics.mean(P) if P else float('nan'):.2f} ({len(P)} arrivate)")
    return d
for f in sys.argv[1:]: riassunto(f); print()
