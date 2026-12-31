# Fare il prodiere sul Fiocco (voce 229, 1.5.10, docs/PROPOSTA-VOCE-229.md §6): js/prodiere.js, navigazione libera, solo ?prova.
#   T1 timoniere con equipaggio automatico, T2 bolina contro il meglio della barca, T3 robot che copia l'automatico, T4 fiocco e peso mai toccati, T5 robot coi tasti e 0,7 s di ritardo,
#   T6 fiocco passato 3 s tardi in virata, T9 robot che legge solo i consigli del pannello, T10 casi trovati dal revisore (due virate senza passare il fiocco, F prima della strambata, vento cambiato nelle 8 direzioni), T8 pagina vera coi tasti veri (con e senza #collaudo). T7 (identico al bit) e' in tests/fisica e nel confronto della voce.
# Uso: python tests/collaudo_prodiere.py [semi=1-20] [T1 T2 ... T8]   (BROWSER=firefox)
import asyncio, os, pathlib, sys, statistics as st
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; URL = (QUI.parent / "index.html").as_uri()
a, b = next(([int(x) for x in v[5:].split("-")] for v in sys.argv[1:] if v.startswith("semi=")), (1, 20)); SEMI = range(a, b + 1)
SOLO = [v for v in sys.argv[1:] if v[0] == "T"] or ["T1", "T2", "T3", "T4", "T5", "T6", "T9", "T10", "T8"]
# un giro: apertura e corsa in un solo evaluate. modo: auto, copia, fermo, tasti; tardi: secondi prima di passare il fiocco
GIRO = """([seme, kn, modo, tardi, TMAX, raff]) => { let s = seme * 7919 + 13; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  freeEnv.tws = kn; freeEnv.twd = 0; freeEnv.gusts = raff || 1; prodAiuto = modo === "auto"; startFree(true, true); opt.autoSheet = false; const DT = 1 / 30, T = { t: 0, cap: 0, virate: 0, stramb: 0, fallite: 0, boline: [], lap: null, sopra: 0, dist: 0, vir: [], maxS: 0, minH: 0, stato: "" };
  let tE = null, tF = null, w0 = null, coda = [], prec = null, manP = null, vv = null, lb = S.boomSide, meta = S.prod.p, dec = 0, q0 = 0.3, letto = ""; const vir = [];
  while (T.t < TMAX && !(S.prod.giri >= 1)){ const P = S.prod, m = P.man; keys.clear();
    if (S.capsized){ if (!S.righting){ T.cap++; rightBoat(); } }
    else { const rit = modo === "tasti" || modo === "consigli" ? 0.7 : 0;
      if (m && !m.pronto && !m.via){ tE = tE === null ? T.t : tE; if (T.t - tE >= rit) { prodE(); tE = null; } } else tE = null;
      if (S.fiLato){ tF = tF === null ? T.t : tF; if (T.t - tF >= Math.max(rit, tardi) && !(m && m.via && Math.abs(norm180(local.twd - S.h)) < 8 )){ prodE(); tF = null; } } else tF = null;
      const jib = fioccoAuto(Math.abs(info.awa), S), sopra = -S.boomSide, pes = sopra * S.hike;
      if (modo === "auto" || modo === "copia"){ ctl.jib = jib; if (modo === "copia") prodPeso(pes); }
      if (modo === "consigli"){ /* ogni 0,7 s legge la riga del pannello di 0,7 s prima e fa quello che dice, a colpetti di 0,2 s */
        const to = (env.twd + 180) * D2R; coda.push(prodConsiglio(windAt(S.x - Math.sin(to) * 22, S.y + Math.cos(to) * 22))[1]); const c = coda.length > 21 ? coda.shift() : coda[0]; if (T.t >= dec){ dec = T.t + 0.7; letto = c; }
        if (T.t < dec - 0.5 || /centro|rientra|esci/.test(letto)){ const q = -S.boomSide * P.p, su = -S.boomSide > 0 ? "ArrowRight" : "ArrowLeft", giu = su === "ArrowRight" ? "ArrowLeft" : "ArrowRight";
          if (/cazza il fiocco/.test(letto)) keys.add("ArrowUp"); if (/lasca (tutto )?il fiocco/.test(letto)) keys.add("ArrowDown"); if (/centro/.test(letto) && Math.abs(P.p) > 0.05) keys.add(P.p > 0 ? "ArrowLeft" : "ArrowRight");
          if (/sporgiti/.test(letto) && T.t < dec - 0.5) keys.add(su); if (/esci/.test(letto) && q < (/quasi tutto/.test(letto) ? 0.7 : 0.35)) keys.add(su); if (/rientra/.test(letto) && T.t < dec - 0.5) keys.add(giu); } }
      if (modo === "tasti"){ /* vede sbandamento, incidenza e lato com'erano 0,7 s fa; preme e lascia i tasti */
        coda.push([S.heel, Math.abs(info.awa), S.boomSide, S.heelRate / D2R]); const v = coda.length > 21 ? coda.shift() : coda[0], [h, A, bs, hr] = v;
        if (m && m.via && m.t < 0.05) q0 = Math.abs(P.p); if (m && m.via && m.t >= 0.7 && bs === m.da * -1 && !m.c){ m.c = true; meta = 0; dec = T.t + 9; } /* sente «Viro!» e va al centro */
        if (bs !== lb){ lb = bs; meta = -bs * q0 * 0.7; dec = T.t + 1.5; } /* cambiato lato: esce di la', un po' meno di prima */
        else if (T.t >= dec){ const e = h + 0.7 * hr; meta = clamp(P.p - bs * (Math.abs(e) > 2.5 ? clamp(e / 60, -0.5, 0.5) : 0), -1, 1); if (-bs * meta < 0) meta = 0; dec = T.t + 0.7; } /* un colpetto, poi guarda che effetto fa */
        if (Math.abs(meta - P.p) > 0.04) keys.add(meta > P.p ? "ArrowRight" : "ArrowLeft");
        const i = A - (8 + ctl.jib * 72); if (i > 21) keys.add("ArrowDown"); else if (i < 14 && ctl.jib > 0) keys.add("ArrowUp"); } }
    const v0 = P.man && P.man.via ? P.man.tipo : null; const x0 = S.x, y0 = S.y; simulate(DT, null); simTime += DT; T.t += DT; T.dist += Math.hypot(S.x - x0, S.y - y0); T.maxS = Math.max(T.maxS, S.heel); T.minH = Math.min(T.minH, S.heel);
    const v1 = S.prod.man && S.prod.man.via ? S.prod.man.tipo : null; if (!v0 && v1){ vv = { t: T.t, y: S.y, tipo: v1 }; } if (vv && T.t - vv.t >= 20){ if (vv.tipo === "virata") vir.push(vv.y - S.y); vv = null; } if (v0 && !v1){ if (v0 === "virata") T.virate++; else T.stramb++; }
    if (S.prod.man && S.prod.man.via && S.prod.man.t > 19.9) T.fallite++;
    const A = Math.abs(norm180(local.twd - S.h)); if (A < 60 && !S.prod.man && S.prod.bordoT > 8 && !S.capsized) T.boline.push([S.u * KN * Math.cos((A + Math.abs(info.leeway || 0)) * D2R), local.tws * KN]); }
  T.fine = (S.prod.giri || 0) >= 1; T.vir = vir; T.boa = S.prod.boa; const f = v => { const r = rotRiga(v / KN); return Math.max(...ROT_TWA.map((w, i) => r[i][0] * KN * Math.cos((w + r[i][1]) * D2R))); };
  T.vmg = T.boline.length ? T.boline.reduce((q, z) => q + z[0], 0) / T.boline.reduce((q, z) => q + f(z[1]), 0) : 0; T.nb = T.boline.length; delete T.boline; keys.clear(); return T; }"""
ko = []
def chk(ok, t): print(("OK   " if ok else "NO   ") + t, flush=True); ok or ko.append(t)
async def main():
    errs = []
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); ris = {}; BB = asyncio.Queue(); [BB.put_nowait(await getattr(p, os.environ.get("BROWSER", "chromium")).launch()) for _ in range(3)] # tre browser insieme, una pagina nuova per giro
        async def corri(modo, kn, seme, tardi=0, raff=1):
            k = (modo, kn, seme, tardi, raff)
            if k not in ris:
                w = await BB.get(); pg = await w.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); pg.set_default_timeout(120000)
                await pg.goto(URL + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv"); ris[k] = await pg.evaluate(GIRO, [seme, kn, modo, tardi, 900, raff]); await pg.close(); BB.put_nowait(w)
            return ris[k]
        async def gruppo(modo, kn, tardi=0, raff=1): return await asyncio.gather(*[corri(modo, kn, s, tardi, raff) for s in SEMI])
        med = lambda L: st.mean(x["t"] for x in L); n = len(SEMI)
        if set(SOLO) & {"T1", "T2", "T3", "T4", "T5", "T6"} :
            A = {kn: await gruppo("auto", kn) for kn in (6, 10, 14)}; tutti = [x for L in A.values() for x in L]
            for kn, L in A.items(): print(f"     auto {kn} nodi: giro {med(L):.0f} s, virate {sum(x['virate'] for x in L)}, strambate {sum(x['stramb'] for x in L)}, scuffie {sum(x['cap'] for x in L)}, bolina {st.mean(x['vmg'] for x in L):.3f}, finiti {sum(x['fine'] for x in L)}/{n}")
        if "T1" in SOLO: chk(len(tutti) == 3 * n and all(x["fine"] for x in tutti) and sum(x["cap"] for x in tutti) <= 1 and not sum(x["fallite"] for x in tutti) and all(x["virate"] >= 2 and x["stramb"] >= 1 for x in tutti), f"T1 giri finiti {sum(x['fine'] for x in tutti)} su {len(tutti)}, scuffie {sum(x['cap'] for x in tutti)}, manovre fallite {sum(x['fallite'] for x in tutti)}, virate minime {min(x['virate'] for x in tutti)}, strambate minime {min(x['stramb'] for x in tutti)}")
        if "T2" in SOLO: v = {kn: st.mean(x["vmg"] for x in L) for kn, L in A.items()}; chk(all(q >= 0.95 for q in v.values()) and all(x["nb"] > 300 for x in tutti), f"T2 strada verso il vento, quota della migliore: {v}")
        if "T3" in SOLO:
            for kn in (6, 10, 14): L = await gruppo("copia", kn); d = med(L) / med(A[kn]) - 1; chk(abs(d) <= 0.01, f"T3 {kn} nodi, robot che copia: {100 * d:+.2f}% su {len(L)} giri")
        if "T4" in SOLO:
            for kn, s in ((6, None), (10, .05), (14, .08)):
                L = await gruppo("fermo", kn); d = med(L) / med(A[kn]) - 1; t = f"T4 {kn} nodi, mani ferme: {100 * d:+.1f}%, finiti {sum(x['fine'] for x in L)}/{n}, scuffie {sum(x['cap'] for x in L)}"
                chk(d >= s, t) if s else print("     " + t + " (senza soglia)")
        if "T5" in SOLO:
            for kn, m in ((6, 0), (10, 0), (14, 3 * n / 20)): L = await gruppo("tasti", kn); d = med(L) / med(A[kn]) - 1; c = sum(x["cap"] > 0 for x in L); chk(c <= m and d <= 0.05, f"T5 {kn} nodi, tasti con 0,7 s: giri con scuffia {c} su {len(L)}, tempo {100 * d:+.1f}%, sbandamento da {min(x['minH'] for x in L):.0f} a {max(x['maxS'] for x in L):.0f}")
            L = await gruppo("tasti", 15, 0, 2); print(f"     T5 bis, 15 nodi e raffiche forti (senza soglia): giri con scuffia {sum(x['cap'] > 0 for x in L)} su {len(L)}")
        if "T9" in SOLO:
            for kn, m in ((6, n / 20), (10, n / 20), (15, None)): L = await gruppo("consigli", kn); c = sum(x["cap"] > 0 for x in L); t = f"T9 {kn} nodi, robot che segue solo i consigli: giri con scuffia {c} su {n}, scuffie {sum(x['cap'] for x in L)}, finiti {sum(x['fine'] for x in L)}"; print("     " + t + " (senza soglia)") if m is None else chk(c <= m and all(x["fine"] for x in L), t)
        if "T10" in SOLO:
            pg = await b.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(URL + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv")
            r = await pg.evaluate("""() => { const tasto = k => dispatchEvent(new KeyboardEvent("keydown", { key: k })), passo = () => { ctl.jib = fioccoAuto(Math.abs(info.awa), S); simulate(1 / 30, null); simTime += 1 / 30; }, via = (kn, seme) => { let s = seme * 7919; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; freeEnv.tws = kn; freeEnv.gusts = 1; freeEnv.twd = 0; prodAiuto = true; startFree(true, true); opt.autoSheet = false; };
              const o = { ritorni: 0, male: 0, strF: 0, strDila: 0, nonChiesti: 0, manovre: 0, venti: 0 };
              for (let seme = 1; seme <= 12; seme++){ via(10, seme); let bs = S.boomSide, orig = bs; for (let t = 0; t < 180; t += 1 / 30){ const m = S.prod.man; if (m && !m.pronto && !m.via) tasto("e"); passo(); if (S.boomSide !== bs){ bs = S.boomSide; if (S.farfallaOn) break; for (let i = 0; i < 30; i++) passo(); if (S.boomSide === bs){ o.ritorni++; if ((S.fiLato === 0) !== (bs === orig)) o.male++; } } } }
              for (let seme = 1; seme <= 8; seme++){ via(10, seme); let g = 0; for (let t = 0; t < 400; t += 1 / 30){ const m = S.prod.man; if (S.fiLato) prodE(); if (Math.abs(info.awa) > 100 && !S.farfalla) tasto("f"); if (m && !m.pronto && !m.via){ tasto("e"); if (m.tipo === "strambata") tasto("f"); } const era = m && m.via && m.tipo === "strambata", b0 = S.boomSide; passo(); if (era && S.boomSide !== b0){ o.strF++; for (let i = 0; i < 4; i++) passo(); if (S.fiLato) o.strDila++; break; } } }
              for (const kn of [6, 15]) for (const w of [45, 90, 135, 180, 225, 270, 315]){ via(kn, w); for (let t = 0; t < 40; t += 1 / 30) passo(); const e = document.getElementById("wDir"); e.value = String(w); e.dispatchEvent(new Event("change")); o.venti++; let chiesto = false, lato = S.prod.lato; for (let t = 0; t < 200; t += 1 / 30){ if (S.fiLato) prodE(); const m = S.prod.man; if (m && !m.pronto && !m.via && m.t > 1){ prodE(); chiesto = true; } if (m && m.via && m.t < 0.05) o.manovre++; passo(); if (S.prod.lato !== lato){ lato = S.prod.lato; if (!chiesto) o.nonChiesti++; chiesto = false; } } }
              return o; }"""); await pg.close()
            chk(r["ritorni"] >= 8 and not r["male"], f"T10 virate senza passare il fiocco: {r['ritorni']}, fiocco dal lato sbagliato {r['male']}"); chk(r["strF"] >= 6 and r["strDila"] == r["strF"], f"T10 F premuto dopo «Pronti!»: fiocco da passare in {r['strDila']} strambate su {r['strF']}"); chk(r["venti"] == 14 and r["manovre"] >= 14 and not r["nonChiesti"], f"T10 vento cambiato {r['venti']} volte: manovre {r['manovre']}, non chieste {r['nonChiesti']}")
        if "T6" in SOLO:
            for kn in (6, 10, 14):
                L = await gruppo("auto", kn, 3); D = [q["vir"][0] - r["vir"][0] for q, r in zip(L, A[kn]) if q["vir"] and r["vir"]]; peggio = sum(d < 0 for d in D); c = sum(x["cap"] for x in L) - sum(x["cap"] for x in A[kn])
                chk(len(D) == n and peggio >= 0.9 * n and (kn > 10 or c <= 0), f"T6 {kn} nodi, fiocco passato 3 s tardi: strada persa in {peggio} prime virate su {len(D)}, media {-st.mean(D):.1f} m in 20 s, scuffie in piu' {c}")
        if "T8" in SOLO: 
            for h in ("#collaudo", ""):
                pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); pg.set_default_timeout(60000); nome = h or "senza #collaudo"
                await pg.goto(URL + "?prova" + h); await pg.wait_for_function("typeof startFree === 'function'"); await pg.wait_for_timeout(400)
                await pg.click('#livSel button[data-v="fiocco"]'); await pg.click("#goFreeP"); await pg.wait_for_timeout(300)
                await pg.evaluate("setGusts(0); window.__c = new Set(); window.__e = -9; window.__n = 0; setInterval(() => { const q = document.querySelector('.panel'); __n++; __c.add(document.getElementById('hint').dataset.intero); __e = Math.max(__e, q.scrollHeight - q.clientHeight, q.scrollWidth - q.clientWidth); }, 50)")
                j0, p0, t0 = await pg.evaluate("[ctl.jib, S.prod.p, ctl.tiller]"); await pg.keyboard.down("s"); await pg.wait_for_timeout(500); await pg.keyboard.up("s"); j1 = await pg.evaluate("ctl.jib"); await pg.keyboard.down("w"); await pg.wait_for_timeout(700); await pg.keyboard.up("w"); j2 = await pg.evaluate("ctl.jib")
                await pg.keyboard.down("ArrowRight"); await pg.wait_for_timeout(400); await pg.keyboard.up("ArrowRight"); p1 = await pg.evaluate("S.prod.p"); await pg.keyboard.down("ArrowLeft"); await pg.wait_for_timeout(300); await pg.keyboard.up("ArrowLeft"); p2 = await pg.evaluate("S.prod.p")
                chk(j1 > j0 and j2 < j1 and p1 > p0 and p2 < p1, f"T8 {nome}: S e W fiocco {j0:.2f} {j1:.2f} {j2:.2f}, frecce peso {p0:.2f} {p1:.2f} {p2:.2f}")
                (QUI / "output").mkdir(exist_ok=True); await pg.screenshot(path=str(QUI / "output" / f"prodiere{'_c' if h else ''}.png"))
                await pg.click("#pesoAuto"); await pg.wait_for_timeout(400); chk(await pg.evaluate("S.pesoP === undefined && document.getElementById('peso').disabled"), f"T8 {nome}: peso automatico acceso")
                await pg.wait_for_function("S.prod.man && !S.prod.man.pronto", timeout=60000); await pg.wait_for_timeout(1500); fermo = await pg.evaluate("!S.prod.man.via"); await pg.keyboard.press("e"); await pg.wait_for_function("S.fiLato", timeout=20000); await pg.wait_for_timeout(300); await pg.screenshot(path=str(QUI / "output" / f"prodiere_virata{'_c' if h else ''}.png")); await pg.keyboard.press("e")
                chk(fermo and await pg.evaluate("!S.fiLato && S.tacks === 1"), f"T8 {nome}: il timoniere aspetta E, vira, E passa il fiocco")
                await pg.evaluate("S.heel = 14"); await pg.wait_for_timeout(200); await pg.evaluate("S.heel = 75"); await pg.wait_for_function("S.capsized"); await pg.wait_for_timeout(300); cap = await pg.evaluate("document.getElementById('capText').textContent"); await pg.keyboard.press("a"); await pg.wait_for_function("!S.capsized"); await pg.wait_for_timeout(2500)
                r = await pg.evaluate("({ c: [...__c], e: __e, n: __n, err: !document.getElementById('errBox').hidden })"); male = [c for c in r["c"] + [cap] if any(w in c.lower() for w in ("barra", "timone", "orza", "poggia", "scotta"))]
                chk(r["e"] <= 0 and not r["err"], f"T8 {nome}: pannello eccesso {r['e']} px in {r['n']} letture"); chk(len(r["c"]) >= 4 and not male, f"T8 {nome}: {len(r['c'])} consigli diversi, sul timone {male}")
                await pg.evaluate("startFree(true)"); await pg.wait_for_timeout(300); chk(await pg.evaluate("!S.prod && S.pesoP === undefined && document.getElementById('ctlProd').hidden && !document.getElementById('ctlTiller').hidden && !document.getElementById('ctlSheet').hidden"), f"T8 {nome}: tornando timoniere i comandi sono quelli di prima"); await pg.close()
        await b.close()
    chk(not errs, f"errori di pagina {errs[:3]}"); [print("ROSSO " + x[:300]) for x in ko]; print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
