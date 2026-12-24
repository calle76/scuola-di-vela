// Voce 219 §12, passo 3: il consiglio del pannello sulla randa (soglie di js/disegno.js e ttState) fa guadagnare o perdere? E dove perdono scotta automatica e rivali. Uso: node leggi_consigli.js misure.json
const { BOMI, ris } = JSON.parse(require("fs").readFileSync(process.argv[2])), best = T => T.reduce((q, t, i) => t && (q < 0 || t.v > T[q].v) ? i : q, -1);
const luff = { deriva: 22, fiocco: 12 };
function consiglio(t, bmax, l){ if (t.a < l + 3.5) return null; const fuori = bmax; if (t.al < 8) return -1; if (t.al > 27) return fuori ? 0 : 1; if (t.al < 16) return -1; if (t.al > 25) return fuori ? 0 : 1; return 0; } // -1 cazza, 1 lasca, 0 va bene
/* nella barca a due vale consiglioFiocco (js/fiocco.js); col fiocco automatico i suoi filetti sono dritti e il consiglio e' sulla randa */
function consiglioF(t, bmax){ if (t.a < 15.5) return null; if (t.a > 103) return t.al > 27 && !bmax ? 1 : 0; if (t.al < 8) return -1; if (t.al > 27) return 1; if (t.al < 16 && t.fl >= .9 && t.b > 9.8) return -1; return t.al > 24.5 ? 1 : 0; }
for (const k of ["gioco-deriva", "riferimento-deriva", "riferimento214-deriva", "gioco-fiocco"]){ let n = 0, male = {}, tot = {}, buoni = 0, falsi = {}, nb = {}; const l = luff[k.split("-")[1]];
  for (const r of ris[k]){ const T = r.T, m = best(T); T.forEach((t, i) => { if (!t || m < 0 || t.v < .5) return; const c = k.includes("fiocco") ? consiglioF(t, i === T.length - 1) : consiglio(t, i === T.length - 1, l); if (c === null) return; n++; tot[r.twa] = (tot[r.twa] || 0) + 1;
      if (c){ const q = T[i + c]; if (q && q.v < t.v * .99) male[r.twa] = (male[r.twa] || 0) + 1; if (!q && T[i + c] === null) male.scuffia = (male.scuffia || 0) + 1; }
      else { nb[r.twa] = (nb[r.twa] || 0) + 1; if (t.v < T[m].v * .95) falsi[r.twa] = (falsi[r.twa] || 0) + 1; } }); }
  console.log(`${k}: ${n} posizioni\n  seguire il consiglio (4 gradi di boma) fa perdere piu' dell'1%, per angolo dal vento: ${JSON.stringify(male)} su ${JSON.stringify(tot)}\n  dice «va bene» a piu' del 5% dal meglio: ${JSON.stringify(falsi)} su ${JSON.stringify(nb)}`); }
for (const k of ["gioco-deriva", "gioco-fiocco"]){ console.log("\n" + k + ": scuffie della scotta automatica: " + ris[k].filter(r => !r.auto).map(r => `${r.kn} nodi ${r.twa}°`).join(", "));
  for (const twa of [90, 105, 120]) console.log(`  ${twa}°: ` + ris[k].filter(r => r.twa === twa && r.auto).map(r => { const b = r.T[best(r.T)]; return `${r.kn}n auto ${r.auto.v.toFixed(2)} inc ${r.auto.al.toFixed(0)}, meglio ${b.v.toFixed(2)} inc ${b.al.toFixed(0)}`; }).join(" | ")); }
