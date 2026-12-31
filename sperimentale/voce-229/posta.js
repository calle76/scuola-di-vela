// Quanto conta il prodiere: barca del gioco (1.5.9) a rotta tenuta, randa automatica con sicurezza; fiocco e peso del prodiere sbagliati apposta. Q = quota del peso che sposta il prodiere.
// Voce 229, 31 dicembre 2026. Uso: node posta.js
const fs = require("fs"), R0 = require("path").join(__dirname, "../../js/"), KN = 1.943844, DT = 1 / 120, cl = (x, a, b) => Math.max(a, Math.min(b, x));
let mot = fs.readFileSync(R0 + "motore.js", "utf8"); const riga = "let peso = S.hike;"; if (mot.split(riga).length !== 2) throw "riga"; 
mot = mot.replace(riga, riga + " if (S.pm !== undefined) peso = (1 - S.q) * S.hike + S.q * S.pm;");
const gio = fs.readFileSync(R0 + "gioco.js", "utf8"), pezzi = gio.split("\n").filter(l => /^  (const|let|function) (bomaAuto|AUTO_K|AUTO_HEEL0|AUTO_)/.test(l)).join("\n");
const M = new Function(mot + "\n" + fs.readFileSync(R0 + "fiocco.js", "utf8") + "\n" + pezzi + "\nreturn { stepFiocco, fioccoAuto, bomaAuto, AUTO_K, AUTO_HEEL0, BOAT, FIOCCO };")();
const randa = (i, S) => cl((M.bomaAuto(Math.abs(i.awa), S) + M.AUTO_K * Math.max(0, Math.abs(S.heel) - M.AUTO_HEEL0) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom), 0, 1);
const nuova = twa => ({ x: 0, y: 0, h: -twa, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: -1 });
function corri(kn, twa, o){ const S = nuova(twa), C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa }, s = 0, n = 0, hm = 0, hh = 0, giu = false; S.q = .7;
  for (let t = 0; t < 90; t += DT){ S.h = -twa; S.r = 0; C.sheet = randa(i, S); C.jib = cl(M.fioccoAuto(Math.abs(i.awa), S) + (o.dj || 0) / 72, 0, 1); if (o.jib !== undefined && t > 20) C.jib = o.jib; if (o.pm !== undefined && t > 20) S.pm = o.pm;
    i = M.stepFiocco(S, C, E, DT); if (Math.abs(S.heel) > 60) return { v: 0, giu: true, t }; if (t > 60){ s += S.u; hh += S.heel; n++; } } return { v: s / n * KN, heel: hh / n, hike: S.hike }; }
const p = (a, b) => b.giu ? " SCUFFIA" : ((100 * (b.v / a.v - 1)).toFixed(1) + "%").padStart(8);
console.log("nodi rotta |  base  sband peso | fiocco -10  +10  +20 gradi  ferro  mollato | peso dentro  tutto fuori");
for (const kn of [6, 8, 10, 12, 14, 18]) for (const twa of [45, 60, 90, 120, 150]){ const b = corri(kn, twa, {}); if (b.giu){ console.log(kn, twa, "base scuffia"); continue; }
  const pf = corri(kn, twa, { pm: 1 }), pd = corri(kn, twa, { pm: 0 });
  console.log(String(kn).padStart(3), String(twa).padStart(4), "|", b.v.toFixed(2), b.heel.toFixed(0).padStart(4), b.hike.toFixed(2), "|", [{ dj: -10 }, { dj: 10 }, { dj: 20 }, { jib: 0 }, { jib: 1 }].map(o => p(b, corri(kn, twa, o))).join(""), "|", p(b, pd), "sb", pd.giu ? "-" : pd.heel.toFixed(0), "|", p(b, pf), "sb", pf.giu ? "-" : pf.heel.toFixed(0)); }
// raffica: da kn a kn*1.4 in 1 s, il prodiere va al posto giusto con ritardo rit
console.log("\nraffica x1,4 per 10 s, rotta tenuta: sbandamento massimo e strada persa in 20 s contro il prodiere automatico; il prodiere va al peso giusto dopo il ritardo");
for (const kn of [8, 10, 12, 14]) for (const twa of [45, 90]){ const out = []; for (const rit of [null, 0.5, 1, 2, 4]){ const S = nuova(twa), C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa }, mx = 0, d = 0, giu = false, st = []; S.q = .7;
    for (let t = 0; t < 60; t += DT){ S.h = -twa; S.r = 0; const g = t < 40 ? 0 : t < 41 ? t - 40 : t < 50 ? 1 : t < 51 ? 51 - t : 0; E.tws = kn * (1 + .4 * g) / KN; C.sheet = randa(i, S); C.jib = M.fioccoAuto(Math.abs(i.awa), S); st.push(S.hike === undefined ? .2 : Math.max(0, S.hike)); if (rit !== null && t >= 40) S.pm = st[Math.max(0, st.length - 1 - Math.round(rit / DT))];
      i = M.stepFiocco(S, C, E, DT); if (t >= 40){ mx = Math.max(mx, Math.abs(S.heel)); d += S.u * DT; } if (Math.abs(S.heel) > 60){ giu = true; break; } } out.push({ mx, d, giu }); }
  console.log(String(kn).padStart(3), twa, "auto", out[0].mx.toFixed(0) + "°", "| rit 0,5/1/2/4 s:", out.slice(1).map(o => o.giu ? "SCUFFIA" : `${o.mx.toFixed(0)}° ${(o.d - out[0].d).toFixed(1)}m`).join("  ")); }
