// Simulazione della carriera «a numeri» (voce 185, §10 passo 1). Modello e ipotesi: MODELLO.md.
// Uso: node simula.js [primo_seme] [ultimo_seme] [config JSON opzionale]
//   senza config prova tutta la griglia; con config una sola combinazione e tutte le politiche, in dettaglio.
'use strict';

// ---- numeri a caso con seme ----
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
  r.poisson = (l) => { const L = Math.exp(-l); let k = 0, p = 1; do { k++; p *= r(); } while (p > L); return k - 1; };
  r.binom = (n, p) => { let c = 0; for (let i = 0; i < n; i++) if (r() < p) c++; return c; };
  r.shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  return r;
}

// ---- costanti del modello (ipotesi, MODELLO.md) ----
const BARCHE = ['Deriva', 'Fiocco', 'Gennaker'];
const SIGMA_REGATA = 8;
const TALENTO = { bravo: 50, medio: 40, scarso: 30 };
const PENALITA = { bravo: 0.5, medio: 1, scarso: 1.5 };
const P_SETTIMANA = 1 / 3;
const P_COMPAGNO = 0.05;
const MAX_STAGIONI = 15;
const BATTERIE = { zon: [4, 4, 4], naz: [6, 6] };

// ---- un torneo di 4 regate con lo scarto: ritorna i posti (1..n) nell'ordine degli iscritti ----
function torneo(bravure, rng) {
  const n = bravure.length, punti = bravure.map(() => []);
  for (let g = 0; g < 4; g++) {
    const t = bravure.map((b, i) => [b + rng.gauss(0, SIGMA_REGATA), i]).sort((a, b) => b[0] - a[0]);
    t.forEach(([, i], pos) => punti[i].push(pos + 1));
  }
  const tot = punti.map((p) => p.reduce((a, b) => a + b, 0) - Math.max(...p) + rng() * 0.01);
  const ord = tot.map((v, i) => [v, i]).sort((a, b) => a[0] - b[0]);
  const posto = new Array(n);
  ord.forEach(([, i], k) => { posto[i] = k + 1; });
  return posto;
}

// ---- il mondo dei rivali ----
function nuovoRivale(rng, media, sd) { return { b: rng.gauss(media, sd), resta: 5 + Math.floor(rng() * 6) }; }
function nuovoMondo(rng) {
  return BARCHE.map((_, k) => ({
    naz: Array.from({ length: 12 }, () => { const r = nuovoRivale(rng, 55 + 5 * k, 7); r.resta = 1 + Math.floor(rng() * 10); return r; }),
    zon: Array.from({ length: 12 }, () => { const r = nuovoRivale(rng, 40 + 5 * k, 7); r.resta = 1 + Math.floor(rng() * 10); return r; }),
    riserva: [],
  }));
}

function simulaCarriera(seme, tipo, politica, cfg) {
  const rng = nuovoRng(seme, Object.keys(TALENTO).indexOf(tipo));
  const rngScelte = nuovoRng(seme, 99, Object.keys(TALENTO).indexOf(tipo));
  const mondo = nuovoMondo(rng);
  const G = { giocatore: true };
  const esp = { tim: [0, 0, 0], prod: [0, 0, 0] };
  const bravura = (k) => {
    const altre = esp.tim.reduce((a, v, i) => a + (i === k ? 0 : v), 0);
    const E = esp.tim[k] + 0.5 * esp.prod[k] + 0.5 * altre;
    return TALENTO[tipo] + 15 * (1 - Math.exp(-E / 40));
  };
  const bOf = (e, k) => (e === G ? bravura(k) : e.b);

  // il giocatore entra in un circuito: il rivale più debole va in riserva; esce: torna il migliore in riserva
  function entra(k, c) {
    const L = mondo[k][c]; let w = 0;
    L.forEach((e, i) => { if (e.b < L[w].b) w = i; });
    mondo[k].riserva.push(L[w]); L[w] = G;
  }
  function esce(k) {
    for (const c of ['naz', 'zon']) {
      const i = mondo[k][c].indexOf(G);
      if (i >= 0) {
        const R = mondo[k].riserva; R.sort((a, b) => b.b - a.b);
        mondo[k][c][i] = R.length ? R.shift() : nuovoRivale(rng, 35 + 5 * k, 6);
        return c;
      }
    }
    return null;
  }
  const doveSono = (k) => (mondo[k].naz.includes(G) ? 'naz' : mondo[k].zon.includes(G) ? 'zon' : null);

  // stato della carriera
  let principale = 0; entra(0, 'zon');
  let contratto = null; /* {barca, resta, ritorno:{barca, circ}} */
  const pila = [];
  let regate = 0, gradinoPrima = 0;
  const provaBuona = [-99, -99, -99];
  const eventi = [], chiamate = [], stagioni = [];
  let primoFiocco = null, arrivo = null, eventoFioccoEntro4 = false;

  function decidi(tipoEv) {
    if (politica === 'tutto') return true;
    if (politica === 'niente') return false;
    if (politica === 'oggi') return tipoEv === 'contratto'; /* diagnosi: la carriera di oggi, solo contratti */
    if (politica === 'caso') return rngScelte() < 0.5;
    return true; /* prudente: il salto di tappa si decide fuori */
  }
  function offri(s, w, tipoEv, barca, causa, saltaTappa) {
    let si = decidi(tipoEv);
    if (politica === 'prudente' && saltaTappa) si = false;
    const ev = { s, w, tipo: tipoEv, barca, causa, accettato: si, regata: regate };
    chiamate.push(ev);
    if (tipoEv !== 'contratto') eventi.push(ev);
    if (barca === 1 && primoFiocco === null && tipoEv !== 'invito' && tipoEv !== 'compagno') primoFiocco = regate;
    return si;
  }

  for (let s = 0; s < MAX_STAGIONI && arrivo === null; s++) {
    let corro = principale; /* barca su cui corro la stagione */
    let sost = null; /* {barca, circ, rivale, posto} */
    let nEventi = 0;
    // ---- finestra 0: sostituzione ----
    if (principale < 2) {
      const k1 = principale + 1;
      const pause = [];
      for (const c of ['naz', 'zon']) mondo[k1][c].forEach((e, i) => { if (e !== G && rng() < cfg.p_pausa) pause.push([c, i]); });
      if (pause.length && gradinoPrima >= cfg.g_sost) {
        const [c, i] = pause[0];
        nEventi++;
        if (offri(s, 0, 'sostituzione', k1, `pausa di un rivale di ${BARCHE[k1]} (${c}); gradino ${gradinoPrima} l'anno prima`, false)) {
          const circPrima = doveSono(principale);
          const iPrima = mondo[principale][circPrima].indexOf(G);
          const sostituto = nuovoRivale(rng, 0, 0); /* bravura come la media del circuito */
          sostituto.b = mondo[principale][circPrima].filter((e) => e !== G).reduce((a, e) => a + e.b, 0) / 11;
          sostituto.tappabuchi = true; sostituto.resta = 99;
          mondo[principale][circPrima][iPrima] = sostituto;
          sost = { barca: k1, circ: c, rivale: mondo[k1][c][i], principaleCirc: circPrima, iPrincipale: iPrima, tappabuchi: sostituto };
          mondo[k1][c][i] = G;
          corro = k1;
          if (k1 === 1 && s < 4) eventoFioccoEntro4 = true;
        }
      }
    }
    const circ = doveSono(corro);
    const n = 12;
    const somma = new Map(mondo[corro][circ].map((e) => [e, 0]));
    let salta = false, penalitaUltima = 0, provaFatta = false, invitoFatto = false;
    for (let t = 0; t < 4; t++) {
      // tappa
      const iscritti = mondo[corro][circ].filter((e) => !(e === G && salta));
      rng.shuffle(iscritti);
      let p = 0;
      for (const dim of BATTERIE[circ]) {
        const bat = iscritti.slice(p, p + dim); p += dim;
        const posti = torneo(bat.map((e) => bOf(e, corro)), rng);
        bat.forEach((e, j) => somma.set(e, somma.get(e) + posti[j]));
      }
      if (salta) somma.set(G, somma.get(G) + BATTERIE[circ][0] + 1);
      else { regate += 4; esp.tim[corro] += 4; }
      penalitaUltima = salta ? 1 : rng.poisson(PENALITA[tipo]);
      salta = false;
      if (t === 3) break;
      // ---- finestra t+1 ----
      if (nEventi >= 2) continue;
      const ord = [...somma.entries()].sort((a, b) => a[1] - b[1]);
      const pos = ord.findIndex(([e]) => e === G) + 1;
      const gradinoOra = circ === 'zon' ? (pos <= 3 ? 1 : 0) : pos <= 3 ? 4 : pos <= 6 ? 3 : pos <= 9 ? 2 : 0;
      const rangoGen = (circ === 'naz' ? 0 : 12) + pos;
      const k1 = corro + 1;
      const settimana = rng() < P_SETTIMANA;
      const nSenza = k1 <= 2 ? rng.binom(24, cfg.p_inf) : 0;
      if (k1 <= 2 && nSenza > 0 && rangoGen <= cfg.k_prod) {
        nEventi++;
        if (offri(s, t + 1, 'prodiere', k1, `${nSenza} squadre di ${BARCHE[k1]} senza prodiere; sei ${rangoGen}° su 24 in ${BARCHE[corro]}`, settimana)) {
          regate += 4; esp.prod[k1] += 4; salta = settimana;
          if (k1 === 1 && s < 4) eventoFioccoEntro4 = true;
        }
      } else if (k1 <= 2 && !provaFatta && gradinoOra >= cfg.g_prova) {
        nEventi++; provaFatta = true;
        if (offri(s, t + 1, 'prova', k1, `gradino ${gradinoOra} in corso in ${BARCHE[corro]}`, settimana)) {
          const avv = rng.shuffle(mondo[k1].naz.filter((e) => e !== G)).slice(0, 3);
          const posti = torneo([bravura(k1), ...avv.map((e) => e.b)], rng);
          regate += 4; esp.tim[k1] += 4; salta = settimana;
          if (posti[0] <= 2) provaBuona[k1] = s;
          if (k1 === 1 && s < 4) eventoFioccoEntro4 = true;
        }
      } else if (corro >= 1 && rng() < P_COMPAGNO) {
        nEventi++;
        offri(s, t + 1, 'compagno', corro, `il prodiere lascia la squadra (${BARCHE[corro]})`, false);
      } else if (penalitaUltima === 0 && !(cfg.v1 && invitoFatto)) {
        if (cfg.v1) invitoFatto = true; /* VARIANTE v1: un invito a stagione, mai nella settimana di una tappa */
        nEventi++;
        const settInv = cfg.v1 ? false : settimana;
        if (offri(s, t + 1, 'invito', corro, `nessuna penalità nella tappa ${t + 1}`, settInv)) {
          const avv = rng.shuffle(mondo[corro][circ].filter((e) => e !== G)).slice(0, 3);
          torneo([bravura(corro), ...avv.map((e) => e.b)], rng);
          regate += 4; esp.tim[corro] += 4; salta = settInv;
        }
      }
    }
    // ---- fine stagione ----
    const ord = [...somma.entries()].sort((a, b) => a[1] - b[1] + (rng() - 0.5) * 1e-6);
    const pos = ord.findIndex(([e]) => e === G) + 1;
    let titolo = false;
    if (circ === 'naz' && pos <= 6) {
      const fin = ord.slice(0, 6).map(([e]) => e);
      const posti = torneo(fin.map((e) => bOf(e, corro)), rng);
      titolo = posti[fin.indexOf(G)] === 1;
      regate += 4; esp.tim[corro] += 4;
    }
    const gradino = circ === 'zon' ? (pos <= 3 ? 1 : 0) : (pos <= 3 || titolo) ? 4 : pos <= 6 ? 3 : pos <= 9 ? 2 : 0;
    stagioni.push({ s, barca: corro, circ, pos, gradino, eventi: nEventi });
    // salite e discese nel circuito corso (il tappabuchi non sale e non scende)
    function scambia(k, ordZon, ordNaz) {
      const su = ordZon.filter((e) => !e.tappabuchi).slice(0, 3);
      const giu = ordNaz.filter((e) => !e.tappabuchi).slice(-3);
      for (let j = 0; j < 3; j++) {
        const a = mondo[k].zon.indexOf(su[j]), b = mondo[k].naz.indexOf(giu[j]);
        mondo[k].zon[a] = giu[j]; mondo[k].naz[b] = su[j];
      }
    }
    for (let k = 0; k < 3; k++) {
      const voto = (e, c) => (k === corro && c === circ ? somma.get(e) : -(bOf(e, k) + rng.gauss(0, 4)));
      const oz = [...mondo[k].zon].sort((a, b) => voto(a, 'zon') - voto(b, 'zon'));
      const on = [...mondo[k].naz].sort((a, b) => voto(a, 'naz') - voto(b, 'naz'));
      scambia(k, oz, on);
    }
    // fine della sostituzione: il rivale torna, il giocatore torna al suo posto
    if (sost) {
      const c = doveSono(sost.barca);
      mondo[sost.barca][c][mondo[sost.barca][c].indexOf(G)] = sost.rivale;
      for (const cc of ['naz', 'zon']) {
        const i = mondo[principale][cc].indexOf(sost.tappabuchi);
        if (i >= 0) mondo[principale][cc][i] = G;
      }
    }
    // contratto sulla barca dopo, o per restare sulla barca della sostituzione
    let mosso = false;
    const k1 = corro + 1;
    const meritaSu = (kk) => gradino === 4 || (gradino >= 3 && provaBuona[kk] >= s - 1);
    if (sost && meritaSu(sost.barca) && (gradino === 4 || provaBuona[sost.barca] >= s - 1)) {
      if (offri(s, 4, 'contratto', sost.barca, `gradino ${gradino} da sostituto in ${BARCHE[sost.barca]}`, false)) {
        pila.push({ barca: principale, circ: doveSono(principale) });
        esce(principale); entra(sost.barca, c2(gradino)); principale = sost.barca;
        contratto = { barca: principale, resta: 2 }; mosso = true;
        if (principale === 2) arrivo = regate;
      }
    } else if (!sost && k1 <= 2 && meritaSu(k1)) {
      if (offri(s, 4, 'contratto', k1, `gradino ${gradino} in ${BARCHE[corro]}${gradino < 4 ? ' e prova buona' : ''}`, false)) {
        pila.push({ barca: principale, circ: doveSono(principale) });
        esce(principale); entra(k1, cfg.v2 && esp.tim[k1] + esp.prod[k1] >= cfg.v2 ? 'naz' : 'zon'); principale = k1; /* VARIANTE v2: con esperienza sulla barca nuova si parte dal nazionale */
        contratto = { barca: k1, resta: 2 }; mosso = true;
        if (k1 === 2) arrivo = regate;
      }
    }
    function c2(g) { return g >= 2 ? 'naz' : 'zon'; }
    if (!mosso && contratto && !sost) {
      contratto.resta--;
      if (contratto.resta <= 0) {
        if (gradino >= 2) contratto.resta = 2;
        else {
          const r = pila.pop();
          esce(principale); entra(r.barca, r.circ); principale = r.barca;
          contratto = r.barca === 0 ? null : { barca: r.barca, resta: 2 };
        }
      }
    }
    if (!sost) gradinoPrima = gradino;
    // i rivali crescono e smettono
    for (let k = 0; k < 3; k++) {
      for (const c of ['naz', 'zon']) {
        mondo[k][c].forEach((e, i) => {
          if (e === G) return;
          e.b += 1; e.resta--;
          if (e.resta <= 0) mondo[k][c][i] = null;
        });
      }
      for (let i = 0; i < 12; i++) if (mondo[k].zon[i] === null) mondo[k].zon[i] = nuovoRivale(rng, 35 + 5 * k, 6);
      for (let i = 0; i < 12; i++) {
        if (mondo[k].naz[i] === null) {
          const oz = mondo[k].zon.filter((e) => e !== G).sort((a, b) => b.b - a.b)[0];
          mondo[k].zon[mondo[k].zon.indexOf(oz)] = nuovoRivale(rng, 35 + 5 * k, 6); mondo[k].naz[i] = oz;
        }
      }
    }
  }
  return { primoFiocco, arrivo, regate, eventi, chiamate, stagioni, eventoFioccoEntro4, regateEventi: eventi.filter((e) => e.accettato && e.tipo !== 'compagno').length * 4 + stagioni.filter((x, i) => x.barca !== (stagioni[i].principale ?? x.barca)).length * 0, ritorni: chiamate.length };
}

// ---- criteri E1-E6 (PROPOSTA-CARRIERA-A-EVENTI.md §6) ----
function quantile(a, q) { const b = [...a].sort((x, y) => x - y); return b[Math.min(b.length - 1, Math.floor(q * b.length))]; }
function misura(semi, cfg, dettaglio) {
  const R = {};
  for (const tipo of ['bravo', 'medio', 'scarso']) for (const pol of ['tutto', 'niente', 'prudente', 'caso']) {
    if (!dettaglio && (pol === 'prudente' || pol === 'caso')) continue;
    R[tipo + '/' + pol] = semi.map((s) => simulaCarriera(s, tipo, pol, cfg));
  }
  const C = {};
  // E1
  const bt = R['bravo/tutto'];
  const e1 = bt.filter((c) => c.primoFiocco !== null && c.primoFiocco >= 12 && c.primoFiocco <= 25).length / bt.length;
  C.E1 = { valore: e1, passa: e1 >= 0.8, nota: `prima chiamata sul Fiocco fra 12 e 25 regate: ${(100 * e1).toFixed(1)}% (mediana ${quantile(bt.map((c) => c.primoFiocco ?? 9999), 0.5)}, mai: ${bt.filter((c) => c.primoFiocco === null).length})` };
  // E2
  let maxEv = 0; const e2 = {};
  for (const tipo of ['bravo', 'medio']) {
    const st = R[tipo + '/tutto'].flatMap((c) => c.stagioni);
    st.forEach((x) => { maxEv = Math.max(maxEv, x.eventi); });
    e2[tipo] = st.filter((x) => x.eventi >= 1).length / st.length;
  }
  for (const c of [...R['scarso/tutto'], ...R['bravo/niente'], ...R['medio/niente']]) c.stagioni.forEach((x) => { maxEv = Math.max(maxEv, x.eventi); });
  C.E2 = { valore: Math.min(e2.bravo, e2.medio), passa: maxEv <= 2 && e2.bravo >= 0.6 && e2.medio >= 0.6, nota: `max ${maxEv} eventi a stagione; stagioni con almeno un evento: bravo ${(100 * e2.bravo).toFixed(1)}%, medio ${(100 * e2.medio).toFixed(1)}%` };
  // E3
  const e3 = {};
  for (const tipo of ['bravo', 'medio']) {
    let conRif = 0, ok = 0;
    for (const c of R[tipo + '/niente']) {
      const rif = c.chiamate.find((x) => !x.accettato);
      if (!rif) continue;
      conRif++;
      if (c.chiamate.some((x) => x !== rif && (x.s > rif.s || (x.s === rif.s && x.w > rif.w)) && x.s <= rif.s + 2)) ok++;
    }
    e3[tipo] = { conRif, quota: conRif ? ok / conRif : 0 };
  }
  C.E3 = { valore: Math.min(e3.bravo.quota, e3.medio.quota), passa: e3.bravo.quota >= 0.9 && e3.medio.quota >= 0.9 && e3.bravo.conRif > 0 && e3.medio.conRif > 0, nota: `bravo ${(100 * e3.bravo.quota).toFixed(1)}% su ${e3.bravo.conRif} carriere con un rifiuto, medio ${(100 * e3.medio.quota).toFixed(1)}% su ${e3.medio.conRif}` };
  // E4
  const med = quantile(bt.map((c) => c.arrivo ?? Infinity), 0.5);
  C.E4 = { valore: med, passa: med >= 60 && med <= 80, nota: `mediana regate fino al Gennaker da timoniere: ${med} (25%: ${quantile(bt.map((c) => c.arrivo ?? Infinity), 0.25)}, 75%: ${quantile(bt.map((c) => c.arrivo ?? Infinity), 0.75)}; non arrivati in 15 stagioni ${bt.filter((c) => c.arrivo === null).length})` };
  // E5
  const tutti = Object.values(R).flat().flatMap((c) => c.eventi);
  const conCausa = tutti.filter((e) => typeof e.causa === 'string' && e.causa.length > 0).length;
  C.E5 = { valore: tutti.length, passa: tutti.length >= 100 && conCausa === tutti.length, nota: `${conCausa} eventi su ${tutti.length} con la causa scritta` };
  // E6
  const sc = R['scarso/tutto'];
  const e6 = sc.filter((c) => c.eventoFioccoEntro4).length / sc.length;
  C.E6 = { valore: e6, passa: e6 >= 0.5, nota: `scarso con un evento corso sul Fiocco entro 4 stagioni: ${(100 * e6).toFixed(1)}%` };
  return { C, R };
}

function riassuntoPolitiche(R) {
  const righe = [];
  for (const [chiave, cc] of Object.entries(R)) {
    const arr = cc.map((c) => c.arrivo ?? Infinity);
    const ev = cc.flatMap((c) => c.eventi);
    const per = {};
    ev.forEach((e) => { per[e.tipo] = (per[e.tipo] || 0) + 1; });
    const acc = ev.filter((e) => e.accettato).length;
    const fiocco = cc.filter((c) => c.stagioni.some((x) => x.barca >= 1)).length;
    righe.push(`${chiave.padEnd(16)} arrivati al Gennaker ${String(cc.filter((c) => c.arrivo !== null).length).padStart(3)}/${cc.length}, mediana regate ${String(quantile(arr, 0.5)).padStart(8)}, ` +
      `con stagioni sul Fiocco ${String(fiocco).padStart(3)}, eventi ${ev.length} (accettati ${acc}) ${JSON.stringify(per)}`);
  }
  return righe.join('\n');
}

// ---- diagnosi (dopo la conferma, non cambia i criteri) ----
if (process.env.DIAGNOSI) {
  const base = { g_prova: 2, k_prod: 6, p_inf: 0.01, p_pausa: 0.02, g_sost: 3 };
  const varianti = { base, v1: { ...base, v1: true }, v2: { ...base, v2: 8 }, v3: { ...base, k_prod: 24 }, tutte: { ...base, v1: true, v2: 8, k_prod: 24 } };
  for (const [nome, cfg] of Object.entries(varianti)) {
    const { C } = misura(Array.from({ length: 200 }, (_, i) => i + 1), cfg, false);
    console.log(`${nome}: ` + Object.entries(C).map(([k, v]) => `${k}${v.passa ? '+' : '-'}`).join(' '));
    ['E1', 'E4', 'E6'].forEach((k) => console.log('   ' + C[k].nota));
  }
  const cfg = base;
  for (const tipo of ['bravo', 'medio']) for (const pol of ['oggi', 'prudente', 'tutto']) {
    const cc = Array.from({ length: 200 }, (_, i) => simulaCarriera(i + 1, tipo, pol, cfg));
    const arr = cc.filter((c) => c.arrivo !== null);
    const med = (f) => quantile(arr.map(f), 0.5);
    const stZon = (c) => c.stagioni.filter((x) => x.circ === 'zon').length;
    const stNaz = (c) => c.stagioni.filter((x) => x.circ === 'naz').length;
    const torni = (c) => c.stagioni.filter((x, i) => i > 0 && x.barca < c.stagioni[i - 1].barca).length;
    const evR = (c) => c.eventi.filter((e) => e.accettato && e.tipo !== 'compagno').length * 4;
    console.log(`${tipo}/${pol}: arrivati ${arr.length}/200; mediane fra gli arrivati: regate ${med((c) => c.arrivo)}, stagioni ${med((c) => c.stagioni.length)} (zonale ${med(stZon)}, nazionale ${med(stNaz)}), regate negli eventi ${med(evR)}, discese di barca ${med(torni)}; prima chiamata sul Fiocco mediana ${quantile(cc.map((c) => c.primoFiocco ?? 9999), 0.5)}`);
  }
  process.exit(0);
}
// ---- principale ----
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const semi = Array.from({ length: ultimo - primo + 1 }, (_, i) => primo + i);
const PROPOSTA = { g_prova: 2, k_prod: 6, p_inf: 0.01, p_pausa: 0.02, g_sost: 3 };
if (process.argv[4]) {
  const cfg = JSON.parse(process.argv[4]);
  const { C, R } = misura(semi, cfg, true);
  console.log(`semi ${primo}-${ultimo}, config ${JSON.stringify(cfg)}`);
  for (const [k, v] of Object.entries(C)) console.log(`${k} ${v.passa ? 'PASSA' : 'NO   '} ${v.nota}`);
  console.log(riassuntoPolitiche(R));
  if (process.env.ESEMPIO) {
    const c = R['bravo/tutto'][0];
    console.log('\nEsempio, bravo/tutto seme ' + primo + ':');
    c.stagioni.forEach((x) => console.log(`  stagione ${x.s + 1}: ${BARCHE[x.barca]} ${x.circ} ${x.pos}° gradino ${x.gradino}`));
    c.chiamate.forEach((e) => console.log(`  s${e.s + 1} f${e.w} ${e.tipo} ${BARCHE[e.barca]} (${e.causa}) ${e.accettato ? 'accettato' : 'rifiutato'}, regata ${e.regata}`));
  }
} else {
  const griglia = [];
  for (const g_prova of [2, 3]) for (const k_prod of [6, 12]) for (const p_inf of [0.01, 0.02]) for (const p_pausa of [0.02, 0.04]) for (const g_sost of [2, 3]) griglia.push({ g_prova, k_prod, p_inf, p_pausa, g_sost });
  const risultati = griglia.map((cfg) => {
    const { C } = misura(semi, cfg, false);
    const passati = Object.values(C).filter((v) => v.passa).length;
    const cambi = Object.keys(PROPOSTA).filter((k) => PROPOSTA[k] !== cfg[k]).length;
    console.log(`${JSON.stringify(cfg)} passa ${passati}/6 [${Object.entries(C).map(([k, v]) => k + (v.passa ? '+' : '-')).join(' ')}] cambi ${cambi}`);
    Object.entries(C).forEach(([k, v]) => console.log(`    ${k} ${v.nota}`));
    return { cfg, passati, cambi };
  });
  risultati.sort((a, b) => b.passati - a.passati || a.cambi - b.cambi);
  console.log('\nSCELTA: ' + JSON.stringify(risultati[0].cfg) + ` (${risultati[0].passati}/6, ${risultati[0].cambi} parametri cambiati)`);
}
