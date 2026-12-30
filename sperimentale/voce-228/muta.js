// Voce 228: strambate del Fiocco chiamate e senza chiamare, 9 varianti per 2 lati, venti 4-20. Uso: node muta.js [cartella del gioco]
const M = require("../manovre/manovre.js"), path = require("path"), N = M(path.resolve(process.argv[2] || path.join(__dirname, "../..")));
for (const [a, b] of [["strambata", "strambata-muta"], ["strambata-viol", "strambata-viol-muta"]]) for (const kn of [4, 6, 8, 10, 12, 14, 16, 18, 20]){
  const [x, y] = [a, b].map(id => N.casella(M.ELENCO.find(m => m.id === id), kn, true, "tu", 9, false));
  console.log(`${a.padEnd(15)} ${String(kn).padStart(2)} nodi: scuffie ${x.sc} -> ${y.sc} su ${x.prove}; sbandamento ${x.sband} -> ${y.sband} (massimo ${x.sbandMax} -> ${y.sbandMax}); minima ${x.min} -> ${y.min}; ${x.voto} -> ${y.voto}`); }
