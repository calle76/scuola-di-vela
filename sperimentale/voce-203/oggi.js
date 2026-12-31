// Voce 203, 31 dicembre 2026: barca a due a regime (60 s, vento fermo, fiocco e randa automatici, niente farfalla): peso fuori (S.hike), trapezio disegnato oggi (0..1) e velocita'. Uso: node oggi.js
const fs = require("fs"), path = require("path"), R0 = path.join(__dirname, "../.."), KN = 1.943844, DT = 1 / 240, cl = (x, a, b) => Math.max(a, Math.min(b, x));
const M = new Function(["motore", "fiocco"].map(f => fs.readFileSync(path.join(R0, "js", f + ".js"), "utf8")).join("\n") + "\nreturn { stepFiocco, fioccoAuto };")();
const scotta = A => cl((Math.max(9, A - 17) - 9) / 76, 0, 1);
console.log("nodi | per andatura: peso fuori / trapezio / nodi della barca\n     " + [45, 60, 90, 120, 135, 150, 170].map(a => String(a).padStart(15)).join(""));
for (const kn of [4, 6, 8, 10, 12, 14, 16, 18]) console.log(String(kn).padStart(4) + " " + [45, 60, 90, 120, 135, 150, 170].map(twa => {
  const S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: -1 }, C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN }; let h = 0, u = 0, n = 0;
  for (let t = 0; t < 60; t += DT){ S.h = -twa; S.r = 0; const i = M.stepFiocco(S, C, E, DT); C.sheet = scotta(Math.abs(i.awa)); C.jib = M.fioccoAuto(Math.abs(i.awa), S); if (t > 50){ h += S.hike; u += S.u; n++; } }
  h /= n; return `${h.toFixed(2)}/${cl((h - .3) / .35, 0, 1).toFixed(1)}/${(u / n * KN).toFixed(1)}`.padStart(15); }).join(""));
