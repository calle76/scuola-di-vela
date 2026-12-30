# La chiamata per la strambata sul Fiocco (1.5.7, voce 228, docs/PROPOSTA-VOCE-228.md §2), coi tasti veri della tastiera.
#   K1 E in poppa: «Pronti all'abbattuta?», «Pronti!» dopo 1,5 s (3,5 a farfalla, che si toglie), «Abbatto!» quando passa il boma; al traverso non si chiama; orzando si annulla; scade dopo 10 s
#   K2 chiamando, la barca e' identica al bit a quella dei piloti (che chiamano sempre); senza chiamare no, e sbanda di piu'; K3 il prodiere chiamato va al centro, non chiamato passa dopo il timoniere (da 0,3 a 1,5 s)
#   K4 freccia su = W e freccia giu' = S, stesso effetto al bit sulla randa, Deriva e Fiocco; E e D non muovono il fiocco, che resta al prodiere; la barra del fiocco non c'e' piu'
#   K6 (revisione) la regata del pilota stramba e nessuno arriva mai in ritardo; il ritardo cambia segno se il vento ricambia lato; a farfalla senza chiamare la farfalla cade; F durante la chiamata non fa niente; boma prima di «Pronti!»; nella moviola il prodiere non resta al centro
#   K5 pannello a 1360x650 senza eccesso, anche con le scritte della chiamata e a barca scuffiata; nella Deriva E non fa niente; nessun errore di pagina
# Uso: [BROWSER=firefox] python tests/collaudo_chiamata_strambata.py
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
URL = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri() + "?prova#collaudo"
AVVIO = """([fio, tws, dal]) => { __sv.fast(0); document.getElementById("menu").hidden = true; document.getElementById("game").hidden = false; resize(); Math.random = () => 0.5; freeEnv.tws = tws; freeEnv.gusts = 0; freeEnv.twd = 0; opt.autoSheet = false; startFree(fio);
  globalThis.passo = (dal, n, sc) => { for (let i = 0; i < n; i++){ if (dal !== null){ S.h = norm360(local.twd - dal); S.r = 0; } ctl.tiller = 0; if (sc !== undefined) ctl.sheet = sc; simulate(1 / 60, null); simTime += 1 / 60; drawBoat(); } };
  globalThis.testi = () => TOAST_LOG.map(x => [+x.t.toFixed(2), x.text]); S.boomSide = -Math.sign(dal); passo(dal, 900, 0.3); TOAST_LOG.length = 0; globalThis.t0 = simTime; return simTime; }"""
# strambata: da 170 gradi passa in 2 s dall'altra parte, scotta ferma
STRAMBA = """(sc) => { const T = [], V = []; for (let i = 0; i < 300; i++){ const d = 170 + Math.min(40, i / 3); passo(norm180(d), 1, sc); const v = velisti.get(S); T.push([S.x, S.y, S.u, S.heel, S.hike].join()); V.push([v.c, v.pe, S.boomSide, Math.abs(S.heel)]); } return { T, V, testi: testi(), scuffia: !!S.capsized, sb: Math.max(...V.map(v => v[3])) }; }"""
async def main():
    ko = []
    def chk(ok, t): print(("OK   " if ok else "NO   ") + t, flush=True); ok or ko.append(t)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        async def apri(fio=True, tws=8, dal=170):
            g = await b.new_page(viewport={"width": 1360, "height": 650}); g.on("pageerror", lambda e: errs.append(str(e))); await g.goto(URL); await g.wait_for_timeout(200); g.t0 = await g.evaluate(AVVIO, [fio, tws, dal]); return g
        g = await apri(); await g.keyboard.press("e"); await g.evaluate("passo(170, 120, 0.3)"); t = await g.evaluate("testi()"); chk(len(t) == 2 and "Pronti all'abbattuta?" in t[0][1] and "«Pronti!»" in t[1][1] and abs(t[1][0] - t[0][0] - 1.5) <= 0.05, f"K1 E in poppa: {t}")
        c = await g.evaluate("(() => { const v = velisti.get(S); return [v.p.x, v.hx, v.pc]; })()"); chk(abs(c[0]) < 0.25 and abs(c[1]) > 0.5 and c[2] == 1, f"K3 chiamato, il prodiere aspetta al centro: testa a {c[0]:.2f} m, timoniere a {c[1]:.2f}")
        x = await g.evaluate(STRAMBA, 0.3); chk(any("«Abbatto!»" in y[1] for y in x["testi"]), f"K1 passa il boma: {x['testi'][-1]}"); await g.close()
        g = await apri(); await g.keyboard.press("f"); await g.evaluate("passo(170, 200, 0.3)"); f0 = await g.evaluate("S.farfallaOn"); await g.keyboard.press("e"); await g.evaluate("TOAST_LOG.splice(0, TOAST_LOG.length - 1); passo(170, 240, 0.3)"); t = await g.evaluate("testi()"); f1 = await g.evaluate("[S.farfalla, S.farfallaOn, S.farfV]"); chk(f0 and f1 == [False, False, 0] and len(t) == 2 and abs(t[1][0] - t[0][0] - 3.5) <= 0.05, f"K1 a farfalla: tolta ({f1}), pronti dopo {t[1][0] - t[0][0]:.2f} s")
        await g.evaluate("passo(170, 620, 0.3)"); t = await g.evaluate("testi()"); chk("scaduta" in t[-1][1] and abs(t[-1][0] - t[0][0] - 13.5) <= 0.05 and await g.evaluate("S.chiama === null"), f"K1 scade: {t[-1]}")
        await g.keyboard.press("e"); await g.evaluate("passo(95, 5, 0.3)"); t = await g.evaluate("testi()"); chk("annullata" in t[-1][1], f"K1 orzando: {t[-1]}")
        await g.keyboard.press("e"); t = await g.evaluate("testi()"); chk("prima poggia" in t[-1][1] and await g.evaluate("!S.chiama"), f"K1 al traverso: {t[-1]}"); await g.close()
        R = {}
        for modo in ("chiama", "pilota", "muta"):
            for tws, sc in ((8, 0.3), (16, 1)):
                g = await apri(tws=tws)
                if modo == "pilota": await g.evaluate("S.chiamaSempre = true")
                if modo == "chiama": await g.keyboard.press("e")
                await g.evaluate("sc => passo(170, 120, sc)", 0.3); R[modo, tws] = await g.evaluate(STRAMBA, sc); await g.close()
        for tws in (8, 16):
            a, q, m = R["chiama", tws], R["pilota", tws], R["muta", tws]; passa = any(v[2] == 1 for v in a["V"]); chk(passa and a["T"] == q["T"] and a["T"] != m["T"] and m["sb"] >= a["sb"] + 0.3, f"K2 {tws} nodi: chiamata uguale al bit al pilota {a['T'] == q['T']}, senza chiamare sbanda {a['sb']:.1f} -> {m['sb']:.1f}")
        m = R["muta", 8]; chk(any("senza chiamare" in y[1] for y in m["testi"]), f"K1 senza chiamare: {m['testi']}")
        V = m["V"]; iT = next(i for i, v in enumerate(V) if v[0] * V[0][0] < 0); iP = next((i for i, v in enumerate(V) if v[1] * V[0][1] < 0), None); chk(iP is not None and 0.3 <= (iP - iT) / 60 <= 1.5, f"K3 non chiamato: il prodiere passa {None if iP is None else round((iP - iT) / 60, 2)} s dopo il timoniere")
        g = await b.new_page(viewport={"width": 1360, "height": 650}); g.on("pageerror", lambda e: errs.append(str(e))); await g.goto(URL); await g.wait_for_timeout(200)
        x = await g.evaluate('''() => { const sv = __sv; sv.fast(0); sv.lungo = true; let s = 7; Math.random = () => (s = s * 16807 % 2147483647) / 2147483647; allSel.tri = false; allSel.giri = false; allSel.sei = false; allSel.chi = []; allFio = true; allen = allNuovo(); Object.assign(allen.regate[0], { tws: 10, wind: 0 });
          sv.simTime = 0; openItem(["r", "a"]); const R = sv.R, me = R.boats[0]; let tardi = 0, n = 0; while (n++ < 60000 && me.fin === null && S.gybesC + S.gybesV < 3){ sv.pilota(1 / 60); sv.run(1 / 60, 1); if (R.boats.some(b => b.S.hikeP !== undefined)) tardi++; } return { stramba: S.gybesC + S.gybesV, tardi, n, t: R.t }; }'''); chk(x["stramba"] >= 3 and x["tardi"] == 0, f"K6 regata col pilota: {x}"); await g.close()
        g = await apri(tws=8); await g.evaluate(STRAMBA, 0.3); x = await g.evaluate("(() => { S.hike = 0.4; S.hikeP = -0.4; S.ritT = 5; const l = S.latoV; let i = 0; while (S.latoV === l && i++ < 400) passo(norm180(208 - i / 2), 1, 0.3); return [l, S.latoV, S.hikeP]; })()"); chk(x[0] == -x[1] and x[2] == 0.4, f"K6 il vento ricambia lato durante il ritardo: lato {x[0]} -> {x[1]}, peso del prodiere -0.4 -> {x[2]}"); await g.close()
        g = await apri(); await g.keyboard.press("f"); await g.evaluate("passo(170, 200, 0.3)"); f0 = await g.evaluate("S.farfallaOn"); x = await g.evaluate(STRAMBA, 0.3); f1 = await g.evaluate("[S.farfalla, S.farfallaOn]"); chk(f0 and f1 == [False, False] and "senza chiamare" in x["testi"][-1][1], f"K6 a farfalla senza chiamare: {f0} -> {f1}"); await g.close()
        g = await apri(); await g.keyboard.press("e"); await g.keyboard.press("f"); f1 = await g.evaluate("[S.farfalla, !!S.chiama]"); await g.evaluate("passo(170, 10, 0.3)"); x = await g.evaluate(STRAMBA.replace("i / 3", "i"), 0.3); chk(f1 == [False, True] and "non era ancora pronto" in x["testi"][-1][1], f"K6 F durante la chiamata {f1}; boma prima di Pronti: {x['testi'][-1]}"); await g.close()
        g = await apri(); await g.keyboard.press("e"); await g.evaluate("passo(170, 120, 0.3)"); x = await g.evaluate("(() => { const v = velisti.get(S), a = v.pc; riv.all = [{ t: 0 }, { t: 100 }]; riv.pos = 50; riv.on = true; for (let i = 0; i < 120; i++){ riv.pos += 1 / 60; drawBoat(); } riv.on = false; return [a, v.pc, !!S.chiama]; })()"); chk(x == [1, 0, True], f"K6 moviola: prodiere al centro {x[0]} -> {x[1]}"); await g.close()
        for fio in (False, True):
            D = {}
            for k in ("ArrowUp", "w", "ArrowDown", "s", "e", "d"):
                g = await apri(fio, 8, 60); await g.evaluate("ctl.sheet = 0.5"); j = await g.evaluate("ctl.jib"); await g.keyboard.down(k); await g.evaluate("passo(60, 60)"); await g.keyboard.up(k); await g.evaluate("passo(60, 10)"); D[k] = await g.evaluate("[ctl.sheet, ctl.jib, S.fioccoAuto, S.x, S.y, S.heel, TOAST_LOG.length]"); await g.close()
            n = "Fiocco" if fio else "Deriva"; chk(D["ArrowUp"] == D["w"] and D["ArrowDown"] == D["s"] and D["w"][0] < 0.25 and D["s"][0] > 0.75, f"K4 {n}: su {D['ArrowUp'][0]:.3f} = W {D['w'][0]:.3f}, giu' {D['ArrowDown'][0]:.3f} = S {D['s'][0]:.3f}")
            chk(D["e"][0] == D["d"][0] == 0.5 and D["e"][1] == D["d"][1] and (not fio or D["e"][2] is True and D["d"][2] is True) and (fio or D["e"][6] == 0), f"K4 {n}: E e D non toccano le vele {D['e'][:3]} {D['d'][:3]}")
        g = await apri(); await g.keyboard.press("e"); L = []
        for n in (1, 120, 700):
            await g.evaluate("n => { passo(170, n, 0.3); panel(); }", n); L.append(await g.evaluate("(p => [p.scrollHeight - p.clientHeight, document.getElementById('vJib').textContent, document.getElementById('ctlJib').hidden, !!document.getElementById('jib')])(document.querySelector('.panel'))"))
        await g.evaluate("S.capsized = true; panel()"); L.append(await g.evaluate("(p => [p.scrollHeight - p.clientHeight, '', false, false])(document.querySelector('.panel'))")); chk(all(x[0] <= 0 and not x[2] and not x[3] for x in L) and L[0][1], f"K5 pannello: {L}"); await g.close()
        chk(not errs, f"K5 errori di pagina: {errs[:3]}"); await b.close()
    print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
