'use strict';
/* Tre carriere da quattro stagioni con le regole di docs/TRAMA.md, senza barche. Criteri scritti prima in README.md; le scelte stanno in js/avvenimenti.js, lo stesso elenco del gioco e della mappa.
   Uso: node carriere.js primo ultimo ['{"pAvv":0.4}']   oppure   node carriere.js --racconta seme scarso|medio|forte si|no|caso ['{...}'] */
const { SCHEDE: S, EFFETTI, CONDIZIONI, giro } = require('./elenco.js'), A = process.argv.slice(2), RAC = A[0] === '--racconta';
/* pCoach, pAvv: probabilita' che in un momento arrivi il Coach o un avvenimento; pausa: dopo un avvenimento, probabilita' che il momento dopo sia vuoto; tace: 1 = un seguito su chi non c'e' piu' non si dice;
   resta: 1 = chi ha un seguito in sospeso con te non smette; aspetta: 1 = il seguito di chi corre altrove arriva quando lo rincontri; torna: probabilita' che una storia gia' vista in una carriera prima possa tornare, 0 per decisione di Ale (Coach, campo, sfida e regata dei migliori sempre);
   tace, resta e aspetta sono la regola 11 di docs/TRAMA.md (Ale, 29 dicembre): sempre accese, 0 solo per rifare il confronto di prima; solo: 1 = soltanto quello che nel gioco c'e' gia' */
const CFG = { pCoach: 0.2, pAvv: 0.5, pausa: 0.35, tace: 1, resta: 1, aspetta: 1, torna: 0, solo: 0, ...JSON.parse(A[RAC ? 4 : 2] || '{}') };
const BARCHE = ['Deriva', 'Fiocco', 'Gennaker'], CIRC = ['Faro Vecchio', 'Molo Lungo', 'Punta Serena', 'Secca', 'Due Gabbiani', 'Cala Bigia'], TAL = { scarso: 32, medio: 42, forte: 54 };
const INIZ = 'ABCDEFGILMNOPRSTV', COGN = 'Alberti Bruni Conti Donati Esposito Ferri Galli Leoni Marini Neri Orlandi Pini Riva Sala Testa Valle Zanetti Costa Longo Rossetti'.split(' '); /* inventati; 340 diversi prima di ripetersi */
function rng(...p) { let h = 2166136261; for (const x of p) { h ^= x + 0x9e3779b9; h = Math.imul(h, 16777619); h ^= h >>> 13; } let a = h;
  const r = () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  r.g = (m, s) => m + s * Math.sqrt(-2 * Math.log(r() || 1e-9)) * Math.cos(2 * Math.PI * r()); r.uno = L => L[Math.floor(r() * L.length)]; return r; }

function persona(seme, tipo, modo) {
  const r = rng(seme, TAL[tipo]), risp = rng(seme, 77, TAL[tipo]), log = [], attesa = [], viste = {}, carriere = [], titoli = new Set(), E = [0, 0, 0];
  let ultPar = '', parAnno = -1, idn = 0, affid = 100, alta = 0, anno = 0;
  const nuovo = (k, circ) => ({ id: ++idn, nome: INIZ[idn % 17] + '. ' + COGN[idn % 20], k, circ, f: r.g(44, 8), n: 0 });
  /* 23 rivali per barca: tre del tuo circolo, quattro per ciascuno degli altri cinque */
  const W = [0, 1, 2].map(k => Array.from({ length: 23 }, (_, i) => nuovo(k, i < 3 ? 0 : 1 + (i - 3) % 5)));
  const x = { r, k: 0, circ: 0, fid: 0, comp: null, rancore: -1, credito: 0, get flotta() { return W[x.k]; }, qui: p => W[x.k].includes(p),
    sposta(p, k) { const i = W[p.k].indexOf(p); if (i < 0) return; W[p.k][i] = nuovo(p.k, p.circ); p.k = k; W[k][Math.floor(r() * 23)] = p; },
    perdi(n) { if (x.comp !== n) return; x.comp = nuovo(x.k, -1); n.k = x.k; n.circ = 1 + Math.floor(r() * 5); W[x.k][Math.floor(r() * 23)] = n; } };
  const sospesa = p => attesa.some(e => e.chi === p);
  const cerca = p => p === x.comp ? 'con te' : W[x.k].includes(p) ? 'qui' : W[p.k].includes(p) ? 'altrove' : 'ha smesso';
  function consegna(e) { /* un seguito arriva: chi c'entra dev'esserci ancora. «E' salito» si puo' dire anche di chi corre altrove */
    const dove = !e.chi ? '' : e.comp && e.chi !== x.comp ? 'non siete più insieme' : cerca(e.chi), male = dove === 'ha smesso' || dove === 'non siete più insieme' || dove === 'altrove' && !/salito/.test(e.testo), fuori = e.casa && x.circ !== e.da.circ;
    if ((male || fuori) && CFG.tace) { log.push({ c: x.c, y: x.y, tipo: 'taciuto', da: e.da, dopo: anno - e.da.anno }); return; }
    x.da = e.da.k; x.daCirc = e.da.circ; if (e.fa) e.fa(); e.da.segni.push(e.bene); log.push({ c: x.c, y: x.y, tappa: x.tappa, tipo: 'seguito', da: e.da, bene: e.bene, fa: e.nf, v: e.v, chi: e.chi && e.chi.id, m: x.m, testo: e.chi ? e.testo.replace('@', e.chi.nome) : e.testo, male: male ? dove : fuori ? 'altro circolo' : '', dopo: anno - e.da.anno, salto: x.c - e.da.c }); }
  for (let c = 0; c < 3; c++) {
    let ultInv = '';  const C = { sts: [], ids: new Set() }, inCarr = {}, blocco = new Set(Object.keys(S).filter(id => viste[id] && !['campo', 'sfida'].includes(id) && !S[id].gruppo && r() >= CFG.torna)); carriere.push(C); let k = c ? Math.max(1, alta - (affid < 60 ? 1 : 0)) : 0; /* dalla seconda carriera la Deriva si salta (Ale) */
    x.circ = 0; x.comp = k ? nuovo(k, -1) : null; if (c) W.forEach(F => F.forEach(p => { p.n = 0; p.f += r.g(1.5, 3); })); /* i rivali crescono fra una carriera e l'altra */
    for (let y = 0; y < 4; y++, anno++) {
      Object.assign(x, { c, y, k, tappa: 0, contatti: [], media: 12, pos: 12, su: 0, posto: null, bonus: 0, salta: 0, sq: 0, exPos: 0, fuoriMig: 0, pend: {}, ultimo: 99, imparato: 0, sale: 0, invito: -1, rinnovo: 0, nuovoComp: null, fin: 0, ora: null });
      x.m = 0; const subito = [], fatte = new Set(), aFine = []; let prop = 0, ultima = '', mio = 0; const posti = [], pts = Array(23).fill(0); let primoC = false; x.primoC = false;
      x.forza = () => TAL[tipo] + 12 * (1 - Math.exp(-(E[k] + 0.4 * (E[0] + E[1] + E[2] - E[k])) / 20)) + (x.comp ? (x.comp.f - 44) * 0.15 : 0);
      x.prova = kk => { const f = x.forza() - (kk > k ? 4 : 0); x.exPos = 1 + [0, 1, 2, 3, 4].filter(() => r.g(46, 9) > r.g(f, 8)).length; return x.exPos; };
      x.poi = (q, bene, testo, chi, fa, casa, nf, v) => { const e = { bene, testo, chi, fa, casa, nf, v, q, comp: !!chi && chi === x.comp, da: x.ora, quando: anno + (q === 0 ? 0 : q === 1 ? 1 : 1 + Math.floor(r() * 6)) }; e.da.seguiti++; (q ? attesa : subito).push(e); };
      const svuota = () => subito.splice(0).forEach(consegna);
      /* quello che ne viene: esce dall'elenco, coi dadi della persona */
      const manda = (o, chi, L) => { const c = chi && chi.circ; o.alt = (o.alt || []).concat(L); L = L.filter(a => !a.solo || CONDIZIONI[a.solo][1](x)); o.detti = (o.detti || []).concat(L); x.ora = o; L.forEach(a => { if (a.q !== 'zitto') x.poi(a.q, a.b, a.t, a.t.includes('@') ? chi : null, a.fa && (() => EFFETTI[a.fa][1](x, chi, a.v === 'suo' ? c : a.v)), a.casa, a.fa, a.v); }); };
      const emetti = (o, chi, chiave) => { const dopo = []; o.chiave = chiave; manda(o, chi, giro(S[o.id][chiave], x, r, CFG.solo, dopo)); if (dopo.length) aFine.push(() => { o.caso = (x.posTappa <= 10 ? 'a' : 'b') + (x.netta ? 1 : 0); manda(o, chi, giro(dopo, x, r, CFG.solo)); }); }; /* i tiri di fine tappa aspettano la classifica, come nel gioco */
      const saputo = quando => { const Z = x.pend[quando]; if (!Z) return; delete x.pend[quando]; Z.forEach(z => { emetti(z[0], z[1], S[z[0].id].prova.ok(x, z[1]) ? 'siOk' : 'siKo'); svuota(); }); };
      const proponi = (id, chi) => { const u = risp(), si = typeof modo === 'function' ? modo(id, u, log, x) : modo === 'si' || modo !== 'no' && u < 0.5, sc = S[id], o = { c, y, k, circ: x.circ, tappa: x.tappa, m: x.m, tipo: 'prop', id, chi: chi && chi.nome, chiId: chi && chi.id, si, seguiti: 0, segni: [], anno, gia: c > 0 && carriere[c - 1].ids.has(id) };
        log.push(o); x.ora = o; inCarr[id] = (inCarr[id] || 0) + 1; viste[id] = (viste[id] || 0) + 1; fatte.add(id); if (sc.gruppo) { ultPar = id; parAnno = anno; } C.ids.add(id); prop++; ultima = id === 'coach' ? 'coach' : 'avv'; const f = si ? sc.fatto : sc.fattoNo; if (f) EFFETTI[f[0]][1](x, chi, f[1]); if (si && sc.prepara) sc.prepara(x); if (!si) emetti(o, chi, 'no'); else if (!sc.prova) emetti(o, chi, 'si'); else if (sc.prova.quando) (x.pend[sc.prova.quando] = x.pend[sc.prova.quando] || []).push([o, chi]); else emetti(o, chi, sc.prova.ok(x, chi) ? 'siOk' : 'siKo'); };
      const momento = m => { /* al massimo una proposta, mai il Coach due volte di fila; fra quelle possibili, prima le meno viste */
        const puo = id => id !== 'coach' && !(CFG.solo && S[id].stato !== 'gioco') && !(S[id].nonDiFila && id === ultInv) && S[id].m === m && S[id].k.includes(k) && !fatte.has(id) && (inCarr[id] || 0) < (S[id].una || 99) && !(S[id].vita && viste[id]) && !blocco.has(id) && !(S[id].gruppo && (parAnno === anno || ultPar === id)); for (const id of Object.keys(S)) if (S[id].prima && puo(id)) { const chi = S[id].se(x); if (chi) return proponi(id, chi); } /* questa arriva appena puo', come nel gioco */
        const u = r(), pausa = ultima === 'avv' && r() < CFG.pausa; if (m !== 'i') { if (m === 't' && u < CFG.pCoach && ultima !== 'coach' && !fatte.has('coach')) return proponi('coach', true); if (u > CFG.pCoach + CFG.pAvv || pausa){ ultima = ''; return; } }
        const L = Object.keys(S).filter(puo).map(id => [id, S[id].se(x)]).filter(z => z[1] && !(S[z[0]].rara && r() > S[z[0]].rara));
        if (m === 'i') ultInv = ''; if (!L.length) { ultima = ''; return; } const min = Math.min(...L.map(z => viste[z[0]] || 0)), sc = r.uno(L.filter(z => (viste[z[0]] || 0) === min)); if (m === 'i') ultInv = sc[0]; proponi(sc[0], sc[1]); };
      for (let i = attesa.length - 1; i >= 0; i--) if (attesa[i].quando <= anno && !(CFG.aspetta && attesa[i].casa && x.circ !== attesa[i].da.circ) && !(CFG.aspetta && attesa[i].chi && !attesa[i].comp && cerca(attesa[i].chi) === 'altrove' && !/salito/.test(attesa[i].testo))) consegna(attesa.splice(i, 1)[0]);
      for (let t = 0; t < 4 && !x.sale; t++) { x.tappa = t; x.salta = 0; const prima = pts.slice(); let mioT = 0; x.mediaPrima = x.media; x.contPrima = x.contatti.length; x.davanti = p => { const i = W[k].indexOf(p); return pts[i] - prima[i] > mioT; }; x.m = 2 * t; momento('t');
        for (let g = 0; g < 2; g++) { if (g) { x.m = 2 * t + 1; momento('f'); } svuota(); const L = W[k].map((p, i) => [r.g(p.f, 9), i]); L.push([x.salta && !g ? -999 : r.g(x.forza() + x.bonus, 8), -1]); x.bonus = 0;
          L.sort((a, b) => b[0] - a[0]).forEach((z, p) => { if (z[1] < 0) { mio += p + 1; mioT += p + 1; posti.push(p + 1); } else pts[z[1]] += p + 1; }); if (r() < 0.17) x.contatti.push(r.uno(W[k]));
          x.ultimo = posti[posti.length - 1]; saputo('regata'); }
        x.media = posti.reduce((a, b) => a + b, 0) / posti.length; x.pos = 1 + pts.filter(p => p < mio).length; x.posTappa = 1 + pts.filter((p, i) => p - prima[i] < mioT).length; x.primoT = !W[k].some((p, i) => p.circ === x.circ && pts[i] - prima[i] < mioT); x.dueTappa = posti.slice(-2); saputo('tappa'); aFine.splice(0).forEach(f => f()); svuota();
        if (t === 2 && !x.sale) { primoC = x.primoC = !x.fuoriMig && !W[k].some((p, i) => p.circ === x.circ && pts[i] < mio); const m = x.m; x.m = 8; if (S.mig.se(x)) { proponi('mig', true); svuota(); } x.m = m; } } /* i migliori dopo la terza tappa, come nel gioco dalla 1.5.2 */
      if (x.sq) mio += 24; const pos = x.pos = 1 + pts.filter(p => p < mio).length; x.tappa = x.m = 8; W[k].forEach(p => { p.n++; }); E[k] += 8 + x.imparato;
      if (pos <= 6 && !x.sale) { const P = W[k].map((p, i) => [pts[i], p]).sort((a, b) => a[0] - b[0]).slice(0, 5).map(z => z[1]), q = P.map(() => 0); let m = 0;
        for (let g = 0; g < 4; g++) [...P.map((p, i) => [r.g(p.f, 9), i]), [r.g(x.forza(), 8), -1]].sort((a, b) => b[0] - a[0]).forEach((z, p) => { if (z[1] < 0) m += p; else q[z[1]] += p; }); x.fin = 1 + q.filter(v => v < m).length; E[k] += 4; if (x.fin === 1) titoli.add(k); }
      x.tappa = x.m = 9; saputo('finale');
      const st = { c, y, tipo: 'stagione', k, circ: x.circ, pos, fin: x.fin, primoC, prop: 0, sale: x.sale, fid: x.fid, ranc: x.rancore === x.circ }; log.push(st); C.sts.push(st); alta = Math.max(alta, k); affid = Math.min(100, affid + 10 - (x.sale ? 45 : 0) - (x.sq ? 30 : 0));
      if (y < 3) { const v = C.sts[C.sts.length - 2]; x.lasciata = !!v && (v.circ !== x.circ || v.k !== k); momento('i'); svuota(); } st.prop = prop;
      /* le offerte dell'inverno: posto = la barca decisa da una scelta (-1: a terra); su = probabilita' di salire */
      let kk = k; Object.assign(st, { su: x.su, posto: x.posto }); const su = (x.fin === 1 ? 0.7 : x.fin ? 0.4 : pos <= 9 ? 0.2 : 0.05) + x.su - (affid < 70 ? 0.4 : 0);
      if (x.sale) kk = Math.min(2, k + 1); else if (x.posto === -1) { if (x.credito) x.credito = 0; else kk = Math.max(0, k - 1); } else if (x.posto !== null) kk = Math.min(2, x.posto); else if (k < 2 && r() < su) kk = k + 1; else if (k === 2 && pos > 12 && x.rinnovo < 1 && r() < (x.rinnovo ? 0.8 : 0.5)) kk = 1; else if (k === 1 && pos >= 19 && r() < 0.5) kk = 0;
      if (c && !kk) kk = 1;
      if (x.invito >= 0) x.circ = x.invito; else if (x.rancore === x.circ && r() < 0.5) x.circ = (x.circ + 1) % 6;
      if (kk !== k) { const v = x.comp; if (v) { v.k = k; v.circ = 1 + Math.floor(r() * 5); W[k][Math.floor(r() * 23)] = v; } /* il compagno lasciato resta la', e corre per se' */ const n = x.nuovoComp, i = n && kk > k ? W[k].indexOf(n) : -1; if (i >= 0) { W[k][i] = nuovo(k, n.circ); n.k = kk; } x.comp = kk ? (i >= 0 ? n : nuovo(kk, -1)) : null; k = kk; }
      st.dopo = kk; W.forEach((F, j) => { for (let z = 0; z < 3; z++) { const i = Math.floor(r() * 23); if (!(CFG.resta && sospesa(F[i]))) F[i] = nuovo(j, F[i].circ); } F.forEach(p => { p.f += r.g(0, 1.5); }); }); /* ogni anno tre smettono, su ogni barca */
    }
    C.strada = C.sts.map(s => s.k + '/' + s.circ).join(' ');
  }
  return { log, carriere, titoli, attesa, fid: x.fid };
}
module.exports = { persona, S, TAL, CFG };

if (RAC) { let u = ''; for (const e of persona(+A[1], A[2], A[3] || 'caso').log) { const t = `Carriera ${e.c + 1}, stagione ${e.y + 1}`; if (t !== u) { console.log('\n' + t); u = t; } const q = e.tappa === 9 ? 'inverno: ' : e.tappa === 8 ? 'i migliori: ' : `tappa ${e.tappa + 1}: `;
  if (e.tipo === 'prop') console.log(`  ${q}? ${S[e.id].t}${e.chi ? ' (' + e.chi + ')' : ''} -> ${e.si ? 'sì' : 'no'}`); else if (e.tipo === 'seguito') console.log(`  ${q}! ${e.testo}   [«${S[e.da.id].t}»${e.dopo ? `, ${e.dopo} stagioni fa` : ''}]${e.male ? '  <-- NON TORNA: ' + e.male : ''}`);
  else if (e.tipo === 'stagione') console.log(`  = ${BARCHE[e.k]}, ${CIRC[e.circ]}: ${e.pos}° su 24${e.primoC ? ', primo del circolo' : ''}${e.fin ? ', in finale ' + e.fin + '°' : ''}`); } }
else if (require.main === module) {
  const a = +A[0], b = +A[1], pc = (n, d) => d ? Math.round(100 * n / d) + '%' : '-', med = L => L.slice().sort((p, q) => p - q)[Math.floor(L.length / 2)], casi = [], ev = (P, t) => P.flatMap(p => p.log.filter(e => e.tipo === t)); console.log(`semi ${a}-${b} ${JSON.stringify(CFG)}`);
  for (const t of Object.keys(TAL)) { const M = {}; for (const m of ['si', 'no', 'caso']) { M[m] = []; for (let s = a; s <= b; s++) M[m].push(persona(s, t, m)); } casi.push(...M.caso);
    const n = M.caso.length, st = ev(M.caso, 'stagione'), pr = ev(M.caso, 'prop'), sg = ev(M.caso, 'seguito'), ter = pr.filter(e => e.c === 2), fisse = ['coach', 'campo', 'sfida'], tit = m => (M[m].reduce((q, p) => q + p.titoli.size, 0) / n).toFixed(2);
    console.log(`\n== ${t}: ${n} persone; stagioni su Deriva/Fiocco/Gennaker ${[0, 1, 2].map(k => pc(st.filter(s => s.k === k).length, st.length)).join(' ')}; in finale ${pc(st.filter(s => s.fin).length, st.length)}; primo del circolo ${pc(st.filter(s => s.primoC).length, st.length)}; barche con titolo ${tit('caso')} su 3`);
    console.log(`T1 stagioni senza proposte ${pc(st.filter(s => !s.prop).length, st.length)}; a stagione mediana ${med(st.map(s => s.prop))}, da ${Math.min(...st.map(s => s.prop))} a ${Math.max(...st.map(s => s.prop))}`);
    console.log(`T4 rivede una scelta di una carriera prima: ${pc(M.caso.filter(p => p.log.some(e => e.tipo === 'seguito' && e.salto > 0)).length, n)} delle persone; seguiti che vengono da una carriera prima ${pc(sg.filter(e => e.salto > 0).length, sg.length)}`);
    console.log(`T5 seguiti che non tornano ${sg.filter(e => e.male).length} su ${sg.length} (${['ha smesso', 'altrove', 'non siete più insieme', 'altro circolo'].map(w => w + ' ' + sg.filter(e => e.male === w).length).join(', ')}); taciuti ${ev(M.caso, 'taciuto').length}; mai arrivati prima della fine ${M.caso.reduce((q, p) => q + p.attesa.length, 0)}`);
    console.log(`T6 risposte con un seguito ${pc(pr.filter(e => e.segni.length).length, pr.length)}; seguiti dalla stagione dopo in poi ${pc(sg.filter(e => e.dopo).length, sg.length)}`);
    { const k = e => `${e.c}/${e.y}`; let vuote = 0; M.caso.forEach(p => { const q = new Set(p.log.filter(e => e.tipo === 'seguito').map(k)); vuote += 12 - q.size; }); console.log(`T6b stagioni in cui non arriva nessun seguito ${pc(vuote, st.length)}; proposte che sono Coach, campo o sfida ${pc(pr.filter(e => fisse.includes(e.id)).length, pr.length)}`); }
    console.log(`T7 terza carriera, proposte già viste nella seconda ${pc(ter.filter(e => e.gia).length, ter.length)}; tolti Coach, campo e sfida ${pc(ter.filter(e => e.gia && !fisse.includes(e.id)).length, ter.filter(e => !fisse.includes(e.id)).length)}`);
    console.log(`T8 sempre sì contro sempre no, strada diversa ${[0, 1, 2].map(c => pc(M.si.filter((p, i) => p.carriere[c].strada !== M.no[i].carriere[c].strada).length, n)).join(' ')} (1ª, 2ª, 3ª carriera); METRO, sempre no contro sempre no con un altro seme ${[0, 1, 2].map(c => pc(M.no.filter((p, i) => p.carriere[c].strada !== M.no[(i + 1) % n].carriere[c].strada).length, n)).join(' ')}`);
    const riga = m => { const z = ev(M[m], 'stagione'); return `Fiocco o più su ${[0, 1, 2].map(c => pc(z.filter(s => s.c === c && s.k).length, z.length / 3)).join(' ')}, in finale ${pc(z.filter(s => s.fin).length, z.length)}, titoli ${tit(m)}`; }; console.log(`T8b sempre sì: ${riga('si')} | sempre no: ${riga('no')}`); }
  console.log('\nT2 e T3, risposte a caso: chi la vede | sì: con seguito, buoni, cattivi | no: gli stessi | sì meno no'); const P = ev(casi, 'prop');
  for (const id of Object.keys(S)) { const q = P.filter(e => e.id === id), v = casi.filter(p => p.log.some(e => e.id === id)).length / casi.length, f = si => { const L = q.filter(e => e.si === si), n = L.length || 1, som = s => L.reduce((z, e) => z + e.segni.filter(g => g === s).length, 0) / n; return { s: L.filter(e => e.segni.length).length / n, b: som(1), m: som(-1) }; };
    const y = f(true), n = f(false), d = y.b - y.m - n.b + n.m, w = o => `${pc(o.s, 1).padStart(4)} ${o.b.toFixed(2)} ${o.m.toFixed(2)}`, G = []; if (v < 0.05) G.push('RARA'); if (Math.abs(d) > 0.5) G.push('OVVIA: ' + (d > 0 ? 'sì' : 'no')); if (y.b && !y.m) G.push('sì solo buono'); if (n.b && !n.m) G.push('no solo buono'); if (!y.s && !n.s) G.push('NESSUN SEGUITO'); else if (!y.s) G.push('sì senza seguito'); else if (!n.s) G.push('no senza seguito');
    console.log(`  ${S[id].t.padEnd(35)} ${pc(v, 1).padStart(4)} | ${w(y)} | ${w(n)} | ${(d >= 0 ? '+' : '') + d.toFixed(2)} ${G.join(', ')}`); }
}
