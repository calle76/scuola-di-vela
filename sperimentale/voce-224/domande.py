# Quante regate finite offrono una domanda: contatti FRA RIVALI, per regola, sulle registrazioni vere con la colpa scritta (dalla 1.3.46). Solo lettura.
import re, pathlib, json, collections
import os; DATI = os.path.join(os.environ.get("TMPDIR", "/tmp"), "voce224-regate.json") # fuori dal progetto: i dati delle regate non vanno in git
R = pathlib.Path(__file__).resolve().parents[2] / "registrazioni"; D = {r["k"]: r for r in json.load(open(DATI))}
ver = lambda v: tuple(int(x) for x in re.findall(r"\d+", v))
F = {k: r for k, r in D.items() if r["ver"] and ver(r["ver"]) >= (1, 3, 46) and r["arr"]}
visti = collections.defaultdict(set)
for f in sorted(R.glob("regata-*.txt")):
    m = re.match(r"regata-(\d{8}-\d{4})(-giri)?-(intera|pezzo-(\d+))\.txt$", f.name)
    if not m or (m.group(1) + (m.group(2) or "")) not in F: continue
    k = m.group(1) + (m.group(2) or "")
    for ln in open(f, encoding="utf-8", errors="replace"):
        if " contatto_barche " not in ln or not ln.startswith("E "): continue
        x = re.match(r"E (-?[\d.]+) contatto_barche (.+?) colpa (.+?) regola ([\d.]+)", ln.strip())
        if x: visti[k].add((float(x.group(1)), x.group(2), x.group(3), x.group(4)))
for n in (4, 5, 6, 24):
    L = [k for k, r in F.items() if r["nb"] == n]
    if not L: continue
    riv = {k: [c for c in visti[k] if not re.search(r"\bTu\b", c[1])] for k in L}; reg = collections.Counter(c[3] for k in L for c in riv[k])
    fac = {k: [c for c in riv[k] if c[3] in ("10", "11")] for k in L}; mio = {k: [c for c in visti[k] if re.search(r"\bTu\b", c[1])] for k in L}
    print(f"{n} barche, {len(L)} regate: con un contatto fra rivali {sum(bool(riv[k]) for k in L)}, di regola 10 o 11 {sum(bool(fac[k]) for k in L)}; dopo il via {sum(any(c[0] > 0 for c in fac[k]) for k in L)}; con un contatto mio {sum(bool(mio[k]) for k in L)}; regole fra rivali {dict(reg)}")
