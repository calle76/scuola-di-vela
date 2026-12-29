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
     NUO_DIETRO m rallenta. L'anno dopo: OK quanto spesso cresce chi ti ha seguito, MOLO_SI quanto spesso allora se lo prende il Molo, MOLO quanto spesso lo prende negli altri casi */
  const NUO_VANT = 15, NUO_PERSO = 10, NUO_SCIA = 5, NUO_DIETRO = 10, NUO_OK = 0.85, NUO_MOLO_SI = 0.2, NUO_MOLO = 0.5; let NUO_D = 45;
  const nuoDi = () => (diaSi() && progress.diario && progress.diario.nuo) || null;
  const nuoCir = id => id === NUO && (nuoDi() || {}).es === "molo" ? 1 : NUO_CIR[id] || 0;
  const nuoForte = () => { const N = nuoDi(); return !!N && (N.es === "cresce" || N.es === "molo"); };
  // ---- la stagione ----
  function nuoStagione(){ /* da ivnStagione, prima di sorteggiare le batterie: il dodicesimo iscritto e' lui */
    if (ivnChiusa(progress.stagione)) ivnRiga(progress.stagione); /* la storia di quest'inverno va scritta prima di guardare i conti aperti */
    const D = diaDati(), u = (D.inv || [])[(D.inv || []).length - 1]; nuoDecidi();
    if (D.dod !== NUO && !(u && u.r && u.r === D.dod)) D.dod = NUO; /* in una carriera di prima aspetta un anno se c'e' un conto aperto col dodicesimo di allora */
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
    if (N.u) N.es = Math.random() < NUO_OK ? (Math.random() < NUO_MOLO_SI ? "molo" : "cresce") : "resta"; else N.es = Math.random() < NUO_MOLO ? "molo" : "resta";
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
    $("rDone").hidden = false; $("rTor").hidden = false; $("rRet").hidden = true; $("hint").hidden = true;
    $("rDoneText").textContent = ok ? NUO + " ti ha seguito fino in fondo, in " + fmtTime(Math.round(R.boats[0].fin)) + "." : NUO + " ti ha perso.";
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
