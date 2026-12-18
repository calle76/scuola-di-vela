// Voce 193, P6 seconda prova (18 dic sera): la prima (banco_p6.js) dava 1,48 / 2,06 (rapporto 1,39) contro F214 fig. 10 circa 1,03 / 1,22 (1,18),
// con la causa vista: oltre l'ultima misura le curve delle vele restavano costanti, e la correzione d'insieme di 100 gradi (resistenza x3) restava applicata.
// Qui: oltre l'ultima incidenza misurata (randa 40, fiocco 33 gradi) ogni vela e' una lastra in stallo (IPOTESI nostra, modello classico): forza perpendicolare
// alla vela CN, che va dal valore misurato all'ultima incidenza a CN90 = 1,2 a 90 gradi (provati 1,1 e 1,3); portanza CN·cos, resistenza CN·sin.
// Correzione d'insieme oltre 100 gradi: due varianti, tenuta quella di 100 («tenuta») o riportata a 1 entro 120 gradi («sciolta»): F212 non va oltre 100.
"use strict";
const src = require("fs").readFileSync(__dirname + "/banco_forze.js", "utf8").split('console.log("Voce 193 P1')[0];
const api = new Function(src + "; return { cl, JA, JL, JDa, JD, MA, ML, MDa, MD, interp, ombra, forze, k, SM, SJ, S, BOOM, JIBS, R };")();
const { cl, JA, JL, JDa, JD, MA, ML, MDa, MD, interp, ombra, forze, SM, SJ, S, BOOM, JIBS, R } = api;
function vela(a, A_, L_, Da, D_, CN90){ const aU = A_[A_.length - 1];
  if (a <= aU) return [cl(a, A_, L_), interp(Math.max(0, a), Da, D_)];
  const LU = L_[L_.length - 1], DU = D_[D_.length - 1], CNu = Math.hypot(LU, DU), x = Math.min(a, 90), CN = CNu + (CN90 - CNu) * (x - aU) / (90 - aU);
  return [CN * Math.cos(x * R), CN * Math.sin(x * R)]; }
function kk(A, modo){ const [kl, kd] = api.k(Math.min(A, 100)); if (modo === "tenuta" || A <= 100) return [kl, kd]; const f = Math.min(1, (A - 100) / 20); return [kl + (1 - kl) * f, kd + (1 - kd) * f]; }
function spinta(A, farf, modo, CN90){ let best = null; const [kl, kd] = kk(A, modo);
  for (let bm = BOOM[0]; bm <= BOOM[1]; bm += 0.5) for (let bj = JIBS[0]; bj <= JIBS[1]; bj += 0.5){
    const [lm, dm] = vela(A - bm, MA, ML, MDa, MD, CN90), [lj, dj] = vela(A - bj, JA, JL, JDa, JD, CN90), o = farf ? 1 : ombra(A);
    const L = (SM * lm + SJ * lj * o) / S, D = (SM * dm + SJ * dj * o) / S, [x] = forze(A, L * kl, D * kd); if (!best || x > best.x) best = { x, bm, bj }; }
  return best; }
console.log("a 160 gradi apparenti | coperto | farfalla | rapporto   (F214 fig. 10: circa 1,03 | 1,22 | 1,18; soglia P6 sul rapporto 1,05-1,35)");
for (const modo of ["tenuta", "sciolta"]) for (const CN90 of [1.1, 1.2, 1.3, 1.44]){ const c = spinta(160, false, modo, CN90), f = spinta(160, true, modo, CN90), r = f.x / c.x;
  console.log(`  correzione ${modo}, CN90 ${CN90} | ${c.x.toFixed(2)} (randa a ${c.bm}°) | ${f.x.toFixed(2)} | ${r.toFixed(3)} ${r >= 1.05 && r <= 1.35 ? "dentro" : "FUORI"}`); }
console.log("coperto, da 100 a 180 gradi (sciolta, CN90 1,2):", [100, 120, 140, 150, 160, 170, 180].map(A => `${A}: ${spinta(A, false, "sciolta", 1.2).x.toFixed(2)}`).join(", "));
console.log("ombra del fiocco (F215, barche a chiglia) a 150 e oltre: 0; quanta ne servirebbe per il rapporto di F214 a 160 (sciolta, 1,2):",
  (() => { const c = spinta(160, false, "sciolta", 1.2).x, f = spinta(160, true, "sciolta", 1.2).x; return ((f / 1.18 - c) / (f - c)).toFixed(2); })());

// Terza lettura (18 dic sera): due fonti dicono che la randa da sola in poppa spinge circa 1,44 sulla sua area: Chalmers ILCA 7 (fig. 16-18: 1,40 a 150,
// 1,45 a 170, 1,43 a 190 gradi, scotta a 90) e F214 fig. 10 col fiocco coperto del tutto (1,03 x 0,519 / 0,371 = 1,44). Allora l'ombra totale di F215 torna,
// e la farfalla di F214 (1,22) vuol dire che il fiocco tangonato tira solo circa 0,67 sulla sua area: dato di una sola fonte, la stessa del metro.
{ const c = spinta(160, false, "sciolta", 1.44), f = spinta(160, true, "sciolta", 1.44), cm = c.x * S / SM;
  console.log(`CN90 1,44 (sciolta): coperto ${c.x.toFixed(2)} (randa sulla sua area ${cm.toFixed(2)}), farfalla ${f.x.toFixed(2)}, rapporto ${(f.x / c.x).toFixed(3)}`);
  console.log(`fiocco tangonato: tira ${((f.x - c.x) * S / SJ).toFixed(2)} sulla sua area nel banco, circa 0,67 in F214`); }
// Quarta lettura (18 dic sera): ORC VPP Documentation 2026 (orc.org), «no spinnaker»: il fiocco col tangone in poppa si calcola coi coefficienti dello
// spinnaker asimmetrico su tangone (tabella 5.10) e 1,064 volte l'area del fiocco. A 160 gradi (fra 150 e 170): CD 0,6785, CL 0,253. Fonte indipendente
// dal metro (F214). La randa resta lastra con CN90 1,44 (Chalmers; ORC tab. 5.2 da' 1,32 a 160).
{ const b = 160 * R, cd = 0.6785, clq = 0.253, xj = (clq * Math.sin(b) - cd * Math.cos(b)) * 1.064;
  const c = spinta(160, false, "sciolta", 1.44), f = c.x + SJ / S * xj;
  console.log(`fiocco su tangone secondo ORC: ${xj.toFixed(2)} sulla sua area (F214: circa 0,67). Coperto ${c.x.toFixed(2)}, farfalla ${f.toFixed(2)}, rapporto ${(f / c.x).toFixed(3)} ${f / c.x >= 1.05 && f / c.x <= 1.35 ? "dentro" : "FUORI"} (F214: 1,03 | 1,22 | 1,18)`); }
