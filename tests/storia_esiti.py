# Storia degli esiti dei collaudi nei giri scaricati da GitHub (tests/output/giri/*/*.txt; 8 dic 2026, controllo dell'affidabilità chiesto da Ale).
# Non è un collaudo. Dice: (1) collaudi con esiti diversi a parità di gioco, collaudi e patch in giri diversi (instabili);
# (2) quanti giri completi sono verdi e quali rossi tornano; (3) collaudi sempre «da controllare» (senza verdetto automatico).
# Uso: python3 tests/storia_esiti.py
import collections, glob, hashlib, re, subprocess
rows = []
for f in glob.glob("tests/output/giri/*/*.txt"):
    L = [re.sub(r"^\d{4}-\d\d-\d\dT[0-9:.]+Z ", "", l.rstrip("\n")) for l in open(f, encoding="utf-8", errors="replace")]
    br = next((m.group(1) for l in L for m in [re.search(r"BROWSER: (chromium|firefox)", l)] if m), None)
    if not br: continue
    sha = None
    for i, l in enumerate(L):
        if "git log -1 --format=%H" in l:
            for k in range(i + 1, min(i + 4, len(L))):
                if re.fullmatch(r"[0-9a-f]{40}", L[k].strip()): sha = L[k].strip()[:7]; break
            break
    patch = next((m.group(1) for l in L for m in [re.search(r"PATCH: (\S+)", l)] if m), "")
    sez = None
    for l in L:
        m = re.match(r"^(FALLITI|DA CONTROLLARE|NOTI|OK|ERANO FALLIMENTI NOTI E ORA PASSANO|NON VALIDI|SALTATI|CAMBIATI AL BIT)\b.*:$", l)
        if m: sez = m.group(1); continue
        if l.startswith("Riepilogo:"): sez = None; continue
        m = re.match(r"^  - (\S+\.(?:py|js|sh))( \([^)]*\))?", l)
        if m and sez: rows.append(dict(run=f.split("/")[-2], job=f.split("/")[-1], br=br, sha=sha, patch=patch, test=m.group(1) + ("" if not m.group(2) or re.fullmatch(r" \([0-9.]+s\)", m.group(2)) else m.group(2)), esito=sez))
def rp(x): return subprocess.run(["git", "rev-parse", x], capture_output=True, text=True).stdout.strip()[:8]
cache = {}
def chiave(sha, patch):
    if (sha, patch) not in cache:
        pt = hashlib.sha1(subprocess.run(["git", "show", f"{sha}:{patch}"], capture_output=True).stdout).hexdigest()[:8] if patch else "-"
        cache[(sha, patch)] = (rp(f"{sha}:js"), rp(f"{sha}:index.html"), rp(f"{sha}:tests"), pt)
    return cache[(sha, patch)]
norm = lambda e: "OK" if e in ("OK", "ERANO FALLIMENTI NOTI E ORA PASSANO") else ("ROSSO" if e in ("FALLITI", "NOTI") else "GIALLO")
print(len(rows), "esiti in", len({(r['run'], r['job']) for r in rows}), "pezzi di", len({r['run'] for r in rows}), "giri")
G = collections.defaultdict(list)
for r in rows: G[(r["test"], r["br"], chiave(r["sha"], r["patch"]))].append((norm(r["esito"]), r["run"]))
rip = [(k, v) for k, v in G.items() if len({x[1] for x in v}) > 1]
print(f"(1) gruppi ripetuti in giri diversi a parità di tutto: {len(rip)}; instabili:", [(k[0], k[1], sorted(set(v))) for k, v in rip if len({x[0] for x in v}) > 1] or "nessuno")
per = collections.defaultdict(set); ros = collections.defaultdict(set)
for r in rows:
    per[r["run"]].add(r["test"])
    if r["esito"] == "FALLITI": ros[r["run"]].add(r["test"].split(" (")[0] + " " + r["br"])
comp = [k for k, v in per.items() if len(v) > 100]
print(f"(2) giri completi {len(comp)}, verdi del tutto {sum(1 for k in comp if not ros[k])}; rossi che tornano:")
for t, n in collections.Counter(t for k in comp for t in ros[k]).most_common(10): print(f"      {n:2d}/{len(comp)} {t}")
dc = collections.Counter(r["test"] for r in rows if r["esito"] == "DA CONTROLLARE"); tot = collections.Counter(r["test"] for r in rows)
print("(3) sempre o quasi sempre da controllare:", [(t, f"{n}/{tot[t]}") for t, n in dc.most_common() if n >= 0.6 * tot[t]])
