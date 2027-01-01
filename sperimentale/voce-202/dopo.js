// Voce 202 §12-13: il gioco dalla 1.5.16 com'e', tutte le rotte. Uso: [POPPA=0.14] node dopo.js
//   oggi: il gioco; A: di bolina la base lasca frena (K sui 9,1 m² della randa); B: A, e in piu' con vento medio la base tesa di bolina non toglie portanza. m: da 0 (vento leggero) a 1 (medio), sul vento apparente fra W0 e W1 nodi. Col vento largo (t = 1 in vela84) tutto come oggi
// Uso: node bolina.js [K W0 W1]
const fs = require("fs"), path = require("path"), R0 = path.join(__dirname, "../../js/"), KN = 1.943844, DT = 1 / 60, cl = (x, a, b) => Math.max(a, Math.min(b, x));
const cambia = (t, a, b) => { if (t.split(a).length !== 2) throw "riga: " + a; return t.replace(a, () => b); };
const G = { mod: "oggi", K: +(process.argv[2] || .03), W0: +(process.argv[3] || 9), W1: +(process.argv[4] || 14), m: 0, b: undefined };
let mot = fs.readFileSync(R0 + "motore.js", "utf8"), fio = fs.readFileSync(R0 + "fiocco.js", "utf8");
if (process.env.POPPA) mot = cambia(mot, "poppa: 0.14,", "poppa: " + process.env.POPPA + ",");
const pezzi = fs.readFileSync(R0 + "gioco.js", "utf8").split("\n").filter(l => /^  (const|let|function) (bomaAuto|AUTO_K|AUTO_HEEL0|AUTO_)/.test(l)).join("\n");
const M = new Function("G", mot + "\n" + fio + "\n" + pezzi + "\nreturn { stepFiocco, fioccoAuto, bomaAuto, AUTO_K, AUTO_HEEL0, BOAT, vela84 };")(G);
function corri(kn, twa, b){ const S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: -1, base: b }, C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa }, s = 0, n = 0, hh = 0;
  for (let t = 0; t < 60; t += DT){ S.h = -twa; S.r = 0; C.sheet = cl((M.bomaAuto(Math.abs(i.awa), S) + M.AUTO_K * Math.max(0, Math.abs(S.heel) - M.AUTO_HEEL0) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom), 0, 1); C.jib = M.fioccoAuto(Math.abs(i.awa), S);
    i = M.stepFiocco(S, C, E, DT); if (Math.abs(S.heel) > 60) return { giu: true }; if (t > 40){ s += S.u; hh += Math.abs(S.heel); n++; } } return { v: s / n * KN, heel: hh / n, aws: i.aws * KN }; }
console.log("nodi rotta | automatica | base 0, 0.25, 0.5, 0.75, 1: scarto % / sbandamento | migliore | lasca - tesa in nodi e %");
for (const kn of [4, 6, 8, 10, 12, 14, 18, 22, 25]) for (const twa of [45, 60, 70, 90, 120, 135, 150, 165]){ const a = corri(kn, twa, undefined), X = [0, .25, .5, .75, 1].map(b => corri(kn, twa, b)), v = X.map(x => x.giu ? -99 : 100 * (x.v / a.v - 1)); console.log(String(kn).padStart(3), String(twa).padStart(4), a.v.toFixed(2).padStart(6), "|", X.map((x, j) => (v[j].toFixed(1) + "/" + x.heel.toFixed(0)).padStart(9)).join(""), " |", [0, .25, .5, .75, 1][v.indexOf(Math.max(...v))], "|", (X[0].v - X[4].v).toFixed(2), (100 * (X[0].v / X[4].v - 1)).toFixed(1) + "%"); }
