// F2.0 (1.4.53, docs/PROPOSTA-FIOCCO-F2.md): la barca a due del gioco (js/) col vento forte. T1: a 90 gradi entro 1 nodo da F4 (fig. 30 e 31, randa e fiocco) da 5 a 10 m/s.
// T2: dopo una raffica di 15 s (sale in 1,5 s; NON PASSA, 6 su 7: a 75 gradi da 10 a 13 m/s a scotta ferma scuffia, dichiarato nella 1.4.53) torna alla velocita' di prima entro 0,1 nodi (difetto trovato dal revisore: restava fino a 0,8 nodi piu' lenta). Gli altri angoli sono solo riportati.
// Uso: node tests/fisica/fiocco_traverso.js [veloce]   (veloce: senza gli altri angoli)
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8"), KN = 1.943844, DT = 0.05;
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto };")();
function best(a, ms){ let b = null, sc = 0, n = 0; for (let s = 0; s <= 1.001; s += .05) for (const j of [undefined, 0, .2, .4, .6, .8, 1]){ n++; const S = { x: 0, y: 0, h: 0, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet: s, tiller: 0, jib: .3 }; let i = { awa: 40 }, cap = false;
  for (let t = 0; t < 60; t += DT){ S.h = 0; S.r = 0; C.jib = j === undefined ? M.fioccoAuto(Math.abs(i.awa), S) : j; i = M.passoBarca(S, C, { twd: a, tws: ms }, DT); if (S.heel > 60 || S.heel < -45){ cap = true; break; } }
  if (cap){ sc++; continue; } if (!b || S.u * KN > b.v) b = { v: S.u * KN, pot: S.pot, flat: S.flat, hike: S.hike, heel: S.heel, s, j }; } return { ...b, sc, n }; }
let male = 0;
const F90 = { 5: 6.4, 6: 7.5, 7: 9.5, 8: 10.8, 9: 11.4, 10: 11.6 }; let ok = 0;
for (const [ms, k] of Object.entries(F90)){ const b = best(90, +ms), d = b.v - k; ok += Math.abs(d) <= 1; console.log(`90° ${ms} m/s: gioco ${b.v.toFixed(1)}, F4 ${k}, scarto ${d >= 0 ? "+" : ""}${d.toFixed(1)} | peso ${(b.hike * 100).toFixed(0)}%, piatta ${b.flat.toFixed(2)}, forza ${(b.pot ?? 1).toFixed(2)}, scuffie ${b.sc}/${b.n}`); }
male += ok !== 6; console.log(`T1 traverso: ${ok} su 6 -> ${ok === 6 ? "PASSA" : "NON PASSA"}`);
function storia(a, ms, picco){ const S = { x: 0, y: 0, h: 0, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet: .45, tiller: 0, jib: .3 }; let i = { awa: 40 }, prima = 0, potMin = 1;
  for (let t = 0; t < 220; t += DT){ S.h = 0; S.r = 0; C.jib = M.fioccoAuto(Math.abs(i.awa), S); i = M.passoBarca(S, C, { twd: a, tws: t > 80 && t < 95 ? ms + (picco - ms) * Math.min(1, (t - 80) / 1.5) : ms }, DT); if (t < 80) prima = S.u * KN; else potMin = Math.min(potMin, S.pot); if (S.heel > 60 || S.heel < -45) return null; } return { prima, dopo: S.u * KN, potMin }; }
let n2 = 0, ok2 = 0, rid = 0; for (const [a, ms, p] of [[90, 8, 10], [90, 9, 12], [90, 10, 13], [75, 8, 10], [75, 10, 13], [110, 9, 11], [110, 10, 13]]){ const r = storia(a, ms, p); n2++; if (r){ ok2 += Math.abs(r.dopo - r.prima) <= .1; rid += r.potMin < .95; } console.log(`T2 ${a}° ${ms} m/s, raffica a ${p}: ${r ? `${r.prima.toFixed(2)} prima, ${r.dopo.toFixed(2)} dopo, forza minima ${r.potMin.toFixed(2)}` : "scuffia"}`); }
const p2 = ok2 === n2 && rid >= 4; male += !p2; console.log(`T2: ${ok2} su ${n2}, forza davvero ridotta in ${rid} -> ${p2 ? "PASSA" : "NON PASSA"}`);
if (process.argv[2] !== "veloce") for (const a of [60, 75, 105, 110, 120, 135, 150, 170]) console.log(`${a}°: ` + [5, 6, 7, 8, 9, 10].map(ms => { const b = best(a, ms); return `${ms} m/s ${b.v.toFixed(1)}${b.sc ? ` (${b.sc}/${b.n} scuffie)` : ""}`; }).join(" | "));
console.log(male ? "ESITO: FALLITO" : "ESITO: OK"); process.exit(male ? 1 : 0);
