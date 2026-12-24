// Voce 219 §8: di bolina (45 gradi), quanto costa mollare il fiocco (tutto lascato, che sbatte), con la randa rifatta o no; e quanto costa con le quote di spinta 31% (gioco) e 48% (F234) nel conto a mano.
// Uso: node sperimentale/voce-219/fiocco_mollato.js
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8");
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto, FIOCCO };")(), KN = 1.943844, DT = 1 / 30, H = v => M.FIOCCO.barca.hullF(v);
function v(kn, sheet, jib){ const S = { x: 0, y: 0, h: -45, u: 1.5, vl: 0, r: 0, fiocco: true }, C = { sheet, tiller: 0, jib: .3 }, E = { twd: 0, tws: kn / KN }; let i = { awa: 30 }, s = 0, n = 0;
  for (let t = 0; t < 50; t += DT){ S.h = -45; S.r = 0; C.jib = jib === null ? M.fioccoAuto(Math.abs(i.awa)) : jib; i = M.passoBarca(S, C, E, DT); if (Math.abs(S.heel) > 60) return 0; if (t > 35){ s += S.u; n++; } } return s / n; }
const inv = R => { let a = 0, b = 6; for (let k = 0; k < 50; k++){ const m = (a + b) / 2; H(m) < R ? a = m : b = m; } return a; }, p = x => (100 * x).toFixed(1).padStart(5) + "%";
console.log("nodi | mollato, randa ferma | mollato, randa rifatta | a mano, senza il 31% della spinta | senza il 48%");
for (const kn of [6, 8, 10, 12, 14]){ const G = [...Array(26).keys()].map(k => k / 25), A = G.map(s => v(kn, s, null)), B = G.map(s => v(kn, s, 1)), m = Math.max(...A), k = A.indexOf(m), R = H(m);
  console.log(String(kn).padStart(4), "|", p(1 - B[k] / m), "|", p(1 - Math.max(...B) / m), "|", p(1 - inv(.69 * R) / m), "|", p(1 - inv(.52 * R) / m)); }
