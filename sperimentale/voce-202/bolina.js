// Misura il gioco fino alla 1.5.15 (commit 90fd577): dalla 1.5.16 usare dopo.js
// Voce 202 §12: perche' di bolina la base tesa perde, e due modelli candidati. Copia in memoria di js/motore.js e js/fiocco.js; il gioco non e' toccato. Rotta fissa, vento costante, scotte automatiche, 60 s, media degli ultimi 20.
//   oggi: il gioco; A: di bolina la base lasca frena (K sui 9,1 m² della randa); B: A, e in piu' con vento medio la base tesa di bolina non toglie portanza. m: da 0 (vento leggero) a 1 (medio), sul vento apparente fra W0 e W1 nodi. Col vento largo (t = 1 in vela84) tutto come oggi
// Uso: node bolina.js [K W0 W1]
const fs = require("fs"), path = require("path"), R0 = path.join(__dirname, "../../js/"), KN = 1.943844, DT = 1 / 60, cl = (x, a, b) => Math.max(a, Math.min(b, x));
const cambia = (t, a, b) => { if (t.split(a).length !== 2) throw "riga: " + a; return t.replace(a, () => b); };
const G = { mod: "oggi", K: +(process.argv[2] || .03), W0: +(process.argv[3] || 9), W1: +(process.argv[4] || 14), m: 0, b: undefined };
let mot = fs.readFileSync(R0 + "motore.js", "utf8"), fio = fs.readFileSync(R0 + "fiocco.js", "utf8");
mot = cambia(mot, "tesaMax = S => S.base === undefined ? 1 : 1 - TESA.toglie * S.base;", "tesaMax = S => S.base === undefined ? 1 : 1 - TESA.toglie * S.base, tesaBol = S => S.base === undefined || G.mod !== 'B' ? tesaMax(S) : 1 - TESA.toglie * S.base * (1 - G.m);");
mot = cambia(mot, "Math.max(flGiu, Math.min(tesaMax(S), av84", "Math.max(flGiu, Math.min(tesaBol(S), av84");
mot = cambia(mot, "if (C.fiocco){ const J", "if (S.base !== undefined && G.mod !== 'oggi') Dg += q * G.K * (1 - S.base) * G.m * (1 - liscio84((A - V84.b1) / (V84.b2 - V84.b1))); if (C.fiocco){ const J");
mot = cambia(mot, "if (S.flat === undefined) S.flat = 1;", "G.m = Math.max(0, Math.min(1, (aws * 1.943844 - G.W0) / (G.W1 - G.W0))); if (S.flat === undefined) S.flat = 1;");
const pezzi = fs.readFileSync(R0 + "gioco.js", "utf8").split("\n").filter(l => /^  (const|let|function) (bomaAuto|AUTO_K|AUTO_HEEL0|AUTO_)/.test(l)).join("\n");
const M = new Function("G", mot + "\n" + fio + "\n" + pezzi + "\nreturn { stepFiocco, fioccoAuto, bomaAuto, AUTO_K, AUTO_HEEL0, BOAT, vela84 };")(G);
function corri(kn, twa, b){ const S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: -1, base: b }, C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa }, s = 0, n = 0, hh = 0;
  for (let t = 0; t < 60; t += DT){ S.h = -twa; S.r = 0; C.sheet = cl((M.bomaAuto(Math.abs(i.awa), S) + M.AUTO_K * Math.max(0, Math.abs(S.heel) - M.AUTO_HEEL0) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom), 0, 1); C.jib = M.fioccoAuto(Math.abs(i.awa), S);
    i = M.stepFiocco(S, C, E, DT); if (Math.abs(S.heel) > 60) return { giu: true }; if (t > 40){ s += S.u; hh += Math.abs(S.heel); n++; } } return { v: s / n * KN, heel: hh / n, aws: i.aws * KN }; }
/* la causa: forze della sola randa a 17 gradi d'incidenza, 30 di vento apparente */
{ const p = M.vela84(17, 30, 1, 1, 0, 1), t = M.vela84(17, 30, 1, .78, 0, .78), a = Math.PI / 6, sp = ([L, D]) => L * Math.sin(a) - D * Math.cos(a), la = ([L, D]) => L * Math.cos(a) + D * Math.sin(a); console.log(`randa a 30 gradi apparenti, lasca -> tesa: portanza ${p[0].toFixed(3)} -> ${t[0].toFixed(3)}, resistenza ${p[1].toFixed(3)} -> ${t[1].toFixed(3)}, spinta avanti ${sp(p).toFixed(3)} -> ${sp(t).toFixed(3)} (${(100 * (sp(t) / sp(p) - 1)).toFixed(0)}%), forza di lato ${(100 * (la(t) / la(p) - 1)).toFixed(0)}%`); }
const BB = [0, .25, .5, .75, 1]; let n = 0;
for (const mod of ["oggi", "A", "B"]){ G.mod = mod; console.log(`\n${mod}, K ${G.K}, apparente ${G.W0}-${G.W1} nodi: scarto dall'automatica / sbandamento\n kn rotta  aws |` + BB.map(b => ("base " + b).padStart(11)).join("") + "  migliore");
  for (const kn of [4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 25]) for (const twa of mod === "oggi" ? [45] : [45, 60, 70, 90, 120]){ const a = corri(kn, twa, undefined), L = BB.map(b => (n++, corri(kn, twa, b))), v = L.map(x => x.giu ? -99 : 100 * (x.v / a.v - 1)); console.log(String(kn).padStart(3), String(twa).padStart(4), a.aws.toFixed(0).padStart(5), "|" + L.map((x, j) => (x.giu ? "SCUFFIA" : v[j].toFixed(1) + "%/" + x.heel.toFixed(0)).padStart(11)).join(""), "  " + BB[v.indexOf(Math.max(...v))]); } }
console.log("\nprove:", n);
