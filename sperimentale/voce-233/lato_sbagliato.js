// Voce 233 (1° gennaio 2027): e se il prodiere resta dalla parte sbagliata dopo la virata o l'abbattuta? Domanda di Ale: «anche col vento debole ci si rovescia». Barca vera del gioco, timoniere e randa del banco (compagno.js). Il gioco non e' toccato.
// Uso: node lato_sbagliato.js. Per ogni caso 5 prove (vento che oscilla del 10%, fase diversa). Il fiocco passa da solo, arriva lascato e nessuno lo tocca finche' il prodiere non si sposta.
const fs = require("fs"), R0 = require("path").join(__dirname, "../../js/"), KN = 1.943844, DT = 1 / 120, cl = (x, a, b) => Math.max(a, Math.min(b, x)), n180 = a => ((a + 540) % 360 + 360) % 360 - 180;
const mot = fs.readFileSync(R0 + "motore.js", "utf8"), gio = fs.readFileSync(R0 + "gioco.js", "utf8"), pezzi = gio.split("\n").filter(l => /^  (const|let|function) (bomaAuto|AUTO_K|AUTO_HEEL0|AUTO_)/.test(l)).join("\n");
const M = new Function(mot + "\n" + fs.readFileSync(R0 + "fiocco.js", "utf8") + "\n" + pezzi + "\nreturn { stepFiocco, fioccoAuto, bomaAuto, AUTO_K, AUTO_HEEL0, BOAT };")();
const randa = (i, S) => cl((M.bomaAuto(Math.abs(i.awa), S) + M.AUTO_K * Math.max(0, Math.abs(S.heel) - M.AUTO_HEEL0) - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom), 0, 1);
/* posto: quanto e' fuori dal lato vecchio (null = dov'era prima della manovra); rit: secondi dopo il boma in cui parte (Infinity = mai) */
function corri(tipo, kn, posto, rit, seme){ const da = tipo === "virata" ? 45 : 150, S = { x: 0, y: 0, h: -da, u: 2, vl: 0, r: 0, heel: 0, heelRate: 0, fiocco: true, boomSide: -1 }, C = { sheet: .5, tiller: 0, jib: .5 }, E = { twd: 0, tws: kn / KN };
  let i = { awa: da }, lato = 1, via = null, p = null, max = 0, tb = null, u1 = 0, n = 0, era = 0; const T0 = 60;
  for (let t = 0; t < T0 + 40; t += DT){ if (t >= T0 && via === null){ via = t; lato = -1; }
    E.tws = kn / KN * (1 + .1 * Math.sin(t / 2.1 + seme * 1.7));
    const twa = n180(-S.h); let d = twa - lato * da; if (tipo !== "virata" && via !== null && twa > 0) d -= 360; const lim = via !== null && t - via < 6 ? .72 : .5, v = cl(-d / 22 + S.r * .035, -lim, lim); C.tiller += cl(v - C.tiller, -1.6 * DT, 1.6 * DT);
    let sc = randa(i, S); if (tipo !== "virata" && t > T0 - 3 && tb === null) sc = Math.min(sc, (36 - M.BOAT.minBoom) / (M.BOAT.maxBoom - M.BOAT.minBoom)); C.sheet += cl(sc - C.sheet, -.5 * DT, .5 * DT);
    const bs = S.boomSide, ja = M.fioccoAuto(Math.abs(i.awa), S), giu = Math.max(0, S.hike || 0);
    if (t < T0 - 30) C.jib = ja; else { S.pesoQ = .7; if (p === null) p = -bs * giu;
      if (tb === null){ if (via === null) p = -bs * giu; else if (posto === 0) p -= cl(p, -DT, DT); /* al centro ci va girando; fuori dal lato sbagliato solo dopo il boma, se no cadeva gia' prima */ if (via === null) era = Math.abs(p); C.jib += cl(ja - C.jib, -.27 * DT, .27 * DT); }
      else if (t > tb + rit){ p += cl(-bs * giu - p, -DT, DT); C.jib += cl(ja - C.jib, -.27 * DT, .27 * DT); }
      else if (posto !== null) p += cl(posto - p, -DT, DT);
      S.pesoP = p; }
    i = M.stepFiocco(S, C, E, DT); if (t > T0 && S.boomSide !== bs && tb === null){ tb = t; C.jib = Math.max(C.jib, .5); }
    if (tb !== null){ max = Math.max(max, Math.abs(S.heel)); if (Math.abs(S.heel) > 60) return { giu: true, dopo: t - tb, era }; if (t > T0 + 20){ u1 += S.u * KN; n++; } } }
  return { giu: false, max, u: u1 / n, fatta: tb !== null, era }; }
const med = L => L.reduce((a, b) => a + b, 0) / L.length, VENTI = [4, 6, 8, 10, 12, 14];
const cella = (tipo, kn, posto, rit) => { const L = []; for (let s = 1; s <= 5; s++) L.push(corri(tipo, kn, posto, rit, s)); const g = L.filter(x => x.giu), ok = L.filter(x => !x.giu); if (ok.some(x => !x.fatta)) return "NON FATTA";
  return (g.length ? "giu' " + g.length + "/5 (" + med(g.map(x => x.dopo)).toFixed(1) + "s)" : "") + (ok.length ? " " + med(ok.map(x => x.max)).toFixed(0) + "° " + med(ok.map(x => x.u)).toFixed(1) + "n" : ""); };
for (const tipo of ["virata", "abbattuta"]){ console.log("\n" + tipo + ": giu' = scuffie su 5 (secondi dopo il boma); se no sbandamento massimo e nodi fra 20 e 40 s"); console.log("nodi".padEnd(34) + VENTI.map(k => String(k).padStart(18)).join(""));
  const R = [["passa subito", null, 0], ["mai: dov'era prima", null, Infinity], ["mai: al centro", 0, Infinity], ["mai: 20% fuori (seduto)", .2, Infinity], ["mai: 50% fuori", .5, Infinity], ["mai: tutto fuori (trapezio)", 1, Infinity], ["dov'era, parte dopo 1 s", null, 1], ["dov'era, parte dopo 2 s", null, 2], ["dov'era, parte dopo 4 s", null, 4]];
  console.log("dov'era prima, quota fuori".padEnd(34) + VENTI.map(k => (100 * corri(tipo, k, null, 0, 1).era).toFixed(0).padStart(17) + "%").join(""));
  for (const [n, p, r] of R) console.log(n.padEnd(34) + VENTI.map(k => cella(tipo, k, p, r).padStart(18)).join("")); }
