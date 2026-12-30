// Voce 230: bolina del Fiocco a 10 m/s contro il calcolo di Masuyama (F213 fig. 3, tabella a 10 m/s, vele al 65%). Uso: node bolina_forte.js
const fs = require("fs"), J = p => fs.readFileSync(__dirname + "/../../js/" + p, "utf8"), KN = 1.943844, M = new Function(J("motore.js") + J("fiocco.js") + "\nreturn { stepFiocco };")();
const F = { 40: [6.95, 5.01], 42: [7.18, 5.02], 44: [7.42, 5.01], 46: [7.65, 4.99], 48: [7.87, 4.95], 50: [8.10, 4.89], 52: [8.33, 4.82], 54: [8.57, 4.73], 56: [8.80, 4.62], 58: [9.05, 4.50], 60: [9.29, 4.36] };
console.log("prua | nodi gioco | F213 | scarto | verso il vento gioco | F213 | angolo con lo scarroccio");
for (const a in F){ let b = null; for (let sh = 0; sh <= 1.0001; sh += 0.1) for (let jb = 0; jb <= 1.0001; jb += 0.1){ const S = { x: 0, y: 0, h: 0, u: 1, vl: 0, r: 0, fiocco: true }; let i, ok = true;
    for (let t = 0; t < 60 && ok; t += 0.05){ S.h = 0; i = M.stepFiocco(S, { sheet: sh, tiller: 0, jib: jb }, { twd: +a, tws: 10 }, 0.05); ok = Math.abs(S.heel) <= 60; } if (ok && (!b || S.u > b.u)) b = { u: S.u, l: Math.abs(i.leeway) }; }
  const v = b.u * KN, w = v * Math.cos((+a + b.l) * Math.PI / 180); console.log(`${a} | ${v.toFixed(2)} | ${F[a][0].toFixed(2)} | ${(v - F[a][0]).toFixed(2)} | ${w.toFixed(2)} | ${F[a][1].toFixed(2)} | ${(+a + b.l).toFixed(1)}`); }
