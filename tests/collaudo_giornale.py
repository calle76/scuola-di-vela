# La sfida per il posto ai migliori e la promessa al giornale (voce 224, js/giornale.js, 1.5.5; docs/PROPOSTA-STORIE-PEZZO-3.md): solo ?prova in carriera, stagione corta. Niente regate simulate, tranne G5.
#   G1 (T2, T3) carriere da 4 stagioni coi risultati scritti a mano e tutte le storie accese: ognuna al massimo una volta, una proposta per tappa, una eccezione ai migliori per stagione, {N} e promessa rifatti qui, quote; quante volte ci va il primo in classifica
#   G2 (T1) i pulsanti veri, ogni riga delle tabelle della proposta: testo, momento, finestra chiusa e ricaricata uguale
#   G3 (T4) salvataggi della 1.5.4 a 0-8 regate e davanti alla finestra dei migliori: si finiscono la stagione e quella dopo
#   G4 (T6) finestre a 1360x650, 240 casi coi nomi piu' lunghi: 0 px
#   G5 (T7) la sfida per il posto corsa dal pilota, 3 semi: parte e finisce
# Uso: python tests/collaudo_giornale.py [G1 ... G5]   (BROWSER=firefox)
import collections, math, os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.5.4"; BR = os.environ.get("BROWSER", "chromium"); TUTTE = ["G1", "G2", "G3", "G4", "G5"]; QUALI = sys.argv[1:] or TUTTE
if set(QUALI) - set(TUTTE): sys.exit("prove che non esistono: " + " ".join(sorted(set(QUALI) - set(TUTTE))))
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
PREP = """s => { __seed(s); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu(); }"""
STAG = "([s, es]) => { __seed(s); progress.stagione = ivnStagione(); progress.diario.nuo = { sc: 1, u: 1, es, vista: -1 }; stBozza = null; tor = null; torBozza = null; delete progress.torneo; saveProgress(); }"
REG = "p => { if (tor && tor.fine) tor = null; if (!tor) tor = progress.torneo = torBozza || torNuovo(progress.stagione); torBozza = null; const f = tor.av.map((a, i) => i + 1), x = []; f.splice(p - 1, 0, 0); f.forEach((i, k) => { x[i] = { fin: 500 + k, pp: 0 }; }); torRegistra(x); }"
TXT = "() => document.getElementById('torBody').innerText"; APRI = "() => { __sv.torApri(); }"; SALVO = "() => MEMORIA.getItem(STORE)"
ECC = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return Math.max(b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.ceil(d.getBoundingClientRect().height) - 650); }"
POSTO = "([j, k, riga]) => { const S = progress.stagione; (progress.diario.conti = progress.diario.conti || []); if (riga) progress.diario.conti.push(Object.assign({ s: S.dia || progress.diario.st + 1, j }, riga)); S.tappe[j].po = { g: 'mare', v: 1, k }; tor = null; torBozza = null; saveProgress(); torApri(); }"
FINE = "p => { __sv.run(1 / 60, 30); R.boats.forEach((x, i) => { if (i) x.fin = i < p ? 300 + i : null; }); R.boats[0].fin = R.t = 400; __sv.run(1 / 60, 1); return [R.boats.length, tor.tp, document.getElementById('rDoneText').textContent]; }"
TIRA = "v => { const m = AVV; window.__tira = window.__tira || m.tira; m.tira = (id, k, n, x) => v === null ? window.__tira(id, k, n, x) : v ? AVV.trova(m.SCHEDE[id][k], n)[0] : null; }"
# le tre tappe gia' corse, con te al posto «io» e A, uno del Faro, al posto «lui» (da 0), poi si decide chi va ai migliori; torna A e un altro del Faro
MIG = """([io, lui, A]) => { const S = progress.stagione, f = S.tappe[0].bat.flat().filter(x => x !== '*'); if (!S.dia) S.dia = ++progress.diario.st; A = A || f.find(x => !nuoCir(x)); const B = f.filter(x => !nuoCir(x) && x !== A), o = f.filter(x => nuoCir(x));
  const L = [...o, ...B]; [[io, '*'], [lui, A]].sort((a, b) => a[0] - b[0]).forEach(([k, x]) => L.splice(k, 0, x)); S.tappe.slice(0, 3).forEach(t => { t.ord = L.slice(); t.cont = t.cont || {}; }); delete S.mig; delete S.tappe[3].ord; migChiudi(S, stClassifica(S)); tor = torBozza = null; delete progress.torneo; delete progress.torneoFine; saveProgress(); torApri(); return [A, B[0]]; }"""
ANNO = """s => { const S = progress.stagione; while (stTappa(S)){ tor = progress.torneo = torNuovo(S); for (let k = 0; k < 2; k++) torRegistra([0, 1, 2, 3, 4, 5].map(i => ({ fin: 500 + (i ? i : 2.5), pp: 0 }))); } tor = null; if (S.mig) S.mig.da = 0; delete progress.finaleSp; delete progress.finale;
  __seed(s); progress.stagione = ivnStagione(); tor = torBozza = null; delete progress.torneo; delete progress.torneoFine; saveProgress(); }"""
CARRIERE = """([da, N]) => { const out = [], dadi = () => Math.random(), si = () => dadi() < 0.65 ? 1 : 0; for (let c = 0; c < N; c++){ __seed(da + c); progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = torBozza = stBozza = null; R = null;
  const o = { tappe: [], mig: [] }, forte = dadi() * 500;
  for (let a = 1; a < 5; a++){ delete progress.finaleSp; delete progress.finale; const S = progress.stagione = ivnStagione(); if (a === 1) progress.diario.nuo = dadi() < 0.6 ? { sc: 1, u: 1 } : { sc: 0 };
    for (let j = 0; j < 4; j++){ const T = tor = torNuovo(S); posDecidi(T); progress.torneo = T; const po = S.tappe[j].po, x = { a, j, k: po.k, fr: po.fr || '', prop: 0 }; o.tappe.push(x); if (x.fr) x.frase = lisFraseTesto(T);
      const k = lisAperta(T); if (k){ x.prop++; const q = lisDi(LIS_CAMPO[k][0]); if (!si()) lisNo(k); else if (k === 'gi2') Object.assign(q, { sc2: 1, s2: lisOra(S), j2: j }); else if (['la', 'ce', 'gi'].includes(k)) q.sc = 1; else if (k === 'be') Object.assign(q, { sc: 1, r: { p: 2 }, inv: 1 }); else q[LIS_CAMPO[k][1]] = { p: 1, x: 0, ok: 1, d: 3 }; }
      nuoVista(T); const f = fioAperto(T); if (f){ x.prop++; f.fio = 0; }
      for (let k = 0; k < 2; k++){ const r = [0, ...T.av].map((_, i) => ({ fin: Math.round(5000 + 1000 * dadi() + (i ? 0 : forte - 250)) / 10, pp: 0 })); if (dadi() < 0.2) r[1 + Math.floor(dadi() * 5)].c = 't'; torRegistra(r); if (!k && dadi() < 0.05){ diaLascia(T); delete progress.torneo; tor = null; stChiudiTappa(null); x.via = 1; break; }
        if (!k){ sfDecidi(T); const s = sfAperta(T); if (s){ x.prop++; const ok = dadi() < 0.5 ? 1 : 0; Object.assign(s, { sc: 1, ok, d: ok * 12, sa: AVV.tira('sfida', sfRamo(s), 'saputo') ? 1 : 0 }); } if (posAperto(T)){ x.prop++; po.sc = 0; } } }
      x.pos = S.tappe[j].ord.indexOf('*') + 1;
      if (j === 2){ const m = S.mig, cl = stClassifica(S), F = cl.filter(q => nuoCir(q.id) === 0).map(q => q.id), y = { a, dia: S.dia, cl: cl.map(q => q.id), F, pm: 0 }; o.mig.push(y); tor = torBozza = null; const s = spoAperta(); y.primaP = m.p[0];
        if (s){ y.pm = 1; y.chi = s.chi; if (si()){ const ok = dadi() < 0.5; tor = { tp: 'posS' }; R = { t: 400, boats: [{ fin: ok ? 300 : 320 }, { name: s.chi, fin: 310 }] }; spoArrivo(); R = null; tor = null; y.ok = ok ? 1 : 0; } else { torBozza = null; spoMostra(''); document.getElementById('spoNo').click(); } y.es = (nuoDi() || {}).es || ''; }
        const K = contiDi(), gi = lisDi('gi'); y.p = m.p[0]; y.ecc = m.ecc || ''; y.testo = gioMigTesto(S, m, () => 1); y.conti = JSON.parse(JSON.stringify(K)); y.sf = (sfDi(S) || {}).altro || 0; m.da = 0; } }
    tor = null; }
  o.conti = progress.diario.conti || []; o.es = progress.diario.nuo.es; out.push(o); } return out; }"""
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    if "G3" in QUALI: subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js img | tar -x -C '{td}'", shell=True, check=True)
    def pagina(root=ROOT):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(30000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + "?prova#collaudo"); pg.wait_for_timeout(200); return ctx, pg
    def ricarica(pg): pg.reload(); pg.wait_for_timeout(200); pg.evaluate("() => { __sv.fast(0); __sv.torApri(); }")
    if "G1" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 1); pg.evaluate("() => { window.lisFraseTesto = T => lisRighe(T).join(' '); }"); C = []
        for i in range(20): C += pg.evaluate(CARRIERE, [71000 + 100 * i, 100])
        nat = [t for o in C for t in o["tappe"]]; ids = ("la", "be", "ce", "gi", "pm"); vis = collections.Counter(c["id"] for o in C for c in o["conti"]); dop = sum(sum(c["id"] == i for c in o["conti"]) > 1 for o in C for i in ids)
        chk(len(C) == 2000 and not dop and min(vis[i] for i in ids) > 300, f"G1 ogni storia al massimo una volta in {len(C)} carriere: {dict(vis)}, doppie {dop}"); p = collections.Counter(t["prop"] for t in nat); chk(max(p) == 1 and len(nat) == 32000, f"G1 proposte per tappa {dict(p)}")
        G = [(o, c) for o in C for c in o["conti"] if c["id"] == "gi"]; pos = lambda o, a: [t["pos"] for t in o["tappe"] if t["a"] == a]
        # le stagioni del diario e gli anni coincidono: nessuna stagione lasciata intera
        chk(all(m["a"] == m["dia"] for o in C for m in o["mig"]) and len(C) * 4 == sum(len(o["mig"]) for o in C), "G1 quattro regate dei migliori a carriera")
        n = [c["j"] in (1, 2) and c["n"] == max(1, math.floor(sum(pos(o, c["s"])[:c["j"]]) / c["j"] + .5) - 2) for o, c in G]; chk(all(n) and len({c["n"] for _, c in G}) >= 8, f"G1 {{N}} due posti meglio della media, tappa 2 o 3: {sum(n)} su {len(n)}, valori {sorted({c['n'] for _, c in G})}")
        u = [(pos(o, c["s"])[c["j"]] <= c["n"]) == bool(c["u"]) for o, c in G if c["sc"]] + [(pos(o, c["s2"])[c["j2"]] <= c["n"]) == bool(c["u2"]) for o, c in G if c.get("sc2")]; chk(all(u) and len(u) > 300, f"G1 promessa mantenuta secondo la classifica della tappa: {sum(u)} su {len(u)}")
        r = [(o, c) for o, c in G if c.get("rip") and c["s"] < 4]; d = [[(t["a"], t["j"]) for t in o["tappe"] if t["k"] == "gi2"] for o, c in r]; chk(all(len(x) == 1 and x[0][0] == c["s"] + 1 for x, (_, c) in zip(d, r)) and len(r) > 60 and sum(t["k"] == "gi2" for t in nat) == len(r), f"G1 il giornale ci riprova la stagione dopo, una volta: {len(r)}")
        f = [(o, c, [t for t in o["tappe"] if t["fr"] == "gi"]) for o, c in G if c.get("voce") and (c["s"], c["j"]) < (4, 2)]; chk(all(len(x) == 1 and (c["s"], c["j"]) < (x[0]["a"], x[0]["j"]) and ("ai migliori" in x[0]["frase"]) == (x[0]["j"] < 3) for _, c, x in f) and len(f) > 40, f"G1 «Il giornale ha chiesto a…» detta una volta, dopo: {len(f)}")
        # ai migliori: una eccezione al massimo, e ognuna col suo motivo, rifatti da qui
        M = [(o, m) for o in C for m in o["mig"]]; ecc = collections.Counter(m["ecc"] for _, m in M); male = []
        for o, m in M:
            primo = m["F"][0]; K = {c["id"]: c for c in m["conti"] if c["id"] != "sf"}; g = K.get("gi", {}).get("ef") or {}; motivi = [m["sf"] == 1, K.get("la", {}).get("altro") == 1 and K["la"].get("as") == m["dia"], m["pm"] == 1 and m.get("ok") == 1 or m["ecc"] == "pm" and not m["pm"], g.get("f") == 1 and m["ecc"] == "gi"]
            z = sum(motivi) == (1 if m["ecc"] else 0) and (m["p"] != primo) == bool(m["ecc"])
            if m["ecc"] == "pm" and m["pm"]: z &= m["p"] == "*" and m["chi"] == primo
            if m["ecc"] == "pm" and not m["pm"]: c = K["pm"]; z &= primo == "*" and c["s"] == m["dia"] - 1 and (m["p"] == m["F"][1] if c.get("perso") else c.get("punta") == 1 and m["p"] == c["chi"])
            if m["ecc"] == "gi": z &= 4 * g["s"] + g["j"] < 4 * m["dia"] + 2 and ((m["p"] == "*" == m["F"][1]) if g["te"] else (primo == "*" and m["p"] == m["F"][1]))
            if m["ecc"] in ("pm", "gi") and not m["testo"]: z = False
            if not z: male.append((m["ecc"], m["p"], m["F"][:2], K.get("pm"), K.get("gi")))
        chk(not male and min(ecc[k] for k in ("sf", "la", "pm", "gi")) >= 20, f"G1 una eccezione al massimo per stagione, col suo motivo: {len(M) - len(male)} su {len(M)}, {dict(ecc)} {male[:2]}")
        giusto = [m["pm"] == 1 for _, m in M if m["primaP"] == m["F"][0] and m["F"][1] == "*" and not m["ecc"].replace("pm", "") and m["cl"].index("*") - m["cl"].index(m["F"][0]) <= 3]; fuori = [m for _, m in M if m["pm"] and not (m["F"][1] == "*" and m["cl"].index("*") - m["cl"].index(m["F"][0]) <= 3)]
        chk(not fuori and sum(giusto) == vis["pm"], f"G1 la sfida per il posto solo al secondo del Faro, entro tre posti: {vis['pm']}, fuori regola {len(fuori)}"); q = sum(m["p"] == m["F"][0] for _, m in M); io = [m for _, m in M if "*" in m["F"][:2]]
        chk(q / len(M) >= .75, f"G1 (T3) ai migliori ci va il primo in classifica {q} volte su {len(M)} ({100 * q / len(M):.1f} su 100, almeno 75); quando sei primo o secondo del Faro {sum(m['p'] == m['F'][0] for m in io)} su {len(io)} ({100 * sum(m['p'] == m['F'][0] for m in io) / len(io):.1f})")
        P = [(o, c) for o in C for c in o["conti"] if c["id"] == "pm"]; via = [(o, c) for o, c in P if c.get("via")]; chk(all(c["chi"] == "Davide Lunardi" and c["ok"] == 1 and (o["es"] == "molo" or c["s"] == 4) and (c["s"] == 4 or sum(t["fr"] == "pm" for t in o["tappe"]) == 1) for o, c in via) and len(via) >= 10, f"G1 Lunardi passa al Molo l'anno dopo, e si dice una volta: {len(via)}")
        def quota(nome, L, att, minimo=40):
            n = len(L); k = sum(map(bool, L)); es = math.sqrt(att * (1 - att) / max(1, n)); chk(n >= minimo and abs(k / max(1, n) - att) <= 4 * es, f"G1 quota {nome}: {k} su {n} ({100 * k / max(1, n):.0f} su 100, elenco {100 * att:.0f})")
        g = [c for _, c in G]; quota("mancata, ci riprova", [c["rip"] for c in g if c.get("u") == 0], .5); quota("rifiutata, l'ha chiesto a un altro", [c["voce"] for c in g if not c["sc"]], .35)
        quota("mantenuta, conta ai migliori", [c.get("ef") for c in g if c.get("u") == 1], .5); quota("mancata, conta ai migliori", [c.get("ef") for c in g if c.get("u") == 0 and not c.get("sc2")], .4)
        pm = [c for _, c in P]; quota("sfida persa", [c["perso"] for c in pm if c.get("ok") == 0], .4); quota("lasciato stare, l'anno dopo rimandano chi c'è andato", [c["punta"] for c in pm if c["sc"] == 0], .2); nv = [next(c for c in m["conti"] if c["id"] == "pm") for _, m in M if m["pm"] and m.get("ok") == 1 and m["chi"] == "Davide Lunardi"]; chk(all("via" in c for c in nv), f"G1 vinta con Lunardi: sorteggiata sempre, {len(nv)}"); quota("vinta con Lunardi", [c.get("via") for c in nv], .4, 20); ctx.close()
    ecc = []
    if "G2" in QUALI:
        def giro(nome, seme, passi, es="cresce"):
            ctx, pg = pagina(); ok = []; pg.evaluate(PREP, seme); pg.evaluate(STAG, [seme, es]); C = lambda i: pg.query_selector(i) is not None
            def torna(n):
                t = pg.evaluate(TXT); s = pg.evaluate(SALVO); ecc.append((nome + ", " + n, pg.evaluate(ECC))); pg.click(next(i for i in ("#lisChiudi", "#migChiudi", "#torMenu") if C(i))); pg.evaluate(APRI); a = pg.evaluate(TXT) == t; ricarica(pg)
                b = pg.evaluate(TXT); ok.append((n + ": chiusa e ricaricata uguale", a and b.split("avversari")[0] == t.split("avversari")[0] and pg.evaluate(SALVO) == s)); return t
            passi(pg, ok, C, torna); no = [m for m, v in ok if not v]; chk(not no and len(ok) >= 3, f"G2 {nome}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else "")); ctx.close()
        def tappa(pg, p): pg.evaluate(REG, p); pg.evaluate(REG, p)
        def libera(pg, j): pg.evaluate("j => { progress.stagione.tappe[j].po.k = ''; tor = torBozza = null; saveProgress(); torApri(); }", j)
        CI = "Sei il primo del circolo"
        for via, n, j, p in (("mantenuta alla tappa 2", 10, 1, 1), ("mancata alla tappa 2", 2, 1, 6), ("mantenuta alla tappa 3", 10, 2, 1), ("mancata alla tappa 3", 2, 2, 6), ("da vincere", 1, 1, 6), ("tappa lasciata", 3, 1, 0)):
            def gio(pg, ok, C, torna):
                for _ in range(j): tappa(pg, 3)
                att = pg.evaluate("j => { const S = progress.stagione, p = S.tappe.slice(0, j).map(t => t.ord.indexOf('*') + 1); return [gioNasce(S, j).n, Math.max(1, Math.round(p.reduce((a, b) => a + b, 0) / j) - 2)]; }", j); ok.append((f"N {att}", att[0] == att[1])); cosa = "questa tappa la vinci tu" if n == 1 else f"in questa tappa arrivi fra i primi {n}"
                pg.evaluate("() => { const S = progress.stagione; if (S.mig) S.mig.da = 0; }"); pg.evaluate(POSTO, [j, "gi", {"id": "gi", "n": n}]); t = torna("proposta"); ok.append((f"testo {t[:120]!r}", f"Il giornale del porto: «Scrivo che {cosa}?»" in t and C("#gioSi") and C("#gioNo") and not C("#torGo")))
                pg.evaluate(TIRA, 1); pg.click("#gioSi"); t = torna("dopo il sì"); ok.append(("lo ricorda", f"Il giornale ha scritto che {cosa}." in t and C("#torGo"))); pg.evaluate(TIRA, 1)
                if p: tappa(pg, p); pg.evaluate("() => torMostra()")
                else: pg.evaluate("() => { tor = progress.torneo = torBozza; saveProgress(); torMostra(); }"); pg.click("#torRit")
                t = pg.evaluate(TXT); bene = p == 1; ecc.append(("giornale, fine tappa", pg.evaluate(ECC))); ok.append((f"a fine tappa {t[:260]!r}", ("Il giornale scrive: «L'aveva detto.»" in t) == bene and ("Il giornale ha ristampato la tua frase. Più grande." in t) == (not bene)))
                e = pg.evaluate("() => lisDi('gi')"); ok.append((f"il conto {e}", e["u"] == bene and e["ef"]["te"] == bene and e.get("rip") == (None if bene else 1))); io, lui = (4, 2) if bene else (0, 3); pg.evaluate("() => { spoNasce = () => {}; }")
                if j == 2:
                    A, B = pg.evaluate(MIG, [io, lui, None]); ok.append(("quest'anno è presto", "giornale" not in pg.evaluate(TXT) and "f" not in pg.evaluate("() => lisDi('gi').ef"))); pg.evaluate(ANNO, 78); pg.evaluate("() => { lisDi('gi').rip = 0; }")
                A, B = pg.evaluate(MIG, [io, lui, None]); t = torna("i migliori"); da = "Alla tappa 2" if j == 1 else "L'anno scorso"
                ok.append((f"i migliori {t[:260]!r}", (f"{da} avevi fatto una promessa, e l'hai mantenuta. Al Faro Vecchio hanno letto il giornale: alla regata dei migliori mandano te." in t and C("#migSi")) if bene else (f"{da} avevi fatto una promessa e non l'hai mantenuta. Al Faro Vecchio hanno letto il giornale: alla regata dei migliori va {A}." in t and C("#migAvanti"))))
                pg.evaluate(ANNO, 79); pg.evaluate(MIG, [io, lui, None]); ok.append(("una volta sola", "giornale" not in pg.evaluate(TXT)))
            giro("il giornale, promessa " + via, 201, gio)
        for via in ("mantenuta", "mancata", "rifiutata"):
            def rip(pg, ok, C, torna):
                tappa(pg, 3); tappa(pg, 3); pg.evaluate(ANNO, 80); pg.evaluate("() => { progress.diario.conti = [{ id: 'gi', s: progress.diario.st, j: 2, n: " + ("10" if via == "mantenuta" else "2") + ", sc: 1, u: 0, rip: 1, ef: { te: 0, s: progress.diario.st, j: 2 } }]; }")
                k = pg.evaluate("() => { const S = progress.stagione; return lisDopo(S); }"); ok.append((f"aspetta {k}", k == ["gi2"])); pg.evaluate(POSTO, [0, "gi2", None]); t = torna("ci riprova"); ok.append((f"testo {t[:140]!r}", "Il giornale del porto ci riprova: «Scrivo di nuovo che in questa tappa arrivi fra i primi " in t and C("#grpSi") and C("#grpNo"))); pg.evaluate("() => { spoNasce = () => {}; }")
                if via == "rifiutata": pg.click("#grpNo"); ok.append(("poi la tappa", C("#torGo") and "Il giornale" not in pg.evaluate(TXT))); ok.append(("non torna", pg.evaluate("() => lisDopo(progress.stagione).length") == 0)); return
                pg.click("#grpSi"); ok.append(("lo ricorda", "Il giornale ha scritto che" in pg.evaluate(TXT))); pg.evaluate(TIRA, 0); tappa(pg, 1 if via == "mantenuta" else 6); pg.evaluate("() => torMostra()"); t = pg.evaluate(TXT); ok.append(("a fine tappa", ("L'aveva detto" if via == "mantenuta" else "ristampato") in t)); pg.evaluate(TIRA, None)
                A, B = pg.evaluate(MIG, [0, 3, None]); t = pg.evaluate(TXT); ok.append((f"rimediato solo se mantieni {t[:160]!r}", ("sei tu: 1°" in t) == (via == "mantenuta") and (f"alla regata dei migliori va {A}" in t) == (via == "mancata")))
            giro("il giornale ci riprova, " + via, 202, rip)
        for j in (1, 2):
            def no(pg, ok, C, torna):
                for _ in range(j): tappa(pg, 3)
                pg.evaluate(POSTO, [j, "gi", {"id": "gi", "n": 4}]); pg.evaluate(TIRA, 1); pg.click("#gioNo"); ok.append(("poi la tappa", C("#torGo") and "Il giornale" not in pg.evaluate(TXT))); X = pg.evaluate("() => lisDi('gi').chi"); ok.append((f"uno del Faro {X}", X != "*" and pg.evaluate("x => nuoCir(x)", X) == 0)); pg.evaluate(TIRA, 0); tappa(pg, 3); pg.evaluate("() => { tor = torBozza = null; delete progress.torneoFine; if (progress.stagione.mig) progress.stagione.mig.da = 0; torApri(); }"); libera(pg, j + 1); t = torna("la frase")
                ok.append((f"la frase {t[-700:-300]!r}", f"Il giornale ha chiesto a {X}. Ha risposto: " + ("ai migliori ci vado io." if j == 1 else "la finale la vinco io.") in t))
            giro(f"il giornale, no alla tappa {j + 1}", 203, no)
        for via in ("vinta", "persa", "lasciata stare"):
            def pos_(pg, ok, C, torna):
                L = "Davide Lunardi"; pg.evaluate(MIG, [4, 2, L]); t = torna("la domanda"); ok.append((f"testo {t[:200]!r}", f"Alla regata dei migliori il Faro Vecchio manda uno solo. {L} è davanti a te: 3° in classifica, tu 5°. Chiedi una sfida per il posto?" in t and C("#spoSi") and C("#spoNo") and not C("#migAvanti"))); pg.evaluate(TIRA, 1); cl = pg.evaluate("() => JSON.stringify(stClassifica(progress.stagione))")
                if via == "lasciata stare": pg.click("#spoNo")
                else:
                    pg.click("#spoSi"); pg.evaluate("() => { __sv.run(1 / 60, 30); showMenu(); torApri(); }"); ok.append(("lasciata dal menu si rifà", C("#spoSi"))); pg.click("#spoSi"); r = pg.evaluate(FINE, 1 if via == "vinta" else 2); ok.append((f"corsa {r}", r[:2] == [2, "posS"] and ("Sfida vinta" in r[2] and r[2].endswith("Il posto è tuo.") if via == "vinta" else "Sfida persa" in r[2] and r[2].endswith(f"Il posto resta a {L}.")))); pg.click("#finTor")
                t = torna("chi ci va"); ok.append((f"chi ci va {t[:200]!r}", (f"Hai vinto la sfida con {L}: alla regata dei migliori ci vai tu." in t and C("#migSi")) if via == "vinta" else (f"Il Faro Vecchio manda {L}, 3° in classifica; tu sei 5°." in t and C("#migAvanti") and not C("#migSi")))); ok.append(("classifica com'era", cl == pg.evaluate("() => JSON.stringify(stClassifica(progress.stagione))")))
                if via == "vinta": pg.click("#migSi"); n = pg.evaluate("() => [tor.tp, R.boats.length]"); ok.append((f"poi si corre {n}", n == ["migS", 6])); pg.evaluate("() => { showMenu(); }")
                pg.evaluate(ANNO, 81); pg.evaluate(TIRA, None)
                if via == "vinta":
                    ok.append(("Lunardi al Molo", pg.evaluate("n => [nuoCir(n), nuoForte()]", L) == [1, True])); pg.evaluate(APRI); libera(pg, 0); t = torna("la frase"); ok.append((f"la frase {t[-700:-300]!r}", f"{L} adesso corre per il Molo Lungo. Dice che da voi il posto non è mai sicuro." in t)); return
                A, B = pg.evaluate(MIG, [0, 3, None if via == "persa" else L]); t = torna("l'anno dopo"); ok.append((f"l'anno dopo {t[:260]!r}", C("#migAvanti") and "Sei il primo del circolo, 1° in classifica. " + (f"Ma l'anno scorso hai chiesto la sfida per il posto e l'hai persa: quest'anno il Faro Vecchio manda {A}." if via == "persa" else f"Ma l'anno scorso {L} ha fatto una buona regata dei migliori: il Faro Vecchio rimanda {L}.") in t))
                pg.evaluate(ANNO, 82); pg.evaluate(MIG, [0, 3, None]); ok.append(("una volta sola", C("#migSi") and "sei tu: 1°" in pg.evaluate(TXT))); pg.evaluate(MIG, [4, 2, None]); ok.append(("e la sfida non torna", not C("#spoSi")))
            giro("la sfida per il posto, " + via, 204, pos_)
        def lim(pg, ok, C, torna):
            for io, lui, c in ((4, 2, 1), (5, 2, 1), (6, 2, 0), (0, 3, 0)): # davanti di 2, 3, 4 posti; il primo sei tu
                pg.evaluate("() => { progress.diario.conti = []; }"); pg.evaluate(MIG, [io, lui, None]); ok.append((f"{io} e {lui}", C("#spoSi") == bool(c)))
            pg.evaluate("() => { progress.diario.conti = [{ id: 'gi', s: progress.stagione.dia, j: 1, n: 3, sc: 1, u: 1, ef: { te: 1, s: progress.stagione.dia, j: 1 } }]; }"); pg.evaluate(MIG, [4, 2, None]); ok.append(("col giornale niente sfida", C("#migSi") and not C("#spoSi")))
            r = pg.evaluate("() => { const S = progress.stagione, d = S.dia; S.dia = 5; progress.diario.conti = [{ id: 'sf', s: 5, j: 0, chi: 'x', c: 1, sc: 1, ok: 1, d: 3, sa: 1 }, { id: 'pm', s: 4, j: 2, chi: 'y', sc: 1, ok: 0, perso: 1 }, { id: 'la', s: 3, j: 2, sc: 1, u: 1, male: 1, c: 1, chi: 'z' }]; return d; }"); pg.evaluate(TIRA, 1); pg.evaluate(MIG, [0, 3, None]); q = pg.evaluate("() => [progress.stagione.mig.ecc, lisDi('la').altro, lisDi('pm').fatto, sfDi(progress.stagione).altro || 0]"); ok.append((f"tre insieme: vale la più vecchia {q}", q == ["la", 1, 1, 0])); ok.append(("e si legge quella", "non ha digerito le tue scuse" in pg.evaluate(TXT)))
            def conti(L): pg.evaluate("L => { const D = progress.diario; progress.stagione.dia = D.st = 5; D.conti = L; }", L); pg.evaluate(TIRA, 1); pg.evaluate(MIG, [0, 3, None]); return pg.evaluate("() => [progress.stagione.mig.ecc || '', (lisDi('la') || {}).altro]"), pg.evaluate(TXT)
            la = {"id": "la", "s": 4, "j": 2, "sc": 1, "u": 1, "male": 1, "c": 1, "chi": "z"}; q, t = conti([la, {"id": "pm", "s": 3, "j": 2, "chi": "y", "sc": 1, "ok": 0, "perso": 1}]); ok.append((f"la lamentela più giovane si perde {q}", q == ["pm", 0])); ok.append((f"due anni dopo {t[:200]!r}", "Ma qualche anno fa hai chiesto la sfida per il posto" in t))
            pg.evaluate(ANNO, 83); pg.evaluate(MIG, [0, 3, None]); ok.append(("e non torna", C("#migSi") and pg.evaluate("() => [progress.stagione.mig.ecc || '', lisDi('la').altro]") == ["", 0]))
            q, t = conti([{"id": "gi", "s": 3, "j": 2, "n": 3, "sc": 1, "u": 0, "ef": {"te": 0, "s": 3, "j": 2}}]); ok.append((f"il giornale due anni dopo {t[:200]!r}", q[0] == "gi" and "Qualche anno fa avevi fatto una promessa" in t))
        giro("i limiti", 205, lim); chk(max(e for _, e in ecc) <= 0, f"G2 finestre: eccesso massimo {max(0, max(e for _, e in ecc))} px su {len(ecc)} {[x for x in ecc if x[1] > 0][:4]}")
    if "G3" in QUALI:
        ctxv, pv = pagina(td); ctx, pg = pagina(); pg.evaluate(PREP, 1); fatti = male = davanti = pari = uguali = 0; casi = []; prop = collections.Counter(); storie = collections.Counter()
        for s in range(5):
            for n in range(9):
                pv.evaluate(PREP, 50 + s); pv.evaluate(STAG, [500 + s, "cresce" if s % 2 else "resta"])
                sv = pv.evaluate("""([n, p]) => { const S = progress.stagione; for (let i = 0; i < n; i++){ if (tor && tor.fine) tor = null; if (!tor){ tor = torNuovo(S); posDecidi(tor); progress.torneo = tor; } const f = [1, 2, 3, 4, 5], x = []; f.splice(p - 1, 0, 0); f.forEach((b, k) => { x[b] = { fin: 500 + k, pp: 0 }; }); torRegistra(x);
                  if (tor.ris.length === 1 && i < n - 1){ sfDecidi(tor); const c = sfDi(S); if (c && c.sc === undefined) Object.assign(c, { sc: 1, ok: 1, d: 12, sa: 1 }); if (posAperto(tor)) posAperto(tor).sc = 0; } } if (tor && tor.fine) tor = null; saveProgress(); return MEMORIA.getItem(STORE); }""", [n, 1 + s])
                pg.evaluate("sv => { MEMORIA.setItem(STORE, sv); }", sv); ricarica(pg); md = pg.evaluate("() => migDa()"); davanti += md
                if md or n % 2: ricarica(pv); pari += 1; a, b = pv.evaluate(TXT), pg.evaluate(TXT); uguali += a == b; casi += [] if a == b else [(s, n, a[:200], b[:200])]
                fatti += 1; stag = 0; visti = []
                for _ in range(140):
                    q = pg.evaluate("() => { const i = [...document.querySelectorAll('#torBody button')].filter(b => !b.disabled).map(b => b.id); return ['gioSi', 'grpSi', 'spoNo', 'lamSi', 'cenSi', 'benNo', 'lafNo', 'ivtNo', 'rivNo', 'nuoNo', 'sfNo', 'fioNo', 'cmpNo', 'migNo', 'migAvanti', 'migVai', 'invNo', 'stInizia', 'invApri', 'sfGo', 'torGo', 'finApri', 'stFinale', 'stIndietro'].find(x => i.includes(x)) || i.join(); }"); visti.append(q)
                    if q == "stInizia": stag += 1
                    if stag == 2: break
                    if q == "torGo": pg.evaluate("() => { if (!tor){ tor = progress.torneo = torBozza; torBozza = null; } }"); pg.evaluate(REG, 1 + s); pg.evaluate("() => { if (tor && tor.fine) tor = null; }"); pg.evaluate(APRI)
                    elif "," in q: male += 1; casi.append((s, n, q)); break
                    else: prop[q] += 1; pg.click("#" + q)
                if stag != 2: male += 1; casi.append((s, n, visti[-6:]))
                storie.update(c["id"] for c in pg.evaluate("() => contiDi()"))
        chk(pari >= 20 and uguali == pari, f"G3 tappa a metà o davanti ai migliori: stessa finestra della {RIF} {uguali} su {pari} {casi[:2]}"); chk(fatti == 45 and not male and storie["gi"] >= 5 and storie["pm"] >= 3 and davanti >= 5, f"G3 salvataggi della {RIF} a 0-8 regate: {fatti - male} su {fatti} finiscono quella stagione e la dopo, {davanti} davanti ai migliori; storie {dict(storie)}, pulsanti {dict(prop)} {casi[:3]}"); ctx.close(); ctxv.close()
    if "G4" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 71); F = pg.evaluate("""ecc => { const o = [], misura = eval(ecc), E = ['gi', 'gi2', 'riga', 'voce', 'via', 'fine', 'sfida', 'vinta', 'persa', 'punta', 'te', 'altro']; for (let i = 0; i < 240; i++){ __seed(8000 + i); progress.diario = undefined; const S = progress.stagione = ivnStagione(), D = diaDati(), e = E[i % 12], q = i % 24 < 12, mig = ['sfida', 'vinta', 'persa', 'punta', 'te', 'altro'].includes(e); S.dia = 2; D.st = 2; D.nuo = { sc: 1, u: 1, es: e === 'via' ? 'molo' : 'cresce', vista: -1 };
            const tutti = S.tappe[0].bat.flat().filter(x => x !== '*'), faro = tutti.filter(x => !nuoCir(x)), X = q ? faro.reduce((a, b) => b.length > a.length ? b : a) : faro[i % faro.length], j = mig ? 3 : e === 'via' ? 0 : e === 'voce' ? 2 + (q ? 1 : 0) : 1 + i % 2; D.inv = q ? [{ s: 1, st: i % 48 < 24 ? 15 : 3, r: tutti.reduce((a, b) => b.length > a.length ? b : a), p: 3, x: 2.4, n: 3, rp: 10, rn: 12, sc: 1 }] : [];
            for (let k = 0; k < j; k++){ S.tappe[k].ord = S.tappe[k].bat.flat(); S.tappe[k].cont = {}; } tor = torBozza = null; delete progress.torneo; delete progress.torneoFine; let po = '', fr = ''; const gi = { id: 'gi', s: 2, j, n: 10 }, pm = { id: 'pm', s: 1, j: 2, chi: X };
            if (e === 'gi'){ D.conti = [gi]; po = 'gi'; } if (e === 'gi2'){ D.conti = [Object.assign(gi, { s: 1, sc: 1, u: 0, rip: 1 })]; po = 'gi2'; } if (e === 'riga'){ D.conti = [Object.assign(gi, { sc: 1 }), { id: 'ce', s: 1, j: 1, chi: X, sc: 0, voce: 1 }]; po = 'gi'; fr = 'ce'; } if (e === 'voce'){ D.conti = [Object.assign(gi, { j: j - 1, sc: 0, voce: 1, chi: X })]; fr = 'gi'; } if (e === 'via'){ D.conti = [Object.assign(pm, { chi: NUO, sc: 1, ok: 1, d: 3, via: 1 })]; fr = 'pm'; }
            if (mig){ const A = ['Irene Moretto', 'Tommaso Brunelli', 'Lucia Pavan'], fuori = tutti.filter(x => nuoCir(x)); S.mig = { da: 1, p: [['vinta', 'te'].includes(e) ? '*' : X, fuori[0], fuori[1]], a: A, w: 0 };
              if (e === 'sfida') D.conti = [Object.assign(pm, { s: 2 })]; else if (e === 'vinta'){ D.conti = [Object.assign(pm, { s: 2, sc: 1, ok: 1, d: 4 })]; S.mig.ecc = 'pm'; } else if (e === 'persa' || e === 'punta'){ D.conti = [Object.assign(pm, e === 'persa' ? { sc: 1, ok: 0, perso: 1 } : { sc: 0, punta: 1 }, { fatto: 1 })]; S.mig.ecc = 'pm'; } else { D.conti = [Object.assign(gi, { s: 1, j: 2, sc: 1, u: 1, ef: { te: e === 'te' ? 1 : 0, s: 1, j: 2, f: 1 } })]; S.mig.ecc = 'gi'; } }
            else S.tappe[j].po = Object.assign({ g: 'mare', v: 1, k: po }, fr ? { fr } : {});
            if (e === 'fine'){ D.conti = [Object.assign(gi, { sc: 1, u: q ? 1 : 0 })]; const T = tor = torNuovo(S); T.ris = [0, 1].map(() => [0, 1, 2, 3, 4, 5].map(b => ({ fin: 500 + b, pp: 1 }))); T.fine = { pos: 1, mer: 6, nuovi: ['oro: Coppa di tappa', 'premio Partenza perfetta', 'premio Rimonta', 'premio Fair play'], perche: ['x'] }; progress.torneoFine = T; S.tappe[j].ord = S.tappe[j].bat.flat(); }
            __sv.torApri(); if (document.getElementById('torTitle').textContent === 'Il circuito') document.getElementById('stIndietro').click(); /* il Coach prima dell'ultima tappa */ /* la nota esce solo dopo una regata recuperata: a tappa finita o ai migliori, mai prima della regata 1 */ if (q && (mig || e === 'fine')) torMostra('La regata 2 è stata chiusa di colpo: vale il tuo arrivo.'); o.push([e, misura(), document.getElementById('torBody').innerText]); } return o; }""", ECC)
        CERCA = {"gi": "«Scrivo che", "gi2": "ci riprova", "riga": "Il giornale ha scritto che", "voce": "Il giornale ha chiesto a", "via": "non è mai sicuro", "fine": "Il giornale ", "sfida": "Chiedi una sfida", "vinta": "Hai vinto la sfida con", "persa": "l'hai persa", "punta": "rimanda", "te": "mandano te", "altro": "hanno letto il giornale"}; M = collections.defaultdict(list); no = [(e, t[:160]) for e, _, t in F if CERCA[e] not in t]
        for e, px, _ in F: M[e].append(px)
        chk(len(F) == 240 and not no and len(M) == 12, f"G4 le finestre sono quelle giuste: {len(F) - len(no)} su {len(F)} {no[:3]}"); chk(max(p for _, p, _ in F) <= 0, f"G4 eccesso massimo per finestra { {e: max(0, max(v)) for e, v in M.items()} } px"); ctx.close()
    if "G5" in QUALI:
        q = []
        for s in (1, 2, 3):
            ctx, pg = pagina(); pg.evaluate(PREP, 300 + s); pg.evaluate(STAG, [300 + s, "cresce"]); pg.evaluate(MIG, [4, 2, "Davide Lunardi"]); pg.click("#spoSi")
            q.append(pg.evaluate("() => { const sv = __sv, me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 1800){ sv.pilota(1 / 60); sv.run(1 / 60, 1); } sv.run(1 / 60, 1); return [Math.round(R.t), me.fin !== null, lisDi('pm').sc, document.getElementById('rDoneText').textContent]; }")); ctx.close()
        chk(all(x[1] and x[2] == 1 and "Il posto" in x[3] for x in q) and len(q) == 3, f"G5 la sfida per il posto corsa dal pilota: {q}")
    chk(not err, "nessun errore di pagina" + (f": {err[:3]}" if err else "")); br.close()
print("ESITO:", "TUTTO OK" if not bad else f"{len(bad)} FALLITI"); sys.exit(bool(bad))
