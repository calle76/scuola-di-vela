# La tappa di prova (voce 224, js/tappa.js, 1.4.96; docs/PROPOSTA-SCELTE-CARRIERA.md §4 e §5): solo ?prova.
#   T1 (S6) senza ?prova come la 1.4.95: allenamenti a 6 barche (bastone, triangolo) e torneo identici al bit, stesso menu, stesso salvataggio; e con ?prova le altre regate restano identiche
#   T2 (S2) nessun esito automatico: 200 estrazioni per caso, almeno due seguiti per scelta, e quello che fai li sposta nel verso scritto (vincere, posto in classifica, medaglia nella prova)
#   T3 il giro coi pulsanti veri, tutti e due i rami: una proposta sola prima di ogni regata, si' o no (S1; dalla 1.4.97), 24 barche, un giro, sfida a due, prova della Scuola finita davvero, regata dei migliori col primo di ogni circolo, regata col Fiocco
#   T4 pagina ricaricata in ogni momento: stessa finestra, esiti gia' sorteggiati e uguali;  T5 finestre a 1360x650: 0 px di eccesso coi testi piu' lunghi
#   T6 il vento della regata 2 gira dalla parte salvata prima (quella che il Maestro indovina o sbaglia);  T7 prima della scelta nessun prezzo ne' avviso
#   T9 (revisione separata, 29 dic) la sfida navigata: distacco vero anche se il rivale e' ancora in acqua, rivale squalificato, nessuna virata finta ne' «Bella partenza» all'inizio, angolo al vento uguale; il campo non resta bloccato
#   T8 la tappa non tocca il resto: torneo salvato, stagione, diario, record
# Gli arrivi di T3 si scrivono a mano (una regata a 24 barche al pilota dura 4 minuti di calcolo): la tappa navigata per intero sta in sperimentale/voce-224/README.md.
# Uso: python tests/collaudo_tappa.py [T1 T2 ... T9]   (BROWSER=firefox)
import os, pathlib, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
from guida_vecchia import GUIDA_VECCHIA
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.4.95"; BR = os.environ.get("BROWSER", "chromium")
QUALI = sys.argv[1:] or ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9"]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
PREP = """s => { __seed(s); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' };
  for (let i = 0; i < 6; i++) progress.best[recK('m' + i)] = MISSIONS[i].bands[0] + (i === 3 ? 80 : 0); tor = null; saveProgress(); showMenu(); }"""
TXT = "() => document.getElementById('torDlg').open ? document.getElementById('torBody').innerText : null"
ECC = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return Math.max(b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.ceil(d.getBoundingClientRect().height) - 650); }"
# arrivi scritti: ord = indici delle barche nell'ordine d'arrivo; chi non c'e' naviga ancora
ARRIVA = """ord => { const R = __sv.R; R.t = Math.max(R.t, 500); R.phase = 'race'; for (const b of R.boats){ b.leg = Math.max(b.leg, 1); b.ocs = false; } ord.forEach((i, k) => { R.boats[i].fin = R.t - 0.5 * (ord.length - k); }); __sv.run(1 / 60, 2);
  return { n: R.boats.length, marks: R.marks.length, canc: !!R.canc, fase: R.phase, fio: R.fiocco, nomi: R.boats.map(b => b.name), up: R.up }; }"""
# la prova della Scuola finita davvero: la barca passa il traguardo navigando, l'orologio e' messo a mano
FINISCE = """sec => { S.markIdx = curMarks.length - 1; const mk = curMarks[S.markIdx], h = mk.out ?? 0; S.time = sec;
  for (let g = 0; g < 8 && !S.finished; g++){ const a = g * 45, r = a * D2R; Object.assign(S, { x: mk.x - 3 * Math.sin(r), y: mk.y + 3 * Math.cos(r), h: a, u: 2.5, vl: 0, r: 0, capsized: false }); for (let k = 0; k < 150 && !S.finished; k++) __sv.run(1 / 60, 1); if (!S.finished) S.time = sec; }
  return { fin: S.finished, testo: document.getElementById('doneText').textContent, t: S.time, avanti: document.getElementById('mNext').textContent }; }"""
CORRI = """seme => { const sv = __sv, dt = 1 / 60; __seed(seme); const R = sv.R, me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 1200){ sv.pilota(dt); sv.run(dt, 1); }
  return R.boats.map(b => [b.name, b.fin, b.pp || 0, !!b.dnf, b.S.x, b.S.y, b.S.h].join()).join('|') + document.getElementById('rDoneText').textContent + ['rRestart', 'rWind', 'rRet', 'rTor', 'finTor'].map(i => document.getElementById(i).hidden + document.getElementById(i).textContent).join() + R.brief; }"""
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    def pagina(root=ROOT, q="?prova"):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(20000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + q + "#collaudo"); pg.wait_for_timeout(200); return ctx, pg
    if "T1" in QUALI:
        subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js img | tar -x -C '{td}'", shell=True, check=True)
        for q in ("", "?prova"):
            g = 0; diff = []
            for j in range(6):
                f = []
                for root in (td, ROOT):
                    ctx, pg = pagina(root, q); pg.evaluate(GUIDA_VECCHIA); pg.evaluate(PREP, 40 + j)
                    x = [re.sub(r"V\. [\d.]+", "V.", pg.inner_text("#menu")).replace("\n⚑\nTappa di prova\nda cominciare", "")]
                    pg.evaluate("""([j, m]) => { __seed(900 + j); if (j < 4){ Object.assign(allSel, { tri: j === 3, giri: j === 1, sei: true, n: '6', lungo: false }); allFio = false; allen = allNuovo(); if (j !== 2) allen.lungo = false; openItem(['r', 'a']); }
                      else { tor = progress.torneo = torNuovo(); openItem(['r', 't']); } }""", [j, 0])
                    x.append(pg.evaluate(CORRI, 7000 + j)); x.append(re.sub(r'"ver":"[^"]*"', "", pg.evaluate("() => MEMORIA.getItem(STORE)"))); f.append(x); ctx.close()
                g += f[0] == f[1]; diff += [(j, k) for k in range(3) if f[0][k] != f[1][k]]
            chk(g == 6, f"T1 {'con' if q else 'senza'} ?prova: menu, regata al bit, testi e salvataggio come la {RIF} {g} su 6" + (f", diversi {diff}" if diff else ""))
        ctx, pg = pagina(ROOT, ""); pg.evaluate(PREP, 1); chk(not pg.query_selector("#goTp") and "tp" not in pg.evaluate("() => progress"), "T1 senza ?prova la voce «Tappa di prova» non c'è"); ctx.close()
    if "T2" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 2)
        r = pg.evaluate("""() => { const N = 200, q = {}; const t = tpNuova(), su = p => { const f = [0, ...Array.from({ length: 23 }, (_, i) => i + 1)], io = f.splice(0, 1); f.splice(p - 1, 0, 0); const x = []; f.forEach((b, k) => { x[b] = { fin: 500 + k, pp: 0 }; }); return x; };
          const prova = (nome, ok, d, posto) => { let sa = 0, off = 0, altro = 0, n = 0; for (let k = 0; k < N; k++){ t.acc = 1; t.sf = { r: 1, ok, d }; t.ris = [su(posto), su(posto)]; tpVoci(t); tpFine(t); sa += t.sa > 0; off += t.off; if (t.sa){ n++; altro += t.altro; } } q[nome] = [sa, off, altro, n]; };
          __seed(77); prova('vinta, 3°', 1, 5, 3); prova('vinta, 18°', 1, 5, 18); prova('vinta di 15 s, 18°', 1, 15, 18); prova('persa, 3°', 0, 0, 3); prova('persa, 18°', 0, 0, 18);
          for (const [n, c] of [['oro', [100]], ['argento', [MISSIONS[2].bands[0] + 1]], ['bronzo', [MISSIONS[2].bands[1] + 1]], ['niente', [900]]]){ let giusto = 0; for (let k = 0; k < N; k++){ t.campo = c; t.g[1].verso = k % 2 ? 1 : -1; tpDice(t); giusto += t.lato === t.g[1].verso; } q['campo, ' + n] = giusto; }
          let v = 0; for (let k = 0; k < N; k++) v += tpNuova().g[1].verso > 0; q.destra = v; t.campo = []; t.acc = 0; t.sf = { r: 1 }; tpDice(t); tpFine(t); q.niente = [t.lato, t.off, t.altro]; return q; }""")
        for k, v in r.items(): print("     ", k, v)
        S = ["vinta, 3°", "vinta, 18°", "vinta di 15 s, 18°", "persa, 3°", "persa, 18°"]
        chk(all(0 < r[k][0] < 200 and 0 < r[k][1] < 200 and 0 < r[k][2] < r[k][3] for k in S), "T2 la sfida: il Faro lo scopre o no, il Molo dà la barca o no, il Faro cambia o no, in tutti i cinque casi")
        chk(min(r[k][0] for k in S[:3]) > max(r[k][0] for k in S[3:]) and min(r[k][1] for k in S[:3]) > max(r[k][1] for k in S[3:]), "T2 vincere fa parlare e avvicina la barca nuova")
        chk(r[S[0]][1] > r[S[1]][1] and r[S[2]][1] > r[S[1]][1] and r[S[0]][2] / r[S[0]][3] < r[S[1]][2] / r[S[1]][3], "T2 andare forte e vincere di tanto avvicinano la barca, e il Faro perdona di più chi va forte")
        chk(200 > r["campo, oro"] > r["campo, argento"] > r["campo, bronzo"] > r["campo, niente"] > 0 and 75 <= r["campo, niente"] <= 125 and 75 <= r["destra"] <= 125 and r["niente"] == [0, 0, 0], "T2 il Maestro indovina di più se la prova va meglio, senza medaglia tira a caso, mai sicuro")
        ctx.close()
    def fine_testo(pg): return pg.evaluate(TXT) or ""
    if "T3" in QUALI:
        for ramo in ("sfida", "campo"):
            ctx, pg = pagina(); pg.evaluate(PREP, 3 if ramo == "sfida" else 4); ok = []; pg.click("#goTp"); ok.append(("la prima tappa propone la sfida", pg.evaluate("() => progress.tp.pr") == "sf")); pg.evaluate("p => { progress.tp.pr = p; saveProgress(); }", "sf" if ramo == "sfida" else "campo"); t = fine_testo(pg); ok.append(("scelta prima della regata 1", "Il giro di boa" in t and "1 min 20 s" in t and pg.query_selector("#tpProvaGo") is not None and pg.query_selector("#tpGo") is not None))
            if ramo == "campo":
                pg.click("#tpProvaGo"); r = pg.evaluate(FINISCE, 300); ok.append((f"prova del Coach finita {r}", r["fin"] and r["avanti"] == "Torna alla tappa")); pg.click("#mNext"); t = fine_testo(pg); ok.append(("il Coach dice il tempo nuovo e quello vecchio", "Oggi 5 min" in t and "prima 5 min 30 s" in t and pg.query_selector("#tpProvaGo") is None))
            pg.click("#tpGo"); r = pg.evaluate(ARRIVA, [3, 0, 5, 1, 2]); ok.append((f"regata 1: 24 barche, un giro {r['n']} {r['marks']} {r['canc']}", r["n"] == 24 and r["marks"] == 2 and not r["canc"] and r["fase"] == "done"))
            pg.wait_for_timeout(150); pg.click("#finTor"); ok.append(("prima della regata 2 una proposta sola, sì o no", [pg.query_selector(i) is not None for i in ("#tpSfida", "#tpCampo", "#tpNo", "#tpGo2")] == [ramo == "sfida", ramo == "campo", True, False]))
            mio = pg.evaluate("() => progress.tp.ris[0].map(r => r.fin)"); ok.append(("chi navigava ha un posto diverso da tutti", len(set(mio)) == 24 and None not in mio and sorted(mio).index(mio[0]) == 1))
            if ramo == "sfida":
                pg.click("#tpSfida"); pg.click("#tpSfGo"); r = pg.evaluate("() => ({ n: R.boats.length, fase: R.phase, leg: R.boats.map(b => b.leg), d: toWF(R.boats[0].S.x, R.boats[0].S.y)[1] - toWF(R.boats[1].S.x, R.boats[1].S.y)[1], c: progress.tp.av[progress.tp.sf.r - 1].c, v: TP_VANT, cl: tpClass({ ...progress.tp }).map(x => x.i), nome: R.boats[1].name, att: progress.tp.av[progress.tp.sf.r - 1].nome, t: R.t })")
                ok.append((f"sfida: due barche, già di bolina, il primo del Molo davanti di {r['v']} m", r["n"] == 2 and r["leg"] == [1, 1] and r["fase"] == "race" and abs(r["d"] - r["v"]) < 1 and r["c"] == 1 and r["nome"] == r["att"]))
                pg.evaluate(ARRIVA, [0, 1]); pg.wait_for_timeout(150); ok.append(("sfida vinta", "Sfida vinta: hai preso" in pg.inner_text("#finText"))); pg.click("#finTor")
            else:
                pg.click("#tpCampo"); pg.click("#tpCampoGo"); a = pg.evaluate(FINISCE, 130); ok.append((f"primo tentativo {a['testo'][-30:]}", "Hai ancora un tentativo" in a["testo"])); pg.click("#mRetry"); a = pg.evaluate(FINISCE, 150); ok.append(("secondo tentativo", "ha visto abbastanza" in a["testo"])); pg.click("#mRetry"); a = pg.evaluate(FINISCE, 160)
                c = pg.evaluate("() => progress.tp.campo.length"); ok.append((f"al terzo non conta ({c})", c == 2)); pg.click("#mNext"); t = fine_testo(pg); ok.append(("il Maestro dice il lato con un «credo»", bool(re.search(r"Credo che oggi il vento giri a (destra|sinistra)", t))))
            pg.click("#tpGo2"); g = pg.evaluate("() => [giornata, Math.sign(shiftSt.rate) === progress.tp.g[1].verso]"); ok.append((f"regata 2, il vento gira dalla parte salvata {g}", g == ["gira", True]))
            pg.evaluate(ARRIVA, [0, 1, 2, 3, 4]); pg.wait_for_timeout(150); pg.click("#finTor"); t = fine_testo(pg); ok.append(("primo dei suoi: il finale", "1° nella tappa" in t and pg.evaluate("() => progress.tp.f") == "fine"))
            pg.evaluate("() => { Object.assign(progress.tp, { altro: 0, off: 1, acc: 1, sa: 0 }); saveProgress(); tpMostra(); }")
            for id_, k in (("#tpMig", "mig"), ("#tpFio", "fio")):
                pg.click(id_); r = pg.evaluate(ARRIVA, [1, 0, 2]); cc = pg.evaluate("n => n.slice(1).map(x => progress.tp.av.find(a => a.nome === x).c)", r["nomi"]); primi = pg.evaluate("() => { const t = progress.tp, o = {}; for (const x of torSerie(t.ris)) if (x.i){ const a = t.av[x.i - 1]; if (a.c && !(a.c in o)) o[a.c] = a.nome; } /* voce 234: non basta uno per circolo, dev'essere il primo in classifica */ return Object.values(o).sort(); }"); vero = sorted(cc) == [1, 2, 3, 4, 5] and sorted(r["nomi"][1:]) == primi if k == "mig" else True
                ok.append((f"{k}: 6 barche {cc}", r["n"] == 6 and vero and r["fio"] == (k == "fio"))); pg.wait_for_timeout(150); pg.click("#finTor"); ok.append((k + " scritta, una volta sola", "2° su 6" in fine_testo(pg) and pg.query_selector(id_) is None))
            pg.click("#tpDaCapo"); ok.append(("tappa nuova, con l'altra proposta", pg.evaluate("() => [progress.tp.f, progress.tp.pr]") == ["a", "campo" if ramo == "sfida" else "sf"])); no = [m for m, v in ok if not v]; chk(not no, f"T3 ramo {ramo}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else "")); ctx.close()
        for pr in ("sf", "campo"): # 1.4.97: il no
            ctx, pg = pagina(); pg.evaluate(PREP, 4); pg.evaluate("p => { __seed(50); const t = tpNuova(); t.pr = p; t.ris = [t.av.concat(0).map((_, i) => ({ fin: 500 + i, pp: 0 }))]; t.sf = { r: tpPrimo(t, 1) }; t.f = 'b'; saveProgress(); tpApri(); }", pr); pg.click("#tpNo"); t = fine_testo(pg); pg.click("#tpGo2"); pg.evaluate(ARRIVA, [0, 1, 2]); pg.wait_for_timeout(150); pg.click("#finTor"); f = fine_testo(pg)
            chk("Tocca alla seconda" in t and "Credo" not in t and "preso" not in t and "sfida" not in f and "1° nella tappa" in f and pg.query_selector("#tpFio") is None, f"T3 «Corro e basta» alla proposta «{pr}»: si corre la regata 2, e poi il gioco tace"); ctx.close()
    FASI = """([f, x]) => { __seed(50); const t = tpNuova(); t.ris = []; const lung = [...t.av].map((a, i) => i).sort((a, b) => t.av[b].nome.length - t.av[a].nome.length), r = () => Array.from({ length: 24 }, (_, i) => ({ fin: 500 + ((i * 7 + 5) % 24), pp: i % 5 ? 0 : 1 })); const N = t.av[lung[0]].nome;
      if (x) t.av.forEach((a, i) => { a.nome = N; }); t.f = f; if (f !== 'a' && f !== 'r1'){ t.ris = [r()]; t.sf = { r: tpPrimo(t, 1) }; } if (f === 'fine') t.ris = [r(), r()]; return t; }"""
    CASI = [("a", {"pr": "sf"}), ("a", {"prima": 0}), ("a", {"fatta": 300, "prima": 330}), ("r1", {}), ("b", {"pr": "sf"}), ("b", {"pr": "campo"}), ("sf", {"acc": 1}), ("campo", {"acc": 0}), ("campo", {"acc": 0, "campo": [130]}), ("r2", {"acc": 1, "ok": 1, "sa": 1}), ("r2", {"acc": 1, "ok": 0, "sa": 0}), ("r2", {"acc": 0, "lato": 1}),
            ("fine", {"acc": 1, "ok": 1, "sa": 2, "off": 1, "altro": 1, "primo": 1}), ("fine", {"acc": 1, "ok": 0, "sa": 1, "off": 1, "altro": 0, "primo": 1}), ("fine", {"acc": 1, "ok": 1, "sa": 1, "off": 0, "altro": 0, "primo": 0}), ("fine", {"acc": 0, "lato": 1, "primo": 0}), ("fine", {"acc": 1, "ok": 1, "sa": 1, "off": 1, "altro": 0, "primo": 1, "fatte": {"mig": {"p": 6, "x": 0}, "fio": {"p": 7, "x": 1}}})]
    METTI = "([f, d, x]) => { (" + FASI + ")([f, x]); const t = progress.tp, { ok, primo, ...r } = d; Object.assign(t, r); if (ok !== undefined) t.sf.ok = ok; if (d.prima === 0) progress.best = {}; if (primo) t.ris.forEach(q => { q[0] = { fin: 400, pp: 0 }; }); saveProgress(); showMenu(); tpApri(); }"
    if "T4" in QUALI:
        g = 0
        for f, d in CASI:
            ctx, pg = pagina(); pg.evaluate(PREP, 5); pg.evaluate(METTI, [f, d, False]); a = pg.evaluate(TXT); sa = pg.evaluate("() => JSON.stringify(progress.tp)"); pg.reload(); pg.wait_for_timeout(150); pg.evaluate("() => { __seed(999); setModo('carriera'); livello = 'deriva'; __sv.fast(0); showMenu(); }"); pg.click("#goTp"); b = pg.evaluate(TXT); g += a == b and sa == pg.evaluate("() => JSON.stringify(progress.tp)"); ctx.close()
        chk(g == len(CASI), f"T4 pagina ricaricata: stessa finestra ed esiti {g} su {len(CASI)}")
    if "T5" in QUALI or "T7" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 6); E = []; W = []
        for f, d in CASI:
            pg.evaluate(METTI, [f, d, True]); pg.wait_for_timeout(30); E.append(pg.evaluate(ECC)); W.append((f, d, pg.evaluate(TXT)))
        if "T5" in QUALI: chk(max(E) <= 0, f"T5 finestre nei 1360x650 coi nomi più lunghi: eccesso massimo {max(0, max(E))} px su {len(E)}")
        if "T7" in QUALI:
            no = re.compile(r"può|potrebbe|rischi|attent|se il Faro|saputo|perd", re.I); pr = [x for f, d, x in W if f in ("a", "b", "sf", "campo") and no.search(x)]; chk(not pr, f"T7 prima della scelta nessun avviso né prezzo: 0 su {sum(f in ('a', 'b', 'sf', 'campo') for f, _, _ in W)}" + (f" {pr[:1]}" if pr else ""))
            x = [w for f, d, w in W if f == "fine"]; chk("ha saputo della sfida col Molo Lungo. Alla regata dei migliori manda" in x[0] and "sapeva della sfida" in x[1] and "Non vuole perderti" in x[1] and "Molo" not in x[2].split("ci vai tu")[-1].split("Alla regata dei migliori va")[-1] and "Faro Vecchio ha" not in x[3] and "sfida" not in x[3], "T7 quando l'effetto arriva dice da dove viene; se non è successo niente tace")
        ctx.close()
    if "T6" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 7); g = pg.evaluate("() => { let g = 0, d = 0; for (let k = 0; k < 40; k++){ __seed(300 + k); const t = tpNuova(); t.f = 'r2'; t.ris = [t.av.concat(0).map((_, i) => ({ fin: 500 + i, pp: 0 }))]; tpCorri('r2'); g += Math.sign(shiftSt.rate) === t.g[1].verso && giornata === 'gira'; d += t.g[1].verso > 0; } return [g, d]; }")
        chk(g[0] == 40 and 0 < g[1] < 40, f"T6 il vento della regata 2 gira dalla parte salvata {g[0]} su 40 (a destra {g[1]})"); ctx.close()
    if "T8" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 8); a = pg.evaluate("() => { sfDecidi = () => {}; giornataSorte = () => 'terra'; /* 1.5.1: la sfida della stagione la prova collaudo_conti.py */ __seed(8); progress.stagione = ivnStagione(); tor = progress.torneo = torNuovo(progress.stagione); torRegistra([{ fin: 500, pp: 0 }, ...tor.av.map((a, i) => ({ fin: 510 + i, pp: 0 }))]); saveProgress(); showMenu(); const p = JSON.parse(JSON.stringify(progress)); delete p.tp; return JSON.stringify(p); }")
        pg.click("#goTp"); pg.click("#tpGo"); pg.evaluate(ARRIVA, [2, 0, 1]); pg.wait_for_timeout(150); pg.click("#finTor"); pg.click("#tpSfida"); pg.click("#tpSfGo"); pg.evaluate(ARRIVA, [1, 0]); pg.wait_for_timeout(150); pg.click("#finTor"); pg.click("#tpGo2"); pg.evaluate("() => { document.getElementById('rRet').click(); __sv.run(1 / 60, 2); }"); pg.wait_for_timeout(150); pg.click("#finTor")
        b = pg.evaluate("() => { const p = JSON.parse(JSON.stringify(progress)); delete p.tp; return JSON.stringify(p); }"); r = pg.evaluate("() => progress.tp.ris[1][0].fin"); pg.click("#tpChiudi"); pg.click("#goTor"); t = fine_testo(pg)
        chk(a == b and r is None and "regata 2 di 2" in t.lower(), f"T8 torneo, stagione, diario e record come prima della tappa: {a == b}; ritirato nella regata 2: ultimo ({r}); il torneo riparte da dov'era"); ctx.close()
    if "T9" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 9)
        r = pg.evaluate("""() => { const out = { ang: [], vir: 0, coach: 0, d: [], prep: 0 }; for (let k = 0; k < 30; k++){ __seed(600 + k); const t = tpNuova(); t.ris = [t.av.concat(0).map((_, i) => ({ fin: 500 + i, pp: 0 }))]; t.f = 'sf'; t.acc = 1; t.sf = { r: tpPrimo(t, 1) }; tpCorri('sf');
            out.prep += !document.getElementById('cdSel').parentElement.hidden; out.ang.push(norm180(windOf(R.boats[0]) - S.h)); const v0 = TOAST_LOG.length; for (let j = 0; j < 90; j++){ __sv.run(1 / 60, 1); } out.vir += TOAST_LOG.slice(v0).some(x => /Virata/.test(x.text)) || S.tacks > 0; out.coach += !!(R.cr && R.cr.log.some(x => JSON.stringify(x).includes('partenza')));
            if (k < 10){ Object.assign(R.boats[0], { ai: aiParams('esperti'), side: 1, boardT: 0, boardMax: 40, rOff: 0, char: 'normale', startX: 0, capW: 0 }); R.boats[1].ai.up += 6; while (R.boats[0].fin === null && R.t < 900){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); } const b = R.boats[1], acqua = b.fin === null, testo = document.getElementById('rDoneText').textContent, me = R.boats[0].fin; for (let j = 0; j < 9000 && b.fin === null; j++) __sv.run(1 / 60, 1); out.d.push([t.sf.ok, t.sf.d, acqua, testo, b.fin === null ? null : b.fin - me]); } } return out; }""")
        chk(all(abs(a - 48) < 3 for a in r["ang"]) and not r["vir"] and not r["coach"] and not r["prep"], f"T9 inizio della sfida, 30 semi: angolo al vento {min(r['ang']):.0f}-{max(r['ang']):.0f} gradi, virate finte {r['vir']}, «partenza» del Coach {r['coach']}, preparazione mostrata {r['prep']}")
        v = [x for x in r["d"] if x[0] and x[2]]; chk(len(v) >= 4 and all(f"per {max(1, x[1])} s" in x[3] and x[4] is not None and abs(x[1] - x[4]) <= 10 for x in v), f"T9 vinta col rivale ancora in acqua: secondi scritti e veri {[(x[1], round(x[4] or -1)) for x in v]}")
        pg.evaluate("() => { const t = tpNuova(); t.ris = [t.av.concat(0).map((_, i) => ({ fin: 500 + i, pp: 0 }))]; t.f = 'sf'; t.acc = 1; t.sf = { r: tpPrimo(t, 1) }; tpCorri('sf'); R.boats[1].dsq = true; }"); pg.evaluate(ARRIVA, [1, 0]); x = pg.evaluate("() => [progress.tp.sf, document.getElementById('rDoneText').textContent]"); chk(x[0]["ok"] == 1 and x[0]["d"] == 0 and "non ha fatto i giri" in x[1], f"T9 rivale squalificato: {x[1]}")
        pg.evaluate(METTI, ["campo", {"acc": 0}, False]); a = pg.query_selector("#tpBasta") is not None; pg.click("#tpCampoGo"); pg.evaluate("() => { S.autoUsed = true; }"); y = pg.evaluate(FINISCE, 130); pg.click("#mNext"); z = pg.evaluate("() => [progress.tp.f, progress.tp.campo.length]"); pg.click("#tpBasta"); w = pg.evaluate("() => [progress.tp.f, progress.tp.lato]")
        chk(a and "non conta" in y["testo"] and z == ["campo", 0] and w == ["r2", 0], f"T9 campo con la scotta automatica: lo dice, e si va avanti lo stesso {z} {w}")
        pg.evaluate(METTI, ["campo", {"acc": 0, "campo": [131, 151]}, False]); chk(pg.evaluate("() => progress.tp.f") == "r2" and pg.query_selector("#tpGo2") is not None, "T9 usciti col Menu dopo due tentativi: si riparte dalla regata 2"); ctx.close()
    chk(not err, f"errori di pagina: {len(err)} {err[:2]}"); br.close()
print("ESITO: OK" if not bad else f"ESITO: {len(bad)} FALLITI"); sys.exit(bool(bad))
