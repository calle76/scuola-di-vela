// Voce 214, passo 0: fino a che angolo dal vento lascare frena (almeno 0,5 m/s in 3 s dal regime), Deriva e Fiocco, venti 6, 10, 14 nodi. Uso: node taglio.js
const fs = require("fs"), path = require("path"), J = p => fs.readFileSync(path.join(__dirname, "..", "..", "js", p), "utf8");
const M = new Function(J("motore.js") + J("fiocco.js") + "\nreturn { step, stepFiocco, fioccoAuto, BOAT, norm180 };")();
const KN = 1.943844, dt = 0.02;
const sc = A => Math.max(0, Math.min(1, (Math.max(M.BOAT.minBoom, A - 17) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom)));
function perde(fio, kn, twa){ const S = { x: 0, y: 0, h: twa, u: 0.5, vl: 0, r: 0, fiocco: fio }, C = { sheet: 0.3, tiller: 0, jib: 0.3 }, E = { twd: 0, tws: kn / KN };
  const p = () => { C.tiller = Math.max(-1, Math.min(1, M.norm180(S.h - twa) / 25 + S.r * 0.03)); const i = fio ? M.stepFiocco(S, C, E, dt) : M.step(S, C, E, dt); if (fio) C.jib = C.sheet > 0.9 ? 1 : M.fioccoAuto(Math.abs(i.awa)); return i; };
  let i = p(); for (let t = 0; t < 60; t += dt){ C.sheet = sc(Math.abs(i.awa)); i = p(); } const v0 = S.u; C.sheet = 1; for (let t = 0; t < 3; t += dt) p(); return [v0, v0 - S.u]; }
for (const fio of [false, true]) for (const kn of [6, 10, 14]){ let r = `${fio ? "Fiocco" : "Deriva"} ${String(kn).padStart(2)} nodi:`;
  for (let a = 45; a <= 130; a += 5){ const [v0, d] = perde(fio, kn, a); r += ` ${a}:${d.toFixed(2)}(${(d / v0 * 100).toFixed(0)}%)`; } console.log(r); }
