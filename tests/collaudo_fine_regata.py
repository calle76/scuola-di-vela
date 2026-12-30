# Quattro difetti della fine regata (1.4.93; Ale, 28 dic 2026: «correggi i quattro difetti»). Criteri scritti prima di toccare il gioco; RIF = v1.4.92, dove i difetti si devono vedere.
#  F1 schermata finale a 1360x650, 4-24 barche, Deriva e Fiocco, 0 e 8 penalita' in elenco: appena aperta si vedono tutto il risultato e tutti i pulsanti, 0 px di eccesso; classifica e penalita'
#     si scorrono fino in fondo, restano dove le hai portate mentre la pagina si aggiorna e ripartono dall'alto alla riapertura; un caso in una pagina senza #collaudo.
#     Tasti (aggiunto il 28 dic, dopo aver visto che la prima stesura li toglieva): Fine e PagGiu' scorrono in giu', Inizio e PagSu tornano in cima, col fuoco che resta sul pulsante
#     Dove ci stava tutto (4 e 6 barche) ogni riquadro e' allo stesso posto della RIF, al centesimo di pixel.  Metro: nella RIF con 24 barche il risultato e' fuori vista
#  F2 punti di penalita' scritti = 20% dei punti di chi non arriva (barche + 1), per 1, 2 e 3 penalita', 4-24 barche: classifica larga, classifica stretta, schermata finale di allenamento e torneo,
#     «Premi: perche'?». Il valore atteso e' rifatto qui e deve essere anche quello che il gioco aggiunge davvero al punteggio.  Metro: nella RIF con 24 barche e' scritto un altro numero
#  F3 a fine tappa «Nuovo in bacheca» nomina la coppa di tappa se e solo se il posto nella tappa (letto dalla finestra) e' fra i primi 3, col metallo giusto, e la coppa del circuito all'ultima tappa;
#     stagione corta della prova, zonale e nazionale del gioco libero; con un amico: nessuna coppa di tappa, e la coppa del circuito detta quando si carica il suo file; caso peggiore 0 px di eccesso.
#     Almeno 20 podi e 20 no.  Metro: nella RIF nessuna finestra la nomina
#  F4 stagione corta: 2 regate col vento leggero su 8, una nelle prime due tappe e una nelle altre due, su 300 stagioni; ognuna delle 8 regate esce 45-105 volte (attese 75); riaprire la finestra o la pagina
#     non la sposta; stagioni cominciate con la 1.4.92: nella coppia gia' iniziata nessun'altra; l'elenco delle tappe scrive «(una regata 6-8)» solo dove c'e'.  Metro: nella RIF sono 4 su 8
#  AGGIUNTI IL 28 DIC DOPO LA REVISIONE SEPARATA, che aveva trovato casi scoperti (scritti prima di provarli):
#  F1 la schermata piu' piena (tutti i pulsanti e il momento decisivo, accesi a mano a gioco fermo) a 1360x650: risultato e pulsanti in vista e almeno 10 righe di classifica; la rotella scorre la classifica anche sopra
#     il risultato e i pulsanti; finestre piccole, con la pagina viva (seconda revisione: coi fotogrammi fermi non si vedeva che in Firefox lo scorrimento tornava indietro): si apre col risultato e almeno due righe,
#     si arriva in fondo e dopo 0,9 s si è ancora lì, coi pulsanti in vista; fino a 860 punti di larghezza o 480 di altezza scorre una cosa sola, tutto il riquadro
#  F2 il totale non supera i punti di chi non arriva: scritto = aggiunto davvero anche quando il tetto scatta (e la frase lo dice), niente punti a chi non arriva o e' squalificato, valore pieno a chi e' in gara; 100 arrivi inventati per 4, 6, 12, 24 barche e con l'amico, ogni riga contro torPunti
#  F3 finita l'ultima regata si esce da «Menu», si chiude o si ricarica la pagina: il menu lo dice e la prossima volta da «Torneo» si apre la finestra finale non vista, con le coppe, una volta sola (stagione corta, zonale,
#     torneo libero, finale), e ogni suo pulsante funziona anche a pagina ricaricata, senza errori; ritirandosi dall'ultima tappa sul podio del circuito si apre la classifica del circuito che nomina la coppa, mai due finestre insieme; 0 px di eccesso, menu compreso. Con un amico, fuori dal podio non si dice niente
#  F4 stagioni e tappe IN CORSO nate davvero nella RIF: nella coppia gia' iniziata nessun'altra regata leggera, e ricaricando la pagina l'elenco resta uguale
#  F5 il resto identico alla RIF: tornei da 4, 6 e 24 barche, tappe zonali e nazionali, finale: 60 semi ciascuno, stesso torneo e stessi numeri a caso consumati
# Uso: python tests/collaudo_fine_regata.py [F1 F2 F3 F4 F5]   (BROWSER=firefox per Firefox)
import json, os, pathlib, random, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = os.environ.get("RIF", "v1.4.92"); BR = os.environ.get("BROWSER", "chromium")
QUALI = [a for a in sys.argv[1:] if re.fullmatch("F[1-5]", a)] or ["F1", "F2", "F3", "F4", "F5"]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
SEME += " addEventListener('DOMContentLoaded', () => { if (typeof AVV !== 'undefined') { AVV.riempie = () => false; if (typeof spoNasce !== 'undefined') spoNasce = () => {}; } });" # 1.5.4: qui le storie della lista (js/storie.js) restano spente: prenderebbero i posti vuoti; le prova collaudo_storie.py
bad = []
def chk(ok, m):
    print(("OK      " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
num = lambda x: str(int(round(x))) if abs(x - round(x)) < 1e-9 else f"{x:.1f}".replace(".", ",")
# un allenamento gia' finito: n barche, tutte arrivate; io = il mio posto, k = penalita' sul punteggio mie e del secondo rivale, pen = righe nell'elenco delle colpe
FINITA = """([n, fio, io, k, pen]) => { __seed(5); allApri(fio); $("torDlg").close(); allSel.n = String(n); allen = allNuovo(); allMostra(); $("torDlg").close(); openItem(["r", "a"]); hideBrief();
  R.t = 1100; const me = R.boats[0], ord = R.boats.slice(1); ord.splice(io - 1, 0, me); ord.forEach((b, i) => { b.fin = 978 + 9.4 * i; b.leg = 9; }); if (k){ me.pp = k; R.boats[1].pp = k; }
  for (let i = 0; i < pen; i++) R.penList.push((i % 2 ? "Tommaso Brunelli" : "Tu") + ", contatto con Alessandra Corradini a 3:2" + i + ": mure a sinistra contro mure a dritta, doveva stare discosto (regola 10)."); return R.boats.length; }"""
CHIUDI = "() => { __sv.run(1 / 60, 1); __sv.panel(); }"
APERTA = "() => !$('finOv').hidden && document.activeElement && document.activeElement.id.startsWith('fin')"
MIS = """() => { const o = $("finOv"), O = o.getBoundingClientRect(), ret = e => { const q = e.getBoundingClientRect(); return [q.left, q.top, q.right, q.bottom].map(v => Math.round(v * 100) / 100); };
  const vedi = e => { const q = e.getBoundingClientRect(), x = document.elementFromPoint(q.left + 6, (q.top + q.bottom) / 2); return q.height > 0 && q.top >= Math.max(0, O.top - 0.5) && q.bottom <= Math.min(innerHeight, O.bottom + 0.5) && !!x && (x === e || e.contains(x)); };
  const bot = [...o.querySelectorAll(".finBtns button")].filter(b => b.offsetParent), sc = [$("finList").parentElement, o].filter(e => e.scrollHeight > e.clientHeight + 1 && getComputedStyle(e).overflowY !== "visible");
  return { testo: vedi($("finText")), bottoni: bot.length > 1 && bot.every(vedi), scorre: sc.length, riquadri: [o, $("finText"), ...$("finList").children, $("finPen"), $("finDecRow"), ...bot].map(ret),
    pag: Math.max(document.documentElement.scrollHeight - innerHeight, document.documentElement.scrollWidth - innerWidth), alto: Math.round(O.height), txt: $("finText").textContent }; }"""
GIU = """() => { const o = $("finOv"), sc = [$("finList").parentElement, o].find(e => e.scrollHeight > e.clientHeight + 1); if (!sc) return null; sc.scrollTop = 1e6; const u = $("finPen").hidden ? $("finList").lastElementChild : $("finPen");
  window.__sc = sc; return { fondo: u.getBoundingClientRect().bottom <= sc.getBoundingClientRect().bottom + 1, st: sc.scrollTop }; }"""
DLG = "() => { const d = $('torDlg'), q = $('torBody'), r = d.getBoundingClientRect(); return { ecc: Math.max(d.scrollHeight - d.clientHeight, q.scrollHeight - q.clientHeight, d.scrollWidth - d.clientWidth, q.scrollWidth - q.clientWidth), dentro: r.top >= 0 && r.bottom <= innerHeight, alto: Math.round(r.height) }; }"
def righe(rnd, n, forza, **mio):
    """una regata inventata, io e n rivali; forza 0-1: quanto vado forte"""
    t = rnd.sample(range(5000, 7000), n + 1); t = [x / 10 for x in t]
    if rnd.random() < forza: t[0], k = min(t), t.index(min(t)); t[k] = t[k] + 60.05 if k else t[k]
    r = [{"fin": x, "pp": 0} for x in t]; r[0].update(mio); return r
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    subprocess.run(f"git archive {RIF} index.html js img fonts | tar -x -C {td}", shell=True, check=True, cwd=ROOT)
    def pagina(root=ROOT, q="", h="#collaudo", vista=(1360, 650)):
        ctx = br.new_context(viewport={"width": vista[0], "height": vista[1]}); ctx.add_init_script(SEME); ctx.set_default_timeout(60000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + q + h); pg.wait_for_timeout(250); pg.evaluate("() => { if (typeof nuoStagione === 'function') nuoStagione = () => { const D = diaDati(); if (!D.dod) D.dod = stDodicesimo(); }; if (typeof migChiudi === 'function') migChiudi = () => {}; }"); return ctx, pg # 1.4.97 e 1.4.98: il nuovo e la regata dei migliori li prova collaudo_nuovo.py
    def finita(root, n, fio, io=6, k=0, pen=0, h="#collaudo", vista=(1360, 650)):
        ctx, pg = pagina(root, h=h, vista=vista)
        if h: pg.evaluate("() => __sv.fast(0)")
        nb = pg.evaluate(FINITA, [n, fio, min(io, n), k, pen]); assert nb == n, (nb, n)
        if h: pg.evaluate(CHIUDI)
        pg.wait_for_function(APERTA); pg.wait_for_timeout(120); return ctx, pg

    if "F1" in QUALI:
        casi = [(n, False, p) for n in (4, 6, 8, 12, 16, 24) for p in (0, 8)] + [(n, True, p) for n in (6, 12, 24) for p in (0, 8)]; ok = scorsi = 0
        for n, fio, p in casi:
            ctx, pg = finita(ROOT, n, fio, pen=p); m = pg.evaluate(MIS); g = pg.evaluate(GIU); b = m["testo"] and m["bottoni"] and m["pag"] <= 0; nota = ""
            if g:
                scorsi += 1; pg.evaluate("() => { for (let i = 0; i < 5; i++) __sv.panel(); }"); pg.wait_for_timeout(400); fermo = abs(pg.evaluate("() => __sc.scrollTop") - g["st"]) <= 1
                pg.evaluate("() => { $('finOv').hidden = true; __sv.panel(); }"); pg.wait_for_timeout(120); m2 = pg.evaluate(MIS); su = pg.evaluate("() => __sc.scrollTop") == 0 and m2["testo"] and m2["bottoni"]
                b = b and g["fondo"] and fermo and su; nota = f"in fondo {g['fondo']}, resta {fermo}, riaperta in alto {su}"
            ok += b
            if not b or n == 24: print(f"   {n} barche {'Fiocco' if fio else 'Deriva'}, {p} penalità: risultato in vista {m['testo']}, pulsanti {m['bottoni']}, alto {m['alto']}, eccesso {m['pag']}; {nota}")
            ctx.close()
        chk(ok == len(casi), f"F1 risultato e pulsanti in vista: {ok} su {len(casi)} schermate, {scorsi} con la classifica che scorre"); chk(scorsi >= 6, f"F1 schermate che scorrono: {scorsi}, almeno 6")
        ctx, pg = finita(ROOT, 24, False, h=""); m = pg.evaluate(MIS); chk(m["testo"] and m["bottoni"], "F1 pagina come la apre un giocatore, 24 barche: risultato e pulsanti in vista"); ctx.close()
        gt = 0
        for n, fio, p in ((24, False, 0), (24, True, 8), (6, False, 8)):
            ctx, pg = finita(ROOT, n, fio, pen=p); v = []
            for t in ("End", "Home", "PageDown", "PageUp"): pg.keyboard.press(t); pg.wait_for_timeout(150); v.append(pg.evaluate("() => { const m = $('finMezzo'); return [m.scrollTop, m.scrollHeight - m.clientHeight, document.activeElement.id]; }"))
            b = abs(v[0][0] - v[0][1]) <= 1 and v[1][0] == 0 and v[2][0] > 0 and v[3][0] == 0 and all(x[2] == "finRestart" for x in v); gt += b; ctx.close()
            if not b: print("   tasti", n, fio, p, v)
        chk(gt == 3, f"F1 tasti Fine, Inizio, PagGiù e PagSu: {gt} casi su 3")
        g = 0; TASTO = "t => { const o = $('finOv'); return [Math.round(o.scrollTop), Math.round($('finMezzo').scrollTop)]; }"
        PIENA = '''() => { $("finOv").hidden = true; finShow(); document.querySelectorAll("#finOv .finBtns button").forEach(b => b.hidden = false); $("finDecRow").hidden = false; $("finDecTxt").textContent = "Il momento decisivo: alla prima boa, a 6 min 12 s, hai perso 5 posti."; }'''
        RIGHE_INTERE = "() => { const a = $('finMezzo').getBoundingClientRect(), o = $('finOv').getBoundingClientRect(); return [...$('finList').children].filter(l => { const q = l.getBoundingClientRect(); return q.top >= Math.max(a.top, o.top) - 1 && q.bottom <= Math.min(a.bottom, o.bottom) + 1; }).length; }"
        for n, fio, vista in ((24, False, (1360, 650)), (24, True, (1360, 650)), (6, False, (1360, 650))):
            ctx, pg = finita(ROOT, n, fio, io=min(n, 15), k=3, pen=8, vista=vista); pg.evaluate("() => { window.requestAnimationFrame = () => 0; }"); pg.wait_for_timeout(120); pg.evaluate(PIENA); pg.wait_for_timeout(200); m = pg.evaluate(MIS)
            piene = pg.evaluate(RIGHE_INTERE)
            b = m["testo"] and m["bottoni"] and m["pag"] <= 0 and piene >= min(n, 10); g += b; print(f"   piena, {n} barche, {vista[0]}x{vista[1]}: risultato {m['testo']}, pulsanti {m['bottoni']}, righe intere {piene}")
            if os.environ.get("FOTO"): pg.screenshot(path=f"{os.environ['FOTO']}/piena-{BR}-{n}-{vista[0]}.png")
            ctx.close()
        chk(g == 3, f"F1 schermata più piena a 1360x650: {g} casi su 3"); g = 0
        FONDO = "() => { for (const e of [$('finOv'), $('finMezzo')]) e.scrollTop = 1e6; return [$('finOv'), $('finMezzo')].map(e => Math.round(e.scrollTop)); }"; DOVE = "() => [$('finOv'), $('finMezzo')].map(e => Math.round(e.scrollTop))"
        for n, fio, p, vista in ((24, True, 0, (907, 433)), (24, False, 8, (800, 600)), (24, False, 3, (680, 650)), (6, False, 1, (907, 433)), (6, False, 1, (800, 600)), (24, False, 8, (861, 481)), (24, False, 8, (1088, 520)), (24, True, 8, (1360, 650))):
            ctx, pg = finita(ROOT, n, fio, io=min(n, 15), k=3 if p else 0, pen=p, vista=vista); pg.wait_for_timeout(300); m = pg.evaluate(MIS); piene = pg.evaluate(RIGHE_INTERE); prima = pg.evaluate(FONDO); pg.wait_for_timeout(900); dopo = pg.evaluate(DOVE); f = pg.evaluate(MIS); pg.evaluate("() => { $('finOv').scrollTop = $('finMezzo').scrollTop = 0; }"); pg.keyboard.press("End"); pg.wait_for_timeout(900); t = pg.evaluate(DOVE); una = vista[0] > 860 and vista[1] > 480 or pg.evaluate("() => $('finMezzo').scrollHeight <= $('finMezzo').clientHeight + 1") # nelle finestre piccole scorre una cosa sola, tutto il riquadro
            b = una and m["testo"] and piene >= 2 and f["bottoni"] and max(prima) > 0 and all(abs(x - y) <= 2 for x, y in zip(prima, dopo)) and any(x > 0 and abs(x - y) <= 2 for x, y in zip(prima, t)); g += b; ctx.close()
            print(f"   pagina viva, {n} barche {'Fiocco' if fio else 'Deriva'}, {p} penalità, {vista[0]}x{vista[1]}: risultato {m['testo']}, righe intere {piene}, in fondo {prima} e dopo 0,9 s {dopo}, tasto Fine {t}, pulsanti in vista {f['bottoni']}")
        chk(g == 8, f"F1 finestre piccole con la pagina viva: si apre col risultato, si arriva in fondo e ci si resta, {g} casi su 8")
        ctx, pg = finita(ROOT, 24, True, pen=8); v = []
        for dove in ("#finText", "#finRestart", "#finList li:nth-child(3)"):
            pg.evaluate("() => { $('finMezzo').scrollTop = 0; }"); q = pg.evaluate("s => { const e = document.querySelector(s).getBoundingClientRect(); return [e.x + 12, e.y + e.height / 2]; }", dove); pg.mouse.move(*q); pg.mouse.wheel(0, 200); pg.wait_for_timeout(400); v.append(pg.evaluate(TASTO)[1])
        chk(all(150 <= x <= 250 for x in v), f"F1 rotella sopra il risultato, i pulsanti e la classifica: scorre di {v} px, attesi 200"); ctx.close()
        ug = 0; misti = [(4, False, 0), (6, False, 0), (6, False, 3), (6, True, 0), (6, True, 5), (8, False, 0)]
        for n, fio, p in misti:
            r = []
            for root in (ROOT, td): ctx, pg = finita(root, n, fio, pen=p); m = pg.evaluate(MIS); r.append(m["riquadri"]); assert not m["scorre"], (n, fio, p, "scorre: non è un caso da confrontare"); ctx.close()
            ug += r[0] == r[1]
        chk(ug == len(misti), f"F1 dove ci stava tutto, riquadri allo stesso posto della {RIF}: {ug} su {len(misti)}")
        ctx, pg = finita(td, 24, False); m = pg.evaluate(MIS); chk(not m["testo"], f"F1 metro: nella {RIF} con 24 barche il risultato è fuori vista"); ctx.close()

    if "F2" in QUALI:
        def leggi(root, n, k, io=1):
            ctx, pg = finita(root, n, False, io=io, k=k)
            r = pg.evaluate("""() => { const v = [0, 1], righe = pp => torPunti(R.boats.map(b => ({ fin: b.fin, pp: pp ? b.pp || 0 : 0 }))), con = righe(1), senza = righe(0), nome = R.boats[1].name;
              return { costo: v.map(i => Math.round((con[i] - senza[i]) * 10) / 10), io: [...$("standings").children].findIndex(li => li.className.includes("me")) + 1, larga: [...$("standings").children].filter(li => li.className.includes("me") || li.querySelector("b").textContent === nome).map(li => li.querySelector("span").textContent),
                stretta: [...$("cls").children].filter(li => li.className.includes("me") || li.title === nome).map(li => li.querySelector("em") ? li.querySelector("em").textContent : ""), fine: $("finText").textContent }; }"""); ctx.close(); return r
        let = giusti = 0; conto = True
        for n in (4, 6, 8, 12, 16, 24):
            for k in (1, 2, 3):
                v = 0.2 * (n + 1) * k; s = num(v); r = leggi(ROOT, n, k); conto &= all(abs(c - v) < 1e-9 for c in r["costo"])
                att = [f"{k} penalità (+{s} pt)" in t for t in r["larga"]] + [t == f"+{s}p" for t in r["stretta"]] + [f"Penalità sul punteggio: +{s} punt{'o' if s == '1' else 'i'}." in r["fine"]]
                let += len(att); giusti += sum(att)
                if not all(att) or len(att) != 5: print(f"   {n} barche, {k} penalità, attesi {s}: {r}")
        chk(giusti == let and let == 90, f"F2 allenamento: punti di penalità scritti giusti {giusti} su {let} (attesi 90)"); chk(conto, "F2 il valore scritto è quello che il gioco aggiunge al punteggio, in tutti i casi")
        let = giusti = scatta = 0
        for n, io, k in ((24, 15, 3), (24, 15, 1), (24, 23, 1), (24, 24, 2), (12, 11, 1), (6, 6, 1), (6, 5, 3), (6, 4, 1), (4, 3, 6), (4, 4, 1), (4, 4, 2)):
            r = leggi(ROOT, n, k, io); pieno = 0.2 * (n + 1) * k; veri = [min(pieno, n + 1 - io), min(pieno, n)]; tetto = veri[0] < pieno - 1e-9; scatta += tetto # il rivale penalizzato e' sempre primo: il suo massimo e' n
            frase = f"Penalità sul punteggio: +{num(veri[0])} punt{'o' if num(veri[0]) == '1' else 'i'}" + (f" (il totale non supera i {n + 1} punti di chi non arriva)." if tetto else ".")
            att = [r["io"] == io and abs(r["costo"][0] - veri[0]) < 1e-9 and abs(r["costo"][1] - veri[1]) < 1e-9, f"{k} penalità (+{num(veri[1])} pt)" in r["larga"][0], f"{k} penalità (+{num(veri[0])} pt)" in r["larga"][1], r["stretta"] == [f"+{num(veri[1])}p", f"+{num(veri[0])}p"], frase in r["fine"], f"In un torneo: {num(io + veri[0])} punti." in r["fine"]]
            let += len(att); giusti += sum(att)
            if not all(att): print(f"   {n} barche, {io}°, {k} penalità, attesi {veri}: {att} {r}")
        chk(giusti == let == 66 and scatta >= 6, f"F2 il totale si ferma ai punti di chi non arriva: scritti giusti {giusti} su {let}, il tetto scatta in {scatta} casi su 11")
        INVENTA = '''([n, amico, seme]) => { __seed(seme); setModo('libero'); __sv.fast(0); window.requestAnimationFrame = () => 0; progress = { done: {}, best: {}, clean: {} }; tor = null; stBozza = null;
          if (amico){ tor = progress.torneo = finSoloCodice({ seme: 4242, liv: 'principianti', io: 'B' }); torBozza = null; tor.amico.tr[0] = [[0, 0, 0, 0, 0, 0], [2000, 1, 1, 0, 0, 0]]; openItem(['r', 't']); }
          else if (n <= 6){ tor = progress.torneo = torNuovo(null, n - 1); openItem(['r', 't']); } else { allSel.n = String(n); allFio = false; allen = allNuovo(); allMostra(); $('torDlg').close(); openItem(['r', 'a']); }
          hideBrief(); const o = { barche: R.boats.length, viste: 0, tetto: 0, sbagliate: 0, es: [] };
          for (let g = 0; g < 100; g++){ const largo = 20 + Math.random() * 200, usati = new Set(), tempo = () => { let v; do v = Math.round((900 + Math.random() * largo) * 10) / 10; while (usati.has(v)); usati.add(v); return v; }; R.torLim = 1e9;
            R.boats.forEach((b, i) => { const x = Math.random(); b.pp = Math.random() < .4 ? 0 : 1 + Math.floor(Math.random() * 6); b.dsq = b.dnf = b.ocs = false; b.fin = null; b.leg = 1; if (x < .8){ b.fin = tempo(); b.leg = 9; } else if (x < .9) b.dnf = true; else if (x < .95 && i){ b.dsq = true; b.fin = tempo(); } });
            if (amico) tor.amico.lui[0] = Math.random() < .8 ? { fin: tempo(), pp: 0 } : { fin: null, pp: 0 };
            const T = R.boats.map(b => torRiga(b)); if (amico) T.push(tor.amico.lui[0]); const con = torPunti(T), senza = torPunti(T.map(x => ({ fin: x.fin, pp: 0 }))), rank = ranking(); racePanel(); const lis = [...$('standings').children];
            rank.forEach((b, i) => { if (!b.pp) return; const j = R.boats.indexOf(b), m = /\\(\\+([\\d,]+) pt\\)/.exec(lis[i].textContent), scritto = m ? +m[1].replace(',', '.') : 0, pieno = b.pp * Math.round(2 * (T.length + 1)) / 10, vero = b.fin === null && !b.dnf ? pieno : con[j] - senza[j]; /* in gara: il valore pieno */
              o.viste++; o.tetto += b.fin !== null && !b.dsq && vero < pieno - 1e-9; if (Math.abs(scritto - vero) > .051){ o.sbagliate++; if (o.es.length < 2) o.es.push([b.name, b.pp, scritto, vero]); } }); }
          return o; }'''
        for n, amico in ((4, False), (6, False), (12, False), (24, False), (5, True)):
            ctx, pg = pagina(); o = pg.evaluate(INVENTA, [n, amico, 50 + n]); ctx.close(); chk(o["barche"] == n and o["viste"] >= 150 and o["tetto"] >= 40 and o["sbagliate"] == 0, f"F2 100 arrivi inventati, {n} barche{' e il fantasma dell' + chr(39) + 'amico' if amico else ''}: punti scritti uguali al punteggio vero in {o['viste'] - o['sbagliate']} righe su {o['viste']}, {o['tetto']} col tetto {o['es'] or ''}")
        ctx, pg = finita(ROOT, 6, False, io=5); x = pg.evaluate('''() => { const r = R.boats; [[2, 1], [3, 3], [4, 1], [5, 2]].forEach(([i, k]) => r[i].pp = k); r[2].fin = null; r[2].dnf = true; r[3].dsq = true; r[4].fin = null; r[4].leg = 2; r[5].fin = r[0].fin - 1; racePanel(); const nomi = [2, 3, 4, 5].map(i => r[i].name);
          return nomi.map(n => [[...$("standings").children].find(l => l.querySelector("b").textContent === n).querySelector("span").textContent, ([...$("cls").children].find(l => l.title === n).querySelector("em") || { textContent: "" }).textContent]); }'''); ctx.close()
        chk("1 penalità" in x[0][0] and "pt)" not in x[0][0] and x[0][1] == "" and "3 penalità" in x[1][0] and "pt)" not in x[1][0] and x[1][1] == "" and "1 penalità (+1,4 pt)" in x[2][0] and x[2][1] == "+1,4p" and "2 penalità (+2,8 pt)" in x[3][0] and x[3][1] == "+2,8p", f"F2 non arrivato e squalificato senza punti, in gara e arrivato col valore: {x}")
        ctx, pg = pagina(); x = pg.evaluate("() => [penPt({ av: [1, 2, 3, 4], amico: {} }), penPt({ av: [1, 2, 3, 4, 5] }), penPt({ av: [1, 2, 3] })]"); ctx.close(); chk(x == ["1,4 punti", "1,4 punti", "1 punto"], f"F2 finale con l'amico (cinque barche e il fantasma), torneo da 6 e da 4: {x}")
        tg = tt = 0
        for n, io, k in [(n, 1, k) for n in (4, 6) for k in (1, 2, 3)] + [(4, 4, 2), (6, 6, 1), (6, 5, 3)]:
            if True:
                ctx, pg = pagina(); v = min(0.2 * (n + 1) * k, n + 1 - io); s = num(v); u = f"{s} punt{'o' if s == '1' else 'i'}"; fine = u + (f" (il totale non supera i {n + 1} punti di chi non arriva)" if v < 0.2 * (n + 1) * k - 1e-9 else "")
                pg.evaluate("n => { __sv.fast(0); __seed(7); torApri(); $(n === 6 ? 'torN6' : 'torN4').click(); $('torGo').click(); hideBrief(); }", n)
                pg.evaluate("([k, io]) => { R.t = 1100; const r = R.boats.slice(1); r.splice(io - 1, 0, R.boats[0]); r.forEach((b, i) => { b.fin = 978 + 9.4 * i; b.leg = 9; }); R.boats[0].pp = k; }", [k, io]); pg.evaluate(CHIUDI); pg.wait_for_function(APERTA); a = pg.inner_text("#finText")
                pg.click("#finTor"); rnd = random.Random(n * 10 + k)
                for _ in range(3): pg.evaluate("r => torRegistra(r)", righe(rnd, n - 1, .5))
                pg.evaluate("() => { $('torDlg').close(); torMostra(); }"); pg.click("#torPerche"); b = pg.inner_text("#bacPerche")
                g = [f"Penalità sul punteggio: +{fine}." in a and a.startswith(f"Arrivato {io}°"), f"penalità alle regate 1 ({u})" in b]; tt += 2; tg += sum(g)
                if not all(g): print(f"   torneo {n} barche, {io}°, {k} penalità, attesi {u}: «{a}» «{b}»")
                ctx.close()
        chk(tg == tt == 18, f"F2 torneo da 4 e 6 barche, schermata finale e «Premi: perché?», tre casi col tetto: giusti {tg} su {tt}")
        r = leggi(td, 24, 1); chk("(+1 pt)" in r["larga"][0] and r["costo"][0] == 5, f"F2 metro: nella {RIF} con 24 barche è scritto +1 e costa 5")

    if "F3" in QUALI:
        MED = ["oro", "argento", "bronzo"]; COPPE = "() => JSON.parse(JSON.stringify((progress.bacheca || { coppe: {} }).coppe))"
        def giro(root, q, modo, circ, semi):
            """stagioni intere con risultati inventati; per tappa: posto letto dalla finestra, righe «Nuovo in bacheca», coppe entrate davvero"""
            out = []
            for sm in semi:
                rnd = random.Random(sm); forza = rnd.choice([0, .3, .6, .9]); ctx, pg = pagina(root, q)
                pg.evaluate("([s, modo, circ]) => { __seed(s); setModo(modo); __sv.fast(0); LUNGO = true; progress.nazionale = true; progress.stagione = circ === 'corta' ? ivnStagione() : stNuova(null, circ); saveProgress(); }", [sm, modo, circ])
                for t in range(4):
                    prima = pg.evaluate(COPPE); d = pg.evaluate("() => { const T = torNuovo(progress.stagione); tor = progress.torneo = T; return [T.n, T.av.length]; }")
                    for _ in range(d[0]): pg.evaluate("r => torRegistra(r)", righe(rnd, d[1], forza))
                    x = pg.evaluate("() => { torMostra(); const e = $('bacNuovi'); return [$('torBody').innerText, e ? e.innerText : '', progress.stagione.fine ? progress.stagione.fine.pos : 0]; }"); dopo = pg.evaluate(COPPE); m = re.search(r"Nella tappa sei (\d+)° su (\d+)", x[0])
                    out.append({"p": int(m[1]), "su": int(m[2]), "nuovi": x[1], "circ": x[2], "tipo": circ, "coppa": {"corta": "Coppa del circuito", "naz": "Coppa del circuito nazionale", "zon": "Coppa del circuito zonale"}[circ], # 1.4.95: nella prova la stagione è una sola
                                 "entrate": {c: [b - a for a, b in zip(prima.get(c, [0, 0, 0]), dopo[c])] for c in dopo}, "dlg": pg.evaluate(DLG)}); pg.evaluate("() => { $('torDlg').close(); tor = null; }")
                ctx.close()
            return out
        def giusta(o):
            voci = o["nuovi"].replace("Nuovo in bacheca: ", "").rstrip(".").split("; ") if o["nuovi"] else []; att = []
            if o["p"] <= 3: att.append(f"{MED[o['p'] - 1]}: Coppa di tappa")
            if 1 <= o["circ"] <= 3: att.append(f"{MED[o['circ'] - 1]}: {o['coppa']}")
            e = o["entrate"]; vere = [f"{MED[i]}: Coppa di tappa" for i, x in enumerate(e.get("tappa", [0] * 3)) for _ in range(x)] + [f"{MED[i]}: {o['coppa']}" for i, x in enumerate(e.get("zon" if o["tipo"] == "zon" else "naz", [0] * 3)) for _ in range(x)]
            return [v for v in voci if "Coppa" in v] == att == vere
        tutti = []
        for nome, q, modo, circ, semi in (("stagione corta della prova", "?prova", "carriera", "corta", range(3100, 3116)), ("zonale, gioco libero", "", "libero", "zon", range(3200, 3208)), ("nazionale, gioco libero", "", "libero", "naz", range(3300, 3308))):
            o = giro(ROOT, q, modo, circ, semi); g = sum(giusta(x) for x in o); podi = sum(x["p"] <= 3 for x in o); tutti += o; ecc = max(x["dlg"]["ecc"] for x in o)
            chk(g == len(o) and ecc <= 0 and all(x["dlg"]["dentro"] for x in o), f"F3 {nome}: coppa detta giusta in {g} tappe su {len(o)}, {podi} sul podio, {sum(1 <= x['circ'] <= 3 for x in o)} coppe del circuito, eccesso {ecc} px")
            for x in [x for x in o if not giusta(x)][:3]: print("   ", x)
        podi = sum(x["p"] <= 3 for x in tutti); chk(podi >= 20 and len(tutti) - podi >= 20 and sum(1 <= x["circ"] <= 3 for x in tutti) >= 5, f"F3 casi visti: {podi} podi, {len(tutti) - podi} no, {sum(1 <= x['circ'] <= 3 for x in tutti)} coppe del circuito")
        # caso peggiore: quattro premi, coppa di tappa e coppa del circuito insieme, all'ultima tappa
        for nome, q, modo, circ in (("stagione corta", "?prova", "carriera", "corta"), ("nazionale in carriera", "", "carriera", "naz"), ("zonale in carriera", "", "carriera", "zon"), ("nazionale libero", "", "libero", "naz")):
            ctx, pg = pagina(ROOT, q); pg.evaluate("([modo, circ]) => { __seed(11); setModo(modo); __sv.fast(0); LUNGO = true; progress.nazionale = true; progress.stagione = circ === 'corta' ? ivnStagione() : stNuova(null, circ); }", [modo, circ])
            for t in range(4):
                n, a = pg.evaluate("() => { const T = torNuovo(progress.stagione); tor = progress.torneo = T; return [T.n, T.av.length]; }")
                for k in range(n): pg.evaluate("r => torRegistra(r)", [{"fin": 500.1, "pp": 0, "l": 0.5, "b": 300}] + [{"fin": 600.1 + 9 * i, "pp": 0, "l": 3, "b": 200 + i} for i in range(a)])
            pg.evaluate("() => torMostra()"); x = pg.inner_text("#bacNuovi"); d = pg.evaluate(DLG); chk(x.count("premio") == 4 and x.count("Coppa") == (2 if pg.evaluate("() => progress.stagione.fine.pos <= 3") else 1) and d["ecc"] <= 0 and d["dentro"], f"F3 caso peggiore, {nome}: {x.count('premio')} premi e {x.count('Coppa')} coppe, finestra {d['alto']} px, eccesso {d['ecc']}")
            if os.environ.get("FOTO"): pg.screenshot(path=f"{os.environ['FOTO']}/tappa-{BR}-{circ}-{modo}.png")
            ctx.close()
        am = dett = coppe = fuori = 0
        for sm in range(3400, 3416):
            pgs = [pagina() for _ in range(2)]; rnd = random.Random(sm)
            for (ctx, pg), io in zip(pgs, "AB"):
                pg.evaluate("([s, io]) => { setModo('libero'); __sv.fast(0); LUNGO = true; progress.stagione = stNuova({ seme: s * 7919, liv: 'principianti', io }); }", [sm, io]); forza = (.9 if sm < 3410 else 0) if io == "A" else .2
                for t in range(4):
                    n, a = pg.evaluate("() => { const T = torNuovo(progress.stagione); tor = progress.torneo = T; return [T.n, T.av.length]; }")
                    for _ in range(n): pg.evaluate("r => torRegistra(r)", righe(rnd, a, forza))
                    am += "Coppa" not in pg.evaluate("() => { torMostra(); const e = $('bacNuovi'), x = e ? e.innerText : ''; $('torDlg').close(); tor = null; return x; }")
            pg = pgs[0][1]; f = pgs[1][1].evaluate("() => stFile(progress.stagione)"); pg.evaluate("() => { stMostra('', false); $('torDlg').showModal(); }"); pg.set_input_files("#stFileIn", files=[{"name": "b.json", "mimeType": "application/json", "buffer": f.encode()}])
            pg.wait_for_function("() => $('torBody').innerText.includes(\"Risultato dell'amico caricato\")"); x = pg.inner_text("#torBody"); p = int(re.search(r"Stagione finita: (\d+)° su", x)[1]); d = pg.evaluate(DLG); c = pg.evaluate(COPPE); att = f"{MED[p - 1]}: Coppa del circuito zonale" if p <= 3 else None
            ok = (("Nuovo in bacheca: " + att in x) if att else "Nuovo in bacheca" not in x) and sum(sum(v) for v in c.values()) == (1 if att else 0) and d["ecc"] <= 0; dett += ok; coppe += bool(att); fuori += not att
            if not ok: print("   amico", sm, p, d, c, x[:400])
            for ctx, _ in pgs: ctx.close()
        chk(am == 128, f"F3 con un amico, nessuna coppa di tappa annunciata: {am} tappe su 128"); chk(dett == 16 and coppe >= 5 and fuori >= 3, f"F3 con un amico, coppa del circuito detta col suo file se e solo se è sul podio: {dett} su 16, {coppe} coppe, {fuori} fuori dal podio")
        # le altre uscite, coi pulsanti veri: l'ultima regata corsa in pagina (arrivi inventati), poi «Menu» o pagina ricaricata
        INIZIO = "([modo, circ, seme]) => { __seed(seme); progress = { done: {}, best: {}, clean: {} }; setModo(modo); __sv.fast(0); LUNGO = true; progress.brevetto = { data: oggi(), nome: 'P' }; if (circ) progress.stagione = circ === 'corta' ? ivnStagione() : stNuova(null, circ === 'fin' ? 'naz' : circ); if (circ === 'fin'){ progress.nazionale = true; for (let i = 0; i < 4; i++) stChiudiTappa(null); progress.stagione.fine.pos = 2; progress.finale = progress.finaleSp = true; } saveProgress(); showMenu(); }"
        RESTO = "tutte => { while (tor && tor.ris.length < torN(tor) - (tutte ? 0 : 1)) torRegistra([{ fin: 500.1, pp: 0, l: .5, b: 300 }, ...tor.av.map((a, k) => ({ fin: 600.1 + 9 * k, pp: 0, l: 3, b: 200 + k }))]); }"
        MENU = "() => { const d = document.documentElement, b = $('goTor').querySelector('.state'); return [d.scrollHeight - innerHeight, d.scrollWidth - innerWidth, b.scrollWidth - b.clientWidth, b.innerText]; }"
        def apri(pg):
            pg.evaluate("() => { const d = document.querySelector('#livSel [data-v=deriva]'); d && d.click(); }"); m = pg.evaluate(MENU); pg.click("#goTor"); x = pg.inner_text("#torBody"); return m, x, pg.evaluate(DLG)
        def ultima(pg, modo, circ, seme): # fino alla schermata finale dell'ultima regata, vinta
            pg.evaluate(INIZIO, [modo, circ, seme]); apri(pg); pg.click("#torGo"); pg.evaluate("() => hideBrief()"); pg.evaluate(RESTO, False); pg.evaluate("() => { openItem(['r', 't']); hideBrief(); R.t = 1100; R.boats.forEach((b, i) => { b.fin = 978 + 9.4 * i; b.leg = 9; }); }"); pg.evaluate(CHIUDI); pg.wait_for_function(APERTA)
        for nome, q, modo, circ, coppa in (("stagione corta della prova", "?prova", "carriera", "corta", "Coppa di tappa"), ("zonale, gioco libero", "", "libero", "zon", "Coppa di tappa"), ("torneo libero", "", "libero", None, "Trofeo del circolo"), ("finale in carriera", "", "carriera", "fin", "Coppa della ")):
            for uscita in ("menu", "menu e pagina ricaricata", "pagina ricaricata"):
              for seme in range(21, 41): # si cambia seme finche' esce un podio di tappa; ogni caso visto si controlla
                ctx, pg = pagina(ROOT, q); ultima(pg, modo, circ, seme)
                if "menu" in uscita: pg.click("#toMenu")
                if "ricaricata" in uscita: pg.reload(); pg.wait_for_timeout(300)
                m, x, d = apri(pg); att = pg.evaluate("t => { const S = progress.stagione, p = S && !S.fine ? stOrdine(S, S.tappe[0]).indexOf('*') + 1 : 1; return p <= 3 ? ['oro', 'argento', 'bronzo'][p - 1] + ': ' + t : ''; }", coppa); pg.keyboard.press("Escape") if uscita == "menu e pagina ricaricata" else pg.click("#torMenu"); m2, x2, _ = apri(pg) # chiusa con Esc o col pulsante: il menu non dice più «guarda la classifica»
                ok = "guarda la classifica" in m[3] and max(m[:3]) <= 0 and "finito" in x.split("\n\n")[0] + x[:60] and ("Nuovo in bacheca: " + att in x if att else "Coppa" not in x) and "Nuovo in bacheca" in x and "premio Partenza perfetta" in x and d["ecc"] <= 0 and d["dentro"] and "guarda la classifica" not in m2[3] and "Nuovo in bacheca" not in x2
                chk(ok, f"F3 uscita «{uscita}», {nome}: menu «{m[3]}», poi «{att or 'solo i premi, fuori dal podio'}» una volta sola, finestra {d['alto']} px"); ok or print("   ", m, x[:300], d, m2, x2[:120]); ctx.close()
                if att: break
              chk(bool(att), f"F3 uscita «{uscita}», {nome}: visto un podio entro 20 semi (seme {seme})")
        bot = giusti = 0
        for nome, q, modo, circ in (("stagione corta", "?prova", "carriera", "corta"), ("zonale", "", "libero", "zon"), ("torneo libero", "", "libero", None), ("finale in carriera", "", "carriera", "fin")):
            ctx, pg = pagina(ROOT, q); ultima(pg, modo, circ, 22); pg.reload(); pg.wait_for_timeout(300); salvo = pg.evaluate("() => JSON.stringify(progress)"); _, prima, _ = apri(pg); ids = pg.evaluate("() => [...$('torBody').querySelectorAll('button')].map(b => b.id)")
            for id in ids: # la regata non è più in memoria: ogni pulsante della finestra finale deve aprire la sua pagina
                pg.evaluate("t => { document.querySelectorAll('dialog[open]').forEach(d => d.close()); progress = JSON.parse(t); tor = torBozza = null; saveProgress(); showMenu(); }", salvo); _, x, _ = apri(pg); n = len(err); pg.click("#" + id); pg.wait_for_timeout(60); aperta = pg.evaluate("() => $('torDlg').open"); y = pg.inner_text("#torBody") if aperta else ""; d = pg.evaluate(DLG)
                ok = x == prima and len(err) == n and (not aperta if id == "torMenu" else aperta and y != prima and len(y) > 40 and d["ecc"] <= 0); bot += 1; giusti += ok
                if not ok: print("   pulsante", nome, id, x == prima, err[n:n + 1], aperta, d, y[:120])
            print(f"   {nome}: pulsanti {', '.join(ids)}"); ctx.close()
        chk(giusti == bot >= 18, f"F3 finestra finale riaperta a pagina ricaricata, pulsanti che funzionano: {giusti} su {bot}")
        for nome, q, modo, circ, coppa in (("stagione corta della prova", "?prova", "carriera", "corta", "Coppa del circuito"), ("zonale, gioco libero", "", "libero", "zon", "Coppa del circuito zonale"), ("nazionale, gioco libero", "", "libero", "naz", "Coppa del circuito nazionale")):
            for vinte, seme in [(True, z) for z in range(21, 61)] + [(False, 21)]:
                if vinte and seme > 21 and p <= 3: continue # trovato il podio, basta
                ctx, pg = pagina(ROOT, q); pg.evaluate(INIZIO, [modo, circ, seme])
                for t in range(3): pg.evaluate("() => { tor = progress.torneo = torNuovo(progress.stagione); }"); pg.evaluate(RESTO if vinte else RESTO.replace("500.1", "900.1"), True)
                pg.evaluate("() => { tor = progress.torneo = torNuovo(progress.stagione); saveProgress(); tor = null; showMenu(); }"); apri(pg); pg.click("#torRit"); pg.wait_for_timeout(100); p, aperta = pg.evaluate("() => [progress.stagione.fine.pos, $('torDlg').open]"); x = pg.inner_text("#torBody") if aperta else ""; d = pg.evaluate(DLG)
                ok = (aperta and f"Stagione finita: {p}°" in x and f"Nuovo in bacheca: {MED[p - 1]}: {coppa}." in x and d["ecc"] <= 0 and d["dentro"]) if p <= 3 else not aperta; ind = ""
                if aperta: pg.click("#stIndietro"); ind = pg.inner_text("#torTitle")
                chk(ok and (vinte or p > 3) and (seme < 60 or p <= 3) and (not aperta or ind == ("La finale" if modo == "carriera" else "Torneo")), f"F3 ritiro dall'ultima tappa, {nome}: {p}° nel circuito, " + (f"si apre la classifica con la coppa, {d['alto']} px, «Indietro» porta a «{ind}»" if aperta else "nessuna coppa e nessuna finestra")); ok or print("   ", x[:300], d); ctx.close()
        for seme in range(21, 61):
            ctx, pg = pagina(); pg.evaluate(INIZIO, ["carriera", "zon", seme])
            for t in range(3): pg.evaluate("() => { tor = progress.torneo = torNuovo(progress.stagione); }"); pg.evaluate(RESTO, True)
            pg.evaluate("() => { tor = progress.torneo = torNuovo(progress.stagione); saveProgress(); tor = null; showMenu(); }"); apri(pg); pg.click("#torRit"); pg.wait_for_timeout(100); APERTE = "() => [...document.querySelectorAll('dialog[open]')].map(d => d.id)"; p = pg.evaluate("() => progress.stagione.fine.pos")
            if p > 3: ctx.close(); continue
            a = pg.evaluate(APERTE); x = pg.inner_text("#torBody"); break
        chk(a == ["torDlg"] and f"Nuovo in bacheca: {MED[p - 1]}: Coppa del circuito zonale." in x, f"F3 ritiro dall'ultima tappa nella carriera normale, {p}° nel circuito: aperta solo {a}, con la coppa (dalla 1.4.94 niente «Deriva superata» davanti)"); ctx.close()
        o = giro(td, "?prova", "carriera", "corta", range(3100, 3104)); chk(any(x["p"] <= 3 for x in o) and not any("Coppa" in x["nuovi"] for x in o), f"F3 metro: nella {RIF} {sum(x['p'] <= 3 for x in o)} podi di tappa e nessuna coppa detta")

    if "F4" in QUALI:
        PIANO = """([da, a, riapri]) => { const out = []; for (let s = da; s < a; s++){ __seed(s); progress.stagione = ivnStagione(); const f = []; let fermo = true;
            for (let j = 0; j < 4; j++){ let S = progress.stagione, T = torNuovo(S); const v = T.regate.map(g => g.tws <= 8), forti = T.regate.every(g => [6, 7, 8, 10, 12].includes(g.tws));
              for (let r = 0; r < riapri; r++){ if (r === 1){ saveProgress(); S = progress.stagione = JSON.parse(JSON.stringify(S)); } const q = torNuovo(S).regate.map(g => g.tws <= 8); fermo = fermo && String(q) === String(v); }
              f.push(...v); fermo = fermo && forti; S.tappe[j].ord = S.tappe[j].bat.flat(); } out.push([f.map(x => x ? 1 : 0), fermo]); } return out; }"""
        ctx, pg = pagina(q="?prova"); pg.evaluate("() => { setModo('carriera'); __sv.fast(0); LUNGO = true; }"); o = pg.evaluate(PIANO, [4100, 4400, 3])
        g = sum(sum(f[:4]) == 1 and sum(f[4:]) == 1 for f, _ in o); per = [sum(f[i] for f, _ in o) for i in range(8)]
        chk(g == 300, f"F4 una regata leggera ogni quattro: {g} stagioni su 300, {sum(per)} leggere su {8 * len(o)}"); chk(all(45 <= x <= 105 for x in per), f"F4 dove cade, attese 75 per regata: {per}"); chk(all(f for _, f in o), "F4 riaprendo la finestra e la pagina resta dov'è")
        v = pg.evaluate("""() => { const out = []; for (let s = 4500; s < 4560; s++) for (const fatte of [1, 2, 3]){ __seed(s); const S = progress.stagione = ivnStagione(); delete S.legg; for (let j = 0; j < fatte; j++) S.tappe[j].ord = S.tappe[j].bat.flat();
              const f = []; for (let j = fatte; j < 4; j++){ stMostra("", false); $("torDlg").close(); f.push(torNuovo(S).regate.filter(g => g.tws <= 8).length); S.tappe[j].ord = S.tappe[j].bat.flat(); } out.push([fatte, f]); } return out; }""")
        g = sum((f[0] == 0 and f[1] + f[2] == 1) if n == 1 else f[0] + f[1] == 1 if n == 2 else f[0] == 0 for n, f in v); chk(g == len(v) == 180, f"F4 stagioni cominciate con la 1.4.92 dopo 1, 2 o 3 tappe: giuste {g} su {len(v)}")
        ctx0, pv = pagina(td, "?prova"); salvi = pv.evaluate("""() => { setModo('carriera'); __sv.fast(0); LUNGO = true; const out = []; for (let s = 4700; s < 4760; s++){ __seed(s); progress = { done: {}, best: {}, clean: {}, brevetto: { data: '2026-12-01', nome: 'P' } }; tor = null; torBozza = null; stBozza = null;
              progress.stagione = ivnStagione(); const fatte = s % 4; for (let j = 0; j < fatte; j++) progress.stagione.tappe[j].ord = progress.stagione.tappe[j].bat.flat(); tor = progress.torneo = torNuovo(progress.stagione); torRegistra([{ fin: 500, pp: 0 }, ...tor.av.map((a, k) => ({ fin: 510 + k, pp: 0 }))]); out.push(JSON.stringify(progress)); } return out; }"""); ctx0.close()
        LEGGI = """() => { setModo('carriera'); __sv.fast(0); LUNGO = true; tor = null; torBozza = null; stBozza = null; torApri(); for (const i of ['cmpNo', 'sfNo']) if ($(i)) $(i).click(); /* 1.5.2: la proposta della tappa viene prima */ const T = tor, qui = T.regate.filter(g => g.tws <= 8).length; $('stCirc').click(); const S = progress.stagione, e = S.tappe.map((t, j) => ivnLeggera(S, j) >= 0 ? 1 : 0), righe = $('torBody').innerText.split('\\n'), r = (righe.find(r => r.startsWith('Prossima')) || righe.find(r => r.startsWith('1) '))).includes('6-8');
              $('torDlg').close(); return [S.tappe.filter(stFatta).length, qui, e, r]; }"""
        buone = ferme = 0; casi = {}
        for i, txt in enumerate(salvi):
            pg.evaluate("([t, s]) => { __seed(s); setModo('carriera'); progress = JSON.parse(t); saveProgress(); }", [txt, 4800 + i]); a = pg.evaluate(LEGGI); pg.reload(); pg.wait_for_timeout(60); pg.evaluate("s => __seed(s)", 6100 + i); b = pg.evaluate(LEGGI); f, qui, e, r = a; casi[f] = casi.get(f, 0) + 1; ferme += a == b
            buone += qui == 1 and (e[0] + e[1] == 1 and e[0] == 1 and r and e[2] + e[3] == 1 if f == 0 else e[2] + e[3] == 1 if f == 1 else e[2] == 1 and e[3] == 0 and r if f == 2 else e[3] == 0) # f = tappe finite; la tappa in corso e' la f-esima e ha gia' la sua leggera
        chk(buone == len(salvi) == 60 and min(casi.values()) == 15, f"F4 tappa in corso nata nella {RIF}: nella stessa coppia nessun'altra leggera, {buone} su {len(salvi)}, casi per tappe finite {casi}"); chk(ferme == 60, f"F4 ricaricando la pagina la regata leggera resta dov'è: {ferme} su 60")
        w = pg.evaluate("""() => { const out = []; for (let s = 4600; s < 4640; s++){ __seed(s); delete progress.stagione; stBozza = null; tor = null; stMostra("", true); $("torDlg").showModal(); const righe = $("torBody").innerText.split("\\n").filter(r => /^[1-4]\\) /.test(r)).map(r => r.includes("(una regata 6-8)")); $("torDlg").close();
              const S = progress.stagione = stBozza, vere = S.tappe.map((t, j) => { const v = torNuovo(S).regate.some(g => g.tws <= 8); t.ord = t.bat.flat(); return v; }); out.push(righe.length === 4 && String(righe) === String(vere)); } return out; }""")
        chk(all(w) and len(w) == 40, f"F4 l'elenco delle tappe dice «(una regata 6-8)» solo dove c'è: {sum(w)} su {len(w)}"); ctx.close()
        ctx, pg = pagina(td, "?prova"); pg.evaluate("() => { setModo('carriera'); __sv.fast(0); LUNGO = true; }"); o = pg.evaluate(PIANO, [4100, 4120, 0]); chk(all(sum(f) == 4 for f, _ in o), f"F4 metro: nella {RIF} le leggere sono 4 su 8 in {sum(sum(f) == 4 for f, _ in o)} stagioni su 20"); ctx.close()

    if "F5" in QUALI:
        TANTI = """() => { const out = {}, metti = (k, T) => { delete T.ver; (out[k] = out[k] || []).push(JSON.stringify(T) + " " + Math.random()); }; progress.nazionale = true;
          for (let s = 5100; s < 5160; s++){ __seed(s); metti("torneo 4", torNuovo(null, 3)); metti("torneo 6", torNuovo(null, 5)); metti("allenamento 24", torNuovo(null, 23, "misti"));
            for (const c of ["zon", "naz"]){ const S = stNuova(null, c); metti("tappa " + c, torNuovo(S)); } metti("finale", torNuovoFinale()); } return out; }"""
        for lungo in ("true", "false"):
            x = []
            for root in (ROOT, td): ctx, pg = pagina(root); pg.evaluate("() => { setModo('libero'); __sv.fast(0); LUNGO = " + lungo + "; }"); x.append(pg.evaluate(TANTI)); ctx.close()
            ug = {k: sum(a == b for a, b in zip(x[0][k], x[1][k])) for k in x[0]}; leg = sum('"tws":6' in t or '"tws":7' in t or '"tws":8' in t for t in x[0]["torneo 6"])
            chk(len(ug) == 6 and all(v == 60 for v in ug.values()) and leg == (60 if lungo == "true" else 0), f"F5 identici alla {RIF}, regate lunghe {'accese' if lungo == 'true' else 'spente'}, su 60: {ug}; tornei con una regata leggera {leg}"); chk(len(set(x[0]["torneo 6"])) == 60, "F5 metro: semi diversi danno tornei diversi")
    chk(not err, f"errori di pagina: {len(err)} {err[:2]}"); br.close()
print("ESITO: " + ("OK" if not bad else f"FALLITO ({len(bad)}): " + "; ".join(bad)[:900]), flush=True); sys.exit(1 if bad else 0)
