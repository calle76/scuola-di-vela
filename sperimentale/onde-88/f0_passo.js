// Voce 88, passo F, 13 dic (aggiunto DOPO aver visto F0 rosso, dichiarato): F0 come in banco88f.js, stesse soglie, col passo di calcolo DT88
// (default 0,005 s, come il gioco: 4 passi per fotogramma). Semi 1 (misura) e 11 (conferma). Uso: ONDE_F=a DT88=0.005 node f0_passo.js
const src = require("fs").readFileSync(require("path").join(__dirname, "motore88f.js"), "utf8");
const { step, onde88crea, norm360 } = new Function(src + "\nreturn { step, onde88crea, norm360 };")();
const KN = 1.943844, R = Math.PI / 180, TWD = 180, DT = +(process.env.DT88 || 0.005);
for (const seme of [1, 11]) for (const kn of [12, 15]) { const W0 = onde88crea(kn / KN, TWD, 5000, seme);
  let us = 0; for (const c of W0.comps) us += c.a * c.a * Math.sqrt(9.81 * c.k) * c.k;
  const S = { x: 0, y: 0, h: norm360(TWD + 180), u: 0, vl: 0, r: 0 }, dn = [-Math.sin(TWD * R), Math.cos(TWD * R)]; let n = 0, sg = 0, sg2 = 0, sw2 = 0, sw = 0;
  for (let i = 0; i * DT < 240; i++) { const t = i * DT; S.h = norm360(TWD + 180); W0.t = t; step(S, { sheet: 1, tiller: 0 }, { twd: TWD, tws: 0, onde: W0 }, DT);
    if (t >= 40) { const a = S.vg[0] * dn[0] + S.vg[1] * dn[1], b = S.wv88[0] * dn[0] + S.wv88[1] * dn[1]; sg += a; sg2 += a * a; sw += b; sw2 += b * b; n++; } }
  const m = sg / n, sdg = Math.sqrt(sg2 / n - m * m), sdw = Math.sqrt(sw2 / n - (sw / n) ** 2), ok = m >= 0 && m <= 3 * us && sdg >= 0.7 * sdw && sdg <= 1.3 * sdw;
  console.log(`${ok ? "ok" : "NO"}  F0 ONDE_F=${process.env.ONDE_F} DT ${DT} seme ${seme} ${kn} nodi: deriva ${m.toFixed(4)} m/s (soglia 0-${(3 * us).toFixed(4)}), oscillazione ${sdg.toFixed(3)} / acqua ${sdw.toFixed(3)} = ${(sdg / sdw).toFixed(2)}`); }
