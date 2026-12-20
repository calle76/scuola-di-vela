# Voce 207, criterio W8: i contatti veri delle registrazioni rigiudicati con e senza V207B. La rotta «in mente» di un rivale non e' nel file: si approssima con la sua prua di 1,5 s dopo, solo negli istanti
# in cui il file lo segna «cede:». Vento vero istante per istante, regola 18 spenta, come tests/rigiudica_registrazioni.py. Si contano solo i contatti con regola registrata 10-16 o senza regola.
# Uso: .venv-collaudi/bin/python sperimentale/voce-207/rigiudica_207.py
import asyncio, bisect, collections, glob, math, pathlib, re, sys
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]; sys.path.insert(0, str(QUI))
from rigiudica_lettura import leggi, interp
from playwright.async_api import async_playwright
CASO = """([snap, twR, B]) => { V207B = B; __sv.r18(false); const a = R.boats[0], b = R.boats[1], tw = windAt(0, 0).twd; shiftSt = {}; R.prec = {}; R.r16 = {}; R.zona = {}; R.phase = "race"; R.boats.slice(2).forEach((x, k) => { x.S.x = 5000 + 300 * k; x.S.y = 5000; });
  for (const x of R.boats){ for (const k of ["storiaH", "storiaS", "tkP", "virP", "sgV"]) delete x[k]; x.virando = x.ocs = x.sconta = false; x.ndCede = null; }
  for (const q of snap){ R.t = q[0]; shiftDeg = norm180(q[9] - twR); const g = (tw - twR) * D2R, c = Math.cos(g), s = Math.sin(g), p = (x, y) => [x * c - y * s, x * s + y * c], [ax, ay] = p(q[1], q[2]), [bx, by] = p(q[5], q[6]), h = z => norm360(z + tw - twR);
    Object.assign(a.S, { x: ax, y: ay, h: h(q[3]), u: q[4] }); Object.assign(b.S, { x: bx, y: by, h: h(q[7]), u: q[8] }); a.ndCede = q[10] === null ? null : h(q[10]); b.ndCede = q[11] === null ? null : h(q[11]); aggiornaVirate(); aggiornaPrecedenze(); }
  const r = chiCede1516(a, b); shiftSt = null; shiftDeg = 0; __sv.r18(true); V207B = true; return [r.cede === a ? 0 : 1, r.regola]; }"""
med = lambda v: math.degrees(math.atan2(sum(math.sin(math.radians(x)) for x in v), sum(math.cos(math.radians(x)) for x in v))) % 360
async def main():
    visti = set(); n = cam = colp = conc = 0; righe = []
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300); await pg.evaluate("() => { __sv.fast(0); __sv.openItem(['r', 3]); }")
        for f in sorted(glob.glob(str(ROOT / "registrazioni" / "regata-*.txt"))):
            ini, ver, tr, ev = leggi(f)
            if not any(e[4] for e in ev): continue
            ced = collections.defaultdict(list)
            for l in open(f, encoding="utf8", errors="replace"):
                q = l.split()
                if len(q) > 9 and q[0] == "B" and "cede:" in l: ced[q[2]].append(float(q[1]))
            for t, n1, n2, colpa, reg in ev:
                k = (ini, round(t, 1), n1, n2)
                if k in visti or not reg or not 10 <= reg <= 16: continue
                visti.add(k); T = [sorted(set(tr[x])) for x in (n1, n2)]; snap = []
                if not all(T): continue
                for i in range(141):
                    z = t - 14 + .1 * i; a, b = interp(T[0], z), interp(T[1], z); w = [r[5] for X in T for r in X[max(0, bisect.bisect_left(X, (z - .5,))):bisect.bisect_left(X, (z + .5,))]]
                    if a is None or b is None or not w: snap = None; break
                    nd = []
                    for nome, X in zip((n1, n2), T):
                        c = ced[nome]; j = bisect.bisect_left(c, z - .15); v = interp(X, min(z + 1.5, t)); nd.append(v[2] if j < len(c) and c[j] <= z + .15 and v else None)
                    snap.append([z, *a, *b, med(w), *nd])
                if not snap: continue
                twR = med([q[9] for q in snap]); A, B = [await pg.evaluate(CASO, [snap, twR, x]) for x in (False, True)]; n += 1; nomi = (n1, n2); conc += nomi[A[0]] == colpa and A[1] == int(reg)
                if A != B: cam += 1; colp += A[0] != B[0]; righe.append(f"{pathlib.Path(f).name[7:20]} v{ver} t={t:.1f} {n1}-{n2}: registrato {colpa} {reg:g} | senza B {nomi[A[0]]} {A[1]} | con B {nomi[B[0]]} {B[1]}")
        await br.close()
    print("\n".join(righe)); print(f"contatti rigiudicati {n}, senza B uguali al registrato {conc}; con B cambia il verdetto in {cam}, il colpevole in {colp}; errori {errs[:2]}")
asyncio.run(main())
