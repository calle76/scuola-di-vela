# Il rivale che per cedere veniva addosso (1.4.63, voce 207, docs/PROPOSTA-VOCE-207.md; oss. 182, regata di Ale del 20/12/2026). Soglie scritte nella proposta; G3 aggiunta dopo la revisione.
#  G1 scena vera di 613,9 s (Grigia) e G2 di 1062,4 s (Blu): le due barche rifanno le posizioni registrate (rivale_addosso_scene.json) fino a 6 s dal contatto, poi il rivale lo guida il gioco e Ale continua come
#     nel file; 20 varianti (posizioni +-0,3 m, prue +-2 gradi). Il rivale gira verso Ale di almeno 10 gradi al piu' in un quarto dei casi di quando V207A e' spenta (controprova: almeno 5 su 20)
#  G3 affiancate e parallele a 3 m, chi cede vuole andare via: dopo 6 s gli scafi sono ad almeno 5 m (la prima stesura restava ferma sulla prua, a 3 m; passa anche con V207A spenta: difende solo da quel difetto). In G2 i contatti sono 0 anche senza V207A: li' conta solo se gira
#  G4 la giuria sul contatto di 1062,4 s: con la rotta «in mente» di Blu la colpa e' di Blu per la 16; controprova, V207B spenta: Ale, 11
# Uso: [BROWSER=firefox] python tests/collaudo_rivale_addosso.py
import asyncio, json, os, pathlib, random, subprocess, sys
from playwright.async_api import async_playwright
from guida_vecchia import GUIDA_VECCHIA
QUI = pathlib.Path(__file__).resolve().parent; U = (QUI.parent / "index.html").as_uri(); DATI = json.loads((QUI / "rivale_addosso_scene.json").read_text()); NV = 20; ko = 0
SEME = "(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"
# 20 dic 2026 (revisione): allNuovo() sorteggia la guida dei rivali e l'angolo in poppa (ai.down) decide G1: senza seme «gira» andava da 1 a 19 su 20. Ogni variante ha il suo seme (un rivale diverso), lo stesso con V207A spenta e accesa
APRI = "(s) => { delete progress.rivali; __sv.fast(0); __seed(s); simTime = 0; LUNGO = true; allSel.chi = []; allSel.tri = allSel.giri = false; allFio = true; allen = allNuovo(); Object.assign(allen.regate[0], { tri: false, giri: false, tws: 8, wind: 180 }); openItem(['r', 'a']); }"
con = lambda scena: "a => { (" + APRI + ")(a[0]); return (" + scena + ")(a[1]); }"
def chk(ok, t):
    global ko; print(("OK   " if ok else "NO   ") + t, flush=True); ko += not ok
PULISCI = """const pulisci = (leg, w, kn) => { setGusts(0); setShifts(null); shiftDeg = 0; env.twd = w; env.tws = kn / KN; R.prec = {}; R.r16 = {}; R.zona = {}; R.contacts = {}; R.phase = "race"; R.boats.forEach((b, i) => { for (const k of ["storiaH", "storiaS", "sgV", "tackP", "tGybe"]) delete b[k];
  b.leg = leg; b.fin = null; b.dnf = b.ocs = b.virando = b.manovra = false; b.cedeA = b.cm = b.hp114 = b.cedeDa = b.rottaU = b.ndCede = b.stacca = null; if (i > 1){ b.S.x = 5000 + 300 * i; b.S.y = 5000; b.S.u = 0; } }); };
  const lib = (a, b) => -polySep(hullWorld(a), hullWorld(b), a.x, a.y, b.x, b.y).pen, sotto = r => { r.side = sgn(norm180(windAt(r.S.x, r.S.y).twd - r.S.h)) || 1; r.tackP = r.side; r.boardT = 0; Object.assign(r.S, { r: 0, vl: 0, heel: 5, boomSide: -r.side, capsized: false }); const m = R.boats[0]; r.cm = { o: m, da: R.t - 3 }; r.cedeA = m; r.cedeDa = R.t - 3; r.cedeH = r.S.h; r.info = passoBarca(r.S, r.ctl, windAt(r.S.x, r.S.y), 0); };"""
SCENA = "([D, sc, A]) => {" + PULISCI + """ V207A = A; pulisci(D.leg, D.vento, D.nodi); const me = R.boats[0], r = R.boats[1], dt = 0.05, da = D.t - 6; let h0 = null, verso = 0, dmin = 1e9, n = 0;
  const metti = (b, q, s) => Object.assign(b.S, { x: q[0] + s[0], y: q[1] + s[1], h: norm360(q[2] + s[2]), u: q[3] });
  for (let k = 0; k <= 280; k++){ const t = D.t - 14 + k * dt, i = Math.min(139, Math.floor(k / 2)), f = k / 2 - i, mez = (a, b) => [a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]), a[2] + f * norm180(b[2] - a[2]), a[3]]; R.t = t; simTime += dt; metti(me, mez(D.fot[i][1], D.fot[i + 1][1]), sc[0]);
    if (t < da) metti(r, mez(D.fot[i][2], D.fot[i + 1][2]), sc[1]); else { if (h0 === null){ h0 = r.S.h; sotto(r); } stepAI(r, dt); n++; verso = Math.max(verso, norm180(r.S.h - h0) * Math.sign(norm180(bearingTo(r.S, me.S) - h0))); dmin = Math.min(dmin, lib(r.S, me.S)); }
    aggiornaVirate(); aggiornaPrecedenze(); if (dmin <= 0) break; }
  V207A = true; return { verso, dmin, n }; }"""
PARALLELE = "([A, lato]) => {" + PULISCI + """ V207A = A; pulisci(1, 0, 10); R.t = 100; const me = R.boats[0], r = R.boats[1], dt = 0.05, h = lato * 90; Object.assign(me.S, { x: 0, y: 300, h: norm360(h), u: 2 }); Object.assign(r.S, { x: 0, y: 297, h: norm360(h), u: 2 }); sotto(r); const d0 = lib(r.S, me.S), vuole = norm360(h - lato * 20);
  for (let k = 0; k < 120; k++){ R.t += dt; simTime += dt; const nd = cedeAvv1b(r, vuole, 0, r.side, r.ai), g = norm180(nd - r.S.h); r.S.h = norm360(r.S.h + Math.max(-ACCOSTA * dt, Math.min(ACCOSTA * dt, g))); for (const b of [me, r]){ b.S.x += Math.sin(b.S.h * D2R) * 2 * dt; b.S.y -= Math.cos(b.S.h * D2R) * 2 * dt; } }
  V207A = true; return [d0, lib(r.S, me.S)]; }"""
GIURIA = "([D, B]) => {" + PULISCI + """ V207B = B; pulisci(6, D.vento, D.nodi); const a = R.boats[0], b = R.boats[1]; D.fot.forEach((q, k) => { R.t = q[0]; [a, b].forEach((x, i) => Object.assign(x.S, { x: q[i + 1][0], y: q[i + 1][1], h: q[i + 1][2], u: q[i + 1][3] })); b.ndCede = D.fot[Math.min(140, k + 15)][2][2]; aggiornaVirate(); aggiornaPrecedenze(); });
  const c = chiCede1516(a, b); V207B = true; return [c.cede.me ? "Ale" : "rivale", c.regola]; }"""
async def main():
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); pg = await b.new_page(viewport={"width": 1360, "height": 650}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.add_init_script(SEME); await pg.goto(U + "?prova#collaudo"); await pg.wait_for_timeout(400); await pg.evaluate("() => { window.requestAnimationFrame = () => 0; __sv.fast(0); }"); await pg.evaluate(GUIDA_VECCHIA)   # 1.5.18: V207A e' un pezzo della guida di prima; con quella nuova il rivale non gira addosso nemmeno con V207A spenta (0 su 20)
        # 1.4.75 (voce 219): le due scene sono registrate con la barca di prima; con la tabella nuova l'angolo di poppa dei rivali cambia e la controprova girava a vuoto (0 e 2 su 20). Qui la tabella della 1.4.74
        await pg.evaluate("t => { const V = new Function(t + '; return { ROT_POL, ROT_POL_F };')(); Object.assign(ROT_POL, V.ROT_POL); Object.assign(ROT_POL_F, V.ROT_POL_F); }", subprocess.run(["git", "-C", str(QUI.parent), "show", "v1.4.74:js/rotta-dati.js"], capture_output=True, text=True, check=True).stdout)
        for nome, D in zip(("G1", "G2"), DATI):
            ris = {}
            for A in (False, True):
                r = []
                for v in range(NV): j = random.Random(v); sc = [[j.uniform(-.3, .3), j.uniform(-.3, .3), j.uniform(-2, 2)] if v else [0, 0, 0] for _ in range(2)]; r.append(await pg.evaluate(con(SCENA), [1 + v, [D, sc, A]]))
                ris[A] = [sum(x["verso"] >= 10 for x in r), sum(x["dmin"] <= 0 for x in r), min(x["n"] for x in r)]
            chk(ris[False][0] >= 5 and ris[False][2] > 0, f"{nome} {D['chi']}, controprova V207A spenta: gira verso Ale {ris[False][0]} su {NV}, contatti {ris[False][1]}"); chk(ris[True][0] <= ris[False][0] / 4 and ris[True][1] <= ris[False][1], f"{nome} {D['chi']}: gira verso Ale {ris[True][0]} su {NV}, contatti {ris[True][1]}")
        for lato in (1, -1): r = await pg.evaluate(con(PARALLELE), [1, [True, lato]]); chk(r[0] < 3 and r[1] >= 5, f"G3 parallele, scafi da {r[0]:.1f} a {r[1]:.1f} m dopo 6 s")
        s, c = [await pg.evaluate(con(GIURIA), [1, [DATI[1], B]]) for B in (False, True)]; chk(c == ["rivale", 16], f"G4 giuria: {c}"); chk(s == ["Ale", 11], f"G4 controprova, V207B spenta: {s}"); chk(not errs, f"errori {errs[:2]}"); await b.close()
asyncio.run(main()); print("ESITO:", "OK" if not ko else f"FALLITO ({ko})"); sys.exit(1 if ko else 0)
