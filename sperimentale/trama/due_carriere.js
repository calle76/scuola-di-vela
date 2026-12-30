'use strict';
/* Domanda di Ale (30 dicembre 2026): bastano due carriere da quattro stagioni? Titoli sulle tre barche, storie nuove a carriera, stagioni senza storie, quante schede restano mai viste. Uso: node due_carriere.js primo ultimo
   Fisse, da non contare come storie: Coach, campo, sfida, regata dei migliori (tornano sempre). Tutto nel simulatore senza barche (carriere.js) */
const { persona, S, TAL } = require('./carriere.js'), [a, b] = process.argv.slice(2).map(Number), F = ['coach', 'campo', 'sfida', 'mig'], pc = (n, d) => (100 * n / d).toFixed(0) + '%';
const m = L => (L.reduce((x, y) => x + y, 0) / L.length).toFixed(1), tutte = Object.keys(S).filter(i => !F.includes(i));
console.log(`semi ${a}-${b}, risposte a caso; schede che non sono fisse: ${tutte.length}`);
for (const t of Object.keys(TAL)){ const P = []; for (let s = a; s <= b; s++) P.push(persona(s, t, 'caso').log); const n = P.length;
  console.log(`== ${t}, ${n} persone`);
  for (const q of [1, 2, 3]){ const T = P.map(l => new Set(l.filter(e => e.tipo === 'stagione' && e.c < q && e.fin === 1).map(e => e.k)).size), B = P.map(l => new Set(l.filter(e => e.tipo === 'stagione' && e.c < q).map(e => e.k)).size);
    console.log(`  ${q} carrier${q > 1 ? 'e' : 'a'}: tutti e tre i titoli ${pc(T.filter(x => x === 3).length, n)}, almeno due ${pc(T.filter(x => x > 1).length, n)}, almeno uno ${pc(T.filter(x => x).length, n)}; ha corso su tutte e tre le barche ${pc(B.filter(x => x === 3).length, n)}; storie diverse viste ${m(P.map(l => new Set(l.filter(e => e.tipo === 'prop' && e.c < q && !F.includes(e.id)).map(e => e.id)).size))}`); }
  for (const c of [0, 1, 2]){ const st = P.map(l => [0, 1, 2, 3].map(y => l.filter(e => e.tipo === 'prop' && e.c === c && e.y === y && !F.includes(e.id)).length)).flat(), sg = P.map(l => l.filter(e => e.tipo === 'seguito' && e.c === c).length);
    console.log(`  carriera ${c + 1}: storie ${(4 * st.reduce((x, y) => x + y, 0) / st.length).toFixed(1)}, stagioni senza storie ${pc(st.filter(x => !x).length, st.length)}, seguiti arrivati ${m(sg)}`); } }
