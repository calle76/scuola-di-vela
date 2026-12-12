# Voce 179, criteri L2-L5 (docs/PROPOSTA-VOCE-179.md): legge le uscite di sperimentale/voce-168/misura_intere.py (10-12 nodi) e di
# sperimentale/voce-178/misura_intere_leggero.py (6-8 nodi) sugli stessi semi; guardia 9001-9300, conferma 9301-9600. Non promuove né boccia.
# Uso: python sperimentale/voce-179/leggi_l2.py normale.txt leggero.txt
import json, statistics, sys
def carica(f): return {x["seme"]: x for x in (json.loads(l) for l in open(f) if l.startswith("{"))}
N, L = carica(sys.argv[1]), carica(sys.argv[2])
for nome, a, z in (("guardia", 9001, 9300), ("conferma", 9301, 9600), ("tutti", 9001, 9600)):
    S = [s for s in range(a, z + 1) if s in N and s in L]
    if not S: continue
    print(f"== {nome}: {len(S)} semi in tutti e due; errori della pagina {sum(bool(N[s]['errori']) for s in S)} / {sum(bool(L[s]['errori']) for s in S)}")
    for et, D in (("10-12", N), ("6-8", L)):
        X = [D[s] for s in S]; na = sum(v is None for x in X for v in x["fin"][1:]); c = sum(len(x["cont"]) for x in X); cp = sum(1 for x in X for k in x["cont"] if k["t"] >= 0)
        pil = [x["fin"][0] for x in X if x["fin"][0] is not None]
        dist = [statistics.mean(v for v in x["fin"][1:] if v is not None) - x["fin"][0] for x in X if x["fin"][0] is not None and any(v is not None for v in x["fin"][1:])]
        D[et] = (na, c, cp, statistics.median(pil) if pil else float("nan"))
        print(f"  {et:>5} nodi: rivali non arrivati {na}, contatti {c} (dopo il via {cp}); pilota arrivato {len(pil)} su {len(X)} (L3); "
              f"durata mediana del pilota {D[et][3]:.0f} s; distacco medio rivali arrivati − pilota {statistics.mean(dist):+.1f} s (L5)")
    n0, l0 = N["10-12"], L["6-8"]
    print(f"  L2 non arrivati {n0[0]} → {l0[0]} ({100 * (l0[0] - n0[0]) / max(1, n0[0]):+.1f}%), contatti {n0[1]} → {l0[1]} ({100 * (l0[1] - n0[1]) / max(1, n0[1]):+.1f}%); soglia +10%")
    print(f"  L4 durata 6-8 / 10-12: {l0[3] / n0[3]:.2f} (soglia 1,6)")
    for k in ("10-12", "6-8"): N.pop(k, None); L.pop(k, None)
