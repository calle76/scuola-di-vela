# Voce 114 (docs/PROPOSTA-VOCE-114.md §6): lettore dei giri «Misura». Non promuove né boccia: stampa i numeri dei criteri, base contro variante.
#   banco (righe SCENA di tests/banco_precedenze.py, anche --tappa 2): per famiglia zig-zag di rotta (barche con almeno uno), zig-zag del metro vecchio,
#     contatti, tempo perso da chi ha ceduto (mediana), e chi cede nelle scene pulite (Z5: scene in cui l'insieme di chi cede è diverso dalla base)
#   regate (sperimentale/voce-114/misura_114.py): contatti, colpe del pilota, coppie dopo il via, arrivo mediano, zig-zag di rotta, R1 (esperti)
#   sonda: stato delle due barche nei contatti fra rivali (righe con s114)
#   t1: il metro nuovo contro il vecchio (barche F2 col vecchio zig-zag che hanno anche quello di rotta)
# Uso: python3 leggi_114.py banco BASE.txt VARIANTE.txt | regate BASE VAR | sonda FILE | t1 FILE
import collections, json, statistics, sys

def scene(f):
    S = {}
    for r in open(f, encoding="utf-8"):
        if r.startswith("SCENA "): s = json.loads(r[6:]); S[s["seme"]] = s
    return S

def barche(s): return [k for k in "ABCDEFG" if isinstance(s.get(k), dict)]

def banco(fb, fv):
    B, V = scene(fb), scene(fv); comuni = sorted(set(B) & set(V))
    print(f"scene: base {len(B)}, variante {len(V)}, comuni {len(comuni)}")
    for fam in sorted({B[k]["fam"] for k in comuni}):
        ks = [k for k in comuni if B[k]["fam"] == fam]; riga = []
        for nome, S in (("base", B), ("var", V)):
            zr = sum(1 for k in ks for x in barche(S[k]) if S[k][x].get("zigzagR", 0) > 0)
            zv = sum(1 for k in ks for x in barche(S[k]) if S[k][x].get("zigzag"))
            co = sum(len(S[k]["cont"]) for k in ks)
            pe = [S[k][x]["perso"] for k in ks for x in "AB" if x in S[k] and S[k][x].get("cede") and S[k][x].get("perso") is not None]
            ph = [S[k][S[k]["ha0"]]["perso"] for k in ks if S[k].get("ha0") in ("A", "B") and isinstance(S[k].get(S[k]["ha0"]), dict) and S[k][S[k]["ha0"]].get("perso") is not None]  # Z4b (7 dic): chi ha la precedenza
            riga.append(f"{nome}: zzR {zr}, zz vecchio {zv}, contatti {co}, perso da chi cede {round(statistics.median(pe), 2) if pe else '-'} s ({len(pe)}), perso da chi ha la precedenza media {round(statistics.mean(ph), 2) if ph else '-'} s ({len(ph)})")
        pul = [k for k in ks if B[k].get("pulita")]
        dif = sum(1 for k in pul if {x for x in barche(B[k]) if B[k][x].get("cede")} != {x for x in barche(V[k]) if V[k][x].get("cede")})
        print(f"{fam} ({len(ks)} scene): " + " | ".join(riga) + (f" | pulite {len(pul)}, chi cede diverso {dif}" if pul else ""))

def regate(f):
    D = dict(cont=0, pil=0, zr=0, zrPre=0, zzPre=0, zz=0, r1=[], sum=None)
    for r in open(f, encoding="utf-8"):
        p = r.split(" ", 3)
        if p[0] == "CONT": c = json.loads(p[3]); D["cont"] += 1; D["pil"] += c.get("gn") == "Tu"
        elif p[0] == "ZZ": z = json.loads(p[3]); D["zr"] += len(z["zr"]); D["zrPre"] += sum(1 for q in z["zr"] if q[0] < 0); D["zzPre"] += z["zzPre"]; D["zz"] += z["zz"]
        elif p[0] == "FIN":
            z = json.loads(p[3])
            if z["liv"] == "esperti" and z["pil"] is not None: D["r1"] += [x - z["pil"] for x in z["riv"] if x is not None]
        elif r.startswith('{"conf"'):
            s = json.loads(r); D["sum"] = s if D["sum"] is None else {k: (D["sum"][k] + v if isinstance(v, int) and k != "lungo" else D["sum"].get(k)) for k, v in s.items()}
    return D

def regate2(fb, fv):
    for nome, f in (("base", fb), ("var", fv)):
        D = regate(f); s = D["sum"] or {}
        print(f"{nome}: regate {s.get('regate')}, contatti {D['cont']}, colpe del pilota {D['pil']}, coppie dopo il via {s.get('coppie_dopo_via')} (dalle traiettorie {s.get('coppieT')}, {s.get('coppieT_s')} s, con una che cede {s.get('coppieT_cede')}), non arrivati {s.get('non_arrivati')},"
              f" zig-zag di rotta {D['zr']} (prima del via {D['zrPre']}), zig-zag vecchio {D['zz'] + D['zzPre']} (prima {D['zzPre']}),"
              + (f" R1 {statistics.mean(D['r1']):.1f} s su {len(D['r1'])}" if D["r1"] else " R1 -"))
    print("arrivo mediano: si legge dalle righe M4 dei pezzi (una per pezzo):", end=" ")
    for f in (fb, fv):
        m = [json.loads(r)["M4"] for r in open(f, encoding="utf-8") if r.startswith('{"conf"') and json.loads(r)["M4"] is not None]
        print(f"{statistics.median(m):.1f}" if m else "-", end="  ")
    print()

def sonda(f):
    st, ced, n = collections.Counter(), collections.Counter(), 0
    for r in open(f, encoding="utf-8"):
        if r.startswith("SCENA "):
            s = json.loads(r[6:]); L = [(c.get("s114"), c.get("c114")) for c in s["cont"]]
        elif r.startswith("{") and '"stPre"' in r: L = [(c[3], c[4]) for c in json.loads(r)["stPre"]]
        elif r.startswith("CONT "): c = json.loads(r.split(" ", 3)[3]); L = [(c.get("s114"), c.get("c114"))] if c.get("s114") and None not in c["s114"] else []
        else: continue
        for a, b in L:
            n += 1
            st[" + ".join(sorted(x or "?" for x in a)) if a else "senza stato"] += 1
            ced["cedeva " + ("all'altra" if b and 2 in b else "a una terza" if b and 1 in b else "nessuna") if b else "senza dato"] += 1
    print(f"contatti guardati {n}; con lo stato {n - st['senza stato']}")
    for k, v in st.most_common(): print(f"  {v:5d}  {k}")
    for k, v in ced.most_common(): print(f"  {v:5d}  {k}")

def t1(f):
    S = scene(f); F2 = [s for s in S.values() if s["fam"] == "F2"]
    vec = [(s, x) for s in F2 for x in "AB" if s[x].get("zigzag")]; nuo = [(s, x) for s in F2 for x in "AB" if s[x].get("zigzagR", 0) > 0]
    tutti = sum(1 for s in F2 for x in "AB" if s[x].get("zigzag") and s[x].get("zigzagR", 0) > 0)
    print(f"F2: {len(F2)} scene; zig-zag vecchio {len(vec)} barche, di rotta {len(nuo)} barche (soglia >= 100); vecchi ritrovati dal nuovo {tutti} ({100 * tutti / len(vec):.0f}%, soglia 80%)" if vec else "nessuno zig-zag vecchio")

# Sonda dello zig-zag (idea 1, 7 dic): classi in quest'ordine, scritte prima di misurare: 1 correzioni dopo (ft >= 0,2), 2 guida di base (r0 >= 10°),
# 3 cede acceso e spento (oo >= 2), 4 scarto rifatto (fc >= 0,8 e sc >= 2), 5 altro. Causa trovata: una classe >= 50% in F2.
def classe(z):
    if z is None: return "senza riassunto"
    if z["ft"] >= 0.2: return "1 correzioni dopo (" + z["tg"] + ")"
    if z["r0"] >= 10: return "2 guida di base"
    if z["oo"] >= 2: return "3 cede acceso e spento"
    if z["fc"] >= 0.8 and z["sc"] >= 2: return "4 scarto rifatto"
    return "5 altro"

# Tappa 0 del 7 dic: hp = fra gli istanti col «cede» acceso, la parte in cui la barca aveva la precedenza (s2.patch); >= 0,5 conta come «ha la precedenza»
def hp(z):
    if z is None or "hp" not in z: return ""
    return ", cede spento" if z["hp"] is None else ", ha la precedenza" if z["hp"] >= 0.5 else ", deve cedere"

def s3(f):  # S3: nelle scene F2 il segno nuovo concorda con chi ha la precedenza a inizio scena (soglia 80%, solo zig-zag col «cede» acceso)
    n = ok = 0
    for r in open(f, encoding="utf-8"):
        if not r.startswith("SCENA "): continue
        s = json.loads(r[6:])
        if s["fam"] != "F2" or s.get("ha0") not in ("A", "B"): continue
        for z in s.get("zr", []):
            q = z[2] if len(z) > 2 else None
            if q is None or q.get("hp") is None: continue
            n += 1; ok += (q["hp"] >= 0.5) == (z[1] == s["ha0"])
    print(f"S3: {ok} su {n} concordano" + (f" ({100 * ok / n:.0f}%, soglia 80%)" if n else " (nessun caso: non misurato)"))

def dove(f):  # h5s.patch: per gli zig-zag dopo il via di chi deve cedere, quanto erano lontani da boa e linea (lo) e con la decisione bloccata accesa (cd)
    C = collections.Counter()
    for r in open(f, encoding="utf-8"):
        if not r.startswith("ZZ "): continue
        for q in json.loads(r.split(" ", 3)[3])["zr"]:
            z = q[2] if len(q) > 2 else None
            if q[0] < 0 or not z or "lo" not in z or z.get("hp") is None or z["hp"] >= 0.5: continue
            C[(classe(z)[:1], "lontano" if z["lo"] >= 0.5 else "vicino a boa o linea", "bloccata" if z["cd"] >= 0.5 else "libera")] += 1
    n = sum(C.values()); print(f"zig-zag dopo il via di chi deve cedere: {n}")
    for k, v in sorted(C.items()): print(f"    {v:5d} ({100 * v / n:4.0f}%)  classe {k[0]}, {k[1]}, decisione {k[2]}")

def zona(f):  # s3.patch: zig-zag dopo il via per zona (boa verso cui va, boa appena girata, linea, acqua libera; 40 m come lontano98) e per chi crede di cedere; stampa 12 casi alla boa
    C = collections.Counter(); casi = []
    for r in open(f, encoding="utf-8"):
        if not r.startswith("ZZ "): continue
        _, s, k, j = r.split(" ", 3)
        for q in json.loads(j)["zr"]:
            z = q[2] if len(q) > 2 else None
            if q[0] < 0 or not z or "dm" not in z: continue
            zo = "partita in anticipo (ultimi 15 s)" if z.get("oc") else "boa davanti" if z["dm"] is not None and z["dm"] < 40 else "boa appena girata" if z["pm"] is not None and z["pm"] < 40 else "linea" if z["dl"] < 40 else "acqua libera"
            chi = "cede spento" if z.get("hp") is None else "ha la precedenza" if z["hp"] >= 0.5 else "deve cedere"
            C[(zo, chi, classe(z)[:1])] += 1
            if zo == "boa davanti" and len(casi) < 12 and z["ob"] and z["ob"][3] == 0: casi.append((s, k, q[0], q[1], zo, chi, classe(z), z))
    n = sum(C.values()); print(f"zig-zag dopo il via: {n}")
    tot = collections.Counter()
    for (zo, chi, cl), v in C.items(): tot[zo] += v
    for zo, v in tot.most_common(): print(f"  {zo}: {v} ({100 * v / n:.0f}%)")
    for k, v in sorted(C.items()): print(f"    {v:5d}  {k[0]}, {k[1]}, classe {k[2]}")
    print("casi alla boa (seme, regata, t, barca):")
    for c in casi: print("  ", c[:7], {x: c[7][x] for x in ("dm", "lg", "ob", "oo", "sc", "rf", "st")})

def zone(fs):  # soglie per zona (7 dic, PROPOSTA-VOCE-114.md «Soglie per zona»): partenza (prima del via e primi 30 s), boe e linee (dopo, entro 40 m), acqua libera
    for f in fs:
        C = collections.Counter()
        for r in open(f, encoding="utf-8"):
            if not r.startswith("ZZ "): continue
            for q in json.loads(r.split(" ", 3)[3])["zr"]:
                z = q[2] if len(q) > 2 else None
                if q[0] < 30: C["partenza"] += 1
                elif not z or "dm" not in z: C["senza sonda"] += 1
                elif (z["dm"] is not None and z["dm"] < 40) or (z["pm"] is not None and z["pm"] < 40) or z["dl"] < 40: C["boe e linee"] += 1
                else: C["acqua libera"] += 1
        print(f, dict(C), "totale", sum(C.values()))

def zz(f):
    G = collections.defaultdict(collections.Counter)
    for r in open(f, encoding="utf-8"):
        if r.startswith("SCENA "):
            s = json.loads(r[6:]); L = [(s["fam"] + (" ha la precedenza" if z[1] == s.get("ha0") else " deve cedere" if s.get("ha0") else " precedenza ?"), z[2] if len(z) > 2 else None) for z in s.get("zr", [])]
        elif r.startswith("{") and '"zzR"' in r: continue  # F6L: i riassunti sono nella riga grezza solo se il lettore li tiene (vedi sotto)
        elif r.startswith("ZZ "): z = json.loads(r.split(" ", 3)[3]); L = [("regate " + ("prima" if q[0] < 0 else "dopo") + hp(q[2] if len(q) > 2 else None), q[2] if len(q) > 2 else None) for q in z["zr"]]
        elif r.startswith("ZRF "): q = json.loads(r[4:]); L = [("F6L " + ("prima" if q[0] < 0 else "dopo"), q[2] if len(q) > 2 else None)]
        else: continue
        for fam, z in L: G[fam][classe(z)] += 1
    for fam, C in sorted(G.items()):
        n = sum(C.values()); print(f"{fam}: {n} zig-zag")
        for k, v in sorted(C.items()): print(f"    {v:5d} ({100 * v / n:4.0f}%)  {k}")

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "banco": banco(sys.argv[2], sys.argv[3])
    elif c == "regate": regate2(sys.argv[2], sys.argv[3])
    elif c == "sonda": sonda(sys.argv[2])
    elif c == "t1": t1(sys.argv[2])
    elif c == "zz": zz(sys.argv[2])
    elif c == "s3": s3(sys.argv[2])
    elif c == "dove": dove(sys.argv[2])
    elif c == "zona": zona(sys.argv[2])
    elif c == "zone": zone(sys.argv[2:])
