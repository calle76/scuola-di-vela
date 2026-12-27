'use strict';
// Simulazione d'insieme: 3 carriere da 4 stagioni, 25 storie coi loro effetti (docs/DIALOGHI-CARRIERA.md). 27 dic 2026.
// Uso: node simula.js primo ultimo [json]   Criteri in ESITO.md, scritti prima dei risultati. Tutte le probabilita' sono ipotesi di Claude.
const CFG = { cresc: 5, pStoria: 0.6, pScop: 0.25, facile: 38, nuove: 1, scarsa: 1, socio: 34, pDne: 0.35, ...JSON.parse(process.argv[4] || '{}') };
function rng(...p) { let h = 2166136261; for (const x of p) { h ^= x + 0x9e3779b9; h = Math.imul(h, 16777619); h ^= h >>> 13; } let a = h;
  const r = () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  r.g = (m, s) => m + s * Math.sqrt(-2 * Math.log(r() || 1e-9)) * Math.cos(2 * Math.PI * r());
  r.mix = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }; return r; }
const NOMI = { 1: 'rivale compagno', 2: 'rivale ritrovato', 3: 'contatti', 4: 'ultimo anno rivale', 5: 'favore al circolo', 6: 'barca vecchia', 7: 'giovane', 8: 'ritorno a casa', 9: 'squadra chiude', 10: 'squadra lasciata', 11: 'sicura o aspetto', 12: 'un giorno a prua', 13: 'compagno al timone', 14: 'vecchio compagno', 15: 'per un punto', 16: 'titolo da difendere', 17: 'stagione nera', 18: 'regata inattesa', 19: 'sponsor presto', 20: 'chi ha il tuo titolo', 21: 'fallo per me', 22: 'beneficenza', 23: 'provino', 24: 'barca da provare', 25: 'litigio', 26: 'barca in prestito', 27: 'promessa pubblica', 28: 'favore sporco', 29: 'sponsor alla fiera', 30: 'matrimonio', 31: 'doppio o niente' };
const COSTA = [4, 5, 12, 13, 21, 23, 29, 30]; // fanno saltare una regata
const RARE = [9, 17, 8, 19, 25];
function gara(b, r) { return b.map((x, i) => [x + r.g(0, 8), i]).sort((a, c) => c[0] - a[0]).map((x) => x[1]); } // ordine d'arrivo

function persona(seme, talento, prof, acc) {
  const r = rng(seme, talento, prof.length * 7 + prof.charCodeAt(0), acc.charCodeAt(0));
  const accetta = (costa) => acc === 'si' ? true : acc === 'no' ? false : acc === 'misto' ? r() < 0.5 : !costa; // 'gratis': accetta solo se non costa
  const E = [0, 0, 0], tit = new Set(), alta = [99, 99, 99], visto = new Set(), sh = [0, 0, 0];
  const brav = (k) => { let e = E[k]; for (let j = 0; j < 3; j++) if (j !== k) e += 0.5 * E[j]; return talento + 15 * (1 - Math.exp(-e / 12)); };
  const nuovo = (k) => ({ b: r.g(44 + sh[k], 9), n: 0 });
  const W = [0, 1, 2].map((k) => Array.from({ length: 17 }, () => nuovo(k)));
  let affid = 100, credito = 0, f21 = false, exComp = false, perso = -1; const out = [];
  for (let c = 0; c < 3; c++) {
    let top = 0; if (c) for (let k = 1; k < 3; k++) if (alta[k] <= 9) top = k;
    let off = []; for (let k = 0; k <= top; k++) off.push({ k, r: k ? +(r() < 0.5) : 0 });
    let pk = -1, pr = 0, cambioDa = -9, prevPos = 0, firma = false; const C = { top, sts: [], st: [], titC: 0 };
    for (let y = 0; y < 4; y++) {
      if (y > 0 && pk === 0 && CFG.scarsa && new Set(off.map((x) => x.k + '/' + x.r)).size < 2) off.push({ k: 1, r: 1, debole: true }); // sei scarso, offerte scarse (Ale): prodiere con un timoniere fra gli ultimi
      const manca = off.filter((o) => !tit.has(o.k) && !o.debole), /* chi insegue i titoli non prende la squadra debole */ max = (L) => L.reduce((a, b) => (b.k > a.k ? b : a));
      const vuole = off.find((o) => o.vuole);
      const o = vuole || (prof === 'caso' ? off[Math.floor(r() * off.length)] : prof === 'sale' ? max(off) : max(manca.length ? manca : off));
      const { k, r: ruolo } = o, F = W[k], mio = o.debole ? (brav(k) + CFG.socio + sh[k]) / 2 : null;
      if (pk >= 0 && (pk !== k || pr !== ruolo)) cambioDa = y;
      // ---- storia di stagione (regata extra)
      let sst = 0, salta = false, exPos = 0, libere = 0, molla = false, segno = 0, comp = false;
      const vecchio = F.some((x) => x.n >= 2);
      const el = []; if (k === 0) { if (vecchio) el.push(4); el.push(12); } else { el.push(5, 23); if (ruolo === 0) el.push(13); }
      if (!f21 && r() < 0.15) el.push(21);
      if (CFG.nuove) { el.push(26, 27, 28); if (k === 2) el.push(29); if (k > 0) el.push(30); if (k < 2) el.push(31); }
      const prop = r() < CFG.pStoria; let semplice = false;
      if (prop) { const nu = el.filter((i) => !visto.has(i)); if (nu.length) sst = nu.includes(21) ? 21 : nu[Math.floor(r() * nu.length)]; else if (k < 2) semplice = true; }
      let rip = 0;
      if (sst) { if (visto.has(sst)) rip++; visto.add(sst); C.st.push(sst); if (sst === 21) f21 = true; }
      let ok = false; if (sst && !COSTA.includes(sst)) ok = accetta(sst === 28 || sst === 27);
      if ((sst && COSTA.includes(sst)) || semplice) { salta = accetta(true); if (salta && sst !== 29 && sst !== 30) { const riv = Array.from({ length: 5 }, () => r.g(sst === 21 ? CFG.facile : 44 + (k < 2 ? sh[k + 1] : sh[k]), 9)); exPos = gara([brav(sst === 21 || sst === 4 || sst === 5 ? 0 : k), ...riv], r).indexOf(0) + 1; } }
      // ---- stagione
      const P = Array.from({ length: 18 }, () => []); let perso1 = 0;
      for (let t = 0; t < 3; t++) { const ord = r.mix([...Array(18).keys()]); for (let g = 0; g < 2; g++) for (let q = 0; q < 3; q++) { const G = ord.slice(q * 6, q * 6 + 6); gara(G.map((i) => (i ? F[i - 1].b : mio === null ? brav(k) : mio)), r).forEach((j, p) => { if (!G[j] && salta && t === 1 && g === 0) { perso1 = p + 1; P[0].push(7); } else P[G[j]].push(p + 1); }); } }
      let dne = false, colpo = 0;
      if (sst === 26 && !ok) { const j = 1 + Math.floor(r() * 17); P[j][2] = 7; P[j][3] = 7; }
      if (sst === 28 && ok) { dne = r() < CFG.pDne; }
      if (sst === 31 && ok) colpo = P[0][2] <= 2 ? 1 : -1;
      const cl = (mio) => { const T = P.map((a, i) => { const v = i ? a : mio; return [(!i && dne ? 7 + v.slice(0, 5).reduce((x, z) => x + z, 0) - Math.max(...v.slice(0, 5)) : v.reduce((x, z) => x + z, 0) - Math.max(...v)) + 0.001 * i, i]; }).sort((a, b) => a[0] - b[0]); return T.map((x) => x[1]); };
      const L = cl(P[0]), pos = L.indexOf(0) + 1; let costaFin = 0;
      if (salta) { const alt = P[0].slice(); alt[alt.indexOf(7)] = perso1; costaFin = +(pos > 6 && cl(alt).indexOf(0) < 6); }
      let fin = 0, vinc = 0; { const Q = L.slice(0, 6), z = Q.map(() => 0); for (let g = 0; g < 3; g++) gara(Q.map((i) => (i ? F[i - 1].b : mio === null ? brav(k) : mio)), r).forEach((j, p) => { z[j] += p + 1; }); const R = z.map((v, j) => [v + r() * 0.01, Q[j]]).sort((a, b) => a[0] - b[0]).map((x) => x[1]); vinc = R[0]; fin = R.indexOf(0) + 1; }
      const nReg = 6 - (salta ? 1 : 0) + (salta ? 1 : 0) + (fin ? 3 : 0); E[k] += nReg; if (salta && k < 2 && sst !== 21) E[k + 1] += 1;
      if (fin === 1) { tit.add(k); C.titC++; if (perso === k) perso = -1; } else if (tit.has(k) && r() < 1) perso = k;
      alta[k] = Math.min(alta[k], pos); F.forEach((x) => { x.n++; });
      const contatti = [0, 1, 2, 3, 4, 5].filter(() => r() < 0.12).length; // ipotesi: 0,12 a regata
      affid = Math.min(100, affid + 10);
      const S = { c, y, k, r: ruolo, pos, fin, salta, exPos, costaFin, sst, inv: 0, nReg, libere: 0, offN: off.length, offD: new Set(off.map((x) => x.k + '/' + x.r)).size, f21v: sst === 21 && salta ? +(exPos === 1) : -1 };
      S.debole = !!o.debole; S.ok = ok; S.dne = dne; C.sts.push(S);
      // ---- effetti della storia di stagione
      off = [{ k: 0, r: 0 }]; let posto = pos <= 15, su = fin === 1 ? 0.9 : fin ? 0.7 : pos <= 9 ? 0.35 : 0.1; const altro = () => +(r() < 0.5);
      if (salta && sst === 5) credito = 1;
      if (salta && (sst === 12 || semplice)) { if (exPos <= 2) su = 1; else if (exPos <= 4) su += 0.3; }
      if (salta && sst === 23) { if (r() < CFG.pScop) posto = false; else if (exPos <= 2) off.push({ k, r: ruolo }, k < 2 ? { k: k + 1, r: altro() } : { k, r: 1 - ruolo }); }
      if (!salta && sst === 13 && r() < 0.3) exComp = true;
      if (sst === 26 && ok && r() < 0.3) credito = 1;
      if (sst === 27 && ok) { if (fin === 1) su = 1; else { su *= 0.5; if (r() < 0.2) posto = false; } }
      if (sst === 28 && ok) { if (dne) { posto = false; affid = Math.max(0, affid - 35); } else off.push({ k: Math.min(2, k + (r() < 0.5 ? 1 : 0)), r: k ? altro() : 0 }); }
      if (sst === 30 && !salta && r() < 0.3) exComp = true;
      if (colpo === 1) su += 0.3; else if (colpo === -1) su = Math.max(0, su - 0.15);
      if (firma && !fin) posto = false; firma = false;
      const fiera = sst === 29 && salta;
      if (y < 3) { // ---- inverno
        const sfiga = k > 0 && r() < 0.07, giu = pk > k, e = [];
        if (y >= 1 && pk === k && k < 2) e.push(1); if (c && r() < 0.5) e.push(2); if (contatti) e.push(3); if (k <= 1 && pos >= 7) e.push(6); if (fin) e.push(7);
        if (giu) e.push(8); if (sfiga) e.push(9); if (y >= 1 && y - cambioDa <= 1 && k > 0) e.push(10); if (pos <= 9) e.push(11); if (c && k > 0 && exComp) e.push(14);
        if (fin === 2 || fin === 3) e.push(15); if (fin === 1) e.push(16); if (pos >= 13) e.push(17); if (salta && exPos && exPos <= 2) e.push(18); if (k === 2 && !fin) e.push(19);
        if (c && perso >= 0) e.push(20); if (!salta) e.push(22); if (k < 2 && pos <= 9) e.push(24); if (k > 0 && (pos > 9 || fin >= 4)) e.push(25);
        const nu = e.filter((i) => !visto.has(i)), ra = nu.filter((i) => RARE.includes(i)); let w = 0;
        if (nu.length) w = ra.length ? ra[Math.floor(r() * ra.length)] : nu[Math.floor(r() * nu.length)]; else if (e.length) { w = e[Math.floor(r() * e.length)]; rip++; }
        if (w) { visto.add(w); C.st.push(w); S.inv = w; }
        if (sfiga) posto = false; if (fiera) posto = true;
        const si = w ? accetta(false) : false;
        if (w === 1 && si) off.push({ k: k + 1, r: altro() }); if (w === 7 && si) { F[Math.floor(r() * 17)] = { b: r.g(47 + sh[k], 6), n: 0 }; S.libere++; }
        if (w === 10 && si) off.push({ k, r: altro() }); if (w === 6 && si) posto = true;
        if (w === 11 && !si) { posto = false; if (r() < 0.5) su = 1; } if (w === 18 && si && k < 2) su = 1; if (w === 19) { if (si) { posto = true; firma = true; } else posto = false; }
        if (w === 24) { if (si) { S.libere++; const riv = Array.from({ length: 5 }, () => r.g(44 + sh[k + 1], 9)), ep = gara([brav(k + 1), ...riv], r).indexOf(0) + 1; E[k + 1] += 1; if (ep <= 2) su = 1; else if (ep <= 4) su += 0.3; } else if (r() < 0.3) F.sort((a, b) => b.b - a.b).shift(), F.push(nuovo(k)); }
        if (w === 22 && si) S.libere++; if (w === 25) { exComp = !si || exComp; if (!si) posto = posto && r() < 0.6; } if (w === 20 && si && perso >= 0) off.push({ k: perso, r: perso ? altro() : 0 });
        if (affid >= 70) { if (k > 0 && posto) off.push({ k, r: r() < 0.7 ? ruolo : 1 - ruolo }); if (k === 2 && r() < 0.6) off.push({ k: 1, r: altro() }); if (k < 2 && r() < su) off.push({ k: k + 1, r: altro() }); if (k > 0 && !posto && credito) { off.push({ k: Math.min(k, 1), r: 0 }); credito = 0; } }
      }
      // ---- il mondo
      for (let j = 0; j < 3; j++) for (let z = 0; z < 2; z++) W[j][Math.floor(r() * 17)] = nuovo(j);
      S.rip = rip; pk = k; pr = ruolo; prevPos = pos;
    }
    const cr = CFG.cresc * C.titC; for (let j = 0; j < 3; j++) { sh[j] += cr; W[j].forEach((x) => { x.b += cr; }); }
    C.tit = tit.size; C.rip = C.sts.reduce((a, s) => a + s.rip, 0); C.perc = C.sts.map((s) => s.k + '/' + s.r).join(' '); out.push(C);
  }
  return out;
}
const [a, b] = [+process.argv[2], +process.argv[3]], pc = (x, n) => (n ? (100 * x / n).toFixed(0) : '-') + '%', som = (L, f) => L.reduce((x, y) => x + f(y), 0);
console.log(`semi ${a}-${b} ${JSON.stringify(CFG)}`); const RIS = {};
for (const [nt, t] of [['bravo', 50], ['medio', 40]]) for (const pr of ['obiettivo', 'sale', 'caso']) for (const ac of ['si', 'no', 'misto', 'gratis']) { const L = []; for (let s = a; s <= b; s++) L.push(persona(s, t, pr, ac)); RIS[nt + ' ' + pr + ' ' + ac] = L; }
const sel = (re) => Object.entries(RIS).filter(([k]) => re.test(k)).flatMap(([, v]) => v), st = (L) => L.flat().flatMap((c) => c.sts);
for (const nt of ['bravo', 'medio']) { const T = sel(new RegExp('^' + nt)), M = sel(new RegExp('^' + nt + '.*(si|misto|gratis)$')), A = st(T);
  console.log(`\n== ${nt}`);
  console.log('G1 gia viste per carriera:', [0, 1, 2].map((c) => pc(som(T, (x) => x[c].rip), som(T, (x) => x[c].st.length))).join(' '), '| storie per carriera', [0, 1, 2].map((c) => (som(T, (x) => x[c].st.length) / T.length).toFixed(1)).join(' '));
  console.log('G1b stagioni senza proposta in corsa', [0, 1, 2].map((c) => pc(st(T.map((x) => x[c])).filter((s) => !s.sst).length, st(T.map((x) => x[c])).length)).join(' '), '| inverni senza storia', pc(A.filter((s) => s.y < 3 && !s.inv).length, A.filter((s) => s.y < 3).length));
  const n = {}; T.forEach((x) => new Set(x.flatMap((c) => c.st)).forEach((i) => { n[i] = (n[i] || 0) + 1; })); console.log('G2 uscite in 3 carriere:', Object.keys(NOMI).map((i) => `${i} ${NOMI[i]} ${pc(n[i] || 0, T.length)}`).join('; '));
  for (const ac of ['si', 'gratis', 'no']) { const X = sel(new RegExp('^' + nt + '.* ' + ac + '$')), Z = st(X); console.log(`G3 risponde ${ac}: stagioni in finale ${pc(Z.filter((s) => s.fin).length, Z.length)}, titoli a carriera ${(som(X.flat(), (c) => c.titC) / X.length / 3).toFixed(2)}, stagioni Gennaker ${pc(Z.filter((s) => s.k === 2).length, Z.length)}, 3 titoli alla fine ${pc(X.filter((x) => x[2].tit === 3).length, X.length)}`); }
  const Q = A.filter((s) => s.salta); console.log('G4 la regata saltata costa la finale', pc(Q.filter((s) => s.costaFin).length, Q.length), `(${Q.length}); G5 regatina del Maestro vinta`, pc(A.filter((s) => s.f21v === 1).length, A.filter((s) => s.f21v >= 0).length), `(${A.filter((s) => s.f21v >= 0).length})`);
  { const V = { si: [], no: [] }; for (const x of sel(new RegExp('^' + nt + '.* misto$'))) for (const c of x) c.sts.forEach((s, i) => { if (s.sst === 28) V[s.ok ? 'si' : 'no'].push([s, c.sts[i + 1]]); }); // risposta a caso: confronto pulito
    for (const q of ['si', 'no']) { const N = V[q].filter((v) => v[1]); console.log(`G11 favore sporco ${q}: scoperto ${pc(V[q].filter((v) => v[0].dne).length, V[q].length)}, finale quest'anno ${pc(V[q].filter((v) => v[0].fin).length, V[q].length)}, l'anno dopo barca sopra ${pc(N.filter((v) => v[1].k > v[0].k).length, N.length)}, finale ${pc(N.filter((v) => v[1].fin).length, N.length)}, offerte diverse ${(som(N, (v) => v[1].offD) / N.length).toFixed(2)} (${V[q].length})`); } }
  const O = sel(new RegExp('^' + nt + ' obiettivo')); console.log('G6 percorsi tutti diversi', ['obiettivo', 'sale', 'caso'].map((p) => { const X = sel(new RegExp('^' + nt + ' ' + p)); return p + ' ' + pc(X.filter((x) => new Set(x.map((c) => c.perc)).size === 3).length, X.length); }).join(', '));
  console.log('G7 chi insegue i titoli li ha tutti e 3 dopo 1/2/3:', [0, 1, 2].map((c) => pc(O.filter((x) => x[c].tit === 3).length, O.length)).join(' '), '| finale per carriera (stagioni)', [0, 1, 2].map((c) => pc(st(O.map((x) => x[c])).filter((s) => s.fin).length, st(O.map((x) => x[c])).length)).join(' '));
  { const D = A.filter((s) => s.debole); console.log('G12 stagioni con la squadra debole', pc(D.length, A.length), '| in finale', pc(D.filter((s) => s.fin).length, D.length), '| ultimi 6', pc(D.filter((s) => s.pos >= 13).length, D.length), '| Gennaker, tutte le stagioni', pc(A.filter((s) => s.k === 2).length, A.length)); }
  const H = sel(new RegExp('^' + nt + ' (obiettivo|sale)')); console.log('G8 terza carriera dal Gennaker, chi punta in alto', pc(H.filter((x) => x[2].sts[0].k === 2).length, H.length));
  const I = A.filter((s) => s.y > 0); console.log('G9 inverni con almeno 2 offerte diverse', pc(I.filter((s) => s.offD >= 2).length, I.length), '| regate a carriera: mediana', T.flat().map((c) => som(c.sts, (s) => s.nReg + s.libere)).sort((x, y) => x - y)[Math.floor(T.length * 1.5)], 'massimo a stagione', A.reduce((m, s) => Math.max(m, s.nReg + s.libere), 0)); }
