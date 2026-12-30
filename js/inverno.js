// Scuola di vela, inverno.js — La stagione corta e l'inverno (voce 141, docs/PROPOSTA-INVERNO-DI-PROVA.md, testi in docs/DIALOGHI-CARRIERA.md): solo nella versione di prova e in carriera (diaSi).
  // INVERNO (1.4.92): stagione da 4 tappe di 2 regate senza sponsor; dopo la finale il Coach racconta com'è andata e, se c'è, propone una storia con due bottoni
  /* S.corta: stagione di prova (S.fine.f = la finale corsa: p posto, v vincitore, x punti dal primo). progress.diario.inv: una riga per inverno, { s stagione del diario, st storia (3 il rivale dei contatti, 15 per un punto,
     0 nessuna), r rivale o vincitore, n contatti con lui per colpa tua (fino alla 1.5.0 tutti), p posto in finale, x punti dal vincitore, rp regate con penalità su rn contate, sc scelta 1 / 0 (manca = da scegliere) }. La riga nasce alla prima apertura e si salva subito:
     riaprendo la pagina la storia è la stessa. Ogni numero viene dal diario o dalla finale. Le regate non leggono niente di qui.
     Penalità: si contano le REGATE con penalità (punti o giri), perché nelle tappe corte ci sono solo punti e nella finale anche giri, e sommarli non vorrebbe dire niente. */
  const IVN_REG = 2; /* regate per tappa nella stagione corta: ipotesi nostra */
  function ivnStagione(){ nuoStagione(); return nuoBatterie(Object.assign(stNuova(null, "naz"), { corta: true })); } /* diario.dod: il dodicesimo iscritto, lo stesso tutti gli anni, anche lasciando una stagione; 1.4.97: il nuovo (js/nuovo.js) */
  /* 1.4.93: il vento leggero è di una regata su quattro (Ale, 12 dic), quindi di una sola ogni due tappe corte: prima ogni tappa aveva la sua, una su due. S.legg: per ogni coppia di tappe il numero della
     regata leggera, da 0 a 3, deciso una volta e salvato con la stagione. Torna il numero della regata nella tappa j, o -1. Una stagione nata prima, con la prima tappa della coppia corsa o in corso, la sua l'ha avuta lì */
  function ivnLeggera(S, j){
    const c = j >> 1, L = S.legg || (S.legg = []);
    if (L[c] == null){ const T = S === progress.stagione ? progress.torneo : null, k = T && T.st === 2 * c ? T.regate.findIndex(g => g.tws <= 8) : -1;
      L[c] = k >= 0 ? k : stFatta(S.tappe[2 * c]) ? 0 : Math.floor(Math.random() * 2 * IVN_REG); if (S === progress.stagione) saveProgress(); }
    return Math.floor(L[c] / IVN_REG) === j % 2 ? L[c] % IVN_REG : -1;
  }
  const ivnRighe = () => { const D = diaDati(); return D.inv || (D.inv = []); };
  const ivnRegate = s => [...diaDati().r.filter(x => x.s === s && !x.z && x.t !== "l"), ...migDiario(s)]; /* 1.4.98: anche la regata dei migliori */
  const colpe = x => String(x).split("t").length - 1, ivnTocca = (s, nome) => ivnRegate(s).some(x => (x.c || []).some(c => c[0] === nome)); /* ivnTocca: vi siete toccati, di chiunque sia la colpa */
  const ivnContatti = (s, nome) => ivnRegate(s).reduce((a, x) => a + (x.c || []).filter(c => c[0] === nome).reduce((b, c) => b + colpe(c[1]), 0), 0); /* 1.5.1: solo quelli per colpa tua; prima contavano anche quelli dell'altro */
  const ivnPen = x => !!(x.pp || x.g || x.q);
  const ivnPenali = s => { const r = ivnRegate(s).filter(x => !x.e || ivnPen(x)); return [r.filter(ivnPen).length, r.length]; }; /* [con penalità, contate]: una regata ritirata senza penalità non conta */
  const ivnLasciate = S => S.tappe.filter(t => t.rit).length;
  const ivnInsieme = (S, nome) => ivnRegate(S.dia).some(x => x.t === "f" ? (progress.finaleRivali || []).includes(nome) : x.t === "m" ? migNomi(migDati(S)).includes(nome) : S.tappe[x.t].bat[0].includes(nome));
  const ivnQuanti = (n, uno, tanti) => n === 1 ? "1 " + uno : n + " " + tanti;
  function ivnFinale(T, pos){ /* da torFine, prima che la finale si cancelli */
    const S = progress.stagione; if (!diaSi() || !S || !S.corta || !S.fine) return;
    const cl = torSerie(T.ris), io = cl.find(x => x.i === 0), v = cl[0].i;
    S.fine.f = { p: pos, v: v ? T.av[v - 1].nome : "*", x: Math.round((io.tot - cl[0].tot) * 10) / 10 };
  }
  const ivnFin = S => S.fine.pos > FIN_POSTI ? null : S.fine.f || { p: FIN_POSTI, v: albCampione(), z: 1 }; /* senza f la finale è stata lasciata: 6° */
  const ivnChiusa = S => !!(diaSi() && S && S.corta && S.fine && !finAttesa());
  function ivnRiga(S){ /* la riga di questo inverno; la prima volta la scrive */
    const I = ivnRighe(), u = I[I.length - 1], vecchia = u && u.s === S.dia && u.st === 3 && u.sc === undefined && u.n !== ivnContatti(S.dia, u.r);
    if (vecchia){ I.pop(); return ivnRiga(S); } /* 1.5.1: una domanda nata prima, coi contatti contati anche quando la colpa era dell'altro, si rifa' */
    if (u && u.s === S.dia) return u;
    const f = ivnFin(S), toccati = ivnRegate(S.dia).flatMap(x => (x.c || []).flatMap(c => Array(colpe(c[1])).fill(c[0]))); /* un nome per ogni contatto per colpa tua */
    const dati = { 3: r => ({ st: 3, r, n: ivnContatti(S.dia, r) }), 15: () => ({ st: 15, r: f.v, p: f.p, x: f.x }) };
    const buone = AVV.nati("i", { contatti: toccati, qui: () => true, fin: f && !f.z ? f.p : 0 }, u && u.st, I.map(x => x.st)).map(([s, chi]) => dati[s.g](chi)); /* quali storie possono nascere lo dice js/avvenimenti.js; mai la stessa due inverni di fila; 1.5.4: il rivale dei contatti una volta sola per carriera */
    const q = Object.assign({ s: S.dia, d: oggi(), rp: ivnPenali(S.dia)[0], rn: ivnPenali(S.dia)[1] }, buone.length ? buone[Math.floor(Math.random() * buone.length)] : { st: 0 });
    I.push(q); saveProgress(); return q;
  }
  function ivnPrima(S){ /* la storia scelta nell'inverno prima di questa stagione, o null */
    const q = ((progress.diario && progress.diario.inv) || []).filter(x => !(S.dia && x.s === S.dia)).pop();
    return q && q.st && q.sc !== undefined ? q : null;
  }
  function ivnEsito(S){ /* com'è finita la storia dell'inverno prima; "" se non c'era */
    const q = ivnPrima(S); if (!q) return "";
    const f = ivnFin(S), titolo = !!f && f.p === 1;
    if (q.st === 3){ const n = ivnContatti(S.dia, q.r);
      if (n) return ivnQuanti(n, "contatto", "contatti") + " per colpa tua anche quest'anno. " + (q.sc ? (/^A/.test(q.r) ? "Ad " : "A ") + q.r + " avevi detto un'altra cosa." : "Da " + q.r + " non aspettarti proposte.");
      if (!ivnInsieme(S, q.r)) return "Quest'anno tu e " + q.r + " non avete mai corso insieme.";
      const suoi = ivnTocca(S.dia, q.r); return q.sc ? (suoi ? "Una stagione intera senza contatti per colpa tua. " : "Una stagione intera senza toccarvi. ") + q.r + " ha chiesto se vuoi correre insieme, un giorno." : "Nessun contatto " + (suoi ? "per colpa tua " : "") + "con " + q.r + ". È passata da sola."; }
    if (q.sc) return titolo ? "Titolo. Un anno fa " + (q.x ? (q.x === 1 ? "ti mancava " : "ti mancavano ") + ptTesto(q.x) : "eri a pari punti") + "."
      : f ? f.p + "° in finale. L'anno scorso " + q.p + "°. Il conto resta aperto." : "Quest'anno niente finale. Il conto con " + q.r + " resta aperto.";
    const [rp, rn] = ivnPenali(S.dia), z = ivnLasciate(S), ok = !z && rn > 0 && (rp === 0 || rp * q.rn < q.rp * rn); /* in proporzione: chi corre la finale ha quattro regate in più */
    return "Obiettivo " + (ok ? "raggiunto" : "mancato") + ": " + (z ? "hai lasciato " + ivnQuanti(z, "tappa", "tappe") + " su " + ST_N : rn ? "regate con penalità " + rp + " su " + rn + ", l'anno scorso " + q.rp + " su " + q.rn : "ti sei ritirato da tutte le regate") + ". " +
      (titolo ? (ok ? "Ed è arrivato anche il titolo." : "Però è arrivato il titolo.") : ok ? "Il titolo può aspettare." : "Adesso i conti aperti sono due.");
  }
  function ivnAndata(S){ /* senza storia: solo com'è andata */
    const f = ivnFin(S), c = S.fine.pos + "° nel circuito";
    if (!f) return c + ": fuori dalla finale. L'ha vinta " + S.fine.finV + ".";
    if (f.z) return c + ", poi hai lasciato la finale. L'ha vinta " + f.v + ".";
    return f.p === 1 ? c + ", poi hai vinto la finale." : c + ", " + f.p + "° in finale. Ha vinto " + f.v + ".";
  }
  /* domanda, due bottoni [testo, sotto], risposta dopo il clic [no, sì] */
  function ivnStoria(q){
    if (q.st === 3) return { dom: "Quest'anno " + ivnQuanti(q.n, "contatto", "contatti") + " per colpa tua con " + q.r + ". L'anno prossimo siete ancora nello stesso campionato. Come vuoi fare?",
      si: ["Chiarisco", "Obiettivo in più: nessun contatto per colpa tua con " + q.r + " per tutta la stagione."], no: ["Lascio stare", "Nessun obiettivo in più."],
      dopo: ["Va bene. Però se lo ricorda.", "Gliel'ho detto. Ha risposto che vale per tutti e due."] };
    return { dom: q.p + "° in finale, " + (q.x ? "a " + ptTesto(q.x) + " da " : "a pari punti con ") + q.r + ", che l'anno prossimo difende il titolo. Tu cosa vuoi fare?",
      si: ["Ci riprovo", "Stessa barca. Obiettivo dell'anno: il titolo."],
      no: ["Cambio obiettivo", "Stessa barca. " + (q.rp ? "Meno regate con penalità: quest'anno " + q.rp + " su " + q.rn + "." : "Ancora nessuna regata con penalità.")],
      dopo: ["Allora quest'anno si corre senza penalità.", "Allora quest'anno si corre per il titolo."] };
  }
  const ivnVolto = (umore, righe, sotto = "") => `<div class="inv" id="invBox"><div class="dv-coach"><img src="img/coach-${umore}.jpg" alt="Il Coach" width="48" height="48"><div>${righe.filter(x => x).map(x => `<p>${x}</p>`).join("")}</div></div>${sotto}</div>`;
  const ivnAperto = () => { const S = progress.stagione; if (!ivnChiusa(S)) return false; const q = ivnRiga(S); return !!q.st && q.sc === undefined; }; /* c'è una scelta da fare */
  function ivnInverno(){ /* il riquadro sopra la stagione nuova; "" se non c'è un inverno */
    const S = progress.stagione; if (!ivnChiusa(S)) return "";
    const q = ivnRiga(S), es = ivnEsito(S), f = ivnFin(S), umore = f && f.p === 1 ? "contento" : "serio";
    if (!q.st) return ivnVolto(umore, [es, migRiga(S), ivnAndata(S)]);
    const x = ivnStoria(q); if (q.sc !== undefined) return ivnVolto(umore, [es, migRiga(S), x.dopo[q.sc]]);
    const b = (id, y) => `<button id="${id}"><b>${y[0]}</b><small>${y[1]}</small></button>`;
    return ivnVolto(umore, [es, migRiga(S), x.dom], `<div class="inv-due">${b("invSi", x.si)}${b("invNo", x.no)}</div>`);
  }
  function ivnClic(rifai){ for (const [id, sc] of [["invSi", 1], ["invNo", 0]]) if ($(id)) $(id).onclick = () => { const q = ivnRiga(progress.stagione); if (q.sc === undefined){ q.sc = sc; saveProgress(); } rifai(); }; }
  function ivnObiettivo(S){ /* una riga nella finestra della tappa e della stagione in corso; "" senza obiettivo */
    if (!diaSi() || !S || !S.corta || S.fine) return "";
    const q = ivnPrima(S); if (!q || q.st === 3 && !q.sc) return "";
    return "Obiettivo dell'inverno: " + (q.st === 3 ? "nessun contatto per colpa tua con " + q.r + ". Finora " + (S.dia ? ivnContatti(S.dia, q.r) : 0) + "."
      : q.sc ? "il titolo." : (q.rp ? "meno regate con penalità dell'anno scorso (" + q.rp + " su " + q.rn + ")" : "nessuna regata con penalità") + ". Finora " + (S.dia ? ivnPenali(S.dia).join(" su ") : 0) + ".");
  }
  function ivnUltima(S){ /* storia 15, «Ci riprovo»: il riquadro prima dell'ultima tappa; "" negli altri casi */
    if (!diaSi() || !S || !S.corta || S.fine || S.tappe.filter(stFatta).length !== ST_N - 1) return "";
    const q = ivnPrima(S); if (!q || q.st !== 15 || !q.sc) return "";
    const cl = stClassifica(S), pos = cl.findIndex(x => x.id === "*") + 1, pv = cl.findIndex(x => x.id === q.r) + 1, d = cl[pos - 1].tot - cl[FIN_POSTI - 1].tot;
    return ivnVolto("serio", [pos <= FIN_POSTI ? "Sei " + pos + "°, la finale è a portata." + (pv ? " " + q.r + " è " + pv + "°." : "")
      : "Sei " + pos + "°, " + (d ? "a " + ptTesto(d) + " dal" : "a pari punti col") + " 6° posto, l'ultimo che va in finale. Prima quella, poi il titolo."]);
  }
  function ivnContatto(){ /* la riga in fondo alla valutazione del Coach (coaMostra): il contatto di questa regata; "" se non c'è */
    const S = progress.stagione; if (!diaSi() || !R || !R.tor || R.all || !tor || !S || !S.corta || !(tor.finale || tor.st !== undefined)) return "";
    const q = ivnPrima(S), peso = n => (q && q.st === 3 && tor.av[n - 1].nome === q.r ? 100 : 0) + (R.boats[n].toccate.includes("t") ? 50 : 0) + R.boats[n].toccate.length;
    const n = R.boats.map((b, k) => k).filter(k => k && R.boats[k].toccate && tor.av[k - 1]).sort((a, b) => peso(b) - peso(a) || a - b)[0]; if (!n) return ""; /* più rivali toccati: quello della storia, poi la colpa tua, poi chi hai toccato di più */
    const nome = tor.av[n - 1].nome, mia = R.boats[n].toccate.includes("t"), restano = torN(tor) - tor.ris.length - (R.torOk ? 0 : 1);
    const j = tor.finale ? -1 : S.tappe.findIndex((t, i) => i > tor.st && t.bat[0].includes(nome));
    const quando = restano > 0 ? "alla prossima regata" : tor.finale ? "l'anno prossimo" : j < 0 ? "" : j === tor.st + 1 ? "alla prossima tappa" : "alla tappa " + (j + 1);
    return mia ? nome + " ha preso male il contatto." + (quando ? " Vi ritrovate " + quando + "." : "") : nome + " dice che la colpa era tua. La moviola dice di no" + (quando ? ", ma vi ritrovate " + quando : "") + ".";
  }
