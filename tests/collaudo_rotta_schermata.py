# Schermata della rotta ottimale a schede (1.4.60, voce 206, docs/PROPOSTA-VOCE-206.md). Regate del torneo col pilota: lunga, corte e triangolo.
#   V1 ogni pulsante accende e spegne solo la sua linea (colori contati sulla schermata vera); V2 ogni tratto: linee dentro la mappa e sopra la barra; V3 tempi uguali a rotSpiega, somma = totale
#   V7 (revisione) linea tagliata a lato gia' iniziato, migliore in assoluto non calcolabile, uscita a meta' calcolo, dal menu e con una regata nuova, spazio dopo un clic, finestre strette, strumenti non coperti
#   V4 1360x650, sei tratti e tre frasi lunghe del Coach: niente eccesso, ne' nella pagina ne' nella colonna; V5 chiusa, la colonna torna com'era e la moviola normale non cambia; V6 V, B, frasi cliccabili
# Uso: python tests/collaudo_rotta_schermata.py [--foto]   (BROWSER=firefox)
import asyncio, base64, os, pathlib, sys
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parent.parent; A = {"__file__": str(R / "tests/collaudo_rotta_assoluta.py")}
exec((R / "tests/collaudo_rotta_assoluta.py").read_text().split("async def main")[0], A)
OUT = R / "tests/output"; OUT.mkdir(exist_ok=True); ko = 0; misure = {"linee": 0, "tratti": 0, "tri": 0, "sei": 0}
def chk(ok, t):
    global ko; print(("OK   " if ok else "NO   ") + t, flush=True); ko += not ok
CONTA = """async b64 => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
  const d = x.getImageData(0, 0, im.width, im.height).data, C = { tu: [80, 150, 255], ott: [60, 200, 90], ass: [200, 120, 255] }, n = { tu: 0, ott: 0, ass: 0 };
  for (let i = 0; i < d.length; i += 4) for (const k in C) if (Math.abs(d[i] - C[k][0]) < 22 && Math.abs(d[i + 1] - C[k][1]) < 22 && Math.abs(d[i + 2] - C[k][2]) < 22) n[k]++; return n; }"""
DENTRO = """() => { const v = rotVista(), T = rotTracce(), basso = document.getElementById('movBar').offsetTop; let f = 0, n = 0, y1 = 0; for (const k in T) for (const q of T[k]){ const [x, y] = toScreen(v, q.x, q.y); n++; y1 = Math.max(y1, y); if (x < 0 || x > W || y < 0 || y > basso) f++; }
  return { f, n, linee: Object.keys(T).filter(k => T[k].length > 1).length, y1: Math.round(y1), basso }; }"""
TEMPI = """() => { const L = rotTempi(), sp = rotSpiega(rot.res.ott).lati, A = rot.res.ass, celle = [...document.querySelectorAll('#rotTab tr[data-t]')].map(r => [...r.cells].map(c => c.textContent)), s = x => x.reduce((a, b) => a + b, 0);
  const ass = rot.vista === 'ass', rif = ass ? A.lati.map((t, j) => t - (j ? A.lati[j - 1] : 0)) : sp.map(x => x.ott), tu = sp.map((x, j) => x.tu + (ass && !j ? rot.barche[0].taglio.t : 0)), tot = ass ? A.tempo : rot.res.ott.tempo - rot.res.ott.t0, totTu = R.boats[0].fin - (ass ? 0 : rot.barche[0].taglio.t);
  const ok = L.every((x, j) => Math.abs(x.rif - rif[j]) < 1e-6 && Math.abs(x.tu - tu[j]) < 1e-6) && Math.abs(s(rif) - tot) < 1e-6 && Math.abs(s(tu) - totTu) < 1e-6 && celle[0][1] === rivTempo(tot) && celle[0][2] === rivTempo(totTu) && L.every((x, j) => celle[j + 1][0] === x.nome && celle[j + 1][1] === rivTempo(x.rif) && celle[j + 1][2] === rivTempo(x.tu));
  return { ok, n: L.length, nomi: new Set(L.map(x => x.nome)).size, celle: celle[0] }; }"""
COLONNA = "() => JSON.stringify([...document.querySelectorAll('.panel > *')].map(e => { const r = e.getBoundingClientRect(); return [e.id || e.className, Math.round(r.top), Math.round(r.height), getComputedStyle(e).display]; }))"
ECC = "() => { const p = document.querySelector('.panel'); return [Math.max(document.documentElement.scrollHeight - innerHeight, document.documentElement.scrollWidth - innerWidth, 0), Math.max(p.scrollHeight - p.clientHeight, p.scrollWidth - p.clientWidth, 0)]; }"
async def main():
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); conta = await br.new_page()
        for lungo, k in ((True, 0), (False, 0), (False, 1), (False, 2), (False, 3)):
            pg = await br.new_page(viewport={"width": 1360, "height": 650}); E = []; pg.on("pageerror", lambda e: E.append(str(e)))
            await pg.goto((R / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(400); await pg.evaluate("l => { __sv.lungo = l; }", lungo)
            fin = await pg.evaluate(A["CORSA"], [k, 2602, 0]); nome = f"{'lunga' if lungo else 'corta'} R{k + 1}"
            if fin["fin"] is None: print(f"     {nome}: pilota non arrivato, saltata"); await pg.close(); continue
            await pg.wait_for_timeout(400); prima = await pg.evaluate(COLONNA)
            await pg.evaluate("() => rivApri()"); mov = await pg.evaluate("() => [document.getElementById('rotPan').hidden, getComputedStyle(document.getElementById('movTit')).display, document.getElementById('movTit').textContent.length > 5]"); colMov = await pg.evaluate(COLONNA); await pg.keyboard.press("Escape")
            await pg.evaluate("() => { rotApri(); rivPausa(); }"); await pg.wait_for_timeout(150); tri = await pg.evaluate("() => R.tri"); misure["tri"] += tri
            s0 = await pg.evaluate("() => ({ v: { ...rot.vis }, vista: rot.vista, altre: [...document.querySelectorAll('.panel > *')].filter(e => e.id !== 'rotPan' && e.offsetParent).length, ass: document.querySelector('[data-l=ass]').disabled })")
            chk(s0["v"] == dict(tu=True, ott=True, ass=False, fili=False, lay=False) and s0["altre"] == 0 and s0["ass"], f"{nome} apertura: {s0}")
            t1 = await pg.evaluate(TEMPI); await pg.keyboard.press("v"); await pg.wait_for_function("() => rot.res.ass !== undefined", timeout=240000); t2 = await pg.evaluate(TEMPI)
            chk(t1["ok"] and t2["ok"] and t1["nomi"] == t1["n"], f"V3 {nome}: {t1['n']} tratti, {t1['celle']}, assoluta {t2['celle']}"); misure["sei"] += t1["n"] == 6
            s1 = await pg.evaluate("() => [rot.vista, rot.vis.ass, rot.vis.ott]"); await pg.keyboard.press("v"); s2 = await pg.evaluate("() => [rot.vista, rot.vis.ass, rot.vis.ott]"); chk(s1 == ["ass", True, False] and s2 == ["ott", False, True], f"V6 {nome}: tasto V {s1} {s2}")
            if lungo or tri:
                async def foto(): await pg.wait_for_timeout(120); return await pg.locator(".layout > :not(.panel)").first.screenshot()
                n = lambda b: conta.evaluate(CONTA, base64.b64encode(b).decode())
                await pg.evaluate("() => { rot.vis.tu = rot.vis.ott = false; rotAccese(); }"); vuota = await n(await foto())
                for l in ("tu", "ott", "ass"):
                    await pg.click(f"#rotLin [data-l={l}]"); su = await n(await foto()); await pg.click(f"#rotLin [data-l={l}]"); giu = await n(await foto()); misure["linee"] += 1
                    chk(su[l] - vuota[l] > 300 and abs(giu[l] - vuota[l]) < 30 and all(abs(su[x] - vuota[x]) < 60 for x in su if x != l), f"V1 {nome} {l}: spente {vuota}, accesa {su}, di nuovo spenta {giu}")
                await pg.evaluate("() => { rot.vis.tu = rot.vis.ott = true; rotAccese(); window.__c = []; const s = ctx.stroke; ctx.stroke = function(){ if (typeof this.strokeStyle === 'string') __c.push(this.strokeStyle); return s.apply(this, arguments); }; }")
                for l, col in (("fili", "rgba(255, 255, 255, 0.75)"), ("lay", "rgba(255, 230, 120, 0.8)")):
                    v = []
                    for _ in range(3): await pg.evaluate("() => { __c.length = 0; }"); await pg.wait_for_timeout(150); v.append(await pg.evaluate("([c, l]) => [__c.length > 0, l === 'fili' ? rotFiliVisti().length : +rot.vis.lay, __c.includes(c)]", [col, l])); await pg.click(f"#rotLin [data-l={l}]")
                    if await pg.evaluate("l => rot.vis[l]", l): await pg.click(f"#rotLin [data-l={l}]")
                    misure["linee"] += 1; chk(v[0][0] and v[0][1] == 0 and v[1][1] > 0 and v[1][2] and v[2][1] == 0 and (l == "fili" or not v[0][2] and not v[2][2]), f"V1 {nome} {l}: spenta, accesa, spenta {v}")
            fuori = []
            for vista in ("ott", "ass"):
                await pg.evaluate("v => rotAssVai(v)", vista)
                for j in range(-1, t1["n"]):
                    await pg.click(f"#rotTab tr[data-t='{j}']"); d = await pg.evaluate(DENTRO); misure["tratti"] += 1
                    if d["f"] or d["linee"] != 2 or await pg.evaluate("() => rot.tratto") != j: fuori.append((vista, j, d))
            chk(not fuori, f"V2 {nome}: {2 * (t1['n'] + 1)} viste, linee fuori o mancanti {fuori[:2]}")
            await pg.evaluate("() => rotAssVai('ott')")
            if await pg.evaluate("() => !document.getElementById('coach').hidden"):
                await pg.click("#coachFrasi button[data-k='0']"); await pg.wait_for_timeout(80); d = await pg.evaluate("() => Math.abs(riv.pos - rivPosDi(rot.res.coach[0].t - COA_ANT))"); chk(d < 1, f"V6 {nome}: la frase del Coach porta al suo momento ({d:.2f} s)")
            await pg.keyboard.press("b"); b1 = await pg.evaluate("() => getComputedStyle(document.querySelector('.panel')).display"); await pg.keyboard.press("b"); b2 = await pg.evaluate("() => !!document.getElementById('rotPan').offsetParent"); chk(b1 == "none" and b2, f"V6 {nome}: B nasconde e rimette la colonna")
            await pg.evaluate("""() => { rivPausa(); if (riv.playing) rivPausa(); rot.res.coach = [ { t: 100, peso: 50, txt: "Qui hai perso di più: fra 12:34 e 13:34 la rotta ottimale ha guadagnato 188 m di percorso su di te. Il vento era girato di 14° contro di te e la rotta ottimale ha virato (lezione 11)." },
              { t: 200, peso: 40, txt: "Fra 12:34 e 13:34 eri nel cono d'ombra di Giorgio Pellegrini: circa 18 s persi." }, { t: 300, peso: 30, txt: "Hai tagliato la linea 14 s dopo il via; allo sparo andavi a 1,2 nodi (lezione 18)." } ]; coaMostra(); }""")
            for vista in ("ott", "ass"):
                await pg.evaluate("v => rotAssVai(v)", vista); e = await pg.evaluate(ECC); chk(e == [0, 0], f"V4 {nome} {vista}: eccesso pagina e colonna {e}")
                if "--foto" in sys.argv: await pg.wait_for_timeout(150); await pg.screenshot(path=str(OUT / f"rotta_schermata_{nome.replace(' ', '_')}_{vista}.png"))
            if lungo:
                for l in ("rotOtt", "movAss"):
                    await pg.click("#" + l); p0 = await pg.evaluate("() => riv.playing"); await pg.keyboard.press(" "); p1 = await pg.evaluate("() => riv.playing"); chk(p0 != p1, f"V7 spazio dopo il clic su {l}: pausa {p0} -> {p1}")
                sx, righe = await pg.evaluate("() => [document.getElementById('movBar').getBoundingClientRect().left, new Set([...document.querySelectorAll('#movBar .finBtns button')].filter(b => b.offsetParent).map(b => b.offsetTop)).size]"); chk(sx >= 238 and righe == 1, f"V7 la barra non copre gli strumenti: comincia a {sx:.0f} px, pulsanti su {righe} riga")
                for w in (1250, 1000, 800):
                    await pg.set_viewport_size({"width": w, "height": 650}); await pg.wait_for_timeout(200)
                    o = await pg.evaluate("() => { const m = document.getElementById('movBar'), r = m.getBoundingClientRect(), p = document.getElementById('rotPan'); return [m.scrollWidth - m.clientWidth, [...m.querySelectorAll('button')].filter(b => { const q = b.getBoundingClientRect(); return q.left < r.left || q.right > r.right; }).length, document.documentElement.scrollWidth - innerWidth, p.scrollWidth - p.clientWidth]; }")
                    chk(max(o) <= 0, f"V7 finestra larga {w}: fuori dal riquadro {o}")
                await pg.set_viewport_size({"width": 1360, "height": 650}); await pg.wait_for_timeout(200)
                q = await pg.evaluate("""() => { const o = rot.barche[0], r = rot.res, t = { taglio: o.taglio, giri: o.giri, ott: r.ott, sp: r.sp }, g = o.giri[0]; o.taglio = { ...o.taglio, t: g.t, x: g.x, y: g.y, leg: 2 }; o.giri = o.giri.slice(1); r.ott = rotCalcola(0); r.sp = rotSpiega(r.ott); rot.tratto = -1; rotScheda('ass');
                  const T = rotTempi(), A = r.ass, tr = rotTracce(), out = { n: T.length, ok: T.every((x, j) => Math.abs(x.rif - (A.lati[j + 1] - A.lati[j])) < 1e-6 && Number.isFinite(x.tu)), da: Math.abs(tr.ass[0].t - A.lati[0]) < 2, nan: document.getElementById('rotTab').textContent.includes('NaN') }; rot.tratto = 0; rotAccese(); const t0 = rotTracce(); out.uno = t0.ass.length > 1 && t0.ass[t0.ass.length - 1].t <= A.lati[1] + 1e-6;
                  Object.assign(o, { taglio: t.taglio, giri: t.giri }); r.ott = t.ott; r.sp = t.sp; rot.tratto = -1; rotScheda('ott'); return out; }""")
                chk(q["n"] == 5 and q["ok"] and q["da"] and q["uno"] and not q["nan"], f"V7 linea tagliata al secondo lato: {q}")
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(300); dopo = await pg.evaluate(COLONNA)
            await pg.evaluate("() => rivApri()"); mov2 = await pg.evaluate("() => [document.getElementById('rotPan').hidden, getComputedStyle(document.getElementById('movTit')).display, document.getElementById('movTit').textContent.length > 5]"); colMov2 = await pg.evaluate(COLONNA)
            chk(dopo == prima and colMov == colMov2 and mov == mov2 == [True, "block", True], f"V5 {nome}: colonna dopo la chiusura uguale {dopo == prima}, moviola normale uguale {colMov == colMov2} {mov2}")
            if not lungo and k == 0:
                await pg.keyboard.press("Escape"); await pg.evaluate("() => { rot.res.ass = undefined; rotApri(); }"); await pg.click("#movAss"); await pg.wait_for_function("() => /%/.test(document.getElementById('movAss').textContent)", timeout=60000); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(100)
                c1 = await pg.evaluate(COLONNA); await pg.evaluate("() => rotApri()"); await pg.wait_for_function("() => rot.res.ass !== undefined", timeout=120000); s = await pg.evaluate("() => [rot.vista, rot.calc, document.getElementById('movAss').textContent, document.getElementById('movAss').disabled]")
                chk(c1 == prima and s == ["ass", False, "Migliore in assoluto (V)", False], f"V7 chiusa a meta' calcolo e riaperta: colonna uguale {c1 == prima}, {s}")
                await pg.evaluate("() => { rivChiudi(); rot.res.ass = undefined; const R0 = rot.reg; rotApri(); rot.reg = null; rotAssChiedi(); window.__reg = R0; }"); await pg.wait_for_function("() => rot.res.ass === null", timeout=60000); await pg.evaluate("() => { rot.reg = __reg; }")
                s = await pg.evaluate("() => [rot.vista, document.getElementById('movAss').disabled, document.getElementById('rotNota').textContent.includes('non si può'), document.querySelector('[data-l=ass]').disabled]"); chk(s == ["ott", True, True, True], f"V7 assoluta non calcolabile: {s}")
                for via in ("__sv.openItem(['r', 0])", "document.getElementById('toMenu').click()"):
                    await pg.evaluate("() => { if (!riv.on) rotApri(); }"); ap = await pg.evaluate("() => rot.on"); await pg.evaluate("() => { " + via + "; }"); await pg.wait_for_timeout(300)
                    s = await pg.evaluate("() => [document.getElementById('rotPan').hidden, document.querySelector('.panel').classList.contains('rotta'), rot.on]"); chk(ap and s == [True, False, False], f"V7 uscita con {via}: aperta {ap}, poi {s}")
                    if "openItem" in via: await pg.evaluate(A["CORSA"], [k, 2602, 0]); E[:] = [x for x in E if "reg" not in x]
            chk(not E, f"{nome} errori di pagina {E[:2]}"); await pg.close()
        chk(misure["linee"] >= 10 and misure["tratti"] >= 30 and misure["tri"] >= 1 and misure["sei"] >= 1, f"il metro ha misurato: {misure}"); await br.close()
asyncio.run(main()); print("ESITO:", "OK" if not ko else f"FALLITO ({ko})"); sys.exit(1 if ko else 0)
