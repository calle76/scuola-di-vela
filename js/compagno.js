// Scuola di vela, compagno.js — Il compagno quando timoni tu (voce 233, pezzo 2, dalla 1.5.14; solo nella prova, sul Fiocco, in navigazione libera, da timoniere): E lo avvisa della virata o della strambata, lui sposta il peso e regola il fiocco, bene o male.
// docs/PROPOSTA-VOCE-233.md §10. Usa S.pesoP e S.pesoQ (come js/prodiere.js) e ctl.jib. In regata, nella Deriva e da prodiere S.comp non c'e': li' vale ancora la chiamata di js/fiocco.js.

  // ======================================================================
  // IL COMPAGNO
  // ======================================================================
  /* rea: secondi con cui segue quello che serve; passo: secondi dal centro a tutto fuori; mano: quanto e' svelto con la scotta (1 = PROD.scotta); epeso ed efio: errori lenti sul peso e sul fiocco; pronto: secondi al minimo fra chiamata e «Pronto!»; rit: secondi prima di muoversi se non e' stato avvisato.
     Tutti scelti da noi, senza fonte; provati in sperimentale/voce-233/compagno.js. rit del bravo: con 0,7 chi virava di colpo senza chiamare si rovesciava 21 volte su 144 fra 12 e 16 nodi, con 0,2 mai (virata_di_colpo.py) */
  const COMP = { bravo: { rea: 0.4, passo: 0.8, mano: 1.5, epeso: 0, efio: 0, pronto: 0.5, rit: 0.2 }, medio: { rea: 0.9, passo: 1.2, mano: 1, epeso: 0.15, efio: 0.06, pronto: 0.75, rit: 1.5 }, scarso: { rea: 1.6, passo: 1.8, mano: 0.6, epeso: 0.3, efio: 0.14, pronto: 1, rit: 2.5 } };
  /* resta: quota del peso che tiene fuori fra «Pronto!» e la virata; va al centro in tempo per il boma (come S.passaVia in js/motore.js). esce: secondi dopo il boma in cui va al suo posto senza il ritardo rea */
  /* max: «Pronto!» arriva al piu' dopo questi secondi, anche se sta ancora rientrando (Ale, 2 gen 2027). Non avvisato (§14): gira, gradi al secondo verso il vento; manca, secondi alla prua nel vento sotto i quali la barca sta virando; tiene, secondi al massimo in cui resta fuori se il boma non passa. Ipotesi nostre */
  const COMPV = { resta: 1, esce: 5, max: 1, gira: 8, manca: 3, tiene: 4 };
  let compChi = "bravo"; /* si parte col bravo (§10, rischio) */
  function compParti(){ S.comp = mode === "free" && S.fiocco && !S.prod ? { p: -(S.boomSide || 1) * Math.max(0, S.hike || 0), mg: 0, mj: undefined, t: 0, call: null, tardi: 0, lato: S.boomSide, passT: -9, bene: false } : undefined; } /* il peso lo prende in mano al primo compPasso */
  const compPronto = () => !!(S.comp && S.comp.call && S.comp.call.detto);

  // ---- la chiamata (tasto E) ----
  function compChiama(){ const C = S.comp, A = Math.abs(norm180(local.twd - S.h)); if (S.capsized || C.call) return;
    if (A >= 90 && A < CHIAMA.da){ toast("Al traverso non si chiama: orza per virare, poggia per strambare"); return; }
    const virata = A < 90, farf = !virata && (S.farfallaOn || S.farfV > 0 && !S.farfS); if (!virata) S.farfalla = false;
    C.call = { tipo: virata ? "virata" : "strambata", t: 0, min: COMP[compChi].pronto + (farf ? CHIAMA.tangone : 0), detto: false, da: 0 }; toast(virata ? "«Pronti a virare?»" : "«Pronti all'abbattuta?»", 4); }
  /* dove sta mentre aspetta: in poppa al centro; in virata un po' fuori, finche' la prua non arriva al vento */
  function compPosto(){ const C = S.comp, A = Math.abs(norm180(local.twd - S.h)), orza = S.r * sgn(norm180(local.twd - S.h)); if (C.call.tipo !== "virata") return 0;
    if (orza > 3 && A / orza <= Math.abs(C.p) * COMP[compChi].passo + 0.3 || A < 15) C.call.va = true; return C.call.va ? 0 : -S.boomSide * COMPV.resta * Math.max(0, S.hike || 0); }
  function compAspetta(dt){ const c = S.comp.call; if (!c) return; c.t += dt; const A = Math.abs(norm180(local.twd - S.h)), virata = c.tipo === "virata";
    if (virata ? A > CHIAMA.no : A < CHIAMA.no){ S.comp.call = null; toast(virata ? "Hai poggiato: virata annullata" : "Hai orzato: strambata annullata"); return; }
    if (!c.detto && c.t >= c.min && (Math.abs(S.comp.p - compPosto()) < 0.1 || c.t >= COMPV.max + c.min - COMP[compChi].pronto)){ c.detto = true; toast(virata ? "«Pronto!» Orza e vira" : "«Pronto!» Cazza la randa e poggia", 4); }
    if (c.detto && !(virata && (A < 35 || S.r * sgn(norm180(local.twd - S.h)) > COMPV.gira))) c.da += dt; /* mentre la prua sale al vento e lo passa la chiamata non scade (1.5.19: scadeva a meta' virata, e il prodiere restava fuori) */
    if (c.da > CHIAMA.vale){ S.comp.call = null; toast("La chiamata è scaduta: il prodiere torna al suo posto. Premi ancora E"); } }

  // ---- il boma e' passato: il fiocco passa da solo (Ale, 31 dic: «anche se non chiamo»), lascato ----
  function compBoma(){ const C = S.comp; if (C.lato === S.boomSide) return; const prima = C.lato; C.lato = S.boomSide; if (!prima) return;
    if (!S.farfallaOn) ctl.jib = Math.max(ctl.jib, PROD.arriva);
    if (C.t - C.passT < 2) return; /* nel vento il boma va e viene: e' la stessa manovra */
    C.passT = C.t; C.bene = compPronto(); if (!C.bene){ C.tardi = COMP[compChi].rit; if (Math.abs(info.awa) >= 90) S.farfalla = false; } C.call = null; }
  /* per i messaggi (detectManeuvers, js/gioco.js): vuoto se era pronto. Il vento vero e il boma non passano nello stesso istante, quindi vale anche la manovra appena fatta */
  function compTardi(virata){ const C = S.comp; if (compPronto() || C.bene && C.t - C.passT < 3) return "";
    return C.call ? "Il prodiere non era ancora pronto: passa in ritardo" : (virata ? "Virata" : "Strambata") + " senza chiamare: il prodiere passa in ritardo"; }

  // ---- non avvisato di una virata: mentre la prua sale al vento non rientra (§14; Ale, 2 gen: «deve rimanere fuori al trapezio») ----
  /* solo in virata: poggiando dalla bolina alla poppa deve rientrare, se no a 14 nodi la barca si rovescia sopravento (19 giri su 60) */
  function compIgnaro(dt){ const C = S.comp, d = norm180(local.twd - S.h), A = Math.abs(d), v = S.r * sgn(d); /* v: gradi al secondo verso il vento */
    if (compPronto() || C.tardi || A > 90 || C.t - C.passT < COMPV.esce || C.ign && v < 2 && A > 15){ C.ign = 0; return false; } /* v < 2: ha smesso di girare, non era una virata */
    if (C.ign || v > COMPV.gira && A / v < COMPV.manca) C.ign = (C.ign || 0) + dt;
    return C.ign > 0 && C.ign < COMPV.tiene; }

  // ---- un passo: chiamata da applyInput al posto del fiocco automatico ----
  function compPasso(dt){ const C = S.comp, q = COMP[compChi]; C.t += dt;
    if (S.capsized){ Object.assign(C, { p: 0, mg: 0, call: null, tardi: 0, lato: 0 }); S.pesoP = 0; S.pesoQ = PROD.quota; return; }
    compBoma(); compAspetta(dt); C.tardi = Math.max(0, C.tardi - dt);
    /* quanto fuori servirebbe: come l'equipaggio automatico, visto con un po' di ritardo */
    const serve = Math.max(0, S.hike || 0); C.mg += (serve - C.mg) * (serve < C.mg || C.t - C.passT < COMPV.esce ? 1 : Math.min(1, dt / q.rea)); /* rientra senza ritardo, come nel banco della proposta: se no non avvisato a 14 nodi si rovesciava sempre */
    const vai = C.call ? compPosto() : -S.boomSide * clamp(C.mg + q.epeso * (0.7 * Math.sin(C.t / 7.3) + 0.3 * Math.sin(C.t / 3.1)), 0, 1);
    const ign = compIgnaro(dt); let dp = clamp(vai - C.p, -dt / q.passo, dt / q.passo); if (ign && dp * C.p < 0) dp = 0; /* non avvisato non rientra, ma se serve piu' peso esce */
    if (!C.tardi) C.p += dp; S.pesoP = C.p; S.pesoQ = PROD.quota;
    if (!S.fioccoAuto || !info) return; /* S.fioccoAuto falso solo nei collaudi */
    const giusto = fioccoAuto(Math.abs(info.awa), S); C.mj = C.mj === undefined ? giusto : C.mj + (giusto - C.mj) * Math.min(1, dt / q.rea);
    if (!C.tardi) ctl.jib += clamp(clamp(C.mj + q.efio * Math.sin(C.t / 8.1), 0, 1) - ctl.jib, -PROD.scotta * q.mano * dt, PROD.scotta * q.mano * dt); }

  // ---- pannello ----
  /* il consiglio, o null. Se e' lui che non ha ancora regolato il fiocco, «poggia» od «orza» sarebbero consigli sbagliati */
  function compConsiglio(tt){ const C = S.comp; if (!C || S.capsized) return null;
    if (C.call) return ["", !C.call.detto ? "Il prodiere si prepara: aspetta «Pronto!»." : C.call.tipo === "virata" ? "Il prodiere è pronto: orza e vira." : "Il prodiere è pronto: cazza la randa e poggia."];
    if (C.tardi) return ["bad", "Il prodiere è rimasto dal lato vecchio: la prossima volta chiama con E."];
    const f = filettiFiocco(S, info).fiocco; if (S.fioccoAuto && (f === "wind" || f === "lee") && tt !== "flog" && Math.abs(ctl.jib - fioccoAuto(Math.abs(info.awa), S)) > 0.05) return ["", "Il prodiere sta regolando il fiocco: tieni la rotta."];
    return null; }
  function compPannello(){ const on = mode === "free" && !!S && !!S.comp; $("freeComp").hidden = !on; if (on) $("compSeg").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === compChi)); }
  $("compSeg").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; compChi = b.dataset.v; b.blur(); compPannello(); });
