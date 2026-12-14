// Misura T1-T4 (PROPOSTA-SINGOLE.md, «Ogni barca giocabile come la Deriva»). Uso: node taratura14.js primo ultimo passo trasf
'use strict';
const { simula } = require('./corto.js'); const C0 = require('./carta.js').CFG;
const [primo, ultimo, passo, trasf] = [+process.argv[2], +process.argv[3], +process.argv[4], +process.argv[5]];
const C = { ...C0, passo, trasf, ...JSON.parse(process.argv[6] || '{}') };
const P = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
const r = {};
for (const t of ['bravo', 'medio']) { const n = [0, 0, 0], w = [0, 0, 0], g = [];
  for (const p of P) for (let s = primo; s <= ultimo; s++) { const c = simula(s, t, p, C);
    for (const k of [0, 1, 2]) { const an = c.stagioni.map((x, a) => [+x[0], a]).filter((x) => x[0] === k).slice(0, 3).map((x) => x[1]); if (an.length < 3) continue; n[k]++; if (c.tit.some((y) => y.k === k && an.includes(y.anno))) w[k]++; }
    if (p !== 'derivista') { const a2 = c.stagioni.findIndex((x) => x[0] === '2'); g.push(a2 < 0 ? 11 : a2 + 1); } }
  r[t] = { q: w.map((x, k) => 100 * x / n[k]), n, g: g.sort((a, b) => a - b)[g.length >> 1] }; }
const b = r.bravo.q, m = r.medio.q;
const T1 = b[1] >= 40 && b[1] <= 75 && b[2] >= 40 && b[2] <= 75, T2 = b[0] >= 50 && b[0] <= 70, T3 = m[2] <= 25, T4 = r.bravo.g >= 4;
console.log(`passo ${passo} trasf ${trasf} | bravo D ${b[0].toFixed(0)} F ${b[1].toFixed(0)} G ${b[2].toFixed(0)} (n ${r.bravo.n.join('/')}) | medio D ${m[0].toFixed(0)} F ${m[1].toFixed(0)} G ${m[2].toFixed(0)} (n ${r.medio.n.join('/')}) | 1° Gennaker bravo anno ${r.bravo.g} | T1 ${T1 ? 'sì' : 'no'} T2 ${T2 ? 'sì' : 'no'} T3 ${T3 ? 'sì' : 'no'} T4 ${T4 ? 'sì' : 'no'}`);
