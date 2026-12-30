// Scuola di vela, nuovo.js — Il circolo e il nuovo che ti segue (voce 224, docs/PROPOSTA-SCELTE-CARRIERA.md §1 septies): solo nella stagione della versione di prova.
  // ======================================================================
  // IL NUOVO
  // ======================================================================
  /* 1.4.97, idee di Ale (29 dicembre 2026): tu e i rivali appartenete a un circolo; arriva uno nuovo che vuole venirti dietro, si' o no, una proposta sola. Se dici si' uscite in due, tu davanti: devi farti seguire
     fino all'arrivo. Se ti perde hai fallito; se dici di no e' lo stesso; se impara le conseguenze sono altre, e arrivano l'anno dopo. progress.diario.nuo = { sc: 1 si' / 0 no (manca = da chiedere),
     u: 1 ti ha seguito fino in fondo / 0 no (manca = da correre), es: "cresce" / "molo" / "resta" (manca = la stagione non e' finita), m: 1 se il Molo ha preso uno a cui avevi insegnato,
     vista: la tappa in cui la riga dell'anno dopo e' stata letta, -1 dalla stagione seguente }. L'esito si sorteggia una volta sola e si salva. Delle conseguenze prima non si dice niente; se resta com'era il gioco tace.
     Semplificazione: un'uscita lasciata dal menu si rifa' da capo, come la sfida (js/tappa.js) */
  const NUO = "Davide Lunardi"; /* gia' nella flotta: «ex canottiere, alla vela da poco» */
  const NUO_CIR = { "Andrea Tosi": 0, "Valentina Sartori": 0, "Giorgio Pellegrini": 1, "Chiara Benedetti": 1, "Luca Ravasi": 1, "Stefano Valli": 1, "Federica Marchi": 2, "Anna Corradini": 2, "Alice Barbieri": 2, "Riccardo Bassi": 2 }; /* tre circoli da quattro, i primi tre nomi di TP_CIR; chi non e' qui corre per il Faro Vecchio, come te */
  /* ipotesi nostre. In acqua: parte NUO_VANT m dietro; oltre NUO_D m per NUO_PERSO s ti ha perso (misurati: sperimentale/voce-224/misura_nuovo.py); punta a dove eri NUO_SCIA s prima; a meno di
     NUO_DIETRO m rallenta. Quanto spesso cresce, e per chi: scheda «nuovo» di js/avvenimenti.js */
  const NUO_VANT = 15, NUO_PERSO = 10, NUO_SCIA = 5, NUO_DIETRO = 10; let NUO_D = 45;
  const nuoDi = () => (diaSi() && progress.diario && progress.diario.nuo) || null;
  const nuoCir = id => id === NUO && (nuoDi() || {}).es === "molo" ? 1 : NUO_CIR[id] || 0;
  const nuoForte = () => { const N = nuoDi(); return !!N && (N.es === "cresce" || N.es === "molo"); };
  // ---- la stagione ----
  function nuoStagione(){ /* da ivnStagione, prima di sorteggiare le batterie: il dodicesimo iscritto e' lui */
    if (ivnChiusa(progress.stagione)) ivnRiga(progress.stagione); /* la storia di quest'inverno va scritta prima di guardare i conti aperti */
    const D = diaDati(), u = (D.inv || [])[(D.inv || []).length - 1]; nuoDecidi(); spoStagione(); /* 1.5.5 */
    if (D.dod !== NUO && !(u && u.r && u.r === D.dod) && !lisSospesa(D.dod)) D.dod = NUO; /* in una carriera di prima aspetta un anno se c'e' un conto aperto col dodicesimo di allora */
    if (D.dod === NUO && !D.nuo){ rivaleTr(NUO); progress.rivali[NUO].tr = [2, 2]; D.nuo = {}; }
    if (D.nuo && D.nuo.vista !== undefined) D.nuo.vista = -1; /* la riga vale solo l'anno dopo */
    saveProgress();
  }
  function nuoBatterie(S){ /* alla prima e alla terza tappa e' con te: nella stagione in cui si presenta e in quella dopo */
    const N = nuoDi(); if (!N || N.vista !== undefined || N.es === "resta") return S;
    [0, 2].forEach(j => { const [mia, altra] = S.tappe[j].bat, k = altra.indexOf(NUO); if (k >= 0){ const i = 1 + Math.floor(Math.random() * (mia.length - 1)); [mia[i], altra[k]] = [altra[k], mia[i]]; } });
    return S;
  }
  function nuoAv(T, S){ /* da torNuovo: come va in acqua, da nuovo o da cresciuto */
    const N = nuoDi(), k = T.av.findIndex(a => a.nome === NUO); if (!N || !S || !S.corta || k < 0) return T;
    const liv = nuoForte() ? "esperti" : "principianti"; Object.assign(T.av[k], { liv, ai: aiTratti(liv, rivaleTr(NUO)) }); return T;
  }
  // ---- il caso: si sorteggia una volta sola ----
  function nuoDecidi(){ /* a stagione finita, o lasciata */
    const N = nuoDi(), S = progress.stagione; if (!N || N.sc === undefined || N.sc && N.u === undefined || N.es || S && !S.fine || finAttesa()) return;
    const k = N.u ? "siOk" : N.sc ? "siKo" : "no", a = N.u && !AVV.tira("nuovo", k, "impara") ? null : AVV.tira("nuovo", k, "circolo"); /* js/avvenimenti.js */
    N.es = !a ? "resta" : a.fa === "cresceMolo" ? "molo" : "cresce";
    if (N.u && N.es === "molo") N.m = 1;
    if (nuoForte()){ rivaleTr(NUO); progress.rivali[NUO].tr = [0, 0]; }
    saveProgress();
  }
  // ---- l'uscita in due ----
  function nuoCorri(){ /* come la sfida: un allenamento con dentro un giro corto */
    allen = { ver: VERSIONE, all: true, tp: "nuo", n: 1, ris: [], liv: "principianti", lungo: false, regate: [{ tri: false, giri: true, wind: Math.floor(Math.random() * 8) * 45, tws: 10 }],
      av: [{ nome: NUO, liv: "principianti", ai: aiTratti("principianti", rivaleTr(NUO)), char: rivaleCar(NUO) }] };
    allFio = false; $("torDlg").close(); openItem(["r", "a"]);
  }
  const nuoRc = T => ({ tp: "nuo", title: "Fuori con " + NUO, fiocco: false, all: true, tor: true, wind: T.regate[0].wind, tws: T.regate[0].tws, gusts: 1, shifts: true, giri: true, precedenze: true, segnali: false, tri: false,
    up: TP_UP, lungo: false, unGiro: true, ins: NUO_VANT, v214: false });
  function nuoInsegui(){ /* da startRace: gia' di bolina, lui dietro */
    const me = R.boats[0], b = R.boats[1]; tpInsegui(0); b.ai.up -= TP_LENTA; const [x, y] = fromWF(-2, NUO_VANT); Object.assign(b.S, { x, y }); b.prevWY = NUO_VANT; Object.assign(b, { segue: true, nuoL: 0, leg: 1 }); me.leg = 1;
  }
  const nuoInsRiga = () => "Uscite in due: tu davanti, " + NUO + " dietro. Fatti seguire fino all'arrivo: se resta a più di " + NUO_D + " metri per " + NUO_PERSO + " secondi ti ha perso.";
  const nuoLontano = b => Math.hypot(R.boats[0].S.x - b.S.x, R.boats[0].S.y - b.S.y);
  function nuoConta(b, dt){ /* da stepAI: ti sta perdendo? */
    const me = R.boats[0], d = nuoLontano(b); if (avIn || me.fin !== null || me.dnf) return;
    if ((b.nuoP = (b.nuoP || 0) - dt) <= 0){ b.nuoP = 0.5; (b.nuoS = b.nuoS || []).push({ x: me.S.x, y: me.S.y }); if (b.nuoS.length > NUO_SCIA * 2) b.nuoS.shift(); }
    const prima = b.nuoL; b.nuoL = d > NUO_D ? prima + dt : 0;
    if (!prima && b.nuoL) toast(NUO + " ti sta perdendo"); else if (d > NUO_D * 0.65 && !b.nuoA && !b.nuoL){ b.nuoA = true; toast(NUO + " resta indietro"); } else if (d < NUO_D * 0.45) b.nuoA = false;
    if (b.nuoL >= NUO_PERSO) me.dnf = true; /* finita qui */
  }
  const nuoMeta = b => R.boats[0].fin === null && b.nuoS && b.nuoS[0]; /* dove eri NUO_SCIA s fa */
  const nuoFrena = b => R.boats[0].fin === null && nuoLontano(b) < NUO_DIETRO; /* resta dietro */
  function nuoArrivo(){ /* da updateRace, al posto di tpArrivo */
    const N = nuoDi(), ok = R.boats[0].fin !== null; if (N && N.sc && N.u === undefined){ N.u = ok ? 1 : 0; saveProgress(); }
    tpScrivi(ok ? NUO + " ti ha seguito fino in fondo, in " + fmtTime(Math.round(R.boats[0].fin)) + "." : NUO + " ti ha perso.");
  }
  // ---- le finestre ----
  const nuoNoto = () => { const r = (progress.rivali || {})[NUO]; return !!(r && r.st && r.st.n); }; /* avete gia' corso insieme, in una carriera cominciata prima */
  const nuoTappa = T => { const S = progress.stagione; return nuoDi() && S && S.corta && !S.fine && T && T.st !== undefined && !T.ris.length && !T.fine && T.av.some(a => a.nome === NUO) ? S : null; };
  const nuoChiede = T => !!nuoTappa(T) && (nuoDi().sc === undefined || !!nuoDi().sc && nuoDi().u === undefined);
  function nuoMostra(T, nota){ /* al posto della finestra della tappa, finche' non hai risposto */
    const b = (id, a, x) => `<button id="${id}"><b>${a}</b><small>${x}</small></button>`;
    const va = !!nuoDi().sc; /* ha detto di si', l'uscita e' da fare */
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Tappa ${T.st + 1} di ${ST_N}</h2><span>circolo ${TP_CIR[0]}</span></div>
      ${nota ? `<p class="manca">${nota}</p>` : ""}${va ? ivnVolto("serio", [NUO + " ti aspetta in acqua."]) : ivnVolto("serio", [(nuoNoto() ? NUO + ", del tuo circolo, è alla vela da poco." : "C'è uno nuovo al " + TP_CIR[0] + ", il tuo circolo: " + NUO + ", ex canottiere, alla vela da poco.") + " Prima della tappa vuole uscire con te e venirti dietro."],
        `<div class="inv-due">${b("nuoSi", "Lo porto fuori", "Due barche, un giro corto: fatti seguire fino in fondo.")}${b("nuoNo", "No, corro e basta", "Tappa " + (T.st + 1) + ".")}</div>`)}
      <div class="row">${va ? `<button class="primary" id="nuoGo">Uscite in due</button>` : ""}<button id="nuoChiudi">Chiudi</button></div>`;
    const sc = v => () => { const N = nuoDi(); if (N.sc === undefined){ N.sc = v; saveProgress(); } torMostra(nota); };
    if (va) $("nuoGo").onclick = nuoCorri; else { $("nuoSi").onclick = sc(1); $("nuoNo").onclick = sc(0); }
    $("nuoChiudi").onclick = () => { $("torDlg").close(); if (mode !== "menu") showMenu(); };
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
  function nuoRiga(T){ /* l'anno dopo, la prima volta che lo ritrovi: una riga del Coach nella finestra della tappa; "" se non e' successo niente */
    const N = nuoDi(); if (!nuoTappa(T) || !nuoForte() || N.vista !== undefined && N.vista !== T.st) return "";
    return N.es === "cresce" ? NUO + " l'anno scorso ti è venuto dietro fino in fondo. Quest'inverno è uscito tutti i giorni: adesso va forte."
      : N.m ? NUO + " l'anno scorso ti è venuto dietro fino in fondo. Adesso va forte, e il " + TP_CIR[1] + " l'ha preso con sé."
      : NUO + " l'anno scorso voleva venirti dietro. L'ha preso il " + TP_CIR[1] + ", e gli hanno insegnato bene.";
  }
  const nuoVista = T => { const N = nuoDi(); if (nuoRiga(T) && N.vista === undefined){ N.vista = T.st; saveProgress(); } }; /* da torGo: cominciata la tappa la riga non torna piu' */
  // ======================================================================
  // LA REGATA DEI MIGLIORI, NELLA STAGIONE
  // ======================================================================
  /* 1.4.98, Ale (29 dicembre 2026): ci va il primo di ogni circolo in classifica. 1.5.2 (Ale, 30 dicembre): dopo la terza tappa, con la classifica di quel momento; prima era dopo la quarta. Se sei tu e' una proposta sola, si' o no; se e' un altro del
     tuo circolo il Coach dice chi. Sei barche: i primi dei tre circoli della stagione e tre campioni di circoli che corrono altrove, a sorte fra i dieci del primo gruppo (semplificazione nostra: se no sarebbero tre).
     S.mig (fino alla 1.5.1 S.fine.mig) = { da: 1 finestra da chiudere, p: i primi dei tre circoli, a: i tre campioni, w: vento, r: { p: il tuo posto coi punti, v: chi ha vinto, x: 1 non arrivato, c: contatti, pp e q: penalita' e squalifica come nel diario } }. Lasciata dal menu si rifa'; una stagione finita prima della 1.4.98 non ce l'ha; una che passa alla 1.5.2 con tre tappe gia' corse la corre alla fine, come prima */
  const migDati = S => S.mig || S.fine && S.fine.mig || null, migDi = () => { const S = progress.stagione; return (diaSi() && S && S.corta && migDati(S)) || null; };
  const migDa = () => { const m = migDi(); return !!m && !!m.da; };
  function migChiudi(S, cl){ /* da stChiudiTappa, alla terza tappa (o all'ultima, se allora non c'era): decide la classifica */
    if (!diaSi() || !S.corta || S.codice || S.mig) return;
    const flotta = S.tappe[0].bat.flat(), altri = RIVALI_ZONALE.map(r => r[0]).filter(n => n !== NUO); /* nove, tre per circolo: ognuno sempre nel suo */
    const uno = k => { const g = altri.filter((n, i) => i % 3 === k && !flotta.includes(n)); return g[Math.floor(Math.random() * g.length)]; };
    S.mig = { da: 1, p: [0, 1, 2].map(c => cl.find(x => nuoCir(x.id) === c).id), a: [0, 1, 2].map(uno), w: Math.floor(Math.random() * 8) * 45 };
    gioMigliori(S, cl, S.mig); /* le eccezioni, una a stagione (js/giornale.js, 1.5.5): la sfida saputa (1.5.1), le scuse di un anno fa (1.5.4), la sfida per il posto e il giornale */
  }
  const migNomi = m => [...m.p.slice(1), ...m.a]; /* i cinque contro di te, nell'ordine dei circoli */
  function migCorri(){
    const S = progress.stagione, m = migDi();
    allen = nuoAv({ ver: VERSIONE, all: true, tp: "migS", n: 1, ris: [], liv: S.liv, lungo: true, regate: [{ tri: false, giri: false, wind: m.w, tws: 10 }],
      av: migNomi(m).map(nome => ({ nome, liv: S.liv, ai: aiTratti(S.liv, rivaleTr(nome)), char: rivaleCar(nome) })) }, S);
    allFio = false; $("torDlg").close(); openItem(["r", "a"]);
  }
  function migArrivo(){ /* da updateRace, al posto di tpArrivo */
    const m = migDi(), x = tpRis(), pt = torPunti(x.ris), v = pt.indexOf(Math.min(...pt));
    if (!m || !m.da){ tpScrivi(x.testo); return; }
    const me = R.boats[0], c = R.boats.slice(1).filter(b => b.toccate).map(b => [b.name, b.toccate]); let testo = x.testo;
    m.da = 0; m.r = Object.assign({ p: 1 + pt.filter((p, i) => i && p < pt[0]).length, v: v ? R.boats[v].name : "*", x: x.posto ? 0 : 1 }, c.length ? { c } : {}, me.pp ? { pp: me.pp } : {}, me.dsq ? { q: 1 } : {});
    if (!m.r.x){ if (m.r.p !== x.posto) testo += " Con le penalità sei " + m.r.p + "°."; const o = bacCoppa("mig", m.r.p); if (o){ bac().ultima = oggi(); testo += " Nuovo in bacheca: " + o + "."; } }
    saveProgress(); tpScrivi(testo);
  }
  const migDiario = s => { const S = progress.stagione, m = migDi(); return m && m.r && S.dia === s ? [Object.assign({ s, t: "m" }, m.r.c ? { c: m.r.c } : {}, m.r.pp ? { pp: m.r.pp } : {}, m.r.q ? { q: 1 } : {})] : []; }; /* per l'inverno: contatti e penalita' contano come nelle tappe */
  const migRiga = S => { const r = (migDati(S) || {}).r; return !r ? "" : r.v === "*" ? "Hai vinto la regata dei migliori." : "Alla regata dei migliori " + (r.x ? "non sei arrivato" : "sei arrivato " + r.p + "°") + ". L'ha vinta " + r.v + "."; }; /* d'inverno */
  function migMostra(nota){
    if (spoAperta()){ spoMostra(nota); return; } /* 1.5.5: la sfida per il posto (js/giornale.js) */
    const S = progress.stagione, m = migDi(), cl = stClassifica(S), posto = id => cl.findIndex(x => x.id === id) + 1, io = m.p[0] === "*", N = nuoDi(), sf = sfAltro(S), la = lisAltro(S), n = S.tappe.filter(stFatta).length, poi = !S.fine ? "Si passa alla tappa " + (n + 1) + "." : finAttesa() ? "Si passa alla finale." : "Si passa all'inverno.";
    const b = (id, a, x) => `<button id="${id}"><b>${a}</b><small>${x}</small></button>`;
    const testo = gioMigTesto(S, m, posto) || (io ? "Alla regata dei migliori va il primo di ogni circolo. Per il " + TP_CIR[0] + " sei tu: " + posto("*") + "° in classifica."
      : sf ? "Il " + TP_CIR[0] + " ha saputo che alla tappa " + (sf.j + 1) + " hai corso la sfida " + cirCon(sf.c, "di") + ". Sei il primo del circolo, " + posto("*") + "° in classifica, ma alla regata dei migliori manda " + m.p[0] + ", " + posto(m.p[0]) + "°."
      : la ? "Al " + TP_CIR[0] + " c'è chi non ha digerito le tue scuse " + cirCon(la.c, "a") + ". Alla regata dei migliori va " + m.p[0] + "."
      : "Alla regata dei migliori va il primo di ogni circolo. Il " + TP_CIR[0] + " manda " + m.p[0] + ", " + posto(m.p[0]) + "° in classifica; tu sei " + posto("*") + "°." + (m.p[0] === NUO && N && N.u && nuoForte() ? " L'avevi portato fuori tu." : ""));
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">La regata dei migliori</h2><span>dopo la tappa ${n} di ${ST_N}</span></div>
      ${nota ? `<p class="manca">${nota}</p>` : ""}${ivnVolto(io ? "contento" : "serio", [testo], io ? `<div class="inv-due">${b("migSi", "Ci vado", "Una regata, sei barche.")}${b("migNo", "No, lascio il posto", poi)}</div>` : "")}
      ${io ? `<p class="tor-leg">Con te: ${migNomi(m).map((n, i) => n + " (" + TP_CIR[i + 1] + ")").join(", ")}.</p>` : ""}
      <div class="row">${io ? "" : `<button class="primary" id="migAvanti">Avanti</button>`}<button id="migChiudi">Chiudi</button></div>`;
    const via = () => { m.da = 0; saveProgress(); torApri(); };
    if (io){ $("migSi").onclick = migCorri; $("migNo").onclick = via; } else $("migAvanti").onclick = via;
    $("migChiudi").onclick = () => { $("torDlg").close(); if (mode !== "menu") showMenu(); };
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
  // ---- le regate della stagione fuori dalle tappe: l'uscita in due, i migliori, la sfida e la prova del Fiocco ----
  const stagTp = k => ["nuo", "migS", "sfS", "fioS", "benS", "ivtS", "lafS", "rivS", "posS"].includes(k); /* sfS e fioS: js/conti.js; da benS a rivS: js/storie.js; posS: js/giornale.js */
  const stagRc = T => T.tp === "nuo" ? nuoRc(T) : T.tp !== "migS" ? contoRc(T) : Object.assign(tpRc(T), { title: "La regata dei migliori" });
  const stagArrivo = () => tor.tp === "nuo" ? nuoArrivo() : tor.tp === "migS" ? migArrivo() : contoArrivo();
