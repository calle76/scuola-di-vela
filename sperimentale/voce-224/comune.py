# Voce 224, pezzi comuni alle prove: numeri a caso con seme, apertura della pagina. Il gioco si legge soltanto; il prototipo (riprova.js) si aggiunge alla pagina.
import asyncio, pathlib
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; window.__rng = () => s; })();"""
async def pagina(browser, coda="?prova"):
    """una pagina nuova, come la carica un giocatore (senza #collaudo), col prototipo aggiunto"""
    ctx = await browser.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME); pg = await ctx.new_page()
    pg.on("dialog", lambda d: asyncio.ensure_future(d.accept())); pg.on("pageerror", lambda e: print("ERRORE", e))
    await pg.goto((ROOT / "index.html").as_uri() + coda); await pg.add_script_tag(path=str(QUI / "riprova.js")); return ctx, pg
