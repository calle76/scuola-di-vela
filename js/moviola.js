// Scuola di vela, moviola.js — «Rivedi»: tutta la regata registrata in memoria, con i segni (tasto O, contatti, boe), e riproduzione a fine gara (1.0.58; regata intera dalla 1.0.76).
// Dalla 1.0.3 il gioco è diviso in file caricati in ordine da index.html (script classici, variabili condivise): vedi docs/archivio/PROPOSTA-DIVISIONE-CODICE.md.

  // ======================================================================
  // MOVIOLA (1.0.58; dalla 1.0.76 tutta la regata, docs/PROPOSTA-MOVIOLA-INTERA.md)
  // Solo lettura sulla simulazione: dal conto alla rovescia all'arrivo (o al ritiro) del giocatore copia le posizioni di tutte le barche
  // a 10 al secondo, non chiama Math.random e non scrive nel gioco. Il tasto O, ogni contatto e ogni boa toccata mettono un SEGNO
  // (un orario e una scritta), anche prima del via. A fine regata «Rivedi» riproduce tutta la regata a gioco fermo, sostituendo per un
  // attimo lo stato delle barche (come drawOther) e rimettendolo a posto all'uscita. Costanti (ipotesi nostre): 10 campioni/s, al
  // massimo 60 minuti (oltre si tengono gli ultimi 60), 10 s prima del segno quando ci si salta, passo delle frecce 5 s.
  // Fino alla 1.0.75: spezzoni di 18 s (10 prima e 8 dopo il segno), al massimo 12, solo dopo lo sparo.
  // ======================================================================
  const RIV_DT = 0.1, RIV_MAX_F = 36000, RIV_PRIMA = 10, RIV_PASSO = 5, RIV_VEL = [1, 0.5, 0.25, 4, 8];
  const riv = { all: [], segni: [], acc: 0, nMan: 0, on: false, pos: 0, speed: 1, playing: true, bk: null, tagliata: false, fine: null };
  const rivTempo = t => { const s = Math.floor(Math.abs(t)); return (t < 0 ? "−" : "") + Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); };
  const rivCount = () => riv.all.length > 1 ? 1 : 0;   // per il pulsante Rivedi: c'è qualcosa da rivedere

  // ---- registrazione ----
  function rivReset(){ riv.all = []; riv.segni = []; riv.acc = 0; riv.nMan = 0; riv.tagliata = false; riv.fine = null; riv.pos1 = []; riv.pAcc = 1; riv.manT = []; riv.boeT = []; riv.nm = null; riv.nt = 0; riv.leg = null; /* 1.4.5 (voce 162) */ $("finDecRow").hidden = true; } /* 1.3.94: la riga del momento decisivo della regata prima non resta */
  /* voce 128 (docs/PROPOSTA-VOCE-128.md, pezzo 2; Ale 30 nov: «se è un tasto sulla moviola ok, si può vedere o no»): il momento decisivo è un segno in più, raggiunto con
     «segno dopo»; «Rivedi» parte come prima. Dal via il posto del giocatore ogni secondo (riv.pos1, classifica di ranking()); all'arrivo il tratto di RIV_DEC s in cui ha
     guadagnato più posti diventa un segno. RIV_DEC: ipotesi nostra. Solo con altre barche in acqua; niente segno se non ha mai guadagnato posti */
  const RIV_DEC = 25;
  /* 1.4.5 (voce 162, docs/archivio/PROPOSTA-VOCE-162.md; via di Ale del 6 dic): il momento decisivo puo' essere anche posti persi, un salto di vento o la manovra fatta meglio.
     Metro comune: i metri guadagnati sui rivali in corsa (metri all'arrivo, come in coaClou: distanza dalla prossima boa piu' i lati dopo), non sulla rotta ottimale
     (costa circa 1 s di calcolo e c'e' solo in Deriva: scelta dichiarata nella proposta). Segni nella moviola: al massimo DEC_MAX, il piu' pesante e' «il momento decisivo».
     Costanti, ipotesi nostre: DEC_MIN m, salto di almeno SALTO_MIN gradi in SALTO_FIN s (vento del campo senza raffiche), effetto misurato nei SALTO_FIN s dopo il salto
     e nei MAN_FIN s dopo la manovra; manovra pulita senza altre manovre entro DEC_ZZ s; giro di boa se una boa e' girata entro DEC_BOA s. RIV_DEC_VARI false: come nella 1.4.4 */
  const DEC_MIN = 10, SALTO_MIN = 10, SALTO_FIN = 60, MAN_FIN = 60, DEC_ZZ = 15, DEC_BOA = 10, DEC_MAX = 3;
  let RIV_DEC_VARI = true;
  function rivResti(){ /* metri all'arrivo di ogni barca; null per chi non e' in corsa */
    const M = R.marks.map(m => [m.x, m.y]).concat([[(R.pin.x + R.cb.x) / 2, (R.pin.y + R.cb.y) / 2]]), dopo = M.map(() => 0);
    for (let k = M.length - 2; k >= 0; k--) dopo[k] = dopo[k + 1] + Math.hypot(M[k + 1][0] - M[k][0], M[k + 1][1] - M[k][1]);
    return R.boats.map(b => b.fin !== null || b.dnf || b.dsq || b.ocs || b.leg < 1 || b.leg > M.length ? null : Math.round(Math.hypot(b.S.x - M[b.leg - 1][0], b.S.y - M[b.leg - 1][1]) + dopo[b.leg - 1]));
  }
  function rivGuadagno(L, i, j){ /* metri guadagnati dal giocatore sui rivali in corsa fra le righe i e j di riv.pos1 (media sui rivali); null se non si puo' dire */
    const a = L[i][2], b = L[j][2]; if (!a || !b || a[0] === null || b[0] === null) return null;
    let s = 0, n = 0; for (let k = 1; k < a.length; k++) if (a[k] !== null && b[k] !== null){ s += (b[k] - b[0]) - (a[k] - a[0]); n++; }
    return n ? s / n : null;
  }
  const rivRiga = (L, t) => { let j = 0; while (j < L.length - 1 && L[j][0] < t) j++; return j; };
  const rivMetri = m => (m >= 0 ? "+" : "−") + Math.abs(Math.round(m)) + " m sulla flotta";
  function rivCandidati(){
    const L = riv.pos1, C = [], fine = L.length ? L[L.length - 1][1] : 0;
    /* posti guadagnati e persi: il tratto di RIV_DEC s col cambio di posto piu' grande */
    for (const verso of [1, -1]){ let best = null;
      for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length && L[j][0] - L[i][0] <= RIV_DEC; j++){ const g = (L[i][1] - L[j][1]) * verso; if (g > 0 && (!best || g > best.g)) best = { g, i, j }; }
      if (!best) continue; const m = rivGuadagno(L, best.i, best.j); if (m === null || m * verso <= 0) continue;
      const posti = best.g + (best.g > 1 ? " posti " : " posto ") + (verso > 0 ? (best.g > 1 ? "guadagnati" : "guadagnato") : (best.g > 1 ? "persi" : "perso")) + " in " + Math.max(1, Math.round(L[best.j][0] - L[best.i][0])) + " s";
      C.push({ peso: Math.abs(m), t: L[best.i][0] + RIV_PRIMA, tipo: verso > 0 ? "guadagnati" : "persi", breve: posti,
        txt: best.g + (best.g > 1 ? " posti " : " posto ") + (verso > 0 ? (best.g > 1 ? "guadagnati" : "guadagnato") : (best.g > 1 ? "persi" : "perso")) + " in " + Math.max(1, Math.round(L[best.j][0] - L[best.i][0])) + " s (" + rivMetri(m) + ")" }); }
    /* salto di vento: il vento del campo cambia di almeno SALTO_MIN gradi in SALTO_FIN s; conta quanto hai guadagnato nei SALTO_FIN s dopo */
    { let best = null;
      for (let i = 0, dopo = -1e9; i < L.length; i++){ if (L[i][0] < dopo) continue; const j = rivRiga(L, L[i][0] + SALTO_FIN); if (L[j][0] - L[i][0] < SALTO_FIN - 1.5) break;
        const d = norm180(L[j][3] - L[i][3]); if (Math.abs(d) < SALTO_MIN) continue;
        let js = i; while (js < j && Math.abs(norm180(L[js][3] - L[i][3])) < SALTO_MIN) js++; /* il secondo in cui il salto arriva a SALTO_MIN */
        const k = rivRiga(L, L[js][0] + SALTO_FIN); dopo = L[js][0] + SALTO_FIN; if (L[k][0] - L[js][0] < SALTO_FIN - 1.5) continue;
        const m = rivGuadagno(L, js, k); if (m !== null && (!best || Math.abs(m) > Math.abs(best.m))) best = { m, t: L[js][0], d: Math.round(Math.abs(d)) }; }
      if (best) C.push({ peso: Math.abs(best.m), t: best.t, tipo: "salto", breve: "salto di vento preso " + (best.m > 0 ? "bene" : "male") + ", " + rivTempo(best.t), txt: "il salto di vento di " + best.d + "° a " + rivTempo(best.t) + ", preso " + (best.m > 0 ? "bene" : "male") + " (" + rivMetri(best.m) + " nel minuto dopo)" }); }
    /* la manovra fatta meglio: pulita (nessun'altra entro DEC_ZZ s), che fa guadagnare nei MAN_FIN s dopo, col posto tenuto fino all'arrivo */
    { let best = null; const T = riv.manT.filter(x => x[0] >= 0);
      for (const [tm, tipo] of T){ if (riv.manT.some(x => x[0] !== tm && Math.abs(x[0] - tm) <= DEC_ZZ)) continue; /* anche le manovre prima del via */
        const i = rivRiga(L, tm), k = rivRiga(L, tm + MAN_FIN); if (L[k][0] - tm < MAN_FIN - 1.5) continue;
        const m = rivGuadagno(L, i, k); if (m === null || m <= 0 || fine > L[k][1]) continue;
        if (!best || m > best.m) best = { m, t: tm, nome: riv.boeT.some(b => Math.abs(b - tm) <= DEC_BOA) ? "il giro di boa" : "la " + tipo + " pulita" }; }
      if (best) C.push({ peso: best.m, t: best.t, tipo: "manovra", breve: best.nome.replace(/^(il|la) /, "") + " a " + rivTempo(best.t), txt: best.nome + " a " + rivTempo(best.t) + " (" + rivMetri(best.m) + " nel minuto dopo)" }); }
    return C.filter(c => c.peso >= DEC_MIN).sort((a, b) => b.peso - a.peso).slice(0, DEC_MAX);
  }
  /* 1.4.6 (oss. 164): i momenti scelti vanno anche nel file della registrazione, il decisivo per primo (n 1), con tipo, peso in metri, istante e testo della moviola */
  function rivDecRegistra(){
    if (!ses.on) return;
    riv.segni.filter(g => g.dec).sort((a, b) => b.primo - a.primo).forEach((g, n) => sesEv("momento_decisivo", (n + 1) + " " + (g.tipo || "guadagnati") + " " + Math.round(g.peso || 0) + " " + g.t.toFixed(1) + " " + g.label));
  }
  function rivDeciso(){
    const C = RIV_DEC_VARI ? rivCandidati() : [];
    if (C.length){
      /* breve: la riga della schermata finale, su una riga sola accanto a «Guardalo» (in Firefox la schermata del torneo ha solo 24 px liberi a 1360x650) */
      C.forEach((c, n) => riv.segni.push({ label: (n ? "Un altro momento: " : "Il momento decisivo: ") + c.txt, breve: "Momento decisivo: " + c.breve, primo: !n, auto: true, dec: true, peso: c.peso, tipo: c.tipo, t: c.t }));
      riv.segni.sort((a, b) => a.t - b.t); rivDecRegistra(); finDecAggiorna(); return; }
    const L = riv.pos1; let best = null;
    for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length && L[j][0] - L[i][0] <= RIV_DEC; j++){ const g = L[i][1] - L[j][1]; if (g > 0 && (!best || g > best.g)) best = { g, t0: L[i][0], t1: L[j][0] }; }
    if (best){
      riv.segni.push({ label: "Il momento decisivo: " + best.g + (best.g > 1 ? " posti guadagnati" : " posto guadagnato") + " in " + Math.max(1, Math.round(best.t1 - best.t0)) + " s", auto: true, dec: true, primo: true, peso: 0, tipo: "guadagnati", t: best.t0 + RIV_PRIMA });
      riv.segni.sort((a, b) => a.t - b.t); }
    rivDecRegistra(); finDecAggiorna(); /* 1.3.94: la riga a fine regata, subito */
  }
  function rivCapture(t, dt){ // a ogni passo della regata, dal conto alla rovescia finché il giocatore non ha finito (o si è ritirato)
    if (!R || (R.phase !== "pre" && R.phase !== "race")) return;
    if (riv.fine === R) return;   // dopo l'arrivo del giocatore non si copia più
    const me = R.boats[0], ultimo = me.fin !== null || me.dnf;
    if (R.t >= 0 && R.boats.length > 1 && !R.es){ riv.pAcc += dt; if (riv.pAcc >= 1 || ultimo){ riv.pAcc = 0; riv.pos1.push([t, ranking().indexOf(me) + 1, rivResti(), ventoDa([], shiftSt ? shiftDeg : 0, simTime, 0, 0).twd]); } if (ultimo) rivDeciso(); } /* voce 128 */
    { const n = (S.tacks || 0) + (S.gybesC || 0) + (S.gybesV || 0); /* 1.4.5 (voce 162): le manovre e i giri di boa del giocatore, per il momento decisivo */
      if (riv.nm !== null && n > riv.nm) riv.manT.push([t, (S.tacks || 0) > riv.nt ? "virata" : "strambata"]); riv.nm = n; riv.nt = S.tacks || 0;
      if (riv.leg !== null && me.leg > riv.leg && riv.leg >= 1) riv.boeT.push(t); riv.leg = me.leg; }
    riv.acc += dt; if (riv.acc < RIV_DT && !ultimo && riv.all.length) return; riv.acc = 0;
    const fr = { t, b: R.boats.map(b => { const s = b.S; return [s.x, s.y, s.h, s.heel, s.u, s.dispBoom, s.boom, s.boomSide, s.capsized ? 1 : 0, s.hike || 0].concat(s.fiocco ? [s.latoV || 0, s.jibAng, !!s.farfallaOn, s.collo ? s.colloLato : 0, !!s.jibSbatte, s.fiLato || 0, fiOmbra(Math.abs(((b === me ? info : b.info) || info).awa || 0))] : []); }) }; /* F2.2: la barca a due ha anche il lato sottovento e il fiocco */
    if (R.ombra) fr.c = [me.cop || 0, me.copDa ? R.boats.indexOf(me.copDa) : -1]; // 1.3.3 (docs/PROPOSTA-COACH.md): quanto vento toglie il cono al giocatore, e chi; solo lettura
    riv.all.push(fr);
    if (riv.all.length > RIV_MAX_F){ riv.all.shift(); riv.tagliata = true; }
    if (ultimo) riv.fine = R;
  }
  function rivMark(label, auto){ // un segno sulla regata; false se non si può (non in regata, o già finita per il giocatore)
    if (!R || (R.phase !== "pre" && R.phase !== "race") || riv.fine === R) return false;
    if (!auto) riv.nMan++;
    riv.segni.push({ label, auto, t: R.t });
    return true;
  }
  addEventListener("keydown", e => {
    if (riv.on || e.repeat || e.key.toLowerCase() !== "o" || e.ctrlKey || e.metaKey || e.altKey || mode !== "race" || sesTyping()) return;
    if (rivMark("Il tuo segno n. " + (riv.nMan + 1) + ", a " + rivTempo(R ? R.t : 0), false)){ toast("Momento segnato: lo rivedi a fine regata"); if (ses.on) sesEv("segno_rivedi", String(riv.nMan)); } // 1.0.60: lo stesso numero sta nel file della registrazione
  });

  // ---- riproduzione ----
  const rivT0 = () => riv.all[0].t, rivDur = () => riv.all[riv.all.length - 1].t - riv.all[0].t;
  const rivPosDi = t => clamp(t - rivT0(), 0, rivDur());
  function rivApri(){
    if (riv.all.length < 2 || riv.on) return;
    const arrs = new Set(R.boats.map(b => b.wake).concat([wake]));
    riv.bk = { S: R.boats.map(b => Object.assign({}, b.S)), wake: new Map([...arrs].map(a => [a, a.splice(0)])) }; // scie nascoste: non coincidono con le posizioni registrate
    releaseKeys(); riv.on = true; riv.playing = true; riv.speed = 1;
    const primo = riv.segni.find(g => g.t >= rivT0() && !g.dec); /* voce 128: il momento decisivo non sposta l'inizio */
    riv.pos = rivPosDi((primo ? primo.t : 0) - RIV_PRIMA);   // si parte 10 s prima del primo segno, o 10 s prima dello sparo
    $("finOv").hidden = true; $("movBar").hidden = false; document.querySelector(".panel").classList.remove("fin"); stringi($("standings")); /* 1.2.41: la classifica torna visibile, le righe lunghe si rimisurano */
    rivTacche(); rivMostra(); $("movPlay").focus();   // 1.0.76: il fuoco su Pausa, così lo spazio mette in pausa (su «Chiudi» chiudeva)
  }
  /* 1.3.94 (voce 128, pezzo 4; Ale 1 dic: «il momento decisivo non l'ho visto a fine regata»): la schermata finale lo annuncia e «Guardalo» apre la moviola
     10 s prima del segno, cioe' all'inizio del tratto in cui hai guadagnato posti. «Rivedi» resta com'era */
  const rivDecSegno = () => riv.segni.find(g => g.dec && g.primo) || null; /* 1.4.5 (voce 162): il piu' pesante, segnato da rivDeciso (a pari peso il primo dei candidati) */
  function rivApriDec(){
    const g = rivDecSegno(); if (!g) return;
    rivApri(); if (!riv.on) return;
    riv.pos = rivPosDi(g.t - RIV_PRIMA); rivMostra();
  }
  function rivChiudi(){
    if (!riv.on) return;
    R.boats.forEach((b, k) => Object.assign(b.S, riv.bk.S[k]));
    riv.bk.wake.forEach((items, a) => a.push(...items)); riv.bk = null;
    if (rot.largo) rotLargo(false); $("movLargo").hidden = true; rotPannello(false); // 1.2.32: chiusa la rotta ottimale, la barra laterale torna sempre
    riv.on = false; rot.on = false; $("movBar").hidden = true; $("coach").hidden = true; /* 1.3.3: il coach solo con la rotta ottimale */ releaseKeys(); finShow();
  }
  function rivTacche(){ // un segno = una tacca sul cursore
    const d = Math.max(0.1, rivDur());
    $("movSegni").innerHTML = riv.segni.filter(g => g.t >= rivT0()).map(g => `<i style="left:${(100 * rivPosDi(g.t) / d).toFixed(2)}%" title="${g.label.replace(/"/g, "&quot;")}"></i>`).join("");
  }
  function rivApplica(){
    const fr = riv.all, T = rivT0() + clamp(riv.pos, 0, rivDur());
    let lo = 0, hi = fr.length - 1; while (hi - lo > 1){ const m = (lo + hi) >> 1; if (fr[m].t <= T) lo = m; else hi = m; } // ricerca binaria: la regata intera ha migliaia di copie
    const a = fr[lo], b = fr[hi], f = b.t > a.t ? clamp((T - a.t) / (b.t - a.t), 0, 1) : 0;
    const L = (p, q) => p + (q - p) * f;
    riv.cop = a.c ? a.c[0] : 0; /* 1.3.69: il vento tolto dal cono al giocatore in questo istante, per le frecce del vento (rotVentoMoviola, js/rotta.js) */
    R.boats.forEach((bt, k) => {
      const p = a.b[k], q = b.b[k], s = bt.S, n = f < 0.5 ? p : q;
      s.x = L(p[0], q[0]); s.y = L(p[1], q[1]); s.h = p[8] !== q[8] ? n[2] : norm360(p[2] + norm180(q[2] - p[2]) * f); s.heel = L(p[3], q[3]); s.u = L(p[4], q[4]); // 1.2.22: alla scuffiata e alla raddrizzata la prua cambia di colpo, non si mescola (collaudo_moviola V1, 9,84° con la 1.2.21). 1.3.10: sbandamento e velocità erano finiti dentro questo commento dalla 1.2.22 (tests/controllo_commenti.py)
      s.dispBoom = L(p[5], q[5]); s.boom = L(p[6], q[6]); s.boomSide = n[7]; s.capsized = !!n[8]; s.hike = n[9];
      if (s.fiocco){ s.latoV = n[10]; s.jibAng = n[11]; s.farfallaOn = n[12]; s.collo = !!n[13]; s.colloLato = n[13]; s.jibSbatte = n[14]; s.fiLato = n[15] || 0; s.fiOmb = p[16] === undefined || q[16] === undefined ? 1 : L(p[16], q[16]); } /* 1.5.8: quanto la randa copre il fiocco, solo per il disegno: qui info e' ferma alla fine della regata */
    });
    $("movPos").value = Math.round(1000 * riv.pos / Math.max(0.1, rivDur()));
    $("movT").textContent = rivTempo(T) + (riv.tagliata ? " (tenuti gli ultimi 60 minuti)" : "");
    const g = rivSegnoVicino(T);
    $("movTit").textContent = rot.on && rot.res ? rot.res.testo : g ? "Segno " + (riv.segni.indexOf(g) + 1) + " di " + riv.segni.length + " — " + g.label : "Tutta la regata" + (riv.segni.length ? " — " + riv.segni.length + (riv.segni.length === 1 ? " segno" : " segni") + ": ↑ ↓ per saltarci" : "");
    const T0 = T + 0.05;
    $("movPrev").disabled = !riv.segni.some(x => x.t - RIV_PRIMA < T - 0.5); $("movNext").disabled = !riv.segni.some(x => x.t - RIV_PRIMA > T0);
  }
  const rivSegnoVicino = T => { let best = null; for (const g of riv.segni) if (T >= g.t - RIV_PRIMA && T <= g.t + 8) best = g; return best; }; // il segno «in corso»: da 10 s prima a 8 s dopo
  function rivMostra(){
    $("movPlay").textContent = riv.playing ? "Pausa" : "Riprendi";
    $("movSpd").textContent = riv.speed === 0.5 ? "½×" : riv.speed === 0.25 ? "¼×" : riv.speed + "×";
    rivApplica();
  }
  function rivTick(dt){ // chiamata dal ciclo del gioco al posto della simulazione
    if (riv.playing){ riv.pos += dt * riv.speed; if (riv.pos >= rivDur()){ riv.pos = rivDur(); riv.playing = false; rivMostra(); return; } } // alla fine si ferma
    rivApplica();
  }
  const rivSposta = d => { riv.pos = clamp(riv.pos + d, 0, rivDur()); rivMostra(); };
  const rivSegno = d => { // al segno dopo (d = 1) o prima (d = −1), 10 s prima del segno
    const T = rivT0() + riv.pos, ok = riv.segni.filter(g => d > 0 ? g.t - RIV_PRIMA > T + 0.05 : g.t - RIV_PRIMA < T - 0.5);
    if (!ok.length) return; const g = d > 0 ? ok[0] : ok[ok.length - 1]; riv.pos = rivPosDi(g.t - RIV_PRIMA); riv.playing = true; rivMostra(); };
  const rivPausa = () => { if (!riv.playing && riv.pos >= rivDur()) riv.pos = 0; riv.playing = !riv.playing; rivMostra(); };
  const rivVel = v => { riv.speed = v; rivMostra(); };
  $("finRev").onclick = rivApri; $("finDec").onclick = rivApriDec; $("movLargo").onclick = () => rotLargo(!rot.largo); $("movAss").onclick = e => { rotAssVai("ass"); if (e.detail) $("movPlay").focus(); }; /* rotta.js si carica dopo */ $("movEsc").onclick = rivChiudi; $("movPrev").onclick = () => rivSegno(-1); $("movNext").onclick = () => rivSegno(1);
  $("movPlay").onclick = rivPausa; $("movSpd").onclick = () => rivVel(RIV_VEL[(RIV_VEL.indexOf(riv.speed) + 1) % RIV_VEL.length]);
  $("movPos").oninput = e => { if (!riv.on) return; /* 1.0.60: a moviola chiusa il cursore non fa niente (collaudo_ricarica lo sposta lo stesso) */ riv.playing = false; riv.pos = e.target.value / 1000 * rivDur(); rivMostra(); };
  addEventListener("keydown", e => { // durante la moviola i tasti sono solo suoi: la barca non si guida
    if (!riv.on) return;
    e.stopPropagation();
    const tag = e.target.tagName;
    if (e.key === "Escape"){ e.preventDefault(); rivChiudi(); }
    else if (tag === "INPUT" && (e.key === "ArrowLeft" || e.key === "ArrowRight")) return;   // sul cursore le frecce lo muovono da sole
    else if (tag === "BUTTON" && (e.key === " " || e.key === "Enter")) return;               // su un pulsante spazio e Invio lo premono
    else if (e.key === "ArrowLeft"){ e.preventDefault(); rivSposta(-RIV_PASSO); }
    else if (e.key === "ArrowRight"){ e.preventDefault(); rivSposta(RIV_PASSO); }
    else if (e.key === "ArrowUp"){ e.preventDefault(); rivSegno(-1); }
    else if (e.key === "ArrowDown"){ e.preventDefault(); rivSegno(1); }
    else if (e.key === " "){ e.preventDefault(); rivPausa(); }
    else if ("12345".includes(e.key) && e.key.length === 1){ rivVel(RIV_VEL[+e.key - 1]); }
    else if (e.key.toLowerCase() === "r"){ riv.pos = 0; rivMostra(); }
    else if (e.key.toLowerCase() === "b" && rot.on && !$("movLargo").hidden){ e.preventDefault(); rotLargo(!rot.largo); } // 1.2.32: solo con la rotta ottimale aperta
    else if (e.key.toLowerCase() === "v" && rot.on){ e.preventDefault(); rotAssVai(rot.vista === "ass" ? "ott" : "ass"); } // 1.2.40: la migliore in assoluto, a richiesta; 1.4.60: poi V passa da una scheda all'altra
  }, true);
