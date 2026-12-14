# Vento e giornata scelti nell'allenamento (1.4.40, Ale 14 dic 2026). Soglie scritte prima di provarlo.
#   V1 le 20 combinazioni (vento: a caso, leggero, 10, 12 x giornata: a caso, oggi, gira, mare, terra) cliccate nel riquadro: forza del vento e giornata della regata
#      sono quelle scelte (leggero: 6-8 nodi; a caso: 10 o 12 o 6-8, giornata qualunque; a caso + mare: mai 6-8); lato forte solo a 8 nodi o meno; 19 su 19
#   V5 (1.4.41, Ale) leggero + mare non si sceglie: scelto uno, l'altro pulsante e' spento, in tutti e due gli ordini; 10 semi con vento a caso + mare: mai 6-8 nodi
#   V2 il riquadro a 1360x650 senza eccesso in tutte le 19 combinazioni
#   V3 record: con vento o giornata scelti un arrivo valido non cambia il record e il testo lo dice; con tutto «a caso» il record cambia come prima
#   V4 0 errori della pagina
# «A caso» identico a prima: lo controllano A1 di collaudo_allenamento.py (allenamento contro torneo, al bit) e i confronti al bit dei tornei.
# Uso: python tests/collaudo_allenamento_vento.py   (BROWSER=firefox per Firefox; GIOCO=file per provare una copia del gioco)
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = pathlib.Path(os.environ.get("GIOCO", ROOT / "index.html")).as_uri()
BR = os.environ.get("BROWSER", "chromium")
bad, casi = [], {}
def chk(parte, ok, m):
    casi[parte] = casi.get(parte, 0) + 1
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
VENTI = ["caso", "leggero", "10", "12"]; GIORNI = ["caso", "oggi", "gira", "mare", "terra"]
DLG = "() => { const d = document.getElementById('torDlg'), q = d.getBoundingClientRect(); return Math.max(d.scrollHeight - d.clientHeight, d.scrollWidth - d.clientWidth, q.bottom - innerHeight, -q.top, document.documentElement.scrollHeight - innerHeight); }"
async def pagina(b):
    ctx = await b.new_context(viewport={"width": 1360, "height": 650}); pg = await ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
    await pg.goto(BASE + "#collaudo"); await pg.wait_for_timeout(400)
    await pg.evaluate("() => { localStorage.clear(); localStorage.setItem('scuolaVelaLivello', 'deriva'); }"); await pg.reload(); await pg.wait_for_timeout(400)
    await pg.evaluate("() => { __sv.lungo = true; }")   # con #collaudo le regate lunghe sono spente: la giornata e il lato forte ci sono solo li'
    return ctx, pg, errs
async def main():
    async with async_playwright() as p:
        b = await getattr(p, BR).launch(); errs_tot = []
        for v in VENTI:
            for g in GIORNI:
                if v == "leggero" and g == "mare": continue
                ctx, pg, errs = await pagina(b)
                await pg.click("#goAll"); await pg.wait_for_timeout(200)
                await pg.click(f"[data-all2='vento'][data-v='{v}']"); await pg.click(f"[data-all2='giorn'][data-v='{g}']"); await pg.wait_for_timeout(150)
                ecc = await pg.evaluate(DLG); testo = await pg.inner_text("#torBody")
                await pg.click("#allGo"); await pg.wait_for_timeout(600)
                r = await pg.evaluate("() => ({ tws: Math.round(env.tws * KN * 10) / 10, giornata, lato: campo ? campo.lato : null })")
                tws, gi = r["tws"], r["giornata"]
                ok_t = (tws in ((10, 12) if g == "mare" else (6, 7, 8, 10, 12))) if v == "caso" else (6 <= tws <= 8) if v == "leggero" else tws == int(v)
                atteso = None if g == "caso" else ("leggero" if g == "mare" and tws <= 8 else g)
                ok_g = (gi in ("gira", "mare", "terra", "oggi", "leggero")) if atteso is None else gi == atteso
                ok_l = (r["lato"] != 0) == (tws <= 8.5)
                chk("V1", ok_t and ok_g and ok_l, f"V1 vento {v}, giornata {g}: {tws} nodi, giornata «{gi}», lato {r['lato']}")
                chk("V2", ecc <= 0, f"V2 vento {v}, giornata {g}: eccesso del riquadro {ecc} px")
                errs_tot += errs; await ctx.close()
        # V5 combinazione esclusa
        for primo, secondo in ((("vento", "leggero"), ("giorn", "mare")), (("giorn", "mare"), ("vento", "leggero"))):
            ctx, pg, errs = await pagina(b)
            await pg.click("#goAll"); await pg.wait_for_timeout(200)
            await pg.click(f"[data-all2='{primo[0]}'][data-v='{primo[1]}']"); await pg.wait_for_timeout(100)
            spento = await pg.is_disabled(f"[data-all2='{secondo[0]}'][data-v='{secondo[1]}']")
            altri = await pg.evaluate("() => [...document.querySelectorAll('[data-all2]')].filter(b => b.disabled).length")
            chk("V5", spento and altri == 1, f"V5 scelto {primo[1]}: {secondo[1]} spento {spento}, pulsanti spenti {altri} (atteso 1)")
            errs_tot += errs; await ctx.close()
        venti = []
        for seme in range(1, 11):
            ctx, pg, errs = await pagina(b)
            await pg.evaluate(f"() => {{ let s = {seme}; Math.random = () => {{ s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }}; }}")
            await pg.click("#goAll"); await pg.wait_for_timeout(150)
            t0 = await pg.evaluate("() => allen.tws0")
            await pg.click("[data-all2='giorn'][data-v='mare']"); await pg.wait_for_timeout(100)
            venti.append((t0, await pg.evaluate("() => allen.regate[0].tws"))); errs_tot += errs; await ctx.close()
        chk("V5", all(t >= 10 for _, t in venti) and any(t0 <= 8 for t0, _ in venti), f"V5 vento a caso + mare, 10 semi (sorteggiato -> usato): {venti} (mai 6-8, e almeno un sorteggio leggero evitato)")
        # V3 record
        for v, g, cambia in (("10", "caso", False), ("caso", "terra", False), ("caso", "caso", True)):
            ctx, pg, errs = await pagina(b)
            await pg.click("#goAll"); await pg.wait_for_timeout(200)
            await pg.click(f"[data-all2='vento'][data-v='{v}']"); await pg.click(f"[data-all2='giorn'][data-v='{g}']"); await pg.wait_for_timeout(100)
            await pg.click("#allGo"); await pg.wait_for_timeout(500)
            r = await pg.evaluate("() => { const me = R.boats[0]; me.fin = 300; me.dsq = false; me.pp = 0; const prima = JSON.stringify(progress.best); allArrivo(); return [prima, JSON.stringify(progress.best), document.getElementById('rDoneText').textContent]; }")
            ok = (r[0] != r[1]) == cambia and (("non vale per il record" in r[2]) != cambia)
            chk("V3", ok, f"V3 vento {v}, giornata {g}: record prima {r[0]}, dopo {r[1]}; «{r[2]}»")
            errs_tot += errs; await ctx.close()
        chk("V4", not errs_tot, f"V4 errori della pagina: {errs_tot[:2]}")
        await b.close()
    if any(casi.get(k, 0) == 0 for k in ("V1", "V2", "V3", "V4", "V5")): print("ESITO: NON VALIDA (una parte senza casi)"); sys.exit(1)
    print("ESITO: " + ("OK" if not bad else f"FALLITO ({len(bad)})")); sys.exit(1 if bad else 0)
asyncio.run(main())
