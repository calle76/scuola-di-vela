# Voce 168 (1.4.24, docs/PROPOSTA-VOCE-168.md): alla boa di bolina la regola 18 fra mure opposte non torna a valere perché una barca poggia all'ultimo.
#   M1 la scena vera dell'8 dic 18:51 (sperimentale/voce-168/voce168_scena.json: posizioni dei 14 s prima, senza nomi; boa ricostruita: 620 m sopravento alla linea, dove la Rossa
#      entra nella zona 12,6 m prima) con T181 0 dà il verdetto del gioco di allora (colpa al giocatore, 18): la scena mette davvero alla prova la modifica
#   M2 la stessa con T181 2, 3, 5 e con il valore del gioco: colpa alla Rossa, regola 10
#   M3 la barca mure a sinistra resta poggiata più di T181: la 18 torna a valere (la sospensione finisce davvero)
#   M4 dopo la sospensione l'altra cambia mure: la 18 torna a valere subito
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]
D = json.loads((QUI / "voce168_scena.json").read_text())
CASO = """([snap, twR, boa, t181, coda]) => { const sv = __sv; sv.fast(0); sv.openItem(["r", 3]); if (t181 !== null) sv.t181(t181);
  const A = R.boats[0], B = R.boats[1]; R.boats.slice(2).forEach((b, k) => { b.S.x = 5000 + 300 * k; b.S.y = 5000; });
  const twP = sv.windAt(0, 0).twd, d = (twP - twR) * Math.PI / 180, c = Math.cos(d), s = Math.sin(d), rot = (x, y) => [x * c - y * s, x * s + y * c];
  const [mx, my] = rot(boa[0], boa[1]); R.marks[0].x = mx; R.marks[0].y = my; shiftSt = {};
  R.prec = {}; R.zona = {}; R.zonaFatta = {}; R.mob181 = {}; R.phase = "race";
  for (const b of R.boats){ for (const k of ["storiaH", "storiaS", "tkP", "virP", "sgV", "v183", "tk18", "dBoa", "virT"]) delete b[k]; Object.assign(b, { virando: false, ocs: false, sconta: false, fin: null, dnf: false, leg: 1 }); }
  let z = null; const passo = (t, a, b, w) => { R.t = t; shiftDeg = ((w - twR + 540) % 360) - 180; const [ax, ay] = rot(a[0], a[1]), [bx, by] = rot(b[0], b[1]);
    Object.assign(A.S, { x: ax, y: ay, h: (a[2] + twP - twR + 720) % 360, u: a[3] }); Object.assign(B.S, { x: bx, y: by, h: (b[2] + twP - twR + 720) % 360, u: b[3] });
    aggiornaVirate(); aggiornaPrecedenze(); aggiornaZona18(); if (R.zona["0-1"]) z = R.zona["0-1"].deve === A ? "Tu" : "Rossa"; };
  for (const q of snap) passo(q[0], q.slice(1, 5), q.slice(5, 9), q[9]);
  const u = snap[snap.length - 1];
  if (coda) for (let k = 1; k <= coda.n; k++) passo(u[0] + 0.1 * k, [u[1], u[2], coda.ha === null ? u[3] : u[9] + coda.ha, u[4]], [u[5], u[6], u[9] + coda.hb, u[8]], u[9]);
  const r = chiCede1516(A, B); shiftSt = null; shiftDeg = 0; return { g: r.cede === A ? "Tu" : "Rossa", r: r.regola, z }; }"""
async def main():
    ko = []; n = 0; errs = []
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        async def prova(nome, t181, att, coda=None):
            nonlocal n; n += 1; pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
            r = await pg.evaluate(CASO, [D["S"], D["tw"], D["boa"], t181, coda]); await pg.close()
            ok = [r["g"], r["r"]] == att and r["z"] == "Tu"; print(("OK   " if ok else "FALLITO ") + f"{nome}: {r}, atteso {att} col debito di Tu"); ok or ko.append(nome)
        await prova("M1 T181 0", 0, ["Tu", 18])
        for v in (2, 3, 5, None): await prova(f"M2 T181 {v if v is not None else 'del gioco'}", v, ["Rossa", 10])
        await prova("M3 poggiata per 4 s", None, ["Tu", 18], {"n": 40, "ha": None, "hb": 90})
        await prova("M4 l'altra cambia mure", None, ["Tu", 18], {"n": 3, "ha": 80, "hb": 80})
        await b.close()
    print("errori:", errs); ok = not ko and n == 7 and not errs; print("ESITO:", "OK" if ok else "FALLITO"); sys.exit(0 if ok else 1)
asyncio.run(main())
