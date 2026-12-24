// Voce 200 (1.4.54, docs/PROPOSTA-VOCE-200.md), barca a due del gioco (js/): quando il vento passa dall'altra parte la barca, sull'acqua, resta sbandata com'era.
// H1: salto dello sbandamento sull'acqua in un passo, virate e strambate a 6-16 nodi, al piu' 1 grado; controprova senza la correzione. H2: scuffie nelle 1296 virate di S1 al piu' 1%;
// riportate S2 (griglia severa), S3 e S4 (guardate nelle prime due stesure) e S5, mai guardata prima, accanto alla 1.4.53.
// H8 (revisione indipendente): ferma o quasi nel vento, con e senza C, barra al centro e a meta': 0 scuffie e al piu' 5 gradi di sbandamento in piu' che senza passaDa; controprova senza passaU e con passaR 5.
// H9 (revisione indipendente): virate piano, 3-10 nodi, barra dal 20 al 100%: 0 scuffie, sbandamento da -31 a 31 gradi (i 31 del criterio S3); controprova con passaR 5. H7: velocita' minima in virata (riportata; F4 42-53%).
// "Senza la correzione" = i numeri della 1.4.53: senza passaPeso, passaDa, fuori e frenoVir (1.4.62), e col timone della Deriva (dragK 117).
// Uso: node tests/fisica/fiocco_sbandamento.js [veloce]   (veloce: senza le griglie)
const { carica } = require("../../sperimentale/oss-173/banco_virata.js"), V = require("../../sperimentale/oss-173/varianti.js"), DT = 1 / 240, KN = 1.943844;
const sost = (a, b) => s => { if (s.split(a).length !== 2) throw Error("non trovato: " + a); return s.replace(a, () => b); };
const M = carica(), prima = carica(s => sost("      fuori: [5, 15],", "      ")(sost("      passaDa: 12,", "      passaDa: 0,")(sost("      passaPeso: 0.8,", "      ")(sost("dragK: 184", "dragK: 117")(sost("      frenoVir: true,", "      ")(s))))));
let male = 0; const esito = (n, ok, d) => { male += !ok; console.log(`${n}: ${d} -> ${ok ? "PASSA" : "NON PASSA"}`); };
function manovra(m, kn, da, bar, sheet){ const poppa = da > 90, S = { x: 0, y: 0, h: -da, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; let i = { awa: 45 }, v0, vm = 99, salto = 0, p, segno = 0, cambi = 0;
  for (let t = 0; t < 50; t += DT){ if (t < 30){ S.h = -da; S.r = 0; } else { v0 ??= S.u; const a = m.norm180(S.h), girato = poppa ? a > 0 && a < 160 : a > 40; C.tiller = girato ? 0 : poppa ? bar : -bar; if (girato && t > 34) break; }
    C.jib = m.fioccoAuto(Math.abs(i.awa), S); i = m.passoBarca(S, C, E, DT); const l = i.awa >= 0 ? -1 : 1, q = S.heel * l; if (t > 30){ salto = Math.max(salto, Math.abs(q - p)); vm = Math.min(vm, S.u); if (l !== segno) cambi++; } p = q; segno = l; if (S.heel > 60 || S.heel < -45) break; }
  return { salto, cambi, v: 100 * vm / v0 }; }
const R = { vir: [], str: [], cv: [], cs: [] }; for (const kn of [6, 8, 10, 12, 14, 16]) for (const bar of [.5, .78]){ R.vir.push(manovra(M, kn, 45, bar, .05)); R.str.push(manovra(M, kn, 150, bar, .4)); R.cv.push(manovra(prima, kn, 45, bar, .05)); R.cs.push(manovra(prima, kn, 150, bar, .4)); }
const mx = a => Math.max(...a.map(x => x.salto)), passati = a => a.filter(x => x.cambi > 0).length;
esito("H1 virate", passati(R.vir) === 12 && mx(R.vir) <= 1, `salto al piu' ${mx(R.vir).toFixed(2)} gradi (${passati(R.vir)} su 12 col vento passato)`);
esito("H1 strambate", passati(R.str) === 12 && mx(R.str) <= 1, `salto al piu' ${mx(R.str).toFixed(2)} gradi (${passati(R.str)} su 12 col vento passato)`);
esito("H1 controprova", mx(R.cv) > 5, `senza la correzione salto fino a ${mx(R.cv).toFixed(1)} gradi in virata, ${mx(R.cs).toFixed(1)} in strambata`);
console.log(`H7: velocita' minima in virata ${Math.min(...R.vir.map(x => x.v)).toFixed(0)}-${Math.max(...R.vir.map(x => x.v)).toFixed(0)}% (prima ${Math.min(...R.cv.map(x => x.v)).toFixed(0)}-${Math.max(...R.cv.map(x => x.v)).toFixed(0)}%)`);
function ferma(m, kn, h, u, bar, collo){ const S = { x: 0, y: 0, h, u, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: h <= 0 ? -1 : 1 }, C = { sheet: .1, tiller: bar, jib: .1, collo }, E = { twd: 0, tws: kn / KN }; let mx = 0;
  for (let t = 0; t < 20; t += DT){ const i = m.passoBarca(S, C, E, DT); C.jib = m.fioccoAuto(Math.abs(i.awa), S); if (Math.abs(m.norm180(S.h)) > 36) break; /* uscita dal vento: da qui e' navigazione */ mx = Math.max(mx, Math.abs(S.heel)); if (S.heel > 60 || S.heel < -45) return { mx: 90, sc: 1 }; } return { mx, sc: 0 }; }
const senza = carica(sost("      passaDa: 12,", "      passaDa: 0,")), lento = sost("      passaR: 25,", "      passaR: 5,"), aperta = carica(s => sost("      passaU: 1, ", "      passaU: -99, ")(lento(s))), h8 = { n: 0, sc: 0, piu: 0, ac: 0, ap: 0 };
for (const kn of [6, 8, 10, 12, 14, 16, 18]) for (const h of [-20, -10, 0, 10, 20]) for (const u of [-1, 0, 1]) for (const bar of [-.5, 0, .5]) for (const c of [false, true]){ const a = ferma(M, kn, h, u, bar, c), b = ferma(senza, kn, h, u, bar, c), z = ferma(aperta, kn, h, u, bar, c); h8.n++; h8.sc += a.sc; h8.piu = Math.max(h8.piu, a.mx - b.mx); h8.ac += z.sc; h8.ap = Math.max(h8.ap, z.mx - b.mx); }
esito("H8 ferma nel vento", h8.n === 630 && h8.sc === 0 && h8.piu <= 5, `scuffie ${h8.sc} su ${h8.n}, al piu' ${h8.piu.toFixed(1)} gradi in piu' che senza passaDa`);
esito("H8 controprova", h8.ac > 0 && h8.ap > 5, `senza il limite di velocita' scuffie ${h8.ac}, fino a ${h8.ap.toFixed(1)} gradi in piu'`);
function piano(m){ const o = { n: 0, sc: 0, mn: 0, mx: 0, ok: 0 };
  for (const kn of [3, 4, 5, 6, 8, 10]) for (const da of [40, 45, 50]) for (const bar of [.2, .3, .4, .5, .7, 1]) for (const sheet of [.05, .15]) for (const oltre of [35, 50]){ const S = { x: 0, y: 0, h: -da, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; let i = { awa: 30 }, f = false; o.n++;
    for (let t = 0; t < 60; t += DT){ if (t < 40){ S.h = -da; S.r = 0; } else { const a = m.norm180(S.h); if (a > oltre) f = true; const d = (f ? 0 : -bar) - C.tiller; C.tiller += Math.sign(d) * Math.min(Math.abs(d), 1.6 * DT); }
      C.jib = m.fioccoAuto(Math.abs(i.awa), S); i = m.passoBarca(S, C, E, DT); if (t >= 40){ o.mn = Math.min(o.mn, S.heel); o.mx = Math.max(o.mx, S.heel); } if (S.heel > 60 || S.heel < -45){ o.sc++; break; } } o.ok += f; }
  return o; }
const h9 = piano(M), h9c = piano(carica(lento)), h9v = piano(prima), d9 = o => `scuffie ${o.sc} su ${o.n}, da ${o.mn.toFixed(0)} a ${o.mx.toFixed(0)} gradi, riuscite ${o.ok}`;
esito("H9 virate piano", h9.n === 432 && h9.ok > 200 && h9.sc === 0 && h9.mn >= -31 && h9.mx <= 31, `${d9(h9)} (1.4.53: ${d9(h9v)})`);
esito("H9 controprova", h9c.sc > 0, `con 5 gradi/s ${d9(h9c)}`);
if (process.argv[2] !== "veloce"){ const S3 = { bar: [.7, .95], sheet: [.01, .06, .13], twa: [42, 47, 52], oltre: [33, 48, 62], raf: [[2, .7], [3.5, 1.2], [4, 2], [0, 1]], kn: [7, 10, 12, 13, 15, 16] }, S4 = { bar: [.65, .85], sheet: [.03, .07, .12], twa: [41, 46, 51], oltre: [32, 42, 57], raf: [[2.5, 1.3], [3.5, .6], [4.5, 1.6], [-2, 1]], kn: [8, 11, 13, 14, 15, 16] }, S5 = { bar: [.75, 1], sheet: [.02, .05, .1], twa: [39, 44, 48], oltre: [31, 44, 58], raf: [[2, 1], [3, .9], [4, 1.2], [5, 1.5]], kn: [9, 12, 13, 14, 15, 16] };
  for (const [n, G] of [["S1", V.G1], ["S2", V.G2], ["S3", S3], ["S4", S4], ["S5", S5]]){ const a = V.griglia(M, true, G), b = V.griglia(prima, true, G), d = `${n}: scuffie sopravento ${a.sv}, sottovento ${a.so} su ${a.n} (${(100 * (a.so + a.sv) / a.n).toFixed(1)}%); senza la correzione ${b.sv} + ${b.so} su ${b.n} (${(100 * (b.so + b.sv) / b.n).toFixed(1)}%)`;
    if (n === "S1") esito("H2", a.n > 1200 && (a.so + a.sv) / a.n <= .01, d); else console.log("riportata, " + d); } }
console.log(male ? "ESITO: FALLITO" : "ESITO: OK"); process.exit(male ? 1 : 0);
