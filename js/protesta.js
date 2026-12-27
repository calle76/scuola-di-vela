// Scuola di vela, protesta.js — La protesta (voce 223, idea di Ale): dopo un contatto il giocatore decide se protestare o accettare la penalita', e un rivale costretto a scansarsi protesta contro di lui. Solo nell'allenamento, se scelta (R.prot).
  // ======================================================================
  // PROTESTA
  // ======================================================================
  /* docs/PROPOSTA-VOCE-223.md; F15 60.1, 60.2, 60.5(c), 44.1; Case Book, Casi 50 e 88 (parafrasati). Fra rivali resta l'arbitro automatico di contacts().
     Un «fatto» e' un contatto fra il giocatore e un rivale (se fra due rivali la colpa e' del giocatore vale l'arbitro di sempre: chiederlo direbbe gia' la risposta), o un incrocio netto di regola 10 senza contatto in cui un rivale mure a dritta ha dovuto girare per lui. A ogni contatto la domanda e'
     la stessa, chiunque abbia torto: P protesto, G accetto la penalita', o niente. All'arrivo la giuria (chiCede1516, la stessa di sempre, al momento del contatto) decide:
       torto del giocatore e penalita' non accettata: squalifica (60.5(c)); accettata: chiuso; torto del rivale: penalizzato solo se il giocatore ha protestato.
     Semplificazioni dichiarate: il rivale che ha ragione protesta sempre; quello che ha torto, se il giocatore protesta, accetta subito la penalita'; niente bandiera, modulo, udienza e testimoni.
     Costanti: T15 e G16 sono quelle della giuria; le altre sono ipotesi nostre. L'incrocio ha la definizione «stretta» di sperimentale/voce-223/conta_incroci.py */
  const PR_SCELTA = 10; /* s per decidere */
  const PR_FUSI = 10;   /* s: lo stesso fatto con la stessa barca non si conta due volte */
  const PR_PASSO = 0.2, PR_DRITTA = 5, PR_AM = 35, PR_BOA = 20, PR_VICINE = 45; /* s, gradi, gradi dal vento, m, m */
  const protNuovo = () => ({ fatti: [], coda: [], log: [], tP: -1e9, h: [], inc: {}, tocchi: {} });
  const protAperta = () => R && R.prot && R.prot.coda.length ? R.prot.coda[0] : null;
  const protPen = () => R.punti ? "+" + penPt() : "due giri";
  // ---- i fatti ----
  function protFatto(f){ // f = { tipo, con (la barca), torto, gu (chi ha torto), why, regola }
    const P = R.prot, v = P.fatti.find(x => x.con === f.con && x.gu === f.gu && R.t - x.t <= PR_FUSI);
    if (v){ // lo stesso incidente (stessa barca, stesso colpevole, entro PR_FUSI s dal primo): resta il primo giudizio, ma un incrocio ancora da decidere che finisce in un contatto diventa quel contatto
      if (v.tipo === "incrocio" && !v.scelta && f.tipo === "contatto"){ Object.assign(v, f); v.fino = P.coda[0] === v ? R.t + PR_SCELTA : null; P.log.push("contatto " + f.con.name); }
      return;
    }
    Object.assign(f, { t: R.t, fino: null, scelta: null }); P.fatti.push(f); P.coda.push(f); P.log.push(f.tipo + " " + f.con.name);
    toast(f.tipo === "incrocio" ? f.con.name + ": «Protesto!»" : "Contatto " + protChi(f));
  }
  const protChi = f => "con " + laN(f.con);
  function protContatto(A, B, cc, guilty, why){ // da contattiGiro: il fatto resta in sospeso, nessuna penalita' adesso
    const con = A.me ? B : A; R.prot.tocchi[R.boats.indexOf(con)] = R.t;
    protFatto({ tipo: "contatto", con, torto: !!guilty.me, gu: guilty, why, regola: cc.regola });
  }
  // ---- la scelta del giocatore ----
  function protTasto(k){ const f = protAperta(); if (f && f.fino !== null && !(k === "p" && f.tipo === "incrocio")) protScegli(k === "p" ? "protesta" : "accetta"); }
  function protScegli(s, zitto){
    const P = R.prot, f = P.coda.shift(), me = R.boats[0]; f.scelta = s; P.log.push("scelta " + s + " " + f.con.name);
    if (s === "accetta"){
      if (R.punti) me.pp = (me.pp || 0) + 1; else if (R.giri){ R.rqMotivo = "contatto " + protChi(f); if (f.tipo === "incrocio") R.rqMotivo = "incrocio con " + laN(f.con); giriDebito(); if (me.fin !== null) me.dsq = true; /* gia' arrivato: i giri non si possono piu' fare, come sempre nel gioco */ }
      regAdd("contactsPen"); if (!zitto) toast("Penalità accettata: " + protPen());
    } else if (s === "protesta" && !f.torto){
      const g = f.gu; if (R.punti) g.pp = (g.pp || 0) + 1; else if (g.fin === null) g.gDebt = (g.gDebt || 0) + 2; else g.dsq = true;
      if (!zitto) toast(laN(g, true) + (R.giri && !R.punti && g.fin !== null ? " è già arrivata senza fare i giri: squalificata" : " accetta la penalità"));
    } else if (!zitto) toast(s === "protesta" ? "Protesta fatta: decide la giuria all'arrivo" : f.torto ? laN(f.con, true) + " protesta: decide la giuria all'arrivo" : "Nessuna protesta");
  }
  function protAggiorna(){ // a ogni passo della gara
    const me = R.boats[0]; if (me.dnf || R.prot.chiusa) return;
    if (me.fin === null) protIncroci(); const f = protAperta(); if (!f) return;
    if (f.fino === null) f.fino = R.t + PR_SCELTA;
    if (R.t >= f.fino) protScegli("niente");
  }
  function protRighe(){ // per il riquadro in alto a destra
    const f = protAperta(); if (!f || f.fino === null) return [];
    const s = "Decidi entro " + Math.max(1, Math.ceil(f.fino - R.t)) + " s", c = "rgba(255,255,255,.85)";
    return f.tipo === "incrocio" ? [[f.con.name + ": «Protesto!»", "#FFD447", 700, 14], ["G: accetto la penalità (" + protPen() + ")", c, 600, 13], ["altrimenti decide la giuria", c, 600, 13], [s, c, 600, 12]]
      : [["Contatto " + protChi(f) + ": chi ha torto?", "#FFD447", 700, 14], ["P: protesto", c, 600, 13], ["G: accetto la penalità (" + protPen() + ")", c, 600, 13], [s, c, 600, 12]];
  }
  // ---- la giuria all'arrivo ----
  const protAspetta = () => !!R.prot && !R.prot.chiusa && !R.boats[0].dnf && R.prot.coda.length > 0; /* arrivato con una scelta aperta: il risultato aspetta, i PR_SCELTA s valgono anche dopo il traguardo */
  function protArrivo(){
    const P = R.prot, me = R.boats[0]; if (P.chiusa || protAspetta()) return; P.chiusa = true;
    while (P.coda.length) protScegli("niente", true);
    for (const f of P.fatti){
      const sq = f.torto && f.scelta !== "accetta"; if (sq && me.fin !== null){ me.dsq = true; me.dsqProt = true; }
      const cosa = f.scelta === "accetta" ? "hai accettato la penalità" : f.scelta === "protesta" ? "hai protestato" : f.tipo === "incrocio" ? "non hai accettato la penalità" : "non hai fatto niente";
      R.penList.push((f.tipo === "incrocio" ? "Incrocio con " + laN(f.con) : "Contatto " + protChi(f)) + " a " + rivTempo(f.t) + ": " + cosa + (f.torto ? (f.scelta === "accetta" ? ", e avevi torto: " : ", ma avevi torto: ") + f.why + (sq && me.fin !== null ? ". Squalifica (regola 60.5)." : ".")
        : (f.scelta === "protesta" ? " e avevi ragione: " : f.scelta === "accetta" ? ", ma aveva torto " + laN(f.gu) + ": " : ": aveva torto " + laN(f.gu) + ", e senza protesta nessuno la penalizza: ") + f.why + "."));
      P.log.push("giuria " + f.con.name + " torto " + (f.torto ? "Tu" : f.gu.name) + " regola " + f.regola + " scelta " + f.scelta + (sq && me.fin !== null ? " squalifica" : ""));
    }
  }
  // ---- gli incroci netti di regola 10 senza contatto ----
  /* Il giocatore mure a sinistra, il rivale mure a dritta da T15 s e dritto nell'ultimo secondo; a rotte e velocita' ferme gli scafi si toccherebbero entro T15 s; poi il rivale gira
     di almeno G16 e il giocatore di meno, senza contatto. Si decide 1 s dopo il passaggio previsto. Lontano dalle boe (li' vale la 18), e solo se chiCede da' la 10 contro il giocatore */
  function protTocca(a, b, tc){ // gli scafi, fra tc secondi, si toccano?
    const av = X => { const h = X.S.h * D2R, d = X.S.u * tc; return { x: X.S.x + Math.sin(h) * d, y: X.S.y - Math.cos(h) * d, h: X.S.h }; }, p = av(a), q = av(b);
    return Math.hypot(p.x - q.x, p.y - q.y) < LB + 0.4 && polySep(hullWorld(p), hullWorld(q), p.x, p.y, q.x, q.y).pen >= 0;
  }
  function protIncroci(){
    const P = R.prot, me = R.boats[0]; if (R.t < 0 || R.t - P.tP < PR_PASSO - 1e-6) return; P.tP = R.t;
    const n5 = Math.round(1 / PR_PASSO);
    R.boats.forEach((b, i) => { const H = P.h[i] || (P.h[i] = { q: [b.S.h], da: 0 }), u = H.q[H.q.length - 1]; H.q.push(u + norm180(b.S.h - u)); if (H.q.length > n5 + 1) H.q.shift();
      H.da = tackOf(b) > 0 && b.fin === null && !b.dnf && !b.ocs && !b.S.capsized ? H.da + PR_PASSO : 0; });
    const h0 = P.h[0].q[P.h[0].q.length - 1], pronto = tackOf(me) < 0 && Math.abs(norm180(windOf(me) - me.S.h)) > PR_AM && !me.ocs && !me.S.capsized;
    for (let i = 1; i < R.boats.length; i++){
      const D = R.boats[i], H = P.h[i], h = H.q[H.q.length - 1]; let e = P.inc[i];
      if (e && !e.fatto){ e.gD = Math.max(e.gD, Math.abs(h - e.hD)); e.gP = Math.max(e.gP, Math.abs(h0 - e.hP));
        if (D.virando || D.stacca || D.gDebt > 0 || D.gCum != null || D.sconta || (D.cedeA && !D.cedeA.me)) e.suo = true; } /* gira per motivi suoi (vira, sconta, si stacca o cede a un'altra): non protesta. Nel dubbio il gioco tace */
      const d = Math.hypot(D.S.x - me.S.x, D.S.y - me.S.y);
      if (pronto && d < PR_VICINE && H.da > T15 && H.q.length > n5 && Math.abs(h - H.q[0]) < PR_DRITTA && !(e && e.fatto && R.t - e.tl < PR_FUSI) && !R.marks.some(m => [me, D].some(b => Math.hypot(b.S.x - m.x, b.S.y - m.y) < PR_BOA))){
        const c = chiCede(me, D);
        if (c.cede === me && c.regola === 10) for (let tc = PR_PASSO; tc <= T15 + 1e-6; tc += PR_PASSO) if (protTocca(me, D, tc)){
          if (!e || e.fatto || R.t - e.tl >= PR_FUSI) e = P.inc[i] = { t0: R.t, hD: h, hP: h0, gD: 0, gP: 0, fatto: false };
          e.tl = R.t; e.tc = tc; break; }
      }
      if (e && !e.fatto && R.t > e.tl + e.tc + 1){
        e.fatto = true;
        if (!e.suo && e.gD >= G16 && e.gP < G16 && !(P.tocchi[i] >= e.t0 - 0.5) && D.fin === null && !D.dnf)
          protFatto({ tipo: "incrocio", con: D, torto: true, gu: me, why: "eri mure a sinistra e dovevi lasciare strada a chi era mure a dritta, che ha dovuto cambiare rotta (regola 10)", regola: 10 });
      }
    }
  }
