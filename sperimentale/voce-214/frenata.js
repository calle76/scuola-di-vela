// Voce 214, passo 0, punto 7 (docs/PROPOSTA-VOCE-214.md): quanto perde in 3 s una barca che va a 2, 3 o 4 m/s lascando tutto (scotta 1) o cazzando tutto (scotta 0),
// per bolina (45), traverso (90), lasco (135), poppa (170), Deriva e Fiocco, venti 6, 10, 14 nodi. La barca si porta alla velocita' voluta con la scotta migliore
// (regolata a ogni passo per tenerla), poi si cambia scotta e la prua resta tenuta dal pilota. Frenata utile: almeno 0,5 m/s in 3 s (ipotesi nostra, scritta nella proposta).
// Uso: node sperimentale/voce-214/frenata.js
const fs = require("fs"), path = require("path"), J = p => fs.readFileSync(path.join(__dirname, "..", "..", "js", p), "utf8");
const M = new Function(J("motore.js") + J("fiocco.js") + "\nreturn { step, stepFiocco, fioccoAuto, BOAT, norm180 };")();
const KN = 1.943844, dt = 0.02, SOGLIA = 0.5;
const scottaGioco = A => Math.max(0, Math.min(1, (Math.max(M.BOAT.minBoom, A - 17) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom))); // come sheetFor dei rivali, trim 0
function prova(fio, kn, twa, u0, mod){ // u0 null: dalla velocita' di regime con la scotta del gioco
  const S = { x: 0, y: 0, h: twa, u: 0.5, vl: 0, r: 0, fiocco: fio }, C = { sheet: 0.3, tiller: 0, jib: 0.3 }, E = { twd: 0, tws: kn / KN };
  const passo = () => { C.tiller = Math.max(-1, Math.min(1, M.norm180(S.h - twa) / 25 + S.r * 0.03)); const info = fio ? M.stepFiocco(S, C, E, dt) : M.step(S, C, E, dt); if (fio) C.jib = C.sheet > 0.9 ? 1 : M.fioccoAuto(Math.abs(info.awa)); return info; };
  let info = passo();
  for (let t = 0; t < 60; t += dt){ C.sheet = scottaGioco(Math.abs(info.awa)); info = passo(); if (Math.abs(S.heel) > 60) return { cap: true }; }
  const ur = S.u;
  if (u0 !== null){ if (u0 > ur + 0.05) return { sopra: true, ur }; let ok = false, umin = 9;
    for (let t = 0; t < 60; t += dt){ C.sheet = S.u < u0 ? scottaGioco(Math.abs(info.awa)) : 1; info = passo(); umin = Math.min(umin, S.u); if (Math.abs(S.heel) > 60) return { cap: true }; if (t > 5 && Math.abs(S.u - u0) < 0.05){ ok = true; break; } }
    if (!ok) return { nonScende: true, ur, umin }; }
  const v0 = S.u; C.sheet = mod === "lasca" ? 1 : 0;
  for (let t = 0; t < 3; t += dt){ info = passo(); if (Math.abs(S.heel) > 60) return { cap: true }; }
  return { v0, v3: S.u, perde: v0 - S.u, ur };
}
const AND = [["bolina", 45], ["traverso", 90], ["lasco", 135], ["poppa", 170]];
const f = r => r.cap ? " scuf" : r.sopra ? " >reg" : r.nonScende ? ` nsc${r.umin.toFixed(1)}` : (r.perde >= 0 ? " " : "") + r.perde.toFixed(2);
for (const fio of [false, true]){
  console.log(`\n${fio ? "FIOCCO" : "DERIVA"}: m/s persi in 3 s, lascando / cazzando. «>reg» la barca non ci arriva; «nscX» lascando non scende sotto X m/s`);
  const utile = {};
  for (const kn of [6, 10, 14]) for (const [nome, twa] of AND){
    let riga = `  ${String(kn).padStart(2)} nodi ${nome.padEnd(8)}:`;
    for (const u0 of [null, 2, 3, 4]){
      const a = prova(fio, kn, twa, u0, "lasca"), c = prova(fio, kn, twa, u0, "cazza");
      riga += `  ${u0 === null ? "regime " + a.ur.toFixed(2) : u0} m/s ${f(a)} /${f(c)}`;
      if (a.perde !== undefined){ const m = Math.max(a.perde, c.perde !== undefined ? c.perde : -9); utile[nome] = utile[nome] || [0, 0]; utile[nome][1]++; if (m >= SOGLIA) utile[nome][0]++; }
      else if (a.nonScende){ utile[nome] = utile[nome] || [0, 0]; utile[nome][1]++; }
    }
    console.log(riga);
  }
  console.log("  frenata utile (almeno " + SOGLIA + " m/s in 3 s con una delle due; i «nsc» contano come non utile), casi:", Object.entries(utile).map(([k, [a, n]]) => `${k} ${a}/${n}`).join(", "));
}
