// Scuola di vela, usura.js — La barca che si consuma (voce 224, docs/PROPOSTA-USURA.md): solo nella stagione della versione di prova.
  // ======================================================================
  // LA TUA BARCA
  // ======================================================================
  /* 1.5.0, idea di Ale (29 dicembre 2026): «l'usura mi mostra dove sbaglio di più». Tre pezzi, un errore ciascuno: scafo = urti per colpa tua, vela = scuffie, albero = strambate violente. Sono gli errori che il gioco
     conta gia' (reg, js/gioco.js): la regata non cambia. Contano le regate di stagione e della finale, non gli allenamenti, le sfide e le uscite. Si guarda da un tasto del menu, quando si vuole; per ora non ha effetti.
     progress.stagione.usu = { n: regate contate, u: urti, s: scuffie, d: strambate violente }; dura quanto la stagione */
  /* ipotesi nostre, tarate sulle 37 regate intere di Ale (6 novembre - 26 dicembre 2026: 0,22 urti, 0,22 scuffie e 0,89 strambate violente a regata): una stagione come le sue lascia una barca segnata, una pulita la lascia a posto */
  const USU_DA = 10, USU_USO = 1, USU_SEGN = 35, USU_ROV = 75;
  const USU = { scafo: ["Scafo", "u", 12, "urto per colpa tua", "urti per colpa tua"], albero: ["Albero", "d", 4, "strambata violenta", "strambate violente"], vela: ["Vela", "s", 12, "scuffia", "scuffie"] };
  const usuDi = () => { const S = progress.stagione; return diaSi() && S && S.corta ? Object.assign({ n: 0, u: 0, s: 0, d: 0 }, S.usu) : null; };
  const usuPunti = (U, p) => Math.min(100, USU_DA + USU_USO * U.n + USU[p][2] * U[USU[p][1]]); /* 0 = nuovo, 100 = da buttare */
  const usuStato = v => v < USU_SEGN ? ["a posto", "var(--good)"] : v < USU_ROV ? ["segnato", "var(--usu-mez)"] : ["rovinato", "var(--warn)"];
  const usuDice = (U, p) => usuStato(usuPunti(U, p))[0].replace(/o$/, p === "vela" && usuPunti(U, p) >= USU_SEGN ? "a" : "o");
  const usuPeggio = U => { const v = Object.keys(USU).filter(p => usuPunti(U, p) >= USU_SEGN).sort((a, b) => usuPunti(U, b) - usuPunti(U, a)); return v[0] || null; };
  // ---- il conto ----
  const usuColpi = () => ({ u: R.boats.slice(1).reduce((a, b) => a + (b.toccate || "").split("t").length - 1, 0), s: reg.capsizes, d: reg.gybesV }); /* u: solo i tocchi con la tua barca; reg.contactsPen conta anche due rivali che si toccano per colpa tua */
  function usuAgg(T, c){ /* da torRegistra, nello stesso salvataggio del risultato; c manca se la pagina si e' chiusa senza lasciare il conto */
    const U = usuDi(); if (!U || !(T.finale || T.st !== undefined)) return;
    U.n++; if (c) for (const k of ["u", "s", "d"]) U[k] += c[k] || 0;
    progress.stagione.usu = U;
  }
  // ---- il tasto e la finestra ----
  function usuBtn(){ /* nel menu, sotto «Torneo»; "" fuori dalla stagione della prova */
    const U = usuDi(); if (!U) return ""; const p = usuPeggio(U);
    return `<button class="item wide" id="goUsu"><span class="num">⛵</span><span class="title">La tua barca</span><span class="state ${p ? "todo" : "ok"}">${p ? USU[p][0].toLowerCase() + " " + usuDice(U, p) : "a posto"}</span></button>`;
  }
  function usuDisegno(U){
    const c = p => usuStato(usuPunti(U, p))[1];
    return `<svg viewBox="0 0 220 200" width="220" height="200" role="img" aria-label="La barca: ${Object.keys(USU).map(p => USU[p][0].toLowerCase() + " " + usuDice(U, p)).join(", ")}"><path d="M97 14 Q172 92 178 142 L97 146 Z" style="fill:${c("vela")};fill-opacity:.3;stroke:${c("vela")}" stroke-width="2.5"/><path d="M91 160 V8 M91 150 H182" style="stroke:${c("albero")}" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M22 160 H200 L190 184 H62 Q36 180 22 160 Z" style="fill:${c("scafo")}"/></svg>`;
  }
  function usuMostra(){
    const U = usuDi(); if (!U) return; const S = progress.stagione, p = usuPeggio(U), pari = p && Object.keys(USU).filter(q => usuPunti(U, q) === usuPunti(U, p)).length > 1;
    const riga = q => { const [nome, k, , uno, piu] = USU[q], v = usuPunti(U, q); return `<div class="usu-r"><b>${nome}</b><span>${usuDice(U, q)}</span><i><u style="width:${v}%;background:${usuStato(v)[1]}"></u></i><small>${U[k] ? U[k] + " " + (U[k] > 1 ? piu : uno) : "nessun errore"}</small></div>`; };
    const testa = !U.n ? "Te l'hanno data già un po' usata. Da qui in poi dipende da te." : !p ? "La stai tenendo bene." : pari ? "Più pezzi sono messi male allo stesso modo." : "Il pezzo messo peggio è " + { scafo: "lo scafo: sono gli urti per colpa tua.", albero: "l'albero: sono le strambate violente.", vela: "la vela: sono le scuffie." }[p];
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">La tua barca</h2><span>${U.n ? U.n + (U.n > 1 ? " regate" : " regata") + (ivnChiusa(S) ? ", stagione finita" : "") : "nessuna regata contata"}</span></div>
      <p><b>${testa}</b></p><div class="usu">${usuDisegno(U)}<div>${Object.keys(USU).map(riga).join("")}</div></div>
      <p class="tor-leg">Contano le regate di stagione e la finale. Ogni regata consuma un poco, gli errori molto di più.</p><div class="row"><button class="primary" id="usuChiudi">Chiudi</button></div>`;
    $("usuChiudi").onclick = () => $("torDlg").close(); releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
