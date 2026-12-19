// Oss. 179 (1.4.56), barca a due del gioco: vicino a 150 gradi di vento apparente il fiocco a farfalla non salta piu' da un lato all'altro a ogni istante.
// FA1 prua ferma, vento fermo: al piu' un cambio in 30 s. FA2 vento che oscilla di 4 gradi e del 10% (periodo 5 s): al piu' 2 cambi per periodo (uno per verso). FA3 con F spento mai a farfalla, oltre 152 gradi sempre. Controprova: un angolo solo, 150.
// FA4 (revisione) orzando da 172 a 135 gradi dal vento vero la farfalla si spegne: mai accesa sotto 144 di vento apparente, spenta fra 144 e 146; controprova: una farfalla che non si spegne piu'.
// Uso: node tests/fisica/fiocco_farfalla.js
const { carica } = require("../../sperimentale/oss-173/banco_virata.js"), KN = 1.943844, DT = 1 / 60, riga = "(S.farfallaOn ? 145 : 150)";
const M = carica(), V = carica(s => { if (s.split(riga).length !== 2) throw Error("riga non trovata"); return s.replace(riga, "150"); });
function corsa(m, kn, jib, twa, osc, farfalla = true){ const S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, fiocco: true, farfalla, boomSide: twa > 0 ? -1 : 1 }, C = { sheet: 1, tiller: 0, jib }, E = { twd: 0, tws: kn / KN }; let c = 0, p, male = 0;
  for (let t = 0; t < 60; t += DT){ S.h = -twa; S.r = 0; if (osc){ const w = Math.sin(t * 2 * Math.PI / 5); E.twd = 4 * w; E.tws = kn * (1 + .1 * w) / KN; } const i = m.passoBarca(S, C, E, DT), A = Math.abs(i.awa); if (t > 30){ c += p !== S.farfallaOn; if (farfalla ? A > 152 && !S.farfallaOn : S.farfallaOn) male++; } p = S.farfallaOn; } return { c, male }; }
let ko = 0; const dico = (n, ok, d) => { ko += !ok; console.log(`${n}: ${d} -> ${ok ? "PASSA" : "NON PASSA"}`); };
const R = { f: [], o: [], vf: [], vo: [], spento: [] };
for (const kn of [7, 11, 15]) for (const jib of [.2, 1]) for (let g = 156; g <= 174; g += 1) for (const s of [1, -1]){ R.f.push(corsa(M, kn, jib, g * s, false)); R.vf.push(corsa(V, kn, jib, g * s, false)); if (jib === 1 && g % 3 === 0){ R.o.push(corsa(M, kn, jib, g * s, true)); R.vo.push(corsa(V, kn, jib, g * s, true)); R.spento.push(corsa(M, kn, jib, g * s, true, false)); } }
const mx = a => Math.max(...a.map(x => x.c)), male = a => a.reduce((x, y) => x + y.male, 0);
dico("FA1", R.f.length === 228 && mx(R.f) <= 1, `${R.f.length} corse, al piu' ${mx(R.f)} cambi in 30 s`); dico("FA1 controprova", mx(R.vf) > 20, `con un angolo solo fino a ${mx(R.vf)}`);
dico("FA2", R.o.length === 42 && mx(R.o) <= 13 && mx(R.o) >= 1, `${R.o.length} corse col vento che oscilla, al piu' ${mx(R.o)} cambi in 30 s (sei periodi; con un angolo solo ${mx(R.vo)})`);
dico("FA3", male(R.f) + male(R.o) + male(R.spento) === 0, `passi a farfalla quando non deve, o il contrario: ${male(R.f) + male(R.o) + male(R.spento)}`);
function orza(m, kn, s){ const S = { x: 0, y: 0, h: -172 * s, u: 2, vl: 0, r: 0, fiocco: true, farfalla: true, boomSide: s > 0 ? -1 : 1 }, C = { sheet: 1, tiller: 0, jib: 1 }, E = { twd: 0, tws: kn / KN }; let accesa = false, spenta = null, male = 0;
  for (let t = 0; t < 90; t += DT){ S.h = -s * (t < 30 ? 172 : Math.max(135, 172 - (t - 30))); S.r = 0; const A = Math.abs(m.passoBarca(S, C, E, DT).awa); if (t > 29 && t < 30) accesa ||= S.farfallaOn; if (t >= 30){ if (spenta === null && !S.farfallaOn) spenta = A; male += A < 144 && S.farfallaOn; } } return { accesa, spenta, male }; }
const sempre = carica(s => s.replace(riga, "(S.farfallaOn ? 0 : 150)")), K = [7, 11, 15].flatMap(kn => [1, -1].map(s => [kn, s])), O = K.map(([kn, s]) => orza(M, kn, s)), G = K.map(([kn, s]) => orza(sempre, kn, s));
dico("FA4", O.every(o => o.accesa && o.male === 0 && o.spenta > 144 && o.spenta < 146), `orzando si spegne a ${O.map(o => o.spenta === null ? "mai" : o.spenta.toFixed(1)).join(", ")} gradi apparenti`);
dico("FA4 controprova", G.every(o => o.male > 0), `farfalla che non si spegne: passi sbagliati ${G.map(o => o.male).join(", ")}`);
console.log(ko ? "ESITO: FALLITO" : "ESITO: OK"); process.exit(ko ? 1 : 0);
