// Scuola di vela, disegno.js — Pannello laterale e disegno del mare, della barca e degli strumenti.
// Dalla 1.0.3 il gioco è diviso in file caricati in ordine da index.html (script classici, variabili condivise): vedi docs/archivio/PROPOSTA-DIVISIONE-CODICE.md.
  // ======================================================================
  // PANNELLO
  // ======================================================================
  const POPPA_SUGG = 165; /* 1.3.70 (voce 96): da quanti gradi dal vento vero il pannello parla dello strapoggio; ipotesi nostra */
  /* 1.4.63 (voce 208): vero se a questo angolo dal vento la barca guadagna verso il vento meno di STRINGE_SI volte il suo angolo migliore, secondo la sua polare e il vento di adesso; poi resta vero
     fino a STRINGE_NO, per non lampeggiare. Mentre la barca gira (oltre 3 gradi al secondo, come i consigli delle lezioni) no: in virata si passa da qui. Le due quote sono ipotesi nostre */
  const STRINGE_SI = 0.9, STRINGE_NO = 0.93; let stringeOn = false;
  function stringeTroppo(twa){
    if (twa > 50 || Math.abs(S.r) > 3) return stringeOn = false;
    const r = rotRiga(local.tws), vmg = r.map(([v, lee], i) => v * Math.cos((ROT_TWA[i] + lee) * D2R)), x = Math.max(0, (twa - ROT_TWA[0]) / 5), i = Math.floor(x);
    const q = (vmg[i] + (vmg[i + 1] - vmg[i]) * (x - i)) / Math.max(...vmg.slice(0, 10));
    return stringeOn = q < (stringeOn ? STRINGE_NO : STRINGE_SI);
  }
  function panel(){
    const st = curStep(), I = readI();
    $("iSpd").textContent = (S.u * KN).toFixed(1) + " kn";
    $("iAnd").textContent = S.capsized ? "—" : andName(I.twa);
    $("iTw").textContent = Math.round(I.twa) + "° · " + (local.tws * KN).toFixed(1) + " kn";
    $("iAw").textContent = Math.round(Math.abs(info.awa)) + "° · " + (info.aws * KN).toFixed(1) + " kn";
    $("iHdg").textContent = deg3(S.h);
    const mk = prodOn() ? curMarks[S.prod.boa] : mode === "free" ? curMarks[0] : goal(); // navigazione libera: boa 1, come prima della 0.19.2
    $("iBrgN").textContent = mode === "free" && mk ? "Rilev. " + mk.label.toLowerCase() : "Rilevamento"; /* 1.5.16: in navigazione libera di quale boa (Massimo) */
    $("iBrg").textContent = mode === "lesson" || !mk ? "—" : deg3(bearingTo(S, mk));
    const kq = $("kQ"); kq.hidden = !viewOn(); // «Q vista» nella legenda solo se la riga non si taglia, altrimenti sul mare
    if (!kq.hidden && kq.parentNode.scrollWidth > kq.parentNode.clientWidth) kq.hidden = true;
    $("iHeel").textContent = S.capsized ? "scuffia" : Math.round(Math.abs(S.heel)) + "°";
    $("iLee").textContent = Math.abs(info.leeway || 0).toFixed(0) + "°";
    const t = ctl.tiller;
    const tp = Math.round(Math.abs(t) * 100) + "%"; Math.abs(t) < 0.03 ? doppio("vTil", "al centro", "centro") : doppio("vTil", (t < 0 ? "a sinistra " : "a dritta ") + tp, (t < 0 ? "sin. " : "dr. ") + tp);
    doppio("vSh", "boma a " + Math.round(S.boom) + "°", Math.round(S.boom) + "°");
    if (!dragTiller) $("tiller").value = Math.round(ctl.tiller * 100);
    $("sheet").value = Math.round(ctl.sheet * 100);
    $("ctlJib").hidden = !S.fiocco; /* solo con la barca a due; dalla 1.5.7 una riga da leggere, senza barra (voce 228) */
    if (S.fiocco){
      const jg = S.jibAng === undefined ? "" : Math.round(S.jibAng) + "°", js = S.farfallaOn ? "a farfalla" : S.fiLato ? "rimasto di là" : S.collo && !S.capsized ? "a collo" : "";
      doppio("vJib", js || jg, js.replace("a f", "f").replace("rimasto ", "") || jg); }
    prodPannello(); /* 1.5.10 */
    basePannello(); /* 1.5.11 */
    compPannello(); /* 1.5.14 */
    /* lezione 6, «La scuffia»: niente raddrizzamento finché non si passa al passo dopo. 1.3.39 (Ale, 22 nov: scuffia sulla linea d'arrivo, il riquadro restava sopra il resoconto): a regata finita per il giocatore non serve */
    const noRight = !!(st && st.noRight) || !!(mode === "race" && R && R.boats[0] && (R.boats[0].fin !== null || R.boats[0].dnf));
    $("rightBtn").hidden = !S.capsized || S.righting > 0 || noRight;
    $("capOverlay").hidden = !S.capsized || S.righting > 0 || noRight;
    $("capText").textContent = prodOn() ? "Vi siete rovesciati. Raddrizza la barca e ricominciate: il peso va fuori con la raffica e rientra quando passa." : S.capCause === "gybe"
      ? "Hai scuffiato per una strambata: il vento è passato dall'altro lato con la vela tutta aperta e il boma ha attraversato la barca di colpo. Per strambare senza rischi: prima cazza, poi poggia, poi lasca (lezione 5)."
      : "Hai scuffiato: la barca è rovesciata e i comandi non rispondono finché non la raddrizzi.";
    // suggerimento
    const kind = st ? (st.hintKind || "sail") : "tt";
    let cls = "good", msg = "";
    const ttMsg = { flog: ["bad", "Troppo vicino al vento: la vela sbatte. Poggia."], wind: ["bad", "Si agita il filetto sopravento: cazza, oppure poggia."],
                    lee: ["bad", "Si agita il filetto sottovento: lasca, oppure orza."], ok: ["good", "Filetti dritti: vela regolata."] }[I.tt];
    const sailMsg = { flog: ["bad", "La vela sbatte: sei nell'angolo morto."], wind: ["bad", "La vela sbatte: è troppo lascata."],
                      lee: ["bad", "La vela è in stallo: troppo cazzata."], ok: ["good", "Vela gonfia e regolata."] }[I.tt];
    [cls, msg] = kind === "sail" ? sailMsg : ttMsg;
    // 1.0.38: la banda dei filetti (incidenza 8°-27°) è larga e il massimo di velocità sta a circa 20° (sotto 17° e sopra 25° si perde fino al 10-25%) (misurato a 6, 10 e 15 nodi, docs/archivio/PROPOSTA-ELENCO-23-OTTOBRE.md §6):
    // ai bordi della banda il messaggio dice da che parte si guadagna velocità, senza il rosso di «troppo cazzata» dove cazzare o lascare un poco conviene ancora
    if (I.tt === "ok" || I.tt === "lee" && I.alpha <= 30){
      const pre = kind === "sail" ? "La vela è regolata, " : "I filetti sono dritti, ";
      if (I.alpha < 16){ /* 1.4.56 (oss. 178): era 17, lo stesso angolo che teneva la scotta automatica (dalla 1.4.76 di bolina), e il consiglio lampeggiava */ cls = ""; msg = pre + "ma cazzando un po' vai più veloce."; }
      else if (I.alpha > 25 && I.sheet <= 0.99){ cls = ""; msg = pre + "ma lascando un po' vai più veloce."; }
      else if (I.alpha > 25){ cls = "good"; msg = "Vela tutta aperta: più di così non si può."; }
    }
    // oltre circa 112° di vento apparente nessuna posizione della randa dà i filetti dritti (boma al massimo a BOAT.maxBoom):
    // a scotta tutta lascata «lasca» e «troppo cazzata» sarebbero consigli sbagliati, e in poppa i filetti non si usano.
    if (I.tt === "lee" && I.sheet > 0.99){ cls = "good"; msg = "Vento da dietro: la vela è già tutta aperta. In poppa i filetti non servono."; }
    if (S.fiocco && mode !== "lesson") [cls, msg] = consiglioFiocco(S, ctl, info, I); /* 1.4.55 (voce 201): nella barca a due si leggono i filetti delle due vele */
    /* 1.4.63 (voce 208, oss. 185, Massimo): con le vele a posto ma troppo stretti si va piano e il pannello diceva «vele regolate» */
    if (!S.fiocco || mode === "lesson" || cls === "bad" || S.collo) stringeOn = false; /* nella Deriva non serve: sotto 37-41 gradi dice gia' «troppo vicino al vento» */
    else if (stringeTroppo(I.twa)){ cls = ""; msg = "Stringi troppo il vento: poggia un po' e vai più veloce."; }
    /* 1.3.70 (voce 96, oss. 148): in poppa piena e oltre, fuori dalle lezioni, si dice come funziona lo strapoggio della 1.3.68 (Ale cazzava e strambava
       senza volerlo), da POPPA_SUGG gradi dal vento vero */
    /* 1.3.72 (oss. 149, regata di Ale del 27 nov alle 17:23): in strapoggio (boma dal lato da cui arriva il vento apparente) cazzare fa passare il boma ancora aperto, cioè
       strambata violenta (sheetMax sopra 45°, detectManeuvers): due scuffie. Il pannello lo riconosce e dice di non cazzare; per strambare: orza, cazza TUTTA, poi poggia */
    const strap = mode !== "lesson" && !S.capsized && !!S.boomSide && Math.abs(info.awa) >= 90 && Math.abs(info.awa) <= 175 && S.boomSide !== (info.awa >= 0 ? -1 : 1); /* da 5° oltre la poppa (il margine minimo del boma): a 180° esatti il lato del vento apparente oscilla */
    if (strap){ cls = "bad"; msg = "Sei «by the lee»: non cazzare. Per strambare: orza, cazza (boma sotto 45°), poi poggia."; /* 1.3.73: niente «strapoggio» (Ale: è il nome di un evento involontario); 1.3.74: «by the lee», il nome delle fonti (F109, F144; Ale: «chiamalo by the lee») */ }
    else if (mode !== "lesson" && I.twa >= POPPA_SUGG && !(S.fiocco && !S.farfalla && ctl.jib < 0.9)){ /* 1.4.55: col fiocco cazzato in poppa prima si dice di lascarlo */
      if (I.sheet > 0.99){ cls = "good"; msg = "Vela tutta aperta: puoi andare 15° oltre la poppa. Per strambare: boma sotto 45°, poi poggia."; }
      else { cls = ""; msg = "In poppa lasca tutto: puoi scendere un po' oltre. Per strambare: cazza (boma sotto 45°), poi poggia."; }
    }
    if (S.fiLato && !strap && mode !== "lesson"){ cls = "bad"; msg = fioccoDiLa(info.awa, I.tt); } /* 1.5.8 */
    if (S.comp && !strap){ const c = compConsiglio(I.tt); if (c) [cls, msg] = c; } /* 1.5.14 */
    const to = (env.twd + 180) * D2R, ahead = windAt(S.x - Math.sin(to) * 22, S.y + Math.cos(to) * 22);
    let back = false; // 0.20.2: «all'indietro» si mostra anche nei passi a suggerimenti spenti, se il passo dà la barra
    if (S.capsized && noRight){ cls = "good"; msg = "Hai scuffiato: la barca resta rovesciata. Premi Avanti: nel passo dopo la raddrizzi."; }
    else if (S.capsized){ cls = "bad"; msg = S.righting ? "Stai raddrizzando la barca…" : (S.capCause === "gybe" ? "Hai scuffiato strambando a vela aperta: il boma è passato di colpo. Premi Raddrizza (o A)." : "Hai scuffiato! Premi Raddrizza (o A)."); }
    // 1.0.9: dal traverso in giù (oltre 75°, confine fra bolina larga e traverso) in raffica si poggia, non si orza (docs/archivio/PROPOSTA-RAFFICHE-PORTANTI.md)
    else if (S.pushing){ cls = ""; msg = "Boma spinto: la barca va all'indietro e la prua gira verso il boma. Al traverso molla Z, centra la barra e cazza."; }
    else if (S.stall){ cls = "bad"; msg = "La pala del timone è in stallo: l'acqua non la segue più e la barca frena. Muovi la barra più dolcemente."; }
    else if (S.heel > 25){ cls = "bad"; const bol = I.twa < 75;
      msg = I.sheet > 0.99 ? "Sbandi troppo e la vela è già tutta lasca: " + (bol ? "prova a orzare un poco." : "poggia un poco.") : "Sbandi troppo: lasca la scotta" + (bol ? ", oppure orza di poco." : " e poggia un poco."); }
    else if (S.heel < -15){ cls = "bad"; msg = "La barca sbanda verso di te: il vento è calato. Cazza un po' o poggia."; }
    // 0.20.2, fasi di backCheck(): sotto IRONS_A (40°) la barra verso il boma, poi barra al centro e cazzare, poi lasciar prendere velocità
    else if (S.indietro === 1){ back = true; cls = "bad"; msg = "All'indietro la barra funziona al contrario: spostala verso il boma, poi centrala e cazza."; }
    else if (S.indietro === 2){ back = true; cls = "bad"; msg = "Stai andando all'indietro, ma la prua è fuori dall'angolo morto: centra la barra e cazza."; }
    else if (S.indietro === 3 && I.twa >= IRONS_A - 3){ back = true; cls = ""; msg = "Ora vai avanti piano: barra al centro, cazza e lascia prendere velocità."; }
    else if (gustLevel && ahead.tws > local.tws * 1.2){ cls = ""; msg = "Raffica in arrivo: sfruttala per accelerare. " + (I.twa < 75 ? "Se sbandi troppo, lasca o orza un poco." : I.twa < 135 ? "Se sbandi troppo, poggia e lasca un poco." : "Se poggi troppo rischi la strambata."); } // cls vuoto: colore normale del testo, non è un allarme
    if (prodOn() && !S.capsized) [cls, msg] = prodConsiglio(ahead); /* 1.5.10 */
    if (cls !== "bad" && baseOn() && !(S.pushing || S.indietro || S.collo || S.fiLato || gustLevel && ahead.tws > local.tws * 1.2 || I.alpha > FILETTI.via && I.sheet <= 0.99)){ const c = baseConsiglio(); if (c) [cls, msg] = c; } /* 1.5.11: prima quello che e' piu' urgente, poi la base */
    if (mode === "lesson" && st.course && !S.capsized){
      const off = norm180(S.h - S.course);
      cls = Math.abs(off) < 6 ? "good" : "bad";
      msg = "Rotta da tenere " + deg3(S.course) + ", ora " + deg3(S.h) + (Math.abs(off) < 6 ? ": in rotta." : off > 0 ? ": la prua è troppo a dritta." : ": la prua è troppo a sinistra.");
    }
    if (mode === "lesson" && st.turnHint && !S.capsized && S.u > -0.05 && S.heel <= 25 && Math.abs(S.r) > 3){
      const a = norm180(local.twd - S.h), orza = Math.sign(a) === Math.sign(S.r);
      cls = "good"; msg = orza ? "Stai orzando: la prua va verso il vento." : "Stai poggiando: la prua si allontana dal vento.";
    }
    if (cerchioOn() && !S.capsized){ // 1.3.58 (voce 27): stare fermi, si legge da che parte va la barca
      const kn = S.u * KN; back = false;
      [cls, msg] = !inCerchio(S) ? ["bad", "Sei uscito dal cerchio: premi Ricomincia."] : kn > 0.3 ? ["bad", "Vai avanti: lasca un poco."] : kn < -0.3 ? ["bad", "Vai indietro: cazza un poco."]
        : ["good", "Fermo" + (mode === "lesson" ? " da " + Math.floor(holdT) + " s su " + FERMI_S : "") + ": continua così."];
    }
    if (mode === "lesson" && kind === "none" && !S.capsized && !(back && st.tiller)) { $("hint").hidden = true; }
    else if (mode === "lesson" && !st.pause && st.hud) $("hint").hidden = false;
    // 1.0.2: a passo completato il suggerimento ripete quello che dice il testo di fine passo, e a 1360x650 il pannello non ci sta:
    // si nasconde, tranne se la barca è rovesciata, sbanda oltre 25° o arretra, o se il passo ha i pulsanti Cazza e Lasca (spostarli sotto il puntatore è il difetto della 0.18.1)
    if (mode === "lesson" && stepDone && !(st.sem && st.sem.length) && !S.capsized && S.heel <= 25 && !back) $("hint").hidden = true;
    $("hint").className = "hint " + cls; doppio("hint", msg, consiglioCorto(msg));
    if (mode === "race") racePanel();
    if (mode === "mission" || mode === "race") regShow($("stErr"), mode === "race");
    if (mode === "lesson"){ $("lErr").hidden = !!st.pause; regShow($("lErr")); }
    if (mode === "mission"){
      const prev = progress.best[recK("m" + missionIdx)];
      const bd = MISSIONS[missionIdx].bands, k = bd.findIndex(v => S.time <= v);
      $("stClock").innerHTML = "Tempo " + fmtClock(S.time) + (prev ? " <span>· record " + fmtClock(prev) + "</span>" : "") +
        (k >= 0 && !S.finished ? " <span>· " + MEDALS[k] + " entro " + fmtClock(bd[k]) + "</span>" : "");
    }
  }

  // ======================================================================
  // DISEGNO
  // ======================================================================
  let W = 0, H = 0, dpr = 1, colors = {};
  function readColors(){
    const cs = getComputedStyle(document.documentElement);
    ["sea-a","sea-b","ripple","foam","hull","hull-edge","cockpit","sail","sail-shade","spar","sailor","tt-port","tt-stbd","true","app","label","accent","moto"]
      .forEach(k => colors[k] = cs.getPropertyValue("--" + k).trim());
  }
  readColors();
  try { matchMedia("(prefers-color-scheme: dark)").addEventListener("change", readColors); } catch(e){}
  // ---- consigli corti per la colonna stretta (1.4.91, voce 198, Ale: «stringi i consigli») ----
  /* al massimo due righe a 260 px; nelle lezioni e nelle prove resta la frase intera. collaudo_colonna_stretta.py P6: ogni consiglio lungo del gioco deve avere qui la sua frase corta */
  const CONS_CORTI = {
    "I filetti sono dritti, ma cazzando un po' vai più veloce.": "Cazza un po': vai più veloce.",
    "I filetti sono dritti, ma lascando un po' vai più veloce.": "Lasca un po': vai più veloce.",
    "I filetti sono dritti, ma cazzando un po' la randa vai più veloce.": "Cazza un po' la randa: vai più veloce.",
    "Vento da dietro: la vela è già tutta aperta. In poppa i filetti non servono.": "Vento da dietro: la vela è già tutta aperta.",
    "Stringi troppo il vento: poggia un po' e vai più veloce.": "Stringi troppo: poggia un po' e vai più veloce.",
    "Sei «by the lee»: non cazzare. Per strambare: orza, cazza (boma sotto 45°), poi poggia.": "«By the lee»: non cazzare. Per strambare prima orza.",
    "Vela tutta aperta: puoi andare 15° oltre la poppa. Per strambare: boma sotto 45°, poi poggia.": "Vela tutta aperta. Per strambare: boma sotto 45°, poi poggia.",
    "In poppa lasca tutto: puoi scendere un po' oltre. Per strambare: cazza (boma sotto 45°), poi poggia.": "In poppa lasca tutto. Per strambare: boma sotto 45°, poi poggia.",
    "Hai scuffiato strambando a vela aperta: il boma è passato di colpo. Premi Raddrizza (o A).": "Scuffia: strambata a vela aperta. Premi Raddrizza (o A).",
    "Boma spinto: la barca va all'indietro e la prua gira verso il boma. Al traverso molla Z, centra la barra e cazza.": "Boma spinto. Al traverso molla Z, centra la barra e cazza.",
    "La pala del timone è in stallo: l'acqua non la segue più e la barca frena. Muovi la barra più dolcemente.": "Timone in stallo: muovi la barra più dolcemente.",
    "Sbandi troppo e la vela è già tutta lasca: prova a orzare un poco.": "Sbandi troppo, vela già lasca: orza un poco.",
    "Sbandi troppo e la vela è già tutta lasca: poggia un poco.": "Sbandi troppo, vela già lasca: poggia un poco.",
    "La barca sbanda verso di te: il vento è calato. Cazza un po' o poggia.": "Il vento è calato: cazza un po' o poggia.",
    "All'indietro la barra funziona al contrario: spostala verso il boma, poi centrala e cazza.": "Arretri: barra verso il boma, poi centrala e cazza.",
    "Stai andando all'indietro, ma la prua è fuori dall'angolo morto: centra la barra e cazza.": "Arretri: centra la barra e cazza.",
    "Ora vai avanti piano: barra al centro, cazza e lascia prendere velocità.": "Ora avanzi piano: barra al centro e cazza.",
    "Raffica in arrivo: sfruttala per accelerare. Se sbandi troppo, lasca o orza un poco.": "Raffica in arrivo. Se sbandi troppo, lasca o orza un poco.",
    "Raffica in arrivo: sfruttala per accelerare. Se sbandi troppo, poggia e lasca un poco.": "Raffica in arrivo. Se sbandi troppo, poggia e lasca un poco.",
    "Raffica in arrivo: sfruttala per accelerare. Se poggi troppo rischi la strambata.": "Raffica in arrivo. Se poggi troppo rischi la strambata.",
    "Vento da dietro: vele larghe. Qui i filetti del fiocco non servono.": "Vento da dietro: vele larghe.",
    "Barca sbandata: il prodiere sta lascando il fiocco.": "Barca sbandata: il prodiere lasca il fiocco.",
    "Fiocco: si agita il filetto sopravento. Poggia.": "Fiocco, filetto sopravento: poggia.",
    "Fiocco: si agita il filetto sottovento. Orza.": "Fiocco, filetto sottovento: orza.",
    "Il fiocco va bene. La randa sbatte: cazzala, oppure poggia.": "La randa sbatte: cazzala, oppure poggia.",
    "Il fiocco va bene. Il filetto della randa è sparito dietro la vela: lascala.": "Il filetto della randa è sparito: lascala."
  };
  const consiglioCorto = m => CONS_CORTI[m] || m;
  /* nella colonna stretta si vede il testo corto; quello intero resta in dataset.intero per il registratore e i collaudi */
  function doppio(id, lungo, corto){ const e = $(id); e.textContent = colStretta ? corto : lungo; e.dataset.intero = lungo; }
  function resize(){ const r = canvas.getBoundingClientRect(); dpr = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr); }
  addEventListener("resize", resize);
  const hash = (i, j, k) => { let n = i * 374761393 + j * 668265263 + k * 2147483647; n = (n ^ (n >> 13)) * 1274126177; return ((n ^ (n >> 16)) >>> 0) / 4294967295; };
  let rippleOff = [0, 0], ripplePh = [0, 0], wakeT = 0; // ripplePh: sfasamento del secondo strato dentro le raffiche (1.0.19)
  // ---- vista e telecamera ----
  // tasto vista (Q tenuto), «vista del percorso»: sposta la barca sullo schermo dalla parte opposta all'obiettivo e, se serve, allontana
  // l'inquadratura finché barca e obiettivo stanno sullo schermo con un margine (mai sotto ZMIN). Solo disegno: fisica e tempo non lo leggono.
  // Ipotesi nostre: 60% della mezza larghezza e della mezza altezza, barca fra il 20% e l'80% dello schermo, spostamento in circa 0,25 s,
  // allontanamento in circa 0,4 s (VIEW_ZK), margine VIEW_M px. Al rilascio tutto torna com'era: userZoom non si tocca.
  // Una futura vista tattica con pausa (livello 4) sarebbe una condizione in più in «paused» nel ciclo.
  const VIEW_SHIFT = 0.6, VIEW_K = 12, VIEW_ZK = 7.5, VIEW_M = 50, ZQ_MIN = 0.02; /* ZQ_MIN (1.3.41): zoom minimo con Q in regata, ipotesi nostra */ // VIEW_K, VIEW_ZK: 1/s, al 95% in 0,25 s e in 0,4 s
  let zoomQ = 1; // fattore di zoom del tasto vista (1 = nessun effetto)
  const RIP_Z0 = 0.35, RIP_Z1 = 0.5; // dissolvenza delle increspature fra questi due zoom (ipotesi nostra)
  let viewOff = [0, 0], windX = null, fontsOk = false, rippleCells = 0;
  Promise.all(["600", "700"].map(w => document.fonts.load(w + ' 14px "Barlow Semi Condensed"'))).catch(() => {}).then(() => fontsOk = true);
  const font = (w, px) => `${w} ${px}px "Barlow Semi Condensed", sans-serif`; // caratteri del disegno sul mare
  const viewOn = () => mode === "mission" || mode === "race";
  function view(){
    const rv = rotVista(); if (rv) return rv; // 1.2.22: con la rotta ottimale aperta, tutto il campo di regata (js/rotta.js)
    const ppm = Math.min(W, H) / 48 * camZoom * zoomQ;
    const rot = opt.view === "prua" ? -S.h * D2R : 0;
    return { ppm, rot, cx: W / 2 + viewOff[0], cy: H * (opt.view === "prua" ? 0.6 : 0.5) + viewOff[1] };
  }
  function viewUpdate(dt){
    const v = { ...view(), cx: W / 2, cy: H * (opt.view === "prua" ? 0.6 : 0.5) }, g = viewOn() && keys.has("q") ? goal() : null;
    let tx = 0, ty = 0, tz = 1;
    /* 1.3.41 (voce 76, A2, docs/PROPOSTA-CAMPO-PRIMA-DEL-VIA.md; Lucio, 21-22 nov: «vedere tutto il campo, come nella realtà»): in regata (non negli esercizi) Q tenuto
       inquadra linea di partenza, boe e tutte le barche, prima e dopo il via, fino allo zoom ZQ_MIN. Nelle prove Q resta verso l'obiettivo. Solo disegno */
    if (g && mode === "race" && R && !R.es){
      const P = [[R.pin.x, R.pin.y], [R.cb.x, R.cb.y], ...R.marks.map(m => [m.x, m.y]), ...R.boats.map(b => [b.S.x, b.S.y])].map(([x, y]) => { const [sx, sy] = toScreen(v, x, y); return [(sx - v.cx) / zoomQ, (sy - v.cy) / zoomQ]; });
      const xs = P.map(p => p[0]), ys = P.map(p => p[1]), x0 = Math.min(0, ...xs), x1 = Math.max(0, ...xs), y0 = Math.min(0, ...ys), y1 = Math.max(0, ...ys);
      tz = clamp(Math.min(1, (W - 2 * VIEW_M) / Math.max(1, x1 - x0), (H - 2 * VIEW_M) / Math.max(1, y1 - y0)), ZQ_MIN / camZoom, 1);
      tx = W / 2 - tz * (x0 + x1) / 2 - v.cx; ty = H / 2 - tz * (y0 + y1) / 2 - v.cy;
    }
    else if (g){
      const [gx, gy] = toScreen(v, g.x, g.y), dx = (gx - v.cx) / zoomQ, dy = (gy - v.cy) / zoomQ, d = Math.hypot(dx, dy); // dx, dy: senza l'effetto del tasto
      if (d > 1){
        const bx = clamp(v.cx - dx / d * VIEW_SHIFT * W / 2, 0.2 * W, 0.8 * W), by = clamp(v.cy - dy / d * VIEW_SHIFT * H / 2, 0.2 * H, 0.8 * H);
        tx = bx - v.cx; ty = by - v.cy;
        // fattore che porta l'obiettivo dentro lo schermo, a VIEW_M px dal bordo, con la barca nella posizione spostata
        const lim = (b, q, size) => q > 0 ? (size - VIEW_M - b) / q : q < 0 ? (b - VIEW_M) / -q : Infinity;
        tz = clamp(Math.min(1, lim(bx, dx, W), lim(by, dy, H)), ZMIN / camZoom, 1);
      }
    }
    const a = 1 - Math.exp(-VIEW_K * dt);
    viewOff[0] += (tx - viewOff[0]) * a; viewOff[1] += (ty - viewOff[1]) * a;
    zoomQ += (tz - zoomQ) * (1 - Math.exp(-VIEW_ZK * dt));
  }
  function toScreen(v, x, y){
    const dx = (x - S.x) * v.ppm, dy = (y - S.y) * v.ppm, c = Math.cos(v.rot), s = Math.sin(v.rot);
    return [v.cx + dx * c - dy * s, v.cy + dx * s + dy * c];
  }
  function localToWorld(lx, ly){ const h = S.h * D2R, c = Math.cos(h), s = Math.sin(h); return [S.x + lx * c - ly * s, S.y + lx * s + ly * c]; }

  // ---- quadro principale ----
  const cerchioOn = () => !!S.cerchio && (mode === "lesson" ? !stepDone : mode === "race" && !!R && !!R.es && R.t < 0); // 1.3.58: il cerchio di «Stare fermi»
  function draw(dt){
    const st = curStep();
    camZoom += ((st && st.zoom ? st.zoom : 1) * userZoom - camZoom) * Math.min(1, dt * 3);
    viewUpdate(dt);
    const v = view();
    const sh = S.shake > 0 ? S.shake * 14 : 0;
    ctx.setTransform(dpr, 0, 0, dpr, (Math.random() - 0.5) * sh * dpr, (Math.random() - 0.5) * sh * dpr);
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, colors["sea-a"]); g.addColorStop(1, colors["sea-b"]);
    ctx.fillStyle = g; ctx.fillRect(-20, -20, W + 40, H + 40);

    ctx.save();
    ctx.translate(v.cx, v.cy); ctx.rotate(v.rot); ctx.scale(v.ppm, v.ppm); ctx.translate(-S.x, -S.y);
    // increspature
    const to = (env.twd + 180) * D2R, wx = Math.sin(to), wy = -Math.cos(to);
    rippleOff[0] += wx * env.tws * 0.35 * dt; rippleOff[1] += wy * env.tws * 0.35 * dt;
    // 1.0.19 (docs/archivio/PROPOSTA-INCRESPATURE.md): dentro le chiazze un secondo strato di trattini, più fitti e con uno scorrimento proprio,
    // quello del vento della raffica più forte in acqua. Lo sfasamento sta dentro una cella, così i trattini restano sullo schermo.
    const GS = (rivRaffiche() || {}).gs || gusts; /* 1.4.3 (oss. 160): in moviola le chiazze dell'istante rivisto (js/rotta.js), non quelle della fine della regata */
    let kMax = 0; for (const gg of GS) kMax = Math.max(kMax, gg.k * gg.life);
    ripplePh[0] = (ripplePh[0] + wx * env.tws * kMax * 0.35 * dt) % 7; ripplePh[1] = (ripplePh[1] + wy * env.tws * kMax * 0.35 * dt) % 7;
    // attorno al centro dello schermo (non alla barca): con la barca spostata (prua in alto, tasto vista) le celle restano le stesse
    const cell = 7, R = Math.hypot(W, H) / v.ppm / 2 + cell, sdx = W / 2 - v.cx, sdy = H / 2 - v.cy, vc = Math.cos(v.rot), vs = Math.sin(v.rot);
    const mx = S.x + (sdx * vc + sdy * vs) / v.ppm, my = S.y + (-sdx * vs + sdy * vc) / v.ppm;
    const GSv = GS.filter(g => Math.hypot(g.x - mx, g.y - my) < R + g.r * 1.4); /* 1.4.12 (voce 165): con le raffiche su tutto il campo solo quelle vicine allo schermo; le altre non toccano nessuna cella, il disegno e' lo stesso */
    // sotto zoom 0,5 le increspature sfumano e sotto 0,35 non si disegnano (a zoom lontano sono migliaia di tratti illeggibili e rallentano)
    const ez = camZoom * zoomQ, ripA = clamp((ez - RIP_Z0) / (RIP_Z1 - RIP_Z0), 0, 1);
    ctx.strokeStyle = colors.ripple; ctx.lineCap = "round"; ctx.lineWidth = Math.max(0.04, 1.1 / v.ppm); ctx.globalAlpha = ripA;
    const x0 = Math.floor((mx - R - rippleOff[0]) / cell), x1 = Math.ceil((mx + R - rippleOff[0]) / cell);
    const y0 = Math.floor((my - R - rippleOff[1]) / cell), y1 = Math.ceil((my + R - rippleOff[1]) / cell);
    rippleCells = ripA > 0 ? (x1 - x0) * (y1 - y0) : 0;
    const px = -wy, py = wx, len = 0.35 + env.tws * 0.07;
    if (ripA > 0 && (x1 - x0) * (y1 - y0) < 2500){
      // tratti per cella da 4 a 1 allontanando (in proporzione all'area): sullo schermo la densità resta simile, e il costo non cresce
      const nk = clamp(Math.round(4 * ez * ez), 1, 4);
      for (let i = x0; i <= x1; i++) for (let j = y0; j <= y1; j++) for (let k = 0; k < nk; k++){
        const rx = (i + hash(i, j, k)) * cell + rippleOff[0], ry = (j + hash(j, i, k + 7)) * cell + rippleOff[1];
        let l = len * (0.5 + hash(i, k, j));
        const gk = GSv.length ? gustAt(rx, ry, GSv) : 0;
        if (gk < -0.03) l *= Math.max(0.35, 1 + gk * 4); /* 1.4.2 (voce 137, F150): nel calo l'acqua e' piu' liscia, trattini piu' corti */
        if (gk > 0.04){
          l *= 1 + gk * 2;
          ctx.strokeStyle = `rgba(0,14,28,${Math.min(0.6, gk * 1.8).toFixed(3)})`;
          ctx.beginPath(); ctx.moveTo(rx - px * l + 0.6, ry - py * l + 0.4);
          ctx.quadraticCurveTo(rx + wx * l * 0.25 + 0.6, ry + wy * l * 0.25 + 0.4, rx + px * l + 0.6, ry + py * l + 0.4); ctx.stroke();
          ctx.strokeStyle = colors.ripple;
          // secondo strato: fino al doppio dei trattini nel cuore, sfumati a zero sul bordo della chiazza.
          // La forza si scala su 0,4, che è il massimo delle raffiche del gioco: con gk puro si aggiungeva un trattino solo, invisibile.
          const f = Math.min(1, gk / 0.4), extra = Math.round(nk * f);
          if (extra > 0){
            ctx.globalAlpha = ripA * f;
            for (let e = 0; e < extra; e++){
              const ex = (i + hash(i, j, k + 13 + e)) * cell + rippleOff[0] + ripplePh[0];
              const ey = (j + hash(j, i, k + 19 + e)) * cell + rippleOff[1] + ripplePh[1];
              const el = l * (0.5 + hash(i, k + e, j));
              ctx.beginPath(); ctx.moveTo(ex - px * el, ey - py * el);
              ctx.quadraticCurveTo(ex + wx * el * 0.25, ey + wy * el * 0.25, ex + px * el, ey + py * el); ctx.stroke();
            }
            ctx.globalAlpha = ripA;
          }
        }
        ctx.beginPath(); ctx.moveTo(rx - px * l, ry - py * l);
        ctx.quadraticCurveTo(rx + wx * l * 0.25, ry + wy * l * 0.25, rx + px * l, ry + py * l); ctx.stroke();
      }
    }
    ctx.globalAlpha = 1;
    // raffiche: chiazze scure a gradiente, disegnate sempre (non dipendono dalle increspature)
    for (const gg of GSv){
      ctx.save(); ctx.translate(gg.x, gg.y); ctx.rotate(to); ctx.scale(1, 1.4);
      const rg = ctx.createRadialGradient(0, 0, 0, 0, 0, gg.r);
      if (gg.k < 0){ const c = Math.min(0.3, 0.3 * gg.life * Math.min(1, -gg.k / 0.15)); /* 1.4.2 (voce 137, F150): il calo e' una chiazza piu' chiara */
        rg.addColorStop(0, `rgba(225,240,250,${c.toFixed(3)})`); rg.addColorStop(0.65, `rgba(225,240,250,${(c * 0.6).toFixed(3)})`); rg.addColorStop(1, "rgba(225,240,250,0)");
        ctx.fillStyle = rg; ctx.beginPath(); ctx.arc(0, 0, gg.r, 0, Math.PI * 2); ctx.fill(); ctx.restore(); continue; }
      const a = Math.min(0.6, 0.55 * gg.life * Math.min(1.2, gg.k / 0.3));
      rg.addColorStop(0, `rgba(0,16,32,${Math.max(0, a).toFixed(3)})`); rg.addColorStop(0.65, `rgba(0,16,32,${Math.max(0, a * 0.6).toFixed(3)})`); rg.addColorStop(1, "rgba(0,16,32,0)");
      ctx.fillStyle = rg; ctx.beginPath(); ctx.arc(0, 0, gg.r, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
    }
    drawWakeOf(wake, S.u, 8, 0.8); // scia
    // traccia (per le prove e il bordeggio)
    // boe
    const marks = (mode === "lesson" ? (S.lessonMark ? [S.lessonMark] : []) : curMarks);
    marks.forEach((m, i) => {
      const done = mode === "mission" ? i < S.markIdx : (mode === "lesson" && S.markReached);
      const active = mode === "mission" ? i === S.markIdx : !done;
      if (m.fin){ // linea d'arrivo: scacchi fra due boe piccole
        const ex = -m.ny * FIN_HALF, ey = m.nx * FIN_HALF;
        drawChecker({ x: m.x - ex, y: m.y - ey }, { x: m.x + ex, y: m.y + ey }, v.ppm, active ? 1 : 0.5);
        ctx.fillStyle = "#F28C1B"; for (const k of [-1, 1]){ ctx.beginPath(); ctx.arc(m.x + k * ex, m.y + k * ey, Math.max(0.7, 3 / v.ppm), 0, Math.PI * 2); ctx.fill(); }
        return;
      }
      ctx.fillStyle = done ? "#8FA3AF" : "#F28C1B"; ctx.beginPath(); ctx.arc(m.x, m.y, Math.max(0.7, 3 / v.ppm), 0, Math.PI * 2); ctx.fill(); // almeno 3 px di raggio
      if (active && m.round) drawRoundArrow(m, 7, "rgba(255,226,122,.9)");
      else if (active && mode !== "free"){ ctx.strokeStyle = "rgba(255,226,122,.8)"; ctx.lineWidth = 0.15; ctx.setLineDash([0.8, 0.8]); ctx.beginPath(); ctx.arc(m.x, m.y, 12, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]); }
      ctx.strokeStyle = "rgba(255,255,255,.5)"; ctx.lineWidth = 0.08; ctx.beginPath(); ctx.arc(m.x, m.y, 1 + 0.15 * Math.sin(simTime * 2), 0, Math.PI * 2); ctx.stroke();
    });
    if (cerchioOn()){ ctx.strokeStyle = "rgba(255,226,122,.9)"; ctx.lineWidth = Math.max(0.15, 1.5 / v.ppm); ctx.setLineDash([0.8, 0.8]); ctx.beginPath(); ctx.arc(S.cerchio.x, S.cerchio.y, S.cerchio.r, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]); }
    if (mode === "race"){ drawRaceWorld(v); rotDisegna(v); layDisegna(v); } // 1.2.23: le layline in acqua (js/rotta.js) // 1.2.22: la rotta ottimale, solo a moviola aperta da «Rotta ottimale»
    drawGhost();
    if (mode === "lesson" && st) scenaBarche(st).forEach(b => drawOther(b.S, { alpha: 17, awa: -b.S.boomSide * 40 }, 0, 1)); // 1.1.9: barche di scena (lezioni D), ferme o in movimento (1.2.0)
    drawBoat();
    drawTurnHint();
    ctx.restore();
    if (4.2 * v.ppm < 14) boatMarker(v); // barca sotto 14 px: triangolo orientato come la prua, attorno alla barca

    // sopra il mondo, in coordinate schermo
    ctx.font = font(600, 13); ctx.fillStyle = "rgba(255,255,255,.9)"; ctx.textAlign = "left"; ctx.textBaseline = "alphabetic";
    marks.forEach((m, i) => { if (m.fin) return; const [sx, sy] = toScreen(v, m.x, m.y); ctx.fillText(m.label + (m.round && mode === "mission" && i === S.markIdx ? " · lasciala a sinistra" : ""), sx + 10, sy - 8); });
    if (mode === "race") rotEtichette(v); // 1.2.32: i minuti dei fili della rotta ottimale
    const act = mode === "race" ? null : goal(); // in regata la freccia la disegna drawRaceScreen, sopra l'orologio
    if (act) offscreenArrow(v, act);
    const fm = marks.find(m => m.fin);
    if (fm) linePill(v, { x: fm.x + fm.ny * FIN_HALF, y: fm.y - fm.nx * FIN_HALF }, { x: fm.x - fm.ny * FIN_HALF, y: fm.y + fm.nx * FIN_HALF }, fm.label, act === fm ? fm : null, 0, 0);
    if (st && st.rose) drawRose(v, st.maneuvers, st.target);
    if (opt.arrows && (!st || st.arrows || st.hud >= 2 || (!st.pause && st.hud))) drawWindArrows(v, mode === "lesson" && lessonIdx < 3); // il vento apparente si spiega nella lezione 4
    if (st && st.labels) drawLabels(v, st.labels);
    if (mode === "lesson" && st && (st.scena || S.scenaMob)) drawScenaScritte(v, st);
    drawCompass(v);
    drawWindBox(v);
    drawScarso();
    const heelG = !st || st.hud >= 3;
    if (heelG) drawHeelGauge();
    // rosa dell'angolo morto (0.16): dove c'è lo sbandamento e nei passi pratici delle lezioni, tranne quando c'è già la rosa grande
    if (opt.dead && !(st && (st.pause || st.rose || !st.hud))) drawDeadRose(heelG ? 196 : 84);
    if (mode === "race") drawRaceScreen(v);
    drawHelmLegend();
    if (S.toast && !(rot.on && riv.on)) drawToast(); // 1.2.41: nella rotta ottimale niente «Arrivato!» sopra la mappa (Ale, 15 nov 2026)
  }

  // ---- frecce fuori schermo, linee e scritte ----
  // posizione e angolo della freccia fuori schermo verso m; null se m è sullo schermo
  function arrowAt(v, m){
    const [sx, sy] = toScreen(v, m.x, m.y), pad = 30;
    if (sx > 0 && sx < W && sy > 0 && sy < H) return null;
    const ang = Math.atan2(sy - H / 2, sx - W / 2);
    const t = Math.min((W / 2 - pad) / Math.abs(Math.cos(ang) || 1e-6), (H / 2 - pad) / Math.abs(Math.sin(ang) || 1e-6));
    let ax = W / 2 + Math.cos(ang) * t, ay = H / 2 + Math.sin(ang) * t;
    if (mode === "race" && ay < 80 && Math.abs(ax - W / 2) < 170) ay = 80; // non coprire l'orologio della regata
    return [ax, ay, ang];
  }
  /* 1.3.36 (voce 72, docs/PROPOSTA-FRECCIA-OBIETTIVO.md): freccia da 34 px con contorno scuro, nome dell'obiettivo (solo in regata) e pulsazione oltre 150 m; costanti: ipotesi nostre */
  const FR_LUN = 34, FR_LAR = 28, FR_CONTORNO = 2, FR_LONTANO = 150, FR_PULSA = 0.15, FR_HZ = 1.2;
  let frUltima = null;
  function frNome(){
    if (mode !== "race" || !R) return "";
    const g = goal(); if (!g) return "";
    return g.kind === "line" ? "Linea" : g.kind === "finish" ? "Arrivo" : R.tri ? "Boa " + R.boats[0].leg : R.canc && R.boats[0].leg === 3 ? "Cancello" : R.dis && (R.boats[0].leg === 2 || R.boats[0].leg === 5) ? "Disimpegno" : "Boa"; /* voce 176 B */
  }
  function frScala(dist, t){ return dist > FR_LONTANO ? 1 + FR_PULSA * (0.5 + 0.5 * Math.sin(2 * Math.PI * FR_HZ * t)) : 1; }
  function offscreenArrow(v, m){
    frUltima = null;
    const a = arrowAt(v, m); if (!a) return;
    const dist = Math.hypot(m.x - S.x, m.y - S.y), nome = frNome(), k = frScala(dist, Date.now() / 1000);
    const dx = -Math.cos(a[2]), dy = -Math.sin(a[2]), txt = Math.round(dist / 5) * 5 + " m";
    /* il testo sta verso l'interno dello schermo; se la freccia cade su un riquadro (bandiere, penalità, Coach) scende sotto di lui */
    const R_ = mode === "race" && R ? [R.rqRect, R.rqRect2, R.crRect].filter(Boolean) : [];
    const box = () => { const tx = a[0] + dx * 44, ty = a[1] + dy * 30, x0 = Math.min(a[0] - 24, tx - 40), x1 = Math.max(a[0] + 24, tx + 40), y0 = Math.min(a[1] - 24, ty - 20), y1 = Math.max(a[1] + 24, ty + 20); return [x0, y0, x1, y1]; };
    for (let i = 0; i < 6; i++){ const bx = box(), r = R_.find(q => bx[0] < q[0] + q[2] && bx[2] > q[0] && bx[1] < q[1] + q[3] && bx[3] > q[1]); if (!r) break; a[1] = Math.min(H - 30, r[1] + r[3] + 34); }
    ctx.save(); ctx.translate(a[0], a[1]); ctx.rotate(a[2]); ctx.scale(k, k);
    ctx.beginPath(); ctx.moveTo(FR_LUN * 0.6, 0); ctx.lineTo(-FR_LUN * 0.4, -FR_LAR / 2); ctx.lineTo(-FR_LUN * 0.4, FR_LAR / 2); ctx.closePath();
    ctx.lineJoin = "round"; ctx.lineWidth = FR_CONTORNO * 2; ctx.strokeStyle = "rgba(10,24,36,.85)"; ctx.stroke(); ctx.fillStyle = "#F28C1B"; ctx.fill(); ctx.restore();
    frUltima = { x: a[0], y: a[1], ang: a[2], lun: FR_LUN * k, lar: FR_LAR * k, contorno: FR_CONTORNO, nome, dist, scala: k, txt };
    if (!fontsOk) return;
    /* nome e distanza dalla barca (ai 5 m) verso l'interno dello schermo rispetto alla freccia */
    ctx.save(); ctx.font = font(700, 13); ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round"; ctx.lineWidth = 3; ctx.strokeStyle = "rgba(10,24,36,.85)";
    const tx = a[0] + dx * 44, ty = a[1] + dy * 30, riga = (t, y) => { ctx.strokeText(t, tx, y); ctx.fillStyle = "rgba(255,255,255,.95)"; ctx.fillText(t, tx, y); };
    if (nome){ riga(nome, ty - 8); riga(txt, ty + 8); } else riga(txt, ty);
    ctx.restore();
  }
  function boatMarker(v){
    const [x, y] = toScreen(v, S.x, S.y);
    ctx.save(); ctx.translate(x, y); ctx.rotate(S.h * D2R + v.rot);
    ctx.strokeStyle = "rgba(255,255,255,.9)"; ctx.lineWidth = 1.5; ctx.lineJoin = "round";
    ctx.beginPath(); ctx.moveTo(0, -13); ctx.lineTo(8, 9); ctx.lineTo(-8, 9); ctx.closePath(); ctx.stroke(); ctx.restore();
  }
  // linea a scacchi bianchi e neri fra a e b (coordinate del mondo): due file di quadretti di 3 px sullo schermo a ogni zoom
  function drawChecker(a, b, ppm, alpha){
    const q = 3 / ppm, L = Math.hypot(b.x - a.x, b.y - a.y) || 1, nx = -(b.y - a.y) / L * q / 2, ny = (b.x - a.x) / L * q / 2;
    ctx.save(); ctx.globalAlpha = alpha; ctx.lineCap = "butt";
    ctx.strokeStyle = "#16191C"; ctx.lineWidth = 2 * q; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
    ctx.strokeStyle = "#fff"; ctx.lineWidth = q; ctx.setLineDash([q, q]);
    for (const s of [1, -1]){ ctx.lineDashOffset = s > 0 ? 0 : q; ctx.beginPath(); ctx.moveTo(a.x + nx * s, a.y + ny * s); ctx.lineTo(b.x + nx * s, b.y + ny * s); ctx.stroke(); }
    ctx.restore();
  }
  // scritta di una linea («Arrivo», «Linea di partenza»): pillola a misura fissa sullo schermo accanto a una delle due boe
  // (quella verso cui punta la freccia fuori schermo, se punta alla linea, altrimenti la più vicina alla barca), mai sopra la barca o le boe.
  // aim: punto a cui punta la freccia, o null; padA, padB: ingombro in metri oltre la boa (0,8 m) attorno alle due estremità (la barca giuria)
  function linePill(v, A, B, text, aim, padA, padB){
    if (!fontsOk) return; // misure e disegno solo con i caratteri caricati
    const pa = toScreen(v, A.x, A.y), pb = toScreen(v, B.x, B.y), ar = aim && arrowAt(v, aim), ref = ar || [v.cx, v.cy];
    const useA = Math.hypot(pa[0] - ref[0], pa[1] - ref[1]) <= Math.hypot(pb[0] - ref[0], pb[1] - ref[1]);
    const [p, o] = useA ? [pa, pb] : [pb, pa], gap = 10 + (0.8 + (useA ? padA : padB)) * v.ppm, flag = text === "Arrivo";
    ctx.save(); ctx.font = font(700, 14); ctx.textAlign = "left"; ctx.textBaseline = "middle";
    const h = 24, w = ctx.measureText(text).width + (flag ? 38 : 22);
    const dl = Math.hypot(p[0] - o[0], p[1] - o[1]), ux = dl > 1 ? (p[0] - o[0]) / dl : 1, uy = dl > 1 ? (p[1] - o[1]) / dl : 0;
    const onS = p[0] >= 0 && p[0] <= W && p[1] >= 0 && p[1] <= H; // boa sullo schermo: la pillola resta dentro lo schermo
    const at = (dx, dy) => { const e = gap + Math.abs(dx) * w / 2 + Math.abs(dy) * h / 2, x = p[0] + dx * e - w / 2, y = p[1] + dy * e - h / 2;
      return onS ? [clamp(x, 4, W - w - 4), clamp(y, 4, H - h - 4)] : [x, y]; };
    const hits = (x, y, cx, cy, r) => Math.hypot(clamp(cx, x, x + w) - cx, clamp(cy, y, y + h) - cy) < r;
    const rb = Math.max(26, 3.5 * v.ppm), cand = [at(ux, uy), at(-uy, ux), at(uy, -ux)];
    const free = ([x, y]) => !hits(x, y, v.cx, v.cy, rb) && !hits(x, y, p[0], p[1], 4 + (0.8 + (useA ? padA : padB)) * v.ppm) && !hits(x, y, o[0], o[1], 8 + (0.8 + (useA ? padB : padA)) * v.ppm);
    const seen = ([x, y]) => x >= 0 && y >= 0 && x + w <= W && y + h <= H; // prima le posizioni tutte sullo schermo
    const [x, y] = cand.find(c => free(c) && seen(c)) || cand.find(free) || cand[0];
    ctx.fillStyle = "rgba(10,24,36,.72)"; ctx.beginPath(); ctx.roundRect(x, y, w, h, h / 2); ctx.fill();
    let tx = x + 11;
    if (flag){ // bandierina a scacchi: asta e 3 x 2 quadretti
      ctx.fillStyle = "#fff"; ctx.fillRect(tx, y + 5, 1.5, 14); ctx.fillRect(tx + 1.5, y + 5, 10.5, 7);
      ctx.fillStyle = "#16191C"; for (const [c, r] of [[1, 0], [0, 1], [2, 1]]) ctx.fillRect(tx + 1.5 + c * 3.5, y + 5 + r * 3.5, 3.5, 3.5);
      tx += 17;
    }
    ctx.fillStyle = "#fff"; ctx.fillText(text, tx, y + h / 2 + 0.5); ctx.restore();
  }

  function drawToast(){
    const a = Math.min(1, S.toast.t / 0.4);
    if (S.toast.grande){ /* 1.5.15 (voce 233): «VIRO!» e «ABBATTO!» da leggere con la coda dell'occhio, sopra la barca */
      ctx.save(); ctx.globalAlpha = a; ctx.font = font(700, 64); ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineWidth = 8; ctx.lineJoin = "round"; ctx.strokeStyle = "rgba(10,24,36,.8)"; ctx.fillStyle = "#fff";
      ctx.strokeText(S.toast.text, W / 2, H * 0.28); ctx.fillText(S.toast.text, W / 2, H * 0.28); ctx.restore(); return; }
    ctx.save(); ctx.globalAlpha = a; ctx.font = font(700, 20); ctx.textAlign = "center"; ctx.textBaseline = "middle";
    const w = ctx.measureText(S.toast.text).width + 28;
    const ty = mode === "race" ? 100 : 58;
    ctx.fillStyle = "rgba(10,24,36,.75)"; ctx.fillRect(W / 2 - w / 2, ty, w, 36);
    ctx.fillStyle = "#fff"; ctx.fillText(S.toast.text, W / 2, ty + 19); ctx.restore();
  }

  // ---- rosa delle andature ed etichette ----
  // cerchio delle andature, in coordinate schermo attorno alla barca
  function drawRose(v, showManeuvers, target){
    const [cx, cy] = toScreen(v, S.x, S.y), R = Math.min(W, H) * 0.3, r0 = R * 0.72, rotDeg = v.rot / D2R;
    const toCanvas = bearing => (bearing + rotDeg - 90) * D2R;
    const sectors = [[0,40],[40,55],[55,75],[75,105],[105,135],[135,165],[165,180]];
    const twaS = norm180(local.twd - S.h), twa = Math.abs(twaS);
    const curIdx = ANDATURE.findIndex(a => twa < a[0]), curSide = twaS >= 0 ? -1 : 1; // lato del settore in cui si trova la prua
    ctx.save();
    for (const side of [1, -1]){
      sectors.forEach(([a1, a2], k) => {
        const b1 = env.twd + side * a1, b2 = env.twd + side * a2;
        const s1 = Math.min(toCanvas(b1), toCanvas(b2)), s2 = Math.max(toCanvas(b1), toCanvas(b2));
        ctx.beginPath(); ctx.arc(cx, cy, R, s1, s2); ctx.arc(cx, cy, r0, s2, s1, true); ctx.closePath();
        const isCur = k === curIdx && (side === curSide || k === 0 || k === 6);
        ctx.globalAlpha = isCur ? 0.5 : (k === 0 ? 0.3 : (k % 2 ? 0.12 : 0.2));
        ctx.fillStyle = isCur ? colors.label : (k === 0 ? "#E0553A" : "#FFFFFF"); ctx.fill();
        ctx.globalAlpha = 0.35; ctx.strokeStyle = "#fff"; ctx.lineWidth = 1; ctx.stroke();
        if (target && target.includes(k) && (side === curSide || k === 0 || k === 6)){ ctx.globalAlpha = 1; ctx.strokeStyle = "#fff"; ctx.lineWidth = 2; ctx.setLineDash([5, 4]); ctx.stroke(); ctx.setLineDash([]); }
      });
    }
    ctx.globalAlpha = 1;
    ctx.font = font(600, Math.round(clamp(R * 0.075, 12, 16))); ctx.textBaseline = "middle";
    const put = (bearing, text, cur) => {
      const a = toCanvas(bearing), x = cx + Math.cos(a) * (R + 8), y = cy + Math.sin(a) * (R + 8);
      ctx.textAlign = Math.cos(a) > 0.2 ? "left" : Math.cos(a) < -0.2 ? "right" : "center";
      const yy = y + (ctx.textAlign === "center" ? (Math.sin(a) > 0 ? 10 : -10) : 0);
      ctx.fillStyle = "rgba(0,0,0,.35)"; ctx.fillText(text, x + 1, yy + 1);
      ctx.fillStyle = cur ? colors.label : "#fff"; ctx.fillText(text, x, yy);
    };
    put(env.twd, "Angolo morto", curIdx === 0);
    put(env.twd + 180, "Poppa", curIdx === 6);
    ANDATURE.slice(1, 6).forEach((an, j) => { const [a1, a2] = sectors[j + 1]; put(env.twd + curSide * (a1 + a2) / 2, an[1], curIdx === j + 1); });
    const hA = toCanvas(S.h);
    ctx.strokeStyle = "#fff"; ctx.lineWidth = 1.5; ctx.setLineDash([5, 4]);
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(hA) * R, cy + Math.sin(hA) * R); ctx.stroke(); ctx.setLineDash([]);
    if (showManeuvers){
      const rm = (R + r0) / 2;
      const arc = (b1, b2, label) => {
        const a1 = toCanvas(b1), a2 = toCanvas(b2);
        ctx.strokeStyle = colors.label; ctx.fillStyle = colors.label; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(cx, cy, rm, a1, a2); ctx.stroke();
        for (const [a, dir] of [[a1, -1], [a2, 1]]){
          const x = cx + Math.cos(a) * rm, y = cy + Math.sin(a) * rm, tx = -Math.sin(a) * dir, ty = Math.cos(a) * dir;
          ctx.beginPath(); ctx.moveTo(x + tx * 10, y + ty * 10); ctx.lineTo(x - ty * 7, y + tx * 7); ctx.lineTo(x + ty * 7, y - tx * 7); ctx.closePath(); ctx.fill();
        }
        const am = toCanvas((b1 + b2) / 2);
        ctx.textAlign = "center"; ctx.font = font(700, 15);
        ctx.fillText(label, cx + Math.cos(am) * (r0 - 16), cy + Math.sin(am) * (r0 - 16));
      };
      arc(env.twd - 30, env.twd + 30, "virata");
      arc(env.twd + 150, env.twd + 210, "strambata");
    }
    ctx.restore();
  }

  // etichette delle parti della barca
  function drawLabels(v, names){
    if (!geo) return;
    const L = (lx, ly) => toScreen(v, ...localToWorld(lx, ly));
    const to = (env.twd + 180) * D2R;
    const P = {
      prua: L(0, -2.1), poppa: L(0, 2.1), dritta: L(0.62, 0.5), sinistra: L(-0.62, 0.5), albero: L(0, geo.mastY),
      boma: L(geo.ex * 0.75, geo.mastY + (geo.ey - geo.mastY) * 0.75), randa: L(geo.rx, geo.ry),
      timone: L(-Math.sin(geo.tau) * 0.45, 2.05 + Math.cos(geo.tau) * 0.45), barra: L(Math.sin(geo.tau) * 0.6, 2.05 - Math.cos(geo.tau) * 0.6),
      deriva: L(0, 0.28), filetti: L(geo.qx, geo.qy),
      sopravento: toScreen(v, S.x - Math.sin(to) * 2.2, S.y + Math.cos(to) * 2.2), sottovento: toScreen(v, S.x + Math.sin(to) * 2.2, S.y - Math.cos(to) * 2.2)
    };
    const [bx, by] = toScreen(v, S.x, S.y);
    const used = [];
    ctx.save(); ctx.font = font(700, 16); ctx.textBaseline = "middle";
    for (const n of names){
      const [x, y] = P[n];
      let a = Math.atan2(y - by, x - bx);
      if (Math.hypot(x - bx, y - by) < 6) a = -Math.PI * 0.75;
      if (n === "barra") a += 0.6; if (n === "timone") a -= 0.6; if (n === "deriva") a = Math.atan2(y - by, x - bx) + Math.PI / 2;
      if (n === "randa") a += 0.5;
      if (n === "sottovento") a -= 0.5; // 1.2.13: più in alto, per non toccare la scritta «boma» (lezione 1, passo 6)
      let d = 58;
      let ex = x + Math.cos(a) * d, ey = y + Math.sin(a) * d;
      for (const u of used) if (Math.hypot(ex - u[0], ey - u[1]) < 28){ d += 30; ex = x + Math.cos(a) * d; ey = y + Math.sin(a) * d; }
      used.push([ex, ey]);
      ctx.strokeStyle = colors.label; ctx.fillStyle = colors.label; ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(ex, ey); ctx.stroke();
      ctx.beginPath(); ctx.arc(x, y, 5, 0, Math.PI * 2); ctx.stroke();
      ctx.textAlign = Math.cos(a) > 0.3 ? "left" : Math.cos(a) < -0.3 ? "right" : "center";
      const tx = ex + (ctx.textAlign === "left" ? 6 : ctx.textAlign === "right" ? -6 : 0), ty = ey + (ctx.textAlign === "center" ? (Math.sin(a) > 0 ? 12 : -12) : 0);
      const w = ctx.measureText(n).width, bxx = ctx.textAlign === "left" ? tx : ctx.textAlign === "right" ? tx - w : tx - w / 2;
      ctx.fillStyle = "rgba(10,24,36,.75)"; ctx.fillRect(bxx - 5, ty - 12, w + 10, 24);
      ctx.fillStyle = colors.label; ctx.fillText(n, tx, ty);
    }
    ctx.restore();
  }

  // ---- barca ----
  // 1.0.23 (docs/archivio/PROPOSTA-MOTO-SUL-MARE.md): onda corta che scorre sottovento, SOLO DISEGNO (il motore non la vede). La barca prende la
  // pendenza dell'onda dove si trova: di prua beccheggia, di lato rolla; andando contro le onde la fase corre più in fretta (Doppler da solo).
  // ponytail: periodo e ampiezze sono ipotesi nostre senza fonte («carino da vedere, non perfetto», Ale); una misura da video le sostituirebbe
  const WAVE_DEG = 5, CARENA = "#B9C4CB"; // rollio disegnato con 15 nodi (il beccheggio è il 70%), colore della carena
  function waveTilt(x, y, h, u){
    const kn = env.tws * KN, T = clamp(1.5 + kn * 0.05, 1.5, 2.5);
    const amp = WAVE_DEG * Math.min(1.2, kn / 15) * (1 + Math.max(0, 1 - Math.abs(u) / 1.5)); // ferma balla fino al doppio: navigando la deriva e la vela piena la tengono (Ale, «da ferma si muove di più»)
    let roll = 0, pitch = 0, heave = 0;
    for (const [da, kl, ka] of [[0, 1, 1], [30, 0.6, 0.5]]){ // onda principale e una più corta di lato, perché il moto non sia regolare
      const Tk = T * Math.sqrt(kl), k = 2 * Math.PI / (9.81 * Tk * Tk / (2 * Math.PI)), w = 2 * Math.PI / Tk; // λ = gT²/2π, acqua profonda
      const d = (env.twd + 180 + da) * D2R, dx = Math.sin(d), dy = -Math.cos(d); // verso dove va l'onda: sottovento
      const ph = k * (x * dx + y * dy) - w * simTime, s = Math.cos(ph) * amp * ka;
      const rel = d - h * D2R; // onda rispetto alla prua
      pitch += s * 0.7 * Math.cos(rel); roll += s * Math.sin(rel); heave += Math.sin(ph) * ka;
    }
    return { roll, pitch, amp, heave: heave * 0.012 * Math.min(1, kn / 10) };
  }
  // 1.1.9 (lezioni D, regolamento): barche ferme accanto a quella della lezione, per le pagine di teoria. b.x, b.y in metri dalla barca, b.h prua, b.col colore dello scafo,
  // b.label scritta; st.me è la scritta sulla barca della lezione. Vento da nord nelle lezioni: il boma sta dal lato opposto a quello da cui arriva il vento.
  function scenaBarche(st){
    const tutte = [...(st.scena || []).map(b => ({ ...b, x: S.x + b.x, y: S.y + b.y })), ...(S.scenaMob || [])];
    return tutte.map(b => { const twa = norm180(env.twd - b.h), side = twa >= 0 ? -1 : 1;
      return { S: { x: b.x, y: b.y, h: b.h, u: b.u || 0, vl: 0, r: 0, heel: 0, hike: 0.5, boomSide: side, boom: 30, dispBoom: side * 30, capsized: false, hullColor: b.col }, label: b.label }; });
  }
  function drawScenaScritte(v, st){
    ctx.save(); ctx.font = font(600, 13); ctx.textAlign = "center"; ctx.textBaseline = "middle";
    const scritta = (x, y, txt) => { const [sx, sy] = toScreen(v, x, y), w = ctx.measureText(txt).width + 12;
      ctx.fillStyle = "rgba(10,24,36,.75)"; ctx.fillRect(sx - w / 2, sy + 26, w, 20); ctx.fillStyle = "#fff"; ctx.fillText(txt, sx, sy + 36); };
    scenaBarche(st).forEach(b => b.label && scritta(b.S.x, b.S.y, b.label));
    if (st.me) scritta(S.x, S.y, st.me);
    ctx.restore();
  }
  // ---- il velista passa da un lato all'altro (1.4.43, voce 194, docs/PROPOSTA-VOCE-194.md) ----
  // Solo disegno: niente di questo entra in S, nella fisica o nelle registrazioni. Per ogni barca: c = dove sta (-1 a sinistra, 1 a dritta, in mezzo mentre passa),
  // m = mano che tiene la barra (1 destra, -1 sinistra), att = attesa prima di passare (col vento leggero si aspetta di piu', F217), w = secondi dall'arrivo sul lato nuovo.
  // F217, F218: passa con barra e scotta nelle stesse mani, arriva con la barra dietro la schiena e le scambia dopo. I secondi sono ipotesi nostre, nessuna fonte li da'.
  const VELISTA = { passa: 1.2, attesa: 0.5, mani: 0.5, scambio: 0.3, sguardo: 15, testa: 0.21, pelle: "#F2D2B6", scuro: "#22303C" }, velisti = new WeakMap();
  let V194 = true; /* false: salta di lato in un fotogramma, come fino alla 1.4.42 */
  /* 1.4.45 (voce 194, pezzo 2): dove sta seduto. av = metri piu' avanti, da 0 al traverso fino a avanti in poppa; insegue il giusto in posto secondi.
     F219 (solo dal riassunto della ricerca); numeri ipotesi nostre. Quanto si sporge resta della fisica (S.hike): il «busto dentro col vento leggero» di F219
     non c'e', perche' la fisica a 6 nodi tiene il velista sporto a meta' (docs/PROPOSTA-VOCE-194.md, pezzo 2, esito). V194B false: come la 1.4.44 */
  /* 1.4.45 (voce 194, pezzo 3; F220): secondi a nuoto fino alla deriva e per salirci, sbilanciamento all'inizio (0..1), frazione della raddrizzata
     dopo cui entra, punta della deriva in metri dal centro; ipotesi nostre. V194C false: il cerchietto di prima */
  let V194C = true; const SCUFFIA = { nuoto: 2, sale: 0.6, sbil0: 0.3, entra: 0.67, punta: 1.45 };
  let V194B = true; const POSTO = { avanti: 0.35, traverso: 90, poppa: 150, posto: 1 };
  /* 1.5.9 (voce 203, docs/PROPOSTA-VOCE-203.md): nella barca a due l'equipaggio va avanti e indietro. Prodiere: alle sartie di bolina (Massimo) e in poppa con poco vento, dove sta oggi al traverso, piu' indietro in poppa col vento
     (F206, che pero' parla dello spinnaker); il timoniere in poppa avanti con poco vento, indietro col vento. Conta il vento medio, non la raffica. sartie: dal disegno del 470 (F40); gradi, nodi e quanto indietro: ipotesi nostre. V203 false: la 1.5.8 */
  let V203 = true; const DUE = { bolina: 60, nodi: [6, 14], sartie: -0.39, prodiere: 0.46, timoniere: -0.19 };
  const twaDi = b => Math.abs(norm180(env.twd - b.h)), inPoppa = b => clamp((twaDi(b) - POSTO.traverso) / (POSTO.poppa - POSTO.traverso), 0, 1), ventoDue = () => clamp((env.tws * KN - DUE.nodi[0]) / (DUE.nodi[1] - DUE.nodi[0]), 0, 1);
  const postoGiusto = b => V194B ? (b.fiocco && V203 ? POSTO.avanti + (DUE.timoniere - POSTO.avanti) * ventoDue() : POSTO.avanti) * inPoppa(b) : 0;
  function postoProdiere(b){ const y = PRODIERE.y; if (!V203) return y; const a = twaDi(b);
    return a < POSTO.traverso ? y + (DUE.sartie - y) * clamp((POSTO.traverso - a) / (POSTO.traverso - DUE.bolina), 0, 1) : y + (DUE.sartie + (DUE.prodiere - DUE.sartie) * ventoDue() - y) * inPoppa(b); }
  function velistaDi(b, ws){
    const T = riv.on ? riv.pos : simTime;
    let v = velisti.get(b); const dt = v ? T - v.T : -1;
    if (!v) velisti.set(b, v = {});
    const avG = postoGiusto(b), pyG = b.fiocco ? postoProdiere(b) : 0;
    if (!V194 || !(dt >= 0 && dt <= 0.5) || b.capsized){ Object.assign(v, { c: ws, m: -ws, lato: ws, att: 0, w: 9, g: 0, av: avG, py: pyG }); } /* il tempo salta (moviola, regata nuova, scuffia): subito al posto giusto */
    else if (dt > 0){
      v.av += (avG - v.av) * Math.min(1, dt / POSTO.posto); /* 1.4.45: pezzo 2 */
      v.py += (pyG - v.py) * Math.min(1, dt / POSTO.posto); /* 1.5.9: il prodiere, voce 203 */
      if (v.lato !== ws){ v.lato = ws; v.w = 0; v.g = 0; v.att = Math.abs(v.c) < 1 ? 0 : VELISTA.attesa * clamp((12 - ((info && info.aws) || 0) * KN) / 6, 0, 1); }
      const p = Math.max(0, dt - v.att); v.att = Math.max(0, v.att - dt);
      if (v.c !== ws) v.c = ws > 0 ? Math.min(1, v.c + 2 * p / VELISTA.passa) : Math.max(-1, v.c - 2 * p / VELISTA.passa);
      else if (v.m !== -ws){ v.w += dt; v.g = clamp((v.w - VELISTA.mani) / VELISTA.scambio, 0, 1); if (v.g >= 1){ v.m = -ws; v.g = 0; } }
    }
    v.T = T; v.scuffia = false; return v;
  }
  function drawBoat(){
    const t = simTime;
    ctx.save(); ctx.translate(S.x, S.y); ctx.rotate(S.h * D2R);
    if (S.fiocco){ const k = lungB(S) / BOAT.length; ctx.scale(k, k); } /* F2.2: la barca a due e' lunga 4,7 m: tutto il disegno in scala, come lo scafo dei contatti */
    if (S.capsized){ drawCapsized(t); ctx.restore(); return; }
    const wv = waveTilt(S.x, S.y, S.h, S.u);
    ctx.scale(1 + wv.heave, 1 + wv.heave); // sulla cresta la barca è un filo più vicina
    const lee = S.latoV || S.boomSide, /* 1.4.54: nella barca a due il lato sottovento della fisica, che in poppa piena puo' non essere quello del boma */ sinH = Math.sin(Math.max(-40, Math.min(70, S.heel + lee * wv.roll)) * D2R); // lee: lato verso cui sbanda (se positivo)
    const hy = -Math.sin(wv.pitch * D2R) * 5.5; // beccheggio: la testa d'albero va avanti e indietro
    // ombra
    ctx.fillStyle = "rgba(0,0,0,.18)"; hullPath(0.12 + lee * sinH * 0.9, 0.18 - hy * 0.1); ctx.fill();
    // baffi d'acqua alla prua, più lunghi e chiari con la velocità, aperti di circa 20° dalla rotta (l'angolo di Kelvin delle scie), e uno
    // spruzzo quando la prua scende sull'onda (disegno, non calcolo)
    const sp = clamp((S.u - 0.3) / 2.5, 0, 1);
    if (sp > 0){
      ctx.strokeStyle = "rgba(255,255,255," + (0.3 + 0.4 * sp).toFixed(3) + ")"; ctx.lineCap = "round";
      for (const sd of [-1, 1]) for (const [o, w] of [[0, 0.09], [0.25, 0.05]]){
        const j = 0.04 * Math.sin(t * 9 + sd * 2 + o * 7); // la schiuma trema
        const len = 1.2 + 1.8 * sp; // metri dietro la prua
        ctx.lineWidth = w + 0.05 * sp; ctx.beginPath(); ctx.moveTo(sd * 0.03, -2.12);
        ctx.quadraticCurveTo(sd * (0.5 + o + j), -1.75 + o, sd * (0.62 + o + len * 0.36), -2.1 + len + o); ctx.stroke();
      }
      const sz = clamp(wv.amp > 0 ? wv.pitch / (0.7 * wv.amp) * 2 - 1 : 0, 0, 1) * sp;
      if (sz > 0){ ctx.fillStyle = "rgba(255,255,255," + (0.55 * sz).toFixed(3) + ")";
        for (const sd of [-1, 1]){ ctx.beginPath(); ctx.ellipse(sd * 0.35, -1.95, 0.25 + 0.35 * sz, 0.15 + 0.2 * sz, sd * 0.6, 0, Math.PI * 2); ctx.fill(); } }
    }
    // carena: sbandando, sopravento si vede il fondo dello scafo (lo stesso grigio della barca scuffiata)
    if (Math.abs(sinH) > 0.02){ ctx.save(); ctx.scale(1 - Math.abs(sinH) * 0.15, 1); ctx.fillStyle = CARENA; hullPath(-lee * sinH * 0.55, 0); ctx.fill(); ctx.restore(); }
    // scafo (sbandando, visto dall'alto appare più stretto)
    ctx.save(); ctx.scale(1 - Math.abs(sinH) * 0.35, 1);
    ctx.fillStyle = S.hullColor || colors.hull; ctx.strokeStyle = colors["hull-edge"]; ctx.lineWidth = 0.05; hullPath(0, 0); ctx.fill(); ctx.stroke();
    // 1.0.41: solo la barca del giocatore (le altre passano da questa stessa funzione con S scambiato: nella 1.0.40 il colore finiva anche sugli avversari);
    // più visibile: alone largo e trasparente sotto la linea colorata (rosso più spesso, secondo segnale oltre al colore)
    if (opt.sem && mode === "race" && R && R.sem && S === R.boats[0].S){
      const rosso = R.sem === "rosso", giallo = R.sem === "giallo", col = rosso ? "#E0553A" : giallo ? "#E8B931" : "#3FBF6B"; // 1.3.10: il giallo, tratteggiato (secondo segnale oltre al colore)
      ctx.save(); ctx.lineJoin = "round"; ctx.globalAlpha = 0.3; ctx.strokeStyle = col; ctx.lineWidth = rosso ? 0.5 : 0.36; hullPath(0, 0); ctx.stroke();
      ctx.globalAlpha = 1; ctx.lineWidth = rosso ? 0.22 : giallo ? 0.18 : 0.14; if (giallo) ctx.setLineDash([0.35, 0.25]); hullPath(0, 0); ctx.stroke(); ctx.restore(); }
    // pozzetto e scassa della deriva
    ctx.fillStyle = colors.cockpit;
    ctx.beginPath(); ctx.moveTo(-0.38, 0.35); ctx.lineTo(0.38, 0.35); ctx.lineTo(0.42, 1.55); ctx.lineTo(-0.42, 1.55); ctx.closePath(); ctx.fill();
    ctx.fillStyle = colors.spar; ctx.fillRect(-0.04, 0.05, 0.08, 0.45);
    ctx.restore();
    // timone: pala dietro lo specchio di poppa, barra in avanti
    const tau = ctl.tiller * RUD2.maxRudder * D2R;
    ctx.strokeStyle = colors.spar; ctx.lineCap = "round";
    ctx.lineWidth = 0.09; ctx.beginPath(); ctx.moveTo(0, 2.05); ctx.lineTo(-Math.sin(tau) * 0.55, 2.05 + Math.cos(tau) * 0.55); ctx.stroke();
    ctx.lineWidth = 0.06; ctx.beginPath(); ctx.moveTo(0, 2.05); ctx.lineTo(Math.sin(tau) * 1.0, 2.05 - Math.cos(tau) * 1.0); ctx.stroke();
    // timoniere seduto sopravento (1.0.23): piedi nel pozzetto, sedere sul bordo, busto che esce fuori bordo quanto più si sporge,
    // braccio sulla prolunga del timone; dall'alto il busto dritto si vede corto, sdraiato fuori bordo si vede lungo
    // 1.4.43 (voce 194): e = dove sta fra i due lati, con partenza e arrivo morbidi; ch = quanto e' abbassato (1 in mezzo, sotto il boma): peso un po' indietro, busto
    // piegato in avanti. Fermo su un lato (e = 1 o -1, ch = 0) la posizione e' quella di prima
    const vel = velistaDi(S, -S.boomSide), e = vel.c * (1.5 - 0.5 * vel.c * vel.c), ch = 1 - e * e; // lato sopravento: opposto al boma
    const av = vel.av || 0, hk = Math.max(0, S.hike || 0) * (1 - ch), hipX = e * (0.5 + 0.14 * hk), hipY = 1.12 + 0.22 * ch - av, shX = hipX + e * (0.12 + 0.72 * hk), shY = 1.0 - 0.08 * hk - 0.12 * ch - av;
    vel.hipY = hipY; /* per i collaudi (1.4.45) */
    ctx.strokeStyle = VELISTA.scuro; ctx.lineCap = "round";
    ctx.lineWidth = 0.11; // gambe (1.0.30: due, piedi uno avanti all'altro nel pozzetto)
    for (const fy of [1.12, 1.48]){ ctx.beginPath(); ctx.moveTo(e * 0.08, fy - av); ctx.lineTo(hipX, hipY + (fy - 1.12) * 0.3); ctx.stroke(); }
    ctx.strokeStyle = S.sailorColor || colors.sailor; ctx.lineWidth = 0.3; ctx.beginPath(); ctx.moveTo(hipX, hipY); ctx.lineTo(shX, shY); ctx.stroke();           // busto
    // prolunga del timone: dalla fine della barra alla mano, che sta a un braccio (45 cm) dalla spalla; il braccio non si allunga mai.
    // 1.0.41: due spalle ai lati della fine del busto (dietro per il braccio della barra, davanti per quello della scotta, verso il centro del pozzetto);
    // ogni braccio ha un bordo scuro, così si distingue dal busto dello stesso colore e si vede che parte dalla spalla e non dal fianco
    // 1.4.43: le spalle girano col busto, che guarda sempre verso il centro (in mezzo alla barca guarda la prua): la mano destra sta dietro sul lato sinistro, davanti su quello dritto
    const mB = vel.g < 0.5 ? vel.m : -vel.m, rx = 0.14 * Math.sqrt(Math.max(0, ch)), ry = 0.14 * e;
    const shA = [shX + mB * rx, shY - mB * ry], shB = [shX - mB * rx, shY + mB * ry], tx0 = Math.sin(tau) * 1.0, ty0 = 2.05 - Math.cos(tau) * 1.0;
    const braccio = (sh, tx, ty) => { const d = Math.hypot(tx - sh[0], ty - sh[1]), a = Math.min(0.45, d), hx = sh[0] + (tx - sh[0]) / (d || 1) * a, hy = sh[1] + (ty - sh[1]) / (d || 1) * a;
      ctx.strokeStyle = "rgba(0,0,0,.4)"; ctx.lineWidth = 0.12; ctx.beginPath(); ctx.moveTo(sh[0], sh[1]); ctx.lineTo(hx, hy); ctx.stroke();
      ctx.strokeStyle = S.sailorColor || colors.sailor; ctx.lineWidth = 0.08; ctx.beginPath(); ctx.moveTo(sh[0], sh[1]); ctx.lineTo(hx, hy); ctx.stroke();
      ctx.fillStyle = VELISTA.pelle; ctx.beginPath(); ctx.arc(hx, hy, 0.065, 0, Math.PI * 2); ctx.fill(); return [hx, hy]; };
    // shA: spalla della mano alla barra. Arrivati sul lato nuovo e' quella davanti, e la mano resta dietro la schiena finche' non si scambiano
    const die = clamp(vel.m * e, 0, 1) * (1 - vel.g), dst = Math.hypot(tx0 - shA[0], ty0 - shA[1]) || 1, rag = Math.min(0.45, dst);
    const mx0 = shA[0] + (tx0 - shA[0]) / dst * rag, my0 = shA[1] + (ty0 - shA[1]) / dst * rag;
    const [hdX, hdY] = die > 0 ? braccio(shA, mx0 + (shX + e * 0.06 - mx0) * die, my0 + (shY + 0.2 - my0) * die) : braccio(shA, tx0, ty0);
    ctx.strokeStyle = colors.spar; ctx.lineWidth = 0.035; ctx.beginPath(); ctx.moveTo(tx0, ty0); ctx.lineTo(hdX, hdY); ctx.stroke();
    braccio(shB, 0, 1.5);
    ctx.fillStyle = S.sailorColor || colors.sailor; for (const sh of [shA, shB]){ ctx.beginPath(); ctx.arc(sh[0], sh[1], 0.1, 0, Math.PI * 2); ctx.fill(); }   // spalle
    // testa (Ale, 17 dic: «non ha un davanti ne' un dietro»): cappellino scuro con la visiera in avanti. Guarda verso prua, appena verso
    // il centro della barca; in mezzo, mentre passa, dritto a prua: con 45 gradi e la visiera bianca (prima prova) ad Ale sembrava una barba e la testa girava troppo. Testa piu' grande del vero (21 cm di raggio), se no a schermo
    // e' di 4 pixel; misure, colori e angolo sono scelte nostre
    vel.hx = shX + e * (0.08 + 0.1 * hk); vel.hy = shY - 0.04 - 0.1 * ch; vel.mano = Math.hypot(hdX - shA[0], hdY - shA[1]); // per i collaudi: testa e mano alla barra
    ctx.save(); ctx.translate(vel.hx, vel.hy); ctx.rotate(vel.sg = -e * VELISTA.sguardo * D2R);
    ctx.fillStyle = VELISTA.scuro; ctx.beginPath(); ctx.ellipse(0, -0.2, 0.15, 0.2, 0, 0, Math.PI * 2); ctx.fill(); /* visiera, in avanti */
    ctx.beginPath(); ctx.arc(0, 0, VELISTA.testa, 0, Math.PI * 2); ctx.fill(); /* cappellino: dall'alto copre tutta la testa */
    ctx.restore();
    if (S.fiocco) drawProdiere(vel, e, ch, lee * sinH);
    // randa e boma
    const bs = S.dispBoom >= 0 ? 1 : -1; // lato su cui sta il boma (anche durante lo spostamento)
    const mastY = -0.95, boomLen = 2.75, b = S.dispBoom * D2R;
    const ex = Math.sin(b) * boomLen, ey = mastY + Math.cos(b) * boomLen;
    const st = ttState();
    const load = Math.min(1, CL(Math.max(0, info.alpha)) / 1.2);
    const nx = Math.cos(b) * bs, ny = -Math.sin(b) * bs; // normale verso sottovento
    // vista dall'alto: si vede la randa fra il boma (base) e il profilo alto, più svergolato sottovento
    let camber = 0.22 + 0.3 * load, twist = 0.35 + 0.25 * load;
    if (st === "flog"){ camber = Math.sin(t * 28) * 0.3; twist = 0.15 + Math.sin(t * 19) * 0.25; }
    else if (st === "wind"){ camber *= 0.55 + 0.45 * Math.sin(t * 22); }
    // sbandando, la parte alta della vela si sposta sottovento (proiezione dall'alto); punto e curva servono ai filetti, che restano dove erano
    const hs = lee * sinH * 2.6;
    const tx = ex + nx * twist + hs, ty = ey + ny * twist;
    const mx = tx / 2 + nx * camber * 2 + hs * 0.5, my = (mastY + ty) / 2 + ny * camber * 2;
    // contorno della randa: base sul boma, balumina dalla fine del boma alla penna, penna in testa d'albero (dove finisce l'albero disegnato)
    const hx = lee * sinH * 5.5, hY = mastY + hy; // testa d'albero, sottovento quando la barca sbanda (e avanti e indietro col beccheggio)
    const gf = S.base === undefined ? 0.5 : 1.5 - 1.4 * S.base, fx = ex / 2 + nx * camber * gf, fy = (mastY + ey) / 2 + ny * camber * gf; // base appena gonfia; 1.5.11: lasca fa la pancia, tesa e' quasi dritta (a occhio)
    const bulge = camber * 1.6 + twist; // ponytail: gonfiore della balumina a occhio, nessuna fonte
    const lx = (ex + hx) / 2 + nx * bulge, ly = (ey + hY) / 2 + ny * bulge;
    const sg = ctx.createLinearGradient(0, mastY, ex + nx, ey + ny); sg.addColorStop(0, colors["sail-shade"]); sg.addColorStop(0.55, S.sailColor || colors.sail); sg.addColorStop(1, colors["sail-shade"]);
    ctx.fillStyle = sg; ctx.strokeStyle = "rgba(60,70,80,.6)"; ctx.lineWidth = 0.04;
    ctx.beginPath(); ctx.moveTo(0, mastY); ctx.quadraticCurveTo(fx, fy, ex, ey); ctx.quadraticCurveTo(lx, ly, hx, hY); ctx.lineTo(0, mastY); ctx.fill(); ctx.stroke();
    // stecche: dalla balumina verso l'albero
    ctx.strokeStyle = "rgba(60,70,80,.25)";
    for (const f of [0.3, 0.55, 0.8]){
      const px = (1 - f) * (1 - f) * ex + 2 * (1 - f) * f * lx + f * f * hx, py = (1 - f) * (1 - f) * ey + 2 * (1 - f) * f * ly + f * f * hY;
      const ax = f * hx, ay = mastY + f * hy;
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px + (ax - px) * 0.35, py + (ay - py) * 0.35); ctx.stroke();
    }
    // boma
    ctx.strokeStyle = colors.spar; ctx.lineWidth = 0.09; ctx.beginPath(); ctx.moveTo(0, mastY); ctx.lineTo(ex, ey); ctx.stroke();
    if (S.fiocco && S.jibAng !== undefined){ /* 1.4.47 (livello Fiocco, prova): il fiocco visto dall'alto, dalla prua alla testa d'albero; a farfalla dall'altro lato.
       Disegno semplice, scelte nostre: base di 1,4 m, pancia in proporzione al carico come la randa */
      const fa = passaFarfalla(t, bs), js = fa ? fa.lato : S.farfallaOn ? -bs : S.fiLato ? S.fiLato : S.collo ? S.colloLato : bs, pieno = S.farfallaOn || S.fiLato || S.collo || fa ? 1 : ombraDis() /* 1.5.8 (voce 228 §7): coperto dalla randa si affloscia, con la stessa curva della forza */, ja = fa ? fa.ang : jibDis(), tkY = -2.0, bl = fa ? fa.base : 1.4, cx = js * Math.sin(ja) * bl, cy = tkY + Math.cos(ja) * bl;
      S.farfX = js; S.farfY = ja; /* dov'e' il fiocco disegnato, per il fotogramma dopo */
      const sp = S.collo && !S.farfallaOn ? -1 : 1, jn = [Math.cos(ja) * js * sp, -Math.sin(ja) * sp] /* la pancia va sottovento: in avanti, ma a collo (tenuto dal lato del vento) verso l'albero. Fino alla 1.4.82 con le vele a sinistra andava verso il vento (Ale, oss. 206) */, pj = (1 - pieno) * (0.04 + 0.06 * Math.sin(t * 3)) + pieno * (0.12 + 0.25 * load) * (st === "flog" || S.jibSbatte || fa && fa.sbatte ? Math.sin(t * 26) : 1); /* 1.4.81: sbatte anche mollato */
      const jhx = hx * 0.85, jhy = mastY - 0.15 + hy * 0.85;
      ctx.fillStyle = S.sailColor || colors.sail; ctx.strokeStyle = "rgba(60,70,80,.6)"; ctx.lineWidth = 0.04;
      ctx.beginPath(); ctx.moveTo(0, tkY); ctx.quadraticCurveTo(cx / 2 + jn[0] * pj, (tkY + cy) / 2 + jn[1] * pj, cx, cy);
      ctx.quadraticCurveTo((cx + jhx) / 2 + jn[0] * pj * 1.5, (cy + jhy) / 2 + jn[1] * pj * 1.5, jhx, jhy); ctx.lineTo(0, tkY); ctx.fill(); ctx.stroke();
      if (S.farfallaOn || fa && fa.asta > 0){ const q = fa ? fa.asta : 1; ctx.strokeStyle = colors.spar; ctx.lineWidth = 0.05; ctx.beginPath(); ctx.moveTo(0, mastY); ctx.lineTo(cx * q, mastY + (cy - mastY) * q); ctx.stroke(); } /* il tangone */
      /* 1.4.55 (voce 201): due filetti vicino allo strallo, uno per lato; col vento da dietro non si vedono */
      const fj = filettiFiocco(S, info).fiocco, g = 0.25;
      if (fj !== "dietro" && !fa){ const jx = 2 * (1 - g) * g * (cx / 2 + jn[0] * pj) + g * g * cx, jy = (1 - g) * (1 - g) * tkY + 2 * (1 - g) * g * ((tkY + cy) / 2 + jn[1] * pj) + g * g * cy;
        filettiVela(t, jx, jy, cx / 1.4, (cy - tkY) / 1.4, js * ja, js, fj, 0.6); }
    }
    // filetti della randa: nella Deriva vicino all'inferitura, uno per lato della vela
    const f = 0.3, qx = 2 * (1 - f) * f * mx + f * f * tx, qy = (1 - f) * (1 - f) * mastY + 2 * (1 - f) * f * my + f * f * ty;
    let fil = null;
    if (S.fiocco){ /* 1.4.55 (voce 201): nella barca a due un filetto solo, sulla balumina; troppo cazzata sparisce dietro la vela e resta il punto dov'e' attaccato */
      /* 1.4.57 (Ale, oss. 180): g era 0.35, e dall'alto il filetto cadeva a meta' vela; ora parte vicino alla fine del boma (punto scelto a occhio, nostro) */
      const g = 0.1, px = (1 - g) * (1 - g) * ex + 2 * (1 - g) * g * lx + g * g * hx, py = (1 - g) * (1 - g) * ey + 2 * (1 - g) * g * ly + g * g * hY;
      const dx = px - g * hx, dy = py - mastY - g * hy, dl = Math.hypot(dx, dy) || 1;
      fil = filettiFiocco(S, info); fil.vista = baluminaVista(fil.nascosto, t);
      ctx.fillStyle = FILETTI.colore; ctx.beginPath(); ctx.arc(px, py, 0.06, 0, Math.PI * 2); ctx.fill();
      if (fil.vista) nastro(t, px, py, dx / dl, dy / dl, 0.8, FILETTI.colore, st === "flog" || S.pushing ? 0.09 : 0.025, 0, 0);
    } else { const cx = tx, cy = ty - mastY, cl = Math.hypot(cx, cy); filettiVela(t, qx, qy, cx / cl, cy / cl, b, bs, st, 0.65); } // direzione verso la balumina
    // albero (visibile come linea quando la barca sbanda) e segnavento in testa d'albero
    const mastSeen = Math.hypot(hx, hy) > 0.25;
    if (mastSeen){ ctx.strokeStyle = colors.spar; ctx.lineWidth = 0.07; ctx.beginPath(); ctx.moveTo(0, mastY); ctx.lineTo(hx, hY); ctx.stroke(); }
    ctx.fillStyle = colors.spar; ctx.beginPath(); ctx.arc(0, mastY, 0.08, 0, Math.PI * 2); ctx.fill();
    // 1.0.70: la banderuola in testa d'albero non c'è più (su richiesta di Ale: c'è la freccia del vento apparente); restano l'albero e il suo piede
    ctx.restore();
    geo = { mastY, ex, ey, rx: (hx + ex + lx) / 3, ry: (mastY + ey + ly) / 3, qx, qy, tau, hx, hY, sc: 1 + wv.heave, fil }; // hx, hY: testa d'albero (collaudo_moto_mare.py)
  }
  // ---- la farfalla che passa (voce 227) ----
  // Solo disegno, la forza cambia subito come prima: in FARF.t secondi il fiocco si sgonfia e passa davanti all'albero, il prodiere mette il tangone e lo spinge fuori; per toglierla, al contrario.
  // S.farfV va da 0 (dallo stesso lato della randa) a 1 (a farfalla). null quando e' ferma. Secondi di Ale (30 dicembre 2026), tempi dei pezzi scelti da noi
  const FARF = { t: 2, passa: 0.55, asta: 0.45 };
  /* 1.5.8: il fiocco afflosciato pende verso la barca (fino al 55% in meno di angolo, a occhio) */
  const ombraDis = () => riv.on ? (S.fiOmb === undefined ? 1 : S.fiOmb) : fiOmbra(Math.abs(info.awa));
  const jibDis = () => S.jibAng * D2R * (S.farfallaOn || S.fiLato || S.collo ? 1 : 1 - 0.55 * (1 - ombraDis()));
  /* 1.5.8: rimasto dall'altro lato (S.fiLato) aspetta dove la farfalla passa davanti all'albero; con E fa la seconda meta' del passaggio, circa 1 secondo, senza tangone (S.farfS), partendo dall'angolo che aveva (S.farfD).
     Se invece e' il boma che arriva dal lato dov'e' gia' il fiocco (S.farfX: si stramba o si vira indietro, o si era a farfalla), il fiocco resta li' e in mezzo secondo prende l'angolo giusto (S.farfG) */
  function passaFarfalla(t, bs){
    if (riv.on) t = rivT0() + riv.pos; /* nella moviola simTime e' fermo: l'orologio e' quello della registrazione */
    const arrivo = S.farfallaOn ? 1 : 0, dt = S.farfM === riv.on ? t - S.farfT : -1; S.farfT = t; S.farfM = riv.on;
    const g = x => x * x * (3 - 2 * x), segue = dt >= 0 && dt < 0.5 && !S.farfallaOn && !S.fiLato && S.farfX === S.boomSide;
    if (segue && S.farfG === undefined && S.boomSide !== bs){ S.farfG = 0; S.farfD = S.farfY; S.farfV = 0; S.farfS = false; }
    if (S.farfG !== undefined){ if (segue && (S.farfG < 1 || S.boomSide !== bs)){ S.farfG = Math.min(1, S.farfG + dt * 2); return { v: 0, lato: S.boomSide, ang: S.farfD + (jibDis() - S.farfD) * g(S.farfG), base: 1.4, sbatte: S.farfG < 1, asta: 0 }; } S.farfG = undefined; }
    if (S.farfV === undefined || !(dt >= 0 && dt < 0.5) || S.collo || S.capsized) S.farfV = arrivo; /* prima volta, salti nella moviola: niente passaggio */
    else S.farfV += clamp(arrivo - S.farfV, -dt / FARF.t, dt / FARF.t);
    if (S.fiLato){ S.farfV = FARF.passa; S.farfS = true; S.farfD = S.jibAng * D2R; return null; } if (S.farfallaOn || S.farfV === 0) S.farfS = false;
    const v = S.farfV; if (!S.farfallaOn && (v === 0 || S.farfS)) S.farfA = jibDis() / D2R; if (v === arrivo) return null;
    const di = S.farfS ? -S.farfD : -0.5, da = (S.farfA === undefined ? 60 : S.farfA) * D2R, q = g(clamp(v / FARF.passa, 0, 1)), f = g(clamp((v - FARF.passa) / (1 - FARF.passa), 0, 1)), a = v < FARF.passa ? da + (di - da) * q : -0.5 + (0.5 - Math.PI / 2) * f; /* angolo dal lato della randa: 0 al centro, sotto zero dall'altra parte */
    return { v, lato: a >= 0 ? bs : -bs, ang: Math.abs(a), base: 1.4 - 0.5 * Math.max(0, 1 - Math.abs(a) / 0.9) * (S.farfS ? clamp((FARF.passa - v) / 0.15, 0, 1) : 1), sbatte: v < 0.85, asta: S.farfS ? 0 : g(clamp((v - FARF.asta) / 0.2, 0, 1)) }; }
  // ---- i filetti ----
  // due filetti, uno per lato della vela, dal punto (qx, qy) verso la balumina (ax, ay); b = angolo della vela in radianti, bs = lato sottovento (quello del boma), st = come in ttState()
  // il filetto che si agita si stacca dalla vela dal suo lato (nella Deriva dalla 1.4.56: prima piegava sempre a sinistra, oss. 178)
  function filettiVela(t, qx, qy, ax, ay, b, bs, st, Lt){
    for (const side of [-1, 1]){
      const isLee = side === bs, bad = (st === "flog") || (st === "wind" && !isLee) || (st === "lee" && isLee);
      nastro(t, qx + Math.cos(b) * side * 0.1, qy - Math.sin(b) * side * 0.1, ax, ay, Lt, side < 0 ? colors["tt-port"] : colors["tt-stbd"], bad ? 0.09 : 0, bad ? -0.25 * side : 0, side);
    }
  }
  function nastro(t, ox, oy, ax, ay, Lt, col, onda, piega, fase){
    ctx.strokeStyle = col; ctx.lineWidth = 0.07; ctx.beginPath(); ctx.moveTo(ox, oy);
    for (let i = 1; i <= 6; i++){
      const u = i / 6, k = Math.sin(t * 25 + u * 6 + fase) * onda * u + piega * u * u;
      ctx.lineTo(ox + ax * Lt * u + (-ay) * k, oy + ay * Lt * u + ax * k);
    }
    ctx.stroke();
  }
  // ---- il prodiere (1.4.52, livello Fiocco) ----
  // Solo disegno. Sta davanti al timoniere e passa con lui; quando il peso e' fuori (S.hike, lo stesso numero della fisica) va al trapezio: piedi sul bordo, corpo fuori,
  // cavo dall'albero alla vita. Misure e soglie sono scelte nostre, nessuna fonte
  const PRODIERE = { y: -0.12, da: 0.3, a: 0.65 };
  function drawProdiere(vel, e, ch, sb){
    const T = riv.on ? riv.pos : simTime, dt = T - vel.pT; vel.pT = T; /* 1.5.7 (voce 228): il prodiere ha il suo tempo: se non e' chiamato resta di la' per S.ritT secondi; chiamato, aspetta al centro */
    if (!(dt >= 0 && dt < 0.5)){ vel.pe = e; vel.pc = 0; } else { if (!riv.on && S.ritT > 0) vel.tardi = true; else if (vel.pe !== undefined && vel.tardi){ vel.pe += clamp(e - vel.pe, -dt * 2 / VELISTA.passa, dt * 2 / VELISTA.passa); if (Math.abs(e - vel.pe) < 0.02) vel.tardi = false; }
      if (!vel.tardi) vel.pe = e; vel.pc = clamp((vel.pc || 0) + (!riv.on && S.chiama ? dt : -dt) / 0.8, 0, 1); }
    e = vel.pe; const suo = S.pesoP !== undefined; if (suo) e = clamp(S.pesoP * 4, -1, 1); ch = Math.max(0, 1 - e * e); /* 1.5.10 (voce 229): il prodiere sta dove lo mette il giocatore */
    const lav = Math.max(S.farfV > 0 && S.farfV < 1 && !S.fiLato ? Math.sin(Math.PI * S.farfV) * (S.farfS ? clamp((FARF.passa - S.farfV) / 0.2, 0, 1) : 1) : 0, vel.pc * vel.pc * (3 - 2 * vel.pc)); /* voce 227: mentre la farfalla passa il prodiere va all'albero, al centro, e poi torna */
    if (lav > 0.02) e *= 1 - 0.8 * lav;
    const tr = clamp(((suo ? Math.abs(S.pesoP) : S.hike || 0) - PRODIERE.da) / (PRODIERE.a - PRODIERE.da), 0, 1) * (1 - ch) * (1 - lav), y = vel.py + (PRODIERE.y - 0.42 - vel.py) * lav, mix = (a, b) => a + (b - a) * tr;
    const px = e * mix(0.1, 0.66), vx = e * mix(0.5, 1.42), sx = e * mix(0.66, 1.9), hx = e * mix(0.74, 2.14); /* piedi, vita, spalle, testa */
    ctx.lineCap = "round"; ctx.strokeStyle = VELISTA.scuro; ctx.lineWidth = 0.11;
    for (const d of [-0.1, 0.12]){ ctx.beginPath(); ctx.moveTo(px, y + d * 1.4); ctx.lineTo(vx, y + d * 0.5); ctx.stroke(); }
    ctx.strokeStyle = S.sailorColor || colors.sailor; ctx.lineWidth = 0.3; ctx.beginPath(); ctx.moveTo(vx, y); ctx.lineTo(sx, y); ctx.stroke();
    ctx.lineWidth = 0.08; ctx.beginPath(); ctx.moveTo(sx, y - 0.1); ctx.lineTo(sx - e * 0.4, y - 0.22); ctx.stroke(); /* il braccio alla scotta del fiocco */
    if (tr > 0.05){ ctx.strokeStyle = colors.spar; ctx.globalAlpha = tr; ctx.lineWidth = 0.03; ctx.beginPath(); ctx.moveTo(sb * 3.5, -0.95); ctx.lineTo(vx, y); ctx.stroke(); ctx.globalAlpha = 1; }
    ctx.fillStyle = VELISTA.scuro; ctx.beginPath(); ctx.ellipse(hx, y - 0.2, 0.15, 0.2, 0, 0, Math.PI * 2); ctx.arc(hx, y, VELISTA.testa, 0, Math.PI * 2); ctx.fill();
    vel.p = { x: hx, y, tr }; /* per i collaudi */
  }
  function drawCapsized(t){
    const side = S.capSide || 1, prog = S.righting ? Math.min(1, S.righting / RADD2.t)
      : V194C && S.capAt === undefined && S.capT !== undefined ? clamp((S.capT - (RADD2.tAI - RADD2.t)) / RADD2.t, 0, 1) : 0; /* 1.4.45: i rivali si raddrizzano negli ultimi RADD2.t secondi */
    // 1.0.23: nei primi 0,6 s dopo la scuffia l'albero finisce di cadere (prima la barca passava di colpo da sbandata a sdraiata)
    const fall = S.capAt === undefined ? 1 : Math.min(1, (t - S.capAt) / 0.6);
    const lie = (1 - prog) * (0.75 + 0.25 * (1 - (1 - fall) * (1 - fall))); // 1 = sdraiata, 0 = dritta
    if (fall < 1){ ctx.strokeStyle = "rgba(255,255,255," + (0.7 * (1 - fall)).toFixed(3) + ")"; ctx.lineWidth = 0.12; // spruzzo dove l'albero tocca l'acqua
      ctx.beginPath(); ctx.ellipse(side * 5, -1.1, 0.6 + 2.4 * fall, 0.4 + 1.4 * fall, 0, 0, Math.PI * 2); ctx.stroke(); }
    // scafo sul fianco: si vede la carena
    ctx.save(); ctx.scale(1 - 0.45 * lie, 1);
    ctx.fillStyle = lie > 0.5 ? CARENA : colors.hull; ctx.strokeStyle = colors["hull-edge"]; ctx.lineWidth = 0.05; hullPath(0, 0); ctx.fill(); ctx.stroke();
    ctx.restore();
    // albero e vela distesi sull'acqua
    const mastY = -0.95, L = 5.8 * lie;
    ctx.fillStyle = "rgba(251,251,247,.8)"; ctx.strokeStyle = "rgba(60,70,80,.6)"; ctx.lineWidth = 0.04;
    ctx.beginPath(); ctx.moveTo(0, mastY); ctx.lineTo(side * L, mastY - 0.2); ctx.lineTo(side * 0.4 * lie, mastY + 2.7); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = colors.spar; ctx.lineWidth = 0.08; ctx.beginPath(); ctx.moveTo(0, mastY); ctx.lineTo(side * L, mastY - 0.2); ctx.stroke();
    let v = velisti.get(S); if (!v) velisti.set(S, v = {});
    if (!V194C){ // timoniere in acqua, sulla deriva per raddrizzare (fino alla 1.4.44)
      ctx.fillStyle = colors.sailor; ctx.beginPath(); ctx.arc(-side * (0.9 - 0.4 * prog), 0.4, 0.22, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = "rgba(255,255,255,.5)"; ctx.lineWidth = 0.06;
      ctx.beginPath(); ctx.arc(-side * (0.9 - 0.4 * prog), 0.4, 0.35 + 0.1 * Math.sin(t * 3), 0, Math.PI * 2); ctx.stroke();
      v.hx = -side * (0.9 - 0.4 * prog); v.hy = 0.4; v.fase = "cerchio"; return; }
    // 1.4.45 (voce 194, pezzo 3; F220): nuota alla deriva, ci sale vicino allo scafo e si sbilancia all'indietro, entra mentre la barca torna su
    const SC = SCUFFIA, tc = S.capAt !== undefined ? t - S.capAt : (S.capT || 0), e = -side, liscio = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
    const hk = S.righting ? 0.3 : clamp(S.hike || 0, 0, 1); /* seduto come lo disegna drawBoat (dopo la raddrizzata del giocatore hike 0,3) */
    const seduto = [e * (0.5 + 0.14 * hk + 0.12 + 0.72 * hk + 0.08 + 0.1 * hk), 1.0 - 0.08 * hk - 0.04 - (S.fiocco && V203 ? postoGiusto(S) : 0)]; /* 1.5.9: nella barca a due rientra dove si siedera' */
    const bordo = 0.68 * (1 - 0.45 * lie), piede = [e * (bordo + 0.25), 0.3];
    if (lie > 0.3){ ctx.fillStyle = colors.spar; ctx.globalAlpha = Math.min(1, (lie - 0.3) * 3); ctx.fillRect(Math.min(e * bordo, e * (bordo + 1.0 * lie)), 0.14, 1.0 * lie, 0.26); ctx.globalAlpha = 1; } /* deriva fuori dal fondo */
    const nuoto = liscio(tc / SC.nuoto), sale = liscio((tc - SC.nuoto) / SC.sale), sbil = SC.sbil0 + (1 - SC.sbil0) * liscio(prog / SC.entra), dentro = liscio((prog - SC.entra) / (1 - SC.entra));
    if (!v.scuffia){ v.scuffia = true; v.p0 = v.hx !== undefined && v.hy !== undefined ? [v.hx, v.hy] : seduto; } /* parte da dove era disegnata la testa (anche in poppa o a meta' virata) */
    const tip = [e * SC.punta, 0.3], suDeriva = [piede[0] + e * (0.35 + 0.45 * sbil), 0.3], p0 = v.p0;
    let H = [p0[0] + (tip[0] - p0[0]) * nuoto, p0[1] + (tip[1] - p0[1]) * nuoto]; /* in acqua, dal posto dov'era alla punta della deriva */
    H = [H[0] + (suDeriva[0] - H[0]) * sale, H[1] + (suDeriva[1] - H[1]) * sale];
    H = [H[0] + (seduto[0] - H[0]) * dentro, H[1] + (seduto[1] - H[1]) * dentro];
    const inAcqua = sale < 0.5 && dentro < 0.5;
    v.hx = H[0]; v.hy = H[1]; v.fase = dentro > 0.5 ? "barca" : inAcqua ? "acqua" : "deriva";
    ctx.lineCap = "round";
    if (inAcqua){ /* testa e due braccia che nuotano, e il cerchio dell'acqua */
      ctx.strokeStyle = "rgba(255,255,255,.5)"; ctx.lineWidth = 0.06; ctx.beginPath(); ctx.arc(H[0], H[1], 0.35 + 0.1 * Math.sin(t * 3), 0, Math.PI * 2); ctx.stroke();
      ctx.strokeStyle = S.sailorColor || colors.sailor; ctx.lineWidth = 0.08;
      for (const sd of [-1, 1]){ const a = Math.sin(t * 5 + (sd > 0 ? 0 : Math.PI)) * 0.25; ctx.beginPath(); ctx.moveTo(H[0] + sd * 0.15, H[1]); ctx.lineTo(H[0] + sd * 0.42, H[1] - 0.2 + a); ctx.stroke(); }
    } else { /* in piedi sulla deriva o mentre entra: gambe e busto dai piedi alla testa */
      const P = [piede[0] + (seduto[0] - e * 0.5 - piede[0]) * dentro, piede[1] + (1.12 - piede[1]) * dentro], sp = [P[0] + (H[0] - P[0]) * 0.75, P[1] + (H[1] - P[1]) * 0.75], an = [P[0] + (H[0] - P[0]) * 0.4, P[1] + (H[1] - P[1]) * 0.4];
      ctx.strokeStyle = VELISTA.scuro; ctx.lineWidth = 0.11; ctx.beginPath(); ctx.moveTo(P[0], P[1] - 0.08); ctx.lineTo(an[0], an[1]); ctx.moveTo(P[0], P[1] + 0.08); ctx.lineTo(an[0], an[1]); ctx.stroke();
      ctx.strokeStyle = S.sailorColor || colors.sailor; ctx.lineWidth = 0.3; ctx.beginPath(); ctx.moveTo(an[0], an[1]); ctx.lineTo(sp[0], sp[1]); ctx.stroke();
      ctx.lineWidth = 0.08; ctx.beginPath(); ctx.moveTo(sp[0], sp[1]); ctx.lineTo(e * bordo, 0.15); ctx.stroke(); /* le mani al bordo */
    }
    ctx.fillStyle = VELISTA.scuro; ctx.beginPath(); ctx.arc(H[0], H[1], VELISTA.testa, 0, Math.PI * 2); ctx.fill();
    if (S.fiocco){ /* 1.4.52: il prodiere resta in acqua accanto alla prua e rientra insieme al timoniere; scelta nostra */
      const q = [e * (1.0 - 0.3 * dentro), -0.9 + (postoProdiere(S) + 0.9) * dentro]; v.p = { x: q[0], y: q[1], tr: 0 };
      if (dentro < 0.5){ ctx.strokeStyle = "rgba(255,255,255,.5)"; ctx.lineWidth = 0.06; ctx.beginPath(); ctx.arc(q[0], q[1], 0.35 + 0.1 * Math.sin(t * 3 + 1), 0, Math.PI * 2); ctx.stroke(); }
      ctx.strokeStyle = S.sailorColor || colors.sailor; ctx.lineWidth = 0.08; ctx.beginPath(); ctx.moveTo(q[0], q[1]); ctx.lineTo(e * bordo, q[1] + 0.1); ctx.stroke();
      ctx.fillStyle = VELISTA.scuro; ctx.beginPath(); ctx.arc(q[0], q[1], VELISTA.testa, 0, Math.PI * 2); ctx.fill(); }
  }
  function hullPath(ox, oy){
    ctx.beginPath();
    ctx.moveTo(ox, -2.1 + oy);
    ctx.bezierCurveTo(0.55 + ox, -1.5 + oy, 0.72 + ox, -0.2 + oy, 0.68 + ox, 0.7 + oy);
    ctx.lineTo(0.56 + ox, 2.1 + oy); ctx.lineTo(-0.56 + ox, 2.1 + oy); ctx.lineTo(-0.68 + ox, 0.7 + oy);
    ctx.bezierCurveTo(-0.72 + ox, -0.2 + oy, -0.55 + ox, -1.5 + oy, ox, -2.1 + oy);
    ctx.closePath();
  }

  // ---- frecce del vento e strumenti a schermo ----
  function shaftHead(sx, sy, x, y, dx, dy){ // asta da (sx, sy) e punta in (x, y), direzione (dx, dy); colori e spessore già scelti
    ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(x - dx * 10, y - dy * 10); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - dx * 14 - dy * 7, y - dy * 14 + dx * 7); ctx.lineTo(x - dx * 14 + dy * 7, y - dy * 14 - dx * 7); ctx.closePath(); ctx.fill();
  }
  function arrow(x, y, ang, len, col, label){
    const dx = Math.sin(ang), dy = -Math.cos(ang);
    const sx = x - dx * len, sy = y - dy * len;
    ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = 3;
    shaftHead(sx, sy, x, y, dx, dy);
    // 1.0.70: niente nome accanto alla freccia («reale», «apparente»): restano i colori, spiegati nella lezione 4 (su richiesta di Ale)
  }
  // frecce che puntano verso la barca, dalla direzione da cui arriva ciascun vento
  function drawWindArrows(v, trueOnly){
    const [bx, by] = toScreen(v, S.x, S.y), rr = 2.9 * v.ppm + 10;
    const scr = d => (d + (v.rot / D2R)) * D2R; // direzione mondo -> schermo
    const mv = rotVentoMoviola(S.x, S.y, S.h, S.u), tw = mv ? mv.tw : local, aw = mv ? mv.aw : info; /* 1.3.69: in moviola il vento dell'istante rivisto (js/rotta.js) */
    const tFrom = scr(tw.twd), aFrom = scr(aw.awFrom);
    const tl = 25 + tw.tws * 5, al = 25 + aw.aws * 5;
    arrow(bx + Math.sin(tFrom) * rr, by - Math.cos(tFrom) * rr, tFrom + Math.PI, tl, colors.true, "reale");
    if (!trueOnly) arrow(bx + Math.sin(aFrom) * (rr + 6), by - Math.cos(aFrom) * (rr + 6), aFrom + Math.PI, al, colors.app, "apparente");
    drawSpeedArrow(v, bx, by, rr);
  }
  // Freccia della velocità (0.16): dal centro della barca, nella direzione in cui la barca si muove davvero
  // (avanti più scarroccio; all'indietro esce dalla poppa), lunga in proporzione alla velocità, nascosta sotto 0,3 nodi.
  function drawSpeedArrow(v, bx, by, rr){
    const st = curStep(); if (S.capsized || (st && st.pause)) return; // nelle pause la scena è ferma: niente freccia
    const h = S.h * D2R, vx = Math.sin(h) * S.u + Math.cos(h) * S.vl, vy = -Math.cos(h) * S.u + Math.sin(h) * S.vl, sp = Math.hypot(vx, vy);
    if (sp * KN < 0.3) return;
    const ang = (Math.atan2(vx, -vy) / D2R + v.rot / D2R) * D2R, dx = Math.sin(ang), dy = -Math.cos(ang);
    const len = rr + 22 * sp, tx = bx + dx * len, ty = by + dy * len;
    ctx.save(); ctx.strokeStyle = ctx.fillStyle = colors.moto; ctx.lineWidth = 3;
    shaftHead(bx, by, tx, ty, dx, dy);
    // 1.0.70: niente scritta «velocità» accanto alla punta (su richiesta di Ale): resta la freccia verde
    ctx.restore();
  }
  function drawCompass(v){
    const r = 26, a = v.rot; ctx.save(); ctx.font = font(600, 14); const tw = windLargo(); ctx.restore(); // 1.0.70: la bussola sta in basso a destra, sopra la scritta del vento e al suo centro (era in alto a destra)
    const cx = W - 16 - tw / 2, cy = H - 18 - 16 - r - 4;
    ctx.save(); ctx.translate(cx, cy);
    ctx.fillStyle = "rgba(0,0,0,.22)"; ctx.beginPath(); ctx.arc(0, 0, r + 4, 0, Math.PI * 2); ctx.fill();
    ctx.rotate(a); ctx.strokeStyle = "rgba(255,255,255,.8)"; ctx.fillStyle = "#fff"; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.arc(0, 0, r, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, -r + 5); ctx.lineTo(-5, 0); ctx.lineTo(5, 0); ctx.closePath(); ctx.fill();
    ctx.font = font(700, 12); ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.fillText("N", 0, -r - 9);
    ctx.restore();
  }
  function drawHeelGauge(){
    const r = 44, cx = 84, cy = H - 20;
    const heel = S.capsized ? 90 * (S.righting ? 1 - Math.min(1, S.righting / RADD2.t) : 1) : Math.max(-60, Math.min(90, S.heel));
    ctx.save(); ctx.translate(cx, cy);
    ctx.fillStyle = "rgba(0,0,0,.25)"; ctx.beginPath(); ctx.arc(0, 0, r + 8, Math.PI, 0); ctx.closePath(); ctx.fill();
    const zone = (a1, a2, col) => { ctx.strokeStyle = col; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, r, -Math.PI / 2 + a1 * D2R, -Math.PI / 2 + a2 * D2R); ctx.stroke(); };
    zone(-60, -15, "#E8935A"); zone(-15, 20, "#5CC393"); zone(20, 35, "#F2C14E"); zone(35, 60, "#E0553A"); zone(60, 90, "#8E1F14");
    const a = -Math.PI / 2 + heel * D2R;
    ctx.strokeStyle = "#fff"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * (r - 4), Math.sin(a) * (r - 4)); ctx.stroke();
    ctx.fillStyle = "#fff"; ctx.font = font(600, 12); ctx.textAlign = "center";
    ctx.fillText("sbandamento " + (S.capsized ? "— scuffia" : Math.round(Math.abs(S.heel)) + "°"), 0, -r - 12);
    ctx.restore();
  }
  // Rosa dell'angolo morto: il vento arriva sempre dall'alto; il settore rosso è l'angolo morto (IRONS_A per lato,
  // lo stesso limite della voce «Andatura» e del registro); la lancetta è la prua, rossa quando ci entra.
  function drawDeadRose(cx){
    const r = 34, cy = H - 44, rel = norm180(S.h - local.twd), inDead = Math.abs(rel) < IRONS_A && !S.capsized;
    ctx.save(); ctx.translate(cx, cy);
    ctx.fillStyle = "rgba(0,0,0,.25)"; ctx.beginPath(); ctx.arc(0, 0, r + 8, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,.35)"; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, r, 0, Math.PI * 2); ctx.stroke();
    ctx.strokeStyle = "#E0553A"; ctx.beginPath(); ctx.arc(0, 0, r, -Math.PI / 2 - IRONS_A * D2R, -Math.PI / 2 + IRONS_A * D2R); ctx.stroke();
    ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.moveTo(0, -r + 12); ctx.lineTo(-5, -r + 3); ctx.lineTo(5, -r + 3); ctx.closePath(); ctx.fill(); // il vento entra dall'alto
    const a = -Math.PI / 2 + rel * D2R;
    ctx.strokeStyle = inDead ? "#E0553A" : "#fff"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * (r - 4), Math.sin(a) * (r - 4)); ctx.stroke();
    ctx.fillStyle = inDead ? "#E0553A" : "#fff"; ctx.beginPath(); ctx.arc(0, 0, 3, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#fff"; ctx.font = font(600, 12); ctx.textAlign = "center"; ctx.textBaseline = "alphabetic";
    ctx.fillText(inDead ? "nell'angolo morto" : "prua e vento", 0, -r - 12);
    ctx.restore();
  }
  // 1.0.38: vento e bussola nello stesso angolo (in alto a destra, sotto la bussola); la versione sul mare non c'è più (sta nel menu), l'angolo in alto a sinistra è libero; 1.0.48: riga più corta, senza «Vento reale» (check di Ale)
  /* 1.4.63 (oss. 186, Ale e Massimo): i nodi sono quelli che la barca sente adesso, non piu' la media della regata, che restava fissa; la direzione resta quella media. Il numero si aggiorna al piu'
     ogni mezzo secondo (ipotesi nostra: a ogni fotogramma l'ultima cifra non si legge) e con la virgola, come nel resto del testo. windLargo: larghezza fissa, se no la bussola sopra si sposterebbe a ogni cifra */
  let ventoT = -1, ventoKn = 0, ventoS = null; /* ventoS: la barca a cui si riferisce il numero, nuova a ogni apertura */
  function ventoOra(){
    if (riv.on){ const m = rotVentoMoviola(S.x, S.y, S.h, S.u); return (m ? m.tw.tws : env.tws) * KN; } /* nella moviola il vento dell'istante che si rivede, come le frecce */
    if (ventoS !== S || simTime < ventoT || simTime - ventoT >= 0.5){ ventoKn = (ventoS === S ? local : windAt(S.x, S.y)).tws * KN; ventoS = S; ventoT = simTime; } /* local: col cono d'ombra; appena aperta una regata e' ancora quello di prima */ return ventoKn; }
  function windTesto(kn = ventoOra()){ return card(env.twd) + " (" + deg3(env.twd) + "), " + kn.toFixed(1).replace(".", ",") + " nodi"; }
  const windLargo = () => ctx.measureText(windTesto(88.8)).width;
  // ---- scarso / buono (1.3.42, voce 48, docs/PROPOSTA-AIUTO-SCARSO.md; Ale, 16 nov: «mentre faccio le regate come applico queste tattiche?») ----
  // Aiuto disattivabile (⚙ «Scarso/buono», come la layline: «regate» non nel torneo, «anche torneo»): solo in regata col vento che gira, dopo il via, di bolina
  // (35-75° dal vento, come la lezione 11). Il numero è quello della lezione (base.scarso, js/gioco.js): di quanti gradi il vento sulla barca è girato verso la prua
  // rispetto al vento medio; scarso da 7°, buono da 3° (soglie della lezione). Non dice «vira». Il gioco conosce il vento medio esatto, il velista lo stima con la bussola.
  const SCARSO_SI = 7, BUONO_SI = 3;
  function scarsoVisibile(){
    if (!shiftSt || S.capsized) return null;
    if (mode === "lesson"){ const st = curStep(); if (!st || !st.scarsoRiga) return null; } /* 1.3.45 (voce 79): nell'esercizio «Vira sullo scarso» della lezione 11 la riga al posto del suggerimento */
    else {
      if (mode !== "race" || !R || riv.on || R.t < 0) return null;
      const me = R.boats[0]; if (me.fin !== null || me.dnf || me.leg < 1) return null;
      if (R.es){ if (!R.es.def.scarso) return null; } /* 1.3.45: l'esercizio «Vai verso il salto» la mostra sempre */
      else if (!(opt.scarso === "tutte" || (opt.scarso === "regate" && (!R.tor || R.all)))) return null;
    }
    const a = norm180(local.twd - S.h); if (Math.abs(a) < 35 || Math.abs(a) > 75) return null;
    return -Math.sign(a) * norm180(local.twd - env.twd);
  }
  function scarsoTesto(sc){ const n = Math.round(sc); return sc >= SCARSO_SI ? ["scarso " + n + "°", "#E8935A"] : sc <= -BUONO_SI ? ["buono " + (-n) + "°", "#5CC393"] : ["nella media", "rgba(255,255,255,.9)"]; }
  function drawScarso(){
    const sc = scarsoVisibile(); if (sc === null) return;
    const [t, col] = scarsoTesto(sc), r = 26;
    ctx.save(); ctx.font = font(600, 14); const cx = W - 16 - windLargo() / 2, cy = H - 18 - 16 - r - 4;
    ctx.fillStyle = col; ctx.textAlign = "center"; ctx.textBaseline = "alphabetic"; ctx.fillText(t, cx, cy - r - 24);
    ctx.restore();
  }
  $("scarsoSel").onchange = e => { opt.scarso = e.target.value; };
  function drawWindBox(v){
    ctx.save(); ctx.font = font(600, 14); ctx.fillStyle = "rgba(255,255,255,.9)"; ctx.textAlign = "right"; ctx.textBaseline = "alphabetic";
    const t = windTesto();
    ctx.fillText(t, W - 16, H - 8); /* 1.3.81: 10 px piu' in basso (Ale): con la N in basso la bussola toccava la scritta */ windX = W - 16 - windLargo(); // 1.0.70: il vento sta in basso a destra con la bussola sopra e la R a fianco, tutto in uno spazio raccolto, dove c'erano «Q vista» e «1 / 2 zoom» (tolte: sono comandi che si conoscono); «da» non c'è più, al suo posto la R rossa della registrazione (registratore.js)
    ctx.restore();
  }



