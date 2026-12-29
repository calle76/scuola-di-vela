# Libretto di Deriva, e «Deriva superata» che non c'è più (1.4.94; Ale, 14 e 28 dicembre 2026, docs/DECISIONI.md). Fino alla 1.4.93 qui si provava che la finestra ci fosse.
# Ogni caso si apre due volte: nel gioco di adesso e nella 1.4.93, dove la finestra e le righe si devono ancora vedere (è il metro: senza, «non c'è» sarebbe vero anche senza misurare).
#   S1  nove casi (stagione zonale vera vinta, con una tappa lasciata, punti e stagione senza ritiri, salvataggi della 1.2.39 e della 1.4.93, gioco libero, senza attestato, prova):
#       menu aperto tre volte e pagina ricaricata: 0 finestre, nessuna scritta che Deriva «si supera», e il salvataggio cambia solo perché mancano «deriva» e «zonalePulita»
#   S2  benvenuto in Deriva: le stesse righe della 1.4.93 meno quella su come si supera, nella pubblica e nella prova; 0 px di eccesso a 1360x650. Prime offerte in quattro casi: 2, 2, 0, 0
#   S3  quello che conta resta, per la strada di chi gioca: finita la stagione fra i primi 3 la finestra di fine tappa dice il diritto al nazionale (lo diceva «Deriva superata»), arriva l'offerta dello sponsor
#       nazionale e tornando al menu non si apre niente; non lo dice prima della fine, né fuori dai primi 3, né nel gioco libero (lì il nazionale è sempre aperto)
#   S4  come un giocatore (senza #collaudo): col diritto al nazionale appena preso, «Torneo» si clicca subito dal menu
#   D6  punti di Deriva uguali alla 1.4.93 in ogni caso; costruiti: 25 e 24 su 27
#   D8  i meriti della Scuola uguali con e senza i progressi di Deriva, e i punti di Deriva uguali con e senza quelli della Scuola
#   D10 ripetere senza migliorare (un tempo, un ripasso, una stagione peggiori) non cambia i punti
#   D2/D3 carriera: Deriva spenta senza attestato, aperta con; menu di Deriva col libretto pieno a 1360x650 e 1360x768 senza eccesso; 0 errori
# Uso: python tests/collaudo_deriva_superata.py [--lungo]   (BROWSER=firefox; --lungo: tornei delle stagioni a regate lunghe, voce 66c)
import json, os, pathlib, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.4.93"; BR = os.environ.get("BROWSER", "chromium"); LUNGO = "--lungo" in sys.argv
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
bad, casi, err = [], {}, []
def chk(parte, ok, m):
    casi[parte] = casi.get(parte, 0) + 1; print(("OK      " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
BREV = {"done": {}, "best": {}, "clean": {}, "exam": {"superato": True, "voto": 30, "n": 34, "ripasso": []}, "brevetto": {"data": "2026-11-15"}, "dvBenvenuto": "2026-11-15"}   # benvenuto già visto
RESTO = {"done": {"l20": True, "l21": True, "l22": True, "l23": True, "l24": True, "m5": True}, "best": {"m5": 210}, "clean": {"m5": True}, "quiz": {"q20": 4, "q21": 4, "q22": 5, "q23": 4, "q24": 4}, "coachVisto": True}   # tutte le lezioni di Deriva, prova 6 oro senza errori
def unisci(*d):
    o = {"done": {}, "best": {}, "clean": {}, "quiz": {}}
    for x in d:
        for k, v in x.items(): o[k] = {**o.get(k, {}), **v} if isinstance(v, dict) and k in ("done", "best", "clean", "quiz") else v
    return o
# una stagione zonale vera: 4 tappe chiuse con stChiudiTappa; posto: il mio posto in ogni regata della tappa; lascia: indice della tappa lasciata; dopo: ritocchi al salvataggio
STAGIONE = """([posto, lascia, dopo]) => { const S = progress.stagione = stNuova(null, 'zon');
  for (let k = 0; k < 4; k++){ if (k === lascia){ stChiudiTappa(null); continue; }
    const T = torNuovo(S); T.ris = Array.from({ length: 4 }, () => [0, 1, 2, 3].map(i => ({ fin: i === 0 ? posto : (i < posto ? i : i + 1), pp: 0 }))); stChiudiTappa(T); }
  if (dopo){ delete progress.nazionale; Object.assign(progress, dopo); } saveProgress(); }"""
FINESTRE = "() => [...document.querySelectorAll('dialog[open]')].map(d => (d.querySelector('h2') || {}).textContent || d.id)"
DICE = re.compile(r"deriva superata|superarla|si supera|superata per merito|quota provvisoria", re.I)
DIRITTO = {**BREV, "stagioneFatta": {"pos": 2}, "nazionale": True, "zonalePrimo": "Marta Ferraresi"}; MERITO = unisci(BREV, RESTO, {"stagioneFatta": {"pos": 5}, "derivaTappa": 2, "zonalePulita": True})
senza = {k: v for k, v in DIRITTO.items() if k not in ("brevetto", "exam")}
# nome, indirizzo, modo, salvataggio, stagione vera, nella 1.4.93: finestre viste, scritta nel menu
CASI = [("stagione zonale vinta", "", "carriera", BREV, [1, -1, None], 1, True), ("una tappa lasciata, tutti gli altri punti", "", "carriera", unisci(BREV, RESTO), [4, 2, {"stagioneFatta": {"pos": 5}, "derivaTappa": 2}], 0, True),
        ("25 punti e stagione senza ritiri", "", "carriera", MERITO, None, 1, True), ("salvataggio della 1.2.39 col diritto al nazionale", "", "carriera", DIRITTO, None, 1, True),
        ("salvataggio della 1.4.93, già superata", "", "carriera", {**DIRITTO, "deriva": {"data": "2026-11-15", "strada": "piazzamento"}}, None, 0, True), ("gioco libero", "", "libero", DIRITTO, None, 0, False),
        ("carriera senza attestato", "", "carriera", senza, None, 0, False), ("prova, col diritto al nazionale", "?prova", "carriera", DIRITTO, None, 1, True), ("prova, carriera appena cominciata", "?prova", "carriera", BREV, None, 0, True)]
with sync_playwright() as p, tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td); subprocess.run(f"git -C '{ROOT}' archive {RIF} | tar -x -C '{td}'", shell=True, check=True); br = getattr(p, BR).launch()
    def pagina(root, q, modo, salv, hash_="#collaudo", H=650):
        ctx = br.new_context(viewport={"width": 1360, "height": H}); pg = ctx.new_page(); pg.on("pageerror", lambda e: err.append(str(e)[:200])); pg.add_init_script(SEME)
        pg.goto((root / "index.html").as_uri() + q + hash_)
        pg.evaluate("([d, m]) => { localStorage.clear(); MEMORIA.setItem('scuolaVelaModo', m); MEMORIA.setItem(LIV_KEY, 'deriva'); MEMORIA.setItem(KEYS(m)[0], d); }", [json.dumps(salv), modo])
        pg.reload(); pg.wait_for_timeout(200)
        if hash_: pg.evaluate("v => { __sv.lungo = v; }", LUNGO)
        return ctx, pg
    viste = dette = 0; tot = {ROOT: 0, td: 0}
    for i, (nome, q, modo, salv, vera, attF, attT) in enumerate(CASI):
        r = {}
        for root in (ROOT, td):
            ctx, pg = pagina(root, q, modo, salv); fin = pg.evaluate(FINESTRE); testo = ""
            if vera: pg.evaluate("s => __seed(s)", 100 + i); pg.evaluate(STAGIONE, vera)
            for giro in range(4): # tre volte il menu, poi la pagina ricaricata
                pg.evaluate("() => document.querySelectorAll('dialog[open]').forEach(d => d.close())")
                if giro == 3: pg.reload(); pg.wait_for_timeout(200)
                else: pg.evaluate("() => showMenu()")
                fin += pg.evaluate(FINESTRE); testo += pg.inner_text("#menu") + " ".join(pg.evaluate("() => [...document.querySelectorAll('dialog')].map(d => d.textContent)"))
            salvo = json.loads(pg.evaluate("() => JSON.stringify(progress)")); salvo.get("stagione", {}).pop("ver", None); r[root] = (fin, bool(DICE.search(testo)), salvo, pg.evaluate("() => meritiD(progress)")); ctx.close()
        (f1, t1, s1, m1), (f0, t0, s0, m0) = r[ROOT], r[td]; via = {k: v for k, v in s0.items() if k not in ("deriva", "zonalePulita")}; viste += len(f0) > 0; dette += t0; tot[ROOT] += len(f1); tot[td] += len(f0)
        if "deriva" in salv: via["deriva"] = salv["deriva"] # il dato di un salvataggio vecchio resta dov'è, nessuno lo legge
        if "zonalePulita" in salv: via["zonalePulita"] = True
        chk("S1", f1 == [] and not t1 and s1 == via, f"S1 {nome}: finestre {f1}, scritta {t1}, salvataggio uguale per il resto {s1 == via}")
        chk("S1", f0 == ["Deriva superata"] * attF and t0 == attT, f"S1 metro, {nome}: nella {RIF} finestre {f0}, scritta {t0}")
        chk("D6", m1["pt"] == m0["pt"] and m1["totale"] == m0["totale"] and set(m1) == {"pt", "totale"}, f"D6 {nome}: punti {m1['totale']}, nella {RIF} {m0['totale']}")
        if nome == "stagione zonale vinta": vinta = s1
    chk("S1", tot[ROOT] == 0 and viste == 4 and dette == 7, f"S1 in tutto: {tot[ROOT]} finestre adesso; nella {RIF} finestra in {viste} casi su {len(CASI)} e scritta in {dette}")
    # ---- S2: il benvenuto
    for q in ("", "?prova"):
        t = []
        for root in (ROOT, td):
            ctx, pg = pagina(root, q, "carriera", {k: v for k, v in BREV.items() if k != "dvBenvenuto"}); pg.evaluate("s => { __seed(s); openBenvenuto(); }", 7)
            d = pg.evaluate("() => { const r = $('derivaDlg').getBoundingClientRect(), e = document.documentElement; return [r.top >= 0 && r.bottom <= innerHeight, Math.max(0, e.scrollHeight - innerHeight), $('derivaDlg').scrollHeight - $('derivaDlg').clientHeight]; }"); t.append(pg.inner_text("#dvBody").split("\n")); ctx.close()
            if root == ROOT: chk("S2", d[0] and d[1] == 0 and d[2] <= 0, f"S2 benvenuto {q or 'pubblico'} a 1360x650: dentro {d[0]}, eccesso {d[1]} e {d[2]} px")
        if q: t[1] = [x.replace("circuito nazionale:", "circuito:") for x in t[1]]   # 1.4.95: nella prova la stagione è una sola anche nel nome
        tolte = [x for x in t[1] if DICE.search(x)]; resto = [x for x in t[1] if not DICE.search(x)]
        chk("S2", len(tolte) == 1 and [x for x in t[0] if x.strip()] == [x for x in resto if x.strip()] and len(t[0]) > 5 and "sponsor" in " ".join(t[0]) or q and len(tolte) == 1 and [x for x in t[0] if x.strip()] == [x for x in resto if x.strip()], f"S2 benvenuto {q or 'pubblico'}: {len([x for x in t[0] if x.strip()])} righe, tolta solo «{(tolte or ['niente'])[0][:60]}…»")
    # le prime offerte: il vecchio segno «deriva» di un salvataggio non le ferma più; chi ha già il diritto al nazionale o una stagione aperta non le riceve, come prima
    NUOVA = {k: v for k, v in BREV.items() if k != "dvBenvenuto"}
    for nome, salv, aperta, att in (("carriera nuova", NUOVA, False, [2, 2]), ("salvataggio vecchio col segno «deriva» e nient'altro", {**NUOVA, "deriva": {"data": "2026-11-15", "strada": "merito"}}, False, [2, 0]),
                                    ("col diritto al nazionale", {**NUOVA, "nazionale": True}, False, [0, 0]), ("con la stagione aperta", NUOVA, True, [0, 0])):
        n = []
        for root in (ROOT, td):
            ctx, pg = pagina(root, "", "carriera", salv); n.append(pg.evaluate("a => { __seed(7); if (a) progress.stagione = stNuova(null, 'zon'); openBenvenuto(); return ((progress.sponsor || {}).offerte || []).length; }", aperta)); ctx.close()
        chk("S2", n == att, f"S2 prime offerte, {nome}: {n[0]}, nella {RIF} {n[1]}")
    # ---- S3: quello che conta resta, per la strada di chi gioca: quattro tappe corse regata per regata, la finestra di fine tappa, «Torna al menu»
    CORSA = """([seme, mio]) => { __seed(seme); progress.stagione = stNuova(null, 'zon'); const prima = [];
      for (let t = 0; t < 4; t++){ tor = progress.torneo = torNuovo(progress.stagione); while (!tor.fine) torRegistra([{ fin: mio, pp: 0 }, ...tor.av.map((a, k) => ({ fin: 510 + k, pp: 0 }))]); if (t < 3){ torMostra(''); prima.push($('torBody').innerText); $('torDlg').close(); } } saveProgress(); torMostra('');
      return { pos: progress.stagione.fine.pos, naz: !!progress.nazionale, off: ((progress.sponsor || {}).offerte || []).map(o => o.circ), prima: prima.join(' '), ecc: $('torDlg').scrollHeight - $('torDlg').clientHeight }; }"""
    DIR = "Stagione finita fra i primi 3: diritto al nazionale."
    for nome, root, modo, mio, att in (("carriera, vinta", ROOT, "carriera", 500, True), ("carriera, sempre ultimo", ROOT, "carriera", 900, False), ("gioco libero, vinta", ROOT, "libero", 500, False), ("metro, " + RIF + ", carriera, vinta", td, "carriera", 500, False)):
        ctx, pg = pagina(root, "", modo, BREV); s = pg.evaluate(CORSA, [100, mio]); x = pg.inner_text("#torBody"); pg.click("#torMenu"); pg.wait_for_timeout(100); f = pg.evaluate(FINESTRE)
        pg.evaluate("() => { document.querySelectorAll('dialog[open]').forEach(d => d.close()); stMostra('', false); $('torDlg').showModal(); }"); y = pg.inner_text("#torBody"); ctx.close(); podio = mio == 500
        chk("S3", (DIR in x) == att and DIR not in s["prima"] and f == (["Deriva superata"] if root == td else []) and (s["pos"] <= 3) == podio == s["naz"] and ("naz" in s["off"]) == (podio and modo == "carriera") and s["ecc"] <= 0 and ("Fra i primi 3: diritto al nazionale" in y) == podio and (root == td or not DICE.search(x + y)),
            f"S3 {nome}: {s['pos']}° nel circuito, diritto {s['naz']}, detto nella finestra di fine tappa {DIR in x} e ne «Il circuito» {'Fra i primi 3: diritto al nazionale' in y}, offerte {s['off']}, tornando al menu finestre {f}, eccesso {s['ecc']} px")
    # ---- S4: come un giocatore
    for root, att in ((ROOT, True), (td, False)):
        ctx, pg = pagina(root, "", "carriera", DIRITTO, hash_=""); f = pg.evaluate(FINESTRE)
        try: pg.click("#goTor", timeout=1500); ok = pg.is_visible("#torDlg")
        except Exception: ok = False
        chk("S4", ok == att and (f == []) == att, f"S4 {'adesso' if att else 'metro, ' + RIF}: finestre all'apertura {f}, «Torneo» si clicca subito {ok}"); ctx.close()
    # ---- D6: punti costruiti
    ctx, pg = pagina(ROOT, "", "carriera", MERITO); a = pg.evaluate("() => meritiD(progress).totale"); b = pg.evaluate("() => { progress.quiz.q22 = 3; return meritiD(progress).totale; }"); chk("D6", (a, b) == (25, 24), f"D6 punti costruiti: {a} e, con un ripasso al 60%, {b}")
    # ---- D8
    d8 = pg.evaluate("""() => { const sc = { done: { l0: true, l1: true, m0: true }, best: { 'm0.4': 70 }, clean: { 'm0.4': true }, quiz: { q0: 4, q3: 3 } }; // chiavi delle prove come le scrive il gioco (KEYV)
        const de = { done: { l20: true, l22: true, m5: true }, best: { m5: 250 }, clean: {}, quiz: { q21: 4 }, stagioneFatta: { pos: 3 }, derivaTappa: 1, coachVisto: true };
        const mix = { ...sc, ...de, done: { ...sc.done, ...de.done }, best: { ...sc.best, ...de.best }, clean: { ...sc.clean, ...de.clean }, quiz: { ...sc.quiz, ...de.quiz } };
        const j = o => JSON.stringify(o); return { scuola: j(meriti(sc).pt) === j(meriti(mix).pt), deriva: j(meritiD(de).pt) === j(meritiD(mix).pt), ps: meriti(mix).pt, pd: meritiD(mix).pt }; }""")
    chk("D8", d8["scuola"] and d8["deriva"] and sum(d8["pd"].values()) > 0 and sum(d8["ps"].values()) > 0, f"D8 punti separati: {d8}")
    # ---- D10
    d10 = pg.evaluate("""() => { const p = { done: { l20: true, m5: true }, best: { m5: 250 }, clean: {}, quiz: { q20: 3 }, stagioneFatta: { pos: 5 }, derivaTappa: 2 };
        const a = meritiD(p).totale; p.quiz.q20 = Math.max(p.quiz.q20, 2); p.best.m5 = Math.min(p.best.m5, 300); p.stagioneFatta = { pos: Math.min(p.stagioneFatta.pos, 9) }; return { a, b: meritiD(p).totale }; }""")
    chk("D10", d10["a"] == d10["b"] > 0, f"D10 ripetere senza migliorare: {d10}"); ctx.close()
    # ---- D2 e D3: carriera senza attestato, poi col libretto di Deriva pieno, pagina senza #collaudo
    ctx, pg = pagina(ROOT, "", "carriera", senza); dis = pg.is_disabled("#livSel button[data-v='deriva']"); chk("D3", dis and pg.locator("#goTor").count() == 0, f"D3 senza attestato Deriva è spenta {dis} e il torneo non c'è"); ctx.close()
    pieno = unisci(BREV, RESTO, {"stagioneFatta": {"pos": 2}, "derivaTappa": 1, "nazionale": True})
    for H in (650, 768):
        ctx, pg = pagina(ROOT, "", "carriera", pieno, hash_="", H=H)
        m = pg.evaluate("() => ({ ecc: document.documentElement.scrollHeight - innerHeight, eccx: document.documentElement.scrollWidth - innerWidth, sel: document.querySelector('#livSel [aria-pressed=true]').dataset.v, barre: [...document.querySelectorAll('[data-md]')].map(x => x.textContent), tot: $('libDTot').textContent, tor: !!$('goTor'), sv: typeof window.__sv })")
        chk("D2", m["ecc"] <= 0 and m["eccx"] <= 0 and m["sel"] == "deriva" and m["barre"] == ["4 / 4", "10 / 10", "6 / 6", "7 / 7"] and m["tot"] == "totale 27 / 27" and m["tor"] and m["sv"] == "undefined", f"D2/D3 carriera, Deriva col libretto pieno a 1360x{H}: {m}")
        pg.click("#goTor"); pg.wait_for_timeout(150); chk("D3", pg.is_visible("#torDlg"), f"D3 in carriera il torneo si apre da Deriva (1360x{H})"); ctx.close()
    chk("D3", not err, f"errori della pagina: {err[:3]}"); br.close()
print("casi per parte:", casi)
if any(casi.get(k, 0) == 0 for k in ("S1", "S2", "S3", "S4", "D2", "D3", "D6", "D8", "D10")): print("ESITO: NON VALIDA (una parte senza casi)"); sys.exit(1)
print("ESITO: " + ("OK" if not bad else f"FALLITO ({len(bad)}): " + "; ".join(bad)[:900])); sys.exit(1 if bad else 0)
