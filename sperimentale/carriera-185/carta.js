// Prototipo di carta della carriera (voce 185): la simulazione di corto.js divisa in passi, con le scelte fatte da fuori e le cause scritte. Proposta: PROPOSTA-CARTA.md.
// I numeri devono restare quelli di corto.js al bit: controllo_carta.js (P1). Ogni riga cambiata rispetto a corto.js serve solo a fermarsi per una scelta o a scrivere una causa.
'use strict';
(function (radice) {

  // ==== NUMERI A CASO (copiati da corto.js) ====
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

  // ==== COSTANTI (copiate da corto.js) ====
  const BARCHE = ['Deriva', 'Fiocco', 'Gennaker'];
  const TALENTO = { bravo: 50, medio: 40, scarso: 30 };
  const TAPPE = [2, 4, 7, 9];
  const FINALE = 11;
  const ANNI = 10;
  const N = 16;
  const RIVALI_SINGOLA = 5; /* come corto.js: regata singola da 6 barche */
  const PROFILI = ['ambizioso', 'audace', 'prudente', 'stabile', 'completista', 'curioso', 'caso', 'derivista'];
  const TIPI = ['bravo', 'medio', 'scarso'];
  const CFG = { tau: 12, p_sfortuna: 0.05, p_fortuna: 0.15, vaffid: 1, soglia_affid: 70, singole: 2, porta_tappa: 1, peso_sotto: 0.6, p_porta: 1, porta_premio: 3, fortuna_singola: 1, una_porta: 1, porta_affid: 1, fortuna_meriti: 55, giu: 0.3, fortuna_stagione: 1, sostituzione: 0.15, eventi: 1, campione: 0.2, assente: 0.1, ritmo: 0.7, sost_min: 1, consigli: 1, passo: 0, pari: 1 }; /* PROPOSTA-SINGOLE.md, forma confermata sui semi 401-600; fortuna coi meriti e singole verso il basso dal 14 dic */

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

  // ==== TESTI (nuovi: le cause; non usano numeri a caso) ====
  const RUOLO = ['timoniere', 'prodiere'];
  const del = (k) => (k === 0 ? 'della Deriva' : k === 1 ? 'del Fiocco' : 'del Gennaker');
  const sul = (k) => (k === 0 ? 'sulla Deriva' : k === 1 ? 'sul Fiocco' : 'sul Gennaker');
  const ORD = ['1ª', '2ª', '3ª', '4ª'];
  const fascia = (v, soglie) => (v < soglie[0] ? 'scarsa' : v < soglie[1] ? 'discreta' : v < soglie[2] ? 'buona' : 'ottima');
  const SFORTUNE = ['la squadra ha chiuso', 'il posto è andato a un altro', 'chi ti aveva preso ha cambiato programma'];

  // ==== LA CARRIERA A PASSI ====
  // Generatore: si ferma con yield a ogni scelta ({cosa: 'stagione' | 'singola' | 'fineanno'}) e riprende con la risposta.
  // stagione: risposta = una delle offerte; singola: una delle regate proposte, o null; fineanno: nessuna risposta.
  function* carriera(seme, tipo, cfg, profiloRng) {
    cfg = cfg || CFG;
    const profilo = profiloRng || 'giocatore';
    const sub = (...p) => nuovoRng(seme, TIPI.indexOf(tipo), 1000, ...p);
    const r0 = sub(0);
    let nRiv = 0; /* solo per i testi: un numero a ogni rivale, non tocca i numeri a caso */
    const nuovo = (b, resta) => ({ b, resta, n: ++nRiv });
    const mondo = [0, 1, 2].map((k) => Array.from({ length: N }, () => nuovo(r0.gauss(47 + (cfg.passo === undefined ? 5 : cfg.passo) * k, 9), 1 + Math.floor(r0() * 10))));
    const reg = [[0, 0], [0, 0], [0, 0]];
    const rep = [[0, 0], [0, 0], [0, 0]];
    let affid = 100, regate = 0, anno = 0;
    const mia = [null, null, null];
    const titoloAnno = [-9, -9, -9], ultimo = [-9, -9, -9];
    const titoli = new Set(), finali = new Set();
    const portaAnno = [[-9, -9], [-9, -9], [-9, -9]];
    let campProm = null, evPrima = new Set(), ritGiu = null; /* 14 dic: come corto.js */
    const V2 = cfg.singole === 2;
    const R = { seme, tipo, profilo, anni: [], stagioni: [], offerte: [], posti: [], fin: [], tit: [], pos: [], contattoAlto: null, sing: [], trofei: 0, singole: 0, notato: 0, mollate: 0, affid: [], fortune: 0, sfortune: 0 };
    const diario = [];
    Object.defineProperty(R, 'diario', { value: diario, enumerable: false }); /* fuori dal confronto al bit */
    const scrivi = (testo, peso) => diario.push({ anno, testo, peso: peso || 0 });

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
    const daDove = (k, r) => { /* la parte della visibilità che pesa di più, per la causa */
      const a = rep[k][r], b = 0.8 * rep[k][1 - r], c = k > 0 ? 0.8 * Math.max(rep[k - 1][0], rep[k - 1][1]) : -1;
      if (a >= b && a >= c) return `per come sei andato da ${RUOLO[r]} ${sul(k)}`;
      if (b >= c) return `per come sei andato da ${RUOLO[1 - r]} ${sul(k)}`;
      return `per come sei andato ${sul(k - 1)}`;
    };
    const aggiorna = (k, r, perf, peso) => { rep[k][r] += peso * (perf - rep[k][r]); };
    const conta = (k, r, n) => { reg[k][r] += n; regate += n; ultimo[k] = anno; if (k > 0 && R.contattoAlto === null) R.contattoAlto = anno; };
    const val = (o) => o.k * 10 + (o.r === 0 ? 5 : 0);
    const massimo = (L) => [...L].sort((a, b) => val(b) - val(a) || (a.fortuna ? 1 : 0) - (b.fortuna ? 1 : 0))[0];
    const regataMia = (bravureAltri, k, r, seed, nRegate, comp) => {
      const pos = corsa([forza(k, r, comp), ...bravureAltri], nuovoRng(...seed), nRegate)[0];
      const posRep = r === 1 ? corsa([bravura(k, 1), ...bravureAltri], nuovoRng(...seed), nRegate)[0] : pos;
      return [pos, posRep];
    };
    const numeri = () => ({
      affid, regate,
      rep: rep.map((x) => x.map((v) => Math.round(v))),
      visib: [0, 1, 2].map((k) => [0, 1].map((r) => Math.round(visib(k, r)))),
      bravura: [0, 1, 2].map((k) => [0, 1].map((r) => Math.round(bravura(k, r)))),
      media: [0, 1, 2].map((k) => Math.round(media(k))),
    });
    const curriculum = () => ({
      risultati: fascia(Math.max(...rep.flat()), [30, 55, 80]),
      esperienza: [0, 1, 2].filter((k) => reg[k][0] + reg[k][1] > 0).map((k) => `${BARCHE[k]}: ${[0, 1].filter((r) => reg[k][r] > 0).map((r) => RUOLO[r]).join(' e ')}`).join(' · '),
      trofei: R.trofei,
      affidabilita: affid >= 100 ? 'ottima' : affid >= 85 ? 'buona' : affid >= cfg.soglia_affid ? 'discreta' : 'scarsa',
    });
    const cx = { reg, titoli, finali, forza, media, massimo, get casa() { return Math.max(0, ...[1, 2].filter((k) => mia[k])); } };

    for (anno = 0; anno < ANNI; anno++) {
      const A = { regate: 0, singole: 0, mollate: 0 };
      const reg0 = regate;
      const fid = !cfg.vaffid || affid >= cfg.soglia_affid;
      const extra = cfg.vaffid ? (100 - affid) * 0.5 : 0;

      // ---- sfortuna ----
      for (const k of [1, 2]) if (mia[k] && sub(12, anno, k)() < cfg.p_sfortuna) {
        R.posti.push({ k, dal: mia[k].dal, fine: anno - 1, come: 'sfortuna', perFortuna: mia[k].fortuna, causa: 'la squadra ha chiuso, o lo sponsor ha tagliato, o il posto è andato a un altro: non dipende da te' });
        scrivi(`Sfortuna: ${k === 2 ? 'lo sponsor ha tagliato il budget' : SFORTUNE[(seme + anno) % 3]}, e perdi la barca ${del(k)}. Non dipende da te.`, 2);
        mia[k] = null; R.sfortune++;
      }
      // ---- offerte di stagione ----
      const off = [{ k: 0, r: 0, tipo: 'circolo' }];
      const cause = ['Il circolo ti iscrive sempre al campionato della Deriva, da timoniere.'];
      for (const k of [1, 2]) if (mia[k]) {
        if (fid) { const r = rep[k][0] >= rep[k][1] ? 0 : 1; off.push({ k, r, tipo: 'barca' }); cause.push(`La barca ${del(k)} è tua: ti richiamano da ${RUOLO[r]}, il ruolo dove sei più forte.`); }
        else scrivi(`La barca ${del(k)} non ti richiama: hai mollato una tappa, e se ne ricordano.`, 1);
      }
      for (const k of [1, 2]) for (const r of [0, 1]) {
        if (off.some((o) => o.tipo === 'barca' && o.k === k && o.r === r)) continue;
        const sponsor = k === 2 && r === 0;
        const soglia = sponsor ? 75 : r === 0 ? 65 : 55;
        const titolo = titoloAnno[k - 1] === anno - 1, famoso = Math.max(rep[k - 1][0], rep[k - 1][1]) >= (V2 && cfg.notato_rep !== undefined ? cfg.notato_rep : 80);
        const notato = r === 0 && fid && (titolo || famoso);
        const promessa = V2 && portaAnno[k][r] === anno - 1;
        const aperta = promessa && (fid || (!!cfg.porta_affid && sub(16, anno, k, r)() < affid / 100));
        if (promessa && !fid) scrivi(aperta ? `Hai mollato, ma chi ti ha visto vincere la regata di prova ${sul(k)} si fida lo stesso: la promessa vale.` : `La promessa del posto ${sul(k)} da ${RUOLO[r]} non è mantenuta: hai mollato, e non si fidano.`, aperta ? 1 : 2);
        const corso = V2 && reg[k][r] > 0 ? 5 : 0;
        const vOff = V2 && cfg.peso_sotto !== undefined ? Math.max(rep[k][r], 0.8 * rep[k][1 - r], cfg.peso_sotto * Math.max(rep[k - 1][0], rep[k - 1][1])) : visib(k, r);
        const perche = notato ? (titolo ? `hai vinto il titolo ${del(k - 1)} l'anno scorso` : `sei fra i più conosciuti ${del(k - 1)}`)
          : aperta ? `la regata di prova dell'anno scorso è andata bene, e ti avevano promesso il posto`
          : daDove(k, r) + (corso ? `, e hai già corso da ${RUOLO[r]} lì` : '');
        if (notato || aperta || vOff + corso + sub(1, anno, k, r).gauss(0, 8) >= soglia + extra) {
          off.push({ k, r, tipo: sponsor ? 'sponsor' : 'squadra' });
          cause.push(sponsor ? `Uno sponsor ti offre il timone di una barca del Gennaker: ${perche}.` : `Una squadra ${del(k)} ti cerca come ${RUOLO[r]}: ${perche}.`);
        }
      }
      if (cfg.campione && campProm && campProm.anno === anno - 1 && !mia[campProm.k]) { const kc = campProm.k, rc = kc === 2 ? 0 : 1; if (!off.some((o) => o.k === kc && o.r === rc)) { off.push({ k: kc, r: rc, tipo: kc === 2 ? 'sponsor' : 'squadra', campione: true }); campProm.offerta = true;
        cause.push(`${kc === 1 ? 'Il circolo ti propone' : 'Uno sponsor ti propone'} per una stagione ${sul(kc)}, da ${RUOLO[rc]}: l'anno scorso hai corso col campione ${del(kc)} e siete arrivati ${campProm.pos}° su 6. **Ti hanno visto lavorare con uno dei migliori.**`); } }
      let fortunaS = null; /* Ale, 13 dic: la fortuna porta una regata sola sulla barca sopra, non una stagione */
      if (cfg.fortuna_stagione) { const kl = anno > 0 ? +R.stagioni[anno - 1][0] : 0, ka = kl + 1; if (ka <= 2 && !mia[ka] && R.stagioni.filter((x) => +x[0] === kl).length >= (ka === 1 ? 2 : 1) && (titoli.has(kl) || reg[ka][0] + reg[ka][1] > 0)) R.fsEleg = (R.fsEleg || 0) + 1; } /* solo per la misura F2 */
      if (sub(13, anno)() < cfg.p_fortuna) {
        const top = Math.max(0, ...[0, 1, 2].filter((k) => reg[k][0] + reg[k][1] > 0 || mia[k]));
        const kf = Math.min(2, top + 1);
        if (V2 && cfg.fortuna_singola) {
        const kl = anno > 0 ? +R.stagioni[anno - 1][0] : 0, ka = kl + 1; /* 14 dic, Ale: la stagione di fortuna dal 3° anno in Deriva o dal 2° sul Fiocco, con un titolo o con esperienza lassù */
        const req = cfg.fortuna_stagione && ka <= 2 && !mia[ka] && R.stagioni.filter((x) => +x[0] === kl).length >= (ka === 1 ? 2 : 1) && (titoli.has(kl) || reg[ka][0] + reg[ka][1] > 0);
        if (req) { const rf = sub(15, anno)() < 0.5 ? 0 : 1; off.push({ k: ka, r: rf, tipo: ka === 2 && rf === 0 ? 'sponsor' : 'squadra', fortuna: true }); (R.fs = R.fs || []).push({ anno, kl, via: titoli.has(kl) ? 'titolo' : 'esperienza' });
            cause.push(`Fortuna: un ${RUOLO[rf]} ${del(ka)} si è ritirato prima della stagione e la squadra cerca qualcuno per tutto l'anno: chiamano te, ${R.fs[R.fs.length - 1].via === 'titolo' ? `perché hai vinto il titolo ${del(kl)}` : `perché hai già corso ${sul(ka)}`}. Non succede a tutti: è un colpo di fortuna, e i rivali lassù sono più forti di quelli che conosci.`); }
        else if (top < 2 && !mia[kf]) fortunaS = { k: kf, r: sub(15, anno)() < 0.5 ? 0 : 1, tipo: 'fortuna' };
      } else
        if (top < 2 && !mia[kf]) {
          const rf = sub(15, anno)() < 0.5 ? 0 : 1;
          off.push({ k: kf, r: rf, tipo: kf === 2 && rf === 0 ? 'sponsor' : 'squadra', fortuna: true });
          cause.push(`Fortuna: un ${RUOLO[rf]} ${del(kf)} si è ritirato all'improvviso e chiamano te. Non è merito tuo, è un colpo di fortuna: i rivali lassù sono più forti di quelli che conosci.`);
        }
      }
      off.forEach((o) => R.offerte.push({ ...o, anno }));

      // ---- scelta della stagione (da fuori) ----
      let ogRit = null;
      if (cfg.ritmo && ritGiu && ritGiu.anno === anno - 1) { ogRit = off.find((o) => o.k === ritGiu.k) || null; if (ogRit) { ogRit.coach = true; ritGiu.offerta = true; cause[off.indexOf(ogRit)] += ` **Il Coach te la consiglia:** ${sul(ritGiu.da)} sei arrivato presto e quest'anno è andata male (${ritGiu.posF}° su 16). Un anno ${sul(ritGiu.k)} ti dà risultati, esperienza e un curriculum più utile.`; } }
      const scelta = yield { cosa: 'stagione', anno, off, cause, cx, numeri: numeri(), curriculum: curriculum(), mia: mia.map((x) => !!x), diario };
      if (ogRit && scelta === ogRit) ritGiu.seguito = true;
      let ks = scelta.k, rr = scelta.r;
      for (const k of [1, 2]) if (mia[k] && ks !== k) {
        const come = ks > k ? 'salito' : fid ? 'lasciato' : 'mollato';
        R.posti.push({ k, dal: mia[k].dal, fine: anno - 1, come, perFortuna: mia[k].fortuna });
        scrivi(come === 'salito' ? `Lasci la barca ${del(k)} per salire: chi ti aveva preso per merito di solito ti ritrova.` : `Lasci la barca ${del(k)}: non è più tua.`, 1);
        mia[k] = null;
      }
      if (ks > 0 && !mia[ks] && scelta.tipo !== 'circolo') { mia[ks] = { dal: anno, storte: 0, fortuna: !!scelta.fortuna }; scrivi(`La barca ${del(ks)} diventa tua.`, 1); }
      if (scelta.fortuna) R.fortune++;
      R.stagioni.push(`${ks}${rr}`);
      scrivi(`Stagione ${sul(ks)}, da ${RUOLO[rr]}.`, 1);

      // ---- il campionato ----
      let L = mondo[ks];
      let w0 = 0; L.forEach((e, i) => { if (e.b < L[w0].b) w0 = i; });
      let tolto = L[w0]; const me = { g: true }; L[w0] = me;
      let somma = new Map(L.map((e) => [e, 0]));
      const rk = sub(40, anno); let spareggio = new Map(L.map((e) => [e, rk()]));
      const perClassifica = (a, b) => somma.get(a) - somma.get(b) || spareggio.get(a) - spareggio.get(b);

      // ---- regate singole dell'anno ----
      const sing = [];
      let rinnovo = false; /* richiesta della squadra corsa: quest'anno la stagione storta non conta */
      const cal = { ks, rr, tappe: [null, null, null, null], finale: null, classifica: null }; /* il calendario della stagione, solo per la pagina (Ale: «non ho la percezione che sto facendo una stagione») */
      const finestra = (...p) => 1 + Math.floor(sub(30, anno, ...p)() * 10);
      if (V2) {
        /* porte: la prova di prima, più il prestito di prima solo verso l'alto; possono cadere su una tappa */
        if (ks < 2 && sub(20, anno)() < (cfg.p_porta !== undefined ? cfg.p_porta : 0.5)) { const kp = ks + 1, rp = sub(21, anno)() < 0.5 ? 0 : 1; if (visib(kp, rp) >= 30) sing.push({ k: kp, r: rp, tipo: 'porta', w: cfg.porta_tappa ? TAPPE[Math.floor(sub(30, anno, 1)() * 4)] : finestra(1) }); }
        for (const k of [1, 2]) if (k > ks && !(cfg.una_porta && sing.some((x) => x.tipo === 'porta')) && sub(22, anno, k)() < 0.3 && visib(k, 1) >= 20) sing.push({ k, r: 1, tipo: 'porta', w: cfg.porta_tappa ? TAPPE[Math.floor(sub(30, anno, 2, k)() * 4)] : finestra(2, k) });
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
      if (V2 && cfg.assente && ks > 0 && sub(51, anno)() < cfg.assente) sing.push({ k: ks, r: rr, tipo: 'assente', w: TAPPE[Math.floor(sub(30, anno, 7)() * 4)] }); /* 14 dic: il compagno non c'è per una tappa */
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
        const max = anno === 0 ? 1 : 2;
        if (!sing.length) sing.push({ k: ks, r: ks > 0 ? 1 - rr : 0, tipo: 'albo', w: [1, 3, 5, 6, 8, 10][Math.floor(sub(30, anno, 8)() * 6)], riserva: true });
        if (sing.length > max) {
          const rk = sub(53, anno), ord = sing.map((x) => [x, (evPrima.has(x.tipo) ? 1 : 0) + (x.tipo === 'porta' || x.tipo === 'albo' ? 0.5 : 0) + rk() /* porte e albo, i piu' frequenti, cedono il posto agli eventi rari (dichiarato dopo la seconda misura) */]).sort((a, b) => a[1] - b[1]).map((a) => a[0]);
          const tieni = ord.slice(0, max); for (let i = sing.length - 1; i >= 0; i--) if (!tieni.includes(sing[i])) sing.splice(i, 1);
        }
        const stessi = (A, B) => A.size === B.size && [...A].every((x) => B.has(x));
        if (anno > 0 && stessi(new Set(sing.map((x) => x.tipo)), evPrima)) { /* stessi tipi dell'anno prima: uno si cambia con un tipo nuovo possibile su questa barca (dichiarato dopo la prima misura) */
          const lib = [1, 3, 5, 6, 8, 10].filter((w) => !sing.some((x) => x.w === w)), wl = lib.length ? lib[Math.floor(sub(30, anno, 9)() * lib.length)] : 6;
          const alt = [];
          if (!evPrima.has('albo')) alt.push({ k: ks, r: ks > 0 ? 1 - rr : 0, tipo: 'albo', w: wl, riserva: true });
          if (ks < 2 && !evPrima.has('porta') && visib(ks + 1, 1) >= 20) alt.push({ k: ks + 1, r: 1, tipo: 'porta', w: TAPPE[Math.floor(sub(30, anno, 10)() * 4)], riserva: true });
          if (ks > 0 && !evPrima.has('richiesta') && !evPrima.has('consiglio')) { const kg = ks - 1; alt.push({ k: kg, r: kg > 0 && rep[kg][1] > rep[kg][0] ? 1 : 0, tipo: mia[ks] && sub(26, anno)() < 0.5 ? 'richiesta' : 'consiglio', tua: !!mia[ks], w: wl, riserva: true }); }
          if (alt.length) { const rk2 = sub(54, anno); const nuovo = alt[Math.floor(rk2() * alt.length)]; sing.splice(Math.floor(rk2() * sing.length), 1, nuovo); }
        }
        evPrima = new Set(sing.map((x) => x.tipo)); (R.ev = R.ev || []).push({ anno, ks, tipi: sing.map((x) => x.tipo) });
      }

      let posMeta = null;
      let consAnno = false;
      // ---- le finestre dell'anno ----
      for (let w = 1; w <= 12; w++) {
        const scontro = TAPPE.includes(w);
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
        let s = null;
        if (qui.length) {
          const vale = (x) => ` **A cosa serve:** solo alla tua reputazione ${sul(x.k)} da ${RUOLO[x.r]}, che decide le offerte dell'anno dopo; pesa la metà di una tappa, e se va male la abbassa. Non è più facile di una tappa: i rivali sono dello stesso campionato.`;
          const premio = cfg.porta_premio || 2;
          const affDopo = (m) => (!cfg.vaffid ? 100 : A.mollate + m > 0 ? Math.max(0, affid - 25 * (A.mollate + m)) : Math.min(100, affid + 10));
          const molla = scontro && ks > 0 && mia[ks] ? 1 : 0;
          const promessaDubbia = () => (!cfg.porta_affid || !cfg.vaffid ? '' : affDopo(0) < cfg.soglia_affid ? ' **Attenzione:** hai mollato da poco; anche se arrivi fra i primi, chi ti promette il posto potrebbe non fidarsi.'
            : affDopo(molla) < cfg.soglia_affid ? ' **Attenzione:** se per questa molli la tua barca, chi ti promette il posto potrebbe non fidarsi.' : '');
          const causeS = qui.map((x) => x.tipo === 'porta' ? `Porta: una barca ${del(x.k)} ti invita a una regata di prova, da ${RUOLO[x.r]}${reg[x.k][x.r] === 0 ? ' (la prima volta in questo ruolo lassù)' : ''}. **Se arrivi fra i primi ${premio} su 6, l'anno prossimo il posto ${sul(x.k)} da ${RUOLO[x.r]} è tuo.** Contro rivali ${del(x.k)}, più forti di quelli che conosci.${promessaDubbia()}`
            : x.tipo === 'fortuna' ? `Fortuna: un ${RUOLO[x.r]} ${del(x.k)} si è ritirato all'improvviso e serve qualcuno per una regata: chiamano te. Non è merito tuo, è un colpo di fortuna. **Se arrivi fra i primi ${premio} su 6, l'anno prossimo il posto ${sul(x.k)} da ${RUOLO[x.r]} è tuo.** Non cade nel giorno di una tappa.${promessaDubbia()}`
            : x.tipo === 'richiesta' ? `Richiesta: la tua ${ks === 2 ? 'squadra (o lo sponsor)' : 'squadra'} ${del(ks)} ti chiede di correre una regata ${sul(x.k)}, da ${RUOLO[x.r]}, per farsi vedere. **Se la corri, conta per il rinnovo: quest'anno una stagione fra gli ultimi 3 non ti costa il posto.** Non cade mai nel giorno di una tappa.`
            : x.tipo === 'consiglio' ? `Consiglio del Coach: c'è il trofeo ${del(x.k)}, da ${RUOLO[x.r]}. Lì i rivali sono meno forti di quelli che trovi ${sul(ks)}: **se lo vinci, va nell'albo e nel curriculum.** Non cade mai nel giorno di una tappa.`
            : x.tipo === 'campione' ? `Un campione ti vuole a bordo: uno dei migliori timonieri ${del(x.k)} cerca un prodiere per una regata e chiama te. Con lui in barca si va forte, e fai esperienza ${sul(x.k)}. **Se arrivate fra i primi 3 su 6, l'anno prossimo potrebbe arrivare l'offerta di una stagione ${sul(x.k)}** (${x.k === 1 ? 'il circolo ti propone' : 'uno sponsor ti nota'}). Non cade mai nel giorno di una tappa.`
            : x.tipo === 'coach' ? `Consiglio del Coach: ${R.pos.filter((y) => y.k === ks).length} stagioni ${sul(ks)} con buoni risultati e mai una regata ${sul(x.k)}. **È ora di provare:** una regata di prova ${sul(x.k)}, da ${RUOLO[x.r]}. Le offerte di stagione verranno dai risultati.`
            : x.tipo === 'albo' ? `Albo: il trofeo ${del(x.k)}, da ${RUOLO[x.r]}${x.r !== rr ? `, l'altro ruolo, senza lasciare la stagione${reg[x.k][x.r] === 0 ? ' (la prima volta)' : ''}` : ''}. **Se lo vinci, va nell'albo e nel curriculum.** Non cade mai nel giorno di una tappa.`
            : (x.tipo === 'prova' ? `Una barca ${del(x.k)} ti invita a una regata di prova, da ${RUOLO[x.r]}: ti hanno notato.`
            : x.tipo === 'prestito' ? `Serve un prodiere ${sul(x.k)} per una regata: ti chiamano in prestito.`
            : x.tipo === 'trofeo' ? `Ti invitano al trofeo ${del(x.k)}, da ${RUOLO[x.r]}: lì sei conosciuto. Non dà titoli.`
            : `La tappa è andata male: c'è una regata sola ${sul(x.k)} per farti notare.`) + vale(x));
          if (consX) { const i = qui.indexOf(consX.x), k = consX.x.k; causeS[i] += ' **Il Coach:** «' + (consX.t === 'mollate' ? `hai già mollato ${consX.n} volte: le squadre se lo ricordano. Pensaci prima di lasciare la tappa.` : consX.t === 'grazie' ? `l'anno scorso è andata male: accettala se vuoi tenerti la squadra.` : consX.t === 'osa' ? `${sul(k)} non ci hai mai corso: provaci, è il momento di osare.` : `non hai ancora vinto un trofeo: questo è il momento.`) + '»'; }
          const avviso = !scontro ? '' : `Cade il giorno della ${ORD[TAPPE.indexOf(w)]} tappa ${del(ks)}: se la prendi, **salti la tappa**, che conta come un 5° posto in una batteria da 4 (peggio dell'ultimo), e in classifica scendi.` + (ks > 0 && mia[ks] ? ` La barca ${del(ks)} è tua: saltare una tappa vuol dire **mollare**, e se ne ricordano per circa due anni.` : '');
          s = yield { cosa: 'singola', anno, w, qui, cause: causeS, scontro, avviso, cx, ks, rr, numeri: numeri(), diario, cal: JSON.parse(JSON.stringify(cal)) };
        }
        if (s) {
          const altri = sub(31, anno, w).shuffle(mondo[s.k].filter((e) => !e.g)).slice(0, RIVALI_SINGOLA).map((e) => e.b);
          const comp = s.tipo === 'campione' ? bravi(s.k).slice(-1)[0] : undefined;
          const [pos, posRep] = regataMia(altri, s.k, s.r, [seme, TIPI.indexOf(tipo), 1000, 32, anno, w], 1, comp);
          if (s.tipo === 'campione') { const prom = pos <= 3 && sub(52, anno)() < 0.6; (R.camp = R.camp || []).push({ anno, k: s.k, pos, prom }); if (prom) campProm = { k: s.k, anno, pos }; }
          conta(s.k, s.r, 1); aggiorna(s.k, s.r, 100 - 70 * (posRep - 1) / RIVALI_SINGOLA, 0.15);
          R.singole++; A.singole++; if (pos <= 2) R.notato++;
          R.sing.push({ tipo: s.tipo, k: s.k, r: s.r, anno, w, scontro, pos, ks, rr, ...(s.tua !== undefined ? { tua: s.tua } : {}) });
          if (V2 && s.tipo === 'fortuna') R.fortune++;
        if (V2 && (s.tipo === 'porta' || s.tipo === 'fortuna') && pos <= (cfg.porta_premio || 2)) portaAnno[s.k][s.r] = anno;
          if (V2 && (s.tipo === 'albo' || s.tipo === 'consiglio') && pos === 1) R.trofei++;
          if (s.tipo === 'richiesta') rinnovo = true;
          const nomeS = { campione: 'Regata col campione', coach: 'Regata di prova consigliata dal Coach', richiesta: 'Regata chiesta dalla squadra', consiglio: 'Trofeo consigliato dal Coach (albo)', fortuna: 'Regata di fortuna', porta: 'Regata di prova (porta)', albo: 'Trofeo (albo)', prova: 'Regata di prova', prestito: 'Regata in prestito', trofeo: 'Trofeo', rimedio: 'Regata per farsi notare' }[s.tipo];
          const esito = s.tipo === 'porta' || s.tipo === 'fortuna' ? (pos <= (cfg.porta_premio || 2) ? ` **La porta è aperta:** l'anno prossimo il posto ${sul(s.k)} da ${RUOLO[s.r]} è tuo.` : ' La porta resta chiusa.')
            : s.tipo === 'richiesta' ? ' La squadra è contenta: conta per il rinnovo.'
            : s.tipo === 'albo' || s.tipo === 'consiglio' ? (pos === 1 ? ' **Trofeo vinto: va nell\'albo.**' : '') : (pos <= 2 ? ' Ti hanno notato.' : '');
          scrivi(`${nomeS} ${sul(s.k)} da ${RUOLO[s.r]}: ${pos}° su 6 barche.` + esito, pos <= 2 || ((s.tipo === 'porta' || s.tipo === 'fortuna') && pos <= (cfg.porta_premio || 2)) ? 1 : 0);
          if (scontro) salta = true;
        }
        if (cfg.sostituzione && w === 5 && ks < 2 && (!cfg.eventi || sx)) { /* 14 dic, Ale: «un marinaio si ritira a metà stagione, vuoi sostituirlo?» (PROPOSTA-SINGOLE.md, fine) */
          const ka = ks + 1, req = !mia[ka] && R.stagioni.filter((x) => +x[0] === ks).length - 1 >= (ks === 0 ? 2 : 1) && (titoli.has(ks) || reg[ka][0] + reg[ka][1] > 0);
          if (req && !cfg.eventi) R.sxEleg = (R.sxEleg || 0) + 1; /* solo per la misura X4 */
          if (cfg.eventi ? !!sx : req && sub(27, anno)() < cfg.sostituzione) {
            const rn = cfg.eventi ? sx.r : sub(28, anno)() < 0.5 ? 0 : 1;
            const accetta = yield { cosa: 'sostituzione', anno, w, ks, rr, ka, rn, cx, numeri: numeri(), diario, cal: JSON.parse(JSON.stringify(cal)),
          causa: `Un ${RUOLO[rn]} ${del(ka)} si ritira a metà stagione e la sua barca cerca qualcuno per finire l'anno: chiamano te, ${titoli.has(ks) ? `perché hai vinto il titolo ${del(ks)}` : `perché hai già corso ${sul(ka)}`}. **Se accetti:** prendi il suo posto e i suoi punti (la barca resta in classifica, a metà campionato), corri la 3ª e la 4ª tappa ${sul(ka)} e, se ci arrivi, la finale; la barca diventa tua. **Ma lasci a metà la stagione ${sul(ks)}:** le tappe che mancano valgono come saltate, e lasciare a metà **è mollare** (affidabilità −25: per un po' le squadre si fidano meno).` };
            const S0 = { anno, w, da: ks, a: ka, r: rn, accetta: !!accetta };
            (R.sost = R.sost || []).push(S0);
            if (accetta) {
              for (const wt of TAPPE.filter((x) => x > w)) { /* la stagione lasciata finisce senza di te: ogni tappa che manca vale come saltata */
                somma.set(me, somma.get(me) + 5);
                const inAcqua = sub(5, anno, wt, 2).shuffle(L.filter((e) => e !== me));
                for (let nb = 0; nb * 4 < inAcqua.length; nb++) { const bat = inAcqua.slice(nb * 4, nb * 4 + 4); const posti = corsa(bat.map((e) => e.b), nuovoRng(seme, TIPI.indexOf(tipo), 1000, 61, anno, wt, nb), 2); bat.forEach((e, j) => somma.set(e, somma.get(e) + posti[j])); }
              }
              S0.posLasciata = [...L].sort(perClassifica).indexOf(me) + 1;
              L[L.indexOf(me)] = tolto;
              A.mollate++; R.mollate++; /* lasciare a metà è mollare, anche la barca del circolo */
              if (ks > 0 && mia[ks]) { R.posti.push({ k: ks, dal: mia[ks].dal, fine: anno, come: 'mollato', perFortuna: mia[ks].fortuna }); mia[ks] = null; }
              L = mondo[ka]; somma = new Map(L.map((e) => [e, 0])); const rk2 = sub(41, anno); spareggio = new Map(L.map((e) => [e, rk2()]));
              for (const wt of TAPPE.filter((x) => x < w)) { /* le tappe già corse lassù, a numeri */
                const inAcqua = sub(5, anno, wt, 3).shuffle([...L]);
                for (let nb = 0; nb * 4 < inAcqua.length; nb++) { const bat = inAcqua.slice(nb * 4, nb * 4 + 4); const posti = corsa(bat.map((e) => e.b), nuovoRng(seme, TIPI.indexOf(tipo), 1000, 62, anno, wt, nb), 2); bat.forEach((e, j) => somma.set(e, somma.get(e) + posti[j])); }
              }
              const iv = Math.floor(sub(29, anno)() * N); tolto = L[iv]; somma.set(me, somma.get(tolto)); spareggio.set(me, spareggio.get(tolto)); L[iv] = me; /* prendi il posto e i punti di chi si ritira: la barca resta in classifica */
              S0.punti = somma.get(me); S0.posArrivo = [...L].sort(perClassifica).indexOf(me) + 1;
              ks = ka; rr = rn; mia[ka] = { dal: anno, storte: 0, fortuna: true }; S0.tolte = sing.filter((x) => x.w > w).length; for (let i = sing.length - 1; i >= 0; i--) if (sing[i].w > w) sing.splice(i, 1); /* gli inviti gia' in calendario per il resto dell'anno erano pensati per la barca lasciata: saltano */
              cal.cambio = { da: S0.da, a: ka, posLasciata: S0.posLasciata, posArrivo: S0.posArrivo }; cal.ks = ka; cal.rr = rn; cal.classifica = S0.posArrivo;
              scrivi(`Lasci a metà la stagione ${sul(S0.da)} (finisce ${S0.posLasciata}° su 16, con le tappe che mancano saltate) e prendi il posto di chi si è ritirato ${sul(ka)}, da ${RUOLO[rn]}: con i suoi punti sei ${S0.posArrivo}° su 16. Hai mollato: se ne ricordano.`, 2);
            }
          }
        }
        let compT;
        if (scontro && ass && ks > 0) { /* 14 dic: il compagno non c'è (come corto.js) */
          const sost = salta ? false : yield { cosa: 'assente', anno, w, ks, rr, cx, numeri: numeri(), diario, cal: JSON.parse(JSON.stringify(cal)),
            causa: `Il tuo ${RUOLO[1 - rr]} non c'è per la ${ORD[TAPPE.indexOf(w)]} tappa ${del(ks)}: malato, o impegnato. **Puoi correre con un sostituto**, meno bravo (fra i più deboli del campionato), **o saltare la tappa** (conta come un 5° posto; non è colpa tua, non è una mollata).` };
          (R.ass = R.ass || []).push({ anno, w, ks, sost: salta ? null : !!sost }); /* con la tappa gia' saltata per una singola la scelta non si chiede */
          if (!salta && sost) { const bb = bravi(ks); compT = cfg.sost_min ? bb[0] : bb[Math.floor(bb.length / 4)]; /* 14 dic: col sostituto piu' debole del campionato (sost_min) */ scrivi(`Alla ${ORD[TAPPE.indexOf(w)]} tappa corri con un sostituto.`); } else if (!salta) { salta = 'assente'; }
        }
        if (scontro) {
          const ord = sub(5, anno, w).shuffle([...L]);
          if (salta) {
            somma.set(me, somma.get(me) + 5);
            if (salta === 'assente') scrivi(`Senza ${RUOLO[1 - rr]} hai saltato la ${ORD[TAPPE.indexOf(w)]} tappa: non è colpa tua.`);
            else if (ks > 0 && mia[ks]) { A.mollate++; R.mollate++; scrivi(`Hai saltato la ${ORD[TAPPE.indexOf(w)]} tappa ${del(ks)}: hai mollato la tua barca.`, 2); }
            else scrivi(`Hai saltato la ${ORD[TAPPE.indexOf(w)]} tappa.`);
          }
          const inAcqua = ord.filter((e) => !(salta && e === me));
          let mia_tappa = null; /* la classifica si scrive dopo tutte le batterie della tappa (prima si scriveva a metà: Ale, seconda partita) */
          for (let nb = 0; nb * 4 < inAcqua.length; nb++) {
            const bat = inAcqua.slice(nb * 4, nb * 4 + 4);
            const seed = [seme, TIPI.indexOf(tipo), 1000, 6, anno, w, nb];
            if (bat.includes(me)) {
              const altri = bat.filter((e) => e !== me);
              const posti = corsa([forza(ks, rr, compT), ...altri.map((e) => e.b)], nuovoRng(...seed), 2);
              if (compT !== undefined) { R.ass[R.ass.length - 1].posti = posti[0]; R.ass[R.ass.length - 1].postiMedia = corsa([forza(ks, rr), ...altri.map((e) => e.b)], nuovoRng(...seed), 2)[0]; }
              const posRep = rr === 1 ? corsa([bravura(ks, 1), ...altri.map((e) => e.b)], nuovoRng(...seed), 2)[0] : posti[0];
              somma.set(me, somma.get(me) + posti[0]); altri.forEach((e, j) => somma.set(e, somma.get(e) + posti[j + 1]));
              conta(ks, rr, 2); aggiorna(ks, rr, 100 - 70 * (posRep - 1) / Math.max(1, bat.length - 1), 0.3);
              mia_tappa = [posti[0], bat.length];
            } else {
              const posti = corsa(bat.map((e) => e.b), nuovoRng(...seed), 2);
              bat.forEach((e, j) => somma.set(e, somma.get(e) + posti[j]));
            }
          }
          cal.classifica = [...L].sort(perClassifica).indexOf(me) + 1;
          cal.tappe[TAPPE.indexOf(w)] = mia_tappa ? { posto: mia_tappa[0], n: mia_tappa[1], classifica: cal.classifica } : { saltata: true, classifica: cal.classifica };
          if (mia_tappa) scrivi(`${ORD[TAPPE.indexOf(w)]} tappa (2 regate): ${mia_tappa[0]}° nella batteria da ${mia_tappa[1]} (tu e ${mia_tappa[1] - 1} rivali). In classifica: ${[...L].sort(perClassifica).indexOf(me) + 1}° su 16.`);
          else if (salta) scrivi(`In classifica dopo la tappa saltata: ${[...L].sort(perClassifica).indexOf(me) + 1}° su 16.`);
          if (!V2 && !salta && w < 10) {
            const cl = [...L].sort(perClassifica);
            if (cl.indexOf(me) >= N - 4 && sub(24, anno, w)() < 0.5) sing.push({ k: ks, r: rr, tipo: 'rimedio', w: w + 1 });
          }
        }
        if (w === FINALE) {
          const cl = [...L].sort(perClassifica);
          const fin6 = cl.slice(0, 6);
          if (fin6.includes(me)) {
            cal.finale = 'dentro';
            yield { cosa: 'finale', anno, ks, rr, classifica: cl.indexOf(me) + 1, numeri: numeri(), diario, cal: JSON.parse(JSON.stringify(cal)) };
            const altri = fin6.filter((e) => e !== me).map((e) => e.b);
            const [pos, posRep] = regataMia(altri, ks, rr, [seme, TIPI.indexOf(tipo), 1000, 8, anno], 3);
            R.fin.push({ k: ks, r: rr, anno, pos, regate }); finali.add(ks);
            conta(ks, rr, 3); aggiorna(ks, rr, posRep === 1 ? 100 : 100 - 70 * (posRep - 1) / 5, 0.3);
            cal.finale = { pos };
            if (pos === 1) { R.tit.push({ k: ks, r: rr, anno, regate }); titoli.add(ks); titoloAnno[ks] = anno; }
            scrivi(pos === 1 ? `Finale (3 regate): **hai vinto il titolo ${del(ks)}!**` : `Finale (3 regate, i primi 6 del campionato): ${pos}° su 6.`, pos === 1 ? 2 : 1);
          } else {
            cal.finale = 'fuori';
            scrivi(`Niente finale: ci vanno i primi 6, tu sei ${cl.indexOf(me) + 1}°.`);
          }
        }
      }
      // ---- fine stagione ----
      const cl = [...L].sort(perClassifica);
      const posF = cl.indexOf(me) + 1;
      R.pos.push({ k: ks, r: rr, anno, pos: posF });
      scrivi(`Classifica delle 4 tappe ${del(ks)}: ${posF}° su 16.`, 1);
      if (cfg.ritmo && ks > 0 && R.pos.filter((x) => x.k === ks).length === 1 && R.pos.filter((x) => x.k === ks - 1).length < (ks === 1 ? 2 : 1) && posMeta !== null && posMeta > 10 && +R.stagioni[anno][0] === ks) {
        ritGiu = { k: ks - 1, anno, da: ks, posMeta, posF }; (R.rit = R.rit || []).push(ritGiu);
        scrivi(`Il Coach: «${sul(ks)} ci sei arrivato presto, e si vede. Un anno ${sul(ks - 1)} ti darebbe risultati ed esperienza: pensaci quando arrivano le offerte.»`, 1);
      }
      if (mia[ks]) {
        if (rinnovo && posF > N - 3) { R.salvati = (R.salvati || 0) + 1; scrivi(`Fra gli ultimi 3, ma hai corso la regata che ti aveva chiesto la squadra: questa stagione non conta per il posto.`, 1); }
        mia[ks].storte = posF > N - 3 ? (rinnovo ? mia[ks].storte : mia[ks].storte + 1) : 0;
        if (mia[ks].storte >= 2) { R.posti.push({ k: ks, dal: mia[ks].dal, fine: anno, come: 'perso', perFortuna: mia[ks].fortuna }); mia[ks] = null; scrivi(`Due stagioni di fila fra gli ultimi 3: perdi la barca ${del(ks)}.`, 2); }
        else if (mia[ks].storte === 1 && !rinnovo) scrivi(`Fra gli ultimi 3: un'altra stagione così e perdi la barca ${del(ks)}.`, 1);
      }
      L[L.indexOf(me)] = tolto;
      const affPrima = affid;
      if (cfg.vaffid) { affid = A.mollate > 0 ? Math.max(0, affid - 25 * A.mollate) : Math.min(100, affid + 10); }
      R.affid.push(affid);
      if (affid < affPrima && affid < cfg.soglia_affid) scrivi('Hai mollato: per un po\' le squadre e la tua barca non ti cercano.', 2);
      else if (affid > affPrima && affPrima < cfg.soglia_affid && affid >= cfg.soglia_affid) scrivi('Un anno senza mollare: tornano a fidarsi di te.', 1);
      // ---- il mondo si muove ----
      const ry = sub(9, anno);
      const smessi = [0, 0, 0], saliti = [];
      for (let k = 0; k < 3; k++) mondo[k].forEach((e, i) => { e.b += 1; e.resta--; if (e.resta <= 0) { smessi[k]++; mondo[k][i] = nuovo(ry.gauss(45 + (cfg.passo === undefined ? 5 : cfg.passo) * k, 6), 5 + Math.floor(ry() * 6)); } });
      for (let k = 0; k < 2; k++) if (ry() < 0.5) {
        let bi = 0; mondo[k].forEach((e, i) => { if (e.b > mondo[k][bi].b) bi = i; });
        let wi = 0; mondo[k + 1].forEach((e, i) => { if (e.b < mondo[k + 1][wi].b) wi = i; });
        mondo[k + 1][wi] = mondo[k][bi];
        mondo[k][bi] = nuovo(ry.gauss(45 + (cfg.passo === undefined ? 5 : cfg.passo) * k, 6), 5 + Math.floor(ry() * 6));
        saliti.push(k);
      }
      const voci = [0, 1, 2].filter((k) => smessi[k]).map((k) => `${smessi[k]} ${smessi[k] === 1 ? 'ha smesso' : 'hanno smesso'} ${sul(k)}`);
      saliti.forEach((k) => voci.push(`il più forte ${del(k)} è salito ${sul(k + 1)}`));
      if (voci.length) scrivi('Il mondo: ' + voci.join('; ') + '. Arrivano giovani dalla barca sotto.');
      A.regate = regate - reg0;
      R.anni.push(A);
      yield { cosa: 'fineanno', anno, posF, ks, rr, numeri: numeri(), curriculum: curriculum(), mia: mia.map((x) => !!x), R, diario, cal: JSON.parse(JSON.stringify(cal)) };
    }
    for (const k of [1, 2]) if (mia[k]) R.posti.push({ k, dal: mia[k].dal, fine: ANNI - 1, come: 'fine', perFortuna: mia[k].fortuna });
    R.regate = regate;
    R.reg = reg.map((x) => [...x]);
    return R;
  }

  // ==== LE SCELTE DEI PROFILI (copiate da corto.js, per il controllo al bit) ====
  function sceltaProfilo(seme, tipo, profilo) {
    const rs = nuovoRng(seme, 77, TIPI.indexOf(tipo), PROFILI.indexOf(profilo));
    return (d) => {
      const cx = d.cx;
      if (d.cosa === 'stagione') {
        const off = d.off, casa = cx.casa, massimo = cx.massimo;
        if (['prudente', 'completista', 'stabile'].includes(profilo) && off.some((o) => o.coach)) return off.find((o) => o.coach); /* 14 dic: seguono il consiglio del Coach, come corto.js */
        if (profilo === 'audace') return massimo(off);
        if (profilo === 'ambizioso') return [...off].sort((a, b) => (a.r - b.r) || (b.k - a.k))[0];
        if (profilo === 'prudente') return [...off.filter((o) => o.k <= casa || cx.forza(o.k, o.r) >= cx.media(o.k))].sort((a, b) => (a.r - b.r) || (b.k - a.k))[0] || off[0];
        if (profilo === 'stabile' || profilo === 'completista') {
          const fatto = profilo === 'stabile' ? cx.titoli : cx.finali;
          return massimo(off.filter((o) => o.k <= casa || (o.k === casa + 1 && fatto.has(casa))));
        }
        if (profilo === 'curioso') return massimo(off.filter((o) => cx.reg[o.k][o.r] === 0)) || massimo(off);
        if (profilo === 'caso') return off[Math.floor(rs() * off.length)];
        return off[0];
      }
      if (d.cosa === 'assente') return profilo === 'prudente' ? false : profilo === 'caso' ? rs() < 0.5 : true; /* come corto.js */
      if (d.cosa === 'sostituzione') return ['audace', 'ambizioso', 'curioso'].includes(profilo) || (profilo === 'caso' && rs() < 0.5); /* come corto.js */
      if (d.cosa === 'singola') {
        const prese = d.qui.filter((s) => {
          if (['completista', 'stabile', 'prudente', 'derivista'].includes(profilo)) return !d.scontro;
          if (profilo === 'ambizioso' || profilo === 'audace') return !d.scontro || s.k > d.ks;
          if (profilo === 'curioso') return !d.scontro || cx.reg[s.k][s.r] === 0;
          return rs() < 0.5;
        });
        return prese.length ? cx.massimo(prese) : null;
      }
      return undefined;
    };
  }

  function gioca(seme, tipo, profilo, cfg) {
    const g = carriera(seme, tipo, cfg, profilo);
    const scegli = sceltaProfilo(seme, tipo, profilo);
    let r = g.next();
    while (!r.done) r = g.next(scegli(r.value));
    return r.value;
  }

  const esporta = { carriera, sceltaProfilo, gioca, BARCHE, RUOLO, TIPI, PROFILI, ANNI, CFG, del, sul };
  if (typeof module !== 'undefined' && module.exports) module.exports = esporta;
  else radice.Carta = esporta;
})(typeof window !== 'undefined' ? window : globalThis);
