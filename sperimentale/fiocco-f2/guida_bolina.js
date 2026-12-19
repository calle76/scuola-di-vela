// F2.2: la guida dei rivali (prua fissa con la barra di muoviTimone, scotta di sheetFor, fiocco automatico) nelle due barche, vento fermo, senza browser.
//  bolina: velocita' verso il vento per angolo tenuto (ai.up) e per correzione della scotta (ai.trim), in per cento della migliore; ferma: da ferma, riparte a quell'angolo?; attesa: velocita' a vele mollate
// Uso: node guida_bolina.js bolina|ferma|attesa
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8"), KN = 1.943844, DT = 1 / 60;
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto, BOAT, norm180, norm360, D2R };")(), cl = (v, a, b) => Math.max(a, Math.min(b, v));
function corsa({ fio, kn, up, trim = 0, u0 = 2, T = 60, molla = false, gain = 18, react = 5 }){
  const s = { x: 0, y: 0, h: M.norm360(-up), u: u0, vl: 0, r: 0, boomSide: -1, heel: 0, heelRate: 0, hike: .3, fiocco: fio, farfalla: true }, c = { sheet: molla ? 1 : .2, tiller: 0, jib: .3 }, w = { twd: 0, tws: kn / KN }; let i = null, y0 = 0, t0 = 0, sc = false, up2 = 0;
  for (let t = 0; t < T; t += DT){ const d = M.norm360(-up), til = cl(M.norm180(s.h - d) / gain + s.r * .02, -1, 1) * (s.u < 0 ? -1 : 1); c.tiller += (til - c.tiller) * Math.min(1, DT * react);
    const bt = Math.max(M.BOAT.minBoom, Math.abs(i ? i.awa : 60) - 17 + trim); let sh = molla ? 1 : cl((bt - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom), 0, 1); if (s.heel > 22) sh = Math.min(1, sh + .2); c.sheet += (sh - c.sheet) * Math.min(1, DT * 3);
    c.jib = c.sheet > .9 ? 1 : M.fioccoAuto(Math.abs(i ? i.awa : 60)); for (let k = 0; k < 3; k++) i = M.passoBarca(s, c, w, DT / 3); if (Math.abs(s.heel) > 60) sc = true;
    if (t >= T / 2 && !t0){ t0 = t; y0 = s.y; } }
  return { vmg: (y0 - s.y) / (T - t0) * KN, u: s.u * KN, h: Math.abs(M.norm180(s.h)), sc }; }
const che = process.argv[2] || "bolina";
if (che === "bolina") for (const fio of [false, true]) for (const kn of [6, 8, 10, 12, 14]){ const A = []; for (let up = 40; up <= 60; up += 2) A.push([up, corsa({ fio, kn, up }).vmg]); const m = Math.max(...A.map(a => a[1])), b = A.find(a => a[1] === m)[0];
  console.log(`${fio ? "Fiocco" : "Deriva"} ${kn} nodi, migliore ${b}° ${m.toFixed(2)}: ` + A.map(a => `${a[0]}:${(a[1] / m * 100 - 100).toFixed(1)}`).join(" ") + " | scotta a " + b + "°: " + [-6, -4, -2, 0, 2, 4, 6].map(q => `${q}:${(corsa({ fio, kn, up: b, trim: q }).vmg / m * 100 - 100).toFixed(1)}`).join(" ")); }
if (che === "ferma") for (const fio of [false, true]) for (const kn of [6, 10, 14]) console.log(`${fio ? "Fiocco" : "Deriva"} ${kn} nodi, velocita' dopo 8 s da ferma: ` + [24, 28, 32, 36, 40, 44, 48].map(up => { const r = corsa({ fio, kn, up, u0: 0, T: 8 }); return `${up}:${r.u.toFixed(1)} (prua ${r.h.toFixed(0)})`; }).join(" "));
if (che === "attesa") for (const fio of [false, true]) for (const kn of [6, 10, 14]) console.log(`${fio ? "Fiocco" : "Deriva"} ${kn} nodi, vele mollate 40 s: ` + [30, 35, 40, 45, 50, 55, 62].map(up => { const r = corsa({ fio, kn, up, u0: 1, T: 40, molla: true }); return `${up}:${r.u.toFixed(1)}/${r.vmg.toFixed(1)} (${r.h.toFixed(0)})`; }).join(" ") + "  velocita'/verso il vento (prua)");
