# Taratura delle fasce di tempo delle prove.
# Un pilota automatico (logica di collaudo_giro_boa.py: bolina a 52°, vela sempre regolata, boe lasciate a sinistra;
# qui cazza solo quando sta per strambare, non per tutta la poppa)
# percorre ogni prova più volte con direzioni del vento diverse. La simulazione avanza a passi fissi di 1/60 s con __sv.run,
# quindi i tempi non dipendono dalla velocità del computer. Il pilota corregge barra e scotta ogni 0,1 s.
# Dalla 0.19 ogni corsa parte in una pagina nuova con Math.random a seme fisso (seme = numero della corsa + 1):
# la prova 5 (raffiche) è riproducibile e due versioni si confrontano sugli stessi semi.
# Uso: python collaudo_fasce.py [ripetizioni] [prove, per esempio 125]
import asyncio, pathlib, sys, statistics
from playwright.async_api import async_playwright
BASE = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()
URL = BASE + "#collaudo"
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  window.__seed = v => { s = v; }; })();"""
GIUSTO = [60, 0, -60]
PIANI = [[], [], [], [[0, GIUSTO]], [[0, GIUSTO], [1, GIUSTO]]]
CORSA = """
(plan) => {
  const sv = __sv, D = Math.PI / 180, n180 = a => ((a + 180) % 360 + 360) % 360 - 180;
  const pts = [];
  for (const [k, angs] of plan) { const m = sv.marks[k];
    for (const a of angs) { const b = (m.out + a) * D; pts.push({ x: m.x + Math.sin(b) * 13, y: m.y - Math.cos(b) * 13 }); } }
  const last = sv.marks[sv.marks.length - 1]; pts.push({ x: last.x, y: last.y });
  let i = 0, side = 1, n = 0, tieni = false;
  sv.fast(0);
  while (!sv.S.finished && n < 60 * 900) {
    const S = sv.S;
    if (n % 6 === 0 && i < pts.length) {
      const p = pts[i]; if (Math.hypot(p.x - S.x, p.y - S.y) < 7 && i < pts.length - 1) i++;   // 1.0.6: arrivato all ultimo punto continua a puntarlo (prima smetteva di guidare e la barca, più veloce, girava in tondo)
      const q = pts[Math.min(i, pts.length - 1)];
      const brg = Math.atan2(q.x - S.x, -(q.y - S.y)) / D, rel = n180(brg - sv.twd);
      let want = brg;
      if (Math.abs(rel) < 52) { if (S.u > 1.7) tieni = false; if (Math.abs(rel) > 12 && !tieni) side = Math.sign(rel); want = sv.twd + side * 52; }
      const cur = n180(S.h - sv.twd);
      if (Math.abs(rel) > 168 && Math.abs(cur) > 90) want = sv.twd + Math.sign(cur || 1) * 168;   // in poppa resta sulle sue mure: niente strambate inutili
      if (Math.abs(cur) < 48 && S.u < 0.8) { want = sv.twd + Math.sign(cur || 1) * 95; side = Math.sign(cur || 1); tieni = true; }   // 1.0.6: uscito dall'angolo morto tiene quella mura finché non ha 3,3 nodi (1,7 m/s), la velocità con cui la lezione 5 insegna a prepararsi a virare; prima tornava subito sull'altra e si ripiantava
      const err = n180(S.h - want);
      sv.ctl.tiller = Math.max(-1, Math.min(1, err / 20 + S.r * 0.02)) * (S.u < 0 ? -1 : 1);
      const gybe = (Math.abs(cur) > 150 && Math.sign(n180(want - sv.twd)) !== Math.sign(cur)) || Math.abs(cur) > 174;   // sta per strambare, o è così in poppa che può strambare per sbaglio
      sv.ctl.sheet = gybe ? Math.min(sv.autoSheet(), 0.3) : sv.autoSheet();   // cazza solo prima di strambare
      if (S.capsized && !S.righting) dispatchEvent(new KeyboardEvent("keydown", { key: "a" }));
    }
    sv.run(1 / 60, 1); n++;
  }
  return [sv.S.finished, sv.S.time, JSON.parse(JSON.stringify(sv.reg))];
}
"""
async def main(n, quali):
    async with async_playwright() as p:
        b = await getattr(p, __import__("os").environ.get("BROWSER", "chromium")).launch(); errs = []
        tutte = []   # (prova, finite, corse)
        for idx in quali:
            tempi = []; note = []
            for k in range(n * (3 if idx == 4 else 1)):
                vento = (k * 45) % 360
                pg = await b.new_page(viewport={"width": 1280, "height": 800}); pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.add_init_script(SEME); await pg.goto(URL); await pg.wait_for_timeout(300)
                # tutto nella stessa chiamata: con chiamate separate i fotogrammi veri consumavano numeri casuali e gli stessi semi davano tempi diversi (giro GitHub della 1.2.11)
                fin, t, reg = await pg.evaluate("([plan, seme, idx, vento]) => { __seed(seme); __sv.openItem(['m', idx]); __sv.startMission(idx, vento); return (" + CORSA.strip() + ")(plan); }", [PIANI[idx], k + 1, idx, vento]); await pg.close()
                if fin: tempi.append(t)
                else: note.append(f"non finita (vento {vento})")
                e = {a: v for a, v in reg.items() if v}
                if e: note.append(f"vento {vento}: {e}")
            tutte.append((idx + 1, len(tempi), n * (3 if idx == 4 else 1)))
            if not tempi: print(f"prova {idx+1}: finite 0 su {n * (3 if idx == 4 else 1)} | {note}", flush=True); continue
            print(f"prova {idx+1}: finite {len(tempi)} su {n * (3 if idx == 4 else 1)} | tempi {[round(x,1) for x in tempi]} | mediana {statistics.median(tempi):.1f} | min {min(tempi):.1f} | max {max(tempi):.1f} | {note}", flush=True)
        print("errori:", errs); await b.close()
        # 8 dic 2026 (voce 169 B): esito automatico (prima «ambiguo», mai confrontato in 46 giri). I tempi non hanno soglia qui: le fasce le controlla
        # collaudo_medaglie.py dalla 1.2.11. Qui F0 ogni prova chiesta ha corso, F1 ogni corsa di ogni prova arriva in fondo, F2 nessun errore della pagina.
        ok = [("F0 prove corse " + str([q for q, _, c in tutte]), len(tutte) == len(quali) and all(c > 0 for _, _, c in tutte)),
              ("F1 tutte le corse finite " + str([f"{q}: {f}/{c}" for q, f, c in tutte]), all(f == c for _, f, c in tutte)),
              ("F2 nessun errore della pagina", not errs)]
        for nome, v in ok: print(("OK      " if v else "FALLITO ") + nome)
        print("ESITO:", "OK" if all(v for _, v in ok) else "FALLITO")
        return all(v for _, v in ok)
sys.exit(0 if asyncio.run(main(int(sys.argv[1]) if len(sys.argv) > 1 else 8, [int(c) - 1 for c in (sys.argv[2] if len(sys.argv) > 2 else "12345")])) else 1)
