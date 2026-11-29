# Criteri della voce 106 (docs/PROPOSTA-VOCE-106.md, scritti prima di misurare).
#   banco: python tests/banco_leggi106.py --banco spenta.txt accesa.txt     (uscite di tests/banco_tocchi.py con --v106 0 e 1,0.5, stessi semi)
#     N2 episodi di tocco dopo uno stacco (scafi ad almeno 0,5 m), contati come contatto nuovo (almeno 9 su 10)
#     N3 episodi senza stacco e F7s («struscio») senza stacchi: contatti in più (0)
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
if "--banco" in sys.argv:  # dal 29 nov (modello D_STACCO): N2 episodi dopo uno «stacco» (scafi ad almeno 0,5 m) contati; N3 episodi senza stacco e struscio: nessun contatto in più
    i = sys.argv.index("--banco"); A, B = scene(sys.argv[i + 1]), scene(sys.argv[i + 2]); semi = sorted(set(A) & set(B))
    print(f"scene a coppie: {len(semi)} (F7 {sum(1 for m in semi if B[m]['fam'] == 'F7')}, F7s {sum(1 for m in semi if B[m]['fam'] == 'F7s')})")
    st = [e for m in semi for e in B[m]["ep"][1:] if e["stacco"]]; ns = [e for m in semi for e in B[m]["ep"][1:] if not e["stacco"]]
    print(f"N2 episodi dopo uno stacco: {len(st)}, contati {sum(e['contato'] for e in st)} (soglia almeno 9 su 10): {ok(st and sum(e['contato'] for e in st) >= 0.9 * len(st))}")
    strus = [m for m in semi if B[m]["fam"] == "F7s"]; piu = sum(max(0, len(B[m]["cont"]) - len(A[m]["cont"])) for m in strus if not any(e["stacco"] for e in B[m]["ep"]))
    print(f"N3 episodi senza stacco: {len(ns)}, contati {sum(e['contato'] for e in ns)}; F7s senza stacchi: {sum(1 for m in strus if not any(e['stacco'] for e in B[m]['ep']))} scene, contatti in più {piu} (soglia 0): {ok(ns and sum(e['contato'] for e in ns) == 0 and piu == 0)}")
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
