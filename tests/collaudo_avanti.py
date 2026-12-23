# I rivali guardano avanti (js/fantasmi.js, voce 218, 1.4.68; Deriva dalla 1.4.69). Soglie nostre, scritte prima di correre. Allenamento, 24 barche, 60 s di preparazione, seme fisso, pilota al posto del giocatore:
#  A1 Fiocco e Deriva, «guardano tutte», passo 1/60 s, e Fiocco a 1/47 s (il PC di Ale, 21 ms, oss. 189; fino a 200 s, perche' nei primi 75 cinque semi su cinque non avevano contatti da vedere; il pilota arriva a 239 s e li' l'aiuto smette): entro 75 s dal via la copia ha guardato almeno 15 volte, ha visto almeno un contatto fra rivali e ne ha risolto almeno uno (al piu' 3 semi), 0 errori
#  A2 il freno: stesso caso a passo 1/30 s (computer lento): 0 sguardi, la gara va avanti
#  A3 spenta dove non e' confermata: Deriva 24 «di oggi», Deriva 16 «tutte», Fiocco 24 «di oggi»: av218 resta null fino a 20 s dopo il via (passo 1/30 s: dove e' accesa av218 nasce subito, anche col freno, vedi A2)
#  A4 (1.4.71) prima del via, 60 s di preparazione, passo 1/60 s, fino a 1 s prima del via: Fiocco 24 «tutte» almeno 5 sguardi; Deriva 24 «tutte» nessuno (li' parte 12 s dopo il via)
# Uso: python tests/collaudo_avanti.py [A1 A2 A3 A4]   (BROWSER=firefox per Firefox)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]; BR = os.environ.get("BROWSER", "chromium"); fail = []; SOLO = [a for a in sys.argv[1:] if a in ("A1", "A2", "A3", "A4")] or ["A1", "A2", "A3", "A4"]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
CORRI = """([fio, guida, seme, dt, fine, n]) => { const sv = __sv; sv.fast(0); const cd = [...document.querySelectorAll('select')].find(x => ['60', '180'].every(v => [...x.options].some(o => o.value === v))); cd.value = '60'; cd.dispatchEvent(new Event('change')); __seed(seme); allApri(fio); document.getElementById('torDlg').close(); allSel.n = String(n || 24); allSel.guida = guida; allen = allNuovo(); allMostra(); document.getElementById('torDlg').close();
  __seed(seme * 7 + 1); openItem(["r", "a"]); const R = sv.R, t0 = R.t; let k = 0; while (R.t < fine && k++ < 60 * 400){ sv.pilota(dt); sv.run(dt, 1); }
  const a = av218; return { n: R.boats.length, v214: !!R.v214, fiocco: !!R.fiocco, t0, t: R.t, av: a && { sguardi: a.sguardi, visti: a.visti, risolti: a.risolti, lento: !!a.lento, errore: a.errore || null } }; }"""
def chk(ok, testo):
    print(("ok      " if ok else "FALLITO ") + testo, flush=True)
    if not ok: fail.append(testo)
async def main():
    async with async_playwright() as p:
        b = await getattr(p, BR).launch()
        async def corsa(*a):
            ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME); pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300); r = await pg.evaluate(CORRI, list(a)); await ctx.close()
            assert r["n"] == (a[5] if len(a) > 5 else 24) and r["fiocco"] == a[0] and r["v214"] == (a[1] == "tutte") and -61 <= r["t0"] < 0 and r["t"] >= a[4], r   # la gara e' quella chiesta ed e' corsa davvero
            return r["av"], errs, round(r["t"])
        if "A1" in SOLO:
            for fio, dt, semi, fine in ((True, 1 / 60, (6401, 6402, 6403), 75), (False, 1 / 60, (6403, 6402, 6401), 75), (True, 1 / 47, (6401, 6402, 6403), 200)):   # l'ordine dei semi: prima uno dove i contatti si vedono, per non correre a vuoto
                nome = f"A1 {'Fiocco' if fio else 'Deriva'} a {dt * 1000:.0f} ms"; visti = risolti = 0
                for i, seme in enumerate(semi):
                    av, errs, t = await corsa(fio, "tutte", seme, dt, fine); visti += av["visti"]; risolti += av["risolti"]
                    chk(av["sguardi"] >= 15 and not av["errore"] and not errs, f"{nome}, seme {seme}, gara a {t} s: {av}, errori {errs[:1]}")
                    if risolti: break
                chk(visti > 0 and risolti > 0, f"{nome}, {i + 1} semi: contatti visti {visti}, risolti {risolti}")
        if "A2" in SOLO:
            av, errs, t = await corsa(True, "tutte", 6401, 1 / 30, 30); chk(av["lento"] and av["sguardi"] == 0 and not errs, f"A2 passo 1/30 s, gara a {t} s: {av}, errori {errs[:1]}")
        for fio, guida, n in ((False, "oggi", 24), (False, "tutte", 16), (True, "oggi", 24)) if "A3" in SOLO else ():
            av, errs, t = await corsa(fio, guida, 6401, 1 / 30, 20, n); chk(av is None and not errs, f"A3 {'Fiocco' if fio else 'Deriva'} {n} «{guida}», gara a {t} s: av218 = {av}, errori {errs[:1]}")
        for fio in (True, False) if "A4" in SOLO else ():
            av, errs, t = await corsa(fio, "tutte", 6401, 1 / 60, -1); chk((av["sguardi"] >= 5 if fio else av["sguardi"] == 0) and not av["errore"] and not errs, f"A4 {'Fiocco' if fio else 'Deriva'} prima del via, a {t} s: {av}, errori {errs[:1]}")
        await b.close()
    print("ESITO: " + ("tutto ok" if not fail else f"{len(fail)} FALLITI"), flush=True)
    if fail: sys.exit(1)
asyncio.run(main())
