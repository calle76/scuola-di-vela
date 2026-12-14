# M2 della voce 186 (docs/PROPOSTA-ALLENAMENTO-MISTI.md): con tutti i rivali forzati a un livello (__sv.misti) l'allenamento è identico al bit a quello della 1.4.41
# (livello col pulsante, allSel.esp), stesso seme. 20 regate per livello. Uso: python m2.py cartella_della_1.4.41
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
VECCHIA = pathlib.Path(sys.argv[1]).resolve()
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
CORRI = """([seme, esp, nuova]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.store = 'scuolaVelaSim.v1'; sv.skipBrief = true; __seed(seme);
  Object.assign(allSel, { tri: seme % 2 === 0, giri: seme % 3 === 0, sei: seme % 4 >= 2, esp, chi: [] }); if (nuova) sv.misti = esp ? 'esperti' : 'principianti';
  allen = allNuovo(); __seed(seme * 7 + 1); openItem(["r", "a"]); const R = sv.R, me = R.boats[0]; let n = 0;
  while (R.boats.some(b => b.fin === null && !b.dnf) && n++ < 60 * 1500){ if (me.fin === null) sv.pilota(dt); sv.run(dt, 1); }
  return R.boats.map(b => [b.name, b.fin, b.pp || 0, b.pen || 0, !!b.dnf, Math.round(b.S.x * 100), Math.round(b.S.y * 100)].join(",")).join("|"); }"""
async def corsa(b, base, a):
    ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME); pg = await ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(base.as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
    r = await pg.evaluate(CORRI, a); await ctx.close(); return r, errs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); ug = tot = 0; note = []
        for esp in (False, True):
            for s in range(9101, 9121):
                v, e1 = await corsa(b, VECCHIA / "index.html", [s, esp, False]); n, e2 = await corsa(b, ROOT / "index.html", [s, esp, True])
                tot += 1; ug += v == n and not e1 and not e2
                if v != n or e1 or e2: note.append((esp, s, (e1 + e2)[:1]))
        await b.close()
    print(f"M2 {'PASSA' if ug == tot == 40 else 'NO   '} allenamento a livello forzato identico alla 1.4.41: {ug} su {tot}; diversi {note[:5]}")
asyncio.run(main())
