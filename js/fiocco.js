// Scuola di vela, fiocco.js — La barca a due del livello Fiocco (solo nella versione di prova, 1.4.47): i numeri del 470 e il fiocco, sopra il motore della Deriva.
// docs/PROPOSTA-FIOCCO-NEL-GIOCO.md (tappa F1) e docs/PROPOSTA-VOCE-193.md (banchi). Il motore e' quello della Deriva: stepFiocco mette per un passo i numeri della barca a due
// in BOAT e RUD2, passa il fiocco con l'aggancio C.fiocco e lo scafo con BOAT.hullF, poi rimette i numeri della Deriva. js/motore.js ha solo questi due agganci e BOAT.hikeIn (1.4.51), che senza
// fiocco non fanno niente. Senza S.fiocco il gioco usa di qui solo luffBarca (l'angolo morto, uguale a BOAT.luffA0).
// Presi dalla Deriva senza cambiarli (ipotesi dichiarate): stabilita' di forma (curva della Deriva per 275 kg), timone (pala e braccio della Deriva, cambia solo Izz),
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
      rollI: 450,       // kg·m², inerzia di rollio: quella della Deriva in proporzione alla massa (ipotesi nostra)
      rollDamp: 900,    // smorzamento del rollio: quello della Deriva in proporzione all'inerzia, 520 · 450 / 260 (ipotesi nostra). 1.4.51: prima era rimasto 520
      hikeIn: 0.45,     // s, il peso rientra in fretta quando le vele si svuotano (in virata); per uscire resta 0,9 come la Deriva. Ipotesi nostra, 1.4.51 (oss. 173)
      hullF: u => { const a = Math.abs(u), V = FIOCCO.V, D = FIOCCO.D, n = V.length - 1;
        const k = a >= V[n] ? D[n] + (D[n] - D[n - 1]) / (V[n] - V[n - 1]) * (a - V[n]) : (() => { let i = 1; while (V[i] < a) i++; return D[i - 1] + (D[i] - D[i - 1]) * (a - V[i - 1]) / (V[i] - V[i - 1]); })();
        return Math.sign(u) * k * 9.80665; } // N: resistenza dello scafo del 470 dritto (F212, tabella in kgf, la stessa dei banchi)
    },
    rud2: { Izz: 500 },  // kg·m², inerzia d'imbardata (stima, banco P5: fra 300 e 800 cambia meno di 0,1 s)
    V: [0, .5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6], D: [0, .4, 1.3, 2.8, 5.3, 9.5, 18, 27.5, 37, 43.3, 48, 52.7, 56.5],
    area: 3.6,          // m², fiocco (F212)
    jMin: 8, jMax: 80,  // gradi dall'asse della barca: fiocco cazzato a ferro e tutto lascato (ipotesi nostre, come il prototipo di ottobre)
    // F214 fig. 15 a), fiocco da solo: portanza e resistenza per incidenza (gradi), lette dal grafico (banco_forze.js)
    JA: [0, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33],
    JL: [0.30, 0.60, 0.75, 0.92, 1.05, 1.20, 1.32, 1.45, 1.52, 1.56, 1.50, 1.42, 1.32, 1.25, 1.15, 1.07, 0.98],
    JDa: [0, 5, 10, 15, 20, 25, 30, 33], JD: [0.05, 0.10, 0.15, 0.25, 0.33, 0.40, 0.50, 0.58],
    CN90: 1.44,         // oltre l'ultima misura il fiocco e' una lastra in stallo: forza perpendicolare 1,44 a 90 gradi (Chalmers e F214, banco_p6b.js)
    // ORC VPP 2026 tab. 5.10, fiocco col tangone (spinnaker asimmetrico su tangone, area x 1,064), da 130 a 180 gradi apparenti
    FA: [130, 150, 170, 180], FD: [0.68, 0.702, 0.655, 0.635], FL: [0.71, 0.391, 0.115, 0], FK: 1.064,
    incAuto: 17         // gradi: il fiocco automatico tiene il fiocco a questa incidenza (poco sotto la portanza massima di F214, 19)
  };
  const fiInterp = (x, X, Y) => { if (x <= X[0]) return Y[0]; for (let i = 1; i < X.length; i++) if (x <= X[i]) return Y[i - 1] + (Y[i] - Y[i - 1]) * (x - X[i - 1]) / (X[i] - X[i - 1]); return Y[Y.length - 1]; };
  function fiCurva(a){ const F = FIOCCO, aU = F.JA[F.JA.length - 1];
    if (a <= aU) return [fiInterp(Math.max(0, a), F.JA, F.JL) * (a < 0 ? Math.max(0, 1 + a / 5) : 1), fiInterp(Math.max(0, a), F.JDa, F.JD)];
    const LU = F.JL[F.JL.length - 1], DU = F.JD[F.JD.length - 1], CNu = Math.hypot(LU, DU), x = Math.min(a, 90), CN = CNu + (F.CN90 - CNu) * (x - aU) / (90 - aU);
    return [CN * Math.cos(x * D2R), CN * Math.sin(x * D2R)]; }
  /* ombra della randa sul fiocco: comincia a 135 gradi apparenti come in ORC §5.6.2 e copre tutto il fiocco da 150 (ipotesi nostra: su una deriva il fiocco
     sta tutto nella scia della randa aperta; F214 a 160 gradi: col fiocco dallo stesso lato spinge la sola randa). Con la forma di ORC fino a 180 la farfalla guadagnava il 2,5% */
  const fiOmbra = A => A <= 135 ? 1 : Math.max(0, 1 - (A - 135) / 15);
  function forzeFiocco(S, C, A, aws, ch, lf){
    const F = FIOCCO, qj = 0.5 * BOAT.rho * F.area * aws * aws * ch;
    S.farfallaOn = !!(S.farfalla && A > 150);
    if (S.farfallaOn){ S.jibAng = 90; return { L: qj * fiInterp(A, F.FA, F.FL) * F.FK, D: qj * fiInterp(A, F.FA, F.FD) * F.FK }; } // a farfalla: dall'altro lato, niente ombra
    const ang = Math.min(F.jMin + (C.jib === undefined ? 0.3 : C.jib) * (F.jMax - F.jMin), Math.max(0, A - 2));
    S.jibAng = ang;
    const [cl, cd] = fiCurva(A - ang), o = fiOmbra(A);
    return { L: qj * cl * lf * o, D: qj * (cd * lf + 0.1 * (1 - lf)) * o }; // vento troppo stretto: il fiocco sbatte come la randa (stesso lf); 0,1 ipotesi nostra
  }
  /* il fiocco automatico (aiuto): la scotta che porta l'incidenza a FIOCCO.incAuto */
  function fioccoAuto(A){ const F = FIOCCO; return Math.max(0, Math.min(1, (A - F.incAuto - F.jMin) / (F.jMax - F.jMin))); }

  // ---- un passo della barca a due ----
  const FI_SALVA_B = {}, FI_SALVA_R = {};
  function stepFiocco(S, C, E, dt){ /* i numeri della Deriva si salvano a ogni passo: il laboratorio (#lab) puo' averli cambiati (revisione) */
    for (const k in FIOCCO.barca) FI_SALVA_B[k] = BOAT[k];
    for (const k in FIOCCO.rud2) FI_SALVA_R[k] = RUD2[k];
    try { Object.assign(BOAT, FIOCCO.barca); Object.assign(RUD2, FIOCCO.rud2); C.fiocco = forzeFiocco; return step(S, C, E, dt); }
    finally { for (const k in FI_SALVA_B){ if (FI_SALVA_B[k] === undefined) delete BOAT[k]; else BOAT[k] = FI_SALVA_B[k]; } Object.assign(RUD2, FI_SALVA_R); delete C.fiocco; }
  }
  const luffBarca = S => S && S.fiocco ? FIOCCO.barca.luffA0 : BOAT.luffA0;
  const passoBarca = (S, C, E, dt) => S.fiocco ? stepFiocco(S, C, E, dt) : step(S, C, E, dt);
