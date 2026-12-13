// Simulazione della carriera aperta (voce 185, seconda forma). Modello e ipotesi: MODELLO-APERTA.md.
// Uso: node aperta.js [primo_seme] [ultimo_seme] [config JSON]   (senza config: tutta la griglia)
'use strict';

function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function nuovoRng(...parti) {
  let h = 2166136261;
  for (const p of parti) { h ^= p + 0x9e3779b9; h = Math.imul(h, 16777619); h ^= h >>> 13; }
  const r = mulberry32(h);
  r.gauss = (m, s) => { let u = 0; while (u === 0) u = r(); const v = r(); return m + s * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
  r.shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  return r;
}

// ---- costanti (ipotesi, MODELLO-APERTA.md) ----
const BARCHE = ['Deriva', 'Fiocco', 'Gennaker'];
const RUOLI = ['timoniere', 'prodiere'];
const TALENTO = { bravo: 50, medio: 40, scarso: 30 };
const TAPPE = [[1, 3, 6, 9], [2, 4, 7, 9], [2, 5, 8, 10]];
const FINALE = [11, 12, 12];
const BATTERIE = { zon: [4, 4, 4], naz: [6, 6] };
const ANNI = 10;
const P_TROFEO = 0.2;
const PROFILI_NORMALI = ['ambizioso', 'completista', 'derivista', 'curioso', 'caso'];
const PROFILI = [...PROFILI_NORMALI, 'tutto', 'furbo-costoso', 'furbo-sicuro', 'stabile', 'prudente', 'audace'];
const NUOVI = ['stabile', 'prudente', 'audace']; /* solo con vbarca */
const normali = (cfg) => (cfg.vbarca ? [...PROFILI_NORMALI, ...NUOVI] : PROFILI_NORMALI);
const profiliDi = (cfg) => (cfg.vbarca ? PROFILI : PROFILI.filter((p) => !NUOVI.includes(p)));
const TIPI = ['bravo', 'medio', 'scarso'];

function torneo(bravure, rng) {
  const n = bravure.length, punti = bravure.map(() => []);
  for (let g = 0; g < 4; g++) {
    const t = bravure.map((b, i) => [b + rng.gauss(0, 8), i]).sort((a, b) => b[0] - a[0]);
    t.forEach(([, i], pos) => punti[i].push(pos + 1));
  }
  const tot = punti.map((p) => p.reduce((a, b) => a + b, 0) - Math.max(...p) + rng() * 0.01);
  const ord = tot.map((v, i) => [v, i]).sort((a, b) => a[0] - b[0]);
  const posto = new Array(n);
  ord.forEach(([, i], k) => { posto[i] = k + 1; });
  return posto;
}
const nuovoRivale = (rng, m, s) => ({ b: rng.gauss(m, s), resta: 5 + Math.floor(rng() * 6) });
const arrivo = (cfg, k) => 35 + 5 * k + (cfg.vmondo && k > 0 ? cfg.delta_arrivi : 0); /* VARIANTE vmondo: chi arriva nello zonale di Fiocco e Gennaker viene dalla barca sotto, ed è più forte */

function simula(seme, tipo, profilo, cfg) {
  const rng = nuovoRng(seme, TIPI.indexOf(tipo));
  const rs = nuovoRng(seme, 77, TIPI.indexOf(tipo), PROFILI.indexOf(profilo));
  const sub = (...p) => nuovoRng(seme, TIPI.indexOf(tipo), 1000, ...p); /* un flusso per ogni sorteggio del mondo: le scelte del giocatore non spostano gli altri */
  const mondo = BARCHE.map((_, k) => ({
    naz: Array.from({ length: 12 }, () => { const r = nuovoRivale(rng, 55 + 5 * k, 7); r.resta = 1 + Math.floor(rng() * 10); return r; }),
    zon: Array.from({ length: 12 }, () => { const r = nuovoRivale(rng, 40 + 5 * k, 7); r.resta = 1 + Math.floor(rng() * 10); return r; }),
    riserva: [],
  }));
  const reg = [[0, 0], [0, 0], [0, 0]];
  const rep = [[0, 0], [0, 0], [0, 0]];
  const posto = [{ circ: 'zon', assenza: 0 }, null, null];
  const bravura = (k, r) => {
    let E = reg[k][r] + 0.5 * reg[k][1 - r];
    for (let j = 0; j < 3; j++) if (j !== k) E += 0.5 * (reg[j][0] + reg[j][1]);
    return TALENTO[tipo] + 15 * (1 - Math.exp(-E / 40));
  };
  const visib = (k, r) => {
    let v = Math.max(rep[k][r], 0.8 * rep[k][1 - r]);
    if (k > 0) v = Math.max(v, (cfg.va2 ? 0.8 : r === 0 ? 0.6 : 0.7) * Math.max(rep[k - 1][0], rep[k - 1][1])); /* VARIANTE a3 */
    return v;
  };
  const media = (L) => L.filter((e) => !e.g).reduce((a, e) => a + e.b, 0) / L.filter((e) => !e.g).length;
  const valore = (o) => o.k * 10 + (o.r === 0 ? 5 : 0);
  const provato = (k, r) => reg[k][r] > 0;
  const nuovaBarca = (k) => reg[k][0] + reg[k][1] === 0;
  const margine = (k, r, c) => {
    const m = media(mondo[k][c || 'zon']);
    const mio = r === 0 ? bravura(k, r) : (m + bravura(k, 1)) / 2;
    return mio - m;
  };
  function aggiornaRep(k, r, perf) { rep[k][r] += 0.3 * (perf - rep[k][r]); }
  const perfDa = (pos, n, alto) => (alto ? 40 : 0) + (alto ? 50 : 50) * (1 - (pos - 1) / Math.max(1, n - 1));

  const R = { seme, tipo, profilo, anni: [], offerte: [], primaNovita: null, titoli: 0, obiettivi: new Set(), sentiero: [], provati3: '', posti: [] };
  const mioPosto = [null, null, null];
  const sblocco = [false, false, false];
  let affid = 100; /* VARIANTE vaffid: quanto ci si può fidare di te (100 = mai mollato) */ /* vbarca: nazionale sbloccato su quella barca */ /* VARIANTE vposto: il posto su una barca, {r, dal, repInizio} */
  let regate = 0, annoOra = 0;
  const ultimoAnno = [-9, -9, -9], titoloAnno = [-9, -9, -9]; /* anno dell'ultima regata e dell'ultimo titolo su ogni barca */
  const contaRegate = (k, r, n) => {
    reg[k][r] += n; regate += n; ultimoAnno[k] = annoOra;
    if (R.primaNovita === null && !(k === 0 && r === 0)) R.primaNovita = regate - n;
  };

  for (let anno = 0; anno < ANNI; anno++) {
    annoOra = anno;
    const A = { offerte: 0, gennaker: 0, scontro: false, regate: 0, saltate: 0, iscritto: 0, saltateK: [0, 0, 0], mollate: 0 };
    const extraAffid = cfg.vaffid ? (100 - affid) * cfg.peso_affid : 0;
    const regInizio = regate;
    const impegni = Array.from({ length: 13 }, () => []);
    const offri = (o) => { o.anno = anno; R.offerte.push(o); A.offerte++; if (o.k === 2) A.gennaker++; return o; };
    // ---- finestra 0: iscrizioni ----
    const off0 = [offri({ k: 0, r: 0, tipo: 'circolo', causa: 'il circolo iscrive i suoi ragazzi' })];
    for (const k of [1, 2]) if (cfg.vposto && mioPosto[k]) {
      mioPosto[k].repInizio = rep[k][mioPosto[k].r];
      off0.push(offri({ k, r: mioPosto[k].r, tipo: 'posto', causa: `il tuo posto da ${RUOLI[mioPosto[k].r]} sul ${BARCHE[k]}: rinnovato con reputazione ${rep[k][mioPosto[k].r].toFixed(0)} (resta da ${cfg.soglia_resta})` }));
    }
    const casa = {};
    for (const k of [1, 2]) if (cfg.vcaso && mioPosto[k] && sub(12, anno, k)() < cfg.p_sfortuna) { /* VARIANTE vcaso: sfortuna, il mondo ti toglie la barca */
      const cause = ['la squadra ha chiuso: sono finiti i soldi', 'lo sponsor ha tagliato il budget', 'il posto è andato a uno che conosce le persone giuste'];
      const causa = cause[Math.floor(sub(14, anno, k)() * 3)];
      R.posti.push({ k, dal: mioPosto[k].dal, fine: anno - 1, come: 'sfortuna', repInizio: Math.max(rep[k][0], rep[k][1]), perFortuna: mioPosto[k].fortuna, causa: causa + ': non dipende da te' });
      mioPosto[k] = null;
    }
    for (const k of [1, 2]) if (cfg.vbarca && mioPosto[k] && !mioPosto[k].nonRinnovato && !(cfg.vaffid && affid < cfg.soglia_affid)) { /* VARIANTE vbarca: la tua barca, nel ruolo dove la reputazione è più alta */
      const rb = rep[k][0] >= rep[k][1] ? 0 : 1;
      mioPosto[k].repInizio = Math.max(rep[k][0], rep[k][1]);
      const circ = posto[k] && posto[k].assenza <= 1 ? posto[k].circ : 'zon';
      casa[k] = rb;
      off0.push(offri({ k, r: rb, circ, tipo: 'barca', causa: `il ${BARCHE[k]} è la tua barca: ${RUOLI[rb]} nel ${circ === 'naz' ? 'nazionale' : 'zonale'} (reputazione ${rep[k][rb].toFixed(0)})` }));
    }
    for (const k of [1, 2]) for (const r of [0, 1]) {
      if (cfg.vposto && mioPosto[k] && mioPosto[k].r === r) continue;
      if (cfg.vbarca && casa[k] === r) continue;
      const sponsor = k === 2 && r === 0;
      const soglia = sponsor ? cfg.soglia_sponsor : cfg.soglia_squadra + (r === 0 ? 10 : 0);
      const v = visib(k, r);
      const notato = cfg.va2 && r === 0 && ultimoAnno[k - 1] === anno - 1 && (titoloAnno[k - 1] === anno - 1 || Math.max(rep[k - 1][0], rep[k - 1][1]) >= 80); /* VARIANTE a1, dopo la seconda revisione: solo per chi ha corso su quella barca l'anno prima */
      if (notato && !(cfg.vaffid && affid < cfg.soglia_affid)) { off0.push(offri({ k, r, v: Math.max(v, 80), tipo: sponsor ? 'sponsor' : 'squadra', causa: `${titoloAnno[k - 1] === anno - 1 ? 'titolo vinto' : 'reputazione ' + Math.max(rep[k - 1][0], rep[k - 1][1]).toFixed(0)} sul ${BARCHE[k - 1]}: ti chiamano al timone del ${BARCHE[k]}` })); continue; }
      if (v + sub(1, anno, k, r).gauss(0, 8) >= soglia + extraAffid) off0.push(offri({ k, r, v, tipo: sponsor ? 'sponsor' : 'squadra', causa: `visibilità ${v.toFixed(0)} come ${RUOLI[r]} sul ${BARCHE[k]} (soglia ${soglia})` }));
    }
    if (cfg.vcaso && sub(13, anno)() < cfg.p_fortuna && !mioPosto[Math.min(2, Math.max(0, ...[0, 1, 2].filter((k) => reg[k][0] + reg[k][1] > 0 || mioPosto[k])) + 1)]) { /* revisione: niente fortuna su una barca che è già tua */ /* VARIANTE vcaso: fortuna, un'offerta che non dipende dal merito */
      const top = Math.max(0, ...[0, 1, 2].filter((k) => reg[k][0] + reg[k][1] > 0 || mioPosto[k]));
      const k = Math.min(2, top + 1), rf = sub(15, anno)() < 0.5 ? 0 : 1;
      const tipo = k === 2 && rf === 0 ? 'sponsor' : 'squadra';
      const causa = tipo === 'sponsor' ? 'uno sponsor ti ha visto in una regata e vuole provarti' : rf === 0 ? 'il loro timoniere si è ritirato a stagione iniziata e cercano subito qualcuno' : 'il loro prodiere si è fatto male e cercano subito qualcuno';
      off0.push(offri({ k, r: rf, v: visib(k, rf), circ: 'zon', tipo, fortuna: true, causa: `fortuna sul ${BARCHE[k]}: ${causa}` }));
    }
    if (cfg.vbarca) for (const o of off0) if (o.k > 0 && !o.circ) { /* il circuito nell'offerta: la prima volta lo zonale */
      o.circ = sblocco[o.k] && (o.v || 0) + sub(11, anno, o.k, o.r).gauss(0, 8) >= (o.k === 2 && o.r === 0 ? cfg.soglia_sponsor : cfg.soglia_squadra + (o.r === 0 ? 10 : 0)) + cfg.extra_naz ? 'naz' : 'zon';
      o.causa += o.circ === 'naz' ? ' — per il nazionale' : ' — per lo zonale';
    }
    const finestre = (k) => [...TAPPE[k], FINALE[k]];
    const siScontrano = (a, b) => a.k !== b.k && finestre(a.k).some((w) => finestre(b.k).includes(w));
    for (let i = 0; i < off0.length; i++) for (let j = i + 1; j < off0.length; j++) if (siScontrano(off0[i], off0[j])) A.scontro = true;
    // scelta delle iscrizioni (una per barca)
    let off0s = off0;
    if (cfg.vbarca) {
      const mediaNaz = (k) => media(mondo[k].naz);
      const brav = (o) => (o.r === 0 ? bravura(o.k, 0) : (mediaNaz(o.k) + bravura(o.k, 1)) / 2);
      if (profilo === 'prudente') off0s.forEach((o) => { if (o.tipo !== 'barca' && o.circ === 'naz' && brav(o) < mediaNaz(o.k)) { o.circ = 'zon'; o.chiesto = 'zonale'; } });
      if (profilo === 'caso') off0s.forEach((o) => { if (o.tipo !== 'barca' && o.circ === 'naz' && rs() < 0.5) o.circ = 'zon'; });
      if (profilo === 'audace') off0s = off0s.filter((o) => !(o.tipo !== 'barca' && o.k > 0 && sblocco[o.k] && o.circ === 'zon'));
      if (profilo === 'stabile') {
        const miaCasa = Math.max(0, ...[1, 2].filter((k) => mioPosto[k]));
        off0s = off0s.filter((o) => o.k <= miaCasa || (o.k === miaCasa + 1 && R.obiettivi.has('titolo-' + miaCasa))); /* revisione: niente eccezione per la Deriva, una barca alla volta */
      }
    }
    const perBarca = {};
    for (const o of off0s) (perBarca[o.k] = perBarca[o.k] || []).push(o);
    const migliorRuolo = (L) => {
      if (profilo === 'curioso') { const n = L.find((o) => !provato(o.k, o.r)); if (n) return n; }
      if (profilo === 'furbo-sicuro') return [...L].sort((a, b) => margine(b.k, b.r, posto[b.k]?.circ) - margine(a.k, a.r, posto[a.k]?.circ))[0];
      if (profilo === 'caso') return L[Math.floor(rs() * L.length)];
      if (cfg.vbarca) return [...L].sort((a, b) => ((b.circ === 'naz') - (a.circ === 'naz')) || (a.r - b.r))[0]; /* revisione: il nazionale prima del ruolo */
      return [...L].sort((a, b) => a.r - b.r)[0];
    };
    let cand = Object.values(perBarca).map(migliorRuolo);
    let scelte = [];
    const libero = (o, L) => !L.some((x) => siScontrano(x, o));
    if (profilo === 'tutto' || profilo === 'completista' || profilo === 'stabile' || profilo === 'prudente') {
      for (const o of [...cand].sort((a, b) => valore(b) - valore(a))) if (libero(o, scelte)) scelte.push(o);
    } else if (profilo === 'ambizioso' || profilo === 'audace') scelte = cand;
    else if (profilo === 'derivista') {
      scelte = cand.filter((o) => o.k === 0);
      for (const o of cand.filter((o) => o.k > 0).sort((a, b) => valore(b) - valore(a))) if (libero(o, scelte)) scelte.push(o);
    } else if (profilo === 'curioso') {
      scelte = cand.filter((o) => !provato(o.k, o.r));
      for (const o of cand.filter((o) => provato(o.k, o.r)).sort((a, b) => valore(b) - valore(a))) if (libero(o, scelte)) scelte.push(o);
    } else if (profilo === 'caso') scelte = cand.filter(() => rs() < 0.5);
    else if (profilo === 'furbo-costoso') {
      const top = [...cand].sort((a, b) => valore(b) - valore(a))[0];
      scelte = [top];
    } else if (profilo === 'furbo-sicuro') {
      for (const o of [...cand].sort((a, b) => margine(b.k, b.r, posto[b.k]?.circ) - margine(a.k, a.r, posto[a.k]?.circ))) {
        if (margine(o.k, o.r, posto[o.k]?.circ) >= 5 && libero(o, scelte)) scelte.push(o);
      }
    }
    if (cfg.vbcd) { /* VARIANTE d: tetto di regate impegnate */
      scelte.forEach((o) => { o.sorteggio = rs(); });
      const pregio = (o) => (o.tipo === 'barca' && (profilo === 'stabile' || profilo === 'prudente') ? 500 : 0) + (profilo === 'curioso' ? (provato(o.k, o.r) ? 0 : 1000) : 0) + (profilo === 'caso' ? o.sorteggio * 100 : valore(o)) + (profilo === 'derivista' && o.k === 0 ? 2000 : 0);
      scelte.sort((a, b) => pregio(b) - pregio(a));
      while (scelte.length * 16 > cfg.tetto) { scelte.pop(); R.bloccateTetto = (R.bloccateTetto || 0) + 1; }
    }
    let impegnate = scelte.length * 16;
    scelte.forEach((o) => { o.accettata = true; });
    if (cfg.vposto) {
      for (const k of [1, 2]) {
        const mio = mioPosto[k];
        if (mio && !scelte.some((o) => o.k === k && o.r === mio.r)) {
          const sale = scelte.some((o) => o.k > k || (o.k === k && o.r < mio.r));
          R.posti.push({ k, r: mio.r, dal: mio.dal, fine: anno - 1, come: sale ? 'salito' : 'lasciato', repInizio: mio.repInizio });
          mioPosto[k] = null;
        }
      }
      for (const o of scelte) if ((o.tipo === 'squadra' || o.tipo === 'sponsor') && !mioPosto[o.k]) {
        mioPosto[o.k] = { r: o.r, dal: anno, storia: [] };
        rep[o.k][o.r] = Math.max(rep[o.k][o.r], o.v || 0); /* si entra conosciuti */
        mioPosto[o.k].repInizio = rep[o.k][o.r];
      }
    }
    if (cfg.vbarca) {
      for (const k of [1, 2]) {
        const mio = mioPosto[k];
        if (mio && !scelte.some((o) => o.k === k)) {
          R.posti.push({ k, dal: mio.dal, fine: anno - 1, come: cfg.vaffid && affid < cfg.soglia_affid && !scelte.some((o) => o.k > k) ? 'mollato' : mio.nonRinnovato && !scelte.some((o) => o.k > k) ? 'assenze' : scelte.some((o) => o.k > k) ? 'salito' : 'lasciato', repInizio: mio.repInizio });
          mioPosto[k] = null;
        }
      }
      for (const k of [1, 2]) if (mioPosto[k] && mioPosto[k].nonRinnovato) { R.presenza = R.presenza || []; R.presenza.push({ k, anno, salvato: true }); mioPosto[k].nonRinnovato = false; } /* VARIANTE vpresenza: un'altra squadra della stessa barca ti ha preso */
      for (const o of scelte) if ((o.tipo === 'squadra' || o.tipo === 'sponsor') && !mioPosto[o.k]) mioPosto[o.k] = { dal: anno, storte: 0, repInizio: Math.max(rep[o.k][0], rep[o.k][1]), fortuna: !!o.fortuna };
    }
    R.fortune = (R.fortune || 0) + scelte.filter((o) => o.fortuna).length;
    let topBarca = Math.max(0, ...scelte.map((o) => o.k));
    // iscrizione nei circuiti
    const voci = {};
    for (const o of scelte) {
      const c = cfg.vbarca && o.circ ? o.circ : posto[o.k] && posto[o.k].assenza <= 1 ? posto[o.k].circ : 'zon';
      const L = mondo[o.k][c];
      let w = 0; L.forEach((e, i) => { if (e.b < L[w].b) w = i; });
      mondo[o.k].riserva.push(L[w]);
      const voce = { g: true, k: o.k, r: o.r, timoniere: o.r === 1 ? media(L) : null, b: 0 };
      L[w] = voce; voci[o.k] = voce;
      for (const t of TAPPE[o.k]) impegni[t].push({ tipo: 'tappa', k: o.k, r: o.r, valore: valore(o), nuovo: !provato(o.k, o.r) });
      A.iscritto++;
    }
    for (let k = 0; k < 3; k++) if (posto[k] && !voci[k]) posto[k].assenza++;
    const bravuraVoce = (e, k) => (e.g ? (e.r === 0 ? bravura(k, 0) : (e.timoniere + bravura(k, 1)) / 2) : e.sost ? (e.b + bravura(k, 1)) / 2 : e.b);
    const somma = BARCHE.map((_, k) => new Map([...mondo[k].zon, ...mondo[k].naz].map((e) => [e, 0])));

    // ---- finestre 1-12 ----
    const finaliMesse = new Set();
    for (let w = 1; w <= 12; w++) {
      // finali: si sanno dopo l'ultima tappa e vanno in calendario prima delle offerte per quella finestra (revisione, punto 6)
      for (let k = 0; k < 3; k++) {
        if (finaliMesse.has(k) || !voci[k] || (FINALE[k] !== w && FINALE[k] !== w + 1) || Math.max(...TAPPE[k]) >= w) continue;
        finaliMesse.add(k);
        const ord = [...mondo[k].naz].sort((a, b) => somma[k].get(a) - somma[k].get(b));
        if (ord.slice(0, 6).includes(voci[k])) impegni[FINALE[k]].push({ tipo: 'finale', k, r: voci[k].r, valore: valore(voci[k]) + 100, finalisti: ord.slice(0, 6) });
      }
      // offerte per la finestra dopo
      if (w < 12) {
        const nuove = [];
        for (const k of [1, 2]) {
          if (!TAPPE[k].includes(w + 1) || voci[k]) continue;
          if (sub(2, anno, w, k)() < cfg.p_bisogno) {
            const v = visib(k, 1);
            if (v >= (cfg.va || (cfg.vbcd && k === 1) ? 0 : cfg.soglia_squadra - 25)) nuove.push /* VARIANTE va: il bisogno è aperto a tutti; vbcd: solo sul Fiocco */(offri({ k, r: 1, tipo: 'bisogno', w: w + 1, causa: `una squadra del ${BARCHE[k]} è senza prodiere per la tappa; visibilità ${v.toFixed(0)}` }));
          }
        }
        if (sub(3, anno, w)() < P_TROFEO) {
          let bk = 0, br = 0;
          for (let k = 0; k < 3; k++) for (let r = 0; r < 2; r++) if (rep[k][r] > rep[bk][br]) { bk = k; br = r; }
          if (rep[bk][br] >= 25) nuove.push(offri({ k: bk, r: br, tipo: 'trofeo', w: w + 1, causa: `reputazione ${rep[bk][br].toFixed(0)} come ${RUOLI[br]} sul ${BARCHE[bk]}` }));
        }
        if (nuove.length > 1) A.scontro = true;
        for (const o of nuove) {
          const occupato = impegni[w + 1].length > 0;
          if (occupato) A.scontro = true;
          if (!cfg.vb && !cfg.vbcd && nuovaBarca(o.k) && impegni[w].length > 0) { R.bloccateAllenamento = (R.bloccateAllenamento || 0) + 1; continue; } /* niente finestra per l'allenamento; VARIANTE vb: l'allenamento non occupa una finestra */
          const maxV = Math.max(0, ...impegni[w + 1].map((x) => x.valore));
          let si = false;
          if (['tutto', 'completista', 'derivista', 'stabile', 'prudente'].includes(profilo)) si = !occupato;
          else if (profilo === 'ambizioso' || profilo === 'audace') si = !occupato || valore(o) > maxV;
          else if (profilo === 'curioso') si = !provato(o.k, o.r) || !occupato;
          else if (profilo === 'caso') si = rs() < 0.5;
          else if (profilo === 'furbo-costoso') si = o.k >= topBarca && (!occupato || valore(o) > maxV);
          else if (profilo === 'furbo-sicuro') si = !occupato && margine(o.k, o.r, 'naz') >= 5;
          if (si && cfg.vbcd && impegnate + 4 > cfg.tetto) { si = false; R.bloccateTetto = (R.bloccateTetto || 0) + 1; }
          if (si) { impegnate += 4; o.accettata = true; impegni[w + 1].push({ tipo: o.tipo, k: o.k, r: o.r, valore: valore(o), nuovo: !provato(o.k, o.r) }); }
        }
      }
      // dove va il giocatore in questa finestra
      let va = null;
      const I = impegni[w];
      if (I.length === 1) va = I[0];
      else if (I.length > 1) {
        if (profilo === 'caso') va = I[Math.floor(rs() * I.length)];
        else if (profilo === 'curioso') va = [...I].sort((a, b) => (b.nuovo - a.nuovo) || (b.valore - a.valore))[0];
        else va = [...I].sort((a, b) => b.valore - a.valore)[0];
      }
      // le tappe di tutte le barche in questa finestra
      for (let k = 0; k < 3; k++) {
        if (!TAPPE[k].includes(w)) continue;
        let sost = null;
        if (va && va.tipo === 'bisogno' && va.k === k) {
          const c = posto[k] && posto[k].assenza <= 1 ? posto[k].circ : 'zon';
          sost = mondo[k][c][Math.floor(sub(4, anno, w, k)() * 12)]; sost.sost = true;
        }
        for (const c of ['zon', 'naz']) {
          const assente = voci[k] && mondo[k][c].includes(voci[k]) && !(va && va.tipo === 'tappa' && va.k === k);
          const iscr = sub(5, anno, w, k, c === 'naz' ? 1 : 0).shuffle([...mondo[k][c]]).filter((e) => !(e === voci[k] && assente));
          let p = 0;
          let nb = 0;
          for (const dim0 of BATTERIE[c]) {
            const dim = assente && p + dim0 > iscr.length ? iscr.length - p : dim0;
            const bat = iscr.slice(p, p + dim); p += dim;
            const semeBat = [anno, w, k, c === 'naz' ? 1 : 0, nb++];
            const posti = torneo(bat.map((e) => bravuraVoce(e, k)), sub(6, ...semeBat));
            /* VARIANTE a2: da prodiere la reputazione segue la regata rifatta con la bravura del giocatore, stessi numeri a caso */
            const postiMiei = cfg.va2 && bat.some((e) => (e.g && e.r === 1) || e === sost) ? torneo(bat.map((e) => ((e.g && e.r === 1) || e === sost ? bravura(k, 1) : bravuraVoce(e, k))), sub(6, ...semeBat)) : posti;
            bat.forEach((e, j) => {
              somma[k].set(e, somma[k].get(e) + posti[j]);
              if (e.g) { contaRegate(k, e.r, 4); aggiornaRep(k, e.r, perfDa(e.r === 1 ? postiMiei[j] : posti[j], bat.length, c === 'naz')); }
              if (e === sost) { contaRegate(k, 1, 4); aggiornaRep(k, 1, perfDa(postiMiei[j], bat.length, c === 'naz')); }
            });
          }
          if (assente) { somma[k].set(voci[k], somma[k].get(voci[k]) + BATTERIE[c][0] + 1); A.saltate++; A.saltateK[k]++; if (cfg.vaffid && k > 0 && mioPosto[k]) A.mollate++; if (cfg.ve) rep[k][voci[k].r] -= 10; /* VARIANTE ve: saltare costa reputazione */ }
        }
        if (sost) delete sost.sost;
      }
      // trofeo o finale
      if (va && va.tipo === 'trofeo') {
        const rt = sub(7, anno, w); const avv = rt.shuffle(mondo[va.k].naz.filter((e) => !e.g)).slice(0, 3);
        const mio = va.r === 0 ? bravura(va.k, 0) : (media(mondo[va.k].naz) + bravura(va.k, 1)) / 2;
        const posti = torneo([cfg.va2 && va.r === 1 ? bravura(va.k, 1) : mio, ...avv.map((e) => e.b)], rt); /* a2 anche nei trofei */
        contaRegate(va.k, va.r, 4); aggiornaRep(va.k, va.r, perfDa(posti[0], 4, true));
      }
      for (const f of I.filter((x) => x.tipo === 'finale')) {
        const posti = torneo(f.finalisti.map((e) => bravuraVoce(e, f.k)), sub(8, anno, f.k));
        if (f === va) {
          const pos = posti[f.finalisti.indexOf(voci[f.k])];
          contaRegate(f.k, f.r, 4);
          /* a2 anche nelle finali (seconda revisione): il titolo viene dalla regata vera, la reputazione del prodiere dalla regata rifatta */
          const posRep = cfg.va2 && f.r === 1 ? torneo(f.finalisti.map((e) => (e === voci[f.k] ? bravura(f.k, 1) : bravuraVoce(e, f.k))), sub(8, anno, f.k))[f.finalisti.indexOf(voci[f.k])] : pos;
          if (pos === 1) { R.titoli++; R.obiettivi.add('titolo-' + f.k); titoloAnno[f.k] = anno; if (f.k > 0 && R.primoTitoloAlto === undefined) R.primoTitoloAlto = anno; }
          aggiornaRep(f.k, f.r, posRep === 1 ? 100 : perfDa(posRep, 6, true));
        }
      }
      if (anno < 3) R.sentiero.push(va ? `${va.k}${va.r}${{ tappa: 'T', trofeo: 'R', bisogno: 'B', finale: 'F' }[va.tipo]}${va.tipo === 'tappa' && voci[va.k] ? (mondo[va.k].naz.includes(voci[va.k]) ? 'n' : 'z') : ''}` : '-');
    }
    // ---- fine anno ----
    for (let k = 0; k < 3; k++) {
      const oz = [...mondo[k].zon].sort((a, b) => somma[k].get(a) - somma[k].get(b));
      const on = [...mondo[k].naz].sort((a, b) => somma[k].get(a) - somma[k].get(b));
      const su = oz.slice(0, 3), giu = on.slice(-3);
      for (let j = 0; j < 3; j++) {
        mondo[k].zon[mondo[k].zon.indexOf(su[j])] = giu[j];
        mondo[k].naz[mondo[k].naz.indexOf(giu[j])] = su[j];
      }
      if (cfg.vpresenza && k === 1 && voci[k] && mioPosto[k] && A.saltateK[k] > cfg.max_saltate) { mioPosto[k].nonRinnovato = true; R.nonRinnovi = (R.nonRinnovi || 0) + 1; } /* VARIANTE vpresenza: sul Fiocco chi salta troppe tappe non viene rinnovato */
      if (cfg.vbarca && voci[k] && mioPosto[k]) { /* VARIANTE vbarca: si perde la barca con due stagioni negli ultimi 3 dello zonale */
        const zonaleStorto = oz.includes(voci[k]) && oz.indexOf(voci[k]) >= 9;
        mioPosto[k].storte = zonaleStorto ? mioPosto[k].storte + 1 : 0;
        const persa = mioPosto[k].storte >= 2;
        R.postiAnni = R.postiAnni || [];
        R.postiAnni.push({ k, anno, zonaleStorto, storte: mioPosto[k].storte, rinnovato: !persa, repInizio: mioPosto[k].repInizio });
        if (persa) { R.posti.push({ k, dal: mioPosto[k].dal, fine: anno, come: 'perso', repInizio: mioPosto[k].repInizio }); mioPosto[k] = null; }
      }
      if (cfg.vposto && voci[k] && mioPosto[k] && voci[k].r === mioPosto[k].r) {
        const circPrima = on.includes(voci[k]) ? on : oz; /* classifica di prima delle salite e discese */
        const ultimi3 = circPrima.indexOf(voci[k]) >= 9;
        const repFine = rep[k][mioPosto[k].r];
        mioPosto[k].storia.push({ anno, ultimi3, repFine });
        R.postiAnni = R.postiAnni || [];
        R.postiAnni.push({ k, r: mioPosto[k].r, anno, ultimi3, repFine, repInizio: mioPosto[k].repInizio, rinnovato: repFine >= cfg.soglia_resta });
        if (repFine < cfg.soglia_resta) {
          R.posti.push({ k, r: mioPosto[k].r, dal: mioPosto[k].dal, fine: anno, come: 'perso', repInizio: mioPosto[k].repInizio });
          mioPosto[k] = null;
        }
      }
      if (voci[k]) {
        const c = mondo[k].naz.includes(voci[k]) ? 'naz' : 'zon';
        if (k > 0 && c === 'naz' && voci[k].r === 0) R.obiettivi.add('naz-tim-' + k);
        if (c === 'naz') sblocco[k] = true;
        posto[k] = { circ: c, assenza: 0 };
        const L = mondo[k][c];
        const R2 = mondo[k].riserva.sort((a, b) => b.b - a.b);
        L[L.indexOf(voci[k])] = R2.length ? R2.shift() : nuovoRivale(sub(10, anno, k), arrivo(cfg, k), 6);
      }
    }
    if (A.iscritto > 0 && A.saltate === 0) R.obiettivi.add('anno-pulito');
    // rivali: crescono, smettono, salgono di barca
    const ry = sub(9, anno);
    for (let k = 0; k < 3; k++) {
      for (const c of ['naz', 'zon']) mondo[k][c].forEach((e, i) => { e.b += 1; e.resta--; if (e.resta <= 0) mondo[k][c][i] = null; });
      for (let i = 0; i < 12; i++) if (mondo[k].zon[i] === null) mondo[k].zon[i] = nuovoRivale(ry, arrivo(cfg, k), 6);
      for (let i = 0; i < 12; i++) if (mondo[k].naz[i] === null) {
        const oz = [...mondo[k].zon].sort((a, b) => b.b - a.b)[0];
        mondo[k].zon[mondo[k].zon.indexOf(oz)] = nuovoRivale(ry, arrivo(cfg, k), 6); mondo[k].naz[i] = oz;
      }
    }
    for (let k = 0; k < 2; k++) if (ry() < 0.5) {
      const best = [...mondo[k].naz].sort((a, b) => b.b - a.b)[0];
      const Z = mondo[k + 1].zon; let w = 0; Z.forEach((e, i) => { if (e.b < Z[w].b) w = i; });
      Z[w] = best; /* il più debole dello zonale della barca dopo smette */
      const oz = [...mondo[k].zon].sort((a, b) => b.b - a.b)[0];
      mondo[k].naz[mondo[k].naz.indexOf(best)] = oz; /* al suo posto sale il migliore dello zonale */
      mondo[k].zon[mondo[k].zon.indexOf(oz)] = nuovoRivale(ry, arrivo(cfg, k), 6);
    }
    if (cfg.vaffid) { /* VARIANTE vaffid: chi molla a metà stagione se lo ricordano tutti; risale con le stagioni finite */
      affid = A.mollate > 0 ? Math.max(0, affid - cfg.colpo * A.mollate) : Math.min(100, affid + cfg.recupero);
      R.affid = R.affid || []; R.affid.push(affid); if (A.mollate) (R.anniMollati = R.anniMollati || []).push(anno); R.mollate = (R.mollate || 0) + A.mollate;
    }
    A.regate = regate - regInizio;
    R.anni.push(A);
    if (anno === 2) R.provati3 = [0, 1, 2].flatMap((k) => [0, 1].filter((r) => reg[k][r] > 0).map((r) => `${k}${r}`)).join(',');
  }
  for (const k of [1, 2]) if (mioPosto[k]) R.posti.push({ k, r: mioPosto[k].r ?? null, dal: mioPosto[k].dal, fine: ANNI - 1, come: 'fine', repInizio: mioPosto[k].repInizio });
  R.provati = [0, 1, 2].flatMap((k) => [0, 1].filter((r) => reg[k][r] >= 4)).length;
  return R;
}

// ---- criteri C1-C9 ----
const q = (a, p) => { const b = [...a].sort((x, y) => x - y); return b[Math.min(b.length - 1, Math.floor(p * b.length))]; };
function misura(semi, cfg) {
  const D = {};
  for (const t of TIPI) for (const p of profiliDi(cfg)) D[t + '/' + p] = semi.map((s) => simula(s, t, p, cfg));
  const norm = (t) => normali(cfg).flatMap((p) => D[t + '/' + p]);
  const C = {};
  // C1
  let coppie = 0, diverse = 0, diverseProvati = 0;
  for (const t of TIPI) for (const p of normali(cfg)) {
    const L = D[t + '/' + p];
    for (let i = 0; i + 1 < L.length; i += 2) { coppie++; if (L[i].sentiero.join() !== L[i + 1].sentiero.join()) diverse++; if (L[i].provati3 !== L[i + 1].provati3) diverseProvati++; }
  }
  C.C1 = { passa: diverse / coppie >= 0.9, nota: `sentieri diversi ${(100 * diverse / coppie).toFixed(1)}% su ${coppie} coppie (informazione: barche e ruoli provati entro il 3° anno diversi ${(100 * diverseProvati / coppie).toFixed(1)}%)` };
  // C2
  const offAnno = (t) => { const a = norm(t).flatMap((c) => c.anni); return a.reduce((s, x) => s + x.offerte, 0) / a.length; };
  const rap = offAnno('bravo') / offAnno('scarso');
  const anniB = norm('bravo').flatMap((c) => c.anni.slice(2));
  const qG = anniB.filter((a) => a.gennaker > 0).length / anniB.length;
  C.C2 = { passa: rap >= 2 && qG >= 0.8, nota: `offerte all'anno bravo ${offAnno('bravo').toFixed(2)}, medio ${offAnno('medio').toFixed(2)}, scarso ${offAnno('scarso').toFixed(2)} (rapporto ${rap.toFixed(2)}); anni del bravo dal 3° con offerta sul Gennaker ${(100 * qG).toFixed(1)}%` };
  // C3
  const c3 = TIPI.map((t) => { const a = norm(t).flatMap((c) => c.anni); return a.filter((x) => x.offerte > 0).length / a.length; });
  C.C3 = { passa: c3.every((v) => v >= 0.95), nota: `anni con almeno un'offerta: ${TIPI.map((t, i) => `${t} ${(100 * c3[i]).toFixed(1)}%`).join(', ')} (la Deriva del circolo c'è sempre: il criterio è vero per costruzione)` };
  // C4
  const misure = { titoli: (c) => c.titoli, provati: (c) => c.provati, obiettivi: (c) => c.obiettivi.size };
  const migliori = {}; const tab = [];
  for (const [m, f] of Object.entries(misure)) {
    const medie = profiliDi(cfg).map((p) => [p, D['bravo/' + p].reduce((s, c) => s + f(c), 0) / semi.length]);
    medie.sort((a, b) => b[1] - a[1]);
    migliori[m] = medie[0][0];
    tab.push(`${m}: ` + medie.map(([p, v]) => `${p} ${v.toFixed(2)}`).join(', '));
  }
  C.C4 = { passa: new Set(Object.values(migliori)).size > 1, nota: `migliori: ${JSON.stringify(migliori)}\n      ` + tab.join('\n      ') };
  // C5
  const nov = (t, lim) => { const L = norm(t); return L.filter((c) => c.primaNovita !== null && c.primaNovita <= lim).length / L.length; };
  const c5 = { bravo: nov('bravo', 30), medio: nov('medio', 30), scarso: nov('scarso', 60) };
  C.C5 = { passa: c5.bravo >= 0.8 && c5.medio >= 0.8 && c5.scarso >= 0.5, nota: `prima novità: bravo entro 30 ${(100 * c5.bravo).toFixed(1)}%, medio entro 30 ${(100 * c5.medio).toFixed(1)}%, scarso entro 60 ${(100 * c5.scarso).toFixed(1)}% (mediane ${TIPI.map((t) => q(norm(t).map((c) => c.primaNovita ?? 9999), 0.5)).join(', ')})` };
  // C6
  const c6 = anniB.length ? norm('bravo').flatMap((c) => c.anni).filter((a) => a.scontro).length / norm('bravo').flatMap((c) => c.anni).length : 0;
  C.C6 = { passa: c6 >= 0.5, nota: `anni del bravo con uno scontro ${(100 * c6).toFixed(1)}%` };
  // C7
  const rt = D['bravo/tutto'].flatMap((c) => c.anni.map((a) => a.regate));
  C.C7 = { passa: q(rt, 0.9) <= 32, nota: `regate all'anno, bravo «tutto»: mediana ${q(rt, 0.5)}, 90° percentile ${q(rt, 0.9)}, massimo ${Math.max(...rt)}${cfg.vbcd && cfg.tetto + 4 <= 32 ? ' (con questo tetto è vero per costruzione: tetto + una finale ≤ 32)' : ''}` };
  // C8
  const tutte = Object.values(D).flat().flatMap((c) => c.offerte);
  const conCausa = tutte.filter((o) => typeof o.causa === 'string' && o.causa.length > 0).length;
  C.C8 = { passa: tutte.length >= 100 && conCausa === tutte.length, nota: `${conCausa} offerte su ${tutte.length} con la causa (controlla solo il codice: ogni offerta nasce con la causa)` };
  // C9
  const os = norm('scarso').flatMap((c) => c.offerte);
  const c9 = os.filter((o) => o.k === 2).length / os.length;
  C.C9 = { passa: c9 <= 0.1, nota: `offerte sul Gennaker allo scarso ${(100 * c9).toFixed(1)}% delle sue offerte` };
  if (cfg.vposto) {
    const carr = TIPI.flatMap((t) => norm(t));
    // C10
    const pa = carr.flatMap((c) => c.postiAnni || []);
    const merit = pa.filter((x) => x.repFine >= cfg.soglia_resta);
    C.C10 = { passa: merit.length > 0 && merit.every((x) => x.rinnovato), nota: `${merit.filter((x) => x.rinnovato).length} rinnovati su ${merit.length} posti-anno con reputazione ≥ ${cfg.soglia_resta} (per costruzione: controlla solo il codice)` };
    // C11
    const corse = norm('bravo').flatMap((c) => c.posti).filter((x) => x.r === 0);
    const durate = corse.map((x) => x.fine - x.dal + 1);
    const perCome = {}; corse.forEach((x) => { perCome[x.come] = (perCome[x.come] || 0) + 1; });
    C.C11 = { passa: corse.length > 0 && q(durate, 0.5) >= 3, nota: `posti da timoniere del bravo: ${corse.length}, durata mediana ${q(durate, 0.5)} anni (25%: ${q(durate, 0.25)}, 75%: ${q(durate, 0.75)}); finiti: ${JSON.stringify(perCome)}` };
    // C12
    let casi = 0, persi = 0;
    for (const c of carr) {
      const A = c.postiAnni || [];
      for (const x of A) {
        if (!x.ultimi3) continue;
        const dopo = A.find((y) => y.k === x.k && y.r === x.r && y.anno === x.anno + 1);
        if (!x.rinnovato) { casi++; persi++; }
        else if (dopo && dopo.ultimi3) { casi++; if (!dopo.rinnovato) persi++; }
      }
    }
    C.C12 = { passa: casi >= 30 && persi / casi >= 0.8, nota: `posti con 2 anni negli ultimi 3 (o persi al primo): ${casi}, perduti ${(100 * persi / Math.max(1, casi)).toFixed(1)}%` };
    // C13
    const pers = carr.flatMap((c) => c.posti).filter((x) => x.come === 'perso');
    const sfort = pers.filter((x) => x.repInizio >= 58).length;
    C.C13 = { passa: pers.length > 0 && sfort / pers.length <= 0.05, nota: `posti perduti ${pers.length}, con reputazione ≥ 58 a inizio anno ${sfort} (${(100 * sfort / Math.max(1, pers.length)).toFixed(1)}%)` };
  }
  if (cfg.vbarca) {
    const carr = TIPI.flatMap((t) => norm(t));
    const pa = carr.flatMap((c) => c.postiAnni || []);
    const tenute = pa.filter((x) => x.storte < 2);
    C.C10 = { passa: tenute.length > 0 && tenute.every((x) => x.rinnovato), nota: `${tenute.filter((x) => x.rinnovato).length} tenute su ${tenute.length} anni-barca senza due stagioni storte (per costruzione: controlla il codice)` };
    const corse = norm('bravo').flatMap((c) => c.posti);
    const durate = corse.map((x) => x.fine - x.dal + 1);
    const perCome = {}; corse.forEach((x) => { perCome[x.come] = (perCome[x.come] || 0) + 1; });
    C.C11 = { passa: corse.length > 0 && q(durate, 0.5) >= 3, nota: `barche del bravo: ${corse.length}, anni di fila mediana ${q(durate, 0.5)} (25%: ${q(durate, 0.25)}, 75%: ${q(durate, 0.75)}); finite: ${JSON.stringify(perCome)}` };
    const storte2 = pa.filter((x) => x.storte >= 2);
    C.C12 = { passa: storte2.length > 0 && storte2.every((x) => !x.rinnovato), nota: `${storte2.filter((x) => !x.rinnovato).length} perse su ${storte2.length} con due stagioni storte (per costruzione: controlla il codice)` };
    const perse = carr.flatMap((c) => c.posti).filter((x) => x.come === 'perso' || x.come === 'sfortuna');
    const sf = perse.filter((x) => x.repInizio >= 58).length;
    const bm = [...norm('bravo'), ...norm('medio')], colpite = bm.filter((c) => c.posti.some((x) => x.come === 'sfortuna')).length / bm.length;
    C.C13 = { passa: cfg.vcaso ? colpite >= 0.1 && colpite <= 0.4 : perse.length >= 30 && sf / perse.length <= 0.05, nota: `${cfg.vcaso ? 'carriere di bravi e medi con una barca tolta dalla sfortuna ' + (100 * colpite).toFixed(1) + '%; ' : ''}barche perse ${perse.length}, con reputazione ≥ 58 a inizio anno ${sf} (${(100 * sf / Math.max(1, perse.length)).toFixed(1)}%)` };
    const perd = (p) => D['medio/' + p].reduce((s, c) => s + c.posti.filter((x) => x.come === 'perso').length, 0) / semi.length;
    const tit = (p) => q(D['bravo/' + p].map((c) => c.primoTitoloAlto ?? 11), 0.5);
    const quota = (p) => 100 * D['bravo/' + p].filter((c) => c.primoTitoloAlto !== undefined).length / semi.length;
    const a = perd('audace') >= 1.5 * perd('prudente') && perd('audace') > 0, b = cfg.vmondo ? quota('audace') >= quota('prudente') + 5 : tit('audace') + 1 <= tit('prudente');
    if (cfg.vcaso) {
      const mf = norm('medio'); const conF = mf.filter((c) => (c.fortune || 0) > 0).length / mf.length;
      C.C15 = { passa: conF >= 0.25, nota: `carriere del medio con almeno un colpo di fortuna accettato: ${(100 * conF).toFixed(1)}% (fortune accettate per carriera: ${TIPI.map((t) => t + ' ' + (norm(t).reduce((s, c) => s + (c.fortune || 0), 0) / norm(t).length).toFixed(2)).join(', ')})` };
      const g16 = { merito: [0, 0, 0], fortuna: [0, 0, 0] }; /* casi, stessa barca o sopra, qualsiasi barca sopra la Deriva */
      for (const c of [...norm('bravo'), ...norm('medio')]) for (const x of c.posti) if (x.come === 'sfortuna' && x.fine + 1 <= ANNI - 3) {
        const G = g16[x.perFortuna ? 'fortuna' : 'merito']; G[0]++;
        const off = c.offerte.filter((o) => o.anno > x.fine + 1 && o.anno <= x.fine + 3 && ['squadra', 'sponsor'].includes(o.tipo) && !o.fortuna); /* revisione: la barca riavuta con la fortuna non è merito */
        if (off.some((o) => o.k >= x.k)) G[1]++;
        if (off.some((o) => o.k >= 1)) G[2]++;
      }
      const pc = (a, b) => (100 * a / Math.max(1, b)).toFixed(1) + '%';
      const [cm, rm] = g16.merito, [cf, rf] = g16.fortuna;
      C.C16 = { passa: cm >= 30 && rm / cm >= 0.7, nota: `barche avute per merito e tolte dalla sfortuna: ${cm}, riprese per merito (stessa barca o sopra, 2 anni) ${pc(rm, cm)}; informazione: barche avute per fortuna ${cf}, riprese ${pc(rf, cf)}; un'offerta qualsiasi sopra la Deriva: merito ${pc(g16.merito[2], cm)}, fortuna ${pc(g16.fortuna[2], cf)}; vecchia forma (tutte insieme) ${pc(rm + rf, cm + cf)}` };
    }
    if (cfg.vpresenza) {
      const anniF = carr.reduce((s, c) => s + (c.postiAnni || []).filter((x) => x.k === 1).length, 0);
      const nr = carr.reduce((s, c) => s + (c.nonRinnovi || 0), 0), salv = carr.reduce((s, c) => s + (c.presenza || []).length, 0);
      const ass = carr.reduce((s, c) => s + c.posti.filter((x) => x.come === 'assenze').length, 0);
      const perP = {}; for (const p of normali(cfg)) perP[p] = TIPI.reduce((s, t) => s + D[t + '/' + p].reduce((u, c) => u + (c.nonRinnovi || 0), 0), 0);
      C.C17 = { passa: nr >= 30 && nr / anniF >= 0.02 && nr / anniF <= 0.2, nota: `non rinnovati per assenze ${nr} su ${anniF} anni sul Fiocco (${(100 * nr / Math.max(1, anniF)).toFixed(1)}%); per profilo ${JSON.stringify(perP)}` };
      console.log(`C18 INFO    non rinnovati che restano sul Fiocco con un'altra squadra: ${salv} su ${nr} (${(100 * salv / Math.max(1, nr)).toFixed(1)}%); Fiocco perso per assenze ${ass}`);
    }
    if (cfg.vaffid) {
      const senza = { ...cfg }; delete senza.vaffid;
      let ev = 0, o = 0, o0 = 0, muro = 0;
      const seat = (x, y) => x.offerte.filter((q) => ['squadra', 'sponsor', 'barca'].includes(q.tipo) && q.anno > y && q.anno <= y + 2).length;
      for (const c of carr) {
        let run = 0, mx = 0; for (const a of (c.affid || [])) { run = a < cfg.soglia_affid ? run + 1 : 0; mx = Math.max(mx, run); } if (mx >= 3) muro++;
        if (!c.anniMollati) continue;
        const c0 = simula(c.seme, c.tipo, c.profilo, senza);
        for (const y of c.anniMollati) if (y + 2 < ANNI) { ev++; o += seat(c, y); o0 += seat(c0, y); }
      }
      const calo = 1 - o / Math.max(1, o0);
      C.C17 = { passa: ev >= 30 && calo >= 0.25 && calo <= 0.6, nota: `anni con una mollata ${ev}; offerte di posto nei 2 anni dopo ${o} contro ${o0} senza affidabilità (calo ${(100 * calo).toFixed(1)}%); mollate per carriera: ${normali(cfg).map((p) => p + ' ' + (TIPI.reduce((s, t) => s + D[t + '/' + p].reduce((u, c) => u + (c.mollate || 0), 0), 0) / (TIPI.length * semi.length)).toFixed(2)).join(', ')}` };
      C.C18 = { passa: muro / carr.length <= 0.1, nota: `carriere con 3 o più anni di fila sotto ${cfg.soglia_affid}: ${(100 * muro / carr.length).toFixed(1)}%` };
    }
    C.C14 = { passa: a && b, nota: `(a) barche perse per carriera, medio: audace ${perd('audace').toFixed(2)}, prudente ${perd('prudente').toFixed(2)} ${a ? 'sì' : 'no'}; (b) primo titolo su Fiocco o Gennaker, bravo (mediana dell'anno, 11 = mai): audace ${tit('audace')}, prudente ${tit('prudente')}; quota di bravi con un titolo alto: audace ${quota('audace').toFixed(1)}%, prudente ${quota('prudente').toFixed(1)}% ${b ? 'sì' : 'no'}; barche perse per carriera: ${TIPI.map((t) => t + ' ' + (norm(t).reduce((s, c) => s + c.posti.filter((x) => x.come === 'perso').length, 0) / norm(t).length).toFixed(2)).join(', ')}` };
  }
  return { C, D };
}

const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const semi = Array.from({ length: ultimo - primo + 1 }, (_, i) => primo + i);
const CONSIGLIO = { p_bisogno: 0.15, soglia_squadra: 55, soglia_sponsor: 75 };
function stampa(C) { for (const [k, v] of Object.entries(C)) console.log(`${k} ${v.passa ? 'PASSA' : 'NO   '} ${v.nota}`); }
if (process.env.BARCA) {
  const base = { p_bisogno: 0.3, soglia_squadra: 55, soglia_sponsor: 75, tetto: 28, vbcd: 1, va2: 1, vbarca: 1, extra_naz: 10 };
  const lista = process.argv[4] ? [JSON.parse(process.argv[4])] : process.env.AFFID ? [25, 40].map((v) => ({ ...base, vmondo: 1, delta_arrivi: 10, vcaso: 1, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, colpo: v, recupero: 10, peso_affid: 0.5, soglia_affid: 70 })) : process.env.PRESENZA ? [1, 0].map((m) => ({ ...base, vmondo: 1, delta_arrivi: 10, vcaso: 1, p_sfortuna: 0.05, p_fortuna: 0.15, vpresenza: 1, max_saltate: m })) : process.env.CASO ? [[0.05, 0.15], [0.05, 0.25], [0.1, 0.15], [0.1, 0.25]].map(([a, b]) => ({ ...base, vmondo: 1, delta_arrivi: 10, vcaso: 1, p_sfortuna: a, p_fortuna: b })) : process.env.MONDO ? [10, 15].map((v) => ({ ...base, vmondo: 1, delta_arrivi: v })) : [5, 10].map((v) => ({ ...base, extra_naz: v }));
  const ris = lista.map((cfg) => {
    const { C, D } = misura(semi, cfg);
    const passati = Object.values(C).filter((v) => v.passa).length;
    const cambi = Object.keys(base).filter((k) => base[k] !== cfg[k]).length;
    console.log(`${JSON.stringify(cfg)} passa ${passati}/${Object.keys(C).length} [${Object.entries(C).map(([k, v]) => k + (v.passa ? '+' : '-')).join(' ')}] cambi ${cambi}`);
    stampa(C);
    if (lista.length === 1) for (const t of TIPI) for (const p of normali(cfg)) {
      const L = D[t + '/' + p]; const m = (f) => (L.reduce((s, c) => s + f(c), 0) / L.length).toFixed(2);
      console.log(`  ${(t + '/' + p).padEnd(22)} regate/anno ${m((c) => c.anni.reduce((s, a) => s + a.regate, 0) / ANNI)}, titoli ${m((c) => c.titoli)}, provati ${m((c) => c.provati)}, obiettivi ${m((c) => c.obiettivi.size)}, barche avute ${m((c) => c.posti.length)}, perse ${m((c) => c.posti.filter((x) => x.come === 'perso').length)}, anni con una barca ${m((c) => (c.postiAnni || []).length)}`);
    }
    return { cfg, passati, cambi };
  });
  ris.sort((a, b) => b.passati - a.passati || a.cambi - b.cambi);
  console.log('\nSCELTA: ' + JSON.stringify(ris[0].cfg) + ` (${ris[0].passati}, ${ris[0].cambi} cambi)`);
} else if (process.env.POSTO) {
  const base = { p_bisogno: 0.3, soglia_squadra: 55, soglia_sponsor: 75, tetto: 28, vbcd: 1, va2: 1, vposto: 1, soglia_resta: 45 };
  const lista = process.argv[4] ? [JSON.parse(process.argv[4])] : [40, 45].map((v) => ({ ...base, soglia_resta: v }));
  const ris = lista.map((cfg) => {
    const { C, D } = misura(semi, cfg);
    const passati = Object.entries(C).filter(([k, v]) => v.passa).length;
    const cambi = Object.keys(base).filter((k) => base[k] !== cfg[k]).length;
    console.log(`${JSON.stringify(cfg)} passa ${passati}/${Object.keys(C).length} [${Object.entries(C).map(([k, v]) => k + (v.passa ? '+' : '-')).join(' ')}] cambi ${cambi}`);
    stampa(C);
    if (lista.length === 1) for (const t of TIPI) for (const p of PROFILI_NORMALI) {
      const L = D[t + '/' + p]; const m = (f) => (L.reduce((s, c) => s + f(c), 0) / L.length).toFixed(2);
      console.log(`  ${(t + '/' + p).padEnd(22)} regate/anno ${m((c) => c.anni.reduce((s, a) => s + a.regate, 0) / ANNI)}, titoli ${m((c) => c.titoli)}, provati ${m((c) => c.provati)}, obiettivi ${m((c) => c.obiettivi.size)}, posti ${m((c) => c.posti.length)}, anni con un posto ${m((c) => (c.postiAnni || []).length)}`);
    }
    return { cfg, passati, cambi };
  });
  ris.sort((a, b) => b.passati - a.passati || a.cambi - b.cambi);
  console.log('\nSCELTA: ' + JSON.stringify(ris[0].cfg) + ` (${ris[0].passati}, ${ris[0].cambi} cambi)`);
} else if (process.env.BCD) {
  const A2 = process.env.A2 ? { va2: 1 } : {};
  const base = process.env.A2 ? { p_bisogno: 0.3, soglia_squadra: 55, soglia_sponsor: 75, tetto: 28, vbcd: 1, va2: 1 } : { ...CONSIGLIO, tetto: 28, vbcd: 1 };
  const griglia = [];
  for (const p_bisogno of [0.15, 0.3]) for (const soglia_squadra of [40, 55]) for (const soglia_sponsor of [60, 75]) for (const tetto of [28, 36]) griglia.push({ p_bisogno, soglia_squadra, soglia_sponsor, tetto, vbcd: 1, ...A2 });
  const lista = process.argv[4] ? [JSON.parse(process.argv[4])] : griglia;
  const ris = lista.map((cfg) => {
    const { C, D } = misura(semi, cfg);
    const passati = Object.values(C).filter((v) => v.passa).length;
    const cambi = Object.keys(base).filter((k) => base[k] !== cfg[k]).length;
    const bt = Object.values(D).flat().reduce((s, c) => s + (c.bloccateTetto || 0), 0);
    const ba = Object.values(D).flat().reduce((s, c) => s + (c.bloccateAllenamento || 0), 0);
    console.log(`${JSON.stringify(cfg)} passa ${passati}/9 [${Object.entries(C).map(([k, v]) => k + (v.passa ? '+' : '-')).join(' ')}] cambi ${cambi}; bloccate dal tetto ${bt}, dall'allenamento ${ba}`);
    stampa(C);
    if (lista.length === 1) for (const t of TIPI) for (const p of profiliDi(cfg)) {
      const L = D[t + '/' + p]; const m = (f) => (L.reduce((s, c) => s + f(c), 0) / L.length).toFixed(2);
      console.log(`  ${(t + '/' + p).padEnd(22)} regate/anno ${m((c) => c.anni.reduce((s, a) => s + a.regate, 0) / ANNI)}, offerte/anno ${m((c) => c.anni.reduce((s, a) => s + a.offerte, 0) / ANNI)}, titoli ${m((c) => c.titoli)}, provati ${m((c) => c.provati)}, obiettivi ${m((c) => c.obiettivi.size)}`);
    }
    return { cfg, passati, cambi };
  });
  ris.sort((a, b) => b.passati - a.passati || a.cambi - b.cambi);
  console.log('\nSCELTA: ' + JSON.stringify(ris[0].cfg) + ` (${ris[0].passati}/9, ${ris[0].cambi} cambi)`);
} else if (process.env.VARIANTI) {
  for (const [nome, extra] of Object.entries({ consiglio: {}, va: { va: 1 }, vb: { vb: 1 }, ve: { ve: 1 }, 'va+vb+ve': { va: 1, vb: 1, ve: 1 } })) {
    const { C, D } = misura(semi, { ...CONSIGLIO, ...extra });
    const blocc = Object.values(D).flat().reduce((s, c) => s + (c.bloccateAllenamento || 0), 0);
    console.log(`${nome}: ${Object.entries(C).map(([k, v]) => k + (v.passa ? '+' : '-')).join(' ')}  (offerte bloccate dall'allenamento: ${blocc})`);
    for (const k of ['C1', 'C2', 'C4', 'C5', 'C7']) console.log('   ' + k + ' ' + C[k].nota.split('\n')[0]);
  }
} else if (process.argv[4]) {
  const cfg = JSON.parse(process.argv[4]);
  const { C, D } = misura(semi, cfg);
  console.log(`semi ${primo}-${ultimo}, config ${JSON.stringify(cfg)}`);
  stampa(C);
  console.log('\nPer profilo (medie sui semi):');
  for (const t of TIPI) for (const p of profiliDi(cfg)) {
    const L = D[t + '/' + p];
    const m = (f) => (L.reduce((s, c) => s + f(c), 0) / L.length).toFixed(2);
    console.log(`  ${(t + '/' + p).padEnd(22)} regate/anno ${m((c) => c.anni.reduce((s, a) => s + a.regate, 0) / ANNI)}, offerte/anno ${m((c) => c.anni.reduce((s, a) => s + a.offerte, 0) / ANNI)}, titoli ${m((c) => c.titoli)}, provati ${m((c) => c.provati)}, obiettivi ${m((c) => c.obiettivi.size)}, tappe saltate/anno ${m((c) => c.anni.reduce((s, a) => s + a.saltate, 0) / ANNI)}`);
  }
  if (process.env.ESEMPIO) {
    const c = D[process.env.ESEMPIO][0];
    console.log(`\nEsempio ${process.env.ESEMPIO}, seme ${primo}: sentiero dei primi 3 anni (barca, ruolo, tipo; - = libero)`);
    for (let a = 0; a < 3; a++) console.log('  anno ' + (a + 1) + ': ' + c.sentiero.slice(a * 12, a * 12 + 12).join(' '));
    c.offerte.slice(0, 25).forEach((o) => console.log(`  anno ${o.anno + 1} ${o.tipo} ${BARCHE[o.k]} ${RUOLI[o.r]} (${o.causa}) ${o.accettata ? 'accettata' : 'no'}`));
  }
} else {
  const griglia = [];
  for (const p_bisogno of [0.15, 0.3]) for (const soglia_squadra of [40, 55]) for (const soglia_sponsor of [60, 75]) griglia.push({ p_bisogno, soglia_squadra, soglia_sponsor });
  const ris = griglia.map((cfg) => {
    const { C } = misura(semi, cfg);
    const passati = Object.values(C).filter((v) => v.passa).length;
    const cambi = Object.keys(CONSIGLIO).filter((k) => CONSIGLIO[k] !== cfg[k]).length;
    console.log(`${JSON.stringify(cfg)} passa ${passati}/9 [${Object.entries(C).map(([k, v]) => k + (v.passa ? '+' : '-')).join(' ')}] cambi ${cambi}`);
    stampa(C);
    return { cfg, passati, cambi };
  });
  ris.sort((a, b) => b.passati - a.passati || a.cambi - b.cambi);
  console.log('\nSCELTA: ' + JSON.stringify(ris[0].cfg) + ` (${ris[0].passati}/9, ${ris[0].cambi} cambi)`);
}
