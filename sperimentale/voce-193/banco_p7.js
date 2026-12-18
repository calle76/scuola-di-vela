// Voce 193, P7 (docs/PROPOSTA-VOCE-193.md): quando le vele vanno alleggerite. Banco a regime di banco_velocita.js (stesso scafo, stesse vele, stesso braccio):
// per ogni vento la bolina con la velocita' verso il vento piu' alta A VELE PIENE (senza riduzione), e il suo momento sbandante contro il raddrizzamento.
// «Da alleggerire» = il momento a vele piene supera il raddrizzamento. Col trapezio 220 kgf·m (F4, come banco_velocita). Senza trapezio: 80 kg con DELTA m
// di braccio in meno (IPOTESI nostra: DELTA 0,9 m, provati anche 0,7 e 1,1). Soglia P7: col trapezio piene a 6 m/s e da alleggerire a 8; senza, da alleggerire
// gia' a 5-6 m/s (il primo vento da alleggerire e' 5 o 6). Solo calcolo.
"use strict";
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, "banco_velocita.js"), "utf8").split("// P2: F212")[0];
const B = new Function("require", "__dirname", src + "; return { residui, risolvi, interp, TA, TY, S, BRACCIO, RM, R, KN };")(require, __dirname);
const kgfm = 9.80665;
function bolina(U){ let best = null, x1 = [2.5, 4, 0];
  for (let gt = 30; gt <= 60; gt++){ const r = B.risolvi(gt, U, false, x1); if (r.res > 1e-3) continue; x1 = r.x; const vmg = r.vb * Math.cos((gt + r.x[1]) * B.R) * B.KN;
    if (!best || vmg > best.vmg){ const ua2 = U * U + r.vb * r.vb + 2 * U * r.vb * Math.cos((gt + r.x[1]) * B.R), YS = .5 * 1.2 * ua2 * B.S * B.interp(r.ga, B.TA, B.TY);
      best = { gt, vmg, kn: r.vb * B.KN, mh: Math.abs(YS) * B.BRACCIO / kgfm }; } }
  return best; }
const RT = B.RM / kgfm, venti = [3, 4, 5, 6, 7, 8, 9, 10], righe = venti.map(U => [U, bolina(U)]);
console.log("vento m/s | bolina a vele piene: prua, nodi, momento sbandante kgf·m | da alleggerire col trapezio (220) | senza trapezio, DELTA 0,7 / 0,9 / 1,1 m (164 / 148 / 132)");
for (const [U, b] of righe) console.log(`${U} | ${b.gt}°, ${b.kn.toFixed(2)}, ${b.mh.toFixed(0)} | ${b.mh > RT ? "sì" : "no"} | ${[0.7, 0.9, 1.1].map(d => b.mh > RT - 80 * d ? "sì" : "no").join(" / ")}`);
const primo = rm => (righe.find(([, b]) => b.mh > rm) || [null])[0];
const t = primo(RT), n = d => primo(RT - 80 * d);
const okT = righe.find(([U]) => U === 6)[1].mh <= RT && righe.find(([U]) => U === 8)[1].mh > RT, okN = [5, 6].includes(n(0.9));
console.log(`col trapezio il primo vento da alleggerire: ${t} m/s (soglia: piene a 6, da alleggerire a 8) -> ${okT ? "sì" : "no"}`);
console.log(`senza trapezio: ${n(0.7)} / ${n(0.9)} / ${n(1.1)} m/s con DELTA 0,7 / 0,9 / 1,1 (soglia: 5 o 6, con DELTA 0,9) -> ${okN ? "sì" : "no"}`);
console.log(`P7 -> ${okT && okN ? "PASSA" : "NON PASSA"}`);
