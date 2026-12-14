// Misura E2-E10 di PROPOSTA-SEMPRE-SEI.md (14 dic sera). Uso: node sei14.js primo ultimo [config JSON in più]
'use strict';
const { simula } = require('./corto.js');
const C = { ...require('./carta.js').CFG, sei: 1, porta_premio: 2, ...JSON.parse(process.argv[4] || '{}') };
const [primo, ultimo] = [+process.argv[2], +process.argv[3]];
const P = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
const SALGONO = ['ambizioso', 'audace', 'stabile', 'completista', 'curioso'];
const D = {};
for (const t of ['bravo', 'medio', 'scarso']) for (const p of P) for (let s = primo; s <= ultimo; s++) (D[t] = D[t] || []).push({ p, c: simula(s, t, p, C) });
const pc = (x) => (100 * x).toFixed(1) + '%';
const q = (a, f) => { const b = [...a].sort((x, y) => x - y); return b[Math.min(b.length - 1, Math.floor(f * b.length))]; };
const tutti = Object.values(D).flat().map((x) => x.c);
const out = [];
const ok = (n, passa, nota) => out.push(`${n.padEnd(4)}${passa === null ? 'INFO ' : passa ? 'PASSA' : 'NO   '} ${nota}`);

const ra = tutti.flatMap((c) => c.anni.map((a) => a.regate));
ok('E2', q(ra, 0.5) >= 6 && q(ra, 0.5) <= 10 && Math.max(...ra) <= 10, `regate all'anno: mediana ${q(ra, 0.5)}, 90° ${q(ra, 0.9)}, massimo ${Math.max(...ra)} (${ra.length} anni)`);

const sal = D.bravo.filter((x) => SALGONO.includes(x.p)).map((x) => x.c);
const conG = sal.filter((c) => c.stagioni.some((s) => s[0] === '2')).length / sal.length, finG = sal.filter((c) => c.fin.some((f) => f.k === 2)).length / sal.length;
const annoG = sal.map((c) => c.stagioni.findIndex((s) => s[0] === '2')).filter((a) => a >= 0).map((a) => a + 1);
ok('E3', conG >= 0.5 && finG >= 0.25, `bravi che salgono: una stagione sul Gennaker ${pc(conG)} (primo anno lassù, mediana ${q(annoG, 0.5)}), una finale sul Gennaker ${pc(finG)}, un titolo sul Gennaker ${pc(sal.filter((c) => c.tit.some((f) => f.k === 2)).length / sal.length)} (${sal.length} carriere)`);

const tre = (L) => { const n = [0, 0, 0], w = [0, 0, 0];
  for (const c of L) for (const k of [0, 1, 2]) { const an = c.stagioni.map((x, a) => [+x[0], a]).filter((x) => x[0] === k).slice(0, 3).map((x) => x[1]); if (an.length < 3) continue; n[k]++; if (c.tit.some((y) => y.k === k && an.includes(y.anno))) w[k]++; }
  return { q: w.map((x, k) => (n[k] ? 100 * x / n[k] : NaN)), n }; };
const b = tre(D.bravo.map((x) => x.c)), m = tre(D.medio.map((x) => x.c));
const dentro = (k, lo, hi) => b.n[k] < 100 || (b.q[k] >= lo && b.q[k] <= hi);
ok('E4', dentro(0, 50, 70) && dentro(1, 40, 75) && dentro(2, 40, 75), `bravo col titolo nelle prime 3 stagioni su quella barca: Deriva ${b.q[0].toFixed(0)}%, Fiocco ${b.q[1].toFixed(0)}%, Gennaker ${b.q[2].toFixed(0)}% (carriere con 3 stagioni: ${b.n.join('/')}; sotto 100 non si giudica)`);
ok('E5', m.n[2] < 100 ? null : m.q[2] <= 25, `medio col titolo sul Gennaker nelle prime 3 stagioni lassù ${isNaN(m.q[2]) ? '-' : m.q[2].toFixed(0) + '%'} (carriere: ${m.n[2]}); Deriva ${m.q[0].toFixed(0)}%, Fiocco ${isNaN(m.q[1]) ? '-' : m.q[1].toFixed(0) + '%'}`);

const pari = tutti.flatMap((c) => c.pari6 || []); const cnt = {}; pari.forEach((x) => { cnt[x] = (cnt[x] || 0) + 1; });
const pariMe = tutti.reduce((s, c) => s + (c.pariMe || 0), 0);
ok('E6', (cnt.sorteggio || 0) / pari.length <= 0.02, `6° posto deciso a sorte ${pc((cnt.sorteggio || 0) / pari.length)} delle stagioni; 6° e 7° a pari punti ${pc((pari.length - (cnt.no || 0)) / pari.length)}: sciolto da A8.1 ${cnt['A8.1'] || 0}, A8.2 ${cnt['A8.2'] || 0}, scontri diretti ${cnt.diretti || 0}, sorteggio ${cnt.sorteggio || 0} su ${pari.length}; col giocatore 6° o 7° a pari punti ${pariMe} volte`);

const sa = tutti.flatMap((c) => c.anni.map((a) => a.singole));
const porte = tutti.flatMap((c) => c.sing.filter((x) => x.tipo === 'porta'));
const tipi = {}; tutti.forEach((c) => c.sing.forEach((x) => { tipi[x.tipo] = (tipi[x.tipo] || 0) + 1; }));
ok('E7', Math.max(...sa) <= 1, `regate extra all'anno: massimo ${Math.max(...sa)}; anni con una ${pc(sa.filter((x) => x === 1).length / sa.length)}; porte corse ${porte.length}, andate bene (1°-2°) ${pc(porte.filter((x) => x.pos <= 2).length / porte.length)}; per tipo ${JSON.stringify(tipi)}`);

const sc = tutti.flatMap((c) => c.scarto || []).filter((x) => x !== null);
ok('E8', null, `scarto del giocatore = una regata non corsa (7 punti) in ${pc(sc.filter((x) => x === 7).length / sc.length)} delle stagioni (${sc.length}); regate saltate per una regata extra ${tutti.reduce((s, c) => s + (c.saltaUna || 0), 0)}`);

const muro = tutti.filter((c) => { let r = 0, mx = 0; for (const a of c.affid) { r = a < C.soglia_affid ? r + 1 : 0; mx = Math.max(mx, r); } return mx >= 3; }).length / tutti.length;
ok('E9', muro <= 0.1, `carriere con 3 o più anni di fila sotto ${C.soglia_affid} di affidabilità ${pc(muro)}; mollate per carriera ${(tutti.reduce((s, c) => s + c.mollate, 0) / tutti.length).toFixed(2)}`);

const scs = D.scarso.flatMap((x) => x.c.stagioni);
ok('E10', scs.filter((s) => s[0] === '2').length / scs.length <= 0.1, `scarso: stagioni sul Gennaker ${pc(scs.filter((s) => s[0] === '2').length / scs.length)}`);

console.log(`semi ${primo}-${ultimo}, config ${JSON.stringify(C)}`);
out.forEach((l) => console.log(l));
for (const t of ['bravo', 'medio', 'scarso']) {
  const L = D[t].map((x) => x.c);
  const riga = [0, 1, 2].map((k) => `${['Deriva', 'Fiocco', 'Gennaker'][k]}: finale ${pc(L.filter((c) => c.fin.some((f) => f.k === k)).length / L.length)}, titolo ${pc(L.filter((c) => c.tit.some((f) => f.k === k)).length / L.length)}`);
  console.log(`  ${t}: ${riga.join(' | ')}; regate in 6 anni ${q(L.map((c) => c.regate), 0.5)}`);
}
