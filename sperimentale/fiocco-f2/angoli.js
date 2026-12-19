// F2 del Fiocco: angoli migliori di bolina e di poppa (VMG) e velocita', barca a due contro Deriva. Prua tenuta ferma, scotta della randa provata a passi, fiocco automatico, farfalla provata.
// Serve a sapere quanto va rifatta la guida dei rivali (js/regate.js), tarata sulla Deriva. Uso: node angoli.js
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8"), KN = 1.943844, R = Math.PI / 180, DT = 0.02;
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto };")();
function reg(fio, kn, twa, sheet, farf){ const S = { x: 0, y: 0, h: 0, u: 2, vl: 0, r: 0, fiocco: fio, farfalla: farf }, C = { sheet, tiller: 0, jib: .3 }, E = { twd: twa, tws: kn / KN }; let i = { awa: 40 };
  for (let t = 0; t < 45; t += DT){ S.h = 0; S.r = 0; if (fio) C.jib = M.fioccoAuto(Math.abs(i.awa)); i = M.passoBarca(S, C, E, DT); if (S.heel > 60 || S.heel < -45) return null; }
  const v = Math.hypot(S.u, S.vl), rotta = Math.atan2(Math.abs(S.vl), S.u) / R; return { v: v * KN, cog: twa + rotta, vmg: v * Math.cos((twa + rotta) * R) * KN }; }
function best(fio, kn, twa){ let b = null; for (const f of fio && twa >= 140 ? [false, true] : [false]) for (let s = 0; s <= 1.001; s += .1){ const r = reg(fio, kn, twa, s, f); if (r && (!b || r.v > b.v)) b = { ...r, f }; } return b; }
for (const fio of [false, true]) for (const kn of [6, 8, 10, 12, 14, 16]){ let up = null, dn = null, tr = best(fio, kn, 90);
  for (let a = 34; a <= 60; a += 2){ const r = best(fio, kn, a); if (r && (!up || r.vmg > up.vmg)) up = { a, ...r }; } for (let a = 130; a <= 180; a += 5){ const r = best(fio, kn, a); if (r && (!dn || r.vmg < dn.vmg)) dn = { a, ...r }; }
  console.log(`${fio ? "Fiocco" : "Deriva"} ${kn} nodi: bolina prua ${up.a}°, rotta ${up.cog.toFixed(0)}°, ${up.v.toFixed(2)} nodi, VMG ${up.vmg.toFixed(2)} | traverso ${tr ? tr.v.toFixed(2) : "scuffia"} | poppa prua ${dn.a}°${dn.f ? " a farfalla" : ""}, ${dn.v.toFixed(2)} nodi, VMG ${(-dn.vmg).toFixed(2)}`); }
