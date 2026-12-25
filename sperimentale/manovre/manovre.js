// Mappa delle manovre: le prove, col codice vero del gioco (Ale, 25 dicembre 2026; rifatta dopo la revisione: prima i rivali erano imitati e sei difetti messi apposta passavano inosservati).
// "tu": simulate() vero (motore, colpo del boma, scuffia), scotta automatica vera ma mossa alla velocita' delle mani, 0,27 al secondo; il timoniere e' nostro. "rivale": stepAI() vero, in regata, altre barche lontane, rotta imposta; scotta e barra sono sue.
// Limiti: vento uniforme con una raffica di 5 s, una barca sola, niente onde, boe e ombra. Dice come si comporta il gioco, non se e' giusto.
const carica = require("./gioco_vero.js");
// da, a: gradi dal vento, positivi da un lato e negativi dall'altro. giro: 1 passa con la prua nel vento, -1 con la poppa. prima, dopo: randa: "auto" = scotta automatica del gioco, "ferma" = dov'era all'inizio, numero = boma a quei gradi. chi: "tu" se il rivale non puo' farla (la scotta la decide lui)
const ELENCO = [
  { id: "virata", nome: "Virata", da: 45, a: -45, giro: 1, prima: "auto", dopo: "auto" },
  { id: "virata-raf", nome: "Virata con raffica 30%", da: 45, a: -45, giro: 1, prima: "auto", dopo: "auto", raffica: .3 },
  { id: "strambata", nome: "Strambata controllata", da: 160, a: -160, giro: -1, prima: 40, dopo: "auto" },
  { id: "strambata-raf", nome: "Strambata controllata, raffica 30%", da: 160, a: -160, giro: -1, prima: 40, dopo: "auto", raffica: .3 },
  { id: "strambata-viol", nome: "Strambata a vela aperta", da: 160, a: -125, giro: -1, prima: 85, dopo: 85, chi: "tu" },
  { id: "strambata-50", nome: "Strambata col boma a 50 gradi", da: 160, a: -125, giro: -1, prima: 50, dopo: 50, chi: "tu" },
  { id: "strambata-60", nome: "Strambata col boma a 60 gradi", da: 160, a: -125, giro: -1, prima: 60, dopo: 60, chi: "tu" },
  { id: "strambata-70", nome: "Strambata col boma a 70 gradi", da: 160, a: -125, giro: -1, prima: 70, dopo: 70, chi: "tu" },
  { id: "strambata-lenta", nome: "Strambata a vela aperta, barca lenta", da: 160, a: -125, giro: -1, prima: 85, dopo: 85, spinta: .5, chi: "tu" }, /* meta' della velocita' normale, data poco prima che passi il boma (a 172 gradi dal vento) */
  { id: "strambata-veloce", nome: "Strambata a vela aperta, barca veloce", da: 160, a: -125, giro: -1, prima: 85, dopo: 85, spinta: 1.25, chi: "tu" }, /* un quarto in piu', come uscendo da una raffica */
  { id: "strambata-forz", nome: "Strambata a vela aperta, scotta forzata", da: 160, a: -125, giro: -1, forza: 85, chi: "rivale" }, /* nel gioco i rivali non lo fanno piu': serve a vedere se il colpo del boma c'e' */
  { id: "strambata-salva", nome: "Strambata a vela aperta, subito al traverso", da: 160, a: -90, giro: -1, prima: 85, dopo: 85, chi: "tu" },
  { id: "strambata-orza", nome: "Strambata e poi al traverso", da: 160, a: -90, giro: -1, prima: 40, dopo: "ferma" },
  { id: "poggiata", nome: "Poggiata bolina-lasco", da: 45, a: 135, prima: "auto", dopo: "auto" },
  { id: "poggiata-ferma", nome: "Poggiata a scotta ferma", da: 45, a: 135, prima: "auto", dopo: "ferma", chi: "tu" },
  { id: "orzata", nome: "Orzata lasco-bolina", da: 135, a: 45, prima: "auto", dopo: "auto" },
  { id: "orzata-ferma", nome: "Orzata a scotta ferma", da: 135, a: 45, prima: "auto", dopo: "ferma", chi: "tu", siFerma: 1 },
  { id: "raf-bolina", nome: "Raffica 30% di bolina", da: 45, a: 45, prima: "auto", dopo: "auto", raffica: .3 },
  { id: "raf-bolina-f", nome: "Raffica 30% di bolina, scotta ferma", da: 45, a: 45, prima: "auto", dopo: "ferma", raffica: .3, chi: "tu" },
  { id: "raf-trav", nome: "Raffica 30% al traverso", da: 90, a: 90, prima: "auto", dopo: "auto", raffica: .3 },
  { id: "raf-trav-f", nome: "Raffica 30% al traverso, scotta ferma", da: 90, a: 90, prima: "auto", dopo: "ferma", raffica: .3, chi: "tu" },
  { id: "raf-lasco", nome: "Raffica 30% al lasco", da: 135, a: 135, prima: "auto", dopo: "auto", raffica: .3 },
  { id: "parte-bolina", nome: "Partenza da fermo di bolina", da: 50, a: 50, prima: "auto", dopo: "auto", fermo: 1 },
  { id: "parte-trav", nome: "Partenza da fermo al traverso", da: 90, a: 90, prima: "auto", dopo: "auto", fermo: 1 },
  { id: "parte-poppa", nome: "Partenza da fermo in poppa", da: 175, a: 175, prima: "auto", dopo: "auto", fermo: 1 },
  { id: "mollate", nome: "Vele tutte mollate al traverso", da: 90, a: 90, prima: "auto", dopo: 85, molla: 1, chi: "tu", siFerma: 1 },
  { id: "giri", nome: "Due giri di penalità", da: 90, a: 90, chi: "rivale", penalita: 2 } ];
const VENTI = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 25, 30], TG = [0, 1.5, 3], K = [.85, 1.05, 1.25], GAIN = [15, 22, 30], AI = [[18, 5, 0], [18, 5, 3], [26, 3, -3]];
// tutte: 9 varianti. Nelle prime 3 timoniere e momento della raffica crescono insieme, la forza del colpo no; le altre li mescolano
const VAR = []; for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++){ const q = (i + j) % 3; VAR.push({ gain: GAIN[i], ai: AI[i], tg: TG[q], k: K[(2 * i + j) % 3] }); }
const UP = 47; /* gradi di bolina dei rivali: a caso fra 45 e 58 nel gioco, qui fisso se no la rotta scritta nella mappa non e' quella tenuta (settima revisione) */
const una = (t, a, b, f) => { if (t.split(a).length !== 2) throw new Error("il codice e' cambiato, da aggiornare manovre.js: in " + f + " manca o si ripete «" + a + "»"); return t.replace(a, () => b); };
let forzata = false; /* se la riga dei rivali che cazzano per strambare cambia, prova.js lo dice */
const forzabile = t => una(t, "    aiControl(b, dt);\n    const w = windAt(s.x, s.y);", "    aiControl(b, dt); if (b.__scotta !== undefined) b.ctl.sheet = b.__scotta;\n    const w = windAt(s.x, s.y);", "regate.js").replace("if (stramba && s.boom > 44)", () => { forzata = true; return "if (b.__scotta === undefined && stramba && s.boom > 44)"; });
const conta = t => /function colpoBoma\(/.test(t) ? t.replace(/function colpoBoma\([^)]*\)\{/, x => x + " globalThis.__colpi++; globalThis.__colpiTu++;") : t.replace("S.gybesV++;", "S.gybesV++; globalThis.__colpiTu++;"); /* prima della 1.4.77 il colpo stava solo nel giocatore */
module.exports = dir => { globalThis.__colpi = globalThis.__colpiTu = 0; const w = carica(dir, (f, t) => { if (f === "base.js" || f === "gioco.js") t = t.replace("const windAt =", "let windAt ="); if (f === "gioco.js") t = conta(t);
    return f === "regate.js" ? forzabile(una(t, "    // la prua desiderata non deve mai finire nell'angolo morto", "    if (b.__des !== undefined){ desired = b.__des; hold = false; st = \"rotta\"; }\n    // la prua desiderata non deve mai finire nell'angolo morto", f)) : t; });
  const corri = w(`(() => { const VW = windAt, VI = applyInput, VG = updateGusts, DT = 1 / 60, cl = (x, a, b) => Math.max(a, Math.min(b, x)), caso = Math.random;
  return (m, kn, fio, chi, v, o) => { const z = o.specchio ? -1 : 1, me = chi === "tu", giro = m.da !== m.a, T = [], PRE = m.fermo ? 0 : 20, FINE = m.penalita ? 60 : m.fermo || m.molla ? 25 : 15, tws = kn / KN; let V = tws, s, c, b, passata = !m.giro, C0 = 0, lato = 0, lato0 = 0, t = -PRE, boma = null, sc = null, tFatta = null, tiene = 0, hMax = 0, uMin = 99, u0 = 0, uP, bP = 0, viol = 0, muti = 0, spinto = false;
    let q0 = 5; Math.random = () => (q0 = q0 * 16807 % 2147483647) / 2147483647; windAt = () => ({ twd: 0, tws: V, k: 0 }); updateGusts = () => {};
    const apri = q => cl((q - BOAT.minBoom) / (BOAT.maxBoom - BOAT.minBoom), 0, 1), dal = () => norm180(-s.h), sg = Math.sign(m.da);
    try { if (me){ freeEnv.tws = Math.max(1, kn); freeEnv.gusts = 0; freeEnv.twd = 0; opt.autoSheet = false; startFree(fio); s = S; c = ctl; Math.random = () => (v.k - .85) / .4;
        applyInput = () => { const dopo = t >= 0, reg = dopo ? m.dopo : t > -6 || typeof m.prima !== "number" ? m.prima : "auto", b = dopo && typeof m.prima === "number" && m.giro && !passata ? apri(m.prima) : reg === "ferma" ? C0 : typeof reg === "number" ? apri(reg) : autoSheet(true);
          c.sheet += cl(b - c.sheet, -.27 * DT, .27 * DT); const q = dal() * z; if (dopo && m.giro && !passata && Math.sign(q) === -sg && (m.giro > 0 ? Math.abs(q) > 3 : Math.abs(q) < 177)) passata = true;
          const d = dopo && m.giro && !passata ? -90 * sg * z * m.giro /* barra a fondo finche' la prua passa il vento, come chi tiene premuto il tasto; con 30 (fino al 25 dic) virava piu' piano dei rivali e sembrava un difetto del gioco; vale anche per le strambate */ : norm180(s.h + (dopo ? m.a : m.da) * z), vuole = cl(d / v.gain + s.r * .02, -RUD2_SICURA, RUD2_SICURA); c.tiller += cl(vuole - c.tiller, -1.6 * DT, 1.6 * DT); c.push = false; if (fio){ c.collo = false; s.farfalla = false; s.fioccoAuto = !(m.molla && dopo); c.jib = m.molla && dopo ? 1 : fioccoAuto(Math.abs(info.awa), s); } }; }
      else { const sv = __sv; sv.fast(0); sv.lungo = true; allSel.tri = false; allSel.giri = true; allSel.sei = true; allSel.n = "6"; allSel.chi = []; allFio = fio; allen = allNuovo(); Object.assign(allen.regate[0], { tri: false, giri: true, tws: 5, wind: 0 }); openItem(["r", "a"]); b = R.boats[1]; s = b.S; c = b.ctl; if (!!s.fiocco !== fio) throw new Error("barca sbagliata");
        R.t = 200; R.phase = "race"; R.boats.forEach((x, i) => { if (i !== 1){ x.S.x += 5000 + 300 * i; x.dnf = true; } }); b.leg = 1; b.ocs = false; b.goStart = true; b.gDebt = 0; b.gCum = null; b.fin = null; b.cedeA = null; b.abbrivio = false; Object.assign(b.ai, { gain: v.ai[0], react: v.ai[1], trim: v.ai[2], up: ${UP} }); }
      Object.assign(s, { x: 0, y: 0, h: norm360(-m.da * z), u: m.fermo ? 0 : 1.5, vl: 0, r: 0, heel: 0, heelRate: 0, hike: .3, boomSide: -sg * z, capsized: false }); for (const k of ["latoV", "flat", "tw84", "pot"]) delete s[k]; s.prevBoom = undefined; s.prevSide = undefined; c.sheet = .5; c.tiller = 0; if (me) info = passoBarca(s, c, { twd: 0, tws }, 0); else b.info = { awa: m.da * z };
      for (let i = -PRE * 60; i < FINE * 60; i++){ t = i / 60; const dopo = t >= 0; if (i === 0){ C0 = c.sheet; u0 = s.u; lato0 = s.boomSide; if (m.penalita) b.gDebt = m.penalita; } V = tws * (1 + (m.raffica && t > v.tg && t < v.tg + 5 ? m.raffica : 0)); if (m.spinta && dopo && !spinto && Math.abs(dal()) > 172){ spinto = true; s.u *= m.spinta; } lato = s.boomSide; uP = s.u; const colpi = me ? __colpiTu : __colpi;
        if (me) simulate(DT, null); else { R.t += DT; simTime += DT; b.__des = m.penalita && dopo ? undefined : norm360(-(dopo ? m.a : m.da) * z); if (m.forza && t > -6) b.__scotta = apri(m.forza); stepAI(b, DT); }
        if (![s.u, s.h, s.heel, s.x].every(Number.isFinite)) return { err: "numero non valido a " + t.toFixed(1) + " s" };
        { const preso = (me ? __colpiTu : __colpi) - colpi; viol += preso; if (lato && s.boomSide !== lato && Math.abs(dal()) >= 90){ bP = BOAT.minBoom + c.sheet * (BOAT.maxBoom - BOAT.minBoom); if (bP > 45 && !preso) muti++; if (dopo && boma === null) boma = [t, Math.abs(dal()), bP]; } }
        if (o.traccia && i % 12 === 0 && t >= -3 || o.traccia && s.capsized) T.push([t, s.x * z, s.y, norm180(s.h) * z, s.u * KN, s.heel, s.boomSide * s.boom * z, c.tiller * z, V * KN, (s.jibAng || 0), s.capsized ? 1 : 0].map(q => +q.toFixed(q === t ? 2 : 1)));
        if (s.capsized){ sc = t; if (dopo) hMax = 60; break; } if (!dopo) continue; hMax = Math.max(hMax, Math.abs(s.heel)); uMin = Math.min(uMin, s.u);
        if (m.penalita){ if (tFatta === null && !(b.gDebt > 0)){ tFatta = t; break; } } else if (giro && tFatta === null){ tiene = (!m.giro || s.boomSide !== lato0) && Math.abs(norm180(s.h + m.a * z)) < 10 ? tiene + DT : 0; if (tiene > 1) tFatta = t - 1; } }
      return { sc, prep: sc !== null && sc < 0, u0: u0 * KN, uMin: uMin * KN, uFine: s.u * KN, hMax, fatta: tFatta, boma, viol, muti, T }; }
    finally { windAt = VW; applyInput = VI; updateGusts = VG; Math.random = caso; if (b){ delete b.__des; delete b.__scotta; } } }; })()`);
  const med = q => q.length ? q.slice().sort((a, b) => a - b)[q.length >> 1] : null, un = x => x === null || x === undefined ? null : +x.toFixed(1);
  function casella(m, kn, fio, chi, quante, traccia){ const R = VAR.slice(0, quante).map((v, i) => corri(m, kn, fio, chi, v, { traccia: traccia && i === 1 })), x = { m: m.id, kn, barca: fio ? "fiocco" : "deriva", chi }, E = R.find(r => r.err); if (E) return Object.assign(x, { voto: "errore", err: E.err, prove: 0, prep: 0 });
    const g = R.filter(r => !r.prep), vivi = g.filter(r => r.sc === null), sc = g.length - vivi.length, giro = m.da !== m.a || m.penalita, no = vivi.filter(r => giro && r.fatta === null).length;
    Object.assign(x, { prove: g.length, prep: R.length - g.length, sc, no, sband: un(med(g.map(r => r.hMax))), prima: un(med(g.map(r => r.u0))), min: un(med(vivi.map(r => r.uMin))), fine: un(med(vivi.map(r => r.uFine))), sec: un(med(vivi.filter(r => r.fatta !== null).map(r => r.fatta))), tSc: un(med(g.filter(r => r.sc !== null).map(r => r.sc))), tBoma: un(med(g.filter(r => r.boma).map(r => r.boma[0]))), aBoma: un(med(g.filter(r => r.boma).map(r => r.boma[1]))), apre: un(med(g.filter(r => r.boma).map(r => r.boma[2]))), viol: g.reduce((a, r) => a + r.viol, 0) }); const muto = g.reduce((a, r) => a + r.muti, 0); if (muto) x.muto = muto; /* il boma passa a vela aperta e la barca non prende il colpo: il difetto dei rivali fino alla 1.4.76 */
    x.voto = !g.length ? "nonparte" : sc * 3 > g.length ? "scuffia" : no * 3 > g.length ? "nonriesce" : x.fine !== null && x.fine < Math.min(.8, kn * .1) ? (m.siFerma ? "siferma" : "ferma") : sc || no || x.sband > 35 ? "difficile" : "bene"; if (traccia) x.T = R[1] && R[1].T;
    if (m.penalita) return x; /* finiti i giri torna alla rotta vera, e la boa non e' allo specchio */
    const a = R[0], s = corri(m, kn, fio, chi, VAR[0], { specchio: 1 }); if ((a.sc === null) !== (s.sc === null) || Math.abs(a.uFine - s.uFine) > .05 || Math.abs(a.hMax - s.hMax) > .5) x.lati = `${a.uFine.toFixed(2)} e ${s.uFine.toFixed(2)} nodi, sbandamento ${a.hMax.toFixed(1)} e ${s.hMax.toFixed(1)}, scuffia ${a.sc} e ${s.sc}`; return x; }
  corri(ELENCO[0], 10, false, "rivale", VAR[0], {}); /* a vuoto: la prima regata aperta sorteggia diversamente dalle altre */
  return { forzata, corri, casella, versione: w("VERSIONE") }; };
Object.assign(module.exports, { ELENCO, VENTI, VAR, fa: (m, chi) => !m.chi || m.chi === chi });
