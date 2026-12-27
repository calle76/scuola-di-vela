// Scuola di vela, fantasmi.js — I rivali guardano avanti (voce 218, idea di Ale): una copia della gara corre avanti di qualche secondo e, se due rivali si toccherebbero, uno dei due cambia mossa. Solo 24 barche, «guardano tutte»: Fiocco dalla 1.4.68, Deriva dalla 1.4.69.
  // ======================================================================
  // SEMPRE UN PO' AVANTI (docs/PROPOSTA-VOCE-218.md §9.5, §9.11, §9.14)
  // ======================================================================
  /* La copia (R e quello che la gara cambia: raffiche, salti di vento) avanza di uno o due passi grossi per fotogramma, al posto della gara vera, che poi torna com'era.
     Il giocatore si prevede dritto alla velocita' che ha: niente di nascosto su di lui. Le raffiche che nasceranno nella copia sono altre, ma il prossimo salto di vento e la
     durata delle raffiche gia' in acqua sono quelli veri: i rivali li sanno per i secondi che guardano (semplificazione dichiarata, solo per non toccarsi fra loro).
     Si cambia la mossa solo per un contatto fra due rivali, mai per uno col giocatore; una mossa che ne farebbe nascere uno col giocatore si scarta.
     Semplificazione dichiarata: uno skipper vero prevede a occhio, non rifa' i conti di tutta la flotta. */
  const AVANTI218 = true; /* dalla 1.4.68 (§9.29): solo dove p216() o der218() dicono di si' */
  const DER_A218 = true; /* dalla 1.4.69 (§9.31) anche alla Deriva a 24 barche */
  const AV_LENTO = 0.03, AV_VELOCE = 0.025; /* s: se in media i fotogrammi durano piu' di AV_LENTO la copia si ferma (il gioco prima di tutto), e riparte sotto AV_VELOCE; ipotesi nostre. Fino alla 1.4.68 erano 25 e 20 ms: sul PC di Ale (21 ms) dopo un rallentamento non ripartiva piu' (oss. 189) */
  const AV_PASSO = 1 / 10, AV_OLTRE = 10, AV_OGNI = 3, AV_TIENI = 5, AV_DA = 12; /* s; ipotesi nostre, misurate (§9.14) */
  const AV_RITMO = 60, AV_RITMO2 = 120, AV_MARG = 0.1, AV_MAX = 3; /* passi della copia al secondo: sguardo e tentativi; margine sulla fine del tentativo, s; al piu' tanti passi per fotogramma, cosi' un computer lento non rallenta ancora */
  const AV_MOSSE = [20, -20, "frena", 40, -40]; /* gradi sulla prua, o frenata */
  const AV_LARGO = true, AV_D1 = 60; /* solo Deriva (§9.31; sul Fiocco toglieva un terzo del guadagno, §9.27). m: nessuna mossa a un rivale con il giocatore entro AV_D1, ne' una mossa che nella copia lo porterebbe a meno di D_CEDE da lui */
  const largo218 = () => AV_LARGO && !R.fiocco;
  const avMe = (b, d) => { const o = R.boats[0]; return o.fin === null && !o.dnf && Math.hypot(o.S.x - b.S.x, o.S.y - b.S.y) <= d; };
  const AV_PRE = true, AV_PRIMA = 10; /* dalla 1.4.71 (§9.34, confermata), solo Fiocco: si guarda avanti anche prima del via, da AV_PRIMA s dopo l'inizio della preparazione */
  let avIn = false; /* si sta correndo nella copia */
  let av218 = null;
  // ---- la copia della gara ----
  const AV_VUOTI = new Set(["wake", "hist", "zzH", "zzR", "contLog", "penList", "tocchi", "inv", "lg218"]); /* storie che la guida non legge: nella copia ripartono vuote */
  const AV_STESSI = new Set(["tor", "es", "all", "prot"]); /* non si copiano: la gara non li cambia */
  function avCopia(radice){
    const M = new Map();
    const c = o => {
      if (o === null || typeof o !== "object") return o;
      const g = M.get(o); if (g) return g;
      let n;
      if (Array.isArray(o)){ n = new Array(o.length); M.set(o, n); for (let i = 0; i < o.length; i++) n[i] = c(o[i]); return n; }
      if (o instanceof Map){ n = new Map(); M.set(o, n); for (const [a, b] of o) n.set(c(a), c(b)); return n; }
      if (o instanceof Set){ n = new Set(); M.set(o, n); for (const a of o) n.add(c(a)); return n; }
      if (ArrayBuffer.isView(o)){ n = o.slice(); M.set(o, n); return n; }
      n = {}; M.set(o, n);
      for (const k of Object.keys(o)) n[k] = AV_VUOTI.has(k) && Array.isArray(o[k]) ? [] : AV_STESSI.has(k) ? o[k] : c(o[k]);
      return n; };
    return c(radice);
  }
  const avMondo = () => ({ R, gusts: gusts.slice(), campo, shiftSt, shiftDeg, gustTimer, caliTimer, local: Object.assign({}, local) });
  function avMetti(m){ R = m.R; S = m.R.boats[0].S; gusts.length = 0; for (const g of m.gusts) gusts.push(g); campo = m.campo; shiftSt = m.shiftSt; shiftDeg = m.shiftDeg; gustTimer = m.gustTimer; caliTimer = m.caliTimer; Object.assign(local, m.local); }
  function avDentro(m, f){ /* fa girare f nella copia m; la gara vera torna com'era anche se f si rompe */
    const vero = avMondo(), S0 = S, caso = Math.random; let x = m.seme;
    Math.random = () => { x = (x + 0x6D2B79F5) | 0; let t = Math.imul(x ^ (x >>> 15), 1 | x); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    try { avIn = true; avMetti(m); const r = f(); Object.assign(m, avMondo()); m.seme = x; return r; }
    finally { avIn = false; avMetti(vero); S = S0; Math.random = caso; }
  }
  // ---- un passo della copia: come updateRace, senza giuria, penalita', suoni, messaggi, record e registratore ----
  function avPasso(dt){
    const prevT = R.t, me = R.boats[0], s = me.S; R.t += dt;
    updateGusts(dt);
    if (!s.capsized && me.fin === null && !me.dnf){ const h = s.h * D2R; s.x += Math.sin(h) * s.u * dt; s.y -= Math.cos(h) * s.u * dt; }
    if (prevT < 0 && R.t >= 0){ R.phase = "race"; for (const b of R.boats) if (toWF(b.S.x, b.S.y)[1] <= 0) b.ocs = true; }
    for (const b of R.boats) if (!b.me){ stepAI(b, dt); raceLegs(b); }
    aggiornaVirate(); aggiornaPrecedenze(); aggiornaZona18();
    const c = avContatto(); giuriaOstacolo(); return c;
  }
  function avContatto(){ /* il primo contatto nuovo, o null; chi si toccava gia' si spinge fuori come nella gara */
    const bs = R.boats;
    for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++){
      const A = bs[i], B = bs[j], key = i + "-" + j;
      if (A.fin !== null || B.fin !== null || A.dnf || B.dnf || A.S.capsized || B.S.capsized) continue;
      const d = Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y); if (d > 8){ delete R.contacts[key]; continue; }
      nuovoIncidente(key, A, B, d);
      const m = d <= LB + 0.2 ? hullOverlap(A.S, B.S) : null;
      if (R.contacts[key]){ if (m){ const p = m.pen / 2 + 0.02; A.S.x += m.nx * p; A.S.y += m.ny * p; B.S.x -= m.nx * p; B.S.y -= m.ny * p; }
        const gap = -polySep(hullWorld(A.S), hullWorld(B.S), A.S.x, A.S.y, B.S.x, B.S.y).pen; if (V106 && gap >= D_STACCO) delete R.contacts[key]; else if (V122){ const ci = contInfo(key); if (gap > ci.sep) ci.sep = gap; }
        continue; }
      if (m) return { i, j, g: bs.indexOf(chiCede1516(A, B).cede), t: R.t };
    }
    return null;
  }
  // ---- lo sguardo e i tentativi, spezzettati nei fotogrammi (updateRace) ----
  /* la mossa, uguale nella copia e nella gara: la prua si fissa quando comincia, da quella che la barca ha in quel momento; non comincia se intanto la barca ha
     cambiato lato o mure o sta virando, e finisce subito se c'e' di mezzo il giocatore: li' il rivale torna alla guida normale (decisione di Ale) */
  function mossa218(b){
    const f = b.f218; if (R.t < f.da) return null;
    if (R.t >= f.fino || b.fin !== null || b.leg !== f.leg || b.stacca || b.gCum != null || /* chi si allontana dopo un contatto o fa i giri ha la sua guida */ conMe216(b) || (b.cedeA && b.cedeA.me)){ b.f218 = null; return null; }
    if (f.h === null){ if (b.virando || tackOf(b) !== f.tk){ b.f218 = null; return null; } f.h = norm360(b.S.h + (f.m === "frena" ? 0 : f.m)); }
    b.m218 = R.t; /* per le misure: l'ultimo istante con una mossa */
    return f.h;
  }
  const avMossa = (b, m, da, fine) => ({ m, da, fino: Math.min(da + AV_TIENI, fine), h: null, leg: b.leg, tk: tackOf(b) }); /* mai oltre quello che la copia ha provato */
  function avanti218(dt){ /* un errore nella copia spegne l'aiuto per quella gara, non il gioco */
    try { avGuarda(dt); } catch (err){ av218 = { R, fase: "spenta", errore: String(err && err.stack || err) }; if (TOAST_LOG) throw err; console.error(err); }
  }
  function avGuarda(dt){
    if (!AVANTI218 || !(p216() || (DER_A218 && der218())) || R.phase === "done") { av218 = null; return; }
    let a = av218;
    if (!a || a.R !== R) a = av218 = { R, prossimo: AV_PRE && p216() && R.t < 0 ? R.t + AV_PRIMA : AV_DA, fase: "ferma", conti: 0, visti: 0, risolti: 0, tentativi: 0, sguardi: 0 };
    if (a.fase === "spenta") return;
    a.dtm = a.dtm === undefined ? dt : a.dtm + (dt - a.dtm) * Math.min(1, dt / 2);
    a.lento = a.lento ? a.dtm > AV_VELOCE : a.dtm > AV_LENTO;
    if (a.fase === "ferma"){ if (R.t < a.prossimo || a.lento) return;
      a.foto = avCopia(Object.assign(avMondo(), { seme: Math.floor(R.t * 1000) | 0 })); if (AV_PRE && p216()){ const F = a.foto.R; F.fila = []; for (const b of F.boats){ if (b.viaJ === 1) b.viaJ = 0; b.glJ = 0; } } /* i conti a meta' (turni) non si copiano: nella copia ripartono */ a.t0 = R.t; a.prossimo = R.t + AV_OGNI; a.fase = "copia"; return; }
    if (a.fase === "copia"){ a.m = avCopia(a.foto); a.prova = null; a.conti = 0; a.sguardi++; a.fase = "corre"; return; }
    if (a.fase === "tenta"){ /* la prova dopo: la mossa comincia quando la prova sara' finita davvero */
      const p = a.coda.shift(), da = R.t + AV_OLTRE / AV_PASSO / Math.min(AV_RITMO2, AV_MAX / dt) + 2 * dt + AV_MARG;
      if (!p || a.lento || a.quando < da + 0.5){ a.fase = "ferma"; return; }
      a.m = avCopia(a.foto); a.prova = { i: p[0], boe: a.m.R.boats[p[0]].wrongMarks || 0, ocs: a.m.R.boats[p[0]].ocs, sc: a.m.R.boats[p[0]].S.capsized, f: avMossa(a.m.R.boats[p[0]], p[1], da, a.t0 + AV_OLTRE) }; a.m.R.boats[p[0]].f218 = Object.assign({}, a.prova.f); a.conti = 0; a.tentativi++; a.fase = "corre"; return; }
    a.conti += dt * (a.prova ? AV_RITMO2 : AV_RITMO);
    const n = Math.min(AV_MAX, Math.floor(a.conti + 1e-9)); a.conti = Math.min(1, a.conti - n); if (!n) return;
    const c = avDentro(a.m, () => { for (let k = 0; k < n && R.t < a.t0 + AV_OLTRE - 1e-6; k++){ const x = avPasso(AV_PASSO); if (x) return x; if (largo218() && a.prova && avMe(R.boats[a.prova.i], D_CEDE)) return { i: 0, j: a.prova.i, g: 0, t: R.t }; } return null; });
    if (a.prova){ if (c) a.fase = "tenta";
      else if (a.m.R.t >= a.t0 + AV_OLTRE - 1e-6){ const b = R.boats[a.prova.i]; if ((a.m.R.boats[a.prova.i].wrongMarks || 0) > a.prova.boe){ a.fase = "tenta"; return; } /* libera, ma sbaglia la boa */
        if (!R.fiocco && !a.prova.sc && a.m.R.boats[a.prova.i].S.capsized){ a.fase = "tenta"; return; } /* Deriva: libera, ma scuffia */
        if (AV_PRE && p216() && !a.prova.ocs && a.m.R.boats[a.prova.i].ocs){ a.fase = "tenta"; return; } /* libera, ma parte in anticipo */
        a.fase = "ferma"; if (R.t <= a.prova.f.da && b.fin === null && !b.S.capsized){ b.f218 = a.prova.f; a.risolti++; } }
      return; }
    if (c){ if (c.i === 0 || c.j === 0){ a.fase = "ferma"; return; } /* col giocatore: l'aiuto non c'e' (decisione di Ale) */
      a.visti++; a.quando = c.t; const g = c.g === c.j ? c.j : c.i, o = g === c.i ? c.j : c.i; a.coda = [g, o].filter(k => k > 0 && !R.boats[k].f218 && !(largo218() && avMe(R.boats[k], AV_D1))).flatMap(i => AV_MOSSE.map(m => [i, m])); a.fase = "tenta"; return; }
    if (a.m.R.t >= a.t0 + AV_OLTRE - 1e-6) a.fase = "ferma";
  }
