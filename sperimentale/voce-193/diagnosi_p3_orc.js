// Voce 193, P3, terza prova (18 dic sera): il vento forte col modo di alleggerire di ORC (ORC VPP Documentation 2026, §5.1.3 e eq. 5.47-5.48):
// appiattire riduce la portanza in proporzione (L·FLAT) e la resistenza indotta col quadrato (CE·L²·FLAT²), fino a FLAT 0,53; oltre, si riduce l'area
// (le due forze dello stesso fattore, come prima). Resistenza indotta CE = Aref/(π·heff²) + KPP (ORC), con heff 6,25 m (IPOTESI nostra: altezza efficace
// della vela del 470; provati 5,5 e 7) e KPP 0,0138 (ORC, randa). Il resto come banco_velocita.js. Prima: le due forze scalate insieme (6 su 8).
"use strict";
const fs = require("fs"), path = require("path");
let src = fs.readFileSync(path.join(__dirname, "banco_velocita.js"), "utf8").split("// P2: F212")[0];
src = src.replace("if (pot){ const mh = Math.abs(YS) * BRACCIO; if (mh > RM) f = RM / mh; XS *= f; YS *= f; }",
  `if (pot){ const a = ga * R, X0 = XS, Y0 = -YS, L0 = X0 * Math.sin(a) + Y0 * Math.cos(a), D0t = -X0 * Math.cos(a) + Y0 * Math.sin(a), CE = (S / (Math.PI * HEFF * HEFF) + 0.0138) * qa / qa;
      const Di = Math.min(D0t, CE * L0 * L0 / qa), Dp = D0t - Di;
      const forze = fl => { const L = L0 * fl, D = Dp + Di * fl * fl; return [L * Math.sin(a) - D * Math.cos(a), L * Math.cos(a) + D * Math.sin(a)]; };
      let fl = 1, [x, y] = forze(1);
      if (Math.abs(y) * BRACCIO > RM){ let lo = 0.53, hi = 1; if (Math.abs(forze(lo)[1]) * BRACCIO > RM) fl = lo; else { for (let i = 0; i < 40; i++){ const m = (lo + hi) / 2; if (Math.abs(forze(m)[1]) * BRACCIO > RM) hi = m; else lo = m; } fl = lo; }
        [x, y] = forze(fl); const mh = Math.abs(y) * BRACCIO; if (mh > RM){ f = RM / mh; x *= f; y *= f; } }
      XS = x; YS = -y; f = fl; }`);
const RISULTATI = [];
for (const HEFF of [6.25, 5.5, 7]){
  const M = new Function("require", "__dirname", "HEFF", src + "; return { risolvi, R, KN };")(require, __dirname, HEFF);
  const F213 = { 5: [5.3, 5.4, 3.55, 3.8], 6: [5.6, 5.85, 3.7, 3.95], 8: [6.1, 6.5, 3.95, 4.2], 10: [6.5, 6.95, 4.1, 4.35] };
  console.log(`altezza efficace ${HEFF} m:`); let ok = 0;
  for (const [U, [vm, vb, wm, wb]] of Object.entries(F213)){ let best = null, x1 = [2.5, 4, 0];
    for (let gt = 30; gt <= 60; gt++){ const r = M.risolvi(gt, +U, true, x1); if (r.res > 1e-3) continue; x1 = r.x; const vmg = r.vb * Math.cos((gt + r.x[1]) * M.R) * M.KN; if (!best || vmg > best.vmg) best = { gt, vmg, kn: r.vb * M.KN, b: r.x[1], f: r.f }; }
    const okv = best.kn >= vm - 0.4 && best.kn <= vb + 0.4, okw = best.vmg >= wm - 0.4 && best.vmg <= wb + 0.4; ok += okv + okw;
    console.log(`  ${U} m/s | velocità ${best.kn.toFixed(2)} (fascia ${(vm - 0.4).toFixed(2)}-${(vb + 0.4).toFixed(2)}) ${okv ? "ok" : "FUORI"} | verso il vento ${best.vmg.toFixed(2)} (${(wm - 0.4).toFixed(2)}-${(wb + 0.4).toFixed(2)}) ${okw ? "ok" : "FUORI"} | col scarroccio ${(best.gt + best.b).toFixed(1)}° | appiattimento ${best.f.toFixed(2)}`); }
  console.log(`  P3: ${ok} su 8 -> ${ok === 8 ? "PASSA" : "NON PASSA"}`); }
