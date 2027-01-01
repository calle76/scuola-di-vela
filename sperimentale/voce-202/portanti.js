// Misura il gioco fino alla 1.5.15 (commit 90fd577): dalla 1.5.16 usare dopo.js
// Voce 202, §13: la base alle portanti. Stesso banco di bolina.js; il gioco non e' toccato. Uso: node portanti.js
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
// Alle portanti, gioco 1.5.15 com'e': quanto vale lasciare la base lasca (Massimo, 1° gennaio 2027: «non vedo differenze»). Nodi, e secondi di differenza su 300 metri
G.mod = "oggi"; console.log("nodi rotta | automatica   lasca    tesa   | lasca contro tesa: nodi, %, secondi su 300 m");
for (const kn of [6, 8, 10, 12, 14, 18]) for (const twa of [45, 90, 110, 120, 135, 150, 165]){ const a = corri(kn, twa, undefined), l = corri(kn, twa, 0), t = corri(kn, twa, 1), f = x => x.giu ? "SCUFFIA" : x.v.toFixed(2); console.log(String(kn).padStart(4), String(twa).padStart(5), "|", f(a).padStart(8), f(l).padStart(8), f(t).padStart(8), "  |", (l.v - t.v).toFixed(2), (100 * (l.v / t.v - 1)).toFixed(1) + "%", (300 * KN * (1 / t.v - 1 / l.v)).toFixed(1) + " s"); }
