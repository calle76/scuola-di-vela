# Voce 214, cause degli zig-zag (21 dic, dopo la conferma; nel gioco 1.4.64 la guida nuova si accende con allSel.guida = "tutte").
# Per ogni regata a 6 barche (Deriva o Fiocco, guida di oggi e nuova, stessi semi) registra le chiamate a cede214 di ogni rivale; a ogni zig-zag (R.zzR, metro della voce 114)
# guarda i 12 s prima: che tipo di passi (nuova decisione, decisione tenuta, «non devo cedere», «libera»), quante volte la scelta nuova ha cambiato lato rispetto alla rotta
# voluta, quante volte e' cambiata la barca da evitare, quante entrate e uscite.
# Uso: python sperimentale/voce-214/diag_zz.py deriva|fiocco primo ultimo [vento]
import asyncio, json, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
CORRI = """([fio, guida, seme, tws]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); __seed(seme); sv.misti = 'principianti';
  allApri(fio); document.getElementById('torDlg').close(); allSel.n = "6"; allSel.guida = guida; allSel.vento = String(tws); allen = allNuovo(); allMostra(); document.getElementById('torDlg').close();
  __seed(seme * 7 + 1); openItem(["r", "a"]);
  const R = sv.R, me = R.boats[0], LOG = R.boats.map(() => []);
  const orig = cede214; cede214 = function(b, desired, twd, side, ai){
    const n0 = R.n214 || 0, t0 = R.n214t || 0, d0 = b.d214, h = orig(b, desired, twd, side, ai), k = R.boats.indexOf(b);
    const tipo = (R.n214 || 0) > n0 ? "N" : (R.n214t || 0) > t0 ? "T" : d0 && !b.d214 ? "X" : "F";
    LOG[k].push([+R.t.toFixed(2), tipo, Math.round(norm180(h - desired)), b.d214 && b.d214.o ? R.boats.indexOf(b.d214.o) : -1, b.d214 && b.d214.fr ? 1 : 0, Math.round(b.S.h)]);
    if (LOG[k].length > 1200) LOG[k].splice(0, 400);
    return h; };
  const zz = []; let nz = 0, k = 0;
  while (R.boats.some(b => b.fin === null && !b.dnf) && k++ < 60 * 1500){ if (me.fin === null) sv.pilota(dt); sv.run(dt, 1);
    const Z = R.zzR || []; while (nz < Z.length){ const [t, i] = Z[nz++]; if (t < 0) continue; const b = R.boats[i];
      zz.push({ t, i, leg: b.leg, log: LOG[i].filter(x => x[0] >= t - 12 && x[0] <= t), boa: (() => { const m = b.leg >= 1 && b.leg <= R.marks.length ? R.marks[b.leg - 1] : null; return m ? Math.round(Math.hypot(m.x - b.S.x, m.y - b.S.y)) : null; })() }); } }
  return { zz, n214: [R.n214 || 0, R.n214v || 0, R.n214f || 0, R.n214t || 0] }; }"""
def riassumi(e):
    L = e["log"]; nuove = [x for x in L if x[1] == "N"]
    lati = [1 if x[2] > 0 else -1 for x in nuove if x[2] != 0]; cambi = sum(1 for a, b in zip(lati, lati[1:]) if a != b)
    oo = [x[3] for x in nuove]; cambiO = sum(1 for a, b in zip(oo, oo[1:]) if a != b)
    seq = "".join(x[1] for x in L); ent = sum(1 for a, b in zip(seq, seq[1:]) if a in "FX" and b in "NT")
    if not nuove: cat = "senza decisioni nuove"
    elif cambi: cat = "la scelta cambia lato"
    elif ent >= 2: cat = "entra ed esce piu' volte"
    elif cambiO: cat = "cambia barca da evitare"
    else: cat = "altro, con decisioni nuove"
    return cat, len(nuove), cambi, cambiO, ent, sum(x[4] for x in nuove)
async def main():
    barca, a, z = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); venti = [int(sys.argv[4])] if len(sys.argv) > 4 else [6, 10, 12]
    out = ROOT / f"sperimentale/voce-214/diag/zz_{barca}_{a}_{z}.jsonl"; f = open(out, "w")
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for s in range(a, z + 1):
            for tws in venti:
                for guida in ("oggi", "tutte"):
                    ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME); pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
                    await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
                    r = await pg.evaluate(CORRI, [barca == "fiocco", guida, s, tws]); await ctx.close()
                    for e in r["zz"]: e["cat"] = riassumi(e)
                    f.write(json.dumps({"seme": s, "tws": tws, "guida": guida, "n214": r["n214"], "errori": errs[:1], "zz": r["zz"]}) + "\n"); f.flush()
                    print(s, tws, guida, len(r["zz"]), errs[:1], flush=True)
        await b.close()
asyncio.run(main())
