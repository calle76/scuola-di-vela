// Voce 202: quanto contano piattezza della randa (base: S.flat) e svergolamento (cunningham: S.tw84) tenuti fissi a mano, contro l'automatico di oggi.
// Barca del gioco a rotta tenuta, randa, fiocco e peso automatici. 31 dicembre 2026. Uso: node posta.js
const fs = require("fs"), path = require("path"), R0 = path.join(__dirname, "../../js/"), KN = 1.943844, DT = 1 / 60, cl = (x, a, b) => Math.max(a, Math.min(b, x));
const mot0 = fs.readFileSync(R0 + "motore.js", "utf8"), fio = fs.readFileSync(R0 + "fiocco.js", "utf8");
const pezzi = fs.readFileSync(R0 + "gioco.js", "utf8").split("\n").filter(l => /^  (const|let|function) (bomaAuto|AUTO_K|AUTO_HEEL0|AUTO_)/.test(l)).join("\n");
const cambia = (t, a, b) => { if (t.split(a).length !== 2) throw "riga: " + a; return t.replace(a, b); };
const carica = mot => new Function(mot + "\n" + fio + "\n" + pezzi + "\nreturn { stepFiocco, fioccoAuto, bomaAuto, AUTO_K, AUTO_HEEL0, BOAT, FIOCCO };")();
const M0 = carica(mot0);
// variante: la piattezza toglie portanza a tutte le andature (oggi sopra 60 gradi apparenti non conta)
const M1 = carica(cambia(cambia(mot0, "let cl2 = CL(al) * lf * k0,", "let cl2 = CL(al) * lf * k0 * fl,"), "(fl * (1 - t) + t) * w", "fl * w"));
function corri(M, kn, twa, o){ const S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: -1 }, C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN };
  let i = { awa: twa }, s = 0, n = 0, hh = 0, f = 0, w = 0, bm = 0;
  for (let t = 0; t < 70; t += DT){ S.h = -twa; S.r = 0; if (o.fl !== undefined){ S.flat = o.fl; S.tw84 = o.tw; }
    C.sheet = cl((M.bomaAuto(Math.abs(i.awa), S) + M.AUTO_K * Math.max(0, Math.abs(S.heel) - M.AUTO_HEEL0) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom), 0, 1); C.jib = M.fioccoAuto(Math.abs(i.awa), S);
    i = M.stepFiocco(S, C, E, DT); if (Math.abs(S.heel) > 60) return { giu: true }; if (t > 45){ s += S.u; hh += Math.abs(S.heel); f += S.flat; w += S.tw84; bm = Math.abs(i.awa); n++; } }
  return { v: s / n * KN, heel: hh / n, fl: f / n, tw: w / n, awa: bm }; }
const p = (a, b) => (b.giu ? "SCUFFIA" : (100 * (b.v / a.v - 1)).toFixed(1) + "%/" + b.heel.toFixed(0)).padStart(10);
let casi = 0;
for (const [nome, M] of [["OGGI", M0], ["VARIANTE: piattezza a ogni andatura", M1]]){ console.log("\n== " + nome + " ==  scarto di velocita' dall'automatico di OGGI / sbandamento in gradi");
  console.log(" kn rotta  awa | auto nodi sb  flat   tw |" + ["1/0", "1/.09", "1/.186", ".8/0", ".8/.09", ".8/.186", ".6/0", ".6/.186"].map(x => x.padStart(10)).join(""));
  for (const kn of [4, 6, 10, 12, 14, 18, 22]) for (const twa of [42, 45, 50, 70, 90, 120, 150]){ const b = corri(M0, kn, twa, {}); if (b.giu){ console.log(kn, twa, "auto scuffia"); continue; }
    const r = [[1, 0], [1, .09], [1, .186], [.8, 0], [.8, .09], [.8, .186], [.6, 0], [.6, .186]].map(([fl, tw]) => { casi++; return corri(M, kn, twa, { fl, tw }); });
    console.log(String(kn).padStart(3), String(twa).padStart(4), b.awa.toFixed(0).padStart(5), "|", b.v.toFixed(2).padStart(6), b.heel.toFixed(0).padStart(5), b.fl.toFixed(2), b.tw.toFixed(3), "|" + r.map(x => p(b, x)).join("")); } }
console.log("\nprove fisse:", casi);
