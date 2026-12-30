// Scuola di vela, posti.js — I posti della stagione e il campo da provare fra le due regate (voce 224, docs/PROPOSTA-TELAIO-CARRIERA.md): solo nella stagione della versione di prova.
  // ======================================================================
  // I POSTI
  // ======================================================================
  /* 1.5.2, idea e via di Ale (30 dicembre 2026): poche cose fisse e un posto per tappa, dove cade una proposta sola. Chi lo prende, in quest'ordine: Lunardi (la prima tappa della prima stagione), il campo se quel giorno
     il vento gira, una conseguenza che aspetta (la regata col Fiocco; dalla 1.5.4 anche quelle delle storie), una storia nuova (js/storie.js, 1.5.4), la sfida (js/conti.js, si sorteggia fra le due regate), se no niente. Le conseguenze passano davanti al campo
     quando le tappe che restano sono contate: dopo non avrebbero piu' un posto.
     S.tappe[j].po = { g: la giornata di vento della regata 2 ("gira", "mare", "terra", "oggi"), v: da che parte gira, 1 destra / -1 sinistra, k: chi ha il posto ("nuo", "campo", "fio", "sf", le storie "la", "be", "ce" e quello che ne viene "laf", "ivt", "riv", il giornale "gi" e "gi2" (js/giornale.js); "" libero),
     fr: la storia di cui si legge una frase in questa tappa (js/storie.js), sc: 1 il campo lo provi / 0 no (manca = da chiedere), prove: [tempi in «Risalire il vento», al piu' TP_TENTA], lato: quello che dice il Maestro, 1 / -1 / 0 non lo sa (manca = da provare) }.
     Si decide una volta, alla prima apertura della tappa, e si salva: il vento c'e' prima della domanda e non dipende dalla risposta. Le quote delle giornate sono quelle di giornataPesca (js/regate.js) */
  const posVale = T => { const S = progress.stagione; return !!(diaSi() && S && S.corta && !S.codice && !S.fine && T && T.st !== undefined && !T.fine && S.tappe[T.st]); };
  const posDi = T => (posVale(T) && progress.stagione.tappe[T.st].po) || null;
  function posDecidi(T){ /* da torMostra */
    if (!posVale(T) || T.ris.length > 1) return;
    const S = progress.stagione, gi = posDi(T); if (gi){ if (posAperto(T) && gi.sc && gi.prove.length >= TP_TENTA) posLato(gi); return; }
    const j = T.st, N = nuoDi(), c = sfDi(S), g = giornataSorte(Math.random()), v = Math.random() < 0.5 ? 1 : -1, prima = !T.ris.length;
    if (prima) lisVeto(S, j);
    const nuo = nuoChiede(T) || j === 0 && !!N && N.sc !== undefined && !N.es, fio = !!c && !!c.off && c.fio === undefined;
    const gia = c && c.j === j ? "sf" : c && c.q === j && c.fio !== undefined ? "fio" : ""; /* tappa cominciata con la 1.5.1 */
    const dopo = prima ? lisDopo(S) : [], pronte = [...(fio && prima && j >= c.q ? ["fio"] : []), ...dopo], poche = pronte.length > 0 && dopo.length + (fio ? 1 : 0) >= ST_N - j; /* poche: quelle che aspettano sono almeno quante le tappe che restano */
    const k = nuo ? "nuo" : gia ? gia : g === "gira" && !poche ? "campo" : pronte[0] || (prima ? lisNasce(T, S) : ""), po = S.tappe[j].po = { g, v, k };
    if (prima){ const fr = lisFrase(T, S); if (fr) po.fr = fr; }
    saveProgress();
  }
  // ---- provare il campo ----
  const posAperto = T => { const po = posDi(T); return po && po.k === "campo" && T.ris.length === 1 && (po.sc === undefined || po.sc && po.lato === undefined) ? po : null; }; /* da chiedere o da provare */
  function posLato(po){ po.lato = tpLato(po.prove, po.v); saveProgress(); }
  function posProvaFatta(sec, aiuto){ /* da tpProvaFatta: un tentativo in «Risalire il vento» */
    const po = posAperto(progress.torneo); if (!po || !po.sc || missionIdx !== 2 || po.prove.length >= TP_TENTA) return "";
    if (aiuto) return " Per il Maestro è un tentativo che non conta.";
    po.prove.push(sec); saveProgress(); return po.prove.length < TP_TENTA ? " Hai ancora un tentativo." : " Il Maestro ha visto abbastanza.";
  }
  function posTorna(){ showMenu(); torApri(); } /* da tpTorna: con un tentativo solo si torna alla domanda («Prova il campo» o «Basta così»), dopo l'ultimo parla il Maestro (posDecidi) */
  const posRiga = T => { const po = posDi(T); return po && po.k === "campo" && po.lato && T.ris.length === 1 ? ivnVolto("serio", [tpLatoTesto(po.lato)]) : ""; }; /* sopra la classifica, prima della regata 2 */
  function posMostra(T, nota){ /* al posto della finestra della tappa, finche' non hai risposto e provato */
    const po = posAperto(T), n = po.prove ? po.prove.length : 0;
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Tappa ${T.st + 1} di ${ST_N}</h2><span>dopo la regata 1 di ${torN(T)}</span></div>
      ${nota ? `<p class="manca">${nota}</p>` : ""}${torTabella(T, [escH(mioNome()), ...T.av.map((a, i) => avNome(T, i))])}${po.sc ? ivnVolto("serio", [tpCampoTesto(n)]) : ivnVolto("serio", ["Prima della seconda usciamo a provare il campo?"], tpDue(tpBot("cmpSi", "Provo il campo", "Risalire il vento, col Maestro."), tpBot("cmpNo", "Corro e basta", "Regata 2.")))}
      <div class="row">${po.sc ? `<button class="primary" id="cmpGo">Prova il campo</button><button id="cmpBasta">Basta così</button>` : ""}<button id="cmpChiudi">Chiudi</button></div>`;
    const su = (id, f) => { if ($(id)) $(id).onclick = f; }, sc = v => () => { if (po.sc === undefined){ po.sc = v; if (v) po.prove = []; saveProgress(); } torMostra(nota); };
    su("cmpSi", sc(1)); su("cmpNo", sc(0)); su("cmpGo", () => tpApriProva(2, true)); su("cmpBasta", () => { posLato(po); torMostra(nota); });
    su("cmpChiudi", () => { $("torDlg").close(); if (mode !== "menu") showMenu(); });
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
