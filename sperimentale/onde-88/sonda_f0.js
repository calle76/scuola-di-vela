// Sonda del 13 dic (passo F, dopo F0 rosso): solo F0, con gli interruttori dell'ambiente. Uso: ONDE_F=a node sonda_f0.js
const src = require("fs").readFileSync(require("path").join(__dirname, "motore88f.js"), "utf8");
const { step, onde88crea, norm360 } = new Function(src + "\nreturn { step, onde88crea, norm360 };")();
const KN = 1.943844, R = Math.PI / 180, DT = 0.05, TWD = 180;
for (const kn of [12, 15]) for (const vela of [1, 0]) { let out = [];
  for (const seme of [1, 2, 3]) { const W = onde88crea(kn / KN, TWD, 5000, seme); let us = 0; for (const c of W.comps) us += c.a * c.a * Math.sqrt(9.81 * c.k) * c.k;
    const S = { x: 0, y: 0, h: 0, u: 0, vl: 0, r: 0 }, dn = [0, 1]; let n = 0, sg = 0;
    for (let t = 0; t < 240; t += DT) { S.h = norm360(TWD + 180); W.t = t; step(S, { sheet: vela, tiller: 0 }, { twd: TWD, tws: 0, onde: W }, DT); if (t >= 40) { sg += (S.vg ? S.vg[0] * dn[0] + S.vg[1] * dn[1] : -S.u * Math.cos(S.h * R)); n++; } }
    out.push(`seme ${seme}: ${(sg / n).toFixed(4)} (Stokes ${us.toFixed(4)})`); }
  console.log(`ONDE_F=${process.env.ONDE_F} T=${process.env.ONDE_T || 0.086} ${kn} nodi scotta ${vela}: ${out.join("; ")}`); }
