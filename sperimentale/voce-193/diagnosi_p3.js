// Voce 193, diagnosi di P3 (non cambia il modello): con il vento forte, invece di ridurre spinta e lato dello stesso fattore,
// si scelgono le scotte per la spinta massima con la forza di lato sotto il limite del raddrizzamento (chi regola apre le vele).
// Stesso scafo, stesse vele, stesso raddrizzamento e braccio di banco_velocita.js. Uso: node sperimentale/voce-193/diagnosi_p3.js
"use strict";
const fs = require("fs"), path = require("path");
let src = fs.readFileSync(path.join(__dirname, "banco_velocita.js"), "utf8");
src = src.split("// P2: F212")[0];
const extra = `
const cache = new Map();
function ottimoLimitato(A, yMax){ const key = Math.round(A * 2) + ":" + Math.round(yMax * 200); if (cache.has(key)) return cache.get(key);
  const k = [interp(A, TARA, kL), interp(A, TARA, kD)]; let best = null;
  for (let bm = 0; bm <= Math.min(85, A); bm += 1) for (let bj = 5; bj <= Math.min(80, A); bj += 1){
    const [L0, D0] = M_insieme(A, bm, bj), L = L0 * k[0], D0k = D0 * k[1], x = L * Math.sin(A * R) - D0k * Math.cos(A * R), y = L * Math.cos(A * R) + D0k * Math.sin(A * R);
    if (y > yMax) continue; if (!best || x > best.x) best = { x, y }; }
  if (!best) best = { x: 0, y: 0 }; cache.set(key, best); return best; }
function residui2(x, gt, U){
  const [u, b, d] = x, vb = u / Math.cos(b * R);
  const ua = Math.sqrt(U * U + vb * vb + 2 * U * vb * Math.cos((gt + b) * R)), ga = Math.atan2(U * Math.sin((gt + b) * R), U * Math.cos((gt + b) * R) + vb) / R - b;
  const q = .5 * 1025 * vb * vb * A_, qa = .5 * 1.2 * ua * ua * S;
  const XH = q * (-1.2e-4 * d * d + 2e-5 * b * b) - interp(vb, V, D) * 9.80665, YH = q * (-6.66e-3 * d + 3.98e-2 * b + 5.4e-5 * b ** 3), NH = q * L * (4.42e-3 * d + 9.2e-4 * b + 7e-6 * b ** 3);
  const o = ottimoLimitato(ga, RM / BRACCIO / qa), XS = qa * o.x, YS = -qa * o.y, NS = YS * (.04 + interp(ga, GC, DX) * Math.sqrt(S));
  return { r: [XH + XS, YH + YS, NH + NS], vb, ga, f: o.y };
}`;
const M2 = new Function("require", "__dirname", src.replace('return { ottimo, interp };")();', 'return { ottimo, interp, insieme };")(); const M_insieme = M.insieme;') + extra +
  "; return { residui2, risolvi, R, KN };")(require, __dirname);
// risolvi con residui2: copia locale
function risolvi2(gt, U, x0){ let x = x0.slice();
  for (let it = 0; it < 400; it++){ const f = M2.residui2(x, gt, U).r, J = [];
    for (let j = 0; j < 3; j++){ const y = x.slice(); y[j] += 1e-4; const g = M2.residui2(y, gt, U).r; J.push(g.map((v, i) => (v - f[i]) / 1e-4)); }
    const Mx = [0, 1, 2].map(i => [J[0][i], J[1][i], J[2][i], -f[i]]);
    for (let i = 0; i < 3; i++){ let p = i; for (let k = i + 1; k < 3; k++) if (Math.abs(Mx[k][i]) > Math.abs(Mx[p][i])) p = k; [Mx[i], Mx[p]] = [Mx[p], Mx[i]];
      for (let k = 0; k < 3; k++) if (k !== i){ const c = Mx[k][i] / Mx[i][i]; Mx[k] = Mx[k].map((a, n) => a - c * Mx[i][n]); } }
    const dx = [0, 1, 2].map(i => Mx[i][3] / Mx[i][i]); x = x.map((a, i) => a + .5 * dx[i]); if (Math.max(...dx.map(Math.abs)) < 1e-6) break; }
  const e = M2.residui2(x, gt, U); return { x, ...e, res: Math.max(...e.r.map(Math.abs)) }; }
const F213 = { 5: [5.3, 5.4, 3.55, 3.8], 6: [5.6, 5.85, 3.7, 3.95], 8: [6.1, 6.5, 3.95, 4.2], 10: [6.5, 6.95, 4.1, 4.35] };
for (const [U, [vm, vb, wm, wb]] of Object.entries(F213)){ let best = null, x1 = [2.5, 4, 0];
  for (let gt = 30; gt <= 60; gt++){ const r = risolvi2(gt, +U, x1); if (r.res > 1e-2) continue; x1 = r.x; const vmg = r.vb * Math.cos((gt + r.x[1]) * M2.R) * M2.KN; if (!best || vmg > best.vmg) best = { gt, vmg, kn: r.vb * M2.KN, b: r.x[1] }; }
  console.log(`${U} m/s, scotte aperte per il limite | velocità ${best.kn.toFixed(2)} (fascia ${(vm - 0.4).toFixed(2)}-${(vb + 0.4).toFixed(2)}) | verso il vento ${best.vmg.toFixed(2)} (fascia ${(wm - 0.4).toFixed(2)}-${(wb + 0.4).toFixed(2)}) | col scarroccio ${(best.gt + best.b).toFixed(1)}°`); }
