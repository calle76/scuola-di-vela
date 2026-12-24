# Voce 218 §9.37, rimedio alla boa di disimpegno (lettera b): verdetto dell'anteprima e della conferma, regole scritte prima. Uso: leggi_dis.py FILE --rif srqvckagi --var srqvckagib --modo anteprima|conferma
# Fasce al 95% ricampionando i semi (1000 volte). «Bloccata» = rivale che resta su un lato di disimpegno (2 o 5) piu' di 120 s.
import collections as C, json, random, sys
A = sys.argv[1:]; opz = lambda n, d: A[A.index(n) + 1] if n in A else d
RIF, VAR, MODO = opz("--rif", "srqvckagi"), opz("--var", "srqvckagib"), opz("--modo", "anteprima"); G = C.defaultdict(dict)
for l in open(A[0], encoding="utf8"):
    if l.startswith("{"): x = json.loads(l); G[x["var"]][x["seme"], x["tws"]] = x
B, V = G[RIF], G[VAR]; com = sorted(set(B) & set(V)); semi = sorted({k[0] for k in com}); assert com
rnd = random.Random(218); L = [[rnd.choice(semi) for _ in semi] for _ in range(1000)]; R = {}
print(f"{VAR} contro {RIF}: {len(com)} regate a coppie, {len(semi)} semi, solo in una {len(set(B) ^ set(V))}, errori {sum(bool(g[k]['errori']) for g in (B, V) for k in com)}")
def lati(x):   # [lato, durata, boe sbagliate sul lato] di ogni rivale
    o = []
    for q in x["lt"]:
        assert q[-1][0] == 99, "manca la riga di chiusura"
        for a, z in zip(q, q[1:]): o.append((a[0], z[1] - a[1], z[2] - a[2]))
    assert sum(w for _, _, w in o) == x["boeMale"], "boe per lato diverse dal contatore del gioco"
    return o
def pct(nome, f, ass=False):
    a, z = C.Counter(), C.Counter()
    for k in com: a[k[0]] += f(B[k]); z[k[0]] += f(V[k])
    sa, sz = sum(a.values()), sum(z.values()); r = sorted(100 * (sum(z[s] for s in q) / u - 1) for q in L if (u := sum(a[s] for s in q))); d = 100 * (sz / sa - 1) if sa else 0
    lo, hi = (r[int(.025 * len(r))], r[int(.975 * len(r))]) if r else (0, 0); print(f"  {nome:44} {sa:9.0f} -> {sz:9.0f} {d:+6.1f}% [{lo:+.1f}, {hi:+.1f}]"); R[nome] = (sa, sz, d, lo, hi)
con = lambda f: lambda x: sum(1 for c in x["x"] if c and f(c)); riv = lambda c: c[1] and c[2]; dis = (2, 5)
pct("boe sbagliate", lambda x: x["boeMale"]); pct("regate con almeno una", lambda x: x["boeMale"] > 0)
pct("sbagliate al disimpegno", lambda x: sum(w for l, _, w in lati(x) if l in dis)); pct("rivali che sbagliano al disimpegno", lambda x: sum(w > 0 for l, _, w in lati(x) if l in dis)); pct("rivali con 5 o piu' sullo stesso lato", lambda x: sum(w >= 5 for _, _, w in lati(x)))
pct("sbagliate alla boa di bolina", lambda x: sum(w for l, _, w in lati(x) if l in (1, 4)))
pct("bloccate al disimpegno oltre 120 s", lambda x: sum(t > 120 for l, t, _ in lati(x) if l in dis)); pct("secondi passati ai lati di disimpegno", lambda x: sum(t for l, t, _ in lati(x) if l in dis))
pct("contatti fra rivali", con(riv)); pct("contatti fra rivali entro 40 m da una boa", con(lambda c: riv(c) and c[0] >= 60 and c[5] <= 40)); pct("contatti col pilota", con(lambda c: not riv(c))); pct("colpe del pilota", lambda x: x["miaColpa"])
pct("zig-zag", lambda x: x["zz"] + x["zzPre"]); pct("scuffie", lambda x: x["sc"]); pct("arrivati", lambda x: x["arr"]); pct("tempo d'arrivo, somma", lambda x: sum(f for f in x["fin"] if f) / max(1, sum(f is not None for f in x["fin"])))
s = lambda n: R[n]; anteprima = MODO == "anteprima"
err = sum(bool(g[k]["errori"]) for g in (B, V) for k in com); attese = 90 if anteprima else 300
def su(n, q, minimo):   # al piu' +q%, e la base deve avere almeno «minimo» casi: zero casi non e' un esito
    return (f"{n} al piu' {q:+g}% (base almeno {minimo})", s(n)[0] >= minimo and s(n)[2] <= q)
bl, d2 = s("bloccate al disimpegno oltre 120 s"), s("sbagliate al disimpegno")
reg = [(f"regate a coppie {attese}, nessuna spaiata, nessun errore", len(com) == attese and not set(B) ^ set(V) and not err), ("base con almeno 100 boe sbagliate, 50 al disimpegno", s("boe sbagliate")[0] >= 100 and d2[0] >= 50),
       ("boe sbagliate almeno -50%, fascia sotto zero", s("boe sbagliate")[2] <= -50 and s("boe sbagliate")[4] < 0), ("al disimpegno almeno -70%", d2[2] <= -70), ("rivali che sbagliano al disimpegno almeno -50%", s("rivali che sbagliano al disimpegno")[2] <= -50),
       ("bloccate non di piu' (base almeno 5)", bl[0] >= 5 and bl[1] <= bl[0]), ("bolina: nessun peggioramento dimostrato, al piu' +50% (base almeno 5)", s("sbagliate alla boa di bolina")[0] >= 5 and s("sbagliate alla boa di bolina")[3] <= 0 and s("sbagliate alla boa di bolina")[2] <= 50),
       su("contatti fra rivali", 5, 50), ("contatti fra rivali entro 40 m da una boa: nessun peggioramento dimostrato", s("contatti fra rivali entro 40 m da una boa")[0] >= 20 and s("contatti fra rivali entro 40 m da una boa")[3] <= 0),
       su("contatti col pilota", 10, 20), su("colpe del pilota", 10, 10), su("zig-zag", 10, 100), ("scuffie al piu' +" + ("5" if anteprima else "10"), s("scuffie")[1] - s("scuffie")[0] <= (5 if anteprima else 10)), ("arrivati non meno di -0,5%", s("arrivati")[0] > 0 and s("arrivati")[2] >= -.5), ("arrivo al piu' +2%", s("tempo d'arrivo, somma")[0] > 0 and s("tempo d'arrivo, somma")[2] <= 2)]
for n, ok in reg: print("  " + ("ok       " if ok else "NON PASSA"), n)
print(MODO.upper(), "PASSA" if all(o for _, o in reg) else "NON PASSA"); sys.exit(not all(o for _, o in reg))
