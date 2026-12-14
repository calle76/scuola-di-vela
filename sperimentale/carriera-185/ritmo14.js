// Misura K11-K14 del Coach che guarda il ritmo (PROPOSTA-SINGOLE.md, «Il Coach guarda il ritmo»). Uso: node ritmo14.js primo ultimo
'use strict';
const { simula } = require('./corto.js');
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const BASE = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70, singole: 2, porta_tappa: 1, peso_sotto: 0.6, p_porta: 1, porta_premio: 3, fortuna_singola: 1, una_porta: 1, porta_affid: 1, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1, sostituzione: 0.15, eventi: 1, campione: 0.2, assente: 0.1 };
const CFG = { ...BASE, ritmo: 0.7, ...JSON.parse(process.argv[4] || '{}') };
const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
let k11 = 0, k11male = 0, k13 = 0, k13male = 0, seg = 0, meglio = 0; const d14 = [];
const primaSopra = (c) => { const a = [...c.sing.filter((x) => x.k > 0).map((x) => x.anno), ...c.pos.filter((x) => x.k > 0).map((x) => x.anno)]; return a.length ? Math.min(...a) : 11; };
const con = [], senza = [];
for (let s = primo; s <= ultimo; s++) for (const t of ['bravo', 'medio', 'scarso']) for (const p of PROFILI) {
  const c = simula(s, t, p, CFG);
  for (const o of c.offerte.filter((o) => o.singola && o.tipo === 'coach')) {
    k11++; const ks = o.k - 1;
    const stag = c.pos.filter((x) => x.k === ks && x.anno < o.anno).length;
    const sopra = c.sing.some((x) => x.k === o.k && x.anno < o.anno) || c.pos.some((x) => x.k === o.k && x.anno < o.anno);
    if (+c.stagioni[o.anno][0] !== ks || stag < (ks === 0 ? 3 : 2) || sopra) k11male++;
  }
  for (const r of c.rit || []) {
    k13++;
    const prima = c.pos.filter((x) => x.k === r.da && x.anno < r.anno).length, sotto = c.pos.filter((x) => x.k === r.da - 1 && x.anno < r.anno).length;
    if (prima !== 0 || sotto >= (r.da === 1 ? 2 : 1) || r.posMeta <= 10) k13male++;
    if (r.seguito) { seg++; const dopo = c.pos.find((x) => x.anno === r.anno + 1); if (dopo) { d14.push(r.posF - dopo.pos); if (dopo.pos < r.posF) meglio++; } }
  }
  if (t === 'bravo' && p === 'completista') { con.push(primaSopra(c)); senza.push(primaSopra(simula(s, t, p, BASE))); }
}
const med = (a) => { const b = [...a].sort((x, y) => x - y); return b[Math.floor(b.length / 2)]; };
const m = (a) => a.reduce((q, v) => q + v, 0) / a.length;
const out = (n, ok, nota) => console.log(`${n.padEnd(3)} ${ok ? 'PASSA' : 'NO   '} ${nota}`);
out('K11', k11 > 0 && k11male === 0, `prove consigliate dal Coach ${k11}; senza requisiti ${k11male}`);
out('K12', med(senza) - med(con) >= 1, `completista bravo, primo anno con una regata sopra la Deriva (mediana, 11 = mai): col Coach ${med(con)}, senza ${med(senza)} (soglia: almeno 1 anno prima)`);
out('K13', k13 > 0 && k13male === 0, `consigli di tornare sotto ${k13}; a chi non era arrivato presto o non andava male ${k13male}`);
out('K14', d14.length > 0 && m(d14) > 0, `seguiti ${seg}; l'anno dopo sulla barca sotto: posti guadagnati in media ${d14.length ? m(d14).toFixed(1) : '-'}, migliore in ${meglio} su ${d14.length}`);
