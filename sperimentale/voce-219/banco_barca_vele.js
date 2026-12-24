// Voce 219 §12, passi 2 e 3: la barca con tutte le regolazioni (prua ferma, vento costante), motore del gioco e vela di riferimento, e chi le usa. Uso: node banco_barca_vele.js  (circa un minuto, 4 processi)
const { Worker, isMainThread, parentPort, workerData } = require("worker_threads"), { carica } = require("./vele_motore.js");
const KN = 1.943844, DT = 1 / 30, VENTI = [4, 6, 8, 10, 12, 14, 16, 18, 20, 22], ANG = [45, 60, 75, 90, 105, 120, 135, 150, 165, 180], BOMI = []; for (let b = 9; b < 85; b += 4) BOMI.push(b); BOMI.push(85);
const FI = [8, 17, 26, 35, 44, 53, 62, 71, 80];
function prova(M, fio, kn, twa, regola, farf = false, T = 45){ // regola(info) -> [boma, angolo fiocco]
  const bo = M.BOAT, F = M.FIOCCO, S = { x: 0, y: 0, h: -twa, u: 1.5, vl: 0, r: 0, fiocco: fio, farfalla: farf }, C = { sheet: 0, tiller: 0, jib: .3 }, E = { twd: 0, tws: kn / KN }; let i = null, v = 0, h = 0, a = 0, bm = 0, al = 0, fl = 0, n = 0;
  for (let t = 0; t < T; t += DT){ S.h = -twa; S.r = 0; const r = regola(i ? Math.abs(i.awa) : twa, S); C.sheet = Math.min(1, Math.max(0, (r[0] - bo.minBoom) / (bo.maxBoom - bo.minBoom))); C.jib = r[1] === "auto" ? M.fioccoAuto(i ? Math.abs(i.awa) : twa, S) : Math.min(1, Math.max(0, (r[1] - F.jMin) / (F.jMax - F.jMin)));
    i = M.passoBarca(S, C, E, DT); if (Math.abs(S.heel) > 60) return null; if (t > T - 10){ v += S.u * KN; h += S.heel; a += Math.abs(i.awa); bm += S.boom; al += i.alpha; fl += S.flat; n++; } }
  return { v: v / n, h: h / n, a: a / n, b: bm / n, al: al / n, fl: fl / n }; }
const RIVALE = (A, S, twa, nuovo) => [(() => { let b = Math.max(9, A - 17); if (twa > 158 && !nuovo) b = Math.min(b, 9 + .42 * 76); if ((S.heel || 0) > 22) b = Math.min(85, b + .2 * 76); return b; })(), "auto"]; /* come js/regate.js (dalla 1.4.75 i 41 gradi solo strambando), senza il ritardo e senza l'errore ai.trim */
if (!isMainThread){ const { variante, fio, venti } = workerData, M = carica(variante), out = [];
  for (const kn of venti) for (const twa of ANG){ const r = { kn, twa, T: BOMI.map(b => prova(M, fio, kn, twa, () => [b, "auto"], fio && twa >= 150)) };
    if (variante !== "riferimento" || !fio){ r.auto = prova(M, fio, kn, twa, (A, S) => [Math.max(9, A - 17) + 1.5 * Math.max(0, Math.abs(S.heel || 0) - 12), "auto"], fio && twa >= 150); r.rivale = prova(M, fio, kn, twa, (A, S) => RIVALE(A, S, twa, variante === "nuovo"), fio); }
    if (fio && (variante === "gioco" || variante === "nuovo")) r.F = FI.map(j => BOMI.filter((_, i) => i % 2 === 0).map(b => prova(M, fio, kn, twa, () => [b, j], false, 35)));
    out.push(r); } parentPort.postMessage(out); }
else (async () => { const fs = require("fs"), lavori = (process.argv[3] ? [[process.argv[3], false], [process.argv[3], true]] : [["gioco", false], ["riferimento", false], ["riferimento", true], ["riferimento214", false], ["riferimento214", true], ["gioco", true]]).flatMap(([variante, fio]) => VENTI.map(kn => ({ variante, fio, venti: [kn] }))).reverse(), ris = {};
  await Promise.all([1, 2, 3, 4].map(async () => { while (lavori.length){ const w = lavori.shift(); const o = await new Promise((s, n) => { const k = new Worker(__filename, { workerData: w }); k.on("message", s); k.on("error", n); }); (ris[w.variante + (w.fio ? "-fiocco" : "-deriva")] ||= []).push(...o); } }));
  for (const k in ris) ris[k].sort((a, b) => a.kn - b.kn || a.twa - b.twa); fs.writeFileSync(process.argv[2], JSON.stringify({ BOMI, FI, VENTI, ANG, ris })); })();
module.exports = { prova };
