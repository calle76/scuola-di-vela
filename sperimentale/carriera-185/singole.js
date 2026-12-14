// Misura dei criteri S1-S6 di PROPOSTA-SINGOLE.md (porte e albo). Uso: node singole.js primo ultimo
'use strict';
const { simula, misura } = require('./corto.js');
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const semi = Array.from({ length: ultimo - primo + 1 }, (_, i) => primo + i);
const base = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70 };
const v2 = { ...base, singole: 2, ...(process.argv[4] ? JSON.parse(process.argv[4]) : {}) };
const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
const pc = (x) => (100 * x).toFixed(1) + '%';
const med = (a) => { const b = [...a].sort((x, y) => x - y); return b[Math.floor(b.length / 2)]; };
const out = (n, passa, nota) => console.log(`${n.padEnd(3)} ${passa ? 'PASSA' : 'NO   '} ${nota}`);

// ---- S1: nessuna singola senza perché ----
let viste = { porta: 0, albo: 0 }, male = 0, motivi = {};
const tutte = [];
for (const s of semi) for (const t of ['bravo', 'medio', 'scarso']) for (const p of PROFILI) tutte.push(simula(s, t, p, v2));
for (const c of tutte) for (const x of c.sing) {
  viste[x.tipo] = (viste[x.tipo] || 0) + 1;
  let m = null;
  if (!['porta', 'albo', 'fortuna', 'richiesta', 'consiglio', 'campione', 'coach'].includes(x.tipo)) m = 'tipo vecchio';
  else if (x.tipo === 'coach') { if (x.k !== x.ks + 1 || x.scontro) m = 'coach fuori regola'; } /* 14 dic: la prova consigliata dal Coach, sulla barca sopra, mai su una tappa */
  else if (x.tipo === 'campione') { if (x.k !== x.ks + 1 || x.r !== 1 || x.scontro) m = 'campione fuori regola'; } /* 14 dic: il campione chiama sulla barca sopra, da prodiere, mai su una tappa */
  else if (['richiesta', 'consiglio'].includes(x.tipo)) { if (x.k !== x.ks - 1 || x.scontro) m = 'verso il basso fuori regola'; }
  else if (x.tipo === 'fortuna' && (x.k <= x.ks || x.scontro)) m = 'fortuna non sopra o su una tappa';
  else if (x.k < x.ks) m = 'barca sotto';
  else if (x.tipo === 'porta' && x.k === x.ks) m = 'porta sulla barca della stagione';
  else if (x.tipo === 'albo' && x.ks > 0 && x.r === x.rr) m = 'albo nello stesso ruolo su Fiocco o Gennaker';
  else if (x.tipo === 'albo' && x.scontro) m = 'albo nel giorno di una tappa';
  if (m) { male++; motivi[m] = (motivi[m] || 0) + 1; }
}
out('S1', male === 0 && viste.porta > 0 && viste.albo > 0, `singole guardate: porte ${viste.porta}, albo ${viste.albo}; senza perché ${male} ${JSON.stringify(motivi)} (l'albo in Deriva è da timoniere come la stagione: lo vuole la proposta, non conta)`);

// ---- S2-S4: medio ambizioso che osa contro lo stesso che non osa ----
const primoFiocco = (c) => { const i = c.stagioni.findIndex((x) => x[0] !== '0'); return i < 0 ? 11 : i + 1; };
const finDerivaPrima = (c) => { const a = primoFiocco(c) - 1; return c.fin.filter((f) => f.k === 0 && f.anno < a).length; };
const PS2 = process.env.S2_PROFILO || 'ambizioso'; /* dichiarato il 13 dic: l'ambizioso rifiuta le porte da prodiere (70%), si misura anche con l'audace */
const osa = semi.map((s) => simula(s, 'medio', PS2, { ...v2, osa: 1 }));
const noOsa = semi.map((s) => simula(s, 'medio', PS2, { ...v2, osa: 0 }));
const aO = med(osa.map(primoFiocco)), aN = med(noOsa.map(primoFiocco));
out('S2', aN - aO >= 1, `medio ${PS2}, anno della prima stagione sopra la Deriva (mediana; 11 = mai): osa ${aO}, non osa ${aN}; salgono entro 10 anni ${pc(osa.filter((c) => primoFiocco(c) <= 10).length / semi.length)} contro ${pc(noOsa.filter((c) => primoFiocco(c) <= 10).length / semi.length)}`);
const fO = osa.reduce((s, c) => s + finDerivaPrima(c), 0) / semi.length, fN = noOsa.reduce((s, c) => s + finDerivaPrima(c), 0) / semi.length;
out('S3', fO < fN, `finali sulla Deriva prima di salire, media: osa ${fO.toFixed(2)}, non osa ${fN.toFixed(2)}`);
const azzardi = osa.flatMap((c) => c.sing.filter((x) => x.tipo === 'porta' && x.scontro));
const persi = azzardi.filter((x) => x.pos > 2).length, persiPremio = azzardi.filter((x) => x.pos > (v2.porta_premio || 2)).length;
out('S4', azzardi.length > 0 && persi / azzardi.length >= 0.4, `porte prese nel giorno di una tappa: ${azzardi.length}, finite oltre il 2° posto ${pc(persi / azzardi.length)} (informazione: senza il premio, oltre il ${v2.porta_premio || 2}° posto, ${pc(persiPremio / azzardi.length)})`);

// ---- S5: l'altro ruolo arriva ----
const bm = tutte.filter((c) => c.tipo !== 'scarso');
const dueRuoli = bm.filter((c) => [1, 2].some((k) => c.reg[k][0] > 0 && c.reg[k][1] > 0)).length / bm.length;
out('S5', dueRuoli >= 0.5, `bravi e medi con regate da timoniere e da prodiere sulla stessa barca (Fiocco o Gennaker): ${pc(dueRuoli)}; trofei vinti per carriera ${(bm.reduce((s, c) => s + c.trofei, 0) / bm.length).toFixed(2)}`);

// ---- S6: l'anno resta corto, i K non peggiorano ----
const sa = tutte.reduce((s, c) => s + c.singole, 0) / tutte.length / 10;
const K0 = misura(semi, base).C, K2 = misura(semi, v2).C;
const persi6 = Object.keys(K0).filter((k) => K0[k].passa && !K2[k].passa);
out('S6', sa >= 0.5 && sa <= 1.5 && persi6.length === 0, `singole all'anno ${sa.toFixed(2)}; K che passavano e non passano più: ${persi6.length ? persi6.join(', ') : 'nessuno'}`);
for (const k of Object.keys(K0)) console.log(`    ${k.padEnd(3)} prima ${K0[k].passa ? '+' : '-'} ${K0[k].nota}\n        dopo  ${K2[k].passa ? '+' : '-'} ${K2[k].nota}`);
