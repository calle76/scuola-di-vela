// Barca del Fiocco piantata con la prua nel vento, barra al centro: senza tasti, con C (fiocco a collo), con Z (boma spinto), con tutti e due. Domanda di Ale, 30 dicembre 2026: anche Z fa ripartire?
// Il tasto si tiene fino a «molla» gradi dal vento, poi si timona al traverso e la vela si regola. Uso: node zeta.js
const fs = require("fs"), path = require("path"), R0 = path.join(__dirname, "../.."), KN = 1.943844, DT = 1 / 240, cl = (x, a, b) => Math.max(a, Math.min(b, x));
const M = new Function(["motore", "fiocco"].map(f => fs.readFileSync(path.join(R0, "js", f + ".js"), "utf8")).join("\n") + "\nreturn { stepFiocco, fioccoAuto, norm180 };")();
const scotta = A => cl((Math.max(9, A - 17) - 9) / 76, 0, 1);
function prova(kn, h, tasti, molla){ const S = { x: 0, y: 0, h, u: 0, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: h <= 0 ? -1 : 1 }, C = { sheet: .3, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; let fuori = null, umin = 0;
  for (let t = 0; t < 60; t += DT){ const a = M.norm180(S.h), A = Math.abs(a); if (fuori === null && A >= molla) fuori = t; umin = Math.min(umin, S.u);
    C.push = tasti.includes("Z") && fuori === null; C.collo = tasti.includes("C") && fuori === null;
    if (fuori !== null) C.tiller = S.u > .2 ? cl((A - 80) * Math.sign(a) / 25 + S.r * .03, -.7, .7) : 0;
    const i = M.stepFiocco(S, C, E, DT); if (fuori !== null) C.sheet = scotta(Math.abs(i.awa)); C.jib = M.fioccoAuto(Math.abs(i.awa), S);
    if (Math.abs(S.heel) > 60) return { sc: true, fuori }; if (fuori !== null && S.u * KN >= 2) return { fuori, via: t, umin }; } return { fuori, umin }; }
const med = v => v.length ? [...v].sort((a, b) => a - b)[v.length >> 1].toFixed(1) : "-";
for (const kn of [4, 6, 8, 10, 12, 15]) for (const [t, m] of [["", 45], ["C", 45], ["Z", 45], ["Z", 70], ["CZ", 45]]){ const r = [0, -5, 5, -10, 10, -20, 20].map(h => prova(kn, h, t, m));
  console.log(`${String(kn).padStart(2)} nodi, ${(t || "niente").padEnd(6)} fino a ${m}: fuori dal vento ${r.filter(x => x.fuori !== null).length} su ${r.length}, ripartita (2 nodi avanti) ${r.filter(x => x.via).length}, mediana fuori ${med(r.filter(x => x.fuori !== null).map(x => x.fuori))} s, ripartita ${med(r.filter(x => x.via).map(x => x.via))} s, scuffie ${r.filter(x => x.sc).length}, indietro fino a ${(-Math.min(...r.map(x => x.umin || 0)) * KN).toFixed(1)} nodi`); }
