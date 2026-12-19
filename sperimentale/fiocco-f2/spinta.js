// F2.0: perche' al traverso col vento forte la barca a due corre troppo. A 90 gradi e velocita' imposta (quella di F4), spinta e forza di lato del gioco contro i coefficienti di F212
// (tabella del foglio, area 12,7 m2), ridotti come dice F4 (tutte le forze dello stesso fattore quando lo sbandamento supera 220 kgf.m, braccio 3,21 m come i banchi). Uso: node spinta.js
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8"), KN = 1.943844, R = Math.PI / 180, DT = 0.02, G0 = 9.80665;
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto, FIOCCO, fiInterp, BOAT };")();
const G = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100], CX = [-0.1, -0.04, 0.19, 0.405, 0.625, 0.85, 1.055, 1.24, 1.32, 1.32, 1.27], CY = [0, 0, 1.25, 1.47, 1.51, 1.49, 1.425, 1.28, 1.05, 0.8, 0.62];
const F4 = { 5: 6.4, 6: 7.5, 7: 9.5, 8: 10.8, 9: 11.4, 10: 11.6 };
for (const twa of [60, 90, 120]) for (const ms of [5, 6, 7, 8, 9, 10]){ const v = F4[ms] / KN; let b = null;
  for (let s = 0; s <= 1.001; s += .05){ const S = { x: 0, y: 0, h: 0, u: v, vl: 0, r: 0, fiocco: true }, C = { sheet: s, tiller: 0, jib: .3 }; let i = { awa: 60 }, cap = false;
    for (let t = 0; t < 20; t += DT){ S.h = 0; S.r = 0; S.u = v; C.jib = M.fioccoAuto(Math.abs(i.awa)); i = M.passoBarca(S, C, { twd: twa, tws: ms }, DT); if (S.heel > 60 || S.heel < -45){ cap = true; break; } }
    if (!cap && (!b || i.drive > b.i.drive)) b = { i, s, flat: S.flat, hike: S.hike, heel: S.heel }; }
  if (!b){ console.log(twa, ms, "scuffia"); continue; }
  const A = Math.abs(b.i.awa), wx = ms * Math.cos(twa * R) + v, wy = ms * Math.sin(twa * R), aws = Math.hypot(wx, wy), q = 0.5 * M.BOAT.rho * aws * aws * 12.7, X = q * M.fiInterp(A, G, CX) / G0, Y = q * M.fiInterp(A, G, CY) / G0, f = Math.min(1, 220 / (Y * 3.21));
  console.log(`${twa}° ${ms} m/s, barca a ${F4[ms]} nodi: apparente ${A.toFixed(0)}° ${aws.toFixed(1)} m/s | spinta gioco ${(b.i.drive / G0).toFixed(0)}, F212 piena ${X.toFixed(0)}, ridotta ${(X * f).toFixed(0)} (x${f.toFixed(2)}) kgf | lato gioco ${(Math.abs(b.i.side) / G0).toFixed(0)}, F212 piena ${Y.toFixed(0)}, ridotta ${(Y * f).toFixed(0)} | scotta ${b.s.toFixed(2)}, appiattita ${b.flat.toFixed(2)}, peso ${(b.hike * 100).toFixed(0)}%, sband. ${b.heel.toFixed(0)}°`); }
