// Voce 201 (1.4.55), barca a due del gioco: il consiglio «cazzando un po' la randa vai piu' veloce» (consiglioFiocco in js/fiocco.js) dice il vero?
// Prua ferma, fiocco automatico, scotta a passi di 0,04: dove il consiglio esce, cazzare di un passo non deve togliere piu' di 0,02 nodi. La soglia e' stata scelta con 5, 7, ... 19 nodi e angoli
// da 40 a 130 di 10 in 10; qui si prova su venti e angoli mai guardati per sceglierla. Controprova: con la regola di prima (sotto 17 gradi, senza guardare l'equipaggio) qualche caso peggiora.
// Uso: node tests/fisica/fiocco_consiglio.js
const { carica } = require("../../sperimentale/oss-173/banco_virata.js"), KN = 1.943844, DT = 1 / 60;
const M = carica(s => s + "\nreturn { consiglioFiocco, passoBarca, fioccoAuto };");
function va(twa, kn, sheet){ const S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet, tiller: 0, jib: .3 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa * .7 }, v = 0, n = 0;
  for (let t = 0; t < 50; t += DT){ S.h = -twa; S.r = 0; C.jib = M.fioccoAuto(Math.abs(i.awa), S); i = M.passoBarca(S, C, E, DT); if (S.heel > 60) return null; if (t > 35){ v += S.u * KN; n++; } }
  const A = Math.abs(i.awa), tt = A < M.luff ? "flog" : i.alpha < 8 ? "wind" : i.alpha > 27 ? "lee" : "ok";
  return { v: v / n, alpha: i.alpha, heel: S.heel, tt, testo: M.consiglioFiocco(S, C, i, { tt, alpha: i.alpha, sheet })[1] }; }
M.luff = 15.5; // 12 gradi della barca a due piu' meta' dei 7 di BOAT.luffW, come ttState() in js/gioco.js
const nuovo = { n: 0, male: 0, min: 9, somma: 0 }, vecchio = { n: 0, male: 0, min: 9, somma: 0 };
const conta = (o, d) => { o.n++; o.male += d < -.02; o.min = Math.min(o.min, d); o.somma += d; };
for (const kn of [6, 8, 10, 12, 14, 16, 18]) for (const twa of [43, 47, 52, 56, 63, 67, 75, 85, 95, 105, 115, 125]){ let p = null;
  for (let s = 0; s <= 1.001; s += .04){ const q = va(twa, kn, s); if (p && q && q.heel <= 25){ if (q.testo.includes("cazzando un po'")) conta(nuovo, p.v - q.v); if (q.tt === "ok" && q.alpha < 17) conta(vecchio, p.v - q.v); } p = q; } }
const riga = o => `${o.n} casi, ${o.male} peggiorano di oltre 0,02 nodi (il peggiore ${o.min.toFixed(2)}), in media ${(o.somma / o.n).toFixed(2)} nodi`;
const ok = nuovo.n >= 100 && nuovo.male === 0, cp = vecchio.male > 0;
console.log(`cazzare quando il consiglio lo dice: ${riga(nuovo)} -> ${ok ? "PASSA" : "NON PASSA"}`); console.log(`controprova, regola di prima: ${riga(vecchio)} -> ${cp ? "PASSA" : "NON PASSA"}`);
console.log(ok && cp ? "ESITO: OK" : "ESITO: FALLITO"); process.exit(ok && cp ? 0 : 1);
