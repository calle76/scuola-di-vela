// Oss. 173: dove cadono le scuffie sottovento rimaste in S2 (Fiocco corretto, js/ com'e' adesso), accanto alle stesse virate con la Deriva. Uso: node sottovento.js
const { carica } = require("./banco_virata.js"), { griglia, G2 } = require("./varianti.js"), M = carica(), F = griglia(M, true, G2), D = griglia(M, false, G2);
const conta = (g, k, v) => { const c = g.casi.filter(x => x[k] === v); return `${c.filter(x => x.sc > 0).length}/${c.length}`; };
console.log(`in tutto: Fiocco ${F.so}/${F.n} (gia' dritte ${F.dr}), Deriva ${D.so}/${D.n} (gia' dritte ${D.dr})`);
for (const [nome, k] of [["nodi", "kn"], ["prua", "twa"], ["scotta", "sheet"], ["raffica", "raf"], ["raddrizza a", "oltre"], ["barra", "bar"]])
  for (const v of [...new Set(F.casi.map(x => x[k]))]) console.log(`${nome} ${v}: Fiocco ${conta(F, k, v)}  Deriva ${conta(D, k, v)}`);
