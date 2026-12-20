# Voce 207, criteri W1-W3: le scene vere della regata di Ale del 20/12 (docs/PROPOSTA-VOCE-207.md). Le barche rifanno le posizioni registrate fino a PRIMA s dal contatto; da li' la barca del rivale la guida
# il gioco (stepAI), Ale e le altre continuano la registrazione. Si guarda di quanto il rivale ha girato verso Ale (giro netto dalla prua all'inizio) e il contatto degli scafi.
# La prua di Ale nell'ultimo secondo e' quella registrata: con la guida nuova e' solo un testimone. W3: la giuria coi numeri registrati, con e senza la rotta «in mente» (ndCede = prua di 1,5 s dopo).
# Uso: .venv-collaudi/bin/python sperimentale/voce-207/scene.py [--varianti 40]
import asyncio, math, pathlib, random, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tests")); sys.path.insert(0, str(ROOT))
from rigiudica_lettura import leggi, interp
from playwright.async_api import async_playwright
NV = int(sys.argv[sys.argv.index("--varianti") + 1]) if "--varianti" in sys.argv else 40; F = ROOT / "registrazioni" / "regata-20261220-0808-intera.txt"
SCENE = [(1062.39, "Blu", 6), (1062.39, "Blu", 3), (613.90, "Grigia", 6), (613.90, "Grigia", 3)]; ALTRI = ["Rossa", "Verde", "Blu", "Viola", "Grigia"]; KN = 1.943844
MEM = float(sys.argv[sys.argv.index("--mem") + 1]) if "--mem" in sys.argv else 0   # da quanti secondi il rivale sta gia' cedendo ad Ale quando comincia la guida; 0: niente memoria
if "--solo" in sys.argv: SCENE = [x for x in SCENE if x[1] == sys.argv[sys.argv.index("--solo") + 1]]
JS = """([fot, leg, chi, quando, A, B, vento, MEM]) => { V207A = A; V207B = B; const dt = 0.05, r = R.boats[chi]; setGusts(0); setShifts(null); shiftDeg = 0; env.twd = vento[0]; env.tws = vento[1] / KN; R.prec = {}; R.r16 = {}; R.zona = {}; R.contacts = {}; R.phase = "race";
  R.boats.forEach((b, i) => { b.leg = leg; b.fin = null; b.dnf = false; b.ocs = false; b.storiaS = []; b.virando = false; b.sgV = undefined; b.cedeA = b.cm = b.hp114 = b.cedeDa = b.rottaU = b.ndCede = b.stacca = null; b.manovra = false; b.wp = null; });
  let h0 = null, verso = 0, tocca = false, dmin = 1e9, cede = 0, n = 0; const metti = (b, q) => Object.assign(b.S, { x: q[0], y: q[1], h: q[2], u: q[3] });
  for (const q of fot){ R.t = q[0]; simTime += dt; const ai = R.t >= quando; R.boats.forEach((b, i) => { if (b === r && ai) return; metti(b, q[1][i]); b.side = sgn(norm180(windAt(b.S.x, b.S.y).twd - b.S.h)) || 1; });
    if (ai){ if (h0 === null){ h0 = r.S.h; r.S.r = 0; r.S.heel = 5; r.S.boomSide = -r.side; r.boardT = 0; r.tackP = r.side; /* la memoria della manovra che il file mostra in corso («cede:Tu») */ if (MEM){ r.cm = { o: R.boats[0], da: R.t - MEM }; r.cedeA = R.boats[0]; r.cedeDa = R.t - MEM; r.cedeH = r.S.h; } r.info = passoBarca(r.S, r.ctl, windAt(r.S.x, r.S.y), 0); } stepAI(r, dt);
      const me = R.boats[0], br = norm180(bearingTo(r.S, me.S) - h0); verso = Math.max(verso, norm180(r.S.h - h0) * Math.sign(br)); n++; cede += r.cedeA === me; const p = polySep(hullWorld(r.S), hullWorld(me.S), r.S.x, r.S.y, me.S.x, me.S.y).pen; dmin = Math.min(dmin, -p); if (p >= 0) tocca = true; }
    aggiornaVirate(); aggiornaPrecedenze(); if (tocca) break; }
  return { verso: +verso.toFixed(1), tocca, dmin: +dmin.toFixed(2), cede, n, h: +r.S.h.toFixed(0) }; }"""
GIU = """([fot, chi, B]) => { V207B = B; const r = R.boats[chi]; R.prec = {}; R.r16 = {}; R.boats.forEach(b => { b.leg = 6; b.fin = null; b.dnf = false; b.storiaS = []; b.virando = false; b.sgV = undefined; b.ndCede = null; }); R.phase = "race"; R.zona = {};
  fot.forEach((q, k) => { R.t = q[0]; R.boats.forEach((b, i) => Object.assign(b.S, { x: q[1][i][0], y: q[1][i][1], h: q[1][i][2], u: q[1][i][3] })); r.ndCede = fot[Math.min(fot.length - 1, k + 30)][1][chi][2]; aggiornaVirate(); aggiornaPrecedenze(); });
  const c = chiCede1516(R.boats[0], r); return [c.cede.name, c.regola]; }"""
def fotogrammi(tr, t, da, j=None, chi=None):
    out = []; nomi = ["Tu"] + ALTRI; T = {n: sorted(set(tr[n])) for n in nomi}; s = {n: (j.uniform(-.3, .3), j.uniform(-.3, .3), j.uniform(-2, 2)) if j and n in ("Tu", chi) else (0, 0, 0) for n in nomi}
    for k in range(int(round(da / .05)) + 41):
        q = t - da + .05 * k; riga = []
        for n in nomi:
            v = interp(T[n], q)
            if v is None: return None
            riga.append([v[0] + s[n][0], v[1] + s[n][1], (v[2] + s[n][2]) % 360, v[3]])
        out.append([round(q, 2), riga])
    return out
async def main():
    _, _, tr, _ = leggi(F)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto((ROOT / "index.html").as_uri() + "?prova#collaudo"); await pg.wait_for_timeout(400)
        await pg.evaluate("() => { __sv.fast(0); LUNGO = true; allSel.chi = []; allSel.tri = allSel.giri = false; allFio = true; allen = allNuovo(); Object.assign(allen.regate[0], { tri: false, giri: false, tws: 8, wind: 180 }); openItem(['r', 'a']); }")
        for t, chi, pr in SCENE:
            i = 1 + ALTRI.index(chi); a, z = t - 3, t; vv = [x[5] for x in tr["Tu"] if a <= x[0] <= z]; w = math.degrees(math.atan2(sum(math.sin(math.radians(x)) for x in vv), sum(math.cos(math.radians(x)) for x in vv))) % 360
            for A in (False, True):
                r = []
                for v in range(NV): r.append(await pg.evaluate(JS, [fotogrammi(tr, t, 14, random.Random(v) if v else None, chi), 3 if t < 1000 else 6, i, t - pr, A, True, [w, 9.8 if t > 1000 else 8.3], MEM]))
                print(f"{t} {chi}, guida del gioco da {pr} s prima, A {'si' if A else 'no'}: gira verso Ale di 10 gradi o piu' {sum(x['verso'] >= 10 for x in r)} su {len(r)}, contatti {sum(x['tocca'] for x in r)}, stava cedendo {sum(x['cede'] > 0 for x in r)}, scafi piu' vicini (mediana) {sorted(x['dmin'] for x in r)[len(r)//2]} m, vento {w:.0f}", flush=True)
        for B in (False, True): print("W3 giuria, B", "si" if B else "no", await pg.evaluate(GIU, [fotogrammi(tr, 1062.39, 14)[:-40], 3, B]))
        print("errori", errs[:2]); await b.close()
asyncio.run(main())
