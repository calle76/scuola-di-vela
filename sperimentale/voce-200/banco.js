// Voce 200 (docs/PROPOSTA-VOCE-200.md), solo Fiocco: quando il vento passa dall'altra parte sbandamento e velocita' di sbandamento cambiano segno (sull'acqua la barca resta dov'era) e il peso resta sul bordo
// vecchio (S.hike negativo) finche' l'equipaggio non e' passato. Varianti su copia in memoria, js/ non si tocca. passa: secondi da un bordo all'altro; prima: gradi di vento apparente sotto cui, orzando, l'equipaggio
// comincia gia' a passare. piatta: girando (oltre 5 gradi/s), se la barca sbanda sopravento oltre 3 gradi l'equipaggio va dall'altra parte, di 1 ogni `piatta` gradi (al piu' 0,6): tiene piatta la barca.
// fuori: [da, a] gradi di sbandamento sottovento fra cui l'equipaggio si sporge del tutto, anche se la spinta delle vele cala (nel motore guarda solo quella: a 45 gradi il peso rientrava).
// H1 salto sull'acqua in un passo, H2 scuffie S1 (e S2), H7 velocita' minima in virata (G3). Uso: node banco.js [variante,...]
const { carica } = require("../oss-173/banco_virata.js"), V = require("../oss-173/varianti.js"), DT = 1 / 240, KN = 1.943844;
const sost = (s, a, b) => { if (s.split(a).length !== 2) throw Error("non trovato: " + a); return s.replace(a, () => b); };
function variante({ passa, prima = 0, piatta = 0, fuori = null }){ return s => {
  s = sost(s, "const phi = S.heel * D2R;", `if (BOAT.riduci){ const lv = awa >= 0 ? -1 : 1; if (S.latoV && S.latoV !== lv){ S.heel = -S.heel; S.heelRate = -S.heelRate; S.hike = -S.hike; } S.latoV = lv; }
  const phi = S.heel * D2R;`);
  if (fuori) s = sost(s, "(mHeel - V84.k08) / rmMax));", `BOAT.riduci ? Math.max((mHeel - V84.k08) / rmMax, (S.heel - ${fuori[0]}) / ${fuori[1] - fuori[0]}) : (mHeel - V84.k08) / rmMax));`);
  const i = s.indexOf("  S.hike += (hikeTarget - S.hike)"), j = s.indexOf("\n", i); if (i < 0) throw Error("hike"); const riga = s.slice(i, j);
  return s.slice(0, i) + `  const orza_ = BOAT.riduci && A < ${prima} && S.r * (awa >= 0 ? 1 : -1) > 5; /* gira verso il vento */
  const tp_ = ${piatta} && BOAT.riduci && Math.abs(S.r) > 5 && S.heel < -3 ? Math.max(-0.6, (S.heel + 3) / ${piatta || 1}) : null;
  if (tp_ !== null) S.hike += Math.max(-dt * 2 / ${passa}, Math.min(dt * 2 / ${passa}, tp_ - S.hike)); else if (orza_) S.hike = Math.max(-0.5, S.hike - dt * 2 / ${passa}); else if (BOAT.riduci && S.hike < 0) S.hike = Math.min(0, S.hike + dt * 2 / ${passa}); else {\n` + riga + "\n  }" + s.slice(j); }; }
const casi = { oggi: s => s, "0,8 s": variante({ passa: .8 }), "0,6 s": variante({ passa: .6 }), "1,0 s": variante({ passa: 1 }), "0,8 s, prima 20°": variante({ passa: .8, prima: 20 }), "0,8 s, prima 12°": variante({ passa: .8, prima: 12 }), "1,0 s, prima 20°": variante({ passa: 1, prima: 20 }),
  "0,8 s, piatta 20": variante({ passa: .8, piatta: 20 }), "0,8 s, piatta 10": variante({ passa: .8, piatta: 10 }), "1,0 s, piatta 10": variante({ passa: 1, piatta: 10 }), "0,8 s, piatta 5": variante({ passa: .8, piatta: 5 }),
  "0,8 s, fuori 5-15": variante({ passa: .8, fuori: [5, 15] }), "0,8 s, fuori 8-20": variante({ passa: .8, fuori: [8, 20] }), "1,0 s, fuori 5-15": variante({ passa: 1, fuori: [5, 15] }), "0,8 s, prima 12°, fuori 5-15": variante({ passa: .8, prima: 12, fuori: [5, 15] }) };
function virata(M, kn, bar){ const S = { x: 0, y: 0, h: -45, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet: .05, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; let i = { awa: 45 }, v0, vm = 9, salto = 0, mx = -99, mn = 99, p, t90 = null, passato = false;
  for (let t = 0; t < 60; t += DT){ const a = M.norm180(S.h); if (t < 30){ S.h = -45; S.r = 0; } else { v0 ??= S.u; if (a > 0) passato = true; C.tiller = !passato || a < 40 ? -bar : Math.max(-1, Math.min(1, (a - 45) / 20 + S.r * .03)); }
    C.jib = M.fioccoAuto(Math.abs(i.awa)); i = M.passoBarca(S, C, E, DT); const m = S.heel * (i.awa >= 0 ? -1 : 1); if (t > 30){ salto = Math.max(salto, Math.abs(m - p)); vm = Math.min(vm, S.u); mx = Math.max(mx, S.heel); mn = Math.min(mn, S.heel); if (passato && t90 === null && S.u > .9 * v0) t90 = t - 30; } p = m; if (S.heel > 60 || S.heel < -45) return null; }
  return passato ? { salto, v: 100 * vm / v0, mx, mn, t90 } : null; }
if (require.main === module) for (const [n, f] of Object.entries(casi)){ if (process.argv[2] && !process.argv[2].split(";").includes(n)) continue; const M = carica(f), g = [V.G1, V.G2].map(G => V.griglia(M, true, G));
  const r = [6, 10, 14].map(kn => { const z = virata(M, kn, .75); return `${kn} nodi ` + (z ? `salto ${z.salto.toFixed(1)}°, minimo ${z.v.toFixed(0)}%, sband. ${z.mn.toFixed(0)}/${z.mx.toFixed(0)}°, 90% ${z.t90 === null ? "mai" : z.t90.toFixed(1) + " s"}` : "non riuscita"); });
  console.log(`== ${n}: S1 sopravento ${g[0].sv} sottovento ${g[0].so} su ${g[0].n} | S2 ${g[1].sv} + ${g[1].so} su ${g[1].n} | S1 per vento ${JSON.stringify(g[0].casi.filter(c => c.sc).reduce((o, c) => (o[c.kn] = (o[c.kn] || 0) + 1, o), {}))}\n   ${r.join(" | ")}`); }
module.exports = { variante, virata, casi };
