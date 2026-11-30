# Lettore del banco delle precedenze (voce 102, tappa 1, docs/PROPOSTA-BANCO-PRECEDENZE.md). Legge le righe «SCENA {json}» di tests/banco_precedenze.py
# (uno o più file, anche le uscite del giro «Misura») e stampa: statistiche per famiglia, scene pulite contro l'esito scritto prima, controlli c1-c3 con
# quanti casi hanno guardato, comportamento (chi doveva cedere ha ceduto, chi aveva la precedenza ha tenuto la rotta, piantate, scostamenti, virate in più,
# cambi di idea e zig-zag, tempo perso), i criteri T1, T3, T4, i tipi di contatto verificati e l'elenco dei casi peggiori.
# Soglie scritte nella proposta prima di misurare: T1 >= 30 contatti in tutto e >= 10 per famiglia; T3 un controllo con 0 casi non conta come passato;
# T4 almeno uno zig-zag. «Ha tenuto la rotta»: prua mai oltre G16 (10°) da quella della stessa barca da sola mentre l'altra è a meno di 15 m, prima del punto
# più vicino (scelta nostra). «Lontano»: oltre 40 m dalla stessa barca da sola. Piantata: 5 s sotto 0,5 nodi.
# Uso: python tests/banco_leggi.py uscita1.txt [uscita2.txt ...] [--peggiori 15]
import json, statistics, sys
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
NP = int(arg("--peggiori", "15")); files = [f for i, f in enumerate(sys.argv[1:], 1) if not f.startswith("--") and sys.argv[i - 1] != "--peggiori"]
S = []
for f in files:
    for r in open(f, encoding="utf-8"):
        k = r.find("SCENA {")
        if k >= 0: S.append(json.loads(r[k + 6:]))
vis = set(); S = [s for s in S if not (s["seme"] in vis or vis.add(s["seme"]))]  # un seme letto due volte conta una volta
if S and S[0].get("tappa") == 3:
    import runpy, pathlib; runpy.run_path(str(pathlib.Path(__file__).resolve().parent / "banco_leggi3.py"), init_globals={"S": S, "NP": NP}); sys.exit(0)
if S and S[0].get("tappa") == 2:
    import runpy, pathlib; runpy.run_path(str(pathlib.Path(__file__).resolve().parent / "banco_leggi2.py"), init_globals={"S": S, "NP": NP}); sys.exit(0)
print(f"scene lette: {len(S)} (semi {min(s['seme'] for s in S)}-{max(s['seme'] for s in S)})" if S else "nessuna scena");
if not S: sys.exit(1)
med = lambda v: round(statistics.median(v), 1) if v else None
alt = lambda x: "B" if x == "A" else "A"
peggio = []
def grave(s, p, testo): peggio.append((p, s["seme"], s["fam"], testo))
tot_cont = 0; per_fam = {}; regole_tot = {}; ctl_tot = {}
for fam in ("F1", "F2"):
    F = [s for s in S if s["fam"] == fam]
    if not F: continue
    print(f"\n== {fam} ({'incrocio con mure diverse' if fam == 'F1' else 'stesse mure affiancate'}): {len(F)} scene")
    cont = [c for s in F for c in s["cont"]]; tot_cont += len(cont); per_fam[fam] = len(cont)
    reg = {}
    for c in cont: reg[c["r"]] = reg.get(c["r"], 0) + 1; regole_tot[(fam, c["r"])] = regole_tot.get((fam, c["r"]), 0) + 1
    print(f"  contatti: {len(cont)} ({100 * len(cont) / len(F):.1f} ogni 100 scene), in {sum(1 for s in F if s['cont'])} scene; per regola {dict(sorted(reg.items()))}")
    P = [s for s in F if s["pulita"]]
    pc = [s for s in P if s["cont"]]; giuste = sum(1 for s in pc for c in s["cont"] if c["g"] == s["atteso"]["cede"] and c["r"] == s["atteso"]["r"])
    nonced = [s for s in P if not s[s["atteso"]["cede"]]["cede"] and s["dMin"] < 2 * 4.2 * 1.5]
    print(f"  scene pulite: {len(P)} (attese almeno 20); senza contatto {len(P) - len(pc)}; con contatto {len(pc)} "
          f"(contatti con la colpa e la regola attese {giuste} su {sum(len(s['cont']) for s in pc)}); chi doveva cedere non ha ceduto pur passando a meno di 6,3 m: {len(nonced)}")
    for s in pc:
        for c in s["cont"]:
            grave(s, 1 if (c["g"], c["r"]) != (s["atteso"]["cede"], s["atteso"]["r"]) else 3, f"scena pulita con contatto: colpa {c['g']} regola {c['r']} (atteso {s['atteso']['cede']} {s['atteso']['r']})")
    # comportamento: chi doveva cedere è chi non aveva la precedenza di base all'inizio (ha0)
    Q = [s for s in F if s["ha0"]]
    ced = [s for s in Q if s[alt(s["ha0"])]["cede"]]; ant = [s[alt(s["ha0"])]["anticipo"] for s in ced]
    ten = [s for s in Q if s[s["ha0"]]["dev16"] > 10]
    print(f"  scene con una precedenza (vicine): {len(Q)}; chi doveva cedere ha ceduto in {len(ced)} (anticipo sul punto più vicino: mediana {med(ant)} s);"
          f" chi aveva la precedenza ha scostato la prua oltre 10° con l'altra a meno di 15 m in {len(ten)}")
    for s in ten: grave(s, 4, f"chi aveva la precedenza ({s['ha0']}) ha cambiato rotta di {s[s['ha0']]['dev16']}° con l'altra vicina")
    pian = [(s, x) for s in F for x in "AB" if s[x]["piantate"]]; lon = [(s, x) for s in F for x in "AB" if s[x]["scost"] > 40]
    vir = [(s, x) for s in F for x in "AB" if s[x]["virIns"] > s[x]["virSola"]]; zz = [(s, x) for s in F for x in "AB" if s[x]["zigzag"]]
    print(f"  piantate: {len(pian)}; finite oltre 40 m dalla rotta da sola: {len(lon)}; virate o strambate in più che da sola: {len(vir)}; zig-zag: {len(zz)} barche in {len({s['seme'] for s, _ in zz})} scene")
    for s, x in pian: grave(s, 2, f"{x} piantata")
    for s, x in lon: grave(s, 3, f"{x} finita a {s[x]['scost']} m dalla sua rotta da sola")
    for s, x in vir: grave(s, 5, f"{x} {s[x]['virIns'] - s[x]['virSola']} virate in più")
    for s, x in zz: grave(s, 2, f"{x} zig-zag ({s[x]['cambi']} cambi di idea)")
    camb = [s[x]["cambi"] for s in F for x in "AB"]
    print(f"  cambi di idea per barca: mediana {med(camb)}, massimo {max(camb)}; barche con almeno 6: {sum(1 for c in camb if c >= 6)}")
    pg = [s[alt(s["ha0"])]["perso"] for s in ced if s[alt(s["ha0"])]["perso"] is not None]; ph = [s[s["ha0"]]["perso"] for s in Q if s[s["ha0"]]["perso"] is not None]
    print(f"  tempo perso rispetto alla stessa barca da sola: chi ha ceduto mediana {med(pg)} s (massimo {max(pg) if pg else None}); chi aveva la precedenza mediana {med(ph)} s")
    for s in F:
        for c in s["ctl"]:
            k = ctl_tot.setdefault(c["c"], [0, 0]); k[0] += 1; k[1] += 0 if c["ok"] else 1
            if not c["ok"]: grave(s, 0, f"controllo {c['c']} fallito al contatto di {c['t']} s")
print("\n== controlli sui contatti (casi guardati, falliti)")
for c in ("c1", "c2", "c3"):
    n, f = ctl_tot.get(c, [0, 0]); print(f"  {c}: {n} casi, {f} falliti" + ("  (0 casi: non conta come passato, T3)" if n == 0 else ""))
print("\n== criteri della tappa 1")
t1 = tot_cont >= 30 and all(per_fam.get(f, 0) >= 10 for f in ("F1", "F2"))
print(f"  T1 lo strumento vede: {tot_cont} contatti (>= 30), per famiglia {per_fam} (>= 10): {'SÌ' if t1 else 'NO'}")
nz = sum(1 for s in S for x in "AB" if s[x]["zigzag"])
print(f"  T4 zig-zag ritrovato: {nz} barche (>= 1): {'SÌ' if nz else 'NO'}")
print("  T2 (ripetibile) e T5 (gioco invariato) si misurano a parte.")
print("\n== tipi di contatto coerenti coi controlli (famiglia, regola: contatti; nessun controllo fallito e nessuna scena pulita con colpa sbagliata).\n   Coerente non vuol dire giusto: un tipo diventa «verificato» per il Coach (CARRIERA.md §5) solo dopo che Claude ne ha guardati a mano i casi e lo ha scritto in PROPOSTA-BANCO-PRECEDENZE.md")
for (fam, r), n in sorted(regole_tot.items()):
    male = any(p == 0 or (p == 1 and f"regola {r}" in t) for p, sm, fm, t in peggio if fm == fam)
    print(f"  {fam}, regola {r}: {n} contatti — {'coerente' if n >= 5 and not male else 'non ancora (meno di 5 contatti o un problema)'}")
print(f"\n== casi peggiori (0 controllo fallito, 1 colpa diversa dall'attesa, 2 zig-zag o piantata, 3 lontano o contatto atteso, 4 rotta non tenuta, 5 virate in più): primi {NP}")
for p, sm, fm, t in sorted(peggio)[:NP]:
    print(f"  [{p}] seme {sm} {fm}: {t}   → python tests/banco_precedenze.py --semi {sm}-{sm} --file cartella")
print(f"  (in tutto {len(peggio)} segnalazioni)")
