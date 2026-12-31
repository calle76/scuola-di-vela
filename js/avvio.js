// Scuola di vela, avvio.js — Ciclo del gioco, avvio e aggancio dei collaudi (#collaudo). Va caricato per ultimo.
// Dalla 1.0.3 il gioco è diviso in file caricati in ordine da index.html (script classici, variabili condivise): vedi docs/archivio/PROPOSTA-DIVISIONE-CODICE.md.
  // ======================================================================
  // CICLO
  // ======================================================================
  let last = performance.now(), panelT = 0, lastErr = "", timeScale = 1;
  function frame(now){
    requestAnimationFrame(frame);
    try { tick(now); }
    catch (err){ if (String(err) !== lastErr){ lastErr = String(err); console.error(err); const dove = /([\w-]+\.js):(\d+)/.exec(String(err && err.stack || "")); // 1.2.28: file e riga dell'errore (Firefox e Chromium li danno diversi nel testo, uguali qui)
      $("errBox").hidden = false; $("errTxt").textContent = "Errore interno: " + lastErr + (dove ? " [" + dove[1] + ":" + dove[2] + "]" : "") + ". Il gioco prosegue; se qualcosa non risponde, torna al menu."; errFoto(err); } } /* 1.4.8 (voce 119 A): il file dell'errore, registratore.js */
  }
  function errPulisci(){ lastErr = ""; $("errBox").hidden = true; $("errTxt").textContent = ""; } // 1.2.28: il riquadro dell'errore non resta più da una regata alla successiva
  function tick(now){
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    if (mode === "menu"){ suoniAgg(dt, true, true); return; } // 1.2.5: nel menu i suoni continui tacciono
    if (riv.on){ rivTick(dt); draw(0.016); suoniAgg(dt, true, true); return; } // moviola: gioco fermo, né registratore né pannello (né suoni)
    const st = curStep(), paused = (st && st.pause) || briefing || $("gloss").open || $("quiz").open || $("setDlg").open || $("torDlg").open;
    if (!paused){ for (let k = 0; k < timeScale; k++){ simulate(dt, st); simTime += dt; } }
    else { if (st && st.pause) ctl.sheet = autoSheet(); info = passoBarca(S, ctl, local, 0); S.dispBoom = S.boomSide * S.boom; }
    draw(paused ? 0.016 : dt);
    suoniAgg(dt, paused); // 1.2.5 (js/suoni.js): legge lo stato e suona; non tocca la simulazione
    sesTick(dt);
    panelT -= dt; if (panelT <= 0){ panel(); panelT = 0.1; }
  }
  // ---- preferenze salvate (1.4.70, oss. 193, Ale: «devo sempre reimpostare») ----
  /* Impostazioni (⚙), preparazione delle regate, scelte dell'allenamento: si salvano a ogni cambio e tornano riaprendo la pagina. Restano fuori la scotta automatica (accesa
     senza accorgersene toglierebbe i record), il livello degli avversari (deciderebbe in silenzio anche tornei e stagioni nuovi), il vento della navigazione libera e i rivali scelti per nome. Con #collaudo e #lab non si legge e non si scrive: si parte dai valori di sempre */
  const PREF_KEY = "scuolaVelaPreferenze", PREF_SI = !LAB && location.hash !== "#collaudo";
  const PREF_CASELLE = { showHint: "hint", showArrows: "arrows", showCono: "cono", showZona: "zona", showCoachReg: "coachReg", showDead: "dead", showSem: "sem", allInstr: "allInstr", showGhost: "ghost" };
  const PREF_ELENCHI = { laySel: "layline", scarsoSel: "scarso", cdSel: "countdown" }, PREF_TASTI = { helmMode: "helm", viewMode: "view" };
  const PREF_OPT = [...Object.values(PREF_CASELLE), ...Object.values(PREF_ELENCHI), ...Object.values(PREF_TASTI), "autoCenter", "autoCenterComp"], PREF_ALL = ["tri", "giri", "sei", "n", "guida", "prot", "vento", "giorn"];
  const prefTesto = () => JSON.stringify({ opt: Object.fromEntries(PREF_OPT.map(k => [k, opt[k]])), all: Object.fromEntries(PREF_ALL.map(k => [k, allSel[k]])) });
  function prefLeggi(){ /* ogni valore si controlla da solo: uno sconosciuto (versione vecchia, file rovinato) resta quello di sempre */
    let p = null; try { p = JSON.parse(MEMORIA.getItem(PREF_KEY)); } catch(e){}
    if (!p || typeof p !== "object") return;
    const o = p.opt || {}, a = p.all || {}, bool = v => typeof v === "boolean";
    for (const [id, k] of Object.entries(PREF_CASELLE)) if (bool(o[k])) $(id).checked = opt[k] = o[k];
    for (const k of ["autoCenter", "autoCenterComp"]) if (bool(o[k])) opt[k] = o[k];
    $("autoCenter").checked = opt[centerKey()];
    for (const [id, k] of Object.entries(PREF_ELENCHI)) if ([...$(id).options].some(x => x.value === String(o[k]))){ $(id).value = String(o[k]); opt[k] = typeof opt[k] === "number" ? +o[k] : o[k]; }
    for (const [id, k] of Object.entries(PREF_TASTI)){ const b = [...$(id).querySelectorAll("button")]; if (b.some(x => x.dataset.v === o[k])){ opt[k] = o[k]; b.forEach(x => x.setAttribute("aria-pressed", x.dataset.v === o[k])); } }
    for (const k of ["tri", "giri", "sei"]) if (bool(a[k])) allSel[k] = a[k];
    for (const [k, , L] of ALL_SCELTE2) if (L.some(([v]) => v === a[k])) allSel[k] = a[k];
    if (allSel.vento === "leggero" && allSel.giorn === "mare") allSel.giorn = "caso"; /* combinazione che non esiste (allNo) */
  }
  if (PREF_SI) prefLeggi();
  let prefUlt = prefTesto(); /* si scrive solo se qualcosa e' cambiato */
  function prefSalva(){ if (!PREF_SI) return; const t = prefTesto(); if (t === prefUlt) return; prefUlt = t; try { MEMORIA.setItem(PREF_KEY, t); } catch(e){} }
  for (const ev of ["change", "click"]) document.addEventListener(ev, prefSalva); /* dopo i gestori dei singoli comandi */
  addEventListener("pagehide", prefSalva);
  env.twd = 0; freshState(0, 0, 90, 0.4);
  addEventListener("beforeunload", () => { if (mode === "race") torProvv(); }); // 1.3.53: il ritiro provvisorio, scritto prima della simulazione di pagehide
  addEventListener("pagehide", () => { if (mode === "race") torEsci(); }); // 1.0.50: pagina chiusa o ricaricata a metà regata del torneo = ritiro
  showMenu();
  // aggancio per i collaudi automatici (attivo solo con #collaudo nell'indirizzo, o #collaudo-lab per il laboratorio)
  if (location.hash === "#collaudo" || location.hash === "#collaudo-lab"){ window.__sv = {
    // 0.21, pilota sostituto per collaudo_competizione.py: la guida degli avversari principianti (aiControl) sulla barca del giocatore,
    // con i campi che le mancano, la lettura istantanea e lo stesso bersaglio degli avversari (me.me falso solo durante la chiamata).
    // Raddrizza dopo 1 s di scuffia: ipotesi nostra, un giocatore che preme il tasto (gli avversari si raddrizzano da soli dopo 5 s).
    pilota: dt => { const me = R.boats[0];
      if (!me.ai){ Object.assign(me, { ai: aiParams("principianti"), side: 1, boardT: 0, boardMax: 40, rOff: Math.random() * 6, char: "normale", startX: toWF(S.x, S.y)[0] * 0.5, capW: 0 }); if (R.fiocco){ me.ai.up += FIOCCO_UP; S.farfalla = true; S.chiamaSempre = true; /* 1.5.7: il pilota chiama sempre, come i rivali */ } } /* F2.2 */
      if (S.capsized){ me.capW += dt; if (me.capW >= 1) rightBoat(); return ctl.tiller; }
      me.capW = 0; me.info = info; me.me = false; aiControl(me, dt); me.me = true; return ctl.tiller; },
    suoni: { reg: suoniReg, val: suoniVal, agg: suoniAgg, imposta: suoniImposta, get liv(){ return suoniLiv; }, vol: z => zoomVol(z), get mondo(){ return sMondo ? sMondo.gain.value : null; }, get attivi(){ return suoniAttivi(); }, get fonte(){ return suoniFonte; }, get decodificaMs(){ return sReg ? sReg.ms : null; }, get ambFonte(){ return sAmbFonte; }, get ambMs(){ return sAmbMs; }, muta: suoniMuta, suona, gabbiano: () => sGabbiano(), scricchiolio: h => sScricchiolio(h), reset: seme => { sGabb = sScr = null; if (seme !== undefined) sSeme = seme; sSeme2 = 0x181; sMare = sSerie = sPrua = null; sScotta = 0; sSheetP = null; sAcc181 = 0; sRiv.clear(); sRivR = null; }, v181: on => { SUONI_181 = !!on; }, get nuoFonte(){ return sNuoFonte; }, get nuo(){ return sNuo; }, /* 1.4.35: voce 181, per le misure */ get master(){ return sMaster; }, get actx(){ return actx; } }, // 1.2.5; fonte e decodifica 1.2.7
    get misti(){ return MISTI; }, set misti(v){ MISTI = v; }, /* 1.4.42 (voce 186): null a sorte, "esperti"/"principianti" tutti cosi' per la misura M2, false com'era */
    openItem, chiCede, hullWorld, hullOverlap, estraiEsame, meriti, torPunti, torSerie, torChiudi, torEsci, torApri, get tor(){ return tor; }, startSpots, st: { nuova: stNuova, chiudi: stChiudiTappa, classifica: stClassifica, frasi: stFrasi, estrai: stEstrai, forza: stForza, mostra: stMostra, B: ST_B, ordine: stOrdine, codice: stCodice, leggi: stLeggiCodice, file: stFile, carica: stCarica, riprendi: stRiprendi, amico: stAmicoMostra, torNuovo: S => torNuovo(S), dodicesimo: stDodicesimo, nazAperto: stNazAperto, showMenu, fin: { nuova: () => torNuovoFinale(), carica: finCarica, file: finFile, risV: torRisV, ghost: () => finAmicoGhost(), primo: finPrimo, attende: finAttende }, bac: { premi: bacPremi, dettaglio: bacDettaglio, perche: bacPerche, torneo: bacTorneo, stagione: bacStagione, mostra: bacMostra, coppa: bacCoppa } }, /* 1.2.36, collaudo_stagione */ set triL(v){ TRI_L = v; }, lay: m => { LAY_MARG = m; }, ombra: v => { OMBRA = !!v; }, ombraDi, ombraDir, down: e => { DOWN_E = e; }, vmgPoppa, layDir, layVisibile, apriEsercizio, get LESSONS(){ return LESSONS; }, rotLay, rotRiga, get progress(){ return progress; }, nomeSet, nomeGet, rot, rotFili, rotLargo, get riv(){ return riv; }, rotCalcola, rotAssoluta, rotBoa1Da, envTwd: () => env.twd, fromWF, envTwdAdd: d => { env.twd = norm360(env.twd + d); }, setGusts, rotLatiBarca, rotSpiega, rotTesto, rotRaffiche, ventoDa, norm180, ripos: (x, t) => { X_RIPOS = x; if (t !== undefined) T_RIPOS = t; }, gustLevel: () => gustLevel, salti: () => !!shiftSt, boa: (p, q, m, r) => { PASSO_M = p ?? 3; SOPRA_M = q ?? 2; M_DIR = m == null ? 3 : (m < 0 ? null : m); R_DIR = r ?? 15; }, windAt, envTws: () => env.tws, showStep, setShifts, // setShifts(null): i collaudi del timone e del boma misurano senza salti di vento (1.0.28)
    completeStep, startMission, readI, get R(){ return R; }, ghosts: () => ghosts, fast: n => timeScale = n, get spinta(){ return spinta; }, /* voce 175 */ lato: on => { LATO = !!on; LATO_RIV = !!on; }, lato2: on => { LATO2_RIV = !!on; }, /* voce 184 */ get latoC(){ return campo ? campo.lato : 0; }, /* voce 178 */ kick: n => GYBE_KICK = n, rank: () => ranking().map(b => b.name + ":" + legName(b)), get S(){ return S; }, get stepDone(){ return stepDone; }, get base(){ return base; },
    ctl, velista: b => velisti.get(b), v194: v => { V194 = v; }, v194b: v => { V194B = v; }, v194c: v => { V194C = v; }, v203: v => { V203 = v; }, autoSheet, opt, autoK: (h0, k) => { AUTO_HEEL0 = h0; AUTO_K = k; }, get marks(){ return curMarks; }, get toast(){ return S.toast ? S.toast.text : null; }, get toasts(){ return TOAST_LOG; }, manovre: (on, max) => { MANOVRE = on; if (max !== undefined) RINVIO_MAX = max; }, r18: on => { R18 = !!on; }, /* 1.3.49: regola 18, per le misure */ v105: (a, b, m) => { V105A = !!a; V105B = !!b; if (m !== undefined) MARGINE_14 = m; }, /* 1.3.84: voce 105, per le misure */ v106: (on, m) => { V106 = !!on; if (m !== undefined) D_STACCO = m; }, /* 1.3.85: voce 106, per le misure */ v122: (b, a) => { V122 = !!b; if (a !== undefined) V108 = !!a; }, v138: (on, w, f) => { V138 = !!on; if (w !== undefined) W138 = w; if (f !== undefined) V138F = !!f; }, v140e: on => { V140E = !!on; }, v140b: on => { V140B = !!on; }, v140c: on => { V140C = !!on; }, cali: (on, x, riv) => { CALI_FORZA = on === null ? null : !!on; if (x !== undefined) CALI_X = x; if (riv !== undefined) CALI_RIV = !!riv; }, /* 1.4.2: voce 137, per le misure */ raffCampo: (on, rho) => { RAFF_CAMPO = !!on; if (rho !== undefined) RAFF_RHO = rho; }, get campo(){ return campo; }, /* 1.4.12: voce 165, per le misure */ v173: on => { V173 = !!on; }, v140: (on, tr, w, g) => { V140 = !!on; if (tr !== undefined) T_REAZ = tr; if (w !== undefined) W_MAN = w; if (g !== undefined) G_MAX = g; }, /* 1.3.88: voci 122 e 108, per le misure */ marca: on => { MARCA = !!on; }, /* 1.3.50: marcatura, per le misure */ v167: a => { V167B1 = !!a; }, /* 1.4.16: voce 167 B1, per le misure */ v183: on => { V183 = !!on; }, v176b: (on, lato) => { CANCELLO = !!on; if (lato) LATO_LA2 = lato; }, /* voce 176 B, per le misure */ /* 1.4.33: voce 183, per le misure */ marcaScelta: T => marcaScelta(T), /* 1.3.11: per le misure della voce 4 */ get mg(){ return MG; }, set lungo(v){ LUNGO = !!v; }, set lati(v){ LATO_BAS = v[0]; LATO_TRI = v[1]; }, disimpegno: (on, m) => { DISIMPEGNO = !!on; if (m !== undefined) DISIMP_M = m; }, /* voce 176 A, per le misure */ roundCheck, set benvenuto(v){ benvSkip = !v; }, carCarica, attCarica, carFile, get riquadro(){ return R && (R.segnali || R.giri) ? rqDati() : null; }, get rqRect(){ return R ? R.rqRect : null; }, get rqRect2(){ return R ? R.rqRect2 : null; }, get freccia(){ return frUltima; }, stoAgg, stoRiga, /* 1.3.37: storico dei rivali */ frScala, frNome, /* 1.3.36: voce 72 */ get twd(){ return local.twd; }, get mode(){ return mode; }, get reg(){ return reg; }, set skipBrief(v){ briefSkip = v; }, get briefing(){ return briefing; }, hideBrief, panel, set simTime(v){ simTime = v; },
    run: (dt, n) => { for (let k = 0; k < n; k++){ simulate(dt, curStep()); simTime += dt; sesTick(dt, true); } }, ses,
    frame: dt => { simulate(dt, curStep()); simTime += dt; draw(dt); }, get viewOff(){ return viewOff; }, get zoomQ(){ return zoomQ; }, get camZoom(){ return camZoom; }, draw: dt => draw(dt), gusts: () => gusts.map(g => [g.x, g.y, g.r, g.k, g.sh, g.ttl]), get rippleCells(){ return rippleCells; }, goal, cam: () => { const v = view(); return { cx: v.cx, cy: v.cy, W, H }; } }; // avanza la simulazione a passi fissi, senza il ciclo del browser (taratura delle fasce); sesTick è il registratore, solo lettura
    briefSkip = true; // i collaudi guidano subito; __sv.skipBrief = false per collaudare il riquadro
  }
  requestAnimationFrame(frame);

