// K2b: in quali casi C non fa uscire dal vento una barca che sta gia' andando indietro, e cosa succede. Uso: node bloccati.js
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8"), DT = 1 / 240, KN = 1.943844;
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { stepFiocco, fioccoAuto, norm180 };")(); let mostrati = 0; const conta = {};
for (const kn of [6, 8, 10, 12, 14, 16]) for (const h of [0, -5, 5, -10, 10]) for (const dopo of [2, 4, 10]) for (const sheet of [.05, .3, 1]){
  const S = { x: 0, y: 0, h, u: 0, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: h <= 0 ? -1 : 1 }, C = { sheet, tiller: 0, jib: .1 }, E = { twd: 0, tws: kn / KN }; let fuori = false, p = null; const tr = [];
  for (let t = 0; t < 60 + dopo; t += DT){ C.collo = t >= dopo; const i = M.stepFiocco(S, C, E, DT); C.jib = M.fioccoAuto(Math.abs(i.awa)); const a = M.norm180(S.h); if (p === null && C.collo) p = `premuto a ${a.toFixed(0)}°, ${(S.u * KN).toFixed(2)} nodi, lato ${S.colloLato}, boma ${S.boomSide}`;
    if (t >= dopo && Math.round((t - dopo) / DT) % 1200 === 0 && t < dopo + 26) tr.push(`${a.toFixed(0)}°/${(S.u * KN).toFixed(1)}${S.collo ? "c" : ""}`); if (Math.abs(a) >= 45){ fuori = true; break; } }
  if (!fuori){ const k = `${kn} nodi, dopo ${dopo} s`; (conta[k] = conta[k] || []).push(`h ${h} sc ${sheet}`); if (mostrati++ % 6 === 0 || kn === 14) console.log(`${k}, prua ${h}, scotta ${sheet}: ${p} | ${tr.join(" ")}`); } }
for (const k in conta) console.log(`${k}: ${conta[k].length} -> ${conta[k].join("; ")}`);
