# Lettore di tests/banco_cerca.py (voce 121): legge uno o più file d'uscita (gioco.txt o patch.txt del giro «Misura», o l'uscita sul PC) e stampa,
# per ogni ricerca, scene, scene con punti (tutte e nelle ultime 3 generazioni), massimo, trovato (con --differenza) e gruppi; poi i totali.
# Uso: python tests/banco_cerca_leggi.py FILE [FILE...] [--gruppi]
import json, sys
fs = [a for a in sys.argv[1:] if not a.startswith("--")]; gruppi = "--gruppi" in sys.argv
R, G = [], {}
for f in fs:
    for l in open(f, encoding="utf-8"):
        if l.startswith("RIASSUNTO "): R.append(json.loads(l[10:]))
        elif l.startswith("GRUPPI "): g = json.loads(l[7:]); G[g["ricerca"]] = g["gruppi"]
if not R: sys.exit("nessun RIASSUNTO nei file: il lettore non ha letto niente")
for r in sorted(R, key=lambda x: x["ricerca"]):
    q = 100 * r["ultime3_con_punti"] / max(1, r["ultime3"])
    print(f"ricerca {r['ricerca']:3d} {r['fam']} {r['cerca']}{' (caso)' if r['caso'] else ''}: scene {r['scene']}, con punti {r['con_punti']} ({100 * r['con_punti'] / r['scene']:.1f}%),"
          f" ultime 3 gen {r['ultime3_con_punti']}/{r['ultime3']} ({q:.1f}%), max {r['max']}, gruppi {len(G.get(r['ricerca'], []))}"
          + (f", trovato {r['trovato']} (prima scena nuova {r['prima_nuova']}, nuove {r['nuove']})" if "trovato" in r else ""))
    if gruppi: print("    " + "; ".join(f"seme {g['seme']} gen {g['gen']} punti {g['punti']} ({g['n']})" for g in G.get(r["ricerca"], [])))
n = len(R); sc = sum(r["scene"] for r in R); cp = sum(r["con_punti"] for r in R)
print(f"TOTALE: {n} ricerche, {sc} scene, con punti {cp} ({100 * cp / sc:.1f}%); ricerche con almeno il 20% nelle ultime 3 gen: "
      f"{sum(r['ultime3_con_punti'] >= 0.2 * r['ultime3'] for r in R)} su {n}; trovato: {sum(bool(r.get('trovato')) for r in R)} su {n}")
