# Voce 218, oss. 189-190: legge causa_via.py. Uso: leggi_causa.py FILE...   |   leggi_causa.py --uguali CAUSA MISURA (lo strumento non cambia la gara: stessi contatti e stesse penalita' prima del via)
import collections as C, json, statistics as S, sys
A = sys.argv[1:]; L2 = 9.4   # due lunghezze, m
def righe(fs):
    D = {}
    for f in fs:
        for l in open(f, encoding="utf8"):
            if l.startswith("{"): x = json.loads(l); D[x["seme"], x["tws"]] = x
    return D
if A[0] == "--uguali":
    a, b = righe([A[1]]), righe([A[2]]); com = sorted(set(a) & set(b)); pre = lambda x: [q[:4] for q in x["cc"] if q[0] <= 30]
    d = [k for k in com if pre(a[k]) != pre(b[k]) or [t if t is not None and t <= 29 else None for t in a[k]["taglio"]] != [t if t is not None and t <= 29 else None for t in b[k]["taglio"]]]
    print(f"in comune {len(com)}, contatti confrontati {sum(len(pre(a[k])) for k in com)}, diverse {len(d)} {d[:5]}"); sys.exit(bool(d) or not com)
D = righe(A); X = [(k, c) for k, x in sorted(D.items()) for c in x["cv"]]; n = len(X)
print(f"{len(D)} partenze, errori {sum(bool(x['errori']) for x in D.values())}, contatti fra rivali prima del via {n} (contatore del gioco {sum(x['contRivPre'] for x in D.values())})")
def al(c, s):   # la riga piu' vicina a s secondi prima del contatto
    return min(c["s"], key=lambda r: abs(r[0] - s))
def coda(c, f):   # da quanti secondi, senza interruzioni fino al contatto, vale f
    t = 0
    for r in reversed(c["s"]):
        if not f(r): break
        t = r[0]
    return t
q = lambda V: "nessuno" if not V else "/".join(f"{v:.1f}" for v in (S.quantiles(V, n=4, method="inclusive") if len(V) > 1 else V * 3))
fase = lambda t: "prima di -60" if t < -60 else "-60/-15" if t < -15 else "-15/0"
for F in ("prima di -60", "-60/-15", "-15/0", None):
    Y = [c for _, c in X if F is None or fase(c["t"]) == F]
    if not Y: continue
    print(f"\n== {F or 'TUTTI'}: {len(Y)} | regole {C.Counter(c['r'] for c in Y).most_common(6)}")
    print("  il colpevole cede proprio a quella da (s, quartili)", q([coda(c, lambda r: r[5] == 1) for c in Y]), "| rotta d'urto dritta (<2 lunghezze, <15 s) da", q([coda(c, lambda r: r[21] <= 15 and r[22] < L2) for c in Y]))
    for s in (10, 5, 2): print(f"  {s} s prima: colpevole cede a", dict(C.Counter({0: "nessuno", 1: "quella", 2: "un'altra"}[al(c, s)[5]] for c in Y)), "| l'altra cede a", dict(C.Counter({0: "nessuno", 1: "il colpevole", 2: "un'altra"}[al(c, s)[14]] for c in Y)))
    print("  5 s prima, stato (attesa = vele mollate; guida nuova o vecchia) colpevole / altra", C.Counter((al(c, 5)[1] + ("+ferma" if al(c, 5)[2] else "") + (" N" if al(c, 5)[4] else " v"), al(c, 5)[11] + ("+ferma" if al(c, 5)[12] else "")) for c in Y).most_common(8))
    cm = lambda c, i: len({r[i] for r in c["s"] if r[0] <= 10}) > 1
    print("  cambio di mure negli ultimi 10 s: colpevole", sum(cm(c, 7) for c in Y), "altra", sum(cm(c, 16) for c in Y), "| stesse mure al contatto", sum(c["s"][-1][7] == c["s"][-1][16] for c in Y), "| penalita' o stacco: colpevole", sum(bool(al(c, 5)[9] or al(c, 5)[10]) for c in Y), "altra", sum(bool(al(c, 5)[18] or al(c, 5)[19]) for c in Y))
    print("  velocita' al contatto, m/s: colpevole", q([c["s"][-1][6] for c in Y]), "altra", q([c["s"][-1][15] for c in Y]), "| distanza 10 s prima", q([al(c, 10)[20] for c in Y]))
    # una causa sola per contatto, nell'ordine
    def causa(c):
        r = al(c, 5); g = coda(c, lambda r: r[5] == 1)
        if r[9] or r[10] or r[18] or r[19]: return "penalita' o stacco in corso"
        if cm(c, 7): return "il colpevole ha cambiato mure"
        if cm(c, 16): return "l'altra ha cambiato mure"
        if r[2]: return "colpevole in attesa, vele mollate"
        if g >= 5: return "cedeva a quella da 5 s o piu'"
        return "cedeva a un'altra" if r[5] == 2 else "non cedeva a nessuno"
    print("  CAUSA (la prima che vale):", C.Counter(causa(c) for c in Y).most_common())
R = [(k, i, t, z, c) for k, x in D.items() for i, (t, (z, c)) in enumerate(zip(x["taglio"], x["rt"]))]; tardi = [r for r in R if r[2] is None or r[2] > 30]
print(f"\n== PARTENZE: {len(R)} rivali; entro 15 s {sum(r[2] is not None and r[2] <= 15 for r in R) / len(R):.1%}, oltre 30 s {len(tardi) / len(R):.1%} ({len(tardi)}), mai entro 90 s {sum(r[2] is None for r in R)}")
for w in sorted({k[1] for k in D}): Y = [r for r in R if r[0][1] == w]; print(f"  {w} nodi: oltre 30 s {sum(r[2] is None or r[2] > 30 for r in Y) / len(Y):.1%}")
for nome, Y in (("in orario (entro 15 s)", [r for r in R if r[2] is not None and r[2] <= 15]), ("oltre 30 s", tardi)):
    Y = [r for r in Y if r[3]]
    if not Y: continue
    print(f"  {nome}: {len(Y)} | allo zero: metri dietro la linea {q([r[3][1] for r in Y])}, m/s {q([r[3][2] for r in Y])}, lanciate {sum(r[3][4] is not None for r in Y) / len(Y):.0%} a {q([-r[3][4] for r in Y if r[3][4] is not None])} s dal via; rinvii {S.mean(r[3][5] for r in Y):.1f}; tornate al ritrovo {sum(r[3][6] > 0 for r in Y) / len(Y):.0%}; con debito {sum(r[3][7] > 0 for r in Y) / len(Y):.0%}; anticipate {sum(r[3][8] for r in Y) / len(Y):.0%}")
    print("    stato allo zero", C.Counter(r[3][3] for r in Y).most_common(6))
T = C.Counter(); P = C.Counter()
for r in tardi:
    for k, v in r[4].items(): T[k] += v
    if r[4]: P[max(r[4], key=r[4].get)] += 1
tot = sum(T.values()) or 1
print("  oltre 30 s, dove va il tempo dal via al taglio:", ", ".join(f"{k} {v / tot:.0%}" for k, v in T.most_common())); print("  oltre 30 s, voce piu' lunga per barca:", P.most_common())
