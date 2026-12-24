# Voce 218, boe sbagliate del Fiocco a 24 barche: dove e perche' (legge e basta: niente tocca la gara, il gioco e' quello del repo con la variante scelta).
# A ogni passaggio contato dal gioco attorno alla boa da girare (rnd che cambia, wrongMarks che cresce) di un rivale scrive una riga «ev»; per i primi 3 passaggi sbagliati di ogni barca
# a ogni boa anche la traccia dei 40 s prima e dei 15 dopo, un punto al secondo, nel riferimento del vento centrato sulla boa.
#   ev: [t, barca, lato, +1/-1, rnd dopo, dx, dy, rp, p2, diretto, chi guida, cede a, m/s, angolo dal vento con segno, s dall'ultima mossa «avanti», p s dall'ultimo contatto, giocatore entro 25 m, barche entro 25 m]
#   chi guida: v virata in corso, a mossa «avanti», N guida nuova (cede214), o guida di oggi che cede, s stacco, g giri, l libera
#   tr: { i, leg, t, p: [[s dal passaggio, dx, dy, prua dal vento, m/s, rp, chi guida, cede a], ...] }
#   giri: per ogni rivale con passaggi sbagliati e per ogni lato: [barca, lato, sbagliati, giusti, s passati sul lato, tempo mediano degli altri]
# Uso: causa_boe.py --semi A-B [--var srqvckagi] [--vento 6,10,14] [--corse seme:vento,...]      lettore: leggi_boe.py
import asyncio, sys
if "--var" not in sys.argv: sys.argv += ["--var", "srqvckagi"]
CORSE = None
if "--corse" in sys.argv: i = sys.argv.index("--corse"); CORSE = sys.argv[i + 1]; del sys.argv[i:i + 2]
import misura_218 as Q
M = Q.M
M.c("const VIC = [0, 0, 0, 0],", """const EV = [], TRB = [], APE = [], CODA = R.boats.map(() => []), PR = R.boats.map(() => ({ leg: 0, r: 0, w: 0, n: {} })), LATI = R.boats.map(() => ({})), UC = R.boats.map(() => -999); let nUC = 0;
  const chi = b => b.virando ? 'v' : b.f218 && b.f218.h !== null ? 'a' : b.gCum != null ? 'g' : b.stacca ? 's' : b.d214 ? 'N' : b.cedeA ? 'o' : 'l';
  const segno = b => { const l = b.leg; if (l < 1 || l > R.marks.length) return null; const m = mkOf(b); if (!m) return null; const [x, y] = toWF(b.S.x, b.S.y), [mx, my] = toWF(m.x, m.y); return [+(x - mx).toFixed(1), +(y - my).toFixed(1)]; };
  const twaS = b => Math.round(norm180(b.S.h - windOf(b)));
  const punto = b => { const q = segno(b); return q ? [q[0], q[1], twaS(b), +b.S.u.toFixed(1), b.rp || 0, chi(b), b.cedeA ? R.boats.indexOf(b.cedeA) : -1] : null; };
  const VIC = [0, 0, 0, 0],""")
M.c("if (passi % 30 === 0 && R.t >= 60", """{ const L = R.contLog || []; while (nUC < L.length){ const q = L[nUC++]; UC[q.i] = UC[q.j] = R.t; } }
    if (R.t >= 0) for (let i = 1; i < R.boats.length; i++){ const b = R.boats[i], q = PR[i];
      if (b.leg !== q.leg){ if (b.leg === q.leg + 1 && q.leg >= 1) EV.push([+R.t.toFixed(1), i, q.leg, 1, 99]); LATI[i][b.leg] = [+R.t.toFixed(1), 0]; q.leg = b.leg; q.r = b.rnd || 0; q.w = b.wrongMarks || 0; }
      const r = b.rnd || 0, w = b.wrongMarks || 0;
      if (r !== q.r && b.leg >= 1 && b.leg <= R.marks.length){ const s = segno(b), k = r > q.r ? 1 : -1, vicini = R.boats.filter(o => o !== b && o.fin === null && !o.dnf && Math.hypot(o.S.x - b.S.x, o.S.y - b.S.y) < 25);
        EV.push([+R.t.toFixed(1), i, b.leg, k, r, ...(s || [null, null]), b.rp || 0, b.p2 ? 1 : 0, b.diretto ? 1 : 0, chi(b), b.cedeA ? R.boats.indexOf(b.cedeA) : -1, +b.S.u.toFixed(2), twaS(b), b.m218 === undefined ? 999 : +(R.t - b.m218).toFixed(0), +(R.t - UC[i]).toFixed(0), vicini.some(o => o.me) ? 1 : 0, vicini.length]);
        if (k < 0){ const c = q.n[b.leg] = (q.n[b.leg] || 0) + 1; if (LATI[i][b.leg]) LATI[i][b.leg][1]++; if (c <= 3){ const t = { i, leg: b.leg, t: +R.t.toFixed(1), p: CODA[i].map(z => [+(z[0] - R.t).toFixed(0), ...z.slice(1)]) }; TRB.push(t); APE.push(t); } } }
      q.r = r; q.w = w; }
    if (passi % 60 === 0){ R.boats.forEach((b, i) => { if (i && b.fin === null && !b.dnf){ const z = punto(b); if (z){ CODA[i].push([+R.t.toFixed(1), ...z]); if (CODA[i].length > 40) CODA[i].shift(); } } });
      for (let k = APE.length - 1; k >= 0; k--){ const t = APE[k], b = R.boats[t.i]; if (R.t - t.t > 15 || b.fin !== null || b.dnf){ APE.splice(k, 1); continue; } const z = punto(b); if (z) t.p.push([+(R.t - t.t).toFixed(0), ...z]); } }
    if (passi % 30 === 0 && R.t >= 60""")
M.c("return { vic: VIC,", "return { ev: EV, trb: TRB, lati: LATI.slice(1), segni: R.marks.map(m => { const [x, y] = toWF(m.x, m.y); return [+x.toFixed(0), +y.toFixed(0), m.g ? 1 : 0]; }), boe: R.boats.slice(1).map(b => b.wrongMarks || 0), vic: VIC,")
if CORSE:   # solo queste regate, fra quelle del pezzo
    import re
    vuole = {tuple(map(int, x.split(":"))) for x in CORSE.split(",")}; src = Q.main
    import inspect; t = inspect.getsource(src); a = "for k in arg(\"--casi\", \"fiocco:24:tutte\").split(\",\"):"
    assert t.count(a) == 1; exec(t.replace(a, a[:-1] + " if (s, w) in Q_VUOLE else []:"), {**vars(Q), "Q_VUOLE": vuole}, ns := {}); Q.main = ns["main"]
if __name__ == "__main__": asyncio.run(Q.main())
