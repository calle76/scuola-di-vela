// Scuola di vela, giornale.js — La sfida per il posto ai migliori e la promessa al giornale (voce 224, docs/PROPOSTA-STORIE-PEZZO-3.md): solo nella stagione della versione di prova.
  // ======================================================================
  // IL POSTO AI MIGLIORI
  // ======================================================================
  /* 1.5.5, via di Ale (30 dicembre 2026). Due storie sullo stesso filo: il posto alla regata dei migliori, che il Faro da' a uno solo. Decide la classifica (Ale, 29 dicembre), con le sue eccezioni: al massimo UNA a stagione, la piu' vecchia; le altre che
     aspettavano si perdono. m.ecc in S.mig: "sf" (js/conti.js), "la" (js/storie.js), "pm" o "gi" (qui); manca = ha deciso la classifica. Righe in progress.diario.conti, s e j: stagione del diario e tappa (da 0) in cui nasce; ogni caso si sorteggia una volta e si salva subito:
     { id: "pm", chi: il primo del Faro, sc: 1 sfidato / 0 no (manca = da chiedere; si scrive a sfida corsa), ok: 1 vinta / 0 persa, d: secondi, via: 1 Lunardi l'anno dopo passa al Molo, perso: 1 l'anno dopo, se il primo sei tu, va un altro,
       punta: 1 l'anno dopo rimandano chi, fatto: 1 l'anno dopo e' passato }
     { id: "gi", n: fra i primi quanti, sc: 1 / 0, u: 1 mantenuta / 0 no, rip: 1 l'anno dopo ci riprova, sc2, s2, j2, u2: lo stesso per la seconda volta, ef: { te: 1 mandano te / 0 mandano un altro, s, j: quando e' nato, f: 1 successo / 0 perso }, voce: 1 l'ha chiesto a chi }
     detto: 1 la frase l'hai letta. Semplificazioni: la regata dei migliori senza di te non si corre, quindi se chi ci va arriva nei primi tre si sorteggia; solo Lunardi puo' cambiare circolo, e solo se e' cresciuto; una sfida lasciata dal menu si rifa' da capo; se lasci la stagione a meta' della tappa promessa la promessa cade, come per le lamentele e la cena; se la lasci prima della regata 1, il secondo tentativo resta per la stagione che apri dopo */
  const SPO_POSTI = 3; /* ipotesi nostra: quanti posti piu' avanti puo' essere, al massimo, chi sfidi */
  const gioFaro = cl => cl.filter(x => nuoCir(x.id) === 0); /* quelli del tuo circolo, dal primo; tu compreso */
  const gioAltro = cl => gioFaro(cl).find(x => x.id !== "*");
  function gioMigliori(S, cl, m){ /* da migChiudi: chi ci va davvero */
    const n = S.tappe.filter(stFatta).length, ora = S.dia * ST_N + n - 1, quando = c => c.id === "gi" && c.ef ? c.ef.s * ST_N + c.ef.j : c.s * ST_N + c.j;
    for (const c of contiDi().slice().sort((a, b) => quando(a) - quando(b))){
      const io = m.p[0] === "*", altro = gioAltro(cl);
      if (c.id === "sf" && c.s === S.dia && !m.ecc){ sfMigliori(S, cl, m); if (c.altro) m.ecc = "sf"; }
      if (c.id === "la"){ if (m.ecc){ if (c.male && c.altro === undefined && c.s < S.dia) c.altro = 0; } else { lisMigliori(S, cl, m); if (c.altro && c.as === S.dia) m.ecc = "la"; } }
      if (c.id === "pm" && c.s < S.dia && !c.fatto){
        c.fatto = 1; const x = c.perso ? altro : c.punta ? gioFaro(cl).find(x => x.id === c.chi) : null;
        if (x && io && !m.ecc){ m.p[0] = x.id; m.ecc = "pm"; }
      }
      if (c.id === "gi" && c.ef && c.ef.f === undefined && quando(c) < ora){ /* almeno una tappa dopo; vale solo per i primi migliori che vengono */
        const vale = !m.ecc && (c.ef.te ? !io && gioFaro(cl)[1].id === "*" : io && !!altro); c.ef.f = vale ? 1 : 0;
        if (vale){ m.p[0] = c.ef.te ? "*" : altro.id; m.ecc = "gi"; }
      }
    }
    if (!m.ecc && n === ST_N - 1) spoNasce(S, cl, m);
  }
  function spoNasce(S, cl, m){ /* sei il secondo del Faro, poco dietro: potrai chiedere la sfida */
    const F = gioFaro(cl), dove = id => cl.findIndex(x => x.id === id); if (lisDi("pm") || m.p[0] === "*" || F[1].id !== "*" || dove("*") - dove(F[0].id) > SPO_POSTI) return;
    (diaDati().conti = contiDi()).push({ id: "pm", s: S.dia, j: ST_N - 2, chi: F[0].id });
  }
  const gioFa = (S, s) => S.dia - s === 1 ? "l'anno scorso" : "qualche anno fa"; /* se in mezzo hai lasciato una stagione */
  function gioMigTesto(S, m, posto){ /* da migMostra: perche' ci va chi ci va, "" se ha deciso la classifica o un'altra storia */
    const c = m.ecc === "pm" ? lisDi("pm") : m.ecc === "gi" ? lisDi("gi") : null, F = TP_CIR[0]; if (!c) return "";
    if (c.id === "pm") return c.s === S.dia ? "Hai vinto la sfida con " + c.chi + ": alla regata dei migliori ci vai tu."
      : "Sei il primo del circolo, " + posto("*") + "° in classifica. " + (c.perso ? "Ma " + gioFa(S, c.s) + " hai chiesto la sfida per il posto e l'hai persa: quest'anno il " + F + " manda " + m.p[0] + "." : "Ma " + gioFa(S, c.s) + " " + c.chi + " ha fatto una buona regata dei migliori: il " + F + " rimanda " + c.chi + ".");
    return (c.ef.s === S.dia ? "Alla tappa " + (c.ef.j + 1) : gioFa(S, c.ef.s).replace(/^./, x => x.toUpperCase())) + " avevi fatto una promessa" + (c.ef.te ? ", e l'hai mantenuta" : " e non l'hai mantenuta") + ". Al " + F + " hanno letto il giornale: alla regata dei migliori " + (c.ef.te ? "mandano te." : "va " + m.p[0] + ".");
  }
  // ---- la sfida per il posto ----
  const spoAperta = () => { const S = progress.stagione, c = lisDi("pm"); return c && migDa() && c.s === S.dia && c.sc === undefined ? c : null; };
  function spoMostra(nota){ /* da migMostra, prima di sapere chi ci va */
    const S = progress.stagione, c = spoAperta(), cl = stClassifica(S), posto = id => cl.findIndex(x => x.id === id) + 1;
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">La regata dei migliori</h2><span>dopo la tappa ${S.tappe.filter(stFatta).length} di ${ST_N}</span></div>
      ${nota ? `<p class="manca">${nota}</p>` : ""}${ivnVolto("serio", ["Alla regata dei migliori il " + TP_CIR[0] + " manda uno solo. " + c.chi + " è davanti a te: " + posto(c.chi) + "° in classifica, tu " + posto("*") + "°. Chiedi una sfida per il posto?"], tpDue(tpBot("spoSi", "Chiedo la sfida", "Inseguimento, due barche."), tpBot("spoNo", "No, lascio stare", "Il posto resta com'è.")))}
      <div class="row"><button id="lisChiudi">Chiudi</button></div>`;
    $("spoSi").onclick = () => contoCorri("posS", [lisAv(c.chi)], { regate: [Object.assign(lisVento(), { giri: true })] });
    $("spoNo").onclick = () => { if (c.sc === undefined){ c.sc = 0; c.punta = AVV.tira("posto", "no", "bene") && AVV.tira("posto", "no", "punta") ? 1 : 0; saveProgress(); } torMostra(nota); };
    $("lisChiudi").onclick = () => { $("torDlg").close(); if (mode !== "menu") showMenu(); };
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
  function spoArrivo(){ /* da lisArrivo */
    const c = spoAperta(), m = migDi(), e = tpSfida(), N = nuoDi(); /* via si sorteggia adesso, si applica in spoStagione */
    if (c){
      Object.assign(c, { sc: 1, ok: e.ok, d: e.d });
      if (e.ok){ m.p[0] = "*"; m.ecc = "pm"; if (c.chi === NUO && N) c.via = AVV.tira("posto", "siOk", "molo") ? 1 : 0; }
      else c.perso = AVV.tira("posto", "siKo", "altro") ? 1 : 0;
      saveProgress();
    }
    tpScrivi(e.testo + (e.ok ? " Il posto è tuo." : " Il posto resta a " + R.boats[1].name + "."));
  }
  function spoStagione(){ /* da nuoStagione: Lunardi passa al Molo fra una stagione e l'altra */
    const c = lisDi("pm"), N = nuoDi(); if (!c || c.via !== 1 || !N || N.es === "molo") return; /* il primo anno se e' cresciuto si decide solo adesso, in nuoDecidi */
    if (N.es === "cresce"){ N.es = "molo"; N.vista = -1; } else c.via = 0; /* rimasto principiante: non cambia circolo */
  }
  // ======================================================================
  // LA PROMESSA AL GIORNALE
  // ======================================================================
  function gioNasce(S, j){ /* da lisNasce: la riga nuova, o null; prima della tappa 2 o 3, quando il posto e' ancora da decidere */
    if (j < 1 || j > ST_N - 2 || lisDi("gi")) return null;
    const p = S.tappe.filter(stFatta).map(t => stOrdine(S, t).indexOf("*") + 1); return { id: "gi", n: Math.max(1, Math.round(p.reduce((a, b) => a + b, 0) / p.length) - 2) }; /* due posti meglio della tua media: da 1 a 10 */
  }
  const gioCosa = n => n === 1 ? "questa tappa la vinci tu" : "in questa tappa arrivi fra i primi " + n;
  const gioAdesso = (c, S, j) => !c ? 0 : c.sc && c.s === lisOra(S) && c.j === j ? 1 : c.sc2 && c.s2 === lisOra(S) && c.j2 === j ? 2 : 0; /* la promessa di questa tappa: la prima, la seconda, nessuna */
  function gioTappa(S, j, T){ /* da lisTappa; una tappa lasciata e' una promessa mancata */
    const c = lisDi("gi"), k = gioAdesso(c, S, j), campo = k === 2 ? "u2" : "u"; if (!k || c[campo] !== undefined) return;
    const u = c[campo] = stOrdine(S, S.tappe[j]).indexOf("*") < c.n ? 1 : 0, ramo = u ? "siOk" : "siKo", ef = AVV.tira("giornale", ramo, u ? "manda" : "altro") ? { te: u, s: S.dia, j } : null;
    if (k === 1 && !u) c.rip = AVV.tira("giornale", "siKo", "riprova") ? 1 : 0;
    if (c.ef && c.ef.f === undefined && u) delete c.ef; /* mantenuta la seconda volta: quella mancata non conta piu', e il gioco non lo dice */
    if (ef && !(c.ef && c.ef.f === undefined)) c.ef = ef;
  }
  function gioNo(c, k){ /* da lisNo */
    if (k === "gi"){ const x = gioAltro(stClassifica(progress.stagione)); c.voce = x && AVV.tira("giornale", "no", "voce") ? 1 : 0; if (c.voce) c.chi = x.id; }
  }
  const gioTesto = (c, k) => ["serio", "Il giornale del porto" + (k === "gi" ? "" : " ci riprova") + ": «Scrivo " + (k === "gi" ? "" : "di nuovo ") + "che " + gioCosa(c.n) + "?»", ...(k === "gi" ? [tpBot("gioSi", "Scrivilo", "Conta la classifica della tappa."), tpBot("gioNo", "Meglio di no", "Si corre e basta.")]
    : [tpBot("grpSi", "Scrivilo", "Conta la classifica della tappa."), tpBot("grpNo", "Meglio di no", "Si corre e basta.")])];
  const gioRiga = (S, j) => { const c = lisDi("gi"); return gioAdesso(c, S, j) ? "Il giornale ha scritto che " + gioCosa(c.n) + "."  : ""; }; /* prima della regata 1 */
  const gioDetta = (S, j) => { const c = lisDi("gi"), k = gioAdesso(c, S, j), u = k === 2 ? c.u2 : k ? c.u : undefined; return u === undefined ? "" : u ? "Il giornale scrive: «L'aveva detto.»" : "Il giornale ha ristampato la tua frase. Più grande."; }; /* a tappa finita */
  // ---- le frasi, dette una volta: da lisFrase e lisRighe ----
  const gioDice = (c, ora, T) => c.id === "pm" ? c.via === 1 && c.s < ora && nuoCir(NUO) === 1 : c.id === "gi" ? !!c.voce && (c.s < ora || c.j < T.st) : false;
  const gioFrase = (c, T) => c.id === "pm" ? NUO + " adesso corre per il " + TP_CIR[1] + ". Dice che da voi il posto non è mai sicuro." : "Il giornale ha chiesto a " + c.chi + ". Ha risposto: " + (T.st < ST_N - 1 ? "ai migliori ci vado io." : "la finale la vinco io."); /* dopo la terza tappa i migliori sono gia' passati */
