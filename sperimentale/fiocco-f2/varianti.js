// "scafo": oltre 6 m/s la resistenza sale di 13,6 kgf per m/s, la pendenza della spinta calcolata da F4 (53 kgf a 10,8 nodi, 60 a 11,8; prima 7,6, l'ultimo tratto di F212).
// "sverg": lo svergolamento abbassa il centro velico solo per la quota della randa, 9,1 m2 su 12,7 (la formula della Deriva lo applicava anche al fiocco).
// "pot": al limite dell'equipaggio, finito l'appiattimento (0,6), non si svergola oltre 0,186: si riducono insieme tutte le forze delle due vele, come F4 (power-down) e ORC (area).
// F2.0, varianti della correzione, senza toccare js/. "lato": la forza di lato delle due vele insieme e' moltiplicata per r(A) = F212 / gioco a vele piene (la spinta non cambia);
// "braccio": il momento sbandante si conta fino al centro della deriva, 0,40 m sotto l'acqua come nei banchi della 193. Uso: node varianti.js [nome]
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8"), KN = 1.943844, R = Math.PI / 180, DT = 0.05, G0 = 9.80665;
const base = J("motore.js") + "\n" + J("fiocco.js"), esci = "\nreturn { passoBarca, fioccoAuto, FIOCCO, fiInterp, BOAT, vela84, fioccoNormale, V84 };";
const M0 = new Function(base + esci)();
const G = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100], CX = [-0.04, 0.19, 0.405, 0.625, 0.85, 1.055, 1.24, 1.32, 1.32, 1.27], CY = [0, 1.25, 1.47, 1.51, 1.49, 1.425, 1.28, 1.05, 0.8, 0.62];
const B = { ...M0.BOAT, ...M0.FIOCCO.barca }, RA = [], RR = [];
for (let A = 20; A <= 100; A += 10){ let b = null; const lf = Math.max(0, Math.min(1, (A - B.luffA0) / B.luffW));
  for (let s = 0; s <= 1.0001; s += .02){ const boom = Math.min(B.minBoom + s * (B.maxBoom - B.minBoom), Math.max(0, A - 2)), [l, d] = M0.vela84(A - boom, A, lf, 1, 0), f = M0.fioccoNormale({}, { jib: M0.fioccoAuto(A) }, A, 1, 1, lf), q = .5 * B.rho;
    const L = q * B.sailArea * l + f.L, D = q * B.sailArea * d + f.D, X = (L * Math.sin(A * R) - D * Math.cos(A * R)) / q / 12.7, Y = (L * Math.cos(A * R) + D * Math.sin(A * R)) / q / 12.7; if (!b || X > b.X) b = { X, Y }; }
  const i = G.indexOf(A); RA.push(A); RR.push(+(CY[i] / b.Y).toFixed(3)); if (process.argv[2] === "tabella") console.log(`${A}°: spinta gioco ${b.X.toFixed(2)} F212 ${CX[i]} | lato gioco ${b.Y.toFixed(2)} F212 ${CY[i]} | r ${(CY[i] / b.Y).toFixed(2)}`); }
function motore({ lato, braccio, scafo, sverg, pot }){ let s = base; const cambia = (a, b) => { if (s.split(a).length !== 2) throw Error("non trovato: " + a); s = s.replace(a, () => b); };
  if (lato){ cambia("C.fiocco(S, C, A, aws, ch, lf); L += J.L; Dg += J.D;", "C.fiocco(S, C, A, aws, ch, lf); L += J.L; Dg += J.D; { const a_ = A * D2R, y_ = L * Math.cos(a_) + Dg * Math.sin(a_), e_ = C.collo ? 0 : Math.max(0, y_) * (LATO(A) - 1); L += e_ * Math.cos(a_); Dg += e_ * Math.sin(a_); }");
    s = `const LATO = A => { const X = ${JSON.stringify([...RA, 135])}, Y = ${JSON.stringify([...RR.map((r, i) => RA[i] < lato ? 1 : Math.max(1, r)), 1])}; if (A <= X[0]) return Y[0]; for (let i = 1; i < X.length; i++) if (A <= X[i]) return Y[i-1] + (Y[i]-Y[i-1])*(A-X[i-1])/(X[i]-X[i-1]); return 1; };\n` + s; }
  if (braccio) cambia("zCE: 2.81,", `zCE: ${2.81 + braccio},`);
  if (scafo) cambia("D[n] + (D[n] - D[n - 1]) / (V[n] - V[n - 1]) * (a - V[n])", "D[n] + 13.6 * (a - V[n])");
  if (pot){ cambia("  let push = null;", "  if (BOAT.hullF){ if (S.pot === undefined) S.pot = 1; L *= S.pot; Dg *= S.pot; }\n  let push = null;");
    cambia("const t84 = f84 >", "let t84 = f84 >");
    cambia("  const k84 = Math.min(1, dt / V84.flTau);", "  const k84 = Math.min(1, dt / V84.flTau); if (BOAT.hullF){ t84 = Math.min(t84, V84.tw); const m_ = Math.abs(side) / Math.max(0.3, ch) * (BOAT.zCE - V84.zH * S.tw84), p_ = S.flat < V84.flMin + 0.02 || S.pot < 1 ? Math.min(1, S.pot * av84 / Math.max(1, m_)) : 1; S.pot += (p_ - S.pot) * k84; }"); }
  if (sverg){ if (s.split("V84.zH").length !== (pot ? 5 : 4)) throw Error("zH: " + s.split("V84.zH").length); s = s.replaceAll("V84.zH", "(V84.zH * (BOAT.hullF ? 9.1 / 12.7 : 1))"); }
  return new Function(s + esci)(); }
function regime(M, a, ms, s, jib){ const S = { x: 0, y: 0, h: 0, u: 2, vl: 0, r: 0, fiocco: true }, C = { sheet: s, tiller: 0, jib: .3 }; let i = { awa: 40 };
  for (let t = 0; t < 60; t += DT){ S.h = 0; S.r = 0; C.jib = jib === undefined ? M.fioccoAuto(Math.abs(i.awa)) : jib; i = M.passoBarca(S, C, { twd: a, tws: ms }, DT); if (S.heel > 60 || S.heel < -45) return null; } return { v: S.u * KN, lee: Math.atan2(Math.abs(S.vl), S.u) / R, S }; }
function migliore(M, a, ms){ let b = null; for (let s = 0; s <= 1.001; s += .05) for (const j of [undefined, ...(a < 70 ? [0, .1, .2, .3] : [.2, .4, .6, .8, 1])]){ const r = regime(M, a, ms, s, j); if (r && (!b || r.v > b.v)) b = r; } return b; }
const F90 = { 5: 6.4, 6: 7.5, 7: 9.5, 8: 10.8, 9: 11.4, 10: 11.6 }, F5 = { 30: 3.98, 40: 4.93, 50: 5.66, 60: 6.23, 70: 6.63, 80: 6.84, 90: 6.85, 100: 6.66, 110: 6.33, 120: 5.91, 130: 5.46 };
const BOL = { 5: [4.9, 5.8, 3.15, 4.2], 6: [5.2, 6.25, 3.3, 4.35], 8: [5.7, 6.9, 3.55, 4.6], 10: [6.1, 7.35, 3.7, 4.75] };
const VAR = { oggi: {}, lato: { lato: 20 }, lato40: { lato: 40 }, braccio: { braccio: .4 }, insieme: { lato: 20, braccio: .4 }, insieme40: { lato: 40, braccio: .4 }, l_scafo: { lato: 40, scafo: 1 }, l_sverg: { lato: 40, sverg: 1 }, l_tutti: { lato: 40, scafo: 1, sverg: 1 }, l_tutti_br: { lato: 40, scafo: 1, sverg: 1, braccio: .2 }, p: { lato: 40, pot: 1 }, p_scafo: { lato: 40, pot: 1, scafo: 1 }, p_tutti: { lato: 40, pot: 1, scafo: 1, sverg: 1 }, p_solo: { pot: 1 } };
if (require.main === module && process.argv[2] !== "tabella") for (const [n, v] of Object.entries(VAR)){ if (process.argv[2] && !process.argv[2].split(',').includes(n)) continue; const M = motore(v);
  const t = Object.entries(F90).map(([ms, k]) => { const b = migliore(M, 90, +ms); return `${ms}: ${b.v.toFixed(1)} (${b.v >= k ? "+" : ""}${(b.v - k).toFixed(1)}${+ms > 7 ? `; piatta ${b.S.flat.toFixed(2)}, sverg ${b.S.tw84.toFixed(2)}, pot ${(b.S.pot ?? 1).toFixed(2)}` : ''})`; });
  let g1 = 0, pegg = 0; const fuori = []; for (const [a, k] of Object.entries(F5)){ const b = migliore(M, +a, 5), d = b.v - k; g1 += Math.abs(d) <= .4; if (Math.abs(d) > .4) fuori.push(`${a}° ${d.toFixed(2)}`); if (Math.abs(d) > Math.abs(pegg)) pegg = d; }
  const bo = Object.entries(BOL).map(([ms, [a, b, c, d]]) => { let m = null; for (let h = 36; h <= 60; h += 2){ const r = migliore(M, h, +ms); if (!r) continue; const w = r.v * Math.cos((h + r.lee) * R); if (!m || w > m.w) m = { w, v: r.v, h }; } return `${ms}: ${m.v.toFixed(2)}/${m.w.toFixed(2)}${m.v >= a && m.v <= b && m.w >= c && m.w <= d ? "" : " FUORI"}`; });
  console.log(`== ${n}\n  traverso m/s: ${t.join(" | ")}\n  G1 ${g1} su 11, fuori: ${fuori.join(', ')}\n  bolina velocita'/verso il vento: ${bo.join(" | ")}`); }
module.exports = { motore, VAR, RA, RR };
