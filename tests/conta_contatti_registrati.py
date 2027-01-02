# Contatti nelle regate registrate, versione per versione (Ale, 2 gen 2027: «estrapolare dati dalle varie registrazioni: quale versione, quante collisioni»).
# Legge registrazioni/regata-*.txt: una riga per regata (versione, barca, barche in acqua, minuti, contatti fra rivali e col giocatore, prima e dopo il via, colpa del giocatore). Solo lettura.
# Uso: python3 tests/conta_contatti_registrati.py [--csv]
import collections, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]; X = []
for f in sorted((ROOT / "registrazioni").glob("regata-*.txt")):
    t = f.read_text(encoding="utf8", errors="replace"); L = t.splitlines(); m = re.search(r"# gioco ([\d.]+)[^·]*· regata «([^»]*)»", t)
    if not m: print("saltata, intestazione non letta:", f.name); continue
    b = re.search(r"^# (?:barca a due[^;]*; *)?barche: (.+)$", t, re.M); n = len(re.sub(r"\([^)]*\)", "", b[1]).split(",")) if b else 0
    g = re.search(r"^# giocatore: (.+)$", t, re.M)
    E = [l.split(" ") for l in L if l.startswith("E ")]; C = [(float(e[1]), " ".join(e[3:])) for e in E if e[2] == "contatto_barche"]
    tu = lambda s: bool(re.search(r"\bTu\b", s.split(" colpa ")[0])); ult = max([float(l.split(" ")[1]) for l in L if re.match(r"S -?[\d.]+ ", l)] or [0])
    X.append(dict(f=f.stem[7:20], ver=m[1], tit=m[2], chi=g[1].strip() if g else "?", fio="barca a due" in t[:3000], n=n, minuti=round(max(ult, 0) / 60, 1), guida="tutte" if "guida_rivali=tutte" in t else "oggi", arr=any(e[2] == "arrivo" for e in E),
        riv=sum(not tu(s) for q, s in C if q >= 0), rivP=sum(not tu(s) for q, s in C if q < 0), io=sum(tu(s) for q, s in C if q >= 0), ioP=sum(tu(s) for q, s in C if q < 0), colpa=sum(" colpa Tu" in s for q, s in C), formato=bool(re.search(r"contatto_barche nome1", t))))
import statistics
V = lambda v: tuple(int(i) for i in v.split("."))
FASCE = [("fino alla 1.2.x", "0", "1.2.99"), ("1.3.0-1.3.45", "1.3.0", "1.3.45"), ("1.3.46-1.3.99", "1.3.46", "1.3.99"), ("1.4.0-1.4.41", "1.4.0", "1.4.41"), ("1.4.42-1.4.67", "1.4.42", "1.4.67"), ("1.4.68-1.4.84", "1.4.68", "1.4.84"), ("1.4.85 e dopo", "1.4.85", "9")]
# forzate: almeno 3 contatti del giocatore prima del via (prove della giuria, Ale); contano solo le regate finite
forz = [x for x in X if x["ioP"] >= 3]; B = [x for x in X if x["arr"] and x not in forz]
if "--csv" not in sys.argv:
    print(f"registrazioni {len(X)}, forzate tolte {len(forz)} {[x['f'] for x in forz]}, non finite tolte {sum(not x['arr'] and x not in forz for x in X)}, contate {len(B)}")
    for nome, sel in (("Deriva e Scuola, 4-6 barche", lambda x: not x["fio"] and x["n"] <= 6), ("Fiocco, 6 barche", lambda x: x["fio"] and x["n"] <= 6), *[(f"{b}, 24 barche, guida dei rivali «{g}»", lambda x, f=b == "Fiocco", g=g: x["fio"] == f and x["n"] > 6 and x["guida"] == g) for b in ("Deriva", "Fiocco") for g in ("oggi", "tutte")]):
        print("\n" + nome)
        for f, a, z in FASCE:
            L = [x for x in B if sel(x) and V(a) <= V(x["ver"]) <= V(z)]; n = len(L)
            if not n: continue
            s = lambda k: sum(x[k] for x in L); m = s("minuti"); print(f"  {f}: {n} regate, {m / n:.1f} minuti l'una | fra rivali {s('riv') + s('rivP')} ({(s('riv') + s('rivP')) / n:.2f} a regata; prima del via {s('rivP')}) | del giocatore {s('io') + s('ioP')} ({(s('io') + s('ioP')) / n:.2f}), colpa sua {s('colpa')} | regate senza nessun contatto {sum(not (x['riv'] + x['rivP'] + x['io'] + x['ioP']) for x in L)} su {n} | mie senza contatti {sum(not (x['io'] + x['ioP']) for x in L)} | versioni {sorted({x['ver'] for x in L}, key=V)}")
if "--csv" in sys.argv:
    print(";".join(X[0])); [print(";".join(str(v) for v in x.values())) for x in X]
