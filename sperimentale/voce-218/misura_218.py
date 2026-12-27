# Voce 218 (docs/PROPOSTA-VOCE-218.md §9): varianti a confronto sugli stessi semi, nel gioco vero (allenamento a 24 barche, «guardano tutte», 180 s), in copie temporanee.
# Copia = js/ e index.html del repo + PATCH (se js/ non ce l'ha gia'), poi le costanti della variante (VAR) cambiate nel testo, ognuna trovata una volta sola.
# Per ogni contatto anche «x»: [t, i, j, regola, lato, m dalla boa, colpevole, stati, cede a, secondi dall'ultima virata, velocita', angolo dal vento, decisioni del colpevole negli ultimi 12 s
#   ([secondi prima, scelte permesse sulle stesse mure, scelta permessa sull'altra, ha strambato, frena])]. Legge e basta: controprova --uguali di misura_gioco_216.py fra «0» e il gioco.
# Uso (lettere combinabili): misura_218.py --semi A-B --var 0,s,sr [--casi fiocco:24:tutte] [--vento 6,10,14] [--patch file]      lettore: leggi_218.py
import asyncio, json, os, pathlib, re, shutil, subprocess, sys, tempfile
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]; ARG = sys.argv[1:]
def arg(n, d=None): return ARG[ARG.index(n) + 1] if n in ARG else d
def spegni(*nomi): return {f"{n} = true": f"{n} = false" for n in nomi}
# lettere: s strambata per cedere, r rotta di poppa (STR218, ROT218); v guarda prima di cambiare mure prima del via (VIR218); c cede214 in avvicinamento (AVV218); q dopo la strambata vale la regola 15 (SP15); k correzioni del secondo revisore (COR218); p velocita' prevista piano in avvicinamento (PIANO218). «0» = tutto spento
LETT = {"s": "STR218", "r": "ROT218", "v": "VIR218", "c": "AVV218", "q": "SP15", "k": "COR218", "p": "PIANO218", "w": "VIA45", "o": "OCS_VIC", "i": "OCS218", "b": "DIS218", "u": "SCAG218", "f": "SCAL218", "x": "MEZ218", "z": "UNO218"}   # x, z: §9.40, con e.patch: spazio a chi si cede fra il via e la linea, 1,5 o 1 lunghezza
#   # w, o, g: §9.33, con x.patch: lancio da 45 s, rientro vicino dopo l'anticipo, «sempre avanti» anche prima del via
GIOCO = "srqvckibalged"   # --var gioco: tutte le costanti come nel gioco (confrontata riga per riga con js/ alla 1.4.88: cambiano solo due righe di registrazione). Scrivere le lettere a mano spegne quelle dimenticate: voce 219 §29 ter
def costanti(v): return spegni(*(n for l, n in LETT.items() if v == "0" or l not in v))
PATCH = pathlib.Path(arg("--patch", str(QUI / "s.patch"))).resolve()
sys.path.insert(0, str(QUI.parent / "voce-210")); sys.argv = [sys.argv[0], "--casi", "6f", "--prep", "180"] + (["--solo-via"] if "--solo-via" in ARG else [])   # --solo-via: solo fino a 30 s dopo il via
import misura_210 as M
M.c("allSel.sei = sei;", "allSel.sei = true; allSel.n = String(window.__N); allSel.guida = window.__G;")
M.c("Object.assign(allen.regate[0], { tri, giri, tws,", "Object.assign(allen.regate[0], { v214: window.__G === 'tutte', tri, giri, tws,")
M.c("return { zz:", "return { t216: Math.round(R.t216 || 0), n218: R.n218 || 0, v214: !!R.v214, zzPre: (R.zzR || []).filter(z => z[0] < 0).length, x: (R.contLog || []).map(q => q.x218), zz:")
# vic (§9.27): da 60 s dopo il via, ogni mezzo secondo e finche' il pilota corre: [campioni, rivali entro 30 m, entro 10 m, rivali entro 30 m con una mossa negli ultimi 5 s]
M.c("const CC = [], DOVE = [],", "const VIC = [0, 0, 0, 0], OC = R.boats.map(() => 0), CC = [], DOVE = [],")
M.c("if (passi % 30 === 0 && R.t > 30){ const B = R.boats,", "if (passi % 30 === 0 && R.t >= 60 && me.fin === null && !me.dnf){ VIC[0]++; for (const b of riv) if (b.fin === null && !b.dnf){ const d = Math.hypot(b.S.x - me.S.x, b.S.y - me.S.y); if (d <= 30){ VIC[1]++; if (b.m218 !== undefined && R.t - b.m218 <= 5) VIC[3]++; } if (d <= 10) VIC[2]++; } }\n    if (passi % 30 === 0 && R.t >= 0 && R.t < 180) R.boats.forEach((b, i) => { if (b.ocs) OC[i] += 0.5; });\n    if (passi % 30 === 0 && R.t > 30){ const B = R.boats,")
# lt (§9.37): per ogni rivale [lato, secondo in cui comincia, boe sbagliate fin li'], uno per lato, piu' una riga [99, fine, sbagliate] che chiude il conto anche di chi non finisce il lato (revisore)
M.c("const VIC = [0, 0, 0, 0], OC", "const VIC = [0, 0, 0, 0], LT = R.boats.map(() => []), OC")
M.c("if (passi % 30 === 0 && R.t >= 0 && R.t < 180)", "R.boats.forEach((b, i) => { const L = LT[i], u = L[L.length - 1], l = b.fin !== null ? 9 : b.leg; if (!u || u[0] !== l) L.push([l, +R.t.toFixed(1), b.wrongMarks || 0]); });\n    if (passi % 30 === 0 && R.t >= 0 && R.t < 180)")
M.c("return { t216:", "LT.forEach((L, i) => L.push([99, +R.t.toFixed(1), R.boats[i].wrongMarks || 0])); return { vic: VIC, lt: LT.slice(1), oc: OC.slice(1), t216:")
def copia(v):
    d = pathlib.Path(tempfile.mkdtemp(prefix="v218_")); shutil.copy(ROOT / "index.html", d); shutil.copy(ROOT / "CHANGELOG.md", d); shutil.copytree(ROOT / "js", d / "js")
    for x in ROOT.iterdir():
        if x.is_dir() and x.name in ("font", "fonts", "img", "immagini", "assets"): (d / x.name).symlink_to(x)
    f = d / "js/regate.js"
    if "--patch" in ARG and "AV_PRE" in PATCH.read_text(encoding="utf8") and "VIA45" not in PATCH.read_text(encoding="utf8"):   # v1.4.71.patch: «sempre avanti» prima del via, copia gia' leggera
        subprocess.run(["patch", "-s", "-p1", "-d", str(d), "-i", str(PATCH)], check=True)
    elif "--patch" in ARG and "OCS218 = true" in PATCH.read_text(encoding="utf8"):   # i.patch (§9.36), sopra la 1.4.71
        assert "AV_PRE" in (d / "js/fantasmi.js").read_text(encoding="utf8"), "i.patch vuole il gioco dalla 1.4.71"; subprocess.run(["patch", "-s", "-p1", "-d", str(d), "-i", str(PATCH)], check=True)
    elif "--patch" in ARG and "DIS218 = true" in PATCH.read_text(encoding="utf8"):   # d.patch (§9.37), sopra la 1.4.73
        assert "OCS218 = true" in f.read_text(encoding="utf8"), "d.patch vuole il gioco dalla 1.4.73"
        if "DIS218" not in f.read_text(encoding="utf8"): subprocess.run(["patch", "-s", "-p1", "-d", str(d), "-i", str(PATCH)], check=True)
    elif "--patch" in ARG and "SCAG218 = true" in PATCH.read_text(encoding="utf8"):   # u.patch (§9.38), sopra la 1.4.73
        if "SCAG218" not in f.read_text(encoding="utf8"): subprocess.run(["patch", "-s", "-p1", "-d", str(d), "-i", str(PATCH)], check=True)
    elif "--patch" in ARG and "MEZ218 = true" in PATCH.read_text(encoding="utf8"):   # e.patch (§9.40), sopra la 1.4.74
        assert "DIS218 = true" in f.read_text(encoding="utf8"), "e.patch vuole il gioco dalla 1.4.74"
        if "MEZ218" not in f.read_text(encoding="utf8"): subprocess.run(["patch", "-s", "-p1", "-d", str(d), "-i", str(PATCH)], check=True)
    elif "--patch" in ARG and ("VIA45" if "VIA45" in PATCH.read_text(encoding="utf8") else "avanti218") not in f.read_text(encoding="utf8"): subprocess.run(["patch", "-s", "-p1", "-d", str(d), "-i", str(PATCH)], check=True)
    s = f.read_text(encoding="utf8")
    def c(a, b):
        nonlocal s
        if s.count(a) != 1: raise SystemExit(f"variante {v}: {s.count(a)} volte: {a[:70]}")
        s = s.replace(a, b)
    assert "OCS218" in s or "i" not in v, "la lettera i vuole i.patch"
    assert "DIS218" in s or "b" not in v, "la lettera b vuole d.patch"
    assert "SCAG218" in s or not set(v) & set("uf"), "le lettere u e f vogliono u.patch"
    assert "MEZ218" in s or not set(v) & set("xz"), "le lettere x e z vogliono e.patch"
    assert "VIA45" in s or not set(v) & set("wo"), "le lettere w, o, g vogliono --patch x.patch"
    for a, b in costanti(v).items():
        if a.split()[0] in s: c(a, b)   # una patch piu' vecchia puo' non avere tutte le costanti
    a = "    b.d214 = { h: sc.h, fr: sc.fr, u: sc.u,"
    c(a, "    { const L8 = b.lg218 = b.lg218 || []; L8.push([R.t, ok.filter(c => !c.str).length, ok.filter(c => c.str).length, sc.str ? 1 : 0, sc.fr ? 1 : 0]); while (R.t - L8[0][0] > 12) L8.shift(); }\n" + a)
    a = "R.contLog[R.contLog.length - 1], { g: R.boats.indexOf(guilty),"
    c(a, "R.contLog[R.contLog.length - 1], { x218: [+R.t.toFixed(1), i, j, cc.regola, Math.max(A.leg, B.leg), Math.round(Math.min(999, ...[A, B].map(x => { const mk = boaDi(x); return mk ? Math.hypot(x.S.x - mk.x, x.S.y - mk.y) : 999; }))), R.boats.indexOf(guilty), [A, B].map(x => x.st114 || null), [A, B].map(x => x.cedeA ? R.boats.indexOf(x.cedeA) : -1), [A, B].map(x => x.virT === undefined ? 99 : Math.min(99, Math.round(R.t - x.virT))), [A, B].map(x => +x.S.u.toFixed(1)), [A, B].map(x => Math.round(norm180(windOf(x) - x.S.h))), ((guilty && guilty.lg218) || []).map(q => [+(R.t - q[0]).toFixed(1), ...q.slice(1)]), [A, B].map(x => x.m218 === undefined ? 999 : Math.round(R.t - x.m218))], g: R.boats.indexOf(guilty),")
    if "n" in v:   # n: i pezzi valgono con qualunque numero di barche, non solo 24
        assert s.count("R.boats.length === N216") == 2; s = s.replace("R.boats.length === N216", "R.boats.length >= 6")
    for nome, l in (("DER_P218", "e"), ("DER_S218", "t")):   # e: i pezzi prima del via anche alla Deriva; t: la strambata (s, r, q) anche alla Deriva. Scritte sempre per intero: senza la lettera sono spente anche se nel gioco sono accese
        s, k = re.subn(rf"\b{nome} = (true|false)\b", f"{nome} = {'true' if l in v else 'false'}", s); assert k == 1 or (k == 0 and l not in v), (nome, k)
    f.write_text(s, encoding="utf8")
    g = d / "js/fantasmi.js"
    if g.exists():   # ogni costante si scrive per intero, accesa o spenta: dalla 1.4.68 AVANTI218 e' accesa nel gioco e «senza a» deve spegnerla
        t = g.read_text(encoding="utf8")
        def metti(nome, acceso):
            nonlocal t
            t, n = re.subn(rf"\b{nome} = (true|false)\b", f"{nome} = {'true' if acceso else 'false'}", t); assert n == 1, (nome, n)
        metti("AVANTI218", "a" in v or "m" in v)   # a: i rivali guardano avanti; m: la copia gira ma la mossa non si applica (la gara deve restare identica)
        if "AV_LARGO" in t: metti("AV_LARGO", "l" in v)   # l: niente mosse vicino al giocatore
        if "AV_PRE" in t: metti("AV_PRE", "g" in v)
        if "AV_VIAT" in t: metti("AV_VIAT", "h" in v); metti("AV_META", "j" in v)   # h, j: §9.34, con y.patch: copia piu' leggera prima del via
        else: assert "g" not in v or ("AV_PRE" in t and "VIA45" not in s), "g vuole y.patch o v1.4.71.patch"   # nella 1.4.71 h e j sono sempre accesi
        assert "AV_VIAT" in t or not set(v) & set("hj"), "h e j vogliono y.patch"
        metti("DER_A218", "d" in v)   # d: con a o m, anche alla Deriva
        if "m" in v: assert t.count("b.f218 = a.prova.f; a.risolti++;") == 1; t = t.replace("b.f218 = a.prova.f; a.risolti++;", "a.risolti++;")
        g.write_text(t, encoding="utf8")
    else: assert not set(v) & set("amld"), "manca js/fantasmi.js"
    return d
async def main():
    from playwright.async_api import async_playwright
    a, z = map(int, arg("--semi").split("-")); vv = [GIOCO if v == "gioco" else v for v in arg("--var", "0,s,sr").split(",")]; D = {v: copia(v) for v in vv}
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in map(int, arg("--vento", "6,10,14").split(",")):
                for k in arg("--casi", "fiocco:24:tutte").split(","):
                    for v in vv:
                        barca, n, guida = k.split(":"); errs = []
                        q = await br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e))); q.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                        await q.goto((D[v] / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                        await q.evaluate(f"() => {{ window.__N = {int(n)}; window.__G = '{guida}'; }}")
                        r = await q.evaluate(M.J, [s, w, barca == "fiocco", False, False, True, False]); await q.close()
                        assert r["n"] == int(n) - 1 and r["v214"] == (guida == "tutte") and len(r["x"]) == len(r["cc"])
                        print(json.dumps({"seme": s, "tws": w, "barca": barca, "caso": f"{n}:{guida}", "var": v, **{c: y for c, y in r.items() if c not in M.TOGLI}, "errori": errs[:2]}), flush=True)
        await br.close()
    for d in D.values(): shutil.rmtree(d)
if __name__ == "__main__": asyncio.run(main())
