// Voce 219: quanta parte della spinta avanti e della forza di lato da' il fiocco in bolina, nel motore del gioco (copia in memoria, js/ non si tocca).
// Confronto: calcolo di WB-Sails per il 470 (F234), vento circa 6 m/s, apparente 8 m/s a 23 gradi: spinta fiocco 10,5 kgf su 22,0 (48%), forza di lato 28,5 su 84,0 (34%).
// Uso: node sperimentale/voce-219/quota_fiocco.js
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8");
let m = J("motore.js"); const a = "L += J.L; Dg += J.D; }"; if (m.split(a).length !== 2) throw new Error("aggancio non trovato");
m = m.replace(a, "globalThis.Q = { rL: L, rD: Dg, jL: J.L, jD: J.D, A, aws }; " + a);
const M = new Function(m + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto };")(), KN = 1.943844, DT = 1 / 60, G = 9.80665;
function corsa(kn, twa, sheet, jib){ const S = { x: 0, y: 0, h: -twa, u: 1.5, vl: 0, r: 0, fiocco: true }, C = { sheet, tiller: 0, jib: .3 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa * .7 }, n = 0; const s = { v: 0, jx: 0, x: 0, jy: 0, y: 0, A: 0, w: 0, h: 0 };
  for (let t = 0; t < 45; t += DT){ S.h = -twa; S.r = 0; C.jib = jib === null ? M.fioccoAuto(Math.abs(i.awa)) : jib; i = M.passoBarca(S, C, E, DT); if (Math.abs(S.heel) > 60) return null;
    if (t > 30){ const q = globalThis.Q, r = q.A * Math.PI / 180, X = (l, d) => (l * Math.sin(r) - d * Math.cos(r)) / G, Y = (l, d) => (l * Math.cos(r) + d * Math.sin(r)) / G; n++;
      s.v += S.u * KN; s.jx += X(q.jL, q.jD); s.x += X(q.jL + q.rL, q.jD + q.rD); s.jy += Y(q.jL, q.jD); s.y += Y(q.jL + q.rL, q.jD + q.rD); s.A += q.A; s.w += q.aws; s.h += Math.abs(S.heel); } }
  for (const k in s) s[k] /= n; return s; }
const f = (x, k = 1) => x.toFixed(k).padStart(6); console.log("nodi  gradi | veloc. | apparente m/s, gradi | spinta fiocco / tutta, kgf  quota | di lato fiocco / tutta, kgf  quota | sbandamento");
for (const kn of [6, 8, 10, 11.7, 14, 16, 18, 20]) for (const twa of [42, 45]){ let b = null; for (let k = 0; k <= 20; k++){ const r = corsa(kn, twa, k / 40, null); if (r && (!b || r.v > b.v)) b = r; }
  if (!b) throw new Error("nessuna corsa buona"); console.log(f(kn), f(twa, 0), "|", f(b.v, 2), "|", f(b.w), f(b.A), "|", f(b.jx), f(b.x), f(100 * b.jx / b.x, 0) + "%", "|", f(b.jy), f(b.y), f(100 * b.jy / b.y, 0) + "%", "|", f(b.h)); }
