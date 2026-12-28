# Voce 224: partenze, contatti, scuffie, durate e frasi del Coach nelle regate registrate (prima si lancia conta.py). Solo lettura.
import json, statistics as st, collections, re
import os; DATI = os.path.join(os.environ.get("TMPDIR", "/tmp"), "voce224-regate.json") # fuori dal progetto: i dati delle regate non vanno in git
D = json.load(open(DATI))
def ver(v): return tuple(int(x) for x in re.findall(r"\d+", v))
V = [r for r in D if r["ver"]]
lunghe = [r for r in V if ver(r["ver"]) >= (1,3,31) and r["tmax"] > 0]
def q(xs, p):
    xs = sorted(xs); return xs[min(len(xs)-1, int(p*len(xs)))]
def stampa(nome, L):
    fin = [r for r in L if r["arr"]]
    part = [r["part"] for r in L if r["part"] is not None]
    print(f"\n{nome}: {len(L)} regate, finite {len(fin)}")
    if part: print("  via: mediana %.1f s, quartili %.1f-%.1f; >=3 s: %d/%d; >=5: %d; >=10: %d; >=15: %d; <=2: %d" % (st.median(part), q(part,.25), q(part,.75), sum(p>=3 for p in part), len(part), sum(p>=5 for p in part), sum(p>=10 for p in part), sum(p>=15 for p in part), sum(p<=2 for p in part)))
    print("  con almeno un contatto mio: %d; con almeno uno fra rivali: %d (media %.1f); con scuffia: %d; boa toccata: %d" % (sum(len(r["cont"])>0 for r in L), sum(r["contRiv"]>0 for r in L), st.mean(r["contRiv"] for r in L), sum(r["scuf"]>0 for r in L), sum(r["boaT"]>0 for r in L)))
    print("  rotta aperta (righe A): %d su %d finite" % (sum(len(r["A"])>0 for r in fin), len(fin)))
    print("  posti:", collections.Counter(r["posF"] for r in fin).most_common(8))
    if fin: print("  durata dopo il via (min): mediana %.1f, min %.1f, max %.1f" % (st.median(r["arr"] for r in fin)/60, min(r["arr"] for r in fin)/60, max(r["arr"] for r in fin)/60))
    m = collections.Counter(r["mom"][0][0] for r in fin if r["mom"]); print("  momento decisivo:", dict(m))
stampa("tutte dalla 1.3.31", lunghe)
stampa("dalla 1.4.36 (percorso lungo di oggi)", [r for r in lunghe if ver(r["ver"]) >= (1,4,36)])
stampa("bastone dalla 1.4.36", [r for r in lunghe if ver(r["ver"]) >= (1,4,36) and "bastone" in r["tit"]])
stampa("triangolo dalla 1.4.36", [r for r in lunghe if ver(r["ver"]) >= (1,4,36) and "triangolo" in r["tit"]])
stampa("tornei dalla 1.3.31", [r for r in lunghe if "Torneo" in r["tit"]])
for g in ("Cal", "Luc", "Mas", "?"):
    stampa("giocatore " + g, [r for r in lunghe if r["gioc"].startswith(g)])
# regate per giorno
g = collections.Counter(r["k"][:8] for r in V); print("\ngiorni con regate:", len(g), "regate per giorno:", dict(g))
# frasi del Coach
fr = collections.Counter(); prima = collections.Counter(); n = 0; mai = 0
for r in lunghe:
    A = [a for a in r["A"] if not a.startswith("A - ")]
    if r["A"]:
        n += 1
        if not A: mai += 1
        for i, a in enumerate(A):
            t = a.split(" ")[2]; fr[t] += 1
            if i == 0: prima[t] += 1
print("\nCoach aperto in", n, "regate; frasi:", dict(fr), "prima frase:", dict(prima), "senza frasi", mai)
