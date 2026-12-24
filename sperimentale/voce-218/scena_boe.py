# Voce 218, scena costruita: una barca sola (le altre fuori gara) messa in una griglia di punti attorno alla boa di disimpegno, sul lato 2, Fiocco 24 «guardano tutte».
# Conta chi gira la boa entro 90 s, in quanto, con quanti passaggi dal lato sbagliato. Uso: scena_boe.py [--patch file] [--vento 6,14] [--leg 2]
import asyncio, json, os, pathlib, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]; A = sys.argv[1:]; arg = lambda n, d=None: A[A.index(n) + 1] if n in A else d
J = """([tws, leg, punti]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true; window.confirm = () => true;
  const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }; const out = [];
  for (const [dx, dy, h, o, rp, largo] of punti){ semina(77); allSel.tri = false; allSel.giri = false; allSel.sei = true; allSel.n = '24'; allSel.guida = 'tutte'; allSel.chi = []; allFio = true; allen = allNuovo();
    Object.assign(allen.regate[0], { v214: true, tri: false, giri: false, tws, wind: 0 }); openItem(["r", "a"]); const R = sv.R, b = R.boats[1], me = R.boats[0];
    if (R.boats.length !== 24 || !p216()) throw new Error('scena sbagliata'); R.t = 200; R.phase = 'race'; R.boats.forEach((x, i) => { if (i > 1){ x.dnf = true; x.ocs = false; x.S.x += 5000 + 100 * i; } }); me.S.x += 3000; me.ocs = false; me.leg = 1;
    const m = R.marks[leg - 1], [mx, my] = toWF(m.x, m.y), [x, y] = fromWF(mx + dx, my + dy); Object.assign(b.S, { x, y, h: norm360(windAt(x, y).twd + h), u: 2, vl: 0, r: 0, heel: 0, heelRate: 0 }); b.leg = leg; b.ocs = false; b.rnd = 0; b.rndA = undefined; b.rp = rp; if (largo) b.ai.up = 57; b.p2 = false; b.rOff = o; b.goStart = true; b.wrongMarks = 0; b.pen = 0; b.gDebt = 0; b.tLinea = 5; b.fin = null;
    const t0 = R.t, tr = []; let f = null; while (R.t < t0 + 90 && f === null){ sv.run(dt, 1); if (b.leg !== leg) f = +(R.t - t0).toFixed(1); if (Math.round((R.t - t0) * 60) % 120 === 0){ const [a, c] = toWF(b.S.x, b.S.y); tr.push([Math.round(a - mx), Math.round(c - my), b.rp]); } }
    out.push({ dx, dy, h, o: [o, rp, largo], t: f, w: b.wrongMarks || 0, sc: b.S.capsized ? 1 : 0, tr }); }
  return out; }"""
ESITI = []
async def main():
    from playwright.async_api import async_playwright
    d = pathlib.Path(tempfile.mkdtemp(prefix="sc_")); shutil.copy(ROOT / "index.html", d); shutil.copy(ROOT / "CHANGELOG.md", d); shutil.copytree(ROOT / "js", d / "js")
    if arg("--patch"): subprocess.run(["patch", "-s", "-p1", "-d", str(d), "-i", str(pathlib.Path(arg("--patch")).resolve())], check=True)
    f = d / 'js/fantasmi.js'; t = f.read_text(encoding='utf8'); assert t.count('AVANTI218 = true') == 1; f.write_text(t.replace('AVANTI218 = true', 'AVANTI218 = false'), encoding='utf8')   # una barca sola: niente da guardare avanti
    P = [[dx, dy, 90 if dx < 0 else -50, (dx + dy) % 6, 0, dy == 15] for dx in (-25, -10, 0, 10, 25) for dy in (-6, 5, 15, 30)] + [[-3, -2, 90, 0, 0, 0], [-5, -2, 90, 4, 0, 0], [-3, -2, 90, 5.9, 0, 1], [-15, -10, 90, 2, 2, 0], [-30, -25, 90, 3, 2, 0], [0, 20, -50, 5.9, 0, 1]]   # le ultime sei dal revisore: vicine e a sinistra, gia' in cerca del punto 2, principiante largo (57 gradi)
    async with async_playwright() as p:
        venti = [int(v) for v in arg("--vento", "6,14").split(",")]
        async def uno(w, P):
            br = await p.chromium.launch(); q = await br.new_page(viewport={"width": 1360, "height": 650}); er = []; q.on("pageerror", lambda e: er.append(str(e))); await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); r = await q.evaluate(J, [w, int(arg("--leg", "2")), P]); await br.close(); return w, r, er
        K = 4 // len(venti) or 1   # al piu' 4 browser insieme: il PC ha 6 processori e scalda; ogni partenza ha il suo seme, dividerle non cambia l'esito
        parti = await asyncio.gather(*[uno(w, P[k::K]) for w in venti for k in range(K)])
        for w in venti:
            r = [x for a, z, _ in parti if a == w for x in z]; er = [e for a, _, z in parti if a == w for e in z]
            ok = [x for x in r if x["t"] is not None]; tt = sorted(x["t"] for x in ok); print(f"{w} nodi: {len(r)} partenze, girata entro 90 s {len(ok)}, tempo mediano {tt[len(tt) // 2] if tt else -1:.0f} s, massimo {tt[-1] if tt else -1:.0f}; con passaggi sbagliati {sum(x['w'] > 0 for x in r)} (in tutto {sum(x['w'] for x in r)}), scuffie {sum(x['sc'] for x in r)}, errori {er[:1]}")
            if "--tracce" in A: [print("   ", x["dx"], x["dy"], x["h"], x["o"], x["t"], x["w"], x["tr"]) for x in r if x["w"] or x["t"] is None]
            ESITI.extend(r)
    shutil.rmtree(d); male = sum(x['w'] > 0 or x['t'] is None for x in ESITI); print('ESITO:', 'OK' if not male else f'{male} partenze su {len(ESITI)} sbagliano o non girano'); sys.exit(bool(male))
if __name__ == "__main__": asyncio.run(main())
