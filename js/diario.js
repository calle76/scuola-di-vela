// Scuola di vela, diario.js — Il diario della carriera (voce 141, docs/PROPOSTA-INVERNO-DI-PROVA.md): una riga per ogni regata di torneo, che resta quando il torneo si cancella.
  // DIARIO (1.4.90, solo nella versione di prova e in carriera: diaSi)
  /* progress.diario = { v: 1, st: ultima stagione, r: [righe] }. Una riga: d giorno, s stagione (0 = prima di ogni stagione), t tappa da 0, "f" finale, "l" torneo libero, k regata da 0,
     p posto all'arrivo (0 = non arrivato o squalificato), n barche, w nodi, l secondi alla linea, x fuori linea, g giri di penalità, pp penalità sul punteggio, contate (nelle prime due regate del torneo le colpe costano punti, non giri; quanti punti: penVera), q squalificato, e ritirato (senza e, p 0 è fuori tempo massimo), c contatti [[rivale, "s" colpa sua / "t" colpa tua]],
     Tappa o finale lasciata dal pulsante: una riga con solo d, s, t e z: 1, senza p.
     o secondi in più della rotta ottimale, solo se la rotta è stata aperta. Si scrive in torRegistra, prima di torFine, nello stesso salvataggio del risultato: non usa numeri casuali
     e non legge né cambia la regata in acqua. I campi vuoti non si scrivono. */
  const diaSi = () => PROVA && !LAB && modo === "carriera";
  const diaDati = () => progress.diario || (progress.diario = { v: 1, st: 0, r: [] });
  function diaStagione(T){ /* il numero della stagione: nasce alla sua prima regata e resta scritto nella stagione salvata */
    const D = diaDati(), S = progress.stagione;
    if (T.st !== undefined && S){ if (!S.dia) S.dia = ++D.st; return S.dia; }
    return D.st;
  }
  function diaScrivi(T, k, G){
    if (!diaSi()) return;
    const r = T.ris[k], io = r && r[0]; if (!io) return;
    const riga = { d: oggi(), s: diaStagione(T), t: T.finale ? "f" : T.st !== undefined ? T.st : "l", k, p: torPosArrivo(r, 0), n: r.length, w: T.regate[k].tws };
    if (io.l !== undefined) riga.l = io.l;
    if (io.x) riga.x = 1;
    if (io.g) riga.g = io.g;
    if (io.pp) riga.pp = io.pp;
    if (io.dsq) riga.q = 1; else if (io.fin === null && (!G || G.boats[0].ret)) riga.e = 1; /* senza G la pagina è stata chiusa: è un ritiro */
    const c = T.av.map((a, n) => [a.nome, r[n + 1] && r[n + 1].c]).filter(x => x[1]); if (c.length) riga.c = c;
    if (G){ if (G.diaO !== undefined) riga.o = G.diaO; G.diaRiga = riga; } /* la rotta aperta prima della registrazione, o dopo (diaRotta) */
    diaDati().r.push(riga);
  }
  function diaLascia(T){ /* dal pulsante «Ritirati» */ if (diaSi()) diaDati().r.push({ d: oggi(), s: diaStagione(T), t: T.finale ? "f" : T.st !== undefined ? T.st : "l", z: 1 }); }
  function diaRotta(ott){ /* da rotSalva: il tuo tempo dal taglio della linea meno quello della rotta ottimale */
    if (!diaSi() || !R || !R.tor || !ott) return;
    const me = R.boats[0]; if (me.fin === null || me.dsq) return;
    R.diaO = Math.round(me.fin - rot.barche[0].taglio.t - (ott.tempo - ott.t0));
    if (R.diaRiga){ R.diaRiga.o = R.diaO; saveProgress(); }
  }
