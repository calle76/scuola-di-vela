# Voce 219 §29 (T4): 24 barche, gioco contro patch, a coppie (stesso seme e vento). Uso: leggi_t4.py gioco.txt patch.txt [--da N --a N]
# Soglie scritte prima (§29 e 29 bis): contatti fra rivali <= +10%; boe sbagliate e scuffie <= +10% o +8 casi (il piu' largo); arrivati >= -1%; tempo mediano entro 1%; almeno 20 regate diverse.
# Scuffie = sc (tutta la prova); scPre a parte. Fascia al 95%: 2000 ricampionamenti dei semi.
import json, random, statistics as st, sys
def L(f):
    d = {}
    for l in open(f, encoding="utf8"):
        if l.startswith("{"): x = json.loads(l); x.pop("msPasso", None); d[x["seme"], x["tws"]] = x
    return d
A, B = L(sys.argv[1]), L(sys.argv[2]); K = sorted(set(A) & set(B)); semi = sorted({k[0] for k in K}); venti = sorted({k[1] for k in K})
div = sum(A[k] != B[k] for k in K); print(f"regate {len(A)} / {len(B)}, a coppie {len(K)}, diverse {div}; varianti {sorted({x['var'] for x in [*A.values(), *B.values()]})}; errori di pagina {sum(bool(x['errori']) for x in [*A.values(), *B.values()])}")
val = {"contatti fra rivali": lambda x: x["contRiv"], "  prima del via": lambda x: x["contRivPre"], "contatti in tutto": lambda x: x["cont"], "boe sbagliate": lambda x: x["boeMale"], "scuffie": lambda x: x["sc"], "  prima del via (scuffie)": lambda x: x["scPre"], "arrivati": lambda x: x["arr"], "secondi con l'aiuto": lambda x: x["t216"]}
rnd = random.Random(219); tot = {}
for n, f in val.items():
    a, b = sum(f(A[k]) for k in K), sum(f(B[k]) for k in K); tot[n] = a, b; r = []
    pa, pb = ({s: sum(f(D[k]) for k in K if k[0] == s) for s in semi} for D in (A, B))
    for _ in range(2000):
        q = [rnd.choice(semi) for _ in semi]; u = sum(pa[s] for s in q)
        if u: r.append(100 * (sum(pb[s] for s in q) / u - 1))
    r.sort(); fa = f"[{r[int(.025 * len(r))]:+.1f}, {r[int(.975 * len(r))]:+.1f}]" if r else ""
    print(f"  {n:26} {a:7} / {b:7}  {100 * (b / a - 1) if a else 0:+.1f}% {fa}   " + "  ".join(f"{w}: {sum(f(A[k]) for k in K if k[1] == w)}/{sum(f(B[k]) for k in K if k[1] == w)}" for w in venti))
R = [(k[1], b / a) for k in K for a, b in zip(A[k]["fin"], B[k]["fin"]) if a and b]; t = 100 * (st.median(r for _, r in R) - 1)
print(f"  tempo d'arrivo, mediana {t:+.2f}% ({len(R)} rivali)   " + "  ".join(f"{w}: {100 * (st.median(r for v, r in R if v == w) - 1):+.2f}%" for w in venti))
def e(n, ok): print(f"  {'passa    ' if ok else 'NON PASSA'} {n}"); return ok
su = lambda n: tot[n][1] - tot[n][0]
ok = [e("almeno 20 regate diverse", div >= 20), e("contatti fra rivali <= +10%", su("contatti fra rivali") <= .1 * tot["contatti fra rivali"][0]), e("boe", su("boe sbagliate") <= max(8, .1 * tot["boe sbagliate"][0])), e("scuffie", su("scuffie") <= max(8, .1 * tot["scuffie"][0])), e("arrivati >= -1%", su("arrivati") >= -.01 * tot["arrivati"][0]), e("tempo entro 1%", abs(t) <= 1)]
print("ESITO:", "PASSA" if all(ok) else "NON PASSA")
