# Il circolo e il nuovo che ti segue (voce 224, js/nuovo.js, 1.4.97; docs/PROPOSTA-SCELTE-CARRIERA.md §1 septies): solo ?prova in carriera, stagione corta.
#   U1 senza ?prova come la 1.4.96: torneo e allenamento al bit, salvataggio uguale
#   U2 il giro coi pulsanti veri: la proposta alla prima tappa, si' o no, una volta sola; dopo un si' l'uscita in due, poi la tappa; dopo un no subito la tappa; nella tappa nessuno segue
#   U3 in acqua: parte dietro, gia' di bolina; oltre 45 m per 10 s ti ha perso e l'uscita finisce; meno di 10 s no; arrivato con lui dietro ce l'hai fatta; uscita lasciata dal menu: si rifa'. Quanto spesso riesce: sperimentale/voce-224/misura_nuovo.py
#   U4 il caso: 400 estrazioni per caso; se ha imparato cresce quasi sempre, mai sicuro; se ti ha perso e' come aver detto no; deciso una volta sola e salvato; stagione lasciata
#   U5 l'anno dopo: va piu' forte (livello e doti), la riga del Coach una volta sola, silenzio se non e' successo niente, il circolo nuovo in classifica;  U6 tre circoli da quattro, tutti e dodici
#   U7 finestre a 1360x650: 0 px di eccesso;  U8 prima della scelta nessun prezzo ne' avviso; mai «zonale» o «nazionale»;  U9 una carriera di prima: stagione in corso come e' nata, conto aperto col vecchio dodicesimo rispettato
#   U10 (1.4.98) la regata dei migliori, qui dopo la quarta tappa: e' la strada di una stagione che passa alla 1.5.2 con tre tappe gia' corse; dopo la terza: collaudo_posti.py Q4: 200 stagioni finite, ci va il primo di ogni circolo in classifica (rifatto qui in Python), sei nomi diversi;  U11 coi pulsanti: il primo sei tu (si' e regata vera, no), il primo e' un altro, il primo
#   e' Lunardi; poi la finale o l'inverno; ricaricata torna, lasciata dal menu si rifa', una stagione finita prima non ce l'ha; 0 px
# Uso: python tests/collaudo_nuovo.py [U1 ... U11]   (BROWSER=firefox)
import os, pathlib, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
from guida_vecchia import GUIDA_VECCHIA
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.4.96"; BR = os.environ.get("BROWSER", "chromium")
QUALI = sys.argv[1:] or [f"U{i}" for i in range(1, 12)]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
SEME += " addEventListener('DOMContentLoaded', () => { if (typeof AVV !== 'undefined') { AVV.riempie = () => false; if (typeof spoNasce !== 'undefined') spoNasce = () => {}; } });" # 1.5.4: qui le storie della lista (js/storie.js) restano spente: prenderebbero i posti vuoti; le prova collaudo_storie.py
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
PREP = """s => { __seed(s); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu(); }"""
INIZIO = "s => { __seed(s); progress.stagione = ivnStagione(); stBozza = null; tor = null; saveProgress(); __sv.torApri(); }"
TXT = "() => document.getElementById('torBody').innerText"
ECC = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return Math.max(b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.ceil(d.getBoundingClientRect().height) - 650); }"
# l'uscita: tiene la mia barca davanti a lui di d metri per t secondi
TIENI = """([d, t]) => { const R = __sv.R, me = R.boats[0], b = R.boats[1]; for (let k = 0; k < t * 60 && !me.dnf; k++){ const a = b.S.h * D2R; Object.assign(me.S, { x: b.S.x + d * Math.sin(a), y: b.S.y - d * Math.cos(a), u: 1.5, vl: 0, capsized: false }); __sv.run(1 / 60, 1); } return !!me.dnf; }"""
ARRIVA = "() => { const R = __sv.R; R.boats[0].fin = R.t; __sv.run(1 / 60, 1); return document.getElementById('rDoneText').textContent; }"
# una stagione intera coi risultati scritti: p = il mio posto in ogni regata
SCRIVI = """p => { const S = progress.stagione; while (!S.fine){ if (!tor || tor.fine) tor = progress.torneo = torNuovo(S); const f = [1, 2, 3, 4, 5], x = []; f.splice(p - 1, 0, 0); f.forEach((i, k) => { x[i] = { fin: 500 + k, pp: 0 }; }); torRegistra(x); }
  tor = null; if (progress.stagione.mig) progress.stagione.mig.da = 0; if (finAttesa()){ tor = progress.torneo = torNuovoFinale(); while (!tor.fine) torRegistra([0, 1, 2, 3, 4, 5].map(i => ({ fin: 500 + i, pp: 0 }))); tor = null; } saveProgress(); }"""
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    def pagina(root=ROOT, q="?prova"):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(6000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + q + "#collaudo"); pg.wait_for_timeout(200); return ctx, pg
    if "U1" in QUALI:
        subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js img | tar -x -C '{td}'", shell=True, check=True); g = 0
        for j in range(4):
            f = []
            for root in (td, ROOT):
                ctx, pg = pagina(root, ""); pg.evaluate(GUIDA_VECCHIA); pg.evaluate(PREP, 40 + j)
                pg.evaluate("""j => { __seed(900 + j); if (j < 2){ tor = progress.torneo = torNuovo(null, j ? 5 : 3); openItem(['r', 't']); } else { Object.assign(allSel, { tri: j === 3, giri: false, sei: true, n: '6', lungo: false }); allFio = false; allen = allNuovo(); openItem(['r', 'a']); } }""", j)
                r = pg.evaluate("""s => { const sv = __sv, dt = 1 / 60; __seed(s); const R = sv.R, me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); sv.run(dt, 1); } if (!R.all) sv.torChiudi(); return R.boats.map(b => [b.name, b.fin, b.pp || 0, b.S.x, b.S.y, b.S.h].join()).join('|'); }""", 7000 + j)
                f.append((r, re.sub(r'"ver":"[^"]*"', "", pg.evaluate("() => MEMORIA.getItem(STORE)")))); ctx.close()
            g += f[0] == f[1] and "NaN" not in f[0][0]
        f = []
        for root in (td, ROOT): # la carriera senza ?prova: stagione, finestre della tappa e della finale
            ctx, pg = pagina(root, ""); pg.evaluate(PREP, 60); f.append(pg.evaluate("""() => { const o = [], t = () => document.getElementById('torBody').innerHTML; for (const c of ['zon', 'naz']) for (let s = 0; s < 5; s++){ __seed(800 + s); tor = null; torBozza = null; stBozza = null; const S = progress.stagione = stNuova(null, c); o.push(JSON.stringify(torNuovo(S))); __sv.torApri(); o.push(t()); stMostra('', false); o.push(t()); progress.finale = 1; o.push(JSON.stringify(torNuovoFinale())); } return o; }""")); ctx.close()
        f = [[re.sub(r'"ver":"[^"]*"', "", x) for x in y] for y in f]; chk(len(f[0]) == 40 and min(map(len, f[0])) > 100 and f[0] == f[1], f"U1 senza ?prova, carriera: {sum(a == b for a, b in zip(*f))} su 40 fra tappe, finali e finestre come la {RIF}")
        chk(g == 4, f"U1 senza ?prova: regata al bit e salvataggio come la {RIF}: {g} su 4")
    if "U2" in QUALI:
        for via, bot in (("sì, ce la fa", "#nuoSi"), ("sì, ti perde", "#nuoSi"), ("no", "#nuoNo")):
            ok = []; ctx, pg = pagina(); pg.evaluate(PREP, 3); pg.evaluate("() => { __sv.torApri(); stMostra('', true); }"); pg.click("#stInizia"); t = pg.evaluate(TXT); C = lambda i: pg.query_selector(i) is not None
            ok.append(("la proposta prima della prima tappa", "C'è uno nuovo al Faro Vecchio" in t and "Davide Lunardi" in t and not C("#torGo") and C("#nuoSi") and C("#nuoNo") and not C("#nuoGo")))
            pg.click("#nuoChiudi"); pg.evaluate("() => __sv.torApri()"); ok.append(("chiusa senza rispondere: torna", C("#nuoSi"))); pg.reload(); pg.wait_for_timeout(200); pg.evaluate("() => { __sv.fast(0); __sv.torApri(); }"); ok.append(("pagina ricaricata: torna", C("#nuoSi")))
            pg.click(bot); ok.append(("risposta salvata", pg.evaluate("() => JSON.parse(MEMORIA.getItem(STORE)).diario.nuo.sc") == (0 if via == "no" else 1)))
            if via != "no":
                ok.append(("poi l'uscita, non la tappa", C("#nuoGo") and not C("#torGo") and not C("#nuoSi"))); prima = pg.evaluate("() => { const p = JSON.parse(JSON.stringify(progress)); delete p.diario.nuo; return JSON.stringify(p); }"); pg.click("#nuoGo"); x = pg.evaluate("() => [R.boats.map(b => b.name), R.brief, document.getElementById('rRestart').hidden]"); ok.append((f"due barche, e il testo dice cosa fare {x[0]}", len(x[0]) == 2 and x[0][1] == "Davide Lunardi" and "più di 45 metri per 10 secondi" in x[1] and x[2]))
                if via == "sì, ti perde": perso = pg.evaluate(TIENI, [70, 12]); f = pg.inner_text("#rDoneText"); ok.append((f"ti ha perso: {f}", perso and f == "Davide Lunardi ti ha perso."))
                else: pg.evaluate(TIENI, [25, 5]); f = pg.evaluate(ARRIVA); ok.append((f"ce l'hai fatta: {f}", "ti ha seguito fino in fondo" in f))
                pg.wait_for_timeout(150); pg.click("#finTor"); ok.append(("l'esito resta, e il resto del salvataggio non cambia", pg.evaluate("() => JSON.parse(MEMORIA.getItem(STORE)).diario.nuo.u") == (0 if "perde" in via else 1) and prima == pg.evaluate("() => { const p = JSON.parse(JSON.stringify(progress)); delete p.diario.nuo; return JSON.stringify(p); }")))
            ok.append(("adesso la tappa", C("#torGo") and not C("#nuoSi") and not C("#nuoGo"))); pg.click("#torGo"); n = pg.evaluate("() => [R.boats.length, R.boats.some(b => b.segue), R.boats.some(b => b.name === NUO)]"); ok.append((f"tappa a sei con lui, e nessuno segue {n}", n == [6, False, True]))
            no = [m for m, v in ok if not v]; chk(not no, f"U2 {via}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else "")); ctx.close()
    if "U3" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 70); pg.evaluate(INIZIO, 70); VIA = "s => { __seed(s); progress.diario.nuo = { sc: 1 }; nuoCorri(); }"; g = 0
        for j in range(20):
            pg.evaluate(VIA, 700 + j); a = pg.evaluate("() => { const w = b => toWF(b.S.x, b.S.y)[1], [m, b] = R.boats; return [w(b) - w(m), m.leg, b.leg, R.phase, Math.abs(norm180(windOf(m) - m.S.h)), nuoLontano(b)]; }"); g += 10 < a[0] < 20 and a[1:4] == [1, 1, "race"] and abs(a[4] - 48) < 3 and a[5] < 45
        chk(g == 20, f"U3 si parte già di bolina, lui 15 m dietro: {g} su 20")
        x = []; pg.evaluate(VIA, 720); x.append(pg.evaluate(TIENI, [60, 8])); x.append(pg.evaluate(TIENI, [20, 3])); x.append(pg.evaluate("() => R.boats[1].nuoL")); x.append(pg.evaluate(TIENI, [60, 8])); x.append(pg.evaluate("() => progress.diario.nuo.u ?? null")); x.append(pg.evaluate(TIENI, [60, 3])); x.append(pg.evaluate("() => progress.diario.nuo.u"))
        chk(x == [False, False, 0, False, None, True, 0], f"U3 lontano per 8 s no, tornato vicino il conto riparte, 10 s di fila sì: {x}")
        pg.evaluate(VIA, 721); pg.evaluate(TIENI, [20, 5]); pg.evaluate("() => { showMenu(); __sv.torApri(); }"); chk(pg.query_selector("#nuoGo") is not None and pg.evaluate("() => progress.diario.nuo.u ?? null") is None, "U3 uscita lasciata dal menu: si rifà da capo"); ctx.close()
    if "U4" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 5); pg.evaluate(INIZIO, 5)
        r = pg.evaluate("""() => { const S = progress.stagione, D = progress.diario, q = {}; S.fine = { pos: 9 }; S.fine.finV = 'x'; __seed(77);
          for (const [n, x] of [['no', { sc: 0 }], ['ti ha perso', { sc: 1, u: 0 }], ['ha imparato', { sc: 1, u: 1 }]]){ const c = { cresce: 0, molo: 0, resta: 0 }; for (let k = 0; k < 400; k++){ D.nuo = { ...x }; nuoDecidi(); c[D.nuo.es]++; const e = D.nuo.es; nuoDecidi(); if (D.nuo.es !== e) c.cambia = 1; } q[n] = c; }
          D.nuo = { sc: 1, u: 1 }; delete S.fine; nuoDecidi(); q.aperta = D.nuo.es || null; progress.stagione = undefined; nuoDecidi(); q.lasciata = D.nuo.es; D.nuo = {}; nuoDecidi(); q.muta = D.nuo.es || null; D.nuo = { sc: 1 }; nuoDecidi(); q.sospesa = D.nuo.es || null; return q; }""")
        for k, v in r.items(): print("     ", k, v)
        I, P, N = r["ha imparato"], r["ti ha perso"], r["no"]
        chk(all(I[k] > 0 for k in ("cresce", "molo", "resta")) and all(0 < x["molo"] < 400 and x["cresce"] == 0 for x in (P, N)) and abs(P["molo"] - N["molo"]) < 60 and I["cresce"] > 200 and not any("cambia" in x for x in (I, P, N)), "U4 nessun esito automatico; perso è come no; deciso una volta sola")
        chk(r["aperta"] is None and r["lasciata"] in ("cresce", "molo", "resta") and r["muta"] is None and r["sospesa"] is None, "U4 niente a stagione aperta, senza risposta o con l'uscita da fare; una stagione lasciata si decide lo stesso"); ctx.close()
    ECCESSI = []; TESTI = []
    if {"U5", "U7", "U8"} & set(QUALI):
        for es, m in (("cresce", 0), ("molo", 0), ("molo", 1), ("resta", 0)):
            ctx, pg = pagina(); pg.evaluate(PREP, 9); pg.evaluate(INIZIO, 9); TESTI.append(("prima", pg.evaluate(TXT))); ECCESSI.append(("proposta", pg.evaluate(ECC))); pg.evaluate("s => { progress.diario.nuo.sc = 1; __sv.torApri(); }", 0); TESTI.append(("prima", pg.evaluate(TXT))); ECCESSI.append(("uscita", pg.evaluate(ECC))); pg.evaluate("s => { progress.diario.nuo = s ? { sc: 1, u: 1 } : { sc: 0 }; }", m or es == "cresce")
            debole = pg.evaluate("() => { const a = torNuovo(progress.stagione).av.find(x => x.nome === NUO); return [a.liv, a.ai.tr, a.ai.up]; }"); pg.evaluate(SCRIVI, 2)
            pg.evaluate("([es, m]) => { __seed(3); Object.assign(progress.diario.nuo, { es }, m ? { m } : {}); if (es !== 'resta') progress.rivali[NUO].tr = [0, 0]; if (progress.diario.inv) progress.diario.inv.forEach(q => q.sc ??= 0); __sv.torApri(); }", [es, m])
            if pg.query_selector("#invSi"): pg.click("#invNo")
            ECCESSI.append(("inverno " + es, pg.evaluate(ECC))); TESTI.append(("inverno", pg.evaluate(TXT))); pg.evaluate("s => { progress.stagione = ivnStagione(); stBozza = null; tor = null; torBozza = null; __sv.torApri(); }", 1); t = pg.evaluate(TXT); ECCESSI.append(("anno dopo " + es, pg.evaluate(ECC))); TESTI.append(("dopo", t))
            frase = {"cresce0": "Quest'inverno è uscito tutti i giorni", "molo0": "L'ha preso il Molo Lungo", "molo1": "il Molo Lungo l'ha preso con sé", "resta0": None}[es + str(m)]; forte = pg.evaluate("() => { const S = progress.stagione, a = torNuovo(S).av.find(x => x.nome === NUO); return a ? [a.liv, a.ai.tr, a.ai.up] : null; }")
            ok = (frase in t if frase else "l'anno scorso" not in t) and (es == "resta" or forte is not None and forte[0] == "esperti" and forte[1] == [0, 0] and forte[2] < debole[2]) and debole[0] == "principianti"
            prima = t; pg.click("#torGo"); seg = pg.evaluate("() => R.boats.some(b => b.segue)"); pg.evaluate("() => { __sv.torEsci(); showMenu(); tor = null; delete progress.torneo; const S = progress.stagione, b = S.tappe[1].bat; S.tappe[0].ord = [...S.tappe[0].bat.flat()]; const i = b[1].indexOf(NUO); if (i >= 0) [b[0][1], b[1][i]] = [b[1][i], b[0][1]]; __sv.torApri(); }"); t2 = pg.evaluate(TXT)
            pg.evaluate("() => stMostra('', false)"); cl = pg.evaluate("() => [...document.querySelectorAll('table.st tbody tr')].map(r => [r.children[1].innerText, r.children[2].innerText])"); ECCESSI.append(("classifica " + es, pg.evaluate(ECC))); c = dict(cl).get("Davide Lunardi")
            t3 = pg.evaluate("() => { const S = progress.stagione = ivnStagione(), b = S.tappe[0].bat, i = b[1].indexOf(NUO); if (i >= 0) [b[0][1], b[1][i]] = [b[1][i], b[0][1]]; tor = null; torBozza = null; stBozza = null; __sv.torApri(); return document.getElementById('torBody').innerText + (torNuovo(S).av.some(a => a.nome === NUO) ? '' : 'MANCA'); }"); ok = ok and "Tappa 1" in t3.replace("tappa 1", "Tappa 1") and "MANCA" not in t3 and "l'anno scorso" not in t3
            ok = ok and ("(principianti)" in t) == (es == "resta") # il livello solo se vale per tutti
            chk(ok and not seg and "l'anno scorso" not in t2 and c == ("Molo Lungo" if es == "molo" else "Faro Vecchio"), f"U5 {es}{' dopo un sì' if m else ''}: {'la riga del Coach una volta, neanche il terzo anno' if frase else 'silenzio'}, {forte}, non segue più, circolo {c}"); ctx.close()
        if "U7" in QUALI: chk(max(e for _, e in ECCESSI) <= 0, f"U7 finestre nei 1360x650: eccesso massimo {max(0, max(e for _, e in ECCESSI))} px su {len(ECCESSI)}" + str([x for x in ECCESSI if x[1] > 0]))
        if "U8" in QUALI: no = re.compile(r"può|potrebbe|rischi|attent|impar|cresc|l'anno dopo", re.I); a = [t for f, t in TESTI if f == "prima"]; chk(len(a) == 8 and not any(no.search(t) for t in a) and not any(re.search("zonale|nazionale", t) for _, t in TESTI), f"U8 {len(a)} proposte senza prezzo né avviso; «zonale» e «nazionale» in nessuna finestra su {len(TESTI)}")
    if "U6" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 11); g = 0
        for j in range(20):
            r = pg.evaluate("s => { __seed(s); progress.diario = undefined; delete progress.stagione; const S = ivnStagione(), t = S.tappe, c = [0, 0, 0]; t[0].bat.flat().forEach(id => c[nuoCir(id)]++); return { c, mie: t.map(x => x.bat[0].length), tutti: t.every(x => new Set(x.bat.flat()).size === 12), con: [0, 2].every(i => t[i].bat[0].includes(NUO)) }; }", 500 + j); g += r["c"] == [4, 4, 4] and r["mie"] == [6] * 4 and r["tutti"] and r["con"]
        chk(g == 20, f"U6 tre circoli da quattro, batterie da sei senza doppioni, lui con te alle tappe 1 e 3: {g} stagioni su 20"); ctx.close()
    if "U9" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 12); r = pg.evaluate("""() => { __seed(4); const D = diaDati(); D.dod = 'Sara Fontana'; progress.stagione = Object.assign(stNuova(null, 'naz'), { corta: true }); saveProgress(); __sv.torApri(); const a = !!document.getElementById('torGo') && !document.getElementById('nuoSi') && !D.nuo; stMostra('', false); const b = document.getElementById('torBody').innerText;
          D.inv = [{ s: 1, st: 3, r: 'Sara Fontana', n: 2, sc: 1 }]; const x = ivnStagione().tappe[0].bat.flat(), c = x.includes('Sara Fontana') && !x.includes(NUO) && !D.nuo; D.inv.push({ s: 2, st: 0 }); const y = ivnStagione().tappe[0].bat.flat(); return [a, c, y.includes(NUO) && !y.includes('Sara Fontana') && !!D.nuo]; }""")
        chk(r == [True, True, True], f"U9 carriera di prima: stagione in corso com'è nata, il conto aperto tiene il dodicesimo un anno, poi arriva lui {r}"); ctx.close()
        ctx, pg = pagina(); pg.evaluate(PREP, 13); pg.evaluate("() => { __seed(5); diaDati().dod = 'Sara Fontana'; progress.stagione = Object.assign(stNuova(null, 'naz'), { corta: true }); saveProgress(); }"); pg.evaluate(SCRIVI, 1) # l'ordine vero: finale chiusa, si apre la finestra dell'inverno
        r = pg.evaluate("() => { progress.diario.r.forEach(x => { x.c = [['Sara Fontana', 't']]; }); __sv.torApri(); const x = stBozza.tappe[0].bat.flat(), u = progress.diario.inv.at(-1); return [u.st, u.r, x.includes('Sara Fontana'), x.includes(NUO), diaDati().nuo ?? null]; }"); chk(r == [3, "Sara Fontana", True, False, None], f"U9 conto aperto quest'inverno, coi passi veri: resta il dodicesimo di allora {r}"); ctx.close()
        ctx, pg = pagina(); pg.evaluate(PREP, 14); r = pg.evaluate("() => { __seed(6); const S = progress.stagione = stNuova(null, 'zon'); S.tappe.forEach(t => { t.ord = t.bat.flat(); }); S.fine = { pos: 3 }; saveProgress(); stMostra('', true); const x = stBozza.tappe[0].bat.flat(); setModo('libero'); setModo('carriera'); return [x.length, x.includes(NUO), JSON.stringify(diaDati().nuo)]; }"); chk(r == [12, True, "{}"], f"U9 dopo uno zonale finito lui c'è, e resta salvato cambiando modo {r}"); ctx.close()
        ctx, pg = pagina(); pg.evaluate(PREP, 15); pg.evaluate("() => { progress.rivali = progress.rivali || {}; rivaleTr(NUO); progress.rivali[NUO].st = { n: 4, dav: 1, die: 3, con: 0, colpa: 0 }; }"); pg.evaluate(INIZIO, 15); t = pg.evaluate(TXT); chk("nuovo" not in t and "Davide Lunardi, del tuo circolo" in t and pg.evaluate(ECC) <= 0, "U9 se avete già corso insieme non lo chiama nuovo"); ctx.close()
    CIR = {"*": 0, "Andrea Tosi": 0, "Valentina Sartori": 0, "Giorgio Pellegrini": 1, "Chiara Benedetti": 1, "Luca Ravasi": 1, "Stefano Valli": 1, "Federica Marchi": 2, "Anna Corradini": 2, "Alice Barbieri": 2, "Riccardo Bassi": 2}
    # finisce la stagione con un ordine scelto: chi e' primo, secondo...; es: com'e' andata con Lunardi l'anno prima
    CHIUDI = """([s, ordine, nuo]) => { __seed(s); progress.stagione = ivnStagione(); Object.assign(progress.diario.nuo, nuo); const S = progress.stagione, tutti = S.tappe[0].bat.flat(), o = ordine ? [...ordine, ...tutti.filter(x => !ordine.includes(x))] : null; stBozza = null; tor = null; torBozza = null;
      S.tappe.forEach((t, j) => { if (j < 3) t.ord = o || tutti.map(x => [Math.random(), x]).sort((a, b) => a[0] - b[0]).map(x => x[1]); }); const ult = o || tutti.map(x => [Math.random(), x]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
      const v = stEstrai; stEstrai = () => ult.slice(); const T = torNuovo(S), nomi = ['*', ...T.av.map(a => a.nome)], riga = () => nomi.map(n => ({ fin: 500 + ult.indexOf(n), pp: 0 })); T.ris = [riga(), riga()]; try { stChiudiTappa(T); } finally { stEstrai = v; } return [stClassifica(S).map(x => x.id), S.mig, tutti]; }"""
    if "U10" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 21); g = tu = lui = 0; molo = 0
        for j in range(200):
            es = ("cresce", "molo", "resta", None)[j % 4]; r = pg.evaluate(CHIUDI, [3000 + j, None, {"sc": 0, **({"es": es} if es else {})}]); cir = {**CIR, "Davide Lunardi": 1 if es == "molo" else 0}
            att = [next(n for n in r[0] if cir[n] == c) for c in range(3)]; m = r[1]; sei = m["p"] + m["a"]; g += m["p"] == att and len(set(sei)) == 6 and not set(m["a"]) & set(r[2]); tu += att[0] == "*"; lui += "Davide Lunardi" in att; molo += att[1] == "Davide Lunardi"
        chk(g == 200 and tu > 20 and lui > 20 and molo > 0, f"U10 va il primo di ogni circolo in classifica, e tre che corrono altrove: {g} stagioni su 200 (tu {tu} volte, Lunardi {lui}, di cui {molo} per il Molo)"); ctx.close()
    if "U11" in QUALI:
        ecc = 0
        for via, ordine, nuo in (("sei il primo e ci vai", ["*", "Andrea Tosi"], {"sc": 0}), ("sei il primo e lasci il posto", ["*", "Andrea Tosi"], {"sc": 0}), ("primo del circolo, fuori dalla finale", ["Federica Marchi", "Anna Corradini", "Alice Barbieri", "Riccardo Bassi", "Luca Ravasi", "Stefano Valli", "*"], {"sc": 0}), ("il primo è un altro", ["Andrea Tosi", "*"], {"sc": 0}), ("il primo è Lunardi, che hai portato fuori", ["Davide Lunardi", "*"], {"sc": 1, "u": 1, "es": "cresce", "vista": 0}), ("il primo è Lunardi, che non hai portato fuori", ["Davide Lunardi", "*"], {"sc": 0, "es": "resta"})):
            ok = []; ctx, pg = pagina(); pg.evaluate(PREP, 22); pg.evaluate(CHIUDI, [40, ordine, nuo]); C = lambda i: pg.query_selector(i) is not None; pg.evaluate("() => { saveProgress(); __sv.torApri(); }"); t = pg.evaluate(TXT); ecc = max(ecc, pg.evaluate(ECC)); fuori = "fuori" in via and "finale" in via
            ok.append((f"finestra {t[:90]!r}", "La regata dei migliori" in t and not C("#torGo") and not C("#invSi"))); pg.click("#migChiudi"); pg.reload(); pg.wait_for_timeout(200); pg.evaluate("() => { __sv.fast(0); __sv.torApri(); }"); ok.append(("chiusa e ricaricata: torna uguale", pg.evaluate(TXT) == t))
            pg.evaluate("() => { __sv.torApri(); stMostra('', true); }"); ok.append(("dalla «Stagione» non si salta", pg.evaluate(TXT) == t))
            if ordine[0] == "*" or fuori:
                ok.append(("sei tu", "sei tu: " in t and C("#migSi") and C("#migNo") and "l'avevi portato" not in t.lower()))
                if "lasci" in via: pg.click("#migNo")
                else:
                    pg.click("#migSi"); n = pg.evaluate("() => [R.boats.length, R.boats.slice(1).map(b => b.name), document.getElementById('rRestart').hidden]"); m = pg.evaluate("() => progress.stagione.mig"); ok.append((f"sei barche giuste {n}", n[0] == 6 and n[1] == m["p"][1:] + m["a"] and n[2]))
                    pg.evaluate("() => { __sv.run(1 / 60, 60); showMenu(); __sv.torApri(); }"); ok.append(("lasciata dal menu si rifà", C("#migSi"))); pg.click("#migSi")
                    r = pg.evaluate("s => { const sv = __sv, dt = 1 / 60; __seed(s); const R = sv.R, me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); sv.run(dt, 1); } const f = R.boats.map(b => b.fin === null || b.dsq ? 1e9 : b.fin + 0); return { fin: me.fin, posto: 1 + f.filter(x => x < f[0]).length, barche: ranking().map((b, i) => [b.me ? '*' : b.name, i + 1 + (b.pp || 0) * 1.4]), testo: document.getElementById('rDoneText').textContent, r: progress.stagione.mig.r, coppa: ((progress.bacheca || {}).coppe || {}).mig || null }; }", 60)
                    mio = dict(r["barche"])["*"]; ok.append((f"regata vera {r}", r["fin"] is not None and f"Arrivato {r['posto']}° su 6" in r["testo"] and r["r"]["p"] == 1 + sum(x < mio for _, x in r["barche"]) and r["r"]["v"] == min(r["barche"], key=lambda b: b[1])[0] and (r["coppa"] is not None) == (r["r"]["p"] <= 3) == ("Coppa dei migliori" in r["testo"]))); pg.wait_for_timeout(150); pg.click("#finTor")
            else:
                ok.append(("dice chi ci va", f"manda {ordine[0]}, 1° in classifica; tu sei 2°" in t and not C("#migSi") and ("L'avevi portato fuori tu" in t) == ("che hai portato" in via))); pg.click("#migAvanti")
            t = pg.evaluate(TXT); ok.append((f"poi {'l’inverno' if fuori else 'la finale'}: {t[:60]!r}", (C("#invBox") and not C("#torGo")) if fuori else ("La finale del circuito" in t and C("#torGo")))); ecc = max(ecc, pg.evaluate(ECC))
            if not fuori: pg.evaluate(SCRIVI, 2); pg.evaluate("() => { progress.diario.r.forEach(x => { x.s = 1; }); __sv.torApri(); }"); t = pg.evaluate(TXT); ecc = max(ecc, pg.evaluate(ECC))
            ok.append(("la riga d'inverno solo se hai corso", ("regata dei migliori" in t) == ("ci vai" in via or fuori)))
            no = [m for m, v in ok if not v]; chk(not no, f"U11 {via}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else "")); ctx.close()
        # arrivi scritti a mano: primo con una penalita', non arrivato, toccato un rivale; l'arrivo due volte conta una coppa sola; l'inverno conta il contatto
        ctx, pg = pagina(); pg.evaluate(PREP, 24); pg.evaluate(CHIUDI, [42, ["*", "Giorgio Pellegrini"], {"sc": 0}]); r = pg.evaluate("""() => { const S = progress.stagione, out = [], base = JSON.stringify(progress); S.dia = 1;
          for (const [mio, pp, tocca] of [[500, 1, ''], [null, 0, ''], [500, 0, 't']]){ progress = JSON.parse(base); progress.stagione.dia = 1; diaDati().r = []; migCorri(); const R = __sv.R; R.t = 700; R.boats.forEach((b, i) => { b.fin = 510 + i; b.leg = 9; b.pp = 0; b.toccate = ''; }); const me = R.boats[0]; me.fin = mio; me.pp = pp; if (mio === null) me.dnf = true; R.boats[1].toccate = tocca; migArrivo(); const testo = document.getElementById('rDoneText').textContent; migArrivo();
            const m = progress.stagione.mig; out.push([m.r.p, m.r.v, m.r.x, (progress.bacheca && progress.bacheca.coppe.mig) || null, testo, migRiga(progress.stagione), ivnContatti(1, R.boats[1].name), ivnInsieme(progress.stagione, R.boats[1].name), ivnPenali(1), R.boats[1].name]); } return out; }"""); a, b, c = r
        chk(a[:4] == [2, a[9], 0, [0, 1, 0]] and "Con le penalità sei 2°" in a[4] and "sei arrivato 2°. L'ha vinta " + a[9] in a[5] and a[8] == [1, 1] and b[2:4] == [1, None] and "non sei arrivato" in b[5] and c[:4] == [1, "*", 0, [1, 0, 0]] and c[5] == "Hai vinto la regata dei migliori." and c[6] == 1 and c[7] and a[6] == 0, f"U11 arrivi scritti a mano: penalità, non arrivato, contatto {r}"); ctx.close()
        ctx, pg = pagina(); pg.evaluate(PREP, 25); r = pg.evaluate("() => { const c = {}; for (let s = 0; s < 60; s++){ __seed(s); progress.diario = undefined; const S = progress.stagione = ivnStagione(); S.tappe.forEach(t => { t.ord = t.bat.flat(); }); S.fine = { pos: 1 }; migChiudi(S, stClassifica(S)); S.mig.a.forEach((n, i) => { (c[n] = c[n] || []).includes(i) || c[n].push(i); }); } return c; }"); chk(len(r) == 9 and all(len(x) == 1 for x in r.values()), f"U11 ogni campione sempre nello stesso circolo {r}"); ctx.close()
        ctx, pg = pagina(); pg.evaluate(PREP, 26); pg.evaluate(INIZIO, 26); pg.evaluate("() => { const S = progress.stagione; progress.diario.nuo.sc = 0; for (let j = 0; j < 3; j++) S.tappe[j].ord = ['*', ...S.tappe[j].bat.flat().filter(x => x !== '*')]; saveProgress(); __sv.torApri(); }"); pg.click("#torGo"); pg.evaluate("() => { __sv.torEsci(); showMenu(); }"); pg.evaluate("() => __sv.torApri()"); pg.click("#torRit"); m = pg.evaluate("() => document.getElementById('goTor') ? document.getElementById('goTor').innerText : ''"); pg.evaluate("() => { document.querySelectorAll('dialog[open]').forEach(d => d.close()); __sv.torApri(); }"); t = pg.evaluate(TXT); chk("La regata dei migliori" in t and "la regata dei migliori" in m, f"U11 ritirato dall'ultima tappa: la finestra c'è, e il menu lo dice ({m!r})"); ctx.close()
        ctx, pg = pagina(); pg.evaluate(PREP, 23); pg.evaluate(CHIUDI, [41, ["*"], {"sc": 0}]); pg.evaluate("() => { delete progress.stagione.mig; __sv.torApri(); }"); chk("La finale del circuito" in pg.evaluate(TXT) and ecc <= 0, f"U11 una stagione finita prima della 1.4.98 va dritta alla finale; eccesso massimo {max(0, ecc)} px"); ctx.close()
    chk(not err, "nessun errore di pagina" + (f": {err[:3]}" if err else "")); br.close()
print("ESITO:", "TUTTO OK" if not bad else f"{len(bad)} FALLITI"); sys.exit(bool(bad))
