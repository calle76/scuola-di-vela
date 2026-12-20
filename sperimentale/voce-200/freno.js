// Voce 200, seguito (docs/PROPOSTA-VOCE-200.md): quanta velocita' perde il Fiocco in virata. Varianti sul testo letto, js/ non si tocca.
// A: la pala frena come forza della pala per il seno dell'angolo della barra (oggi il quadrato dell'angolo dell'acqua). B: la deriva paga la forza che piega la rotta (massa, velocita', rotazione) nella resistenza indotta.
// V1, V2: le tre virate di F4 (6,5 m/s, stessa prova di sperimentale/fiocco-collo/rotazione.js). Con «griglia»: V4, le 1296 virate di S1. Uso: node freno.js [griglia] [variante;variante]
// Le varianti si applicano alla 1.4.61 (di suo RIF=v1.4.61); RIF= node freno.js oggi misura js/ com'e' adesso. Corretto dopo la revisione: arrivata la prua, la barra saltava in un passo e frenava la barca vecchia (54% invece di 60%).
if (process.env.RIF === undefined) process.env.RIF = "v1.4.61";
const { carica } = require("../oss-173/banco_virata.js"), G = require("../oss-173/varianti.js"), B = require("./banco.js"), DT = 1 / 240, KN = 1.943844;
const sost = (s, a, b) => { if (s.split(a).length !== 2) throw Error("non trovato una volta sola: " + a); return s.replace(a, () => b); };
const A = s => sost(s, "(pala ? RUD2.dragK * S.u * S.u * Math.sin(Math.abs(a2) * D2R) ** 2 :", "(pala ? (BOAT.riduci ? RUD2.dragK * (S.u * S.u + (S.r * D2R * RUD2.xR) ** 2) * Math.max(0, Math.sin(a2 * D2R) * Math.sin(C.tiller * RUD2.maxRudder * D2R)) : RUD2.dragK * S.u * S.u * Math.sin(Math.abs(a2) * D2R) ** 2) :");
const C = s => sost(sost(s, "const Ri = BOAT.TE > 0 ? side * side * S.u", "const latD = BOAT.riduci ? side + BOAT.mass * S.u * S.r * D2R * (awa >= 0 ? 1 : -1) : side;\n  const Ri = BOAT.TE > 0 ? latD * latD * S.u"), "V84.riMax * Math.abs(side))", "V84.riMax * Math.abs(latD))");
const casi = { oggi: s => s, A, B: C, AB: s => A(C(s)) };
const sc = a => Math.max(0, Math.min(1, (Math.max(9, a - 17) - 9) / 76)), F4 = [["rossa", 14, 41, 3.4], ["blu", 35, 45, 2.9], ["verde", 8, 27.5, 5]];
function regime(M, h, tws, T = 60){ const S = { x: 0, y: 0, h, u: 2, vl: 0, r: 0, fiocco: true }, c = { sheet: .2, tiller: 0, jib: .2 }; for (let t = 0; t < T; t += DT){ S.h = h; S.r = 0; const i = M.passoBarca(S, c, { twd: 0, tws }, DT); c.sheet = sc(Math.abs(i.awa)); c.jib = M.fioccoAuto(Math.abs(i.awa)); } return { S, c }; }
function vira(M, b, g0, tws, vel, dm){ const S = { ...b.S }, c = { ...b.c }, u0 = S.u; let f = false, mn = 9, dur = null, t90 = null;
  for (let t = 0; t < 40; t += DT){ const a = M.norm180(S.h), d = c.tiller * 45; if (a < -g0 + 10) f = true; if (dur === null) c.tiller = (f ? Math.max(0, d - vel * DT) : Math.min(dm, d + vel * DT)) / 45; else { const m = Math.max(-1, Math.min(1, (a + g0) / 25 + S.r * .03)) - c.tiller; c.tiller += Math.sign(m) * Math.min(Math.abs(m), 1.6 * DT); } /* arrivata: il pilota tiene la bolina, barra alla velocita' del gioco */
    const i = M.passoBarca(S, c, { twd: 0, tws }, DT); c.sheet = sc(Math.abs(i.awa)); c.jib = M.fioccoAuto(Math.abs(i.awa)); mn = Math.min(mn, S.u); if (Math.abs(S.heel) > 60) return { cap: true };
    if (dur === null && M.norm180(S.h) <= -g0) dur = t; if (dur !== null && t90 === null && S.u >= .9 * u0) t90 = t; }
  return { dur, p: 100 * mn / u0, t90 }; }
function f4(M, tws = 6.5){ const b = regime(M, 46, tws); return { v0: b.S.u * KN, r: F4.map(([n, v, d]) => vira(M, b, 46, tws, v, d)) }; } /* 46 gradi: bolina migliore di rotazione.js */
const dire = o => `${o.v0.toFixed(2)} nodi: ` + o.r.map((x, i) => x.cap ? F4[i][0] + " SCUFFIA" : `${F4[i][0]} ${x.dur === null ? "mai" : x.dur.toFixed(2)} s (F4 ${F4[i][3]}), resta ${x.p.toFixed(0)}%, 90% dopo ${x.t90 === null ? "mai" : x.t90.toFixed(1)} s`).join(" | ");
if (require.main === module){ const a = process.argv.slice(2), g = a[0] === "griglia"; if (g) a.shift();
  for (const [n, f] of Object.entries(casi)){ if (a[0] && !a[0].split(";").includes(n)) continue; const M = carica(f), o = f4(M), p = o.r.map(x => x.p), m = p.reduce((x, y) => x + y, 0) / 3;
    console.log(`== ${n}: ${dire(o)}; media ${m.toFixed(0)}%\n   V1 ${p.every(x => x >= 37 && x <= 58) && m >= 42 && m <= 53 ? "PASSA" : "NON PASSA"}, V2 ${o.r.every((x, i) => x.dur !== null && Math.abs(x.dur - F4[i][3]) <= 1) ? "PASSA" : "NON PASSA"}`);
    console.log("   H7, barra al 75%: " + [6, 8, 10, 12, 14, 16].map(k => { const z = B.virata(M, k, .75); return k + " nodi " + (z ? z.v.toFixed(0) + "%" : "no"); }).join(", "));
    if (g){ const q = G.griglia(M, true, G.G1); console.log(`   V4: scuffie ${q.sv} + ${q.so} su ${q.n}, non riuscite ${q.np}`); } } }
module.exports = { casi, f4, dire, vira, regime };
