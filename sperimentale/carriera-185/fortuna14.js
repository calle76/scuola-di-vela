// Misura F1-F2 della fortuna di stagione coi requisiti (PROPOSTA-SINGOLE.md, fine). Uso: node fortuna14.js primo ultimo
'use strict';
const { simula } = require('./corto.js');
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const CFG = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70, singole: 2, porta_tappa: 1, peso_sotto: 0.6, p_porta: 1, porta_premio: 3, fortuna_singola: 1, una_porta: 1, porta_affid: 1, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1, ...JSON.parse(process.argv[4] || '{}') };
const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
let date = 0, male = 0, via = { titolo: 0, esperienza: 0 }, eleg = 0, prese = 0;
for (let s = primo; s <= ultimo; s++) for (const t of ['bravo', 'medio', 'scarso']) for (const p of PROFILI) {
  const c = simula(s, t, p, CFG);
  eleg += c.fsEleg || 0;
  for (const f of c.fs || []) {
    date++; via[f.via]++;
    const prima = c.stagioni.slice(0, f.anno), n = prima.filter((x) => +x[0] === f.kl).length;
    const tit = c.tit.some((x) => x.k === f.kl && x.anno < f.anno);
    if (n < (f.kl === 0 ? 2 : 1) || (f.via === 'titolo' && !tit)) male++;
    const o = c.offerte.find((x) => x.anno === f.anno && x.fortuna);
    if (o && c.stagioni[f.anno] === `${o.k}${o.r}`) prese++;
  }
}
const out = (n, passa, nota) => console.log(`${n.padEnd(3)} ${passa ? 'PASSA' : 'NO   '} ${nota}`);
out('F1', male === 0 && via.titolo > 0 && via.esperienza > 0, `fortune di stagione date ${date} (per titolo ${via.titolo}, per esperienza ${via.esperienza}); senza requisiti ${male}; prese ${prese}`);
out('F2', eleg > 0 && date / eleg <= 0.25, `anni coi requisiti ${eleg}, con l'offerta ${(100 * date / eleg).toFixed(1)}% (soglia 25%)`);
