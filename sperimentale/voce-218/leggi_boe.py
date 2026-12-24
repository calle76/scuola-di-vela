# Voce 218, boe sbagliate: legge causa_boe.py. Uso: leggi_boe.py FILE [--var srqvckagi] [--casi N]   |   --uguali FILE MISURA (lo strumento non cambia la gara)
# Episodio = una barca su un lato: conta una volta sola anche chi ripete lo stesso giro sbagliato decine di volte.
import collections as C, json, sys
A = sys.argv[1:]
def righe(f, var=None): return {(x["seme"], x["tws"]): x for x in map(json.loads, (l for l in open(f, encoding="utf8") if l.startswith("{"))) if var is None or x["var"] == var}
VAR = A[A.index("--var") + 1] if "--var" in A else "srqvckagi"
if A[0] == "--uguali":
    a, b = righe(A[1], VAR), righe(A[2], VAR); com = sorted(set(a) & set(b)); d = [k for k in com if any(a[k][c] != b[k][c] for c in ("boeMale", "fin", "cc", "zz", "taglio"))]
    print(f"in comune {len(com)}, diverse {len(d)} {d[:5]}"); sys.exit(bool(d) or not com)
D = righe(A[0], VAR); EP = []
NOME = {1: "bolina 1", 2: "disimpegno 1", 3: "cancello", 4: "bolina 2", 5: "disimpegno 2"}
CHI = {"v": "in virata", "a": "mossa «avanti»", "N": "cede, guida nuova", "o": "cede, guida di oggi", "s": "stacco", "g": "giri di penalità", "l": "nessuno: rotta sua"}
for k, x in sorted(D.items()):
    for i in range(1, x["n"] + 1):
        for leg in (1, 2, 4, 5):
            E = [e for e in x["ev"] if e[1] == i and e[2] == leg and e[4] != 99 and e[3] < 0]
            if not E: continue
            T = [t for t in x["trb"] if t["i"] == i and t["leg"] == leg]; p = [q for q in T[0]["p"] if q[0] <= 0]
            entrata = next((y[str(leg)][0] for y in [x["lati"][i - 1]] if str(leg) in y), None); uscita = next((e[0] for e in x["ev"] if e[1] == i and e[2] == leg and e[4] == 99), None)
            cede = [q for q in p if q[0] >= -20 and q[6] in "Noas"]
            EP.append({"k": k, "i": i, "leg": leg, "n": len(E), "e": E[0], "sotto": max(q[2] for q in p), "cede20": len(cede), "chi": E[0][10], "perso": (uscita or 9999) - E[0][0], "finito": uscita is not None, "p": p})
tot = sum(e["n"] for e in EP); print(f"{len(D)} regate, errori {sum(bool(x['errori']) for x in D.values())}, boe sbagliate {tot} (contatore del gioco {sum(x['boeMale'] for x in D.values())}), episodi {len(EP)}")
def tab(nome, f):
    n, s = C.Counter(f(e) for e in EP), C.Counter()
    for e in EP: s[f(e)] += e["n"]
    print(f"\n{nome}"); [print(f"  {str(c):44} episodi {v:4} ({v / len(EP):4.0%})   passaggi {s[c]:4} ({s[c] / tot:4.0%})") for c, v in n.most_common()]
tab("Quante volte la stessa barca sullo stesso lato", lambda e: "una" if e["n"] == 1 else "2-4" if e["n"] < 5 else "5 o più (giro senza fine)")
tab("Dove", lambda e: NOME[e["leg"]]); tab("Chi guidava al primo passaggio sbagliato", lambda e: CHI[e["chi"]])
dis = lambda e: e["leg"] in (2, 5)
tab("Disimpegno: scesa sotto la boa nei 40 s prima? (m)", lambda e: "boa di bolina" if not dis(e) else "sotto di oltre 3 m" if e["sotto"] > 3 else "mai sotto")
tab("Cedeva o aveva una mossa nei 20 s prima", lambda e: ("disimpegno, " if dis(e) else "bolina, ") + ("si" if e["cede20"] else "no"))
tab("Primo passaggio: distanza dalla boa", lambda e: (lambda d: "sotto 3 m" if d < 3 else "3-8 m" if d < 8 else "8-20 m" if d < 20 else "oltre 20 m")((e["e"][5] ** 2 + e["e"][6] ** 2) ** .5))
print("\nmai finito il lato dopo l'errore:", sum(not e["finito"] for e in EP), "| tempo dal primo errore alla boa girata, mediana", sorted(e["perso"] for e in EP if e["finito"])[sum(e["finito"] for e in EP) // 2])
for e in EP[:int(A[A.index("--casi") + 1]) if "--casi" in A else 0]: print(e["k"], e["i"], NOME[e["leg"]], e["n"], e["e"]); [print("   ", *q) for q in e["p"][-25:]]
