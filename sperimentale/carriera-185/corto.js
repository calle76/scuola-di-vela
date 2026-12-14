// Simulazione della carriera con l'anno corto (voce 185, terza forma). Modello e ipotesi: MODELLO-CORTO.md.
// Uso: node corto.js [primo_seme] [ultimo_seme] [config JSON]   (senza config: la griglia di MODELLO-CORTO.md)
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

// ---- costanti (ipotesi, MODELLO-CORTO.md) ----
const BARCHE = ['Deriva', 'Fiocco', 'Gennaker'];
const TALENTO = { bravo: 50, medio: 40, scarso: 30 };
const TAPPE = [2, 4, 7, 9];
const FINALE = 11;
const ANNI = 10;
const N = 16;
const RIVALI_SINGOLA = 5; /* 13 dic, Ale: «non abbiamo regate da 8 barche»: la regata singola è da 6 barche come torneo e Allenamento del gioco (prima 7 rivali) */
const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
const SALGONO = ['ambizioso', 'audace', 'stabile', 'completista', 'curioso'];
const TIPI = ['bravo', 'medio', 'scarso'];

// posti (1 = primo) dopo nRegate con la somma dei piazzamenti, senza scarto
function corsa(bravure, rng, nRegate) {
  const tot = bravure.map(() => 0);
  for (let g = 0; g < nRegate; g++) {
    bravure.map((b, i) => [b + rng.gauss(0, 8), i]).sort((a, b) => b[0] - a[0]).forEach(([, i], p) => { tot[i] += p + 1; });
  }
  const ord = tot.map((v, i) => [v + rng() * 0.01, i]).sort((a, b) => a[0] - b[0]);
  const posto = new Array(bravure.length);
  ord.forEach(([, i], p) => { posto[i] = p + 1; });
  return posto;
}

function simula(seme, tipo, profilo, cfg) {
  const rs = nuovoRng(seme, 77, TIPI.indexOf(tipo), PROFILI.indexOf(profilo));
  const sub = (...p) => nuovoRng(seme, TIPI.indexOf(tipo), 1000, ...p); /* un flusso per ogni sorteggio del mondo */
  const r0 = sub(0);
  const SEI = !!cfg.sei, NN = SEI ? 18 : N, TP = SEI ? [3, 6, 9] : TAPPE, NA = SEI ? 6 : ANNI; /* 14 dic sera (PROPOSTA-SEMPRE-SEI.md): 18 per barca, gruppi da 6, 3 tappe, scarto, 6 anni */
  const gara = (brav, rng) => { const p = new Array(brav.length); brav.map((b, i) => [b + rng.gauss(0, 8), i]).sort((a, b) => b[0] - a[0]).forEach(([, i], k) => { p[i] = k + 1; }); return p; }; /* una regata: posto di ognuno */
  const mondo = [0, 1, 2].map((k) => Array.from({ length: NN }, () => ({ b: r0.gauss(47 + (cfg.dm || 0) + (cfg.passo === undefined ? 5 : cfg.passo) * k, 9), resta: 1 + Math.floor(r0() * 10) })));
  const reg = [[0, 0], [0, 0], [0, 0]];
  const rep = [[0, 0], [0, 0], [0, 0]];
  let affid = 100, regate = 0, anno = 0;
  const mia = [null, null, null];
  const titoloAnno = [-9, -9, -9], ultimo = [-9, -9, -9];
  const titoli = new Set(), finali = new Set();
  const portaAnno = [[-9, -9], [-9, -9], [-9, -9]]; /* singole v2: anno in cui una porta è andata bene (fra i primi 2) */
  let campProm = null, evPrima = new Set(), ritGiu = null; /* ritGiu: il Coach consiglia di tornare un anno sotto (14 dic) */
  let _x = 0; /* 14 dic: offerta promessa dal campione; tipi di eventi dell'anno prima */
  const V2 = cfg.singole === 2; /* PROPOSTA-SINGOLE.md: porte e albo al posto di prova, prestito, trofeo e rimedio */
  const R = { seme, tipo, profilo, anni: [], stagioni: [], offerte: [], posti: [], fin: [], tit: [], pos: [], contattoAlto: null, sing: [], trofei: 0, singole: 0, notato: 0, mollate: 0, affid: [], fortune: 0, sfortune: 0 };

  const bravura = (k, r) => {
    let E = reg[k][r] + 0.5 * reg[k][1 - r];
    for (let j = 0; j < 3; j++) if (j !== k) E += (cfg.trasf === undefined ? 0.5 : cfg.trasf) * (reg[j][0] + reg[j][1]); /* 14 dic: trasf, passo: ogni barca giocabile come la Deriva */
    return TALENTO[tipo] + 15 * (1 - Math.exp(-E / cfg.tau));
  };
  const media = (k) => mondo[k].filter((e) => !e.g).reduce((s, e) => s + e.b, 0) / mondo[k].filter((e) => !e.g).length;
  const forza = (k, r, comp) => (comp === undefined ? (r === 0 ? bravura(k, 0) : cfg.pari ? bravura(k, 1) : (media(k) + bravura(k, 1)) / 2) : r === 0 ? bravura(k, 0) + 0.25 * (comp - (cfg.pari ? bravura(k, 0) : media(k))) : (comp + bravura(k, 1)) / 2) /* pari (14 dic): il compagno e' del tuo livello */; /* comp: un compagno diverso dalla media (14 dic, campione e sostituto; da timoniere pesa un quarto, ipotesi) */
  const bravi = (k) => mondo[k].filter((e) => !e.g).map((e) => e.b).sort((a, b) => a - b);
  const visib = (k, r) => {
    let v = Math.max(rep[k][r], 0.8 * rep[k][1 - r]);
    if (k > 0) v = Math.max(v, 0.8 * Math.max(rep[k - 1][0], rep[k - 1][1]));
    return v;
  };
  const aggiorna = (k, r, perf, peso) => { rep[k][r] += peso * (perf - rep[k][r]); };
  const conta = (k, r, n) => { reg[k][r] += n; regate += n; ultimo[k] = anno; if (k > 0 && R.contattoAlto === null) R.contattoAlto = anno; };
  const val = (o) => o.k * 10 + (o.r === 0 ? 5 : 0);
  /* da prodiere: il risultato vero con la barca (compagno + giocatore), la reputazione dalla regata rifatta con la sola bravura del giocatore (a2) */
  const regataMia = (bravureAltri, k, r, seed, nRegate, comp) => {
    const pos = corsa([forza(k, r, comp), ...bravureAltri], nuovoRng(...seed), nRegate)[0];
    const posRep = r === 1 ? corsa([bravura(k, 1), ...bravureAltri], nuovoRng(...seed), nRegate)[0] : pos;
    return [pos, posRep];
  };

  for (anno = 0; anno < NA; anno++) {
    const A = { regate: 0, singole: 0, mollate: 0 };
    const reg0 = regate;
    const fid = !cfg.vaffid || affid >= cfg.soglia_affid;
    const extra = cfg.vaffid ? (100 - affid) * 0.5 : 0;

    // ---- sfortuna ----
    for (const k of [1, 2]) if (mia[k] && sub(12, anno, k)() < cfg.p_sfortuna) {
      R.posti.push({ k, dal: mia[k].dal, fine: anno - 1, come: 'sfortuna', perFortuna: mia[k].fortuna, causa: 'la squadra ha chiuso, o lo sponsor ha tagliato, o il posto è andato a un altro: non dipende da te' });
      mia[k] = null; R.sfortune++;
    }
    // ---- offerte di stagione ----
    const off = [{ k: 0, r: 0, tipo: 'circolo' }];
    for (const k of [1, 2]) if (mia[k] && fid) off.push({ k, r: rep[k][0] >= rep[k][1] ? 0 : 1, tipo: 'barca' });
    for (const k of [1, 2]) for (const r of [0, 1]) {
      if (off.some((o) => o.tipo === 'barca' && o.k === k && o.r === r)) continue;
      const sponsor = k === 2 && r === 0;
      const soglia = sponsor ? 75 : r === 0 ? 65 : 55;
      const notato = r === 0 && fid && (titoloAnno[k - 1] === anno - 1 || Math.max(rep[k - 1][0], rep[k - 1][1]) >= (V2 && cfg.notato_rep !== undefined ? cfg.notato_rep : 80)); /* revisione: come la specifica; strada 1: soglia provabile */
      const promessa = V2 && portaAnno[k][r] === anno - 1; /* singole v2: la porta andata bene apre l'offerta */
      const aperta = promessa && (fid || (!!cfg.porta_affid && sub(16, anno, k, r)() < affid / 100)); /* Ale: con l'affidabilità bassa la promessa «potrebbe» non valere */
      const corso = V2 && reg[k][r] > 0 ? 5 : 0; /* singole v2: ruolo già corso su quella barca */
      const vOff = V2 && cfg.peso_sotto !== undefined ? Math.max(rep[k][r], 0.8 * rep[k][1 - r], cfg.peso_sotto * Math.max(rep[k - 1][0], rep[k - 1][1])) : visib(k, r); /* strada 1 (Ale): la barca sotto conta meno per le squadre */
      if (notato || aperta || vOff + corso + sub(1, anno, k, r).gauss(0, 8) >= soglia + extra) off.push({ k, r, tipo: sponsor ? 'sponsor' : 'squadra' });
    }
    if (cfg.campione && campProm && campProm.anno === anno - 1 && !mia[campProm.k]) { const kc = campProm.k, rc = kc === 2 ? 0 : 1; if (!off.some((o) => o.k === kc && o.r === rc)) { off.push({ k: kc, r: rc, tipo: kc === 2 ? 'sponsor' : 'squadra', campione: true }); campProm.offerta = true; } } /* 14 dic, Ale: il circolo ti propone al Fiocco, uno sponsor al Gennaker */
    let fortunaS = null; /* Ale, 13 dic: la fortuna porta una regata sola sulla barca sopra, non una stagione */
    if (cfg.fortuna_stagione) { const kl = anno > 0 ? +R.stagioni[anno - 1][0] : 0, ka = kl + 1; if (ka <= 2 && !mia[ka] && R.stagioni.filter((x) => +x[0] === kl).length >= (ka === 1 ? 2 : 1) && (titoli.has(kl) || reg[ka][0] + reg[ka][1] > 0)) R.fsEleg = (R.fsEleg || 0) + 1; } /* solo per la misura F2 */
      if (sub(13, anno)() < cfg.p_fortuna) {
      const top = Math.max(0, ...[0, 1, 2].filter((k) => reg[k][0] + reg[k][1] > 0 || mia[k]));
      const kf = Math.min(2, top + 1);
      if (V2 && cfg.fortuna_singola) {
        const kl = anno > 0 ? +R.stagioni[anno - 1][0] : 0, ka = kl + 1; /* 14 dic, Ale: la stagione di fortuna dal 3° anno in Deriva o dal 2° sul Fiocco, con un titolo o con esperienza lassù */
        const req = cfg.fortuna_stagione && ka <= 2 && !mia[ka] && R.stagioni.filter((x) => +x[0] === kl).length >= (ka === 1 ? 2 : 1) && (titoli.has(kl) || reg[ka][0] + reg[ka][1] > 0);
        if (req) { const rf = sub(15, anno)() < 0.5 ? 0 : 1; off.push({ k: ka, r: rf, tipo: ka === 2 && rf === 0 ? 'sponsor' : 'squadra', fortuna: true }); (R.fs = R.fs || []).push({ anno, kl, via: titoli.has(kl) ? 'titolo' : 'esperienza' }); }
        else if (top < 2 && !mia[kf]) fortunaS = { k: kf, r: sub(15, anno)() < 0.5 ? 0 : 1, tipo: 'fortuna' };
      } else
      if (top < 2 && !mia[kf]) { /* revisione: la fortuna porta sopra la più alta mai provata */ const rf = sub(15, anno)() < 0.5 ? 0 : 1; off.push({ k: kf, r: rf, tipo: kf === 2 && rf === 0 ? 'sponsor' : 'squadra', fortuna: true }); }
    }
    off.forEach((o) => R.offerte.push({ ...o, anno }));

    // ---- scelta della stagione (una sola) ----
    const casa = Math.max(0, ...[1, 2].filter((k) => mia[k]));
    const massimo = (L) => [...L].sort((a, b) => val(b) - val(a) || (a.fortuna ? 1 : 0) - (b.fortuna ? 1 : 0))[0];
    let scelta;
    if (profilo === 'audace') scelta = massimo(off);
    else if (profilo === 'ambizioso') scelta = [...off].sort((a, b) => (a.r - b.r) || (b.k - a.k))[0]; /* prima il timone, poi la barca più alta (corretto dopo le frequenze di base: era uguale all'audace) */
    else if (profilo === 'prudente') scelta = [...off.filter((o) => o.k <= casa || forza(o.k, o.r) >= media(o.k))].sort((a, b) => (a.r - b.r) || (b.k - a.k))[0] || off[0]; /* revisione: come l'ambizioso, col filtro */
    else if (profilo === 'stabile' || profilo === 'completista') {
      const fatto = profilo === 'stabile' ? titoli : finali;
      scelta = massimo(off.filter((o) => o.k <= casa || (o.k === casa + 1 && fatto.has(casa))));
    } else if (profilo === 'curioso') scelta = massimo(off.filter((o) => reg[o.k][o.r] === 0)) || massimo(off);
    else if (profilo === 'caso') scelta = off[Math.floor(rs() * off.length)];
    else scelta = off[0];
    if (cfg.ritmo && ritGiu && ritGiu.anno === anno - 1) { /* 14 dic, Ale: «se uno va troppo veloce il Coach consiglia di rimanere» */
      const og = off.find((o) => o.k === ritGiu.k);
      if (og) { og.coach = true; ritGiu.offerta = true; if (['prudente', 'completista', 'stabile'].includes(profilo)) scelta = og; if (scelta === og) ritGiu.seguito = true; }
    }
    let ks = scelta.k, rr = scelta.r;
    for (const k of [1, 2]) if (mia[k] && ks !== k) {
      R.posti.push({ k, dal: mia[k].dal, fine: anno - 1, come: ks > k ? 'salito' : fid ? 'lasciato' : 'mollato', perFortuna: mia[k].fortuna });
      mia[k] = null;
    }
    if (ks > 0 && !mia[ks] && scelta.tipo !== 'circolo') mia[ks] = { dal: anno, storte: 0, fortuna: !!scelta.fortuna };
    if (scelta.fortuna) R.fortune++;
    R.stagioni.push(`${ks}${rr}`);

    // ---- il campionato: il giocatore prende il posto del più debole ----
    let L = mondo[ks];
    let w0 = 0; L.forEach((e, i) => { if (e.b < L[w0].b) w0 = i; });
    let tolto = L[w0]; const me = { g: true }; L[w0] = me;
    let somma = new Map(L.map((e) => [e, 0]));
    const rk = sub(40, anno); let spareggio = new Map(L.map((e) => [e, rk()])); /* revisione: i pari merito si decidono a sorte, non con l'ordine dell'elenco */
    let pt = new Map(L.map((e) => [e, []])), vinte = new Map(); /* SEI: punti di ogni regata (7 = non corsa) e scontri diretti */
    const netto = (e) => { const a = pt.get(e); return a.reduce((t, x) => t + x, 0) - (a.length ? Math.max(...a) : 0); }; /* F15 A2.1: uno scarto */
    const dir = (a, b) => (vinte.get(a) && vinte.get(a).get(b)) || 0;
    const passoPari = (a, b) => { /* il primo passo che separa due barche a pari punti: F15 A8.1, A8.2, scontri diretti, sorteggio */
      const sa = [...pt.get(a)].sort((x, y) => x - y).slice(0, -1), sb = [...pt.get(b)].sort((x, y) => x - y).slice(0, -1);
      for (let i = 0; i < sa.length; i++) if (sa[i] !== sb[i]) return ['A8.1', sa[i] - sb[i]];
      const ra = pt.get(a), rb = pt.get(b);
      for (let i = ra.length - 1; i >= 0; i--) if (ra[i] !== rb[i]) return ['A8.2', ra[i] - rb[i]];
      const h = dir(a, b) - dir(b, a); if (h) return ['diretti', -h];
      return ['sorteggio', spareggio.get(a) - spareggio.get(b)];
    };
    const perClassifica = (a, b) => SEI ? (netto(a) - netto(b) || passoPari(a, b)[1]) : somma.get(a) - somma.get(b) || spareggio.get(a) - spareggio.get(b);
    const tappaSei = (Lc, wt, tag, gioco, comp) => { /* una tappa: gruppi da 6, 2 regate; gioco = regate corse dal giocatore (0, 1, 2) se è in Lc */
      const ord = sub(5, anno, wt, 70 + tag).shuffle([...Lc]); const mie = [], mieRep = [];
      for (let nb = 0; nb * 6 < ord.length; nb++) {
        const grp = ord.slice(nb * 6, nb * 6 + 6);
        for (let g = 0; g < 2; g++) {
          const inA = grp.filter((e) => e !== me || gioco > g);
          const seed = [seme, TIPI.indexOf(tipo), 1000, 71, anno, wt, tag, nb, g];
          const posti = gara(inA.map((e) => (e === me ? forza(ks, rr, comp) : e.b)), nuovoRng(...seed));
          inA.forEach((e, i) => pt.get(e).push(posti[i]));
          if (grp.includes(me) && !inA.includes(me)) pt.get(me).push(7); /* F15 A5.2 contato sul gruppo: semplificazione nostra */
          inA.forEach((e, i) => inA.forEach((f, j) => { if (posti[i] < posti[j]) { if (!vinte.has(e)) vinte.set(e, new Map()); vinte.get(e).set(f, (vinte.get(e).get(f) || 0) + 1); } }));
          const im = inA.indexOf(me);
          if (im >= 0) { mie.push(posti[im]); mieRep.push(rr === 1 ? gara(inA.map((e) => (e === me ? bravura(ks, 1) : e.b)), nuovoRng(...seed))[im] : posti[im]); }
        }
      }
      return { mie, rep: mieRep.length ? mieRep.reduce((t, x) => t + x, 0) / mieRep.length : null };
    };

    // ---- regate singole dell'anno ----
    const sing = [];
    let rinnovo = false; /* richiesta della squadra corsa: quest'anno la stagione storta non conta */
    const finestra = (...p) => 1 + Math.floor(sub(30, anno, ...p)() * 10);
    if (V2) {
      /* porte: la prova di prima, più il prestito di prima solo verso l'alto; possono cadere su una tappa */
      if (ks < 2 && sub(20, anno)() < (cfg.p_porta !== undefined ? cfg.p_porta : 0.5)) { const kp = ks + 1, rp = sub(21, anno)() < 0.5 ? 0 : 1; if (visib(kp, rp) >= 30) sing.push({ k: kp, r: rp, tipo: 'porta', w: cfg.porta_tappa ? TP[Math.floor(sub(30, anno, 1)() * TP.length)] : finestra(1) }); }
      for (const k of [1, 2]) if (k > ks && !(cfg.una_porta && sing.some((x) => x.tipo === 'porta')) && sub(22, anno, k)() < 0.3 && visib(k, 1) >= 20) sing.push({ k, r: 1, tipo: 'porta', w: cfg.porta_tappa ? TP[Math.floor(sub(30, anno, 2, k)() * TP.length)] : finestra(2, k) });
      /* albo: trofeo sulla barca della stagione, nell'altro ruolo dove c'è, mai su una tappa */
      const LIBERE = [1, 3, 5, 6, 8, 10];
      if (sub(23, anno)() < 0.4) { const ra = ks > 0 ? 1 - rr : 0; sing.push({ k: ks, r: ra, tipo: 'albo', w: LIBERE[Math.floor(sub(30, anno, 3)() * LIBERE.length)] }); }
      if (fortunaS && fortunaS.k > ks) {
        let fs = fortunaS;
        if (cfg.fortuna_meriti) { /* 14 dic, Ale: due barche sopra la stagione solo con un merito sulla barca in mezzo */
          const merito = finali.has(fs.k - 1) || Math.max(rep[fs.k - 1][0], rep[fs.k - 1][1]) >= cfg.fortuna_meriti;
          if (fs.k > ks + 1 && !merito) fs = { ...fs, k: ks + 1 };
          (R.fm = R.fm || []).push({ anno, ks, k: fs.k, merito });
        }
        sing.push({ ...fs, w: LIBERE[Math.floor(sub(30, anno, 4)() * LIBERE.length)] });
      }
      if (cfg.giu && ks > 0 && sub(25, anno)() < cfg.giu) { /* 14 dic, Ale: singole verso il basso, con un perché */
        const lib = LIBERE.filter((w) => !sing.some((x) => x.w === w));
        const kg = ks - 1, rg = kg > 0 && rep[kg][1] > rep[kg][0] ? 1 : 0;
        if (lib.length) sing.push({ k: kg, r: rg, tipo: mia[ks] && sub(26, anno)() < 0.5 ? 'richiesta' : 'consiglio', tua: !!mia[ks], w: lib[Math.floor(sub(30, anno, 5)() * lib.length)] });
      }
    } else if (ks < 2 && sub(20, anno)() < 0.5) { const kp = ks + 1, rp = sub(21, anno)() < 0.5 ? 0 : 1; if (visib(kp, rp) >= 30) sing.push({ k: kp, r: rp, tipo: 'prova', w: finestra(1) }); }
    if (!V2) for (const k of [1, 2]) if (k !== ks && sub(22, anno, k)() < 0.3 && visib(k, 1) >= 20) sing.push({ k, r: 1, tipo: 'prestito', w: finestra(2, k) });
    if (!V2 && sub(23, anno)() < 0.4) {
      let bk = 0, br = 0;
      for (let k = 0; k < 3; k++) for (let r = 0; r < 2; r++) if (rep[k][r] > rep[bk][br]) { bk = k; br = r; }
      if (rep[bk][br] >= 25) sing.push({ k: bk, r: br, tipo: 'trofeo', w: finestra(3) });
    }

    if (V2 && cfg.campione && ks < 2 && !mia[ks + 1] && R.stagioni.filter((x) => +x[0] === ks).length - 1 >= 1 && sub(50, anno)() < cfg.campione) { /* 14 dic, Ale: un campione ti vuole a bordo */
      const lib = [1, 3, 5, 6, 8, 10].filter((w) => !sing.some((x) => x.w === w));
      if (lib.length) sing.push({ k: ks + 1, r: 1, tipo: 'campione', w: lib[Math.floor(sub(30, anno, 6)() * lib.length)] });
    }
    if (V2 && cfg.assente && ks > 0 && sub(51, anno)() < cfg.assente) sing.push({ k: ks, r: rr, tipo: 'assente', w: TP[Math.floor(sub(30, anno, 7)() * TP.length)] }); /* 14 dic: il compagno non c'è per una tappa */
    if (V2 && cfg.ritmo && ks < 2) { /* 14 dic, Ale: chi tarda con buoni risultati: il Coach consiglia una regata di prova sopra */
      const prima = R.pos.filter((x) => x.k === ks), buoni = finali.has(ks) || (prima.length && prima[prima.length - 1].pos <= 6 && R.pos[R.pos.length - 1].k === ks);
      if (prima.length >= (ks === 0 ? 3 : 2) && buoni && reg[ks + 1][0] + reg[ks + 1][1] === 0) {
        R.ritEleg = (R.ritEleg || 0) + 1;
        if (sub(55, anno)() < cfg.ritmo) { const lib = [1, 3, 5, 6, 8, 10].filter((w) => !sing.some((x) => x.w === w)); if (lib.length) sing.push({ k: ks + 1, r: sub(56, anno)() < 0.5 ? 0 : 1, tipo: 'coach', w: lib[Math.floor(sub(30, anno, 11)() * lib.length)] }); }
      }
    }
    if (V2 && cfg.eventi && cfg.sostituzione && ks < 2) { /* con gli eventi contati la sostituzione si decide a inizio anno, coi requisiti di allora */
      const ka = ks + 1, req = !mia[ka] && R.stagioni.filter((x) => +x[0] === ks).length - 1 >= (ks === 0 ? 2 : 1) && (titoli.has(ks) || reg[ka][0] + reg[ka][1] > 0);
      if (req) R.sxEleg = (R.sxEleg || 0) + 1;
      if (req && sub(27, anno)() < cfg.sostituzione) sing.push({ k: ka, r: sub(28, anno)() < 0.5 ? 0 : 1, tipo: 'sostituzione', w: 5 });
    }
    if (V2 && cfg.eventi) { /* 14 dic, Ale: uno o due eventi all'anno, ogni anno un'occasione diversa */
      const fuori = SEI ? sing.filter((x) => x.tipo === 'assente' || x.tipo === 'sostituzione') : []; /* SEI: non sono regate extra */
      if (SEI) for (let i = sing.length - 1; i >= 0; i--) if (fuori.includes(sing[i])) sing.splice(i, 1);
      const max = SEI ? 1 : anno === 0 ? 1 : 2; /* SEI: al massimo una regata extra, nessuna d'obbligo */
      if (!sing.length && !SEI) sing.push({ k: ks, r: ks > 0 ? 1 - rr : 0, tipo: 'albo', w: [1, 3, 5, 6, 8, 10][Math.floor(sub(30, anno, 8)() * 6)], riserva: true });
      if (sing.length > max) {
        const rk = sub(53, anno), ord = sing.map((x) => [x, (evPrima.has(x.tipo) ? 1 : 0) + (x.tipo === 'porta' || x.tipo === 'albo' ? 0.5 : 0) + rk() /* porte e albo, i piu' frequenti, cedono il posto agli eventi rari (dichiarato dopo la seconda misura) */]).sort((a, b) => a[1] - b[1]).map((a) => a[0]);
        const tieni = ord.slice(0, max); for (let i = sing.length - 1; i >= 0; i--) if (!tieni.includes(sing[i])) sing.splice(i, 1);
      }
      const stessi = (A, B) => A.size === B.size && [...A].every((x) => B.has(x));
      if (anno > 0 && stessi(new Set(sing.map((x) => x.tipo)), evPrima)) { /* stessi tipi dell'anno prima: uno si cambia con un tipo nuovo possibile su questa barca (dichiarato dopo la prima misura) */
        const lib = [1, 3, 5, 6, 8, 10].filter((w) => !sing.some((x) => x.w === w)), wl = lib.length ? lib[Math.floor(sub(30, anno, 9)() * lib.length)] : 6;
        const alt = [];
        if (!evPrima.has('albo')) alt.push({ k: ks, r: ks > 0 ? 1 - rr : 0, tipo: 'albo', w: wl, riserva: true });
        if (ks < 2 && !evPrima.has('porta') && visib(ks + 1, 1) >= 20) alt.push({ k: ks + 1, r: 1, tipo: 'porta', w: TP[Math.floor(sub(30, anno, 10)() * TP.length)], riserva: true });
        if (ks > 0 && !evPrima.has('richiesta') && !evPrima.has('consiglio')) { const kg = ks - 1; alt.push({ k: kg, r: kg > 0 && rep[kg][1] > rep[kg][0] ? 1 : 0, tipo: mia[ks] && sub(26, anno)() < 0.5 ? 'richiesta' : 'consiglio', tua: !!mia[ks], w: wl, riserva: true }); }
        if (alt.length) { const rk2 = sub(54, anno); const nuovo = alt[Math.floor(rk2() * alt.length)]; sing.splice(Math.floor(rk2() * sing.length), 1, nuovo); }
      }
      evPrima = new Set(sing.map((x) => x.tipo)); (R.ev = R.ev || []).push({ anno, ks, tipi: sing.map((x) => x.tipo) });
      if (SEI) { sing.forEach((x, i) => { x.w = TP[Math.floor(sub(30, anno, 60, i)() * TP.length)]; }); sing.push(...fuori); } /* SEI: la regata extra cade nel giorno di una tappa */
    }

    let posMeta = null;
    let consAnno = false;
    // ---- le finestre dell'anno ----
    for (let w = 1; w <= 12; w++) {
      const scontro = TP.includes(w);
      let salta = false;
      if (cfg.ritmo && w === 5) posMeta = [...L].sort(perClassifica).indexOf(me) + 1;
      const ass = sing.find((s) => s.w === w && s.tipo === 'assente');
      const sx = sing.find((s) => s.w === w && s.tipo === 'sostituzione');
      const qui = sing.filter((s) => s.w === w && s.tipo !== 'assente' && s.tipo !== 'sostituzione');
      qui.forEach((s) => R.offerte.push({ ...s, anno, singola: true }));
      let consX = null;
      if (cfg.consigli && !consAnno) for (const x of qui) { /* 14 dic, Ale: proposte e consigli; solo parole, nessun numero cambia */
        let t = null;
        if (scontro && ks > 0 && mia[ks] && R.mollate >= 2) t = 'mollate';
        else if (x.tipo === 'richiesta' && mia[ks] && mia[ks].storte >= 1) t = 'grazie';
        else if (['porta', 'campione', 'coach', 'fortuna'].includes(x.tipo) && x.k > ks && anno >= 2 && reg[x.k][0] + reg[x.k][1] === 0) t = 'osa';
        else if ((x.tipo === 'albo' || x.tipo === 'consiglio') && anno >= 2 && R.trofei === 0 && R.tit.length === 0) t = 'trofeo';
        if (t) { consAnno = true; consX = { x, t, n: R.mollate }; (R.cons = R.cons || []).push({ anno, w, tipo: t, ev: x.tipo, k: x.k, ks, n: R.mollate }); break; }
      }
      const prese = qui.filter((s) => {
        if (cfg.osa !== undefined && scontro && s.tipo === 'porta') return !!cfg.osa; /* solo per la misura S2-S4 */
        if (SEI) { /* ogni regata extra costa una regata: i prudenti lasciano solo la porta (ipotesi, PROPOSTA-SEMPRE-SEI.md) */
          if (['completista', 'stabile', 'prudente', 'derivista'].includes(profilo)) return s.tipo !== 'porta';
          if (profilo === 'ambizioso' || profilo === 'audace') return true;
          if (profilo === 'curioso') return reg[s.k][s.r] === 0 || s.tipo !== 'porta';
          return rs() < 0.5;
        }
        if (['completista', 'stabile', 'prudente', 'derivista'].includes(profilo)) return !scontro;
        if (profilo === 'ambizioso' || profilo === 'audace') return !scontro || s.k > ks;
        if (profilo === 'curioso') return !scontro || reg[s.k][s.r] === 0;
        return rs() < 0.5;
      });
      if (prese.length) {
        const s = massimo(prese);
        const altri = sub(31, anno, w).shuffle(mondo[s.k].filter((e) => !e.g)).slice(0, RIVALI_SINGOLA).map((e) => e.b);
        const comp = s.tipo === 'campione' ? bravi(s.k).slice(-1)[0] : undefined;
        const [pos, posRep] = regataMia(altri, s.k, s.r, [seme, TIPI.indexOf(tipo), 1000, 32, anno, w], 1, comp);
        if (s.tipo === 'campione') { const prom = pos <= 3 && sub(52, anno)() < 0.6; (R.camp = R.camp || []).push({ anno, k: s.k, pos, prom }); if (prom) campProm = { k: s.k, anno }; }
        conta(s.k, s.r, 1); aggiorna(s.k, s.r, 100 - 70 * (posRep - 1) / RIVALI_SINGOLA, 0.15);
        R.singole++; A.singole++; if (pos <= 2) R.notato++;
        R.sing.push({ tipo: s.tipo, k: s.k, r: s.r, anno, w, scontro, pos, ks, rr, ...(s.tua !== undefined ? { tua: s.tua } : {}) });
        if (V2 && s.tipo === 'fortuna') R.fortune++;
      if (V2 && (s.tipo === 'porta' || s.tipo === 'fortuna') && pos <= (cfg.porta_premio || 2)) portaAnno[s.k][s.r] = anno;
        if (V2 && (s.tipo === 'albo' || s.tipo === 'consiglio') && pos === 1) R.trofei++;
        if (s.tipo === 'richiesta') rinnovo = true;
        if (scontro) salta = SEI ? 'una' : true; /* SEI: si salta una regata, non la tappa, e non è mollare */
      }
      if (cfg.sostituzione && w === 5 && ks < 2 && (!cfg.eventi || sx)) { /* 14 dic, Ale: «un marinaio si ritira a metà stagione, vuoi sostituirlo?» (PROPOSTA-SINGOLE.md, fine) */
        const ka = ks + 1, req = !mia[ka] && R.stagioni.filter((x) => +x[0] === ks).length - 1 >= (ks === 0 ? 2 : 1) && (titoli.has(ks) || reg[ka][0] + reg[ka][1] > 0);
        if (req && !cfg.eventi) R.sxEleg = (R.sxEleg || 0) + 1; /* solo per la misura X4 */
        if (cfg.eventi ? !!sx : req && sub(27, anno)() < cfg.sostituzione) {
          const rn = cfg.eventi ? sx.r : sub(28, anno)() < 0.5 ? 0 : 1;
          const accetta = ['audace', 'ambizioso', 'curioso'].includes(profilo) || (profilo === 'caso' && rs() < 0.5);
          const S0 = { anno, w, da: ks, a: ka, r: rn, accetta: !!accetta };
          (R.sost = R.sost || []).push(S0);
          if (accetta) {
            for (const wt of TP.filter((x) => x > w)) { /* la stagione lasciata finisce senza di te: ogni tappa che manca vale come saltata */
              if (SEI) { pt.get(me).push(7, 7); tappaSei(L.filter((e) => e !== me), wt, 2, 0); continue; }
              somma.set(me, somma.get(me) + 5);
              const inAcqua = sub(5, anno, wt, 2).shuffle(L.filter((e) => e !== me));
              for (let nb = 0; nb * 4 < inAcqua.length; nb++) { const bat = inAcqua.slice(nb * 4, nb * 4 + 4); const posti = corsa(bat.map((e) => e.b), nuovoRng(seme, TIPI.indexOf(tipo), 1000, 61, anno, wt, nb), 2); bat.forEach((e, j) => somma.set(e, somma.get(e) + posti[j])); }
            }
            S0.posLasciata = [...L].sort(perClassifica).indexOf(me) + 1;
            if (SEI) pt = new Map(mondo[ka].map((e) => [e, []])), vinte = new Map();
            L[L.indexOf(me)] = tolto;
            A.mollate++; R.mollate++; /* lasciare a metà è mollare, anche la barca del circolo */
            if (ks > 0 && mia[ks]) { R.posti.push({ k: ks, dal: mia[ks].dal, fine: anno, come: 'mollato', perFortuna: mia[ks].fortuna }); mia[ks] = null; }
            L = mondo[ka]; somma = new Map(L.map((e) => [e, 0])); const rk2 = sub(41, anno); spareggio = new Map(L.map((e) => [e, rk2()]));
            for (const wt of TP.filter((x) => x < w)) { /* le tappe già corse lassù, a numeri */
              if (SEI) { tappaSei([...L], wt, 3, 0); continue; }
              const inAcqua = sub(5, anno, wt, 3).shuffle([...L]);
              for (let nb = 0; nb * 4 < inAcqua.length; nb++) { const bat = inAcqua.slice(nb * 4, nb * 4 + 4); const posti = corsa(bat.map((e) => e.b), nuovoRng(seme, TIPI.indexOf(tipo), 1000, 62, anno, wt, nb), 2); bat.forEach((e, j) => somma.set(e, somma.get(e) + posti[j])); }
            }
            const iv = Math.floor(sub(29, anno)() * NN); tolto = L[iv]; somma.set(me, somma.get(tolto)); if (SEI) { pt.set(me, [...pt.get(tolto)]); if (vinte.has(tolto)) vinte.set(me, vinte.get(tolto)); } spareggio.set(me, spareggio.get(tolto)); L[iv] = me; /* prendi il posto e i punti di chi si ritira: la barca resta in classifica */
            S0.punti = SEI ? netto(me) : somma.get(me); S0.posArrivo = [...L].sort(perClassifica).indexOf(me) + 1;
            ks = ka; rr = rn; mia[ka] = { dal: anno, storte: 0, fortuna: true }; S0.tolte = sing.filter((x) => x.w > w).length; for (let i = sing.length - 1; i >= 0; i--) if (sing[i].w > w) sing.splice(i, 1); /* gli inviti gia' in calendario per il resto dell'anno erano pensati per la barca lasciata: saltano */
              }
        }
      }
      let compT;
      if (scontro && ass && ks > 0) { /* 14 dic: il compagno non c'è: sostituto (25° percentile) o tappa saltata, senza colpa */
        const sost = salta && !SEI ? null : profilo === 'prudente' ? false : profilo === 'caso' ? rs() < 0.5 : true; /* con la tappa gia' saltata per una singola la scelta non si chiede (come la carta) */
        (R.ass = R.ass || []).push({ anno, w, ks, sost });
        if (sost && (!salta || SEI)) { const bb = bravi(ks); compT = cfg.sost_min ? bb[0] : bb[Math.floor(bb.length / 4)]; /* 14 dic: col sostituto piu' debole del campionato (sost_min) */ } else if (!salta || SEI) salta = 'assente';
      }
      if (scontro && SEI) {
        const gioco = salta === 'una' ? 1 : salta ? 0 : 2;
        if (salta === 'una') R.saltaUna = (R.saltaUna || 0) + 1;
        const mio = tappaSei(L, w, 0, gioco, compT);
        if (compT !== undefined) R.ass[R.ass.length - 1].posti = mio.mie;
        if (mio.mie.length) { conta(ks, rr, mio.mie.length); aggiorna(ks, rr, 100 - 70 * (mio.rep - 1) / 5, 0.3); }
      } else if (scontro) {
        const ord = sub(5, anno, w).shuffle([...L]);
        if (salta) { somma.set(me, somma.get(me) + 5); if (ks > 0 && mia[ks] && salta !== 'assente') { A.mollate++; R.mollate++; } }
        const inAcqua = ord.filter((e) => !(salta && e === me));
        for (let nb = 0; nb * 4 < inAcqua.length; nb++) {
          const bat = inAcqua.slice(nb * 4, nb * 4 + 4);
          const seed = [seme, TIPI.indexOf(tipo), 1000, 6, anno, w, nb];
          if (bat.includes(me)) {
            const altri = bat.filter((e) => e !== me);
            const posti = corsa([forza(ks, rr, compT), ...altri.map((e) => e.b)], nuovoRng(...seed), 2);
            if (compT !== undefined) { R.ass[R.ass.length - 1].posti = posti[0]; R.ass[R.ass.length - 1].postiMedia = corsa([forza(ks, rr), ...altri.map((e) => e.b)], nuovoRng(...seed), 2)[0]; } /* C3: la stessa batteria col compagno medio */
            const posRep = rr === 1 ? corsa([bravura(ks, 1), ...altri.map((e) => e.b)], nuovoRng(...seed), 2)[0] : posti[0];
            somma.set(me, somma.get(me) + posti[0]); altri.forEach((e, j) => somma.set(e, somma.get(e) + posti[j + 1]));
            conta(ks, rr, 2); aggiorna(ks, rr, 100 - 70 * (posRep - 1) / Math.max(1, bat.length - 1), 0.3);
          } else {
            const posti = corsa(bat.map((e) => e.b), nuovoRng(...seed), 2);
            bat.forEach((e, j) => somma.set(e, somma.get(e) + posti[j]));
          }
        }
        if (!V2 && !salta && w < 10) { /* rimedio: dopo una tappa fra gli ultimi 4 */
          const cl = [...L].sort(perClassifica);
          if (cl.indexOf(me) >= NN - 4 && sub(24, anno, w)() < 0.5) sing.push({ k: ks, r: rr, tipo: 'rimedio', w: w + 1 });
        }
      }
      if (w === FINALE) {
        const cl = [...L].sort(perClassifica);
        const fin6 = cl.slice(0, 6);
        if (SEI) { const pari = netto(cl[5]) === netto(cl[6]); (R.pari6 = R.pari6 || []).push(pari ? passoPari(cl[5], cl[6])[0] : 'no'); if (pari && (cl[5] === me || cl[6] === me)) R.pariMe = (R.pariMe || 0) + 1; if (SEI) (R.scarto = R.scarto || []).push(pt.get(me).length ? Math.max(...pt.get(me)) : null); }
        if (fin6.includes(me)) {
          const altri = fin6.filter((e) => e !== me).map((e) => e.b);
          const [pos, posRep] = regataMia(altri, ks, rr, [seme, TIPI.indexOf(tipo), 1000, 8, anno], 3);
          R.fin.push({ k: ks, r: rr, anno, pos, regate }); finali.add(ks);
          conta(ks, rr, 3); aggiorna(ks, rr, posRep === 1 ? 100 : 100 - 70 * (posRep - 1) / 5, 0.3);
          if (pos === 1) { R.tit.push({ k: ks, r: rr, anno, regate }); titoli.add(ks); titoloAnno[ks] = anno; }
        }
      }
    }
    // ---- fine stagione ----
    const cl = [...L].sort(perClassifica);
    const posF = cl.indexOf(me) + 1;
    R.pos.push({ k: ks, r: rr, anno, pos: posF });
    if (cfg.ritmo && ks > 0 && R.pos.filter((x) => x.k === ks).length === 1 && R.pos.filter((x) => x.k === ks - 1).length < (ks === 1 ? 2 : 1) && posMeta !== null && posMeta > 10 && +R.stagioni[anno][0] === ks) {
      ritGiu = { k: ks - 1, anno, da: ks, posMeta, posF }; (R.rit = R.rit || []).push(ritGiu);
    }
    if (mia[ks]) {
      if (rinnovo && posF > NN - 3) R.salvati = (R.salvati || 0) + 1;
      mia[ks].storte = posF > NN - 3 ? (rinnovo ? mia[ks].storte : mia[ks].storte + 1) : 0;
      if (mia[ks].storte >= 2) { R.posti.push({ k: ks, dal: mia[ks].dal, fine: anno, come: 'perso', perFortuna: mia[ks].fortuna }); mia[ks] = null; }
    }
    L[L.indexOf(me)] = tolto;
    if (cfg.vaffid) { affid = A.mollate > 0 ? Math.max(0, affid - 25 * A.mollate) : Math.min(100, affid + 10); }
    R.affid.push(affid);
    // ---- il mondo si muove ----
    const ry = sub(9, anno);
    for (let k = 0; k < 3; k++) mondo[k].forEach((e, i) => { e.b += 1; e.resta--; if (e.resta <= 0) mondo[k][i] = { b: ry.gauss(45 + (cfg.dm || 0) + (cfg.passo === undefined ? 5 : cfg.passo) * k, 6), resta: 5 + Math.floor(ry() * 6) }; });
    for (let k = 0; k < 2; k++) if (ry() < 0.5) {
      let bi = 0; mondo[k].forEach((e, i) => { if (e.b > mondo[k][bi].b) bi = i; });
      let wi = 0; mondo[k + 1].forEach((e, i) => { if (e.b < mondo[k + 1][wi].b) wi = i; });
      mondo[k + 1][wi] = mondo[k][bi];
      mondo[k][bi] = { b: ry.gauss(45 + (cfg.dm || 0) + (cfg.passo === undefined ? 5 : cfg.passo) * k, 6), resta: 5 + Math.floor(ry() * 6) };
    }
    A.regate = regate - reg0;
    R.anni.push(A);
  }
  for (const k of [1, 2]) if (mia[k]) R.posti.push({ k, dal: mia[k].dal, fine: NA - 1, come: 'fine', perFortuna: mia[k].fortuna });
  R.regate = regate;
  R.reg = reg.map((x) => [...x]);
  return R;
}

// ---- misura ----
const q = (a, p) => { if (!a.length) return NaN; const b = [...a].sort((x, y) => x - y); return b[Math.min(b.length - 1, Math.floor(p * b.length))]; };
const pc = (x) => (100 * x).toFixed(1) + '%';
function misura(semi, cfg) {
  const D = {};
  for (const t of TIPI) for (const p of PROFILI) D[t + '/' + p] = semi.map((s) => simula(s, t, p, cfg));
  const di = (t, ps) => ps.flatMap((p) => D[t + '/' + p]);
  const C = {};
  const sal = di('bravo', SALGONO);
  const primaFinG = sal.map((c) => c.fin.find((f) => f.k === 2)).filter(Boolean);
  C.K1 = { passa: primaFinG.length >= sal.length / 2 && q(primaFinG.map((f) => f.regate), 0.5) >= 35 && q(primaFinG.map((f) => f.regate), 0.5) <= 80, nota: `bravi che salgono in finale sul Gennaker ${pc(primaFinG.length / sal.length)}, regate prima della finale: mediana ${q(primaFinG.map((f) => f.regate), 0.5)} (25%: ${q(primaFinG.map((f) => f.regate), 0.25)}, 75%: ${q(primaFinG.map((f) => f.regate), 0.75)}), anno ${q(primaFinG.map((f) => f.anno + 1), 0.5)}` };
  const titG = sal.filter((c) => c.tit.some((f) => f.k === 2));
  C.K2 = { passa: titG.length / sal.length >= 0.25, nota: `bravi che salgono con un titolo sul Gennaker ${pc(titG.length / sal.length)}, regate al primo: mediana ${q(titG.map((c) => c.tit.find((f) => f.k === 2).regate), 0.5)}` };
  const med = di('medio', PROFILI);
  const mF = med.filter((c) => c.fin.some((f) => f.k === 1)).length / med.length, mG = med.filter((c) => c.tit.some((f) => f.k === 2)).length / med.length;
  C.K3 = { passa: mF >= 0.2 && mG <= 0.1, nota: `medio: finale sul Fiocco ${pc(mF)}, titolo sul Gennaker ${pc(mG)}` };
  const sc = di('scarso', PROFILI).flatMap((c) => c.stagioni);
  C.K4 = { passa: sc.filter((s) => s[0] === '2').length / sc.length <= 0.1, nota: `scarso: stagioni sul Gennaker ${pc(sc.filter((s) => s[0] === '2').length / sc.length)}` };
  const pos0 = (t) => { const a = di(t, PROFILI).map((c) => c.pos[0]).filter((x) => x.k === 0); return a.reduce((s, x) => s + x.pos, 0) / a.length; };
  C.K5 = { passa: pos0('medio') - pos0('bravo') >= 3 && pos0('scarso') - pos0('medio') >= 2, nota: `prima stagione in Deriva, posizione media su 16: bravo ${pos0('bravo').toFixed(1)}, medio ${pos0('medio').toFixed(1)}, scarso ${pos0('scarso').toFixed(1)}` };
  const tutti = TIPI.flatMap((t) => di(t, PROFILI));
  const ra = tutti.flatMap((c) => c.anni.map((a) => a.regate));
  C.K6 = { passa: q(ra, 0.5) >= 8 && q(ra, 0.5) <= 14 && q(ra, 0.9) <= 17, nota: `regate all'anno: mediana ${q(ra, 0.5)}, 90° percentile ${q(ra, 0.9)}, massimo ${Math.max(...ra)}; regate singole all'anno ${(tutti.reduce((s, c) => s + c.singole / c.anni.length, 0) / tutti.length).toFixed(2)}` };
  const bm = [...di('bravo', PROFILI), ...med];
  const k7 = bm.filter((c) => c.contattoAlto !== null && c.contattoAlto <= 1).length / bm.length;
  C.K7 = { passa: k7 >= 0.6, nota: `bravi e medi con una regata su Fiocco o Gennaker entro il 2° anno ${pc(k7)}` };
  let cp = 0, ug = 0;
  for (const t of TIPI) for (let i = 0; i < semi.length; i++) for (let a = 0; a < PROFILI.length; a++) for (let b = a + 1; b < PROFILI.length; b++) {
    cp++; if (D[t + '/' + PROFILI[a]][i].stagioni.slice(0, 4).join() === D[t + '/' + PROFILI[b]][i].stagioni.slice(0, 4).join()) ug++;
  }
  const k8b = (t) => { let c = 0, u = 0; for (let i = 0; i < semi.length; i++) for (let a = 0; a < PROFILI.length; a++) for (let b = a + 1; b < PROFILI.length; b++) { c++; if (D[t + '/' + PROFILI[a]][i].stagioni.slice(0, 4).join() === D[t + '/' + PROFILI[b]][i].stagioni.slice(0, 4).join()) u++; } return pc(u / c); };
  C.K8 = { passa: ug / cp <= 0.2, nota: `coppie di profili con le stesse stagioni nei primi 4 anni ${pc(ug / cp)} (informazione: bravo ${k8b('bravo')}, medio ${k8b('medio')}, scarso ${k8b('scarso')})` };
  const fila = D['bravo/stabile'].flatMap((c) => { const out = []; let run = 0; for (const s of c.stagioni) { if (s[0] === '1') run++; else if (run) { out.push(run); run = 0; } } if (run) out.push(run); return out; });
  C.K9 = { passa: q(fila, 0.5) >= 2, nota: `stabile bravo, stagioni di fila sul Fiocco: mediana ${q(fila, 0.5)} (${fila.length} periodi)` };
  const muro = tutti.filter((c) => { let run = 0, mx = 0; for (const a of c.affid) { run = a < cfg.soglia_affid ? run + 1 : 0; mx = Math.max(mx, run); } return mx >= 3; }).length / tutti.length;
  C.K10 = { passa: muro <= 0.1, nota: `carriere con 3 o più anni di fila sotto ${cfg.soglia_affid} di affidabilità ${pc(muro)}; mollate per carriera ${(tutti.reduce((s, c) => s + c.mollate, 0) / tutti.length).toFixed(2)}` };
  return { C, D };
}
function stampa(C) { for (const [k, v] of Object.entries(C)) console.log(`${k.padEnd(3)} ${v.passa ? 'PASSA' : 'NO   '} ${v.nota}`); }
function informazioni(D) {
  for (const t of TIPI) {
    const L = PROFILI.flatMap((p) => D[t + '/' + p]);
    const riga = [0, 1, 2].map((k) => {
      const f = L.map((c) => c.fin.find((x) => x.k === k)).filter(Boolean), ti = L.map((c) => c.tit.find((x) => x.k === k)).filter(Boolean);
      return `${BARCHE[k]}: finale ${pc(f.length / L.length)} (anno ${q(f.map((x) => x.anno + 1), 0.5) || '-'}, regate ${q(f.map((x) => x.regate), 0.5) || '-'}), titolo ${pc(ti.length / L.length)} (anno ${q(ti.map((x) => x.anno + 1), 0.5) || '-'}, regate ${q(ti.map((x) => x.regate), 0.5) || '-'})`;
    });
    const come = {}; L.forEach((c) => c.posti.forEach((x) => { come[x.come] = (come[x.come] || 0) + 1; }));
    console.log(`  ${t}: ${riga.join(' | ')}; regate in 10 anni ${q(L.map((c) => c.regate), 0.5)}; barche finite ${JSON.stringify(come)}; fortune ${(L.reduce((s, c) => s + c.fortune, 0) / L.length).toFixed(2)}, sfortune ${(L.reduce((s, c) => s + c.sfortune, 0) / L.length).toFixed(2)} per carriera`);
    for (const p of PROFILI) {
      const P = D[t + '/' + p];
      console.log(`    ${p.padEnd(12)} titoli ${(P.reduce((s, c) => s + c.tit.length, 0) / P.length).toFixed(2)}, finali ${(P.reduce((s, c) => s + c.fin.length, 0) / P.length).toFixed(2)}, regate ${q(P.map((c) => c.regate), 0.5)}, stagioni Deriva/Fiocco/Gennaker ${[0, 1, 2].map((k) => (P.reduce((s, c) => s + c.stagioni.filter((x) => x[0] === String(k)).length, 0) / P.length).toFixed(1)).join('/')}`);
    }
  }
}

if (require.main === module) {
  const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
  const semi = Array.from({ length: ultimo - primo + 1 }, (_, i) => primo + i);
  const base = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70 };
  const lista = process.argv[4] ? [JSON.parse(process.argv[4])] : [12, 20].map((v) => ({ ...base, tau: v }));
  const ris = lista.map((cfg) => {
    const { C, D } = misura(semi, cfg);
    const passati = Object.values(C).filter((v) => v.passa).length;
    const cambi = Object.keys(base).filter((k) => base[k] !== cfg[k]).length;
    console.log(`${JSON.stringify(cfg)} passa ${passati}/${Object.keys(C).length} [${Object.entries(C).map(([k, v]) => k + (v.passa ? '+' : '-')).join(' ')}] cambi ${cambi}`);
    stampa(C);
    informazioni(D);
    return { cfg, passati, cambi };
  });
  ris.sort((a, b) => b.passati - a.passati || a.cambi - b.cambi);
  console.log('\nSCELTA: ' + JSON.stringify(ris[0].cfg) + ` (${ris[0].passati}, ${ris[0].cambi} cambi)`);
}
module.exports = { simula, misura };
