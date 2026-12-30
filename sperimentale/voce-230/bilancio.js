// Voce 230: legge il registro di bilancio.sh. Dall'inizio della rotazione al minimo di velocita', quanti m/s toglie ogni pezzo. 12,7 nodi, le tre barre di F4
const path = require("path"), R = path.join(__dirname, "../.."), M = require(R + "/sperimentale/manovre/manovre.js"), N = M(path.resolve(process.argv[2])), V = { ...M.ELENCO.find(m => m.id === "virata"), fine: 22 };
const G = { rosso: { barra: 45, barraVel: 14, barraTorna: 50 }, blu: { barra: 45, barraVel: 35, barraTorna: 50 }, verde: { barra: 30, barraVel: 8, barraTorna: 50 } };
for (const [n, g] of Object.entries(G)){ globalThis.LOG = []; N.corri({ ...V, ...g }, 12.7, true, "tu", { gain: 22, ai: [18, 5, 0], tg: 0, k: 1.05 }, { traccia: 1, fine: 1 }); const L = globalThis.LOG;
  let p = 0; for (let i = 0; i < L.length; i++) if (Math.abs(L[i][1]) > Math.abs(L[p][1])) p = i;
  const giro = Math.round(4 / L[0][9]); let k = p, m = p; while (k > 0 && k > p - giro && Math.abs(L[k][1]) > 2) k--; for (let i = p; i < p + giro && i < L.length; i++) if (L[i][0] < L[m][0]) m = i;
  const I = L.slice(k, m + 1), s = j => I.reduce((a, z) => a + z[j] * z[9] / 275, 0).toFixed(2);
  console.log(`${n}: da ${I[0][0].toFixed(2)} a ${L[m][0].toFixed(2)} m/s in ${I.reduce((a, z) => a + z[9], 0).toFixed(2)} s | vele +${s(2)}, scafo -${s(3)}, pala -${s(4)}, deriva -${s(6)} (senza tetto -${s(5)}) | passi col tetto ${I.filter(z => z[5] > z[6] + 1e-6).length} su ${I.length} | rotazione massima ${Math.max(...I.map(z => Math.abs(z[1]))).toFixed(0)} gradi/s`); }
