// Voce 224, prototipo fuori dal gioco (riesame della carriera, 28 dic 2026): copia dell'intera gara e ritorno a quel momento. Script classico, aggiunto alla pagina dopo il caricamento.
const RIP = (() => {
  const STESSI = new Set(["tor", "all", "prot"]);
  function copia(radice){
    const M = new Map();
    const c = o => {
      if (o === null || typeof o !== "object") return o;
      const g = M.get(o); if (g) return g;
      let n;
      if (Array.isArray(o)){ n = new Array(o.length); M.set(o, n); for (let i = 0; i < o.length; i++) n[i] = c(o[i]); return n; }
      if (o instanceof Map){ n = new Map(); M.set(o, n); for (const [a, b] of o) n.set(c(a), c(b)); return n; }
      if (o instanceof Set){ n = new Set(); M.set(o, n); for (const a of o) n.add(c(a)); return n; }
      if (ArrayBuffer.isView(o)){ n = o.slice(); M.set(o, n); return n; }
      n = {}; M.set(o, n);
      for (const k of Object.keys(o)) n[k] = STESSI.has(k) || typeof o[k] === "function" ? o[k] : c(o[k]);
      return n; };
    return c(radice);
  }
  const mondo = () => ({ R, gusts: gusts.slice(), campo, shiftSt, shiftDeg, gustTimer, caliTimer, local: Object.assign({}, local), env: Object.assign({}, env), ctl: Object.assign({}, ctl), info, simTime, reg, ironsT, ironsFree, uLento, spinta, wakeT });
  const foto = () => { const f = copia(mondo()); if (f.R.fila && f.R.fila.length){ f.R.fila = []; for (const b of f.R.boats){ if (b.viaJ === 1) b.viaJ = 0; b.glJ = 0; } } return f; }; /* a 24 barche i conti a turni a meta' ripartono, come in js/fantasmi.js */
  function metti(f){
    const m = copia(f); R = m.R; const me = R.boats[0]; S = me.S;
    Object.assign(ctl, m.ctl); me.ctl = ctl; const w = me.wake.slice(); wake.length = 0; for (const x of w) wake.push(x); me.wake = wake;
    gusts.length = 0; for (const g of m.gusts) gusts.push(g);
    campo = m.campo; shiftSt = m.shiftSt; shiftDeg = m.shiftDeg; gustTimer = m.gustTimer; caliTimer = m.caliTimer; Object.assign(local, m.local); Object.assign(env, m.env);
    info = m.info; simTime = m.simTime; reg = m.reg; ironsT = m.ironsT; ironsFree = m.ironsFree; uLento = m.uLento; spinta = m.spinta; wakeT = m.wakeT;
    if (typeof av218 !== "undefined") av218 = null;
    return m;
  }
  return { copia, mondo, foto, metti };
})();
window.RIP = RIP;
window.RIPapri = (n, vento, lungo, fiocco, tutte) => { LUNGO = lungo !== false; /* fiocco: la barca a due (solo con ?prova); tutte: la guida «guardano tutte» */ allSel.sei = n >= 6; allSel.n = String(n); allFio = !!fiocco; allSel.guida = tutte ? "tutte" : "oggi"; allen = allNuovo(); Object.assign(allen.regate[0], { tri: false, giri: false, v214: !!tutte }); if (vento) allen.regate[0].tws = vento; openItem(["r", "a"]); return R.boats.length; };
// pilota del giocatore (come __sv.pilota di avvio.js, che c'e' solo con #collaudo), con due errori a comando: tardi = secondi di ritardo al via (l'orologio che la guida vede), fretta = nessuno
window.RIPpilota = (dt, tardi) => { const me = R.boats[0];
  if (!me.ai) Object.assign(me, { ai: { up: 48, down: 152, trim: 0, gain: 20, boardMin: 35, boardMax: 90, react: 4, startM: 1 }, side: 1, boardT: 0, boardMax: 40, rOff: 0, char: "normale", startX: toWF(S.x, S.y)[0] * 0.5, capW: 0 });
  if (S.capsized){ me.capW += dt; if (me.capW >= 1) rightBoat(); return; }
  me.capW = 0; me.info = info; me.me = false; const t = R.t; if (tardi && me.leg < 1) R.t = t - tardi; aiControl(me, dt); R.t = t; me.me = true; };
window.RIPpasso = (dt, tardi) => { RIPpilota(dt, tardi); simulate(dt, null); simTime += dt; };
// la prova dopo la regata: la regata vera si registra e si mette da parte (gli stessi oggetti, non una copia), si corre dalla foto, si torna. R.es segna la prova come un esercizio: il gioco non salva niente
RIP.comincia = (foto, def) => {
  if (typeof torChiudi === "function") torChiudi();
  RIP.vera = { R, S, ctl: Object.assign({}, ctl), wake: wake.slice(), gusts: gusts.slice(), campo, shiftSt, shiftDeg, gustTimer, caliTimer, local: Object.assign({}, local), env: Object.assign({}, env), info, simTime, reg, ironsT, ironsFree, uLento, spinta, wakeT, riv: Object.assign({}, riv), rot: Object.assign({}, rot), rec: Object.assign({}, rec), fatto: $("rDone").hidden, tor: $("rTor").hidden };
  RIP.metti(foto); R.es = { def, lezione: null, passo: null, esito: null }; R.torOk = true; /* senza, chiudere la pagina a meta' registrava un ritiro nel torneo */ R.rotta = false; rivReset(); rot.on = false; rec.key = null; $("rDone").hidden = true; finShow();
};
RIP.torna = () => { const v = RIP.vera; R = v.R; S = v.S; Object.assign(ctl, v.ctl); wake.length = 0; for (const w of v.wake) wake.push(w); gusts.length = 0; for (const g of v.gusts) gusts.push(g);
  campo = v.campo; shiftSt = v.shiftSt; shiftDeg = v.shiftDeg; gustTimer = v.gustTimer; caliTimer = v.caliTimer; Object.assign(local, v.local); Object.assign(env, v.env); info = v.info; simTime = v.simTime; reg = v.reg; ironsT = v.ironsT; ironsFree = v.ironsFree; uLento = v.uLento; spinta = v.spinta; wakeT = v.wakeT;
  Object.assign(riv, v.riv); Object.assign(rot, v.rot); Object.assign(rec, v.rec); $("rDone").hidden = v.fatto; $("rTor").hidden = v.tor; panel(); /* la classifica del riquadro si rifa' dalla regata vera */ finShow(); };
