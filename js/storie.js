// Scuola di vela, storie.js — Le storie della lista: le lamentele, la beneficenza, la cena (voce 224, docs/PROPOSTA-STORIE-PEZZO-2.md): solo nella stagione della versione di prova.
  // ======================================================================
  // LE STORIE
  // ======================================================================
  /* 1.5.4, testi approvati da Ale (30 dicembre 2026). Una lista che si consuma: ogni storia esce una volta per carriera, che si dica si' o no, prima della regata 1 della tappa 2, 3 o 4, se il posto e' libero (js/posti.js). Quello che ne viene arriva quasi
     sempre la stagione dopo: una proposta occupa il posto, una frase no. Ogni caso si sorteggia una volta e si salva subito; le probabilita' stanno in js/avvenimenti.js. Righe in progress.diario.conti, s e j: stagione del diario e tappa (da 0) in cui nasce,
     sc: 1 si' / 0 no (manca = da chiedere):
     { id: "la", chi, c: il suo circolo, t: tappa del contatto, u: 1 nessun contatto per colpa tua / 0 toccato / -1 tappa lasciata, nome: 1 l'anno dopo un Fiocco da provare, laf: { p, x } o 0 rifiutato, male: 1 uno dei tuoi l'ha presa male,
       altro: 1 ai migliori va un altro (deciso nella stagione as), ric: 1 se lo ricorda, veto: 1 ha fatto saltare un'offerta }
     { id: "be", av: i tre rivali, r: { p: posto su 4, t: chi hai toccato per colpa tua }, inv: 1 l'anno dopo un invito, ivt: { p, x } o 0 rifiutato, fig: 1 brutta figura, altro: 1 l'invito va a chi }
     { id: "ce", chi, u: 1 gli sei arrivato davanti / 0 no, riv: 1 l'anno dopo la rivincita, es: { ok, d } o 0 rifiutata, voce: 1 lo dice in giro }
     detto: 1 la frase l'hai letta. Semplificazioni: una regata lasciata dal menu si rifa' da capo, come la sfida; chi promette e poi lascia la tappa senza aver toccato nessuno non ci guadagna e non ci perde (u: -1), ma le scuse le ha fatte e uno dei suoi puo' prenderla male;
     una stagione lasciata a meta' conta come quattro tappe per il circolo che ce l'ha con te */
  const lisDi = id => contiDi().find(c => c.id === id) || null;
  const lisOra = S => S.dia || diaDati().st + 1; /* la stagione prende il numero alla prima regata */
  const lisChiuso = (cir, S, j) => { const c = lisDi("la"); return !!c && c.u === 0 && c.c === cir && (lisOra(S) - c.s) * ST_N + j - c.j <= ST_N; }; /* gli hai promesso e l'hai toccato: per quattro tappe il suo circolo non sfida e non offre */
  const lisSospesa = nome => contiDi().some(c => c.chi === nome && (c.id === "la" && c.nome && c.laf === undefined || c.id === "ce" && c.riv && c.es === undefined || c.id === "pm" && c.punta && !c.fatto));
  // ---- quando arrivano: da posDecidi (js/posti.js) ----
  function lisVeto(S, j){ /* la regata col Fiocco dopo una sfida, se c'e' di mezzo una lamentela */
    const f = sfDi(S), c = lisDi("la"); if (!f || !f.off || f.fio !== undefined) return;
    if (lisChiuso(f.c, S, j)) f.off = 0; else if (c && c.ric && !c.veto && f.c === c.c && j >= f.q){ f.off = 0; c.veto = 1; }
  }
  const lisDopo = S => contiDi().filter(c => c.s < lisOra(S)).map(c => c.id === "la" && c.nome && c.laf === undefined ? "laf" : c.id === "be" && c.inv && c.ivt === undefined ? "ivt"
    : c.id === "ce" && c.riv && c.es === undefined && S.tappe[0].bat.flat().includes(c.chi) ? "riv" : c.id === "gi" && c.rip && c.sc2 === undefined ? "gi2" : "").filter(k => k); /* le proposte che aspettano dall'anno prima */
  function lisNasce(T, S){ /* una storia nuova, o "" */
    const D = diaDati(), j = T.st, qui = T.av.map(a => a.nome), base = id => ({ id, s: lisOra(S), j }), L = [];
    if (!j) return "";
    const tocchi = lisDi("la") ? [] : D.r.filter(x => x.s === S.dia && typeof x.t === "number").flatMap(x => (x.c || []).filter(c => colpe(c[1]) && nuoCir(c[0]) && qui.includes(c[0])).map(c => [c[0], x.t]));
    if (tocchi.length){ const [chi, t] = tocchi[tocchi.length - 1]; L.push(Object.assign(base("la"), { chi, c: nuoCir(chi), t })); } /* passa davanti: puo' nascere solo dopo un contatto, e solo se corre con te */
    else {
      const g = gioNasce(S, j); if (g) L.push(Object.assign(base("gi"), g)); /* 1.5.5 (js/giornale.js) */
      if (!lisDi("be")){ const f = S.tappe[0].bat.flat().filter(n => n !== "*"), av = [0, 1, 2].map(() => f.splice(Math.floor(Math.random() * f.length), 1)[0]); L.push(Object.assign(base("be"), { av })); }
      if (!lisDi("ce")){ const cl = stClassifica(S), io = cl.find(x => x.id === "*").tot; L.push(Object.assign(base("ce"), { chi: cl.filter(x => qui.includes(x.id)).sort((a, b) => Math.abs(a.tot - io) - Math.abs(b.tot - io))[0].id })); }
    }
    if (!L.length || !AVV.riempie()) return "";
    const c = L[Math.floor(Math.random() * L.length)]; (D.conti = D.conti || []).push(c); return c.id;
  }
  function lisFrase(T, S){ /* la frase di questa tappa: una sola, e non insieme a quella di Lunardi */
    if (nuoRiga(T)) return ""; const ora = lisOra(S);
    const c = contiDi().find(c => !c.detto && (c.id === "la" ? c.veto : c.id === "be" ? c.s < ora && (c.fig || c.altro) : c.id === "ce" ? c.voce && (c.s < ora || c.j < T.st) : gioDice(c, ora, T)));
    if (!c) return ""; c.detto = 1; return c.id;
  }
  // ---- cosa ne viene ----
  function lisTappa(S, j, T){ /* da stChiudiTappa; T manca se hai lasciato la tappa */
    const mia = c => c && c.s === S.dia && c.j === j && c.sc && c.u === undefined, la = lisDi("la"), ce = lisDi("ce"); gioTappa(S, j, T); /* 1.5.5 */
    if (mia(la)){
      const tocco = diaDati().r.some(x => x.s === S.dia && x.t === j && (x.c || []).some(c => c[0] === la.chi && colpe(c[1])));
      la.u = tocco ? 0 : T ? 1 : -1; if (la.u > 0) la.nome = AVV.tira("lamentele", "siOk", "nome") ? 1 : 0;
      la.male = AVV.tira("lamentele", la.u > 0 ? "siOk" : "siKo", "male") ? 1 : 0;
    }
    if (mia(ce)){ const o = stOrdine(S, S.tappe[j]); ce.u = o.indexOf("*") < o.indexOf(ce.chi) ? 1 : 0; ce.riv = AVV.tira("cena", ce.u ? "siOk" : "siKo", "rivincita") ? 1 : 0; }
  }
  function lisMigliori(S, cl, m){ /* da migChiudi, dopo sfMigliori: sei il primo del Faro, ma c'e' chi non ha digerito le scuse; solo i primi migliori dopo quella stagione */
    const c = lisDi("la"); if (!c || !c.male || c.altro !== undefined || S.dia <= c.s) return; if (m.p[0] !== "*"){ c.altro = 0; return; }
    const x = cl.find(x => x.id !== "*" && nuoCir(x.id) === 0); c.altro = x && AVV.tira("lamentele", c.u > 0 ? "siOk" : "siKo", "altro") ? 1 : 0; c.as = S.dia; if (c.altro) m.p[0] = x.id;
  }
  const lisAltro = S => { const c = lisDi("la"); return c && c.altro && c.as === S.dia ? c : null; };
  // ---- le regate ----
  const lisAv = nome => { const S = progress.stagione; return { nome, liv: S.liv, ai: aiTratti(S.liv, rivaleTr(nome)), char: rivaleCar(nome) }; };
  const lisVento = () => ({ tri: false, giri: false, wind: Math.floor(Math.random() * 8) * 45, tws: 10 });
  function ivtNomi(S){ /* i piu' forti di altri circoli: il migliore del Molo Lungo, il migliore di Punta Serena e tre campioni di circoli che corrono altrove, come alla regata dei migliori */
    const flotta = S.tappe[0].bat.flat(), forte = L => L.reduce((a, n) => stForza(n) > stForza(a) ? n : a), altri = RIVALI_ZONALE.map(r => r[0]).filter(n => n !== NUO);
    return [...[1, 2].map(c => forte(flotta.filter(n => n !== "*" && nuoCir(n) === c))), ...[0, 1, 2].map(k => forte(altri.filter((n, i) => i % 3 === k && !flotta.includes(n))))];
  }
  const LIS_TIT = { benS: "La beneficenza", ivtS: "La regata a inviti", lafS: "Una regata col Fiocco", rivS: "La rivincita", posS: "La sfida per il posto" }; /* posS: js/giornale.js */
  function lisCorri(k){
    const S = progress.stagione; if (k === "laf"){ fioCorri("lafS"); return; }
    if (k === "be") contoCorri("benS", lisDi("be").av.map(lisAv), { regate: [Object.assign(lisVento(), { giri: true })] });
    else if (k === "ivt") contoCorri("ivtS", ivtNomi(S).map(lisAv), { lungo: true, regate: [lisVento()] });
    else contoCorri("rivS", [lisAv(lisDi("ce").chi)], { regate: [Object.assign(lisVento(), { giri: true })] });
  }
  const lisRc = T => Object.assign(tpRc(Object.assign({}, T, { tp: T.tp === "rivS" || T.tp === "posS" ? "sf" : "fio" })), { tp: T.tp, title: LIS_TIT[T.tp] }, T.tp === "benS" ? { up: TP_UP } : {});
  function lisArrivo(){ /* da contoArrivo */
    const k = tor.tp, me = R.boats[0]; if (k === "posS"){ spoArrivo(); return; } /* 1.5.5 */
    if (k === "rivS"){
      const c = lisDi("ce"), e = tpSfida(); if (c && c.riv && c.es === undefined){ c.es = { ok: e.ok, d: e.d }; saveProgress(); }
      tpScrivi(e.testo + " " + (e.ok ? "Ha pagato " + R.boats[1].name + ", per tutti. Ha chiesto lo sconto." : "Hai pagato per tutti. Hanno preso anche il dolce.")); return;
    }
    const x = tpRis(), p = 1 + torPunti(x.ris).filter((p, i) => i && p < x.pt).length;
    if (k === "benS"){
      const c = lisDi("be"), n = R.boats.length, posto = x.posto || n, t = R.boats.slice(1).find(b => (b.toccate || "").includes("t"));
      if (c && c.sc === undefined){ c.sc = 1; c.r = Object.assign({ p: posto }, t ? { t: t.name } : {}); const bene = posto < n && !t; c[bene ? "inv" : "fig"] = AVV.tira("beneficenza", bene ? "siOk" : "siKo", bene ? "invito" : "figura", { vinta: posto === 1 }) ? 1 : 0; saveProgress(); }
      tpScrivi(me.dsq ? "Squalificato: non hai fatto i giri di penalità." : x.posto ? posto + "° su " + n + "." : "Non sei arrivato in tempo."); return;
    }
    const c = lisDi(k === "lafS" ? "la" : "be"), campo = k === "lafS" ? "laf" : "ivt"; let testo = x.testo;
    if (c && c[k === "lafS" ? "nome" : "inv"] && c[campo] === undefined){
      c[campo] = { p, x: x.posto ? 0 : 1 };
      if (k === "ivtS" && x.posto){ if (p !== x.posto) testo += " Con le penalità sei " + p + "°."; const o = bacCoppa("inv", p); if (o){ bac().ultima = oggi(); testo += " Nuovo in bacheca: " + o + "."; } }
      saveProgress();
    }
    tpScrivi(testo);
  }
  // ---- le finestre ----
  const LIS_CAMPO = { la: ["la", "sc"], be: ["be", "sc"], ce: ["ce", "sc"], laf: ["la", "laf"], ivt: ["be", "ivt"], riv: ["ce", "es"], gi: ["gi", "sc"], gi2: ["gi", "sc2"] }; /* chi ha il posto: la riga, e il campo dove sta la risposta */
  const lisAperta = T => { const po = posDi(T), q = po && !T.ris.length && LIS_CAMPO[po.k], c = q && lisDi(q[0]); return c && c[q[1]] === undefined ? po.k : ""; };
  function lisNo(k){ /* la risposta e' no */
    const [id, campo] = LIS_CAMPO[k], c = lisDi(id); if (c[campo] !== undefined) return; c[campo] = 0;
    if (k === "la") c.ric = AVV.tira("lamentele", "no", "ricorda") ? 1 : 0;
    if (k === "ce") c.voce = AVV.tira("cena", "no", "voce") ? 1 : 0;
    if (k === "be"){ c.altro = AVV.tira("beneficenza", "no", "altro") ? 1 : 0; c.chi = c.av[Math.floor(Math.random() * 3)]; }
    if (id === "gi") gioNo(c, k); /* 1.5.5 */
    saveProgress();
  }
  function lisTesto(k, T){ /* [umore, testo, si', no, riga sotto] */
    const S = progress.stagione, c = lisDi(LIS_CAMPO[k][0]), tappa = "Tappa " + (T.st + 1) + "."; if (c.id === "gi") return gioTesto(c, k); /* 1.5.5 */
    if (k === "la") return ["serio", c.chi + " " + cirCon(c.c, "di") + " si lamenta di te: vi siete toccati alla tappa " + (c.t + 1) + ", e la colpa era tua. Vai a parlarci?", tpBot("lamSi", "Ci vado", "Prima della partenza."), tpBot("lamNo", "Lascio stare", "Si corre e basta.")];
    if (k === "be") return ["serio", "Domenica c'è una regata di beneficenza. Quattro barche, un giro, e mezzo paese sul molo a guardare. Per la classifica non conta. Vai?", tpBot("benSi", "Ci vado", "Regata corta, quattro barche."), tpBot("benNo", "Passo", "Si va alla tappa.")];
    if (k === "ce") return ["serio", c.chi + ": «Chi arriva dietro in questa tappa paga la cena. Ci stai?»", tpBot("cenSi", "Ci sto", "Conta la classifica della tappa."), tpBot("cenNo", "No, grazie", "Si corre e basta.")];
    if (k === "laf") return ["contento", c.chi + " ha fatto il tuo nome " + cirCon(c.c, "a") + ". Ti fanno provare il loro Fiocco, in una regata.", tpBot("lafSi", "Lo provo", "Una regata, sei barche col Fiocco."), tpBot("lafNo", "No, corro la tappa", tappa)];
    if (k === "ivt") return ["contento", "Alla beneficenza qualcuno ti ha guardato bene. C'è una regata a inviti: sei barche, i più forti di altri circoli. Una è per te.", tpBot("ivtSi", "Ci vado", "Una regata, con una coppa."), tpBot("ivtNo", "No, corro la tappa", tappa), "Con te: " + ivtNomi(S).join(", ") + "."];
    return ["serio", c.u ? c.chi + " vuole la rivincita, voi due soli. Chi perde paga la cena a tutto il circolo." : c.chi + " racconta ancora di quella cena. E ha di nuovo fame.", tpBot("rivSi", "Ci sto", "Inseguimento, due barche."), tpBot("rivNo", "No, corro la tappa", tappa)];
  }
  function lisMostra(T, nota){ /* al posto della finestra della tappa, finche' non hai risposto (e corso, se c'e' da correre) */
    const S = progress.stagione, k = lisAperta(T), [umore, testo, si, no, sotto] = lisTesto(k, T);
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Tappa ${T.st + 1} di ${ST_N}</h2><span>circolo ${TP_CIR[0]}</span></div>
      ${nota ? `<p class="manca">${nota}</p>` : ""}${ivnVolto(umore, [testo], tpDue(si, no))}${sotto ? `<p class="tor-leg">${sotto}</p>` : ""}
      <div class="row"><button id="lisChiudi">Chiudi</button></div>`;
    const [bSi, bNo] = document.querySelectorAll("#invBox .inv-due button"); /* nell'ordine in cui sono scritti */
    bSi.onclick = () => { if (k === "gi2"){ const c = lisDi("gi"); if (c.sc2 === undefined){ Object.assign(c, { sc2: 1, s2: lisOra(S), j2: T.st }); saveProgress(); } torMostra(nota); return; } /* 1.5.5 */
      if (k !== "la" && k !== "ce" && k !== "gi"){ lisCorri(k); return; } const c = lisDi(k); if (c.sc === undefined){ c.sc = 1; saveProgress(); } torMostra(nota); };
    bNo.onclick = () => { lisNo(k); torMostra(nota); };
    $("lisChiudi").onclick = () => { $("torDlg").close(); if (mode !== "menu") showMenu(); };
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
  function lisRighe(T){ /* nella finestra della tappa, prima della regata 1: la risposta alle tue scuse, o la frase di questa tappa */
    const S = progress.stagione, po = posDi(T), la = lisDi("la"), c = po && po.fr && lisDi(po.fr); if (!po) return [];
    const L = la && la.sc && la.s === S.dia && la.j === T.st ? [la.chi + ": «Va bene, è chiusa. Però in questa tappa stammi lontano.»"] : [], g = gioRiga(S, T.st); if (g) L.push(g); /* 1.5.5 */
    if (!c) return L;
    return [...L, c.id === "gi" || c.id === "pm" ? gioFrase(c, T) : c.id === "la" ? cirCon(c.c, "") + " cercava qualcuno per una regata col Fiocco. " + c.chi + " ha detto: chiunque, ma non te."
      : c.id === "ce" ? c.chi + " dice in giro che non te la sei sentita."
      : c.altro ? "Alla regata a inviti va " + c.chi + ". Alla beneficenza c'era."
      : "C'era una regata a inviti, e il posto era quasi tuo. Poi uno ha chiesto: ma non è chi " + (c.r.t ? "alla beneficenza prese in pieno " + c.r.t : "arrivò ultimo alla beneficenza") + "? Maledetto quel giorno."];
  }
  const lisSopra = T => { const L = [nuoRiga(T), ...lisRighe(T)].filter(x => x); return L.length ? ivnVolto("serio", L) : ""; };
  function lisDetta(S, j){ /* com'e' finita la storia della tappa j, "" se non ce n'era */
    const g = S && diaSi() && S.corta && gioDetta(S, j); if (g) return g; /* 1.5.5 */
    const x = S && diaSi() && S.corta && [lisDi("la"), lisDi("ce")].find(c => c && c.sc && c.s === S.dia && c.j === j); if (!x) return "";
    return x.id === "la" ? (x.u === 0 ? x.chi + ": «Ti avevo chiesto una cosa sola.»" : "") : x.u ? "La cena la paga " + x.chi + "." : "Stasera paghi tu.";
  }
  function lisFine(T){ /* nella finestra della tappa finita; dopo «Ritirati dalla tappa» la frase esce nel «Circuito» (torRit) */
    const t = T.fine ? lisDetta(progress.stagione, T.st) : ""; return t ? `<p class="st-p" id="lisFine" style="margin-top:-6px"><b>${t}</b></p>` : ""; /* senza il volto: con la nota e quattro premi in bacheca usciva di 51 px */
  }
