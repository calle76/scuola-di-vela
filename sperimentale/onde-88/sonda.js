// Sonda: 7 nodi in poppa, onde scalate di un fattore (Hs x f); se il guadagno non va a zero con f -> 0, non viene dalle onde.
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, "motore88d.js"), "utf8");
const { step, onde88crea, norm360 } = new Function(src + "\nreturn { step, onde88crea, norm360 };")();
const KN = 1.943844, R = Math.PI / 180, TWD = 180, DT = 0.05;
function corsa(kn, a, sh, seme, f){ const tws = kn / KN; let W = null;
  if (seme != null){ W = onde88crea(tws, TWD, 5000, seme); for (const c of W.comps) c.a *= f; W.Hs *= f; }
  const S = { x: 0, y: 0, h: norm360(TWD + a), u: 1, vl: 0, r: 0 }, up = [0, 1]; let sv = 0, su = 0, n = 0, hs = [];
  for (let t = 0; t < 240; t += DT){ S.h = norm360(TWD + a); if (W) W.t = t; step(S, { sheet: sh, tiller: 0 }, { twd: TWD, tws, onde: W }, DT);
    const h = S.h * R, bv = [Math.sin(h) * S.u + Math.cos(h) * S.vl, -Math.cos(h) * S.u + Math.sin(h) * S.vl];
    if (S.boomSide !== undefined && S.bs0 === undefined) S.bs0 = S.boomSide; if (S.boomSide !== S.bs0) S.cambi = (S.cambi || 0) + 1, S.bs0 = S.boomSide;
    if (t >= 40){ su += Math.hypot(bv[0], bv[1]); n++; if (n % 400 === 0) hs.push(Math.hypot(bv[0], bv[1]) * KN); } }
  return { v: su / n * KN, cambi: S.cambi || 0, traccia: hs.map(x => x.toFixed(2)).join(" ") }; }
const kn = +process.argv[2] || 7, a = +process.argv[3] || 180, sh = +process.argv[4];
const p = corsa(kn, a, sh, null, 0); console.log(`piatta ${p.v.toFixed(3)} | ${p.traccia}`);
for (const f of (process.env.FF || "1e-6,1e-3,0.03,0.3,1").split(",").map(Number)) { const r = corsa(kn, a, sh, 1, f); console.log(`f ${f}: ${r.v.toFixed(3)} strambate ${r.cambi} | ${r.traccia}`); }
