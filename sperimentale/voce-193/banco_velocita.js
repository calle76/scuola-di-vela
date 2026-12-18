// Voce 193, passi P2 e P3 (docs/PROPOSTA-VOCE-193.md): velocità a regime della barca a due con le vele del banco P1. Solo calcolo, non tocca il gioco.
// Scafo, deriva e timone: le equazioni e i coefficienti del foglio di calcolo di Masuyama (F212), come in verifica_470.py (avanti, di lato, imbardata).
// Vele: le curve di P1 (banco_forze.js) con la correzione d'insieme, scotte per la spinta massima, centro velico come F212.
// Vento forte (P3, P7): la potenza delle vele si riduce quando il momento sbandante supera il raddrizzamento massimo (IPOTESI nostra sul modo:
// le vele scalano tutte e due le forze dello stesso fattore, come l'ipotesi di F213). Raddrizzamento col trapezio 220 kgf·m (F4 fig. 4);
// braccio: centro velico 2,81 m sull'acqua (F212) + 0,40 m sotto l'acqua per il centro di deriva (IPOTESI nostra).
// P2: con 5 m/s, 11 andature da 30 a 130 gradi veri contro F211/F212 (soglia: entro 0,4 nodi). P3: bolina a 5, 6, 8, 10 m/s contro F213 (barche vere):
// velocità e velocità verso il vento fra la media della flotta - 0,4 e il migliore + 0,4.
// Uso: node sperimentale/voce-193/banco_velocita.js
"use strict";
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, "banco_forze.js"), "utf8").split('const TARA = ')[0]; // solo le curve e il modello, non il rapporto
const M = new Function(src + "; return { ottimo, interp };")();
const { interp } = M;
const R = Math.PI / 180, KN = 1.943844;
// correzione d'insieme: rifatta come in banco_forze.js (stessa taratura)
const G = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100], CX = [-0.04, 0.19, 0.405, 0.625, 0.85, 1.055, 1.24, 1.32, 1.32, 1.27], CY = [0, 1.25, 1.47, 1.51, 1.49, 1.425, 1.28, 1.05, 0.8, 0.62];
const TARA = [20, 40, 60, 80, 100], kL = [], kD = [];
for (const A of TARA){ const o = M.ottimo(A), X = interp(A, G, CX), Y = interp(A, G, CY); kL.push((X * Math.sin(A * R) + Y * Math.cos(A * R)) / o.L); kD.push((-X * Math.cos(A * R) + Y * Math.sin(A * R)) / o.D); }
// tabella delle vele a regolazione ottima, ogni grado da 10 a 180 (lenta da calcolare ogni volta)
const TA = [], TX = [], TY = [];
for (let A = 10; A <= 180; A += 1){ const k = [interp(A, TARA, kL), interp(A, TARA, kD)], o = M.ottimo(A, k); TA.push(A); TX.push(o.x); TY.push(o.y); }
// scafo F212 (verifica_470.py)
const V = [0, .5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6], D = [0, .4, 1.3, 2.8, 5.3, 9.5, 18, 27.5, 37, 43.3, 48, 52.7, 56.5];
const GC = [20, 30, 40, 50, 60, 70, 80, 90, 100], DX = [.035, .03, .015, 0, -.02, -.06, -.13, -.21, -.3];
const S = 12.7, A_ = .974, L = 4.83, RM = 220 * 9.80665, BRACCIO = 2.81 + 0.40;
function residui(x, gt, U, pot){
  const [u, b, d] = x, vb = u / Math.cos(b * R);
  const ua = Math.sqrt(U * U + vb * vb + 2 * U * vb * Math.cos((gt + b) * R)), ga = Math.atan2(U * Math.sin((gt + b) * R), U * Math.cos((gt + b) * R) + vb) / R - b;
  const q = .5 * 1025 * vb * vb * A_, qa = .5 * 1.2 * ua * ua * S;
  const XH = q * (-1.2e-4 * d * d + 2e-5 * b * b) - interp(vb, V, D) * 9.80665, YH = q * (-6.66e-3 * d + 3.98e-2 * b + 5.4e-5 * b ** 3), NH = q * L * (4.42e-3 * d + 9.2e-4 * b + 7e-6 * b ** 3);
  let XS = qa * interp(ga, TA, TX), YS = -qa * interp(ga, TA, TY), f = 1;
  if (pot){ const mh = Math.abs(YS) * BRACCIO; if (mh > RM) f = RM / mh; XS *= f; YS *= f; }
  const NS = YS * (.04 + interp(ga, GC, DX) * Math.sqrt(S));
  return { r: [XH + XS, YH + YS, NH + NS], vb, ga, f };
}
function risolvi(gt, U, pot, x0 = [2.5, 4, 0]){
  let x = x0.slice();
  for (let it = 0; it < 400; it++){
    const f = residui(x, gt, U, pot).r, J = [];
    for (let j = 0; j < 3; j++){ const y = x.slice(); y[j] += 1e-4; const g = residui(y, gt, U, pot).r; J.push(g.map((v, i) => (v - f[i]) / 1e-4)); }
    const Mx = [0, 1, 2].map(i => [J[0][i], J[1][i], J[2][i], -f[i]]);
    for (let i = 0; i < 3; i++){ let p = i; for (let k = i + 1; k < 3; k++) if (Math.abs(Mx[k][i]) > Math.abs(Mx[p][i])) p = k; [Mx[i], Mx[p]] = [Mx[p], Mx[i]];
      for (let k = 0; k < 3; k++) if (k !== i){ const c = Mx[k][i] / Mx[i][i]; Mx[k] = Mx[k].map((a, n) => a - c * Mx[i][n]); } }
    const dx = [0, 1, 2].map(i => Mx[i][3] / Mx[i][i]); x = x.map((a, i) => a + .5 * dx[i]);
    if (Math.max(...dx.map(Math.abs)) < 1e-7) break;
  }
  const e = residui(x, gt, U, pot); return { x, ...e, res: Math.max(...e.r.map(Math.abs)) };
}
// P2: F212, tabella del foglio a 5 m/s (nodi)
const TAB = { 30: 3.98, 40: 4.93, 50: 5.66, 60: 6.23, 70: 6.63, 80: 6.84, 90: 6.85, 100: 6.66, 110: 6.33, 120: 5.91, 130: 5.46 };
console.log("P2, vento 5 m/s, senza riduzione di potenza (come F212): andatura vera | nodi F212, nostri, scarto | vento apparente | residuo");
let ok2 = 0, n2 = 0, x0 = [2.5, 4, 0];
for (const [gt, t] of Object.entries(TAB)){ const r = risolvi(+gt, 5, false, x0); x0 = r.x; const kn = r.vb * KN, sc = kn - t; n2++; if (Math.abs(sc) <= 0.4 && r.res < 1e-3) ok2++;
  console.log(`  ${String(gt).padStart(4)} | ${t.toFixed(2)} ${kn.toFixed(2)} ${sc >= 0 ? "+" : ""}${sc.toFixed(2)} | ${r.ga.toFixed(1)} | ${r.res.toExponential(1)}`); }
console.log(`P2: ${ok2} andature su ${n2} entro 0,4 nodi -> ${ok2 === n2 ? "PASSA" : "NON PASSA"}`);
// P3: F213, bolina misurata in regata (media della flotta / uno dei migliori), nodi; velocità verso il vento
const F213 = { 5: [5.3, 5.4, 3.55, 3.8], 6: [5.6, 5.85, 3.7, 3.95], 8: [6.1, 6.5, 3.95, 4.2], 10: [6.5, 6.95, 4.1, 4.35] };
console.log("P3, bolina, angolo vero con la velocità verso il vento più alta (a passi di 1 grado, scarroccio compreso):");
let ok3 = 0, n3 = 0;
for (const [U, [vm, vb, wm, wb]] of Object.entries(F213)){
  let best = null, x1 = [2.5, 4, 0];
  for (let gt = 30; gt <= 60; gt++){ const r = risolvi(gt, +U, true, x1); if (r.res > 1e-3) continue; x1 = r.x; const vmg = r.vb * Math.cos((gt + r.x[1]) * R) * KN; if (!best || vmg > best.vmg) best = { gt, vmg, kn: r.vb * KN, f: r.f, b: r.x[1] }; }
  const okv = best.kn >= vm - 0.4 && best.kn <= vb + 0.4, okw = best.vmg >= wm - 0.4 && best.vmg <= wb + 0.4; n3 += 2; ok3 += okv + okw;
  console.log(`  ${U} m/s | velocità ${best.kn.toFixed(2)} (fascia ${(vm - 0.4).toFixed(2)}-${(vb + 0.4).toFixed(2)}) ${okv ? "ok" : "FUORI"} | verso il vento ${best.vmg.toFixed(2)} (fascia ${(wm - 0.4).toFixed(2)}-${(wb + 0.4).toFixed(2)}) ${okw ? "ok" : "FUORI"} | prua ${best.gt}° dal vento, col scarroccio ${(best.gt + best.b).toFixed(1)}° | potenza ${(best.f * 100).toFixed(0)}%`);
}
console.log(`P3: ${ok3} su ${n3} dentro -> ${ok3 === n3 ? "PASSA" : "NON PASSA"}`);
