# Voce 218, oss. 190: a chi cede chi e' gia' lanciato verso la linea (campo «la» di causa_via.py). Uso: leggi_lancio.py FILE
import collections as C, json, sys
X = [json.loads(l) for l in open(sys.argv[1]) if l.startswith("{")]; R = [(t, l) for x in X for t, l in zip(x["taglio"], x["la"])]
print(len(X), "partenze, errori", sum(bool(x["errori"]) for x in X))
for nome, Y in (("entro 15 s", [l for t, l in R if t is not None and t <= 15]), ("oltre 30 s", [l for t, l in R if t is None or t > 30])):
    for f in ("pre", "dopo"):
        T = C.Counter()
        for l in Y:
            for k, v in l[0].items():
                if k.startswith(f + "|"): T[k[len(f) + 1:]] += v / len(Y)
        print(f"\n{nome}, {f} il via: {len(Y)} rivali, secondi medi a rivale {sum(T.values()):.1f}"); [print(f"   {v:5.1f} s  {k}") for k, v in T.most_common(10)]
    P = [sum(l[2][k] for l in Y) for k in range(5)]; print("   mentre cede, passaggio previsto fra i centri in lunghezze 0-1, 1-2, 2-3, 3-4, 4+:", [f"{p / (sum(P) or 1):.0%}" for p in P])
