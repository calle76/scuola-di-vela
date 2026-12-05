# Immagini per il criterio V della voce 137, tappa 1 (5 dic 2026): un calo e una raffica messi accanto alla barca, vista allontanata, Chromium e Firefox. Serve la patch sperimentale/voce-137/t1.patch applicata.
# Uso: python sperimentale/voce-137/foto.py cartella_di_uscita
import asyncio, os, pathlib, sys
ROOT = pathlib.Path("/home/callle/scuola-di-vela"); OUT = pathlib.Path(sys.argv[1])
SEME = (ROOT / "tests/esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
JS = """async (seme) => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  sv.cali(true, 3, false); sv.fast(0); sel('aiLevel', 'esperti'); sel('cdSel', '60'); window.confirm = () => true; sv.lungo = true; sv.opt.coachReg = false;
  semina(); sv.torApri(); document.getElementById('torGo').click(); sv.rot.spento = true; semina(); sv.simTime = 0; sv.openItem(["r", "t"]);
  const R = sv.R, me = R.boats[0];
  for (let i = 0; i < 60 * 70; i++){ sv.pilota(1 / 60); sv.run(1 / 60, 1); }
  const to = (envTws => 0)(); const g = gusts; const tw = (sv.envTwd() + 180) * Math.PI / 180, ax = Math.sin(tw), ay = -Math.cos(tw), px = -ay, py = ax;
  g.length = 0; /* solo per la foto: un calo a sinistra della barca, una raffica a destra, acqua normale in mezzo */
  g.push({ x: me.S.x - px * 130, y: me.S.y - py * 130, r: 100, k: -0.18, sh: 0, age: 10, ttl: 999, life: 1, calo: true });
  g.push({ x: me.S.x + px * 130, y: me.S.y + py * 130, r: 100, k: 0.3, sh: 0, age: 10, ttl: 999, life: 1 });
  userZoom = ZMIN; camZoom = ZMIN; for (let i = 0; i < 30; i++) sv.frame(1 / 60);
  return true; }"""
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        for nome in ("chromium", "firefox"):
            br = await getattr(p, nome).launch(); pg = await br.new_page(viewport={"width": 1360, "height": 650}); await pg.add_init_script(SEME)
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
            await pg.evaluate(JS, 7003); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / f"cali-{nome}.png")); await br.close()
asyncio.run(main())
