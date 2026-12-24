// Livello Fiocco (1.4.47), G3: la virata della barca a due nel gioco contro le virate misurate (F4): minimo fra 1,8 e 3,8 nodi, di nuovo al 90% della velocità
// di prima entro 15 s. 20 virate col pilota: vento 6-7 m/s, barra a fondo con velocità fra le virate di F4 (8-35 gradi/s del timone), semi fissi.
// Il pilota: bolina a 45 gradi veri a regime, poi barra fino alla bolina nuova, poi la tiene a 45 gradi; scotte del fiocco e della randa automatiche come nel gioco.
const fs = require("fs"), path = require("path"), J = p => fs.readFileSync(path.join(__dirname, "..", "..", "js", p), "utf8");
const M = new Function(J("motore.js") + J("fiocco.js") + "\nreturn { stepFiocco, fioccoAuto, BOAT, norm180 };")();
const KN = 1.943844, D2R = Math.PI / 180;
const scotta = A => Math.max(0, Math.min(1, (Math.max(M.BOAT.minBoom, A - 17) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom))); // come autoSheet del gioco
function virata(U, vel){ const twd = 0, S = { x: 0, y: 0, h: 45, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet: 0.2, tiller: 0, jib: 0.2 }, dt = 0.02; let info, t = 0;
  const pilota = h0 => { C.tiller = Math.max(-1, Math.min(1, M.norm180(S.h - h0) / 25 + S.r * 0.03)); };
  for (; t < 60; t += dt){ pilota(45); info = M.stepFiocco(S, C, { twd, tws: U }, dt); C.sheet = scotta(Math.abs(info.awa)); C.jib = M.fioccoAuto(Math.abs(info.awa), S); }
  const v0 = S.u; let vmin = v0, fase = 0, t90 = null, hMax = -999; /* hMax: la prua non deve mai passare da poppa (sarebbe una strambata) */
  for (t = 0; t < 40; t += dt){
    if (fase === 0){ C.tiller = Math.min(1, C.tiller + vel / 45 * dt); if (M.norm180(S.h) < -35) fase = 1; } /* barra verso sinistra: dal 45 al -45 (la barra a dritta orza qui: segno di prova) */
    else pilota(-45);
    info = M.stepFiocco(S, C, { twd, tws: U }, dt); C.sheet = scotta(Math.abs(info.awa)); C.jib = M.fioccoAuto(Math.abs(info.awa), S);
    vmin = Math.min(vmin, S.u); hMax = Math.max(hMax, Math.abs(M.norm180(S.h))); if (fase === 1 && t90 === null && S.u >= 0.9 * v0) t90 = t; if (Math.abs(S.heel) > 60) return { cap: true };
  }
  return { v0: v0 * KN, vmin: vmin * KN, t90, fine: S.h, hMax }; }
let s = 4401; const caso = () => (s = (s * 16807) % 2147483647) / 2147483647; let ok = 0; const R = [];
for (let k = 0; k < 20; k++){ const U = 6 + caso(), vel = 8 + 27 * caso(), r = virata(U, vel); R.push(r);
  const okr = !r.cap && r.vmin >= 1.8 && r.vmin <= 3.8 && r.t90 !== null && r.t90 <= 15 && r.hMax <= 90 && Math.abs(M.norm180(r.fine) + 45) < 10; ok += okr;
  console.log(`  ${U.toFixed(2)} m/s, barra ${vel.toFixed(0)}°/s | prima ${r.cap ? "scuffia" : r.v0.toFixed(2)} | minimo ${r.cap ? "-" : r.vmin.toFixed(2)} | 90% dopo ${r.t90 === null ? "mai" : r.t90.toFixed(1)} s | prua finale ${r.fine === undefined ? "-" : M.norm180(r.fine).toFixed(0)}, la piu' lontana dal vento ${r.hMax === undefined ? "-" : r.hMax.toFixed(1)} ${okr ? "ok" : "FUORI"}`); }
console.log(`G3: ${ok} su 20 -> ${ok >= 20 ? "PASSA" : "NON PASSA"}`);
