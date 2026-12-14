// Voce 82 riscritta sulla carriera aperta: il mondo dei rivali di corto.js (sperimentale/carriera-185) per 30 stagioni, senza giocatore.
// Regole copiate da corto.js («il mondo si muove» e campionato: 4 tappe da 2 regate in batterie da 4, finale dei primi 6 da 3 regate).
// Criteri scritti prima di misurare (14 dic 2026), soglie adattate da PROPOSTA-RIVALI-CHE-CRESCONO.md S2-S4:
//   S2 non vince sempre lo stesso: titoli al più vincente di ogni barca, su 30 stagioni, in media sui mondi ≤ 40%
//   S3 ritrovi i rivali ma cambiano: rivali dello stesso campionato dopo 3 stagioni fra 30% e 80%
//   S4 le barche restano diverse: media del Fiocco sopra la Deriva e del Gennaker sopra il Fiocco di almeno 4 (all'inizio 5) alle stagioni 5, 10, 30
//   S4b dentro una barca: distanza fra il più forte e il più debole ≥ 25 alla stagione 30
// Uso: node mondo.js primo ultimo
'use strict';
const path = require('path');
function mulberry32(a) { return function () { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function nuovoRng(...parti) { let h = 2166136261; for (const p of parti) { h ^= p + 0x9e3779b9; h = Math.imul(h, 16777619); h ^= h >>> 13; } const r = mulberry32(h); r.gauss = (m, s) => { let u = 0; while (u === 0) u = r(); const v = r(); return m + s * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }; r.shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }; return r; }
function corsa(bravure, rng, nRegate) { const tot = bravure.map(() => 0); for (let g = 0; g < nRegate; g++) bravure.map((b, i) => [b + rng.gauss(0, 8), i]).sort((a, b) => b[0] - a[0]).forEach(([, i], p) => { tot[i] += p + 1; }); const ord = tot.map((v, i) => [v + rng() * 0.01, i]).sort((a, b) => a[0] - b[0]); const posto = new Array(bravure.length); ord.forEach(([, i], p) => { posto[i] = p + 1; }); return posto; }
const N = 16, ANNI = 30, TAPPE = 4;
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 300);
let idN = 0;
const nuovo = (b, resta) => ({ b, resta, id: ++idN });
const acc = { s2: [0, 0, 0], s3: [], s4: { 5: [[], []], 10: [[], []], 30: [[], []] }, s4b: [[], [], []] };
for (let seme = primo; seme <= ultimo; seme++) {
  const r0 = nuovoRng(seme, 0);
  const mondo = [0, 1, 2].map((k) => Array.from({ length: N }, () => nuovo(r0.gauss(47 + 5 * k, 9), 1 + Math.floor(r0() * 10))));
  const titoli = [new Map(), new Map(), new Map()];
  const storia = [];
  for (let anno = 0; anno < ANNI; anno++) {
    storia.push(mondo.map((L) => new Set(L.map((e) => e.id))));
    for (let k = 0; k < 3; k++) {
      const L = mondo[k], somma = new Map(L.map((e) => [e, 0]));
      for (let w = 0; w < TAPPE; w++) {
        const ord = nuovoRng(seme, anno, k, w, 5).shuffle([...L]);
        for (let nb = 0; nb < 4; nb++) { const bat = ord.slice(nb * 4, nb * 4 + 4); const p = corsa(bat.map((e) => e.b), nuovoRng(seme, anno, k, w, nb, 6), 2); bat.forEach((e, j) => somma.set(e, somma.get(e) + p[j])); }
      }
      const rk = nuovoRng(seme, anno, k, 40); const sp = new Map(L.map((e) => [e, rk()]));
      const fin6 = [...L].sort((a, b) => somma.get(a) - somma.get(b) || sp.get(a) - sp.get(b)).slice(0, 6);
      const p = corsa(fin6.map((e) => e.b), nuovoRng(seme, anno, k, 8), 3);
      const vince = fin6[p.indexOf(1)];
      titoli[k].set(vince.id, (titoli[k].get(vince.id) || 0) + 1);
    }
    const media = (k) => mondo[k].reduce((s, e) => s + e.b, 0) / N;
    if (acc.s4[anno + 1]) { acc.s4[anno + 1][0].push(media(1) - media(0)); acc.s4[anno + 1][1].push(media(2) - media(1)); }
    // il mondo si muove (come corto.js)
    const ry = nuovoRng(seme, anno, 9);
    for (let k = 0; k < 3; k++) mondo[k].forEach((e, i) => { e.b += 1; e.resta--; if (e.resta <= 0) mondo[k][i] = nuovo(ry.gauss(45 + 5 * k, 6), 5 + Math.floor(ry() * 6)); });
    for (let k = 0; k < 2; k++) if (ry() < 0.5) {
      let bi = 0; mondo[k].forEach((e, i) => { if (e.b > mondo[k][bi].b) bi = i; });
      let wi = 0; mondo[k + 1].forEach((e, i) => { if (e.b < mondo[k + 1][wi].b) wi = i; });
      mondo[k + 1][wi] = mondo[k][bi];
      mondo[k][bi] = nuovo(ry.gauss(45 + 5 * k, 6), 5 + Math.floor(ry() * 6));
    }
  }
  for (let k = 0; k < 3; k++) { acc.s2[k] += Math.max(...titoli[k].values()) / ANNI; const b = mondo[k].map((e) => e.b); acc.s4b[k].push(Math.max(...b) - Math.min(...b)); }
  for (let a = 0; a + 3 < ANNI; a++) for (let k = 0; k < 3; k++) { const A = storia[a][k], B = storia[a + 3][k]; acc.s3.push([...A].filter((x) => B.has(x)).length / N); }
}
const n = ultimo - primo + 1, m = (a) => a.reduce((s, x) => s + x, 0) / a.length, f = (x) => x.toFixed(1);
const s2 = acc.s2.map((x) => x / n), s3 = m(acc.s3);
const out = (nome, passa, nota) => console.log(`${nome.padEnd(4)}${passa ? 'PASSA' : 'NO   '} ${nota}`);
out('S2', s2.every((x) => x <= 0.4), `titoli al più vincente su ${ANNI} stagioni: Deriva ${f(100 * s2[0])}%, Fiocco ${f(100 * s2[1])}%, Gennaker ${f(100 * s2[2])}% (soglia 40%)`);
out('S3', s3 >= 0.3 && s3 <= 0.8, `stessi rivali dopo 3 stagioni ${f(100 * s3)}% (soglia 30-80%)`);
const s4 = [5, 10, 30].map((a) => [m(acc.s4[a][0]), m(acc.s4[a][1])]);
out('S4', s4.every(([x, y]) => x >= 4 && y >= 4), `Fiocco − Deriva e Gennaker − Fiocco alle stagioni 5, 10, 30: ${s4.map(([x, y]) => `${f(x)} e ${f(y)}`).join('; ')} (soglia 4)`);
const s4b = acc.s4b.map(m);
out('S4b', s4b.every((x) => x >= 25), `distanza fra il più forte e il più debole alla stagione 30: ${s4b.map(f).join(', ')} (soglia 25)`);
