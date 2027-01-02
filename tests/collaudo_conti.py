# I conti aperti e la sfida dentro la stagione (voce 224, js/conti.js, 1.5.1; docs/PROPOSTA-SCELTE-IN-STAGIONE.md): solo ?prova in carriera, stagione corta.
#   S1 (C7) le regate di stagione, prima e dopo la sfida (rifiutata o corsa), sono quelle della 1.5.0: barche al bit, stesso seme;  (C6) senza ?prova: collaudo_nuovo.py U1 e collaudo_diario.py
#      Dopo la sfida corsa il confronto e' con la 1.5.0 che ha corso la sfida della tappa di prova: una regata qualunque in mezzo cambia quella dopo, a pari seme, e succedeva gia' (30 dicembre)
#   S2 il giro coi pulsanti veri: sfida vinta, persa, rifiutata; ogni finestra chiusa e ricaricata torna uguale (C5); la sfida lasciata dal menu si rifa'; poi la regata col Fiocco, corsa o rifiutata; poi i migliori col Faro che manda un altro
#   S3 il caso, 3600 stagioni con risultati scritti a mano: una sfida al massimo a stagione, mai alle tappe 3 e 4 ne' dove c'e' stata la proposta di Lunardi, mai due proposte nella stessa tappa (C3), sempre il migliore degli altri circoli nella regata 1 (rifatto in Python),
#      il Fiocco sempre da una o due tappe dopo, o alla prima col posto libero (js/posti.js), tutti i seguiti visti almeno 20 volte (C4); le quote contro le probabilita' riscritte qui
#   S4 (C10) i contatti: colpa dell'altro non fa nascere la storia e non conta nell'obiettivo; colpa tua si'
#   S5 (C9) finestre a 1360x650, casi peggiori (nomi lunghi, obiettivo, riga di Lunardi, vento leggero, finale): 0 px di eccesso;  S6 stagione lasciata a meta', carriera di prima, gioco senza conti
# Uso: python tests/collaudo_conti.py [S1 ... S6]   (BROWSER=firefox)
import collections, json, os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
from guida_vecchia import GUIDA_VECCHIA
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.5.0"; BR = os.environ.get("BROWSER", "chromium"); TUTTE = [f"S{i}" for i in range(1, 7)]; QUALI = sys.argv[1:] or TUTTE
if set(QUALI) - set(TUTTE): sys.exit("prove che non esistono: " + " ".join(sorted(set(QUALI) - set(TUTTE))))
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
SEME += " addEventListener('DOMContentLoaded', () => { if (typeof AVV !== 'undefined') { AVV.riempie = () => false; if (typeof spoNasce !== 'undefined') spoNasce = () => {}; } });" # 1.5.4: qui le storie della lista (js/storie.js) restano spente: prenderebbero i posti vuoti; le prova collaudo_storie.py
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
PARTI = [int(x) for x in os.environ.get("PARTI", "0,1,2").split(",")] # le regate di S1, per lanciarle in processi separati
PREP = """s => { __seed(s); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu(); }"""
# stagione nuova con Lunardi gia' sistemato (nuo), e l'aiuto che scrive una regata: p = il mio posto
STAG = "([s, nuo]) => { __seed(s); progress.stagione = ivnStagione(); if (nuo) progress.diario.nuo = nuo; stBozza = null; tor = null; torBozza = null; saveProgress(); }"
REG = """([p, c]) => { if (progress.stagione) __seed(p * 1000 + 10 * progress.stagione.tappe.filter(stFatta).length + (tor && !tor.fine ? tor.ris.length : 0)); /* l'altra batteria sempre uguale, su ogni computer */ if (tor && tor.fine) tor = null; if (!tor) tor = progress.torneo = torNuovo(progress.stagione); const f = tor.av.map((a, i) => i + 1), x = []; f.splice(p - 1, 0, 0); f.forEach((i, k) => { x[i] = { fin: 500 + k, pp: 0, ...(c && i === 1 ? { c } : {}) }; }); torRegistra(x); }"""
TXT = "() => document.getElementById('torBody').innerText"; APRI = "() => { __sv.torApri(); }"
ECC = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return Math.max(b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.ceil(d.getBoundingClientRect().height) - 650); }"
TERRA = "() => { giornataSorte = () => 'terra'; }" # 1.5.2: il campo prenderebbe il posto della sfida; col vento a sorte: S3 e collaudo_posti.py
CONTO = "() => ((JSON.parse(MEMORIA.getItem(STORE)).diario || {}).conti || []).at(-1) || null"
CORRI = "s => { const sv = __sv, dt = 1 / 60; __seed(s); openItem(['r', 't']); const R = sv.R, me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); sv.run(dt, 1); } sv.torChiudi(); return R.boats.map(b => [b.name, b.fin, b.pp || 0, b.S.x, b.S.y, b.S.h].join()).join('|') + '|' + giornata + '|' + Math.sign(shiftSt.rate || 0); }"
MESSO = "([mio, suo]) => { const R = __sv.R; R.t = 300; R.boats[1].fin = suo; R.boats[0].fin = mio; __sv.run(1 / 60, 1); return document.getElementById('rDoneText').textContent; }"
FORZA = "([n, v]) => { const t = AVV.tira; AVV.tira = (id, k, m, x) => id === 'sfida' && m === n ? (v ? AVV.trova(AVV.SCHEDE.sfida[k], m)[0] : null) : t(id, k, m, x); }" # fa uscire (o no) un tiro, per provare le finestre
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    def pagina(root=ROOT, q="?prova"):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(60000 if "S1" in QUALI else 6000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + q + "#collaudo"); pg.wait_for_timeout(200); pg.evaluate(TERRA) if root == ROOT and q else None; return ctx, pg
    def ricarica(pg): pg.reload(); pg.wait_for_timeout(200); pg.evaluate(TERRA); pg.evaluate("() => { __sv.fast(0); __sv.torApri(); }")
    if "S1" in QUALI:
        subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js img | tar -x -C '{td}'", shell=True, check=True); f = []; viste = []; giri = []
        for root in (td, ROOT):
            r = []
            for j, sc in ((j, (0, 1, 0)[j]) for j in PARTI):
                ctx, pg = pagina(root); pg.evaluate(GUIDA_VECCHIA); pg.evaluate(PREP, 80 + j); pg.evaluate(STAG, [90 + j, {"sc": 0, "es": "resta", "vista": -1}]); pg.evaluate("s => { __seed(s); tor = progress.torneo = torNuovo(progress.stagione); }", 95 + j)
                r.append(pg.evaluate(CORRI, 1000 + j))
                if root == ROOT:
                    pg.evaluate(FORZA, ["arriva", 1]); pg.evaluate("() => { showMenu(); __sv.torApri(); }"); viste.append(pg.query_selector("#sfSi") is not None)
                    if sc: pg.click("#sfSi"); pg.click("#sfGo"); pg.evaluate(MESSO, [200, 210]); pg.wait_for_timeout(150); pg.click("#finTor")
                    else: pg.click("#sfNo")
                elif sc: pg.evaluate("() => { showMenu(); tpNuova(); progress.tp.f = 'sf'; progress.tp.sf = { r: 1 }; tpCorri('sf'); }"); pg.evaluate(MESSO, [200, 210]); pg.evaluate("() => { showMenu(); tor = progress.torneo; }")
                if root == ROOT: v = int(f[0][len(r)].rsplit('|', 1)[1]); giri.append(v); pg.evaluate("v => { Object.assign(progress.stagione.tappe[0].po, { g: v ? 'gira' : 'terra', v: v || 1 }); }", v) # 1.5.2: il vento della regata 2 si decide prima; qui e' quello uscito nella RIF
                r.append(pg.evaluate(CORRI, 2000 + j)); ctx.close()
            f.append(r)
        chk(viste == [True] * len(PARTI) and f[0] == f[1] and len(set(f[1])) == 2 * len(PARTI) > 0 and "NaN" not in str(f), f"S1 regate di stagione come la {RIF}: {sum(a == b for a, b in zip(*f))} su {2 * len(PARTI)}, sfida vista {sum(viste)} volte su {len(PARTI)}, a parità di vento (gira: {giri})")
    ecc = []
    if "S2" in QUALI:
        for via, ok_, fio in (("vinta, poi il Fiocco", 1, 1), ("persa, poi il Fiocco rifiutato", 0, 0), ("rifiutata", None, None)):
            ok = []; ctx, pg = pagina(); C = lambda i: pg.query_selector(i) is not None; pg.evaluate(PREP, 31); pg.evaluate(STAG, [31, {"sc": 0, "es": "resta", "vista": -1}]); pg.evaluate(FORZA, ["arriva", 1]); pg.evaluate(REG, [2, None]); pg.evaluate(APRI)
            def torna(nome):
                ecc.append((nome, pg.evaluate(ECC))); t = pg.evaluate(TXT); s = pg.evaluate("() => MEMORIA.getItem(STORE)"); pg.click("#contoChiudi"); pg.evaluate(APRI); a = pg.evaluate(TXT) == t; ricarica(pg); ok.append((f"{nome}: chiusa e ricaricata torna uguale", a and pg.evaluate(TXT) == t and pg.evaluate("() => MEMORIA.getItem(STORE)") == s)); return t
            t = torna("proposta"); c = pg.evaluate(CONTO); cir = ["", "Il Molo Lungo", "Punta Serena"][c["c"]]
            ok.append((f"la proposta {t[-170:]!r}", f"{cir} ti ha visto in regata. Ti sfida: tu contro il loro migliore in acqua, {c['chi']}." in t and C("#sfSi") and C("#sfNo") and not C("#torGo") and "dopo la regata 1 di 2" in t))
            if ok_ is None:
                pg.click("#sfNo"); ok.append(("dopo il no la regata 2, e silenzio", C("#torGo") and "sfid" not in pg.evaluate(TXT).lower())); pg.evaluate(REG, [2, None])
                for j in range(3):
                    pg.evaluate("() => { if (progress.stagione.mig) progress.stagione.mig.da = 0; }"); pg.evaluate(APRI); ok.append((f"tappa {j + 2}: niente", not C("#fioSi") and not C("#sfSi"))); pg.evaluate(REG, [2, None]); pg.evaluate(APRI); ok.append((f"tappa {j + 2}, seconda: niente", not C("#sfSi"))); pg.evaluate(REG, [2, None])
                ok.append(("conto chiuso", pg.evaluate(CONTO) == {**c, "sc": 0})); no = [m for m, v in ok if not v]; chk(not no, f"S2 {via}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else "")); ctx.close(); continue
            pg.click("#sfSi"); t = torna("da correre"); ok.append(("ti aspetta", c["chi"] + " ti aspetta." in t and C("#sfGo") and not C("#torGo"))); T0 = pg.evaluate("() => JSON.stringify([progress.torneo.ris, progress.torneo.regate, progress.diario.r])"); pg.click("#sfGo")
            n = pg.evaluate("() => [R.boats.map(b => b.name), R.phase, R.boats.map(b => b.leg), toWF(R.boats[0].S.x, R.boats[0].S.y)[1] - toWF(R.boats[1].S.x, R.boats[1].S.y)[1], R.giri, document.getElementById('rRestart').hidden]"); ok.append((f"inseguimento {n}", n[0][1:] == [c["chi"]] and n[1] == "race" and n[2] == [1, 1] and 15 < n[3] < 25 and n[4] and n[5]))
            pg.evaluate("() => { __sv.run(1 / 60, 120); }"); ricarica(pg); ok.append(("pagina chiusa a metà sfida: si rifà", C("#sfGo") and pg.evaluate(CONTO).get("ok") is None)); pg.click("#sfGo"); pg.evaluate("() => { __sv.run(1 / 60, 60); showMenu(); __sv.torApri(); }"); ok.append(("lasciata dal menu: si rifà", C("#sfGo"))); pg.click("#sfGo")
            t = pg.evaluate(MESSO, [200, 212] if ok_ else [212, 200]); c = pg.evaluate(CONTO); ok.append((f"arrivo {t} {c}", ("Sfida vinta: hai preso" if ok_ else "Sfida persa: non hai preso") in t and c["ok"] == ok_ and c["d"] == (12 if ok_ else 0) and c["sa"] in (0, 1)))
            pg.wait_for_timeout(150); pg.click("#finTor"); t = pg.evaluate(TXT); ok.append(("poi la regata 2, senza anticipare niente", C("#torGo") and "Corri la regata 2" in t and "Faro" not in t and "sfid" not in t.lower() and T0 == pg.evaluate("() => JSON.stringify([progress.torneo.ris, progress.torneo.regate, progress.diario.r])")))
            pg.evaluate(FORZA, ["offerta", 1]); pg.evaluate(FORZA, ["arriva", 0]); pg.evaluate("() => { diaDati().conti[0].sa = 1; }"); pg.evaluate(REG, [2, None]); c = pg.evaluate(CONTO); ok.append((f"il Fiocco una o due tappe dopo {c.get('q')}", c["off"] == 1 and c["q"] in (1, 2)))
            for j in (1, 2, 3):
                if j == 3: # 1.5.2: i migliori fra la terza e la quarta
                    pg.evaluate(APRI); t = pg.evaluate(TXT); m = pg.evaluate("() => [progress.stagione.mig.p, stClassifica(progress.stagione).map(x => x.id)]"); primo = next(x for x in m[1] if x == "*" or x in ("Andrea Tosi", "Valentina Sartori", "Davide Lunardi")) == "*"; ecc.append(("i migliori", pg.evaluate(ECC)))
                    ok.append((f"i migliori {t[:260]!r}", primo and C("#migAvanti") and not C("#migSi") and f"ha saputo che alla tappa 1 hai corso la sfida {'di Punta Serena' if c['c'] == 2 else 'del Molo Lungo'}" in t and "Sei il primo del circolo" in t and f"manda {m[0][0]}" in t and m[0][0] != "*")); ricarica(pg); ok.append(("ricaricata uguale", pg.evaluate(TXT) == t)); pg.click("#migAvanti")
                pg.evaluate(APRI); t = pg.evaluate(TXT); ok.append((f"tappa {j + 1}: {'Fiocco' if j == c['q'] else 'niente'}", C("#fioSi") == (j == c["q"]) and C("#torGo") != C("#fioSi")))
                if j == c["q"]:
                    t = torna("il Fiocco"); ok.append((f"da dove viene {t!r}", f"Alla tappa 1 hai {'vinto' if ok_ else 'perso'} la sfida con {c['chi']}" in t and "ti fanno provare il loro Fiocco" in t))
                    if fio:
                        pg.click("#fioSi"); n = pg.evaluate("() => [R.boats.length, R.fiocco, R.boats.slice(1).every(b => nuoCir(b.name)), giornata !== null]"); ok.append((f"sei barche col Fiocco, tutte di altri circoli {n}", n == [6, True, True, True])); pg.evaluate("() => { __sv.run(1 / 60, 60); showMenu(); __sv.torApri(); }"); ok.append(("lasciata dal menu si rifà", C("#fioSi"))); pg.click("#fioSi")
                        r = pg.evaluate("s => { const sv = __sv, dt = 1 / 60; __seed(s); const R = sv.R, me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 1800){ sv.pilota(dt); sv.run(dt, 1); } return [me.fin !== null, document.getElementById('rDoneText').textContent]; }", 5); f = pg.evaluate(CONTO)["fio"]; ok.append((f"regata vera {r} {f}", (f["x"] == 0) == r[0] and 1 <= f["p"] <= 6)); pg.wait_for_timeout(150); pg.click("#finTor")
                    else: pg.click("#fioNo"); ok.append(("rifiutata", pg.evaluate(CONTO)["fio"] == 0))
                    ok.append(("poi la tappa", C("#torGo") and "Inizia la tappa" in pg.evaluate(TXT))); ricarica(pg); ok.append(("una volta sola", C("#torGo") and not C("#fioSi")))
                if j == 2: pg.evaluate(FORZA, ["altro", 1])
                pg.evaluate(REG, [1, None]); pg.evaluate(REG, [1, None])
            no = [m for m, v in ok if not v]; chk(not no, f"S2 {via}: {len(ok) - len(no)} passi su {len(ok)}" + (f", falliti {no}" if no else "")); ctx.close()
        chk(max(e for _, e in ecc) <= 0, f"S2 finestre: eccesso massimo {max(0, max(e for _, e in ecc))} px su {len(ecc)}" + str([x for x in ecc if x[1] > 0]))
    if "S3" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 41)
        GIOCA = """([da, n]) => { let q = da * 7919 + 13; const d = () => { q = q + 0x6D2B79F5 | 0; let t = Math.imul(q ^ q >>> 15, 1 | q); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }, out = [];
          for (let y = da; y < da + n; y++){ __seed(y); progress.diario = undefined; delete progress.stagione; delete progress.torneo; delete progress.finale; tor = null; torBozza = null; const S = progress.stagione = ivnStagione(), N = progress.diario.nuo, prima = y % 3 === 0; if (!prima) Object.assign(N, { sc: 0, es: 'resta', vista: -1 });
            const f = d(), o = { prop: [], prima, attesi: [], tappe: [] }; for (let j = 0; j < 4; j++){ tor = null; torBozza = torNuovo(S); const T = torBozza; posDecidi(T); if (nuoChiede(T)){ o.prop.push([j, 'nuo']); N.sc = d() < 0.5 ? 1 : 0; if (N.sc) N.u = 1; }
                sfDecidi(T); const c0 = sfDi(S); if (contoChiede(T)){ o.prop.push([j, 'fio']); c0.fio = 0; if (j < c0.q) o.male = 1; } tor = progress.torneo = T; torBozza = null;
                const riga = () => { const x = [{ fin: Math.round(500 + 100 * d() * (1.3 - f)), pp: 0 }]; T.av.forEach(() => x.push({ fin: Math.round((500 + 100 * d()) * 10) / 10, pp: d() < 0.1 ? 1 : 0 })); return x; };
                torRegistra(riga()); const prima = sfDi(S); sfDecidi(T); sfDecidi(T); if (posAperto(T)){ o.prop.push([j, 'cmp']); posDi(T).sc = 0; } const c = sfDi(S); if (c && !prima){ o.prop.push([j, 'sf']); o.sf = [c.chi, c.c, T.av.map(a => [a.nome, nuoCir(a.nome)]), T.ris[0].map(r => [r.fin, r.pp])]; c.sc = d() < 0.8 ? 1 : 0; if (c.sc){ c.ok = d() < 0.5 ? 1 : 0; c.d = c.ok ? Math.floor(d() * 20) : 0; c.sa = AVV.tira('sfida', c.ok ? 'siOk' : 'siKo', 'saputo') ? 1 : 0; } }
                o.idonea = o.idonea || []; if (!prima) o.idonea.push([j, T.sf ?? null]); if (contoChiede(T)) o.male = 1; torRegistra(riga()); if (j === 2){ o.cl = stClassifica(S).map(x => x.id); S.mig.da = 0; } }
            Object.assign(o, { conto: sfDi(S), n: contiDi().length, cir: o.cl.map(nuoCir), mig: S.mig.p, pos1: sfDi(S) ? stOrdine(S, S.tappe[sfDi(S).j]).indexOf('*') + 1 : 0 }); out.push(o); } return out; }"""
        X = []; pg.reload(); pg.wait_for_timeout(200); pg.evaluate("() => __sv.fast(0)") # qui il vento e' a sorte
        for k in range(24): X += pg.evaluate(GIOCA, [6000 + 150 * k, 150])
        una = all(x["n"] <= 1 and sum(p[1] == "sf" for p in x["prop"]) == x["n"] for x in X); tap = collections.Counter(p[0] for x in X for p in x["prop"] if p[1] == "sf"); due = sum(len({p[0] for p in x["prop"]}) != len(x["prop"]) for x in X); male = sum("male" in x for x in X)
        chk(una and set(tap) == {0, 1} and sum(p[1] == "cmp" for x in X for p in x["prop"]) > 1000 and not due and not male, f"S3 {len(X)} stagioni, sfide {sum(tap.values())} (tappe {dict(sorted(tap.items()))}), mai due a stagione, tappe con due proposte {due}")
        P = [x for x in X if x["prima"]]; chk(len(P) > 300 and all([0, "nuo"] in x["prop"] and [0, "sf"] not in x["prop"] for x in P), f"S3 alla tappa di Lunardi mai la sfida: {len(P)} stagioni")
        Q = [x for x in X if x.get("sf")]; g = sum(dict(x["sf"][2])[x["sf"][0]] == x["sf"][1] != 0 for x in Q); pari = 0; m = 0
        for x in Q:
            chi, c, av, ris = x["sf"]; dnf = len(ris) + 1; pt = [min(dnf, 1 + sum(o[0] < r[0] for o in ris) + r[1] * round(2 * dnf) / 10) for r in ris]; altri = {n: round(pt[i + 1], 6) for i, (n, k) in enumerate(av) if k}; m += altri[chi] == min(altri.values()); pari += list(altri.values()).count(min(altri.values())) > 1
        chk(g == m == len(Q) > 500, f"S3 ti sfida sempre il migliore degli altri circoli nella regata 1: {m} su {len(Q)} (a pari punti {pari})")
        def quota(nome, L, att):
            n = len(L); k = sum(L); a = att * 100; s = 3 * (att * (1 - att) / max(1, n)) ** .5 * 100 # tre scarti tipo
            chk(n >= 100 and k >= 20 and abs(100 * k / n - a) <= s, f"S3 {nome}: {k} su {n} ({100 * k / max(1, n):.1f}, atteso {a:.0f} ± {s:.1f})")
        quota("arriva quando può", [z[1] for x in X for z in x["idonea"] if z[1] is not None], .5)
        SI = [x["conto"] for x in Q if x["conto"]["sc"]]; chk(all("off" not in x["conto"] and "sa" not in x["conto"] for x in Q if not x["conto"]["sc"]) and sum(not x["conto"]["sc"] for x in Q) > 50, "S3 dopo un no niente seguiti")
        for ok_, s in ((1, .60), (0, .35)): quota(f"il Faro lo sa, sfida {'vinta' if ok_ else 'persa'}", [c["sa"] for c in SI if c["ok"] == ok_], s)
        for av in (1, 0):
            for netta in (1, 0): quota(f"il Fiocco, vinta{', netta' if netta else ''}, {'primi cinque' if av else 'oltre il quinto'}", [x["conto"]["off"] for x in Q if x["conto"].get("ok") == 1 and (x["pos1"] <= 5) == bool(av) and (x["conto"]["d"] >= 10) == bool(netta)], .55 + .2 * av + .15 * netta)
        quota("il Fiocco, persa", [x["conto"]["off"] for x in Q if x["conto"].get("ok") == 0], .15)
        d = collections.Counter(c["q"] - c["j"] for c in SI if c["off"]); FJ = [[p[0] for p in x["prop"] if p[1] == "fio"] for x in Q if x["conto"].get("off")]; fatte = sum(len(f) == 1 for f in FJ); rit = collections.Counter(f[0] - x["conto"]["q"] for f, x in zip(FJ, [x for x in Q if x["conto"].get("off")]) if f); chk(set(d) == {1, 2} and min(d.values()) >= 20 and set(rit) <= {0, 1, 2} and rit[0] and rit[1] and fatte == sum(d.values()), f"S3 il Fiocco arriva sempre, dopo {dict(d)} tappe: {fatte} su {sum(d.values())}, aspettando il campo {dict(sorted(rit.items()))}")
        A = [x for x in Q if "altro" in x["conto"]]; giusti = 0
        for x in X:
            faro = [n for n, c in zip(x["cl"], x["cir"]) if c == 0]; c = x["conto"] or {}; tocca = faro[0] == "*" and c.get("sa") == 1; giusti += x["mig"][0] == (faro[1] if c.get("altro") else faro[0]) and ("altro" in c) == bool(tocca)
        quota("il Faro manda un altro, se lo sa e sei il primo (fra i primi cinque)", [x["conto"]["altro"] for x in A if x["cl"].index("*") < 5], .3); chk(giusti == len(X), f"S3 alla regata dei migliori va chi deve: {giusti} stagioni su {len(X)}, un altro al posto tuo {sum(x['conto']['altro'] for x in A)}"); ctx.close()
    if "S4" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 51); out = []
        for c in ("s", "t", "st", "ss", "tst"):
            pg.evaluate("() => { progress.diario = undefined; delete progress.stagione; delete progress.torneo; }"); pg.evaluate(STAG, [51, {"sc": 0, "es": "resta", "vista": -1}]); pg.evaluate("() => { progress.stagione.sfNo = 1; AVV.tira = (t => (id, k, n, x) => n === 'arriva' ? null : t(id, k, n, x))(AVV.tira); }"); pg.evaluate(REG, [6, c])
            for _ in range(7): pg.evaluate(REG, [6, None])
            r = pg.evaluate("() => { const S = progress.stagione; if (S.mig) S.mig.da = 0; delete progress.finaleSp; S.fine.pos = 9; S.fine.finV = 'x'; tor = null; delete progress.torneo; const q = ivnRiga(S); return [q.st, q.n ?? null, q.st ? ivnStoria(q).dom : '']; }"); out.append((c, r))
        chk([(c, r[0], r[1]) for c, r in out] == [("s", 0, None), ("t", 3, 1), ("st", 3, 1), ("ss", 0, None), ("tst", 3, 2)] and "2 contatti per colpa tua con" in out[4][1][2], f"S4 la storia nasce solo per colpa tua {out}")
        r = pg.evaluate("""() => { const o = []; for (const c of [null, 's', 't']) for (const sc of [1, 0]){ const S = progress.stagione, nome = S.tappe[0].bat[0][1]; progress.diario = { v: 1, st: 2, r: [{ s: 2, t: 0, k: 0, p: 3, n: 6, ...(c ? { c: [[nome, c]] } : {}) }], inv: [{ s: 1, st: 3, r: nome, n: 1, sc }], nuo: progress.diario.nuo }; S.dia = 2; const fine = S.fine; delete S.fine; const ob = ivnObiettivo(S); S.fine = fine; o.push([c, sc, ivnEsito(S).split(nome).join('X'), ob.split(nome).join('X')]); } return o; }""")
        for x in r: print("     ", x)
        chk([x[2][:46] for x in r] == [y[:46] for y in ("Una stagione intera senza toccarvi. X ha chiesto se", "Nessun contatto con X. È passata da sola.", "Una stagione intera senza contatti per colpa tua. X", "Nessun contatto per colpa tua con X. È passata da sola.", "1 contatto per colpa tua anche quest'anno. A X avevi", "1 contatto per colpa tua anche quest'anno. Da X non")] and r[2][3].endswith("Finora 0.") and r[4][3].endswith("Finora 1."), "S4 obiettivo ed esito contano solo la colpa tua, e non dicono «senza toccarvi» se vi siete toccati"); ctx.close()
    if "S4" in QUALI: # un inverno della 1.5.0 ancora senza risposta: n contava anche la colpa dell'altro
        ctx, pg = pagina(); pg.evaluate(PREP, 52); out = []
        for c in ("ss", "st", "t"):
            r = pg.evaluate("""c => { __seed(52); delete progress.stagione; progress.diario = undefined; const S = progress.stagione = ivnStagione(), nome = S.tappe[0].bat[0][1]; S.dia = 1; S.tappe.forEach(t => { t.ord = t.bat.flat(); }); S.fine = { pos: 9, finV: 'x' }; Object.assign(progress.diario, { st: 1, r: [{ s: 1, t: 0, k: 0, p: 3, n: 6, c: [[nome, c]] }], inv: [{ s: 1, st: 3, r: nome, n: c.length, rp: 0, rn: 1 }] });
              const q = ivnRiga(S), n = progress.diario.inv.length, q2 = ivnRiga(S); return [q.st, q.n ?? null, n, q === q2]; }""", c); out.append((c, r))
        chk(out == [("ss", [0, None, 1, True]), ("st", [3, 1, 1, True]), ("t", [3, 1, 1, True])], f"S4 inverno salvato con la 1.5.0: la domanda si rifà coi soli contatti per colpa tua {out}"); ctx.close()
    if "S2" in QUALI: # Lunardi cresciuto, passato al Molo: forte anche nella sfida e nella regata col Fiocco
        ctx, pg = pagina(); pg.evaluate(PREP, 53); pg.evaluate(STAG, [53, {"sc": 0, "es": "molo", "vista": -1}]); r = pg.evaluate("() => { rivaleTr(NUO); progress.rivali[NUO].tr = [0, 0]; const S = progress.stagione, o = S.tappe[0].bat.flat().filter(x => x !== NUO); S.tappe[0].ord = [NUO, ...o]; fioCorri(); const a = tor.av.find(x => x.nome === NUO); return a ? [a.liv, a.ai.tr] : null; }"); chk(r == ["esperti", [0, 0]], f"S2 Lunardi al Molo, nella regata col Fiocco va forte {r}"); ctx.close()
    if "S5" in QUALI:
        ecc = []; ctx, pg = pagina(); pg.evaluate(PREP, 61)
        for s in range(12): # la finestra della tappa col testo piu' lungo: obiettivo d'inverno (penalita' o contatti), riga di Lunardi, regata leggera; e quella della finale
            for q in ({"s": 1, "st": 15, "r": "Giorgio Pellegrini", "p": 3, "x": 2.4, "rp": 10, "rn": 12, "sc": 0}, {"s": 1, "st": 3, "r": "Valentina Sartori", "n": 3, "rp": 2, "rn": 12, "sc": 1}):
                pg.evaluate("""([s, q]) => { __seed(s); delete progress.stagione; progress.diario = { v: 1, st: 1, r: [], inv: [q], dod: NUO, nuo: { sc: 1, u: 1, es: 'molo', m: 1, vista: -1 } }; progress.stagione = ivnStagione(); Object.assign(progress.diario.nuo, { es: 'molo', m: 1 }); delete progress.diario.nuo.vista; const S = progress.stagione, b = S.tappe[0].bat, i = b[1].indexOf(NUO); if (i >= 0) [b[0][1], b[1][i]] = [b[1][i], b[0][1]]; S.tappe[0].tws = 12; tor = null; torBozza = null; stBozza = null; __sv.torApri(); }""", [500 + s, q])
                t = pg.evaluate(TXT); ecc.append(("tappa 1", pg.evaluate(ECC), "Obiettivo dell'inverno" in t and "l'ha preso con sé" in t))
                pg.evaluate("() => { torSchedeMostra(tor || torBozza, ''); document.getElementById('torIndietro').click(); }")
            pg.evaluate("s => { __seed(s); const S = progress.stagione; S.tappe.forEach(t => { t.ord = t.bat.flat(); }); S.fine = { pos: 2 }; progress.finale = true; progress.finaleSp = true; progress.finaleRivali = S.tappe[0].bat.flat().filter(x => x !== '*').sort((a, b) => b.length - a.length).slice(0, 5); progress.albo = [{ d: '2026-12-30', pos: 2, v: 'Valentina Sartori' }]; tor = null; torBozza = null; __sv.torApri(); }", s)
            t = pg.evaluate(TXT); ecc.append(("finale", pg.evaluate(ECC), "La finale del circuito" in t)); pg.evaluate("() => { delete progress.finaleSp; delete progress.finale; }")
        # la sfida: nomi piu' lunghi, tabella con penalita', nota di regata chiusa di colpo
        for s in range(6):
            pg.evaluate(STAG, [700 + s, {"sc": 0, "es": "resta", "vista": -1}]); pg.evaluate("() => { delete progress.torneo; }"); pg.evaluate(REG, [3, None])
            for fase in ("proposta", "corsa"): pg.evaluate("f => { const T = progress.torneo; tor = T; T.sf = 1; T.ris[0].forEach(r => { r.pp = 1; }); diaDati().conti = [{ id: 'sf', s: diaStagione(T), j: T.st, chi: T.av[2].nome, c: 2, w: 0, ...(f === 'corsa' ? { sc: 1 } : {}) }]; torMostra('La regata 1 è stata chiusa di colpo: vale il tuo arrivo.'); }", fase); ecc.append((fase, pg.evaluate(ECC), pg.query_selector("#sfSi" if fase == "proposta" else "#sfGo") is not None))
        # il Fiocco e i migliori coi nomi e i testi piu' lunghi
        for ok_ in (0, 1): pg.evaluate("""ok => { delete progress.torneo; tor = null; torBozza = null; const S = progress.stagione; S.fine = undefined; S.dia = S.dia || 1; S.tappe.forEach((t, i) => { if (i) delete t.ord; else t.ord = t.bat.flat(); }); const j = S.tappe.findIndex(t => !stFatta(t)); delete S.mig; S.tappe.forEach(t => { delete t.po; }); diaDati().conti = [{ id: 'sf', s: S.dia, j: 0, chi: 'Valentina Sartori', c: 1, w: 0, sc: 1, ok, d: 0, sa: 1, off: 1, q: j }]; torBozza = torNuovo(S); torMostra('La regata 2 è stata chiusa di colpo: vale il tuo arrivo.'); }""", ok_); ecc.append(("Fiocco", pg.evaluate(ECC), pg.query_selector("#fioSi") is not None))
        pg.evaluate("() => { const S = progress.stagione; S.tappe.forEach(t => { t.ord = ['*', ...t.bat.flat().filter(x => x !== '*')]; }); S.fine = { pos: 1 }; diaDati().conti[0].altro = 1; S.mig = { da: 1, p: ['Valentina Sartori', 'Giorgio Pellegrini', 'Riccardo Bassi'], a: ['Marta Ferraresi', 'Irene Moretto', 'Tommaso Brunelli'], w: 0 }; tor = null; migMostra('La regata 2 è stata chiusa di colpo: vale il tuo arrivo.'); }"); ecc.append(("migliori", pg.evaluate(ECC), "ha saputo che alla tappa 1" in pg.evaluate(TXT)))
        M = collections.defaultdict(list); [M[n].append(e) for n, e, _ in ecc]; chk(all(v for _, _, v in ecc) and max(e for _, e, _ in ecc) <= 0, f"S5 eccesso massimo per finestra { {n: max(0, max(v)) for n, v in M.items()} } px, su {len(ecc)}, testi voluti {sum(v for _, _, v in ecc)}, mancano in {sorted({n for n, _, v in ecc if not v})}"); ctx.close()
    if "S6" in QUALI:
        ctx, pg = pagina(); pg.evaluate(PREP, 71); pg.evaluate(STAG, [71, {"sc": 0, "es": "resta", "vista": -1}]); pg.evaluate(FORZA, ["arriva", 1]); pg.evaluate(REG, [2, None]); pg.evaluate(APRI); pg.click("#sfSi"); pg.evaluate("() => { const c = sfDi(progress.stagione); Object.assign(c, { ok: 1, d: 5, sa: 1 }); }"); pg.evaluate(FORZA, ["offerta", 1]); pg.evaluate(REG, [2, None])
        r = pg.evaluate("() => { delete progress.stagione; delete progress.torneo; tor = null; torBozza = null; progress.stagione = ivnStagione(); const o = []; for (let j = 0; j < 4; j++){ const T = torNuovo(progress.stagione); posDecidi(T); o.push(contoChiede(T)); tor = progress.torneo = T; for (let k = 0; k < 2; k++){ const x = T.av.map((a, i) => ({ fin: 501 + i, pp: 0 })); torRegistra([{ fin: 500, pp: 0 }, ...x]); } tor = null; } return [o, sfDi(progress.stagione), 'altro' in contiDi()[0]]; }"); chk(r == [[False] * 4, None, False], f"S6 stagione lasciata: il conto si chiude lì {r}"); ctx.close()
        ctx, pg = pagina(); pg.evaluate(PREP, 72); pg.evaluate("() => { __seed(8); progress.diario = { v: 1, st: 3, r: [] }; progress.stagione = Object.assign(stNuova(null, 'naz'), { corta: true }); saveProgress(); }")
        for j in range(8): pg.evaluate(REG, [1 + j % 6, None]); pg.evaluate("() => { if (progress.torneo){ __sv.torApri(); document.getElementById('torDlg').close(); const c = sfDi(progress.stagione); if (c && c.sc === undefined) c.sc = 0; } }") if j else pg.evaluate(FORZA, ["arriva", 1])
        x = pg.evaluate("() => [!!progress.stagione.fine, contiDi().length]"); chk(x == [True, 1], f"S6 una stagione cominciata prima, senza conti: la sfida arriva e la stagione va in fondo {x}"); ctx.close()
        ctx, pg = pagina(q=""); pg.evaluate(PREP, 73); r = pg.evaluate("() => { __seed(9); progress.stagione = stNuova(null, 'naz'); tor = progress.torneo = torNuovo(progress.stagione); torRegistra([0, 1, 2, 3, 4, 5].map(i => ({ fin: 500 + i, pp: 0 }))); __seed(3); const a = Math.random(); __seed(3); __sv.torApri(); return [progress.diario ?? null, tor.sf ?? null, !!document.getElementById('sfSi'), Math.random() === a]; }"); chk(r == [None, None, False, True], f"S6 senza ?prova niente conti e nessun numero a caso consumato {r}"); ctx.close()
    chk(not err, "nessun errore di pagina" + (f": {err[:3]}" if err else "")); br.close()
print("ESITO:", "TUTTO OK" if not bad else f"{len(bad)} FALLITI"); sys.exit(bool(bad))
