// Oss. 173: scuffia virando di bolina col Fiocco, vera o difetto? Rifa' la virata con le due barche del gioco (js/motore.js e js/fiocco.js, letti e non modificati).
// Gesto: bolina a regime, raffica a rampa (1,5 s), barra alla velocita' del gioco (1,6 della corsa al secondo) fino a `bar`, tenuta finche' la prua e' `oltre` gradi dopo il vento, poi al centro.
// Scuffia come nel gioco: sbandamento sopra 60 o sotto -45. Uso: node banco_virata.js
const fs = require("fs"), path = require("path"), J = path.join(__dirname, "..", "..", "js");
const leggi = n => process.env.RIF ? require("child_process").execFileSync("git", ["show", `${process.env.RIF}:js/${n}`], { cwd: __dirname, encoding: "utf8" }) : fs.readFileSync(path.join(J, n), "utf8"); // RIF=v1.4.50: prima della correzione
const src = leggi("motore.js") + "\n" + leggi("fiocco.js");
const carica = (f = s => s) => new Function(f(src) + "\nreturn { passoBarca, FIOCCO, BOAT, norm180, fioccoAuto, RUD2_SICURA };")();
const DT = 1 / 240, KN = 1.943844;
function vira(M, o){ // o: fio, kn, raf (nodi della raffica), prima (s fra inizio raffica e barra), bar, oltre, sheet, twa
  const S = { x: 0, y: 0, h: -o.twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: o.fio }, C = { sheet: o.sheet, tiller: 0, jib: 0.1 }, E = { twd: 0, tws: o.kn / KN };
  let info = { awa: 30 }, min = 0, max = 0, sc = null, passa = null, tr = [];
  const passo = () => { if (o.fio) C.jib = M.fioccoAuto(Math.abs(info.awa)); info = M.passoBarca(S, C, E, DT); };
  for (let t = 0; t < 40; t += DT){ S.h = -o.twa; S.r = 0; passo(); }
  for (let t = 0; t < o.prima + 12; t += DT){
    E.tws = (o.kn + (o.raf - o.kn) * Math.min(1, t / 1.5)) / KN;
    const b = t - o.prima, a = M.norm180(-S.h);
    if (b < 0){ S.h = -o.twa; S.r = 0; }
    else { if (passa === null && a < 0) passa = b; const fine = passa !== null && a < -o.oltre || S.fatto; if (fine) S.fatto = true;
      const m = fine ? 0 : -o.bar, d = m - C.tiller; C.tiller += Math.sign(d) * Math.min(Math.abs(d), 1.6 * DT); }
    passo(); if (b >= 0){ min = Math.min(min, S.heel); max = Math.max(max, S.heel); }
    if (o.traccia && b > -0.3 && Math.round(t / DT) % 24 === 0 && b < 3) tr.push([b, a, S.heel, S.hike, info.side, S.u * KN, info.awa].map(x => x.toFixed(2)).join("\t"));
    if (S.heel > 60 || S.heel < -45){ sc = { b, heel: S.heel }; break; } }
  return { min, max, sc, passa, tr }; }
module.exports = { carica, vira, src };
if (require.main === module){
  const M = carica(), f = x => x.toFixed(0).padStart(4);
  for (const fio of [false, true]) console.log((fio ? "FIOCCO" : "DERIVA") + " caso di Ale (10 -> 13,3 nodi, barra a fondo, scotta 0, prua a 40)\n b\tprua\tsband\thike\tlato\tnodi\tawa\n" +
    vira(M, { fio, kn: 10, raf: 13.3, prima: 1.7, bar: 1, oltre: 60, sheet: 0, twa: 40, traccia: true }).tr.join("\n"));
  console.log("\nGriglia per vento: barra 35/45 e 1; scotta 0, .05, .11; prua 40, 45, 50; centro a 30, 45, 60 oltre il vento; senza raffica e con +3 nodi 0,5, 1,5, 3 s prima = 216 virate per riga");
  for (const fio of [false, true]) for (const kn of [6, 8, 10, 12, 14, 16]){ let n = 0, s = 0, sv = 0, mn = 0, mx = 0, nopass = 0;
    for (const bar of [M.RUD2_SICURA, 1]) for (const sheet of [0, 0.05, 0.11]) for (const twa of [40, 45, 50]) for (const oltre of [30, 45, 60]) for (const [raf, prima] of [[0, 1], [3, 0.5], [3, 1.5], [3, 3]]){
      const r = vira(M, { fio, kn, raf: kn + raf, prima, bar, oltre, sheet, twa }); n++; if (r.sc){ s++; if (r.sc.heel < 0) sv++; } if (r.passa === null) nopass++; mn = Math.min(mn, r.min); mx = Math.max(mx, r.max); }
    console.log(`${fio ? "Fiocco" : "Deriva"} ${String(kn).padStart(2)} nodi: scuffie ${s}/${n} (sopravvento ${sv}), virate non riuscite ${nopass}, sbandamento da ${f(mn)} a ${f(mx)}`); }
}
