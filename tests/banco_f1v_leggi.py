# Lettore della famiglia F1v (voce 138, docs/PROPOSTA-VOCE-138.md §4). Legge le righe «F1V {json}» di tests/banco_f1v.py (uno o più file) e stampa i criteri:
#   T1: contatti dopo la virata di A (3 semi su 4) con la colpa ad A nel gioco com'è («senza»): almeno 50; con d < 0,5 m almeno 15, con d > 2 m almeno 15
#   G1: d < 0,5 m (B non si teneva lontana): colpa a B con V138 in almeno 9 su 10
#   G2: d > 2 m (B si teneva lontana): colpa ad A con V138 in almeno 19 su 20 (niente esoneri regalati)
#   G3: 0,5-2 m solo riportati. Poggiate (controllo): riportate a parte.
# d = distanza fra le linee di chiglia prevista a rotte costanti dall'istante della manovra (calcolata in banco_f1v.py, non dal gioco).
# Uso: python tests/banco_f1v_leggi.py FILE [FILE...]
import collections, json, sys
R = []
for f in sys.argv[1:]:
    for l in open(f, encoding="utf-8"):
        if l.startswith("F1V "): R.append(json.loads(l[4:]))
semi = sorted({r["seme"] for r in R}); print(f"scene: {len(R)} (semi {semi[0]}-{semi[-1]})" if R else "nessuna scena")
def primo(c): return c["cont"][0] if c["cont"] else None
def fascia(d): return "G1 d<0,5" if d < 0.5 else "G2 d>2" if d > 2 else "G3 0,5-2"
for tipo, andB in (("vira", "bolina"), ("vira", "poppa"), ("vira", "passa"), ("poggia", "bolina"), ("poggia", "poppa"), ("poggia", "passa")):
    T = [r for r in R if r["tipo"] == tipo and r.get("andB", "bolina") == andB]; tipo = tipo + ", B di " + andB; print(f"\n== {tipo}: {len(T)} scene, con contatto (gioco com'è) {sum(1 for r in T if primo(r['senza']))}")
    tab = collections.defaultdict(collections.Counter)
    for r in T:
        s, c = primo(r["senza"]), primo(r["con"])
        if not s: continue
        tab[fascia(r["d"])][f"{s[1]}{s[2]} -> {c[1]}{c[2]}" if c else f"{s[1]}{s[2]} -> nessuno"] += 1
    for f in sorted(tab): print(f"  {f}: {dict(tab[f].most_common())}")
V = [r for r in R if r["tipo"] == "vira" and primo(r["senza"])]
A0 = [r for r in V if primo(r["senza"])[1] == "A"]
g1 = [r for r in A0 if r["d"] < 0.5]; g2 = [r for r in A0 if r["d"] > 2]
ok1 = sum(1 for r in g1 if primo(r["con"]) and primo(r["con"])[1] == "B"); ok2 = sum(1 for r in g2 if primo(r["con"]) and primo(r["con"])[1] == "A")
t1 = len(A0) >= 50 and len(g1) >= 15 and len(g2) >= 15
print(f"\nT1 (lo strumento vede): contatti dopo la virata con colpa ad A nel gioco com'è {len(A0)}, d<0,5 {len(g1)}, d>2 {len(g2)} (soglie 50, 15, 15): {'OK' if t1 else 'NO'}")
print(f"G1 colpa a B con V138, d<0,5: {ok1}/{len(g1)} (soglia 9 su 10): {'OK' if g1 and ok1 >= 0.9 * len(g1) else 'NO'}")
print(f"G2 colpa ad A con V138, d>2: {ok2}/{len(g2)} (soglia 19 su 20): {'OK' if g2 and ok2 >= 0.95 * len(g2) else 'NO'}")
g3 = [r for r in A0 if 0.5 <= r["d"] <= 2]; print(f"G3 0,5-2 m (riportati): colpa a B con V138 in {sum(1 for r in g3 if primo(r['con']) and primo(r['con'])[1] == 'B')}/{len(g3)}")
cambiate = sum(1 for r in R if [c[1:] for c in r["senza"]["cont"]] != [c[1:] for c in r["con"]["cont"]])
print(f"scene con colpe diverse fra spenta e accesa: {cambiate}; scene con contatti in istanti diversi: {sum(1 for r in R if [c[0] for c in r['senza']['cont']] != [c[0] for c in r['con']['cont']])} (devono essere 0: la giuria non muove le barche)")
