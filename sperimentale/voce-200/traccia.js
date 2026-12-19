// Voce 200: una virata che scuffia (S1, 16 nodi) passo passo, oggi e con la variante "0,8 s"; poi da cosa dipendono le scuffie. Uso: node traccia.js
const { carica } = require("../oss-173/banco_virata.js"), V = require("../oss-173/varianti.js"), B = require("./banco.js"), DT = 1 / 240, KN = 1.943844;
const M = { oggi: carica(), nuova: carica(B.variante({ passa: .8 })) };
const g = V.griglia(M.nuova, true, { ...V.G1, kn: [16] }), sc = g.casi.filter(c => c.sc); for (const k of ["twa", "sheet", "raf", "oltre", "bar"]) console.log(k, JSON.stringify(sc.reduce((o, c) => (o[c[k]] = (o[c[k]] || 0) + 1, o), {})));
const c = sc[Math.floor(sc.length / 2)]; console.log(JSON.stringify(c)); const [dk, prima] = c.raf.split(",").map(Number);
for (const [n, m] of Object.entries(M)){ console.log("== " + n); const S = { x: 0, y: 0, h: -c.twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true }, C = { sheet: c.sheet, tiller: 0, jib: .1 }, E = { twd: 0, tws: 16 / KN }; let i = { awa: 30 }, passa = false, fatto = false;
  for (let t = 0; t < 40; t += DT){ S.h = -c.twa; S.r = 0; C.jib = m.fioccoAuto(Math.abs(i.awa)); i = m.passoBarca(S, C, E, DT); }
  let k = 0, tp = null; for (let t = 0; t < prima + 10; t += DT, k++){ E.tws = (16 + dk * Math.min(1, t / 1.5)) / KN; const b = t - prima, a = m.norm180(-S.h); if (b < 0){ S.h = -c.twa; S.r = 0; } else { if (a < 0) passa = true; if (passa && a < -c.oltre) fatto = true; const d = (fatto ? 0 : -c.bar) - C.tiller; C.tiller += Math.sign(d) * Math.min(Math.abs(d), 1.6 * DT); }
    C.jib = m.fioccoAuto(Math.abs(i.awa)); i = m.passoBarca(S, C, E, DT); if (passa && tp === null) tp = t;
    if (b >= 0 && k % 60 === 0 && b < 5) console.log(`${b.toFixed(2)} s prua ${a.toFixed(0)} app ${i.awa.toFixed(0)} v ${(S.u * KN).toFixed(1)} sb ${S.heel.toFixed(0)} peso ${S.hike.toFixed(2)} lato ${i.side.toFixed(0)} N piatta ${S.flat.toFixed(2)} pot ${S.pot.toFixed(2)} sv ${S.tw84.toFixed(2)}`);
    if (S.heel > 60 || S.heel < -45){ console.log(`SCUFFIA a ${b.toFixed(2)} s`); break; } } }
