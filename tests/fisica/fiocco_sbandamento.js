// Voce 200 (1.4.54, docs/PROPOSTA-VOCE-200.md), barca a due del gioco (js/): quando il vento passa dall'altra parte la barca, sull'acqua, resta sbandata com'era.
// H1: salto dello sbandamento sull'acqua in un passo, virate e strambate a 6-16 nodi, al piu' 1 grado; controprova senza la correzione. H2: scuffie nelle 1296 virate di S1 al piu' 1%;
// riportate S2 (griglia severa), S3 (guardata nella prima stesura) e S4, mai usata per scegliere i numeri, accanto alla 1.4.53. H7: velocita' minima in virata (riportata; F4 42-53%).
// "Senza la correzione" = i numeri della 1.4.53: senza passaPeso, passaDa e fuori, e col timone della Deriva (dragK 117).
// Uso: node tests/fisica/fiocco_sbandamento.js [veloce]   (veloce: solo H1)
const { carica } = require("../../sperimentale/oss-173/banco_virata.js"), V = require("../../sperimentale/oss-173/varianti.js"), DT = 1 / 240, KN = 1.943844;
const sost = (a, b) => s => { if (s.split(a).length !== 2) throw Error("non trovato: " + a); return s.replace(a, () => b); };
const M = carica(), prima = carica(s => sost("      fuori: [5, 15],", "      ")(sost("      passaDa: 12,", "      ")(sost("      passaPeso: 0.8,", "      ")(sost("dragK: 184", "dragK: 117")(s)))));
let male = 0; const esito = (n, ok, d) => { male += !ok; console.log(`${n}: ${d} -> ${ok ? "PASSA" : "NON PASSA"}`); };
function manovra(m, kn, da, bar, sheet){ const poppa = da > 90, S = { x: 0, y: 0, h: -da, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; let i = { awa: 45 }, v0, vm = 99, salto = 0, p, segno = 0, cambi = 0;
  for (let t = 0; t < 50; t += DT){ if (t < 30){ S.h = -da; S.r = 0; } else { v0 ??= S.u; const a = m.norm180(S.h), girato = poppa ? a > 0 && a < 160 : a > 40; C.tiller = girato ? 0 : poppa ? bar : -bar; if (girato && t > 34) break; }
    C.jib = m.fioccoAuto(Math.abs(i.awa)); i = m.passoBarca(S, C, E, DT); const l = i.awa >= 0 ? -1 : 1, q = S.heel * l; if (t > 30){ salto = Math.max(salto, Math.abs(q - p)); vm = Math.min(vm, S.u); if (l !== segno) cambi++; } p = q; segno = l; if (S.heel > 60 || S.heel < -45) break; }
  return { salto, cambi, v: 100 * vm / v0 }; }
const R = { vir: [], str: [], cv: [], cs: [] }; for (const kn of [6, 8, 10, 12, 14, 16]) for (const bar of [.5, .78]){ R.vir.push(manovra(M, kn, 45, bar, .05)); R.str.push(manovra(M, kn, 150, bar, .4)); R.cv.push(manovra(prima, kn, 45, bar, .05)); R.cs.push(manovra(prima, kn, 150, bar, .4)); }
const mx = a => Math.max(...a.map(x => x.salto)), passati = a => a.filter(x => x.cambi > 0).length;
esito("H1 virate", passati(R.vir) === 12 && mx(R.vir) <= 1, `salto al piu' ${mx(R.vir).toFixed(2)} gradi (${passati(R.vir)} su 12 col vento passato)`);
esito("H1 strambate", passati(R.str) === 12 && mx(R.str) <= 1, `salto al piu' ${mx(R.str).toFixed(2)} gradi (${passati(R.str)} su 12 col vento passato)`);
esito("H1 controprova", mx(R.cv) > 5, `senza la correzione salto fino a ${mx(R.cv).toFixed(1)} gradi in virata, ${mx(R.cs).toFixed(1)} in strambata`);
console.log(`H7: velocita' minima in virata ${Math.min(...R.vir.map(x => x.v)).toFixed(0)}-${Math.max(...R.vir.map(x => x.v)).toFixed(0)}% (prima ${Math.min(...R.cv.map(x => x.v)).toFixed(0)}-${Math.max(...R.cv.map(x => x.v)).toFixed(0)}%)`);
if (process.argv[2] !== "veloce"){ const S3 = { bar: [.7, .95], sheet: [.01, .06, .13], twa: [42, 47, 52], oltre: [33, 48, 62], raf: [[2, .7], [3.5, 1.2], [4, 2], [0, 1]], kn: [7, 10, 12, 13, 15, 16] }, S4 = { bar: [.65, .85], sheet: [.03, .07, .12], twa: [41, 46, 51], oltre: [32, 42, 57], raf: [[2.5, 1.3], [3.5, .6], [4.5, 1.6], [-2, 1]], kn: [8, 11, 13, 14, 15, 16] };
  for (const [n, G] of [["S1", V.G1], ["S2", V.G2], ["S3", S3], ["S4", S4]]){ const a = V.griglia(M, true, G), b = V.griglia(prima, true, G), d = `${n}: scuffie sopravento ${a.sv}, sottovento ${a.so} su ${a.n} (${(100 * (a.so + a.sv) / a.n).toFixed(1)}%); senza la correzione ${b.sv} + ${b.so} su ${b.n} (${(100 * (b.so + b.sv) / b.n).toFixed(1)}%)`;
    if (n === "S1") esito("H2", a.n > 1200 && (a.so + a.sv) / a.n <= .01, d); else console.log("riportata, " + d); } }
console.log(male ? "ESITO: FALLITO" : "ESITO: OK"); process.exit(male ? 1 : 0);
