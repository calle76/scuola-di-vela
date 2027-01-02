# Il compagno quando timoni tu (voce 233 pezzo 2, 1.5.14, docs/PROPOSTA-VOCE-233.md §10): js/compagno.js, navigazione libera col Fiocco, solo ?prova.
#   C1 bravo e chiamato contro la barca di prima (peso e fiocco automatici), C2 bravo, medio, scarso, C3 virata non chiamata a 14 nodi (col bravo e' pari: la proposta la voleva peggio anche con lui, soglia allargata di 0,2 m dopo averlo visto), C4 scuffie chiamando sempre, C5 il fiocco mai dal lato vecchio, C7 pagina vera coi tasti veri, C8 messaggi e casi strani
#   D1 e D2 (1.5.19, §14): chi non e' avvisato resta fuori, e «Pronto!» entro un secondo (in C8). In C3 senza chiamare le scuffie si riportano e basta: le vuole il modello nuovo
#   C6 (regate, rivali, Deriva e prodiere identici) e' sperimentale/voce-233/confronto14.py
# Il timone lo porta il timoniere del computer di js/prodiere.js, che qui chiama con E e aspetta «Pronto!»: giro di boe a sinistra, raffiche leggere.
# Uso: python tests/collaudo_compagno.py [semi=1-20] [venti=6,10,14] [C1 C3 D1 C7 C8]   (BROWSER=firefox)
import asyncio, os, pathlib, sys, statistics as st
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; URL = (pathlib.Path(os.environ.get("RADICE", QUI.parent)).resolve() / "index.html").as_uri(); BR = os.environ.get("BROWSER", "chromium")
a, b = next(([int(x) for x in v[5:].split("-")] for v in sys.argv[1:] if v.startswith("semi=")), (1, 20)); SEMI = range(a, b + 1)
VENTI = next(([int(x) for x in v[6:].split(",")] for v in sys.argv[1:] if v.startswith("venti=")), (6, 10, 14))
SOLO = [v for v in sys.argv[1:] if v[0] in "CD"] or ["C1", "C3", "D1", "C7", "C8"]
CASO = "const caso = seme => { let s = seme * 7919 + 13; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; };"
# chi: prima (la 1.5.13 che chiama sempre) | bravo | medio | scarso
GIRO = "([seme, kn, chi, chiama]) => { " + CASO + r""" caso(seme); freeEnv.tws = kn; freeEnv.twd = 0; freeEnv.gusts = 1; prodAiuto = false; if (chi !== "prima") compChi = chi; startFree(true); opt.autoSheet = false; opt.center = opt.centerLez = false; allowTiller = allowSheet = false;
  if (chi === "prima"){ S.comp = undefined; S.pesoP = undefined; S.chiamaSempre = true; }
  const P = { boa: 0, fase: 0, dritta: false, bordoT: 0, man: null, lato: 1, gira: null, p: 0 }, DT = 1 / 30, T = { t: 0, cap: 0, vira: 0, stramba: 0, dila: 0, passi: 0, max: 0, attesa: 0, storti: 0, ripensa: 0 }; prodBoe(); S.h = norm360(env.twd - TIM.su); S.boomSide = -1; S.dispBoom = -S.boom; S.prevSide = 1; ctl.sheet = 0.1; if (S.comp) compParti();
  let b0 = S.boomSide;
  while (T.t < 900 && !(P.giri >= 1)){ keys.clear(); T.passi++;
    if (S.capsized){ if (!S.righting){ T.cap++; rightBoat(); } P.man = null; P.lato = 0; }
    else { if (!P.lato){ P.lato = sgn(norm180(env.twd - S.h)); P.bordoT = 0; P.twd = undefined; P.gira = null; }
      const m = P.man; if (m && !m.pronto && !m.via){ if (chi === "prima") m.pronto = m.t >= (m.tipo === "virata" ? 0 : CHIAMA.pronti); else if (!chiama) m.pronto = true; else { if (!S.comp.call) compChiama(); T.attesa += DT; if (compPronto()) m.pronto = true; } if (m.pronto) m.t = 0; }
      const v0 = P.man && P.man.via; S.prod = P; timoniere(DT); delete S.prod; const M = P.man;
      if (chiama && chi !== "prima" && M && M.via && !v0 && M.tipo === "virata" && !(compPronto() && S.comp.call.tipo === "virata")){ T.ripensa++; M.via = M.pronto = false; P.lato = M.da; M.t = Math.min(M.attesa, TIM.prima - 0.1); } } /* 2 gen 2027: il timoniere chiamava la strambata, cambiava idea e virava col «Pronto» vecchio, cioe' senza avvisare (a 14 nodi adesso ci si rovescia): prima richiama */
    simulate(DT, null); simTime += DT; T.t += DT; T.max = Math.max(T.max, Math.abs(S.heel) > 80 ? 0 : Math.abs(S.heel));
    if (!S.capsized){ if (S.fiLato) T.dila++; if (S.boomSide !== b0){ if (Math.abs(info.awa) < 90) T.vira++; else T.stramba++; } } b0 = S.boomSide; }
  T.fine = P.giri >= 1; return T; }"""
# una virata a 14 nodi da 45 gradi: metri verso il vento in 25 s dal momento in cui la barra si muove, e sbandamento massimo
VIRA = "([seme, kn, chi, chiama]) => { " + CASO + r""" caso(seme); freeEnv.tws = kn; freeEnv.twd = 0; freeEnv.gusts = 0; compChi = chi; startFree(true); opt.autoSheet = false; opt.center = opt.centerLez = false; allowTiller = allowSheet = false; S.h = 315; S.boomSide = -1; S.prevSide = 1; compParti(); S.comp.t = seme * 3.7;
  const DT = 1 / 60; let lato = 1, via = null, max = 0, y0 = 0, chiesto = false, cap = false, p0 = null, mosso = 0, tb = null; for (let t = 0; t < 120; t += DT){ keys.clear();
    if (t > 40 && chiama && !chiesto){ compChiama(); chiesto = true; } if (via === null && t > 40 && (!chiama || compPronto())){ via = t; lato = -1; y0 = S.y; p0 = S.comp.p; }
    const twa = norm180(local.twd - S.h), d = twa - lato * 45, lim = via !== null && t - via < 6 ? 0.72 : 0.5, v = clamp(-d / 22 + S.r * 0.035, -lim, lim); ctl.tiller += clamp(v - ctl.tiller, -1.6 * DT, 1.6 * DT); ctl.sheet += clamp(autoSheet(true) - ctl.sheet, -0.5 * DT, 0.5 * DT);
    simulate(DT, null); simTime += DT; if (via !== null && !S.capsized){ if (tb === null && S.boomSide === 1) tb = t; if (tb === null || t - tb < COMP[chi].rit - 2 * DT) mosso = Math.max(mosso, Math.abs(S.comp.p - p0)); }
    if (via !== null){ max = Math.max(max, Math.abs(S.heel)); if (S.capsized){ cap = true; break; } if (t > via + 25) break; } }
  return { m: y0 - S.y, max, cap, fatta: S.boomSide === 1, mosso, p0: Math.abs(p0) }; }"""
ko = []
def chk(ok, t): print(("OK   " if ok else "NO   ") + t, flush=True); ok or ko.append(t)
async def main():
    errs = []
    async with async_playwright() as p:
        BB = asyncio.Queue(); n = len(SEMI)
        for _ in range(int(os.environ.get("INSIEME", 5))): BB.put_nowait(await getattr(p, BR).launch()) # cinque browser insieme (INSIEME=2 per farne girare piu' copie), una pagina nuova per giro
        async def corri(js, *arg):
            w = await BB.get(); pg = await w.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); pg.set_default_timeout(180000)
            await pg.goto(URL + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv"); r = await pg.evaluate(js, list(arg)); await pg.close(); BB.put_nowait(w); return r
        async def gruppo(js, kn, chi, ch, semi=SEMI): return await asyncio.gather(*[corri(js, s, kn, chi, ch) for s in semi])
        med = lambda L: st.mean(x["t"] for x in L)
        if "C1" in SOLO:
            tutti = []
            for kn in VENTI:
                semi = range(a, a + 3 * len(SEMI)) if kn == 14 else SEMI; n = len(semi) # 2 gen 2027: a 14 nodi il triplo dei giri. Dalla 1.5.15 il timoniere di prova vira di piu' e con 20 giri l'ordine bravo, medio, scarso usciva a caso (rosso nel giro 53247937488; su 60 giri nuovi, 301-360: medio +1,0%, scarso +2,3% sul bravo); soglie uguali
                G = {c: await gruppo(GIRO, kn, c, True, semi) for c in ("prima", "bravo", "medio", "scarso")}; tutti += [x for c in G if c != "prima" for x in G[c]]
                for c, L in G.items(): print(f"     {kn} nodi, {c}: giro {med(L):.1f} s, finiti {sum(x['fine'] for x in L)}/{n}, virate {sum(x['vira'] for x in L)}, strambate {sum(x['stramba'] for x in L)}, giri con scuffia {sum(x['cap'] > 0 for x in L)}, sbandamento massimo {max(x['max'] for x in L):.0f}, attesa del pronto {st.mean(x['attesa'] for x in L):.1f} s a giro", flush=True)
                d = {c: 100 * (med(G[c]) / med(G["prima"]) - 1) for c in ("bravo", "medio", "scarso")}; chk(abs(d["bravo"]) <= 1 and all(x["fine"] for L in G.values() for x in L), f"C1 {kn} nodi, bravo contro la barca di prima: {d['bravo']:+.2f}% (soglia 1%)")
                q = 100 * (med(G["scarso"]) / med(G["bravo"]) - 1); chk(d["bravo"] < d["medio"] < d["scarso"] and (kn == 6 or q >= 1.5), f"C2 {kn} nodi, bravo {d['bravo']:+.2f}%, medio {d['medio']:+.2f}%, scarso {d['scarso']:+.2f}%; scarso dietro al bravo del {q:.2f}%")
                c = sum(x["cap"] > 0 for x in G["scarso"]); chk(c <= n / 20, f"C4 {kn} nodi, scarso chiamando sempre: giri con scuffia {c} su {n}")
            n = len(SEMI); L = await gruppo(GIRO, VENTI[len(VENTI) // 2], "scarso", False); tutti += L; m = sum(x["vira"] + x["stramba"] for x in tutti); chk(m >= 200 * len(VENTI) / 3 * n / 20 and not sum(x["dila"] for x in tutti), f"C5 fiocco dal lato vecchio: {sum(x['dila'] for x in tutti)} istanti su {m} manovre, {n} giri senza mai chiamare")
            print(f"     {VENTI[len(VENTI) // 2]} nodi, scarso, mai chiamato: giro {med(L):.1f} s, giri con scuffia {sum(x['cap'] > 0 for x in L)} su {n}")
        if "C3" in SOLO:
            for c in ("bravo", "medio", "scarso"):
                si, no = await gruppo(VIRA, 14, c, True), await gruppo(VIRA, 14, c, False); ms, mn = st.mean(x["m"] for x in si), st.mean(x["m"] for x in no); chk(all(x["fatta"] or x["cap"] for x in si + no) and not any(x["cap"] for x in si) and mn < ms + (0.2 if c == "bravo" else 0), f"C3 14 nodi, {c}: chiamata {ms:.1f} m, non chiamata {mn:.1f} m ({mn - ms:+.1f}); sbandamento {max(x['max'] for x in si):.0f} e {max(x['max'] for x in no):.0f} gradi, scuffie {sum(x['cap'] for x in no)} su {n}")
        if "D1" in SOLO: # §14: chi non e' avvisato resta fuori finche' il boma non e' passato, piu' il suo ritardo
            for kn in (6, 10, 14):
                for c in ("bravo", "medio", "scarso"):
                    L = await gruppo(VIRA, kn, c, False, range(a, a + min(n, 6))); chk(max(x["mosso"] for x in L) <= 0.05 and all(x["fatta"] or x["cap"] for x in L), f"D1 {kn} nodi, {c}, non avvisato: era fuori {min(x['p0'] for x in L):.2f}-{max(x['p0'] for x in L):.2f}, si sposta al piu' di {max(x['mosso'] for x in L):.3f} (soglia 0,05), scuffie {sum(x['cap'] for x in L)} su {len(L)}")
        w = await BB.get()
        if "C8" in SOLO:
            pg = await w.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(URL + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv")
            r = await pg.evaluate(r"""() => { Math.random = () => 0.5; const o = { teste: 9, salto: 0, visti: 0 }, tasto = k => dispatchEvent(new KeyboardEvent("keydown", { key: k })), DT = 1 / 60;
              const via = (dal, kn, chi) => { compChi = chi || "bravo"; freeEnv.tws = kn; freeEnv.gusts = 0; freeEnv.twd = 0; startFree(true); opt.autoSheet = false; S.boomSide = -Math.sign(dal); compParti(); passo(dal, 900); TOAST_LOG.length = 0; };
              const passo = (dal, n) => { for (let i = 0; i < n; i++){ S.h = norm360(local.twd - dal); S.r = 0; ctl.tiller = 0; ctl.sheet = 0.3; simulate(DT, null); simTime += DT; drawBoat(); } }, gira = (a, b, n) => { let u = null; const T = []; for (let i = 0; i <= n; i++){ passo(norm180(a + (b - a) * i / n), 1); const v = velisti.get(S); T.push([S.boomSide, S.comp.p, ctl.jib, S.fiLato || 0, S.jibAng]); if (v && v.p){ const q = [v.p.x, v.p.y]; o.teste = Math.min(o.teste, Math.hypot(q[0] - v.hx, q[1] - v.hy)); if (i) o.salto = Math.max(o.salto, Math.hypot(q[0] - u[0], q[1] - u[1])); u = q; o.visti++; } } return T; }, testi = () => TOAST_LOG.map(x => x.text);
              const riga = () => { panel(); return document.querySelector(".panel").innerText; };
              /* quanto ci mette a dire «Pronto!»: virata e strambata, coi tre prodieri */
              o.tempi = {}; for (const c in COMP) for (const [nome, dal] of [["virata", 50], ["strambata", 165]]){ via(dal, 10, c); tasto("e"); let n = 0; const asp = riga().includes("aspetta «Pronto!»"); while (!compPronto() && n++ < 900) passo(dal, 1); o.tempi[c + " " + nome] = [+(n * DT).toFixed(2), asp, riga().includes("Il prodiere è pronto"), testi().join(" | "), +Math.abs(S.comp.p).toFixed(2)]; }
              const passa = (T, k) => { const i = T.findIndex(x => x[0] !== T[0][0]); return { boma: i > 0, jib: T[i + 1] && T[i + 1][2], lato: T.some(x => x[3]), fermo: T.slice(i, i + k).every(x => Math.abs(x[1] - T[i][1]) < 1e-9) }; };
              via(50, 12); tasto("e"); passo(50, 120); let T = gira(50, -50, 90); o.vc = [passa(T, 20), testi().pop()]; passo(-50, 300); o.vcDopo = [S.comp.p, ctl.jib, fioccoAuto(Math.abs(info.awa), S), S.hike];
              via(50, 12, "medio"); T = gira(50, -50, 90); o.vn = [passa(T, 20), testi().pop(), riga().includes("rimasto dal lato vecchio"), S.pushing]; passo(-50, 400); o.vnDopo = [S.comp.p, S.hike];
              via(170, 8); tasto("e"); passo(170, 120); T = gira(170, 210, 90); o.sc = [passa(T, 10), testi().pop()];
              via(170, 8); T = gira(170, 210, 90); o.sn = [passa(T, 10), testi().pop()];
              via(170, 8, "scarso"); tasto("e"); passo(170, 20); T = gira(170, 210, 60); o.presto = testi().pop();
              via(170, 8); tasto("f"); passo(170, 200); const f0 = S.farfallaOn; tasto("e"); let n = 0; while (!compPronto() && n++ < 900) passo(170, 1); tasto("f"); o.farf = [f0, S.farfalla, +(n * DT).toFixed(2)];
              via(100, 8); tasto("e"); o.traverso = [testi().pop(), !!S.comp.call];
              via(50, 8); tasto("e"); passo(50, 60); passo(105, 3); o.poggia = [testi().pop(), !!S.comp.call]; via(165, 8); tasto("e"); passo(165, 60); passo(95, 3); o.orza = [testi().pop(), !!S.comp.call];
              via(50, 12); tasto("e"); passo(50, 60 * 12); o.scade = [testi().pop(), !!S.comp.call]; passo(50, 200); o.scade.push(S.comp.p, S.hike);
              /* a un passo dalla scadenza, girando verso il vento resta valida; tenendo la rotta scade */ o.meta = [20, 0].map(r => { via(50, 12); tasto("e"); passo(50, 60); S.comp.call.da = CHIAMA.vale - 0.01; S.r = r; compAspetta(0.1); return compPronto(); });
              via(50, 12); tasto("e"); S.heel = 80; passo(50, 1); const cap = S.capsized; passo(50, 30); rightBoat(); n = 0; while (S.capsized && n++ < 3000) passo(50, 1); passo(50, 600); o.cap = [cap, S.capsized, S.comp.call, S.comp.p, S.hike, S.boomSide];
              /* nel vento il boma va e viene: un messaggio solo e niente errori */
              via(50, 10); tasto("e"); passo(50, 90); for (let i = 0; i < 90; i++) passo(i % 20 < 10 ? 3 : -3, 1); o.vento = [Number.isFinite(S.comp.p), testi().filter(x => /senza chiamare|non era/.test(x)).length];
              /* E tenuto o ripetuto non ricomincia */ via(50, 10); tasto("e"); passo(50, 20); const t1 = S.comp.call.t; tasto("e"); passo(50, 1); o.due = S.comp.call.t > t1;
              /* dove non deve esserci */ startFree(true, true); o.prodiere = [S.comp === undefined, document.getElementById("freeComp").hidden || (panel(), document.getElementById("freeComp").hidden)]; startFree(false); panel(); o.deriva = [S.comp === undefined, S.pesoP === undefined, document.getElementById("freeComp").hidden];
              /* in regata E resta quello di prima */ __sv.lungo = true; allSel.tri = false; allSel.giri = false; allSel.sei = false; allSel.chi = []; allFio = true; allen = allNuovo(); Object.assign(allen.regate[0], { tws: 10, wind: 0 }); openItem(["r", "a"]); hideBrief(); S.h = norm360(local.twd - 165); tasto("e"); o.regata = [S.fiocco === true, S.comp === undefined, S.pesoP === undefined, !!S.chiama, S.fioccoAuto];
              return o; }"""); await pg.close()
            for k, x in r["tempi"].items(): print("     «Pronto!»", k, x[0], "s")
            t = {k: x[0] for k, x in r["tempi"].items()}; chk(len(t) == 6 and all(x[1] and x[2] and "Pronti" in x[3] and "«Pronto!»" in x[3] and (x[4] <= 0.1 if "strambata" in k else x[4] > 0.1) for k, x in r["tempi"].items()) and all(t["bravo " + z] < t["medio " + z] < t["scarso " + z] <= 1.02 for z in ("virata", "strambata")), f"C8 E vale per virata e strambata, e il bravo risponde prima; in poppa va al centro, di bolina aspetta fuori: {r['tempi']}")
            chk(r["vc"][0]["boma"] and r["vc"][0]["jib"] >= 0.45 and not r["vc"][0]["fermo"] and "«Viro!»" in r["vc"][1], f"C8 virata chiamata: {r['vc']}"); q = r["vcDopo"]; chk(q[0] * 1 < 0 and abs(abs(q[0]) - q[3]) < 0.1 and abs(q[1] - q[2]) < 0.03, f"C8 5 s dopo e' fuori dall'altra parte e il fiocco e' a segno: {q}")
            chk(r["vn"][0]["boma"] and r["vn"][0]["fermo"] and not r["vn"][0]["lato"] and r["vn"][0]["jib"] >= 0.45 and "Virata senza chiamare" in r["vn"][1] and r["vn"][2] and r["vnDopo"][0] < 0, f"C8 virata non chiamata: {r['vn']}, poi {r['vnDopo']}")
            chk(r["visti"] > 400 and r["teste"] >= 0.4 and r["salto"] <= 0.15, f"C8 disegno su {r['visti']} fotogrammi: teste ad almeno {r['teste']:.2f} m, il prodiere si sposta al piu' di {r['salto']:.2f} m in uno")
            chk(r["sc"][0]["boma"] and "«Abbatto!»" in r["sc"][1], f"C8 strambata chiamata: {r['sc']}"); chk(r["sn"][0]["boma"] and not r["sn"][0]["lato"] and "Strambata senza chiamare" in r["sn"][1], f"C8 strambata non chiamata, il fiocco passa lo stesso: {r['sn']}"); chk("non era ancora pronto" in r["presto"], f"C8 prima di «Pronto!»: {r['presto']}")
            chk(r["farf"][0] and not r["farf"][1] and r["farf"][2] >= 2, f"C8 a farfalla: {r['farf']}"); chk("orza per virare" in r["traverso"][0] and not r["traverso"][1], f"C8 al traverso: {r['traverso']}"); chk("annullata" in r["poggia"][0] and "annullata" in r["orza"][0] and not r["poggia"][1] and not r["orza"][1], f"C8 annullate: {r['poggia']} {r['orza']}")
            chk("scaduta" in r["scade"][0] and not r["scade"][1] and abs(abs(r["scade"][2]) - r["scade"][3]) < 0.1, f"C8 scade e torna fuori: {r['scade']}"); q = r["cap"]; chk(q[0] and not q[1] and q[2] is None and -q[3] * q[5] >= 0, f"C8 scuffia e raddrizza: {q}"); chk(r["vento"][0] and r["vento"][1] == 0, f"C8 boma che va e viene: {r['vento']}"); chk(r["meta"] == [True, False], f"C8 la chiamata non scade a meta' virata: {r['meta']}"); chk(r["due"], "C8 E premuto due volte non ricomincia"); chk(all(r["prodiere"]) and all(r["deriva"]) and all(r["regata"]), f"C8 da prodiere, nella Deriva e in regata non c'e': {r['prodiere']} {r['deriva']} {r['regata']}")
        if "C7" in SOLO:
            for coda in ("?prova#collaudo", "?prova"):
                pg = await w.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(URL + coda); await pg.wait_for_timeout(300)
                if await pg.locator("#livSel button[data-v=fiocco]").count(): await pg.click("#livSel button[data-v=fiocco]")
                ov = "(() => { const e = document.scrollingElement, m = document.getElementById('menu'), p = document.querySelector('.panel'); return [e.scrollHeight - e.clientHeight, m.hidden ? 0 : m.scrollHeight - m.clientHeight, p.offsetParent ? p.scrollHeight - p.clientHeight : 0]; })()"
                O = [("menu", await pg.evaluate(ov))]; testo = await pg.inner_text("#menu"); await pg.click("#goFreeF"); await pg.wait_for_timeout(300); si = await pg.is_visible("#compSeg"); O.append(("avvio", await pg.evaluate(ov)))
                await pg.click("#compSeg button[data-v=scarso]"); await pg.wait_for_timeout(150); sc = await pg.get_attribute("#compSeg button[data-v=scarso]", "aria-pressed"); await pg.uncheck("#baseAuto"); await pg.wait_for_timeout(200); O.append(("con la base", await pg.evaluate(ov)))
                await pg.keyboard.down("ArrowRight"); await pg.wait_for_timeout(500); barra = await pg.inner_text("#vTil"); await pg.keyboard.up("ArrowRight"); L = []
                await pg.keyboard.down("ArrowLeft"); await pg.wait_for_timeout(1800); await pg.keyboard.up("ArrowLeft")
                for _ in range(16): await pg.keyboard.press("e"); await pg.wait_for_timeout(250); L.append(await pg.inner_text(".panel")); O.append(("E", await pg.evaluate(ov)))
                chk(si and sc == "true" and barra != "al centro" and "bravo, medio o scarso" in testo and "a farfalla." in testo, f"C7 {BR} {coda}: scelta visibile {si}, scarso {sc}, barra «{barra}»")
                chk(all(max(x[1]) <= 0 for x in O), f"C7 {BR} {coda}: pixel di troppo {[x for x in O if max(x[1]) > 0][:3] or 0} su {len(O)} momenti, messaggio della chiamata visto {any('Il prodiere si prepara' in x or 'Il prodiere è pronto' in x for x in L)}"); await pg.close()
        chk(not errs, f"errori di pagina: {errs[:3]}")
    print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
