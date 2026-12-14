// Misura G1-G4 di proposte e consigli (PROPOSTA-SINGOLE.md, «Proposte e consigli»). Uso: node consigli14.js primo ultimo
'use strict';
const { simula } = require('./corto.js');
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const BASE = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70, singole: 2, porta_tappa: 1, peso_sotto: 0.6, p_porta: 1, porta_premio: 3, fortuna_singola: 1, una_porta: 1, porta_affid: 1, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1, sostituzione: 0.15, eventi: 1, campione: 0.2, assente: 0.1, ritmo: 0.7, sost_min: 1, ...JSON.parse(process.argv[4] || '{}') };
const CFG = { ...BASE, consigli: 1 };
const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
const prima = (x, a, w) => x.anno < a || (x.anno === a && x.w < w);
let n = 0, uguali = 0, cons = 0, male = 0, eventi = 0, doppi = 0; const tipi = { trofeo: 0, osa: 0, grazie: 0, mollate: 0 }; const d = [];
for (let s = primo; s <= ultimo; s++) for (const t of ['bravo', 'medio', 'scarso']) for (const p of PROFILI) {
  const c = simula(s, t, p, CFG), b = simula(s, t, p, BASE);
  n++; const c2 = { ...c }; delete c2.cons; if (JSON.stringify(c2) === JSON.stringify(b)) uguali++;
  eventi += c.offerte.filter((o) => o.singola).length;
  const perAnno = {};
  for (const x of c.cons || []) {
    cons++; tipi[x.tipo]++; perAnno[x.anno] = (perAnno[x.anno] || 0) + 1;
    let ok = true;
    if (x.tipo === 'trofeo') ok = x.anno >= 2 && !c.sing.some((y) => prima(y, x.anno, x.w) && (y.tipo === 'albo' || y.tipo === 'consiglio') && y.pos === 1) && !c.tit.some((y) => y.anno < x.anno);
    if (x.tipo === 'osa') ok = x.anno >= 2 && x.k > x.ks && !c.sing.some((y) => prima(y, x.anno, x.w) && y.k === x.k) && !c.pos.some((y) => y.anno < x.anno && y.k === x.k);
    if (x.tipo === 'grazie') { const pa = c.pos.find((y) => y.anno === x.anno - 1); ok = !!pa && pa.k === x.ks && pa.pos > 13; }
    if (x.tipo === 'mollate') { const fin = c.anni.slice(0, x.anno).reduce((q, a) => q + a.mollate, 0); ok = x.n >= 2 && x.n >= fin && x.n <= fin + c.anni[x.anno].mollate; }
    if (!ok) male++;
  }
  doppi += Object.values(perAnno).filter((v) => v > 1).length;
  for (const x of b.ass || []) if (x.posti !== undefined) d.push(x.posti - x.postiMedia);
}
const out = (k, ok, nota) => console.log(`${k.padEnd(3)} ${ok ? 'PASSA' : 'NO   '} ${nota}`);
out('G1', n > 0 && uguali === n, `carriere identiche coi consigli accesi (tolto l'elenco): ${uguali} su ${n}`);
out('G2', male === 0 && Object.values(tipi).every((v) => v > 0), `consigli ${cons} ${JSON.stringify(tipi)}; senza motivo nella storia ${male}`);
out('G3', eventi > 0 && cons / eventi >= 0.10 && cons / eventi <= 0.40 && doppi === 0, `eventi con un consiglio ${(100 * cons / eventi).toFixed(1)}% (soglia 10-40%) su ${eventi}; anni con più di un consiglio ${doppi}`);
const m = d.reduce((q, v) => q + v, 0) / d.length;
out('G4', d.length > 0 && m >= 0.3, `sostituto più debole: punti in più nella tappa rispetto al compagno medio, stessa batteria ${m.toFixed(2)} su ${d.length} tappe (soglia 0,3)`);
