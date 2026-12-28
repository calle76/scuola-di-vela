# Tutte le finestre della carriera di prova, in ordine, dalla pagina iniziale alla seconda stagione: stampa i testi (finestre.txt) e salva le immagini in $TMPDIR/voce224-foto. La prima tappa la corre il computer (percorso corto), le altre hanno risultati inventati.
import asyncio, os, pathlib, random
from playwright.async_api import async_playwright
from comune import pagina
OUT = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "voce224-foto"; OUT.mkdir(exist_ok=True)
CORRI = """() => { const dt = 1 / 60, me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 900) RIPpasso(dt, 6); panel(); finShow(); return [me.fin, R.up, R.penList.length]; }"""
def righe(rnd, forza, toc, giri):
    ris = [{"fin": round(500 + rnd.uniform(0, 100) * (1 - forza), 1), "pp": 0}] + [{"fin": round(500 + rnd.uniform(0, 100), 1), "pp": 0} for _ in range(5)]
    for r in ris[1:]:
        if rnd.random() < toc: r["c"] = rnd.choice(["s", "t"])
    c = sum(r.get("c", "") == "t" for r in ris[1:])
    if c: ris[0]["g" if giri else "pp"] = c * (2 if giri else 1)
    return ris
async def main():
    rnd = random.Random(5)
    async with async_playwright() as p:
        b = await p.chromium.launch(); ctx, pg = await pagina(b)
        async def foto(nome, sel=None):
            await pg.wait_for_timeout(200); await pg.screenshot(path=str(OUT / f"{nome}.png"))
            t = await pg.evaluate("s => { const e = s ? document.querySelector(s) : [...document.querySelectorAll('dialog[open]')].pop() || document.body; return e ? e.innerText : ''; }", sel); print(f"== {nome}\n{t}\n", flush=True)
        await pg.evaluate("() => { __seed(7); LUNGO = false; setModo('carriera'); progress.brevetto = { data: '1/12/2026' }; saveProgress(); livello = 'deriva'; showMenu(); }"); await foto("01-benvenuto-in-deriva")
        await pg.evaluate("() => { document.querySelectorAll('dialog[open]').forEach(d => d.close()); torApri(); }"); await foto("02-finestra-torneo")
        await pg.evaluate("() => { const x = [...document.querySelectorAll('#torBody button')].find(b => /tagione/.test(b.textContent)); x && x.click(); }"); await foto("03-stagione-da-cominciare")
        await pg.evaluate("() => document.querySelectorAll('dialog[open]').forEach(d => d.close())")
        await pg.evaluate("() => { __seed(11); LUNGO = false; opt.countdown = 60; setModo('carriera'); progress.brevetto = { data: '1/12/2026' }; progress.dvBenvenuto = 'x'; livello = 'deriva'; progress.stagione = ivnStagione(); saveProgress(); showMenu(); torApri(); }"); await foto("05-tappa-1-prima")
        await pg.evaluate("() => document.getElementById('torGo').click()"); await foto("06-istruzioni-regata", "#briefOv")
        await pg.evaluate("() => { const x = document.querySelector('#briefOv button'); x && x.click(); }"); print(await pg.evaluate(CORRI)); await foto("07-fine-regata-1", "#finOv")
        await pg.evaluate("() => $('finTor').click()"); await foto("08-dopo-regata-1")
        await pg.evaluate("() => document.getElementById('torGo').click()"); await pg.evaluate("() => { const x = document.querySelector('#briefOv button'); x && x.click(); }"); print(await pg.evaluate(CORRI)); await foto("09-fine-regata-2", "#finOv")
        await pg.evaluate("() => $('finTor').click()"); await foto("10-fine-tappa-1")
        await pg.evaluate("() => { document.querySelectorAll('dialog[open]').forEach(d => d.close()); showMenu(); torApri(); }"); await foto("11-prima-tappa-2")
        for t in range(3):
            await pg.evaluate("() => { document.querySelectorAll('dialog[open]').forEach(d => d.close()); const T = torNuovo(progress.stagione); tor = progress.torneo = T; }")
            for k in range(2): await pg.evaluate("r => torRegistra(r)", righe(rnd, .75, .25, False))
        await pg.evaluate("() => { tor = null; stMostra(''); $('torDlg').open || $('torDlg').showModal(); }"); await foto("12-circuito-dopo-4-tappe")
        await pg.evaluate("() => { document.querySelectorAll('dialog[open]').forEach(d => d.close()); torApri(); }"); await foto("13-finale-prima")
        ok = await pg.evaluate("() => !!progress.finale")
        if ok:
            await pg.evaluate("() => { document.querySelectorAll('dialog[open]').forEach(d => d.close()); const T = torNuovoFinale(); tor = progress.torneo = T; }")
            for k in range(4): await pg.evaluate("r => torRegistra(r)", righe(rnd, .55, .2, k >= 2))
            await pg.evaluate("() => { torMostra(''); $('torDlg').open || $('torDlg').showModal(); }"); await foto("14-finale-dopo")
        await pg.evaluate("() => { tor = null; document.querySelectorAll('dialog[open]').forEach(d => d.close()); torApri(); }"); await foto("15-inverno")
        await pg.evaluate("() => { const x = document.getElementById('invSi'); x && x.click(); }"); await foto("16-inverno-risposta")
        await pg.evaluate("() => { const x = document.getElementById('invAvanti') || document.getElementById('stInizia') || document.getElementById('stCreaN') || document.getElementById('stCrea'); x && x.click(); }"); await foto("17-seconda-stagione")
        print("pulsanti:", await pg.evaluate("() => [...document.querySelectorAll('#torBody button')].map(b => b.id + ':' + b.textContent.trim())"))
        await pg.evaluate("() => { const x = document.getElementById('stInizia'); x && x.click(); }"); await foto("18-seconda-stagione-tappa-1")
        await b.close()
asyncio.run(main())
