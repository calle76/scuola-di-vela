// Oss. 173: varianti della correzione contro i criteri S1-S6 (docs/PROPOSTA-SCUFFIA-FIOCCO-173.md). js/ non si tocca: le varianti cambiano il testo letto.
// Uso: RIF=v1.4.50 node varianti.js (tutte le varianti, sul gioco di prima); node varianti.js gioco (js/ com'e' adesso). Le rotte che scuffiano gia' andando dritte non sono virate: contate a parte ("dritte").
const { carica } = require("./banco_virata.js"), DT = 1 / 240, KN = 1.943844;
const sost = (s, a, b) => { if (s.split(a).length !== 2) throw Error("testo non trovato una volta sola: " + a); return s.replace(a, b); };
const damp = s => sost(s, "rollI: 450,", "rollDamp: 900, rollI: 450,");
const rientro = x => s => sost(sost(s, "Math.min(1, dt / 0.9)", "Math.min(1, dt / (BOAT.hikeIn && hikeTarget < S.hike ? BOAT.hikeIn : 0.9))"), "rollI: 450,", `hikeIn: ${x}, rollI: 450,`);
const V = { gioco: s => s, A: damp, "B0.6": rientro(.6), "B0.45": rientro(.45), "B0.3": rientro(.3), "C0.6": s => rientro(.6)(damp(s)), "C0.45": s => rientro(.45)(damp(s)), "C0.3": s => rientro(.3)(damp(s)) };
const G1 = { bar: [35 / 45, 1], sheet: [0, .05, .11], twa: [40, 45, 50], oltre: [30, 45, 60], raf: [[0, 1], [3, .5], [3, 1.5], [3, 3]], kn: [6, 8, 10, 12, 14, 16] };
const G2 = { bar: [.6, .9], sheet: [.02, .08, .15], twa: [38, 43, 55], oltre: [35, 50, 65], raf: [[1.5, 1], [4, .8], [5, 2], [-3, 1]], kn: [7, 9, 11, 13, 15, 17] };
function regime(M, fio, kn, twa, sheet, T = 40){ const S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: fio }, C = { sheet, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; let info = { awa: 30 };
  for (let t = 0; t < T; t += DT){ S.h = -twa; S.r = 0; if (fio) C.jib = M.fioccoAuto(Math.abs(info.awa)); info = M.passoBarca(S, C, E, DT); if (S.heel > 60 || S.heel < -45) return { S, C, info, sc: true }; } return { S, C, info }; }
function griglia(M, fio, G){ let n = 0, so = 0, sv = 0, np = 0, mn = 0, dr = 0; const casi = [], per = {};
  for (const kn of G.kn) for (const twa of G.twa) for (const sheet of G.sheet){ const R = regime(M, fio, kn, twa, sheet); if (R.sc){ dr += 24; continue; }
    for (const bar of G.bar) for (const oltre of G.oltre) for (const [dk, prima] of G.raf){
      const S = { ...R.S }, C = { ...R.C }, E = { twd: 0, tws: 0 }; let info = R.info, passa = false, fatto = false, sc = 0; n++;
      for (let t = 0; t < prima + 12; t += DT){ E.tws = (kn + dk * Math.min(1, t / 1.5)) / KN; const b = t - prima, a = M.norm180(-S.h);
        if (b < 0){ S.h = -twa; S.r = 0; } else { if (a < 0) passa = true; if (passa && a < -oltre) fatto = true; const d = (fatto ? 0 : -bar) - C.tiller; C.tiller += Math.sign(d) * Math.min(Math.abs(d), 1.6 * DT); }
        if (fio) C.jib = M.fioccoAuto(Math.abs(info.awa)); info = M.passoBarca(S, C, E, DT); if (b >= 0) mn = Math.min(mn, S.heel);
        if (S.heel > 60 || S.heel < -45){ sc = Math.sign(S.heel); break; } }
      casi.push({ kn, twa, sheet, raf: String([dk, prima]), oltre, bar, sc }); if (sc > 0) so++; if (sc < 0){ sv++; per[kn] = (per[kn] || 0) + 1; } if (!passa) np++; } }
  return { n, so, sv, np, mn, per, dr, casi }; }
function dritti(M){ let n = 0, s = 0; const salti = [[8, 14], [10, 18], [12, 22], [14, 7], [16, 8], [18, 6], [12, 3]];
  for (const [a, b] of salti) for (const twa of [45, 60, 90, 120]) for (const sheet of [0, .2, .5]) { const R = regime(M, true, a, twa, sheet); if (R.sc) continue; n++;
    const { S, C } = R, E = { twd: 0, tws: a / KN }; let info = R.info; for (let t = 0; t < 15; t += DT){ E.tws = (a + (b - a) * Math.min(1, t)) / KN; S.h = -twa; S.r = 0; C.jib = M.fioccoAuto(Math.abs(info.awa)); info = M.passoBarca(S, C, E, DT); if (S.heel > 60 || S.heel < -45){ s++; break; } } }
  return { n, s }; }
const sh = a => Math.max(0, Math.min(1, (Math.max(9, Math.abs(a) - 17) - 9) / 76));
function g3(M){ const o = []; for (const ms of [6, 7]) for (const bar of [35 / 45, 1]) for (const twa of [40, 45, 50]){ const R = regime(M, true, ms * KN, twa, 0), { S, C } = R, E = { twd: 0, tws: ms }, u0 = S.u; let info = R.info, mn = 9, f = false, t90 = null, cap = false;
    for (let t = 0; t < 30; t += DT){ const a = M.norm180(-S.h); if (a < -(twa - 5)) f = true; const m = f ? Math.max(-.6, Math.min(.6, (M.norm180(S.h - twa)) / 20 + S.r * .02)) : -bar, d = m - C.tiller; C.tiller += Math.sign(d) * Math.min(Math.abs(d), 1.6 * DT);
      C.jib = M.fioccoAuto(Math.abs(info.awa)); info = M.passoBarca(S, C, E, DT); if (S.heel > 60 || S.heel < -45){ cap = true; break; } mn = Math.min(mn, S.u * KN); if (f && t90 === null && S.u > .9 * u0) t90 = t; }
    o.push({ mn, t90, ok: !cap && mn >= 1.8 && mn <= 3.8 && t90 !== null && t90 <= 15 }); } return o; }
if (require.main === module){
const M0 = carica(), D = [G1, G2].map(G => griglia(M0, false, G)), reg = M => [6, 8, 10, 12, 14, 16].flatMap(k => [45, 60, 90, 120, 160].map(a => { const r = regime(M, true, k, a, sh(a * .7), 60); return r.sc ? NaN : r.S.u * KN; }));
console.log("Deriva S1/S2: scuffie " + D.map(d => `${d.so + d.sv}/${d.n} (dritte ${d.dr}) min ${d.mn.toFixed(1)}`).join(" ; ")); const r0 = reg(M0);
for (const k of process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(V)){ const M = carica(V[k]), g = [G1, G2].map(G => griglia(M, true, G)), r = reg(M), d = dritti(M), v = g3(M);
  const dm = Math.max(...r.map((x, i) => Number.isNaN(x) && Number.isNaN(r0[i]) ? 0 : Math.abs(x - r0[i])));
  console.log(`${k.padEnd(6)} ` + g.map((x, i) => `S${i + 1}: sopravv ${x.sv} sottov ${x.so} su ${x.n} (dritte ${x.dr}), non passa ${x.np}, min ${x.mn.toFixed(1)}`).join(" | ") + ` | S4 scarto ${dm.toFixed(4)} su ${r.filter(x => !Number.isNaN(x)).length} | S5 ${v.filter(x => x.ok).length}/${v.length} min ${Math.min(...v.map(x => x.mn)).toFixed(2)}-${Math.max(...v.map(x => x.mn)).toFixed(2)} 90% ${Math.max(...v.map(x => x.t90 ?? 99)).toFixed(1)} s | S6 ${d.s}/${d.n}`); }
}
module.exports = { griglia, G1, G2 };
