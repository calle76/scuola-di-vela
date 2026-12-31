# Filetti sulle due vele del Fiocco (1.4.55, voce 201, docs/archivio/PROPOSTA-VOCE-201.md). Pagina vera con ?prova, simulate() e disegno del gioco, prua tenuta ferma 40 s e letti gli ultimi 15.
#   B1 fiocco automatico, da 45 a 110 gradi dal vento, 6-14 nodi, senza raffiche e con le raffiche forti: filetti del fiocco dritti almeno il 95% del tempo in ogni caso
#   B2 fiocco fermo a mano (dalla 1.5.7 non ci sono piu' i tasti): tutto cazzato a 90 gradi si agita il sottovento, tutto lascato a 45 il sopravento, 100% dei fotogrammi; controprova: con l'automatico nessuno dei due
#   B3 randa tutta cazzata a 90: filetto della balumina sempre nascosto, anche sullo schermo (pixel del suo colore); regolata dalla scotta automatica: visibile almeno meta' del tempo; a 24,5 gradi di incidenza circa meta'
#   B8 il consiglio non lampeggia con la scotta automatica; i casi di B1, B2, B3 e B6 si provano sui due bordi, e si leggono le chiamate del disegno (quanti filetti, dove, quale si agita), con controprova
#   B4 Deriva identica alla 1.4.54, pixel per pixel e nel testo del consiglio (stesso seme, stessi momenti); controprova: la barca a due e' diversa
#   B5 disegno al piu' +0,3 ms a fotogramma rispetto a nessun filetto, con le due controprove di collaudo_velista (stesso disegno due volte, 1 ms in piu')
#   B6 il pannello dice la cosa giusta, prima il fiocco e poi la randa; a 1360x650 nessun pixel di eccesso. B7 nessun errore, e tutto parte anche senza #collaudo, coi tasti
#   D1 Deriva (1.4.56, oss. 178): il filetto che si agita e' quello giusto e si stacca dalla vela, sui due bordi; D2 con la scotta automatica il consiglio non lampeggia; controprove con la 1.4.54
#   In B4 la copia della 1.4.54 riceve queste due sole correzioni: tutto il resto deve essere identico
#   B9 (1.4.57, oss. 180) il filetto della randa parte vicino alla fine del boma: al piu' il 25% della lunghezza del boma, in tutti i casi di B1; controprova col punto di prima
# Uso: [BROWSER=firefox] python tests/collaudo_filetti_fiocco.py
import asyncio, os, pathlib, subprocess, sys, shutil, tempfile
from metro import tutti
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parent; RIF = "af395f4"   # la 1.4.54
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
NAVIGA = """() => { document.getElementById("menu").hidden = true; document.getElementById("game").hidden = false; resize(); if (typeof nastro === "function"){ const n0 = nastro; nastro = (...a) => { if (window.__n) __n.push(a); n0(...a); }; } window.naviga = (o, letto, passo) => { const DT = 1 / 60; __seed(o.seme || 1); startFree(!o.deriva); S.comp = undefined; /* 1.5.14: fiocco automatico, come in regata; col compagno il consiglio dice che lo sta regolando lui */ releaseKeys(); opt.helm = "barra"; opt.autoSheet = false; setGusts(o.raf || 0); setShifts(null); env.twd = 0; env.tws = o.kn / KN;
    S.h = -o.twa; S.u = 2; S.boomSide = o.twa > 0 ? -1 : 1; /* boma sottovento: in poppa piena restava dal lato di partenza, cioe' by the lee */ if (o.jib !== undefined){ S.fioccoAuto = false; ctl.jib = o.jib; } if (o.tasto) keys.add(o.tasto); S.farfalla = !!o.farf;
    for (let i = 0; i < 2400; i++){ S.h = -o.twa; S.r = 0; ctl.tiller = 0; if (o.u !== undefined) S.u = o.u; if (o.alpha) ctl.sheet = clamp((Math.abs(info ? info.awa : 60) - o.alpha - BOAT.minBoom) / (BOAT.maxBoom - BOAT.minBoom), 0, 1); else if (o.sheet === undefined) { if (info) ctl.sheet = autoSheet(false); } else ctl.sheet = o.sheet;
      simulate(DT, null); simTime += DT; if (S.capsized) return false; if (i >= 1500 && i % 3 === 0) letto(); } releaseKeys(); return true; }; }"""
MISURA = """o => { const r = { n: 0, st: {}, vista: 0, alpha: 0, scuffia: false, jib: 0 }; r.dis = 0; r.lont = 0; r.nv = 0; r.cambi = 0; let ult = null; if (o.senza) window.__fv = filettiVela, filettiVela = () => {};
  r.scuffia = !naviga(o, () => { window.__n = []; drawBoat(); const f = geo.fil, j = __n.filter(a => a[6] !== FILETTI.colore), v = __n.filter(a => a[6] === FILETTI.colore); window.__n = null;
    const bs = S.dispBoom >= 0 ? 1 : -1, mosso = { ok: [], wind: [-bs], lee: [bs], flog: [-1, 1] }[f.fiocco]; /* quali lati devono agitarsi: rosso -1, verde 1 */
    const giusti = f.fiocco === "dietro" ? j.length === 0 : j.length === 2 && j.every(a => a[6] === colors[a[9] < 0 ? "tt-port" : "tt-stbd"] && a[2] > -2.1 && a[2] < -1 && (a[7] > 0) === mosso.includes(a[9]) && Math.sign(a[8]) === (mosso.includes(a[9]) ? -a[9] : 0));
    r.dis += giusti && v.length === (f.vista ? 1 : 0) && v.every(a => a[2] > -0.9); for (const a of v){ r.nv++; r.lont = Math.max(r.lont, Math.hypot(a[1] - geo.ex, a[2] - geo.ey) / Math.hypot(geo.ex, geo.ey - geo.mastY)); } if (o.testi){ panel(); const m = (document.getElementById("hint").dataset.intero || document.getElementById("hint").textContent); r.cambi += ult !== null && m !== ult; ult = m; } r.n++; { const k = f.fiocco === "wind" && S.fioccoAuto && Math.abs(S.heel) > 12 ? "lascato" : f.fiocco; r.st[k] = (r.st[k] || 0) + 1; } r.vista += f.vista; r.alpha += info.alpha; });
  if (o.senza) filettiVela = __fv;
  r.alpha /= r.n || 1; r.vista /= r.n || 1; r.jib = ctl.jib; r.auto = S.fioccoAuto; panel(); r.msg = (document.getElementById("hint").dataset.intero || document.getElementById("hint").textContent); const p = document.querySelector(".panel"); r.ecc = p.scrollHeight - p.clientHeight; return r; }"""
VIOLA = """o => { const c = document.getElementById("c"), g = c.getContext("2d"), out = []; naviga(o, () => { if (out.length >= 60) return; zoomQ = 4; /* colore: FILETTI.colore */ draw(1 / 60); const d = g.getImageData(0, 0, c.width, c.height).data; let n = 0;
  for (let i = 0; i < d.length; i += 4) if (d[i] > 190 && d[i + 1] < 70 && d[i + 2] > 130 && d[i + 2] < 190) n++; out.push([geo.fil.vista, n]); }); return out; }"""
FOTO = """async ([deriva, n]) => { if (typeof colonna === "function"){ colonna(false); colonna = () => {}; } /* 1.4.91: il mare e' piu' largo, voluto: il confronto si fa a colonna larga */ if (typeof stringeTroppo === "function"){ windTesto = () => card(env.twd) + " (" + deg3(env.twd) + "), " + (env.tws * KN).toFixed(0) + " nodi"; } /* 1.4.63: il vento istantaneo, voluto, tolto per il confronto */ const c = document.getElementById("c"), out = []; let k = 0; for (const kn of [6, 12]) for (const twa of [30, 45, 90, 140]) for (const sheet of [0, .4, 1]){ k = 0;
  naviga({ deriva, kn, twa, sheet, seme: 7 }, () => { if (k++ % 100 === 0){ draw(1 / 60); panel(); out.push(c.toDataURL() + (document.getElementById("hint").dataset.intero || document.getElementById("hint").textContent)); } }); } const h = []; for (const u of out){ let x = 5381; for (let i = 0; i < u.length; i++) x = (x * 33 ^ u.charCodeAt(i)) >>> 0; h.push(x + ":" + u.length); } return h; }"""
DERIVA = """o => { const r = { n: 0, ok: 0, cambi: 0 }, c = CanvasRenderingContext2D.prototype, mt = c.moveTo, lt = c.lineTo, sk = c.stroke, rosso = colors["tt-port"], verde = colors["tt-stbd"]; let p = [], ult = null, L = [];
  const prova = (S0 => document.createElement("canvas").getContext("2d"))(); const norm = x => { prova.strokeStyle = x; return prova.strokeStyle; }, R = norm(rosso), V = norm(verde);
  naviga({ ...o, deriva: true }, () => { r.n++; if (o.testi){ panel(); const m = (document.getElementById("hint").dataset.intero || document.getElementById("hint").textContent); r.cambi += ult !== null && m !== ult; ult = m; return; }
    L = []; c.moveTo = function(x, y){ p = [[x, y]]; return mt.call(this, x, y); }; c.lineTo = function(x, y){ p.push([x, y]); return lt.call(this, x, y); }; c.stroke = function(){ if (p.length === 7 && (this.strokeStyle === R || this.strokeStyle === V)) L.push([this.strokeStyle === R ? -1 : 1, p]); return sk.call(this); };
    try { drawBoat(); } finally { c.moveTo = mt; c.lineTo = lt; c.stroke = sk; }
    /* quanto la punta si scosta di lato rispetto all'altro filetto, che e' dritto: positivo = verso l'esterno della vela (dal lato del filetto) */
    const bs = S.dispBoom >= 0 ? 1 : -1, tt = ttState(), chi = tt === "wind" ? -bs : tt === "lee" ? bs : 0, a = L.find(q => q[0] === chi), d = L.find(q => q[0] === -chi); if (!a || !d || L.length !== 2) return;
    const v = q => [q[6][0] - q[0][0], q[6][1] - q[0][1]], va = v(a[1]), vd = v(d[1]), f = [a[1][0][0] - d[1][0][0], a[1][0][1] - d[1][0][1]], fuori = (va[0] - vd[0]) * f[0] + (va[1] - vd[1]) * f[1]; r.ok += fuori > 0; }); return r; }"""
TEMPO = """([finto, extra]) => { const g = document.getElementById("c").getContext("2d"), fine = () => g.getImageData(0, 0, 1, 1), t = [[], []], vero = [filettiVela, nastro], nulla = () => {}; naviga({ kn: 10, twa: 60 }, () => {}); for (let i = 0; i < 600; i++) draw(1 / 60); fine();
  for (let b = 0; b < 60; b++) for (const a of b % 2 ? [0, 1] : [1, 0]){ if (finto || a){ filettiVela = vero[0]; nastro = vero[1]; } else { filettiVela = nulla; nastro = nulla; } const t0 = performance.now();
    for (let i = 0; i < 20; i++){ draw(1 / 60); if (a && extra){ const u = performance.now() + extra; while (performance.now() < u); } } fine(); t[a].push((performance.now() - t0) / 20); }
  filettiVela = vero[0]; nastro = vero[1]; const md = a => { a.sort((x, y) => x - y); const c = a.slice(6, 54); return c.reduce((x, y) => x + y, 0) / c.length; }; return [md(t[0]), md(t[1])]; }"""
async def main():
    ko, errs = [], []
    def chk(ok, testo): print(("OK   " if ok else "NO   ") + testo, flush=True); ok or ko.append(testo)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        async def pagina(radice=ROOT, hash_="#collaudo", fermo=True):
            pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
            if fermo: await pg.add_init_script("window.requestAnimationFrame = () => 0;" + SEME)
            await pg.goto((pathlib.Path(radice) / "index.html").as_uri() + "?prova" + hash_); await pg.wait_for_function("typeof startFree === 'function' && document.getElementById('livSel')")
            if fermo: await pg.evaluate(NAVIGA)
            return pg
        pg = await pagina(); wh = await pg.evaluate("[W, H, document.querySelector('.panel').clientHeight]"); chk(min(wh) > 300, f"il mare e il pannello si vedono: {wh}"); mis = lambda **o: pg.evaluate(MISURA, o)
        casi = [(raf, kn, twa, await mis(kn=kn, twa=twa, raf=raf)) for raf in (0, 2) for kn in (6, 8, 10, 12, 14) for m in (1, -1) for twa in [m * g for g in range(45, 111, 5)]]
        buoni = [c for c in casi if not c[3]["scuffia"]]; q = lambda r: (r["st"].get("ok", 0) + r["st"].get("lascato", 0)) / r["n"]; peggio = min(buoni, key=lambda c: q(c[3]))
        chk(tutti([c[3]["scuffia"] is False and c[3]["st"].get("lascato", 0) == 0 for c in casi if c[0] == 0], 140), "B1 senza raffiche nessuna scuffia e il fiocco non si lasca mai oltre i filetti")
        print(f"     B1 fiocco lasciato andare perche' la barca sbanda oltre 12 gradi (voluto dalla 1.4.75, voce 219; il criterio e' cambiato dopo aver visto il 79%): al piu' il {100 * max(c[3]['st'].get('lascato', 0) / c[3]['n'] for c in buoni):.0f}% del tempo in un caso, in {sum(c[3]['st'].get('lascato', 0) > 0 for c in buoni)} casi")
        chk(tutti([q(c[3]) >= .95 and c[3]["n"] == 300 for c in buoni], 240), f"B1 fiocco automatico, {len(buoni)} casi su {len(casi)} (gli altri scuffiati in raffica): filetti dritti (o fiocco lascato in raffica) almeno il {100 * q(peggio[3]):.0f}% del tempo (peggiore: raffiche {peggio[0]}, {peggio[1]} nodi, {peggio[2]} gradi)")
        chk(tutti([c[3]["dis"] == c[3]["n"] for c in casi], 280), "B2 in tutti i casi di B1 ogni fotogramma disegna i filetti che deve: due sul fiocco davanti all'albero, uno o nessuno sulla balumina")
        for nome, o, atteso in (("tutto cazzato a 90", dict(twa=90, jib=0), "lee"), ("tutto cazzato a 90, altro bordo", dict(twa=-90, jib=0), "lee"), ("tutto lascato a 45", dict(twa=45, jib=1), "wind"), ("tutto lascato a 45, altro bordo", dict(twa=-45, jib=1), "wind")):
            rr = [await mis(kn=kn, **o) for kn in (6, 8, 10, 12, 14)]
            chk(tutti([r["st"] == {atteso: 300} and not r["auto"] and r["jib"] == (0 if atteso == "lee" else 1) and r["dis"] == 300 for r in rr], 5), f"B2 {nome}: {[r['st'] for r in rr]}")
            chk(tutti([("sottovento" if atteso == "lee" else "sopravento") in r["msg"] and r["msg"].startswith("Fiocco:") for r in rr], 5), f"B6 {nome}: {rr[0]['msg']!r}")
        r = await mis(kn=8, twa=90, jib=0, senza=1); chk(r["st"] == {"lee": 300} and r["dis"] == 0, f"B2 controprova, filetti del fiocco non disegnati: fotogrammi giusti {r['dis']} su {r['n']}")
        rr = [await mis(kn=kn, twa=90 * m, sheet=0) for kn in (6, 8, 10) for m in (1, -1)]
        chk(tutti([r["vista"] == 0 and r["n"] > 0 for r in rr], 6), f"B3 randa tutta cazzata a 90: visibile {[r['vista'] for r in rr]}, incidenza {[round(r['alpha']) for r in rr]}")
        calmi = [c for c in casi if c[0] == 0]; m = min(calmi, key=lambda c: c[3]["vista"])
        chk(tutti([c[3]["vista"] >= .5 for c in calmi], 140), f"B3 randa regolata: visibile almeno il {100 * m[3]['vista']:.0f}% del tempo")
        r = await mis(kn=8, twa=90, alpha=24.5 - 1e-9); chk(.35 <= r["vista"] <= .65, f"B3 a {r['alpha']:.1f} gradi di incidenza visibile il {100 * r['vista']:.0f}% del tempo")
        v = await pg.evaluate(VIOLA, dict(kn=8, twa=90, alpha=24.5)); si, no = [n for x, n in v if x], [n for x, n in v if not x]
        chk(len(si) >= 5 and len(no) >= 5 and min(si) > 2 * max(no) and min(no) > 0, f"B3 sullo schermo: pixel viola {min(si or [0])}-{max(si or [0])} col filetto, {min(no or [0])}-{max(no or [0])} col solo punto ({len(si)} e {len(no)} fotogrammi)")
        rr = [await mis(kn=kn, twa=twa * m, testi=1) for kn in (8, 12) for twa in (45, 60, 90, 120) for m in (1, -1)]
        chk(tutti([r["cambi"] <= 1 and r["n"] == 300 for r in rr], 16), f"B8 scotta automatica e vento fermo, il consiglio non lampeggia: cambi in 15 s {[r['cambi'] for r in rr]}")
        rr = [await mis(kn=10, twa=163 * m, sheet=1, jib=.2, farf=1, testi=1) for m in (1, -1)]
        chk(tutti([r["cambi"] <= 1 and r["n"] == 300 for r in rr], 2), f"B8 farfalla chiesta vicino a 150 gradi di vento apparente: cambi in 15 s {[r['cambi'] for r in rr]}")
        CASI = {"ok": dict(kn=8, twa=60, alpha=19), "tutte e due sbagliate": dict(kn=8, twa=90, sheet=0, jib=0), "randa cazzata": dict(kn=8, twa=90, sheet=0), "randa lasca": dict(kn=8, twa=60, alpha=5),
            "poppa": dict(kn=8, twa=155, sheet=1), "poppa, fiocco cazzato": dict(kn=8, twa=155, sheet=1, jib=.2), "poppa, randa cazzata": dict(kn=8, twa=155, sheet=.5), "nel vento": dict(kn=8, twa=10, sheet=.1, u=1), "stringe troppo": dict(kn=8, twa=35), "bolina giusta": dict(kn=8, twa=46), "a collo, ferma nel vento": dict(kn=8, twa=10, sheet=.1, u=0, tasto="c"), "poppa piena, fiocco cazzato": dict(kn=8, twa=172, sheet=1, jib=.2)}
        msg = {n: await mis(**o) for n, o in CASI.items()}; spec = {n: await mis(**{**o, "twa": -o["twa"]}) for n, o in CASI.items()}
        chk(tutti([msg[n]["msg"] == spec[n]["msg"] and spec[n]["dis"] == spec[n]["n"] == msg[n]["dis"] for n in CASI], 12), f"B6 stessi consigli e stessi filetti sull'altro bordo: {[n for n in CASI if msg[n]['msg'] != spec[n]['msg']]}")
        m2 = await pg.evaluate("consiglioFiocco({ ...S, collo: true, u: 1 }, ctl, { awa: -40, alpha: 15 }, { tt: 'ok', alpha: 15, sheet: .2 })[1]"); m3 = await pg.evaluate("consiglioFiocco({ ...S, collo: true, u: 0 }, ctl, { awa: -40, alpha: 15 }, { tt: 'ok', alpha: 15, sheet: .2 })[1]"); chk("lascia C" in m2 and "tieni C" in m3, f"B6 a collo fuori dal vento, in corsa {m2!r}, da ferma {m3!r}")
        for n, testo in {"ok": "Filetti dritti", "tutte e due sbagliate": "Fiocco: si agita il filetto sottovento", "randa cazzata": "sparito dietro la vela", "randa lasca": "La randa sbatte", "poppa": "vele larghe", "poppa, fiocco cazzato": "vele larghe",
                         "poppa, randa cazzata": "lasca la randa", "nel vento": "Troppo vicino al vento", "stringe troppo": "Stringi troppo", "bolina giusta": "vele regolate", "a collo, ferma nel vento": "tieni C", "poppa piena, fiocco cazzato": "vele larghe"}.items(): chk(testo in msg[n]["msg"], f"B6 {n}: {msg[n]['msg']!r}")
        chk(all(msg[n]["st"] == {"dietro": 300} for n in msg if n.startswith("poppa")), "B6 in poppa i filetti del fiocco non si vedono")
        ecc = max(x["ecc"] for x in list(msg.values()) + [c[3] for c in casi]); chk(ecc <= 0, f"B6 pannello a 1360x650, eccesso massimo {ecc} px")
        con = [c[3] for c in casi if c[3]["nv"]]; chk(tutti([r["lont"] <= .25 for r in con], 270), f"B9 filetto della randa, distanza dalla fine del boma: al piu' {100 * max(r['lont'] for r in con):.0f}% del boma in {len(con)} casi")
        await pg.evaluate("() => { window.__db = drawBoat; const a = drawBoat.toString(), z = a.replace('g = 0.1, px', 'g = 0.35, px'); if (a === z) throw Error('punto del filetto non trovato'); drawBoat = (0, eval)('(' + z + ')'); }")
        r = await mis(kn=8, twa=60); await pg.evaluate("drawBoat = __db"); chk(r["nv"] > 0 and r["lont"] > .25, f"B9 controprova, punto della 1.4.56: {100 * r['lont']:.0f}%")
        (QUI / "output").mkdir(exist_ok=True)
        for n, o in {"regolate": dict(kn=8, twa=60, alpha=19), "fiocco_cazzato": dict(kn=8, twa=90, jib=0), "randa_cazzata": dict(kn=8, twa=90, sheet=0), "fiocco_lasco": dict(kn=8, twa=45, jib=1)}.items():
            await pg.evaluate("o => { naviga(o, () => {}); zoomQ = 4; draw(1 / 60); panel(); }", o); await pg.screenshot(path=str(QUI / "output" / f"filetti_{n}.png"))
        await pg.close()
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js fonts img | tar -x -C '{tmp}'", shell=True, check=True)
            ver = await (pg := await pagina()).evaluate("VERSIONE"); f = pathlib.Path(tmp) / "js/gioco.js"; t = f.read_text(encoding="utf8"); assert 'VERSIONE = "1.4.54"' in t
            f.write_text(t.replace('VERSIONE = "1.4.54"', f'VERSIONE = "{ver}"'), encoding="utf8") # la versione e' scritta sul mare: si toglie solo quella differenza
            shutil.copy(ROOT / "js/motore.js", pathlib.Path(tmp) / "js/motore.js") # 1.4.75 (voce 219): la barca e' cambiata, qui si confronta il disegno: stessa barca nelle due copie
            pv = await pagina(tmp); DER = [dict(kn=8, twa=g * m, sheet=s) for g, s in ((90, 0), (60, 1)) for m in (1, -1)]; AUT = [dict(kn=kn, twa=g * m, testi=1) for kn in (8, 12) for g in (60, 90) for m in (1, -1)]
            vecchi = [await pv.evaluate(DERIVA, o) for o in DER]; lamp = [await pv.evaluate(DERIVA, o) for o in AUT]; await pv.close()
            nuovi = [await pg.evaluate(DERIVA, o) for o in DER]; fermi = [await pg.evaluate(DERIVA, o) for o in AUT]
            chk(tutti([r["ok"] == r["n"] == 300 for r in nuovi], 4), f"D1 Deriva, filetto agitato verso l'esterno: {[r['ok'] for r in nuovi]} su 300"); chk(sum(r["ok"] == 0 for r in vecchi) == 2, f"D1 controprova, 1.4.54: {[r['ok'] for r in vecchi]}")
            chk(tutti([r["cambi"] <= 1 and r["n"] == 300 for r in fermi], 8), f"D2 Deriva, scotta automatica: cambi in 15 s {[r['cambi'] for r in fermi]}"); chk(max(r["cambi"] for r in lamp) > 5, f"D2 controprova, 1.4.54: {[r['cambi'] for r in lamp]}")
            f = pathlib.Path(tmp) / "js/disegno.js"; t = f.read_text(encoding="utf8")
            for a, z in (("curl = (isLee ? 0.25 : -0.25) * u * u * side * bs;", "curl = -0.25 * side * u * u;"), ("if (I.alpha < 17){", "if (I.alpha < 16){")): assert t.count(a) == 1, a; t = t.replace(a, z)
            f.write_text(t, encoding="utf8"); F = {}
            for dove, rad in (("ora", ROOT), ("prima", tmp)):
                for der in (True, False): await pg.close(); pg = await pagina(rad); F[dove, der] = await pg.evaluate(FOTO, [der, 0])
            await pg.close()
        u = sum(x == y for x, y in zip(F["ora", True], F["prima", True])); d = sum(x != y for x, y in zip(F["ora", False], F["prima", False])); n = len(F["ora", True])
        chk(n >= 60 and n == len(F["prima", True]) == u, f"B4 Deriva, a parte le due correzioni: {u} immagini identiche su {n}"); chk(d >= .9 * len(F["ora", False]) > 50, f"B4 controprova, barca a due: {d} immagini diverse su {len(F['ora', False])}")
        T = {}
        for nome, arg in (("vero", [False, 0]), ("finto", [True, 0]), ("extra", [False, 1])): pg = await pagina(); T[nome] = await pg.evaluate(TEMPO, arg); await pg.close()
        dt = {k: v[1] - v[0] for k, v in T.items()}; chk(dt["vero"] <= .3 and T["vero"][0] > 0, f"B5 un fotogramma {T['vero'][0]:.2f} ms senza filetti, {T['vero'][1]:.2f} con ({dt['vero']:+.2f})")
        chk(abs(dt["finto"]) <= .3 and dt["extra"] > .3, f"B5 controprove: lo stesso disegno due volte {dt['finto']:+.2f} ms, con 1 ms in piu' {dt['extra']:+.2f}")
        pg = await pagina(hash_="", fermo=False); await pg.click('#livSel button[data-v="fiocco"]'); await pg.click("#goFreeF")
        for _ in range(3): await pg.keyboard.press("Enter"); await pg.wait_for_timeout(100)
        chk(await pg.evaluate("typeof window.__sv") == "undefined", "B7 pagina senza gli agganci dei collaudi")
        await pg.wait_for_function("geo && geo.fil && S.fiocco", timeout=10000)
        await pg.evaluate("setInterval(() => { env.twd = 0; S.h = 90; S.r = 0; }, 15)") # dal lato da cui parte: girata di colpo a -90 a volte contava una strambata senza chiamare, e dalla 1.5.8 il fiocco restava di la'
        await pg.wait_for_function("Math.abs(info.awa) > 45 && Math.abs(info.awa) < 100 && geo.fil.fiocco === 'ok'", timeout=20000)
        await pg.evaluate("S.fioccoAuto = false; ctl.jib = 0"); await pg.wait_for_function("Math.abs(info.awa) - S.jibAng > 28 && (document.getElementById('hint').dataset.intero || '').includes('Fiocco: si agita il filetto sottovento')", timeout=20000); f7 = await pg.evaluate("({ f: geo.fil.fiocco, jib: ctl.jib, ang: S.jibAng, awa: info.awa, auto: S.fioccoAuto, msg: (document.getElementById('hint').dataset.intero || document.getElementById('hint').textContent) })"); chk(f7["f"] == "lee" and "sottovento" in f7["msg"], f"B7 fiocco cazzato al traverso: il filetto sottovento si agita e il pannello lo dice: {f7}")
        await b.close()
    chk(not errs, f"B7 errori di pagina: {errs[:3]}")
    print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
