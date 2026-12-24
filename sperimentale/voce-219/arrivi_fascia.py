# Tempo d'arrivo dei rivali, patch su gioco: mediana e fascia al 95% ricampionando i semi, per barca e vento. Uso: arrivi_fascia.py gioco.txt patch.txt [gioco2 patch2 ...]
import json, random, statistics as st, sys
L = [{}, {}]
for i, f in enumerate(sys.argv[1:]):
    for l in open(f, encoding="utf8"):
        if l.startswith("{"): x = json.loads(l); L[i % 2][(x["barca"], x["tws"], x["seme"])] = x
rnd = random.Random(219); K = [k for k in L[0] if k in L[1]]
for b in sorted({k[0] for k in K}):
    for w in [None] + sorted({k[1] for k in K}):
        R = {}
        for k in K:
            if k[0] == b and (w is None or k[1] == w): R.setdefault(k[2], []).extend(v / u - 1 for u, v in zip(L[0][k]["fin"], L[1][k]["fin"]) if u and v)
        if not R: continue
        s = list(R); D = sorted(st.median([x for q in rnd.choices(s, k=len(s)) for x in R[q]]) for _ in range(1000)); t = [x for v in R.values() for x in v]
        print(f"{b} {'tutti i venti' if w is None else str(w) + ' nodi'}: mediana {100 * st.median(t):+.2f}%, fascia 95% da {100 * D[25]:+.2f} a {100 * D[974]:+.2f}%, media {100 * st.mean(t):+.2f}% ({len(t)} rivali)")
