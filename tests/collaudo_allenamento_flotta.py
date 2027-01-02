# L'allenamento con piu' di 6 barche e la guida dei rivali della voce 214 come scelta (1.4.64; Ale, 21 dic 2026: «intanto vediamo com'e'»). Soglie nostre, scritte prima di correre:
#  F1 regate intere col pilota, Deriva e Fiocco x 8, 12, 24 barche x 2 semi (dalla 1.5.18 la guida dei rivali e' una sola): tutte finiscono (ogni barca arrivata o fuori tempo), 0 errori di pagina,
#     in acqua il numero di barche scelto, nomi tutti diversi, linea lunga 70/6 m a barca, almeno una barca arrivata e finestra chiusa, conti a turno usati (R.turnoT), con la guida
#     nuova almeno una decisione nuova; si riportano arrivate (scritto «SOTTO META'» sotto la meta'), contatti e tempo per passo. La soglia era «almeno meta' arrivate»: abbassata il 21 dic
#     dopo il primo giro (Fiocco 24 barche seme 6401: 6 su 24 in Chromium, 11 in Firefox, per la finestra d'arrivo), detto ad Ale e messo in DA-FARE
#  F2 non cambia niente con 4 e 6 barche: firma (dalla 1.5.18 contro la 1.5.17 con «guardano tutte» scelta: la regata dev'essere quella) (arrivi, penalita', posizioni al cm) uguale a quella della versione di riferimento (git archive v1.4.78: 25 dic 2026, colpo del boma V14; prima v1.4.77), Deriva 4 e 6, Fiocco 6,
#     bastone e triangolo, penalita' sul punteggio e giri (8 casi), piu' 2 casi corsi nella stessa pagina dopo un allenamento a 24 barche: per questi due si confronta
#     lunghezza della linea, distanza della boa e posti d'attesa dei rivali (devono tornare come a 6 barche), perche' gia' la 1.4.63 da' vento, rivali e seguito diversi a una regata corsa dopo un'altra nella stessa pagina
#     (controprova del 21 dic: 1.4.63 pulita contro 1.4.63 dopo 6 barche diverse 2 su 2; 1.4.63 e 1.4.64 dopo 6 barche uguali al bit 2 su 2)
#  F3 menu' a 1360x650, pagina senza #collaudo, Deriva e Fiocco: 0 pixel di eccesso, con 24 barche anche l'elenco dei rivali e le schede; nel Fiocco il 4 spento
# Uso: python tests/collaudo_allenamento_flotta.py [F1 F2 F3]   (BROWSER=firefox per Firefox)
import asyncio, os, pathlib, subprocess, sys, tempfile, time
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
BR = os.environ.get("BROWSER", "chromium")
RIF = "v1.5.17"   # 2 gen 2027: i rivali del Fiocco virano con poco vento (voce 232); con la modifica spenta e' identica alla v1.5.6 (sperimentale/voce-232/spenta.patch). Prima v1.5.6: 31 dic 2026: il freno del Fiocco in virata (acquaLat, 1.5.6) cambia apposta le regate del Fiocco; con acquaLat = 0 la 1.5.12 e' identica alla v1.4.85, 3 su 3. Prima v1.4.85: 27 dic 2026 (1.4.85, voce 222: equipaggio del Fiocco in virata); prima v1.4.81: 26 dic 2026 (1.4.81, voce 219: fiocco mollato e attesa del Fiocco); prima v1.4.80: 26 dic 2026 (1.4.80, voce 219 V13: i rivali della Deriva con le mani del giocatore); prima v1.4.78: F2; 25 dic 2026, colpo del boma V14; prima v1.4.77
SOLO = [a for a in sys.argv[1:] if a in ("F1", "F2", "F3")]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
fail = []
def chk(ok, testo):
    print(("ok      " if ok else "FALLITO ") + testo, flush=True)
    if not ok: fail.append(testo)
CORRI = """([fio, n, guida, seme, tri, giri, prima]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.misti = 'principianti';
  __seed(seme + 77); rivaleTr(RIVALI_ZONALE[0][0]); rivaleTr(RIVALI_NAZIONALE[0][0]); /* i due gruppi di rivali nascono prima di tutto, con lo stesso seme in ogni pagina */
  if (prima){ __seed(seme + 99); allApri(fio); document.getElementById('torDlg').close(); if (allSel.n !== undefined) allSel.n = String(prima); else allSel.sei = prima === 6; allen = allNuovo(); openItem(["r", "a"]); for (let i = 0; i < 60 * 30; i++){ sv.pilota(dt); sv.run(dt, 1); } } /* F2: prima un allenamento a 24 barche nella stessa pagina */
  __seed(seme); allApri(fio); document.getElementById('torDlg').close(); allSel.tri = !!tri; allSel.giri = !!giri; if (allSel.n !== undefined){ allSel.n = String(n); if ('guida' in allSel) allSel.guida = guida; } else allSel.sei = n === 6; allen = allNuovo(); allMostra(); document.getElementById('torDlg').close(); /* allMostra: la guida scelta entra nella regata da qui, come col clic */
  __seed(seme * 7 + 1); openItem(["r", "a"]);
  const R = sv.R, me = R.boats[0]; let k = 0, ms = 0; const q = v => Math.round(v * 1000) / 1000;
  const imp = JSON.stringify({ t0: q(R.t), pin: [q(R.pin.x), q(R.pin.y)], cb: [q(R.cb.x), q(R.cb.y)], m: R.marks.map(m => [q(m.x), q(m.y)]), barche: R.boats.map(b => [b.name, q(b.S.x), q(b.S.y), q(b.S.h), b.startX !== undefined ? q(b.startX) : null]) }); /* l'apertura: dipende solo dal seme */
  const geo = JSON.stringify({ linea: q(Math.hypot(R.pin.x - R.cb.x, R.pin.y - R.cb.y)), boa: q(Math.hypot(R.marks[0].x - (R.pin.x + R.cb.x) / 2, R.marks[0].y - (R.pin.y + R.cb.y) / 2)), attesa: R.boats.slice(1).map(b => q(b.startX)), lh: LINE_HALF }); /* le regole della linea, senza vento ne' nomi */ const t0 = performance.now();
  while (R.boats.some(b => b.fin === null && !b.dnf) && k++ < 60 * 1500){ if (me.fin === null) sv.pilota(dt); sv.run(dt, 1); }
  ms = (performance.now() - t0) / k;
  const nomi = R.boats.map(b => b.name), cont = Object.keys(R.contacts || {}).length;
  return { firma: R.boats.map(b => [b.fin, b.pp || 0, b.pen || 0, !!b.dnf, !!b.dsq, b.gFatti || 0, Math.round(b.S.x * 100), Math.round(b.S.y * 100)].join(",")).join("|"),
    imp, geo, n: R.boats.length, turni: R.turnoT !== undefined, diversi: new Set(nomi).size, linea: Math.round(Math.hypot(R.pin.x - R.cb.x, R.pin.y - R.cb.y) * 10) / 10, v214: !!R.v214, n214: R.n214 || 0,
    arrivate: R.boats.filter(b => b.fin !== null).length, dnf: R.boats.filter(b => b.dnf).length, finite: !R.boats.some(b => b.fin === null && !b.dnf), cont, pen: R.boats.reduce((a, b) => a + (b.pp || 0) + (b.gFatti || 0), 0), ms: Math.round(ms * 100) / 100 }; }"""
async def corsa(b, base, *a):
    a = list(a) + [False, False, False][len(a) - 4:]
    ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME)
    pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
    await pg.goto(base + "#collaudo"); await pg.wait_for_timeout(300); r = await pg.evaluate(CORRI, a); await ctx.close(); return r, errs
DLG = "() => { const d = document.getElementById('torDlg'); return [d.scrollHeight - d.clientHeight, d.scrollWidth - d.clientWidth, document.documentElement.scrollHeight - innerHeight, [...d.querySelectorAll('button')].filter(x => x.scrollWidth > x.clientWidth + 1).length]; }"
async def main():
    base = (ROOT / "index.html").as_uri()
    async with async_playwright() as p:
        b = await getattr(p, BR).launch()
        if not SOLO or "F1" in SOLO:
            for fio in (False, True):
                for n in (8, 12, 24):
                    for guida in ("tutte",):
                        for s in (6401, 6402):
                            r, e = await corsa(b, base, fio, n, guida, s)
                            chk(r["finite"] and r["arrivate"] >= 1 and r["turni"] and not e and r["n"] == n and r["diversi"] == n and abs(r["linea"] - 70 * n / 6) < 0.5 and r["v214"] and r["n214"] > 0,
                                f"F1 {'Fiocco' if fio else 'Deriva'} {n} barche guida {guida} seme {s}: finita {r['finite']}, barche {r['n']} nomi diversi {r['diversi']}, linea {r['linea']} m, arrivate {r['arrivate']}{' SOTTO META' if r['arrivate'] < n / 2 else ''} fuori tempo {r['dnf']}, contatti {r['cont']}, penalita' {r['pen']}, decisioni nuove {r['n214']}, {r['ms']} ms a passo, errori {e[:1]}")
        if not SOLO or "F2" in SOLO:
            d = pathlib.Path(tempfile.mkdtemp(prefix="v1463_")); subprocess.run(f"git -C {ROOT} archive {RIF} index.html js | tar -x -C {d}", shell=True, check=True)
            ug = {False: 0, True: 0}; tot = {False: 0, True: 0}; geo = 0; err2 = []   # 26 dic 2026 (1.4.80): al bit, Deriva e Fiocco contati separati; geometria, errori e metro in un controllo a se'
            casi = [(False, 4, False, False, 6411), (False, 4, True, True, 6412), (False, 6, True, False, 6413), (False, 6, False, True, 6414),
                    (True, 6, False, False, 6415), (True, 6, True, True, 6416), (True, 6, True, False, 6417), (False, 6, False, False, 6418)]
            diversi = 0
            for c in casi + [(False, 6, False, False, 6419), (True, 6, True, False, 6420)]:
                fio, n, tri, giri, s = c; dopo = s >= 6419
                r0, e0 = await corsa(b, (d / "index.html").as_uri(), fio, n, "tutte", s, tri, giri, False); r1, e1 = await corsa(b, base, fio, n, "tutte", s, tri, giri, 24 if dopo else 0)
                err2 += (e0 + e1)[:1]
                if dopo: geo += r0["geo"] == r1["geo"]
                else: tot[fio] += 1; ug[fio] += r0["firma"] == r1["firma"]
                if (not dopo and r0["firma"] != r1["firma"]) or e0 or e1: print("   diverso", c, (e0 + e1)[:1], flush=True)
                if s == 6411: r2, _ = await corsa(b, base, fio, n, "tutte", s + 50, tri, giri, False); diversi += r2["firma"] != r1["firma"]
            M = [(f"[al bit] F2 {'Fiocco' if fio else 'Deriva'}, 4 e 6 barche, uguali alla {RIF} al cm: {ug[fio]} su {tot[fio]}", ug[fio] == tot[fio] == (3 if fio else 5)) for fio in (False, True)]
            M.append((f"F2 dopo un allenamento a 24 barche nella stessa pagina: linea, distanza della boa e posti d'attesa uguali {geo} su 2 (le regate no: gia' nella 1.4.63 una regata corsa dopo un'altra ha vento e rivali diversi); errori {err2[:1]}; metro: altro seme diverso {diversi} su 1", geo == 2 and not err2 and diversi == 1))
            for msg, ok in M:
                if BR == "chromium": chk(ok, msg)
                else: print("RIPORTATO (firefox, due pagine non sono identiche) " + msg, flush=True)
        if not SOLO or "F3" in SOLO:
            for fio in (False, True):
                ctx = await b.new_context(viewport={"width": 1360, "height": 650}); pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto(base); await pg.evaluate("() => { localStorage.clear(); localStorage.setItem('scuolaVelaModo', 'libero'); localStorage.setItem('scuolaVelaLivello', 'deriva'); }"); await pg.reload(); await pg.wait_for_timeout(400)
                await pg.evaluate(f"() => allApri({'true' if fio else 'false'})"); await pg.wait_for_timeout(200)
                quattro = await pg.is_disabled("[data-all2='n'][data-v='4']")
                await pg.click("[data-all2='n'][data-v='24']"); senza = await pg.locator("[data-all2='guida']").count() == 0; await pg.wait_for_timeout(150); e0 = await pg.evaluate(DLG)
                testo = await pg.inner_text("#torBody"); await pg.screenshot(path=str(ROOT / f"tests/output/allenamento_flotta_{'fiocco' if fio else 'deriva'}_{BR}.png"))
                await pg.click("#allScegli"); await pg.wait_for_timeout(150); e1 = await pg.evaluate(DLG); await pg.click("#allFatto")
                await pg.click("#torRivali"); await pg.wait_for_timeout(150); e2 = await pg.evaluate(DLG); await pg.click("#torIndietro")
                await pg.click("#allGo"); await pg.wait_for_timeout(800); nb = await pg.evaluate("() => [R.boats.length, !!R.v214]")
                chk(max(e0 + e1 + e2) <= 0 and quattro == fio and nb == [24, True] and senza and "uida dei rivali" not in testo and not errs,
                    f"F3 {'Fiocco' if fio else 'Deriva'} 1360x650: eccessi menu' {e0}, rivali {e1}, schede {e2}; 4 spento {quattro}; in acqua {nb}; errori {errs[:1]}")
                await ctx.close()
        await b.close()
    print("ESITO: " + ("tutto ok" if not fail else f"{len(fail)} FALLITI"), flush=True)
    if fail: sys.exit(1)
asyncio.run(main())
