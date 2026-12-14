// Misura dei criteri M1, B1, B2 di PROPOSTA-SINGOLE.md («Le decisioni del 14 dicembre nella carta»). Uso: node decisioni14.js primo ultimo [config JSON]
'use strict';
const { simula } = require('./corto.js');
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const semi = Array.from({ length: ultimo - primo + 1 }, (_, i) => primo + i);
const CFG = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70, singole: 2, porta_tappa: 1, peso_sotto: 0.6, p_porta: 1, porta_premio: 3, fortuna_singola: 1, una_porta: 1, porta_affid: 1, fortuna_meriti: 55, giu: 0.3, ...(process.argv[4] ? JSON.parse(process.argv[4]) : {}) };
const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
const TAPPE = [2, 4, 7, 9];
const pc = (x) => (100 * x).toFixed(1) + '%';
const out = (n, passa, nota) => console.log(`${n.padEnd(3)} ${passa ? 'PASSA' : 'NO   '} ${nota}`);
const tutte = [];
for (const s of semi) for (const t of ['bravo', 'medio', 'scarso']) for (const p of PROFILI) tutte.push(simula(s, t, p, CFG));
// M1
let fm = 0, conMerito = 0, spostate = 0, male = 0, g2 = 0;
for (const c of tutte) for (const f of c.fm || []) { fm++; if (f.k > f.ks + 1) { if (f.merito) conMerito++; else male++; } if (!f.merito && f.ks + 2 <= 2 && f.k === f.ks + 1) spostate++; if (f.ks === 0 && f.k === 2) g2++; }
out('M1', male === 0 && conMerito > 0, `fortune guardate ${fm}; sul Gennaker stando in Deriva ${g2}, tutte con merito sul Fiocco: ${conMerito}, senza ${male}; informazione: fortune guardate senza merito sulla barca in mezzo ${spostate}`);
// B1, B2
const giu = { richiesta: 0, consiglio: 0 }; let b1male = 0; const vinti = [0, 0];
for (const c of tutte) for (const x of c.sing) {
  if (!['richiesta', 'consiglio'].includes(x.tipo)) continue;
  giu[x.tipo]++;
  if (x.k !== x.ks - 1 || x.scontro || TAPPE.includes(x.w) || x.w === 11) b1male++;
  if (x.tipo === 'consiglio' && c.tipo !== 'scarso') { vinti[1]++; if (x.pos === 1) vinti[0]++; }
}
let richMale = 0;
for (const c of tutte) for (const x of c.sing) if (x.tipo === 'richiesta' && !x.tua) richMale++;
out('B1', b1male === 0 && richMale === 0 && giu.richiesta > 0 && giu.consiglio > 0, `corse: richieste ${giu.richiesta}, consigli ${giu.consiglio}; fuori regola (barca, tappa, finale) ${b1male}; richieste senza la barca tua ${richMale}`);
const salvati = tutte.reduce((s, c) => s + (c.salvati || 0), 0);
out('B2', vinti[1] > 0 && vinti[0] / vinti[1] >= 0.25 && salvati > 0, `consigli vinti da bravi e medi ${vinti[0]} su ${vinti[1]} (${pc(vinti[0] / vinti[1])}, soglia 25%); posti salvati dalla richiesta ${salvati}`);
const perT = (t) => tutte.filter((c) => c.tipo === t);
for (const t of ['bravo', 'medio', 'scarso']) { const L = perT(t); console.log(`    ${t}: trofei per carriera ${(L.reduce((s, c) => s + c.trofei, 0) / L.length).toFixed(2)}, singole all'anno ${(L.reduce((s, c) => s + c.singole, 0) / L.length / 10).toFixed(2)}, posti salvati per carriera ${(L.reduce((s, c) => s + (c.salvati || 0), 0) / L.length).toFixed(3)}`); }
