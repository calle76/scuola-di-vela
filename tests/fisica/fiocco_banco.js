// Livello Fiocco (1.4.47, docs/PROPOSTA-FIOCCO-NEL-GIOCO.md): la barca a due del gioco (js/motore.js + js/fiocco.js) contro i banchi della voce 193.
// G1: velocità a regime con 5 m/s, 11 andature, contro F212 (banco P2), entro 0,4 nodi. G2: bolina a 5, 6, 8 m/s contro F213 (fascia -0,4/+0,4), 10 m/s riportato.
// G5: farfalla contro fiocco dallo stesso lato a 160 gradi apparenti, rapporto della spinta 1,05-1,35. G6: partenza da ferma a ogni angolo, 4-20 nodi, vele
// cazzate e lascate, nessuna barca bloccata (sotto 0,3 m/s dopo 60 s); escluse e contate a parte le 20 con la randa lascata sotto 70 gradi veri (la randa
// tutta aperta li' non porta: ferma anche la Deriva); prua tenuta ferma, quindi qui non si vede la barca che finisce nel vento da ferma. Le scuffie si contano. G7: la Deriva al bit, la danno impronta1b, polare, raffiche.
// Come polare.js: prua tenuta ferma, scotte provate a passi; il fiocco ha le sue scotte provate anche lui. Uso: node tests/fisica/fiocco_banco.js
const fs = require("fs"), path = require("path"), J = p => fs.readFileSync(path.join(__dirname, "..", "..", "js", p), "utf8");
const M = new Function(J("motore.js") + J("fiocco.js") + "\nreturn { step, stepFiocco, FIOCCO, fioccoAuto };")();
const KN = 1.943844;
function regime(twaVero, tws, sh, jb, farf = false, T = 60){ const S = { x: 0, y: 0, h: 0, u: 1, vl: 0, r: 0, fiocco: true, farfalla: farf }, C = { sheet: sh, tiller: 0, jib: jb };
  let info; for (let t = 0; t < T; t += 0.05){ S.h = 0; info = M.stepFiocco(S, C, { twd: twaVero, tws }, 0.05); if (Math.abs(S.heel) > 60) return null; } return { u: S.u, info, S }; }
function migliore(twa, tws, farf = false){ let best = null;
  for (let sh = 0; sh <= 1.0001; sh += 0.05) for (let jb = 0; jb <= 1.0001; jb += 0.1){ const r = regime(twa, tws, sh, jb, farf); if (r && (!best || r.u > best.u)) best = { ...r, sh, jb }; }
  return best; }
const TAB = { 30: 3.98, 40: 4.93, 50: 5.66, 60: 6.23, 70: 6.63, 80: 6.84, 90: 6.85, 100: 6.66, 110: 6.33, 120: 5.91, 130: 5.46 };
let ok1 = 0; console.log("G1, 5 m/s: andatura vera | F212 | gioco | scarto");
for (const [a, v] of Object.entries(TAB)){ const b = migliore(+a, 5), kn = b ? b.u * KN : 0, d = kn - v; ok1 += Math.abs(d) <= 0.4;
  console.log(`  ${a} | ${v.toFixed(2)} | ${kn.toFixed(2)} | ${d >= 0 ? "+" : ""}${d.toFixed(2)} ${Math.abs(d) <= 0.4 ? "ok" : "FUORI"}`); }
console.log(`G1: ${ok1} su 11 -> ${ok1 === 11 ? "PASSA" : "NON PASSA"}`);
const F213 = { 5: [5.3, 5.4, 3.55, 3.8], 6: [5.6, 5.85, 3.7, 3.95], 8: [6.1, 6.5, 3.95, 4.2], 10: [6.5, 6.95, 4.1, 4.35] };
let ok2 = 0, n2 = 0; console.log("G2, bolina (prua a passi di 2 gradi, velocità verso il vento più alta):");
for (const [U, [vm, vb, wm, wb]] of Object.entries(F213)){ let best = null;
  for (let a = 30; a <= 60; a += 2){ const b = migliore(a, +U); if (!b) continue; const lw = b.info.leeway, vmg = b.u * Math.cos((a + Math.abs(lw)) * Math.PI / 180) * KN; if (!best || vmg > best.vmg) best = { a, vmg, kn: b.u * KN, lw }; }
  const okv = best.kn >= vm - 0.4 && best.kn <= vb + 0.4, okw = best.vmg >= wm - 0.4 && best.vmg <= wb + 0.4; if (+U !== 10){ n2 += 2; ok2 += okv + okw; }
  console.log(`  ${U} m/s | velocità ${best.kn.toFixed(2)} (${(vm - 0.4).toFixed(2)}-${(vb + 0.4).toFixed(2)}) ${okv ? "ok" : "FUORI"} | verso il vento ${best.vmg.toFixed(2)} (${(wm - 0.4).toFixed(2)}-${(wb + 0.4).toFixed(2)}) ${okw ? "ok" : "FUORI"} | prua ${best.a}°, scarroccio ${Math.abs(best.lw).toFixed(1)}°${+U === 10 ? " (riportato)" : ""}`); }
console.log(`G2: ${ok2} su ${n2} -> ${ok2 === n2 ? "PASSA" : "NON PASSA"}`);
/* G5: a 160 gradi apparenti; con 5 m/s veri la prua per 160 apparenti e' circa 165 veri: si cerca la prua vera che da' 160 apparenti */
function a160(farf){ let best = null; for (let a = 150; a <= 178; a += 1){ const b = migliore(a, 5, farf); if (b && Math.abs(Math.abs(b.info.awa) - 160) < 2.5 && (!best || Math.abs(Math.abs(b.info.awa) - 160) < Math.abs(Math.abs(best.info.awa) - 160))) best = { ...b, a }; } return best; }
const c5 = a160(false), f5 = a160(true), sp = b => b.info.drive;
console.log(`G5: a ${Math.abs(c5.info.awa).toFixed(0)} e ${Math.abs(f5.info.awa).toFixed(0)} gradi apparenti, spinta fiocco dallo stesso lato ${sp(c5).toFixed(1)} N, a farfalla ${sp(f5).toFixed(1)} N, rapporto ${(sp(f5) / sp(c5)).toFixed(3)} -> ${sp(f5) / sp(c5) >= 1.05 && sp(f5) / sp(c5) <= 1.35 ? "PASSA" : "NON PASSA"} (velocità ${(c5.u * KN).toFixed(2)} e ${(f5.u * KN).toFixed(2)} nodi)`);
let bloc = [], n6 = 0, escl = 0, esclFerme = 0, scuf = 0;
for (const kn of [4, 8, 12, 16, 20]) for (let a = 40; a <= 180; a += 20) for (const sh of [0, 1]) for (const jb of [0, 1]){ n6++;
  const S = { x: 0, y: 0, h: 0, u: 0, vl: 0, r: 0, fiocco: true }, C = { sheet: sh, tiller: 0, jib: jb }; let cap = false;
  for (let t = 0; t < 60; t += 0.05){ S.h = 0; M.stepFiocco(S, C, { twd: a, tws: kn / KN }, 0.05); if (Math.abs(S.heel) > 60){ cap = true; break; } }
  if (cap) scuf++; if (sh === 1 && a < 70){ escl++; esclFerme += !cap && S.u < 0.3; continue; }
  if (!cap && S.u < 0.3) bloc.push(`${kn} nodi ${a}° randa ${sh ? "lascata" : "cazzata"} fiocco ${jb ? "lascato" : "cazzato"}: ${S.u.toFixed(2)} m/s`); }
console.log(`G6: ${n6 - escl} partenze da ferma valutate (escluse ${escl}, di cui ferme ${esclFerme}), scuffie ${scuf}, bloccate ${bloc.length}${bloc.length ? ": " + bloc.slice(0, 8).join("; ") : ""} -> ${bloc.length ? "NON PASSA" : "PASSA"}`);
