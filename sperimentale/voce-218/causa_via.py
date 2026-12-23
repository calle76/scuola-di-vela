# Voce 218, oss. 189-190: la CAUSA dei contatti e dei ritardi prima del via (legge e basta, il gioco e' quello del repo, variante srqvcka = 1.4.69 sul Fiocco).
# Per ogni contatto fra rivali prima del via: gli ultimi 20 s, ogni mezzo secondo, di colpevole e altra. Per ogni rivale: dove va il tempo fra il via e il taglio della linea (fino a 90 s).
# Uso: causa_via.py --semi A-B [--var srqvcka] [--vento 6,10,14] [--casi fiocco:24:tutte]      lettore: leggi_causa.py
import asyncio, sys
if "--solo-via" not in sys.argv: sys.argv.append("--solo-via")
if "--var" not in sys.argv: sys.argv += ["--var", "srqvcka"]
import misura_218 as Q
M = Q.M
M.c("R.t < 30 &&", "R.t < 90 &&")
M.c("const VIC = [0, 0, 0, 0],", """const TR = R.boats.map(() => []), CV = [], RT = R.boats.map(() => ({ c: {}, z: null })); let nCV = 0; const LA = R.boats.map(() => ({ c: {}, n: 0, d: 0, p: [0, 0, 0, 0, 0] }));
  const cpa = (a, o) => { const v = b => [Math.sin(b.S.h * Math.PI / 180) * b.S.u, -Math.cos(b.S.h * Math.PI / 180) * b.S.u], [ax, ay] = v(a), [ox, oy] = v(o), rx = o.S.x - a.S.x, ry = o.S.y - a.S.y, wx = ox - ax, wy = oy - ay, w2 = wx * wx + wy * wy, t = w2 > 1e-6 ? Math.max(0, -(rx * wx + ry * wy) / w2) : 0; return [+t.toFixed(1), +Math.hypot(rx + wx * t, ry + wy * t).toFixed(1)]; };
  const foto = b => ({ t: +R.t.toFixed(1), x: b.S.x, y: b.S.y, h: b.S.h, u: b.S.u, st: b.st114 || '', hold: b.dg ? b.dg[0] : 0, pre: b.dg ? b.dg[1] : 0, nu: b.d214 ? 1 : 0, ca: b.cedeA ? R.boats.indexOf(b.cedeA) : -1, tk: tackOf(b), go: b.goStart ? 1 : 0, vr: b.virando ? 1 : 0, gd: b.gDebt || 0, sk: b.stacca ? 1 : 0, rv: b.rv218 != null ? 1 : 0 });
  const VIC = [0, 0, 0, 0],""")
M.c("if (passi % 30 === 0 && R.t >= 60", """if (passi % 30 === 0) R.boats.forEach((b, i) => { TR[i].push(foto(b)); if (TR[i].length > 41) TR[i].shift(); });
    { const L = R.contLog || []; while (nCV < L.length){ const q = L[nCV++]; if (q.t >= 0 || !q.i || !q.j) continue; const g = q.g === q.j ? q.j : q.i, o = g === q.i ? q.j : q.i, n = TR[g].length; const S1 = [];
        for (let k = 0; k < n; k++){ const a = TR[g][k], z = TR[o][k], [tc, dm] = cpa({ S: a }, { S: z }); S1.push([+(q.t - a.t).toFixed(1), a.st, a.hold, a.go, a.nu, a.ca === o ? 1 : a.ca < 0 ? 0 : 2, +a.u.toFixed(1), a.tk, a.vr, a.gd, a.sk, z.st, z.hold, z.go, z.ca === g ? 1 : z.ca < 0 ? 0 : 2, +z.u.toFixed(1), z.tk, z.vr, z.gd, z.sk, +Math.hypot(a.x - z.x, a.y - z.y).toFixed(1), tc, dm, a.rv, Math.round(norm180(windOf(R.boats[g]) - a.h)), Math.round(norm180(windOf(R.boats[o]) - z.h))]); }
        CV.push({ t: +q.t.toFixed(1), g, o, r: q.r, s: S1 }); } }
    if (R.t > -31) for (let i = 1; i < R.boats.length; i++){ const b = R.boats[i]; if (!b.goStart || b.tLinea !== undefined || b.fin !== null || b.ocs || b.S.capsized) continue; /* a chi cede chi e' lanciato: secondi, prima e dopo lo sparo */
      const q = LA[i], w = windOf(b), giu = Math.abs(norm180(w - b.S.h)) > b.ai.up + 20 || tackOf(b) < 0, f = R.t < 0 ? 'pre' : 'dopo', o = b.cedeA; let k = 'libera';
      if (o){ const d = Math.hypot(o.S.x - b.S.x, o.S.y - b.S.y), mu = tackOf(o) === tackOf(b) ? 'stesse' : 'diverse'; k = 'cede ' + mu + (o.me ? ' giocatore' : o.ocs ? ' anticipata' : o.leg >= 1 ? ' gia partita' : o.goStart ? ' lanciata' : ' in attesa') + (o.S.u < 1 ? ' ferma' : ''); q.n++; q.d += d; q.p[Math.min(4, Math.floor(cpa(b, o)[1] / LB))] += dt; }
      const c = f + '|' + k + (giu ? '|fuori rotta' : '|in rotta'); q.c[c] = (q.c[c] || 0) + dt; }
    if (R.t >= -0.001) for (let i = 1; i < R.boats.length; i++){ const b = R.boats[i], q = RT[i]; if (!q.z){ const [x, y] = toWF(b.S.x, b.S.y); q.z = [+x.toFixed(0), +y.toFixed(0), +b.S.u.toFixed(1), b.st114, b.goStart ? +(b.tGo ?? 0).toFixed(1) : null, b.rinvioVia || 0, b.riposN || 0, b.gDebt || 0, b.ocs ? 1 : 0, b.dg ? b.dg[0] : 0]; }
      if (b.tLinea !== undefined || b.fin !== null) continue; const u = b.S.u * 1.944, k = b.S.capsized ? 'scuffia' : b.ocs ? 'anticipata' : b.gCum != null ? 'giri' : (b.gDebt || 0) > 0 ? 'debito di giri' : b.stacca ? 'stacco' : b.dg && b.dg[0] ? 'attesa' : !b.goStart ? (b.cedeA ? 'non lanciata, cede' : u < 1.2 ? 'non lanciata, ferma' : 'non lanciata, in moto') : b.cedeA ? 'lanciata, cede' : u < 1.2 ? 'lanciata, ferma' : 'lanciata, in moto'; q.c[k] = (q.c[k] || 0) + dt; }
    if (passi % 30 === 0 && R.t >= 60""")
M.c("return { vic: VIC,", "return { la: LA.slice(1).map(q => [Object.fromEntries(Object.entries(q.c).map(([k, v]) => [k, +v.toFixed(1)])), q.n ? +(q.d / q.n).toFixed(1) : null, q.p.map(v => +v.toFixed(1))]), cv: CV, rt: RT.slice(1).map(q => [q.z, Object.fromEntries(Object.entries(q.c).map(([k, v]) => [k, +v.toFixed(1)]))]), pr: R.boats.slice(1).map(b => b.pen || 0), vic: VIC,")
vecchia = Q.copia
def copia(v):
    d = vecchia(v); f = d / "js/regate.js"; s = f.read_text(encoding="utf8"); a = "b.st114 = st; /* 1.4.9"
    assert s.count(a) == 1; f.write_text(s.replace(a, "b.dg = [hold ? 1 : 0, pre ? 1 : 0]; " + a), encoding="utf8"); return d
Q.copia = copia
if __name__ == "__main__": asyncio.run(Q.main())
