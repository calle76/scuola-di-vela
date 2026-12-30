// Voce 230: criteri R1'-R4 (docs/PROPOSTA-VOCE-230.md §3), oggi contro copia, coi decimali. Uso: node criteri.js CARTELLA_OGGI CARTELLA_COPIA [venti]
const path = require("path"), R = path.join(__dirname, "../.."), M = require(R + "/sperimentale/manovre/manovre.js"), V = { ...M.ELENCO.find(m => m.id === "virata"), fine: 26 };
const G = { rosso: { barra: 45, barraVel: 14, barraTorna: 50 }, blu: { barra: 45, barraVel: 35, barraTorna: 50 }, verde: { barra: 30, barraVel: 8, barraTorna: 50 } }, KN = (process.argv[4] || "12.2,13.2").split(",").map(Number);
const at = (P, t) => { if (t <= P[0][0]) return P[0][1]; for (let i = 1; i < P.length; i++) if (P[i][0] >= t){ const a = P[i - 1], b = P[i]; return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]); } return P[P.length - 1][1]; };
function misura(N, g, kn){ const r = N.corri({ ...V, ...g }, kn, true, "tu", { gain: 22, ai: [18, 5, 0], tg: 0, k: 1.05 }, { traccia: 1, fine: 1 }), T = r.T, i = T.findIndex(z => z[0] > 0 && z[3] > 0), pv = T[i - 1][0] + (T[i][0] - T[i - 1][0]) * (-T[i - 1][3]) / (T[i][3] - T[i - 1][3]);
  const P = T.map(z => [z[0], z[4]]), v0 = r.u0; let m = [9e9, 0]; for (let t = 0; t < pv + 4; t += .01){ const v = at(P, t); if (v < m[0] - 1e-9) m = [v, t]; }
  let t8 = m[1]; while (t8 > 0 && at(P, t8) < .8 * v0) t8 -= .01; let t9 = m[1]; while (t9 < 24 && at(P, t9) < .9 * v0) t9 += .01; let s = 0; for (let t = 0; t < pv + 12; t += .02) s += (1 - at(P, t) / v0) * .02;
  return { giu: m[1] - t8, min: 100 * m[0] / v0, t90: t9 - pv, persi: s }; }
const D = [process.argv[2], process.argv[3]].map(d => M(path.resolve(d))), X = [{}, {}]; let cali = [];
console.log("barra vento | R1' dall'80% al min (1,0-2,5) | R2' min % (34-56) | R3' 90% con ritardo 0/0,5/1 (4,9-10,2) | R4 persi (1,3-3,1)   [oggi -> copia]");
for (const [n, g] of Object.entries(G)) for (const kn of KN){ const a = D.map(N => misura(N, g, kn)), si = (x, p, q) => x >= p && x <= q ? "si" : "NO", r3 = z => [0, .5, 1].map(q => si(z.t90 + q, 4.9, 10.2)).join("/"); a.forEach((z, i) => (X[i][kn] = X[i][kn] || []).push(z.persi)); if (n === "blu") cali.push(a[0].min - a[1].min);
  console.log(`${n} ${kn} | ${a.map(z => z.giu.toFixed(2) + " " + si(z.giu, 1, 2.5)).join(" -> ")} | ${a.map(z => z.min.toFixed(2) + " " + si(z.min, 34, 56)).join(" -> ")} | ${a.map(z => z.t90.toFixed(2) + " " + r3(z)).join(" -> ")} | ${a.map(z => z.persi.toFixed(2) + " " + si(z.persi, 1.3, 3.1)).join(" -> ")}`); }
for (const kn of KN) console.log(`R4 media ${kn}: ${X.map(x => (x[kn].reduce((a, b) => a + b) / 3).toFixed(2)).join(" -> ")} (1,7-2,5)`);
console.log("calo della barra veloce, punti:", cali.map(x => x.toFixed(2)).join(" e "), cali.every(x => x >= 2) ? "-> almeno 2 a tutti e due: SI" : "-> almeno 2 a tutti e due: NO");
