// Scuola di vela, prodiere.js — Fare il prodiere sul Fiocco (voce 229, pezzo 1, dalla 1.5.10; solo nella prova, in navigazione libera): tu regoli il fiocco e sposti il peso, il computer timona e regola la randa.
// docs/PROPOSTA-VOCE-229.md. Da timoniere, nella Deriva e in regata non fa niente: S.prod non c'e'. Dentro js/motore.js usa un solo aggancio, S.pesoP e S.pesoQ (il peso del prodiere).

  // ======================================================================
  // IL PRODIERE
  // ======================================================================
  /* quota: parte del peso che sposta il prodiere. Conto nostro su F4: 220 kgf·m col trapezio e 60 senza, quindi il trapezio ne fa almeno il 73%; arrotondato in giu' (una fonte, una barca).
     fuori: secondi dal centro a tutto fuori; scotta: come quella della randa del giocatore; arriva: quanto e' lascato il fiocco appena passato. Ipotesi nostre */
  const PROD = { quota: 0.7, fuori: 1, scotta: 0.27, arriva: 0.5 };
  /* il timoniere: gradi dal vento vero di bolina e al massimo in poppa, secondi al massimo sullo stesso bordo, anticipo in secondi con cui chiama (1.5.15: 5, Ale; scaduti gira comunque), da quanti secondi prima cazza la randa per strambare (viene), gradi dal vento a cui dice «ABBATTO!» (poggia) e da cui il prodiere puo' rientrare (rientra), metri di lato e oltre la boa a cui passa (largo), di quanto va superata (oltre) e da quanto vicino conta (vicino), metri a cui scansa una boa sulla sua strada (scansa), scotta al secondo, boma in gradi per strambare, secondi fra il «pronto» e la barra (dopo), secondi prima del boma in cui guarda se il prodiere si e' spostato (prudenza). Ipotesi nostre */
  const TIM = { su: 46, giu: 166, bordo: 45, prima: 5, viene: 3, poggia: 130, rientra: 100, oltre: 3, vicino: 30, scotta: 0.5, boma: 36, largo: 10, scansa: 5, dopo: 0.3, prudenza: 0.6 };
  const PROD_BOE = [[0, -200], [-130, -180], [-70, 20]]; /* metri col vento da nord, girate col vento scelto: bolina, traverso, poppa. Si lasciano a sinistra */
  let prodAiuto = false; /* «peso automatico»: spento all'inizio */
  const prodOn = () => mode === "free" && !!S && !!S.prod;

  // ---- partenza e boe ----
  function prodBoe(){ const a = env.twd * D2R, c = Math.cos(a), s = Math.sin(a); curMarks = PROD_BOE.map(([x, y], i) => ({ x: x * c - y * s, y: x * s + y * c, label: "Boa " + (i + 1) })); }
  function prodParti(){ /* chiamata da startFree, dopo freshState */
    S.prod = { boa: 0, fase: 0, dritta: false, bordoT: 0, man: null, lato: 1, fila: 0, gira: null }; S.chiamaSempre = true; S.fioccoAuto = false; prodBoe(); /* chiamaSempre: la chiamata del timoniere giocatore (E) qui non c'entra */
    S.h = norm360(env.twd - TIM.su); S.boomSide = -1; S.dispBoom = -S.boom; S.prevSide = 1; S.prod.bLato = -1; ctl.sheet = 0.1; ctl.jib = 0.25; prodPeso(0.3);
    info = passoBarca(S, ctl, local, 0);
    toast("Sei il prodiere: W S il fiocco, ← → il peso. Quando il timoniere chiama, vai dall'altra parte", 7); }
  function prodPeso(p){ S.prod.p = clamp(p, -1, 1); if (prodAiuto) S.pesoP = undefined; else { S.pesoP = S.prod.p; S.pesoQ = PROD.quota; } } /* con l'aiuto il peso torna quello automatico di sempre, tutto intero */

  // ---- i comandi del prodiere ----
  /* 1.5.12 (voce 233, Ale): niente tasto E. La freccia verso l'altro lato vuol dire «pronto»; va premuta dopo la chiamata (M.libera), se no una correzione del peso farebbe da risposta */
  function prodPronto(d){ const m = S.prod.man; if (!m || m.pronto || m.via) return; if (d !== S.boomSide){ m.libera = true; return; }
    if (m.libera){ m.pronto = true; toast("«Pronto!»"); } }
  /* 1.5.15 (voce 233 §12): detto «pronto» la barca non ha ancora girato. Se il timoniere deve aspettare (la boa, la rotta), il prodiere aspetta accucciato dov'e' e parte a «VIRO!»; in poppa intanto puo' venire fino in mezzo, perche' poggiando il peso fuori rovescia */
  const prodTiene = (p, q) => { const m = S.prod.man; if (!m || m.via || !m.pronto || (q - p) * S.boomSide <= 0) return q; return m.tipo === "virata" || p * S.boomSide >= 0 || Math.abs(norm180(local.twd - S.h)) < TIM.rientra ? p : q * S.boomSide > 0 ? 0 : q; };
  function prodComandi(dt){
    if (keys.has("ArrowUp")) ctl.jib = Math.max(0, ctl.jib - PROD.scotta * dt);
    if (keys.has("ArrowDown")) ctl.jib = Math.min(1, ctl.jib + PROD.scotta * dt);
    const d = (keys.has("ArrowRight") ? 1 : 0) - (keys.has("ArrowLeft") ? 1 : 0); prodPronto(d); if (!prodAiuto) prodPeso(prodTiene(S.prod.p, S.prod.p + d * dt / PROD.fuori)); }

  // ---- il fiocco passa da solo col vento, ma arriva lascato: chi molla la scotta vecchia e tira la nuova e' il prodiere (F267, F268, F275) ----
  function prodLato(){ const P = S.prod; if (P.bLato !== S.boomSide){ P.bLato = S.boomSide; if (!S.farfallaOn) ctl.jib = Math.max(ctl.jib, PROD.arriva); } }
  /* vento cambiato dalle impostazioni o barca raddrizzata: il timoniere riparte da com'e' adesso */
  function prodRiparti(){ Object.assign(S.prod, { cap: false, man: null, gira: null, twd: undefined, bLato: S.boomSide, bordoT: 0, lato: sgn(norm180(env.twd - S.h)) }); prodBoe(); }

  // ---- il timoniere ----
  /* 1.5.11 (Ale, 31 dic: «le boe non le gira ma ci passa sotto»): attorno a ogni boa due punti, lasciandola a sinistra: fase 0, oltre la boa e a dritta della rotta d'arrivo (P.dritta: ci e' arrivato passando a dritta della boa; se no punta prima a un posto a dritta e piu' indietro, perche' chi le passa sopra da sinistra e torna non l'ha girata); fase 1, a dritta della rotta d'uscita.
     Durante il giro (fase 1) di bolina non vira: ci ripassava sopra. Fino alla 1.5.10 bastava arrivare a 16 m dalla boa, e la tagliava sempre */
  function boaVersi(i){ const n = curMarks.length, m = curMarks[i], q = curMarks[(i + n - 1) % n], v = curMarks[(i + 1) % n], a = Math.hypot(m.x - q.x, m.y - q.y) || 1, b = Math.hypot(v.x - m.x, v.y - m.y) || 1; return { m, ax: (m.x - q.x) / a, ay: (m.y - q.y) / a, bx: (v.x - m.x) / b, by: (v.y - m.y) / b }; } /* a: verso d'arrivo, b: d'uscita; a dritta di (x, y) c'e' (-y, x) */
  const boaPunto = (i, fase) => { const { m, ax, ay, bx, by } = boaVersi(i), L = TIM.largo, v = i === S.prod.boa && S.prod.dritta ? 1 : -1; return fase ? { x: m.x - by * L, y: m.y + bx * L } : { x: m.x + (ax * v - ay) * L, y: m.y + (ay * v + ax) * L }; };
  function boaDritta(){ const P = S.prod, { m, ax, ay } = boaVersi(P.boa), dx = S.x - m.x, dy = S.y - m.y; if (!P.fase && dx * ax + dy * ay < 0) P.dritta = dy * ax - dx * ay > 0; }
  function boaFatta(x, y, i, fase){ const { m, ax, ay, bx, by } = boaVersi(i), dx = x - m.x, dy = y - m.y; return Math.hypot(dx, dy) < TIM.vicino * (1 + fase) && (fase ? dx * bx + dy * by > -2 && dy * bx - dx * by > 0 : i === S.prod.boa && S.prod.dritta && dx * ax + dy * ay > TIM.oltre && dy * ax - dx * ay > 0); }
  /* se la rotta passa addosso a una boa entro 30 m, poggia (o se puo' orza) quanto basta per passare a TIM.scansa metri. vuole: gradi dal vento */
  const timAddosso = (v, twd, lato, largo) => { const h = (twd - lato * v) * D2R, sx = Math.sin(h), sy = -Math.cos(h); return curMarks.some(m => { const dx = m.x - S.x, dy = m.y - S.y, av = dx * sx + dy * sy; return av > 0 && av < 30 && Math.hypot(dx, dy) > TIM.scansa && Math.abs(dx * sy - dy * sx) < largo; }); };
  function timScansa(vuole, twd, lato){ const addosso = v => timAddosso(v, twd, lato, TIM.scansa);
    if (addosso(vuole)) for (let d = 5; d <= 60; d += 5){ if (vuole + d <= TIM.giu && !addosso(vuole + d)) return vuole + d; if (vuole - d >= TIM.su && !addosso(vuole - d)) return vuole - d; }
    return vuole; }
  /* dove vuole andare da un punto x, y: { h: rotta, lato: lato del vento (+1 da dritta), via: "virata" | "strambata" | null } */
  function timVuole(x, y, twd, lato, bordoT, boa, fase){
    const a = norm180(twd - bearingTo({ x, y }, boaPunto(boa, fase))), A = Math.abs(a), sa = sgn(a);
    if (A < TIM.su) return !fase && (a * lato <= -(TIM.su - 1) || bordoT > TIM.bordo) ? { h: twd + lato * TIM.su, lato: -lato, via: "virata" } : { h: twd - lato * TIM.su, lato, via: null };
    if (A > TIM.giu) return { h: twd - lato * TIM.giu, lato, via: null };
    if (sa === lato) return { h: twd - a, lato, via: null };
    return { h: twd - a, lato: sa, via: A + Math.abs(norm180(twd - S.h)) < 180 ? "virata" : "strambata" }; }
  function timoniere(dt){ const P = S.prod, twd = P.twd = P.twd === undefined ? local.twd : P.twd + norm180(local.twd - P.twd) * Math.min(1, dt / 2), twa = norm180(local.twd - S.h), A = Math.abs(twa);
    P.bordoT += dt; boaDritta(); if (!P.fase && boaFatta(S.x, S.y, P.boa, 0)) P.fase = 1; else if (P.fase && boaFatta(S.x, S.y, P.boa, 1) && !(P.man && P.man.via)){ P.fase = 0; P.dritta = false; P.boa = (P.boa + 1) % curMarks.length; P.bordoT = 0; if (!P.boa) P.giri = (P.giri || 0) + 1; }
    let M = P.man; const ora = timVuole(S.x, S.y, twd, P.lato, P.bordoT, P.boa, P.fase);
    const avanti = () => { /* dove vorra' andare fra TIM.prima secondi, anche oltre la boa */
      const h = S.h * D2R, d = S.u * TIM.prima, x = S.x + Math.sin(h) * d, y = S.y - Math.cos(h) * d, gira = boaFatta(x, y, P.boa, P.fase); return timVuole(x, y, twd, P.lato, P.bordoT + TIM.prima, gira && P.fase ? (P.boa + 1) % curMarks.length : P.boa, gira ? 1 - P.fase : P.fase); };
    if (!M){ const poi = ora.via ? ora : avanti();
      if (poi.via && S.u > 0.8 && P.bordoT > 3 && !(poi.via === "virata" && timAddosso(TIM.su + 4, twd, -P.lato, TIM.scansa + 3))) /* con la boa in mezzo non chiama ancora la virata */ { M = P.man = { tipo: poi.via, t: 0, pronto: false, via: false, inutile: 0 }; toast(M.tipo === "virata" ? "«Pronti a virare!»" : "«Pronti ad abbattere!»", TIM.prima); } }
    if (M){ M.t += dt;
      if (!M.via){ /* 1.5.15 (voce 233 §12, Ale): gira appena il prodiere si muove, se la boa lo permette; dopo TIM.prima secondi gira comunque, anche col prodiere fermo */
        const scade = M.t >= TIM.prima, puo = ora.via || M.pronto && timVuole(S.x, S.y, twd, P.lato, P.bordoT + TIM.prima, P.boa, P.fase).via || scade && M.tipo === "virata" && !P.fase && avanti().via === "virata", addosso = timAddosso(M.tipo === "virata" ? TIM.su + 4 : 160, twd, -P.lato, TIM.scansa + 3);
        M.inutile = ora.via || !scade ? 0 : M.inutile + dt; if (ora.via) M.tipo = ora.via;
        if (M.tipo === "strambata" && (M.pronto || M.t >= TIM.prima - CHIAMA.tangone)){ if (M.tang === undefined) M.tang = S.farfallaOn || S.farfV > 0 && !S.farfS ? M.t + CHIAMA.tangone : 0; S.farfalla = false; } /* prima toglie la farfalla */
        if ((M.pronto || scade) && puo && M.t >= Math.max(TIM.dopo, M.tang || 0) && (M.tipo === "virata" ? S.u > 0.8 : S.boom < TIM.boma + 4 && A >= TIM.poggia) && !addosso){ /* non manovra se la rotta nuova passa sulla boa */ M.via = true; M.attesa = M.t; M.t = 0; M.da = P.lato; P.lato = -P.lato; toast(M.tipo === "virata" ? "«VIRO!»" : "«ABBATTO!»", 1.5); S.toast.grande = true; }
        else if (M.t > TIM.prima + 3 && ora.via && addosso){ P.man = null; P.bordoT = Math.min(P.bordoT, TIM.bordo - TIM.prima - 1); toast("«Aspetta, c'è la boa»"); }
        else if (M.inutile > 3 || M.tipo === "virata" && M.t > TIM.prima + 3){ P.man = null; toast("«Lascia stare, andiamo dritti»"); } } /* il vento e' girato: non serve piu' */
      else if (sgn(twa) === P.lato && (M.tipo === "virata" ? A > 30 : A < 176 && S.boomSide === -P.lato) || M.t > 20){ P.lato = sgn(twa); P.man = null; P.bordoT = 0; } }
    /* la rotta: durante la manovra la prua passa dal lato giusto, se no non attraversa mai il vento per sbaglio */
    M = P.man; const w = timVuole(S.x, S.y, twd, P.lato, M && M.via ? 0 : P.bordoT, P.boa, P.fase); let vuole = w.via ? norm180(twd - S.h) * P.lato > 0 ? clamp(A, TIM.su, TIM.giu) : TIM.su : Math.abs(norm180(twd - w.h)); /* aspettando la risposta tiene la rotta che ha */
    if (w.via && !(M && M.via)){ if (P.gira === null) P.gira = clamp(A, TIM.su, TIM.giu); vuole = P.gira; } else P.gira = null;
    if (M && M.via) vuole = M.tipo === "virata" ? TIM.su + 4 : Math.min(TIM.giu - 6, 160);
    else vuole = timScansa(M && M.tipo === "strambata" && ora.via ? Math.max(vuole, TIM.poggia + 15) : vuole, twd, P.lato); /* 1.5.15: prima poggia, poi «ABBATTO!»: se lo dice di bolina a 14 nodi il prodiere passa troppo presto e ci si rovescia */
    let d = twa - P.lato * vuole; if (M && M.via && sgn(twa) !== P.lato && M.tipo === "strambata") d += twa > 0 ? -360 : 360; /* si stramba passando dalla poppa */
    const lim = M && M.via ? 0.72 : 0.5, voluto = clamp(-d / 22 + S.r * 0.035, -lim, lim) * (S.u < -0.1 ? -1 : 1); ctl.tiller += clamp(voluto - ctl.tiller, -1.6 * dt, 1.6 * dt);
    /* la randa: la scotta automatica di sempre; per strambare prima la cazza */
    let sc = autoSheet(true); if (M && M.tipo === "strambata" && (M.pronto || M.via || M.t > TIM.prima - TIM.viene)) sc = Math.min(sc, (TIM.boma - BOAT.minBoom) / (BOAT.maxBoom - BOAT.minBoom));
    ctl.sheet += clamp(sc - ctl.sheet, -TIM.scotta * dt, TIM.scotta * dt); }

  // ---- un passo: chiamata da applyInput al posto dei comandi del timoniere ----
  function prodPasso(dt){ ctl.push = ctl.collo = false; if (S.capsized){ S.prod.man = null; S.prod.cap = true; ctl.tiller = 0; return; }
    if (S.prod.cap){ prodRiparti(); prodPeso(0); }
    prodLato(); prodComandi(dt); timoniere(dt); }

  // ---- pannello ----
  /* i consigli del prodiere: mai timone o randa, che non sono suoi. Al massimo due righe nella colonna stretta */
  function prodConsiglio(ahead){ const P = S.prod, m = P.man, sopra = -S.boomSide * P.p, f = filettiFiocco(S, info).fiocco;
    const passato = m && m.via && S.boomSide === m.da, di = b => "(" + (b > 0 ? "→" : "←") + ")", strambo = m && m.tipo === "strambata";
    if (m && !m.pronto && !m.via) return ["bad", "Il timoniere chiama: vai dall'altra parte " + di(S.boomSide) + "."];
    if (m && !m.via) return ["", prodAiuto ? "Il timoniere manovra." : "Sei pronto: tieni premuta la freccia " + di(S.boomSide) + ", sta per girare."];
    if (m && !passato) return ["bad", prodAiuto ? "Il timoniere manovra." : strambo ? "Gira: passa di là " + di(S.boomSide) + ", ma di poppa resta poco fuori." : "Gira: passa dall'altra parte " + di(S.boomSide) + ", senza fermarti."];
    if (!prodAiuto && sopra < -0.05 && (m || sopra < -0.15)) return ["bad", Math.abs(info.awa) >= 100 ? "Sei dal lato sbagliato: spostati poco di là " + di(-S.boomSide) + "." : "Sei dal lato sbagliato: passa dall'altra parte " + di(-S.boomSide) + "."]; /* di poppa, tutto fuori ci si rovescia verso di se' */
    if (m) return ["", prodAiuto ? "Il timoniere manovra." : strambo ? "Boma passato: di poppa basta stare poco fuori." : local.tws * KN > 14 ? "Boma passato: esci da questo lato, quasi tutto fuori." : "Boma passato: esci da questo lato, poco alla volta."];
    if (!prodAiuto && S.heel < -8) return ["bad", "La barca sbanda verso di te: rientra."];
    if (S.heel > 10) return !prodAiuto && sopra < 0.95 ? ["bad", "La barca sbanda: sporgiti sopravento."] : ["bad", "Sbanda e siete già fuori: lasca il fiocco."];
    if (gustLevel && !prodAiuto && ahead.tws > local.tws * 1.2) return ["", Math.abs(info.awa) < 100 ? "Raffica in arrivo: preparati a sporgerti." : "Raffica in arrivo: in poppa stai in mezzo."];
    if (f === "wind") return ["bad", "Si agita il filetto sopravento: cazza il fiocco."];
    if (f === "lee") return ["bad", "Si agita il filetto sottovento: lasca il fiocco."];
    if (f === "flog") return ["", "Il fiocco sbatte: siete nel vento."];
    if (f === "dietro") return S.farfallaOn ? ["good", "Farfalla: il fiocco prende vento dall'altro lato."] : ctl.jib < 0.95 ? ["", "Vento da dietro: lasca tutto il fiocco."] : ["good", "Vento da dietro: fiocco largo."];
    return ["good", "Filetti dritti: fiocco regolato."]; }
  /* cosa vuole fare il timoniere (Ale, 31 dic: «che intenzioni ha?») */
  function timIntende(){ const P = S.prod, m = P.man, b = curMarks[P.boa].label, A = Math.abs(norm180(local.twd - S.h)); if (S.capsized) return "Il timoniere aspetta che la barca sia dritta.";
    if (m) return (m.tipo === "virata" ? "Il timoniere vuole virare" : "Il timoniere vuole strambare") + (m.via ? ": ci siamo." : m.pronto ? ": si prepara." : ": fra poco gira.");
    return "Il timoniere va verso la " + b + (A < 60 ? ", di bolina." : A < 110 ? ", al traverso." : A < 150 ? ", al lasco." : ", in poppa."); }
  function prodPannello(){ const on = prodOn(), P = on && S.prod; $("ctlProd").hidden = !on; $("freePeso").hidden = $("freeTim").hidden = !on; $("freeTxt").hidden = !!on; if (!on) return; $("freeTim").textContent = timIntende();
    $("ctlTiller").hidden = $("ctlSheet").hidden = $("ctlJib").hidden = true; $("direct").hidden = false;
    const p = prodAiuto ? null : Math.round(Math.abs(P.p) * 100); $("vPes").textContent = prodAiuto ? "auto" : p < 5 ? "centro" : (P.p < 0 ? "sin. " : "dr. ") + p + "%";
    $("peso").value = Math.round(P.p * 100); $("peso").disabled = prodAiuto; $("jib").value = Math.round(ctl.jib * 100);
    $("vJibP").textContent = S.farfallaOn ? "farfalla" : S.jibAng === undefined ? "" : Math.round(S.jibAng) + "°"; }
