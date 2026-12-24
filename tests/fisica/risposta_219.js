// Voce 219 (docs/PROPOSTA-VOCE-219.md): la velocita' e' coerente con le vele? Deriva e Fiocco, prua ferma, vento costante, sul motore vero. Attese A1-A9 e B1 scritte prima di misurare.
// Uso: node tests/fisica/risposta_219.js [--casi]   (--casi: tutti i casi strani, non solo i primi 12). Circa un minuto con 3 processi (passo 1/30 s: stessi esiti che con 1/60, provato il 24 dicembre 2026).
const fs = require("fs"), path = require("path"), W = require("worker_threads"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8");
const M = new Function(J("motore.js") + "\n" + J("fiocco.js") + "\nreturn { passoBarca, fioccoAuto, BOAT };")();
const KN = 1.943844, DT = 1 / 30, VENTI = [6, 8, 10, 12, 14, 16, 18, 20], ANG = [45, 60, 75, 90, 110, 130, 150, 170], NS = 26, FJ = [0, .2, .4, .6, .8, 1], PASSO = (M.BOAT.maxBoom - M.BOAT.minBoom) / (NS - 1);
function corsa(fio, kn, twa, sheet, jib, farfalla){ const S = { x: 0, y: 0, h: -twa, u: 1.5, vl: 0, r: 0, fiocco: fio, farfalla }, C = { sheet, tiller: 0, jib: .3 }, E = { twd: 0, tws: kn / KN }; let i = { awa: twa * .7 }, v = 0, n = 0, h = 0, max = 0, l = 0;
  for (let t = 0; t < 50; t += DT){ S.h = -twa; S.r = 0; if (fio) C.jib = jib === null ? M.fioccoAuto(Math.abs(i.awa), S) : jib; i = M.passoBarca(S, C, E, DT); max = Math.max(max, Math.abs(S.heel)); if (S.heel > 60 || S.heel < -45) return null; if (t > 35){ v += S.u; h += S.heel; l += Math.abs(S.vl); n++; } }
  return { v: v / n * KN, heel: h / n, lee: Math.atan2(l / n, v / n) * 180 / Math.PI, al: i.alpha, awa: Math.abs(i.awa) }; }
function riga([fio, kn, twa]){ const R = {}, S = [...Array(NS).keys()].map(k => k / (NS - 1));
  R.auto = S.map(s => corsa(fio, kn, twa, s, null, false)); if (fio){ FJ.forEach(j => { R["j" + j] = S.map(s => corsa(fio, kn, twa, s, j, false)); }); if (twa >= 140) R.farf = S.map(s => corsa(fio, kn, twa, s, null, true)); } return R; }
if (!W.isMainThread){ W.parentPort.on("message", ([i, p]) => W.parentPort.postMessage([i, riga(p)])); return; }
const P = []; for (const f of [false, true]) for (const kn of VENTI) for (const a of ANG) P.push([f, kn, a]);
const tutti = new Promise(ok => { const out = []; let n = 0, fatti = 0; const w = [0, 1, 2].map(() => new W.Worker(__filename)), dai = x => { if (n < P.length) x.postMessage([n, P[n++]]); };
  w.forEach(x => { x.on("message", ([i, r]) => { out[i] = r; if (++fatti === P.length){ w.forEach(y => y.terminate()); ok(out); } else dai(x); }); x.on("error", e => { throw e; }); dai(x); }); });
const med = a => [...a].sort((x, y) => x - y)[a.length >> 1], f1 = x => x.toFixed(1), f2 = x => x.toFixed(2);
tutti.then(out => {
  const D = new Map(P.map((p, i) => [p.join(), out[i]])), get = (f, k, a) => D.get([f, k, a].join()), nome = f => f ? "Fiocco" : "Deriva"; let falliti = 0; const strani = [];
  const dice = (id, f, ok, t) => { falliti += !ok; console.log(`${id} ${f === null ? "" : nome(f)}: ${t} -> ${ok ? "PASSA" : "NON PASSA"}`); };
  const meglio = R => { let b = null; for (const [k, L] of Object.entries(R)) L.forEach((r, i) => { if (r && (!b || r.v > b.v)) b = { ...r, i, k }; }); return b; };
  const top = L => { let b = -1; L.forEach((r, i) => { if (r && (b < 0 || r.v > L[b].v)) b = i; }); return b; };
  for (const f of [false, true]){
    let ok1 = 0, n1 = 0, a2 = [], p3 = [], male3 = 0, n4 = 0, ok4 = 0, a5 = [], c9 = 0, orlo = []; const S = [];
    for (const kn of VENTI) for (const a of ANG){ const L = get(f, kn, a).auto, t = top(L); if (t < 0){ c9++; continue; } if (!L[Math.max(0, t - 1)] || !L[Math.min(NS - 1, t + 1)]) orlo.push(`${kn} nodi ${a}°`); let ris = 0;
      for (let i = t + 1, m = L[t].v; i < NS; i++) if (L[i]){ ris = Math.max(ris, L[i].v - m); m = Math.min(m, L[i].v); } for (let i = t - 1, m = L[t].v; i >= 0; i--) if (L[i]){ ris = Math.max(ris, L[i].v - m); m = Math.min(m, L[i].v); }
      n1++; if (ris <= .05) ok1++; else strani.push([ris / L[t].v, `A1 ${nome(f)} ${kn} nodi ${a}°: allontanandosi dal meglio la velocità risale di ${f2(ris)} nodi`]);
      for (const g of [-1, 1]){ const i = t + g * Math.round(20 / PASSO); if (i < 0 || i >= NS || !L[i]) continue; const c = 100 * (1 - L[i].v / L[t].v); p3.push([c, g]); if (c < -.01) male3++; if (c < 1) strani.push([.02, `A3 ${nome(f)} ${kn} nodi ${a}°: randa 20° troppo ${g < 0 ? "cazzata" : "lascata"} costa solo ${f1(c)}%`]);
        if (kn >= 10 && a <= 90){ n4++; const o = g < 0 ? L[i].heel >= L[t].heel - .1 : L[i].heel <= L[t].heel + .1; ok4 += o; if (!o) strani.push([.03, `A4 ${nome(f)} ${kn} nodi ${a}°: randa 20° più ${g < 0 ? "cazzata" : "lascata"}, sbanda ${f1(L[i].heel)}° contro ${f1(L[t].heel)}°`]); } }
      if (a > ANG[0]){ const q = top(get(f, kn, ANG[ANG.indexOf(a) - 1]).auto); const d = (t - q) / (NS - 1); if (d < -.08) { a2.push(d); strani.push([-d, `A2 ${nome(f)} ${kn} nodi ${a}°: la scotta migliore si stringe di ${f2(-d)}`]); } }
      if (kn > VENTI[0]){ const d = meglio(get(f, kn, a)).v - meglio(get(f, kn - 2, a)).v; if (d < -.05){ a5.push(d); strani.push([-d / 5, `A5 ${nome(f)} ${a}°: da ${kn - 2} a ${kn} nodi va più piano di ${f2(-d)} nodi`]); } }
    }
    dice("A1", f, ok1 / n1 >= .95, `una sola regolazione migliore in ${ok1} casi su ${n1}`); dice("A2", f, !a2.length, `scotta che si stringe scendendo dal vento: ${a2.length} casi`);
    const m3 = g => { const x = p3.filter(q => q[1] === g).map(q => q[0]); return `${f1(x.reduce((s, y) => s + y, 0) / x.length)}% (mediana ${f1(med(x))}, ${x.length} casi, da ${f1(Math.min(...x))} a ${f1(Math.max(...x))})`; }, mm = p3.reduce((s, q) => s + q[0], 0) / p3.length;
    dice("A3", f, !male3 && mm >= 3, `20° troppo cazzata costa ${m3(-1)}, troppo lascata ${m3(1)}, media ${f1(mm)}%, più veloci ${male3}`);
    dice("A4", f, ok4 / n4 >= .95, `sbandamento coerente in ${ok4} su ${n4}`); dice("A5", f, !a5.length, `più lenta con più vento in ${a5.length} casi`);
    if (f){ let male = 0, bol = [], ca = [], n = 0; for (const kn of VENTI) for (const a of ANG){ const R = get(true, kn, a), t = top(R.auto), v = Math.max(...["auto", ...FJ.map(j => "j" + j)].map(k => R[k][t] ? R[k][t].v : 0));
        for (const j of [0, 1]){ const r = R["j" + j][t]; if (!r) continue; n++; const x = 100 * (1 - r.v / R.auto[t].v); if (r.v > R.auto[t].v + .05){ male++; strani.push([-x / 100, `A6 Fiocco ${kn} nodi ${a}°: fiocco ${j ? "tutto lascato" : "a ferro"} va più forte dell'automatico del ${f1(-x)}%`]); } if (a === 45 && j) bol.push(x); if (a >= 75 && a <= 110 && !j) ca.push(x); } }
      dice("A6", f, !male && Math.min(...bol) >= 5, `fiocco sbagliato più veloce dell'automatico in ${male} casi su ${n}; di bolina lascato costa da ${f1(Math.min(...bol))} a ${f1(Math.max(...bol))}%, al traverso a ferro da ${f1(Math.min(...ca))} a ${f1(Math.max(...ca))}%`); }
    { const S0 = { x: 0, y: 0, h: -90, u: 0, vl: 0, r: 0, fiocco: f }, t = top(get(f, 10, 90).auto), vf = get(f, 10, 90).auto[t].v, C = { sheet: 1, tiller: 0, jib: 1 }, E = { twd: 0, tws: 10 / KN }; let i = { awa: 90 }, q = null, v0 = 0;
      for (let s = 0; s < 80 && q === null; s += DT){ const su = s >= 30; S0.h = -90; S0.r = 0; C.sheet = su ? t / (NS - 1) : 1; C.jib = su ? M.fioccoAuto(Math.abs(i.awa), S0) : 1; i = M.passoBarca(S0, C, E, DT); if (!su) v0 = S0.u * KN; else if (S0.u * KN >= v0 + .9 * (vf - v0)) q = s - 30; }
      dice("A7", f, q !== null && q >= 5 && q <= 25, `da vele mollate (${f1(v0)} nodi) a giuste (${f1(vf)}): 90% in ${q === null ? "mai" : f1(q) + " s"}`); }
    const rot = VENTI.map(kn => { let b = 0; for (const a of ANG) if (meglio(get(f, kn, a)).v > meglio(get(f, kn, ANG[b])).v) b = ANG.indexOf(a); return ANG[b]; });
    if (f) dice("A8", f, [10, 12, 14].every(k => { const a = rot[VENTI.indexOf(k)]; return a >= 70 && a <= 95; }), `angolo più veloce a ${VENTI.join(", ")} nodi: ${rot.join(", ")}°`); else console.log(`   Deriva: angolo più veloce ${rot.join(", ")}° (nessuna fonte)`);
    dice("A9", f, !c9 && !orlo.length, `andature senza nessuna regolazione che regga: ${c9}; regolazione migliore a un passo dalla scuffia: ${orlo.length} ${orlo.slice(0, 4)}; con la randa a caso scuffia il ${f1(100 * P.reduce((s, p, i) => p[0] === f ? s + out[i].auto.filter(r => !r).length : s, 0) / (VENTI.length * ANG.length * NS))}% delle regolazioni`);
  }
  /* B1: dalla tabella della rotta ottimale (angoli ogni 5 gradi), bolina e poppa di pari lunghezza */
  const T = new Function(J("rotta-dati.js") + "\nreturn [ROT_POL, ROT_POL_F];")(), vmg = (Q, kn, s) => { const i = Q.tws.indexOf(kn); let m = 0; Q.twa.forEach((a, j) => { m = Math.max(m, s * Q.v[i][j] * KN * Math.cos((a + Q.lee[i][j]) * Math.PI / 180)); }); return m; };
  const FASCE = [["6-10 nodi (forza 2-3)", [6, 7, 8, 9, 10], 4.4], ["11-16 nodi (forza 4)", [11, 12, 13, 14, 15, 16], 7.1], ["17-20 nodi (forza 5)", [17, 18, 19, 20], 7.4]];
  for (const [n, V, att] of FASCE){ const x = V.map(k => { const t = T.map(Q => 1 / vmg(Q, k, 1) + 1 / vmg(Q, k, -1)); return 100 * (t[0] / t[1] - 1); }), m = x.reduce((a, b) => a + b, 0) / x.length;
    const p = s => { const y = V.map(k => 100 * (vmg(T[1], k, s) / vmg(T[0], k, s) - 1)); return f1(y.reduce((a, b) => a + b, 0) / y.length); }; dice("B1", null, m >= 0 && m <= att + 3, `${n}: Fiocco più veloce del ${f1(m)}% sul giro (bolina ${p(1)}%, poppa ${p(-1)}%); 470 vero con spinnaker ${att}%`); }
  console.log("\nVelocità con le vele giuste, nodi (Deriva / Fiocco) e differenza"); console.log("nodi  " + ANG.map(a => (a + "°").padStart(17)).join("")); 
  for (const kn of VENTI) console.log(String(kn).padStart(4) + "  " + ANG.map(a => { const x = meglio(get(false, kn, a)).v, y = meglio(get(true, kn, a)).v; return `${f1(x)} / ${f1(y)} ${(100 * (y / x - 1) >= 0 ? "+" : "") + (100 * (y / x - 1)).toFixed(0)}%`.padStart(17); }).join(""));
  strani.sort((a, b) => b[0] - a[0]); console.log(`\nCasi strani: ${strani.length}`); strani.slice(0, process.argv.includes("--casi") ? 999 : 12).forEach(s => console.log("  " + s[1])); console.log(`\nESITO: ${falliti} controlli non passano`); process.exit(falliti ? 1 : 0);
});
