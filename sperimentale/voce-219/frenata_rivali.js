// Voce 219 §29, copia di voce-214/taglio.js: il fiocco automatico riceve lo stato della barca (S), come nel gioco dalla 1.4.75, e in fondo stampa la riga per FR_TAB.
// Voce 214, passo 0: fino a che angolo dal vento lascare frena (almeno 0,5 m/s in 3 s dal regime), Deriva e Fiocco, venti 6, 10, 14 nodi. Uso: node frenata_rivali.js
const fs = require("fs"), path = require("path"), J = p => fs.readFileSync(path.join(__dirname, "..", "..", "js", p), "utf8");
const M = new Function(J("motore.js") + J("fiocco.js") + "\nreturn { step, stepFiocco, fioccoAuto, BOAT, norm180 };")();
const MANI = process.argv[2] !== "subito"; /* le mani dei rivali del Fiocco: muoviScotta in js/regate.js; «subito» = scotta aperta di colpo, come nel banco della 214 */
const KN = 1.943844, dt = 0.02;
const sc = A => Math.max(0, Math.min(1, (Math.max(M.BOAT.minBoom, A - 17) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom)));
function perde(fio, kn, twa){ const S = { x: 0, y: 0, h: twa, u: 0.5, vl: 0, r: 0, fiocco: fio }, C = { sheet: 0.3, tiller: 0, jib: 0.3 }, E = { twd: 0, tws: kn / KN };
  const p = () => { C.tiller = Math.max(-1, Math.min(1, M.norm180(S.h - twa) / 25 + S.r * 0.03)); const i = fio ? M.stepFiocco(S, C, E, dt) : M.step(S, C, E, dt); if (fio) C.jib = C.sheet > 0.9 ? 1 : M.fioccoAuto(Math.abs(i.awa), S); return i; };
  let i = p(); for (let t = 0; t < 60; t += dt){ C.sheet = sc(Math.abs(i.awa)); i = p(); } const v0 = S.u; for (let t = 0; t < 3; t += dt){ C.sheet = MANI && fio ? C.sheet + (1 - C.sheet) * Math.min(1, dt * 3) : 1; p(); } return [v0, v0 - S.u]; }
const quote = [];
for (const fio of [false, true]) for (const kn of [6, 10, 14]){ const tab = []; let r = `${fio ? "Fiocco" : "Deriva"} ${String(kn).padStart(2)} nodi:`;
  for (let a = 45; a <= 130; a += 5){ const [v0, d] = perde(fio, kn, a); tab.push(+d.toFixed(2)); if (fio && d >= .5) quote.push(d / v0); r += ` ${a}:${d.toFixed(2)}(${(d / v0 * 100).toFixed(0)}%)`; } console.log(r); console.log('  tabella: ' + JSON.stringify(tab)); }
quote.sort((a, b) => a - b); const m = quote[quote.length >> 1]; console.log(`Fiocco, dove la frenata serve (almeno 0,5 m/s): ${quote.length} casi, quota persa in 3 s mediana ${(100 * m).toFixed(0)}% (da ${(100 * quote[0]).toFixed(0)} a ${(100 * quote[quote.length - 1]).toFixed(0)}), FR_T = ${(-3 / Math.log(1 - m)).toFixed(1)} s`);
