# Criteri Z0-Z5 della voce 104 (docs/PROPOSTA-VOCE-104.md, scritti prima di misurare): confronto a coppie, stessi semi, fra lo spento
# (tests/banco_precedenze.py --v104 0,0) e una variante (--v104 M,T). Z3 (contatti per famiglia) si legge con tests/banco_voce105.py sugli stessi file;
# Z6-Z7 con sperimentale/regola-17/leggi.py; Z8 coi collaudi. Stampa anche i motivi dei cambi di idea (passo 0) delle barche a zig-zag.
# Uso: python tests/banco_leggi104.py t1_spenta.txt t1_variante.txt t2_spenta.txt t2_variante.txt
import json, sys
from collections import Counter
def leggi(f):
    S = {}
    for r in open(f, encoding="utf-8"):
        k = r.find("SCENA {")
        if k >= 0: s = json.loads(r[k + 6:]); S.setdefault(s["seme"], s)
    return S
med = lambda v: round(sorted(v)[len(v) // 2], 2) if v else None
ok = lambda x: "SÌ" if x else "NO"
alt = lambda x: "B" if x == "A" else "A"
A1, B1, A2, B2 = (leggi(f) for f in sys.argv[1:5])
s1 = sorted(set(A1) & set(B1)); s2 = sorted(set(A2) & set(B2))
print(f"scene a coppie: tappa 1 {len(s1)}, tappa 2 {len(s2)}")
barche1 = lambda S, m: [(x, S[m][x]) for x in "AB"]
barche2 = lambda S, m: list(S[m]["barche"].items())
def zz(S, semi, fam, fb): return [(m, k) for m in semi if S[m]["fam"] == fam for k, b in fb(S, m) if b["zigzag"]]
z0 = zz(A1, s1, "F2", barche1)
print(f"Z0 zig-zag in F2 nel gioco com'è: {len(z0)} barche (almeno 100 perché la misura valga): {ok(len(z0) >= 100)}")
z1 = zz(B1, s1, "F2", barche1)
print(f"Z1 zig-zag in F2: {len(z0)} -> {len(z1)} (al massimo un quarto, {len(z0) / 4:.0f}): {ok(len(z1) <= len(z0) / 4)}")
for fam in ("F3", "G3"):
    a, b = zz(A2, s2, fam, barche2), zz(B2, s2, fam, barche2)
    print(f"Z2 zig-zag in {fam}: {len(a)} -> {len(b)} (al massimo la metà): {ok(len(b) <= len(a) / 2)}")
def perso(S):
    return [S[m][x]["perso"] for m in s1 if S[m]["fam"] == "F2" for x in "AB" if S[m][x]["cede"] and S[m][x]["perso"] is not None]
pa, pb = perso(A1), perso(B1)
print(f"Z4 tempo perso da chi cede in F2, mediana: {med(pa)} -> {med(pb)} s (non di più): {ok(pa and pb and med(pb) <= med(pa))}")
for fam in ("F1", "F2"):
    def ced(S):
        Q = [m for m in s1 if S[m]["fam"] == fam and S[m]["ha0"]]
        return sum(1 for m in Q if S[m][alt(S[m]["ha0"])]["cede"]), len(Q)
    (ca, na), (cb, nb) = ced(A1), ced(B1)
    pa_, pb_ = 100 * ca / max(na, 1), 100 * cb / max(nb, 1)
    print(f"Z5 {fam} chi doveva cedere ha ceduto: {ca}/{na} ({pa_:.1f}%) -> {cb}/{nb} ({pb_:.1f}%) (al massimo 2 punti in meno): {ok(pb_ >= pa_ - 2)}")
# passo 0: perché cambiano idea le barche a zig-zag (nel gioco com'è e nella variante)
for nome, S, semi, fb, Z in (("tappa 1 com'è", A1, s1, barche1, z0), ("tappa 1 variante", B1, s1, barche1, z1)):
    c = Counter(mo for m, k in Z for t, chi, mo in S[m].get("mot", []) if chi == k)
    print(f"motivi dei cambi di idea delle barche a zig-zag, {nome}: {dict(c.most_common())}")
Zt2 = [(m, k) for fam in ("F3", "G3") for m, k in zz(A2, s2, fam, barche2)]
print(f"motivi, tappa 2 com'è (F3, G3): {dict(Counter(mo for m, k in Zt2 for t, chi, mo in A2[m].get('mot', []) if chi == k).most_common())}")
if not any(A1[m].get("mot") for m in s1): print("ATTENZIONE: nessun motivo registrato nella tappa 1 (la patch non era applicata?)")
