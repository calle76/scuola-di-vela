// Voce 193, P4 (docs/PROPOSTA-VOCE-193.md): la virata con 6-7 m/s contro le virate misurate di F4 (fig. 5, lette il 17 ott, archivio/PROPOSTA-STALLO-TIMONE.md §7).
// Primo motore in movimento, il più semplice: solo il moto in avanti (massa per accelerazione = spinta delle vele - resistenza dello scafo), la prua che gira
// come nelle tre virate misurate (circa 85-90 gradi in 2,9, 3,4 e 5 s, profilo dolce), scarroccio e sbandamento trascurati durante la virata.
// Vele: la tabella a regolazione ottima di banco_velocita.js (P1), con la riduzione di potenza oltre il raddrizzamento (P3, P7). Scafo: resistenza di F212.
// IPOTESI nostre: (a) con meno di 10 gradi apparenti le vele sbattono e frenano con coefficiente CS = 0,10 (provati 0,05 e 0,20); (b) massa 275 kg (F212)
// più il 10% d'acqua trascinata (provati 0 e 20%); (c) le vele sono subito regolate al meglio (ottimista); (d) niente rollio dell'equipaggio (pessimista);
// (e) prima prova: resistenza del timone trascurata (0 su 6, perde il 20-30% contro il 42-58% di F4); seconda prova, stessa sera: la resistenza del
// timone di F212 (q·1,2e-4·barra², il termine dello scafo di banco_velocita), con la barra di F4 per ogni virata: 47 gradi (2,9 s), 41 (3,4 s), 27,5 (5 s),
// profilo a mezzo seno (IPOTESI nostra sulla forma). Rischio: il termine di F212 e' tarato per barre piccole, qui va fino a 47 gradi. Soglia P4: minimo fra 1,8 e 3,8 nodi; di nuovo al 90% della velocità di prima entro 15 s.
"use strict";
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, "banco_velocita.js"), "utf8").split("// P2: F212")[0];
const B = new Function("require", "__dirname", src + "; return { risolvi, interp, TA, TX, TY, V, D, S, BRACCIO, RM, R, KN };")(require, __dirname);
const { interp, R, KN } = B;
function bolina(U){ let best = null, x1 = [2.5, 4, 0];
  for (let gt = 30; gt <= 60; gt++){ const r = B.risolvi(gt, U, true, x1); if (r.res > 1e-3) continue; x1 = r.x; const vmg = r.vb * Math.cos((gt + r.x[1]) * R);
    if (!best || vmg > best.vmg) best = { gt, vmg, vb: r.vb }; }
  return best; }
function spinta(U, vb, gt, CS){ /* gt: angolo dal vento vero della prua (0 = prua al vento) */
  const a = Math.abs(gt) * R, ua = Math.sqrt(U * U + vb * vb + 2 * U * vb * Math.cos(a)), ga = Math.atan2(U * Math.sin(a), U * Math.cos(a) + vb) / R, qa = .5 * 1.2 * ua * ua * B.S;
  if (ga < 10) return -qa * CS;
  let XS = qa * interp(ga, B.TA, B.TX); const YS = qa * interp(ga, B.TA, B.TY), mh = YS * B.BRACCIO; if (mh > B.RM) XS *= B.RM / mh; return XS; }
const BARRA = { 2.9: 47, 3.4: 41, 5: 27.5 };
function virata(U, T, CS, km, kt = 1){
  const b = bolina(U), g0 = b.gt, m = 275 * (1 + km), dt = 0.01; let v = b.vb, t = 0, vmin = v, t90 = null;
  for (; t < 40; t += dt){
    const gt = t < T ? g0 * Math.cos(Math.PI * t / T) : -g0; /* da +g0 a -g0: la prua passa per il vento a meta' */
    const d = t < T ? kt * (BARRA[T] || 41) * Math.sin(Math.PI * t / T) : 0, XT = .5 * 1025 * v * v * .974 * 1.2e-4 * d * d;
    const X = spinta(U, v, gt, CS) - interp(v, B.V, B.D) * 9.80665 - XT; v = Math.max(0, v + X / m * dt); vmin = Math.min(vmin, v);
    if (t > T && t90 === null && v >= 0.9 * b.vb) t90 = t; }
  return { g0, v0: b.vb * KN, vmin: vmin * KN, t90 }; }
console.log("vento m/s | durata della virata s | bolina: angolo, nodi | minimo nodi (% di prima) | di nuovo al 90% dopo s   [CS 0,10, acqua 10%]");
let ok = 0, n = 0;
for (const U of [6, 7]) for (const T of [2.9, 3.4, 5]){ const r = virata(U, T, .10, .10); n++; const okr = r.vmin >= 1.8 && r.vmin <= 3.8 && r.t90 !== null && r.t90 <= 15; ok += okr;
  console.log(`${U} | ${T} | ${r.g0}°, ${r.v0.toFixed(2)} | ${r.vmin.toFixed(2)} (${(100 * r.vmin / r.v0).toFixed(0)}%) | ${r.t90 === null ? "mai" : r.t90.toFixed(1)} ${okr ? "ok" : "FUORI"}`); }
console.log(`P4: ${ok} su ${n} dentro -> ${ok === n ? "PASSA" : "NON PASSA"}`);
console.log("sensibilita' (6,5 m/s, 3,4 s): minimo nodi / 90% dopo s");
for (const CS of [.05, .10, .20]) for (const km of [0, .10, .20]){ const r = virata(6.5, 3.4, CS, km); console.log(`  CS ${CS.toFixed(2)}, acqua ${km * 100}% | ${r.vmin.toFixed(2)} / ${r.t90 === null ? "mai" : r.t90.toFixed(1)}`); }
for (const kt of [0, .5, 1]){ const r = virata(6.5, 3.4, .10, .10, kt); console.log(`  timone x${kt} (3,4 s, 41 gradi) | ${r.vmin.toFixed(2)} / ${r.t90 === null ? "mai" : r.t90.toFixed(1)}`); }
console.log("F4 (fig. 5): minimo 2,8-3,3 nodi da 6,2-7,4 (42-53%), circa 10 s per tornare vicino a prima");
