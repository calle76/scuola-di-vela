# La barca che si consuma (voce 224, js/usura.js, 1.5.0; docs/PROPOSTA-USURA.md): solo ?prova in carriera, stagione corta. Criteri scritti prima del codice.
#   U1 la regata non cambia: 20 regate di stagione, stesso seme, contro la 1.4.99: barche al bit
#   U2 i colpi contati sono quelli successi: 20 regate col pilota e con errori provocati, contro metri che non passano dal registro degli errori (i contatori della barca, l'elenco delle penalita');
#      «-» = il pilota cazza prima di strambare, per avere regate pulite; almeno 5 regate con un urto per colpa mia, 5 con una scuffia, 5 con una strambata violenta; un urto senza colpa non conta
#   U3 una regata pulita consuma al massimo 12 punti a pezzo;  U4 resta: pagina ricaricata, regata lasciata dal menu, pagina chiusa a meta' regata; una volta sola per regata; finale si', allenamento no; stagione nuova da capo
#   U5 tasto e finestra a 1360x650, anche con tutto rovinato: 0 px di eccesso, il menu non scorre;  U6 senza ?prova, nel gioco libero e fuori dalla stagione: niente tasto e niente nel salvataggio
#   U7 taratura (non e' una prova che i numeri siano giusti: sono le stesse regate su cui sono stati scelti): 4000 stagioni da 8 regate pescate fra le 37 di Ale
# Uso: python tests/collaudo_usura.py [U1 ... U7]   (BROWSER=firefox)
import os, pathlib, random, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
from guida_vecchia import GUIDA_VECCHIA
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.4.99"; BR = os.environ.get("BROWSER", "chromium")
QUALI = sys.argv[1:] or [f"U{i}" for i in range(1, 8)]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
PARTI = [int(x) for x in os.environ.get("PARTI", "0,1,2,3,4").split(",")] # le stagioni di U1, per lanciarle in processi separati
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
PREP = """([s, m]) => { __seed(s); setModo(m); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu(); }"""
STAG = "s => { __seed(s); progress.stagione = ivnStagione(); progress.diario.nuo = { sc: 0, es: 'resta', vista: -1 }; stBozza = null; tor = progress.torneo = torNuovo(progress.stagione); saveProgress(); }"
# una regata vera; err: gli errori da provocare, in ordine, ogni 25 s dal via: "s" scuffia, "d" strambata a vela aperta, "u" addosso a un rivale
CORRI = """([seme, err]) => { const sv = __sv, dt = 1 / 60; __seed(seme); openItem(['r', 't']); const R = sv.R, me = R.boats[0]; let k = 0, fine = -1e9, cap = 0, nu = 0;
  while (me.fin === null && !me.dnf && R.t < 1500){
    if (err !== '-' && k < err.length && R.t > 25 * (k + 1) && fine === -1e9 && !S.capsized){ const e = err[k++];
      if (e === 's') S.heel = 95 * (S.heel < 0 ? -1 : 1);
      if (e === 'd'){ fine = R.t + 4; S.h = norm360(env.twd + 165); }
      if (e === 'u'){ const b = R.boats.slice(1).filter(b => b.fin === null && !b.dnf && !b.S.capsized).sort((a, c) => Math.hypot(a.S.x - S.x, a.S.y - S.y) - Math.hypot(c.S.x - S.x, c.S.y - S.y))[0]; if (b){ const a = (b.S.h + (nu++ % 2 ? 90 : 180)) * D2R; S.x = b.S.x + 2 * Math.sin(a); S.y = b.S.y - 2 * Math.cos(a); } } }
    if (S.capsized){ cap += dt; if (cap > 3){ cap = 0; document.getElementById('capBtn').click(); } }
    if (R.t < fine){ ctl.sheet = 1; S.h = norm360(S.h + 16 * dt); } else { fine = -1e9; sv.pilota(dt); if (err === '-' && Math.abs(norm180(env.twd - S.h)) > 140) ctl.sheet = Math.min(ctl.sheet, 0.2); } sv.run(dt, 1); }
  const vero = { s: S.capsizes, d: S.gybesV, u: R.penList.filter(x => x.startsWith('Tu, contatto con ')).length }, senza = R.boats.slice(1).reduce((a, b) => a + (b.toccate || '').split('s').length - 1, 0);
  sv.torChiudi(); return { vero, senza, fin: me.fin, firma: R.boats.map(b => [b.fin, b.pp || 0, b.S.x, b.S.y, b.S.h].join()).join('|') }; }"""
USU_S = "() => (JSON.parse(MEMORIA.getItem(STORE)).stagione || {}).usu || null"
AVANTI = "s => { if (tor && tor.fine) tor = null; if (!tor){ if (progress.stagione.fine){ progress.stagione = null; __seed(s); progress.stagione = ivnStagione(); } tor = progress.torneo = torNuovo(progress.stagione); } saveProgress(); }"
ECC = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return Math.max(b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.ceil(d.getBoundingClientRect().height) - 650); }"
MENU = "() => Math.max(document.documentElement.scrollHeight - innerHeight, document.documentElement.scrollWidth - innerWidth)"
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    def pagina(root=ROOT, q="?prova", modo="carriera", seme=1):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(60000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + q + "#collaudo"); pg.wait_for_timeout(200); pg.evaluate(PREP, [seme, modo]); return ctx, pg
    if "U1" in QUALI:
        subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js img | tar -x -C '{td}'", shell=True, check=True); f = []
        for root in (td, ROOT):
            r = []
            for j in PARTI:
                ctx, pg = pagina(root, seme=j); pg.evaluate(GUIDA_VECCHIA)
                pg.evaluate(STAG, 300 + j)
                for k in range(4): r.append(pg.evaluate(CORRI, [1000 * j + k, ["", "d", "s", "u"][k]])["firma"]); pg.evaluate(AVANTI.replace("s => {", "s => { __seed(s);", 1), 9 + 10 * j + k)   # il seme si rimette qui (31 dic 2026): la tappa dopo si sorteggiava coi numeri pescati dai fotogrammi, e due regate su 20 potevano cambiare
                ctx.close()
            f.append(r)
        g = sum(a == b for a, b in zip(*f)); chk(g == 4 * len(PARTI) == len(set(f[1])) and "NaN" not in str(f), f"U1 stesse regate della {RIF}: {g} su {4 * len(PARTI)}, tutte diverse fra loro")
    if "U2" in QUALI or "U3" in QUALI:
        PIANI = ["ddd", "ddd", "s", "u", "uu", "ddd", "su", "ddds", "uuu", "dus", "-", "-", "-", "s", "ud", "dds", "uu", "-", "-", "uuuu"]; ok = 0; casi = {"u": 0, "s": 0, "d": 0, "senza": 0, "pulite": 0}; ctx, pg = pagina(); pg.evaluate(STAG, 77); costo = []
        for j, p in enumerate(PIANI):
            a = pg.evaluate(USU_S) or {"n": 0, "u": 0, "s": 0, "d": 0}; pa = pg.evaluate("() => Object.keys(USU).map(p => usuPunti(usuDi(), p))"); r = pg.evaluate(CORRI, [5000 + j, p]); b = pg.evaluate(USU_S); v = r["vero"]
            giusto = b == {"n": a["n"] + 1, **{k: a[k] + v[k] for k in "usd"}}; ok += giusto
            if not giusto: print("   diversa:", j, p, a, b, r["vero"])
            for k in "usd": casi[k] += v[k] > 0
            casi["senza"] += r["senza"] > 0
            if not sum(v.values()): casi["pulite"] += 1; costo += [y - x for x, y in zip(pa, pg.evaluate("() => Object.keys(USU).map(p => usuPunti(usuDi(), p))"))]
            pg.evaluate(AVANTI, 500 + j)
        chk(ok == 20 and min(casi[k] for k in "usd") >= 5 and casi["senza"] > 0, f"U2 colpi contati giusti: {ok} su 20; regate con un caso {casi}")
        chk(len(costo) >= 3 and max(costo) <= 12, f"U3 una regata pulita consuma al massimo {max(costo or [99])} punti a pezzo ({casi['pulite']} regate pulite)"); ctx.close()
    if "U4" in QUALI:
        # seme 63 dal 2 gen 2027 (1.5.18): con la guida nuova dei rivali il 61 in Firefox non ha piu' la strambata dura; provati 61-66, il 63 ha scuffia e strambata in tutti e due i browser
        ctx, pg = pagina(); pg.evaluate(STAG, 5); r = pg.evaluate(CORRI, [63, "ds"]); a = pg.evaluate(USU_S); pg.reload(); pg.wait_for_timeout(200); b = pg.evaluate("() => usuDi()"); chk(a == b and a["n"] == 1 and a["d"] and a["s"], f"U4 pagina ricaricata: {b}")
        VIA = "([s, p]) => { __sv.fast(0); __seed(s); tor = progress.torneo; openItem(['r', 't']); while (__sv.R.t < 5) { __sv.pilota(1 / 60); __sv.run(1 / 60, 1); } S.heel = 95; __sv.run(1 / 60, 2); return usuColpi(); }" # 30 dic 2026: anche gli urti di quei 5 secondi (in Firefox col seme 63 ce n'e' uno, vero e per colpa mia, e la prova lo dava per errore)
        n = pg.evaluate(VIA, [62, 0]); pg.evaluate("() => showMenu()"); c = pg.evaluate(USU_S); chk(n["s"] >= 1 and c == {"n": 2, **{k: a[k] + n[k] for k in "usd"}}, f"U4 regata lasciata dal menu: contata una volta con la scuffia, {c}")
        pg.evaluate("() => { torApri(); tor = null; torBozza = null; tor = progress.torneo = torNuovo(progress.stagione); saveProgress(); document.getElementById('torDlg').close(); }"); n = pg.evaluate(VIA, [63, 0]); pg.reload(); pg.wait_for_timeout(300); pg.evaluate("() => { __sv.fast(0); torApri(); }"); d = pg.evaluate(USU_S); pg.reload(); pg.wait_for_timeout(200); pg.evaluate("() => torApri()")
        chk(n["s"] >= 1 and d == {"n": 3, **{k: c[k] + n[k] for k in "usd"}} == pg.evaluate(USU_S), f"U4 pagina chiusa a metà regata: contata una volta, {d}")
        e = pg.evaluate("""() => { tor = progress.torneo = torNuovo(progress.stagione); __seed(3); openItem(['r', 't']); while (__sv.R.t < 5){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); } S.heel = 95; __sv.run(1 / 60, 2); torProvv(); const n = S.capsizes, prima = usuDi().s; R = null; mode = 'menu'; tor = progress.torneo; torRecupera(); return [n, usuDi().s - prima]; }""")
        chk(e[0] >= 1 and e[0] == e[1], f"U4 risultato provvisorio ripreso all'apertura: scuffie {e}")
        f = pg.evaluate("""() => { const o = []; let n = usuDi().n; tor = progress.torneo = torNuovoFinale(); torRegistra([0, 1, 2, 3, 4, 5].map(i => ({ fin: 500 + i, pp: 0 })), null, { u: 1, s: 0, d: 0 }); o.push(usuDi().n - n); n = usuDi().n;
          tor = null; allen = allNuovo(); openItem(['r', 'a']); while (__sv.R.t < 2) __sv.run(1 / 60, 1); __sv.R.boats[0].fin = 2; __sv.torChiudi(); showMenu(); o.push(usuDi().n - n); progress.stagione = ivnStagione(); o.push(usuDi().n, usuPunti(usuDi(), 'scafo')); return o; }""")
        chk(f == [1, 0, 0, 10], f"U4 finale contata, allenamento no, stagione nuova da capo: {f}"); ctx.close()
    if "U5" in QUALI:
        ctx, pg = pagina(); pg.evaluate(STAG, 8); ok = []; m0 = pg.evaluate(MENU)
        for nome, U, pezzi in (("nuova", None, ["un po' usata"]), ("bene", {"n": 4, "u": 0, "s": 0, "d": 1}, ["La stai tenendo bene", "1 strambata violenta"]), ("albero", {"n": 7, "u": 1, "s": 1, "d": 9}, ["messo peggio è l'albero", "9 strambate violente", "1 urto per colpa tua", "1 scuffia"]),
                               ("vela", {"n": 6, "u": 0, "s": 2, "d": 0}, ["messo peggio è la vela", "segnata"]), ("tutto rovinato", {"n": 12, "u": 25, "s": 25, "d": 88}, ["Più pezzi", "rovinato", "rovinata"])):
            pg.evaluate("U => { if (U) progress.stagione.usu = U; saveProgress(); showMenu(); }", U); m = pg.evaluate(MENU); st = pg.inner_text("#goUsu"); pg.click("#goUsu"); t = pg.inner_text("#torBody"); e = pg.evaluate(ECC); v = pg.is_visible("#torBody svg")
            pg.screenshot(path=f"{os.environ.get('TMPDIR', '/tmp')}/usura-{nome.replace(' ', '-')}.png"); pg.click("#usuChiudi"); ok.append(e <= 0 and m <= max(0, m0) and v and all(x in t for x in pezzi) and not pg.evaluate("() => document.getElementById('torDlg').open")); print("  ", nome, "| tasto:", " ".join(st.split()), "| finestra", e, "px, menu", m, "px")
        tit = pg.evaluate("() => { const S = progress.stagione, o = []; S.fine = { pos: 2 }; progress.finaleSp = 1; for (const a of [true, false]){ window.__a = a; o.push(ivnChiusa(S)); usuMostra(); o.push(document.querySelector('#torBody .qz-top span').textContent); if (a){ delete progress.finaleSp; } } document.getElementById('torDlg').close(); return o; }"); print("  ", tit)
        chk(tit[0] is False and "finita" not in tit[1] and tit[2] is True and "stagione finita" in tit[3], "U5 «stagione finita» solo dopo la finale")
        chk(all(ok) and len(ok) == 5, f"U5 tasto e finestra: {sum(ok)} su 5 (menu prima {m0} px)"); ctx.close()
    if "U6" in QUALI:
        r = []
        for q, modo, st in (("", "carriera", True), ("", "libero", True), ("?prova", "libero", True), ("?prova", "carriera", False)):
            ctx, pg = pagina(q=q, modo=modo); 
            if st: pg.evaluate("() => { __seed(4); progress.stagione = Object.assign(stNuova(null, 'naz'), { corta: true }); tor = progress.torneo = torNuovo(progress.stagione); saveProgress(); }"); pg.evaluate(CORRI, [71, "d"])
            pg.evaluate("() => showMenu()"); r.append(pg.query_selector("#goTor") is not None and pg.query_selector("#goUsu") is None and '"usu"' not in pg.evaluate("() => MEMORIA.getItem(STORE)")); ctx.close()
        chk(r == [True] * 4, f"U6 niente tasto e niente nel salvataggio: {sum(r)} casi su 4 (pubblica in carriera e libera, prova libera, prova senza stagione)")
    if "U7" in QUALI:
        # (urti per colpa sua, scuffie, strambate violente) nelle 37 regate intere di Ale, 6 novembre - 26 dicembre 2026: le prime 20 di novembre, le altre 17 di dicembre
        ALE = [(0,1,1),(0,0,0),(0,1,2),(0,0,1),(0,0,1),(0,0,2),(0,0,1),(0,0,0),(1,0,1),(0,0,0),(1,0,0),(0,0,0),(0,0,1),(0,0,0),(0,0,0),(0,1,1),(0,2,2),(0,0,1),(0,0,1),(0,0,0),
               (0,0,2),(0,1,1),(0,0,0),(1,0,0),(0,0,2),(0,1,1),(0,0,1),(0,0,2),(3,0,3),(0,0,1),(0,0,1),(0,0,0),(2,0,0),(0,0,0),(0,0,1),(0,0,1),(0,1,2)]
        ctx, pg = pagina(); rnd = random.Random(224); st = []
        for _ in range(4000): g = [rnd.choice(ALE) for _ in range(8)]; st.append({"n": 8, "u": sum(x[0] for x in g), "s": sum(x[1] for x in g), "d": sum(x[2] for x in g)})
        p = pg.evaluate("st => st.map(U => Object.keys(USU).map(p => usuPunti(U, p)))", st); pul = pg.evaluate("() => usuPunti({ n: 12, u: 0, s: 0, d: 0 }, 'albero')"); N = len(p)
        rov, bene = sum(max(x) >= 75 for x in p) / N, sum(max(x) < 35 for x in p) / N; peg = [sum(x[i] == max(x) for x in p) / N for i in range(3)]
        chk(len(ALE) == 37 and rov <= .2 and bene <= .2 and pul < 35, f"U7 stagioni come le sue: rovinata {rov:.0%}, segnata {1 - rov - bene:.0%}, a posto {bene:.0%} (soglie nostre: rovinata e a posto al massimo 20%); una pulita di 12 regate {pul}; pezzo peggiore scafo {peg[0]:.0%}, albero {peg[1]:.0%}, vela {peg[2]:.0%}"); ctx.close()
    chk(not err, f"nessun errore di pagina {err[:2]}"); br.close()
print("ESITO:", "OK" if not bad else f"{len(bad)} falliti"); sys.exit(1 if bad else 0)
