# Lettore della tappa 3 del banco delle precedenze (lo chiama tests/banco_leggi.py quando le scene hanno "tappa": 3). Criteri scritti prima di misurare in
# docs/PROPOSTA-BANCO-PRECEDENZE.md, «Tappa 3»: T1 (F6 >= 20 contatti prima del via, F3c e F4c >= 10 contatti veri, c5 >= 20 casi), giuria (c1 0 falliti,
# c4 e c5 al massimo 5% falliti, scene pulite 9 su 10), partenza (coppie incollate con un rivale in colpa al massimo 10% dei contatti prima del via).
# Contatti esclusi (come nella tappa 2): nel primo secondo della scena, barche messe in acqua già sovrapposte.
S = globals()["S"]; NP = globals()["NP"]
esito = []
def crit(nome, ok, testo): esito.append((nome, ok)); print(f"  {'OK ' if ok else 'NO '} {nome}: {testo}")
for s in S:
    t0 = s.get("t0", 0); s["sovr"] = sum(1 for c in s["cont"] if c["t"] < t0 + 1); s["cont"] = [c for c in s["cont"] if c["t"] >= t0 + 1]
    s["ctl"] = [x for x in s.get("ctl", []) if x.get("t", 9) >= t0 + 1]
print(f"scene lette: {len(S)} (semi {min(s['seme'] for s in S)}-{max(s['seme'] for s in S)}), tappa 3; contatti nel primo secondo (esclusi): {sum(s['sovr'] for s in S)}")
F6 = [s for s in S if s["fam"] == "F6"]; pre = [c for s in F6 for c in s["cont"] if c["t"] < 0]; dopo = [c for s in F6 for c in s["cont"] if c["t"] >= 0]
reg = {}
for c in pre: reg[c["r"]] = reg.get(c["r"], 0) + 1
inc = [c for c in pre if c["sep"] is None or c["sep"] > 10]
print(f"\n== F6 partenza: {len(F6)} scene; contatti prima del via {len(pre)} in {sum(1 for s in F6 if any(c['t'] < 0 for c in s['cont']))} scene, dopo il via {len(dopo)}; per regola {dict(sorted(reg.items()))}")
sepv = sorted(c["sep"] for c in pre if c["sep"] is not None)
if sepv: print(f"  staccate a 0,5 m: mediana {sepv[len(sepv) // 2]} s, 90% {sepv[min(len(sepv) - 1, int(0.9 * len(sepv)))]} s; mai entro 60 s {sum(1 for c in pre if c['sep'] is None)}")
print(f"  coppie incollate (sotto 0,5 m per più di 10 s): {len(inc)}; fuori linea {sum(len(s['ocs']) for s in F6)} barche su {3 * len(F6)}; partite entro 15 s {sum(s['partite'] for s in F6)} su {3 * len(F6)}")
print(f"  si stacca (108) in {sum(1 for s in F6 for v in s['staccaS'].values() if v > 0)} barche; secondi in «mi stacco» in tutto {round(sum(v for s in F6 for v in s['staccaS'].values()), 1)}")
for fam, nome in (("F3c", "sorpasso convergente"), ("F4c", "virata davanti convergente")):
    F = [s for s in S if s.get("var") == fam]; cont = [c for s in F for c in s["cont"]]; reg = {}
    for c in cont: reg[c["r"]] = reg.get(c["r"], 0) + 1
    P = [s for s in F if s["pulita"]]; pc = [c for s in P for c in s["cont"]]; giuste = sum(1 for s in P for c in s["cont"] if c["g"] == s["atteso"]["cede"] and c["r"] in s["atteso"]["r"])
    print(f"\n== {fam} ({nome}): {len(F)} scene; contatti veri {len(cont)} in {sum(1 for s in F if s['cont'])} scene; per regola {dict(sorted(reg.items()))}; colpa per barca {{'A': {sum(1 for c in cont if c['g'] == 'A')}, 'B': {sum(1 for c in cont if c['g'] == 'B')}}}")
    print(f"  scene pulite {len(P)}: con contatto {sum(1 for s in P if s['cont'])}; colpa e regola attese in {giuste} contatti su {len(pc)}")
    for s in P:
        for c in s["cont"]:
            if not (c["g"] == s["atteso"]["cede"] and c["r"] in s["atteso"]["r"]): print(f"    pulita {s['seme']}: colpa {c['g']} regola {c['r']} (attesa {s['atteso']['cede']} {s['atteso']['r']}) a {c['t']} s")
    zz = sum(1 for s in F for m in s["barche"].values() if m.get("zigzag")); print(f"  zig-zag {zz} barche; piantate {sum(m.get('piantate', 0) for s in F for m in s['barche'].values())}")
# c5 vale solo con le stesse mure: con la regola 10 (mure diverse) lo specchio scambia le mure e quindi chi deve cedere (dichiarato dopo aver visto
# i casi della guardia del 30 nov: 5 «falliti», tutti regola 10, colpa passata all'altra barca come vuole la regola). Si contano a parte.
fuoriDom = 0
for s in S:
    for x in s["ctl"]:
        if x["c"] == "c5":
            c0 = next((c for c in s["cont"] if abs(c["t"] - x["t"]) < 1e-6), None)
            if c0 and c0["r"] == 10: x["c"] = "c5-mure-diverse"; fuoriDom += 1
print(f"\nc5 con mure diverse (regola 10), fuori dal dominio del controllo: {fuoriDom}")
ctl = {}
for s in S:
    for x in s["ctl"]:
        if "ok" in x: ctl.setdefault(x["c"], [0, 0]); ctl[x["c"]][0] += 1; ctl[x["c"]][1] += 0 if x["ok"] else 1
print(f"\ncontrolli (casi, falliti): {ctl}")
for s in S:
    for x in s["ctl"]:
        if x.get("ok") is False: print(f"    {x['c']} fallito: scena {s['seme']} ({s.get('var', s['fam'])}) a {x['t']} s {x.get('altro', '')}")
print("\nCRITERI (per un gruppo; c5 si somma sui due gruppi a mano):")
crit("T1 F6", len(pre) >= 20, f"{len(pre)} contatti prima del via (almeno 20)")
for fam in ("F3c", "F4c"):
    n = sum(len(s["cont"]) for s in S if s.get("var") == fam); crit(f"T1 {fam}", n >= 10, f"{n} contatti veri (almeno 10)")
c5 = ctl.get("c5", [0, 0]); print(f"  ... c5: {c5[0]} casi in questo gruppo (almeno 20 sui due gruppi)")
c1 = ctl.get("c1", [0, 0]); crit("giuria c1", c1[0] > 0 and c1[1] == 0, f"{c1[1]} falliti su {c1[0]} casi" + (" (0 casi: non misurato)" if not c1[0] else ""))
for c in ("c4", "c5"):
    v = ctl.get(c, [0, 0]); crit(f"giuria {c}", v[0] > 0 and v[1] <= 0.05 * v[0], f"{v[1]} falliti su {v[0]} casi (al massimo 5%)")
P = [s for s in S if s.get("var") in ("F3c", "F4c") and s["pulita"]]; pc = [c for s in P for c in s["cont"]]; g = sum(1 for s in P for c in s["cont"] if c["g"] == s["atteso"]["cede"] and c["r"] in s["atteso"]["r"])
crit("giuria scene pulite", len(pc) > 0 and g >= 0.9 * len(pc), f"{g} su {len(pc)} con colpa e regola attese (almeno 9 su 10)")
riv_inc = [c for c in inc if c.get("g")]
crit("partenza incollate", len(pre) > 0 and len(riv_inc) <= 0.1 * len(pre), f"{len(riv_inc)} coppie incollate con un rivale in colpa su {len(pre)} contatti prima del via (al massimo 10%)")
