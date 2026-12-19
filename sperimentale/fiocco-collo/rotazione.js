// Freno dello scafo alla rotazione per la barca a due (yawRho di RUD2, solo in FIOCCO.rud2), tarato sulla virata rossa di F4; blu e verde di controllo (come il banco P5).
// Vento 6,5 m/s, da bolina a bolina (angolo del VMG migliore nel gioco); la barra sale alla velocita' data fino al massimo e torna al centro a 10 gradi dalla bolina nuova.
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8"), DT = 1 / 240, KN = 1.943844;
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { stepFiocco, fioccoAuto, FIOCCO, norm180 };")(), sc = A => Math.max(0, Math.min(1, (Math.max(9, A - 17) - 9) / 76));
function regime(h){ const S = { x: 0, y: 0, h, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet: .2, tiller: 0, jib: .2 }, E = { twd: 0, tws: 6.5 }; for (let t = 0; t < 60; t += DT){ S.h = h; S.r = 0; const i = M.stepFiocco(S, C, E, DT); C.sheet = sc(Math.abs(i.awa)); C.jib = M.fioccoAuto(Math.abs(i.awa)); } return { S, C }; }
let g0 = 45, best = 0; for (let h = 34; h <= 56; h++){ const { S } = regime(h), vmg = S.u * Math.cos(h * Math.PI / 180) + S.vl * 0; if (vmg > best){ best = vmg; g0 = h; } }
const B = regime(g0); console.log(`bolina migliore ${g0} gradi, ${(B.S.u * KN).toFixed(2)} nodi`);
function vira(rho, vel, dm){ M.FIOCCO.rud2.yawRho = rho; const S = { ...B.S }, C = { ...B.C }, E = { twd: 0, tws: 6.5 }; let f = false, mn = 9; const u0 = S.u;
  for (let t = 0; t < 30; t += DT){ const a = M.norm180(S.h); if (a < -g0 + 10) f = true; const d = C.tiller * 45; C.tiller = (f ? Math.max(0, d - vel * DT) : Math.min(dm, d + vel * DT)) / 45; const i = M.stepFiocco(S, C, E, DT); C.sheet = sc(Math.abs(i.awa)); C.jib = M.fioccoAuto(Math.abs(i.awa)); mn = Math.min(mn, S.u); if (M.norm180(S.h) <= -g0) return { t, p: mn / u0 * 100 }; } return { t: 99, p: mn / u0 * 100 }; }
const F4 = [["rossa", 14, 41, 3.4], ["blu", 35, 45, 2.9], ["verde", 8, 27.5, 5]], riga = r => F4.map(([n, v, d, m]) => { const x = vira(r, v, d); return `${n} ${x.t.toFixed(2)} s (F4 ${m}), resta ${x.p.toFixed(0)}%`; }).join(" | ");
for (const r of [0, .25, .5, .75, 1, 1.35, 1.75]) console.log(`yawRho ${r}: ${riga(r)}`);
let lo = 0, hi = 3; for (let i = 0; i < 30; i++){ const m = (lo + hi) / 2; if (vira(m, 14, 41).t > 3.4) hi = m; else lo = m; } console.log(`tarato sulla rossa: yawRho ${lo.toFixed(3)}: ${riga(lo)}`);
