#!/usr/bin/env python3
"""Voce 118, prova: unisce i file di js/ nell'ordine di index.html, ci passa ESLint
e riporta ogni segnalazione al suo file e alla sua riga. Il gioco non si tocca."""
import json, os, re, subprocess, sys, collections
QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.abspath(os.environ.get("RADICE") or os.path.join(QUI, "..", ".."))
html = open(os.path.join(RADICE, "index.html"), encoding="utf-8").read()
files = re.findall(r'<script src="(js/[^"]+)"></script>', html)
salta = {"js/suoni-dati.js"}  # solo dati base64
pezzi, mappa, riga = [], [], 1
for f in files:
    if f in salta: continue
    testo = open(os.path.join(RADICE, f), encoding="utf-8").read()
    if not testo.endswith("\n"): testo += "\n"
    n = testo.count("\n")
    mappa.append((riga, riga + n - 1, f))
    pezzi.append(testo); riga += n
unito = os.path.join(QUI, "unito.js")
open(unito, "w", encoding="utf-8").write("".join(pezzi))
r = subprocess.run(["eslint", "--no-eslintrc", "-c", os.path.join(QUI, "eslintrc.json"),
                    "-f", "json", unito], capture_output=True, text=True)
dati = json.loads(r.stdout)[0]["messages"]
def dove(l):
    for a, b, f in mappa:
        if a <= l <= b: return f, l - a + 1
    return "?", l
conta = collections.Counter(); per_file = collections.Counter()
righe = []
for m in dati:
    f, l = dove(m.get("line", 0))
    regola = m.get("ruleId") or "sintassi"
    conta[regola] += 1; per_file[f] += 1
    righe.append(f"{f}:{l}\t{regola}\t{m['message']}")
open(os.path.join(QUI, "segnalazioni.txt"), "w", encoding="utf-8").write("\n".join(righe) + "\n")
print("Totale:", len(dati))
for k, v in conta.most_common(): print(f"  {v:5d}  {k}")
print("Per file:")
for k, v in per_file.most_common(): print(f"  {v:5d}  {k}")
