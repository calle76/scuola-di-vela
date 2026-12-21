# L'allenamento (1.3.51, voce 36, docs/PROPOSTA-ALLENAMENTO.md). Criteri e soglie della proposta (16 nov); per A3 ci sono i collaudi di non regressione.
#  A1 è davvero una regata del torneo: stesso seme, formato e rivali, la regata d'allenamento e quella del torneo corrispondente danno arrivi, penalità, giri e posizioni finali identici
#     (al bit, cm), 8 combinazioni (percorso x penalità x barche) x 5 semi; pagina nuova per regata; anche un controllo del metro: con un seme diverso le due regate sono diverse.
#     Il torneo di confronto ha 5 regate e regate già corse finte, perché la regata non sia l'ultima (marcatura, 1.3.50) e percorso e penalità siano quelli voluti.
#     Come per collaudo_storico_rivali R3, in Firefox due pagine con lo stesso codice non sono identiche: lì il confronto è solo riportato, insieme a torneo contro torneo
#  A2 ogni scelta funziona: 16 combinazioni cliccate nel riquadro, col pilota: partono e finiscono, 0 errori; il formato della regata è quello scelto
#  A4 non salva quello che non deve: dopo un allenamento finito, con un torneo e una stagione in corso nel salvataggio, cambiano solo done.ra e il record della sua combinazione;
#     con una penalità sul punteggio o la squalifica il record non cambia; lasciato a metà non cambia niente
#  A5 riquadro e menu di Deriva a 1360x650 e 1360x768 senza eccesso, pagina senza #collaudo, 0 errori; nel menu niente regate dei salti e dei giri; Ricomincia e Cambia vento ci sono
#  A6 (1.3.54) la registrazione scrive il livello vero: avversari= della regata in corso, non quello del menu: allenamento, torneo e regata della Scuola x i due livelli (nella Scuola è quello del menu), coi due livelli del menu
#  A8 (1.4.42, voce 186, docs/PROPOSTA-ALLENAMENTO-MISTI.md) rivali misti, come gioca chi gioca (nessun livello forzato): M3 1000 allenamenti nuovi, esperti fra il 47 e il 53%,
#     con 3 e 5 rivali visti tutti i casi da 0 a n esperti (dalla 1.4.44, voce 196: N3 con 5 rivali sempre 2-3 esperti, con 3 sempre 1-2; N4 scelte a mano); M4 20 regate aperte: livello di ogni barca uguale a quello del rivale, scritto nella registrazione, «avversari=misti»;
#     il pulsante del livello non c'è e la riga degli avversari dice chi è esperto. Dalla 1.4.42 A1, A2, A6, A7 forzano un livello uguale per tutti con __sv.misti
#  A7 (1.3.55, voce 83) scegliere i rivali: S1 40 scelte a caso in acqua (nomi, numero, tratti), S3 16 regate col pilota, S4 cosa si salva, S5 riquadri a 1360x650 e 768 con mouse e tastiera, S6 vento e passaggio da 6 a 4
# Uso: python tests/collaudo_allenamento.py   (BROWSER=firefox per Firefox; --lungo: A2 con le regate lunghe, come chi gioca; A1 A2 A4 A5 A6 A7: solo quelle parti)
import asyncio, json, os, pathlib, sys
import metro
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = (ROOT / "index.html").as_uri()
BR = os.environ.get("BROWSER", "chromium")
SOLO = [a for a in sys.argv[1:] if a in ("A1", "A2", "A4", "A5", "A6", "A7", "A8")]   # solo queste parti
LUNGO = "--lungo" in sys.argv
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
fail, casi = [], {}
def chk(parte, ok, testo):
    casi[parte] = casi.get(parte, 0) + 1
    print(("ok      " if ok else "FALLITO ") + testo, flush=True)
    if not ok: fail.append(testo)
async def pagina(b, url=BASE + "#collaudo", h=650):
    ctx = await b.new_context(viewport={"width": 1360, "height": h}); await ctx.add_init_script(SEME)
    pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
    await pg.goto(url); await pg.wait_for_timeout(300); return ctx, pg, errs
# una regata intera col pilota, anche dopo il mio arrivo finché ci sono barche in acqua; stessa apertura (stesso seme subito prima di startRace) per allenamento e torneo
CORRI = """([tri, giri, sei, seme, come]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.store = 'scuolaVelaSim.v1'; __seed(seme); allSel.tri = tri; allSel.giri = giri; allSel.sei = sei; allSel.esp = seme % 2 === 0; sv.misti = allSel.esp ? 'esperti' : 'principianti'; /* 1.4.42 (voce 186): il livello uguale per tutti si forza da qui */
  const T = allNuovo(); Object.assign(T.regate[0], { tri, giri });
  if (come === "torneo"){ const g = T.regate[0], k = (tri ? 1 : 0) + (giri ? 2 : 0), n = T.av.length + 1;
    delete T.all; T.n = 5; T.regate = [0, 1, 2, 3, 4].map(() => ({ wind: g.wind, tws: g.tws })); T.ris = Array.from({ length: k }, () => Array.from({ length: n }, (_, i) => ({ fin: 200 + i, pp: 0 })));
    if (torTri(k, T) !== tri || torGiri(T, k) !== giri) return null; tor = progress.torneo = T; }
  else allen = T;
  __seed(seme * 7 + 1); openItem(["r", come === "torneo" ? "t" : "a"]);
  const R = sv.R, me = R.boats[0]; if (R.marca) return null;
  const w0 = sv.windAt(0, 0), q = v => Math.round(v * 1000) / 1000;   /* 8 dic 2026 (voce 169 B): le impostazioni all'apertura, deterministiche anche in Firefox */
  const imp = JSON.stringify({ t0: q(R.t), tri: !!R.tri, up: R.up, giri: !!R.giri, twd: q(w0.twd), tws: q(w0.tws), barche: R.boats.map(b => [b.name, b.char || "", q(b.S.x), q(b.S.y), q(b.S.h)]) });
  let n = 0; while (R.boats.some(b => b.fin === null && !b.dnf) && n++ < 60 * 1500){ if (me.fin === null) sv.pilota(dt); sv.run(dt, 1); }
  return { firma: R.boats.map(b => [b.fin, b.pp || 0, b.pen || 0, !!b.dnf, !!b.dsq, b.me ? R.need : b.gFatti || 0, Math.round(b.S.x * 100), Math.round(b.S.y * 100)].join(",")).join("|"),
    imp, arrivate: R.boats.filter(b => b.fin !== null).length, n: R.boats.length, pen: R.boats.reduce((a, b) => a + (b.pp || 0) + (b.gFatti || 0), 0) }; }"""
async def corsa(b, *a):
    ctx, pg, errs = await pagina(b); r = await pg.evaluate(CORRI, list(a)); await ctx.close(); return r, errs
# scelte a caso dal riquadro, coi clic; naz: solo nazionali
SCEGLI = """([seme, sei, esp, quanti, naz]) => { __seed(seme); Object.assign(allSel, { tri: seme % 2 === 0, giri: seme % 3 === 0, sei, esp, chi: [] }); __sv.misti = esp ? 'esperti' : 'principianti'; allApri(); const vento0 = JSON.stringify(allen.regate), sorte = allen.av.map(a => a.nome);
  document.getElementById("allScegli").click(); const pool = (naz ? RIVALI_NAZIONALE : [...RIVALI_ZONALE, ...RIVALI_NAZIONALE]).map(x => x[0]), chi = [];
  while (chi.length < quanti){ const x = pool.splice(Math.floor(Math.random() * pool.length), 1)[0]; chi.push(x); document.querySelector(`[data-chi="${x}"]`).click(); }
  const bloccati = document.querySelectorAll("[data-chi]:disabled").length; document.getElementById("allFatto").click();
  return { chi, sorte, bloccati, vento: JSON.stringify(allen.regate) === vento0, testo: document.getElementById("torBody").textContent }; }"""
async def a7(b):
    # S1
    ok = misti = 0; note = []
    ctx, pg, errs = await pagina(b); await pg.evaluate("() => { __sv.fast(0); __sv.store = 'scuolaVelaSim.v1'; __sv.skipBrief = true; }")
    for k in range(40):
        sei, esp = k % 2 == 1, k % 4 >= 2; quanti = 1 + k // 4 % (5 if sei else 3)
        q = await pg.evaluate(SCEGLI, [8301 + k, sei, esp, quanti, False])
        r = await pg.evaluate("""() => { document.getElementById("allGo").click(); const B = R.boats.filter(b => !b.me), o = { nomi: B.map(b => b.name), tr: B.every((b, i) => JSON.stringify(b.ai.tr) === JSON.stringify(progress.rivali[b.name].tr)), liv: R.liv }; showMenu(); return o; }""")
        n = 5 if sei else 3
        bene = r["nomi"][:quanti] == q["chi"] and len(set(r["nomi"])) == len(r["nomi"]) == n and r["tr"] and r["liv"] == ("esperti" if esp else "principianti") and all(x in q["sorte"] for x in r["nomi"][quanti:]) and q["vento"] and q["bloccati"] == (20 - n if quanti == n else 0)
        ok += bene; misti += 0 < quanti < n
        if not bene: note.append((k, q, r))
    chk("A7", ok == 40 and misti >= 10 and not errs, f"A7 S1 in acqua i rivali scelti, tratti, numero, vento e limite giusti: {ok} su 40 (scelta parziale {misti}); errori {errs[:1]}; note {note[:1]}")
    # S6
    r = await pg.evaluate("""() => { Object.assign(allSel, { sei: true, chi: RIVALI_NAZIONALE.slice(0, 5).map(x => x[0]) }); allApri(); const a = allen.av.map(x => x.nome); document.querySelector('[data-all2="n"][data-v="4"]').click(); /* 1.4.64: la riga delle barche */ const b = allen.av.map(x => x.nome);
      document.getElementById("allScegli").click(); const c = document.getElementById("allConta").textContent; document.querySelector(`[data-chi="${b[0]}"]`).click(); const d = allen.av.map(x => x.nome), chi = allSel.chi.slice(); document.getElementById("allSorte").click();
      return { a, b, c, d, chi, e: allen.av.map(x => x.nome).join() === allen.sorte.map(x => x.nome).join(), n: allSel.chi.length }; }""")
    chk("A7", r["b"] == r["a"][:3] and r["c"] == "3 di 3" and r["chi"] == r["b"][1:] and r["d"][:2] == r["chi"] and r["b"][0] not in r["d"] and r["e"] and r["n"] == 0, f"A7 S6 da 6 a 4 restano i primi tre, togliere e «Tutti a sorte»: {r}")
    await ctx.close()
    # S3
    ok = fin = 0; note = []
    for k in range(16):
        naz = k % 4 == 3; sei = k % 2 == 1 if not naz else k % 8 == 7; esp = naz or k % 4 == 2; quanti = (5 if sei else 3) if naz else 1 + k % (5 if sei else 3)
        ctx, pg, errs = await pagina(b); await pg.evaluate("l => { __sv.fast(0); __sv.store = 'scuolaVelaSim.v1'; __sv.skipBrief = true; __sv.lungo = l; }", LUNGO)
        r = await pg.evaluate("a => { const q = (" + SCEGLI + """)(a); document.getElementById("allGo").click(); const sv = __sv, me = sv.R.boats[0], dt = 1 / 60; let n = 0;
          while (me.fin === null && !me.dnf && n++ < 60 * 1500){ sv.pilota(dt); sv.run(dt, 1); }
          return { chi: q.chi, nomi: sv.R.boats.slice(1).map(x => x.name), fin: me.fin, dnf: !!me.dnf, ris: document.getElementById("rDoneText").textContent }; }""", [8401 + k, sei, esp, quanti, naz])
        bene = r["nomi"][:quanti] == r["chi"] and (r["fin"] is not None or r["dnf"]) and bool(r["ris"]) and "undefined" not in r["ris"] and not errs; ok += bene; fin += r["fin"] is not None
        if not bene: note.append((k, r, errs[:1]))
        await ctx.close()
    chk("A7", ok == 16, f"A7 S3 regate partite e finite coi rivali scelti, 0 errori: {ok} su 16 (arrivato {fin}); note {note[:1]}")
    # S4
    # 8 dic 2026 (1.4.16): dalla 1.4.15 (voce 167 A) il rivale nuovo si salva coi tratti e col carattere (`car`); il criterio diceva «solo tratti» ed era rosso dalla 1.4.15 (trovato nel giro completo della 1.4.16)
    ctx, pg, errs = await pagina(b)
    r = await pg.evaluate("() => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.store = 'scuolaVelaSim.v1'; sv.skipBrief = true; progress.torneo = torNuovo(); progress.rivali['Sara Fontana'].st = { n: 3 }; saveProgress();"
      " const foto = () => JSON.parse(localStorage.getItem(sv.store)), a = foto(), q = (" + SCEGLI + """)([8501, false, false, 2, true]); allSel.chi = [q.chi[0], "Sara Fontana", q.chi[1]]; allScelti(allen); document.getElementById("allGo").click();
      const me = sv.R.boats[0]; let n = 0; while (me.fin === null && !me.dnf && n++ < 60 * 1500){ sv.pilota(dt); sv.run(dt, 1); } const fin = me.fin, nomi = sv.R.boats.map(x => x.name), stato = { t: +sv.R.t.toFixed(1), dnf: !!me.dnf, leg: me.leg, ocs: me.ocs, gDebt: me.gDebt || 0, need: sv.R.need || 0, u: +me.S.u.toFixed(2), cont: (sv.R.contLog || []).length, pen: sv.R.penList.slice(-3) }; showMenu(); const z = foto(), J = JSON.stringify;
      return { fin, nomi, stato, d: [...new Set([...Object.keys(a), ...Object.keys(z)])].filter(k => J(a[k]) !== J(z[k])), vecchi: Object.keys(a.rivali).filter(k => J(a.rivali[k]) !== J(z.rivali[k])), nVecchi: Object.keys(a.rivali).length, nuovi: Object.keys(z.rivali).filter(k => !a.rivali[k]).map(k => [k, Object.keys(z.rivali[k]).join()]) }; }""")
    # 30 nov 2026 (1.3.91, voce 108): col seme 8501 in Firefox il pilota resta fuori dalla finestra d'arrivo dopo due contatti; S4 guarda cosa si salva, quindi
    # vale anche la regata chiusa dalla finestra (dichiarato), e allora il record («best») non deve cambiare
    finita = r["fin"] is not None or (r["stato"]["dnf"] and "best" not in r["d"])
    chk("A7", finita and "Sara Fontana" in r["nomi"] and set(r["d"]) <= {"done", "best", "rivali"} and r["vecchi"] == [] and r["nVecchi"] == 10 and len(r["nuovi"]) == 10 and all(x[1] in ("tr", "tr,car", "car,tr") for x in r["nuovi"]) and not errs,
        f"A7 S4 arrivato {r['fin']} (stato {r['stato']}), in acqua {r['nomi']}; cambiati {r['d']}; rivali già nati cambiati {r['vecchi']} su {r['nVecchi']}, nuovi {len(r['nuovi'])} (solo tratti e carattere {all(x[1] in ('tr', 'tr,car', 'car,tr') for x in r['nuovi'])}: {sorted(set(x[1] for x in r['nuovi']))}); errori {errs[:1]}")
    await ctx.close()
    # S5, pagina di chi gioca, caso peggiore: i cinque nomi più lunghi
    DLG = "() => { const d = document.getElementById('torDlg'), q = d.getBoundingClientRect(), t = [...d.querySelectorAll('button')].filter(x => x.scrollWidth > x.clientWidth + 1).length; return [d.scrollHeight - d.clientHeight, d.scrollWidth - d.clientWidth, Math.max(0, q.bottom - innerHeight), Math.max(0, -q.top), Math.max(0, ...[...d.querySelectorAll('.qz')].map(x => x.scrollHeight - x.clientHeight)), t]; }"
    for h in (650, 768):
        ctx = await b.new_context(viewport={"width": 1360, "height": h}); pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
        await pg.goto(BASE); await pg.evaluate("() => { localStorage.clear(); localStorage.setItem('scuolaVelaModo', 'libero'); localStorage.setItem('scuolaVelaLivello', 'deriva'); }"); await pg.reload(); await pg.wait_for_timeout(400); await pg.evaluate("document.fonts.ready")
        await pg.click("#goAll"); await pg.click("[data-all2='n'][data-v='6']"); await pg.click("#allScegli"); await pg.wait_for_timeout(150); e0 = await pg.evaluate(DLG)
        lunghi = await pg.evaluate("() => [...RIVALI_ZONALE, ...RIVALI_NAZIONALE].map(x => x[0]).sort((a, b) => b.length - a.length).slice(0, 5)")
        for x in lunghi[:4]: await pg.click(f"[data-chi='{x}']")
        await pg.focus(f"[data-chi='{lunghi[4]}']"); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(150)   # l'ultimo con la tastiera
        e1 = await pg.evaluate(DLG); st = await pg.evaluate("() => [document.getElementById('allConta').textContent, document.querySelectorAll('[data-chi]:disabled').length, document.activeElement.dataset.chi]")
        (ROOT / "tests/output").mkdir(exist_ok=True); await pg.screenshot(path=str(ROOT / f"tests/output/allenamento_scegli_{h}_{BR}.png"))
        await pg.click("#allFatto"); await pg.wait_for_timeout(150); e2 = await pg.evaluate(DLG); scr = await pg.inner_text("#torBody"); await pg.screenshot(path=str(ROOT / f"tests/output/allenamento_scelti_{h}_{BR}.png"))
        await pg.click("#torRivali"); await pg.wait_for_timeout(150); e3 = await pg.evaluate(DLG); await pg.click("#torIndietro"); await pg.click("#allGo"); await pg.wait_for_timeout(600)
        nomi = await pg.evaluate("() => R.boats.filter(b => !b.me).map(b => b.name)")
        chk("A7", max(e0 + e1 + e2 + e3) <= 0 and st == ["5 di 5", 15, lunghi[4]] and nomi == lunghi and "scelti da te" in scr and not errs, f"A7 S5 1360x{h}: eccessi elenco {e0} e {e1}, riquadro {e2}, schede {e3}; {st}; in regata {nomi == lunghi}; errori {errs[:1]}")
        await ctx.close()
async def main():
    async with async_playwright() as p:
        b = await getattr(p, BR).launch()
        # ---- A1 ----
        ug = tot = ug0 = diversi = arr = pen = imp = 0; note = []
        for tri in (False, True) if not SOLO or "A1" in SOLO else ():
            for giri in (False, True):
                for sei in (False, True):
                    for s in range(5101, 5106):
                        ra, e1 = await corsa(b, tri, giri, sei, s, "allenamento"); rt, e2 = await corsa(b, tri, giri, sei, s, "torneo")
                        if ra is None or rt is None or e1 or e2: note.append((tri, giri, sei, s, ra is None, rt is None, (e1 + e2)[:1])); continue
                        tot += 1; ug += ra["firma"] == rt["firma"]; arr += ra["arrivate"]; pen += ra["pen"]; imp += ra["imp"] == rt["imp"]
                        if ra["firma"] != rt["firma"]: note.append((tri, giri, sei, s))
                        if s == 5101:
                            r2, _ = await corsa(b, tri, giri, sei, s, "torneo"); ug0 += r2["firma"] == rt["firma"]
                            r3, _ = await corsa(b, tri, giri, sei, s + 100, "allenamento"); diversi += r3["firma"] != ra["firma"]
        msg = f"A1 allenamento e regata del torneo identici al bit: {ug} su {tot} (barche arrivate {arr}, penalità {pen}); torneo contro torneo {ug0} su 8; note {note[:4]}"
        if not SOLO or "A1" in SOLO: chk("A1", tot == 40 and diversi == 8, f"A1 metro: regate misurate {tot} su 40, con un altro seme diverse {diversi} su 8")
        # 8 dic 2026 (voce 169 B): A1i, le impostazioni all'apertura (vento e forza sul campo, percorso, lati, giri, rivali, posizioni) identiche nei due browser;
        # in Firefox è l'unico controllo che decide (il confronto al bit lì è solo riportato: il mutante d4, vento diverso, passava inosservato)
        if not SOLO or "A1" in SOLO: chk("A1", imp == tot == 40, f"A1i impostazioni dell'allenamento e del torneo identiche: {imp} su {tot}")
        if SOLO and "A1" not in SOLO: pass
        elif BR == "chromium": chk("A1", ug == tot == 40, msg)
        else: print("RIPORTATO (firefox) " + msg, flush=True)
        # ---- A2 ----
        ok2 = 0; note = []
        for c in range(16) if not SOLO or "A2" in SOLO else ():
            tri, giri, sei, esp = [bool(c >> j & 1) for j in range(4)]
            ctx, pg, errs = await pagina(b)
            await pg.evaluate("([s, l, e]) => { __sv.fast(0); __sv.store = 'scuolaVelaSim.v1'; __sv.lungo = l; __sv.skipBrief = true; livello = 'deriva'; showMenu(); __seed(s); __sv.misti = e ? 'esperti' : 'principianti'; }", [5201 + c, LUNGO, esp])
            await pg.evaluate("document.getElementById('goAll').click()")
            for k, v in (("tri", tri), ("giri", giri), ): await pg.evaluate("([k, v]) => document.querySelector(`[data-all=\"${k}\"][data-v=\"${v}\"]`).click()", [k, int(v)])
            await pg.evaluate("v => document.querySelector(`[data-all2=\"n\"][data-v=\"${v}\"]`).click()", "6" if sei else "4")  # 1.4.64: la riga delle barche
            liv = await pg.evaluate("() => allen.liv")
            # apertura e corsa in un solo evaluate
            r = await pg.evaluate("""() => { document.getElementById("allGo").click(); const sv = __sv, R = sv.R, me = R.boats[0], dt = 1 / 60; let n = 0;
              while (me.fin === null && !me.dnf && n++ < 60 * 1500){ sv.pilota(dt); sv.run(dt, 1); }
              return { tri: R.tri, giri: R.giri, punti: R.punti, n: R.boats.length, fin: me.fin, dnf: !!me.dnf, dsq: !!me.dsq, ris: document.getElementById("rDoneText").textContent, titolo: document.getElementById("rTitle").textContent,
                bott: ["rRestart", "rWind", "rRet", "rTor"].map(i => document.getElementById(i).hidden) }; }""")
            giusto = r["tri"] == tri and r["giri"] == giri and r["punti"] != giri and r["n"] == (6 if sei else 4) and liv == ("esperti" if esp else "principianti")
            bene = giusto and (r["fin"] is not None or r["dnf"]) and bool(r["ris"]) and "undefined" not in r["ris"] and not errs and r["bott"] == [False, False, True, True]
            ok2 += bene
            if not bene or r["fin"] is None: note.append((c, r, errs[:1]))
            if c in (0, 7): print(f"        esempio {r['titolo']}: {r['ris']}", flush=True)
            await ctx.close()
        if not SOLO or "A2" in SOLO: chk("A2", ok2 == 16, f"A2 combinazioni partite e finite col formato scelto, 0 errori: {ok2} su 16{' (regate lunghe)' if LUNGO else ''}; note {note[:2]}")
        # ---- A6 ----
        ctx, pg, errs = await pagina(b)
        r6 = await pg.evaluate("""() => { const sv = __sv, out = []; sv.fast(0); sv.skipBrief = true; const L = ["principianti", "esperti"], leggi = () => /avversari=(\\w+)/.exec(sesSet())[1];
          for (const menu of L) for (const vero of L){ opt.aiLevel = menu;
            allSel.esp = vero === "esperti"; sv.misti = vero; allen = allNuovo(); openItem(["r", "a"]); out.push(["allenamento", menu, vero, leggi()]); showMenu();
            tor = progress.torneo = torNuovo(null, 3, vero); openItem(["r", "t"]); out.push(["torneo", menu, vero, leggi()]); R.torOk = true; delete progress.torneo; tor = null; showMenu();
            openItem(["r", 0]); out.push(["scuola", menu, menu, leggi()]); showMenu(); }
          opt.aiLevel = "esperti"; out.push(["menu", "esperti", "esperti", leggi()]); return out; }""")
        chk("A6", len(r6) == 13 and all(x[2] == x[3] for x in r6) and sum(x[1] != x[2] for x in r6) == 4 and not errs, f"A6 livello della registrazione giusto {sum(x[2] == x[3] for x in r6)} su {len(r6)}, di cui col menu diverso {sum(x[1] != x[2] for x in r6)}; sbagliati {[x for x in r6 if x[2] != x[3]][:3]}; errori {errs[:1]}")
        await ctx.close()
        # ---- A7 ----
        if not SOLO or "A7" in SOLO: await a7(b)
        # ---- A8 ----
        if not SOLO or "A8" in SOLO:
            ctx, pg, errs = await pagina(b)
            r8 = await pg.evaluate("""() => { const sv = __sv; sv.fast(0); sv.skipBrief = true; sv.store = 'scuolaVelaSim.v1'; __seed(8601); sv.misti = null; let esp = 0, tot = 0; const casi = { 3: new Set(), 5: new Set() }, conta = { 3: {}, 5: {} }, posto = { 3: [0, 0, 0], 5: [0, 0, 0, 0, 0] }, nn = { 3: 0, 5: 0 };
              for (let k = 0; k < 2000; k++){ allSel.sei = k % 2 === 1; allSel.chi = []; const T = allNuovo(), n = T.av.length, e = T.av.filter(a => a.liv === "esperti").length; esp += e; tot += n; casi[n].add(e); conta[n][e] = (conta[n][e] || 0) + 1; nn[n]++;
                T.av.forEach((a, i) => { if (a.liv === "esperti") posto[n][i]++; });
                if (!T.av.every(a => a.liv === "esperti" || a.liv === "principianti")) return { rotto: k }; }
              /* N4 (voce 196): 200 allenamenti con 1-3 rivali scelti a mano, presi da un altro sorteggio */
              let scelteOk = 0, scelteTot = 0, scelteLiv = 0;
              for (let k = 0; k < 200; k++){ allSel.sei = k % 2 === 1; allSel.chi = []; const altri = allNuovo().sorte.map(a => a.nome); const T = allNuovo(), n = T.sorte.length, dentro = T.sorte.map(a => a.nome);
                const fuori = altri.filter(x => !dentro.includes(x)), m = 1 + k % 3; if (!fuori.length) continue;
                allSel.chi = fuori.slice(0, m); allScelti(T); const e = T.av.filter(a => a.liv === "esperti").length; scelteTot++;
                if (e === Math.floor(n / 2) || e === Math.ceil(n / 2)) scelteOk++; if (T.av.every(a => a.liv === "esperti" || a.liv === "principianti") && allSel.chi.every(c => T.av.some(a => a.nome === c))) scelteLiv++; }
              allSel.chi = [];
              const reg = []; for (let k = 0; k < 20; k++){ allSel.sei = k % 2 === 1; __seed(8700 + k); allApri(); const pul = document.querySelectorAll('[data-all="esp"]').length, riga = document.getElementById("torBody").textContent;
                document.getElementById("allGo").click(); sv.run(1 / 60, 1); /* la registrazione si apre al primo passo */ const B = sv.R.boats.slice(1), sit = (typeof ses !== "undefined" && ses.sit) || "", set = sesSet();
                reg.push({ pul, uguali: B.every((b, i) => b.liv && b.liv === allen.av[i].liv), scritto: B.every(b => sit.includes(b.liv === "esperti" ? "esperto" : "principiante")), misti: /avversari=misti/.test(set), riga: /esperto|principiante/.test(riga) && /a sorte/.test(riga) }); showMenu(); }
              return { esp, tot, c3: [...casi[3]].sort(), c5: [...casi[5]].sort(), conta, posto, nn, scelteOk, scelteTot, scelteLiv, reg }; }""")
            q8 = r8["esp"] / r8["tot"]
            # N3 (voce 196, 1.4.44): con 5 rivali sempre 2 o 3 esperti, con 3 sempre 1 o 2; ogni caso e ogni posto fra il 45 e il 55%
            c, po, nn = r8["conta"], r8["posto"], r8["nn"]
            f = lambda n, e: c[str(n)].get(str(e), 0) / max(1, nn[str(n)])
            pq = [po[str(n)][i] / max(1, nn[str(n)]) for n in (3, 5) for i in range(n)]
            chk("A8", r8["c3"] == [1, 2] and r8["c5"] == [2, 3] and all(0.45 <= f(n, e) <= 0.55 for n, e in ((3, 1), (3, 2), (5, 2), (5, 3))) and all(0.45 <= q <= 0.55 for q in pq) and nn["3"] >= 900 and nn["5"] >= 900 and not errs,
                f"A8 N3 {nn['3']} allenamenti a 4 barche, esperti visti {r8['c3']} (1: {f(3, 1):.3f}, 2: {f(3, 2):.3f}); {nn['5']} a 6 barche, visti {r8['c5']} (2: {f(5, 2):.3f}, 3: {f(5, 3):.3f}); posti esperti {min(pq):.3f}-{max(pq):.3f} (soglie 0,45-0,55); in tutto {r8['esp']} su {r8['tot']} ({q8:.3f}); errori {errs[:1]}")
            chk("A8", r8["scelteTot"] >= 190 and r8["scelteOk"] >= r8["scelteTot"] - 5 and r8["scelteLiv"] == r8["scelteTot"],
                f"A8 N4 rivali scelti a mano: conto giusto {r8['scelteOk']} su {r8['scelteTot']} (soglia: al più 5 eccezioni), scelti in acqua col loro livello {r8['scelteLiv']} su {r8['scelteTot']}")
            g = r8["reg"]
            chk("A8", len(g) == 20 and all(x["uguali"] and x["scritto"] and x["misti"] and x["riga"] and x["pul"] == 0 for x in g) and not errs, f"A8 M4 regate con livello in acqua, nella registrazione e nella riga, senza pulsante: {sum(x['uguali'] and x['scritto'] and x['misti'] and x['riga'] and x['pul'] == 0 for x in g)} su {len(g)}; primo {g[0] if g else None}; errori {errs[:1]}")
            await ctx.close()
        # ---- A4 ----
        ctx, pg, errs = await pagina(b)
        r = await pg.evaluate("""() => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.store = 'scuolaVelaSim.v1'; sv.skipBrief = true; __seed(77);
          const gia = JSON.stringify.bind(JSON); progress.torneo = torNuovo(); progress.rivali["Sara Fontana"].st = { n: 3 }; progress.stagioneFatta = { pos: 5 }; progress.derivaTappa = 4;
          progress.stagione = stNuova("principianti"); saveProgress();
          const corri = (pp, meta) => { Object.assign(allSel, { tri: false, giri: false, sei: false, esp: false }); allApri(); document.getElementById("allGo").click(); const R = sv.R, me = R.boats[0]; let n = 0;
            while (me.fin === null && !me.dnf && n++ < 60 * 1500){ sv.pilota(dt); if (me.leg === 1 && pp && !R.messa){ R.messa = true; if (pp === "dsq") me.dsq = true; else me.pp = (me.pp || 0) + 1; } if (meta && me.leg === 1) break; sv.run(dt, 1); }
            const t = document.getElementById("rDoneText").textContent, fin = me.fin, vero = me.pp || 0; showMenu(); return { t, fin, pp: vero, dsq: !!me.dsq }; };
          const foto = () => { const q = JSON.parse(localStorage.getItem("scuolaVelaSim.v1")); return Object.fromEntries(Object.keys(q).map(k => [k, gia(q[k])])); };
          const diff = (a, b) => [...new Set([...Object.keys(a), ...Object.keys(b)])].filter(k => a[k] !== b[k]);
          const out = []; let a = foto(); const m0 = corri(null, true); let z = foto(); out.push({ caso: "meta", d: diff(a, z), r: m0 });
          a = z; const s0 = corri("dsq"); z = foto(); out.push({ caso: "dsq", d: diff(a, z), best: z.best, done: z.done, r: s0 });
          a = z; const p0 = corri("pp"); z = foto(); out.push({ caso: "pp", d: diff(a, z), best: z.best, r: p0 });
          for (let k = 0; k < 6; k++){ a = z; const v = corri(); z = foto(); out.push({ caso: "valida", d: diff(a, z), best: z.best, done: z.done, r: v }); if (v.fin !== null && !v.pp && !v.dsq) break; }
          const t = JSON.parse(localStorage.getItem("scuolaVelaSim.v1")).torneo; torApri(); const stesso = tor === progress.torneo && !tor.all && gia(tor) === gia(t); document.getElementById("torDlg").close();
          return { out, stesso, modo }; }""")
        o = {x["caso"]: x for x in r["out"]}; v = o["valida"]
        chk("A4", o["meta"]["d"] == [], f"A4 lasciato a metà: cambiato {o['meta']['d']}")
        chk("A4", set(o["dsq"]["d"]) <= {"done"} and o["dsq"]["r"]["dsq"] and o["dsq"]["r"]["fin"] is not None, f"A4 squalificato: cambiato {o['dsq']['d']}, «{o['dsq']['r']['t']}»")
        chk("A4", o["pp"]["d"] == [] and o["pp"]["r"]["pp"] >= 1 and o["pp"]["r"]["fin"] is not None, f"A4 con penalità sul punteggio: cambiato {o['pp']['d']}, «{o['pp']['r']['t']}»")
        chk("A4", v["d"] == ["best"] and list(json.loads(v["best"])) == ["ra.b4"] and json.loads(v["done"]).get("ra") is True, f"A4 regata valida: cambiato {v['d']}, record {v['best']}, «{v['r']['t']}»")
        chk("A4", r["stesso"] and not errs, f"A4 il torneo in corso resta quello di prima: {r['stesso']}, errori {errs[:1]}")
        await ctx.close()
        # ---- A5 ----
        PIENA = json.dumps({"done": {**{f"l{i}": True for i in range(20)}, **{f"m{i}": True for i in range(5)}}, "best": {"ra.b4": 601, "ra.t6": 640}, "clean": {}, "quiz": {}, "exam": {"superato": True, "voto": 30, "n": 34, "ripasso": []}, "brevetto": {"data": "2026-11-15"}, "dvBenvenuto": "2026-11-15"})
        for h in (650, 768):
            for modo in ("libero", "carriera"):
                ctx = await b.new_context(viewport={"width": 1360, "height": h}); pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
                await pg.goto(BASE); await pg.evaluate("([m, d]) => { localStorage.clear(); localStorage.setItem('scuolaVelaModo', m); localStorage.setItem('scuolaVelaLivello', 'deriva'); if (m === 'carriera') localStorage.setItem('scuolaVelaCarriera.v1', d); }", [modo, PIENA])
                await pg.reload(); await pg.wait_for_timeout(400); await pg.evaluate("document.fonts.ready")
                ECC = "() => [document.documentElement.scrollHeight - innerHeight, document.documentElement.scrollWidth - innerWidth]"
                DLG = "() => { const d = document.getElementById('torDlg'), q = d.getBoundingClientRect(); return [d.scrollHeight - d.clientHeight, d.scrollWidth - d.clientWidth, Math.max(0, q.bottom - innerHeight), Math.max(0, -q.top)]; }"
                e1 = await pg.evaluate(ECC); voci = await pg.evaluate("() => [...document.querySelectorAll('#menu [data-r]')].length"); st = await pg.inner_text("#goAll .state")
                await pg.click("#goAll"); await pg.wait_for_timeout(200); peggio = await pg.evaluate(DLG)
                await pg.click("[data-all='tri'][data-v='1']"); await pg.click("[data-all='giri'][data-v='1']"); await pg.click("[data-all2='n'][data-v='6']"); await pg.wait_for_timeout(150)   # 1.4.42 (voce 186): il pulsante del livello non c'è più
                d2 = await pg.evaluate(DLG); rec = await pg.inner_text("#allRec")
                nomi = await pg.evaluate("() => allen.av.map(a => a.nome).join()")
                await pg.click("#torRivali"); await pg.wait_for_timeout(150); sch = await pg.locator(".tor-sch").count(); await pg.click("#torIndietro"); await pg.wait_for_timeout(150)
                torna = await pg.is_visible("#allGo") and await pg.evaluate("() => allen.av.map(a => a.nome).join()") == nomi
                if h == 650 and modo == "libero": (ROOT / "tests/output").mkdir(exist_ok=True); await pg.screenshot(path=str(ROOT / "tests/output/allenamento_riquadro.png"))
                await pg.click("#allGo"); await pg.wait_for_timeout(700); ov = await pg.evaluate(ECC); dove = await pg.evaluate("() => ({ tri: R.tri, giri: R.giri, n: R.boats.length, lungo: R.up, brief: R.brief.slice(0, 80) })")
                await pg.keyboard.press("Enter"); await pg.wait_for_timeout(1200); gio = await pg.evaluate(ECC); pan = await pg.evaluate("() => { const p = document.querySelector('.panel'); return p.scrollHeight - p.clientHeight; }")
                ric = await pg.is_visible("#rRestart") and await pg.is_visible("#rWind") and not await pg.is_visible("#rRet")
                w0 = await pg.evaluate("() => env.twd"); await pg.click("#rWind"); await pg.wait_for_timeout(500); w1 = await pg.evaluate("() => [env.twd, R.all, R.boats.length, allen.av.map(a => a.nome).join()]")
                await pg.keyboard.press("Enter"); await pg.wait_for_timeout(300); await pg.click("#rRestart"); await pg.wait_for_timeout(500); w2 = await pg.evaluate("() => [env.twd, R.all]"); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(300)
                await pg.click("#toMenu"); await pg.wait_for_timeout(400); men = await pg.is_visible("#goAll")
                bene = max(e1 + peggio + d2 + ov + gio + [pan]) <= 0 and voci == 0 and sch == 5 and torna and ric and w1[0] != w0 and w1[1:] == [True, 6, nomi] and w2 == [w1[0], True] and men and dove["tri"] and dove["giri"] and dove["n"] == 6 and not errs
                chk("A5", bene, f"A5 1360x{h} {modo}: eccessi menu {e1}, riquadro {peggio} e {d2}, istruzioni {ov}, regata {gio}, pannello {pan}; stato «{st}», {rec[:40]}…; schede {sch}, torna {torna}, Ricomincia/Cambia vento {ric} {w0}->{w1[0]}, lato {dove['lungo']} m; errori {errs[:1]}")
                await ctx.close()
        await b.close()
    print("casi per parte:", casi)
    if fail: print(f"ESITO: FALLITO ({len(fail)})"); sys.exit(1)
    if any(casi.get(k, 0) == 0 for k in (SOLO or ("A1", "A2", "A4", "A5", "A6", "A7", "A8"))): print("ESITO: NON VALIDA (una parte senza casi)"); sys.exit(1)
    print("ESITO: OK"); sys.exit(0)
asyncio.run(main())
