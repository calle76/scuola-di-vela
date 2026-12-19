// Oss. 173, S8: strambata violenta (vela aperta) con Deriva, Fiocco di oggi e varianti. Uso: RIF=v1.4.50 node strambate.js. Il colpo del boma e' quello di js/gioco.js (detectManeuvers: 260 gradi/s, vento^1,6, caso 0,85-1,25; velocita' x 0,55).
const fs = require("fs"), path = require("path"), { carica } = require("./banco_virata.js"), DT = 1 / 240, KN = 1.943844, D2R = Math.PI / 180;
const g = fs.readFileSync(path.join(__dirname, "../../js/gioco.js"), "utf8"); if (!g.includes("let GYBE_KICK = 260;") || !g.includes("S.u *= 0.55; S.heelRate += GYBE_KICK * D2R * Math.pow(local.tws / (15 / KN), 1.6) * (0.85 + Math.random() * 0.4)")) throw Error("il colpo del boma in gioco.js e' cambiato");
const damp = s => s.replace("rollI: 450,", "rollDamp: 900, rollI: 450,"), ri = x => s => s.replace("Math.min(1, dt / 0.9)", "Math.min(1, dt / (BOAT.hikeIn && hikeTarget < S.hike ? BOAT.hikeIn : 0.9))").replace("rollI: 450,", `hikeIn: ${x}, rollI: 450,`);
const casi = [["Deriva", false, s => s], ["Fiocco in js/", true, s => s], ["A", true, damp], ["C0.6", true, s => ri(.6)(damp(s))], ["C0.45", true, s => ri(.45)(damp(s))]];
for (const [nome, fio, f] of casi){ const M = carica(f), riga = [];
  for (const kn of [6, 8, 10, 11, 12, 13, 14, 16, 18]){ let n = 0, s = 0, no = 0;
    for (const caso of [.85, .95, 1.05, 1.15, 1.25]) for (const sheet of [.6, .8, 1]) for (const bar of [.4, 35 / 45]) for (const esce of [0, 1]){
      const S = { x: 0, y: 0, h: -150, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: fio }, C = { sheet, tiller: 0, jib: .9 }, E = { twd: 0, tws: kn / KN }; let info = { awa: 140 }, prev, colpo = false, cap = false, t0 = null;
      for (let t = 0; t < 40; t += DT){ if (t < 15){ S.h = -150; S.r = 0; C.tiller = 0; } else { const m = colpo && esce ? 0 : bar, d = m - C.tiller; C.tiller += Math.sign(d) * Math.min(Math.abs(d), 1.6 * DT); }
        if (fio) C.jib = M.fioccoAuto(Math.abs(info.awa)); info = M.passoBarca(S, C, E, DT);
        if (prev !== undefined && S.boomSide !== prev && !colpo && t > 15){ colpo = true; t0 = t; S.u *= .55; S.heelRate += 260 * D2R * Math.pow(E.tws / (15 / KN), 1.6) * caso; } prev = S.boomSide;
        if (S.heel > 60 || S.heel < -45){ cap = true; break; } if (colpo && t - t0 > 4) break; }
      n++; if (cap) s++; if (!colpo) no++; }
    riga.push(`${kn}: ${s}/${n}${no ? ` (senza strambata ${no})` : ""}`); }
  console.log(nome.padEnd(14) + riga.join("  ")); }
