# Vento istantaneo sul mare, «stringi troppo», istruzioni corte (1.4.63, voci 208 e 209, osservazioni 185-187). Soglie scritte prima di provarlo.
#  W1 regata del Fiocco e torneo, 200 s dopo il via: il numero di nodi scritto sul mare dista al piu' 0,06 (mezza cifra) dal vento sulla barca di al piu' mezzo secondo prima, e prende almeno 10 valori diversi;
#     controprova: il vento medio, quello scritto fino alla 1.4.62, e' un valore solo; la bussola non si sposta (un solo centro)
#     aprendo una seconda regata il numero e' gia' quello nuovo, e nella moviola e' quello dell'istante rivisto (revisione)
#  W2 «stringi troppo»: barca tenuta ferma a un angolo, vento fermo, 6, 8 e 12 nodi, due barche e due bordi: a 33 gradi nel Fiocco c'e' (la Deriva li' dice gia' «Troppo vicino al vento»: visto alla prima prova, il 20 dicembre), a 46 no, e in 15 s non cambia mai; controprova: girando a 10 gradi al secondo a 33 gradi non c'e'
#  W3 istruzioni di tutte le regate (4 della lista, torneo con le sue 4 regate, Fiocco bastone e triangolo): nessuno scorrimento a 1360x650 (1 px di arrotondamento ammesso, visto alla prima prova: i testi lunghi ne avevano 50), al piu' 9 righe, penalita' e percorso giusti per quella regata,
#     le regole 15 e 16 solo dove valgono, comandi del fiocco solo nel Fiocco, nessuna spiegazione delle bandiere
#  W4 pagina come la carica un giocatore (?prova, senza #collaudo): clic fino alla regata, istruzioni a righe, nessun eccesso nel pannello, nessun errore
# Uso: [BROWSER=firefox] python tests/collaudo_vento_istruzioni.py
import asyncio, os, pathlib, sys
from metro import tutti
from playwright.async_api import async_playwright
U = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri(); ko = 0
def chk(ok, t):
    global ko; print(("OK   " if ok else "NO   ") + t, flush=True); ko += not ok
SEME = "(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"
APRI = "const apri = (fio, tri) => { allSel.tri = tri; allSel.giri = allSel.sei = false; allSel.chi = []; allFio = fio; allen = allNuovo(); allen.regate[0].tri = tri; simTime = 0; openItem(['r', 'a']); };"
W1 = "([fio, seme]) => {" + APRI + """ const sv = __sv, dt = 1 / 60; sv.fast(0); __seed(seme); apri(fio, false); const ft = ctx.fillText, scr = []; let mare = null;
  ctx.fillText = function(t, ...a){ if (/ nodi$/.test(t)) mare = t; return ft.call(this, t, ...a); };
  sv.draw(dt); /* come in gioco: si disegna appena aperta la regata */ let pegg = 0, peggM = 0, n = 0; const tr = ctx.translate; let cen = null; const val = new Set(), medi = new Set(), centri = new Set(), st = []; while (R.t < 200){ sv.pilota(dt); sv.run(dt, 1); st.push(local.tws * KN); if (st.length > 35) st.shift();
    if (R.t > 0 && n++ % 20 === 0){ const dopo = []; ctx.translate = function(x, y){ dopo.push([x, y]); return tr.call(this, x, y); }; drawCompass({ rot: 0 }); ctx.translate = tr; cen = dopo.find(q => q[0] > W - 200 && q[1] > H - 120); sv.draw(dt); const v = parseFloat(mare.match(/([0-9]+,[0-9]) nodi/)[1].replace(",", ".")); val.add(v); medi.add(windTesto(env.tws * KN)); peggM = Math.max(peggM, Math.min(...st.map(x => Math.abs(x - env.tws * KN)))); centri.add(cen ? cen.map(x => x.toFixed(2)).join() : 'manca'); pegg = Math.max(pegg, Math.min(...st.map(x => Math.abs(x - v)))); } }
  ctx.fillText = ft; return { n: val.size, medi: medi.size, centri: centri.size, centro: [...centri][0], pegg, peggM, campioni: n }; }"""
W2 = """([der, kn, twa, gira]) => { document.getElementById("menu").hidden = true; document.getElementById("game").hidden = false; resize(); __seed(1); startFree(!der); releaseKeys(); opt.autoSheet = false; setGusts(0); setShifts(null); env.twd = 0; env.tws = kn / KN; S.h = -twa; S.u = 2; S.boomSide = twa > 0 ? -1 : 1;
  let si = 0, n = 0, cambi = 0, u = null; for (let i = 0; i < 2400; i++){ S.h = -twa; S.r = 0; ctl.tiller = 0; if (info) ctl.sheet = autoSheet(false); simulate(1 / 60, null); simTime += 1 / 60; if (i >= 1500 && i % 3 === 0){ if (gira) S.r = 10; panel(); const q = document.getElementById("hint").textContent.includes("Stringi troppo"); n++; si += q; cambi += u !== null && u !== q; u = q; } }
  return { si, n, cambi, testo: document.getElementById("hint").textContent }; }"""
LEGGI = "() => { const e = document.getElementById('briefOv'); return { scorre: e.scrollHeight - e.clientHeight, vis: !e.hidden, tit: document.getElementById('bTitle').textContent, testo: document.getElementById('bText').innerText, giri: R.giri, tri: !!R.tri, canc: !!R.canc, r1516: R.r1516, fio: !!R.fiocco, n: R.boats.length - 1 }; }"
async def main():
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        async def pag(coda="?prova#collaudo"):
            q = await b.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e))); await q.add_init_script(SEME); await q.goto(U + coda); await q.wait_for_function("typeof startFree === 'function' && document.getElementById('livSel')"); return q
        for fio in (True, False):
            q = await pag(); r = await q.evaluate(W1, [fio, 41]); await q.close()
            chk(r["campioni"] >= 500 and r["n"] >= 10 and r["pegg"] <= 0.06 and r["centri"] == 1 and r["centro"] != "manca", f"W1 {'Fiocco' if fio else 'Deriva'}: {r['n']} valori diversi, scarto massimo {r['pegg']:.3f} nodi, posizioni della bussola {r['centri']}"); chk(r["medi"] == 1 and r["peggM"] > 0.06, f"W1 controprova, vento medio: {r['medi']} valore, scarto massimo {r['peggM']:.2f} nodi: il controllo cadrebbe")
        q = await pag(); casi = [(d, kn, m) for d in (True, False) for kn in (6, 8, 12) for m in (1, -1)]
        st = [await q.evaluate(W2, [d, kn, 33 * m, 0]) for d, kn, m in casi]; la = [await q.evaluate(W2, [d, kn, 46 * m, 0]) for d, kn, m in casi]; gi = [await q.evaluate(W2, [False, 8, 33 * m, 1]) for m in (1, -1)]; await q.close()
        chk(tutti([(r["si"] == r["n"] if not c[0] else "Troppo vicino al vento" in r["testo"]) and r["n"] == 300 for r, c in zip(st, casi)], 12), f"W2 a 33 gradi: fotogrammi con l'avviso {[r['si'] for r in st]} su 300; {st[0]['testo']!r}")
        chk(tutti([r["si"] == 0 and r["n"] == 300 for r in la], 12), f"W2 a 46 gradi: {[r['si'] for r in la]}; {la[-1]['testo']!r}"); chk(tutti([r["si"] == 0 and r["n"] == 300 for r in gi], 2), f"W2 controprova, mentre gira: {[r['si'] for r in gi]}")
        q = await pag(); r = await q.evaluate("() => {" + APRI + """ const sv = __sv, dt = 1 / 60; sv.fast(0); __seed(41); const leggi = () => { let mare = null; const ft = ctx.fillText; ctx.fillText = function(t, ...a){ if (/ nodi$/.test(t)) mare = t; return ft.call(this, t, ...a); }; sv.draw(dt); ctx.fillText = ft; return parseFloat(mare.match(/([0-9]+,[0-9]) nodi/)[1].replace(",", ".")); };
            apri(true, false); allen.regate[0].tws = 14; openItem(["r", "a"]); const R = sv.R; while (R.t < 60){ sv.pilota(dt); sv.run(dt, 1); } const prima = leggi(); rivApri(); riv.playing = false; const mov = []; for (let k = 1; k < 12; k++){ riv.pos = k * 8; rivApplica(); const m = rotVentoMoviola(S.x, S.y, S.h, S.u); mov.push([leggi(), m ? m.tw.tws * KN : null]); } rivChiudi();
            allen.regate[0].tws = 6; openItem(["r", "a"]); return { prima, dopo: leggi(), vero: windAt(S.x, S.y).tws * KN, mov }; }"""); await q.close()
        chk(r["prima"] > 10 and abs(r["dopo"] - r["vero"]) <= .06 and r["dopo"] < 8, f"W1 seconda regata, prima di partire: scritto {r['dopo']}, vero {r['vero']:.2f} (nella regata di prima {r['prima']})")
        mv = [x for x in r["mov"] if x[1] is not None]; chk(tutti([abs(x - y) <= .06 for x, y in mv], 8) and len({x for x, _ in mv}) >= 4, f"W1 moviola: scritto e vero nell'istante rivisto {[(x, round(y, 2)) for x, y in mv[:4]]}..., {len({x for x, _ in mv})} valori")
        V = []
        for js in [f"openItem(['r', {i}])" for i in range(4)] + [f"torApri(); const T = torBozza; T.ris = []; for (let k = 0; k < {k}; k++) T.ris.push(Array.from({{ length: T.av.length + 1 }}, (_, i) => ({{ fin: 300 + i, pp: 0 }}))); document.getElementById('torGo').click()" for k in range(4)] + ["apri(true, false)", "apri(true, true)", "apri(false, false)"]:
            q = await pag(); await q.evaluate("() => {" + APRI + " LUNGO = true; __sv.skipBrief = false; window.confirm = () => true; " + js + "; }"); await q.wait_for_timeout(150); V.append(await q.evaluate(LEGGI)); await q.close()
        chk(tutti([v["vis"] and v["scorre"] <= 1 and 4 <= len(v["testo"].split("\n")) <= 9 for v in V], 11), f"W3 scorrimento {[v['scorre'] for v in V]}, righe {[len(v['testo'].split(chr(10))) for v in V]}")
        for v in V:
            t = v["testo"]; ok = ("due giri, per una boa" in t) == bool(v["giri"]) and ("triangolo" in t) == v["tri"] and ("cancello" in t) == v["canc"] and ("la 15, la 16 e la 18" in t) == bool(v["r1516"]) and ("Fiocco: lo regola il prodiere" in t) == v["fio"] and f"Rivali: {v['n']}" in t and "bandier" not in t and "undefined" not in t
            chk(ok, f"W3 {v['tit']}: giri {v['giri']}, triangolo {v['tri']}, cancello {v['canc']}" + ("" if ok else "\n" + t))
        chk({bool(v["giri"]) for v in V} == {v["tri"] for v in V} == {v["canc"] for v in V} == {v["fio"] for v in V} == {bool(v["r1516"]) for v in V} == {True, False}, "W3 visti tutti e due i casi di ogni cosa")
        q = await pag("?prova"); await q.click("#livSel [data-v=fiocco]"); await q.click("#goAllF"); await q.click("#allGo"); await q.wait_for_timeout(300); v = await q.evaluate(LEGGI); (pathlib.Path(__file__).parent / "output").mkdir(exist_ok=True); await q.screenshot(path=str(pathlib.Path(__file__).parent / "output" / "istruzioni_fiocco.png"))
        await q.click("#bGo"); await q.wait_for_timeout(800); e = await q.evaluate("() => { const p = document.querySelector('.panel'); return [p.scrollHeight - p.clientHeight, document.documentElement.scrollHeight - innerHeight]; }"); await q.screenshot(path=str(pathlib.Path(__file__).parent / "output" / "vento_mare.png"))
        chk(v["vis"] and v["scorre"] <= 1 and v["fio"] and v["testo"].count("\n") >= 5 and max(e) <= 0 and not errs, f"W4 come un giocatore: scorrimento {v['scorre']}, pannello {e}, errori {errs[:2]}"); print(v["testo"]); await b.close()
asyncio.run(main()); print("ESITO:", "OK" if not ko else f"FALLITO ({ko})"); sys.exit(1 if ko else 0)
