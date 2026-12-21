  /* voce 214 (docs/PROPOSTA-VOCE-214.md; F224, F226, F15 regole 14-18): chi deve evitare sceglie prua e andatura guardando tutte le barche vicine; le regole sono divieti.
     Senza bisogno (nessuna barca entro D_CEDE m con i centri a meno di BIS214 lunghezze entro T_CEDE s, ne' una entro ULTIMO lunghezze che si avvicina) resta la guida di oggi (cedeAvv1b).
     Costanti: ipotesi nostre, scritte nella proposta; FR_TAB e FR_T dal banco sperimentale/voce-214/frenata.js e taglio.js */
  const BIS214 = __BIS__, P214 = 5, A214 = 90, C214 = 1, N214 = 6, DAV214 = 3, ULT214 = 3, TIENI214 = 2, PESOFR214 = __PESOFR__, FR_T = 5.9, UMIN214 = 1.2, ISH214 = __ISH__, ISS214 = __ISS__, USC214 = 3, USCT214 = 3, LATO214 = __LATO__, GIRA214 = __GIRA__, VIC214 = __VIC__, BOA214 = 20, DEVB214 = 45; /* VIC214 (21 dic, dopo la conferma): 1 = lettera z, entro BOA214 m dalla boa da girare scarti al piu' DEVB214 gradi dalla rotta; 2 = lettera y, entro BOA214 m guida di oggi */ /* ISH214, ISS214: isteresi (21 dic, scritta dopo la conferma: lettere h e s della copia); dentro lo stato «devo evitare» si resta finche' (h) il passaggio previsto e' sotto USC214 lunghezze, o (s) per USCT214 s dall'ultimo bisogno; con tutte e due si esce quando lo dicono tutte e due. FR_T: chi lasca tutto perde il 40% della velocita' in 3 s (banco: dal 21 al 52%), u(t) = u0 exp(-t / FR_T), mai sotto UMIN214 */
  function deve214(b, o){ /* chi cede fra b e o come la giuria (anche la 18 dentro la zona), senza scrivere la memoria della regola 16 */
    if (R.giri && (subordinata(b) || subordinata(o))) return chiCede(b, o).cede === b; /* regola 21 sopra la 18, come la giuria (revisore) */
    const z = debito18(b, o); if (z) return z.deve === b;
    if (!guarda()) return chiCede(b, o).cede === b;
    const i = R.boats.indexOf(b), j = R.boats.indexOf(o), p = R.prec && R.prec[Math.min(i, j) + "-" + Math.max(i, j)], pa = p ? p.acc : undefined; /* esonero431a puo' scrivere p.acc (revisore) */
    const m = R.r16, c = m ? Object.assign({}, m) : undefined, r = chiCede1516(b, o, true); R.r16 = c; if (p) p.acc = pa; return r.cede === b;
  }
  function polU214(tws, a){ const r = rotRiga(tws), x = Math.max(0, Math.min(r.length - 1.001, (Math.abs(a) - 30) / 5)), i = Math.floor(x), f = x - i; return r[i][0] * (1 - f) + r[i + 1][0] * f; }
  /* previsione fra gli scafi: b gira verso h a ACCOSTA e va a u; o gira verso la prua che ha pubblicato e va alla sua velocita'. Si ferma sotto «stop» m.
     Ritorna la distanza minima, il primo istante sotto C214 m (tc, o null) e se al momento piu' vicino (dopo l'istante 0) b sta davanti alla prua di o entro DAV214 lunghezze */
  /* m/s persi in 3 s lascando tutto, dal banco sperimentale/voce-214/taglio.txt: venti 6, 10, 14 nodi, angoli dal vento 45-130 ogni 5 gradi. La frenata esiste dove sono almeno FR_MIN (proposta, punto 7) */
  const FR_TAB = {"deriva": [[0.61, 0.67, 0.71, 0.73, 0.75, 0.76, 0.75, 0.72, 0.66, 0.6, 0.55, 0.53, 0.5, 0.47, 0.44, 0.38, 0.26, 0.13], [1.18, 1.27, 1.36, 1.44, 1.5, 1.52, 1.45, 1.32, 1.19, 1.11, 1.07, 1.03, 0.98, 0.92, 0.71, 0.47, 0.26, 0.06], [1.45, 1.54, 1.64, 1.73, 1.84, 1.97, 2.12, 2.25, 2.35, 2.24, 2.13, 2.02, 1.91, 1.63, 1.2, 0.77, 0.37, 0.01]], "fiocco": [[0.48, 0.53, 0.58, 0.62, 0.66, 0.66, 0.66, 0.65, 0.62, 0.59, 0.53, 0.49, 0.47, 0.44, 0.42, 0.37, 0.28, 0.15], [0.91, 1.0, 1.07, 1.14, 1.19, 1.2, 1.17, 1.1, 1.03, 0.96, 0.93, 0.9, 0.87, 0.81, 0.68, 0.46, 0.25, 0.09], [1.3, 1.47, 1.64, 1.86, 2.13, 2.25, 2.23, 2.18, 2.23, 2.04, 1.86, 1.76, 1.62, 1.36, 0.96, 0.61, 0.29, 0.04]]}, FR_MIN = 0.5;
  function frenaUtile(twa, tws){ const T = FR_TAB[R.fiocco ? "fiocco" : "deriva"], a = Math.abs(twa); if (a < 45 || a > 130) return false;
    const kn = Math.max(6, Math.min(14, tws * 1.9438)), i = Math.min(1, Math.floor((kn - 6) / 4)), f = (kn - 6 - 4 * i) / 4, j = Math.min(T[0].length - 2, Math.floor((a - 45) / 5)), g = (a - 45 - 5 * j) / 5;
    const v = k => T[k][j] * (1 - g) + T[k][j + 1] * g; return v(i) * (1 - f) + v(i + 1) * f >= FR_MIN; }
  const uFr = (u0, t) => Math.max(UMIN214, u0 * Math.exp(-t / FR_T));
  function gira214(b, h, sempre){ /* di quanto gira la prua andando verso h senza passare col vento in prua ne' in poppa (le scelte sono sulle stesse mure); lettera r per sim214, sempre per storta214 (21 dic) */
    const s = b.S; if (!(GIRA214 || sempre)) return norm180(h - s.h); const tw = windOf(b), t0 = norm180(tw - s.h), t1 = norm180(tw - h);
    return t0 !== 0 && sgn(t0) === sgn(t1) ? t0 - t1 : norm180(h - s.h); }
  function sim214(b, h, u, o, stop, T, fr){ /* fr: b frena (velocita' che cala da quella di adesso); o frena se ha pubblicato u214 */
    const s = b.S, h2 = LB / 2, dh = gira214(b, h), gv = sgn(dh), tg = Math.abs(dh) / ACCOSTA;
    const ho = o.nd214 != null ? o.nd214 : o.ndCede != null ? o.ndCede : o.S.h, uo = o.S.u, ofr = o.u214 != null, dho = GIRA214 ? gira214(o, ho) : norm180(ho - o.S.h), tgo = Math.abs(dho) / ACCOSTA, gvo = sgn(dho);
    let px = s.x, py = s.y, qx = o.S.x, qy = o.S.y, min = 1e9, tc = null, dav = false;
    for (let t = 0; t <= T + 1e-9; t += PASSO_ACC){
      const hh = t < tg ? s.h + gv * ACCOSTA * t : h, fx = Math.sin(hh * D2R), fy = -Math.cos(hh * D2R), hq = t < tgo ? o.S.h + gvo * ACCOSTA * t : ho, gx = Math.sin(hq * D2R), gy = -Math.cos(hq * D2R);
      const d = distSeg(px - fx * h2, py - fy * h2, px + fx * h2, py + fy * h2, qx - gx * h2, qy - gy * h2, qx + gx * h2, qy + gy * h2);
      if (d < C214 && tc === null) tc = t;
      if (d < min){ min = d; const ex = px - (qx + gx * h2), ey = py - (qy + gy * h2); dav = t > 0 && ex * gx + ey * gy > 0 && Math.hypot(ex, ey) < DAV214 * LB; }
      if (min < stop) break;
      const ub = fr ? uFr(s.u, t) : u, uq = ofr ? uFr(uo, t) : uo;
      px += fx * ub * PASSO_ACC; py += fy * ub * PASSO_ACC; qx += gx * uq * PASSO_ACC; qy += gy * uq * PASSO_ACC;
    }
    return { min, tc, dav };
  }
  function bisogno214(b, K){ K = K === undefined ? BIS214 : K;
    const s = b.S, L = LB, vx = Math.sin(s.h * D2R) * s.u, vy = -Math.cos(s.h * D2R) * s.u;
    for (const o of R.boats){
      if (o === b || o.fin !== null || o.dnf || o.S.capsized) continue;
      const rx = o.S.x - s.x, ry = o.S.y - s.y, d = Math.hypot(rx, ry); if (d > D_CEDE) continue;
      const wx = Math.sin(o.S.h * D2R) * o.S.u - vx, wy = -Math.cos(o.S.h * D2R) * o.S.u - vy, w2 = wx * wx + wy * wy, t = w2 > 1e-6 ? Math.max(0, -(rx * wx + ry * wy) / w2) : 0;
      if (t <= T_CEDE && Math.hypot(rx + wx * t, ry + wy * t) < K * L) return true;
      if (K > 0 && d < ULTIMO * L && rx * wx + ry * wy < 0) return true; /* come la condizione «vic» della voce 98 */
    }
    return false;
  }
  function storta214(b, h, u, m){ /* lettera o (21 dic, dopo la conferma): la rotta prevista (accosta a ACCOSTA, poi dritta a u) attraversa entro T_CEDE s la semiretta d'uscita della boa nel verso sbagliato, come la conta roundCheck */
    const s = b.S, dh = gira214(b, h, true), gv = sgn(dh), tg = Math.abs(dh) / ACCOSTA, sg = m.sb ? -1 : 1; let px = s.x, py = s.y, pa = null;
    for (let t = 0; t <= T_CEDE + 1e-9; t += 0.5){
      const hh = t < tg ? s.h + gv * ACCOSTA * t : h;
      if (Math.hypot(px - m.x, py - m.y) >= 1.5){ const a = sg * norm180(bearingTo(m, { x: px, y: py }) - m.out); if (pa !== null && Math.abs(a) <= 90 && Math.abs(pa) <= 90 && pa < 0 && a >= 0) return true; /* roundCheck: da pa >= 0 ad a < 0 e' il giro giusto (+1), il contrario e' il lato sbagliato (revisore, 21 dic: prima era rovesciato) */ pa = a; }
      px += Math.sin(hh * D2R) * u * 0.5; py -= Math.cos(hh * D2R) * u * 0.5;
    }
    return false;
  }
  function esci214(b){ b.d214 = null; b.nd214 = null; b.u214 = null; b.frena214 = false; } /* nd214, u214 e frena214 si azzerano anche a ogni passo, all'inizio di aiControl */
  function cede214(b, desired, twd, side, ai){
    const s = b.S, L = LB, w = windAt(s.x, s.y);
    if (b.virando){ b.t214 = null; if (b.d214){ esci214(b); b.cedeA = null; b.cedeDa = null; b.rottaU = null; } return cedeAvv1b(b, desired, twd, side, ai); }
    if (VIC214 === 2){ const m = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null; /* lettera y: entro BOA214 m dalla boa da girare decide la guida di oggi, con le sue memorie intatte (revisore, 21 dic: prima il controllo veniva dopo l'azzeramento e dopo la decisione tenuta) */
      if (m && Math.hypot(m.x - s.x, m.y - s.y) < BOA214){ R.n214y = (R.n214y || 0) + 1; b.t214 = null; if (b.d214){ esci214(b); b.cedeA = null; b.cedeDa = null; b.rottaU = null; } return cedeAvv1b(b, desired, twd, side, ai); } }
    const vic = R.boats.filter(o => o !== b && o.fin === null && !o.dnf && !o.S.capsized && Math.hypot(o.S.x - s.x, o.S.y - s.y) <= D_CEDE);
    /* decisione tenuta TIENI214 s, salvo contatto entro 2 s o cambio di mure di b o della barca a cui cedeva */
    const D = b.d214;
    if (D && R.t < D.fino && tackOf(b) === D.tb && b.leg === D.leg && !(D.o && (D.o.fin !== null || D.o.dnf || D.o.S.capsized || tackOf(D.o) !== D.to)) && !vic.some(o => sim214(b, D.h, D.u, o, C214, 2, D.fr).tc !== null)){
      b.frena214 = D.fr; b.nd214 = D.h; b.u214 = D.fr ? 1 : null; R.n214t = (R.n214t || 0) + 1; return D.h; }
    const bis = bisogno214(b); if (bis) b.t214 = R.t;
    const resta = !bis && b.t214 != null && ((ISH214 && bisogno214(b, USC214)) || (ISS214 && R.t - b.t214 < USCT214)); if (resta) R.n214i = (R.n214i || 0) + 1;
    if (!bis && !resta){ b.t214 = null; if (D || b.nd214 != null){ esci214(b); b.cedeA = null; b.cedeDa = null; b.rottaU = null; } return cedeAvv1b(b, desired, twd, side, ai); }
    b.hp114 = null; b.cm = null; b.cedeDa = null; b.rottaU = null;
    /* chi cede a chi: tenuto finche' l'altra resta entro D_CEDE m e nessuna delle due cambia mure */
    /* chi cede a chi: rifatto a ogni decisione nuova (revisore); resta fermo solo «cedo a quella barca» (la decisione di prima), finche' e' entro D_CEDE m, nessuna delle due cambia mure e non si apre un debito della 18 */
    const rel = new Map(), Dp = D && D.o && vic.includes(D.o) && tackOf(D.o) === D.to && tackOf(b) === D.tb && b.leg === D.leg && !!debito18(b, D.o) === D.z18 ? D.o : null;
    for (const o of vic) rel.set(o, { deve: o === Dp ? true : deve214(b, o), ha: o === Dp ? false : deve214(o, b) }); /* ha: o deve tenersi lontana da b (regole 15 e 16 per b) */
    const devoA = vic.filter(o => rel.get(o).deve);
    const lato = side, rotta = sgn(norm180(twd - desired)) === side ? desired : twd - side * ai.up;
    const d0 = new Map(vic.map(o => [o, sim214(b, s.h, s.u, o, -1, 0).min])); /* distanza fra gli scafi adesso */
    const uPol = h => Math.max(UMIN214, polU214(w.tws, norm180(twd - h)));
    /* ostacolo: barca a cui b non deve cedere, con contatto entro ULT214 s o scafo gia' entro ULTIMO lunghezze */
    const ost = (o, r) => !rel.get(o).deve && (d0.get(o) < ULTIMO * L || (r.tc !== null && r.tc <= ULT214));
    if (!devoA.length){ /* chi ha la precedenza e non deve evitare nessuno tiene la rotta, se tenendola non ha ostacoli */
      const u = uPol(desired); if (!vic.some(o => ost(o, sim214(b, desired, u, o, -1, T_CEDE)))){ if (D || b.nd214 != null) esci214(b); b.cedeA = null; return desired; } }
    /* le scelte: prue ogni P214 gradi entro A214 dalla rotta voluta, sulle stesse mure, coi filtri di oggi */
    const mk = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null, boa = mk && mk.out !== undefined && Math.hypot(mk.x - s.x, mk.y - s.y) < 40 ? { x: mk.x, y: mk.y, ox: Math.sin(mk.out * D2R), oy: -Math.cos(mk.out * D2R) } : null;
    const vB = (() => { const m = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null; return !!m && Math.hypot(m.x - s.x, m.y - s.y) < BOA214; })();
    const C = [], tieni207 = new Map(), mL = b.leg >= 1 && b.leg <= R.marks.length && !R.marks[b.leg - 1].g && R.marks[b.leg - 1].out !== undefined ? R.marks[b.leg - 1] : null;
    for (let k = -A214 / P214; k <= A214 / P214; k++){
      const h = norm360(rotta + k * P214), t2 = norm180(twd - h);
      if (sgn(t2) !== lato || Math.abs(t2) < ai.up - 2 || Math.abs(t2) > 172) continue;
      if (Math.abs(norm180(twd - rotta)) > 100 && Math.abs(t2) < 90) continue; /* chi scende non torna verso la bolina */
      if (s.u < U_ABBRIVIO && Math.abs(t2) < ai.up + 10) continue; /* lenta non orza */
      if (boa){ const px = s.x + Math.sin(h * D2R) * 25, py = s.y - Math.cos(h * D2R) * 25; if (Math.hypot(px - boa.x, py - boa.y) < Math.hypot(s.x - boa.x, s.y - boa.y) - 10 && (px - boa.x) * boa.ox + (py - boa.y) * boa.oy < 0) continue; }
      if (VIC214 === 1 && vB && Math.abs(k * P214) > DEVB214) continue;
      if (LATO214 && mL && storta214(b, h, uPol(h), mL)){ R.n214o = (R.n214o || 0) + 1; continue; }
      let ad = false; /* voce 207: con le stesse mure non si gira addosso a chi si deve lasciar passare */
      for (const o of devoA) if (tackOf(o) === tackOf(b)){ const dn = norm180(h - s.h), relB = norm180(bearingTo(s, o.S) - s.h); if (Math.abs(dn) > 0.5 && (dn > 0) === (relB >= 0)){ const g = sim214(b, h, uPol(h), o, -1, T_CEDE).min; if (g < L){ if (!tieni207.has(o)) tieni207.set(o, sim214(b, s.h, uPol(s.h), o, -1, T_CEDE).min); if (g <= tieni207.get(o)){ ad = true; break; } } } }
      if (ad) continue;
      const up = uPol(h); C.push({ h, fr: false, u: up, dev: Math.abs(k * P214) });
      if (frenaUtile(t2, w.tws) && s.u > UMIN214) C.push({ h, fr: true, u: uFr(s.u, 3), dev: Math.abs(k * P214) }); /* u: la velocita' fra 3 s, solo per il conto veloce */
    }
    if (!C.length){ esci214(b); b.cedeA = null; return cedeAvv1b(b, desired, twd, side, ai); }
    /* conto veloce fra i centri, in linea retta: tf = primo istante sotto LB + C214 m (prima di ogni contatto fra gli scafi); vietata se i centri passano sotto 2 lunghezze da chi va lasciata passare */
    const costo = c => 1 / Math.max(0.05, c.tau) + c.dev / 90 + (c.fr ? PESOFR214 : 0);
    for (const c of C){
      const vx = Math.sin(c.h * D2R) * c.u, vy = -Math.cos(c.h * D2R) * c.u; let tf = T_CEDE, viet = false;
      for (const o of vic){
        const ho = o.nd214 != null ? o.nd214 : o.ndCede != null ? o.ndCede : o.S.h, uo = o.u214 != null ? uFr(o.S.u, 3) : o.S.u, rx = o.S.x - s.x, ry = o.S.y - s.y;
        const wx = Math.sin(ho * D2R) * uo - vx, wy = -Math.cos(ho * D2R) * uo - vy, w2 = wx * wx + wy * wy, t = w2 > 1e-6 ? clamp(-(rx * wx + ry * wy) / w2, 0, T_CEDE) : 0, dm = Math.hypot(rx + wx * t, ry + wy * t), lim = L + C214;
        let tt = null; if (Math.hypot(rx, ry) < lim) tt = 0; else if (dm < lim){ const a = w2, bq = 2 * (rx * wx + ry * wy), cq = rx * rx + ry * ry - lim * lim, dsc = bq * bq - 4 * a * cq; if (dsc >= 0) tt = (-bq - Math.sqrt(dsc)) / (2 * a); }
        const dev = rel.get(o).deve; if (dev && dm < Math.min(2 * L, Math.hypot(rx, ry) - 0.05)) viet = true;
        if (dev && t > 0 && tackOf(o) !== tackOf(b)){ const gx = Math.sin(ho * D2R), gy = -Math.cos(ho * D2R), ex = -(rx + wx * t) - gx * LB / 2, ey = -(ry + wy * t) - gy * LB / 2; if (ex * gx + ey * gy > 0 && Math.hypot(ex, ey) < DAV214 * L) viet = true; } /* b davanti alla prua di o al momento piu' vicino */
        if (tt !== null && (dev || d0.get(o) < ULTIMO * L || tt <= ULT214)) tf = Math.min(tf, tt);
      }
      c.tau = tf; c.vietF = viet; c.cf = costo(c);
    }
    C.sort((a, z) => (a.vietF - z.vietF) || (a.cf - z.cf));
    /* conto fra gli scafi per le N214 migliori */
    const hold = vic.some(o => rel.get(o).ha) ? sim214Hold(b, vic, uPol) : { tau: 0, min: new Map() }, E = [];
    let nOk = 0;
    for (const c of C){ if (nOk >= N214 || (E.length >= N214 && c.vietF)) break; /* fino a N214 scelte permesse (revisore); oltre le prime N214, solo quelle permesse dal conto veloce */
      let tau = T_CEDE, viet = false, marg = 1e9; /* marg: lo spazio lasciato a chi va lasciata passare (zero se le si passa davanti), per il ripiego */
      for (const o of vic){
        const r0 = rel.get(o), dz = d0.get(o), r = sim214(b, c.h, c.u, o, -1, T_CEDE, c.fr);
        if (r0.deve){ if (r.tc !== null) tau = Math.min(tau, r.tc); const dv = tackOf(o) !== tackOf(b) && r.dav; marg = Math.min(marg, dv ? 0 : r.min);
          if (r.min < Math.min(2 * L, dz - 0.05) || dv) viet = true; }
        else { if (ost(o, r) && r.tc !== null) tau = Math.min(tau, r.tc);
          if (r0.ha && hold.tau > ULT214 && r.min < hold.min.get(o) - 0.05) viet = true; } /* regole 16.1 e 15: chi ha la precedenza non stringe chi deve stargli lontano, salvo contatto entro ULT214 s */
      }
      c.tau = tau; c.viet = viet; c.marg = marg; c.ce = costo(c); E.push(c); if (!viet) nOk++;
    }
    const ok = E.filter(c => !c.viet);
    let sc = ok.length ? ok.reduce((m, c) => c.ce < m.ce ? c : m) : E.reduce((m, c) => (c.tau > m.tau + 1e-9 || (Math.abs(c.tau - m.tau) <= 1e-9 && (c.marg > m.marg + 0.05 || (Math.abs(c.marg - m.marg) <= 0.05 && (c.fr > m.fr || (c.fr === m.fr && c.ce < m.ce)))))) ? c : m); /* ripiego: tau piu' lungo, poi piu' spazio a chi va lasciata passare, poi la frenata */
    R.n214 = (R.n214 || 0) + 1; if (!ok.length) R.n214v = (R.n214v || 0) + 1; if (sc.fr) R.n214f = (R.n214f || 0) + 1;
    const oc = devoA.length ? devoA.reduce((m, o) => d0.get(o) < d0.get(m) ? o : m) : null;
    b.cedeA = oc; b.frena214 = sc.fr; b.nd214 = sc.h; b.u214 = sc.fr ? 1 : null; /* u214: solo un segnale «frena», gli altri la prevedono con uFr */
    b.d214 = { h: sc.h, fr: sc.fr, u: sc.u, fino: R.t + TIENI214, tb: tackOf(b), o: oc, to: oc ? tackOf(oc) : 0, leg: b.leg, z18: oc ? !!debito18(b, oc) : false };
    return sc.h;
  }
  function sim214Hold(b, vic, uPol){ /* tenendo la prua di adesso: distanza minima con ciascuna barca e primo contatto */
    const min = new Map(); let tau = T_CEDE;
    for (const o of vic){ const r = sim214(b, b.S.h, uPol(b.S.h), o, -1, T_CEDE); min.set(o, r.min); if (r.tc !== null) tau = Math.min(tau, r.tc); }
    return { min, tau };
  }
