# 8 dic 2026 (voce 114, boe): confronta due uscite di misura_boe_114.py (gioco e patch, stessi semi) sui criteri CR0-CR5 di docs/PROPOSTA-VOCE-114-BOE.md
# e riassume le cessioni reciproche (righe REC) per causa. Uso: python3 confronta_boe.py gioco.txt patch.txt
import collections, json, statistics, sys
Z = ["pre", "via", "boa", "linea", "libera"]
def leggi(f):
    d = {"zz": collections.Counter(), "cont": collections.Counter(), "giri": [], "nonArr": 0, "reg": 0, "err": 0, "rec": [], "fin": [], "chi": set()}
    for r in open(f, encoding="utf-8"):
        if r.startswith("REG "):
            j = json.loads(r.split(" ", 3)[3]); d["reg"] += 1; d["chi"].add(tuple(r.split(" ", 3)[1:3])); d["nonArr"] += j["nonArr"]; d["fin"] += j.get("arrivi", [])
            for z in Z: d["zz"][z] += j["conta"]["zz"][z]; d["cont"][z] += j["conta"]["cont"][z]
        elif r.startswith("GIRO "): d["giri"] += [g["s"] for g in json.loads(r.split(" ", 3)[3])]
        elif r.startswith("REC "): d["rec"].append(json.loads(r.split(" ", 3)[3]))
        elif r.startswith('{"semi"'): d["err"] += json.loads(r)["errori"]
    return d
def cause(R):
    C = collections.Counter()
    for e in R:
        C["tutte"] += 1
        C["alla boa" if "boa" in (e["za"], e["zc"]) else "prima del via" if e["za"] == "pre" else "altrove"] += 1
        C["col pilota" if e["i"] == 0 else "fra rivali"] += 1
        if any(e["cm"]): C["memoria 1.4.11 accesa"] += 1
        elif e["base"][0] != e["base"][1]: C["regole di base diverse dai due lati"] += 1
        else: C["altro (15-16, ...)"] += 1
    return C
g, p = leggi(sys.argv[1]), leggi(sys.argv[2])
if g["chi"] != p["chi"]: sys.exit(f"REGATE DIVERSE: {len(g['chi'])} / {len(p['chi'])}, mancano nella prima {sorted(p['chi'] - g['chi'])[:8]}, nella seconda {sorted(g['chi'] - p['chi'])[:8]}. Confronto non alla pari.")
print(f"regate {g['reg']} / {p['reg']}, errori pagina {g['err']} / {p['err']}")
cg, cp = cause(g["rec"]), cause(p["rec"])
print("\ncessioni reciproche (episodi):")
for k in ["tutte", "alla boa", "prima del via", "altrove", "col pilota", "fra rivali", "memoria 1.4.11 accesa", "regole di base diverse dai due lati", "altro (15-16, ...)"]:
    print(f"  {k:38s} {cg[k]:5d} -> {cp[k]:5d}")
pc = lambda a, b: f"{100 * (b - a) / a:+.1f}%" if a else "n/d"
print(f"\nCR0 il metro vede: {cg['tutte']} episodi (soglia 100): {'sì' if cg['tutte'] >= 100 else 'NO'}")
print(f"CR1 episodi {cg['tutte']} -> {cp['tutte']} ({pc(cg['tutte'], cp['tutte'])}, soglia -30%): {'sì' if cp['tutte'] <= 0.7 * cg['tutte'] else 'NO'}")
print(f"CR2 zig-zag alla boa {g['zz']['boa']} -> {p['zz']['boa']} ({pc(g['zz']['boa'], p['zz']['boa'])}, soglia +5%): {'sì' if p['zz']['boa'] <= 1.05 * g['zz']['boa'] else 'NO'}")
for z in ["pre", "via", "boa", "libera"]:
    a, b = g["cont"][z], p["cont"][z]
    print(f"CR3 contatti {z:7s} {a} -> {b} ({pc(a, b)}, soglia +5% e uno): {'sì' if b <= a * 1.05 + 1 else 'NO'}")
lg, lp = sum(s > 60 for s in g["giri"]), sum(s > 60 for s in p["giri"]); mg, mp = statistics.median(g["giri"]), statistics.median(p["giri"])
print(f"CR4 giri oltre 60 s {lg} -> {lp}: {'sì' if lp <= lg else 'NO'}; mediana {mg:.1f} -> {mp:.1f} s ({pc(mg, mp)}): {'sì' if abs(mp - mg) <= 0.1 * mg else 'NO'}")
for z in ["pre", "via"]:
    a, b = g["zz"][z], p["zz"][z]
    print(f"CR5 zig-zag {z} {a} -> {b} ({pc(a, b)}, ±5%): {'sì' if abs(b - a) <= 0.05 * a else 'NO'}")
print(f"CR5 non arrivati {g['nonArr']} -> {p['nonArr']} ({pc(g['nonArr'], p['nonArr'])}, +5%): {'sì' if p['nonArr'] <= 1.05 * g['nonArr'] else 'NO'}")
print(f"(per riferimento: zig-zag in acqua libera {g['zz']['libera']} -> {p['zz']['libera']}, linea {g['zz']['linea']} -> {p['zz']['linea']}; contatti linea {g['cont']['linea']} -> {p['cont']['linea']})")

# ---- criteri BZ del passo 1 (docs/PROPOSTA-VOCE-114-BOE.md «Criteri»); BZ3 (banco F5) e K a parte; BZ8 arrivo mediano non registrato da misura_boe_114.py ----
def cop(f):
    c = collections.Counter()
    for r in open(f, encoding="utf-8"):
        if r.startswith("REG "): j = json.loads(r.split(" ", 3)[3]); [c.update({z: j["conta"]["cop"][z]}) for z in Z]
    return c
if "--bz" in sys.argv:
    cg2, cp2 = cop(sys.argv[1]), cop(sys.argv[2]); a, b = g["zz"]["boa"], p["zz"]["boa"]
    print("\n== criteri BZ")
    print(f"BZ1 zig-zag alla boa {a} -> {b} ({pc(a, b)}, almeno -50%): {'sì' if b <= 0.5 * a else 'NO'}")
    a, b = g["cont"]["boa"], p["cont"]["boa"]; print(f"BZ2 contatti alla boa {a} -> {b} (al più +20%): {'sì' if b <= 1.2 * a else 'NO'}")
    l1, l2 = sum(s > 120 for s in g["giri"]), sum(s > 120 for s in p["giri"])
    print(f"BZ4 giri oltre 60 s {lg} -> {lp}, oltre 120 s {l1} -> {l2}: {'sì' if lp <= lg and l2 <= l1 else 'NO'}")
    print(f"BZ5 mediana del giro {mg:.1f} -> {mp:.1f} s (±10%): {'sì' if abs(mp - mg) <= 0.1 * mg else 'NO'}")
    a, b = cg2["boa"], cp2["boa"]; print(f"BZ6 coppie alla boa {a} -> {b} (al più +20%): {'sì' if b <= 1.2 * a else 'NO'}")
    for k in ("cont", "zz"):
        for z in ("pre", "via", "libera"):
            a, b = g[k][z], p[k][z]; print(f"BZ7 {k} {z} {a} -> {b} ({pc(a, b)}, ±5%): {'sì' if abs(b - a) <= 0.05 * a else 'NO'}")
    print(f"BZ8 non arrivati {g['nonArr']} -> {p['nonArr']} (al più +5%): {'sì' if p['nonArr'] <= 1.05 * g['nonArr'] else 'NO'}")
    if g["fin"] and p["fin"]: a, b = statistics.median(g["fin"]), statistics.median(p["fin"]); print(f"BZ8 arrivo mediano dei rivali {a:.1f} -> {b:.1f} s ({pc(a, b)}, ±1%): {'sì' if abs(b - a) <= 0.01 * a else 'NO'}")
    rb = lambda R: sum('boa' in (e['za'], e['zc']) for e in R); a, b = rb(g['rec']), rb(p['rec']); print(f"CR cessioni reciproche alla boa {a} -> {b} ({pc(a, b)}, almeno -80%): {'sì' if b <= 0.2 * a else 'NO'}")
