# Conta, sulle regate registrate vere, cosa e' successo a chi giocava: serve a scegliere il primo passaggio da rifare (solo lettura)
import re, pathlib, collections, json, sys, statistics as st
import os; DATI = os.path.join(os.environ.get("TMPDIR", "/tmp"), "voce224-regate.json") # fuori dal progetto: i dati delle regate non vanno in git
R = pathlib.Path(__file__).resolve().parents[2] / "registrazioni"
grp = collections.OrderedDict()
for f in sorted(R.glob("regata-*.txt")):
    m = re.match(r"regata-(\d{8}-\d{4})(-giri)?-(intera|pezzo-(\d+))\.txt$", f.name)
    if not m: continue
    g = grp.setdefault(m.group(1) + (m.group(2) or ""), {"i": None, "p": {}})
    if m.group(3) == "intera": g["i"] = f
    else: g["p"][int(m.group(4))] = f
out = []
for k, g in grp.items():
    fs = [g["i"]] if g["i"] else [g["p"][i] for i in sorted(g["p"])]
    r = dict(k=k, ver="", tit="", gioc="?", part=None, arr=None, chiusa=None, cont=[], contRiv=0, scuf=0, A=[], mom=[], tmax=-99, tmin=99, posF=None, nb=0, boat=0, errore=collections.Counter(), boaT=0, rotta=False, csc=0, vir=0, stramb=0, setl="", tor="")
    visto = set(); nomi=set()
    for f in fs:
        for ln in open(f, encoding="utf-8", errors="replace"):
            if ln.startswith("#"):
                if ln.startswith("# gioco") and not r["ver"]:
                    m = re.match(r"# gioco (\S+)( prova)? · (?:regata )?«([^»]*)»", ln)
                    if m: r["ver"], r["prova"], r["tit"] = m.group(1), bool(m.group(2)), m.group(3)
                elif ln.startswith("# giocatore:"): r["gioc"] = ln[13:].strip()
                elif ln.startswith("# impostazioni") and not r["setl"]: r["setl"] = ln.strip()
                continue
            p = ln.rstrip("\n").split(" ")
            if len(p) < 3: continue
            try: t = float(p[1])
            except ValueError: t = None
            if p[0] in "SB" and t is not None:
                r["tmax"] = max(r["tmax"], t); r["tmin"] = min(r["tmin"], t)
                if p[0] == "B": nomi.add(p[2])
                continue
            if p[0] == "E":
                key = ln.strip()
                if key in visto: continue
                visto.add(key)
                e = p[2]
                if e == "partito" and r["part"] is None: r["part"] = t
                elif e == "arrivo" and r["arr"] is None: r["arr"] = t
                elif e == "registrazione_chiusa": r["chiusa"] = p[3] if len(p) > 3 else "?"
                elif e == "contatto_barche":
                    if "Tu" in p[3:5]: r["cont"].append((t, " ".join(p[3:])))
                    else: r["contRiv"] += 1
                elif e == "scuffia": r["scuf"] += 1
                elif e == "virata": r["vir"] += 1
                elif e == "strambata": r["stramb"] += 1
                elif e == "contatto_senza_colpa": r["csc"] += 1
                elif e == "boa_toccata": r["boaT"] += 1
                elif e == "errore" and len(p) > 3: r["errore"][p[3]] += 1
                elif e == "momento_decisivo" and p[3] == "1": r["mom"].append((p[4], p[5], p[6]))
            elif p[0] == "A": r["A"].append(ln.strip())
            elif p[0] == "F" and p[2] == "Tu": r["posF"] = p[3]
    r["nb"] = len(nomi) + 1
    out.append(r)
json.dump(out, open(DATI, "w"), default=str, ensure_ascii=False)
print(len(out), "regate")
for r in out:
    print(r["k"], r["ver"], "P" if r.get("prova") else "-", r["gioc"][:8].ljust(8), r["tit"][:44].ljust(44), "n", r["nb"], "via", r["part"], "arr", r["arr"], "tmax", round(r["tmax"]), r["chiusa"], "pos", r["posF"], "cont", len(r["cont"]), "riv", r["contRiv"], "scuf", r["scuf"], "boaT", r["boaT"], "A", len(r["A"]), "mom", [m[0] for m in r["mom"]])
