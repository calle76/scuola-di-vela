// I rivali finiscono i due giri di penalita' anche con 2-3 nodi (1.4.84, voce 222 §17, oss. 207): prima sotto 0,6 m/s il giro si fermava e con 2 nodi non finiva mai.
//   G1 2, 3 e 4 nodi, Deriva e Fiocco, tre varianti: i due giri finiscono 3 volte su 3, entro 90 s
// Uso: node giri_poco_vento.js [cartella del gioco]; esce con 1 se qualcosa non va (la 1.4.83 deve fallire a 2 nodi)
const path = require("path"), M = require("../../sperimentale/manovre/manovre.js"), N = M(path.resolve(process.argv[2] || path.join(__dirname, "../.."))), G = { ...M.ELENCO.find(x => x.id === "giri"), fine: 120 };
let male = 0; N.corri(M.ELENCO[0], 10, false, "rivale", M.VAR[0], {});
for (const f of [false, true]) for (const kn of [2, 3, 4]){ const s = M.VAR.slice(0, 3).map(v => N.corri(G, kn, f, "rivale", v, {}).fatta), ok = s.length === 3 && s.every(x => Number.isFinite(x) && x > 5 && x <= 90); if (!ok) male++;
  console.log(`${ok ? "OK   " : "MALE "}G1 ${f ? "Fiocco" : "Deriva"} ${kn} nodi: secondi ${s.map(x => Number.isFinite(x) ? x.toFixed(1) : "-").join(" ")}`); }
console.log("ESITO:", male ? "FALLISCE (" + male + ")" : "OK"); process.exitCode = male ? 1 : 0;
