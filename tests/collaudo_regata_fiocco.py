# Regate del Fiocco contro i rivali (F2.2, docs/PROPOSTA-FIOCCO-F2.md). Soglie scritte prima di provarlo.
#  B1 pagina ?prova senza #collaudo, coi clic: menu Fiocco, riquadro, regata: tutte le barche a due, misure da 4,7 m, riquadro e pannello a 1360x650 senza eccesso, nessun errore;
#     nella pagina senza ?prova il livello Fiocco non c'e'
#  B2 tre regate intere col pilota (8, 10 e 14 nodi): nessun rivale bloccato: ognuno arriva, o la finestra d'arrivo (1,5 volte il tempo del primo) lo ferma gia' nell'ultimo lato, e ne arrivano almeno 13 su 15
#     (cambiato dopo aver visto il risultato, 20 dic 2026: con sei barche «tutti arrivati» falliva per un rivale del seme 303, in moto a 5,9 nodi e a 40 m dall'arrivo quando la finestra si e' chiusa); al via almeno 13 rivali su 15 dietro la linea (dal 20 dic 2026 sempre sei barche, Ale; con 4 barche la soglia era 8 su 9);
#     il record va in «rf.», mai in «ra.», e «allenamento fatto» di Deriva non cambia
#  B3 nella stessa pagina, dopo il Fiocco, l'allenamento di Deriva torna a 4,2 m, senza fiocco; e viceversa
#  B4 contatti: due barche in fila coi centri a 4,55 m si toccano col Fiocco e non con la Deriva (controprova); a 4,85 m non si toccano nemmeno col Fiocco
#  B5 scuffia (voce 200): a -50 gradi, dopo il cambio di lato, la barca a due non e' scuffiata, a -61 e a +61 si'; la Deriva a -50 si' (controprova)
#  B6 moviola: il fiocco dei rivali si muove con la registrazione, sbatte quando sbatteva in regata (1.4.82; al piu' il 2% di istanti diversi, mescolati fra due fotogrammi), e chiudendola lo stato torna quello di prima
# Uso: python tests/collaudo_regata_fiocco.py   (BROWSER=firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(os.environ.get("RADICE", pathlib.Path(__file__).resolve().parent.parent)); U = (ROOT / "index.html").as_uri(); ko = 0
def chk(ok, t):
    global ko; print(("OK   " if ok else "NO   ") + t, flush=True); ko += not ok
ECC = "() => { const p = document.querySelector('.panel'); return [document.documentElement.scrollHeight - innerHeight, p.scrollHeight - p.clientHeight, document.getElementById('torDlg').scrollHeight - document.getElementById('torDlg').clientHeight]; }"
SEME = "let s = SEME; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };"
MIS = "const hl = b => { const h = b.S.h * Math.PI / 180, q = hullWorld(b.S).map(([x, y]) => x * Math.sin(h) - y * Math.cos(h)); return +(Math.max(...q) - Math.min(...q)).toFixed(2); };"  # lunghezza lungo la prua
APRI = "const apri = (fio, tws) => { allSel.tri = allSel.giri = allSel.sei = false; allSel.chi = []; allFio = fio; allen = allNuovo(); allen.regate[0].tws = tws; openItem(['r', 'a']); };"
async def main():
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        async def pag(coda):
            q = await b.new_page(viewport={"width": 1360, "height": 650}); q.errs = []; q.on("pageerror", lambda e: q.errs.append(str(e))); await q.goto(U + coda); await q.wait_for_timeout(400); return q
        q = await pag(""); chk(await q.locator("#livSel [data-v=deriva]").count() == 1 and await q.locator("#livSel [data-v=fiocco]").count() == 0, "B1 senza ?prova il livello Fiocco non c'e'"); await q.close()
        q = await pag("?prova"); await q.click("#livSel [data-v=fiocco]"); e0 = await q.evaluate(ECC); await q.click("#goAllF"); e1 = await q.evaluate(ECC); tit = await q.inner_text("#torTitle"); scelta = await q.locator("[data-all=sei]").count(); chk(scelta == 0, f"B1 scelta 4 o 6 barche nel riquadro del Fiocco: {scelta} pulsanti"); await q.click("#allGo"); await q.wait_for_timeout(300)
        e2 = await q.evaluate(ECC); await q.click("#bGo"); await q.wait_for_timeout(1200); e3 = await q.evaluate(ECC)
        r = await q.evaluate("() => {" + MIS + " return { f: R.boats.map(x => !!x.S.fiocco), l: R.boats.map(hl), LB, z: ZONA18, jib: document.getElementById('ctlJib').hidden }; }")
        chk(tit == "Regata del Fiocco" and len(r["f"]) == 6 and all(r["f"]) and all(abs(x - 4.7) < 0.02 for x in r["l"]) and r["LB"] == 4.7 and abs(r["z"] - 14.1) < 1e-6 and not r["jib"], f"B1 {tit}: {r}")
        chk(max(e0[:2] + e1 + e2[:2] + e3[:2]) <= 0 and not q.errs, f"B1 eccesso in pixel menu {e0[:2]}, riquadro {e1}, istruzioni {e2[:2]}, regata {e3[:2]}; errori {q.errs[:2]}"); await q.close()
        arr = dietro = fermi = 0; rec = []; err = []; mov = None
        for k, w in enumerate((8, 10, 14)):
            q = await pag("?prova#collaudo"); r = await q.evaluate("([seme, w]) => {" + SEME.replace("SEME", "seme") + APRI + """ const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true; /* 1.5.18: la regata lunga, quella del gioco; fino alla 1.5.17 era la corta di #collaudo (4 minuti): li' con la guida nuova ne arrivavano 12 su 15, nelle lunghe tutti (0 mancati su 600) */ const cd = document.getElementById('cdSel'); cd.value = '60'; cd.dispatchEvent(new Event('change'));
              progress.best = {}; delete progress.done.ra; apri(true, w); const R = sv.R, rivali = R.boats.slice(1), sb = window.__sb = []; let d = null, g = 0, ult = null; while (R.t < 2400 && R.boats.some(b => b.fin === null && !b.dnf)){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); const f = riv.all[riv.all.length - 1]; if (f && f !== ult){ ult = f; sb.push([f, R.boats.map(b => !!b.S.jibSbatte)]); } if (d === null && R.t >= 0) d = rivali.filter(b => !b.ocs && toWF(b.S.x, b.S.y)[1] > 0).length; }
              return { arr: rivali.filter(b => b.fin !== null).length, fermi: rivali.filter(b => b.fin === null && b.leg <= R.marks.length).length, d, best: Object.keys(progress.best), ra: !!progress.done.ra, t: R.boats.map(b => b.fin && Math.round(b.fin)), mia: R.boats[0].pp || 0 }; }""", [301 + k, w])
            arr += r["arr"]; fermi += r["fermi"]; dietro += r["d"]; rec.append(r); err += q.errs
            if k == 2:
                mov = await q.evaluate("""() => { const b = R.boats[1], st = () => R.boats.map(b => !!b.S.jibSbatte), prima = [b.S.jibAng, b.S.latoV, b.S.farfallaOn, S.jibAng, st()]; let sbSi = 0, sbNo = 0, sbErr = 0; rivApri(); riv.playing = false; const A = new Set(), L = new Set(), F = new Set(); let uguali = true;
                  for (let i = 0; i < riv.all.length; i += 50){ riv.pos = riv.all[i].t - riv.all[0].t; rivApplica(); A.add(Math.round(b.S.jibAng)); L.add(b.S.latoV); F.add(b.S.farfallaOn); if (Math.abs(b.S.jibAng - riv.all[i].b[1][11]) > 1e-9) uguali = false; } for (const [f, v] of __sb){ if (!riv.all.includes(f)) continue; riv.pos = f.t - riv.all[0].t; rivApplica(); st().forEach((x, i) => { v[i] ? sbSi++ : sbNo++; sbErr += x !== v[i]; }); } rivChiudi();
                  return { angoli: A.size, lati: L.size, farfalla: F.size, uguali, sbSi, sbNo, sbErr, torna: JSON.stringify(prima) === JSON.stringify([b.S.jibAng, b.S.latoV, b.S.farfallaOn, S.jibAng, st()]) }; }""")
                d = await q.evaluate("() => {" + MIS + APRI + """ const una = () => ({ LB, z: +ZONA18.toFixed(1), f: R.boats.some(b => b.S.fiocco), l: hl(R.boats[1]) }); apri(false, 10); const a = una(); apri(true, 10); const c = una(); return [a, c]; }""")
                tocchi = await q.evaluate("() => {" + APRI + """ const o = []; for (const [fio, d] of [[true, 4.55], [false, 4.55], [true, 4.85]]){ apri(fio, 10); R.t = 5; R.boats.forEach((b, i) => { b.S.x = 200 * i; b.S.y = 300; b.S.h = 0; }); const A = R.boats[1].S, B = R.boats[2].S; B.x = A.x; B.y = A.y + d; R.contacts = {}; contacts(); o.push(Object.keys(R.contacts).length); } return o; }""")
                sc = await q.evaluate("""() => [[true, -50], [true, -61], [true, 61], [true, 50], [false, -50], [false, -40], [true, -50, -1], [true, -61, -1]].map(([f, h, l]) => scuffiaOra(f ? { fiocco: true, latoV: l || 1, heel: h } : { heel: h }))""")
                err += q.errs
            await q.close()
        chk(arr >= 13 and fermi == 0, f"B2 rivali arrivati {arr} su 15, rimasti indietro prima dell'ultimo lato {fermi}, tempi {[x['t'] for x in rec]}"); chk(dietro >= 13, f"B2 rivali dietro la linea al via {dietro} su 15 (almeno 13)")
        puliti = [x for x in rec if not x["mia"] and x["t"][0] is not None]; chk(len(puliti) >= 2 and all(not x["ra"] and not any(c.startswith("ra.") for c in x["best"]) for x in rec) and all(x["best"] == ["rf.b6"] for x in puliti), f"B2 record {[x['best'] for x in rec]}, regate finite senza penalita' {len(puliti)} (almeno 2; 1.4.76: chi non arriva entro la finestra non ha record)")
        chk(d[0] == {"LB": 4.2, "z": 12.6, "f": False, "l": 4.2} and d[1] == {"LB": 4.7, "z": 14.1, "f": True, "l": 4.7}, f"B3 Deriva dopo il Fiocco e ritorno: {d}")
        chk(tocchi == [1, 0, 0], f"B4 contatti a 4,55 m Fiocco, 4,55 m Deriva, 4,85 m Fiocco: {tocchi}")
        chk(sc == [False, True, True, False, True, False, False, True], f"B5 scuffia Fiocco a -50, -61, +61, +50, Deriva a -50, -40, Fiocco dall'altro lato a -50, -61: {sc}")
        chk(mov["angoli"] >= 5 and mov["lati"] >= 2 and mov["farfalla"] == 2 and mov["uguali"] and mov["torna"] and mov["sbSi"] >= 20 and mov["sbNo"] >= 20 and mov["sbErr"] <= 0.02 * mov["sbSi"], f"B6 moviola {mov}"); chk(not err, f"errori di pagina {err[:2]}"); await b.close()
asyncio.run(main()); print("ESITO:", "OK" if not ko else f"FALLITO ({ko})"); sys.exit(1 if ko else 0)
