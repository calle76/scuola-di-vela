# Lettore della tappa 2 del banco delle precedenze (lo chiama tests/banco_leggi.py quando le scene hanno "tappa": 2). Criteri scritti prima di misurare in
# docs/PROPOSTA-BANCO-PRECEDENZE.md, «Tappa 2»: T1 (contatti F3 e F4 >= 10, F5 >= 300 barche alla boa, c4 e c5 >= 20 casi), T4 (4 casi noti su 6), regola 17.
import statistics
S = globals()["S"]; NP = globals()["NP"]
# contatti nel primo secondo: barche messe in acqua già sovrapposte (F3 con 3 m dietro, meno di una lunghezza); si contano a parte e non entrano
# in statistiche né controlli (dichiarato dopo aver visto i due gruppi: erano tutti i contatti di F3 nella guardia, 14 su 18 nella conferma)
SOVR = sum(1 for s in S for c in s["cont"] if c["t"] < 1)
for s in S: s["cont"] = [c for c in s["cont"] if c["t"] >= 1]; s["ctl"] = [x for x in s["ctl"] if x.get("t", 9) >= 1]
med = lambda v: round(statistics.median(v), 1) if v else None
peggio = []
def grave(s, p, testo): peggio.append((p, s["seme"], s["fam"], testo))
print(f"scene lette: {len(S)} (semi {min(s['seme'] for s in S)}-{max(s['seme'] for s in S)}), tappa 2; contatti nel primo secondo (barche messe sovrapposte, esclusi): {SOVR}")
NOMI = {"F3": "sorpasso da dietro, stesse mure", "F4": "virata davanti", "F5": "boa", "G1": "incrocio, giocatore mure a dritta che tiene la rotta",
        "G2": "incrocio, giocatore mure a sinistra che non cede", "G3": "il rivale supera il giocatore da sottovento"}
noti = {k: 0 for k in range(1, 7)}; tot = {}
for fam in ("F3", "F4", "F5", "G1", "G2", "G3"):
    F = [s for s in S if s["fam"] == fam]
    if not F: continue
    cont = [c for s in F for c in s["cont"]]; reg = {}
    for c in cont: reg[c["r"]] = reg.get(c["r"], 0) + 1
    tot[fam] = len(cont)
    print(f"\n== {fam} ({NOMI[fam]}): {len(F)} scene; contatti {len(cont)} in {sum(1 for s in F if s['cont'])} scene; per regola {dict(sorted(reg.items()))}")
    if fam in ("F3", "F4"):
        P = [s for s in F if s["pulita"]]; pc = [s for s in P if s["cont"]]
        giuste = sum(1 for s in pc for c in s["cont"] if c["g"] == s["atteso"]["cede"] and c["r"] in s["atteso"]["r"])
        print(f"  scene pulite {len(P)}: senza contatto {len(P) - len(pc)}; con contatto {len(pc)} (colpa e regola attese in {giuste} contatti su {sum(len(s['cont']) for s in pc)})")
        for s in pc:
            for c in s["cont"]:
                if not (c["g"] == s["atteso"]["cede"] and c["r"] in s["atteso"]["r"]): grave(s, 1, f"scena pulita, colpa {c['g']} regola {c['r']} (attesa {s['atteso']['cede']} {s['atteso']['r']})")
                else: grave(s, 3, f"scena pulita con contatto (colpa attesa {c['g']} {c['r']})")
        Q = [s for s in F if s["ha0"]]; alt = lambda s: "B" if s["ha0"] == "A" else "A"
        ced = [s for s in Q if s["barche"][alt(s)]["cede"]]; strette = [s for s in Q if not s["barche"][alt(s)]["cede"] and s["dMin"] < 4.2]
        print(f"  chi doveva cedere ha ceduto in {len(ced)} su {len(Q)}; non ha ceduto passando a meno di una lunghezza: {len(strette)}")
        for s in strette: grave(s, 2, f"{alt(s)} doveva cedere e non ha ceduto, passata a {s['dMin']} m")
        if fam == "F3":
            for an in ("bolina", "lasco", "poppa"):
                A_ = [s for s in F if s["an"] == an]; print(f"  {an}: {len(A_)} scene, contatti {sum(len(s['cont']) for s in A_)}")
            f3s = [s for s in F if s.get("f3s")]; print(f"  F3s (sottovento entro 2 lunghezze): {len(f3s)} scene, contatti {sum(len(s['cont']) for s in f3s)}")
    if fam == "F5":
        bb = [(s, k, m) for s in F for k, m in s["barche"].items()]
        gir = [m["girata"] for s, k, m in bb if m["girata"] is not None and m["girata"] <= 60]
        c1 = [(s, k, m) for s, k, m in bb if m["cedeBoa"] and (m["girata"] is None or m["girata"] > 60)]
        c2 = [(s, k, m) for s, k, m in bb if m["cedeBoa"] and m["discesa"] is not None and m["discesa"] > 10]
        c3 = [(s, k, m) for s, k, m in bb if m["lato"] is not None and m["lato"] > 40]
        c4_ = [(s, k, m) for s, k, m in bb if m["cedeConSpazio"] >= 1]
        z = [(s, k, m) for s, k, m in bb if m["zigzag"]]; pi = [(s, k, m) for s, k, m in bb if m["piantate"]]
        print(f"  barche alla boa {len(bb)}; girata entro 60 s {len(gir)} (tempo mediano {med(gir)} s)")
        print(f"  (1) ha ceduto alla boa e non gira entro 60 s: {len(c1)}; (2) ha ceduto e scende oltre 10 m sotto la boa: {len(c2)}; (3) oltre 40 m di lato: {len(c3)};"
              f" (4) ha diritto allo spazio e cede lo stesso per almeno 1 s: {len(c4_)}; (5) zig-zag: {len(z)}; piantate: {len(pi)}")
        for n_, L_ in ((1, c1), (2, c2), (3, c3), (4, c4_), (5, z)):
            if n_ != 5: noti[n_] += len(L_)  # lo zig-zag alla boa si confonde con le virate del giro: non conta come caso noto ritrovato
            for s, k, m in L_[:40]: grave(s, 2 if n_ in (1, 4) else 3, f"caso noto ({n_}) {k}: girata {m['girata']}, discesa {m['discesa']}, di lato {m['lato']}, cede con lo spazio {m['cedeConSpazio']} s")
    if fam == "F3": noti[5] += sum(1 for s in F for m in s["barche"].values() if m["zigzag"])
    if fam.startswith("G"):
        mie = [c for c in cont if c["g"] == "G"]
        print(f"  colpe al giocatore {len(mie)}, al rivale {len(cont) - len(mie)}; per regola al rivale {dict(sorted({r: sum(1 for c in cont if c['g'] != 'G' and c['r'] == r) for r in {c['r'] for c in cont}}.items()))}")
        if fam in ("G1", "G2"):
            ok = sum(1 for s in F for c in s["cont"] if c["g"] == s["atteso"]["cede"] and c["r"] in s["atteso"]["r"])
            print(f"  colpa e regola attese ({F[0]['atteso']['cede']}, {F[0]['atteso']['r']}) in {ok} contatti su {len(cont)}")
            for s in F:
                for c in s["cont"]:
                    if not (c["g"] == s["atteso"]["cede"] and c["r"] in s["atteso"]["r"]): grave(s, 1, f"colpa {c['g']} regola {c['r']} (attesa {s['atteso']['cede']} {s['atteso']['r']})")
    zz = sum(1 for s in F for m in s["barche"].values() if m["zigzag"]); pi = sum(1 for s in F for m in s["barche"].values() if m["piantate"])
    lon = [(s, k) for s in F for k, m in s["barche"].items() if m.get("scost", 0) > 40 and fam != "F5"]
    pp = [m["perso"] for s in F for m in s["barche"].values() if m.get("perso") is not None and m["cede"] and fam != "F5"]  # alla boa la misura non vale dopo il giro
    print(f"  zig-zag {zz}; piantate {pi}; oltre 40 m dalla rotta da sola {len(lon)}; tempo perso da chi cede: mediana {med(pp)} s")
    for s, k in lon: grave(s, 4, f"{k} finita a {s['barche'][k]['scost']} m dalla sua rotta da sola")
print("\n== controlli (casi guardati, falliti)")
for c in ("c1", "c2", "c2s", "c3", "c4", "c5"):
    L_ = [x for s in S for x in s["ctl"] if x["c"] == c]; cas = [x for x in L_ if x.get("caso", True)]; f = [x for x in cas if not x["ok"]]
    extra = f", senza contatto nella corsa di confronto {len(L_) - len(cas)}" if c in ("c4", "c5") else ""
    if c == "c3": extra = f" (di cui con il cambio di precedenza nell'istante del contatto {sum(1 for x in cas if x.get('istante'))}, e fra questi falliti {sum(1 for x in f if x.get('istante'))})"
    print(f"  {c}: {len(cas)} casi, {len(f)} falliti{extra}" + ("  (0 casi: non conta come passato)" if not cas else ""))
    for s in S:
        for x in s["ctl"]:
            if x["c"] == c and x.get("caso", True) and not x["ok"]: grave(s, 0, f"controllo {c} fallito al contatto di {x['t']} s" + (f" (nella corsa di confronto: {x['altro']})" if "altro" in x else "") + (f" semaforo {x['sem']}" if "sem" in x else ""))
r17 = [(s, x) for s in S for x in s["ctl"] if x["c"] == "r17"]
f3 = [(s, x) for s, x in r17 if s["fam"] == "F3"]; g3 = [s for s in S if s["fam"] == "G3"]; g3t = [(s, x) for s, x in r17 if s["fam"] == "G3" and x["cambia"] and x["giocatore"]]
noti[6] = sum(1 for s, x in r17 if x["cambia"])
for s, x in r17:
    if x["cambia"]: grave(s, 2, f"la regola 17 cambierebbe la colpa (la sottovento {x['sopra']}° sopra la sua rotta da sola)")
print(f"\n== regola 17 (voce 100): F3s contatti {len(f3)}, la 17 cambierebbe la colpa in {sum(1 for s, x in f3 if x['cambia'])} (soglia: 1 su 10);"
      f" G3 {len(g3)} scene, colpe al giocatore che la 17 toglierebbe {len(g3t)} (soglia: 1 su 20)")
s17 = (f3 and sum(1 for s, x in f3 if x["cambia"]) * 10 >= len(f3)) or (g3 and len(g3t) * 20 >= len(g3))
print(f"  la 17 «si sente mancare»: {'SÌ' if s17 else 'NO'}" + ("  (F3s con meno di 10 contatti: misurato poco)" if len(f3) < 10 else ""))
print("\n== criteri della tappa 2")
nb5 = sum(len(s["barche"]) for s in S if s["fam"] == "F5")
c45 = {c: sum(1 for s in S for x in s["ctl"] if x["c"] == c and x.get("caso", True)) for c in ("c4", "c5")}
print(f"  T1: contatti F3 {tot.get('F3', 0)} e F4 {tot.get('F4', 0)} (>= 10), barche alla boa {nb5} (>= 300), casi c4 {c45['c4']} e c5 {c45['c5']} (>= 20 sui due gruppi insieme)")
print(f"  T4 casi noti ritrovati: " + ", ".join(f"({k}) {v}" for k, v in noti.items()) + f" → {sum(1 for v in noti.values() if v)} su 6 (>= 4, da ritrovare anche nella conferma)")
print(f"\n== casi peggiori (0 controllo fallito, 1 colpa diversa dall'attesa, 2 caso noto grave, 3 altro caso noto, 4 lontano): primi {NP}")
for p, sm, fm, t in sorted(peggio)[:NP]: print(f"  [{p}] seme {sm} {fm}: {t}   → python tests/banco_precedenze.py --tappa 2 --semi {sm}-{sm} --file cartella")
print(f"  (in tutto {len(peggio)} segnalazioni)")
