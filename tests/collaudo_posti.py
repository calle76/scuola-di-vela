# I posti della stagione, il campo da provare e i migliori dopo la terza tappa (voce 224, js/posti.js, 1.5.2; docs/PROPOSTA-TELAIO-CARRIERA.md): solo ?prova in carriera, stagione corta.
#   Q1 (P6) 2000 giornate sorteggiate prima della domanda: 25/30/30/15 entro 3 punti, metà a destra; chi ha il posto: Lunardi, poi il campo se gira, poi il Fiocco, se no libero; all'ultima tappa il Fiocco prima del campo
#   Q2 il giro coi pulsanti veri: campo provato due volte, una volta, «basta così», rifiutato; aiuti accesi non contano; ogni finestra chiusa e ricaricata torna uguale (P8); il lato che dice il Maestro contro il vento vero
#   Q3 il vento della regata 2 e' quello deciso prima, uguale dicendo si' o no (anche coi pulsanti), regate lunghe e corte; la regata 1 resta a caso
#   Q4 (P1) i migliori sempre dopo la terza tappa e prima della quarta, col primo di ogni circolo di quel momento, poi mai piu'; coi pulsanti
#   Q5 (P8) salvataggi veri della 1.5.1 a meta' stagione (0-4 tappe fatte, fra le due regate, sfida da accettare, sfida accettata, Fiocco aperto): si finisce la stagione, una regata dei migliori sola, 0 errori
#   Q6 (P9) senza ?prova: torneo della stagione e allenamento al bit con la 1.5.1, 18 stagioni intere (finestre, salvataggi, numeri a caso), nessun posto nel salvataggio
#   Q7 (P10) finestre a 1360x650, casi peggiori: 0 px, compresa la finale
# Uso: python tests/collaudo_posti.py [Q1 ... Q7]   (BROWSER=firefox)
import collections, json, os, pathlib, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
from guida_vecchia import GUIDA_VECCHIA
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.5.1"; BR = os.environ.get("BROWSER", "chromium"); TUTTE = [f"Q{i}" for i in range(1, 8)]; QUALI = sys.argv[1:] or TUTTE
if set(QUALI) - set(TUTTE): sys.exit("prove che non esistono: " + " ".join(sorted(set(QUALI) - set(TUTTE))))
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
SEME += " addEventListener('DOMContentLoaded', () => { if (typeof AVV !== 'undefined') { AVV.riempie = () => false; if (typeof spoNasce !== 'undefined') spoNasce = () => {}; } });" # 1.5.4: qui le storie della lista (js/storie.js) restano spente: prenderebbero i posti vuoti; le prova collaudo_storie.py
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
PREP = """s => { __seed(s); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu(); }"""
STAG = "([s, nuo]) => { __seed(s); progress.stagione = ivnStagione(); if (nuo) progress.diario.nuo = nuo; stBozza = null; tor = null; torBozza = null; delete progress.torneo; saveProgress(); }"
NIENTE = {"sc": 0, "es": "resta", "vista": -1} # Lunardi gia' sistemato
REG = """p => { if (tor && tor.fine) tor = null; if (!tor) tor = progress.torneo = torNuovo(progress.stagione); const f = tor.av.map((a, i) => i + 1), x = []; f.splice(p - 1, 0, 0); f.forEach((i, k) => { x[i] = { fin: 500 + k, pp: 0 }; }); torRegistra(x); }"""
TXT = "() => document.getElementById('torBody').innerText"; APRI = "() => { __sv.torApri(); }"; SALVO = "() => MEMORIA.getItem(STORE)"
ECC = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return Math.max(b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.ceil(d.getBoundingClientRect().height) - 650); }"
PO = "j => progress.stagione.tappe[j].po || null"
CIR = {"*": 0, "Andrea Tosi": 0, "Valentina Sartori": 0, "Davide Lunardi": 0, "Giorgio Pellegrini": 1, "Chiara Benedetti": 1, "Luca Ravasi": 1, "Stefano Valli": 1, "Federica Marchi": 2, "Anna Corradini": 2, "Alice Barbieri": 2, "Riccardo Bassi": 2}
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    if {"Q5", "Q6"} & set(QUALI): subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js img | tar -x -C '{td}'", shell=True, check=True)
    def pagina(root=ROOT, q="?prova"):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(30000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + q + "#collaudo"); pg.wait_for_timeout(200); return ctx, pg
    def ricarica(pg): pg.reload(); pg.wait_for_timeout(200); pg.evaluate("() => { __sv.fast(0); __sv.torApri(); }")
    if "Q1" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 1); pg.evaluate(STAG, [1, NIENTE])
        X = pg.evaluate("""() => { const S = progress.stagione, D = progress.diario, o = [], nuo = D.nuo; S.dia = 1; __seed(4242);
          for (let i = 0; i < 2000; i++){ const j = i % 4, via = Math.floor(i / 4) % 5; delete S.tappe[j].po; D.nuo = via === 1 && j === 0 ? { sc: 0 } : nuo;
            D.conti = via === 2 ? [{ id: 'sf', s: 1, j: 0, sc: 1, ok: 1, off: 1, q: 1 }] : via === 3 ? [{ id: 'sf', s: 1, j: 0, sc: 1, ok: 1, off: 1, q: 1, fio: 0 }] : [];
            const T = { st: j, ris: [], av: [{ nome: NUO }] }; posDecidi(T); const a = JSON.stringify(S.tappe[j].po); posDecidi(T); o.push([j, via, S.tappe[j].po, a === JSON.stringify(S.tappe[j].po)]); }
          return o; }""")
        q = collections.Counter(x[2]["g"] for x in X); chk(len(X) == 2000 and all(abs(q[k] / 20 - a) <= 3 for k, a in (("gira", 25), ("mare", 30), ("terra", 30), ("oggi", 15))), f"Q1 giornate su 2000: {dict(q)}")
        d = sum(x[2]["v"] == 1 for x in X); chk(abs(d - 1000) < 90 and all(x[3] for x in X), f"Q1 gira a destra {d} volte su 2000; decise una volta sola")
        def att(j, via, g): return "nuo" if via == 1 and j == 0 else "sf" if via in (2, 3) and j == 0 else "fio" if via == 3 and j == 1 else "fio" if via == 2 and j == 3 else "campo" if g == "gira" else "fio" if via == 2 and j >= 1 else ""
        ok = [att(x[0], x[1], x[2]["g"]) == x[2]["k"] for x in X]; c = collections.Counter(x[2]["k"] for x in X); chk(all(ok) and min(c[k] for k in ("nuo", "campo", "fio", "sf", "")) >= 20, f"Q1 il posto va a chi deve: {sum(ok)} su {len(ok)}, {dict(c)}"); ctx.close()
    FINISCE = """sec => { S.markIdx = curMarks.length - 1; const mk = curMarks[S.markIdx], h = mk.out ?? 0; S.time = sec;
      for (let g = 0; g < 8 && !S.finished; g++){ const a = g * 45, r = a * D2R; Object.assign(S, { x: mk.x - 3 * Math.sin(r), y: mk.y + 3 * Math.cos(r), h: a, u: 2.5, vl: 0, r: 0, capsized: false }); for (let k = 0; k < 150 && !S.finished; k++) __sv.run(1 / 60, 1); if (!S.finished) S.time = sec; }
      return { fin: S.finished, testo: document.getElementById('doneText').textContent, avanti: document.getElementById('mNext').textContent }; }""" # come collaudo_tappa.py
    CAMPO = "([g, v]) => { Object.assign(progress.stagione.tappe[0].po, { g, v, k: g === 'gira' ? 'campo' : '' }); saveProgress(); }"
    ecc = []
    if "Q2" in QUALI:
        for via in ("due tentativi", "un tentativo", "basta così", "no"):
            ok = []; ctx, pg = pagina(); C = lambda i: pg.query_selector(i) is not None; pg.evaluate(PREP, 21); pg.evaluate(STAG, [21, NIENTE]); pg.evaluate(APRI); pg.evaluate(CAMPO, ["gira", -1]); pg.evaluate(APRI); ok.append(("prima della regata 1 niente", C("#torGo") and not C("#cmpSi")))
            pg.evaluate(REG, 2); pg.evaluate(APRI)
            def torna(n):
                t = pg.evaluate(TXT); s = pg.evaluate(SALVO); ecc.append((n, pg.evaluate(ECC))); pg.click("#cmpChiudi"); pg.evaluate(APRI); a = pg.evaluate(TXT) == t; ricarica(pg); ok.append((n + ": chiusa e ricaricata uguale", a and pg.evaluate(TXT) == t and pg.evaluate(SALVO) == s)); return t
            t = torna("proposta"); ok.append(("la domanda, e solo quella", "Prima della seconda usciamo a provare il campo?" in t and C("#cmpSi") and C("#cmpNo") and not C("#torGo") and not C("#sfSi") and not re.search("destra|sinistra|gira", t)))
            if via == "no":
                pg.click("#cmpNo"); ok.append(("poi la regata 2, e silenzio", C("#torGo") and "Credo" not in pg.evaluate(TXT) and not C("#cmpSi")))
            else:
                pg.click("#cmpSi"); t = torna("da provare"); ok.append(("due tentativi", "Hai due tentativi." in t and C("#cmpGo") and C("#cmpBasta") and not C("#torGo")))
                if via == "basta così": pg.click("#cmpBasta"); ok.append(("senza tentativi il Maestro tace", C("#torGo") and "Credo" not in pg.evaluate(TXT) and pg.evaluate(PO, 0)["lato"] == 0))
                else:
                    pg.click("#cmpGo"); ok.append(("«Risalire il vento»", pg.evaluate("() => [mode, missionIdx]") == ["mission", 2])); ok.append(("con gli aiuti non conta", "non conta" in pg.evaluate("() => tpProvaFatta(300, true)") and pg.evaluate(PO, 0)["prove"] == []))
                    ok.append(("un'altra prova non conta", pg.evaluate("() => { const i = missionIdx; missionIdx = 1; const r = tpProvaFatta(300, false); missionIdx = i; return r; }") == "" and pg.evaluate(PO, 0)["prove"] == [])); m = pg.evaluate("() => tpProvaFatta(320.5, false)"); ok.append(("primo", "Hai ancora un tentativo" in m))
                    if via == "due tentativi":
                        pg.evaluate("() => { showMenu(); }"); ricarica(pg); t = pg.evaluate(TXT); ok.append(("pagina ricaricata a metà: un tentativo resta", "Un tentativo l'hai fatto." in t and C("#cmpGo"))); pg.click("#cmpGo"); ok.append(("secondo", "ha visto abbastanza" in pg.evaluate("() => tpProvaFatta(299, false)"))); ok.append(("il terzo no", pg.evaluate("() => tpProvaFatta(1, false)") == "" and pg.evaluate(PO, 0)["prove"] == [320.5, 299]))
                        ricarica(pg); ok.append(("ricaricata dopo il secondo: il Maestro parla", "Credo che oggi il vento giri a" in pg.evaluate(TXT)))
                    else: # finita davvero in acqua, e coi pulsanti: il secondo tentativo resta, «Basta così» chiude con uno
                        pg.evaluate("() => { progress.stagione.tappe[0].po.prove = []; saveProgress(); }"); a = pg.evaluate(FINISCE, 320); ok.append((f"primo tentativo in acqua {a['testo'][-40:]!r}", a["fin"] and "Hai ancora un tentativo" in a["testo"] and a["avanti"] == "Torna alla tappa")); pg.click("#mNext"); t = pg.evaluate(TXT)
                        ok.append(("il secondo tentativo resta", "Un tentativo l'hai fatto." in t and C("#cmpGo") and "Credo" not in t and len(pg.evaluate(PO, 0)["prove"]) == 1)); pg.click("#cmpBasta")
                    p = pg.evaluate(PO, 0); t = pg.evaluate(TXT); ecc.append(("il lato", pg.evaluate(ECC))); ok.append((f"il lato {p['lato']}", p["lato"] in (1, -1) and f"giri a {'destra' if p['lato'] > 0 else 'sinistra'}." in t and C("#torGo"))); s = pg.evaluate(SALVO); ricarica(pg); ok.append(("resta quello", pg.evaluate(TXT) == t and pg.evaluate(SALVO) == s))
            pg.evaluate(REG, 2); pg.evaluate("() => torMostra()"); ok.append(("finita la tappa non se ne parla più", "Credo" not in pg.evaluate(TXT))); pg.evaluate("() => { tor = null; }"); pg.evaluate(APRI); ok.append(("alla tappa dopo si ricomincia", pg.evaluate(PO, 1) is not None and C("#torGo")))
            no = [m for m, v in ok if not v]; chk(not no, f"Q2 {via}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else "")); ctx.close()
        chk(max(e for _, e in ecc) <= 0, f"Q2 finestre: eccesso massimo {max(0, max(e for _, e in ecc))} px su {len(ecc)}")
        ctx, pg = pagina(); pg.evaluate(PREP, 22); r = pg.evaluate("() => { const o = {}; for (const [n, t] of [['oro', MISSIONS[2].bands[0] - 1], ['niente', 9999]]) { let g = 0; __seed(5); for (let i = 0; i < 1000; i++) g += tpLato([9999, t], i % 2 ? 1 : -1) === (i % 2 ? 1 : -1); o[n] = g; } return o; }"); chk(abs(r["oro"] - 950) < 30 and abs(r["niente"] - 500) < 60, f"Q2 il Maestro indovina il lato secondo il migliore dei tentativi, su 1000: {r}")
        r = pg.evaluate("() => { let g = 0; const t = MISSIONS[2].bands[0] - 1; __seed(6); for (let i = 0; i < 1000; i++){ const po = { v: i % 2 ? 1 : -1, prove: [9999, t] }; posLato(po); g += po.lato === po.v; } return g; }"); chk(abs(r - 950) < 30, f"Q2 il lato salvato per la tappa e' quello del vento deciso prima, coi tentativi da oro: {r} su 1000"); ctx.close()   # voce 234: col lato rovesciato il collaudo restava verde
    if "Q3" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 31); pg.evaluate(STAG, [31, NIENTE]); pg.evaluate(APRI); X = []
        VENTO = """([s, k, g, v, lungo, sc]) => { __seed(s); const S = progress.stagione; Object.assign(S.tappe[0].po, { g, v, k: 'campo', sc, lato: 0 }); tor = progress.torneo = torNuovo(S); tor.lungo = lungo; tor.ris = k ? [[0, 1, 2, 3, 4, 5].map(i => ({ fin: 500 + i, pp: 0 }))] : []; __seed(s); openItem(['r', 't']); const o = [giornata, shiftSt.rate === undefined ? 0 : Math.sign(shiftSt.rate), JSON.stringify(shiftSt), env.tws * KN]; R.phase = 'done'; return o; }"""
        for lungo in (True, False):
            for i in range(40): g, v = (("gira", 1), ("gira", -1), ("mare", 1), ("terra", -1), ("oggi", 1))[i % 5]; X.append((g, v, lungo, pg.evaluate(VENTO, [300 + i, 1, g, v, lungo, 1]), pg.evaluate(VENTO, [300 + i, 1, g, v, lungo, 0])))
        chk(all(a == b for *_, a, b in X), f"Q3 dicendo sì o no il vento è lo stesso: {sum(a == b for *_, a, b in X)} su {len(X)}")
        chk(all((a[1] == v if g == "gira" else a[1] == 0) and a[0] == ((g if g != "mare" or a[3] > 8.01 else "leggero") if l else None) for g, v, l, a, _ in X), f"Q3 il vento della regata 2 è quello deciso, {len(X)} regate, metà corte")
        p = [] # coi pulsanti: stesso salvataggio, si risponde no, oppure si', e si parte; il seme e' diverso apposta
        for i in range(8):
            for via in ("no", "si"):
                cx, pq = pagina(); pq.evaluate(PREP, 31); pq.evaluate(STAG, [340 + i, NIENTE]); pq.evaluate(APRI); pq.evaluate(CAMPO, ["gira", 1 if i % 2 else -1]); pq.evaluate(REG, 2); pq.evaluate("() => { tor = progress.torneo; tor.lungo = true; saveProgress(); torMostra(); }"); pq.evaluate("s => __seed(s)", 900 + i + 50 * (via == "si")); pq.click("#cmpNo" if via == "no" else "#cmpSi")
                if via == "si": pq.click("#cmpGo"); pq.evaluate("() => tpProvaFatta(300, false)"); pq.evaluate("() => tpTorna()"); pq.click("#cmpBasta")
                pq.click("#torGo"); p.append((1 if i % 2 else -1, pq.evaluate("() => { const o = [giornata, Math.sign(shiftSt.rate), R.boats.length]; return o; }"))); cx.close()
        chk(len(p) == 16 and all(x == ["gira", v, 6] for v, x in p), f"Q3 coi pulsanti, sì o no: gira dalla parte decisa prima {sum(x == ['gira', v, 6] for v, x in p)} su {len(p)}")
        r1 = collections.Counter(pg.evaluate(VENTO, [700 + i, 0, "gira", 1, True, 0])[0] for i in range(60)); chk(len(r1) >= 3, f"Q3 la regata 1 resta a caso {dict(r1)}"); ctx.close()
    if "Q4" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 41); C = lambda i: pg.query_selector(i) is not None; g = io = pul = 0; dopo = []
        r = pg.evaluate("""() => { const out = []; for (let s = 0; s < 200; s++){ __seed(4100 + s); progress.diario = undefined; delete progress.stagione; delete progress.torneo; tor = null; const S = progress.stagione = ivnStagione(), o = { mig: [] }; progress.diario.nuo = { sc: 0, es: 'resta', vista: -1 };
          for (let j = 0; j < 4; j++){ const T = tor = progress.torneo = torNuovo(S); for (let k = 0; k < 2; k++) torRegistra([0, ...T.av].map(() => ({ fin: Math.round(5000 + 1000 * Math.random()) / 10, pp: 0 }))); tor = null; o.mig.push(S.mig ? [S.mig.da, S.mig.p, stClassifica(S).map(x => x.id), S.mig.a] : null); if (S.mig) S.mig.da = 0; }
          o.fine = S.fine && !S.fine.mig; out.push(o); } return out; }""")
        for x in r:
            m = x["mig"]; att = [next(n for n in m[2][2] if CIR[n] == c) for c in range(3)] if m[2] else None; g += m[0] is None and m[1] is None and m[2] and m[2][0] == 1 and m[2][1] == att and m[3][0] == 0 and m[3][1] == att and x["fine"] and len(set(m[2][1] + m[2][3])) == 6; io += bool(m[2]) and m[2][1][0] == "*"
        chk(g == 200 and io > 20, f"Q4 dopo la terza tappa, col primo di ogni circolo di quel momento, una volta sola: {g} stagioni su 200 (tu {io})")
        for via, posto in (("ci vai", 1), ("lasci il posto", 1), ("va un altro", 6)):
            ok = []; pg.evaluate(STAG, [44, NIENTE]); pg.evaluate("() => { delete progress.diario.conti; }")
            for _ in range(6): pg.evaluate(REG, posto)
            pg.evaluate("() => torMostra()"); ok.append(("«Avanti» nella tappa finita", C("#migVai") and "Tappa 3 di 4" in pg.evaluate(TXT))); pg.click("#migVai"); t = pg.evaluate(TXT); ok.append((f"finestra {t[:60]!r}", "La regata dei migliori" in t and "dopo la tappa 3 di 4" in t and not C("#torGo") and C("#migSi") == (posto == 1) and ("Si passa alla tappa 4." in t) == (posto == 1)))
            ecc.append(("migliori", pg.evaluate(ECC))); s = pg.evaluate(SALVO); ricarica(pg); ok.append(("ricaricata uguale", pg.evaluate(TXT) == t and pg.evaluate(SALVO) == s)); pg.click("#migChiudi"); pg.evaluate(APRI); ok.append(("chiusa torna", pg.evaluate(TXT) == t)); c = pg.evaluate("() => JSON.stringify(stClassifica(progress.stagione))")
            if via == "ci vai": pg.click("#migSi"); n = pg.evaluate("() => { __sv.run(1 / 60, 60); const x = R.boats.length; R.boats[0].fin = R.t = 400; __sv.run(1 / 60, 1); return [x, progress.stagione.mig.da, !!progress.stagione.mig.r]; }"); pg.wait_for_timeout(150); pg.click("#finTor"); ok.append((f"corsa {n}", n == [6, 0, True]))
            else: pg.click("#migNo" if posto == 1 else "#migAvanti")
            ok.append(("poi la tappa 4, classifica com'era", C("#torGo") and "Tappa 4 di 4" in pg.evaluate(TXT) and c == pg.evaluate("() => JSON.stringify(stClassifica(progress.stagione))")))
            pg.evaluate(REG, posto); pg.evaluate(REG, posto); pg.evaluate("() => torMostra()"); t = pg.evaluate(TXT); ok.append(("dopo la quarta la finale o l'inverno, i migliori mai più", not C("#migVai") and (("Corri la finale" in t) if posto == 1 else "L'inverno" in t or "Corri la finale" in t)))
            if posto == 1: pg.click("#finApri"); ok.append(("si apre la finale", "La finale del circuito" in pg.evaluate(TXT)))
            no = [m for m, v in ok if not v]; chk(not no, f"Q4 {via}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else ""))
        chk(max(e for _, e in ecc) <= 0, "Q4 finestre 0 px"); ctx.close()
    if "Q5" in QUALI:
        fatti = male = aperte = 0; casi = []; mig = collections.Counter(); ctxv, pv = pagina(td); ctx, pg = pagina(); pg.evaluate(PREP, 1); chi = collections.Counter()
        for s in range(3):
            for n, ap in [(n, "") for n in range(9)] + [(n, a) for n in (1, 3, 5) for a in ("da accettare", "accettata")]: # n regate fatte con la 1.5.1, sfida accettata e corsa quando arriva; ap: l'ultima cosa e' una sfida ancora aperta
                pv.evaluate(PREP, 50 + s); pv.evaluate(STAG, [500 + s, NIENTE])
                sv = pv.evaluate("""([n, p, ap]) => { const S = progress.stagione, prova = AVV.tira; AVV.tira = (id, k, m, x) => id === 'sfida' && ['arriva', 'offerta', 'saputo'].includes(m) ? AVV.trova(k === 'stag' ? AVV.SCHEDE.sfida.stag : AVV.SCHEDE.sfida[k], m)[0] : prova(id, k, m, x);
                  for (let i = 0; i < n; i++){ if (tor && tor.fine) tor = null; if (!tor) tor = progress.torneo = torNuovo(S); const f = [1, 2, 3, 4, 5], x = []; f.splice(p - 1, 0, 0); f.forEach((b, k) => { x[b] = { fin: 500 + k, pp: 0 }; }); torRegistra(x); if (ap && i === n - 1){ progress.diario.conti = []; sfDecidi(tor); const c = sfDi(S); if (!c) throw new Error("sfida mai nata"); if (ap === "accettata") c.sc = 1; } else if (tor.ris.length === 1 && i < n - 1){ sfDecidi(tor); const c = sfDi(S); if (c && c.sc === undefined && c.j === 1 || c && c.sc === undefined && p === 2) Object.assign(c, { sc: 1, ok: 1, d: 12, sa: 1 }); else if (c && c.sc === undefined) c.sc = 0; } }
                  saveProgress(); AVV.tira = prova; return MEMORIA.getItem(STORE); }""", [n, 1 + s, ap])
                pg.evaluate("sv => { MEMORIA.setItem(STORE, sv); }", sv); ricarica(pg); aperte += bool(ap) and pg.evaluate("a => { const i = [...document.querySelectorAll('#torBody button')].map(b => b.id); return i.includes(a === 'accettata' ? 'sfGo' : 'sfNo'); }", ap); prop = collections.defaultdict(list); visti = []; giri = 0
                for giri in range(60):
                    if pg.evaluate("() => !!progress.stagione.fine && !migDa()"): break
                    q = pg.evaluate("() => { const i = [...document.querySelectorAll('#torBody button')].filter(b => !b.disabled).map(b => b.id), s = ['nuoNo', 'sfNo', 'fioNo', 'cmpNo', 'migNo', 'migAvanti', 'migVai', 'sfGo', 'torGo'].find(x => i.includes(x)); return [s || i.join(), progress.stagione.tappe.filter(stFatta).length]; }"); visti.append(q)
                    if q[0] in ("sfNo", "fioNo", "cmpNo", "nuoNo"): prop[q[1]].append(q[0])
                    if q[0] in ("migNo", "migAvanti"): mig[(min(n // 2, 4), q[1])] += 1
                    if q[0] == "torGo": pg.evaluate("() => { if (!tor){ tor = progress.torneo = torBozza; torBozza = null; } }"); pg.evaluate(REG, 1 + s); pg.evaluate("() => { if (tor && tor.fine) tor = null; }"); pg.evaluate(APRI)
                    elif q[0] == "sfGo": pg.evaluate("() => { Object.assign(sfDi(progress.stagione), { ok: 0, d: 0, sa: 0 }); saveProgress(); torMostra(); }")
                    elif q[0] in ("nuoNo", "sfNo", "fioNo", "cmpNo", "migNo", "migAvanti", "migVai"): pg.click("#" + q[0])
                    else: male += 1; casi.append((s, n, q)); break
                chi.update(x for v in prop.values() for x in v)
                nmig = sum(v[0] in ("migNo", "migAvanti") for v in visti); fine = pg.evaluate("() => !!progress.stagione.fine"); fatti += 1; due = [k for k, v in prop.items() if len(v) > 1]
                if not fine or nmig != 1 or due: male += 1; casi.append((s, n, fine, nmig, dict(prop)))
        chk(fatti == 45 and aperte == 18 and not male and all(k == (3 if f < 3 else 4) for f, k in mig) and len({f for f, _ in mig}) == 5 and min(chi[x] for x in ("sfNo", "fioNo", "cmpNo")) >= 3, f"Q5 salvataggi della {RIF} a 0-8 regate: {fatti - male} su {fatti} finiscono la stagione coi migliori una volta sola, {aperte} su 18 con la sfida ancora aperta; (tappe fatte, quando) {dict(mig)}, proposte {dict(chi)} {casi[:3]}"); ctx.close(); ctxv.close()
    if "Q6" in QUALI:
        f = []
        for root in (td, ROOT):
            r = []
            for j in range(3):
                ctx, pg = pagina(root, ""); pg.evaluate(GUIDA_VECCHIA); pg.evaluate(PREP, 60 + j); pg.evaluate("j => { __seed(600 + j); if (j < 2){ progress.stagione = stNuova(null, j ? 'naz' : 'zon'); tor = progress.torneo = torNuovo(progress.stagione); tor.lungo = j === 1; if (j) tor.ris = [[0, 1, 2, 3, 4, 5].map(i => ({ fin: 500 + i, pp: 0 }))]; openItem(['r', 't']); } else { Object.assign(allSel, { tri: false, giri: false, sei: true, n: '6', giorn: 'gira' }); allFio = false; allen = allNuovo(); allen.lungo = true; openItem(['r', 'a']); } }", j)
                r.append(pg.evaluate("s => { const sv = __sv, dt = 1 / 60; __seed(s); const R = sv.R; sv.run(dt, 60 * 240); return R.boats.map(b => [b.name, b.S.x, b.S.y, b.S.h, b.pp || 0].join()).join('|') + giornata + JSON.stringify(shiftSt); }", 9000 + j)); r.append(re.sub(r'"ver":"[^"]*"', "", pg.evaluate(SALVO))); ctx.close()
            f.append(r)
        chk(f[0] == f[1] and len(set(f[1][::2])) == 3 and "NaN" not in str(f) and '"po"' not in str(f), f"Q6 senza ?prova come la {RIF}: {sum(a == b for a, b in zip(*f))} su 6 fra regate (4 minuti) e salvataggi")
        f = []; TUTTA = """([m, c]) => { const o = [], n = []; for (let s = 0; s < 6; s++){ __seed(8000 + s); setModo(m); progress = JSON.parse(JSON.stringify(progress)); for (const k of ['torneo', 'stagione', 'finale', 'finaleRivali', 'finaleSp', 'sponsor', 'rivali']) delete progress[k]; tor = null; torBozza = null; const S = progress.stagione = stNuova(null, c);
            for (let j = 0; j < 4; j++){ tor = progress.torneo = torNuovo(S); while (!tor.fine){ torMostra(''); o.push(document.getElementById('torBody').innerText); torRegistra([0, ...tor.av].map(() => ({ fin: Math.round(5000 + 1000 * Math.random()) / 10, pp: 0 }))); } torMostra(''); o.push(document.getElementById('torBody').innerText); tor = null; torApri(); o.push(document.getElementById('torBody').innerText); }
            n.push(S.fine ? 1 : 0); o.push(JSON.stringify(progress).replace(/"ver":"[^"]*"/g, ''), Math.random()); } return [o, n]; }"""
        for root in (td, ROOT):
            r = []
            for m, c in (("carriera", "zon"), ("carriera", "naz"), ("libero", "zon")): ctx, pg = pagina(root, ""); pg.evaluate(PREP, 66); r.append(pg.evaluate(TUTTA, [m, c])); ctx.close()
            f.append(r)
        A, B = [[x for o, _ in r for x in o] for r in f]; chk(len(A) == len(B) >= 200 and A == B and all(all(n) for r in f for _, n in r) and '"mig"' not in str(B), f"Q6 18 stagioni chiuse, finestre, salvataggi e numero a caso dopo: {sum(a == b for a, b in zip(A, B))} su {len(A)} come la {RIF}")
    if "Q7" in QUALI:
        ecc = []; ctx, pg = pagina(); pg.evaluate(PREP, 71)
        for s in range(8):
            pg.evaluate(STAG, [700 + s, NIENTE]); pg.evaluate("() => { progress.diario.inv = [{ s: 0, st: 15, r: 'Giorgio Pellegrini', p: 3, x: 2.4, rp: 10, rn: 12, sc: 0 }]; }"); pg.evaluate(APRI); pg.evaluate(CAMPO, ["gira", 1]); pg.evaluate(REG, 3)
            for n, fase in (("proposta", "{}"), ("da provare", "{ sc: 1, prove: [] }"), ("un tentativo", "{ sc: 1, prove: [300] }"), ("il lato", "{ sc: 1, prove: [300], lato: -1 }")):
                pg.evaluate("() => { tor = progress.torneo; tor.ris[0].forEach(r => { r.pp = 1; }); Object.assign(progress.stagione.tappe[0].po, " + fase + "); torMostra('La regata 1 è stata chiusa di colpo: vale il tuo arrivo.'); }"); ecc.append((n, pg.evaluate(ECC), {"proposta": "#cmpSi", "il lato": "#torGo"}.get(n, "#cmpGo")))
                if pg.query_selector(ecc[-1][2]) is None: bad.append("Q7 finestra sbagliata " + n)
            pg.evaluate("s => { __seed(s); const S = progress.stagione; S.tappe.forEach(t => { t.ord = t.bat.flat(); }); S.fine = { pos: 2 }; progress.finale = true; progress.finaleSp = true; progress.finaleRivali = S.tappe[0].bat.flat().filter(x => x !== '*').sort((a, b) => b.length - a.length).slice(0, 5); progress.finaleFatta = { pos: 2 }; progress.albo = Array.from({ length: 8 }, () => ({ pos: 2, v: 'Valentina Sartori' })); tor = null; delete progress.torneo; torBozza = null; __sv.torApri(); }", s)
            t = pg.evaluate(TXT); ecc.append(("finale", pg.evaluate(ECC), "")); bad.extend([] if "La finale del circuito" in t and "Albo d'oro" in t else ["Q7 non è la finale"]); pg.evaluate("() => { delete progress.finaleSp; delete progress.finale; delete progress.finaleRivali; }")
        F = pg.evaluate("""ecc => { const o = [], tutti = [...new Set(progress.stagione.tappe[0].bat.flat().filter(x => x !== '*').concat(NUO))], misura = eval(ecc); for (let i = 0; i < 120; i++){ __seed(7000 + i); const S = progress.stagione, m = () => { const v = [...tutti]; for (let k = v.length - 1; k > 0; k--){ const j = Math.floor(Math.random() * (k + 1)); [v[k], v[j]] = [v[j], v[k]]; } return v; };
            S.tappe.forEach(t => { t.ord = t.bat.flat(); }); S.fine = { pos: 1 + i % 6 }; progress.finale = true; progress.finaleSp = true; progress.finaleRivali = m().slice(0, 5); progress.finaleFatta = { pos: 1 + i % 6 }; progress.albo = Array.from({ length: i % 9 }, () => ({ pos: 1 + Math.floor(Math.random() * 6), v: m()[0] })); tor = null; delete progress.torneo; torBozza = null; __sv.torApri();
            o.push([misura(), document.getElementById('torBody').innerText.includes('La finale del circuito')]); } return o; }""", ECC) # 1.5.3: rivali e albo a caso; gli 8 casi qui sopra non vedevano 8 px in Firefox
        chk(len(F) == 120 and all(x[1] for x in F) and max(x[0] for x in F) <= 0, f"Q7 120 finali con rivali e albo a caso: eccesso massimo {max(0, max(x[0] for x in F))} px, fuori {sum(x[0] > 0 for x in F)}")
        M = collections.defaultdict(list); [M[n].append(e) for n, e, _ in ecc]; chk(max(e for _, e, _ in ecc) <= 0 and len(ecc) == 40, f"Q7 eccesso massimo per finestra { {n: max(0, max(v)) for n, v in M.items()} } px, su {len(ecc)}"); ctx.close()
    chk(not err, "nessun errore di pagina" + (f": {err[:3]}" if err else "")); br.close()
print("ESITO:", "TUTTO OK" if not bad else f"{len(bad)} FALLITI"); sys.exit(bool(bad))
