# Copia delle due funzioni di lettura di tests/rigiudica_registrazioni.py (importarlo lo lancerebbe).
import asyncio, collections, glob, math, os, pathlib, re, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
KN = 1.943844; FIN = 14.0   # 14 s: la giuria della 1.3.98 guarda fino a 2 x 5,2 s prima del contatto
RIGIUDICABILI = {10, 11, 12, 13, 15, 16}

def leggi(f):
    righe = open(f, encoding="utf-8", errors="replace").read().split("\n")
    inizio = next((re.search(r"inizio ([0-9/]+ [0-9:]+)", l).group(1) for l in righe if l.startswith("# gioco") and "inizio" in l), None)
    ver = next((l.split()[2] for l in righe if l.startswith("# gioco")), "?")
    tr = collections.defaultdict(list); ev = []
    for l in righe:
        p = l.split()
        if not p: continue
        try:
            if p[0] == "B" and len(p) >= 8: tr[p[2]].append((float(p[1]), float(p[3]), float(p[4]), float(p[5]), float(p[6]) / KN, float(p[5]) + float(p[7])))
            elif p[0] == "S" and len(p) >= 8: tr["Tu"].append((float(p[1]), float(p[2]), float(p[3]), float(p[4]), float(p[5]) / KN, float(p[4]) + float(p[7])))
            elif p[0] == "E" and len(p) >= 5 and p[2] == "contatto_barche":
                m = re.search(r"colpa (\S+) regola ([0-9.]+)", l); ev.append((float(p[1]), p[3], p[4], m.group(1) if m else None, float(m.group(2)) if m else None))
        except ValueError: pass
    return inizio, ver, tr, ev

def interp(T, t):  # T ordinata per tempo
    import bisect
    i = bisect.bisect_left([q[0] for q in T], t)
    if i <= 0 or i >= len(T): return None
    a, b = T[i - 1], T[i]
    if b[0] - a[0] > 0.6: return None
    f = (t - a[0]) / (b[0] - a[0]); dh = ((b[3] - a[3] + 540) % 360) - 180
    return (a[1] + f * (b[1] - a[1]), a[2] + f * (b[2] - a[2]), (a[3] + f * dh) % 360, a[4] + f * (b[4] - a[4]))

