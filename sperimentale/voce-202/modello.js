// Voce 202: modello candidato. b = base (0 lasca, 1 tesa), c = cunningham (0 molle, 1 cazzato): mettono limiti all'automatico di oggi (S.flat, S.tw84), non lo sostituiscono.
// Base: la vela non diventa piu' piatta di 0,6 + B (1 - b) ne' piu' grassa di 1 - B b, B = 0,22. Cunningham: svergolamento fra 0,093 c e 0,093 (1 + c). Uso: node modello.js LARGO POT [base | cunn] [K H0: resistenza in piu' con la base lasca, K per radiante di sbandamento oltre H0 gradi, per la quota 1 - b] (0 o 1; base o cunn: una cima sola, l'altra resta automatica come oggi)
// LARGO 1: la base tesa toglie portanza anche col vento largo. POT 1: la riduzione automatica di forza (S.pot) c'e' solo per la quota (b + c) / 2; il resto diventa sbandamento e scotta lascata
const fs = require("fs"), path = require("path"), R0 = path.join(__dirname, "../../js/"), KN = 1.943844, DT = 1 / 60, cl = (x, a, b) => Math.max(a, Math.min(b, x)), largo = process.argv[2] === "1", pot = process.argv[3] === "1", sola = process.argv[4];
const cambia = (t, a, b) => { if (t.split(a).length !== 2) throw "riga: " + a; return t.replace(a, () => b); };
let mot = fs.readFileSync(R0 + "motore.js", "utf8"), fio = fs.readFileSync(R0 + "fiocco.js", "utf8");
mot = cambia(mot, "const f84 = Math.max(V84.flMin, Math.min(1, av84", "const f84 = Math.max(G.fm, Math.min(G.fM, av84");
mot = cambia(mot, "S.flat += (f84 - S.flat) * k84;", "t84 = Math.max(G.tm, Math.min(G.tM, t84)); S.flat += (f84 - S.flat) * k84;");
mot = cambia(mot, "let t84 = f84 > V84.flMin + 1e-9", "let t84 = f84 > G.fm + 1e-9");
if (largo){ mot = cambia(mot, "let cl2 = CL(al) * lf * k0,", "let cl2 = CL(al) * lf * k0 * G.fM,"); mot = cambia(mot, "(fl * (1 - t) + t) * w", "(fl * (1 - t) + G.fM * t) * w"); }
fio = cambia(fio, "S.flat < V84.flMin + 0.02", "S.flat < G.fm + 0.02");
if (pot && sola === "base") fio = cambia(fio, "return { L: (L + y * Math.cos(a)) * S.pot - Lr, D: (D + y * Math.sin(a)) * S.pot - Dr }", "const ecc = G.k * Math.max(0, S.heel - G.h0) * D2R * Math.max(0, 1 - G.q); return { L: (L + y * Math.cos(a)) * S.pot - Lr, D: (D + y * Math.sin(a)) * S.pot + ecc * qs - Dr }");
if (pot) fio = cambia(fio, "Math.min(1, S.pot * limite / Math.max(1, momento)) : 1;", "Math.max(1 - G.q * 0.6, Math.min(1, S.pot * limite / Math.max(1, momento))) : 1;");
const pezzi = fs.readFileSync(R0 + "gioco.js", "utf8").split("\n").filter(l => /^  (const|let|function) (bomaAuto|AUTO_K|AUTO_HEEL0|AUTO_)/.test(l)).join("\n");
const G = { k: +(process.argv[5] || 0), h0: +(process.argv[6] || 4) }, M = new Function("G", mot + "\n" + fio + "\n" + pezzi + "\nreturn { stepFiocco, fioccoAuto, bomaAuto, AUTO_K, AUTO_HEEL0, BOAT };")(G);
function corri(kn, twa, o){ Object.assign(G, o && sola === "base" ? { fm: .6 + .22 * (1 - o.b), fM: 1 - .22 * o.b, tm: 0, tM: .186, q: o.b } : o && sola === "cunn" ? { fm: .6, fM: 1, tm: .093 * o.c, tM: .093 * (1 + o.c), q: o.c } : o ? { fm: .6 + .22 * (1 - o.b), fM: 1 - .22 * o.b, tm: .093 * o.c, tM: .093 * (1 + o.c), q: (o.b + o.c) / 2 } : { fm: .6, fM: 1, tm: 0, tM: 9, q: 9 });
  const S = { x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: -1 }, C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa }, s = 0, n = 0, hh = 0;
  for (let t = 0; t < 60; t += DT){ S.h = -twa; S.r = 0; C.sheet = cl((M.bomaAuto(Math.abs(i.awa), S) + M.AUTO_K * Math.max(0, Math.abs(S.heel) - M.AUTO_HEEL0) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom), 0, 1); C.jib = M.fioccoAuto(Math.abs(i.awa), S);
    i = M.stepFiocco(S, C, E, DT); if (Math.abs(S.heel) > 60) return { giu: true }; if (t > 40){ s += S.u; hh += Math.abs(S.heel); n++; } } return { v: s / n * KN, heel: hh / n, awa: Math.abs(i.awa) }; }
const L = [0, .5, 1], combi = sola ? [0, .25, .5, .75, 1].map(x => sola === "base" ? { b: x, c: 0 } : { b: 0, c: x }) : L.flatMap(c => L.map(b => ({ b, c }))); let casi = 0;
console.log((sola ? "SOLO " + sola + ". " : "") + "base tesa " + (largo ? "conta anche col vento largo" : "come oggi: sopra 60 gradi apparenti non conta") + (pot ? "; riduzione automatica solo per la quota (b + c) / 2, al piu' 60%" : "") + ". Scarto di velocita' dall'automatico di oggi / sbandamento");
console.log(" kn rotta  awa  nodi sb |" + combi.map(o => ("b" + o.b + " c" + o.c).padStart(10)).join(""));
for (const kn of pot ? [10, 14, 16, 18, 20, 22, 25] : [6, 10, 12, 14, 16, 18, 22]) for (const twa of [45, 70, 90, 120, 150]){ const a = corri(kn, twa); if (a.giu){ console.log(kn, twa, "auto scuffia"); continue; }
  console.log(String(kn).padStart(3), String(twa).padStart(4), a.awa.toFixed(0).padStart(5), a.v.toFixed(2).padStart(6), a.heel.toFixed(0).padStart(2), "|" + combi.map(o => { casi++; const x = corri(kn, twa, o); return (x.giu ? "SCUFFIA" : (100 * (x.v / a.v - 1)).toFixed(1) + "%/" + x.heel.toFixed(0)).padStart(10); }).join("")); }
console.log("prove:", casi);
