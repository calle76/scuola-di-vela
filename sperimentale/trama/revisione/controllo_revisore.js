'use strict';
/* Rifa' i punti piu' pesanti trovati dal revisore separato (30 dicembre 2026). Uso: node controllo_revisore.js primo ultimo */
const C = require('../carriere.js'), [a, b] = process.argv.slice(2).map(Number), pc = (n, d) => d ? (100 * n / d).toFixed(0) + '% (' + n + ' su ' + d + ')' : '-';
for (const t of Object.keys(C.TAL)) {
  const P = {}; for (const m of ['no', 'si', 'caso']) { P[m] = []; for (let s = a; s <= b; s++) P[m].push(C.persona(s, t, m)); }
  const st = m => P[m].flatMap(p => p.log.filter(e => e.tipo === 'stagione')), q = (m, f) => (100 * st(m).filter(f).length / st(m).length).toFixed(1);
  console.log(t, '\n  stagioni sul Gennaker, no / si', q('no', s => s.k === 2), q('si', s => s.k === 2), '| in finale', q('no', s => s.fin > 0), q('si', s => s.fin > 0), '| barche con titolo', ...['no', 'si'].map(m => (P[m].reduce((z, p) => z + p.titoli.size, 0) / P[m].length).toFixed(2)));
  let sc = 0, ri = 0, sq = 0, gr = 0, ran = 0, gia = 0, nn = 0, nr = 0, maxB = 0;
  for (const p of P.caso) {
    p.carriere.forEach(c => c.sts.forEach((s, y) => { if (y && y <= 1 && s.k < c.sts[y - 1].k) { sc++; if (c.sts.slice(y + 1).some(z => z.k > s.k)) ri++; } }));
    const S = p.log.filter(e => e.tipo === 'seguito'); S.forEach(e => { const G = e.fa === 'squalifica' || e.fa === 'posto' || e.fa === 'su' && Math.abs(e.v) >= 0.3; if (G && !e.dopo) { gr++; if (e.fa === 'squalifica') sq++; } });
    maxB = Math.max(maxB, p.log.filter(e => e.tipo === 'prop' && e.id === 'beneficenza').length); const ib = p.log.findIndex(e => e.tipo === 'prop' && e.id === 'beneficenza'), ir = p.log.findIndex(e => e.fa === 'rancore'); if (ir >= 0) { ran++; if (ib >= 0 && ib < ir) gia++; }
    p.log.filter(e => e.tipo === 'prop' && e.id === 'nera' && !e.si).forEach(e => { const s = p.carriere[e.c].sts[e.y]; nn++; if (s.dopo >= s.k) nr++; });
  }
  console.log('  scesi con 2+ stagioni davanti, risalgono nella stessa carriera', pc(ri, sc), '| effetti grossi detti subito che agiscono subito (squalifica)', pc(sq, gr), '\n  rancore nato a beneficenza gia passata', pc(gia, ran), 'beneficenze al massimo a persona', maxB, '| stagione nera, no: resta dov\'e', pc(nr, nn));
}
