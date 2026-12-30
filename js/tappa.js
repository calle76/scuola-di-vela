// Scuola di vela, tappa.js — La tappa di prova (voce 224, docs/PROPOSTA-SCELTE-CARRIERA.md §4): due regate a 24 barche con le scelte prima, la sfida a inseguimento e un finale che cambia. Solo nella versione di prova (tpSi).
  // ======================================================================
  // TAPPA DI PROVA
  // ======================================================================
  /* progress.tp = { f: fase, pr: la proposta prima della regata 2 ("sf" o "campo"), av: [23 rivali { nome, ai, char, liv, c }], g: [le due regate], ris: [risultati nella forma del torneo], prova: la prova consigliata dal Coach, prima: il suo tempo di prima,
     fatta: 1 se rifatta, acc: 1 sfida accettata / 0 no, sf: { r: indice del rivale, ok, d: secondi di vantaggio }, campo: [tempi, al piu' TP_TENTA], lato: quello che dice il Maestro (1 destra, -1 sinistra, 0 non lo sa),
     sa: 0 il Faro non sa niente, 1 lo sa prima della regata 2, 2 lo sa dopo; off: 1 il Molo offre il Fiocco; altro: 1 il Faro manda un altro; fatte: { mig, fio } le regate finali }.
     Fasi: a (il Coach) -> r1 -> b (la scelta) -> sf o campo -> r2 -> fine. Ogni caso si sorteggia una volta e si salva subito: ricaricando la pagina l'esito e' lo stesso.
     Le regate usano la strada dell'allenamento (tor.all, startRace("a")): niente torneo, stagione, record, diario. Chi non e' ancora arrivato quando il giocatore finisce prende il posto che ha
     in quel momento (semplificazione dichiarata: simulare 23 barche fino in fondo terrebbe ferma la pagina). Una regata lasciata dal menu si rifa' da capo.
     Numeri: ipotesi nostre. TP_VANT e TP_LENTA: vantaggio nell'inseguimento, metri, e lentezza del rivale, gradi; misurati (sperimentale/voce-224/misura_sfida.py). */
  const TP_CIR = ["Faro Vecchio", "Molo Lungo", "Punta Serena", "Secca", "Due Gabbiani", "Cala Bigia"]; /* nomi inventati, cercati il 29 dicembre 2026: nessun circolo vero trovato */
  let TP_VANT = 20, TP_LENTA = 10; /* la barca del rivale nella sfida e' piu' lenta: di bolina va piu' larga di TP_LENTA gradi (nella pursuit race vera parte prima la barca piu' lenta, F256). Con due barche uguali chi parte dietro vince solo 5-8 volte su 40 */
  const TP_TENTA = 2, TP_UP = 250; /* quanto spesso il Maestro indovina il lato, il Faro lo viene a sapere, il Molo offre: schede «campo» e «sfida» di js/avvenimenti.js */
  const tpSi = () => PROVA && !LAB;
  let tpProva = false, tpStag = false; /* una prova della Scuola aperta dalla tappa: finita, si torna qui; tpStag: aperta da una tappa della stagione (js/posti.js) */
  const tpDi = () => progress.tp;
  function tpNuova(){
    const e = livMisti(23), nomi = torScegli(23), seq = [];
    for (let i = 0; i < 24; i++) seq.push((i + 1) % 6); /* i circoli a turno, prima agli esperti: ognuno ne ha almeno uno; l'ultimo posto del Faro (0) e' del giocatore */
    seq.splice(23, 1);
    const ord = e.map((l, i) => i).sort((a, b) => (e[a] === "esperti" ? 0 : 1) - (e[b] === "esperti" ? 0 : 1) || a - b), cir = {}; ord.forEach((i, k) => { cir[i] = seq[k]; });
    const av = nomi.map((nome, i) => ({ nome, ai: aiTratti(e[i], rivaleTr(nome)), char: rivaleCar(nome), liv: e[i], c: cir[i] }));
    const vento = () => ({ wind: Math.floor(Math.random() * 8) * 45, tws: Math.random() < 0.5 ? 10 : 12 });
    const P = tpDebole(), pr = progress.tp && progress.tp.pr !== "campo" ? "campo" : "sf"; /* 1.4.97 (Ale: «non sprecherei opzioni usandone due alla volta»): una proposta per tappa, si' o no, a turno */
    progress.tp = { f: "a", pr, av, g: [vento(), Object.assign(vento(), { giorn: "gira", verso: Math.random() < 0.5 ? 1 : -1 })], ris: [], prova: P, prima: progress.best[recK("m" + P)] || 0, campo: [], fatte: {} };
    saveProgress(); return progress.tp;
  }
  function tpDebole(){ /* la prova della Scuola piu' lontana dall'oro; una mai fatta viene prima */
    const v = M_SCUOLA.map(i => { const b = progress.best[recK("m" + i)]; return { i, q: b ? b / MISSIONS[i].bands[0] : 9 }; });
    return v.reduce((a, x) => x.q > a.q ? x : a).i;
  }
  // ---- conti ----
  const tpChi = (t, i) => i ? t.av[i - 1].nome : "Tu", tpCir = (t, i) => i ? t.av[i - 1].c : 0;
  const tpClass = t => torSerie(t.ris);
  const tpPrimo = (t, c) => tpClass(t).find(x => tpCir(t, x.i) === c).i; /* la prima barca di un circolo */
  // ---- le regate ----
  function tpTorneo(k){ /* un allenamento con dentro la regata k della tappa */
    const t = tpDi(), base = { ver: VERSIONE, all: true, tp: k, n: 1, ris: [], liv: "misti", lungo: true };
    const g = k === "r1" ? t.g[0] : k === "r2" ? t.g[1] : t.gf || (t.gf = { wind: Math.floor(Math.random() * 8) * 45, tws: 10 });
    const scelti = k === "sf" ? [t.sf.r] : k === "mig" ? [1, 2, 3, 4, 5].map(c => tpPrimo(t, c)) : k === "fio" ? tpClass(t).map(x => x.i).filter(i => i && tpCir(t, i)).slice(0, 5) : t.av.map((a, i) => i + 1);
    return Object.assign(base, { fio: k === "fio", lungo: k !== "sf", av: scelti.map(i => t.av[i - 1]), regate: [Object.assign({ tri: false, giri: k === "sf" }, g, k === "sf" ? { giorn: undefined } : {})] });
  }
  const TP_TIT = { r1: "Tappa, regata 1 di 2", r2: "Tappa, regata 2 di 2", sf: "La sfida", mig: "La regata dei migliori", fio: "Una regata col Fiocco" };
  function tpRc(T){ /* da torRc */
    const g = T.regate[0], sf = T.tp === "sf";
    return { tp: T.tp, title: TP_TIT[T.tp], fiocco: !!T.fio, all: true, tor: true, wind: g.wind, tws: g.tws, gusts: 1, shifts: true, giri: !!g.giri, precedenze: true, segnali: !sf, tri: false,
      giorn: T.tp === "r2" ? g.giorn : undefined, versoG: T.tp === "r2" ? g.verso : undefined, up: sf ? TP_UP : LATO_BAS, lungo: !!T.lungo, unGiro: true, ins: sf ? TP_VANT : 0, v214: T.av.length === 23 };
  }
  function tpCorri(k){ const t = tpDi(); allen = tpTorneo(k); allFio = k === "fio"; saveProgress(); $("torDlg").close(); openItem(["r", "a"]); if (t.f === "a") t.f = "r1"; saveProgress(); }
  function tpInsegui(vant){ /* da startRace: si parte gia' di bolina, il rivale davanti di vant metri verso il vento */
    const me = R.boats[0], b = R.boats[1];
    [[me, 0], [b, vant]].forEach(([x, m]) => { const [px, py] = fromWF(m ? -2 : 2, -2 - m); Object.assign(x.S, { x: px, y: py, h: norm360(windAt(px, py).twd - 48), u: 1.8, vl: 0, r: 0, boomSide: -1, latoV: 0, prevSide: 1, prevBoom: -1 }); x.leg = 1; x.tLinea = 0; x.prevWY = -2 - m; x.ctl.sheet = 0.1; });
    b.side = 1; b.ai.up += TP_LENTA; R.t = 0; R.phase = "race"; R.rotta = false; R.ins = true;
  }
  const tpInsRiga = () => tpNome(R.boats[1].name) + " parte davanti a te, già di bolina: la sua barca è un po' più lenta della tua. Se arrivi prima, hai vinto la sfida.";
  const tpNome = n => escH(n);
  function tpRis(){ /* l'arrivo di una regata da sola: chi naviga ancora prende il posto di quel momento */
    const me = R.boats[0], fila = ranking(), ult = Math.max(0, R.t, ...R.boats.map(b => b.fin || 0)); let q = ult;
    const riga = new Map(fila.map(b => [b, { fin: b.fin !== null && !b.dsq ? Math.round(b.fin * 10) / 10 : b.dnf || b.dsq ? null : Math.round((q += 1) * 10) / 10, pp: b.pp || 0 }]));
    const ris = R.boats.map(b => riga.get(b)), pt = torPunti(ris)[0], posto = ris[0].fin === null ? 0 : 1 + ris.filter(r => r.fin !== null && r.fin < ris[0].fin).length;
    return { ris, pt, posto, testo: (posto ? "Arrivato " + posto + "° su " + ris.length + " in " + fmtTime(Math.round(me.fin)) + "." + (me.pp ? penFrase(posto) : "") : me.ret ? "Ti sei ritirato." : "Non sei arrivato entro la finestra d'arrivo.") + " " + ptTesto(pt).replace(/^./, c => c.toUpperCase()) + "." };
  }
  function tpScrivi(testo){ $("rDone").hidden = false; $("rTor").hidden = false; $("rRet").hidden = true; $("hint").hidden = true; $("rDoneText").textContent = testo; }
  function tpSfida(){ /* com'e' finito l'inseguimento: serve anche alla stagione (js/conti.js) */
    const me = R.boats[0], b = R.boats[1], ok = me.fin !== null && !me.dsq && (b.fin === null || b.dsq || me.fin < b.fin);
    const pb = b.fin === null ? strada(b) : null, tb = pb === null ? null : quando(me, pb), d = me.fin === null ? null : b.fin !== null ? b.fin - me.fin : tb === null ? null : me.fin - tb; /* secondi fra me e il rivale; se naviga ancora, quanto tempo fa ero dov'e' lui adesso, come il distacco in regata */
    const testo = (ok ? "Sfida vinta: " : "Sfida persa: ") + (me.dsq ? "non hai fatto i giri di penalità" : b.dsq ? b.name + " non ha fatto i giri di penalità" : (ok ? "hai preso " : "non hai preso ") + b.name + (d === null ? "" : ", per " + Math.max(1, Math.round(Math.abs(d))) + " s")) + ".";
    return { testo, ok: ok ? 1 : 0, d: ok && !b.dsq && d !== null ? Math.round(d) : 0 };
  }
  function tpArrivo(){ /* da updateRace, al posto di allArrivo */
    const t = tpDi(), k = tor.tp, me = R.boats[0]; let testo;
    if (k === "sf"){
      const e = tpSfida(); testo = e.testo;
      if (t.f === "sf"){ Object.assign(t.sf, { ok: e.ok, d: e.d }); tpVoci(t); t.f = "r2"; }
    } else {
      const x = tpRis(), { ris, pt, posto } = x; testo = x.testo;
      if (k === "r1" && t.f === "r1"){ t.ris[0] = ris; t.sf = { r: tpPrimo(t, 1) }; t.f = "b"; }
      else if (k === "r2" && t.f === "r2"){ t.ris[1] = ris; tpFine(t); t.f = "fine"; }
      else if (k === "mig" || k === "fio"){ if (!t.fatte[k]) t.fatte[k] = { p: 1 + torPunti(ris).filter((p, i) => i && p < pt).length, x: posto ? 0 : 1 }; }
    }
    saveProgress(); tpScrivi(testo);
  }
  // ---- il caso: si sorteggia una volta sola ----
  function tpVoci(t){ /* dopo la sfida: il Faro lo viene a sapere? */
    const k = t.sf.ok ? "siOk" : "siKo"; t.sa = !AVV.tira("sfida", k, "saputo") ? 0 : AVV.tira("sfida", k, "prima").v;
  }
  function tpFine(t){
    const x = { posTappa: tpClass(t).findIndex(x => x.i === 0) + 1, netta: t.sf.d >= 10 }, k = t.sf.ok ? "siOk" : "siKo"; /* netta: sfida vinta con almeno 10 s */
    t.off = t.acc && AVV.tira("sfida", k, "offerta", x) ? 1 : 0;
    t.altro = t.acc && t.sa && AVV.tira("sfida", k, "altro", x) ? 1 : 0; /* a chi va forte il circolo perdona di piu' */
  }
  const tpLato = (tempi, verso) => tempi.length ? verso * (AVV.tira("campo", "si", "lato", { medaglia: medalOf(2, Math.min(...tempi)) }).b > 0 ? 1 : -1) : 0; /* il lato che il Maestro crede, dal migliore dei tentativi in «Risalire il vento» */
  const tpLatoTesto = l => "Credo che oggi il vento giri a " + (l > 0 ? "destra" : "sinistra") + ".", tpCampoTesto = n => "Risali il vento e guarda come gira. " + (n ? "Un tentativo l'hai fatto." : "Hai due tentativi.");
  function tpDice(t){ t.lato = tpLato(t.campo, t.g[1].verso); }
  const tpMig = t => tpPrimo(t, 0) === 0 && !t.altro; /* la regata dei migliori e' tua */
  // ---- le prove della Scuola aperte da qui ----
  function tpApriProva(i, st = false){ $("torDlg").close(); tpProva = true; tpStag = st; openItem(["m", i]); }
  function tpProvaFatta(sec, aiuto){ /* da updateMission: tempo della prova, coi giri mancati */
    if (tpProva && tpStag) return posProvaFatta(sec, aiuto);
    const t = tpDi(); if (!tpProva || !t) return ""; if (aiuto) return t.f === "campo" ? " Per il Maestro è un tentativo che non conta." : "";
    if (t.f === "a" && missionIdx === t.prova){ t.fatta = t.fatta ? Math.min(t.fatta, sec) : sec; saveProgress(); return ""; }
    if (t.f === "campo" && missionIdx === 2 && t.campo.length < TP_TENTA){ t.campo.push(sec); saveProgress(); return t.campo.length < TP_TENTA ? " Hai ancora un tentativo." : " Il Maestro ha visto abbastanza."; }
    return "";
  }
  function tpTorna(){ /* «Torna alla tappa» dalla prova */
    const t = tpDi(); tpProva = false; if (tpStag){ posTorna(); return; } if (t && t.f === "campo" && t.campo.length) tpCampoFine(t);
    showMenu(); tpApri();
  }
  // ---- le finestre ----
  const tpCampoFine = t => { tpDice(t); t.f = "r2"; saveProgress(); };
  function tpApri(){ const t = tpDi() || tpNuova(); if (t.f === "campo" && t.campo.length >= TP_TENTA) tpCampoFine(t); tpMostra(); }
  const tpBot = (id, a, b) => `<button id="${id}"><b>${a}</b><small>${b}</small></button>`;
  const tpDue = (x, y) => `<div class="inv-due">${x}${y}</div>`;
  function tpTabella(t){ /* i primi tre, i compagni di circolo e io */
    const cl = tpClass(t), P = t.ris.map(torPunti);
    const righe = cl.map((x, n) => ({ x, n })).filter(({ x, n }) => n < 3 || tpCir(t, x.i) === 0);
    return `<table class="tor st"><thead><tr><th></th><th>Barca</th><th>Circolo</th>${P.map((p, j) => `<th>R${j + 1}</th>`).join("")}<th>Totale</th></tr></thead><tbody>${righe.map(({ x, n }) => `<tr class="${x.i ? "" : "me"}"><td>${n + 1}°</td><td>${escH(x.i ? tpChi(t, x.i) : mioNome())}</td><td>${TP_CIR[tpCir(t, x.i)]}</td>${P.map(p => `<td>${fmtPt(p[x.i])}</td>`).join("")}<td><b>${fmtPt(x.tot)}</b></td></tr>`).join("")}</tbody></table>
      <p class="tor-leg">I primi tre e il tuo circolo. Chi navigava ancora quando hai finito ha il posto di quel momento.</p>`;
  }
  function tpProvaTesti(t){
    const m = MISSIONS[t.prova], b = t.prima, d = b - m.bands[0];
    return !b ? "«" + m.title + "»: di questa prova non ho un tuo tempo. La facciamo prima della regata?" : d > 0 ? "«" + m.title + "» è la prova dove sei più lontano dall'oro: ti mancano " + fmtTime(d) + ". La rifacciamo?" : "Hai l'oro in tutte le prove. «" + m.title + "» è quella presa più di misura. La rifacciamo?";
  }
  function tpEsito(t){ /* le righe del finale: qui, e solo qui, si legge da dove viene */
    const L = [], primo = tpPrimo(t, 0), cl = tpClass(t), pt = i => cl.find(x => x.i === i).tot, F = TP_CIR[0], M = TP_CIR[1];
    if (t.acc && t.sa) L.push("Il " + F + " " + (t.sa === 2 ? "ha saputo della sfida col " + M + "." : "sapeva della sfida col " + M + ".") + (primo === 0 ? (t.altro ? " Alla regata dei migliori manda " + escH(tpChi(t, cl.filter(x => tpCir(t, x.i) === 0 && x.i)[0].i)) + "." : " Non vuole perderti: alla regata dei migliori ci vai tu.") : ""));
    else if (primo === 0) L.push("Sei il primo del " + F + ": alla regata dei migliori ci vai tu.");
    if (primo !== 0) L.push("Alla regata dei migliori va " + escH(tpChi(t, primo)) + (pt(0) - pt(primo) > 0 ? ": ti è davanti di " + ptTesto(pt(0) - pt(primo)) + "." : ": siete a pari punti, ma vince lo spareggio."));
    if (t.off) L.push(t.sf.ok ? "Il " + M + " si ricorda della sfida: ti fanno provare il loro Fiocco in una regata." : "Il " + M + " ti fa provare il suo Fiocco. Hai perso la sfida, ma gli è piaciuto come hai corso.");
    return L;
  }
  function tpMostra(){
    const t = tpDi(), F = TP_CIR[0], M = TP_CIR[1], riv = t.sf ? escH(tpChi(t, t.sf.r)) : ""; let corpo = "", sotto = "";
    const chiudi = `<button id="tpChiudi">Chiudi</button>`, go = (id, x) => `<button class="primary" id="${id}">${x}</button>`;
    if (t.f === "a"){
      if (!t.fatta){ t.prova = tpDebole(); t.prima = progress.best[recK("m" + t.prova)] || 0; saveProgress(); } /* i tempi di oggi, se intanto le prove sono state rifatte dal menu */
      corpo = `<p>Corri per il circolo ${F}. In acqua 24 barche di sei circoli, due regate da un giro.</p>` + (t.fatta ? ivnVolto(!t.prima || t.fatta < t.prima ? "contento" : "serio", ["Oggi " + fmtTime(t.fatta) + (t.prima ? ", prima " + fmtTime(t.prima) : "") + ". Adesso si corre."])
        : ivnVolto("serio", [tpProvaTesti(t)], tpDue(tpBot("tpProvaGo", t.prima ? "La rifaccio" : "La faccio", "Prova " + (t.prova + 1) + ", quante volte vuoi."), tpBot("tpGo", "Corro e basta", "Regata 1."))));
      sotto = t.fatta ? go("tpGo", "Corri la regata 1") : "";
    } else if (t.f === "r1") sotto = go("tpGo", "Corri la regata 1");
    else if (t.f === "b"){
      corpo = tpTabella(t) + ivnVolto("serio", [t.pr === "campo" ? "Prima della seconda usciamo a provare il campo?" : "Il " + M + " ti ha visto in regata. Ti sfida: tu contro il loro migliore, " + riv + "."],
        tpDue(t.pr === "campo" ? tpBot("tpCampo", "Provo il campo", "Risalire il vento, col Maestro.") : tpBot("tpSfida", "Accetto la sfida", "Inseguimento, due barche."), tpBot("tpNo", "Corro e basta", "Regata 2.")));
    } else if (t.f === "sf") corpo = ivnVolto("serio", [riv + " ti aspetta."]), sotto = go("tpSfGo", "Corri la sfida");
    else if (t.f === "campo") corpo = ivnVolto("serio", [tpCampoTesto(t.campo.length)]), sotto = go("tpCampoGo", "Prova il campo") + `<button id="tpBasta">Basta così</button>`;
    else if (t.f === "r2"){
      const v = t.acc ? [t.sf.ok ? "Hai preso " + riv + "." : "Non hai preso " + riv + ".", t.sa === 1 ? "Il " + F + " ha saputo della sfida col " + M + ". Per ora non hanno detto niente." : ""] : [t.lato ? tpLatoTesto(t.lato) : ""];
      corpo = tpTabella(t) + ivnVolto("serio", [...v, "Tocca alla seconda."]); sotto = go("tpGo2", "Corri la regata 2");
    } else {
      const E = tpEsito(t), mig = tpMig(t), pos = tpClass(t).findIndex(x => x.i === 0) + 1, es = (k, n) => t.fatte[k] ? n + ": " + (t.fatte[k].x ? "non sei arrivato." : t.fatte[k].p + "° su 6.") : "";
      corpo = tpTabella(t) + ivnVolto(mig || t.off ? "contento" : "serio", [pos + "° nella tappa.", ...E, es("mig", "Regata dei migliori"), es("fio", "Regata col Fiocco")]);
      sotto = (mig && !t.fatte.mig ? go("tpMig", "Corri la regata dei migliori") : "") + (t.off && !t.fatte.fio ? go("tpFio", "Corri col Fiocco") : "") + `<button id="tpDaCapo">Tappa nuova</button>`;
    }
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Tappa di prova</h2><span>circolo ${F}</span></div>${corpo}<div class="row">${sotto}${chiudi}</div>`;
    const su = (id, f) => { if ($(id)) $(id).onclick = f; };
    su("tpProvaGo", () => tpApriProva(t.prova)); su("tpGo", () => tpCorri("r1")); su("tpGo2", () => tpCorri("r2")); su("tpSfGo", () => tpCorri("sf")); su("tpCampoGo", () => tpApriProva(2)); su("tpMig", () => tpCorri("mig")); su("tpFio", () => tpCorri("fio"));
    su("tpSfida", () => { t.acc = 1; t.f = "sf"; saveProgress(); tpMostra(); }); su("tpCampo", () => { t.acc = 0; t.f = "campo"; saveProgress(); tpMostra(); });
    su("tpNo", () => { t.acc = 0; t.f = "r2"; saveProgress(); tpMostra(); });
    su("tpBasta", () => { tpCampoFine(t); tpMostra(); });
    su("tpDaCapo", () => { tpNuova(); tpMostra(); }); su("tpChiudi", () => { $("torDlg").close(); if (mode !== "menu") showMenu(); });
    const st = document.querySelector("#goTp .state"); if (st) st.textContent = tpStato();
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
  const tpStato = () => { const t = tpDi(); return !t ? "da cominciare" : t.f === "fine" ? "finita: guarda com'è andata" : t.f === "a" || t.f === "r1" ? "regata 1" : t.f === "r2" ? "regata 2" : "fra le due regate"; };
