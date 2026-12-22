# Voce 216, passo A: legge le uscite di misura_216.py (righe JSON) e dà i criteri A1-A3 (docs/PROPOSTA-VOCE-216.md §3) e la tabella delle soglie del passo C.
# Uso: leggi_216.py file...   (anche .gz)
import collections, gzip, json, sys
def righe(f):
    with (gzip.open(f, "rt", encoding="utf8") if f.endswith(".gz") else open(f, encoding="utf8")) as h:
        for l in h:
            if l.startswith("{"): yield json.loads(l)
X = [x for f in sys.argv[1:] for x in righe(f)]
viste = collections.Counter((x["seme"], x["tws"], x["barca"], x["caso"]) for x in X)
if any(v > 1 for v in viste.values()): raise SystemExit("regate doppie")
def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))] if v else float("nan")
print(f"regate {len(X)}, errori di pagina {sum(bool(x['errori']) for x in X)}")
a1 = [x["a1"] for x in X]; print(f"A1 copia con l'aggiunta = copia senza: {sum(v is True for v in a1)} su {len(a1)} uguali, {sum(v is False for v in a1)} diverse, {sum(v is None for v in a1)} non provate"
      + ("  PASSA" if a1 and all(v is True for v in a1) else "  NON PASSA"))
for b in sorted({x["barca"] for x in X}):
    V = [x for x in X if x["barca"] == b]; C = [(c, m) for x in V for c, m in zip(x["cc"], x["m216"])]; vuoti = sum(m is None for _, m in C); C = [(c, m) for c, m in C if m]
    dopo = [(c, m) for c, m in C if c[0] >= 0]; prima = [(c, m) for c, m in C if c[0] < 0]
    print(f"\n== {b}: {len(V)} regate, contatti {len(C)} (senza misura {vuoti}), prima del via {len(prima)}, dopo {len(dopo)}  A2 {'PASSA' if len(C) >= 500 else 'POCHI CASI'} (soglia 500)")
    for nome, G in (("prima del via", prima), ("dopo il via", dopo), ("tutti", C)):
        print(f"  {nome} ({len(G)}):")
        for k, u in (("vn", "m/s, velocità d'urto"), ("vu", "m/s, da velocità e prua"), ("p0", "m, compenetrazione al primo tocco"), ("pm", "m, compenetrazione massima"), ("ang", "gradi fra le prue"), ("gira", "gradi girati da chi aveva la precedenza nei 3 s prima"), ("t05", "s fino a 0,5 m"), ("t2", "s fino a 2 m")):
            v = [m[k] for _, m in G if isinstance(m[k], (int, float))]
            if v: print(f"    {k:4} 10% {q(v, .1):7.3f}  mediana {q(v, .5):7.3f}  90% {q(v, .9):7.3f}  massimo {max(v):7.3f}   ({len(v)} valori; {u})")
        t2n = sum(m["t2"] == "nuovo" for _, m in G); t2x = sum(m["t2"] is None for _, m in G); print(f"    t2: rinati prima del distacco (voce 122) {t2n}, mai staccati di 2 m prima della fine {t2x}")
    print("  tabella del passo C (tutti): quanti contatti sotto le soglie")
    for p in (0.01, 0.02, 0.03, 0.05):
        print("    pm < %2d cm: %5.1f%%  | con vn <" % (p * 100, 100 * sum(m["pm"] < p for _, m in C) / len(C)) + "  ".join(f" {v:.2f} m/s {100 * sum(m['pm'] < p and m['vn'] is not None and m['vn'] < v for _, m in C) / len(C):5.1f}%" for v in (0.05, 0.1, 0.2)))
    print(f"    vn >= 0,3 m/s (C1, devono restare contatti): {sum(m['vn'] is not None and m['vn'] >= 0.3 for _, m in C)} su {len(C)}")
