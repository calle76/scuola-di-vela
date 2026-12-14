// Misura R1-R3, C1-C3 degli eventi dell'anno (PROPOSTA-SINGOLE.md, «Eventi dell'anno»). Uso: node eventi14.js primo ultimo ['{"cfg extra"}']
'use strict';
const { simula } = require('./corto.js');
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const CFG = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70, singole: 2, porta_tappa: 1, peso_sotto: 0.6, p_porta: 1, porta_premio: 3, fortuna_singola: 1, una_porta: 1, porta_affid: 1, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1, sostituzione: 0.15, eventi: 1, campione: 0.2, assente: 0.1, ...JSON.parse(process.argv[4] || '{}') };
const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
let anni = 0, r1male = 0, r1primo = 0, ug = 0, conf = 0; const tipi = {}; let nev = 0;
let chiam = 0, offerte = 0, promesse = 0, offMale = 0, presto = 0; const posC = [], posP = [];
let ass = 0, assMale = 0, conSost = 0; const dSost = [];
for (let s = primo; s <= ultimo; s++) for (const t of ['bravo', 'medio', 'scarso']) for (const p of PROFILI) {
  const c = simula(s, t, p, CFG); let prima = null;
  for (const e of c.ev || []) {
    anni++; const n = e.tipi.length;
    if (e.anno === 0 ? n < 1 || n > 1 : n < 1 || n > 2) { if (e.anno === 0) r1primo++; else r1male++; }
    e.tipi.forEach((x) => { tipi[x] = (tipi[x] || 0) + 1; nev++; });
    const set = [...new Set(e.tipi)].sort().join();
    if (prima !== null) { conf++; if (set === prima) ug++; }
    prima = set;
  }
  for (const x of c.camp || []) { chiam++; posC.push(x.pos); if (x.prom) promesse++; if (x.prom && x.pos > 3) offMale++; }
  for (const o of c.offerte.filter((o) => o.campione)) { offerte++; const cm = (c.camp || []).find((x) => x.anno === o.anno - 1 && x.prom); if (!cm) offMale++; if (o.k === 1 && o.anno < 2) presto++; }
  for (const x of c.sing.filter((x) => x.tipo === 'porta')) posP.push(x.pos);
  for (const x of c.ass || []) { ass++; if (x.ks === 0) assMale++; if (x.sost) { conSost++; if (x.posti !== undefined) dSost.push(x.posti - x.postiMedia); } }
}
const m = (a) => a.reduce((q, v) => q + v, 0) / a.length;
const out = (n, ok, nota) => console.log(`${n.padEnd(3)} ${ok ? 'PASSA' : 'NO   '} ${nota}`);
out('R1', anni > 0 && r1male === 0 && r1primo === 0, `anni guardati ${anni}; fuori da uno-due eventi dal 2° anno ${r1male}, 1° anno diverso da uno ${r1primo}`);
out('R2', conf > 0 && ug / conf <= 0.10, `anni con gli stessi tipi dell'anno prima ${ug} su ${conf} (${(100 * ug / conf).toFixed(1)}%, soglia 10%)`);
const mx = Object.entries(tipi).sort((a, b) => b[1] - a[1]);
out('R3', mx[0][1] / nev <= 0.35, `tipi: ${mx.map(([k, v]) => `${k} ${(100 * v / nev).toFixed(1)}%`).join(', ')} (soglia 35%)`);
out('C1', chiam > 0 && offerte > 0 && offMale === 0 && presto === 0, `chiamate del campione ${chiam}, promesse ${promesse}, offerte di stagione arrivate ${offerte}; senza buon risultato ${offMale}, prima del 3° anno ${presto}`);
out('C2', posC.length > 0 && m(posP) - m(posC) >= 0.5, `posto medio col campione ${m(posC).toFixed(2)}, nelle porte ${m(posP).toFixed(2)} (meglio di ${(m(posP) - m(posC)).toFixed(2)}, soglia 0,5)`);
out('C3', ass > 0 && assMale === 0 && dSost.length > 0 && m(dSost) > 0, `compagno assente ${ass} volte (su barche a un posto ${assMale}), col sostituto ${conSost}; punti in più nella tappa col sostituto rispetto al compagno medio, stessa batteria: ${dSost.length ? m(dSost).toFixed(2) : '-'} (soglia più di 0)`);
