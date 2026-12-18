// Voce 193, passo P1 (docs/PROPOSTA-VOCE-193.md): banco delle forze di randa e fiocco insieme. Solo calcolo, non tocca il gioco.
// Curve di ogni vela da sola: F214 fig. 15 a) (fiocco, pancia 14%) e fig. 16 a) (randa, pancia 10%), lette dal grafico il 18 dic 2026.
// Ombra della randa sul fiocco: F215 (portanza del fiocco ORC a regolazione giusta, divisa per il suo massimo 1,45), da 50 gradi apparenti in su.
// Bersaglio: F212 (spinta CX e forza di lato CY delle due vele insieme, sull'area totale 12,7 m2; stesse tabelle di verifica_470.py).
// Aree: randa 9,1, fiocco 3,6 (come verifica_470.py). Le scotte si scelgono per la spinta massima, a passi di 0,5 gradi.
// Correzione d'insieme (proposta, punto 3): fattori su portanza e resistenza dell'insieme, funzione del solo vento apparente,
// TARATI sugli angoli 20, 40, 60, 80, 100 e CONTROLLATI su 30, 50, 70, 90 (il metro non deve essere quello su cui si tara).
// Uso: node sperimentale/voce-193/banco_forze.js
"use strict";
const R = Math.PI / 180;
const interp = (x, X, Y) => { if (x <= X[0]) return Y[0]; for (let i = 1; i < X.length; i++) if (x <= X[i]) return Y[i - 1] + (Y[i] - Y[i - 1]) * (x - X[i - 1]) / (X[i] - X[i - 1]); return Y[Y.length - 1]; };
// F214 fig. 15 a), fiocco da solo (incidenza in gradi): letture nostre dal grafico, +-0,03 circa
const JA = [0, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33];
const JL = [0.30, 0.60, 0.75, 0.92, 1.05, 1.20, 1.32, 1.45, 1.52, 1.56, 1.50, 1.42, 1.32, 1.25, 1.15, 1.07, 0.98];
const JDa = [0, 5, 10, 15, 20, 25, 30, 33], JD = [0.05, 0.10, 0.15, 0.25, 0.33, 0.40, 0.50, 0.58];
// F214 fig. 16 a), randa da sola
const MA = [5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 28, 29, 30, 32, 35, 40];
const ML = [0.40, 0.48, 0.60, 0.70, 0.80, 0.88, 0.95, 1.03, 1.08, 1.15, 1.20, 1.22, 1.18, 1.05, 0.98, 0.95, 0.95, 0.95];
const MDa = [5, 10, 15, 20, 25, 30, 35, 40], MD = [0.10, 0.12, 0.17, 0.25, 0.33, 0.38, 0.45, 0.60];
// fuori dalle misure: sotto lo zero di incidenza la portanza va a zero in 5 gradi (IPOTESI nostra); oltre l'ultima misura resta l'ultimo valore
const cl = (a, X, Y) => a >= X[0] ? interp(a, X, Y) : Math.max(0, Y[0] * (1 + (a - X[0]) / 5));
const jib = a => [cl(a, JA, JL), interp(Math.max(0, a), JDa, JD)];
const main = a => [cl(a, MA, ML), interp(Math.max(0, a), MDa, MD)];
// F215: ombra del fiocco
const OB = [50, 60, 100, 150], OV = [1.45, 1.25, 0.40, 0];
const OMBRA_F215 = A => A <= 50 ? 1 : interp(A, OB, OV) / 1.45; // fino al 18 dic sera: lettura sbagliata
// 18 dic sera: F215 e' la portanza del fiocco nella tabella ORC (tab. 5.5), non un'ombra; ORC §5.6.2: un fiocco non sovrapposto non e' mai coperto. Ombra spenta
// In poppa: la forma di ORC §5.6.2 (da 135 gradi, lineare fino a 180) con tutto il fiocco coperto (fj = 1, IPOTESI nostra: su una deriva il fiocco sta
// tutto nella scia della randa, come in F214; per ORC fj conta solo la parte di un genoa oltre il triangolo di prua)
const ombra = A => A <= 135 ? 1 : Math.max(0, 1 - (A - 135) / 45);
const SM = 9.1, SJ = 3.6, S = SM + SJ;
const BOOM = [0, 85], JIBS = [5, 80]; // escursione delle scotte, gradi dall'asse: randa come il gioco (ma da 0), fiocco come il prototipo di ottobre (IPOTESI)
// F212
const G = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100];
const CX = [-0.04, 0.19, 0.405, 0.625, 0.85, 1.055, 1.24, 1.32, 1.32, 1.27];
const CY = [0, 1.25, 1.47, 1.51, 1.49, 1.425, 1.28, 1.05, 0.8, 0.62];
const lift = (A, X, Y) => [X * Math.sin(A * R) + Y * Math.cos(A * R), -X * Math.cos(A * R) + Y * Math.sin(A * R)]; // da spinta e lato a portanza e resistenza
const forze = (A, L, D) => [L * Math.sin(A * R) - D * Math.cos(A * R), L * Math.cos(A * R) + D * Math.sin(A * R)];
function insieme(A, bm, bj){ const [lm, dm] = main(A - bm), [lj0, dj0] = jib(A - bj), o = ombra(A);
  return [(SM * lm + SJ * lj0 * o) / S, (SM * dm + SJ * dj0 * o) / S]; }
function ottimo(A, k = [1, 1]){ let best = null;
  for (let bm = BOOM[0]; bm <= Math.min(BOOM[1], A); bm += 0.5) for (let bj = JIBS[0]; bj <= Math.min(JIBS[1], A); bj += 0.5){
    const [L, D] = insieme(A, bm, bj), [x, y] = forze(A, L * k[0], D * k[1]); if (!best || x > best.x) best = { x, y, bm, bj, L, D }; }
  return best; }
const TARA = [20, 40, 60, 80, 100], CONTROLLO = [30, 50, 70, 90];
const kL = [], kD = [];
for (const A of TARA){ const o = ottimo(A), [Lt, Dt] = lift(A, interp(A, G, CX), interp(A, G, CY)); kL.push(Lt / o.L); kD.push(Dt / o.D); }
const k = A => [interp(A, TARA, kL), interp(A, TARA, kD)];
console.log("Voce 193 P1, banco delle forze (coefficienti sull'area totale 12,7 m2)");
console.log("fattori d'insieme tarati: " + TARA.map((A, i) => `${A}: portanza ${kL[i].toFixed(3)}, resistenza ${kD[i].toFixed(3)}`).join("; "));
console.log("apparente | F212 spinta, lato | somma sola: spinta, lato | con fattore: spinta, lato | scarti col fattore | scotte: randa, fiocco | ombra");
const e = { tara: [[], []], controllo: [[], []], somma: [[], []] };
for (const A of [20, 30, 40, 50, 60, 70, 80, 90, 100]){
  const s = ottimo(A), c = ottimo(A, k(A)), tx = interp(A, G, CX), ty = interp(A, G, CY), g = TARA.includes(A) ? "tara" : "controllo";
  e[g][0].push(Math.abs(c.x - tx)); e[g][1].push(Math.abs(c.y - ty)); e.somma[0].push(Math.abs(s.x - tx)); e.somma[1].push(Math.abs(s.y - ty));
  console.log(`${String(A).padStart(4)} ${g === "tara" ? "T" : "C"} | ${tx.toFixed(2)} ${ty.toFixed(2)} | ${s.x.toFixed(2)} ${s.y.toFixed(2)} | ${c.x.toFixed(2)} ${c.y.toFixed(2)} | ${(c.x - tx).toFixed(3)} ${(c.y - ty).toFixed(3)} | ${c.bm.toFixed(1)} ${c.bj.toFixed(1)} | ${ombra(A).toFixed(2)}`);
}
const md = v => v.reduce((a, b) => a + b, 0) / v.length;
console.log(`P1 (soglia: scarto medio <= 0,08 spinta, <= 0,15 lato), angoli di CONTROLLO: spinta ${md(e.controllo[0]).toFixed(3)}, lato ${md(e.controllo[1]).toFixed(3)} -> ${md(e.controllo[0]) <= 0.08 && md(e.controllo[1]) <= 0.15 ? "PASSA" : "NON PASSA"}`);
console.log(`   angoli di taratura (non fanno prova): spinta ${md(e.tara[0]).toFixed(3)}, lato ${md(e.tara[1]).toFixed(3)}`);
console.log(`   controprova, somma senza fattore, tutti gli angoli: spinta ${md(e.somma[0]).toFixed(3)}, lato ${md(e.somma[1]).toFixed(3)} -> ${md(e.somma[0]) <= 0.08 && md(e.somma[1]) <= 0.15 ? "passerebbe" : "non passerebbe"}`);
// ogni vela da sola: dove sta il massimo
const pk = (f, a0, a1) => { let b = [0, -1]; for (let a = a0; a <= a1; a += 0.1){ const v = f(a)[0]; if (v > b[1]) b = [a, v]; } return b; };
const [aj, vj] = pk(jib, 0, 33), [am, vm] = pk(main, 5, 40);
console.log(`curve lette: fiocco massimo ${vj.toFixed(2)} a ${aj.toFixed(1)} gradi, 10 gradi dopo ${jib(aj + 10)[0].toFixed(2)} (-${((1 - jib(aj + 10)[0] / vj) * 100).toFixed(0)}%); randa ${vm.toFixed(2)} a ${am.toFixed(1)}, 10 dopo ${main(am + 10)[0].toFixed(2)} (-${((1 - main(am + 10)[0] / vm) * 100).toFixed(0)}%)`);
