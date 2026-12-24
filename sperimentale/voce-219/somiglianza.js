// Voce 219 §3: quanto si assomigliano Deriva e Fiocco per chi gioca. Solo misura, nessuna soglia. Motore vero, prua ferma, scotta migliore (26 posizioni), fiocco automatico.
// Uso: node sperimentale/voce-219/somiglianza.js      (velocita' e sbandamento; virate e strambate: tests/fisica/costo_manovre.js e costo_manovre_fiocco.js)
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8");
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto };")(), KN = 1.943844, DT = 1 / 30;
function corsa(fio, kn, twa, sheet){ const S = { x: 0, y: 0, h: -twa, u: 1.5, vl: 0, r: 0, fiocco: fio }, C = { sheet, tiller: 0, jib: .3 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa * .7 }, v = 0, h = 0, n = 0;
  for (let t = 0; t < 50; t += DT){ S.h = -twa; S.r = 0; C.jib = M.fioccoAuto(Math.abs(i.awa)); i = M.passoBarca(S, C, E, DT); if (Math.abs(S.heel) > 60) return null; if (t > 35){ v += S.u * KN; h += Math.abs(S.heel); n++; } }
  return { v: v / n, h: h / n }; }
const best = (f, kn, a) => { let b = null; for (let k = 0; k < 26; k++){ const r = corsa(f, kn, a, k / 25); if (r && (!b || r.v > b.v)) b = r; } return b; }, f = (x, k = 1) => x.toFixed(k).padStart(5);
for (const a of [45, 110]){ console.log(`\n${a} gradi dal vento\nnodi | velocita' Deriva  Fiocco | sbandamento Deriva  Fiocco | nodi in piu' con 2 nodi di vento in piu': Deriva  Fiocco`); let p = null;
  for (const kn of [6, 8, 10, 12, 14, 16, 18, 20]){ const d = best(false, kn, a), z = best(true, kn, a); console.log(f(kn, 0), "|", f(d.v), " ", f(z.v), "|", f(d.h, 0), " ", f(z.h, 0), "|", p ? f(d.v - p[0], 2) + "   " + f(z.v - p[1], 2) : ""); p = [d.v, z.v]; } }
