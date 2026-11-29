# Criteri K1-K7 della voce 105 (docs/PROPOSTA-VOCE-105.md, scritti prima di misurare): confronto a coppie, stessi semi, fra il gioco com'è (gioco.txt del
# giro «Misura») e la patch (patch.txt). Legge le righe «SCENA {json}» di tests/banco_precedenze.py, tappa 1 e tappa 2 (anche insieme). Contatti del primo
# secondo esclusi come in banco_leggi2.py (barche messe in acqua sovrapposte). K5 per F5 (casi noti alla boa) si legge con banco_leggi.py sui due file.
# Uso: python tests/banco_voce105.py gioco.txt patch.txt [altri file, a coppie gioco patch]
import json, sys
def leggi(f):
    S = {}
    for r in open(f, encoding="utf-8"):
        k = r.find("SCENA {")
        if k >= 0: s = json.loads(r[k + 6:]); S.setdefault(s["seme"], s)
    return S
G, P = {}, {}
for i in range(1, len(sys.argv), 2): G.update(leggi(sys.argv[i])); P.update(leggi(sys.argv[i + 1]))
semi = sorted(set(G) & set(P)); print(f"scene a coppie: {len(semi)} (solo nel gioco {len(set(G) - set(P))}, solo nella patch {len(set(P) - set(G))})")
cont = lambda s: [c for c in s["cont"] if c["t"] >= 1 or s.get("tappa") != 2]  # il primo secondo si toglie solo nella tappa 2, come nei lettori
def conta(S, fam, filtro=lambda s, c: True): return sum(1 for m in semi if S[m]["fam"] == fam for c in cont(S[m]) if filtro(S[m], c))
pc = lambda a, b: f"{100 * (b - a) / a:+.0f}%" if a else ("+0%" if b == 0 else "da 0")
ok = lambda x: "SÌ" if x else "NO"
fams = sorted({G[m]["fam"] for m in semi})
print("\ncontatti per famiglia (gioco -> patch):", ", ".join(f"{f} {conta(G, f)} -> {conta(P, f)}" for f in fams))
if "G2" in fams:
    a, b = conta(P, "G2"), conta(P, "G2", lambda s, c: c["g"] == "G" and c["r"] == 10); a0, b0 = conta(G, "G2"), conta(G, "G2", lambda s, c: c["g"] == "G" and c["r"] == 10)
    print(f"K1 G2 (tu non cedi), colpa a te per la 10: gioco {b0} su {a0}, patch {b} su {a} (soglia almeno 9 su 10): {ok(a > 0 and b >= 0.9 * a)}")
if "F1" in fams:
    r0, r1 = conta(G, "F1", lambda s, c: c["r"] == 16), conta(P, "F1", lambda s, c: c["r"] == 16)
    print(f"K2 F1 fra rivali, contatti con la 16: {r0} -> {r1} (soglia almeno 3 su 4 in meno): {ok(r0 > 0 and r1 <= 0.25 * r0)}" + ("  (0 nel gioco: non conta)" if r0 == 0 else ""))
    t0, t1 = conta(G, "F1"), conta(P, "F1"); print(f"K3 F1 contatti in tutto: {t0} -> {t1} (soglia non di più): {ok(t1 <= t0)}")
if "G1" in fams:
    t1 = conta(P, "G1"); print(f"K4 G1 (tu mure a dritta tieni la rotta): contatti {conta(G, 'G1')} -> {t1} (soglia al massimo 2): {ok(t1 <= 2)}")
k5 = [f for f in ("F2", "F3", "F4", "G3", "F5") if f in fams]
if k5: print("K5 contatti (soglia non più del 20% peggio): " + ", ".join(f"{f} {conta(G, f)} -> {conta(P, f)} ({pc(conta(G, f), conta(P, f))}) {ok(conta(P, f) <= 1.2 * conta(G, f) or conta(P, f) - conta(G, f) <= 1)}" for f in k5) + "   (con 0-1 contatti nel gioco conta la differenza: al massimo 1 in più)")
def ctl(S, c):
    L = [x for m in semi for x in S[m]["ctl"] if x["c"] == c and x.get("caso", True)]; return len(L), sum(1 for x in L if not x["ok"]), sum(1 for x in L if not x["ok"] and x.get("sem") == "rosso")
if any(G[m].get("tappa") == 2 for m in semi):
    n, f, fr = ctl(P, "c2s"); n0, f0, fr0 = ctl(G, "c2s")
    print(f"K6 semaforo c2s: gioco {n0} casi, {fr0} col rosso e la colpa al rivale; patch {n} casi, {fr} (soglia 0; con 0 casi non conta): {ok(n > 0 and fr == 0)}")
for c in ("c2", "c4"):
    n0, f0, _ = ctl(G, c); n, f, _ = ctl(P, c)
    print(f"K7 {c}: gioco {n0} casi {f0} falliti; patch {n} casi {f} falliti (soglia {'nessuno' if c == 'c2' else 'al massimo 1%'}): {ok(n > 0 and (f == 0 if c == 'c2' else f <= 0.01 * n))}")
cam = [m for m in semi if [(c.get("i"), c.get("j"), c["g"], c["r"]) for c in cont(G[m])] != [(c.get("i"), c.get("j"), c["g"], c["r"]) for c in cont(P[m])]]
print(f"\nscene con contatti diversi fra gioco e patch: {len(cam)}; prime: {cam[:15]}")
