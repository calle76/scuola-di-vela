// Scuola di vela, conti.js — I conti aperti e la sfida dentro la stagione (voce 224, docs/PROPOSTA-SCELTE-IN-STAGIONE.md): solo nella stagione della versione di prova.
  // ======================================================================
  // I CONTI APERTI
  // ======================================================================
  /* 1.5.1, via di Ale (30 dicembre 2026). progress.diario.conti: una riga per ogni proposta che puo' avere un seguito piu' avanti. Ogni caso si sorteggia una volta e si salva subito; le probabilita' stanno in js/avvenimenti.js.
     La sfida: { id: "sf", s: stagione del diario, j: tappa in cui nasce (da 0), chi, c: il suo circolo, w: vento, sc: 1 si' / 0 no (manca = da chiedere), ok: 1 vinta / 0 persa (manca = da correre), d: secondi di vantaggio, se vinta,
     sa: 1 il Faro l'ha saputo, off: 1 la regata col Fiocco arriva / 0 no (si decide a fine tappa), q: da quale tappa, fio: { p posto, x 1 non arrivato } o 0 rifiutata (manca = da chiedere), altro: 1 ai migliori il Faro manda un altro / 0 no }.
     Un conto vale per la sua stagione: lasciandola si chiude li'. T.sf nel torneo della tappa: 1 la sfida e' arrivata, 0 no (manca = non ancora sorteggiata).
     Finche' un seguito non arriva il gioco non ne dice niente; se non arriva tace. Semplificazione: una regata lasciata dal menu si rifa' da capo, come la sfida della tappa di prova (js/tappa.js) */
  const contiDi = () => (diaSi() && progress.diario && progress.diario.conti) || [];
  const sfDi = S => (S && S.dia && contiDi().find(c => c.id === "sf" && c.s === S.dia)) || null; /* la sfida di questa stagione: una al massimo */
  const cirCon = (c, prep) => { const senza = c === 2, x = { "": ["Il ", ""], di: ["del ", "di "], a: ["al ", "a "] }[prep]; return x[senza ? 1 : 0] + TP_CIR[c]; }; /* il Molo Lungo, ma Punta Serena */
  // ---- quando arriva ----
  function sfDecidi(T){ /* da torMostra, fra la regata 1 e la 2: tappe 1 e 2 (1.5.2: quello che ne viene deve arrivare almeno una tappa dopo, e i migliori sono dopo la terza), solo se il posto e' libero (js/posti.js) */
    const S = progress.stagione, N = nuoDi(); if (!diaSi() || !S || !S.corta || S.fine || T !== progress.torneo || T.st === undefined || T.st >= ST_N - 2 || T.ris.length !== 1 || T.fine || T.sf !== undefined || sfDi(S)) return;
    const po = posDi(T); if (po ? po.k : T.st === 0 && N && N.sc !== undefined && !N.es) return;
    const x = torSerie(T.ris).find(x => { const c = x.i && nuoCir(T.av[x.i - 1].nome); return c && !lisChiuso(c, S, T.st); }); /* il migliore, nella regata 1, fra quelli degli altri circoli in acqua con te; 1.5.4: tranne il circolo che ce l'ha con te (js/storie.js) */
    T.sf = x && AVV.tira("sfida", "stag", "arriva") ? 1 : 0;
    if (T.sf){ const D = diaDati(), chi = T.av[x.i - 1].nome; (D.conti = D.conti || []).push({ id: "sf", s: diaStagione(T), j: T.st, chi, c: nuoCir(chi), w: Math.floor(Math.random() * 8) * 45 }); if (po) po.k = "sf"; }
    saveProgress();
  }
  const sfAperta = T => { const c = sfDi(progress.stagione); return c && T.st === c.j && T.ris.length === 1 && !T.fine && (c.sc === undefined || c.sc && c.ok === undefined) ? c : null; }; /* da chiedere o da correre */
  const fioAperto = T => { const po = posDi(T), c = sfDi(progress.stagione); return c && po && po.k === "fio" && !T.ris.length && c.off && c.fio === undefined ? c : null; };
  const contoChiede = T => T.st !== undefined && !!(sfAperta(T) || fioAperto(T));
  // ---- cosa ne viene ----
  const sfRamo = c => c.ok ? "siOk" : "siKo";
  function sfTappa(S, j){ /* da stChiudiTappa: a tappa finita si decide se il loro circolo se lo ricorda, e quando. I circoli si ricordano meglio di chi e' andato forte: l'elenco conta 24 barche, qui sono 12, quindi il posto vale doppio */
    const c = sfDi(S); if (!c || c.j !== j || c.ok === undefined || c.off !== undefined) return;
    c.off = AVV.tira("sfida", sfRamo(c), "offerta", { posTappa: 2 * (stOrdine(S, S.tappe[j]).indexOf("*") + 1), netta: c.d >= 10 }) ? 1 : 0;
    if (c.off && lisChiuso(c.c, S, j)) c.off = 0; /* 1.5.4 */
    if (c.off) c.q = j + 1 + Math.floor(Math.random() * Math.min(2, ST_N - 1 - j)); /* una o due tappe dopo, o la prima col posto libero (js/posti.js) */
  }
  function sfMigliori(S, cl, m){ /* da migChiudi: sei il primo del Faro, ma il Faro ha saputo della sfida; a chi va forte il circolo perdona di piu' */
    const c = sfDi(S), n = S.tappe.filter(stFatta).length; if (!c || !c.sa || m.p[0] !== "*" || c.j >= n - 1) return; /* c.j: una sfida della 1.5.1 corsa proprio in quest'ultima tappa: troppo presto */
    const x = cl.find(x => x.id !== "*" && nuoCir(x.id) === 0); c.altro = x && AVV.tira("sfida", sfRamo(c), "altro", { posTappa: 2 * (cl.findIndex(x => x.id === "*") + 1) }) ? 1 : 0;
    if (c.altro) m.p[0] = x.id;
  }
  const sfAltro = S => { const c = sfDi(S); return c && c.altro ? c : null; };
  // ---- le regate ----
  function contoCorri(tp, av, x){ /* un allenamento con dentro una regata sola */
    allen = nuoAv(Object.assign({ ver: VERSIONE, all: true, tp, n: 1, ris: [], liv: progress.stagione.liv, lungo: false, av }, x), progress.stagione); /* nuoAv: Lunardi cresciuto va forte anche qui */ allFio = !!x.fio; $("torDlg").close(); openItem(["r", "a"]);
  }
  const sfCorri = (T, c) => contoCorri("sfS", [T.av.find(a => a.nome === c.chi)], { regate: [{ tri: false, giri: true, wind: c.w, tws: 10 }] });
  function fioCorri(tp){ /* contro i primi cinque degli altri circoli; tp: "fioS" dopo la sfida, "lafS" dopo le lamentele (js/storie.js) */
    const S = progress.stagione, nomi = [...(stFatta(S.tappe[0]) ? stClassifica(S).map(x => x.id) : S.tappe[0].bat.flat())].filter(id => id !== "*" && nuoCir(id)).slice(0, 5);
    contoCorri(tp, nomi.map(nome => ({ nome, liv: S.liv, ai: aiTratti(S.liv, rivaleTr(nome)), char: rivaleCar(nome) })), { fio: true, lungo: true, regate: [{ tri: false, giri: false, wind: Math.floor(Math.random() * 8) * 45, tws: 10 }] });
  }
  const contoRc = T => LIS_TIT[T.tp] ? lisRc(T) : Object.assign(tpRc(Object.assign({}, T, { tp: T.tp === "sfS" ? "sf" : "fio" })), { tp: T.tp });
  function contoArrivo(){ /* da updateRace, al posto di tpArrivo */
    if (LIS_TIT[tor.tp]){ lisArrivo(); return; } /* 1.5.4 */
    const c = sfDi(progress.stagione);
    if (tor.tp === "sfS"){ const e = tpSfida(); if (c && c.sc && c.ok === undefined){ Object.assign(c, { ok: e.ok, d: e.d }); c.sa = AVV.tira("sfida", sfRamo(c), "saputo") ? 1 : 0; saveProgress(); } tpScrivi(e.testo); return; }
    const x = tpRis(); if (c && c.off && c.fio === undefined){ c.fio = { p: 1 + torPunti(x.ris).filter((p, i) => i && p < x.pt).length, x: x.posto ? 0 : 1 }; saveProgress(); } tpScrivi(x.testo);
  }
  // ---- le finestre ----
  function contoMostra(T, nota){ /* al posto della finestra della tappa, finche' non hai risposto e corso */
    const sf = sfAperta(T), c = sf || fioAperto(T), da = sf && c.sc; /* da: la sfida accettata, da correre */
    const b = (id, a, x) => `<button id="${id}"><b>${a}</b><small>${x}</small></button>`, due = (x, y) => `<div class="inv-due">${x}${y}</div>`;
    const corpo = da ? ivnVolto("serio", [c.chi + " ti aspetta."])
      : sf ? ivnVolto("serio", [cirCon(c.c, "") + " ti ha visto in regata. Ti sfida: tu contro il loro migliore in acqua, " + c.chi + "."], due(b("sfSi", "Accetto la sfida", "Inseguimento, due barche."), b("sfNo", "Corro e basta", "Regata 2.")))
      : ivnVolto("contento", ["Alla tappa " + (c.j + 1) + (c.ok ? " hai vinto la sfida con " + c.chi + ". " + cirCon(c.c, "") + " se lo ricorda: ti fanno provare il loro Fiocco." : " hai perso la sfida con " + c.chi + ", ma " + cirCon(c.c, "a") + " è piaciuto come hai corso: ti fanno provare il loro Fiocco.")],
        due(b("fioSi", "Lo provo", "Una regata, sei barche col Fiocco."), b("fioNo", "No, corro la tappa", "Tappa " + (T.st + 1) + ".")));
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Tappa ${T.st + 1} di ${ST_N}</h2><span>${sf ? "dopo la regata 1 di " + torN(T) : "circolo " + TP_CIR[0]}</span></div>
      ${nota ? `<p class="manca">${nota}</p>` : ""}${sf ? torTabella(T, [escH(mioNome()), ...T.av.map((a, i) => avNome(T, i))]) : ""}${corpo}
      <div class="row">${da ? `<button class="primary" id="sfGo">Corri la sfida</button>` : ""}<button id="contoChiudi">Chiudi</button></div>`;
    const su = (id, f) => { if ($(id)) $(id).onclick = f; }, sc = v => () => { if (c.sc === undefined){ c.sc = v; saveProgress(); } torMostra(nota); };
    su("sfSi", sc(1)); su("sfNo", sc(0)); su("sfGo", () => sfCorri(T, c)); su("fioSi", () => fioCorri("fioS")); su("fioNo", () => { if (c.fio === undefined){ c.fio = 0; saveProgress(); } torMostra(nota); });
    su("contoChiudi", () => { $("torDlg").close(); if (mode !== "menu") showMenu(); });
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
