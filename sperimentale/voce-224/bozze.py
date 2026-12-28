# Bozze disegnate SOPRA la pagina vera (il gioco non si tocca): la schermata finale col riquadro del Coach, la prova in acqua, il confronto. I numeri sono di una regata corta guidata dal computer, in ritardo in regata e puntuale nella prova.
# In fondo: con 24 barche, cosa si vede davvero appena si apre la schermata finale di oggi. Uso: bozze.py seme
import asyncio, os, sys
from playwright.async_api import async_playwright
from comune import pagina, QUI
CORRE = """seme => { const dt = 1 / 60; __seed(seme); benvSkip = true; setModo('carriera'); progress.brevetto = progress.brevetto || { data: "x" }; progress.stagione = ivnStagione(); saveProgress(); LUNGO = false; opt.countdown = 60;
  const T = torNuovo(progress.stagione); tor = progress.torneo = T; saveProgress(); __seed(seme); openItem(["r", "t"]); RIPpasso(dt, 9); window.F = RIP.foto(); const me = R.boats[0]; let via = null;
  while (me.fin === null && !me.dnf && R.t < 900){ RIPpasso(dt, 9); if (via === null && me.leg >= 1 && !me.ocs){ via = R.t; window.velVia = me.S.u * KN; } } finShow();
  return { vel: velVia, via, fin: me.fin, dnf: me.dnf, up: R.up, ris: progress.torneo.ris.length, foto: JSON.stringify(progress).length }; }"""
RIQUADRO = """d => { const o = $('finOv'); o.querySelectorAll('.bzz').forEach(x => x.remove()); if (!d) return 0; const b = document.createElement('div'); b.className = 'bzz';
  b.style.cssText = 'display:flex;gap:12px;align-items:center;border:1px solid #F2C14E88;border-radius:10px;padding:8px 10px;margin:0 0 12px';
  b.innerHTML = `<img src="img/coach-serio.jpg" width="48" height="48" style="border-radius:50%"><div style="flex:1;line-height:1.3">${d[0]}</div><button style="white-space:nowrap">${d[1]}</button>`; $('finText').after(b); return o.scrollHeight; }"""
PROVA = """() => { RIP.comincia(F, { fatto: () => false, fallito: () => "", misura: null }); const dt = 1 / 60; while (R.t < -12) RIPpasso(dt, 0);
  const b = document.createElement('div'); b.id = 'bzzP'; b.textContent = 'Prova della partenza: non conta'; b.style.cssText = 'position:fixed;left:16px;top:12px;background:#F2C14E;color:#13283a;font-weight:700;padding:6px 12px;border-radius:8px;z-index:9'; document.body.append(b); }"""
FINE = """() => { document.getElementById('bzzP').remove(); const dt = 1 / 60, me = R.boats[0]; let via = null, vel = null; while (R.t < 40 && (via === null || R.t < via + 4)){ RIPpasso(dt, 0); if (via === null && me.leg >= 1 && !me.ocs){ via = R.t; vel = me.S.u * KN; } }
  const c = (me.toccate || '').length; RIP.torna(); return [via, vel, c]; }"""
it = lambda x: f"{x:.1f}".replace(".", ","); sec = lambda x: it(x) + " s"
async def main():
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); ctx, pg = await pagina(b); s = int(sys.argv[1])
        r = await pg.evaluate("s => { const c = (" + CORRE + ")(s); torChiudi(); panel(); finShow(); hideBrief(); return c; }", s)
        foto = lambda n: pg.screenshot(path=str(QUI / n), type="jpeg", quality=82)
        h = await pg.evaluate(RIQUADRO, [f"<b>Sulla linea {sec(r['via'])} dopo lo sparo, a {it(r['vel'])} nodi.</b> Riproviamo da un minuto prima: stesso posto, stessi rivali. Non conta per la classifica.", "Rifai la partenza"]); await pg.wait_for_timeout(200); await foto("bozza-1.jpg"); print("riquadro finale alto", h, "su 598 visibili")
        await pg.evaluate(RIQUADRO, None); await pg.evaluate(PROVA); await pg.wait_for_timeout(120); await foto("bozza-2.jpg")
        z = await pg.evaluate(FINE); c = "nessun contatto" if not z[2] else "1 contatto" if z[2] == 1 else f"{z[2]} contatti"
        h = await pg.evaluate(RIQUADRO, [f"<b>Prova della partenza</b><br>In regata: {sec(r['via'])}, a {it(r['vel'])} nodi.<br>Adesso: <b>{sec(z[0])}</b>, a {it(z[1])} nodi, {c}.", "Ancora"]); await pg.wait_for_timeout(200); await foto("bozza-3.jpg"); print("confronto alto", h, "|", r["via"], r["vel"], z)
        for n in (0, 8):
            h = await pg.evaluate("""n => { document.querySelectorAll('.bzz').forEach(x => x.remove()); setModo('libero'); RIPapri(24, 12, false); hideBrief(); R.boats.forEach((x, k) => { x.fin = 400 + 9 * k; }); [R.boats[0].fin, R.boats[7].fin] = [R.boats[7].fin, R.boats[0].fin]; R.t = 640;
              for (let k = 0; k < n; k++) R.penList.push('Barca' + (k + 1) + ', contatto con Barca' + (k + 9) + ': era sopravento con le stesse mure e doveva stare lontano (regola 11).'); allArrivo(); R.phase = 'done'; panel(); finShow();
              return new Promise(ok => setTimeout(() => { const o = $('finOv'), q = o.getBoundingClientRect(), t = $('finText').getBoundingClientRect(); ok([o.clientHeight, o.scrollHeight, t.top >= q.top - 1, [...$('finList').children].filter(li => { const r = li.getBoundingClientRect(); return r.top >= q.top && r.bottom <= q.bottom; }).length]); }, 400)); }""", n)
            print(f"24 barche, {n} penalita': visibile {h[0]}, contenuto {h[1]}, il mio risultato si vede all'apertura: {h[2]}, righe di classifica visibili {h[3]} su 24")
        await b.close()
asyncio.run(main())
