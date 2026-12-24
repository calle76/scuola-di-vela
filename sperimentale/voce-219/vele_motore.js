// Voce 219 §12: carica il motore vero (js/motore.js + js/fiocco.js, mai modificati) e, se chiesto, una copia in memoria con una modifica: la vela di riferimento o un errore messo apposta.
const fs = require("fs"), path = require("path"), J = n => fs.readFileSync(path.join(__dirname, "../../js", n), "utf8");
/* dalla 1.4.75 il gioco ha la vela nuova: lo studio (§13) e i riferimenti partono dalla 1.4.74, presa da git */
const daGit = n => require("child_process").execFileSync("git", ["show", "v1.4.74:js/" + n], { cwd: __dirname, encoding: "utf8", maxBuffer: 1e8 }), VECCHIO = daGit("motore.js"), FIO_VECCHIO = daGit("fiocco.js");
const cambia = (s, a, b) => { if (s.split(a).length !== 2) throw new Error("testo da cambiare non trovato una volta sola: " + a); return s.replace(a, () => b); };
/* Vela di riferimento. Coefficienti sulla tela del gioco (7,92 m2). Fino a 20 gradi d'incidenza quella del gioco; da 30 F214 fig. 16 e fig. 9 (letture a occhio).
   IPOTESI nostre: incidenza dei punti di fig. 9 = angolo della forza + inclinazione, che cala da 8 gradi (misurata a 40) a 4 (F124 a 90 e oltre); fra 20 e 30 gradi passaggio liscio;
   oltre 96 gradi forza 1,41 di F124 riportata da 7,06 a 7,92 m2 (1,257), perpendicolare meno 4 gradi; oltre 120 la forma della piastra F146 vista dalla balumina */
const RIF = `
const RIF_T = [[30,.98,.38],[35,.95,.45],[40,.95,.60],[43.6,.96,.70],[48,.92,.79],[55.6,.82,.945],[64.7,.67,1.10],[73.6,.47,1.17],[78,.37,1.20],[82,.27,1.23],[87,.16,1.24],[92,.05,1.265],[96.3,-.05,1.25]];
function velaRif(al){ if (al <= 96.3) return [tab84(RIF_T, al, 1), tab84(RIF_T, al, 2)]; const cn = 1.257 * Math.min(1, cnPiastra(180 - al) / cnPiastra(60)) * Math.min(1, (180 - al) / 10), d = (al - 4) * D2R; return [cn * Math.cos(d), cn * Math.sin(d)]; }
`;
const FINE = "  return [cl1 * (1 - t) + cl2 * t, cd1 * (1 - t) + cd2 * t + sb]; }";
/* Seconda vela di riferimento (revisore, 24 dic): stessa fig. 9, ma con le incidenze ricavate da F214 fig. 11 (41, 46, 51, 61, 71, 81, 91, poi ogni 5: deduzione, non una tabella). La forza sta 8-14 gradi dalla perpendicolare,
   non 4-8: le due gallerie non concordano, percio' i risultati si danno come fascia fra le due */
const RIF2 = `
const RIF_T = [[30,.98,.42],[35,.95,.49],[41,.96,.61],[46,.96,.70],[51,.92,.79],[61,.82,.945],[71,.67,1.10],[81,.47,1.17],[86,.37,1.20],[91,.27,1.23],[96,.16,1.24],[101,.05,1.265],[106,-.05,1.25]];
function velaRif(al){ if (al <= 106) return [tab84(RIF_T, al, 1), tab84(RIF_T, al, 2)]; const cn = 1.257 * Math.min(1, cnPiastra(180 - al) / cnPiastra(60)) * Math.min(1, (180 - al) / 10), d = (al - 13.5) * D2R; return [cn * Math.cos(d), cn * Math.sin(d)]; }
`;
const conRif = (m, T = RIF) => conRif0(m, T), conRif0 = (m, T) => cambia(cambia(m, "function vela84(", T + "function vela84("), FINE, "  const g = [cl1 * (1 - t) + cl2 * t, cd1 * (1 - t) + cd2 * t + sb]; if (al <= 20) return g; const w = liscio84((al - 20) / 10), R = velaRif(al); return [g[0] * (1 - w) + R[0] * w, g[1] * (1 - w) + R[1] * w]; }");
/* un errore messo dentro la vela: g = [portanza, resistenza] */
const dentro = (b, al = "al") => m => cambia(m, "function vela84(", "function vela84(al, A, lf, fl, tw){ const g = vela84o(" + al + ", A, lf, fl, tw); " + b + " return g; }\nfunction vela84o(");
const no = x => x;
const ERRORI = { /* si applicano sopra la vela di riferimento, che passa piu' controlli: sul gioco di oggi quasi tutti quelli della randa falliscono gia' */
  "portanza che in stallo resta alta (1,0)": [dentro("if (al > 20) g[0] = Math.max(g[0], 1);"), no],
  "segno sbagliato della portanza oltre 60 gradi": [dentro("if (al > 60) g[0] = -g[0];"), no],
  "vela che spinge sbattendo": [dentro("if (al < 6) g[1] = -0.3;"), no],
  "salto a 50 gradi d'incidenza": [dentro("if (al > 50) g[1] *= 0.75;"), no],
  "forza in poppa piu' debole del 25%": [dentro("if (A > 140){ g[0] *= .75; g[1] *= .75; }"), no],
  "boma fermo a 60 gradi": [m => cambia(m, "maxBoom: 85,", "maxBoom: 60,"), no],
  "forza di lato rovesciata in poppa": [m => cambia(m, "L * Math.cos(A * D2R) + Dg * Math.sin(A * D2R); // spinge", "(L * Math.cos(A * D2R) + Dg * Math.sin(A * D2R)) * (A > 110 ? -1 : 1); // spinge"), no],
  "stallo spostato a 35 gradi": [dentro("", "al * 20 / 35"), no],
  "bolina piu' forte del 40%": [dentro("if (A < 60) g[0] *= 1.4;"), no],
  "fiocco in stallo senza resistenza": [no, f => cambia(f, "return [CN * Math.cos(x * D2R), CN * Math.sin(x * D2R)]; }", "return [CN * Math.cos(x * D2R), 0]; }")],
  "farfalla con forza doppia": [no, f => cambia(f, "FK: 1.064", "FK: 2.128")],
  "fiocco che frena quando porta": [no, f => cambia(f, "return { L: qj * cl * lf * o,", "return { L: -qj * cl * lf * o,")],
};
const VARIANTI = { gioco: [no, no], nuovo: [no, no], riferimento: [m => conRif(m), no], riferimento214: [m => conRif(m, RIF2), no] };
const SUL_GIOCO = ["fiocco in stallo senza resistenza", "farfalla con forza doppia", "fiocco che frena quando porta"]; /* errori del fiocco: sopra il gioco, dove J3 passa */
for (const k in ERRORI) VARIANTI[k] = [m => ERRORI[k][0](SUL_GIOCO.includes(k) ? m : conRif(m)), ERRORI[k][1]];
function carica(nome = "gioco"){ const V = VARIANTI[nome]; if (!V) throw new Error("variante sconosciuta: " + nome);
  return new Function(V[0](nome === "nuovo" ? J("motore.js") : VECCHIO) + "\n" + V[1](nome === "nuovo" ? J("fiocco.js") : FIO_VECCHIO) + "\nreturn { passoBarca, fioccoAuto, forzaFiocco, BOAT, FIOCCO, V84, cnPiastra };")(); }
module.exports = { carica, VARIANTI, ERRORI, SUL_GIOCO };
