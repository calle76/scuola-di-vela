# Le storie della lista: le lamentele, la beneficenza, la cena (voce 224, js/storie.js, 1.5.4; docs/PROPOSTA-STORIE-PEZZO-2.md): solo ?prova in carriera, stagione corta.
#   S1 (R1, R2, R5) 2000 carriere da 4 stagioni scritte a mano, risposte a caso: ogni storia al massimo una volta, mai nella tappa 1, una proposta per tappa; le lamentele solo dopo un contatto per colpa tua con uno di un altro circolo che corre con te;
#      le conseguenze la stagione dopo e mai perse; le frasi una volta; chi ce l'ha con te per quattro tappe non sfida e non offre; ogni quota entro 4 errori standard da quella dell'elenco
#   S2 i pulsanti veri: ogni storia, si' e no, regate corse fino in fondo o lasciate dal menu; ogni finestra chiusa e ricaricata torna uguale; il testo di ogni frase
#   S3 (R7) salvataggi veri della 1.5.3 a 0-8 regate: si finiscono la stagione e quella dopo, 0 errori
#   S4 (R9) finestre a 1360x650, 300 casi a caso coi nomi piu' lunghi e le righe in piu': 0 px
# Le quote qui sotto sono riscritte a mano: se cambiano nell'elenco (js/avvenimenti.js) questo collaudo lo dice.
# Uso: python tests/collaudo_storie.py [S1 ... S4]   (BROWSER=firefox)
import collections, json, math, os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.5.3"; BR = os.environ.get("BROWSER", "chromium"); TUTTE = ["S1", "S2", "S3", "S4"]; QUALI = sys.argv[1:] or TUTTE
if set(QUALI) - set(TUTTE): sys.exit("prove che non esistono: " + " ".join(sorted(set(QUALI) - set(TUTTE))))
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
SEME += " addEventListener('DOMContentLoaded', () => { if (typeof spoNasce !== 'undefined'){ spoNasce = () => {}; gioNasce = () => null; } });" # 1.5.5: qui si misurano le tre storie da sole; la sfida per il posto e il giornale (js/giornale.js) stanno in collaudo_giornale.py
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
PREP = """s => { __seed(s); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu(); }"""
STAG = "s => { __seed(s); progress.stagione = ivnStagione(); progress.diario.nuo = { sc: 0, es: 'resta', vista: -1 }; stBozza = null; tor = null; torBozza = null; delete progress.torneo; saveProgress(); }"
REG = """([p, tocca]) => { if (tor && tor.fine) tor = null; if (!tor) tor = progress.torneo = torNuovo(progress.stagione); const f = tor.av.map((a, i) => i + 1), x = []; f.splice(p - 1, 0, 0); f.forEach((i, k) => { x[i] = { fin: 500 + k, pp: 0 }; });
  if (tocca) x[1 + tor.av.findIndex(a => a.nome === tocca)].c = 't'; torRegistra(x); }"""
TXT = "() => document.getElementById('torBody').innerText"; APRI = "() => { __sv.torApri(); }"; SALVO = "() => MEMORIA.getItem(STORE)"
ECC = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return Math.max(b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.ceil(d.getBoundingClientRect().height) - 650); }"
# una carriera scritta a mano: si passa da posDecidi e sfDecidi come fa la finestra, le regate sono risultati a caso
CARRIERE = """([da, N]) => { const out = []; for (let c = 0; c < N; c++){ __seed(da + c); progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = torBozza = stBozza = null;
  const o = { tappe: [], mig: [] }, dadi = () => Math.random();
  for (let a = 0; a < 4; a++){ delete progress.finaleSp; delete progress.finale; const S = progress.stagione = ivnStagione(); if (!a) progress.diario.nuo = { sc: 0 };
    for (let j = 0; j < 4; j++){ const T = tor = torNuovo(S); posDecidi(T); progress.torneo = T; const po = S.tappe[j].po, x = { a: a + 1, j, k: po.k, fr: po.fr || '', prop: 0, av: T.av.map(q => q.nome) }; o.tappe.push(x);
      const v = lisVeloce(T); if (v){ x.prop++; x.sc = v[1]; x.id = v[0]; } nuoVista(T); const f = fioAperto(T); if (f){ x.prop++; f.fio = 0; x.fioC = f.c; }
      for (let k = 0; k < 2; k++){ const r = [0, ...T.av].map(() => ({ fin: Math.round(5000 + 1000 * dadi()) / 10, pp: 0 })); if (dadi() < 0.3) r[1 + Math.floor(dadi() * 5)].c = dadi() < 0.8 ? 't' : 's'; x['c' + k] = T.av.filter((q, i) => (r[i + 1].c || '').includes('t')).map(q => q.nome); torRegistra(r); if (!k && dadi() < 0.08){ x.via = 1; x.c1 = []; diaLascia(T); delete progress.torneo; tor = null; stChiudiTappa(null); if (sfDi(S)) x.off = sfDi(S).off; break; }
        if (!k){ sfDecidi(T); const s = sfAperta(T); if (s){ x.prop++; x.sf = s.c; Object.assign(s, { sc: 1, ok: 1, d: 12, sa: 0 }); } if (posAperto(T)){ x.prop++; po.sc = 0; } } }
      if (S.mig && S.mig.da){ S.mig.da = 0; o.mig.push([a + 1, S.mig.p[0], stClassifica(S).find(q => nuoCir(q.id) === 0).id]); } x.off = (sfDi(S) || {}).off; }
    tor = null; }
  o.conti = progress.diario.conti || []; out.push(o); } return out; }"""
VELOCE = """window.lisVeloce = T => { const k = lisAperta(T); if (!k) return null; const si = Math.random() < 0.6 ? 1 : 0; if (!si){ lisNo(k); return [k, 0]; } const c = lisDi(LIS_CAMPO[k][0]);
  if (k === 'la' || k === 'ce'){ c.sc = 1; saveProgress(); } else if (k === 'laf') c.laf = { p: 1, x: 0 }; else if (k === 'ivt') c.ivt = { p: 1, x: 0 }; else if (k === 'riv') c.es = { ok: 1, d: 3 };
  else { const p = 1 + Math.floor(Math.random() * 4), t = Math.random() < 0.2; tor = { tp: 'benS', av: c.av.map(nome => ({ nome })), ris: [], n: 1 }; const vero = tpScrivi, me = { fin: 100, pp: 0 }; R = { t: 200, boats: [me, ...c.av.map((nome, i) => ({ name: nome, fin: i < p - 1 ? 90 + i : 110 + i, pp: 0, toccate: t && !i ? 't' : '' }))] };
    me.ctl = {}; lisArrivo(); R = null; tor = T; } return [k, 1]; };"""
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    if "S3" in QUALI: subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js img | tar -x -C '{td}'", shell=True, check=True)
    def pagina(root=ROOT):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(30000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + "?prova#collaudo"); pg.wait_for_timeout(200); return ctx, pg
    def ricarica(pg): pg.reload(); pg.wait_for_timeout(200); pg.evaluate("() => { __sv.fast(0); __sv.torApri(); }")
    if "S1" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 1); pg.evaluate("v => { (0, eval)(v); }", VELOCE); C = []
        for i in range(20): C += pg.evaluate(CARRIERE, [61000 + 100 * i, 100])
        X = [(o, {c["id"]: c for c in o["conti"] if c["id"] != "sf"}) for o in C]; vis = collections.Counter(k for _, L in X for k in L); nat = [t for o in C for t in o["tappe"]]
        doppie = sum(len([c for c in o["conti"] if c["id"] == i]) > 1 for o in C for i in ("la", "be", "ce")); chk(len(C) == 2000 and not doppie and min(vis[i] for i in ("la", "be", "ce")) > 400, f"S1 ogni storia al massimo una volta in {len(C)} carriere: {dict(vis)}, doppie {doppie}")
        p = collections.Counter(t["prop"] for t in nat); chk(max(p) == 1 and len(nat) == 32000 and p[1] > 5000, f"S1 proposte per tappa {dict(p)}"); prime = [t for t in nat if t["k"] in ("la", "be", "ce")]; chk(all(t["j"] > 0 for t in prime) and {t["j"] for t in prime} == {1, 2, 3}, f"S1 mai nella tappa 1, {len(prime)} storie nate")
        CIR = {"Giorgio Pellegrini": 1, "Chiara Benedetti": 1, "Luca Ravasi": 1, "Stefano Valli": 1, "Federica Marchi": 2, "Anna Corradini": 2, "Alice Barbieri": 2, "Riccardo Bassi": 2}
        def ok_la(o, c):
            q = [t for t in o["tappe"] if t["a"] == c["s"]]; qui = q[c["j"]]; cir = CIR.get(c["chi"], 1 if c["chi"] == "Davide Lunardi" else 0); tutti = [(t["j"], n) for t in q if t["j"] < c["j"] for n in t["c0"] + t["c1"] if n in qui["av"]]
            return cir == c["c"] != 0 and c["chi"] in qui["av"] and (c["t"], c["chi"]) == [z for z in tutti if z[1] in CIR or z[1] == "Davide Lunardi" == c["chi"]][-1] # il contatto piu' recente
        L = [(o, x["la"]) for o, x in X if "la" in x]; g = sum(ok_la(o, c) for o, c in L); chk(g == len(L), f"S1 le lamentele: contatto per colpa tua in quella stagione, altro circolo, corre con te: {g} su {len(L)}")
        m = [c["u"] == (0 if c["chi"] in t["c0"] + t["c1"] else -1 if t.get("via") else 1) and ("nome" in c) == (c["u"] == 1) for o, c in L if c["sc"] for t in o["tappe"] if t["a"] == c["s"] and t["j"] == c["j"]]; chk(all(m) and {c["u"] for _, c in L if c["sc"]} == {0, 1, -1}, f"S1 lamentele, promessa mantenuta se non l'hai toccato: {sum(m)} su {len(m)}")
        ce = [(o, x["ce"]) for o, x in X if "ce" in x]; chk(all(c["chi"] in next(t for t in o["tappe"] if t["a"] == c["s"] and t["j"] == c["j"])["av"] for o, c in ce) and {c["u"] for _, c in ce if c["sc"]} == {0, 1}, f"S1 la cena con uno che corre con te: {len(ce)}")
        # le conseguenze: tutte la stagione dopo, una volta, nessuna persa
        def dove(o, k): return [(t["a"], t["j"]) for t in o["tappe"] if t["k"] == k]
        def frasi(o, k): return [(t["a"], t["j"]) for t in o["tappe"] if t["fr"] == k]
        att = male = 0; quante = collections.Counter(); casi = []
        for o, x in X:
            for i, k, campo in (("la", "laf", "nome"), ("be", "ivt", "inv"), ("ce", "riv", "riv")):
                c = x.get(i); v = dove(o, k); deve = bool(c and c.get(campo)) and c["s"] < 4; att += deve; quante[k] += len(v); z = len(v) == 1 and v[0][0] == c["s"] + 1 if deve else not v; male += not z
                if not z: casi.append((i, c, v))
            be = x.get("be"); v = frasi(o, "be"); deve = bool(be and (be.get("fig") or be.get("altro"))) and be["s"] < 4; quante["frase be"] += len(v); z = len(v) == 1 and v[0][0] == be["s"] + 1 if deve else not v; male += not z; att += deve
            if not z: casi.append(("be", be, v))
            c = x.get("ce"); v = frasi(o, "ce"); deve = bool(c and c.get("voce")) and (c["s"], c["j"]) < (4, 2); v = [] if c and (c["s"], c["j"]) >= (4, 2) else v;  quante["frase ce"] += len(v); z = len(v) == 1 and (c["s"], c["j"]) < v[0] <= (c["s"] + 1, 2) if deve else not v; male += not z; att += deve
            if not z: casi.append(("ce", c, v))
        chk(att > 800 and not male and min(quante.values()) > 30, f"S1 conseguenze al loro posto {att - male} su {att}: {dict(quante)} {casi[:2]}")
        # chi ce l'ha con te
        ora = lambda a, j: 4 * a + j; ch = [(o, x["la"]) for o, x in X if x.get("la", {}).get("u") == 0]; entro = [t for o, c in ch for t in o["tappe"] if 0 <= ora(t["a"], t["j"]) - ora(c["s"], c["j"]) <= 4]; dopo = [t for o, c in ch for t in o["tappe"] if ora(t["a"], t["j"]) - ora(c["s"], c["j"]) > 4]
        rotte = sum((t.get("sf") == c["c"] or t.get("fioC") == c["c"]) for o, c in ch for t in o["tappe"] if 0 <= ora(t["a"], t["j"]) - ora(c["s"], c["j"]) <= 4); torna = sum(t.get("sf") == c["c"] for o, c in ch for t in o["tappe"] if ora(t["a"], t["j"]) - ora(c["s"], c["j"]) > 4)
        chk(len(ch) >= 25 and not rotte and torna > 0 and any(t.get("sf") for t in entro), f"S1 promessa rotta {len(ch)} volte: nelle quattro tappe dopo il suo circolo sfida o offre {rotte} volte su {len(entro)} tappe, poi torna a sfidare ({torna} su {len(dopo)})")
        ve = [(o, x["la"]) for o, x in X if x.get("la", {}).get("veto")]; chk(len(ve) >= 3 and all(c["ric"] and c["sc"] == 0 and len(frasi(o, "la")) == 1 for o, c in ve), f"S1 «chiunque, ma non te»: {len(ve)} volte, ognuna detta una volta")
        mg = [(c, m) for o, x in X for c in [x.get("la")] if c and c.get("male") for m in o["mig"] if m[0] == c["s"] + 1 and m[2] == "*"]; sc = [m for o, x in X for m in o["mig"] if m[1] != m[2] and not (x.get("la", {}).get("altro") and m[0] == x["la"]["s"] + 1)]
        chk(not sc and all((m[1] != "*") == bool(c.get("altro")) for c, m in mg) and len(mg) > 20, f"S1 ai migliori un altro al posto tuo solo per le scuse, e solo l'anno dopo: {sum(m[1] != '*' for _, m in mg)} su {len(mg)}")
        def quota(nome, L, att):
            n = len(L); k = sum(map(bool, L)); es = math.sqrt(att * (1 - att) / max(1, n)); chk(n >= 40 and abs(k / max(1, n) - att) <= 4 * es, f"S1 quota {nome}: {k} su {n} ({100 * k / max(1, n):.0f} su 100, elenco {100 * att:.0f})")
        la = [c for _, c in L]; ces = [c for _, c in ce]; be = [x["be"] for _, x in X if "be" in x]; cor = [c for c in be if c["sc"]]; bene = lambda c: c["r"]["p"] < 4 and "t" not in c["r"]
        quota("lamentele, il Fiocco", [c["nome"] for c in la if c.get("u") == 1], .5); quota("lamentele, uno dei tuoi", [c["male"] for c in la if c["sc"]], .5); quota("lamentele, se lo ricorda", [c["ric"] for c in la if not c["sc"]], .5); quota("migliori, un altro", [c["altro"] for c, _ in mg], .5)
        quota("beneficenza, primo", [c["inv"] for c in cor if bene(c) and c["r"]["p"] == 1], .6); quota("beneficenza, secondo o terzo", [c["inv"] for c in cor if bene(c) and c["r"]["p"] > 1], .3); quota("beneficenza, brutta figura", [c["fig"] for c in cor if not bene(c)], .5); quota("beneficenza, va un altro", [c["altro"] for c in be if not c["sc"]], .35)
        quota("cena vinta", [c["riv"] for c in ces if c.get("u") == 1], .5); quota("cena persa", [c["riv"] for c in ces if c.get("u") == 0], .5); quota("cena rifiutata", [c["voce"] for c in ces if not c["sc"]], .35)
        # il posto: 65 su 100 quando c'e' una storia adatta. Senza storie uscite, tappe 2-4, senza campo: be e ce ci sono sempre
        r = pg.evaluate("() => { let n = 0, k = 0; const c = {}; for (let i = 0; i < 3000; i++){ __seed(90000 + i); const S = progress.stagione; progress.diario.conti = []; const T = { st: 1 + i % 3, ris: [], av: S.tappe[1 + i % 3].bat[0].slice(1).map(nome => ({ nome })) }; const s = lisNasce(T, S); n++; k += !!s; c[s] = (c[s] || 0) + 1; } return [n, k, c]; }"); chk(abs(r[1] / r[0] - .65) < .035, f"S1 il posto si riempie {r[1]} su {r[0]}: {r[2]}"); ctx.close()
    ecc = []
    if "S2" in QUALI:
        POSTO = """([j, k, riga]) => { const S = progress.stagione; (progress.diario.conti = progress.diario.conti || []); if (riga) progress.diario.conti.push(Object.assign({ s: S.dia || progress.diario.st + 1, j }, riga)); S.tappe[j].po = { g: 'mare', v: 1, k }; tor = null; torBozza = null; saveProgress(); torApri(); }"""
        FINE = "([p, tocca]) => { __sv.run(1 / 60, 30); const b = R.boats; b.forEach((x, i) => { if (i) x.fin = null; }); if (tocca) b[1].toccate = 't'; b.slice(1, p).forEach((x, i) => { x.fin = 300 + i; }); R.boats[0].fin = R.t = 400; __sv.run(1 / 60, 1); return [b.length, tor.tp, document.getElementById('rDoneText').textContent, R.giri ? 1 : 0, !!R.fiocco || !!tor.fio]; }"
        TIRA = "v => { const m = AVV; window.__tira = window.__tira || m.tira; m.tira = (id, k, n, x) => v === null ? window.__tira(id, k, n, x) : v ? AVV.trova(m.SCHEDE[id][k], n)[0] : null; }"
        def giro(nome, seme, passi):
            ctx, pg = pagina(); ok = []; pg.evaluate(PREP, seme); pg.evaluate(STAG, seme); C = lambda i: pg.query_selector(i) is not None
            def torna(n):
                t = pg.evaluate(TXT); s = pg.evaluate(SALVO); ecc.append((nome + ", " + n, pg.evaluate(ECC))); pg.click("#lisChiudi" if C("#lisChiudi") else "#torMenu"); pg.evaluate(APRI); a = pg.evaluate(TXT) == t; ricarica(pg)
                b = pg.evaluate(TXT); ok.append((n + ": chiusa e ricaricata uguale", a and b.split("avversari")[0] == t.split("avversari")[0] and pg.evaluate(SALVO) == s)); return t
            passi(pg, ok, C, torna); no = [m for m, v in ok if not v]; chk(not no and len(ok) >= 3, f"S2 {nome}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else "")); ctx.close()
        def LIBERA(pg, j): pg.evaluate("j => { progress.stagione.tappe[j].po.k = ''; tor = torBozza = null; saveProgress(); torApri(); }", j) # la frase c'e' anche col posto preso da altri: qui si toglie la proposta davanti
        def tappa(pg, p=3, tocca=None):
            pg.evaluate(REG, [p, tocca]); pg.evaluate(REG, [p, None])
        def anno(pg, seme): # la stagione dopo, con la tappa 1 da aprire
            pg.evaluate("() => { const S = progress.stagione; while (stTappa(S)) { tor = progress.torneo = torNuovo(S); for (let k = 0; k < 2; k++) torRegistra([0, 1, 2, 3, 4, 5].map(i => ({ fin: 500 + (i ? i : 2.5), pp: 0 }))); } tor = null; if (S.mig) S.mig.da = 0; delete progress.finaleSp; delete progress.finale; }")
            pg.evaluate("s => { __seed(s); progress.stagione = ivnStagione(); tor = torBozza = null; delete progress.torneo; saveProgress(); }", seme)
        for via in ("mantenuta", "rotta", "lasciate stare"):
            def lam(pg, ok, C, torna):
                X = pg.evaluate("() => progress.stagione.tappe[1].bat[0].find(n => n !== '*' && nuoCir(n) === 1)"); pg.evaluate("n => { const b = progress.stagione.tappe[0].bat; if (!b[0].includes(n)){ const i = b[1].indexOf(n); [b[0][1], b[1][i]] = [b[1][i], b[0][1]]; } }", X); tappa(pg, 3, X)
                ok.append(("nasce lei, col posto riempito", pg.evaluate("() => { const S = progress.stagione, T = torNuovo(S), r = AVV.riempie; AVV.riempie = () => true; const k = lisNasce(T, S); AVV.riempie = r; const c = progress.diario.conti.pop(); return [k, c.chi, c.c, c.t]; }") == ["la", X, 1, 0]))
                pg.evaluate(POSTO, [1, "la", {"id": "la", "chi": X, "c": 1, "t": 0}]); t = torna("proposta"); ok.append((f"testo {t[:90]!r}", f"{X} del Molo Lungo si lamenta di te: vi siete toccati alla tappa 1, e la colpa era tua. Vai a parlarci?" in t and C("#lamSi") and C("#lamNo") and not C("#torGo")))
                if via == "lasciate stare":
                    pg.evaluate(TIRA, 1); pg.click("#lamNo"); t = torna("dopo il no"); ok.append(("si corre e basta", C("#torGo") and X + ":" not in t and pg.evaluate("() => lisDi('la').ric") == 1))
                    pg.evaluate("() => { tor = progress.torneo = torBozza; }"); tappa(pg); pg.evaluate("n => { const S = progress.stagione; progress.diario.conti.push({ id: 'sf', s: S.dia, j: 1, chi: n, c: 1, w: 0, sc: 1, ok: 1, d: 12, sa: 0, off: 1, q: 2 }); tor = torBozza = null; saveProgress(); torApri(); }", X); LIBERA(pg, 2); t = torna("il veto")
                    ok.append((f"il veto {t[:400]!r}", f"Il Molo Lungo cercava qualcuno per una regata col Fiocco. {X} ha detto: chiunque, ma non te." in t and C("#torGo") and pg.evaluate("() => progress.stagione.tappe[2].po.fr") == "la")); ok.append(("niente Fiocco", pg.evaluate("() => sfDi(progress.stagione).off") == 0)); return
                pg.click("#lamSi"); t = torna("dopo il sì"); ok.append(("la risposta", f"{X}: «Va bene, è chiusa. Però in questa tappa stammi lontano.»" in t and C("#torGo"))); pg.evaluate("() => { tor = progress.torneo = torBozza; }"); pg.evaluate(TIRA, 1); tappa(pg, 3, X if via == "rotta" else None); pg.evaluate("() => torMostra()"); t = pg.evaluate(TXT); ecc.append(("lamentele, fine tappa", pg.evaluate(ECC)))
                ok.append(("a fine tappa", (f"{X}: «Ti avevo chiesto una cosa sola.»" in t) == (via == "rotta") and "Tappa 2 di 4" in t)); pg.evaluate("() => { tor = null; }"); anno(pg, 77); pg.evaluate(TIRA, None)
                if via == "rotta": ok.append(("niente Fiocco l'anno dopo", pg.evaluate("() => { torApri(); return progress.stagione.tappe[0].po.k; }") != "laf"))
                else:
                    pg.evaluate("() => { torBozza = null; torApri(); }"); k = pg.evaluate("() => progress.stagione.tappe[0].po.k"); pg.evaluate(POSTO, [0, "laf", None]); t = torna("il Fiocco"); ok.append((f"il Fiocco (posto {k!r})", k in ("laf", "campo") and f"{X} ha fatto il tuo nome al Molo Lungo. Ti fanno provare il loro Fiocco, in una regata." in t)); pg.click("#lafSi"); ok.append(("lasciata dal menu si rifà", pg.evaluate("() => [R.boats.length, R.fiocco || !!tor.fio]") == [6, True])); pg.evaluate("() => { showMenu(); torApri(); }"); ok.append(("torna la domanda", C("#lafSi")))
                    pg.click("#lafSi"); r = pg.evaluate(FINE, [2, False]); ok.append((f"corsa {r}", r[1] == "lafS" and "Arrivato 2° su 6" in r[2] and pg.evaluate("() => lisDi('la').laf") == {"p": 2, "x": 0})); pg.click("#finTor"); ok.append(("poi la tappa", C("#torGo")))
                pg.evaluate("() => { __seed(5); const S = progress.stagione; for (let j = 0; j < 3; j++){ tor = progress.torneo = torNuovo(S); for (let k = 0; k < 2; k++) torRegistra([0, 1, 2, 3, 4, 5].map(i => ({ fin: 500 + i, pp: 0 }))); } }"); """seme rimesso qui (31 dic 2026): fra due evaluate la pagina pesca numeri a caso e il primo in classifica poteva non essere il giocatore"""; a = pg.evaluate("() => [lisDi('la').male, lisDi('la').altro, progress.stagione.mig.p[0]]"); pg.evaluate("() => { const S = progress.stagione, c = lisDi('la'); c.male = 1; delete c.altro; delete S.mig; const t = AVV.tira; AVV.tira = (...x) => t(...x) || { p: 1 }; migChiudi(S, stClassifica(S)); AVV.tira = t; tor = null; saveProgress(); torApri(); }"); t = pg.evaluate(TXT); ecc.append(("lamentele, i migliori", pg.evaluate(ECC)))
                Y = pg.evaluate("() => progress.stagione.mig.p[0]"); ok.append((f"i migliori {a} {t[:200]!r}", Y != "*" and f"Al Faro Vecchio c'è chi non ha digerito le tue scuse al Molo Lungo. Alla regata dei migliori va {Y}." in t and C("#migAvanti")))
            giro("le lamentele, " + via, 101, lam)
        for via, p, tocca in (("primo", 1, False), ("secondo", 2, False), ("ultimo", 4, False), ("primo con un contatto", 1, True), ("passo", 0, False)):
            def ben(pg, ok, C, torna):
                tappa(pg); av = pg.evaluate("() => progress.stagione.tappe[0].bat.flat().filter(x => x !== '*').sort((a, b) => b.length - a.length).slice(0, 3)"); pg.evaluate(POSTO, [1, "be", {"id": "be", "av": av}]); t = torna("proposta")
                ok.append(("testo", "Domenica c'è una regata di beneficenza. Quattro barche, un giro, e mezzo paese sul molo a guardare. Per la classifica non conta. Vai?" in t and C("#benSi") and C("#benNo"))); pg.evaluate(TIRA, 1); cl = pg.evaluate("() => JSON.stringify(stClassifica(progress.stagione))")
                if via == "passo": pg.click("#benNo"); att = "Alla regata a inviti va "
                else:
                    pg.click("#benSi"); pg.evaluate("() => { __sv.run(1 / 60, 30); showMenu(); torApri(); }"); ok.append(("lasciata dal menu si rifà", C("#benSi"))); pg.click("#benSi"); n = pg.evaluate("() => [R.boats.slice(1).map(b => b.name), document.getElementById('torDlg').open]"); r = pg.evaluate(FINE, [p, tocca]); ok.append((f"corsa {r}", n == [av, False] and r[:4] == [4, "benS", f"{p}° su 4.", 1]))
                    c = pg.evaluate("() => lisDi('be')"); ok.append((f"il conto {c}", c["r"]["p"] == p and ("t" in c["r"]) == tocca and ("fig" in c) == (p == 4 or tocca) and ("inv" in c) == (p < 4 and not tocca))); pg.click("#finTor"); att = "prese in pieno " + av[0] if tocca else "arrivò ultimo alla beneficenza? Maledetto quel giorno." if p == 4 else None
                ok.append(("poi la tappa 2, classifica com'era", C("#torGo") and "Tappa 2 di 4" in pg.evaluate(TXT) and cl == pg.evaluate("() => JSON.stringify(stClassifica(progress.stagione))"))); anno(pg, 78); pg.evaluate(TIRA, None)
                if att:
                    pg.evaluate(APRI); LIBERA(pg, 0); t = torna("la frase"); ok.append((f"la frase l'anno dopo {t[-600:]!r}", att in t and C("#torGo"))); f = pg.evaluate("() => progress.stagione.tappe[0].po.fr"); ok.append(("detta", f == "be")); return
                pg.evaluate(APRI); pg.evaluate(POSTO, [0, "ivt", None]); t = torna("l'invito"); ok.append(("l'invito", "Alla beneficenza qualcuno ti ha guardato bene. C'è una regata a inviti: sei barche, i più forti di altri circoli. Una è per te." in t and C("#ivtSi") and "Con te: " in t)); con = t.split("Con te: ")[1].split(".")[0].split(", "); pg.click("#ivtSi")
                n = pg.evaluate("() => R.boats.slice(1).map(b => b.name)"); r = pg.evaluate(FINE, [p, False]); ok.append((f"corsa {r}, {n}", r[0] == 6 and r[1] == "ivtS" and n == con and f"Arrivato {p}° su 6" in r[2] and "Nuovo in bacheca: " + ("oro" if p == 1 else "argento") + ": Coppa della regata a inviti." in r[2])); ok.append(("nessuno del tuo circolo", pg.evaluate("n => n.every(x => nuoCir(x) || !progress.stagione.tappe[0].bat.flat().includes(x))", n)))
                pg.click("#finTor"); ok.append(("poi la tappa", C("#torGo"))); pg.click("#torBac"); ok.append(("in bacheca", "Coppa della regata a inviti" in pg.evaluate(TXT))); ecc.append(("bacheca", pg.evaluate(ECC)))
            giro("la beneficenza, " + via, 102, ben)
        for via in ("vinta", "persa", "rifiutata", "tappa lasciata"):
            def cen(pg, ok, C, torna):
                tappa(pg); X = pg.evaluate("() => { const S = progress.stagione, T = torNuovo(S), io = stClassifica(S).find(x => x.id === '*').tot; return stClassifica(S).filter(x => T.av.some(a => a.nome === x.id)).sort((a, b) => Math.abs(a.tot - io) - Math.abs(b.tot - io))[0].id; }")
                ok.append(("il più vicino in classifica", pg.evaluate("() => { const S = progress.stagione, r = AVV.riempie; let q = null; AVV.riempie = () => true; for (let i = 0; i < 60 && !q; i++){ progress.diario.conti = []; __seed(i); if (lisNasce(torNuovo(S), S) === 'ce') q = progress.diario.conti[0].chi; } AVV.riempie = r; progress.diario.conti = []; return q; }") == X))
                pg.evaluate(POSTO, [1, "ce", {"id": "ce", "chi": X}]); t = torna("proposta"); ok.append(("testo", f"{X}: «Chi arriva dietro in questa tappa paga la cena. Ci stai?»" in t and C("#cenSi") and C("#cenNo"))); pg.evaluate(TIRA, 1)
                pg.click("#cenNo" if via == "rifiutata" else "#cenSi"); ok.append(("poi la tappa", C("#torGo") and "cena" not in pg.evaluate(TXT))); pg.evaluate("() => { tor = progress.torneo = torBozza; }")
                if via == "tappa lasciata": pg.evaluate("() => { saveProgress(); torMostra(); }"); pg.click("#torRit"); t = pg.evaluate(TXT); ecc.append(("tappa lasciata", pg.evaluate(ECC))); ok.append(("hai pagato tu, e si legge subito", pg.evaluate("() => lisDi('ce').u") == 0 and "Stasera paghi tu." in t and "Il circuito" in t))
                else: tappa(pg, 1 if via == "vinta" else 6); pg.evaluate("() => torMostra()"); t = pg.evaluate(TXT); ecc.append(("cena, fine tappa", pg.evaluate(ECC))); ok.append((f"a fine tappa", ("La cena la paga " + X + "." in t) == (via == "vinta") and ("Stasera paghi tu." in t) == (via == "persa")))
                if via == "rifiutata": pg.evaluate("() => { tor = torBozza = null; torApri(); }"); LIBERA(pg, 2); t = pg.evaluate(TXT); ok.append((f"la voce {t[:300]!r}", f"{X} dice in giro che non te la sei sentita." in t and C("#torGo"))); ok.append(("detta alla tappa dopo", pg.evaluate("() => progress.stagione.tappe[2].po.fr") == "ce")); return
                pg.evaluate("() => { tor = null; }"); anno(pg, 79); pg.evaluate(TIRA, None); pg.evaluate(APRI); pg.evaluate(POSTO, [0, "riv", None]); t = torna("la rivincita"); ok.append(("la rivincita", (f"{X} vuole la rivincita, voi due soli. Chi perde paga la cena a tutto il circolo." if via == "vinta" else f"{X} racconta ancora di quella cena. E ha di nuovo fame.") in t and C("#rivSi") and C("#rivNo")))
                pg.click("#rivSi"); r = pg.evaluate(FINE, [1 if via == "vinta" else 2, False]); ok.append((f"la sfida {r}", r[0] == 2 and r[1] == "rivS" and (f"Ha pagato {X}, per tutti. Ha chiesto lo sconto." if via == "vinta" else "Hai pagato per tutti. Hanno preso anche il dolce.") in r[2])); ok.append(("salvata", pg.evaluate("() => lisDi('ce').es.ok") == (1 if via == "vinta" else 0))); pg.click("#finTor"); ok.append(("poi la tappa 1", C("#torGo")))
            giro("la cena, " + via, 103, cen)
        for via, dopo, u in (("toccato", "Ti avevo chiesto una cosa sola.", 0), ("senza contatti", "", -1)): # le lamentele con la tappa lasciata
            def las(pg, ok, C, torna):
                tappa(pg); X = pg.evaluate("() => progress.stagione.tappe[1].bat[0].find(n => n !== '*' && nuoCir(n))"); pg.evaluate(POSTO, [1, "la", {"id": "la", "chi": X, "c": pg.evaluate("n => nuoCir(n)", X), "t": 0}]); pg.click("#lamSi"); pg.evaluate("() => { tor = progress.torneo = torBozza; }"); pg.evaluate(REG, [3, X if u == 0 else None])
                pg.evaluate("() => { progress.stagione.tappe[1].po.k = 'la'; tor.sf = 0; saveProgress(); torMostra(); }"); pg.click("#torRit"); t = pg.evaluate("() => document.getElementById('torDlg').open ? document.getElementById('torBody').innerText : ''"); ok.append(("il conto", pg.evaluate("() => lisDi('la').u") == u)); ok.append((f"la frase {t[-200:]!r}", dopo in t and bool(t) == bool(dopo)))
                ok.append(("il premio no", pg.evaluate("() => lisDi('la').nome") is None)); pg.evaluate("() => { tor = torBozza = null; torApri(); }"); ok.append(("poi la tappa 3", "Tappa 3 di 4" in pg.evaluate(TXT)))
            giro("le lamentele, tappa lasciata, " + via, 104, las)
        ALTRO = "m => { __sv.run(1 / 60, 30); const b = R.boats, me = b[0]; b.forEach((x, i) => { if (i) x.fin = 300 + i; }); if (m === 'squalificato'){ me.dsq = true; b[1].toccate = 't'; me.fin = R.t = 400; } else if (m === 'fuori tempo'){ me.dnf = true; R.t = 700; } else { me.fin = R.t = 290; me.pp = 2; } __sv.run(1 / 60, 1); return document.getElementById('rDoneText').textContent; }"
        for via in ("squalificato", "fuori tempo", "penalità"): # come finisce una regata che non finisce bene
            def male_(pg, ok, C, torna):
                tappa(pg); av = pg.evaluate("() => progress.stagione.tappe[0].bat.flat().filter(x => x !== '*').slice(0, 3)"); pg.evaluate(POSTO, [1, "be", {"id": "be", "av": av}])
                if via != "penalità":
                    pg.click("#benSi"); t = pg.evaluate(ALTRO, via); c = pg.evaluate("() => lisDi('be')"); ok.append((f"beneficenza {t!r} {c}", t == ("Squalificato: non hai fatto i giri di penalità." if via == "squalificato" else "Non sei arrivato in tempo.") and c["r"]["p"] == 4 and "fig" in c and "inv" not in c)); pg.click("#finTor")
                else: pg.click("#benNo")
                pg.evaluate("() => { const c = lisDi('be'); c.sc = 1; c.inv = 1; delete c.ivt; delete c.fig; }"); anno(pg, 80); pg.evaluate(APRI); pg.evaluate(POSTO, [0, "ivt", None]); pg.click("#ivtSi"); t = pg.evaluate(ALTRO, via); c = pg.evaluate("() => lisDi('be').ivt"); co = pg.evaluate("() => (bac().coppe.inv || []).join()")
                ok.append((f"invito {t!r} {c} coppe {co!r}", (c["x"] == 1 and not co) if via != "penalità" else (c["x"] == 0 and 1 < c["p"] and f"Con le penalità sei {c['p']}°." in t and (co != "") == (c["p"] < 4)))); pg.click("#finTor"); ok.append(("poi la tappa", C("#torGo"))); ok.append(("una volta sola", pg.evaluate("() => { tor = torBozza = null; torApri(); return !lisAperta(torBozza); }")))
            giro("regata finita male, " + via, 105, male_)
        chk(max(e for _, e in ecc) <= 0, f"S2 finestre: eccesso massimo {max(0, max(e for _, e in ecc))} px su {len(ecc)} {[x for x in ecc if x[1] > 0][:4]}")
    if "S3" in QUALI:
        ctxv, pv = pagina(td); ctx, pg = pagina(); pg.evaluate(PREP, 1); fatti = male = 0; casi = []; prop = collections.Counter(); storie = collections.Counter()
        for s in range(5):
            for n in range(9):
                pv.evaluate(PREP, 50 + s); pv.evaluate(STAG, 500 + s)
                sv = pv.evaluate("""([n, p]) => { const S = progress.stagione; for (let i = 0; i < n; i++){ if (tor && tor.fine) tor = null; if (!tor){ tor = torNuovo(S); posDecidi(tor); progress.torneo = tor; } const f = [1, 2, 3, 4, 5], x = []; f.splice(p - 1, 0, 0); f.forEach((b, k) => { x[b] = { fin: 500 + k, pp: 0 }; }); if (i % 2) x[1 + i % 5].c = 't'; torRegistra(x);
                  if (tor.ris.length === 1 && i < n - 1){ sfDecidi(tor); const c = sfDi(S); if (c && c.sc === undefined) Object.assign(c, { sc: 1, ok: 1, d: 12, sa: 1 }); if (posAperto(tor)) posAperto(tor).sc = 0; } } if (tor && tor.fine) tor = null; saveProgress(); return MEMORIA.getItem(STORE); }""", [n, 1 + s])
                pg.evaluate("sv => { MEMORIA.setItem(STORE, sv); }", sv); ricarica(pg); fatti += 1; stag = 0; visti = []
                for _ in range(120):
                    q = pg.evaluate("() => { const i = [...document.querySelectorAll('#torBody button')].filter(b => !b.disabled).map(b => b.id); return [['lamSi', 'cenSi', 'benNo', 'lafNo', 'ivtNo', 'rivNo', 'nuoNo', 'sfNo', 'fioNo', 'cmpNo', 'migNo', 'migAvanti', 'migVai', 'invNo', 'stInizia', 'invApri', 'sfGo', 'torGo', 'finApri', 'stFinale', 'stIndietro'].find(x => i.includes(x)) || i.join(), !!(torBozza || tor || {}).finale]; }"); visti.append(q[0])
                    if q[0] == "stInizia": stag += 1
                    if stag == 2: break
                    if q[0] == "torGo": pg.evaluate("() => { if (!tor){ tor = progress.torneo = torBozza; torBozza = null; } }"); pg.evaluate(REG, [1 + s, pg.evaluate("() => tor.finale ? null : tor.av[tor.ris.length].nome")]); pg.evaluate("() => { if (tor && tor.fine) tor = null; }"); pg.evaluate(APRI)
                    elif "," in q[0]: male += 1; casi.append((s, n, q)); break
                    else: prop[q[0]] += 1; pg.click("#" + q[0])
                if stag != 2: male += 1; casi.append((s, n, visti[-6:]))
                storie.update(c["id"] for c in pg.evaluate("() => contiDi()"))
        chk(fatti == 45 and not male and min(storie[k] for k in ("la", "be", "ce")) >= 5, f"S3 salvataggi della {RIF} a 0-8 regate: {fatti - male} su {fatti} finiscono quella stagione e la dopo; storie {dict(storie)}, pulsanti {dict(prop)} {casi[:3]}"); ctx.close(); ctxv.close()
    if "S4" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 71); F = pg.evaluate("""ecc => { const o = [], misura = eval(ecc), lungo = L => L.reduce((a, b) => b.length > a.length ? b : a); for (let i = 0; i < 300; i++){ __seed(7000 + i); progress.diario = undefined; const S = progress.stagione = ivnStagione(), D = diaDati(), j = 1 + i % 3, piu = i % 4 !== 3, lun = piu && !['veto', 'figura', 'contatto', 'altro', 'voce'].includes(['la', 'be', 'ce', 'laf', 'ivt', 'riv', 'risposta', 'veto', 'figura', 'contatto', 'altro', 'voce', 'fineLa', 'fineCe', 'migliori'][i % 15]) && i % 30 < 15; /* la riga di Lunardi e una frase non stanno mai insieme (lisFrase) */ S.dia = 2; D.st = 2; D.nuo = lun ? { sc: 1, u: 1, es: 'molo', m: 1 } : { sc: 0, es: 'resta', vista: -1 };
            const tutti = S.tappe[0].bat.flat().filter(x => x !== '*'), uno = L => i % 2 ? lungo(L) : L[Math.floor(Math.random() * L.length)], fuori = tutti.filter(x => nuoCir(x)), X = uno(fuori), c = nuoCir(X); D.inv = piu ? [{ s: 1, st: i % 2 ? 15 : 3, r: uno(tutti), p: 3, x: 2.4, n: 3, rp: 10, rn: 12, sc: i % 2 ? 0 : 1 }] : [];
            for (let k = 0; k < j; k++){ S.tappe[k].ord = S.tappe[k].bat.flat(); S.tappe[k].cont = {}; } const e = ['la', 'be', 'ce', 'laf', 'ivt', 'riv', 'risposta', 'veto', 'figura', 'contatto', 'altro', 'voce', 'fineLa', 'fineCe', 'migliori'][i % 15], q = i % 30 < 15;
            const io = s => ({ s, j }), la = { id: 'la', chi: X, c, t: 0 }, be = { id: 'be', av: tutti.slice(0, 3) }, ce = { id: 'ce', chi: uno(tutti) }; let po = '', fr = '';
            if (e === 'la'){ D.conti = [Object.assign(la, io(2))]; po = 'la'; } if (e === 'be'){ D.conti = [Object.assign(be, io(2))]; po = 'be'; } if (e === 'ce'){ D.conti = [Object.assign(ce, io(2))]; po = 'ce'; }
            if (e === 'laf'){ D.conti = [Object.assign(la, io(1), { sc: 1, u: 1, nome: 1 })]; po = 'laf'; } if (e === 'ivt'){ D.conti = [Object.assign(be, io(1), { sc: 1, r: { p: 1 }, inv: 1 })]; po = 'ivt'; } if (e === 'riv'){ D.conti = [Object.assign(ce, io(1), { sc: 1, u: q ? 1 : 0, riv: 1 })]; po = 'riv'; }
            if (e === 'risposta'){ D.conti = [Object.assign(la, io(2), { sc: 1 }), Object.assign(ce, io(1), { sc: 0, voce: 1 })]; po = 'la'; if (!lun) fr = 'ce'; } if (e === 'veto'){ D.conti = [Object.assign(la, io(1), { sc: 0, ric: 1, veto: 1 })]; fr = 'la'; } if (e === 'figura' || e === 'contatto'){ D.conti = [Object.assign(be, io(1), { sc: 1, r: e === 'figura' ? { p: 4 } : { p: 1, t: uno(tutti) }, fig: 1 })]; fr = 'be'; }
            if (e === 'altro'){ D.conti = [Object.assign(be, io(1), { sc: 0, altro: 1, chi: uno(tutti) })]; fr = 'be'; } if (e === 'voce'){ D.conti = [Object.assign(ce, io(1), { sc: 0, voce: 1 })]; fr = 'ce'; }
            tor = null; torBozza = null; delete progress.torneo; delete S.mig;
            if (e === 'migliori'){ S.tappe.slice(0, 3).forEach(t => { t.ord = t.bat.flat(); }); const y = tutti.filter(x => !nuoCir(x))[0]; D.conti = [Object.assign(la, { s: 1, j }, { sc: 1, u: 1, male: 1, altro: 1, as: 2 })]; S.mig = { da: 1, p: [y, fuori[0], fuori[1]], a: ['Irene Moretto', 'Tommaso Brunelli', 'Lucia Pavan'], w: 0 }; }
            else S.tappe[j].po = Object.assign({ g: 'mare', v: 1, k: po }, fr ? { fr } : {});
            if (e.startsWith('fine')){ D.conti = [e === 'fineLa' ? Object.assign(la, io(2), { sc: 1, u: 0, male: 1 }) : Object.assign(ce, io(2), { sc: 1, u: q ? 1 : 0, riv: 1 })]; const T = tor = torNuovo(S); T.ris = [0, 1].map(() => [0, 1, 2, 3, 4, 5].map(b => ({ fin: 500 + b, pp: 1 }))); T.fine = { pos: 1, mer: 6, nuovi: ['oro: Coppa di tappa', 'premio Partenza perfetta', 'premio Rimonta', 'premio Fair play'], perche: ['x'] }; progress.torneoFine = T; S.tappe[j].ord = S.tappe[j].bat.flat(); }
            __sv.torApri(); if (e.startsWith('fine')){ tor = tor || null; } /* la nota esce solo con una regata recuperata: qui, a tappa finita */ const nota = 'La regata 2 è stata chiusa di colpo: vale il tuo arrivo.'; if (document.getElementById('torTitle').textContent !== 'Il circuito') torMostra(e.startsWith('fine') && q ? nota : ''); else { document.getElementById('stIndietro').click(); }
            o.push([e, misura(), document.getElementById('torBody').innerText]); } return o; }""", ECC)
        CERCA = {"la": "si lamenta di te", "be": "regata di beneficenza", "ce": "paga la cena", "laf": "ha fatto il tuo nome", "ivt": "Una è per te", "riv": " cena", "risposta": "stammi lontano", "veto": "chiunque, ma non te", "figura": "arrivò ultimo", "contatto": "prese in pieno", "altro": "Alla beneficenza c'era", "voce": "non te la sei sentita", "migliori": "non ha digerito"}
        M = collections.defaultdict(list); giuste = 0
        for e, px, t in F: M[e].append(px); giuste += e.startswith("fine") or CERCA[e] in t
        fin = sum("cosa sola" in t or "cena la paga" in t or "Stasera paghi" in t for e, _, t in F if e.startswith("fine"))
        chk(len(F) == 300 and giuste == 300 and fin == 40, f"S4 le finestre sono quelle giuste: {giuste} su {len(F)}, fine tappa {fin} su 40 {[(e, t[:200]) for e, _, t in F if not e.startswith('fine') and CERCA[e] not in t][:2]}"); chk(max(p for _, p, _ in F) <= 0, f"S4 eccesso massimo per finestra { {e: max(0, max(v)) for e, v in M.items()} } px"); ctx.close()
    chk(not err, "nessun errore di pagina" + (f": {err[:3]}" if err else "")); br.close()
print("ESITO:", "TUTTO OK" if not bad else f"{len(bad)} FALLITI"); sys.exit(bool(bad))
