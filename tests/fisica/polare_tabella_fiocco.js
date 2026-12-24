// Tabella polare della barca a due per rotta ottimale e layline (F2.1, docs/PROPOSTA-FIOCCO-F2.md): come polare_tabella.js, ma col motore del Fiocco.
// Prua ferma, 60 s; randa a 26 posizioni, fiocco automatico o a 6 posizioni fisse, farfalla provata da 140 gradi; vale la piu' veloce che non scuffia.
// Scrive solo il pezzo del Fiocco in js/rotta-dati.js: si rigenera se cambia js/fiocco.js o js/motore.js.
// Uso: node polare_tabella_fiocco.js [--scrivi] | --verifica [N]  (R2: N punti a caso fra le righe, seme fisso, contro la tabella scritta; R6: angolo della layline)
const fs = require("fs"), path = require("path"), W = require("worker_threads"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8"), R = 180 / Math.PI;
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto };")();
const TWS = [], TWA = []; for (let k = 4; k <= 20; k++) TWS.push(k); for (let a = 25; a <= 180; a += 5) TWA.push(a);
function corsa(kn, twa, sheet, jib, farfalla){ const S = { x: 0, y: 0, h: 0, u: 1, vl: 0, r: 0, fiocco: true, farfalla }, C = { sheet, tiller: 0, jib: 0.3 }, E = { twd: twa, tws: kn / 1.944 }; let i = { awa: twa };
  for (let t = 0; t < 60; t += 0.05){ S.h = 0; S.r = 0; C.jib = jib === null ? M.fioccoAuto(Math.abs(i.awa), S) : jib; i = M.passoBarca(S, C, E, 0.05); if (S.heel > 60 || S.heel < -45) return null; }
  return { u: S.u, lee: Math.atan2(Math.abs(S.vl || 0), S.u) * R }; }
function migliore(kn, twa){ let b = { u: 0, lee: 0 };
  for (let s = 0; s <= 1.0001; s += 0.04) for (const [j, f] of [null, 0, 0.2, 0.4, 0.6, 0.8, 1].map(j => [j, false]).concat(twa >= 140 ? [[null, true]] : [])){ const r = corsa(kn, twa, s, j, f); if (r && r.u > b.u) b = r; }
  return [+b.u.toFixed(3), +b.lee.toFixed(1)]; }
if (!W.isMainThread){ W.parentPort.on("message", ([i, kn, a]) => W.parentPort.postMessage([i, migliore(kn, a)])); return; }
const tutti = P => new Promise(ok => { const out = []; let n = 0, fatti = 0; const w = [0, 1, 2].map(() => new W.Worker(__filename)), dai = x => { if (n < P.length) x.postMessage([n, ...P[n++]]); };
  w.forEach(x => { x.on("message", ([i, r]) => { out[i] = r; if (++fatti === P.length){ w.forEach(y => y.terminate()); ok(out); } else dai(x); }); dai(x); }); });
(async () => {
  if (process.argv[2] === "--verifica"){
    const P = new Function(J("rotta-dati.js") + "\nreturn ROT_POL_F;")(); let s = 2112, ko = 0; const caso = () => (s = (s * 16807) % 2147483647) / 2147483647, N = +process.argv[3] || 120;
    /* come nel gioco: fra le forze si interpola, gli angoli sono multipli di 5 (da 30) */
    const tab = (kn, a) => { const i = Math.min(P.tws.length - 2, Math.floor(kn - P.tws[0])), f = kn - P.tws[i], j = (a - P.twa[0]) / 5; return [0, 1].map(q => { const T = q ? P.lee : P.v; return T[i][j] * (1 - f) + T[i + 1][j] * f; }); };
    const punti = []; for (let k = 0; k < N; k++) punti.push([4 + 16 * caso(), 30 + 5 * Math.floor(31 * caso())]);
    const v = await tutti(punti), D = punti.map(([kn, a], k) => ({ kn, a, d: Math.abs(tab(kn, a)[0] / v[k][0] - 1) * 100 })).sort((x, y) => x.d - y.d), med = D[N >> 1].d, p95 = D[Math.floor(N * 0.95)].d;
    const r2 = med <= 2 && p95 <= 6; ko += !r2; console.log(`R2: ${N} punti, scarto mediano ${med.toFixed(2)}% (soglia 2), 95% entro ${p95.toFixed(2)}% (soglia 6) -> ${r2 ? "PASSA" : "NON PASSA"}; peggiori ${D.slice(-5).map(x => `${x.kn.toFixed(1)} nodi ${x.a}°: ${x.d.toFixed(1)}%`).join(", ")}`);
    const vento = [6, 8, 10, 12, 14, 16], A = []; for (const kn of vento) for (let a = 34; a <= 62; a++) A.push([kn, a]); const B = await tutti(A); let r6 = true;
    for (const kn of vento){ let b = { v: -1 }, t = { v: -1 }; A.forEach(([k, a], i) => { if (k !== kn) return; const c = a + B[i][1], v = B[i][0] * Math.cos(c / R); if (v > b.v) b = { v, c }; });
      for (let a = 30; a <= 90; a += 5){ const [u, l] = tab(kn, a), v = u * Math.cos((a + l) / R); if (v > t.v) t = { v, c: a + l }; }
      const ok = Math.abs(b.c - t.c) <= 3; r6 = r6 && ok; console.log(`  ${kn} nodi: layline della tabella ${t.c.toFixed(1)}°, migliore a passi di 1° ${b.c.toFixed(1)}°, verso il vento ${(t.v * 1.944).toFixed(2)} contro ${(b.v * 1.944).toFixed(2)} nodi ${ok ? "ok" : "FUORI"}`); }
    ko += !r6; console.log(`R6: ${r6 ? "PASSA" : "NON PASSA"} (3°)`); console.log(ko ? "ESITO: FALLITO" : "ESITO: OK"); process.exit(ko ? 1 : 0);
  }
  const P = []; for (const kn of TWS) for (const a of TWA) P.push([kn, a]); const r = await tutti(P), V = TWS.map((_, i) => TWA.map((_, j) => r[i * TWA.length + j][0])), L = TWS.map((_, i) => TWA.map((_, j) => r[i * TWA.length + j][1]));
  TWS.forEach((kn, i) => console.log(`${kn} nodi: ` + TWA.map((a, j) => `${a}°=${(V[i][j] * 1.944).toFixed(1)}`).join(" ")));
  if (process.argv[2] === "--scrivi"){ const F = path.join(__dirname, "../../js/rotta-dati.js"), v = fs.readFileSync(F, "utf8"), i = v.indexOf("  // FIOCCO (F2.1)");
    fs.writeFileSync(F, (i < 0 ? v : v.slice(0, i)) + "  // FIOCCO (F2.1): la stessa tabella per la barca a due, scritta da tests/fisica/polare_tabella_fiocco.js --scrivi (non si modifica a mano).\n  const ROT_POL_F = " + JSON.stringify({ tws: TWS, twa: TWA, v: V, lee: L }) + ";\n"); console.log("scritto il pezzo del Fiocco in js/rotta-dati.js"); }
})();
