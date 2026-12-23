# Voce 218 §9.27: verdetto della conferma del Fiocco, regole (a) (b) (c) scritte prima; le altre guardie si leggono con leggi_218.py. Uso: leggi_conferma.py FILE [--rif srqvck] [--var srqvcka]
import collections as C, json, random, sys
A = sys.argv[1:]; opz = lambda n, d: A[A.index(n) + 1] if n in A else d
RIF, VAR = opz("--rif", "srqvck"), opz("--var", "srqvcka"); G = C.defaultdict(dict)
for l in open(A[0], encoding="utf8"):
    if l.startswith("{"): x = json.loads(l); G[x["var"]][x["seme"], x["tws"]] = x
B, V = G[RIF], G[VAR]; com = sorted(set(B) & set(V)); semi = sorted({k[0] for k in com})
print(f"{len(com)} regate a coppie, {len(semi)} semi, errori {sum(bool(G[v][k]['errori']) for v in (RIF, VAR) for k in com)}"); assert com
riv = lambda c: c[1] and c[2]
def cf(nome, f):
    a, z = C.Counter(), C.Counter()
    for k in com: a[k[0]] += f(B[k]); z[k[0]] += f(V[k])
    sa, sz, rnd, r = sum(a.values()), sum(z.values()), random.Random(218), []
    for _ in range(1000):
        L = [rnd.choice(semi) for _ in semi]; u = sum(a[s] for s in L)
        if u: r.append(100 * (sum(z[s] for s in L) / u - 1))
    r.sort(); d = 100 * (sz / sa - 1) if sa else 0
    print(f"  {nome:40} {sa:8.0f} -> {sz:8.0f} {d:+6.1f}% [{r[int(.025 * len(r))]:+.1f}, {r[int(.975 * len(r))]:+.1f}]"); return sa, sz, d, r[int(.975 * len(r))]
n = lambda f: lambda x: sum(1 for c in x["x"] if c and f(c))
pil = cf("contatti col pilota", n(lambda c: not riv(c))); col = cf("colpe del pilota", lambda x: x["miaColpa"])
dopo = cf("fra rivali dopo i primi 60 s", n(lambda c: riv(c) and c[0] >= 60)); tut = cf("fra rivali in tutto", n(riv))
pd = cf("col pilota dopo i primi 60 s", n(lambda c: not riv(c) and c[0] >= 60))
if all("vic" in x for g in (B, V) for x in g.values()):
    e30 = cf("rivali entro 30 m dal pilota (campioni)", lambda x: x["vic"][1]); e10 = cf("rivali entro 10 m dal pilota (campioni)", lambda x: x["vic"][2]); cf("durata della gara del pilota (campioni)", lambda x: x["vic"][0])
    print(f"  contatti ogni 1000 campioni entro 30 m: {1000 * pd[0] / e30[0]:.2f} -> {1000 * pd[1] / e30[1]:.2f}; entro 10 m: {1000 * pd[0] / e10[0]:.2f} -> {1000 * pd[1] / e10[1]:.2f}")
s1, s2 = 100 * ((209 + pil[1]) / (175 + pil[0]) - 1), 100 * ((109 + col[1]) / (96 + col[0]) - 1)   # conferma fallita, giro 51255702038
for nome, ok, t in (("(a) semi nuovi, pilota e colpe al piu' +10%", pil[2] <= 10 and col[2] <= 10, f"{pil[2]:+.1f}% e {col[2]:+.1f}%"), ("(b) sommando la conferma fallita, al piu' +10%", s1 <= 10 and s2 <= 10, f"{s1:+.1f}% e {s2:+.1f}%"), ("(c) dopo 60 s almeno -40%, fascia del totale sotto zero", dopo[2] <= -40 and tut[3] < 0, f"{dopo[2]:+.1f}%, estremo {tut[3]:+.1f}%")): print("  " + ("PASSA    " if ok else "NON PASSA"), nome, t)
