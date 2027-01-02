# Voce 211: confronto fra il gioco com'e' e la patch, criteri E1-E6 di docs/PROPOSTA-VOCE-211.md §4. Uso: confronta.py CARTELLA... (ognuna con gioco.txt e patch.txt scaricati dal giro «Misura»)
import json, statistics as st, sys
def leggi(f): return {(x["seme"], x["tws"], x["barca"], x["caso"]): x for x in (json.loads(l) for l in open(f, encoding="utf8") if l.startswith("{"))}
for c in sys.argv[1:]:
    A, B = leggi(c + "/gioco.txt"), leggi(c + "/patch.txt"); K = sorted(set(A) & set(B)); print(f"\n## {c}: regate {len(A)} e {len(B)}, a coppie {len(K)}, errori di pagina {sum(bool(x['errori']) for M in (A, B) for x in M.values())}")
    for g in sorted({k[2:] for k in K}):
        o = []
        for M in (A, B):
            L = [M[k] for k in K if k[2:] == g]; n = sum(x["n"] for x in L); T = [t for x in L for t in x["tocchi"]]; f = [v for x in L for v in x["fin"] if v is not None]
            o.append(dict(tocchi100=round(100 * len(T) / n, 1), spillo=sum(t[2] == "pin" for t in T), sopra=sum(t[5] for t in T), cedendo=sum(t[6] for t in T), vuoto=sum(len(x["vuoto"]) for x in L), tanto=sum(len(x["tanto"]) for x in L), male=sum(x["boeMale"] for x in L), contRiv=sum(x["contRiv"] for x in L), cont=sum(x["cont"] for x in L), tempo=round(st.median(f), 1), oltre60=sum(t is None or t > 60 for x in L for t in x["taglio"]), nonArr=n - sum(x["arr"] for x in L), scuffie=sum(x["sc"] for x in L), fermi=sum(len(x.get("fermi", [])) for x in L), msPasso=round(st.median(x.get("msPasso", 0) for x in L), 3)))
        print(g, len(L), "regate,", n, "rivali:", "; ".join(f"{k} {o[0][k]} -> {o[1][k]}" + (f" ({100 * (o[1][k] / o[0][k] - 1):+.0f}%)" if o[0][k] and k != "tempo" else f" ({100 * (o[1][k] / o[0][k] - 1):+.2f}%)" if k == "tempo" else "") for k in o[0]))
