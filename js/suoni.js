// Scuola di vela, suoni.js — Suoni del gioco (dalla 1.2.5, docs/PROPOSTA-SUONI.md): generati dal browser (Web Audio); dalla 1.2.7 acqua e vela registrate (js/suoni-dati.js, PROPOSTA-SUONI-REGISTRATI.md); dalla 1.2.9 anche vento, sciabordio, sartiame, gorgoglio, gabbiani, scricchiolii, e dalla 1.2.10 Z e gli eventi (PROPOSTA-SUONI-FINE.md). Legge lo stato del gioco e non lo tocca.
// Non chiama la simulazione e non usa Math.random (ha un generatore suo): le regate a seme fisso restano identiche con i suoni accesi o spenti.
  // ======================================================================
  // SUONI
  // ======================================================================
  // ---- impostazione e stato ----
  // 1.3.33 (voce 70, Ale 20 novembre 2026): niente più livelli di volume, solo acceso o spento (il resto lo fa il volume del PC): acceso = 0,6, il livello «alto»
  // di prima, su cui è misurato il picco. A zoom 100% o più vicino i suoni sono pieni; allontanando lo zoom calano tutti gli altri (nodo sMondo), fino a SUONI_MIN.
  // 1.3.34 (Ale, 21 novembre): cala tutto, tranne i segnali (tromba, contatto, boa, arrivo) e il campanello del Coach, che restano pieni. SUONI_MIN 0,35 (−9 dB): ipotesi nostra, da regolare a orecchio.
  const SUONI_KEY = "scuolaVelaSuoni", SUONI_LIV = { spento: 0, acceso: 0.6, mono: 0.6 }, SUONI_MIN = 0.35; /* 1.4.35: «mono» = accesi, senza stereo */
  let suoniLiv = "acceso";
  try { const v = localStorage.getItem(SUONI_KEY); if (v && v in SUONI_LIV) suoniLiv = v; } catch(e){}
  let actx = null, sMaster = null, sMondo = null, sCh = null; // contesto audio, volume generale, catene dei suoni continui
  const suoniReg = [];                         // registro degli eventi suonati, [istante di simulazione, nome, tempo di regata]: lo leggono i collaudi
  const suoniVal = { vento: 0, acqua: 0, vela: 0, acquaVel: 1, acquaFiltro: 0, ritmo: 0, colpi: 0 }; // suoni continui all'ultimo fotogramma (anche senza audio): per i collaudi
  // 1.2.7: acquaVel e acquaFiltro = velocità e filtro del giro d'acqua; ritmo = colpi di vela al secondo; colpi = colpi di vela partiti (anche a gioco muto)
  // 1.2.9: ventoVel, ventoFiltro, onde, sartiame, sartiameVel, gorgoglio = gli altri suoni continui; gabbiani, scricchioli = quanti ne sono partiti (anche a gioco muto)
  Object.assign(suoniVal, { ventoVel: 1, ventoFiltro: 0, onde: 0, sartiame: 0, sartiameVel: 1, gorgoglio: 0, tela: 0, telaVel: 1, gabbiani: 0, scricchioli: 0 });
  /* 1.4.35 (voce 181, docs/PROPOSTA-VOCE-181.md): suoni stereo (vento, rivali vicini, gabbiano che passa, contatto, boa e barca giuria vicine, dal loro lato SULLO SCHERMO:
     con «nord in alto» conta lo schermo, non la barca) e suoni nuovi (mare che cambia, colpi di prua, scotta, acqua alla boa, barca giuria, rivali vicini).
     «accesi, senza stereo»: gli stessi suoni, al centro. SUONI_181 false (solo per le misure, __sv.suoni.v181, da chiamare prima del primo tasto: a suoni partiti non li abbassa): tutto come la 1.4.34, nodi compresi.
     Un generatore a caso suo (sRand2): gabbiani, scricchiolii e colpi del giocatore escono negli stessi istanti di prima. Costanti: ipotesi nostre, da regolare a orecchio. */
  let SUONI_181 = true;
  const K_VENTO = 0.35, K_RIV = 0.8, K_EVENTO = 0.5, D_RIV = 40, D_RIV_PIENO = 5, RIV_ACQUA = 0.6, D_BOA = 15, D_GIURIA = 25, D_VICINO = 3, MARE_FADE = 3.5, SERIE_DB = 3;
  let sNuo = null, sNuoFonte = "attesa", sRot = 0, sMare = null, sSerie = null, sPrua = null, sScotta = 0, sSheetP = null;
  const sRiv = new Map();                       /* per ogni rivale: lato del boma e tempo al prossimo colpo di vela (non si scrive niente sulle barche) */
  let sSeme2 = 0x181;
  const sRand2 = () => { sSeme2 = sSeme2 + 0x6D2B79F5 | 0; let t = Math.imul(sSeme2 ^ sSeme2 >>> 15, 1 | sSeme2); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const sStereo = () => SUONI_181 && suoniLiv === "acceso";
  Object.assign(suoniVal, { ventoPan: 0, rivVoci: 0, rivPan: [], rivColpi: 0, rivBoma: 0, mareW: [1, 0, 0], serie: 1, pieno: 0, spruzzi: 0, prua: 0, scotta: 0, boa: 0, boaPan: 0, giuria: 0, giuriaPan: 0, gabbPan: [], eventoPan: 0 });
  let suoniFonte = "sintetici";                // «registrati» quando acqua e colpi sono decodificati; finché no (o se la decodifica fallisce) restano i sintetici
  let sReg = null, sProssimo = 0;               // suoni registrati decodificati; tempo al prossimo colpo di vela (s di gioco)
  let sAmb = null, sAmbFonte = "attesa", sAmbMs = null; // 1.2.9: gli altri suoni registrati, decodificati dopo acqua e colpi; se la decodifica fallisce il vento resta sintetico e gli altri tacciono
  let sGabb = null, sScr = null;                // tempo al prossimo gabbiano e al prossimo scricchiolio (s di gioco)
  // 1.2.10: i suoni brevi registrati: per ognuno i ritagli (SUONI_DATI.eventi) e il volume (ipotesi nostre, a orecchio). Finché mancano restano quelli di SUONO, sintetici.
  const SUONO_REG = {
    virata:     k => { sTaglio("boma", 0.6, 0.04, k.t); sTaglio("colpo", 0.2, 0.06, k.t + 0.2); },
    strambata:  k => { sTaglio("colpo", 0.5 + 0.5 * k.v, 0.06, k.t); sTaglio("boma", 0.6, 0.04, k.t + 0.05); },
    scuffia:    k => sTaglio("tuffo", 1, 0.04, k.t),
    raddrizzata: k => sTaglio("scolo", 1, 0.05, k.t),
    contatto:   k => sTaglio("scafo", 1, 0.05, k.t, sMaster, k.pan),
    boa:        k => sTaglio("boa", 1, 0.05, k.t, sMaster, k.pan), /* 1.3.67 (voce 18): da 0,8 a 1 come gli altri segnali; il ritaglio più debole alzava la banda di appena 6,1 dB (soglia 6) */
    tromba:     k => sTaglio("tromba", 0.5, 0, k.t, sMaster),
    tromba_lunga: k => sTaglio("tromba_lunga", 0.5, 0, k.t, sMaster),
    arrivo:     k => sTaglio("arrivo", 0.6, 0, k.t, sMaster)
  };
  const suoniMuta = {};                         // solo per il collaudo che ascolta: { sartiame: true } spegne quel suono per confrontare con e senza
  const COLPI_VOL = 0.28 * 4;                   // volume dei colpi di vela col vento forte: 0,28 nella 1.2.7, ×4 (+12 dB) dalla 1.2.8 (Ale, 3 novembre 2026, ascoltando il gioco registrato)
  let sPrev = null, sFase = 0;
  let sSeme = 0x5EA;                           // generatore suo (mulberry32), solo per il fruscio
  const sRand = () => { sSeme = sSeme + 0x6D2B79F5 | 0; let t = Math.imul(sSeme ^ sSeme >>> 15, 1 | sSeme); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

  // ---- avvio: solo dopo il primo tasto o clic (lo chiede il browser) ----
  function suoniAvvia(){
    if (LAB || !SUONI_LIV[suoniLiv]) return;
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return; // browser senza audio: il gioco resta muto
    if (!actx){
      try { actx = new AC(); } catch(e){ actx = null; return; }
      sMaster = actx.createGain(); sMaster.gain.value = SUONI_LIV[suoniLiv]; sMaster.connect(actx.destination);
      sMondo = actx.createGain(); sMondo.gain.value = zoomVol(userZoom); sMondo.connect(sMaster); /* tutti i suoni tranne i segnali, che seguono lo zoom */
      const buf = actx.createBuffer(1, actx.sampleRate * 2, actx.sampleRate), d = buf.getChannelData(0);
      for (let i = 0; i < d.length; i++) d[i] = sRand() * 2 - 1;
      const catena = (tipo, f, q) => { const src = actx.createBufferSource(); src.buffer = buf; src.loop = true; src.playbackRate.value = 0.8 + sRand() * 0.4;
        const fl = actx.createBiquadFilter(); fl.type = tipo; fl.frequency.value = f; fl.Q.value = q; const g = actx.createGain(); g.gain.value = 0;
        src.connect(fl); fl.connect(g); g.connect(sMondo); src.start(); return { fl, g }; };
      sCh = { vento: catena("bandpass", 400, 0.6), acqua: catena("lowpass", 500, 0.7), vela: catena("highpass", 900, 0.8) };
      sCh.buf = buf;
      suoniRegistrati();
    }
    if (actx.state === "suspended") actx.resume().catch(() => {});
  }
  // ---- suoni registrati (1.2.7): decodificati una volta, al primo avvio dell'audio ----
  const sDec = nome => new Promise((ok, no) => { try { const t = atob(SUONI_DATI.ogg[nome]), a = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) a[i] = t.charCodeAt(i);
    const p = actx.decodeAudioData(a.buffer, ok, no); if (p && p.catch) p.catch(no); } catch(e){ no(e); } });
  function sGiro(buffer, f, inizio, dest){ // un giro registrato senza fine, a volume 0: filtro passa-basso, volume e velocità li comanda suoniAgg
    const src = actx.createBufferSource(); src.buffer = buffer; src.loop = true;
    const fl = actx.createBiquadFilter(); fl.type = "lowpass"; fl.frequency.value = f; const g = actx.createGain(); g.gain.value = 0;
    src.connect(fl); fl.connect(g); g.connect(dest || sMondo); src.start(0, inizio * buffer.duration); return { src, fl, g };
  }
  function suoniRegistrati(){
    if (typeof SUONI_DATI === "undefined" || !actx){ suoniFonte = "errore: dati mancanti"; return; }
    const t0 = performance.now(); suoniFonte = "decodifica";
    Promise.all([sDec("acqua"), sDec("colpi")]).then(([acqua, colpi]) => {
      sReg = Object.assign(sGiro(acqua, 1200, sRand()), { colpi, ms: performance.now() - t0 });
      sCh.acqua.g.gain.setTargetAtTime(0, actx.currentTime, 0.1);   // il fruscio sintetico dell'acqua tace: ora suona quello registrato
      suoniFonte = "registrati";
      suoniAmbiente();
    }).catch(e => { suoniFonte = "errore: " + (e && e.message || e); });
  }
  function suoniAmbiente(){ // 1.2.9: la seconda decodifica parte solo dopo la prima, che così resta veloce come prima
    const t0 = performance.now(), nomi = ["vento", "onde", "sartiame", "gorgoglio", "gabbiani", "scricchioli", "tela", "eventi"]; sAmbFonte = "decodifica";
    Promise.all(nomi.map(sDec)).then(([vento, onde, sartiame, gorgoglio, gabbiani, scricchioli, tela, eventi]) => {
      const pV = SUONI_181 ? sPanNodo(sMondo) : null; /* 1.4.35: il vento passa da un pannello stereo */
      sAmb = { vento: sGiro(vento, 2000, sRand(), pV ? pV.ing : undefined), pV, onde: sGiro(onde, 8000, sRand(), sMondo), sartiame: sGiro(sartiame, 8000, sRand()), gorgoglio: sGiro(gorgoglio, 8000, sRand()), tela: sGiro(tela, 8000, sRand()), gabbiani, scricchioli, eventi };
      sCh.vela.g.gain.setTargetAtTime(0, actx.currentTime, 0.02);   // il fruscio sintetico del boma spinto tace: ora suona la tela registrata
      sCh.vento.g.gain.setTargetAtTime(0, actx.currentTime, 0.1);   // il fruscio sintetico del vento tace: ora suona quello registrato
      sAmbMs = performance.now() - t0; sAmbFonte = "registrati";
      if (SUONI_181) suoniNuovi();
    }).catch(e => { sAmbFonte = "errore: " + (e && e.message || e); });
  }
  /* 1.4.35 (voce 181): pannello stereo con il guadagno di radice di 2 davanti. Un suono mono senza pannello esce pieno sui due canali; il pannello a potenza costante
     (specifica Web Audio) lo abbassa di 3 dB: col guadagno davanti, a pan 0 esce identico a prima e la potenza totale non cambia col lato. null senza StereoPannerNode */
  function sPanNodo(dest){
    if (!actx.createStereoPanner) return null;
    const ing = actx.createGain(); ing.gain.value = Math.SQRT2; const p = actx.createStereoPanner(); p.pan.value = 0; ing.connect(p); p.connect(dest); return { ing, p };
  }
  /* una chiamata a un parametro audio costa (passa al filo dell'audio): si fa solo se il valore cambia (prima misura di N1: +19% sul passo) */
  const sPar = (q, v, t, tc) => { if (q.__v !== undefined && Math.abs(q.__v - v) <= 0.005 * Math.abs(v) + 1e-5) return; /* sotto lo 0,5% (0,04 dB) non si sente */ q.__v = v; q.setTargetAtTime(v, t, tc); };
  const sPanImposta = (n, v, t) => { if (n) sPar(n.p.pan, sStereo() ? v : 0, t, 0.1); };
  function suoniNuovi(){ /* terza decodifica, dopo le altre: se fallisce i suoni di prima restano tutti */
    const nomi = ["mare1", "mare2", "pieno", "spruzzi", "boaacqua", "giuria", "eventi2"]; sNuoFonte = "decodifica";
    if (!nomi.every(n => SUONI_DATI.ogg[n])){ sNuoFonte = "errore: dati mancanti"; return; }
    Promise.all(nomi.map(sDec)).then(([mare1, mare2, pieno, spruzzi, boaacqua, giuria, eventi2]) => {
      const vicino = () => { const pn = sPanNodo(sMondo); return pn ? Object.assign(sGiro(boaacqua, 8000, sRand2(), pn.ing), { pn }) : sGiro(boaacqua, 8000, sRand2()); };
      const cGiuria = sPanNodo(sMondo), riv = [0, 1].map(() => { const pn = sPanNodo(sMondo); return Object.assign(sGiro(sReg.src.buffer, 1200, sRand2(), pn ? pn.ing : undefined), { pn }); });
      sNuo = { mare: [sAmb.onde, sGiro(mare1, 8000, sRand2()), sGiro(mare2, 8000, sRand2())], pieno: sGiro(pieno, 8000, sRand2()), spruzzi: sGiro(spruzzi, 8000, sRand2()),
        boa: vicino(), giuria: Object.assign(sGiro(giuria, 8000, sRand2(), cGiuria ? cGiuria.ing : undefined), { pn: cGiuria }), riv, eventi2 };
      sNuoFonte = "registrati";
    }).catch(e => { sNuoFonte = "errore: " + (e && e.message || e); });
  }
  function sRiparti(ch, r){ /* un giro ripartito dal punto r (da 0 a 1, a caso: mare che cambia): sorgente nuova sullo stesso filtro */
    try { ch.src.stop(); } catch(e){}
    const src = actx.createBufferSource(); src.buffer = ch.src.buffer; src.loop = true; src.playbackRate.value = 0.94 + 0.12 * ((r * 7919) % 1); src.connect(ch.fl); src.start(0, r * src.buffer.duration); ch.src = src; /* velocita' a caso +-6%: un tratto ripreso non combacia col primo */
  }
  function sTaglio2(buffer, voce, v, varia, pan, dest){ /* un ritaglio dei suoni nuovi, col generatore sRand2 e il lato (pannello solo in stereo) */
    const src = actx.createBufferSource(); src.buffer = buffer; src.playbackRate.value = 1 - varia + sRand2() * 2 * varia;
    const g = actx.createGain(); g.gain.value = v; src.connect(g); let out = g;
    if (pan && sStereo()){ const pn = sPanNodo(dest || sMondo); if (pn){ pn.p.pan.value = pan; g.connect(pn.ing); out = null; } }
    if (out) out.connect(dest || sMondo); src.start(actx.currentTime + 0.01, voce[0], voce[1]);
  }
  function sPezzo(buffer, voce, v, varia, pan, dest, pan2){ // un ritaglio di un file registrato, una volta sola, con altezza a caso (±varia) e posizione stereo
    const src = actx.createBufferSource(); src.buffer = buffer; src.playbackRate.value = 1 - varia + sRand() * 2 * varia;
    const g = actx.createGain(); g.gain.value = v; src.connect(g); let out = g;
    if (pan && actx.createStereoPanner){ const sp = actx.createStereoPanner(); sp.pan.value = pan; g.connect(sp); out = sp;
      if (pan2 !== undefined){ const t0 = actx.currentTime + 0.01; sp.pan.setValueAtTime(pan, t0); sp.pan.linearRampToValueAtTime(pan2, t0 + voce[1] / src.playbackRate.value); } } /* 1.4.35: il gabbiano che passa */
    out.connect(dest || sMondo); src.start(actx.currentTime + 0.01, voce[0], voce[1]);
  }
  function sTaglio(nome, v, varia, t, dest, pan){ // un ritaglio a caso di un suono breve registrato; se è silenziato per il collaudo non parte; pan: 1.4.35, dal suo lato
    if (suoniMuta[nome]) return;
    const L = SUONI_DATI.eventi[nome], voce = L[Math.floor(sRand() * L.length)], src = actx.createBufferSource(); src.buffer = sAmb.eventi; src.playbackRate.value = 1 - varia + sRand() * 2 * varia;
    const g = actx.createGain(); g.gain.value = v; src.connect(g);
    const pn = pan && sStereo() ? sPanNodo(dest || sMondo) : null; if (pn){ pn.p.pan.value = pan; g.connect(pn.ing); } else g.connect(dest || sMondo); src.start(t, voce[0], voce[1]);
  }
  function sGabbiano(){ // ipotesi nostre: volume da 0,30 a 0,60, altezza ±6%, dovunque fra sinistra e destra
    suoniVal.gabbiani++; const L = SUONI_DATI.gabbiani, voce = L[Math.floor(sRand() * L.length)], v = 0.3 + sRand() * 0.3, pan = sRand() * 1.6 - 0.8;
    const pan2 = SUONI_181 ? (sStereo() ? -pan : pan) : undefined, pan1 = SUONI_181 && !sStereo() ? 0 : pan; /* 1.4.35: in stereo da un lato all'altro; senza stereo al centro */
    if (SUONI_181){ suoniVal.gabbPan.push([+pan1.toFixed(3), +(pan2 === pan ? pan1 : pan2).toFixed(3)]); if (suoniVal.gabbPan.length > 50) suoniVal.gabbPan.shift(); }
    if (suoniAttivi() && sAmb && !suoniMuta.gabbiani) try { sPezzo(sAmb.gabbiani, voce, v, 0.06, pan1, sMondo, pan2 === pan ? undefined : pan2); } catch(e){}
  }
  function sScricchiolio(heel){ // ipotesi nostre: più forte più la barca sbanda, altezza ±8%
    suoniVal.scricchioli++; const L = SUONI_DATI.scricchioli, voce = L[Math.floor(sRand() * L.length)], v = 0.4 + 0.4 * Math.min(1, Math.max(0, heel - 18) / 15);
    if (suoniAttivi() && sAmb && !suoniMuta.scricchioli) try { sPezzo(sAmb.scricchioli, voce, v, 0.08); } catch(e){}
  }
  function sColpo(v){   // un colpo di tela, scelto a caso: 7 volte su 10 forte; altezza ±5%, volume da -4 a +2 dB (ipotesi nostre)
    const C = SUONI_DATI.colpi, cerca = sRand() < 0.7 ? 1 : 0, lista = [];
    C.forti.forEach((f, i) => { if (f === cerca) lista.push(i); });
    const i = lista[Math.floor(sRand() * lista.length)], t = actx.currentTime + 0.01;
    const src = actx.createBufferSource(); src.buffer = sReg.colpi; src.playbackRate.value = 0.95 + sRand() * 0.1;
    const g = actx.createGain(); g.gain.value = v * Math.pow(10, (sRand() * 6 - 4) / 20);
    src.connect(g); g.connect(sMondo); src.start(t, i * C.spazio, C.lungo);
  }
  addEventListener("keydown", suoniAvvia); addEventListener("pointerdown", suoniAvvia);
  document.addEventListener("visibilitychange", () => { if (actx) (document.hidden ? actx.suspend() : actx.resume()).catch(() => {}); });
  /* guadagno dell'ambiente secondo lo zoom: 1 da zoom 1 in su, poi scende con il logaritmo dello zoom (ogni tasto 1/2 cambia lo zoom dello stesso fattore, quindi il volume dello stesso tanto) fino a SUONI_MIN a ZMIN */
  const zoomVol = z => z >= 1 ? 1 : SUONI_MIN + (1 - SUONI_MIN) * Math.min(1, Math.max(0, Math.log(z / ZMIN) / Math.log(1 / ZMIN)));
  function suoniImposta(v){
    if (!(v in SUONI_LIV)) return;
    suoniLiv = v; try { localStorage.setItem(SUONI_KEY, v); } catch(e){}
    if (sMaster) sMaster.gain.setTargetAtTime(SUONI_LIV[v], actx.currentTime, 0.05);
    if (SUONI_LIV[v]) suoniAvvia(); else if (actx) actx.suspend().catch(() => {});
  }
  { const sel = $("suoniSel"); if (sel){ sel.value = suoniLiv; sel.onchange = e => suoniImposta(e.target.value); } } // riga «Suoni» nelle impostazioni (⚙)
  const suoniAttivi = () => !!(actx && SUONI_LIV[suoniLiv] && actx.state === "running");

  // ---- suoni brevi (eventi) ----
  // Ogni evento va nel registro anche a gioco muto; il suono vero solo con l'audio acceso. Forme e numeri: ipotesi nostre, a orecchio.
  function sRumore(t0, dur, tipo, f, vol, attacco = 0.005){
    const src = actx.createBufferSource(); src.buffer = sCh.buf; src.playbackRate.value = 0.7 + sRand() * 0.6;
    const fl = actx.createBiquadFilter(); fl.type = tipo; fl.frequency.value = f; const g = actx.createGain();
    g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(vol, t0 + attacco); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
    src.connect(fl); fl.connect(g); g.connect(sMaster); src.start(t0, sRand()); src.stop(t0 + dur + 0.05);
  }
  function sTono(t0, dur, onda, f, vol, f2 = f, attacco = 0.01, filtro = 0){
    const o = actx.createOscillator(); o.type = onda; o.frequency.setValueAtTime(f, t0); if (f2 !== f) o.frequency.exponentialRampToValueAtTime(f2, t0 + dur);
    const g = actx.createGain(); g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(vol, t0 + attacco); g.gain.setValueAtTime(vol, t0 + Math.max(attacco, dur - 0.08)); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
    let out = o; if (filtro){ const fl = actx.createBiquadFilter(); fl.type = "lowpass"; fl.frequency.value = filtro; o.connect(fl); out = fl; }
    out.connect(g); g.connect(sMaster); o.start(t0); o.stop(t0 + dur + 0.05);
  }
  /* 1.3.34: il campanello del Coach, leggerissimo (due armoniche che si spengono come una campana); non segue lo zoom, come i segnali. Ipotesi nostre: 1760 e 2637 Hz, 0,9 s, volumi 0,09 e 0,045 (portati da 0,06 e 0,03 dopo la prima misura: C3 3,5 dB in una prova su tre) */
  function sCampana(t0){
    [[1760, 0.09, 0.9], [2637, 0.045, 0.55]].forEach(([f, vol, dur]) => { const o = actx.createOscillator(); o.type = "sine"; o.frequency.value = f; const g = actx.createGain();
      g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(vol, t0 + 0.004); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur); o.connect(g); g.connect(sMaster); o.start(t0); o.stop(t0 + dur + 0.05); });
  }
  const SUONO = {
    campanello: k => sCampana(k.t),
    virata:     k => { sRumore(k.t, 0.5, "bandpass", 700, 0.35, 0.08); sTono(k.t + 0.25, 0.18, "sine", 110, 0.25, 70); },
    strambata:  k => { sRumore(k.t, 0.25, "highpass", 1500, 0.4 + 0.4 * k.v); sTono(k.t, 0.25, "sine", 90, 0.5 + 0.4 * k.v, 55, 0.003); },
    scuffia:    k => { sTono(k.t, 0.3, "sine", 80, 0.6, 40, 0.003); sRumore(k.t + 0.05, 1.4, "lowpass", 1400, 0.6, 0.02); },
    raddrizzata: k => { sRumore(k.t, 1.2, "bandpass", 1800, 0.25, 0.1); },
    contatto:   k => { sTono(k.t, 0.25, "sine", 65, 0.8, 45, 0.003); sRumore(k.t, 0.2, "lowpass", 500, 0.5); },
    boa:        k => { sTono(k.t, 0.3, "triangle", 190, 0.5, 170, 0.003); sTono(k.t, 0.2, "sine", 380, 0.25, 360, 0.003); },
    tromba:     k => { [233, 236].forEach(f => sTono(k.t, 0.8, "sawtooth", f, 0.18, f, 0.03, 1100)); },
    tromba_lunga: k => { [233, 236].forEach(f => sTono(k.t, 2.0, "sawtooth", f, 0.18, f, 0.03, 1100)); },
    arrivo:     k => { [311, 314].forEach(f => sTono(k.t, 0.35, "sawtooth", f, 0.12, f, 0.02, 1300)); },
    passo:      k => { sTono(k.t, 0.35, "sine", 880, 0.18); sTono(k.t + 0.12, 0.45, "sine", 1320, 0.14); },
    prova:      k => { sTono(k.t, 0.3, "sine", 660, 0.18); sTono(k.t + 0.15, 0.3, "sine", 880, 0.16); sTono(k.t + 0.3, 0.5, "sine", 1320, 0.14); }
  };
  function suona(nome, v = 0, pan = 0){ /* pan: 1.4.35, lato del contatto e della boa (solo i suoni registrati) */
    suoniReg.push([+simTime.toFixed(3), nome, mode === "race" && R ? +R.t.toFixed(3) : null]); if (suoniReg.length > 2000) suoniReg.shift();
    if (suoniAttivi()) try { (sAmb && SUONO_REG[nome] || SUONO[nome])({ t: actx.currentTime + 0.01, v, pan }); } catch(e){} // 1.2.10: registrato se c'è, altrimenti sintetico
  }

  // ---- lettura dello stato, a ogni fotogramma ----
  // fermo: pausa, istruzioni, menu o moviola. Gli eventi non si leggono finché il gioco è fermo (il confronto riprende da dove era),
  // i suoni continui scendono a zero solo nel menu e nella moviola.
  function suoniStato(){
    const r = mode === "race" && R ? R : null, b = r ? bandiereR() : null;
    return { S, R: r, mode, chiave: mode + ":" + (mode === "lesson" ? lessonIdx + "/" + stepIdx : mode === "mission" ? missionIdx : ""),
      virate: S.tacks, strambate: (S.gybesV || 0) + (S.gybesC || 0), scuf: !!S.capsized, fatto: mode === "lesson" && !!stepDone, finita: mode === "mission" && !!S.finished,
      es: r && r.es ? r.es.esito : null, nTocchi: r ? r.nTocchi || 0 : 0, nBoa: r ? r.nBoa || 0 : 0,
      fin: r ? r.boats.map(o => o.fin !== null) : [], flag: b ? { classe: b.classe, P: b.P, X: b.X } : null };
  }
  function suoniAgg(dt, fermo, muto){
    if (LAB) return;
    // continui: vento apparente, velocità, vela che sbatte (ipotesi nostre le curve; crescono sempre coi numeri, criterio S3)
    const aws = Math.max(0, info.aws || 0), u = Math.abs(S.u || 0);
    const sbatte = !S.capsized && aws > 1 && (Math.abs(info.awa) < BOAT.luffA0 + BOAT.luffW * 0.5 || info.alpha < 6);
    /* voce 175: fruscio della raffica, dove il vento apparente e' basso (poppa): g = vento vero sulla barca oltre il 105% del medio, al massimo al 125%;
       pesa (1 - aws / 7) e sparisce sopra 7 m/s apparenti (bolina), per non superare il tetto S2. 0,45, 105-125% e 7 m/s: ipotesi nostre */
    const gRaff = env.tws > 0 ? clamp((local.tws / env.tws - 1.05) / 0.20, 0, 1) * clamp(1 - aws / 7, 0, 1) : 0;
    suoniVal.raffica = gRaff; suoniVal.vento = muto ? 0 : 0.03 + 0.42 * Math.pow(Math.min(1.5, aws / 10), 1.5) + 0.45 * gRaff;
    suoniVal.acqua = muto ? 0 : S.capsized ? 0.04 : 0.04 + 0.4 * Math.min(1, u / 3);
    sFase += dt * (3 + 0.45 * aws) * 2 * Math.PI;
    suoniVal.vela = muto ? 0 : S.pushing ? 0.12 : sbatte ? 0.28 * Math.min(1, aws / 8) * (0.35 + 0.65 * Math.max(0, Math.sin(sFase))) : 0;
    // 1.2.7, acqua registrata: più veloce (da 0,85 a 1,12 volte) e più chiara (filtro da 1.200 a 6.000 Hz) con la barca veloce (ipotesi nostre)
    const uf = Math.min(1, u / 3); suoniVal.acquaVel = 0.85 + 0.27 * uf; suoniVal.acquaFiltro = 1200 + 4800 * uf;
    // 1.2.7, vela registrata: colpi veri, 1 + 0,35 × vento apparente in nodi al secondo, intervallo a caso fra 0,6 e 1,4 volte il medio (ipotesi nostre).
    // Il conto dei colpi va anche a gioco muto o senza audio (lo leggono i collaudi); fermo o muto, niente colpi.
    const colpiOn = !muto && !fermo && sbatte && !S.pushing;
    suoniVal.ritmo = colpiOn ? 1 + 0.35 * aws * KN : 0;
    if (!colpiOn) sProssimo = 0;
    else { sProssimo -= dt; if (sProssimo <= 0){ suoniVal.colpi++; sProssimo = (0.6 + sRand() * 0.8) / suoniVal.ritmo;
      if (suoniAttivi() && sReg) try { sColpo(COLPI_VOL * Math.min(1, aws / 8)); } catch(e){} } }
    // 1.2.9 (PROPOSTA-SUONI-FINE.md §3, ipotesi nostre): vento registrato, sciabordio, sartiame sopra i 12 nodi apparenti, gorgoglio con la pala in stallo
    suoniVal.ventoVel = 0.9 + 0.2 * Math.min(1, aws / 10); suoniVal.ventoFiltro = 1000 + 350 * aws + 900 * gRaff; /* voce 175 */
    suoniVal.zoomVol = zoomVol(userZoom);
    suoniVal.onde = muto ? 0 : 0.10 + 0.08 * Math.min(1, local.tws / 8);
    const kSart = Math.min(1, Math.max(0, aws * KN - 12) / 10); suoniVal.sartiame = muto ? 0 : 0.22 * kSart; suoniVal.sartiameVel = 0.9 + 0.2 * kSart;
    suoniVal.tela = muto || !S.pushing ? 0 : 0.42 + Math.min(1, aws / 10); suoniVal.telaVel = 0.9 + 0.2 * Math.min(1, aws / 10); // 1.2.10: boma spinto (Z), ipotesi nostre
    suoniVal.gorgoglio = muto || fermo || S.capsized || !S.stall ? 0 : 0.8 * Math.min(1, u / 3);
    // gabbiani e scricchiolii: il tempo conta solo a gioco in corso; il conto va anche a gioco muto (lo leggono i collaudi)
    if (!muto && !fermo){
      if (sGabb === null) sGabb = 25 + sRand() * 45;
      sGabb -= dt; if (sGabb <= 0){ sGabb = 25 + sRand() * 45; sGabbiano(); }
      const heel = Math.abs(S.heel || 0);
      if (!S.capsized && heel > 18){ if (sScr === null) sScr = 2.5 + sRand() * 3.5; sScr -= dt; if (sScr <= 0){ sScr = 2.5 + sRand() * 3.5; sScricchiolio(heel); } }
    }
    if (suoniAttivi()){
      const t = actx.currentTime;
      if (sMondo) sMondo.gain.setTargetAtTime(suoniVal.zoomVol, t, 0.15);
      if (sAmb){
        const su = (ch, n) => ch.g.gain.setTargetAtTime(suoniMuta[n] ? 0 : suoniVal[n], t, 0.25);
        su(sAmb.vento, "vento"); if (!(SUONI_181 && sNuo)) su(sAmb.onde, "onde"); /* 1.4.35: con i suoni nuovi lo sciabordio lo comanda suoni181 */ su(sAmb.sartiame, "sartiame"); su(sAmb.gorgoglio, "gorgoglio"); sAmb.tela.g.gain.setTargetAtTime(suoniMuta.tela ? 0 : suoniVal.tela, t, 0.05); sAmb.tela.src.playbackRate.setTargetAtTime(suoniVal.telaVel, t, 0.3);
        sAmb.vento.src.playbackRate.setTargetAtTime(suoniVal.ventoVel, t, 0.5); sAmb.vento.fl.frequency.setTargetAtTime(suoniVal.ventoFiltro, t, 0.25);
        sAmb.sartiame.src.playbackRate.setTargetAtTime(suoniVal.sartiameVel, t, 0.5);
      } else { sCh.vento.g.gain.setTargetAtTime(suoniVal.vento, t, 0.25); sCh.vento.fl.frequency.setTargetAtTime(250 + 55 * aws, t, 0.25); }
      if (sReg){
        sReg.g.gain.setTargetAtTime(suoniMuta.acqua ? 0 : suoniVal.acqua, t, 0.2); /* 1.4.35: muta solo per i collaudi */ sReg.src.playbackRate.setTargetAtTime(suoniVal.acquaVel, t, 0.3); sReg.fl.frequency.setTargetAtTime(suoniVal.acquaFiltro, t, 0.2);
        sCh.vela.g.gain.setTargetAtTime(S.pushing && !sAmb ? suoniVal.vela : 0, t, 0.02);   // con i colpi registrati il fruscio sintetico resta solo per il boma spinto (Z), finché non c'è la tela registrata (1.2.10)
      } else {
        sCh.acqua.g.gain.setTargetAtTime(suoniVal.acqua, t, 0.2); sCh.acqua.fl.frequency.setTargetAtTime(300 + 220 * u, t, 0.2);
        sCh.vela.g.gain.setTargetAtTime(suoniVal.vela, t, 0.02);
      }
    }
    if (SUONI_181) suoni181(dt, fermo, muto, u);
    // eventi
    const n = suoniStato();
    if (muto){ sPrev = null; return; }
    if (fermo) return;
    const p = sPrev; sPrev = n;
    if (!p || p.S !== n.S || p.chiave !== n.chiave || p.R !== n.R){ // barca, passo, modalità o regata nuova: niente suoni del passato,
      if (n.R && (!p || p.R !== n.R)) suoniBandiere(bandiereAl(-n.R.cd - 1e-6, n.R.cd), n.flag); // salvo i segnali della regata nuova, che partono da «nessuna bandiera»
      return;
    }
    suoniEventi(p, n);
  }
  // ---- 1.4.35 (voce 181): suoni nuovi e lato sullo schermo, a ogni fotogramma ----
  /* lato sullo schermo, da -1 (tutto a sinistra) a 1: la componente orizzontale, sullo schermo, della direzione dalla barca al punto. Rotazione come view() (disegno.js):
     «prua in alto» -rotta, «nord in alto» 0 (la vista della rotta ottimale si apre solo in moviola, dove i suoni tacciono) */
  let sRc = 1, sRs = 0;                         /* coseno e seno di sRot, una volta per fotogramma */
  const sLato = (x, y) => { const dx = x - S.x, dy = y - S.y, d = Math.hypot(dx, dy); return d < 0.5 ? 0 : (dx * sRc - dy * sRs) / d; };
  const sScegli = nome => { const L = SUONI_DATI.eventi2[nome]; return L[Math.floor(sRand2() * L.length)]; };
  let sBoeK = null, sBoe = [];
  function sBoeVicine(){ /* boe vere vicine: in regata lo spillo e le boe del percorso (quelle del cancello una per una), nelle prove quelle della prova; rifatte solo se cambia la regata o la prova */
    const k = mode === "race" && R && R.marks ? R : curMarks;
    if (k !== sBoeK){ sBoeK = k; sBoe = k === R ? [R.pin, ...(R.cb ? [R.cb] : []), ...boeFisiche().map(e => e[1])] : curMarks || []; } /* la barca del comitato conta come boa nei tocchi (revisore, 13 dic) */
    return sBoe;
  }
  function sLatoTocco(){
    if (!SUONI_181 || !R || !R.toccoUlt) return 0;
    const [i, j] = R.toccoUlt.split("-").map(Number), A = R.boats[i], B = R.boats[j]; if (!A || !B) return 0;
    const v = K_EVENTO * sLato((A.S.x + B.S.x) / 2, (A.S.y + B.S.y) / 2); suoniVal.eventoPan = +v.toFixed(3); return sStereo() ? v : 0;
  }
  function sLatoBoa(){
    if (!SUONI_181) return 0;
    const L = sBoeVicine(); if (!L.length) return 0;
    const m = L.reduce((a, q) => Math.hypot(q.x - S.x, q.y - S.y) < Math.hypot(a.x - S.x, a.y - S.y) ? q : a);
    const v = K_EVENTO * sLato(m.x, m.y); suoniVal.eventoPan = +v.toFixed(3); return sStereo() ? v : 0;
  }
  function sColpoRiv(v, pan){ /* un colpo di vela di un rivale: come sColpo, col generatore sRand2 e dal suo lato */
    const C = SUONI_DATI.colpi, cerca = sRand2() < 0.7 ? 1 : 0, lista = []; C.forti.forEach((f, i) => { if (f === cerca) lista.push(i); });
    sTaglio2(sReg.colpi, [lista[Math.floor(sRand2() * lista.length)] * C.spazio, C.lungo], v * Math.pow(10, (sRand2() * 6 - 4) / 20), 0.05, pan);
  }
  let sRivR = null, sAcc181 = 0; const sRv = [];
  function suoni181(dt, fermo, muto, u){
    sAcc181 += dt; if (sAcc181 < 0.05) return; dt = sAcc181; sAcc181 = 0;   /* 20 volte al secondo: i parametri arrivano morbidi (0,1-0,5 s); a ogni fotogramma costava +19% sul passo (N1) */
    const V = suoniVal, kn = local.tws * KN, st = sStereo(), va = !muto && !fermo, suona1 = () => suoniAttivi() && sNuo;
    sRot = opt.view === "prua" ? -S.h * D2R : 0; sRc = Math.cos(sRot); sRs = Math.sin(sRot);
    // (a) il vento dal suo lato: direzione da cui arriva il vento apparente (rotta + awa), sullo schermo
    V.ventoPan = st ? K_VENTO * Math.sin((S.h + (info.awa || 0)) * D2R + sRot) : 0;
    // (f) il mare che cambia: tre giri di sciabordio in alternanza (dissolvenza MARE_FADE s a potenza costante, ogni 9-15 s, il nuovo da un punto a caso);
    // serie di onde: volume che sale e scende di ±SERIE_DB dB con periodo a caso fra 20 e 60 s; strato pieno da 10 nodi, spruzzi da 12 (ipotesi nostre)
    if (!sMare) sMare = { cur: 0, prox: -1, t: 9 + sRand2() * 6, f: 0 };
    if (va){
      if (sMare.prox < 0){ sMare.t -= dt; if (sMare.t <= 0){ sMare.prox = (sMare.cur + 1 + Math.floor(sRand2() * 2)) % 3; sMare.f = 0; const r = sRand2(); if (suona1()) try { sRiparti(sNuo.mare[sMare.prox], r); } catch(e){} } }
      else { sMare.f += dt / MARE_FADE; if (sMare.f >= 1){ sMare.cur = sMare.prox; sMare.prox = -1; sMare.t = 9 + sRand2() * 6; } } /* 9-15 s piu' la dissolvenza: meno dei 20 s del giro (prima 12-22: un giro poteva ripetersi da solo, M1 0,995) */
    }
    const w = V.mareW; w[0] = w[1] = w[2] = 0; if (sMare.prox < 0) w[sMare.cur] = 1; else { w[sMare.cur] = Math.cos(sMare.f * Math.PI / 2); w[sMare.prox] = Math.sin(sMare.f * Math.PI / 2); }
    if (!sSerie) sSerie = { ph: 0, per: 20 + sRand2() * 40 };
    if (va){ sSerie.ph += dt / sSerie.per; if (sSerie.ph >= 1){ sSerie.ph -= 1; sSerie.per = 20 + sRand2() * 40; } }
    V.serie = Math.pow(10, SERIE_DB * Math.sin(2 * Math.PI * sSerie.ph) / 20);
    V.pieno = muto ? 0 : 0.10 * clamp((kn - 10) / 4, 0, 1) * V.serie;
    V.spruzzi = muto ? 0 : 0.12 * clamp((kn - 12) / 5, 0, 1) * Math.min(1, u / 2) * V.serie; /* 13 dic, dopo la prima misura di M2 (+0,6 dB): prima 0,08 da 14 a 18 nodi */
    // (f4) la prua che batte sull'onda: di bolina (vento vero entro 70 gradi dalla prua) da 12 nodi, colpi al secondo 0,1 + 0,08 x velocita' in m/s, intervallo a caso 0,6-1,4 volte
    const twa = Math.abs(norm180(local.twd - S.h)), batte = va && !S.capsized && twa < 70 && kn >= 12 && u > 0.5;
    if (!batte) sPrua = null;
    else { const rit = 0.1 + 0.08 * u; if (sPrua === null) sPrua = (0.6 + sRand2() * 0.8) / rit; sPrua -= dt;
      if (sPrua <= 0){ sPrua = (0.6 + sRand2() * 0.8) / rit; V.prua++; if (suona1() && !suoniMuta.prua) try { sTaglio2(sNuo.eventi2, sScegli("prua"), 0.35 + 0.35 * clamp((kn - 12) / 6, 0, 1), 0.08, 0); } catch(e){} } }
    // (g) la scotta nel bozzello: scotta che si muove piu' di 0,1 al secondo (i tasti la muovono di 0,27); un fruscio subito e poi ogni 0,45 s, piu' forte se veloce
    const sh = ctl.sheet; if (sSheetP === null) sSheetP = sh;
    const ds = Math.abs(sh - sSheetP), vs = dt > 0 && ds <= 0.1 ? ds / dt : 0; sSheetP = sh;   /* un salto oltre 0,1 in un passo lo fa il gioco (raddrizzata, partenza, lezione), non la mano: niente fruscio (revisore) */
    if (va && vs > 0.1){ sScotta -= dt; if (sScotta <= 0){ sScotta = 0.45; V.scotta++; if (suona1() && !suoniMuta.scotta) try { const k = Math.min(1, vs / 0.27); sTaglio2(sNuo.eventi2, sScegli("scotta"), 0.25 + 0.45 * k, 0.1, 0); } catch(e){} } }
    else sScotta = 0;
    // (b, j) i rivali vicini: acqua sullo scafo e vela che sbatte dei due piu' vicini entro D_RIV m; il boma che passa di chiunque viri entro D_RIV m.
    // Vicinanza: piena entro D_RIV_PIENO m, poi col quadrato fino a zero a D_RIV
    if (R !== sRivR){ sRiv.clear(); sRivR = R; }
    let b1 = null, b2 = null, d1 = Infinity, d2 = Infinity;
    if (mode === "race" && R && R.boats){
      for (const b of R.boats){ if (b.me) continue; let m = sRiv.get(b); if (!m){ m = { bs: b.S.boomSide, c: null }; sRiv.set(b, m); }
        const d = Math.hypot(b.S.x - S.x, b.S.y - S.y); if (d >= D_RIV){ m.bs = b.S.boomSide; m.c = null; continue; }
        if (d < d1){ b2 = b1; d2 = d1; b1 = b; d1 = d; } else if (d < d2){ b2 = b; d2 = d; }
        const k = Math.pow(clamp((D_RIV - d) / (D_RIV - D_RIV_PIENO), 0, 1), 2), pan = K_RIV * sLato(b.S.x, b.S.y);
        if (b.S.boomSide !== m.bs){ m.bs = b.S.boomSide; if (va && k > 0 && !b.S.capsized){ V.rivBoma++; if (suoniAttivi() && sAmb && !suoniMuta.rivali) try { sTaglio2(sAmb.eventi, SUONI_DATI.eventi.boma[Math.floor(sRand2() * SUONI_DATI.eventi.boma.length)], 0.3 * k, 0.04, pan); } catch(e){} } }
        const bi = b.info, sb = !!bi && !b.S.capsized && bi.aws > 1 && (Math.abs(bi.awa) < BOAT.luffA0 + BOAT.luffW * 0.5 || bi.alpha < 6);
        if (!(va && sb && k > 0)) m.c = null;
        else { const rit = 1 + 0.35 * bi.aws * KN; if (m.c === null) m.c = (0.6 + sRand2() * 0.8) / rit; m.c -= dt;
          if (m.c <= 0){ m.c = Math.max(0, m.c + (0.6 + sRand2() * 0.8) / rit); V.rivColpi++; if (suoniAttivi() && sReg && !suoniMuta.rivali) try { sColpoRiv(COLPI_VOL * Math.min(1, bi.aws / 8) * RIV_ACQUA * k, pan); } catch(e){} } } }
    }
    const rv = sRv; rv.length = 0; V.rivPan.length = 0;   /* i due piu' vicini (due canali d'acqua), trovati nel giro sopra */
    const voce = (b, d) => { if (!b) return;
      const ub = Math.min(1, Math.abs(b.S.u || 0) / 3), k = Math.pow(clamp((D_RIV - d) / (D_RIV - D_RIV_PIENO), 0, 1), 2), pan = st ? K_RIV * sLato(b.S.x, b.S.y) : 0;
      rv.push({ vol: muto ? 0 : RIV_ACQUA * (b.S.capsized ? 0.04 : 0.04 + 0.4 * ub) * k, vel: 0.85 + 0.27 * ub, fil: 1200 + 4800 * ub, pan }); V.rivPan.push(pan); };
    voce(b1, d1); voce(b2, d2);
    V.rivVoci = muto ? 0 : rv.length;
    // (h, i) la boa vicina (acqua contro la boa, entro D_BOA m) e la barca giuria vicina (bandiera e drizza, entro D_GIURIA m): volume che cresce in linea retta
    // fino a pieno a D_VICINO m (la boa) e 5 m (la giuria), dal loro lato. Solo il suono: la boa a 15 m si vede gia' (regola dei gabbiani della 1.2.9)
    const B = sBoeVicine(); let db = Infinity, mb = null; for (const q of B){ const d = Math.hypot(q.x - S.x, q.y - S.y); if (d < db){ db = d; mb = q; } }
    V.boa = muto || !mb ? 0 : 0.5 * clamp((D_BOA - db) / (D_BOA - D_VICINO), 0, 1); V.boaPan = st && mb ? K_RIV * sLato(mb.x, mb.y) : 0;
    const cb = mode === "race" && R && R.cb ? R.cb : null, dg = cb ? Math.hypot(cb.x - S.x, cb.y - S.y) : Infinity;
    V.giuria = muto || !cb ? 0 : 0.4 * clamp((D_GIURIA - dg) / (D_GIURIA - 5), 0, 1); V.giuriaPan = st && cb ? K_RIV * sLato(cb.x, cb.y) : 0;
    if (!suoniAttivi()) return;
    const t = actx.currentTime;
    if (sAmb && sAmb.pV) sPanImposta(sAmb.pV, V.ventoPan, t);
    if (!sNuo) return;
    for (let i = 0; i < 3; i++) sPar(sNuo.mare[i].g.gain, suoniMuta.onde ? 0 : V.onde * w[i] * V.serie, t, 0.25);
    sPar(sNuo.pieno.g.gain, suoniMuta.pieno ? 0 : V.pieno, t, 0.5); sPar(sNuo.spruzzi.g.gain, suoniMuta.spruzzi ? 0 : V.spruzzi, t, 0.5);
    sPar(sNuo.boa.g.gain, suoniMuta.boa ? 0 : V.boa, t, 0.25); sPanImposta(sNuo.boa.pn, V.boaPan, t);
    sPar(sNuo.giuria.g.gain, suoniMuta.giuria ? 0 : V.giuria, t, 0.25); sPanImposta(sNuo.giuria.pn, V.giuriaPan, t);
    for (let k = 0; k < 2; k++){ const ch = sNuo.riv[k], r = rv[k]; sPar(ch.g.gain, r && !suoniMuta.rivali ? r.vol : 0, t, 0.25);
      if (r){ sPar(ch.src.playbackRate, r.vel, t, 0.3); sPar(ch.fl.frequency, r.fil, t, 0.2); sPanImposta(ch.pn, r.pan, t); } }
  }
  function suoniEventi(p, n){
    if (n.virate > p.virate) suona("virata");
    if (n.strambate > p.strambate) suona("strambata", Math.min(1, local.tws / 8));
    if (n.scuf && !p.scuf) suona("scuffia");
    if (!n.scuf && p.scuf) suona("raddrizzata");
    if (n.fatto && !p.fatto) suona("passo");
    if (n.finita && !p.finita) suona("prova");
    if (n.es === "ok" && p.es !== "ok") suona("passo");
    if (!n.R) return;
    for (let k = p.nTocchi; k < n.nTocchi; k++) suona("contatto", 0, sLatoTocco()); /* 1.3.98: a ogni tocco fra due scafi (R.nTocchi, regate.js), non solo ai contatti con la penalita' */
    if (n.nBoa > p.nBoa) suona("boa", 0, sLatoBoa());
    n.fin.forEach((f, i) => { if (f && !p.fin[i]) suona("arrivo"); });
    if (n.flag && p.flag) suoniBandiere(p.flag, n.flag);
  }
  function suoniBandiere(pf, nf){ // regola 26: un suono all'avviso, al preparatorio e al via, uno lungo a un minuto; regola 29.1: un suono con la X
    if (nf.classe && !pf.classe) suona("tromba");
    if (nf.P && !pf.P) suona("tromba");
    if (!nf.P && pf.P) suona("tromba_lunga");
    if (!nf.classe && pf.classe) suona("tromba");
    if (nf.X && !pf.X) suona("tromba");
  }
