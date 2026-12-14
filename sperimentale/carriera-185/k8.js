// Punto 3 della revisione: quanto del K8 (stesse stagioni nei primi 4 anni) viene da ogni interruttore. Solo informazione. Uso: node k8.js primo ultimo
'use strict';
const { misura } = require('./corto.js');
const primo = +(process.argv[2] || 801), ultimo = +(process.argv[3] || 1000);
const semi = Array.from({ length: ultimo - primo + 1 }, (_, i) => primo + i);
const base = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70 };
const forma = { ...base, singole: 2, porta_tappa: 1, peso_sotto: 0.6, p_porta: 1, porta_premio: 3, fortuna_singola: 1, una_porta: 1, porta_affid: 1 };
const V = [
  ['prima delle singole', base],
  ['singole v2, porta sulle tappe, peso 0,6, porta ogni anno, podio', { ...forma, fortuna_singola: 0, una_porta: 0, porta_affid: 0 }],
  ['+ fortuna come regata', { ...forma, una_porta: 0, porta_affid: 0 }],
  ['+ una porta, promessa incerta (forma del 13 dic)', forma],
  ['+ fortuna coi meriti', { ...forma, fortuna_meriti: 55 }],
  ['+ singole verso il basso (forma del 14 dic)', { ...forma, fortuna_meriti: 55, giu: 0.3 }],
  ['+ fortuna di stagione coi requisiti (14 dic, pomeriggio)', { ...forma, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1 }],
  ['+ sostituzione a metà stagione (14 dic)', { ...forma, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1, sostituzione: 0.15 }],
  ['+ eventi uno o due, campione, compagno assente (14 dic)', { ...forma, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1, sostituzione: 0.15, eventi: 1, campione: 0.2, assente: 0.1 }],
];
for (const [nome, cfg] of V) console.log(`${nome.padEnd(66)} ${misura(semi, cfg).C.K8.nota}`);
