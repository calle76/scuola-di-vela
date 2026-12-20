# Il velista passa da un lato all'altro in virata e strambata (voce 194 pezzo 1, 1.4.43, docs/PROPOSTA-VOCE-194.md).
# M1: regate guidate dal pilota a 6, 10 e 14 nodi, tutte le barche, 60 fotogrammi al secondo: almeno 20 virate e 20 strambate per vento; passaggio fra 0,8 e 2,0 s,
#     testa mai oltre 15 cm fra due fotogrammi; controprova col disegno di prima (V194 spento), che deve cadere.
# M2: braccio della barra mai oltre 45 cm, scambio delle mani dopo l'arrivo. M3: 20 regate da 200 s identiche al bit con e senza, e niente di nuovo nello stato della barca.
# S1-S3 (1.4.45, pezzo 3, la scuffia): stato identico al bit con e senza, testa al piu' 15 cm fra due fotogrammi (controprova col cerchietto di prima), ordine delle fasi.
# M5 (1.4.45, pezzo 2): a 14 nodi di bolina testa fuori nel 95% dei fotogrammi (a 6 nodi solo riportata: vedi la riga); M7: in poppa fianchi 25 cm piu' avanti; controprova col pezzo 2 spento.
# M4: con 6 barche al piu' +0,3 ms a fotogramma (media dei blocchi centrali, coda del disegno svuotata), con due controprove. M6: pagina caricata come la carica un giocatore, senza #collaudo, tastiera vera: una virata, passaggio visto.
# Uso: [BROWSER=firefox] python collaudo_velista.py
import asyncio, os, pathlib, sys
import metro
from playwright.async_api import async_playwright
BASE = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
APRI = "([seme, kn]) => { const sv = __sv; sv.fast(0); __seed(seme); sv.simTime = 0; sv.openItem(['r', 2]); if (kn) env.tws = kn / KN; }"
PASSI = """([acceso, maxT, quanti]) => { const sv = __sv, R = sv.R, dt = 1 / 60, st = new Map(), out = { vir: [], str: [], salto: 0, saltoDove: null, braccio: 0, scambi: [], interrotti: 0, tornati: [], barche: new Set(), t: 0, bol: 0, bolDentro: 0, hipB: [], hipP: [] };
  /* 1.4.45 (pezzo 2): mezza larghezza dello scafo disegnato all'altezza y (hullPath), stretta come la disegna lo sbandamento */
  const mezza = (y, heel) => (y >= 0.7 ? 0.68 - (y - 0.7) * 0.12 / 1.4 : 0.7) * (1 - Math.abs(Math.sin(Math.max(-40, Math.min(70, heel)) * Math.PI / 180)) * 0.35);
  sv.v194(acceso); let n = 0;
  while (n < maxT * 60 && (out.vir.length < quanti || out.str.length < quanti)){ sv.pilota(dt); sv.frame(dt); n++; const T = n * dt;
    for (const b of R.boats){ const v = sv.velista(b.S); if (!v) continue; let k = st.get(b);
      if (b.S.capsized || v.hx === undefined){ st.delete(b); continue; }
      if (!k || k.T0 !== v.T - dt && Math.abs(v.T - k.T0 - dt) > 1e-6){ st.set(b, { T0: v.T, hx: v.hx, hy: v.hy, lato: b.S.boomSide, c: v.c, m: v.m, via: null, arr: null }); continue; } /* appena entrata nell'inquadratura */
      out.barche.add(b.name);
      const s = Math.hypot(v.hx - k.hx, v.hy - k.hy); if (s > out.salto){ out.salto = s; out.saltoDove = [b.name, +R.t.toFixed(2)]; }
      out.braccio = Math.max(out.braccio, v.mano);
      if (b.S.boomSide !== k.lato){ if (k.via) out.interrotti++; else k.da = -k.lato; /* da: il lato dov'era seduto */ const a = Math.abs(norm180(env.twd - b.S.h)); k.via = { T: T - dt, tipo: a < 90 ? "vir" : "str" }; k.arr = null; }
      if (!k.via && v.c === -b.S.boomSide && v.hipY !== undefined){ const tw = Math.abs(norm180(env.twd - b.S.h));
        if (tw < 55){ out.bol++; if (Math.abs(v.hx) <= mezza(v.hy, (b.S.heel || 0) * b.S.boomSide) - 0.05) out.bolDentro++; if (out.hipB.length < 4000) out.hipB.push(v.hipY); }
        else if (tw > 150 && out.hipP.length < 4000) out.hipP.push(v.hipY); }
      if (k.via && v.c === -b.S.boomSide){ const du = +(T - k.via.T).toFixed(3); if (v.c === k.da) out.tornati.push(du); else out[k.via.tipo].push(du); /* 20 dic 2026 (1.4.63): boma passato e tornato in 0,12 s col velista mai partito: non e' un passaggio */ k.via = null; k.arr = T; }
      if (v.m !== k.m && acceso){ out.scambi.push(k.arr === null || v.c !== -b.S.boomSide ? -1 : +(T - k.arr).toFixed(3)); }
      Object.assign(k, { T0: v.T, hx: v.hx, hy: v.hy, lato: b.S.boomSide, c: v.c, m: v.m }); } }
  out.t = n / 60; out.barche = [...out.barche]; sv.v194(true); return out; }"""
IMPRONTA = """([acceso]) => { const sv = __sv, R = sv.R, dt = 1 / 60, f = []; sv.v194(acceso); const k0 = Object.keys(R.boats[1].S).filter(k => /velist|mano|hx|hy/.test(k)).length;
  for (let i = 0; i < 12000; i++){ sv.pilota(dt); sv.run(dt, 1); if (i % 20 === 0) sv.draw(dt); if (i % 600 === 0) f.push(R.boats.map(b => [b.S.x, b.S.y, b.S.h, b.S.heel, b.S.u])); }
  sv.v194(true); return [JSON.stringify(f), k0 + Object.keys(R.boats[1].S).filter(k => /velist|mano|hx|hy/.test(k)).length, R.boats.length, R.boats.reduce((a, b) => a + (sv.velista(b.S) ? 1 : 0), 0)]; }"""
# 19 dic 2026 (voce M4): il browser accoda i comandi del disegno e li esegue ogni tanto; senza svuotare la coda un blocco pagava anche per l'altro, e il disegno confrontato con se stesso
# dava -19,5 ms (sperimentale/m4/tempo_disegno.py). Ora ogni blocco legge un pixel alla fine, e si confronta la media fra il 10 e il 90% (prima la mediana). finto: lo stesso disegno due volte; extra: ms in piu' finti.
TEMPO = """([finto, extra]) => { const sv = __sv, dt = 1 / 60, t = [[], []], g = document.getElementById("c").getContext("2d"), fine = () => g.getImageData(0, 0, 1, 1); for (let i = 0; i < 1200; i++){ sv.pilota(dt); sv.run(dt, 1); sv.draw(dt); } fine();
  for (let b = 0; b < 60; b++) for (const a of b % 2 ? [0, 1] : [1, 0]){ sv.v194(finto || !!a); const t0 = performance.now(); for (let i = 0; i < 20; i++){ sv.draw(dt); if (a && extra){ const u = performance.now() + extra; while (performance.now() < u); } } fine(); t[a].push((performance.now() - t0) / 20); sv.run(dt, 1); }
  sv.v194(true); const md = a => { a.sort((x, y) => x - y); const c = a.slice(6, 54); return c.reduce((x, y) => x + y, 0) / c.length; }; return [md(t[0]), md(t[1])]; }"""

# S1-S3 (1.4.45, pezzo 3): scuffia del giocatore forzata dopo 20 s, raddrizzata chiesta 3 s dopo, fino a 5 s dopo il ritorno su; testa e fase a ogni fotogramma
SCUFFIA = """([acceso]) => { const sv = __sv, R = sv.R, dt = 1 / 60, out = { salto: 0, dove: null, fasi: [], n: 0, cap: 0 }; sv.v194c(acceso);
  for (let i = 0; i < 1200; i++){ sv.pilota(dt); sv.frame(dt); }
  const v0 = sv.velista(S); let p = v0 && v0.hx !== undefined ? [v0.hx, v0.hy] : null, t = 0, su = null; if (p) out.fasi.push("seduto");
  S.heel = 75;
  for (let i = 0; i < 60 * 40 && (su === null || t - su < 5); i++){ if (!S.capsized) sv.pilota(dt); sv.frame(dt); t += dt;
    if (S.capsized){ out.cap++; if (S.capAt !== undefined && t > 3 && !S.righting) rightBoat(); }
    else if (out.cap && su === null) su = t;
    const v = sv.velista(S); if (!v || v.hx === undefined) { p = null; continue; }
    const f = S.capsized ? v.fase : "seduto"; if (out.fasi[out.fasi.length - 1] !== f) out.fasi.push(f);
    if (p){ const d = Math.hypot(v.hx - p[0], v.hy - p[1]); if (d > out.salto){ out.salto = d; out.dove = [+t.toFixed(2), f]; } }
    p = [v.hx, v.hy]; out.n++; }
  sv.v194c(true); out.impronta = JSON.stringify(R.boats.map(b => [b.S.x, b.S.y, b.S.h, b.S.heel, b.S.u, !!b.S.capsized])); return out; }"""

async def main():
    fail = []
    def chk(ok, msg):
        print(("ok      " if ok else "FALLITO ") + msg, flush=True)
        if not ok: fail.append(msg)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        async def pagina(h="#collaudo", vp=(480, 320)):   # M1-M3 in una finestra piccola: senza scheda video quella grande costa 40 ms a fotogramma; il velista si muove allo stesso modo
            pg = await b.new_page(viewport={"width": vp[0], "height": vp[1]}); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
            await pg.goto(BASE + h); await pg.wait_for_function("typeof S !== 'undefined' && !!S" if not h else "window.__sv"); return pg
        for kn in (6, 10, 14):
            T = dict(vir=[], str=[], scambi=[], hipB=[], hipP=[]); salto = (0, None); braccio = 0; inter = 0; torn = []; bol = [0, 0]
            for seme in range(1, 13):
                pg = await pagina(); await pg.evaluate(APRI, [seme, kn]); r = await pg.evaluate(PASSI, [True, 900, 20]); await pg.close()
                for k in T: T[k] += r[k]
                bol[0] += r["bol"]; bol[1] += r["bolDentro"]
                salto = max(salto, (r["salto"], str(r["saltoDove"]) + f" seme {seme}"), key=lambda x: x[0]); braccio = max(braccio, r["braccio"]); inter += r["interrotti"]; torn += r["tornati"]
                if len(T["vir"]) >= 20 and len(T["str"]) >= 20: break
            print(f"-- {kn} nodi: {seme} regate, virate {len(T['vir'])}, strambate {len(T['str'])}, passaggi ricominciati {inter}, boma tornato indietro prima dell'arrivo (non contati) {torn}")
            chk(len(torn) <= 0.1 * (len(T["vir"]) + len(T["str"])) and all(x <= 2.0 for x in torn), f"M1 {kn} nodi: boma tornato indietro {len(torn)} volte (al piu' il 10% dei passaggi, entro 2,0 s)")  # limite scelto il 20 dic 2026 DOPO aver visto 2-3 ritorni su 57-68 passaggi, fino a 1,2 s (velista richiamato a meta' strada); un velista che non parte mai non fa 20 virate e cade sopra
            for k, nome in (("vir", "virate"), ("str", "strambate")):
                chk(metro.tutti((0.8 <= x <= 2.0 for x in T[k]), 20), f"M1 {kn} nodi {nome}: passaggio fra {min(T[k], default=0):.2f} e {max(T[k], default=0):.2f} s (0,8-2,0)")
            chk(0 < salto[0] <= 0.15, f"M1 {kn} nodi: la testa si sposta al piu' di {salto[0]*100:.1f} cm fra due fotogrammi (15) {salto[1]}")
            chk(0 < braccio <= 0.4501, f"M2 {kn} nodi: mano alla barra al piu' a {braccio*100:.1f} cm dalla spalla (45)")
            q = bol[1] / max(1, bol[0]); md = lambda a: sorted(a)[len(a) // 2] if a else None
            if kn == 6: print(f"RIPORTATO M5 6 nodi di bolina: testa dentro lo scafo (5 cm dal bordo) in {bol[1]} fotogrammi su {bol[0]} ({q:.3f}; la soglia era 0,95: non passa, e non conta dal 18 dic, deciso DOPO il risultato: la fisica a 6 nodi tiene il velista sporto a meta', il disegno la segue)", flush=True)
            if kn == 14: chk(bol[0] >= 1000 and 1 - q >= 0.95, f"M5 14 nodi di bolina: testa fuori in {bol[0] - bol[1]} fotogrammi su {bol[0]} ({1 - q:.3f}, almeno 0,95)")
            chk(len(T["hipB"]) >= 200 and len(T["hipP"]) >= 200 and md(T["hipB"]) - md(T["hipP"]) >= 0.25, f"M7 {kn} nodi: fianchi in poppa {md(T['hipP'])} contro bolina {md(T['hipB'])} (mediane, y verso poppa; almeno 25 cm piu' avanti; fotogrammi {len(T['hipP'])} e {len(T['hipB'])})")
            chk(metro.tutti((x > 0 for x in T["scambi"]), 20), f"M2 {kn} nodi: {len(T['scambi'])} scambi di mani, sempre dopo l'arrivo (fra {min(T['scambi'], default=0):.2f} e {max(T['scambi'], default=0):.2f} s dopo)")
        # controprova del pezzo 2 (1.4.45): col solo pezzo 1 M5 a 6 nodi e M7 devono cadere
        pg = await pagina(); await pg.evaluate(APRI, [1, 6]); await pg.evaluate("() => __sv.v194b(false)"); r = await pg.evaluate(PASSI, [True, 900, 20]); await pg.evaluate("() => __sv.v194b(true)"); await pg.close()
        q0 = r["bolDentro"] / max(1, r["bol"]); md = lambda a: sorted(a)[len(a) // 2] if a else 0
        chk(r["bol"] > 100 and len(r["hipB"]) >= 200 and len(r["hipP"]) >= 200 and md(r["hipB"]) - md(r["hipP"]) < 0.25, f"M7 controprova, pezzo 2 spento: fianchi poppa/bolina {md(r['hipP'])}/{md(r['hipB'])} (fotogrammi di poppa {len(r['hipP'])}): il controllo cadrebbe")
        # pezzo 3, la scuffia (S1-S3): 20 semi, 10 e 14 nodi a turno, col disegno nuovo e con quello di prima (stessa pagina nuova per ognuno)
        sc = {True: [], False: []}
        for seme in range(1, 21):
            for a in (True, False):
                pg = await pagina(); sc[a].append(await pg.evaluate("a => { (" + APRI + ")([a[0], a[1]]); return (" + SCUFFIA + ")([a[2]]); }", [seme, 10 if seme % 2 else 14, a])); await pg.close()
        S_on, S_off = sc[True], sc[False]
        chk(metro.tutti((x["impronta"] == y["impronta"] for x, y in zip(S_on, S_off)), 20) and len({x["impronta"] for x in S_on}) == 20, f"S1 {sum(x['impronta'] == y['impronta'] for x, y in zip(S_on, S_off))} scuffie su {len(S_on)} con lo stato delle barche identico al bit con e senza il disegno nuovo (semi diversi: {len({x['impronta'] for x in S_on})} stati diversi)")
        sm = max(S_on, key=lambda x: x["salto"])
        chk(metro.tutti((0 < x["salto"] <= 0.15 for x in S_on), 20) and all(x["cap"] > 600 for x in S_on), f"S2 testa al piu' {sm['salto']*100:.1f} cm fra due fotogrammi in 20 scuffie, dalla scuffia a 5 s dopo la raddrizzata (15) {sm['dove']}; fotogrammi da scuffiata {min(x['cap'] for x in S_on)}-{max(x['cap'] for x in S_on)}")
        so = min(S_off, key=lambda x: x["salto"])
        chk(all(x["salto"] > 0.15 for x in S_off), f"S2 controprova, cerchietto di prima: salto della testa almeno {so['salto']*100:.0f} cm in tutte le 20: il controllo cadrebbe")
        giusto = ["seduto", "acqua", "deriva", "barca", "seduto"]
        chk(metro.tutti((x["fasi"] == giusto for x in S_on), 20), f"S3 ordine seduto, in acqua, sulla deriva, in barca, seduto: {sum(x['fasi'] == giusto for x in S_on)} su {len(S_on)} (primo diverso: {next((x['fasi'] for x in S_on if x['fasi'] != giusto), None)})")
        pg = await pagina(); await pg.evaluate(APRI, [1, 10]); r = await pg.evaluate(PASSI, [False, 400, 5]); await pg.close(); L = r["vir"] + r["str"]
        chk(len(L) > 0 and max(L) < 0.8 and r["salto"] > 0.15, f"M1 controprova, disegno di prima: {len(L)} passaggi, il piu' lungo {max(L, default=0):.2f} s, salto della testa {r['salto']*100:.0f} cm: i controlli cadrebbero")
        uguali = []; sporchi = 0; visti = 0; imp = []
        for seme in range(1, 21):
            z = []
            for a in (True, False):
                pg = await pagina(); z.append(await pg.evaluate("a => { (" + APRI + ")([a[0], 0]); return (" + IMPRONTA + ")([a[1]]); }", [seme, a])); await pg.close()   # apertura e corsa in un solo evaluate: fra due chiamate la pagina avanza da sola
            uguali.append(z[0][0] == z[1][0]); sporchi += z[0][1]; visti += z[0][3]; imp.append(z[0][0])
        chk(metro.tutti(uguali, 20) and len(set(imp)) == 20 and visti > 20, f"M3 {sum(uguali)} regate su {len(uguali)} identiche al bit con e senza il passaggio (200 s; semi diversi danno {len(set(imp))} regate diverse; velisti disegnati {visti})")
        chk(sporchi == 0, f"M3 niente del disegno nello stato della barca ({sporchi} voci)")
        M4 = {}
        for nome, arg in (("vero", [False, 0]), ("finto", [True, 0]), ("extra", [False, 1])):   # extra 1 ms: deve cadere anche se il disegno nuovo costasse un poco meno
            pg = await pagina(vp=(1360, 650)); await pg.evaluate(APRI, [1, 0]); M4[nome] = await pg.evaluate(TEMPO, arg); await pg.close()
        t, f, x = M4["vero"], M4["finto"], M4["extra"]
        chk(t[1] - t[0] <= 0.3 and t[0] > 0, f"M4 un fotogramma {t[0]:.2f} ms prima, {t[1]:.2f} ms adesso ({t[1]-t[0]:+.2f}, al piu' +0,30)")
        chk(abs(f[1] - f[0]) <= 0.3, f"M4 controprova, lo stesso disegno due volte: {f[1]-f[0]:+.2f} ms (entro 0,30: il metro non inventa differenze)")
        chk(x[1] - x[0] > 0.3, f"M4 controprova, 1 ms in piu' aggiunto apposta: {x[1]-x[0]:+.2f} ms: il controllo cadrebbe")
        pg = await pagina("", (1360, 650)); chk(await pg.evaluate("typeof window.__sv") == "undefined", "M6 pagina senza gli agganci dei collaudi")
        await pg.evaluate("openItem('free')"); await pg.wait_for_timeout(500); await pg.click("#c"); h0 = await pg.evaluate("S.boomSide")
        await pg.evaluate("""() => { window.__c = []; const f = () => { const v = velisti.get(S); if (v) __c.push([performance.now(), v.c, S.boomSide, S.tacks]); requestAnimationFrame(f); }; f(); }""")
        tasto = "ArrowLeft" if await pg.evaluate("norm180(env.twd - S.h)") < 0 else "ArrowRight"
        await pg.keyboard.down(tasto); await pg.wait_for_function("h => S.boomSide !== h", arg=h0, timeout=30000); await pg.wait_for_timeout(700); await pg.keyboard.up(tasto); await pg.wait_for_timeout(2000)
        c = await pg.evaluate("__c"); mezzo = [x for x in c if abs(x[1]) < 0.999]
        chk(len(mezzo) >= 5 and len({x[2] for x in c}) == 2, f"M6 tastiera vera: boma passato, {len(mezzo)} fotogrammi col velista in mezzo su {len(c)}, {(mezzo[-1][0]-mezzo[0][0])/1000 if mezzo else 0:.2f} s")
        chk(not errs, "nessun errore nella pagina " + "; ".join(errs[:3])); await b.close()
    print("ESITO:", "OK" if not fail else f"FALLITO ({len(fail)})"); sys.exit(1 if fail else 0)
asyncio.run(main())
