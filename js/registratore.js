// Scuola di vela, registratore.js — Registratore di sessione (0.18).
// Dalla 1.0.3 il gioco è diviso in file caricati in ordine da index.html (script classici, variabili condivise): vedi docs/archivio/PROPOSTA-DIVISIONE-CODICE.md.
  // ======================================================================
  // REGISTRATORE DI SESSIONE (0.18)
  // Spento a ogni apertura della pagina; il file si crea nel browser, nessuna connessione.
  // Solo lettura: non chiama Math.random e non scrive variabili del gioco, quindi la simulazione è identica al bit con o senza.
  // Tutto per confronto fra un fotogramma e il precedente: contatori, registro, messaggi, testi, tasti, impostazioni.
  // ======================================================================
  const AND_CODE = { "Angolo morto": "AM", "Bolina stretta": "BS", "Bolina larga": "BL", "Traverso": "TR", "Lasco": "LA", "Gran lasco": "GL", "Poppa": "PO" };
  const SES_KEY = { ArrowLeft: "←", ArrowRight: "→", ArrowUp: "↑", ArrowDown: "↓", " ": "spazio", cazza: "W(cazza)", lasca: "S(lasca)", q: "Q(vista)", c: "C(fiocco a collo)" }; // solo i tasti del gioco
  const SES_CNT = [["tacks", "virata"], ["gybesC", "strambata"], ["gybesV", "strambata_vela_aperta"], ["capsizes", "scuffia"], ["markIdx", "boa"]];
  const sesNuova = () => ({ on: false, offAt: null, pause: 0, start: null, set0: "", lines: [], t: 0, sim: 0, nextS: 0, dirty: false, flash: 0, marks: [], cnt: {}, andT: {}, msgN: {}, msgT: {}, stepT: {}, stepName: {}, L: null,
    auto: false, taglio: 0, pz: 0, p0: 0, ult: 0, nome: "", quando: "", sit: "", marc: "", torn: "" }); // da auto in poi: registrazione automatica di regata (1.0.60)
  const ses = sesNuova();
  const sesTs = () => ses.auto && R ? R.t : ses.t; // registrazione automatica: t = secondi di regata (negativi prima del via)
  const sesT = () => sesTs().toFixed(ses.auto ? 2 : 1); // automatica: centesimi, perché le righe sono 10 al secondo
  const sesLine = s => { ses.lines.push(s); ses.dirty = !ses.auto; };
  const sesEv = (type, det) => { ses.cnt[type] = (ses.cnt[type] || 0) + 1; sesLine("E " + sesT() + " " + type + (det ? " " + det : "")); };
  const sesTyping = () => { const a = document.activeElement; return !!a && (a.tagName === "TEXTAREA" || a.isContentEditable || (a.tagName === "INPUT" && !["checkbox", "radio", "range", "button"].includes(a.type))); };
  const sesSet = () => "frecce=" + opt.helm + " vista=" + opt.view + " barra_al_centro=" + (opt.autoCenter ? "sì" : "no") + " barra_al_centro_prove=" + (opt.autoCenterComp ? "sì" : "no") +
    " scotta_automatica=" + (opt.autoSheet ? "sì" : "no") + " suggerimenti=" + (opt.hint ? "sì" : "no") + " frecce_vento=" + (opt.arrows ? "sì" : "no") + " rosa_angolo_morto=" + (opt.dead ? "sì" : "no") + " tutti_strumenti=" + (opt.allInstr ? "sì" : "no") + " layline=" + opt.layline + " scarso_buono=" + opt.scarso + " semaforo=" + (opt.sem ? "sì" : "no") + " cono=" + (opt.cono ? "sì" : "no") + " zona=" + (opt.zona ? "sì" : "no") +
    " fantasma=" + (opt.ghost ? "sì" : "no") + " vento=" + Math.round(env.twd) + "° " + Math.round(env.tws * KN) + "kn raffiche=" + gustLevel + " avversari=" + (mode === "race" && R && R.liv ? R.liv : opt.aiLevel) + /* 1.3.54: il livello della regata, non quello del menu */ (mode === "race" && R && R.v214 ? " guida_rivali=tutte" : "") + (mode === "race" && R && R.prot ? " protesta=sì" : "") + /* 1.4.65: la guida «guardano tutte» dell'allenamento (voce 214); con la guida di oggi la riga resta com'era */ " preparazione=" + opt.countdown + "s" + (LAB ? labSet() : "");
  const sesMode = () => mode + (mode === "lesson" ? lessonIdx : mode === "mission" ? missionIdx : mode === "race" ? raceIdx : "");
  const sesModeName = () => mode === "lesson" ? "lezione " + (lessonIdx + 1) + " «" + LESSONS[lessonIdx].title + "»" : mode === "mission" ? "«" + $("mTitle").textContent + "»"
    : mode === "race" ? "regata «" + $("rTitle").textContent + "»" : mode === "free" ? "navigazione libera" : "menu";
  const sesKeys = () => [...keys, ...semHeld].filter(k => SES_KEY[k]);
  const sesDlg = () => ({ impostazioni: $("setDlg").open, glossario: $("gloss").open, quiz: $("quiz").open, istruzioni: briefing });
  const sesHint = () => mode !== "menu" && !$("hint").hidden && $("hint").textContent !== "—" ? $("hint").dataset.intero || $("hint").textContent : "";
  function sesBase(){ // fotografa lo stato attuale, senza eventi
    const L = ses.L = { mode: null, S, step: null, done: stepDone, sim: simTime, reg, regV: Object.assign({}, reg), toast: S && S.toast, keys: sesKeys(), dlg: sesDlg(),
      set: sesSet(), hint: "", cand: "", candT: 0, rule: "", err: "", leg: null, fin: S && S.finished, cap: S && S.capsized, righting: S && S.righting };
    SES_CNT.forEach(([k]) => L[k] = S ? S[k] : 0);
  }
  // ---- le altre barche della regata (1.0.52, docs/PROPOSTA-REGISTRATORE-TUTTE-LE-BARCHE.md) ----
  // Solo lettura di R: una riga B al secondo per ogni avversario (insieme alla S del giocatore), e gli eventi avv_* e contatto_barche.
  // Un contatto è un nuovo valore in R.contacts (la definizione del gioco); il motivo è la voce nuova di R.penList (righe Q).
  // «Fermo»: sotto FERMO_KN per FERMO_S secondi di gioco dopo il via; «riparte» sopra RIPARTE_KN (ipotesi nostre, isteresi).
  const FERMO_KN = 0.5, RIPARTE_KN = 1, FERMO_S = 5;
  const regNome = b => b.me ? "Tu" : (b.sigla || b.name); // 1.2.33: nelle righe del file il nome di sempre, senza spazi (Tu, Rossa, Verde, Blu); i nomi del torneo stanno nell'intestazione
  const sesStato = b => [b.ocs && "ocs", b.S.capsized && "scuf", b.fin !== null && "arr", b.dsq && "dsq", b.dnf && "dnf", b.goStart && b.leg === 0 && "via", b.cedeA && "cede:" + regNome(b.cedeA)].filter(Boolean).join(",") || "-";
  const sesAvv = b => ({ leg: b.leg, ocs: b.ocs, cap: b.S.capsized, fin: b.fin !== null, pen: b.pen || 0, pp: b.pp || 0, sba: b.leg >= 1 && b.leg <= R.marks.length && b.rnd < 0, rin: b.rinvio || 0, rv: b.rinvioVia || 0, still: 0, fermo: false });
  function sesAltre(dSim, riga){
    const L = ses.L;
    if (mode !== "race" || !R){ L.AR = null; return; }
    if (R !== L.AR){ L.AR = R; L.A = {}; L.cop = {}; L.sem = undefined; L.semC = L.semO = 0; R.boats.forEach(b => { if (!b.me) L.A[regNome(b)] = sesAvv(b); }); L.ct = Object.assign({}, R.contacts); L.pl = R.penList.length; L.zona = Object.assign({}, R.zona || {}); } // accesa a regata in corso: le voci già presenti non si scrivono
    for (const b of R.boats){
      if (b.me) continue;
      const A = L.A[regNome(b)], n = regNome(b), kn = Math.abs(b.S.u) * KN;
      if (b.leg > A.leg) sesEv("avv_lato", n + " " + b.leg);
      if (b.ocs && !A.ocs) sesEv("avv_ocs", n);
      if (b.S.capsized && !A.cap) sesEv("avv_scuffia", n);
      if (b.fin !== null && !A.fin) sesEv("avv_arrivo", n + " " + Math.round(b.fin) + "s");
      if ((b.pen || 0) > A.pen) sesEv("avv_penalita", n + " +" + ((b.pen || 0) - A.pen) + "s");
      if ((b.pp || 0) > A.pp) sesEv("avv_penalita", n + " +" + ((b.pp || 0) - A.pp) + "pt");
      const sba = b.leg >= 1 && b.leg <= R.marks.length && b.rnd < 0;
      if (sba && !A.sba) sesEv("avv_boa_lato_sbagliato", n);
      if ((b.rinvio || 0) > A.rin) sesLine("D " + sesT() + " " + n + " virata " + b.rinvio); /* 1.3.57: la 4B (cambiaBordoGuarda) rimanda la virata o la partenza */
      if ((b.rinvioVia || 0) > A.rv) sesLine("D " + sesT() + " " + n + " partenza " + b.rinvioVia);
      if (dSim > 0 && R.t >= 0 && b.fin === null && !b.dnf){
        if (!A.fermo){ A.still = kn < FERMO_KN ? A.still + dSim : 0;
          if (A.still >= FERMO_S){ A.fermo = true; sesEv("avv_fermo", n + " lato " + b.leg + " " + b.S.x.toFixed(1) + " " + b.S.y.toFixed(1)); } }
        else if (kn > RIPARTE_KN){ A.fermo = false; A.still = 0; sesEv("avv_riparte", n); }
      }
      Object.assign(A, { leg: b.leg, ocs: b.ocs, cap: b.S.capsized, fin: b.fin !== null, pen: b.pen || 0, pp: b.pp || 0, sba, rin: b.rinvio || 0, rv: b.rinvioVia || 0 });
    }
    for (const key in R.contacts) if (L.ct[key] !== R.contacts[key]){ const [i, j] = key.split("-"), c = R.contColpa && R.contColpa[key];
      sesEv("contatto_barche", regNome(R.boats[i]) + " " + regNome(R.boats[j]) + (c ? " colpa " + (c.g ? regNome(c.g) : "nessuno") + " regola " + c.r : "")); } /* 1.3.46 (voce 55): con chi ha la colpa */
    if (R.sem !== L.semC || R.semB !== L.semO){ const sem = (R.sem || "spento") + (R.sem && R.semB ? " " + regNome(R.semB) : ""); if (L.sem !== undefined && sem !== L.sem) sesEv("semaforo", sem); L.sem = sem; L.semC = R.sem; L.semO = R.semB; } /* 1.3.46: colore del semaforo del giocatore e la sua barca, a ogni cambioo */
    // 1.2.25 (docs/PROPOSTA-CONO-D-OMBRA.md): una barca coperta da un'altra per più del 10% del vento da almeno 2 s di gioco, e quando torna libera
    if (R.ombra && dSim > 0) for (const b of R.boats){ const C = L.cop[regNome(b)] || (L.cop[regNome(b)] = { t: 0, on: false }), k = b.fin === null && !b.dnf ? b.cop || 0 : 0;
      if (k > 0.10){ C.t += dSim; if (!C.on && C.t >= 2){ C.on = true; sesEv("coperta", regNome(b) + " da " + regNome(b.copDa) + " " + Math.round(k * 100) + "%"); } }
      else { if (C.on) sesEv("libera", regNome(b)); C.on = false; C.t = 0; } }
    if (R.zona || L.zona){ const Z = R.zona || {}, P = L.zona || {}; /* 1.3.49 (voce 49): regola 18, debito di spazio alla boa aperto e chiuso */
      for (const k in Z) if (P[k] !== Z[k]) sesEv("zona", regNome(Z[k].deve) + " deve_spazio " + regNome(Z[k].a) + (Z[k].r183 ? " 18.3" : ""));
      for (const k in P) if (Z[k] !== P[k]) sesEv("zona_fine", regNome(P[k].deve) + " " + regNome(P[k].a));
      L.zona = Object.assign({}, Z); }
    if (R.marca){ const b = R.boats[R.marca], on = !!b.marcaOn, prima = L.marcaR === R && L.marca; /* 1.3.50 (voce 74): la marcatura comincia e finisce */
      if (on !== !!prima) sesEv(on ? "marca" : "marca_fine", regNome(b)); L.marcaR = R; L.marca = on; }
    L.ct = Object.assign({}, R.contacts);
    if (R.prot){ if (L.prR !== R){ L.prR = R; L.prN = 0; } for (; L.prN < R.prot.log.length; L.prN++) sesEv("protesta", R.prot.log[L.prN]); } /* 1.4.89 (voce 223) */
    for (; L.pl < R.penList.length; L.pl++) sesLine("Q " + sesT() + " " + R.penList[L.pl]);
    const vs = Math.floor(R.t + 1e-6), conV = riga && (vs !== L.vs || L.vsR !== R); if (conV){ L.vs = vs; L.vsR = R; } /* 1.3.57: righe V, una al secondo */
    if (riga) for (const b of R.boats){
      if (b.me) continue;
      if (conV) sesLine(["V", sesT(), regNome(b), (windAt(b.S.x, b.S.y).tws * KN).toFixed(1), Math.round((b.cop || 0) * 100)].join(" "));
      const st = sesStato(b);
      sesLine(["B", sesT(), regNome(b), b.S.x.toFixed(1), b.S.y.toFixed(1), Math.round(b.S.h), (b.S.u * KN).toFixed(1), Math.round(norm180(windAt(b.S.x, b.S.y).twd - b.S.h)), b.leg, st].join(" "));
    }
  }
  function sesTick(dt, noDraw){
    if (ses.auto && (mode !== "race" || R !== sesAutoR)) sesChiudi("interrotta");
    if (!ses.on && mode === "race" && R && !R.es && R !== sesAutoR && R.t < 2 - opt.countdown) sesApri(); // solo all'inizio del conto alla rovescia: spegnere la registrazione a mano a regata in corso non ne apre una a metà
    if (!ses.on) return;
    const L = ses.L; ses.t += dt;
    const n0 = ses.lines.length;
    if (ses.auto && R.t >= ses.taglio) ses.nextS = 0; // le righe di questo istante chiudono il pezzo e aprono il successivo
    // schermata, ricomincia, passo di lezione
    const mk = sesMode(), sk = mode === "lesson" ? (lessonIdx + 1) + "." + (stepIdx + 1) : null;
    if (mk !== L.mode){ L.mode = mk; sesEv("apre", sesModeName());
      if (mode === "race" && R && R.t >= 0 && R.boats[0].fin === null) sesEv("regata_in_corso", "lato " + R.boats[0].leg + " t=" + Math.round(R.t) + "s"); } // 0.21.2: registrazione accesa a regata partita: la partenza non c'è nel file
    else if (S !== L.S && mode !== "menu" && sk === L.step) sesEv("ricomincia", sesModeName());
    if (sk !== L.step){ L.step = sk; if (sk){ ses.stepName[sk] = $("lTitle").textContent; sesLine("L " + sesT() + " " + sk + " «" + ses.stepName[sk] + "»"); } }
    if (sk) ses.stepT[sk] = (ses.stepT[sk] || 0) + dt;
    if (S !== L.S){ L.S = S; SES_CNT.forEach(([k]) => L[k] = S[k]); L.toast = S.toast; L.fin = S.finished; L.cap = S.capsized; L.righting = S.righting; }
    if (stepDone && !L.done) sesEv("passo_completato", sk);
    L.done = stepDone;
    // eventi della barca
    const twa = norm180(local.twd - S.h);
    SES_CNT.forEach(([k, name]) => { if (S[k] > L[k]) for (let n = L[k]; n < S[k]; n++) sesEv(name, k === "markIdx" ? String(n + 1) : (twa > 0 ? "mure_a_dritta" : "mure_a_sinistra") + " " + (S.u * KN).toFixed(1) + "kn"); L[k] = S[k]; });
    if (S.righting > 0 && !(L.righting > 0)) sesEv("raddrizza");
    if (!S.capsized && L.cap) sesEv("raddrizzata");
    L.righting = S.righting; L.cap = S.capsized;
    if (S.finished && !L.fin) sesEv("arrivo", Math.round(S.time) + "s");
    L.fin = S.finished;
    const leg = mode === "race" && R && R.boats[0] ? R.boats[0].leg : null;
    if (leg !== null && L.leg !== null && leg > L.leg) sesEv(leg === 1 ? "partito" : "lato", String(leg));
    L.leg = leg;
    if (mode === "race" && R && R.segnali){ if (R !== L.RB){ L.RB = R; L.bd = null; } const bd = bandiereTesto(bandiereR()); if (bd !== L.bd){ sesEv("bandiere", bd); L.bd = bd; } } // 1.0.65: bandiere della partenza
    if (mode === "race" && R && R.giri){ if (R !== L.RS){ L.RS = R; L.sc = false; } const sc = !!R.boats[0].sconta; if (sc !== L.sc){ sesEv("sconta", sc ? "inizio" : "fine"); L.sc = sc; } } // 1.0.66: il giocatore sta scontando la penalità (regola 21.2)
    if (mode === "race" && R && R.giri){ if (R !== L.RG){ L.RG = R; L.gd = R.done; L.nb = 0; } else { if (R.done !== L.gd){ if (R.boats[0].fin === null) sesEv("giro_penalita", R.done + "/" + R.need + (R.done < L.gd ? " verso_opposto" : "")); L.gd = R.done; } if ((R.nBoa || 0) > L.nb){ sesEv("boa_toccata", R.need - R.done + " giri da fare"); L.nb = R.nBoa; } } } // 1.0.61: giri di penalità fatti (1.0.74: anche il giro nel verso opposto, che fa scendere il conto; non più il «giro» finto dell'arrivo con i giri non fatti, che sono nella riga Q)
    // 0.21.2: arrivo in regata = tempo netto (fin, penalità comprese), una volta sola per regata; a registrazione accesa dopo l'arrivo non si scrive
    const rf = mode === "race" && R && R.boats[0] ? R.boats[0].fin : null;
    if (R !== L.R){ L.R = R; L.rfin = rf !== null; }
    else if (rf !== null && !L.rfin){ L.rfin = true; sesEv("arrivo", Math.round(rf) + "s"); }
    // registro degli errori
    if (reg !== L.reg){ L.reg = reg; L.regV = Object.assign({}, reg); }
    for (const k in reg) if (k !== "ironsSec" && reg[k] > L.regV[k]){
      const d = reg[k] - L.regV[k];
      if (k === "contacts"){ const p = reg.contactsPen - L.regV.contactsPen; if (d > p) sesEv("contatto_senza_colpa", "+" + (d - p)); } // 0.21.1: «contacts» non è più un errore; la parte con colpa esce come errore contactsPen (reg.contacts viene prima di contactsPen)
      else sesEv("errore", k + " +" + d);
      L.regV[k] = reg[k];
    }
    // testi mostrati
    if (S.toast && S.toast !== L.toast) sesLine("T " + sesT() + " " + S.toast.text);
    L.toast = S.toast;
    const h = sesHint(); // un suggerimento entra nel file se resta almeno 0,3 s; i secondi contano anche quelli più brevi
    if (h !== L.cand){ L.cand = h; L.candT = 0; } else L.candT += dt;
    if (h !== L.hint && L.candT >= 0.3){ L.hint = h; if (h){ ses.msgN[h] = (ses.msgN[h] || 0) + 1; sesLine("H " + sesT() + " " + h); } }
    if (h) ses.msgT[h] = (ses.msgT[h] || 0) + dt;
    const rule = mode === "race" && !$("rRule").hidden ? $("rRule").textContent : "";
    if (rule !== L.rule){ L.rule = rule; if (rule) sesLine("P " + sesT() + " " + rule); }
    const err = $("errBox").hidden ? "" : $("errTxt").textContent; /* 1.4.8: solo il testo, senza il bottone */
    if (err !== L.err){ L.err = err; if (err) sesLine("X " + sesT() + " " + err); }
    const dlg = sesDlg();
    for (const k in dlg) if (dlg[k] !== L.dlg[k]) sesEv("dialogo", k + (dlg[k] ? "_aperto" : "_chiuso"));
    L.dlg = dlg;
    const set = sesSet();
    if (set !== L.set){ L.set = set; sesLine("C " + sesT() + " " + set); }
    // tasti: solo quelli del gioco, e mai mentre si scrive in un campo di testo
    if (!sesTyping()){
      const kk = sesKeys();
      kk.forEach(k => { if (!L.keys.includes(k)) sesLine("K " + sesT() + " " + SES_KEY[k] + " giù"); });
      L.keys.forEach(k => { if (!kk.includes(k)) sesLine("K " + sesT() + " " + SES_KEY[k] + " su"); });
      L.keys = kk;
    }
    // tempo per andatura e stato, solo mentre la simulazione avanza
    const dSim = simTime - L.sim; L.sim = simTime;
    let riga = false;
    if (dSim > 0 && mode !== "menu"){
      const code = S.capsized ? "SC" : AND_CODE[andName(Math.abs(twa))];
      ses.andT[code] = (ses.andT[code] || 0) + dSim; ses.sim += dSim;
      if (ses.t >= ses.nextS - (ses.auto ? 1e-6 : 0)){
        ses.nextS = ses.auto ? (ses.t - ses.nextS < 1 / REG_HZ ? ses.nextS : ses.t) + 1 / REG_HZ : ses.t + 1; riga = true; // automatica: griglia fissa (un passo ogni 6 fotogrammi a 60 al secondo, senza deriva)
        sesLine(["S", sesT(), S.x.toFixed(1), S.y.toFixed(1), Math.round(S.h), (S.u * KN).toFixed(1), Math.round(S.heel), Math.round(twa), (local.tws * KN).toFixed(1),
          Math.round(info.awa), (info.aws * KN).toFixed(1), Math.round(ctl.tiller * 100), Math.round(ctl.sheet * 100), code].join(" "));
      }
    }
    sesAltre(dSim, riga);
    if (ses.auto){
      ses.ult = R.t;
      if (R.phase === "done" && (R.boats.every(b => b.fin !== null || b.dnf) || R.t - R.doneAt >= REG_DOPO)){ sesChiudi("arrivo"); return; } /* 1.3.46 (voce 55): dopo il proprio arrivo si registra ancora, fino all'arrivo di tutti o per REG_DOPO s */
      if (R.t >= ses.taglio && ses.lines.length > n0) regTaglia(n0);
    }
    // spia sullo schermo (sul mare, non nel pannello)
    if (!noDraw && mode !== "menu"){
      ses.flash = Math.max(0, ses.flash - dt);
      ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.font = font(700, 14); ctx.textAlign = "right"; ctx.textBaseline = "alphabetic"; // 1.0.70: la spia è una R rossa a sinistra del vento (in basso a destra), dove prima c'era «da»
      ctx.fillStyle = "rgba(255,120,110,.95)"; ctx.fillText("R" + (ses.flash > 0 ? " · M" + ses.marks.length : ""), (windX === null ? W - 190 : windX) - 8, H - 8); ctx.restore();
    }
  }
  function sesToggle(on){
    if (on && ses.auto) sesChiudi("manuale");
    if (on && !ses.start){ ses.start = new Date(); ses.set0 = sesSet(); }
    if (on) sesBase();
    // secondi veri di pausa (orologio del computer, non tempo di gioco): scritti alla riaccensione e sommati nel riassunto
    let det = "";
    if (on && ses.offAt){ const p = Math.round((Date.now() - ses.offAt) / 1000); ses.pause += p; det = " pausa " + p + "s"; ses.offAt = null; }
    if (!on && ses.on) ses.offAt = Date.now();
    ses.on = on; sesLine("E " + sesT() + " registrazione_" + (on ? "accesa" : "spenta") + det);
    $("sesBox").hidden = false;
  }
  const SES_LEGENDA = [
  "# LEGENDA (t = secondi dall'inizio della registrazione, tempo vero di gioco; il menu non conta)",
  "#  S t x y prua nodi sbandamento twa tws awa aws barra% scotta% andatura   stato, una riga al secondo mentre la barca naviga",
  "#    x verso est e y verso sud, in metri; prua in gradi da nord; twa e awa con segno (+ mure a dritta, − mure a sinistra);",
  "#    tws e aws in nodi; barra −100 a sinistra, +100 a dritta; scotta 0 cazzata, 100 lascata;",
  "#    andatura AM angolo morto, BS bolina stretta, BL bolina larga, TR traverso, LA lasco, GL gran lasco, PO poppa, SC scuffiata",
  "#  E t tipo dettagli   evento (apre, ricomincia, virata, strambata, strambata_vela_aperta, scuffia, raddrizza, raddrizzata, boa, arrivo,",
  "#                       partito, lato, passo_completato, errore, contatto_senza_colpa, regata_in_corso, dialogo, registrazione_accesa/spenta;",
  "#                       arrivo Ns: nelle prove i secondi di gioco, nelle regate il tempo netto con le penalità, una volta sola per regata;",
  "#                       regata_in_corso lato N t=Ns: registrazione accesa a regata già partita (la partenza non è nel file);",
  "#                       apre regata «titolo»: regole 10-13 con «(regola N)», semaforo possibile (fino alla 1.0.78 anche «(barca 1a|1b)»);",
  "#                       contatto_senza_colpa +N: contatto che non conta negli errori (gli altri compaiono come «errore contactsPen +N»);",
  "#                       alla riaccensione «pausa Ns» = secondi veri passati a registrazione spenta; t non li conta)",
  "#  B t nome x y prua nodi twa lato stato   un avversario, una riga al secondo insieme alla S (formato 2, dalla 1.0.52): lato 0 prima del via, 1 bolina, 2 poppa;",
  "#    stato: - | ocs partenza anticipata | scuf scuffiata | arr arrivata | dsq squalificata (1.2.16) | dnf non arrivata | via sta partendo | cede:Nome a chi sta lasciando strada (separati da virgole)",
  "#  E avv_fermo/avv_riparte nome   sotto 0,5 nodi per 5 s di gioco dopo il via (con lato e posizione), poi sopra 1 nodo; avv_lato nome N; avv_arrivo nome Ns;",
  "#    avv_ocs, avv_scuffia, avv_penalita nome +15s o +1pt, avv_boa_lato_sbagliato nome; contatto_barche nome1 nome2 (anche con «Tu»), uno per contatto",
  "#  V t nome tws coperta%   (dalla 1.3.57) il vento vero nel punto di un avversario, in nodi con raffiche e salti ma senza il cono d'ombra, e il vento che il cono gli toglie; una riga al secondo",
  "#  D t nome virata|partenza N   (dalla 1.3.57, regate di Deriva) l'avversario rimanda la virata (N-esimo rinvio di questo bordo) o la partenza (N-esimo rinvio) perché ha una barca sulla strada",
  "#  E zona nome1 deve_spazio nome2 [18.3]   (dalla 1.3.49, regate di Deriva) nome1 deve lo spazio alla boa a nome2 (regola 18); zona_fine nome1 nome2 quando il debito finisce",
  "#  E marca nome / marca_fine nome   (dalla 1.3.50, ultima regata del torneo) il rivale comincia o smette di marcarti di bolina (docs/PROPOSTA-MARCATURA.md); dalla 1.4.19 l'intestazione di ogni regata di torneo ha anche «# torneo: …» (regate già registrate e, per i quattro premi, sì o no col motivo, sulle regate fatte prima di questa); dalla 1.4.18 l'intestazione ha la riga «# marcatura: …» col rivale assegnato (o «nessun marcatore assegnato»), anche se poi non marca mai",
  "#  E coperta nome da nome2 N%   (dalla 1.2.25, solo nel torneo) nel cono d'ombra di nome2 con più del 10% di vento tolto da 2 s; libera nome quando ne esce",
  "#  Q t testo   motivo di una penalità, la stessa voce dell'elenco a fine regata",
  "#  L t lezione.passo «titolo»   passo di lezione mostrato",
  "#  H t testo   suggerimento del pannello cambiato (rimasto almeno 0,3 s)",
  "#  T t testo   messaggio a comparsa sul mare",
  "#  P t testo   regola della regata nel pannello",
  "#  X t testo   errore interno del gioco",
  "#  K t tasto giù/su   tasti del gioco (frecce, spazio, W, S, Q vista)",
  "#  M t n x y   marcatore premuto col tasto M (n = numero; x y = posizione della barca)",
  "#  C t impostazioni   impostazioni o vento cambiati",
  ];
  function sesText(){
    const d = ses.start;
    const note = $("sesNote").value.replace(/\s+/g, " ").trim().slice(0, 2000);
    const list = (o, f) => Object.keys(o).map(f).join(" · ") || "nessuno";
    const and = ["AM", "BS", "BL", "TR", "LA", "GL", "PO", "SC"].filter(k => ses.andT[k]).map(k => k + " " + fmtClock(ses.andT[k])).join(" · ") || "nessuna";
    const msgs = Object.keys(ses.msgT).sort((a, b) => ses.msgT[b] - ses.msgT[a]).map(m => "#   «" + m + "» " + (ses.msgN[m] || 0) + "× · " + Math.round(ses.msgT[m]) + " s");
    return [
      "# SCUOLA DI VELA - registrazione di sessione, formato 2",
      "# gioco " + VERSIONE + (PROVA ? " prova" : "") + " · inizio " + d.getFullYear() + "-" + p2(d.getMonth() + 1) + "-" + p2(d.getDate()) + " " + p2(d.getHours()) + ":" + p2(d.getMinutes()) +
        " · durata " + fmtClock(ses.t) + " (in simulazione " + fmtClock(ses.sim) + ")",
      "# impostazioni all'inizio: " + ses.set0,
      "# nota: " + (note || "(nessuna)"),
      "# pause della registrazione (spenta e riaccesa): " + (ses.pause ? ses.pause + " s in totale" : "nessuna"),
      "# RIASSUNTO (calcolato dal gioco)",
      "#  eventi: " + list(ses.cnt, k => k + " " + ses.cnt[k]),
      "#  tempo per andatura (in simulazione): " + and,
      "#  suggerimenti mostrati (volte nel file · secondi a schermo, anche i passaggi sotto 0,3 s):", ...(msgs.length ? msgs : ["#   nessuno"]),
      "#  passi di lezione (tempo, pause di lettura comprese): " + list(ses.stepT, k => k + " «" + ses.stepName[k] + "» " + fmtClock(ses.stepT[k])),
      "#  marcatori: " + (ses.marks.map(m => "M" + m.n + " a " + fmtClock(m.t)).join(" · ") || "nessuno"),
      ...SES_LEGENDA,
      ...ses.lines, ""].join("\n");
  }
  function sesFile(nome, testo){
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([testo], { type: "text/plain;charset=utf-8" }));
    a.download = nome;
    a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }
  function sesDownload(){
    const d = ses.start || new Date();
    sesFile("sessione-" + d.getFullYear() + p2(d.getMonth() + 1) + p2(d.getDate()) + "-" + p2(d.getHours()) + p2(d.getMinutes()) + ".txt", sesText());
    ses.dirty = false;
  }
  $("sesOn").onchange = e => sesToggle(e.target.checked);
  $("sesGet").onclick = () => { if (ses.start) sesDownload(); };
  const regClock = t => (t < 0 ? "-" : "") + fmtClock(Math.abs(t));
  const sesMarksUi = () => { const e = $("sesMarks"); e.hidden = !ses.marks.length; e.title = e.textContent = ses.marks.length ? "Marcatori: " + ses.marks.map(m => "M" + m.n + " a " + regClock(m.t)).join(", ") + ". Scrivi nella nota a quale ti riferisci." : ""; };
  addEventListener("keydown", e => { // marcatore: mai mentre si scrive in un campo di testo
    if (!ses.on || e.repeat || e.key.toLowerCase() !== "m" || sesTyping()) return;
    const n = ses.marks.length + 1; ses.marks.push({ n, t: sesTs() }); ses.flash = 1.5;
    sesLine("M " + sesT() + " " + n + (S ? " " + S.x.toFixed(1) + " " + S.y.toFixed(1) : ""));
    sesMarksUi();
  });
  // ---- registrazione automatica delle regate (1.0.60, docs/PROPOSTA-COACH-REGISTRATORE.md) ----
  // In ogni regata il registratore parte da solo col conto alla rovescia e si chiude all'arrivo; il file è a pezzi, salvati in IndexedDB (le ultime REG_MAX regate).
  // Solo lettura come il resto: non tocca il motore né Math.random. Se la registrazione a mano è già accesa, quella ha la precedenza; se la si accende a regata in corso, l'automatica si chiude.
  const REG_DOPO = 60; /* 1.3.46 (voce 55): secondi di registrazione dopo il proprio arrivo, al più; ipotesi nostra */
  const REG_HZ = 10, PEZZO_0 = 120, PEZZO_S = 300, REG_MAX = 5, REG_MIN = 2; // ipotesi nostre: righe S e B al secondo; fine del primo pezzo e durata degli altri (secondi di regata); regate tenute; secondi sotto i quali una regata chiusa non si tiene
  const REG_LEGENDA = [
    "#  REGISTRAZIONE AUTOMATICA DI REGATA (formato 3, dalla 1.0.60): come il formato 2, con queste differenze",
    "#   t = secondi di regata: negativi prima del via, 0 allo sparo; le righe S e B sono " + REG_HZ + " al secondo (nel formato 2 una al secondo);",
    "#   il file è un pezzo: il primo va dall'inizio del conto alla rovescia a t=" + PEZZO_0 + ", gli altri durano " + PEZZO_S + " s; le prime righe S e B di ogni pezzo sono le ultime del pezzo prima (un fotogramma in comune) e danno le posizioni di tutte le barche;",
    "#   F t nome posto tempo pen_s pen_pt stato   riga di controllo, una per barca, alla chiusura (posto e tempo solo per chi ha già tagliato l'arrivo, altrimenti «-»);",
    "#   E registrazione_chiusa arrivo|interrotta|manuale|pagina_chiusa   fine del file; E segno_rivedi n   segno n del giocatore (tasto O) per «Rivedi»;",
    "#   E momento_decisivo n tipo peso t testo   (dalla 1.4.6) all'arrivo del giocatore, i momenti scelti per la moviola: n 1 il decisivo, poi gli altri; tipo guadagnati|persi|salto|manovra, peso in metri sulla flotta (0: solo posti), t l'istante del segno;",
    "#   E semaforo rosso|giallo|verde|spento nome   (dalla 1.3.46) il colore del semaforo del giocatore e la barca con cui è calcolato, a ogni cambio dell'uno o dell'altra, anche se sullo schermo è spento (semaforo=sì|no nelle impostazioni);",
    "#   contatto_barche nome1 nome2 colpa nome regola N   (dalla 1.3.46) chi ha preso la penalità del contatto e per quale regola;",
    "#   protesta contatto|incrocio nome · scelta accetta|protesta|niente nome · giuria nome torto nome regola N scelta S [squalifica]   (dalla 1.4.89, solo con protesta=sì: la penalità del giocatore arriva solo se l'accetta);",
    "#   dopo l'arrivo del giocatore (dalla 1.3.46) le righe continuano fino all'arrivo di tutti o per " + REG_DOPO + " s; si chiude prima se esci, apri la rotta ottimale o scarichi;",
    "#   E giro_penalita fatti/dovuti   un giro di penalità riconosciuto (regata dei giri, 1.0.61); la riga Q «penalità scontata» chiude il debito; «verso_opposto» (1.0.74): giro nel verso opposto, il conto della penalità in corso ricomincia",
    "#   E bandiere elenco   le bandiere della partenza sulla barca giuria a ogni cambio (regata dei giri, 1.0.65): classe, P, X, blu, o «nessuna»",
    "#   E sconta inizio|fine   il giocatore comincia o smette di scontare la penalità, e lascia strada a chi non la sconta (regola 21.2, regata dei giri, 1.0.66)",
    "#   E boa_toccata N giri da fare   una boa toccata (regata dei giri, 1.0.62, regola 31): un giro in più di debito",
    "#   A …   il Coach (1.3.14), in fondo all'ultimo pezzo, solo se a regata finita si apre la «Rotta ottimale»: «A - volto contento|serio|arrabbiato»; «A - rotta testo» la riga dei tempi sotto la moviola;",
    "#   C t volto frase   il Coach durante la regata (1.3.28): un suggerimento, col volto (contento, serio, arrabbiato); solo nelle regate di Deriva e se acceso",
    "#         «A t tipo peso testo» una riga per frase mostrata, nell'ordine: t il momento della frase (secondi di regata), tipo clou|affollato|coperto|boa|partenza|scuffia|penalita|bene, peso in secondi (serve solo a ordinarle); «A - nessuna frase» se non ne mostra",
  ];
  const regPezzi = []; // {id, reg, n, fine, quando, nome, file, testo}: in memoria e in IndexedDB
  let sesAutoR = null, sesSalva = null, regUltima = null; /* regUltima (1.3.14): { R, reg } dell'ultima regata registrata e chiusa, per le righe del Coach */
  function regIdb(modo, f){ // senza IndexedDB (finestra privata) i pezzi restano in memoria finché la pagina è aperta
    try {
      const o = indexedDB.open("scuolaVelaReg", 1);
      o.onupgradeneeded = () => o.result.createObjectStore("pezzi", { keyPath: "id" });
      o.onsuccess = () => { try { const t = o.result.transaction("pezzi", modo); f(t.objectStore("pezzi")); t.oncomplete = t.onerror = t.onabort = () => o.result.close(); } catch (e) { o.result.close(); } };
    } catch (e) {}
  }
  function regUi(){
    const s = document.querySelector("#regBox select"), v = s.value;
    regPezzi.sort((a, b) => b.reg - a.reg || a.n - b.n);
    s.innerHTML = "";
    for (const p of regPezzi){ const o = document.createElement("option"); o.value = p.id; o.textContent = p.quando + " · " + p.nome + " · pezzo " + p.n + (p.fine ? " (" + p.fine + ")" : "") + " · " + Math.round(p.testo.length / 1024) + " KB"; s.appendChild(o); }
    if (!regPezzi.length){ const o = document.createElement("option"); o.textContent = "nessuna regata registrata"; s.appendChild(o); }
    else if (regPezzi.some(p => p.id === v)) s.value = v; // la scelta resta solo se quel pezzo c'è ancora
    $("regGet").disabled = $("regDel").disabled = $("regLast").disabled = !regPezzi.length;
  }
  function regAggiungi(rec){
    regPezzi.push(rec);
    const vecchie = [...new Set(regPezzi.map(p => p.reg))].sort((a, b) => b - a).slice(REG_MAX);
    const via = regPezzi.filter(p => vecchie.includes(p.reg));
    via.forEach(p => regPezzi.splice(regPezzi.indexOf(p), 1));
    regIdb("readwrite", st => { st.put(rec); via.forEach(p => st.delete(p.id)); });
    regUi();
    document.querySelector("#regBox select").selectedIndex = 0; // finita una regata si riparte dal suo primo pezzo: restando sulla scelta di prima, «Scarica» dava un pezzo di una regata vecchia (Ale, 6 novembre)
  }
  function regSigilla(fine){ // chiude il pezzo in corso: testo con intestazione, salvato
    const d = ses.start, file = d.getFullYear() + p2(d.getMonth() + 1) + p2(d.getDate()) + "-" + p2(d.getHours()) + p2(d.getMinutes());
    const testo = ["# SCUOLA DI VELA - registrazione di regata, formato 3",
      "# gioco " + VERSIONE + (PROVA ? " prova" : "") + " · " + ses.nome + " · inizio " + ses.quando + " · pezzo " + ses.pz + (fine ? " (" + fine + ")" : "") + " · da t=" + ses.p0.toFixed(1) + " a t=" + ses.ult.toFixed(1) + " (secondi di regata)",
      ...(nomeGet().trim() ? ["# giocatore: " + nomeGet().trim()] : []), // 1.2.33
      "# impostazioni all'inizio: " + ses.set0, "# " + ses.sit, ...(ses.marc ? ["# " + ses.marc] : []), ...(ses.torn ? ["# " + ses.torn] : []),
      "# marcatori fin qui: " + (ses.marks.map(m => "M" + m.n + " a " + regClock(m.t)).join(" · ") || "nessuno"),
      ...SES_LEGENDA, ...REG_LEGENDA, ...ses.lines, ""].join("\n");
    regAggiungi({ id: ses.start.getTime() + "-" + ses.pz, reg: ses.start.getTime(), n: ses.pz, fine, quando: ses.quando, nome: ses.nome, file, testo });
  }
  function regTaglia(n0){ // un fotogramma in comune: le righe di questo istante chiudono il pezzo e aprono il successivo
    const snap = ses.lines.slice(n0);
    regSigilla("");
    ses.pz++; ses.p0 = R.t; ses.taglio += PEZZO_S; ses.lines = snap;
  }
  function sesApri(){
    sesAutoR = R; sesSalva = Object.assign({}, ses);
    Object.assign(ses, sesNuova());
    const d = ses.start = new Date();
    Object.assign(ses, { auto: true, set0: sesSet(), taglio: PEZZO_0, pz: 1, p0: R.t, ult: R.t, nome: sesModeName(), quando: p2(d.getDate()) + "/" + p2(d.getMonth() + 1) + " " + p2(d.getHours()) + ":" + p2(d.getMinutes()),
      sit: (R.fiocco ? "barca a due (livello Fiocco); " : "") + "barche: " + R.boats.map(b => regNome(b) + (b.sigla && b.sigla !== b.name ? " = " + b.name : "") + (b.char ? " (" + b.char + (b.liv ? ", " + (b.liv === "esperti" ? "esperto" : "principiante") : "") + ")" : "")).join(", "),
      torn: R.tor && !R.all && typeof tor !== "undefined" && tor ? (tor.ris && tor.ris.length ? "torneo (1.4.19): " + tor.ris.length + " regate già registrate prima di questa; " + bacPerche(tor, torRisV(tor)).join(" · ") : "torneo (1.4.19): prima regata, nessun premio ancora deciso") : "",
      marc: R.marca === undefined ? "" : "marcatura (1.4.18): " + (R.marca ? regNome(R.boats[R.marca]) + " è il rivale che potrebbe marcarti di bolina in questa regata (eventi marca / marca_fine)" : "nessun marcatore assegnato (non è l'ultima regata del torneo, o nessun rivale decide la classifica)") });
    sesBase(); ses.on = true; sesEv("registrazione_automatica"); sesMarksUi();
  }
  function sesChiudi(motivo){
    if (!ses.auto) return;
    if ((motivo === "interrotta" || motivo === "pagina_chiusa") && sesAutoR && sesAutoR.phase === "done" && sesAutoR.boats[0].fin !== null) motivo = "arrivo"; /* 1.3.46: già arrivato, si esce durante le righe dopo l'arrivo */
    const t = ses.ult.toFixed(1);
    sesLine("E " + t + " registrazione_chiusa " + motivo);
    if (motivo === "arrivo" || motivo === "interrotta"){ // riga di controllo: classifica secondo il gioco, per chi ha già tagliato l'arrivo
      const arr = sesAutoR.boats.filter(b => b.fin !== null).sort((a, b) => a.fin - b.fin);
      for (const b of sesAutoR.boats) sesLine(["F", t, regNome(b), b.fin !== null ? arr.indexOf(b) + 1 : "-", b.fin !== null ? b.fin.toFixed(1) : "-", b.pen || 0, b.pp || 0, sesStato(b)].join(" "));
    }
    // una regata aperta e richiusa subito non contiene niente: nel menu si confondeva col pezzo 1 di quella vera (regata di Ale, 6 novembre)
    if (motivo === "arrivo" || ses.pz > 1 || ses.ult - ses.p0 >= REG_MIN){ regSigilla(motivo === "arrivo" ? "ultimo" : "interrotto"); regUltima = { R: sesAutoR, reg: ses.start.getTime() }; }
    Object.assign(ses, sesSalva); sesSalva = null; sesMarksUi();
  }
  // 1.3.14 (Ale, 16 novembre 2026: «credevo le registrasse»): le frasi del Coach in fondo all'ultimo pezzo della regata, una volta sola, quando la rotta ottimale si apre la prima volta
  // (prima il Coach non ha calcolato niente). Solo scrittura nel testo già chiuso: non tocca la regata. G è la regata della rotta ottimale: se non è l'ultima registrata non si scrive niente
  function regCoach(G, C, umore, rotta){
    if (ses.auto && sesAutoR === G) sesChiudi("arrivo"); /* 1.3.46: la rotta ottimale si apre mentre si registra il dopo-arrivo: si chiude adesso */
    if (!regUltima || regUltima.R !== G) return;
    const pz = regPezzi.filter(p => p.reg === regUltima.reg).sort((a, b) => b.n - a.n)[0];
    if (!pz || pz.coach || /\nA - volto /.test(pz.testo)) return;
    const una = s => String(s).replace(/\s+/g, " ");
    pz.testo += ["A - volto " + umore, "A - rotta " + una(rotta), ...(C.length ? C.map(x => "A " + x.t.toFixed(1) + " " + x.tipo + " " + x.peso.toFixed(1) + " " + una(x.txt)) : ["A - nessuna frase"]), ""].join("\n");
    pz.coach = true; regIdb("readwrite", st => st.put(pz)); regUi();
  }
  const regChiudiFinita = () => { if (ses.auto && sesAutoR && sesAutoR.phase === "done" && sesAutoR.boats[0].fin !== null) sesChiudi("arrivo"); }; /* 1.3.46: scaricando durante il dopo-arrivo il file c'è già */
  $("regGet").onclick = () => { regChiudiFinita(); const p = regPezzi.find(x => x.id === document.querySelector("#regBox select").value); if (p) sesFile("regata-" + p.file + "-pezzo-" + p.n + ".txt", p.testo); };
  $("regLast").onclick = () => { // un solo file: il browser può bloccare più scaricamenti partiti da un solo clic
    regChiudiFinita();
    if (!regPezzi.length) return;
    const reg = Math.max(...regPezzi.map(p => p.reg)), pz = regPezzi.filter(p => p.reg === reg).sort((a, b) => a.n - b.n);
    sesFile("regata-" + pz[0].file + "-intera.txt", pz.map(p => p.testo).join("\n"));
  };
  addEventListener("click", e => { if (e.target.id === "regOpen") $("regDlg").showModal(); }); // il link sta nel menu, che si ridisegna a ogni apertura
  $("regClose").onclick = () => $("regDlg").close();
  $("regDel").onclick = () => {
    const n = new Set(regPezzi.map(p => p.reg)).size;
    if (!n || !confirm("Cancellare le " + n + " regate registrate?")) return;
    regPezzi.length = 0; regIdb("readwrite", st => st.clear()); regUi();
  };
  addEventListener("pagehide", () => sesChiudi("pagina_chiusa"));
  regIdb("readonly", st => { const q = st.getAll(); q.onsuccess = () => { q.result.forEach(p => { if (!regPezzi.some(x => x.id === p.id)) regPezzi.push(p); }); regUi(); }; });
  regUi();
  addEventListener("beforeunload", e => { if (ses.dirty){ e.preventDefault(); e.returnValue = ""; } }); // registrazione non scaricata
  // ---- file dell'errore (1.4.8, voce 119 A, docs/PROPOSTA-VOCE-119.md) ----
  // A ogni errore nuovo del ciclo (messaggio diverso dal precedente) si scrive un file di testo: versione, browser, messaggio e pila completa, dove si era,
  // impostazioni, vento, lo stato della barca e di tutte le barche della regata (righe VENTO, GIOCATORE, BARCA: nomi lunghi, per non confonderle con le
  // righe S e B della registrazione), le ultime righe della registrazione in corso. Si tengono gli ultimi ERR_MAX
  // in localStorage (con #lab no, come il resto). Solo lettura: non tocca il motore né Math.random; ogni campo che dà errore si scrive «?».
  const ERR_KEY = "scuolaVelaSim.errori", ERR_MAX = 3, ERR_RIGHE = 300; /* ipotesi nostre: file tenuti; righe della registrazione, 30 s di regata a 10 al secondo */
  let errFiles = [];
  try { errFiles = JSON.parse(MEMORIA.getItem(ERR_KEY) || "[]"); if (!Array.isArray(errFiles)) errFiles = []; } catch (e) { errFiles = []; }
  function errValori(o, prof){ // numeri, testi brevi, sì/no, liste corte di numeri; gli oggetti dentro fino a prof livelli; niente funzioni né elementi della pagina
    const out = {};
    let chiavi = []; try { chiavi = Object.keys(o); } catch (e) { return "?"; }
    for (const k of chiavi){
      let v; try { v = o[k]; } catch (e) { out[k] = "?"; continue; }
      if (typeof v === "number") out[k] = Number.isFinite(v) ? +v.toPrecision(7) : String(v);
      else if (typeof v === "boolean" || v === null) out[k] = v;
      else if (typeof v === "string") out[k] = v.length > 60 ? v.slice(0, 60) + "…" : v;
      else if (Array.isArray(v)) out[k] = v.length <= 8 && v.every(x => typeof x === "number") ? v.map(x => Number.isFinite(x) ? +x.toPrecision(7) : String(x)) : "[" + v.length + "]";
      else if (v && typeof v === "object" && !(v instanceof Node) && !(v instanceof Set) && !(v instanceof Map)) out[k] = prof > 0 ? errValori(v, prof - 1) : "{…}";
    }
    return out;
  }
  const errVisti = new Set(); /* un file per messaggio e al più 10 per pagina aperta (ipotesi nostra): due errori che si alternano a ogni fotogramma non riempiono niente */
  function errFoto(err){
    if (errVisti.has(String(err)) || errVisti.size >= 10) return; errVisti.add(String(err));
    try {
      const d = new Date(), righe = ["# SCUOLA DI VELA - file dell'errore (dalla 1.4.8): da mandare a chi cura il gioco",
        "# gioco " + VERSIONE + " · " + p2(d.getDate()) + "/" + p2(d.getMonth() + 1) + "/" + d.getFullYear() + " " + p2(d.getHours()) + ":" + p2(d.getMinutes()) + ":" + p2(d.getSeconds()) + " · " + navigator.userAgent];
      const parte = (titolo, f) => { try { righe.push(...[].concat(f())); } catch (e) { righe.push("# " + titolo + ": non leggibile (" + e + ")"); } };
      parte("giocatore", () => nomeGet().trim() ? ["# giocatore: " + nomeGet().trim()] : []);
      parte("errore", () => ["X " + String(err), "# pila:", ...String(err && err.stack || "(nessuna)").split("\n").map(s => "#   " + s)]);
      parte("dove", () => "# dove: " + sesModeName() + " · tempo di simulazione " + simTime.toFixed(2) + " s" + (mode === "race" && R ? " · regata t=" + R.t.toFixed(2) + " fase " + R.phase : ""));
      parte("impostazioni", () => "# impostazioni: " + sesSet());
      parte("vento", () => "VENTO " + JSON.stringify(errValori(env, 1)));
      parte("barca", () => "GIOCATORE " + JSON.stringify(errValori(S, 1)));
      parte("barche", () => mode === "race" && R ? R.boats.map((b, i) => "BARCA " + i + " " + regNome(b) + " " + JSON.stringify(errValori(b, 1))) : []);
      parte("registrazione", () => ses.on && ses.lines.length ? ["# ultime righe della registrazione in corso:", ...ses.lines.slice(-ERR_RIGHE)] : ["# nessuna registrazione in corso"]);
      const rec = { quando: p2(d.getDate()) + "/" + p2(d.getMonth() + 1) + " " + p2(d.getHours()) + ":" + p2(d.getMinutes()), file: d.getFullYear() + p2(d.getMonth() + 1) + p2(d.getDate()) + "-" + p2(d.getHours()) + p2(d.getMinutes()) + p2(d.getSeconds()), testo: righe.join("\n") + "\n" };
      errFiles.unshift(rec); errFiles.length = Math.min(errFiles.length, ERR_MAX);
      if (!LAB) try { MEMORIA.setItem(ERR_KEY, JSON.stringify(errFiles)); } catch (e) {}
      errUi();
    } catch (e) {}
  }
  function errScarica(){ const f = errFiles[0]; if (f) sesFile("errore-" + f.file + ".txt", f.testo); }
  function errUi(){ $("errLast").disabled = !errFiles.length; }
  $("errGet").onclick = errScarica; $("errLast").onclick = errScarica;
  errUi();
