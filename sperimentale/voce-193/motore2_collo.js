// Voce 193, P5 (docs/PROPOSTA-VOCE-193.md): fiocco a collo contro fiocco che sbatte, 20 virate per tipo; soglia: a collo gira piu' in fretta in almeno 18 coppie su 20.
// Motore di P4 (motore2_virata.js: moto in avanti, vele di P1, resistenza dello scafo e del timone di F212) piu' la rotazione: inerzia * accelerazione
// angolare = momento del timone (F212, q·L·4,42e-3·barra) + momento del fiocco (F216 tabella 14) - smorzamento dell'acqua (Kq·r·|r|, come il gioco).
// IPOTESI nostre: inerzia 500 kg·m² (il gioco ha 200, stimato 1/2,5 del 470: FISICA-E-TARATURE.md, revisione del 17 ott); smorzamento Kq tarato su UNA
// virata di F4 (la rossa: barra a 14 gradi/s fino a 41, da bolina a bolina in 3,4 s), le altre due (blu 2,9 s, verde 5 s) sono il controllo;
// momento del fiocco = coefficiente di F216 · pressione del vento apparente · area delle vele 12,7 m² · lunghezza 4,7 m (scala nostra: F216 e' di
// uno yacht di 70 piedi in scala 1:17, e divide per area^1,5: qui il momento e' alto del 32%, corretto nel gioco 1.4.52; provata anche l'area del solo fiocco 3,6 m²), applicato finche' il vento apparente e' entro 15 gradi dalla prua.
// 18 dic sera, seconda prova: smorzamento lineare Nr·½ρL³·v·r («node motore2_collo.js lin [inerzia]»), perche' quello quadratico schiacciava i controlli.
// Il timone torna al centro quando la prua e' a 10 gradi dalla bolina nuova (ipotesi nostra). Le 20 virate: vento 6-7 m/s e barra fra le tre di F4, semi fissi.
"use strict";
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, "banco_velocita.js"), "utf8").split("// P2: F212")[0];
const B = new Function("require", "__dirname", src + "; return { risolvi, interp, TA, TX, TY, V, D, S, BRACCIO, RM, R, KN };")(require, __dirname);
const { interp, R, KN } = B, IZ = +(process.argv[3] || 500), LB = 4.7;
const GA = [0, 5, 15], SBATTE = [.01, .06, .12], COLLO = [-.21, -.19, -.13];
function bolina(U){ let best = null, x1 = [2.5, 4, 0];
  for (let gt = 30; gt <= 60; gt++){ const r = B.risolvi(gt, U, true, x1); if (r.res > 1e-3) continue; x1 = r.x; const vmg = r.vb * Math.cos((gt + r.x[1]) * R);
    if (!best || vmg > best.vmg) best = { gt, vmg, vb: r.vb }; }
  return best; }
const BOL = {}; const bol = U => BOL[U] || (BOL[U] = bolina(U));
function vento(U, vb, gt){ const a = Math.abs(gt) * R, ua = Math.sqrt(U * U + vb * vb + 2 * U * vb * Math.cos(a)); return { ga: Math.atan2(U * Math.sin(a), U * Math.cos(a) + vb) / R, qa: .5 * 1.2 * ua * ua }; }
function spinta(U, vb, gt){ const { ga, qa } = vento(U, vb, gt), q = qa * B.S;
  if (ga < 10) return -q * .10;
  let XS = q * interp(ga, B.TA, B.TX); const mh = q * interp(ga, B.TA, B.TY) * B.BRACCIO; if (mh > B.RM) XS *= B.RM / mh; return XS; }
let TIPO = "quad"; /* quad: Kq·r·|r| (come il gioco); lin: Nr·½ρL³·v·r (derivata idrodinamica, proporzionale alla velocita' della barca) */
function virata(U, vel, dmax, Kq, fiocco, Sf = B.S){
  const b = bol(U), g0 = b.gt, dt = 0.005; let v = b.vb, psi = g0, r = 0, t = 0, d = 0, vmin = v, tFine = null, finito = false;
  for (; t < 20; t += dt){
    if (!finito && psi < -g0 + 10) finito = true;
    d = finito ? Math.max(0, d - vel * dt) : Math.min(dmax, d + vel * dt);
    const q = .5 * 1025 * v * v * .974, { ga, qa } = vento(U, v, psi);
    let Nf = 0; if (fiocco && ga <= 15) Nf = -interp(ga, GA, fiocco === "collo" ? COLLO : SBATTE) * qa * Sf * LB; /* positivo = aiuta a girare */
    const N = q * 4.83 * 4.42e-3 * d + Nf - (TIPO === "lin" ? Kq * .5 * 1025 * 4.7 ** 3 * v * r : Kq * r * Math.abs(r));
    r += N / IZ * dt; psi -= r / R * dt;
    const X = spinta(U, v, psi) - interp(v, B.V, B.D) * 9.80665 - q * 1.2e-4 * d * d; v = Math.max(0, v + X / (275 * 1.1) * dt); vmin = Math.min(vmin, v);
    if (tFine === null && psi <= -g0) tFine = t; }
  return { tFine, vmin: vmin * KN, v0: b.vb * KN }; }
/* taratura di Kq sulla virata rossa (14 gradi/s fino a 41: 3,4 s), col fiocco che sbatte */
if (process.argv[2] === "lin") TIPO = "lin";
let lo = TIPO === "lin" ? 1e-4 : 10, hi = TIPO === "lin" ? 10 : 20000; for (let i = 0; i < 60; i++){ const m = Math.sqrt(lo * hi), r = virata(6.5, 14, 41, m, "sbatte"); if (r.tFine === null || r.tFine > 3.4) hi = m; else lo = m; }
const KQ = Math.sqrt(lo * hi);
console.log(TIPO === "lin" ? `smorzamento lineare: Nr' tarato sulla rossa ${KQ.toFixed(4)}` : `Kq tarato sulla rossa: ${KQ.toFixed(0)} N·m·s² (il gioco: 400)`);
for (const [nome, vel, dm, f4] of [["rossa", 14, 41, 3.4], ["blu", 35, 47, 2.9], ["verde", 8, 27.5, 5]]){ const r = virata(6.5, vel, dm, KQ, "sbatte");
  console.log(`  controllo ${nome}: da bolina a bolina ${r.tFine === null ? "mai" : r.tFine.toFixed(2)} s (F4 ${f4}), minimo ${r.vmin.toFixed(2)} nodi`); }
let s = 19501; const caso = () => (s = (s * 16807) % 2147483647) / 2147483647;
let ok = 0; const gu = [];
console.log("P5, 20 coppie: vento, barra | sbatte s | a collo s | guadagno s");
for (let k = 0; k < 20; k++){ const U = 6 + caso(), a = caso(), vel = 8 + 27 * a, dm = 27.5 + 19.5 * a;
  const sb = virata(U, vel, dm, KQ, "sbatte"), co = virata(U, vel, dm, KQ, "collo"); const g = sb.tFine - co.tFine; gu.push(g); ok += g > 0;
  console.log(`  ${U.toFixed(2)} m/s, ${vel.toFixed(0)}°/s fino a ${dm.toFixed(0)}° | ${sb.tFine.toFixed(2)} | ${co.tFine.toFixed(2)} | ${g.toFixed(2)}`); }
console.log(`P5: a collo piu' in fretta in ${ok} coppie su 20 (soglia 18) -> ${ok >= 18 ? "PASSA" : "NON PASSA"}; guadagno medio ${(gu.reduce((a, b) => a + b, 0) / 20).toFixed(2)} s`);
const sb = virata(6.5, 14, 41, KQ, "sbatte", 3.6), co = virata(6.5, 14, 41, KQ, "collo", 3.6);
console.log(`scala col solo fiocco (3,6 m²), virata rossa: ${sb.tFine.toFixed(2)} contro ${co.tFine.toFixed(2)} s, guadagno ${(sb.tFine - co.tFine).toFixed(2)} s`);
