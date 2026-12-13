// Voce 88, passo F: banco88.js + F0, F6, O5c (criteri di docs/PROPOSTA-ONDE-PASSO-F.md, scritti prima). Velocita' = sul fondo (S.vg) quando c'e' la velocita' dell'acqua.
// Uso: ONDE_F=a|ab|ab10 node banco88f.js [misura|conferma]
// Uso: node banco88.js [misura|conferma]   (misura = semi 1-10, conferma = semi 11-20). Una misura per volta col freno.
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, process.env.MOTORE88 || "motore88f.js"), "utf8");
const { step, onde88crea, norm180, norm360, V88F } = new Function(src + "\nreturn { step, onde88crea, norm180, norm360, V88F };")();
const KN = 1.943844, R = Math.PI / 180, FETCH = +(process.env.FETCH88 || 5000), DT = +(process.env.DT88 || 0.05); /* 13 dic, passo F: DT88 per la prova del passo di calcolo */
const gruppo = process.argv[2] || "misura", SEMI = gruppo === "conferma" ? [11,12,13,14,15,16,17,18,19,20] : [1,2,3,4,5,6,7,8,9,10];
const TWD = 180; // vento da sud; prua = TWD + angolo (mura fissa)
// una corsa: o.kn, o.a (angolo dal vento), o.sh (scotta), o.seme (null = acqua piatta), o.pilota (O5), o.T
function corsa(o){
  const T = o.T || 240, tws = o.kn / KN, W = o.seme == null ? null : onde88crea(tws, TWD, FETCH, o.seme);
  const S = { x: 0, y: 0, h: norm360(TWD + o.a), u: 1, vl: 0, r: 0 }, up = [Math.sin(TWD * R), -Math.cos(TWD * R)];
  let su = 0, sv = 0, n = 0, mx = 0, cap = false, firma = 0, hP = o.a;
  for (let t = 0; t < T - 1e-9; t += DT){
    if (o.pil){ const voluto = (S.fOnda || 0) > 0 ? Math.min(180, o.pil.base + o.pil.d1) : o.pil.base; hP += Math.max(-o.pil.rate * DT, Math.min(o.pil.rate * DT, voluto - hP)); }
    else if (o.pilota){ const voluto = o.pilota === 'S' ? ((S.fOnda || 0) > 0 ? Math.min(180, o.a + 25) : o.a) : ((S.fOnda || 0) > 0 ? Math.min(180, o.a + 20) : o.a); hP += Math.max(-15 * DT, Math.min(15 * DT, voluto - hP)); }
    S.h = norm360(TWD + (o.pilota || o.pil ? hP : o.a));
    if (W) W.t = t;
    step(S, { sheet: o.sh, tiller: 0 }, { twd: TWD, tws, onde: W }, DT);
    if (Math.abs(S.heel) > 60){ cap = true; break; }
    const h = S.h * R, bv = S.vg ? S.vg : [Math.sin(h) * S.u + Math.cos(h) * S.vl, -Math.cos(h) * S.u + Math.sin(h) * S.vl], v = Math.hypot(bv[0], bv[1]);
    firma = (firma * 31 + S.x * 7 + S.y * 13 + S.u * 17 + S.heel) % 1e9;
    if (t >= 40){ su += v; sv += bv[0] * up[0] + bv[1] * up[1]; n++; if (v > mx) mx = v; }
  }
  return { v: su / Math.max(1, n) * KN, vmg: sv / Math.max(1, n) * KN, max: mx * KN, cap, firma, S };
}
const memo = {};
function scotta(kn, a){ const ch = kn + ":" + a; if (memo[ch] !== undefined) return memo[ch];
  let b = -1, bs = 0; const hi = a < 90 ? 0.5 : 1;
  for (let sh = 0; sh <= hi + 1e-6; sh += 0.02){ const r = corsa({ kn, a, sh, seme: null, T: 50 }); if (!r.cap && r.v > b){ b = r.v; bs = sh; } }
  return memo[ch] = bs; }
const media = xs => xs.reduce((s, x) => s + x, 0) / xs.length, mediana = xs => { const z = [...xs].sort((p, q) => p - q), m = z.length >> 1; return z.length % 2 ? z[m] : (z[m - 1] + z[m]) / 2; };
const pc = (x, y) => `${x >= y ? "+" : ""}${((x / y - 1) * 100).toFixed(1)}%`;
function caso(kn, a, pil, semi){ const sh = scotta(kn, a), piatta = corsa({ kn, a, sh, seme: null });
  const rr = (semi || SEMI).map(s => corsa(typeof pil === 'object' && pil ? { kn, a, sh, seme: s, pil } : { kn, a, sh, seme: s, pilota: pil })); return { sh, piatta, rr, v: media(rr.map(r => r.v)), vmg: media(rr.map(r => r.vmg)), max: mediana(rr.map(r => r.max)), cap: rr.filter(r => r.cap).length }; }
const esiti = []; const chk = (nome, ok, testo) => { esiti.push([nome, ok]); console.log(`${ok ? "ok     " : "NO     "} ${nome} ${testo}`); };
console.log(`=== passo F, ONDE_F=«${process.env.ONDE_F || ''}» (acqua ${V88F.on}, ventaglio ${V88F.vent}, smax 10 ${V88F.s10}) ===`);
console.log(`=== banco onde, gruppo «${gruppo}» (semi ${SEMI[0]}-${SEMI[SEMI.length - 1]}), fetch ${FETCH / 1000} km ===`);
for (const kn of [6, 7, 9, 10, 12, 15]){ const W = onde88crea(kn / KN, TWD, FETCH, 1); console.log(`onde con ${kn} nodi: Hs ${W.Hs.toFixed(2)} m, Tp ${W.Tp.toFixed(2)} s, lunghezze ${W.comps.map(c => (2 * Math.PI / c.k).toFixed(1)).join("/")} m`); }
// F0 (strumento): barca senza vento nelle onde di 12 e 15 nodi, prua lungo le onde; deriva media e oscillazione della velocita' sul fondo
if (V88F.on) for (const kn of [12, 15]){ const W0 = onde88crea(kn / KN, TWD, FETCH, SEMI[0]);
  let us = 0; for (const c of W0.comps) us += c.a * c.a * Math.sqrt(9.81 * c.k) * c.k; /* deriva di Stokes in superficie, onde lungo il vento (Phillips; la teoria lineare non la da') */
  const S = { x: 0, y: 0, h: norm360(TWD + 180), u: 0, vl: 0, r: 0 }, up = [Math.sin(TWD * R), -Math.cos(TWD * R)], dn = [-up[0], -up[1]]; let n = 0, sg = 0, sg2 = 0, sw2 = 0, sw = 0;
  for (let t = 0; t < 240; t += DT){ S.h = norm360(TWD + 180); W0.t = t; step(S, { sheet: 1, tiller: 0 }, { twd: TWD, tws: 0, onde: W0 }, DT);
    if (t >= 40){ const vg = S.vg || [0, 0], wv = S.wv88 || [0, 0], a = vg[0] * dn[0] + vg[1] * dn[1], b = wv[0] * dn[0] + wv[1] * dn[1]; sg += a; sg2 += a * a; sw += b; sw2 += b * b; n++; } }
  const m = sg / n, sdg = Math.sqrt(sg2 / n - m * m), sdw = Math.sqrt(sw2 / n - (sw / n) ** 2);
  chk("F0", m >= 0 && m <= 3 * us && sdg >= 0.7 * sdw && sdg <= 1.3 * sdw, `${kn} nodi: deriva media ${m.toFixed(4)} m/s (Stokes ${us.toFixed(4)}, soglia 0-${(3 * us).toFixed(4)}); oscillazione sul fondo ${sdg.toFixed(3)} contro acqua ${sdw.toFixed(3)} m/s (rapporto ${(sdg / sdw).toFixed(2)}, soglia 0,7-1,3)`); }
// O1
for (const kn of [6, 7]){ const righe = []; let ok = true;
  for (const a of [45, 60, 90, 110, 135, 150, 180]){ const c = caso(kn, a); const d = c.v / c.piatta.v - 1; if (Math.abs(d) >= 0.01 || c.cap) ok = false; righe.push(`${a}°: ${c.piatta.v.toFixed(2)} → ${c.v.toFixed(2)} (${pc(c.v, c.piatta.v)})`); }
  chk("O1", ok, `${kn} nodi: ${righe.join("; ")}`); }
// O2, O3, O4
const BETH = { 9: { 135: 6.1, 180: 5.5 }, 12: { 135: 8.0, 180: 6.7 } };
for (const kn of [9, 10, 12, 15]) for (const a of [135, 150, 180]){ const c = caso(kn, a), g = c.v / c.piatta.v - 1;
  const riga = `${kn} nodi ${a}°: piatta ${c.piatta.v.toFixed(2)}, onde ${c.v.toFixed(2)} (${pc(c.v, c.piatta.v)}, semi ${Math.min(...c.rr.map(r => r.v)).toFixed(2)}-${Math.max(...c.rr.map(r => r.v)).toFixed(2)}), punta mediana ${c.max.toFixed(2)} (${pc(c.max, c.piatta.v)}), scuffie ${c.cap}`;
  if (kn !== 9) chk("O2", g >= 0 && g <= 0.12 && !c.cap, riga); else console.log("        " + riga);
  if (BETH[kn] && BETH[kn][a]) chk("O3", c.v < BETH[kn][a], `${kn} nodi ${a}°: ${c.v.toFixed(2)} contro Bethwaite/Binns ${BETH[kn][a]}`);
  if (kn === 15 && a === 180) chk("F6", c.max <= 1.6 * c.piatta.v, `15 nodi 180°: punta mediana ${pc(c.max, c.piatta.v)} (soglia al massimo +60%)`);
  if ((kn === 12 || kn === 15) && a === 180) chk("O4", c.max >= 1.2 * c.piatta.v, `${kn} nodi 180°: punta mediana ${pc(c.max, c.piatta.v)} (soglia +20%)`); }
// O5
// 26 nov, corretto dopo il primo lancio: la VMG di poppa è -vmg (il metro misura controvento); prima sceglieva l'angolo peggiore
for (const kn of [10, 12, 15]){ let b = null;
  for (let a = 135; a <= 180; a += 5){ const c = caso(kn, a); if (!b || -c.vmg > -b.c.vmg) b = { a, c }; }
  const pil = caso(kn, b.a, true), vp = -pil.vmg, vf = -b.c.vmg;
  chk("O5", vp > vf, `${kn} nodi: VMG di poppa a prua ferma ${vf.toFixed(3)} (a ${b.a}°, piatta ${(-b.c.piatta.vmg).toFixed(3)}), pilota sull'onda ${vp.toFixed(3)} (${pc(vp, vf)}), scuffie ${pil.cap}`);
  /* 13 dic, O5b (scritto prima del lancio): pilota a S, 15 gradi piu' orzato del migliore a prua ferma, poggia fino a 10 gradi oltre quando l'onda spinge */
  { const pS = caso(kn, Math.max(90, b.a - 15), 'S'), vS = -pS.vmg; chk("O5b", vS > vf, `${kn} nodi: pilota a S fra ${Math.max(90, b.a - 15)}° e ${Math.min(180, b.a + 10)}°: VMG ${vS.toFixed(3)} contro ${vf.toFixed(3)} a prua ferma (${pc(vS, vf)}), scuffie ${pS.cap}`); }
  /* O5c (PROPOSTA-ONDE-PASSO-F.md, scritto prima): 18 piloti, scelto il migliore sui semi 1-10, controllato sui semi 11-20 contro la prua ferma migliore (135-180°) sugli stessi semi */
  { const S1 = [1,2,3,4,5,6,7,8,9,10], S2 = [11,12,13,14,15,16,17,18,19,20], fermo = semi => { let m = -1e9; for (let a = 135; a <= 180; a += 5){ const v = -caso(kn, a, null, semi).vmg; if (v > m) m = v; } return m; };
    let a0 = 135, m0 = -1e9; for (let a = 135; a <= 180; a += 5){ const v = -caso(kn, a, null, S1).vmg; if (v > m0){ m0 = v; a0 = a; } }
    let best = null, righe = [];
    for (const d0 of [0, 10, 20]) for (const d1 of [5, 10, 20]) for (const rate of [15, 30]){ const pil = { base: a0 - d0, d1, rate }, v = -caso(kn, pil.base, pil, S1).vmg;
      righe.push(`${d0}/${d1}/${rate}:${pc(v, m0)}`); if (!best || v > best.v) best = { pil, d0, v }; }
    const f2 = fermo(S2), pc2 = caso(kn, best.pil.base, best.pil, S2), v2 = -pc2.vmg, g = v2 / f2 - 1;
    console.log(`        O5c ${kn} nodi, semi 1-10 (orza/poggia/gradi al s): prua ferma ${m0.toFixed(3)} a ${a0}°; ${righe.join(" ")}`);
    const testo = `${kn} nodi: scelto ${best.d0}/${best.pil.d1}/${best.pil.rate} (semi 1-10 ${pc(best.v, m0)}); semi 11-20: pilota ${v2.toFixed(3)} contro prua ferma ${f2.toFixed(3)} (${pc(v2, f2)}), scuffie ${pc2.cap}`;
    if (kn === 10) console.log("        F7 " + testo); else chk("O5c", g >= 0.01 && !pc2.cap, testo + " (soglia almeno +1%)");
    chk("F5", g <= 0.12, `${kn} nodi: guadagno ${pc(v2, f2)} (soglia al massimo +12%)`); } }
// O6, O7
for (const kn of [10, 15]){ let bp = null, bo = null;
  for (let a = 36; a <= 54; a++){ const c = caso(kn, a); if (!bp || c.piatta.vmg > bp.v) bp = { a, v: c.piatta.vmg }; if (!bo || c.vmg > bo.v) bo = { a, v: c.vmg, cap: c.cap }; }
  const p = 1 - bo.v / bp.v, [lo, hi] = kn === 10 ? [0.03, 0.15] : [0.08, 0.25];
  chk("O6", p >= lo && p <= hi, `${kn} nodi: VMG di bolina piatta ${bp.v.toFixed(3)} (${bp.a}°), con le onde ${bo.v.toFixed(3)} (${bo.a}°): perdita ${(p * 100).toFixed(1)}% (soglia ${lo * 100}-${hi * 100}%), scuffie ${bo.cap}`);
  if (kn === 15) chk("O7", bo.v >= 3.7, `15 nodi: VMG di bolina con le onde ${bo.v.toFixed(3)} (soglia 3,7)`);
  /* 13 dic, soglie scritte dopo i risultati e accettate da Ale (DECISIONI.md) */
  if (kn === 15){ chk("O6b", p >= 0.025 && p <= 0.10, `15 nodi: perdita ${(p * 100).toFixed(1)}% (soglia 2,5-10%, scritta dopo)`); chk("O7b", bo.v >= 3.33, `15 nodi: VMG ${bo.v.toFixed(3)} (soglia 3,33, scritta dopo)`); } }
// O8
{ let ok = true, n = 0; for (const a of [150, 45]) for (const s of [1, 2, 3]){ const sh = scotta(15, a), r1 = corsa({ kn: 15, a, sh, seme: s }), r2 = corsa({ kn: 15, a, sh, seme: s }); n++;
    if (r1.firma !== r2.firma || JSON.stringify(r1.S) !== JSON.stringify(r2.S)) ok = false; }
  const div = corsa({ kn: 15, a: 150, sh: scotta(15, 150), seme: 1 }).firma !== corsa({ kn: 15, a: 150, sh: scotta(15, 150), seme: 2 }).firma;
  chk("O8", ok && n === 6 && div, `${n} coppie uguali al bit; semi diversi danno tracce diverse: ${div}`); }
const no = esiti.filter(e => !e[1]).map(e => e[0]);
console.log(`ESITO: ${esiti.length} controlli, ${esiti.length - no.length} ok, non passano: ${no.length ? [...new Set(no)].join(", ") : "nessuno"}`);
