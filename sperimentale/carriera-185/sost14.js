// Misura X1-X4 della sostituzione a metà stagione (PROPOSTA-SINGOLE.md, fine). Uso: node sost14.js primo ultimo
'use strict';
const { simula } = require('./corto.js');
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const CFG = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70, singole: 2, porta_tappa: 1, peso_sotto: 0.6, p_porta: 1, porta_premio: 3, fortuna_singola: 1, una_porta: 1, porta_affid: 1, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1, sostituzione: 0.15, ...JSON.parse(process.argv[4] || '{}') };
const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
let off = 0, acc = 0, da = [0, 0], male = 0, x2 = 0, x3 = 0, eleg = 0, fin = 0, finAtt = 0; const pl = [], pa = [];
for (let s = primo; s <= ultimo; s++) for (const t of ['bravo', 'medio', 'scarso']) for (const p of PROFILI) {
  const c = simula(s, t, p, CFG); eleg += c.sxEleg || 0;
  for (const x of c.sost || []) {
    off++; da[x.da]++;
    const prima = c.stagioni.slice(0, x.anno).filter((y) => +y[0] === x.da).length;
    const tit = c.tit.some((y) => y.k === x.da && y.anno < x.anno);
    if (x.w !== 5 || x.a !== x.da + 1 || prima < (x.da === 0 ? 2 : 1) || (!tit && !(c.reg[x.a][0] + c.reg[x.a][1] > 0))) male++;
    if (!x.accetta) continue;
    acc++;
    if (c.anni[x.anno].mollate >= 1 && x.posLasciata >= 1 && x.posLasciata <= 16 && x.punti > 0) x2++;
    const pf = c.pos.find((y) => y.anno === x.anno);
    if (pf && pf.k === x.a) x3++;
    if (pf && pf.k === x.a && c.fin.some((y) => y.anno === x.anno && y.k === x.a)) fin++;
    pl.push(x.posLasciata); pa.push(x.posArrivo);
  }
}
const m = (a) => (a.reduce((q, v) => q + v, 0) / a.length).toFixed(1);
const out = (n, passa, nota) => console.log(`${n.padEnd(3)} ${passa ? 'PASSA' : 'NO   '} ${nota}`);
out('X1', male === 0 && da[0] > 0 && da[1] > 0 && acc > 0, `offerte ${off} (dalla Deriva ${da[0]}, dal Fiocco ${da[1]}), accettate ${acc}; senza requisiti o fuori finestra ${male}`);
out('X2', acc > 0 && x2 === acc, `accettate con mollata, posto finale sulla barca lasciata e punti presi: ${x2} su ${acc}; posto medio sulla barca lasciata ${m(pl)}, all'arrivo lassù ${m(pa)}`);
out('X3', acc > 0 && x3 === acc, `stagione finita sulla barca nuova: ${x3} su ${acc}; finali corse lassù ${fin}`);
out('X4', eleg > 0 && off / eleg <= 0.25, `anni coi requisiti ${eleg}, con l'offerta ${(100 * off / eleg).toFixed(1)}% (soglia 25%)`);
