// Voce 222 §22: giro della mappa per il solo Fiocco, 27 righe, 13 venti, 9 prove, pilota ("tu") e rivale. Codice vero del gioco, non toccato.
// Uso: node giro_fiocco.js cartella-uscita   (4 processi; scrive righe.jsonl). Poi: node giro_fiocco_leggi.js cartella-uscita
const { spawn } = require("child_process"), fs = require("fs"), path = require("path"), M = require("../manovre/manovre.js"), RAD = path.resolve(__dirname, "../.."), E = Object.fromEntries(M.ELENCO.map(m => [m.id, m]));
const F213 = [9.7, 11.7, 15.6, 19.4], RAF = M.ELENCO.filter(m => m.raffica), T15 = { id: "boma15-tenuto", da: 160, a: -90, giro: -1, prima: 15, dopo: "ferma" };
// [riga, manovra, venti, chi]
const LAV = [];
for (const m of M.ELENCO) for (const chi of ["tu", "rivale"]) if (M.fa(m, chi)) { if (m.id === "virata"){ LAV.push([m.id, { ...m, fine: 60 }, [2, 4], chi]); LAV.push([m.id, { ...m, fine: 25 }, M.VENTI.slice(2), chi]); } else LAV.push([m.id, m.id === "strambata" ? { ...m, fine: 25 } : m, M.VENTI, chi]); }
for (const m of RAF) for (const chi of ["tu", "rivale"]) if (M.fa(m, chi)) LAV.push([m.id + "|rampa", { ...m, salita: 3, fine: 25 }, M.VENTI, chi]);
for (const chi of ["tu", "rivale"]){ LAV.push(["dritto", { id: "dritto", da: 45, a: 45, prima: "auto", dopo: "auto", fine: 25 }, M.VENTI.concat(F213), chi]); LAV.push(["parte-trav|F211", E["parte-trav"], [9.7], chi]); }
LAV.push(["boma15-tenuto", T15, M.VENTI, "tu"]); LAV.push(["boma15-lasca", { ...T15, lascaDopo: 0 }, M.VENTI, "tu"]);
for (const chi of ["tu", "rivale"]) LAV.push(["strambata-125", { ...E.strambata, a: -125 }, M.VENTI, chi]); /* controllata, con l'uscita di quelle a vela aperta */
for (const [n, g] of Object.entries({ rosso: { barra: 45, barraVel: 14 }, blu: { barra: 45, barraVel: 35 }, verde: { barra: 30, barraVel: 8 } })) LAV.push(["virata|" + n, { ...E.virata, ...g, fine: 25 }, [12, 13, 13.5], "tu"]);
const TUTTI = LAV.flatMap(([riga, m, venti, chi]) => venti.map(kn => ({ riga, m, chi, kn })));
if (process.argv[2] === "--pezzo"){ const N = M(RAD), p = +process.argv[3];
  TUTTI.forEach((l, q) => { if (q % 4 !== p) return; M.VAR.forEach((v, i) => { const r = N.corri(l.m, l.kn, true, l.chi, v, { traccia: 1 }), T = (r.T || []).filter(z => z[0] >= 0);
      const at = s => { const z = T.find(z => z[0] >= s - 1e-6); return z ? z[4] : null; };
      process.stdout.write(JSON.stringify({ riga: l.riga, chi: l.chi, kn: l.kn, i, err: r.err, prep: r.prep, sc: r.sc, fatta: r.fatta, u0: r.u0, uMin: r.uMin, uF: r.uFine, h: r.hMax, hs: r.hSotto, boma: r.boma, viol: r.viol, muti: r.muti, uMax: T.length ? Math.max(...T.map(z => z[4])) : null, u3: at(3), u5: at(5), u20: at(20), h3: T.length ? Math.max(0, ...T.filter(z => z[0] >= 3).map(z => Math.abs(z[5]))) : null, T: T.map(z => [z[0], z[2], z[3], z[4], z[5], z[7], z[6]]) }) + "\n"); });
    if (!l.m.penalita){ const s = N.corri(l.m, l.kn, true, l.chi, M.VAR[0], { specchio: 1 }); process.stdout.write(JSON.stringify({ riga: l.riga, chi: l.chi, kn: l.kn, specchio: 1, sc: s.sc, uF: s.uFine, h: s.hMax }) + "\n"); } });
  process.stdout.write("@" + N.versione + "\n"); }
else { const dir = process.argv[2]; if (!dir) throw new Error("manca la cartella d'uscita"); fs.mkdirSync(dir, { recursive: true }); const out = fs.createWriteStream(path.join(dir, "righe.jsonl")), t0 = Date.now(); let n = 0;
  Promise.all([0, 1, 2, 3].map(p => new Promise((ok, no) => { const c = spawn(process.execPath, [__filename, "--pezzo", p]); let s = "", e = "", ver = null; c.stderr.on("data", x => e += x); c.stdout.on("data", x => { s += x; const L = s.split("\n"); s = L.pop(); for (const l of L){ if (l[0] === "@") ver = l.slice(1); else { out.write(l + "\n"); n++; } } }); c.on("close", k => k || !ver ? no(new Error("pezzo " + p + ": " + e)) : ok(ver)); }))).then(v => { out.end(); console.log(`versioni ${v}; caselle ${TUTTI.length}, righe scritte ${n} (attese ${TUTTI.length * 9 + TUTTI.filter(l => !l.m.penalita).length}), ${((Date.now() - t0) / 1000).toFixed(0)} s`); }, e => { console.error(e); process.exitCode = 1; }); }
