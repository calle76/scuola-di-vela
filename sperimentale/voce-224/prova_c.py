# Prova C: dopo una prova rifatta la regata vera e' intatta? Prima tappa della stagione corta (?prova, carriera), percorso corto. Due pagine gemelle con lo stesso seme: una chiude la regata e basta,
# l'altra fa la prova della partenza e torna. Devono essere uguali: testo finale, classifica, penalita', moviola, rotta ottimale, salvataggio. Poi la pagina chiusa a meta' della prova: la regata c'e', una volta sola.
# Corsa e prova stanno nello STESSO evaluate: nei secondi fra due evaluate la pagina pesca numeri a caso e il salvataggio cambia anche senza prova (2 rossi su 10, 28 dic). Uso: prova_c.py primo_seme ultimo_seme
import asyncio, os, sys, time
from playwright.async_api import async_playwright
from comune import pagina
CORRE = """seme => { const dt = 1 / 60; __seed(seme); benvSkip = true; setModo('carriera'); progress.brevetto = progress.brevetto || { data: "x" }; progress.stagione = ivnStagione(); saveProgress(); LUNGO = false; opt.countdown = 60;
  const T = torNuovo(progress.stagione); tor = progress.torneo = T; saveProgress(); __seed(seme); openItem(["r", "t"]); RIPpasso(dt, 9); window.F = RIP.foto(); const me = R.boats[0]; let via = null;
  while (me.fin === null && !me.dnf && R.t < 900){ RIPpasso(dt, 9); if (via === null && me.leg >= 1 && !me.ocs) via = R.t; } finShow();
  return { via, fin: me.fin, dnf: me.dnf, up: R.up, ris: progress.torneo.ris.length, foto: JSON.stringify(progress).length }; }"""
PROVA = """fino => { const dt = 1 / 60; RIP.comincia(F, { fatto: () => false, fallito: () => "", misura: null }); const me = R.boats[0]; let via = null; const s0 = JSON.stringify(progress);
  while (R.t < fino){ RIPpasso(dt, 0); if (via === null && me.leg >= 1 && !me.ocs) via = R.t; } return { via, t: R.t, salvato: JSON.stringify(progress) === s0, ris: progress.torneo ? progress.torneo.ris.length : -1 }; }"""
FINALE = "() => ({ testo: $('finText').textContent, lista: $('finList').textContent, pen: $('finPen').textContent, aperto: !$('finOv').hidden, dec: $('finDecTxt').textContent, film: riv.all.length, segni: JSON.stringify(riv.segni), ultimo: JSON.stringify(riv.all[riv.all.length - 1]) })"
ROTTA = "() => { const r = rotCalcola(); return JSON.stringify(r, (k, v) => typeof v === 'number' ? +v.toFixed(6) : v === undefined ? null : v).slice(0, 200000); }"
async def main():
    da, a = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time(); bene = 0
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(da, a + 1):
            due = []
            for con in (False, True):
                ctx, pg = await pagina(b)
                poi = "(" + PROVA + ")(25); RIP.torna();" if con else "torChiudi(); panel(); finShow();"
                await pg.evaluate("s => { (" + CORRE + ")(s); " + poi + " }", s)
                due.append([await pg.evaluate(FINALE), await pg.evaluate(ROTTA), await pg.evaluate("() => JSON.stringify(progress)")]); await ctx.close()
            u = [x == y for x, y in zip(*due)]; bene += all(u); print(s, dict(zip(("finale", "rotta", "salvataggio"), u)), "rotta lunga", len(due[0][1]), f"{time.time()-t0:.0f} s", flush=True)
        print(f"{bene} su {a - da + 1} intatte")
        ctx, pg = await pagina(b); await pg.evaluate("s => { (" + CORRE + ")(s); (" + PROVA + ")(-20); }", da); await pg.reload()
        print("pagina chiusa a meta' della prova: regate registrate e mio arrivo", await pg.evaluate("() => progress.torneo ? [progress.torneo.ris.length, progress.torneo.ris[0][0].fin] : null")); await b.close()
asyncio.run(main())
