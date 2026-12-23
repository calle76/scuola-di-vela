# Preferenze salvate (1.4.70, oss. 193). Pagina senza #collaudo, comandi usati come un giocatore, poi pagina ricaricata.
#   P1 fantasma, layline, vista e barra, preparazione tornano com'erano (comando a schermo e valore usato dal gioco); P2 scelte dell'allenamento, guida «guardano tutte» compresa, fino alla regata aperta (R.v214, 24 barche);
#   P3 la scotta automatica non si salva; P4 senza cambiare niente non si scrive niente; P5 salvataggio rovinato: valori di sempre, nessun errore; P6 la prova e il gioco pubblico sono separati; P7 con #collaudo si parte dai valori di sempre.
# Uso: python collaudo_preferenze.py   (BROWSER=firefox per Firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
BASE = (pathlib.Path(__file__).resolve().parents[1] / "index.html").as_uri(); bad = []; n = 0
def chk(ok, m):
    global n
    n += 1; print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
STATO = """() => ({ ghost: opt.ghost, cGhost: $('showGhost').checked, lay: opt.layline, cLay: $('laySel').value, view: opt.view, cView: [...document.querySelectorAll('#viewMode button')].find(b => b.getAttribute('aria-pressed') === 'true').dataset.v,
  cd: opt.countdown, cCd: $('cdSel').value, auto: opt.autoSheet, cAuto: $('autoSheetOpt').checked, all: { ...allSel }, salvato: localStorage.getItem('scuolaVelaPreferenze'), prova: localStorage.getItem('prova.scuolaVelaPreferenze') })"""
async def main():
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); ctx = await b.new_context(viewport={"width": 1360, "height": 650}); errs = []; pg = None
        async def apri(coda=""):   # scheda chiusa e riaperta, stesso browser: come il giocatore che torna
            nonlocal pg
            if pg: await pg.close(run_before_unload=False)
            pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(BASE + coda); await pg.wait_for_timeout(300); return await pg.evaluate(STATO)
        z = await apri(); chk(z["ghost"] and z["salvato"] is None, "P4 pagina nuova: valori di sempre, niente scritto")
        await pg.mouse.click(5, 5); z0 = await pg.evaluate(STATO); chk(z0["salvato"] is None, "P4 un clic a vuoto non scrive niente")
        altra = next(v for v in await pg.evaluate("() => [...$('laySel').options].map(o => o.value)") if v != z["lay"]); vista = next(v for v in await pg.evaluate("() => [...document.querySelectorAll('#viewMode button')].map(o => o.dataset.v)") if v != z["view"])
        await pg.evaluate("() => $('setDlg').showModal()")
        await pg.uncheck("#showGhost"); await pg.evaluate("v => { const e = $('laySel'); e.value = v; e.dispatchEvent(new Event('change', { bubbles: true })); }", altra); await pg.click(f"#viewMode button[data-v='{vista}']"); await pg.check("#autoSheetOpt"); await pg.evaluate("() => $('setDlg').close()")
        await pg.evaluate("() => allApri(true)")
        await pg.click("[data-all2='n'][data-v='24']"); await pg.click("[data-all2='guida'][data-v='tutte']"); await pg.click("[data-all2='vento'][data-v='10']")
        await pg.evaluate("() => { opt.countdown = 60; $('cdSel').value = '60'; }"); await pg.click("#allMenu")
        z = await apri()
        chk(z["ghost"] is False and z["cGhost"] is False, f"P1 fantasma spento dopo aver ricaricato: {z['ghost']}, casella {z['cGhost']}"); chk(z["lay"] == z["cLay"] == altra, f"P1 layline «{altra}»: {z['lay']}, elenco {z['cLay']}")
        chk(z["view"] == z["cView"] == vista, f"P1 vista «{vista}»: {z['view']}, pulsante {z['cView']}"); chk(z["cd"] == 60 and z["cCd"] == "60", f"P1 preparazione: {z['cd']} s, elenco {z['cCd']}")
        chk(z["auto"] is False and z["cAuto"] is False, "P3 la scotta automatica riparte spenta"); chk((z["all"]["n"], z["all"]["guida"], z["all"]["vento"]) == ("24", "tutte", "10"), f"P2 scelte dell'allenamento: {z['all']}")
        await pg.evaluate("() => allApri(true)"); await pg.click("#allGo"); await pg.wait_for_timeout(300); r = await pg.evaluate("() => [R.boats.length, !!R.v214, R.cd]"); chk(r == [24, True, 60], f"P2 regata aperta: {r}")
        z = await apri("?prova"); chk(z["ghost"] is False, "P6 la prova aperta la prima volta copia le preferenze pubbliche")
        await pg.evaluate("() => $('setDlg').showModal()"); await pg.check("#showGhost"); z = await pg.evaluate(STATO); chk('"ghost":true' in z["prova"] and '"ghost":false' in z["salvato"], "P6 un cambio nella prova non tocca il gioco pubblico")
        z = await apri("#collaudo"); chk(z["ghost"] and z["all"]["guida"] == "oggi" and z["cd"] == 180, "P7 con #collaudo valori di sempre")
        for t in ("{rotto", "null", "3", '{"opt":{"ghost":"no","layline":"boh","view":5,"countdown":7},"all":{"n":"99","guida":"x","vento":"leggero","giorn":"mare","tri":1}}', '{"opt":null,"all":null}'):
            await pg.evaluate("t => localStorage.setItem('scuolaVelaPreferenze', t)", t); z = await apri(); a = z["all"]
            chk(z["ghost"] and z["cd"] == 180 and z["lay"] == "regate" and a["n"] is None and a["guida"] == "oggi" and a["giorn"] == "caso" and a["tri"] is False, f"P5 salvataggio rovinato {t[:22]}: valori di sempre")
        chk(not errs, f"errori di pagina: {errs[:2]}"); await b.close()
    print(f"\ncontrolli {n}, falliti {len(bad)}"); sys.exit(bool(bad) or n != 18)
asyncio.run(main())
