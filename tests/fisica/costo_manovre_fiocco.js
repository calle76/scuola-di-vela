// Secondi persi in una virata e in una strambata dalla barca a due (F2.1), come costo_manovre.js: 60 s con la manovra a 5 s contro 60 s dritti.
// Scotte automatiche come nel gioco; in poppa farfalla. Uso: node costo_manovre_fiocco.js
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8");
const { passoBarca, fioccoAuto, norm180, BOAT, RUD2_SICURA } = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto, norm180, BOAT, RUD2_SICURA };")();
const DT = 0.01, K = 1.6, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), sheetFor = a => clamp((Math.max(BOAT.minBoom, Math.abs(a) - 17) - BOAT.minBoom) / (BOAT.maxBoom - BOAT.minBoom), 0, 1);
function corsa(kn, twa, manovra){ const E = { twd: 0, tws: kn / 1.944 }, S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, lv: 2, fiocco: true, farfalla: twa > 90 }; let info = { awa: twa }, til = 0, cap = false;
  const tieni = h => { const e = norm180(h - S.h); til += clamp(clamp(-e / 25, -RUD2_SICURA, RUD2_SICURA) - til, -K * DT, K * DT); info = passoBarca(S, { sheet: sheetFor(info.awa), tiller: til, jib: fioccoAuto(Math.abs(info.awa), S) }, E, DT); if (Math.abs(S.heel) > 60) cap = true; };
  for (let t = 0; t < 40; t += DT) tieni(-twa); const y0 = S.y; for (let t = 0; t < 60; t += DT) tieni(manovra && t > 5 ? twa : -twa);
  return cap ? null : (S.y - y0) * (twa < 90 ? -1 : 1); }
const R = { v: [], p: [] };
for (const kn of [6, 8, 10, 12, 14, 16]) console.log(`${kn} nodi: ` + [["virata", 45, "v"], ["strambata", 165, "p"]].map(([n, a, q]) => { const d = corsa(kn, a, false), m = corsa(kn, a, true); if (d === null || m === null) return `${n} (${a}°) scuffia`; const s = (d - m) / (d / 60); R[q].push(s); return `${n} (${a}°) persi ${s.toFixed(1)} s [${(d / 60 * 1.944).toFixed(2)} nodi utili]`; }).join("; "));
for (const q of ["v", "p"]){ const x = R[q].sort((a, b) => a - b); console.log(`${q === "v" ? "virata" : "strambata"}: mediana ${x[x.length >> 1].toFixed(1)} s, da ${x[0].toFixed(1)} a ${x[x.length - 1].toFixed(1)} (${x.length} venti)`); }
