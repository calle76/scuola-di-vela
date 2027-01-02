# I rivali guardano avanti (js/fantasmi.js, voce 218, 1.4.68; Deriva dalla 1.4.69). Soglie nostre, scritte prima di correre. Allenamento, 24 barche, 60 s di preparazione, seme fisso, pilota al posto del giocatore:
#  A1 Fiocco e Deriva, «guardano tutte», passo 1/60 s, e Fiocco a 1/47 s (il PC di Ale, 21 ms, oss. 189; fino a 200 s, perche' nei primi 75 cinque semi su cinque non avevano contatti da vedere; il pilota arriva a 239 s e li' l'aiuto smette): entro 75 s dal via la copia ha guardato almeno 15 volte, ha visto almeno un contatto fra rivali e ne ha risolto almeno uno (al piu' 3 semi), 0 errori
#  A2 il freno: stesso caso a passo 1/30 s (computer lento): 0 sguardi, la gara va avanti
#  A3 spenta dove non e' confermata (dalla 1.5.18 la guida «di oggi» la mette solo il collaudo): Deriva 24 «di oggi», Deriva 16 «tutte», Fiocco 24 «di oggi»: av218 resta null fino a 20 s dopo il via (passo 1/30 s: dove e' accesa av218 nasce subito, anche col freno, vedi A2)
#  A4 (1.4.71) prima del via, 60 s di preparazione, passo 1/60 s, fino a 1 s prima del via: Fiocco 24 «tutte» almeno 5 sguardi; Deriva 24 «tutte» nessuno (li' parte 12 s dopo il via)
#  A5 (1.4.73, oss. 192) chi e' oltre la linea e deve cedere non sceglie la bolina (che poi rientri lo dice la misura, §9.36): 60 scene ferme (R.t = 40, b a 60 m oltre la linea sulle due mure, un'altra barca a 12-20 m che arriva di lato, le altre lontane), rotta voluta a 160 gradi dal vento
#     sull'altra mura. Si guarda la prua di cede214 dove decide lei (d214): Fiocco 24 «tutte», in anticipo: mai sotto 90 gradi dal vento; le stesse scene non in anticipo: qualcuna sotto 90 (se no la prova non distingue); Deriva: in anticipo e no, uguali. Almeno 10 scene decise
#  A6 (1.4.74, boe sbagliate, §9.37) una barca sola attorno alla boa di disimpegno, Fiocco 24 «tutte», passo 1/30 s (li' «guardano avanti» e' spento dal freno), 10 partenze a 6 nodi e 10 a 14, sopra e sotto la boa, a destra e a sinistra: tutte la girano entro 90 s e nessuna passa dal lato sbagliato
# RADICE=cartella: collauda una copia del gioco (mutanti: la 1.4.72 deve fallire A5, la 1.4.73 A6)
# Uso: python tests/collaudo_avanti.py [A1 A2 A3 A4 A5 A6]   (BROWSER=firefox per Firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parents[1]).resolve(); BR = os.environ.get("BROWSER", "chromium"); fail = []; SOLO = [a for a in sys.argv[1:] if a in ("A1", "A2", "A3", "A4", "A5", "A6")] or ["A1", "A2", "A3", "A4", "A5", "A6"]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
CORRI = """([fio, guida, seme, dt, fine, n]) => { const sv = __sv; sv.fast(0); const cd = [...document.querySelectorAll('select')].find(x => ['60', '180'].every(v => [...x.options].some(o => o.value === v))); cd.value = '60'; cd.dispatchEvent(new Event('change')); __seed(seme); allApri(fio); document.getElementById('torDlg').close(); allSel.n = String(n || 24); allen = allNuovo(); allMostra(); allen.regate[0].v214 = guida === 'tutte'; document.getElementById('torDlg').close();
  __seed(seme * 7 + 1); openItem(["r", "a"]); const R = sv.R, t0 = R.t; let k = 0; while (R.t < fine && k++ < 60 * 400){ sv.pilota(dt); sv.run(dt, 1); }
  const a = av218; return { n: R.boats.length, v214: !!R.v214, fiocco: !!R.fiocco, t0, t: R.t, av: a && { sguardi: a.sguardi, visti: a.visti, risolti: a.risolti, lento: !!a.lento, errore: a.errore || null } }; }"""
SCENE = """(fio) => { const sv = __sv; sv.fast(0); __seed(6401); allApri(fio); document.getElementById('torDlg').close(); allSel.n = "24"; allen = allNuovo(); allMostra(); document.getElementById('torDlg').close(); openItem(["r", "a"]);
  const R = sv.R, B = R.boats, b = B[1], o = B[2], out = []; R.t = 40; for (const x of B){ x.leg = 1; x.ocs = false; x.goStart = false; x.virando = null; const [X, Y] = fromWF(900 + 60 * B.indexOf(x), 600); x.S.x = X; x.S.y = Y; }
  const metti = (x, X, Y, h, u) => { const [a, c] = fromWF(X, Y); Object.assign(x.S, { x: a, y: c, h: norm360(h), u }); x.d214 = null; x.t214 = null; x.nd214 = null; x.u214 = null; x.cedeA = null; x.cedeDa = null; x.rottaU = null; x.leg = 1; x.virando = null; };
  for (const lato of [1, -1]) for (const d of [12, 16, 20]) for (const k of [0, 1, 2, 3, 4]) for (const v of [2, 3]){ const q = [];
    for (const ocs of [true, false]){ metti(b, 0, -60, env.twd - lato * 60, 2.5); const g = (env.twd - lato * 60 + lato * (k - 2) * 30) * Math.PI / 180;
      metti(o, 0, 0, env.twd + lato * 50, v); o.S.x = b.S.x + Math.sin(g) * d; o.S.y = b.S.y - Math.cos(g) * d; b.leg = o.leg = 0; b.ocs = ocs;
      const h = cede214(b, norm360(env.twd + lato * 160), env.twd, lato, b.ai); q.push(b.d214 ? Math.round(Math.abs(norm180(env.twd - h))) : null); }
    out.push(q); }
  return { n: B.length, fiocco: !!R.fiocco, v214: !!R.v214, out }; }"""
BOA = """([tws, punti]) => { const sv = __sv, dt = 1 / 30, out = []; sv.fast(0); sv.lungo = true;
  for (const [dx, dy] of punti){ __seed(77); allApri(true); document.getElementById('torDlg').close(); Object.assign(allSel, { n: "24", tri: false, giri: false, sei: true, chi: [] }); allen = allNuovo(); Object.assign(allen.regate[0], { v214: true, tri: false, giri: false, tws, wind: 0 }); openItem(["r", "a"]);
    const R = sv.R, b = R.boats[1]; R.t = 200; R.phase = 'race'; R.boats.forEach((x, i) => { if (i > 1){ x.dnf = true; x.ocs = false; x.S.x += 5000 + 100 * i; } }); R.boats[0].S.x += 3000; R.boats[0].ocs = false; R.boats[0].leg = 1;
    const [mx, my] = toWF(R.marks[1].x, R.marks[1].y), [x, y] = fromWF(mx + dx, my + dy); Object.assign(b.S, { x, y, h: norm360(windAt(x, y).twd + (dx < 0 ? 90 : -50)), u: 2, vl: 0, r: 0, heel: 0, heelRate: 0 });
    Object.assign(b, { leg: 2, ocs: false, rnd: 0, rndA: undefined, rp: 0, p2: false, goStart: true, wrongMarks: 0, pen: 0, gDebt: 0, tLinea: 5, fin: null });
    let f = null; while (R.t < 290 && f === null){ sv.run(dt, 1); if (b.leg !== 2) f = Math.round(R.t - 200); }
    out.push({ da: [dx, dy], t: f, w: b.wrongMarks || 0, n: R.boats.length, si: p216() && !!R.dis }); }
  return out; }"""
def chk(ok, testo):
    print(("ok      " if ok else "FALLITO ") + testo, flush=True)
    if not ok: fail.append(testo)
async def main():
    async with async_playwright() as p:
        b = await getattr(p, BR).launch()
        async def corsa(*a):
            ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME); pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300); r = await pg.evaluate(CORRI, list(a)); await ctx.close()
            assert r["n"] == (a[5] if len(a) > 5 else 24) and r["fiocco"] == a[0] and r["v214"] == (a[1] == "tutte") and -61 <= r["t0"] < 0 and r["t"] >= a[4], r   # la gara e' quella chiesta ed e' corsa davvero
            return r["av"], errs, round(r["t"])
        if "A1" in SOLO:
            for fio, dt, semi, fine in ((True, 1 / 60, (6401, 6402, 6403), 75), (False, 1 / 60, (6434, 6433, 6436), 75), (True, 1 / 47, (6401, 6402, 6403), 200)):   # l'ordine dei semi: prima uno dove i contatti si vedono, per non correre a vuoto; 24 dic, 1.4.75: con la barca nuova Deriva 6401-6403 senza contatti, provati 6404-6415: 8 su 12 ne hanno; 25 dic, 1.4.76: di nuovo zero sui tre scelti, provati 12 semi (6404-6418): 6 con contatti, 4 con contatti risolti; 26 dic, 1.4.80: Deriva 6405, 6412, 6407 senza mosse tentate; al loro posto 6434 (risolve nei due browser), 6433 e 6436; cercati 6431-6438 in Firefox (6 su 8 con contatti, 5 risolti)
                nome = f"A1 {'Fiocco' if fio else 'Deriva'} a {dt * 1000:.0f} ms"; visti = risolti = 0
                for i, seme in enumerate(semi):
                    av, errs, t = await corsa(fio, "tutte", seme, dt, fine); visti += av["visti"]; risolti += av["risolti"]
                    chk(av["sguardi"] >= 15 and not av["errore"] and not errs, f"{nome}, seme {seme}, gara a {t} s: {av}, errori {errs[:1]}")
                    if risolti: break
                chk(visti > 0 and risolti > 0, f"{nome}, {i + 1} semi: contatti visti {visti}, risolti {risolti}")
        if "A2" in SOLO:
            av, errs, t = await corsa(True, "tutte", 6401, 1 / 30, 30); chk(av["lento"] and av["sguardi"] == 0 and not errs, f"A2 passo 1/30 s, gara a {t} s: {av}, errori {errs[:1]}")
        for fio, guida, n in ((False, "oggi", 24), (False, "tutte", 16), (True, "oggi", 24)) if "A3" in SOLO else ():
            av, errs, t = await corsa(fio, guida, 6401, 1 / 30, 20, n); chk(av is None and not errs, f"A3 {'Fiocco' if fio else 'Deriva'} {n} «{guida}», gara a {t} s: av218 = {av}, errori {errs[:1]}")
        for fio in (True, False) if "A4" in SOLO else ():
            av, errs, t = await corsa(fio, "tutte", 6401, 1 / 60, -1); chk((av["sguardi"] >= 5 if fio else av["sguardi"] == 0) and not av["errore"] and not errs, f"A4 {'Fiocco' if fio else 'Deriva'} prima del via, a {t} s: {av}, errori {errs[:1]}")
        for fio in (True, False) if "A5" in SOLO else ():
            ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME); pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300); r = await pg.evaluate(SCENE, fio); await ctx.close(); assert r["n"] == 24 and r["fiocco"] == fio and r["v214"], r
            D = [q for q in r["out"] if None not in q]; su = sum(q[0] < 90 for q in D); no = sum(q[1] < 90 for q in D); div = sum(q[0] != q[1] for q in D)
            chk(len(D) >= 10 and not errs and (su == 0 and no > 0 if fio else div == 0), f"A5 {'Fiocco' if fio else 'Deriva'}: scene decise {len(D)} su {len(r['out'])}, di bolina in anticipo {su}, non in anticipo {no}, diverse {div}, errori {errs[:1]}")
        for tws in (6, 14) if "A6" in SOLO else ():
            ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME); pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300); r = await pg.evaluate(BOA, [tws, [[x, y] for x in (-25, -10, 0, 10, 25) for y in (-6, 15)]]); await ctx.close(); assert len(r) == 10 and all(q["n"] == 24 and q["si"] for q in r), r
            male = [(q["da"], q["t"], q["w"]) for q in r if q["w"] or q["t"] is None]; chk(not male and not errs, f"A6 {tws} nodi: {len(r)} partenze attorno alla boa di disimpegno, sbagliate o mai girate {len(male)} {male[:4]}, errori {errs[:1]}")
        await b.close()
    print("ESITO: " + ("tutto ok" if not fail else f"{len(fail)} FALLITI"), flush=True)
    if fail: sys.exit(1)
asyncio.run(main())
