# Lettore automatico delle regate di Ale e Lucio (voce 111, docs/archivio/PROPOSTA-VOCE-111.md, 29 novembre 2026). Non è un collaudo: dice dove guardare.
# Legge i file `regata-….txt` del registratore (una regata = il file «-intera», o i suoi pezzi in ordine) e cerca, con gli stessi conti del banco:
#  Z  zig-zag (banco_precedenze.py): tre cambi di idea di fila («cede:X» che si accende o si spegne) in 10 s, con la prua girata di almeno 10° fra un cambio e l'altro
#  I  barche incollate (voce 106 e 108): contorni degli scafi (sagoma di js/regate.js) a meno di 0,5 m per più di 10 s di fila
#  C2 secondo contatto: la stessa coppia si tocca di nuovo entro 10 s (criterio N5 della voce 106)
#  T  tocco senza contatto: gli scafi si toccano (contorni entro 0,1 m) e il file non ha un contatto di quella coppia; dice quanto si erano staccati dal tocco
#     prima (dalla 1.3.85 sopra 2 m è un difetto: il gioco doveva contare un contatto nuovo)
#  più le scene S1-S8 di tests/scene_strane.py (stesso lettore dei file).
# Ogni episodio dice il tempo di regata (m:ss come i marcatori) e il marcatore M più vicino entro 20 s.
# Uso: python tests/leggi_regate.py [file o cartelle...]   (senza argomenti: registrazioni/)
#      python tests/leggi_regate.py --prova       casi costruiti (Z, I, C2: scattano su un caso, tacciono su uno simile) e sagoma uguale al gioco (node)
#      --dettaglio  stampa ogni episodio (senza: solo Z, I, C2, S3, S4 e i conteggi)
import collections, json, math, pathlib, re, subprocess, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import scene_strane as SS
ROOT = pathlib.Path(__file__).resolve().parent.parent
ZZ_T, ZZ_G, INC_D, INC_T, C2_T, CENTRI, M_VICINO = 10.0, 10.0, 0.5, 10.0, 10.0, 4.8, 20.0
T_D, T_BUCO, T_EV = 0.1, 1.0, 2.0  # attenzione: nel file un contatto vero può cadere con i contorni a 0,3 m (29/11 17:49, -105,35 s): T sotto 0,3 m non distingue un tocco da uno sfioramento; T (aggiunto dopo aver visto L4, dichiarato in PROPOSTA-VOCE-111.md): contorni entro 0,1 m (le posizioni del file sono arrotondate a 0,1 m), tocco finito dopo 1 s senza, contatto del file entro 2 s  # soglie del banco e della voce 106; CENTRI: con i centri oltre 4,8 m i contorni (2,1 m dal centro al massimo) distano più di 0,5 m

# ---- sagoma degli scafi: gli stessi 24 punti di HULL_PTS e la stessa separazione polySep di js/regate.js ----
def _bez(p0, p1, p2, p3):
    o = []
    for i in range(1, 11):
        t = i / 10; u = 1 - t
        o.append([u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0], u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1]])
    return o
HULL = [[0, -2.1]] + _bez([0, -2.1], [0.55, -1.5], [0.72, -0.2], [0.68, 0.7]) + [[0.56, 2.1], [-0.56, 2.1], [-0.68, 0.7]] + _bez([-0.68, 0.7], [-0.72, -0.2], [-0.55, -1.5], [0, -2.1])
def scafo(x, y, h):
    a = h * math.pi / 180; c, s = math.cos(a), math.sin(a)
    return [[x + px * c - py * s, y + px * s + py * c] for px, py in HULL]
def sep(pa, pb):
    """come polySep: sovrapposizione minima sugli assi separatori (positiva se si toccano); la distanza fra i contorni è -sep"""
    best = None
    for poly in (pa, pb):
        n = len(poly)
        for i in range(n):
            x0, y0 = poly[i]; x1, y1 = poly[(i + 1) % n]; l = math.hypot(x1 - x0, y1 - y0)
            if l < 1e-9: continue
            nx, ny = (y1 - y0) / l, -(x1 - x0) / l
            da = [x * nx + y * ny for x, y in pa]; db = [x * nx + y * ny for x, y in pb]
            pen = min(max(da), max(db)) - max(min(da), min(db))
            if best is None or pen < best: best = pen
    return best

# ---- le regate: file interi o pezzi ----
def regate(percorsi):
    files = []
    for p in percorsi:
        p = pathlib.Path(p)
        files += sorted(p.glob("regata-*.txt")) if p.is_dir() else [p]
    grp = collections.OrderedDict()
    for f in files:
        m = re.match(r"regata-(\d{8}-\d{4})(-giri)?-(intera|pezzo-(\d+))\.txt$", f.name)
        if not m: continue
        g = grp.setdefault(m.group(1) + (m.group(2) or ""), {"intera": None, "pezzi": {}})
        if m.group(3) == "intera": g["intera"] = f
        else: g["pezzi"][int(m.group(4))] = f
    for k, g in grp.items():
        yield k, [g["intera"]] if g["intera"] else [g["pezzi"][i] for i in sorted(g["pezzi"])]

def mmss(t): s = "-" if t < 0 else ""; t = abs(t); return f"{s}{int(t // 60)}:{int(t % 60):02d}"

def giro(st, p, q):
    """come il banco: quanto si allontana la prua, fra p e q, da quella che aveva a p"""
    hs = [h for t, h in st if p <= t <= q]
    return max(SS.ang(h, hs[0]) for h in hs) if hs else 0

def nuove(righe):
    """Z, I, C2 su un elenco di righe; ritorna gli episodi e i conteggi di quanto ha guardato"""
    fot, cont, _ = SS.leggi(righe); tempi = list(fot); out = []; guardato = {"coppie_vicine": 0, "cambi": 0}
    # Z: cambi di idea per (barca, X)
    stato, cambi, storia = {}, collections.defaultdict(list), collections.defaultdict(list)
    for t in tempi:
        for n, b in fot[t].items():
            storia[n].append((t, b["h"]))
            for x in set(stato.get(n, set())) ^ b["cede"]: cambi[(n, x)].append(t)
            stato[n] = b["cede"]
    for (n, x), tg in cambi.items():
        guardato["cambi"] += len(tg); i = 0
        while i < len(tg) - 2:
            if tg[i + 2] - tg[i] <= ZZ_T and all(giro(storia[n], p, q) >= ZZ_G for p, q in zip(tg[i:i + 2], tg[i + 1:i + 3])):
                out.append(dict(s="Z", t=tg[i], chi=(n, x), testo=f"{n} zig-zag cedendo a {x}: cambi di idea a {', '.join(mmss(v) for v in tg[i:i + 3])}")); i += 3
            else: i += 1
    # I: contorni sotto 0,5 m per più di 10 s
    inizio, ultimo, minimo = {}, {}, {}
    ev = collections.defaultdict(list)
    for tc, a, b in cont: ev[tuple(sorted((a, b)))].append(tc)
    tocco, staccate, fineT = {}, {}, {}  # T: inizio e ultimo istante del tocco in corso; massimo distacco dei contorni dalla fine del tocco prima
    def chiudiT(k):
        t0, t1, dm = tocco.pop(k)
        if not any(t0 - T_EV <= tc <= t1 + T_EV for tc in ev[k]):
            st = staccate.get(k); uc = max((tc for tc in ev[k] if tc <= t0), default=None)
            # voce 122 (S11, PROPOSTA-VOCE-122-108.md): con la regola nuova sarebbe un contatto nuovo? Almeno 4 s dal contatto della coppia e scafi staccati di almeno
            # 0,5 m dal tocco prima (per difetto: il distacco dal contatto puo' essere stato piu' grande in un intervallo fra due tocchi precedenti)
            v122 = uc is not None and t0 - uc >= 4 and k in fineT and (st or 0) >= 0.5
            out.append(dict(s="T", t=t0, chi=k, v122=v122, testo=("[voce 122: contatto nuovo] " if v122 else "") + f"{k[0]} e {k[1]} si toccano per {t1 - t0:.1f} s senza contatto nel file (contorni al minimo {dm:+.2f} m: " + ("sovrapposti" if dm < 0 else "non sovrapposti, forse solo sfiorati") + ")" + (f", {t0 - fineT[k]:.1f} s dopo il tocco prima e staccate al massimo di {st:.1f} m" if k in fineT else ", primo tocco della coppia")))
        fineT[k] = t1; staccate[k] = 0.0
    def chiudi(k):
        if k in inizio and ultimo[k] - inizio[k] > INC_T:
            out.append(dict(s="I", t=inizio[k], chi=k, testo=f"{k[0]} e {k[1]} incollate per {ultimo[k] - inizio[k]:.1f} s (contorni al minimo a {max(0, minimo[k]):.2f} m)" + (" prima del via" if inizio[k] < 0 else "")))
        inizio.pop(k, None)
    for t in tempi:
        f = fot[t]; nomi = sorted(n for n, b in f.items() if b["via"]); vicini = set()
        for i, a in enumerate(nomi):
            for c in nomi[i + 1:]:
                A, B = f[a], f[c]; dc = math.hypot(A["x"] - B["x"], A["y"] - B["y"]); k = (a, c)
                if k in tocco and t - tocco[k][1] > T_BUCO: chiudiT(k)
                if k in staccate and k not in tocco: staccate[k] = max(staccate[k], dc - 4.2 if dc > 10 else -sep(scafo(A["x"], A["y"], A["h"]), scafo(B["x"], B["y"], B["h"])))
                if dc > CENTRI: continue
                guardato["coppie_vicine"] += 1
                d = -sep(scafo(A["x"], A["y"], A["h"]), scafo(B["x"], B["y"], B["h"]))
                if d <= T_D:
                    if k in tocco: tocco[k][1] = t; tocco[k][2] = min(tocco[k][2], d)
                    else: tocco[k] = [t, t, d]
                if d < INC_D:
                    k = (a, c); vicini.add(k)
                    if k not in inizio: inizio[k] = t; minimo[k] = d
                    ultimo[k] = t; minimo[k] = min(minimo[k], d)
        for k in [k for k in inizio if k not in vicini]: chiudi(k)
    for k in list(inizio): chiudi(k)
    for k in list(tocco): chiudiT(k)
    # C2: la stessa coppia di nuovo entro 10 s
    prima = {}
    for tc, a, b in sorted(cont):
        k = tuple(sorted((a, b)))
        if tc - prima.get(k, -1e9) <= C2_T: out.append(dict(s="C2", t=tc, chi=k, testo=f"{k[0]} e {k[1]} si toccano di nuovo dopo {tc - prima[k]:.1f} s"))
        prima[k] = tc
    return out, guardato

def marcatori(righe):
    M = []
    for r in righe:
        p = r.split()
        if len(p) >= 3 and p[0] == "M":
            try: M.append((float(p[1]), p[2]))
            except ValueError: pass
    return sorted(set(M))

def leggi_regata(righe):
    es, nf, nc, (a, b) = SS.scene(righe)
    nz, g = nuove(righe)
    M = marcatori(righe)
    for e in es + nz:
        v = [(abs(e["t"] - t), n) for t, n in M if abs(e["t"] - t) <= M_VICINO]
        e["m"] = "M" + min(v)[1] if v else ""
    return sorted(es + nz, key=lambda e: e["t"]), dict(fotogrammi=nf, contatti=nc, da=a, a=b, **g)

PRINCIPALI = ("Z", "I", "C2", "T", "S3", "S4")
NOMI = dict(SS.NOMI, Z="zig-zag", I="barche incollate", C2="secondo contatto entro 10 s", T="tocco senza contatto")

def main(argv):
    dettaglio = "--dettaglio" in argv; percorsi = [a for a in argv if not a.startswith("--")] or [ROOT / "registrazioni"]
    t0 = time.time(); tot = collections.Counter(); nreg = 0; nfot = 0; durata = 0; vuote = []; vuote_file = []
    for nome, files in regate(percorsi):
        righe = [r for f in files for r in open(f, encoding="utf-8", errors="replace")]
        tit = next((re.search(r"gioco ([\d.]+) · regata «([^»]*)»", r) for r in righe if r.startswith("# gioco")), None)
        es, g = leggi_regata(righe); nreg += 1; nfot += g["fotogrammi"]; durata += max(0, g["a"] - g["da"])
        if not g["fotogrammi"]:  # «da t=X a t=X» nell'intestazione: registrazione interrotta subito, vuota già nel file (non un errore del lettore)
            (vuote_file if all(re.search(r"da t=(\S+) a t=\1 ", r) for r in righe if r.startswith("# gioco")) else vuote).append(nome)
        c = collections.Counter(e["s"] for e in es); tot.update(c)
        print(f"{nome} ({tit.group(1) if tit else '?'}, {tit.group(2) if tit else '?'}): {len(files)} file, {mmss(g['da'])} -> {mmss(g['a'])}, contatti {g['contatti']}, "
              + ", ".join(f"{k} {c[k]}" for k in PRINCIPALI) + f"; altre scene {sum(v for k, v in c.items() if k not in PRINCIPALI)}", flush=True)
        for e in es:
            if dettaglio or e["s"] in PRINCIPALI: print(f"    {mmss(e['t']):>6} {e['m']:>4} {e['s']:<3} {e['testo']}")
    print(f"\nregate {nreg}, minuti di regata {durata / 60:.0f}, fotogrammi {nfot}, tempo di lettura {time.time() - t0:.0f} s")
    print("episodi:", ", ".join(f"{k} {NOMI[k]} {tot[k]}" for k in sorted(tot, key=lambda k: (k[0] != 'Z' and k[0] != 'I' and k[0] != 'C', k))))
    if vuote_file: print("regate vuote già nel file (registrazione interrotta subito):", ", ".join(vuote_file))
    if vuote: print("ATTENZIONE, regate senza fotogrammi (non misurate):", ", ".join(vuote))
    return 1 if vuote or not nreg else 0

# ---- prova: casi costruiti e sagoma uguale al gioco ----
def prova():
    ko = 0; F = SS._film; Sx = SS._s; Bx = SS._b
    def zz(gira):  # Rossa cambia idea su Tu a 1, 3, 5 s girando (o no) la prua
        return F(lambda t: [Sx(t, 0, 0, 0, 50), Bx(t, "Rossa", 30, 0, (20 if 1 <= t < 3 or t >= 5 else 0) if gira else 0, 50, 1, "cede:Tu" if 1 <= t < 3 or t >= 5 else "-")])
    def inc(lung):  # Rossa affiancata a 1,5 m dai centri (contorni a circa 0,1 m) per 12 s o 8 s, poi lontana
        return F(lambda t: [Sx(t, 0, 0, 0, 50), Bx(t, "Rossa", 1.5 if t < lung else 30, 0, 0, 50, 1)], 14)
    def c2(dt): return F(lambda t: [Sx(t, 0, 0, 0, 50), Bx(t, "Rossa", 30, 0, 0, 50, 1)], 12) + ["E 1.00 contatto_barche Tu Rossa", f"E {1 + dt:.2f} contatto_barche Tu Rossa"]
    def toc(evento):  # Rossa tocca Tu (affiancate a 1,4 m: contorni sovrapposti) da 2 a 3 s, con o senza contatto nel file
        return F(lambda t: [Sx(t, 0, 0, 0, 50), Bx(t, "Rossa", 1.4 if 2 <= t < 3 else 8, 0, 0, 50, 1)], 6) + (["E 2.00 contatto_barche Tu Rossa"] if evento else [])
    casi = {"Z": (zz(True), zz(False)), "I": (inc(12), inc(8)), "C2": (c2(6), c2(14)), "T": (toc(False), toc(True))}
    for s, (si, no) in casi.items():
        a = sum(e["s"] == s for e in nuove(si)[0]); b = sum(e["s"] == s for e in nuove(no)[0]); ok = a >= 1 and b == 0; ko += not ok
        print(f"{s} {NOMI[s]}: sul caso {a}, sul caso simile {b} -> {'OK' if ok else 'SBAGLIATO'}")
    # sagoma: stessi numeri di polySep del gioco su 500 coppie a caso (sorgente letta da js/regate.js, eseguita con node)
    src = (ROOT / "js" / "regate.js").read_text(encoding="utf-8")
    hp = re.search(r"  const HULL_PTS = \(\(\) => \{.*?\n  \}\)\(\);\n", src, re.S).group(0); ps = re.search(r"  function polySep\(.*?\n  \}\n", src, re.S).group(0)
    import random; rnd = random.Random(111); coppie = [[rnd.uniform(-3, 3), rnd.uniform(-3, 3), rnd.uniform(0, 360), rnd.uniform(0, 360)] for _ in range(500)]
    js = ("const D2R = Math.PI / 180;\n" + hp + "  const hullWorld = S => { const h = S.h * D2R, c = Math.cos(h), s = Math.sin(h); return HULL_PTS.map(([x, y]) => [S.x + x * c - y * s, S.y + x * s + y * c]); };\n" + ps
          + f"console.log(JSON.stringify({json.dumps(coppie)}.map(([x, y, h1, h2]) => polySep(hullWorld({{x: 0, y: 0, h: h1}}), hullWorld({{x, y, h: h2}}), 0, 0, x, y).pen)));")
    gj = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
    py = [sep(scafo(0, 0, h1), scafo(x, y, h2)) for x, y, h1, h2 in coppie]
    diff = max(abs(a - b) for a, b in zip(gj, py)); toccano = sum(p > 0 for p in py); ok = diff < 1e-9 and len(gj) == 500 and 0 < toccano < 500; ko += not ok
    print(f"sagoma: 500 coppie, {toccano} si toccano, differenza massima col gioco {diff:.2e} -> {'OK' if ok else 'SBAGLIATO'}")
    print("ESITO", "OK" if not ko else "FALLITO"); return 1 if ko else 0

if __name__ == "__main__":
    sys.exit(prova() if "--prova" in sys.argv else main(sys.argv[1:]))
