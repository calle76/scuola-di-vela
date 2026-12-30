# Legge le uscite di gioca_vero.py e conta (voce 224, docs/PROPOSTA-SCELTE-IN-STAGIONE.md): scelte a stagione, stagioni vuote, proposte nella stessa tappa, seguiti della sfida, errori, ricariche, pixel.
# Uso: python conta_scelte.py file...
import collections, json, re, sys
E = []; att = 0
for f in sys.argv[1:]:
    t = open(f, encoding="utf8").read(); att += len(re.findall(r"(?m)^@@@ \d", t)); E += [json.loads(x) for x in re.findall(r"(?m)^ESITO (\{.*\})$", t)]
st = sum(e["stagioni"] for e in E); C = collections.Counter(q[1][:-2] for e in E for q in e["scelte"]); per = [collections.Counter(q[0] for q in e["scelte"]) for e in E]
vuote = sum(not p[k] for e, p in zip(E, per) for k in range(1, e["stagioni"] + 1)); vf = collections.Counter(k for e, p in zip(E, per) for k in range(1, e["stagioni"] + 1) if not p[k])
tappe = collections.Counter((i, q[0], q[2]) for i, e in enumerate(E) for q in e["scelte"] if q[2] >= 0 and q[1][:-2] in ("nuo", "sf", "fio", "cmp")); K = [c for e in E for c in e["conti"]]; S = [c for c in K if c.get("ok") is not None]
print(f"carriere {len(E)} su {att} cominciate, stagioni {st}, regate {sum(e['regate'] for e in E)}, finestre {sum(e['finestre'] for e in E)}, ricariche {sum(e['ricaricate'] for e in E)} (diverse {sum(len(e['ricarica_diversa']) for e in E)}), errori {sum(len(e['errori']) for e in E)}, bloccate {sum(len(e['bloccate']) for e in E)}")
print(f"C1 scelte a stagione {sum(C.values()) / max(1, st):.2f} {dict(C)}"); print(f"C2 stagioni senza scelte {vuote} su {st}, per anno {dict(sorted(vf.items()))}"); print(f"C3 proposte nella stessa tappa, al massimo {max(tappe.values(), default=0)} su {len(tappe)} tappe con una proposta")
print(f"C4 sfide proposte {len(K)}, corse {len(S)}, vinte {sum(c['ok'] for c in S)}; il Faro lo sa {sum(c['sa'] for c in S)}; Fiocco deciso {sum(c.get('off', 0) for c in S)}, chiesto {sum('fio' in c for c in S)}, tutti almeno una tappa dopo {all(c['q'] > c['j'] for c in S if c.get('off'))}; un altro ai migliori {sum(c.get('altro', 0) for c in S)} su {sum('altro' in c for c in S)}")
M = [m for e in E for m in e.get("migliori", {}).values()]; Q = [q for e in E for q in e.get("campo", []) if q[0] is not None]; dopo = [(min(q[2] for q in e["scelte"] if q[0] == a and q[1][:-2] == "fio"), min(q[2] for q in e["scelte"] if q[0] == a and q[1][:-2] == "sf")) for e in E for a in {q[0] for q in e["scelte"] if q[1][:-2] == "fio"}]
if M: print(f"P1 migliori {len(M)}, dopo la tappa {dict(collections.Counter(m[0] for m in M))}, tocca a te {sum(m[1] for m in M)}, va chi deve {sum(m[2] > 0 for m in M)} (un altro al posto tuo {sum(m[2] == 2 for m in M)}); P5 Fiocco dopo la sfida, in tappe {dict(collections.Counter(a - b for a, b in dopo))}; campo provato {len(Q)}, lato giusto {sum(a == b for a, b in Q)}")
print("C9 eccesso massimo " + str(max(e["eccesso"] for e in E)) + " px " + str([(e["eccesso"], e["eccesso_dove"][:70]) for e in E if e["eccesso"] > 0]))
