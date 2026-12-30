'use strict';
/* Cose fisse e posti vuoti (idea di Ale, 30 dicembre 2026): quante storie servono perche' una carriera da quattro stagioni non si svuoti, se una storia usata non torna piu'. Uso: node posti.js primo ultimo
   Un posto per tappa e uno d'inverno. Ordine: il campo se il vento gira, poi una conseguenza che aspetta, poi forse una storia nuova dalla lista, se no vuoto.
   IPOTESI di Claude: una storia puo' uscire (le condizioni ci sono) 6 volte su 10; una storia su due porta piu' avanti una cosa da fare; ai migliori ci vai 3 stagioni su 10 (misurato nel gioco: 29 su 98). Niente barche, niente Coach */
const [a, b] = process.argv.slice(2).map(Number), PUO = 0.6, SEG = 0.5, GIRA = 0.25, MIG = 0.3;
function rng(s){ let h = Math.imul(s ^ 0x9e3779b9, 16777619); return () => { h = (h + 0x6D2B79F5) | 0; let t = Math.imul(h ^ (h >>> 15), 1 | h); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function carriera(seme, nT, nI, p){ const r = rng(seme), st = []; let T = nT, I = nI, att = [], q = 0;
  const esce = n => { for (let i = 0; i < n; i++) if (r() < PUO) return true; return false; };
  for (let y = 0; y < 4; y++){ const o = { campo: 0, seg: 0, nuove: 0, vuoti: 0, mig: r() < MIG ? 1 : 0 }; st.push(o);
    for (let m = 0; m < 5; m++, q++){ const inv = m === 4;
      if (!inv && r() < GIRA){ o.campo++; continue; }
      const k = att.findIndex(x => x <= q); if (k >= 0){ att.splice(k, 1); o.seg++; continue; }
      if (r() < p && esce(inv ? I : T)){ if (inv) I--; else T--; o.nuove++; if (r() < SEG) att.push(q + 1 + Math.floor(r() * 5)); continue; }
      o.vuoti++; } }
  return st; }
const n = b - a + 1; console.log(`semi ${a}-${b}, ${n} carriere per riga; storie = di tappa + d'inverno`);
for (const [nT, nI, nome] of [[2, 1, 'oggi'], [5, 1, '+3'], [8, 3, '+8'], [12, 4, '+13']]) for (const p of [0.5, 0.65, 0.8]){ const C = []; for (let s = a; s <= b; s++) C.push(carriera(s, nT, nI, p));
  const S = C.flat(), sc = o => o.campo + o.seg + o.nuove + o.mig, m = f => (S.reduce((x, o) => x + f(o), 0) / S.length).toFixed(2), pc = L => (100 * L.filter(o => !(o.seg + o.nuove)).length / L.length).toFixed(0) + '%';
  console.log(`${nome.padEnd(5)} ${nT}+${nI} p=${p}: scelte a stagione ${m(sc)} (campo ${m(o => o.campo)}, storie nuove ${m(o => o.nuove)}, conseguenze ${m(o => o.seg)}); posti vuoti ${m(o => o.vuoti)} su 5; senza storie ne' conseguenze, stagione 1-4: ${[0, 1, 2, 3].map(y => pc(C.map(c => c[y]))).join(' ')}; senza niente ${(100 * S.filter(o => !sc(o)).length / S.length).toFixed(0)}%`); }
