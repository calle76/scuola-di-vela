// Quanto conta il prodiere: barca del gioco (1.5.9) a rotta tenuta, randa automatica con sicurezza; fiocco e peso del prodiere sbagliati apposta. Q = quota del peso che sposta il prodiere.
// Voce 229, 31 dicembre 2026: raffica del 40% per 10 s, il prodiere copia in ritardo il peso automatico. Uso: node verso.js 0.7 (quota del peso che sposta il prodiere)
const fs = require("fs"), R0 = require("path").join(__dirname, "../../js/"), KN = 1.943844, DT = 1 / 120, cl = (x, a, b) => Math.max(a, Math.min(b, x));
let mot = fs.readFileSync(R0 + "motore.js", "utf8"); const riga = "let peso = S.hike;"; if (mot.split(riga).length !== 2) throw "riga"; 
mot = mot.replace(riga, riga + " if (S.pm !== undefined) peso = (1 - S.q) * S.hike + S.q * S.pm;");
const gio = fs.readFileSync(R0 + "gioco.js", "utf8"), pezzi = gio.split("\n").filter(l => /^  (const|let|function) (bomaAuto|AUTO_K|AUTO_HEEL0|AUTO_)/.test(l)).join("\n");
const M = new Function(mot + "\n" + fs.readFileSync(R0 + "fiocco.js", "utf8") + "\n" + pezzi + "\nreturn { stepFiocco, fioccoAuto, bomaAuto, AUTO_K, AUTO_HEEL0, BOAT, FIOCCO };")();
const randa = (i, S) => cl((M.bomaAuto(Math.abs(i.awa), S) + M.AUTO_K * Math.max(0, Math.abs(S.heel) - M.AUTO_HEEL0) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom), 0, 1);
let corriQ = .7; const nuova = twa => ({ x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: -1 });
function corri(kn, twa, o){ const S = nuova(twa), C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa }, s = 0, n = 0, hm = 0, hh = 0, giu = false; S.q = corriQ;
  for (let t = 0; t < 90; t += DT){ S.h = -twa; S.r = 0; C.sheet = randa(i, S); C.jib = cl(M.fioccoAuto(Math.abs(i.awa), S) + (o.dj || 0) / 72, 0, 1); if (o.jib !== undefined && t > 20) C.jib = o.jib; if (o.pm !== undefined && t > 20) S.pm = o.pm;
    i = M.stepFiocco(S, C, E, DT); if (Math.abs(S.heel) > 60) return { v: 0, giu: true, t }; if (t > 60){ s += S.u; hh += S.heel; n++; } } return { v: s / n * KN, heel: hh / n, hike: S.hike }; }
const p = (a, b) => b.giu ? " SCUFFIA" : ((100 * (b.v / a.v - 1)).toFixed(1) + "%").padStart(8);

const Q = +process.argv[2];
for (const kn of [10, 12, 14]) for (const twa of [45, 90, 120]) { const out = []; for (const rit of [0.5, 1, 1.5, 2, 3]){ const S = nuova(twa), C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa }, r = "", st = [], mx = 0, mn = 0; S.q = Q;
  for (let t = 0; t < 60; t += DT){ S.h = -twa; S.r = 0; const g = t < 40 ? 0 : t < 41 ? t - 40 : t < 50 ? 1 : t < 51 ? 51 - t : 0; E.tws = kn * (1 + .4 * g) / KN; C.sheet = randa(i, S); C.jib = M.fioccoAuto(Math.abs(i.awa), S); st.push(Math.max(0, S.hike || 0)); if (t >= 40) S.pm = st[Math.max(0, st.length - 1 - Math.round(rit / DT))];
    i = M.stepFiocco(S, C, E, DT); if (t >= 40){ mx = Math.max(mx, S.heel); mn = Math.min(mn, S.heel); } if (Math.abs(S.heel) > 60){ r = " SCUFFIA a " + (t - 40).toFixed(1) + " s"; break; } } out.push(`${rit}s ${mx.toFixed(0)}/${mn.toFixed(0)}${r}`); }
  console.log("quota", Q, kn, twa, "sottovento/sopravento:", out.join(" | ")); }
for (const kn of [6, 10, 14]) for (const twa of [45, 90]){ const b = corri(kn, twa, {}); console.log("quota", Q, kn, twa, "peso dentro", p(b, (() => { corriQ = Q; return corri(kn, twa, { pm: 0 }); })())); }
