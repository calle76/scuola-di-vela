# Foto delle bozze della voce 198: python foto.py CARTELLA (due larghezze; caso normale a 6 barche e caso peggiore: 24 barche, Fiocco, tutti i dati attivi)
import asyncio, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "tests")); OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(exist_ok=True); sys.argv = sys.argv[:1]
from playwright.async_api import async_playwright
import collaudo_protesta as C
async def una(b, nome, fio, n, tutti, larga, sec):
    ctx, pg, e = await C.pagina(b, (R / "index.html").as_uri() + "#collaudo"); await pg.evaluate(C.APRI, [fio, n, False, 7001, False, "oggi"])
    await pg.evaluate("s=>{for(let k=0;k<60*s;k++){__sv.pilota(1/60);__sv.run(1/60,1)}}", sec)
    if tutti: await pg.evaluate("()=>{document.querySelectorAll('#instr div').forEach(d=>{d.hidden=false;d.style.display='flex'})}")
    if larga: await pg.evaluate("l=>{window.__larga=l[0];window.__finta=l[1]}", [larga, 11 if n > 12 else 3]); await pg.add_script_tag(path=str(R / "sperimentale/voce-198/bozza.js"))
    await pg.evaluate("()=>{dispatchEvent(new Event('resize'))}"); await pg.wait_for_timeout(500); r = None
    if larga: await pg.evaluate("()=>{const f=requestAnimationFrame;window.requestAnimationFrame=()=>0}"); await pg.wait_for_timeout(100); r = await pg.evaluate("()=>__bozza()")
    await pg.screenshot(path=str(OUT / (nome + ".png"))); print(nome, r, e[:1], flush=True); await ctx.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        await asyncio.gather(*[una(b, *x) for x in [("260-sei", True, 6, False, 260, 200), ("260-peggiore", True, 24, True, 260, 190), ("300-peggiore", True, 24, True, 300, 190)]]); await b.close()
asyncio.run(main())
