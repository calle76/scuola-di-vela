// Scuola di vela, fiocco.js — La barca a due del livello Fiocco (solo nella versione di prova, 1.4.47): i numeri del 470 e il fiocco, sopra il motore della Deriva.
// docs/PROPOSTA-FIOCCO-NEL-GIOCO.md (tappa F1) e docs/PROPOSTA-VOCE-193.md (banchi). Il motore e' quello della Deriva: stepFiocco mette per un passo i numeri della barca a due
// in BOAT e RUD2, passa il fiocco con l'aggancio C.fiocco e lo scafo con BOAT.hullF, poi rimette i numeri della Deriva. js/motore.js ha solo questi due agganci, BOAT.hikeIn (1.4.51), BOAT.quotaRanda e BOAT.riduci (1.4.53), BOAT.passaPeso, BOAT.passaDa, BOAT.passaU, BOAT.passaR e BOAT.fuori (1.4.54), BOAT.frenoVir (1.4.62), BOAT.acquaLat (1.5.6), che senza
// fiocco non fanno niente. Senza S.fiocco il gioco usa di qui solo luffBarca (l'angolo morto, uguale a BOAT.luffA0).
// Presi dalla Deriva senza cambiarli (ipotesi dichiarate): stabilita' di forma (curva della Deriva per 275 kg), timone (braccio ed effetto della pala della Deriva; cambiano Izz e, dalla 1.4.54, la resistenza),
// riduzione della randa col vento (V84, sui 9,1 m2).

  // ======================================================================
  // LA BARCA A DUE
  // ======================================================================
  const FIOCCO = {
    barca: {
      mass: 275,        // kg, barca ed equipaggio di due (F212, dislocamento del foglio di calcolo)
      length: 4.7,      // m
      sailArea: 9.1,    // m², randa (F212, come i banchi della 193); il fiocco a parte, FIOCCO.area
      zCE: 2.81,        // m, centro velico sull'acqua (F212)
      sailorMass: 130,  // kg, la parte del peso che si sporge (ipotesi nostra) ...
      hikeArm: 1.69,    // m, ... con questo braccio: 130 · 9,81 · 1,69 = 2155 N·m, i 220 kgf·m col trapezio di F4 fig. 4 (il prodiere al trapezio, automatico)
      luffA0: 12,       // gradi di vento apparente sotto cui le vele si sgonfiano: F212 da' spinta positiva gia' a 20 gradi (0,19; -0,04 a 10). La Deriva: 22
      a1: 12,           // gradi di vento apparente da cui la randa comincia a portare (tutta da a1 + V84.w1 = 19): prima valeva quello della Deriva, 19, e a 20 gradi la randa era quasi spenta (forza di lato 0,43; F212 1,25). Voce 219 §18
      rollI: 450,       // kg·m², inerzia di rollio: quella della Deriva in proporzione alla massa (ipotesi nostra)
      rollDamp: 900,    // smorzamento del rollio: quello della Deriva in proporzione all'inerzia, 520 · 450 / 260 (ipotesi nostra). 1.4.51: prima era rimasto 520
      hikeIn: 0.45,     // s, il peso rientra in fretta quando le vele si svuotano (in virata); per uscire resta 0,9 come la Deriva. Ipotesi nostra, 1.4.51 (oss. 173)
      passaPeso: 0.8,   // s, 1.4.54 (voce 200): il peso rimasto sul bordo vecchio rientra alla velocita' di chi va da un bordo all'altro in questo tempo, poi esce di la' col ritardo di sempre (0,9 s). Dalla 1.4.85 dice anche quando partire: in tempo per essere al centro al passaggio del vento. Ipotesi nostra; il velista disegnato ci mette 1,2 s
      passaDa: 12,      // gradi di vento apparente, 1.4.54: girando verso il vento l'equipaggio non comincia a passare prima di qui, quando le vele si sgonfiano (luffA0); dalla 1.4.85 parte in base al tempo che manca al vento: virando deciso, coi 12 gradi da circa 12 nodi in su, piu' tardi con meno. Ipotesi nostra
      passaU: 1,        // m/s, 1.4.54: ... solo se la barca va avanti piu' di cosi': ferma nel vento restava sbilanciata e scuffiava (revisione indipendente). Con la regola della 1.4.85 nei casi provati (H8, H9) non succede piu' neanche senza: resta per prudenza
      passaR: 25,       // gradi/s, 1.4.54: ... e solo se gira decisa: virando piano il peso restava 2 secondi dalla parte sbagliata e si scuffiava anche con 4 nodi (revisione indipendente; provati anche 5 e 15). Dalla 1.4.85 resta per prudenza, come passaU
      fuori: [5, 15],   // gradi, 1.4.54: sbandando sottovento da 5 a 15 gradi l'equipaggio si sporge del tutto, anche se le vele spingono meno (prima guardava solo quelle e a 45 gradi rientrava). Ipotesi nostra, scelta dopo le prove di sperimentale/voce-200/
      frenoVir: true,   // 1.4.62 (voce 200): in virata frenano anche la pala girata e la deriva che piega la rotta (js/motore.js). Nessuna costante nuova
      acquaLat: 100,    // kg, 1.5.6 (voce 230): acqua spostata di lato che frena mentre la barca gira. Conto nostro col metodo di F266, circa 80-118: al 30% quella di scafo, deriva e pala, piu' quella delle vele. Ipotesi: la fonte ha barche a chiglia; l'acqua mossa in avanti e in verticale non e' contata
      quotaRanda: 9.1 / 12.7, // 1.4.53: svergolare abbassa il centro velico solo per la quota della randa
      /* 1.4.53 (F2.0): equipaggio al limite e randa gia' piatta (0,6): non si svergola oltre quanto svergola la randa piatta, si riducono insieme tutte le forze delle due vele,
         come F4 (power-down) e ORC (area). S.pot = quota di forza rimasta; stesso ritardo dell'appiattimento. Quando la randa non e' piu' piatta la forza torna piena poco a poco (costante di 10 s: 0,15, ipotesi nostra):
         senza, dopo una raffica la barca restava piu' lenta (revisione); togliendola di colpo, la riduzione ripartiva tardi e si scuffiava in virata (6 su 144) */
      riduci: (S, t, k, limite, momento) => { const piatta = S.flat < tesaMin(S) + 0.02, p = piatta || S.pot < 1 ? Math.max(S.base === undefined ? 0 : 1 - 0.6 * S.base, Math.min(1, S.pot * limite / Math.max(1, momento))) : 1; /* 1.5.11 (voce 202): con la base in mano al giocatore le vele si riducono da sole solo per quanto e' tesa, al piu' del 60%; il resto e' sbandamento */
        S.pot = Math.min(1, S.pot + (p - S.pot) * k + (piatta ? 0 : (1 - S.pot) * k * 0.15)); return Math.min(t, V84.tw); },
      hullF: u => { const a = Math.abs(u), V = FIOCCO.V, D = FIOCCO.D, n = V.length - 1;
        const k = a >= V[n] ? D[n] + FIOCCO.DV * (a - V[n]) : (() => { let i = 1; while (V[i] < a) i++; return D[i - 1] + (D[i] - D[i - 1]) * (a - V[i - 1]) / (V[i] - V[i - 1]); })();
        return Math.sign(u) * k * 9.80665; } // N: resistenza dello scafo del 470 dritto (F212, tabella in kgf, la stessa dei banchi)
    },
    rud2: { Izz: 500,    // kg·m², inerzia d'imbardata (stima, banco P5: fra 300 e 800 cambia meno di 0,1 s)
      dragK: 184 },      // N·s²/m², 1.4.54: resistenza della pala del 470 (0,169 m²), F4: 12 kgf a 15 gradi e 6 nodi. Prima era rimasta quella della Deriva (117)
    V: [0, .5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6], D: [0, .4, 1.3, 2.8, 5.3, 9.5, 18, 27.5, 37, 43.3, 48, 52.7, 56.5],
    DV: 13.6,           // kgf per m/s oltre la tabella: pendenza fra due punti calcolati in F4 pp. 45-46 (53 kgf a 10,8 nodi, 60 a 11,8; con lo spinnaker e ad angoli diversi, ma all'equilibrio la spinta vale la resistenza). 1.4.53: prima 7,6, l'ultimo tratto di F212
    area: 3.6,          // m², fiocco (F212)
    jMin: 8, jMax: 80,  // gradi dall'asse della barca: fiocco cazzato a ferro e tutto lascato (ipotesi nostre, come il prototipo di ottobre)
    // F214 fig. 15 a), fiocco da solo: portanza e resistenza per incidenza (gradi), lette dal grafico (banco_forze.js)
    JA: [0, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33],
    JL: [0.30, 0.60, 0.75, 0.92, 1.05, 1.20, 1.32, 1.45, 1.52, 1.56, 1.50, 1.42, 1.32, 1.25, 1.15, 1.07, 0.98],
    JDa: [0, 5, 10, 15, 20, 25, 30, 33], JD: [0.05, 0.10, 0.15, 0.25, 0.33, 0.40, 0.50, 0.58],
    CN90: 1.44,         // oltre l'ultima misura il fiocco e' una lastra in stallo: forza perpendicolare 1,44 a 90 gradi (Chalmers e F214, banco_p6b.js)
    // ORC VPP 2026 tab. 5.10, fiocco col tangone (spinnaker asimmetrico su tangone, area x 1,064), da 130 a 180 gradi apparenti
    FA: [130, 150, 170, 180], FD: [0.68, 0.702, 0.655, 0.635], FL: [0.71, 0.391, 0.115, 0], FK: 1.064,
    /* 1.4.52, fiocco a collo: F216 tab. 14, barca col fiocco a collo meno barca col fiocco che sbatte, per vento apparente: spinta avanti, forza di lato sottovento, momento che
       fa poggiare. Oltre 20 gradi restano i valori di 20 e cresce il freno, come una lastra (kX); fra 60 e 90 l'effetto si spegne. F216 divide
       i momenti per area^1,5 (eq. 10-2): S = 12,7 m², L = radice di S. La fonte e' uno yacht di 70 piedi in scala 1:17, col fiocco piu' grande del nostro in proporzione: ipotesi nostra usarla qui */
    K: { A: [0, 5, 15, 20], X: [0.04, -0.01, -0.04, -0.02], Y: [0.31, 0.52, 0.21, 0.18], N: [0.22, 0.25, 0.25, 0.26], S: 12.7, L: Math.sqrt(12.7), kX: 1.44 * 3.6 / 12.7 },
    /* 1.4.53 (F2.0): forza di lato che manca al gioco rispetto a F212 (coefficiente sui 12,7 m², vele regolate per la spinta massima) e spinta del gioco con quella regolazione, per
       vento apparente (sperimentale/fiocco-f2/varianti.js tabella). Fino a 40 gradi niente: la bolina torna gia', e con lo 0,29 di F212 a 40 gradi si scuffiava virando in raffica a 16 nodi (34 su 1296 contro 1; scelta nostra dopo la prova), da 100 a 135 si spegne (ipotesi nostra: F212 finisce a 100) */
    Z: { A: [30, 40, 50, 60, 70, 80, 90, 100, 135], Y: [0, 0, 0.43, 0.53, 0.56, 0.53, 0.50, 0.53, 0], X: [0.47, 0.69, 0.84, 0.96, 1.11, 1.20, 1.28, 1.31, 1.31] },
    incAuto: 17         // gradi: il fiocco automatico tiene il fiocco a questa incidenza (poco sotto la portanza massima di F214, 19)
  };
  const fiInterp = (x, X, Y) => { if (x <= X[0]) return Y[0]; for (let i = 1; i < X.length; i++) if (x <= X[i]) return Y[i - 1] + (Y[i] - Y[i - 1]) * (x - X[i - 1]) / (X[i] - X[i - 1]); return Y[Y.length - 1]; };
  function fiCurva(a){ const F = FIOCCO, aU = F.JA[F.JA.length - 1];
    if (a <= aU) return [fiInterp(Math.max(0, a), F.JA, F.JL) * (a < 0 ? Math.max(0, 1 + a / 5) : 1), fiInterp(Math.max(0, a), F.JDa, F.JD)];
    const LU = F.JL[F.JL.length - 1], DU = F.JD[F.JD.length - 1], CNu = Math.hypot(LU, DU), x = Math.min(a, 90), CN = CNu + (F.CN90 - CNu) * (x - aU) / (90 - aU);
    return [CN * Math.cos(x * D2R), CN * Math.sin(x * D2R)]; }
  /* ombra della randa sul fiocco: comincia a 135 gradi apparenti come in ORC §5.6.2 e copre tutto il fiocco da 150 (ipotesi nostra: su una deriva il fiocco
     sta tutto nella scia della randa aperta. L'ultima misura con randa e fiocco dallo stesso lato, F214 fig. 10, e' a 135 gradi e li' spinge gia' circa quanto la sola randa: un punto solo). Con la forma di ORC fino a 180 la farfalla guadagnava il 2,5% */
  const fiOmbra = A => A <= 135 ? 1 : Math.max(0, 1 - (A - 135) / 15);
  function fioccoNormale(S, C, A, aws, ch, lf){
    const F = FIOCCO, qj = 0.5 * BOAT.rho * F.area * aws * aws * ch;
    S.farfallaOn = !!(S.farfalla && A > (S.farfallaOn ? 145 : 150)); /* 1.4.56 (oss. 179): torna dall'altro lato sotto 145, ipotesi nostra; con un angolo solo saltava a ogni istante (misurato: bastano 148) */
    if (S.farfallaOn){ if (S.fiLato) S.fiLato = 0; /* il prodiere ci mette il tangone: e' una farfalla vera */ S.jibAng = 90; S.jibSbatte = false; return { L: qj * fiInterp(A, F.FA, F.FL) * F.FK, D: qj * fiInterp(A, F.FA, F.FD) * F.FK }; } // a farfalla: dall'altro lato, niente ombra
    const sc = F.jMin + (C.jib === undefined ? 0.3 : C.jib) * (F.jMax - F.jMin), ang = Math.min(sc, Math.max(0, A - 2)); /* 1.4.81 (voce 219 §27): il fiocco si disegna al piu' a 2 gradi dal vento, ma se la scotta lo lascerebbe andare oltre sbatte e non porta (fino a 1.4.80 portava ancora meta' della forza) */
    if (S.fiLato && S.fiLato === -S.boomSide){ S.jibAng = 25 + 20 * Math.max(0, Math.min(1, (A - 75) / 15)); S.jibSbatte = true; return { L: 0, D: 0 }; } /* 1.5.8 (voce 228 §9): rimasto dal lato vecchio, non spinge finche' non si preme E. I gradi sono solo disegno: 45, che scendono ai 25 di quando e' a collo */
    S.jibAng = ang; S.jibSbatte = sc > A; /* js/disegno.js: la scotta lo lascia andare oltre il vento */
    const sb = Math.max(0, Math.min(1, (sc - A) / 5)), [cl, cd0] = fiCurva(Math.min(A - ang, A - sc)), cd = cd0 * (1 - sb) + 0.1 * sb, o = fiOmbra(A);
    return { L: qj * cl * lf * o, D: qj * (cd * lf + 0.1 * (1 - lf)) * o }; // vento troppo stretto: il fiocco sbatte come la randa (stesso lf); 0,1 ipotesi nostra
  }
  /* 1.4.53: le due vele insieme: fiocco, piu' la forza di lato che manca (in proporzione alla spinta che le vele danno davvero: lascate o troppo cazzate ne danno meno), per la quota S.pot */
  function forzeFiocco(S, C, A, aws, ch, lf, Lr, Dr){ if (S.pot === undefined) S.pot = 1;
    const J = forzaFiocco(S, C, A, aws, ch, lf), L = Lr + J.L, D = Dr + J.D, a = A * D2R, Z = FIOCCO.Z, qs = 0.5 * BOAT.rho * aws * aws * ch * FIOCCO.K.S;
    const y = S.colloLato && S.colloLato === -S.boomSide ? 0 : fiInterp(A, Z.A, Z.Y) * Math.max(0, Math.min(1, (L * Math.sin(a) - D * Math.cos(a)) / Math.max(1e-9, qs * fiInterp(A, Z.A, Z.X)))) * qs;
    const D1 = S.base === undefined ? 0 : TESA.frena * Math.max(0, Math.abs(S.heel) - TESA.da) * D2R * (1 - S.base) * qs; /* 1.5.11: randa grassa e barca sbandata */
    return { L: (L + y * Math.cos(a)) * S.pot - Lr, D: (D + y * Math.sin(a)) * S.pot + D1 - Dr }; }
  function forzaFiocco(S, C, A, aws, ch, lf){
    const nc = S.colloLato && S.colloLato === -S.boomSide ? Math.max(0, Math.min(1, (90 - A) / 30)) : 0; S.collo = nc >= 0.5; S.colloN = 0; /* a collo: tenuto dal lato sopravento */
    const J = fioccoNormale(S, C, A, aws, ch, lf); if (!nc) return J;
    /* a collo il fiocco sbatterebbe (0,1 di resistenza, come sopra), piu' la differenza misurata in F216; fra 60 e 90 gradi torna poco a poco quello normale */
    const K = FIOCCO.K, qa = 0.5 * BOAT.rho * aws * aws * ch, qs = qa * K.S, a = A * D2R, X = (fiInterp(A, K.A, K.X) - K.kX * Math.sin(Math.max(0, A - 20) * D2R)) * qs, Y = fiInterp(A, K.A, K.Y) * qs;
    if (S.collo){ S.jibAng = 25; S.jibSbatte = false; } S.colloN = nc * fiInterp(A, K.A, K.N) * qs * K.L;
    return { L: nc * (Y * Math.cos(a) + X * Math.sin(a)) + (1 - nc) * J.L, D: nc * (Y * Math.sin(a) - X * Math.cos(a) + 0.1 * qa * FIOCCO.area) + (1 - nc) * J.D };
  }
  /* il fiocco automatico (aiuto): la scotta che porta l'incidenza a FIOCCO.incAuto */
  /* 1.4.75 (voce 219 §14): col vento forte si lasca. Quando la randa si appiattisce perche' l'equipaggio e' al limite (S.flat sotto 1) l'incidenza scende da 17 fino a 12,5 gradi (sotto 12 si agita il filetto);
     se la barca sbanda oltre 12 gradi si lasca ancora, un grado per grado, come la sicurezza della scotta automatica. Numeri scelti sulle prove (sperimentale/voce-219/): prima a 20-22 nodi costava fino al 17%. Senza S resta 17 */
  function fioccoAuto(A, S){ const F = FIOCCO, fl = S && S.flat !== undefined ? S.flat : 1, inc = S ? Math.max(2, Math.max(12.5, F.incAuto - 15 * (1 - fl)) - Math.max(0, Math.abs(S.heel || 0) - 12)) : F.incAuto;
    return Math.max(0, Math.min(1, (A - inc - F.jMin) / (F.jMax - F.jMin))); }

  // ---- i filetti sulle due vele (1.4.55, voce 201, docs/archivio/PROPOSTA-VOCE-201.md) ----
  // Solo lettura per disegno e consigli: la fisica non li usa. Dove stanno e come si leggono: F66, F67, F222, F223 (barche in generale, non 470). Le soglie in gradi sono ipotesi nostre.
  const FILETTI = { lasco: 12, cazzato: 23, va: 22, via: 27, ritmo: 0.8, colore: "#D6249F" }; /* incidenza del fiocco sotto e sopra cui si agita un filetto; incidenza della randa da cui quello della balumina va e viene, e da cui sparisce; volte al secondo */
  /* fiocco: "ok" dritti, "wind" si agita il sopravento, "lee" il sottovento, "flog" tutti e due (nel vento o a collo), "dietro" vento da dietro: nessuna regolazione li fa scorrere.
     nascosto: parte del tempo in cui il filetto della balumina della randa sta dietro la vela, da 0 a 1 */
  function filettiFiocco(S, info){ const A = Math.abs(info.awa), T = FILETTI, i = A - (S.jibAng === undefined ? FIOCCO.jMin : S.jibAng);
    return { fiocco: S.fiLato || S.collo || A < luffBarca(S) + BOAT.luffW * 0.5 ? "flog" : S.farfallaOn || A - FIOCCO.jMax > T.cazzato ? "dietro" : i < T.lasco ? "wind" : i > T.cazzato ? "lee" : "ok",
      nascosto: S.pushing ? 0 : Math.max(0, Math.min(1, (info.alpha - T.va) / (T.via - T.va))) }; } /* boma spinto: la randa prende il vento al contrario, l'incidenza della scotta non vale */
  /* il filetto della balumina si vede adesso? Sparisce per la quota giusta di ogni giro, con un ritmo un po' irregolare */
  const baluminaVista = (nascosto, t) => { const g = t * FILETTI.ritmo + 0.15 * Math.sin(t * 1.7); return g - Math.floor(g) >= nascosto; };
  /* il consiglio: prima il fiocco, poi la randa (Massimo, oss. 177). I = readI() */
  function consiglioFiocco(S, C, info, I){ const f = filettiFiocco(S, info).fiocco;
    if (S.fiLato) return ["bad", fioccoDiLa(info.awa, I.tt)];
    if (S.collo) return ["", Math.abs(info.awa) < 20 || S.u < 0.5 ? "Fiocco a collo: tieni C finché la barca riparte." : "Fiocco a collo: lascia C, adesso il fiocco ti frena."];
    if (I.tt === "flog") return ["bad", "Troppo vicino al vento: le vele sbattono. Poggia."];
    if (f === "dietro") return I.alpha > FILETTI.via && I.sheet <= 0.99 ? ["", "Vento da dietro: lasca la randa."]
      : ["good", "Vento da dietro: vele larghe. Qui i filetti del fiocco non servono."];
    /* 1.4.75 (revisione della voce 219): se e' l'automatico che lasca perche' la barca sbanda, dire «cazzalo» era il consiglio opposto */
    if (f === "wind" && S.fioccoAuto && Math.abs(S.heel) > 12) return ["", "Barca sbandata: il prodiere sta lascando il fiocco."];
    if (f === "wind") return ["bad", "Fiocco: si agita il filetto sopravento. Poggia."];
    if (f === "lee") return ["bad", "Fiocco: si agita il filetto sottovento. Orza."];
    if (I.tt === "wind") return ["bad", "Il fiocco va bene. La randa sbatte: cazzala, oppure poggia."];
    if (I.tt === "lee") return ["bad", "Il fiocco va bene. Il filetto della randa è sparito dietro la vela: lascala."];
    /* sotto 16 gradi cazzare fa guadagnare solo se l'equipaggio regge ancora (randa non appiattita): tests/fisica/fiocco_consiglio.js. La scotta automatica tiene 17 di bolina: a 17 il testo lampeggiava (revisione) */
    if (I.alpha < 16 && I.sheet > 0.01 && S.flat >= 0.9) return ["", "I filetti sono dritti, ma cazzando un po' la randa vai più veloce."];
    if (I.alpha > 24.5) return ["", "Il filetto della randa sparisce spesso: lascala un po'."];
    return ["good", "Filetti dritti: vele regolate."]; }

  // ---- la chiamata per la strambata (1.5.7, voce 228, docs/PROPOSTA-VOCE-228.md) ----
  // Tasto E: «Pronti all'abbattuta?», il prodiere toglie il tangone, va al centro e risponde «Pronti!»; quando passa il boma, «Abbatto!». La barca la porta sempre il giocatore.
  // Senza chiamata il boma passa lo stesso, il prodiere va di la' in ritardo e il fiocco resta dal lato vecchio (S.fiLato) senza spingere: non torna a posto da solo, lo passa ancora E (1.5.8, Ale; l'ordine «passa fiocco» e' di F271).
  // A farfalla no: il fiocco e' gia' dal lato che diventa quello giusto. Parole: F61, una fonte sola e informale. Secondi e gradi sono ipotesi nostre. I rivali e i piloti dei collaudi chiamano sempre (S.chiamaSempre)
  const CHIAMA = { pronti: 1.5, tangone: 2, vale: 10, da: 110, no: 100, ritardo: 1, albero: 1.4 }; /* albero: togliendo la farfalla, dopo 1,4 s il fiocco e' passato davanti all'albero (come nel disegno, FARF) */
  const fioccoDiLa = (awa, tt) => tt === "flog" ? "Troppo vicino al vento: poggia. Il fiocco è rimasto dall'altro lato: premi E." : `Il fiocco è rimasto dall'altro lato e ${Math.abs(awa) < 90 ? "ti frena" : "non spinge"}: premi E, il prodiere lo passa.`;
  function chiamaStrambata(){
    if (S.capsized || S.chiama) return;
    if (S.fiLato){ S.fiLato = S.colloLato = 0; toast("«Passa il fiocco!»"); return; } /* a ogni andatura */
    if (Math.abs(norm180(local.twd - S.h)) < CHIAMA.da){ toast("La strambata si chiama col vento da dietro: prima poggia"); return; }
    S.chiama = { t: 0, pronto: CHIAMA.pronti + (S.farfallaOn || S.farfV > 0 && !S.farfS ? CHIAMA.tangone : 0) /* anche se la sta gia' togliendo */, detto: false, farf: S.farfallaOn }; S.farfalla = false;
    toast("«Pronti all'abbattuta?»", S.chiama.pronto); }
  function chiamaPasso(dt){ const c = S.chiama; if (!c) return; c.t += dt;
    if (S.capsized){ S.chiama = null; return; }
    if (Math.abs(norm180(local.twd - S.h)) < CHIAMA.no){ S.chiama = null; toast("Hai orzato: strambata annullata"); return; }
    if (!c.detto && c.t >= c.pronto){ c.detto = true; toast("«Pronti!» Cazza la randa e poggia", 4); }
    if (c.t > c.pronto + CHIAMA.vale){ S.chiama = null; toast("La chiamata è scaduta: se vuoi strambare premi ancora E"); } }
  /* quando passa il boma: testo vuoto se il prodiere era pronto, se no il perche'. Non pronto: resta dal lato vecchio, che adesso e' sottovento, e la farfalla si toglie da sola (se no chi chiama perdeva strada e chi non chiama no: revisione).
     giaGiusto: il fiocco era rimasto di la' e il boma e' tornato dalla sua parte */
  function chiamaBoma(giaGiusto){ const c = S.chiama; S.chiama = null; if (!S.fiocco || S.chiamaSempre || c && c.detto) return "";
    if (!S.farfallaOn && !giaGiusto && !(c && c.farf && c.t < CHIAMA.albero)) S.fiLato = -S.boomSide;
    S.hikeP = -Math.abs(S.hike); S.ritT = CHIAMA.ritardo; S.farfalla = false; const t = c ? "Il prodiere non era ancora pronto" : "Strambata senza chiamare";
    return t + (S.fiLato ? ": il fiocco è rimasto di là. Premi E" : ": il prodiere passa in ritardo"); }

  // ---- un passo della barca a due ----
  const FI_SALVA_B = {}, FI_SALVA_R = {};
  function stepFiocco(S, C, E, dt){ /* i numeri della Deriva si salvano a ogni passo: il laboratorio (#lab) puo' averli cambiati (revisione) */
    /* 1.4.52: C tenuto premuto, il fiocco resta dal lato dov'e' (passato il vento e' a collo); a barca ferma o che va indietro con la prua nel vento va subito sopravento */
    if (S.fiLato && S.fiLato === -S.boomSide) S.colloLato = S.fiLato; /* 1.5.8: strambato senza chiamare; se si orza sotto i 90 gradi e' a collo, con lo stesso modello del tasto C */
    else if (!C.collo) S.colloLato = 0; else if (!S.colloLato){ const a = norm180(E.twd - S.h); S.colloLato = S.u < BOAT.ironsU && Math.abs(a) < BOAT.ironsA ? (a >= 0 ? 1 : -1) : S.boomSide; }
    for (const k in FIOCCO.barca) FI_SALVA_B[k] = BOAT[k];
    for (const k in FIOCCO.rud2) FI_SALVA_R[k] = RUD2[k];
    try { Object.assign(BOAT, FIOCCO.barca); Object.assign(RUD2, FIOCCO.rud2); C.fiocco = forzeFiocco; const lato = S.colloLato, info = step(S, C, E, dt);
      if (S.colloN) S.r -= lato * S.colloN / RUD2.Izz * dt / D2R; /* il fiocco a collo spinge la prua dall'altra parte */
      return info; }
    finally { for (const k in FI_SALVA_B){ if (FI_SALVA_B[k] === undefined) delete BOAT[k]; else BOAT[k] = FI_SALVA_B[k]; } Object.assign(RUD2, FI_SALVA_R); delete C.fiocco; }
  }
  const luffBarca = S => S && S.fiocco ? FIOCCO.barca.luffA0 : BOAT.luffA0;
  // ---- regate (F2.2, docs/PROPOSTA-FIOCCO-F2.md): misure della barca in gara, scuffia, fiocco dei rivali ----
  const lungB = S => S && S.fiocco ? FIOCCO.barca.length : BOAT.length; // m, lunghezza della barca di S
  /* la barca a due in virata cambia lato sottovento e lo sbandamento cambia segno (1.4.54): il limite e' lo stesso dalle due parti, se no fra 45 e 60 gradi scuffiava solo per il cambio di segno. La Deriva resta a +60 e -45 */
  const scuffiaOra = S => S.heel > BOAT.capsizeAt || S.heel < (S.latoV ? -BOAT.capsizeAt : -45);
  /* il fiocco dei rivali: automatico come l'aiuto del giocatore, a farfalla quando il vento apparente lo permette; con la randa mollata del tutto (attesa, freno) si molla anche lui: con l'automatico la barca non si fermava */
  function fioccoRivale(S, C, info){ if (!S.fiocco) return; S.farfalla = true; C.jib = C.sheet > 0.9 ? 1 : fioccoAuto(Math.abs(info ? info.awa : 60), S); }
  const passoBarca = (S, C, E, dt) => S.fiocco ? stepFiocco(S, C, E, dt) : step(S, C, E, dt);
