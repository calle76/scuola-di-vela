// Voce 193, P6 (docs/PROPOSTA-VOCE-193.md): fiocco a farfalla contro fiocco coperto, a 150-175 gradi apparenti, col banco delle forze di P1 (stesse curve,
// stessa ombra, stessi fattori d'insieme; oltre 100 gradi i fattori restano quelli di 100, come fa interp). Farfalla: il fiocco dall'altro lato vede il vento
// allo stesso angolo dal suo lato e non e' coperto (F214, punto 4 del modello). Bersaglio: F214 fig. 10 (Tatano 1982, X's), letto il 18 dic dal grafico:
// a 160 gradi randa e fiocco dallo stesso lato circa 1,03, a farfalla con l'asta circa 1,22 (rapporto 1,18); soglia P6: 1,2 +- 0,15. Solo calcolo.
"use strict";
const src = require("fs").readFileSync(__dirname + "/banco_forze.js", "utf8").split('console.log("Voce 193 P1')[0];
const api = new Function(src + "; return { main, jib, ombra, forze, k, SM, SJ, S, BOOM, JIBS };")();
const { main, jib, ombra, forze, k, SM, SJ, S, BOOM, JIBS } = api;
function spinta(A, farf){ let best = null; const [kl, kd] = k(A);
  for (let bm = BOOM[0]; bm <= BOOM[1]; bm += 0.5) for (let bj = JIBS[0]; bj <= JIBS[1]; bj += 0.5){
    const [lm, dm] = main(A - bm), [lj, dj] = jib(A - bj), o = farf ? 1 : ombra(A);
    const L = (SM * lm + SJ * lj * o) / S, D = (SM * dm + SJ * dj * o) / S, [x] = forze(A, L * kl, D * kd);
    if (!best || x > best.x) best = { x, bm, bj }; }
  return best; }
console.log("apparente | coperto: spinta (randa, fiocco) | farfalla: spinta (randa, fiocco) | rapporto");
for (const A of [150, 155, 160, 165, 170, 175]){ const c = spinta(A, false), f = spinta(A, true);
  console.log(`${A} | ${c.x.toFixed(3)} (${c.bm}, ${c.bj}) | ${f.x.toFixed(3)} (${f.bm}, ${f.bj}) | ${(f.x / c.x).toFixed(3)}`); }
const c = spinta(160, false), f = spinta(160, true), r = f.x / c.x;
console.log(`P6 a 160 gradi: rapporto ${r.toFixed(3)} (soglia 1,05-1,35) -> ${r >= 1.05 && r <= 1.35 ? "PASSA" : "NON PASSA"}; valori assoluti: coperto ${c.x.toFixed(2)} contro circa 1,03 di F214, farfalla ${f.x.toFixed(2)} contro circa 1,22`);
