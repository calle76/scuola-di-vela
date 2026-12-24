// Fiocco a collo (1.4.52, docs/PROPOSTA-FIOCCO-NEL-GIOCO.md, K1-K5). La barca a due del gioco (js/motore.js + js/fiocco.js); il tasto C e' C.collo.
// K1 20 coppie di virate con la barra di F4 (stessi semi di fiocco_virata.js): tempo dai 45 gradi di un bordo ai 40 dell'altro (il pilota ai 45 si assesta senza sempre toccarli: nella prima stesura il tempo restava vuoto), a collo fino a 30 oltre il vento, contro lasciato.
// K2 da ferma nel vento, barra al centro. K3 le 1296 virate di S1 dell'oss. 173 tenendo C. K4 C tenuto in bolina. K5 senza C identica al riferimento (solo se si da' RIF=tag: passava contro v1.4.51 nella 1.4.52; dalla 1.4.53 la barca a due e' cambiata apposta).
// Uso: node tests/fisica/fiocco_collo.js [veloce]   (veloce: senza K3 e K5)
const fs = require("fs"), path = require("path"), R0 = path.join(__dirname, "..", ".."), KN = 1.943844, DT = 1 / 240, cl = (x, a, b) => Math.max(a, Math.min(b, x));
const carica = src => new Function(src + "\nreturn { stepFiocco, fioccoAuto, BOAT, norm180 };")();
const M = carica(fs.readFileSync(path.join(R0, "js/motore.js"), "utf8") + "\n" + fs.readFileSync(path.join(R0, "js/fiocco.js"), "utf8"));
const scotta = A => cl((Math.max(9, A - 17) - 9) / 76, 0, 1), nuova = (h, u) => ({ x: 0, y: 0, h, u, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true }); let tutti = true;
const esito = (n, ok, t) => { tutti = tutti && ok; console.log(`${n}: ${t} -> ${ok ? "PASSA" : "NON PASSA"}`); };
function virata(U, vel, collo){ const S = nuova(45, 2), C = { sheet: .2, tiller: 0, jib: .2 }, E = { twd: 0, tws: U }; let info; const passo = () => { info = M.stepFiocco(S, C, E, DT); C.sheet = scotta(Math.abs(info.awa)); C.jib = M.fioccoAuto(Math.abs(info.awa), S); };
  const pilota = h0 => { C.tiller = cl(M.norm180(S.h - h0) / 25 + S.r * .03, -1, 1); };
  for (let t = 0; t < 60; t += DT){ pilota(45); passo(); } const v0 = S.u; let mn = v0, t45 = null, t90 = null, f = false;
  for (let t = 0; t < 40; t += DT){ const a = M.norm180(S.h); if (a < -35) f = true; if (!f) C.tiller = Math.min(1, C.tiller + vel / 45 * DT); else pilota(-45); C.collo = collo && a > -30 && !f; passo();
    if (Math.abs(S.heel) > 60) return { cap: true }; mn = Math.min(mn, S.u); if (t45 === null && M.norm180(S.h) <= -40) t45 = t; if (f && t90 === null && S.u >= .9 * v0) t90 = t; }
  return { t45, t90, mn: mn * KN, p: mn / v0 * 100 }; }
let s = 4401; const caso = () => (s = (s * 16807) % 2147483647) / 2147483647, g = [], a = [], b = [];
for (let k = 0; k < 20; k++){ const U = 6 + caso(), vel = 8 + 27 * caso(), x = virata(U, vel, false), y = virata(U, vel, true); a.push(x); b.push(y); g.push(x.t45 - y.t45); }
const med = v => v.reduce((x, y) => x + y, 0) / v.length, fa = (v, k) => `${Math.min(...v.map(x => x[k])).toFixed(2)}-${Math.max(...v.map(x => x[k])).toFixed(2)}`;
console.log(`  lasciato: ${fa(a, "t45")} s, minimo ${fa(a, "mn")} nodi (${fa(a, "p")}%), 90% ${fa(a, "t90")} s | a collo: ${fa(b, "t45")} s, minimo ${fa(b, "mn")} nodi (${fa(b, "p")}%), 90% ${fa(b, "t90")} s`);
esito("K1", med(g) >= .2 && med(g) <= 1 && Math.min(...g) >= 0 && ![...a, ...b].some(x => x.cap || x.t45 === null), `guadagno medio ${med(g).toFixed(2)} s, mediana ${[...g].sort((x, y) => x - y).slice(9, 11).reduce((x, y) => x + y / 2, 0).toFixed(2)}, da ${Math.min(...g).toFixed(2)} a ${Math.max(...g).toFixed(2)}`);
function ferma(kn, h, collo, dopo = 0, sheet = .3){ const S = nuova(h, 0), C = { sheet, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; S.boomSide = h <= 0 ? -1 : 1;
  for (let t = 0; t < 60 + dopo; t += DT){ C.collo = collo && t >= dopo; if (dopo && t >= dopo && t < dopo + DT && (Math.abs(M.norm180(S.h)) >= 36 || S.u >= .5)) return -1; /* gia' uscita da sola: ferma nel vento e' prua sotto 36 gradi e meno di 0,5 m/s, come nel motore (ironsA, ironsU) */ const i = M.stepFiocco(S, C, E, DT); C.jib = M.fioccoAuto(Math.abs(i.awa), S); if (Math.abs(M.norm180(S.h)) >= 45) return t < dopo ? -1 : t - dopo; } return 60; }
const k2 = []; for (const kn of [6, 8, 10, 12, 14, 16]) for (const h of [0, -5, 5, -10, 10]) k2.push([ferma(kn, h, false), ferma(kn, h, true)]);
esito("K2", k2.every(([x, y]) => y < x && y < 60), `${k2.filter(([x, y]) => y < x && y < 60).length} su ${k2.length} prima; senza ${Math.min(...k2.map(x => x[0])).toFixed(1)}-${Math.max(...k2.map(x => x[0])).toFixed(1)} s, con C ${Math.min(...k2.map(x => x[1])).toFixed(1)}-${Math.max(...k2.map(x => x[1])).toFixed(1)} s (60 = mai)`);
/* K2b (revisione indipendente): C premuto quando la barca sta gia' andando indietro; prima prova premeva solo a velocita' zero, e da 14 nodi il tasto non faceva niente */
const kb = []; for (const kn of [6, 8, 10, 12, 14, 16]) for (const h of [0, -5, 5, -10, 10]) for (const dopo of [2, 4, 10]) for (const sh of [.05, .3, 1]) kb.push(ferma(kn, h, true, dopo, sh));
const kv = kb.filter(x => x >= 0); esito("K2b", kv.length > 200 && kv.every(x => x < 60), `C premuto dopo 2, 4, 10 s: fuori dal vento ${kv.filter(x => x < 60).length} su ${kv.length} (gia' fuori da sole ${kb.length - kv.length}), in ${Math.min(...kv).toFixed(1)}-${Math.max(...kv).toFixed(1)} s`);
const k4 = [6, 10, 14].map(kn => { const S = nuova(-45, 2), C = { sheet: .05, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; let v0; for (let t = 0; t < 80; t += DT){ if (t >= 40 && !v0){ v0 = S.u; C.collo = true; S.colloLato = 1; } S.h = -45; S.r = 0; const i = M.stepFiocco(S, C, E, DT); C.jib = M.fioccoAuto(Math.abs(i.awa), S); } return 100 * (1 - S.u / v0); });
esito("K4", k4.every(x => x >= 20), `velocita' persa tenendo C in bolina a 6, 10, 14 nodi: ${k4.map(x => x.toFixed(0) + "%").join(", ")}`);
if (process.argv[2] !== "veloce"){
  const V = require("../../sperimentale/oss-173/varianti.js"), r = V.griglia({ ...M, passoBarca: (S, C, E, dt) => { C.collo = C.tiller !== 0 && M.norm180(-S.h) > -30; return M.stepFiocco(S, C, E, dt); } }, true, V.G1);
  esito("K3", r.n > 1200 && r.sv === 0 && r.so / r.n <= .01, `scuffie sopravento ${r.sv}, sottovento ${r.so} su ${r.n}, sbandamento sopravento fino a ${(-r.mn).toFixed(1)}`);
  if (process.env.RIF){ const rif = process.env.RIF, git = n => require("child_process").execFileSync("git", ["show", `${rif}:js/${n}`], { cwd: R0, encoding: "utf8" }), O = carica(git("motore.js") + "\n" + git("fiocco.js"));
  let passi = 0, div = 0, c = 7; const rnd = () => (c = (c * 16807) % 2147483647) / 2147483647;
  for (let k = 0; k < 40; k++){ const h = 360 * rnd(), S = [nuova(h, 1), nuova(h, 1)], C = [{ sheet: .3, tiller: 0, jib: .3 }, { sheet: .3, tiller: 0, jib: .3 }], E = { twd: 0, tws: (4 + 14 * rnd()) / KN };
    for (let i = 0; i < 4800; i++){ if (i % 240 === 0){ const t = 2 * rnd() - 1, q = rnd(), j = rnd(), ff = rnd() < .3; for (const n of [0, 1]){ C[n].tiller = t * .5; C[n].sheet = q; C[n].jib = j; S[n].farfalla = ff; } }
      M.stepFiocco(S[0], C[0], E, DT); O.stepFiocco(S[1], C[1], E, DT); passi++; if (["x", "y", "h", "u", "vl", "r", "heel", "hike"].some(z => S[0][z] !== S[1][z])) div++; } }
  esito("K5", passi > 1e5 && div === 0, `senza C, passi diversi da ${rif}: ${div} su ${passi}`); } else console.log("K5 non misurato: serve RIF=tag"); }
console.log("ESITO:", tutti ? "OK" : "FALLITO"); process.exit(tutti ? 0 : 1);
