# Criteri della voce 106 (docs/PROPOSTA-VOCE-106.md, scritti prima di misurare).
#   banco: python tests/banco_leggi106.py --banco spenta.txt accesa.txt --t 3     (uscite di tests/banco_tocchi.py con --v106 0,T e 1,T, stessi semi)
#     N2 episodi di tocco separati da più di T + 1 s dal precedente, contati come contatto nuovo (almeno 9 su 10)
#     N3 F7s («struscio») ed episodi a meno di T s dal precedente: contatti in più rispetto alla voce spenta (0)
#   regate: python tests/banco_leggi106.py --regate gioco.txt patch.txt    (uscite di sperimentale/regola-17/misura_r17.py, righe CONT)
#     N5 coppie con due contatti a meno di 10 s nella stessa regata (al massimo 1 ogni 100 regate); N4 si legge con sperimentale/regola-17/leggi.py
import json, sys
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
ok = lambda x: "SÌ" if x else "NO"
def scene(f):
    S = {}
    for r in open(f, encoding="utf-8"):
        k = r.find("SCENA {")
        if k >= 0: s = json.loads(r[k + 6:]); S.setdefault(s["seme"], s)
    return S
if "--banco" in sys.argv:
    i = sys.argv.index("--banco"); A, B = scene(sys.argv[i + 1]), scene(sys.argv[i + 2]); T = float(arg("--t", "3")); semi = sorted(set(A) & set(B))
    print(f"scene a coppie: {len(semi)} (F7 {sum(1 for m in semi if B[m]['fam'] == 'F7')}, F7s {sum(1 for m in semi if B[m]['fam'] == 'F7s')}); T_NUOVO {T} s")
    lontani = [e for m in semi if B[m]["fam"] == "F7" for e in B[m]["ep"][1:] if e["gap"] > T + 1]
    print(f"N2 episodi a più di {T + 1:g} s dal precedente: {len(lontani)}, contati {sum(e['contato'] for e in lontani)} (soglia almeno 9 su 10): {ok(lontani and sum(e['contato'] for e in lontani) >= 0.9 * len(lontani))}"
          f"   (voce spenta: {sum(e['contato'] for m in semi if A[m]['fam'] == 'F7' for e in A[m]['ep'][1:] if e['gap'] > T + 1)})")
    vicini = [e for m in semi if B[m]["fam"] == "F7" for e in B[m]["ep"][1:] if e["gap"] < T]
    strus = [m for m in semi if B[m]["fam"] == "F7s"]; piu = sum(max(0, len(B[m]["cont"]) - len(A[m]["cont"])) for m in strus)
    print(f"N3 struscio (F7s): scene {len(strus)}, con tocchi {sum(1 for m in strus if B[m]['ep'])}, contatti in più {piu}; episodi F7 a meno di {T:g} s dal precedente {len(vicini)}, contati {sum(e['contato'] for e in vicini)}"
          f" (soglia 0): {ok(any(B[m]['ep'] for m in strus) and vicini and piu == 0 and sum(e['contato'] for e in vicini) == 0)}")
    tra = [e for m in semi if B[m]["fam"] == "F7" for e in B[m]["ep"][1:] if T <= e["gap"] <= T + 1]
    print(f"   fra {T:g} e {T + 1:g} s (nessuna soglia): {len(tra)}, contati {sum(e['contato'] for e in tra)}")
    print(f"contatti in tutto: spenta {sum(len(A[m]['cont']) for m in semi)}, accesa {sum(len(B[m]['cont']) for m in semi)}")
if "--regate" in sys.argv:
    i = sys.argv.index("--regate")
    for nome, f in (("gioco", sys.argv[i + 1]), ("patch", sys.argv[i + 2])):
        C = {}; reg = set()
        for r in open(f, encoding="utf-8"):
            if r.startswith("CONT "):
                _, s, k, j = r.split(" ", 3); c = json.loads(j); reg.add((s, k)); C.setdefault((s, k, frozenset((c["gn"], c["on"]))), []).append(c["t"])
            elif r.startswith("{") and '"regate"' in r: pass
        dop = sum(1 for v in C.values() for a, b in zip(sorted(v), sorted(v)[1:]) if b - a < 10)
        n = sum(1 for v in C.values() for _ in v)
        print(f"{nome}: contatti {n}, coppie con due contatti a meno di 10 s: {dop}")
    print("N5 soglia: al massimo 1 ogni 100 regate (le regate stanno nella riga di riepilogo, «regate»; con 450 regate: al massimo 4)")
