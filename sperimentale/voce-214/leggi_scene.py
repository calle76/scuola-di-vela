# Voce 214: lettore delle scene di scene_214.py. Uso: python3 leggi_scene.py file.jsonl
import json, sys, collections
X = [json.loads(l) for l in open(sys.argv[1]) if l.startswith("{")]
print(f"scene {len(X)}, con errori di pagina {sum(bool(x['errori']) for x in X)}")
for sc in (3, 4, 5):
    for k in sorted({x["caso"] for x in X}):
        V = [x for x in X if x["scena"] == sc and x["caso"] == k]
        if not V: continue
        cont = collections.Counter((tuple(sorted(c["i"])), c["colpa"]) for x in V for c in x["cont"])
        r = f"scena {sc} {k}: {len(V)} scene | con contatti {sum(bool(x['cont']) for x in V)} ({dict(cont)}) | B dietro ad A al momento piu' vicino {sum(bool(x['dietro']) for x in V)} | minimo A-B fra i centri mediano {sorted(x['minAB'] for x in V)[len(V) // 2]:.1f} m"
        r += " | B attraversa la rotta di A: " + str(dict(collections.Counter(x["passa"].get("A", "mai") for x in V)))
        if sc >= 4: r += ", di C: " + str(dict(collections.Counter(x["passa"].get("C", "mai") for x in V)))
        r += f" | A poggia oltre 5 gradi {sum(x['poggiaA'] > 5 for x in V)} (max {max(x['poggiaA'] for x in V):.0f})"
        if sc >= 4: r += f" | B dietro a C {sum(bool(x['dietroC']) for x in V)} | minimo A-C mediano {sorted(x['minAC'] for x in V)[len(V) // 2]:.1f} m, il piu' piccolo {min(x['minAC'] for x in V):.1f}"
        r += f" | B frena in media {sum(x['frB'] for x in V) / len(V):.1f} s; scelte della guida nuova {sum(x["n214"] for x in V)}, tutte vietate {sum(x.get("n214v", 0) for x in V)}"
        print(r)
