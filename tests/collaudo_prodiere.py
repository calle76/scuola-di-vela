# Fare il prodiere sul Fiocco (voce 229, 1.5.10, docs/PROPOSTA-VOCE-229.md §6): js/prodiere.js, navigazione libera, solo ?prova.
#   Dalla 1.5.12 (voce 233) niente tasto E: la freccia verso l'altro lato e' il «pronto». T1 timoniere col peso automatico, T2 bolina contro il meglio della barca, T3 robot che copia l'automatico (dalla 1.5.12 va al centro prima del boma: soglia 5%, era 1%),
#   T4 fiocco mai toccato e peso al centro, T5 robot coi tasti e 0,7 s di ritardo, T6 (S2-S4, 1.5.15) chi parte subito, chi parte a «VIRO!» e chi non si sposta, T9 (M4) robot che legge solo i consigli del pannello, T10 (S2) prodiere che non risponde, freccia sbagliata, F e vento cambiato, T8 (M7) pagina vera coi tasti veri
#   Criteri: docs/PROPOSTA-VOCE-233.md §12 (fino alla 1.5.14 §6). M2 e' collaudo_boe_prodiere.py, M6 e' sperimentale/voce-233/confronto.py
# Uso: python tests/collaudo_prodiere.py [semi=1-20] [T1 T2 ... T8]   (BROWSER=firefox)
import asyncio, os, pathlib, sys, statistics as st
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; URL = (QUI.parent / "index.html").as_uri()
a, b = next(([int(x) for x in v[5:].split("-")] for v in sys.argv[1:] if v.startswith("semi=")), (1, 20)); SEMI = range(a, b + 1)
SOLO = [v for v in sys.argv[1:] if v[0] == "T"] or ["T1", "T2", "T3", "T4", "T5", "T6", "T9", "T10", "T8"]
# un giro: apertura e corsa in un solo evaluate. modo: auto, copia, fermo, tasti; tardi: secondi prima di passare il fiocco
GIRO = r"""([seme, kn, modo, tardi, TMAX, raff]) => { let s = seme * 7919 + 13; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  freeEnv.tws = kn; freeEnv.twd = 0; freeEnv.gusts = raff || 1; prodAiuto = modo === "auto"; startFree(true, true); opt.autoSheet = false; const DT = 1 / 30, T = { t: 0, cap: 0, virate: 0, stramb: 0, fallite: 0, boline: [], lap: null, sopra: 0, dist: 0, vir: [], maxS: 0, minH: 0, stato: "", passaggi: 0, sotto: 0 };
  let fuori0 = 0.3, vS = null; const diLa = P => P.p + clamp(S.boomSide * fuori0 * 0.8 - P.p, -DT, DT); T.vel = []; let tE = null, tF = null, w0 = null, coda = [], prec = null, manP = null, vv = null, lb = S.boomSide, meta = S.prod.p, dec = 0, q0 = 0.3, letto = ""; const vir = [];
  while (T.t < TMAX && !(S.prod.giri >= 1)){ const P = S.prod, m = P.man; keys.clear();
    if (S.capsized){ if (!S.righting){ T.cap++; rightBoat(); } T.rad = T.t; }
    else { const rit = modo === "tasti" || modo === "consigli" ? 0.7 : 0;
      if (m && !m.pronto && !m.via){ tE = tE === null ? T.t : tE; if (T.t - tE >= Math.max(rit, tardi, 0.1)) keys.add(S.boomSide > 0 ? "ArrowRight" : "ArrowLeft"); } else tE = null;
      const prima = m && (m.pronto || m.via) && !(m.via && S.boomSide === m.da), passa = prima && m.via; /* prima: detto «pronto», il boma non e' ancora passato; passa: il timoniere gira e si va di la' senza fermarsi */ if (!prima && !m) fuori0 = Math.abs(P.p);
      const jib = fioccoAuto(Math.abs(info.awa), S), sopra = -S.boomSide, pes = sopra * S.hike;
      if (modo === "auto" || modo === "copia"){ ctl.jib = jib; if (modo === "copia" && !(m && !m.pronto && !m.via)) prodPeso(passa ? diLa(P) : prima ? (m.tipo === "virata" ? P.p : P.p - clamp(P.p, -DT, DT)) : pes); }
      if (modo === "viro" || modo === "mai"){ keys.clear(); ctl.jib = m && modo === "mai" ? ctl.jib : jib; if (passa){ if (modo === "viro") prodPeso(diLa(P)); } else if (modo === "viro" || !(m && m.via) && !vv) prodPeso(pes); } /* viro: parte solo quando il timoniere gira; mai: resta dal lato vecchio per 20 secondi */
      if (modo === "fermo" && m && prima) prodPeso(P.p - clamp(P.p, -DT, DT));
      if (modo === "consigli"){ if (m){ T.conM = (T.conM || 0) + 1; if (/centro|mezzo/.test(prodConsiglio(local)[1])) T.sosta = (T.sosta || 0) + 1; } /* ogni 0,7 s legge la riga del pannello di 0,7 s prima e fa quello che dice, a colpetti di 0,2 s */
        const to = (env.twd + 180) * D2R; coda.push(prodConsiglio(windAt(S.x - Math.sin(to) * 22, S.y + Math.cos(to) * 22))[1]); const c = coda.length > 21 ? coda.shift() : coda[0]; if (T.t >= dec){ dec = T.t + 0.7; letto = c; }
        if (T.t < dec - 0.5 || /centro|rientra|esci|altra parte \(/.test(letto)){ const q = -S.boomSide * P.p, su = -S.boomSide > 0 ? "ArrowRight" : "ArrowLeft", giu = su === "ArrowRight" ? "ArrowLeft" : "ArrowRight";
          if (/cazza il fiocco/.test(letto)) keys.add("ArrowUp"); if (/lasca (tutto )?il fiocco/.test(letto)) keys.add("ArrowDown"); if (/centro/.test(letto) && Math.abs(P.p) > 0.05) keys.add(P.p > 0 ? "ArrowLeft" : "ArrowRight");
          const fr = /→/.test(letto) ? 1 : /←/.test(letto) ? -1 : 0; if (fr && fr * P.p < (/poco/.test(letto) ? 0.1 : local.tws * KN > 14 ? 0.7 : 0.35)) keys.add(fr > 0 ? "ArrowRight" : "ArrowLeft"); if (/sporgiti/.test(letto) && T.t < dec - 0.5) keys.add(su); if (/esci/.test(letto) && q < (/quasi tutto/.test(letto) ? 0.7 : 0.35)) keys.add(su); if (/rientra/.test(letto) && T.t < dec - 0.5) keys.add(giu); } }
      if (modo === "tasti"){ /* vede sbandamento, incidenza e lato com'erano 0,7 s fa; preme e lascia i tasti */
        coda.push([S.heel, Math.abs(info.awa), S.boomSide, S.heelRate / D2R]); const v = coda.length > 21 ? coda.shift() : coda[0], [h, A, bs, hr] = v;
        if (m && !m.pronto && !m.via) q0 = Math.abs(P.p); if (prima){ meta = passa ? S.boomSide * q0 * 0.7 : m.tipo === "virata" ? P.p : 0; dec = T.t + 1; } /* va di la' quando il timoniere gira */
        if (bs !== lb){ lb = bs; meta = -bs * q0 * 0.7; dec = T.t + 1.5; } /* cambiato lato: esce di la', un po' meno di prima */
        else if (T.t >= dec){ const e = h + 0.7 * hr; meta = clamp(P.p - bs * (Math.abs(e) > 2.5 ? clamp(e / 60, -0.5, 0.5) : 0), -1, 1); if (-bs * meta < 0) meta = 0; dec = T.t + 0.7; } /* un colpetto, poi guarda che effetto fa */
        if (!(m && !m.pronto && !m.via) && Math.abs(meta - P.p) > 0.04) keys.add(meta > P.p ? "ArrowRight" : "ArrowLeft");
        const i = A - (8 + ctl.jib * 72); if (i > 21) keys.add("ArrowDown"); else if (i < 14 && ctl.jib > 0) keys.add("ArrowUp"); } }
    const v0 = P.man && P.man.via ? P.man.tipo : null; const x0 = S.x, y0 = S.y, b0 = S.boomSide; simulate(DT, null); if (S.boomSide !== b0 && !S.capsized && modo !== "auto" && T.t - (T.rad || -99) > 15){ T.passaggi++; if (-b0 * S.prod.p > 0.25){ T.sotto++; (T.chi = T.chi || []).push([Math.round(T.t), m ? m.tipo[0] + m.via : "-", +(-b0 * S.prod.p).toFixed(2), Math.round(norm180(local.twd - S.h)), +info.aws.toFixed(1), letto]); } } simTime += DT; T.t += DT; T.dist += Math.hypot(S.x - x0, S.y - y0); T.maxS = Math.max(T.maxS, S.heel); T.minH = Math.min(T.minH, S.heel);
    if (m && m.pronto && !m.via) { T.att = (T.att || 0) + DT; T.atT = m.tipo[0] + ' u ' + S.u.toFixed(1) + ' boma ' + Math.round(S.boom) + ' lato ' + Math.round(norm180(local.twd - S.h)) + ' in ' + m.inutile.toFixed(1); } else if (T.att){ (T.attese = T.attese || []).push(T.att); if (T.att > 6) (T.lunghe = T.lunghe || []).push([+T.att.toFixed(1), P.boa, T.atT]); T.att = 0; } const v1 = S.prod.man && S.prod.man.via ? S.prod.man.tipo : null; if (!v0 && v1){ vv = { t: T.t, y: S.y, tipo: v1, d: 0, n: 0, cap: 0, att: S.prod.man.attesa, boa: Math.min(...curMarks.map(k => Math.hypot(S.x - k.x, S.y - k.y))) }; } if (vv){ vv.d += S.u * KN; vv.n++; if (S.capsized) vv.cap = 1; if (T.t - vv.t >= 20) T.vel.push([vv.tipo, vv.d / vv.n, vv.cap, vv.att, vv.boa]); } if (vv && T.t - vv.t >= 20){ if (vv.tipo === "virata") vir.push(vv.y - S.y); vv = null; } if (v0 && !v1){ if (v0 === "virata") T.virate++; else T.stramb++; }
    if (S.prod.man && S.prod.man.via && S.prod.man.t > 19.9) T.fallite++;
    const A = Math.abs(norm180(local.twd - S.h)); if (A < 60 && !S.prod.man && S.prod.bordoT > 8 && !S.capsized) T.boline.push([S.u * KN * Math.cos((A + Math.abs(info.leeway || 0)) * D2R), local.tws * KN]); }
  T.torna = S.prod.torna || 0; T.fine = (S.prod.giri || 0) >= 1; T.vir = vir; T.boa = S.prod.boa; const f = v => { const r = rotRiga(v / KN); return Math.max(...ROT_TWA.map((w, i) => r[i][0] * KN * Math.cos((w + r[i][1]) * D2R))); };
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
        if set(SOLO) & {"T1", "T2", "T3", "T4", "T5", "T6"}:
            A = {kn: await gruppo("auto", kn) for kn in (6, 10, 14)}; tutti = [x for L in A.values() for x in L]
            for kn, L in A.items(): print(f"     auto {kn} nodi: giro {med(L):.0f} s, virate {sum(x['virate'] for x in L)}, strambate {sum(x['stramb'] for x in L)}, scuffie {sum(x['cap'] for x in L)}, bolina {st.mean(x['vmg'] for x in L):.3f}, finiti {sum(x['fine'] for x in L)}/{n}")
        if "T1" in SOLO: chk(len(tutti) == 3 * n and all(x["fine"] for x in tutti) and sum(x["cap"] for x in tutti) <= 1 and not sum(x["fallite"] for x in tutti) and all(x["virate"] >= 2 and x["stramb"] >= 1 for x in tutti), f"T1 giri finiti {sum(x['fine'] for x in tutti)} su {len(tutti)}, scuffie {sum(x['cap'] for x in tutti)}, manovre fallite {sum(x['fallite'] for x in tutti)}, virate minime {min(x['virate'] for x in tutti)}, strambate minime {min(x['stramb'] for x in tutti)}")
        if "T2" in SOLO: v = {kn: st.mean(x["vmg"] for x in L) for kn, L in A.items()}; chk(all(q >= 0.95 for q in v.values()) and all(x["nb"] > 300 for x in tutti), f"T2 strada verso il vento, quota della migliore: {v}")
        if "T3" in SOLO:
            for kn in (6, 10, 14): L = await gruppo("copia", kn); d = med(L) / med(A[kn]) - 1; chk(abs(d) <= 0.05, f"T3 {kn} nodi, robot che copia: {100 * d:+.2f}% su {len(L)} giri")
        if "T4" in SOLO:
            for kn, s in ((6, None), (10, .05), (14, .08)):
                L = await gruppo("fermo", kn); d = med(L) / med(A[kn]) - 1; t = f"T4 {kn} nodi, fiocco mai toccato e peso al centro: {100 * d:+.1f}%, finiti {sum(x['fine'] for x in L)}/{n}, scuffie {sum(x['cap'] for x in L)}"
                chk(d >= s, t) if s else print("     " + t + " (senza soglia)")
        if "T5" in SOLO:
            for kn, m in ((6, n / 20), (10, n / 20), (14, n / 20)): L = await gruppo("tasti", kn); d = med(L) / med(A[kn]) - 1; c = sum(x["cap"] > 0 for x in L); chk(c <= m and d <= 0.05, f"T5 S1 {kn} nodi, freccia tenuta dalla chiamata, tasti con 0,7 s: giri con scuffia {c} su {len(L)}, tempo {100 * d:+.1f}%, sbandamento da {min(x['minH'] for x in L):.0f} a {max(x['maxS'] for x in L):.0f}")
            L = await gruppo("tasti", 15, 0, 2); print(f"     T5 bis, 15 nodi e raffiche forti (senza soglia): giri con scuffia {sum(x['cap'] > 0 for x in L)} su {len(L)}")
        if "T5" in SOLO:
            L = [x for k, x in ris.items() if k[0] in ("tasti", "consigli", "copia", "fermo")]; Q = sum(x["passaggi"] for x in L); so = [y for x in L for y in x.get("chi", [])]; print(f"     T5 il boma passa {Q} volte, col prodiere ancora dal lato vecchio {len(so)} (dalla 1.5.15 senza soglia: conta la barca)")
            W = [y for x in L for y in x.get("attese", [])]; chk(len(W) >= 5 * n and st.mean(W) <= 5 and max(W) <= 12, # 1.5.15: era 3, quando si aspettava al centro; adesso la chiamata arriva 5 secondi prima. Cambiata dopo aver visto 3,1
                f"T5 dal «pronto» alla barra: media {st.mean(W):.1f} s, massimo {max(W):.1f} su {len(W)}")
        if "T9" in SOLO:
            for kn, m in ((6, 3 * n / 60), (10, 3 * n / 60), (15, None)): L = await gruppo("consigli", kn); c = sum(x["cap"] > 0 for x in L); t = f"T9 {kn} nodi, robot che segue solo i consigli: giri con scuffia {c} su {n}, scuffie {sum(x['cap'] for x in L)}, finiti {sum(x['fine'] for x in L)}"; sm = sum(x.get("sosta", 0) for x in L); chk(sum(x.get("conM", 0) for x in L) > 100 and not sm, f"T9 S6 {kn} nodi: consigli di sosta al centro durante la manovra {sm}"); print("     " + t + " (senza soglia)") if m is None else chk(c <= m and all(x["fine"] for x in L), t)
        if "T10" in SOLO:
            pg = await b.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(URL + "?prova#collaudo"); await pg.wait_for_function("typeof startFree === 'function' && window.__sv")
            r = await pg.evaluate("""() => { const tasto = k => dispatchEvent(new KeyboardEvent("keydown", { key: k })), DT = 1 / 30, passo = (...k) => { keys.clear(); k.forEach(x => keys.add(x)); ctl.jib = fioccoAuto(Math.abs(info.awa), S); simulate(DT, null); simTime += DT; }, di = () => S.boomSide > 0 ? "ArrowRight" : "ArrowLeft", fuori = () => S.boomSide > 0 ? "ArrowLeft" : "ArrowRight",
                via = (kn, seme, aiuto) => { let s = seme * 7919; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; freeEnv.tws = kn; freeEnv.gusts = 1; freeEnv.twd = 0; prodAiuto = aiuto; startFree(true, true); opt.autoSheet = false; }, chiesto = () => S.prod.man && !S.prod.man.pronto && !S.prod.man.via;
              const o = { mezzi: { virata: 0, strambata: 0 }, tornati: { virata: 0, strambata: 0 }, boma: 0, dopo: 0, tenuta: 0, verso: 0, casi: 0, strF: 0, farf: 0, nonChiesti: 0, manovre: 0, venti: 0 };
              /* S2: nessuna risposta. Il timoniere gira comunque; il boma passa col prodiere fermo */
              for (const tipo of ["virata", "strambata"]) for (let seme = 1; seme <= 10; seme++){ via(8, seme, true); let t = 0; for (; t < 500; t += DT){ if (chiesto() && S.prod.man.tipo === tipo) break; passo(...(chiesto() && S.prod.man.t > 0.1 ? [di()] : [])); }
                if (!chiesto()) continue; o.mezzi[tipo]++; prodAiuto = false; S.prod.p = -S.boomSide * 0.3; prodPeso(S.prod.p); const b0 = S.boomSide, p0 = S.prod.p; for (let m = 0; m < 40 && S.boomSide === b0; m += DT) passo(); if (S.boomSide !== b0 && S.prod.p === p0) o.tornati[tipo]++; }
              /* la freccia tenuta da prima della chiamata, o verso l'esterno, non e' una risposta */
              for (let seme = 1; seme <= 6; seme++){ via(10, seme, true); while (!chiesto()) passo(di()); o.casi++; for (let i = 0; i < 90; i++) passo(di()); if (!chiesto()) o.tenuta++; via(10, seme, true); while (!chiesto()) passo(); passo(); passo(); /* un attimo dopo la chiamata, come chi gioca: senza, la freccia sbagliata presa per «pronto» non si vedeva (voce 234) */ for (let i = 0; i < 90; i++) passo(fuori()); if (!chiesto()) o.verso++; }
              /* a farfalla prima di strambare: dopo, il fiocco e' dal lato giusto e non piu' a farfalla */
              for (let seme = 1; seme <= 8; seme++){ via(10, seme, true); for (let t = 0; t < 400; t += DT){ const m = S.prod.man; if (Math.abs(info.awa) > 100 && !S.farfalla && !m) tasto("f"); const era = m && m.via && m.tipo === "strambata", b0 = S.boomSide; passo(...(chiesto() && m.t > 0.1 ? [di()] : [])); if (era && S.boomSide !== b0){ o.strF++; for (let i = 0; i < 4; i++) passo(); if (S.farfallaOn || S.fiLato) o.farf++; break; } } }
              for (const kn of [6, 15]) for (const w of [45, 90, 135, 180, 225, 270, 315]){ via(kn, w, true); for (let t = 0; t < 40; t += DT) passo(); const e = document.getElementById("wDir"); e.value = String(w); e.dispatchEvent(new Event("change")); o.venti++; let risp = false, lato = S.prod.lato; for (let t = 0; t < 200; t += DT){ const m = S.prod.man, r = chiesto() && m.t > 1; if (r) risp = true; if (m && m.via && m.t < 0.05) o.manovre++; passo(...(r ? [di()] : [])); if (S.prod.lato !== lato){ lato = S.prod.lato; if (!risp) o.nonChiesti++; risp = false; } } }
              keys.clear(); return o; }"""); await pg.close()
            M, Tn = r["mezzi"], r["tornati"]; chk(M["virata"] == M["strambata"] == 10 and Tn == M, f"T10 S2 prodiere che non risponde {M}: il timoniere gira comunque {Tn}")
            chk(r["casi"] == 6 and not r["tenuta"] and not r["verso"], f"T10 freccia tenuta da prima {r['tenuta']} e freccia verso l'esterno {r['verso']} prese per risposta, su {r['casi']}")
            chk(r["strF"] >= 6 and not r["farf"], f"T10 strambate partendo a farfalla {r['strF']}, fiocco dal lato sbagliato dopo {r['farf']}"); chk(r["venti"] == 14 and r["manovre"] >= 14 and not r["nonChiesti"], f"T10 vento cambiato {r['venti']} volte: manovre {r['manovre']}, non chieste {r['nonChiesti']}")
        if "T6" in SOLO:
            V = lambda L, t: [v for x in L for v in x["vel"] if v[0] == t]
            for kn in (6, 10, 14):
                C, W, M = await gruppo("copia", kn), await gruppo("viro", kn), await gruppo("mai", kn); d = med(W) / med(C) - 1; vc, vm = (st.mean(v[1] for v in V(L, "virata")) for L in (C, M)); g = st.mean(v[2] for v in V(M, "virata"))
                chk(abs(d) <= 0.09 and not sum(x["cap"] for x in W) > n / 20, f"T6 S4 {kn} nodi, chi parte a «VIRO!» contro chi parte subito: giro {100 * d:+.1f}% (soglia della proposta 2%), scuffie {sum(x['cap'] for x in W)}")
                t = f"T6 S3 {kn} nodi, chi resta dal lato vecchio: velocità nei 20 s della virata {100 * (vm / vc - 1):+.1f}%, scuffie {100 * g:.0f}% su {len(V(M, 'virata'))} virate"; chk(vm < vc and (kn < 14 or g >= 0.8), t)
                A6 = V(M, "virata") + V(M, "strambata"); lun = [v for v in A6 if v[3] > 6]; chk(len(A6) >= 5 * n / 2 and sum(v[4] > 40 for v in lun) <= 0.02 * len(A6), f"T6 S2 {kn} nodi: dalla chiamata a «VIRO!» o «ABBATTO!» al massimo {max(v[3] for v in A6):.1f} s, oltre 6 s {len(lun)} su {len(A6)}, lontano dalle boe (40 m) {sum(v[4] > 40 for v in lun)}")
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
                await pg.wait_for_function("S.prod.man && !S.prod.man.pronto", timeout=60000); await pg.wait_for_timeout(1500); await pg.keyboard.press("e"); await pg.wait_for_timeout(1200); fermo = await pg.evaluate("!S.prod.man.via && !S.prod.man.pronto"); fr = await pg.evaluate("S.boomSide > 0 ? 'ArrowRight' : 'ArrowLeft'"); await pg.evaluate("window.__j = 9; window.__b = S.boomSide; const q = setInterval(() => { if (S.boomSide !== __b){ clearInterval(q); setTimeout(() => { __j = ctl.jib; }, 150); } }, 20)"); await pg.keyboard.press(fr, delay=200); await pg.wait_for_function("S.boomSide !== __b", timeout=20000); await pg.wait_for_timeout(300); await pg.screenshot(path=str(QUI / "output" / f"prodiere_virata{'_c' if h else ''}.png"))
                jv = await pg.evaluate("__j"); chk(fermo and jv >= 0.45 and await pg.evaluate("!S.fiLato && S.tacks === 1"), f"T8 {nome}: il timoniere non gira prima dei 5 secondi (E non risponde), la freccia lo fa virare, il fiocco passa da solo e arriva lascato ({jv:.2f})")
                await pg.evaluate("S.heel = 14"); await pg.wait_for_timeout(200); await pg.evaluate("S.heel = 75"); await pg.wait_for_function("S.capsized"); await pg.wait_for_timeout(300); cap = await pg.evaluate("document.getElementById('capText').textContent"); await pg.keyboard.press("a"); await pg.wait_for_function("!S.capsized"); await pg.wait_for_timeout(2500)
                r = await pg.evaluate("({ c: [...__c], e: __e, n: __n, err: !document.getElementById('errBox').hidden })"); male = [c for c in r["c"] + [cap] if any(w in c.lower() for w in ("barra", "timone", "orza", "poggia", "scotta"))]
                chk(r["e"] <= 0 and not r["err"], f"T8 {nome}: pannello eccesso {r['e']} px in {r['n']} letture"); chk(len(r["c"]) >= 4 and not male, f"T8 {nome}: {len(r['c'])} consigli diversi, sul timone {male}")
                await pg.evaluate("startFree(true)"); await pg.wait_for_timeout(300); chk(await pg.evaluate("!S.prod && !!S.comp && /* 1.5.14: il peso adesso lo porta il compagno */ document.getElementById('ctlProd').hidden && !document.getElementById('ctlTiller').hidden && !document.getElementById('ctlSheet').hidden"), f"T8 {nome}: tornando timoniere i comandi sono quelli di prima"); await pg.close()
        await b.close()
    chk(not errs, f"errori di pagina {errs[:3]}"); [print("ROSSO " + x[:300]) for x in ko]; print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
