// Voce 200, seguito: il Fiocco frenava col timone della Deriva (dragK 117, pala da 0,107 m2); F4 per la pala del 470 (0,169 m2): 12 kgf a 15 gradi e 6 nodi = 184.
// Parte dalla prima stesura della 1.4.54 (v1454.patch del commit 75b666f sulla 1.4.53), non dal js/ pubblicato, e cambia il testo letto. Per variante: S1, S2 (varianti.js), K3 (S1 tenendo C), G3 (le 20 virate di tests/fisica/fiocco_virata.js), virata H7.
// prima: gradi apparenti da cui, orzando, l'equipaggio comincia a passare. Uso: node timone.js ["nome;nome"]
const fs = require("fs"), os = require("os"), path = require("path"), { execFileSync } = require("child_process"), R = path.join(__dirname, "..", "..");
const { carica } = require("../oss-173/banco_virata.js"), V = require("../oss-173/varianti.js"), B = require("./banco.js");
const sost = (s, a, b) => { if (s.split(a).length !== 2) throw Error("non trovato una volta sola: " + a); return s.replace(a, () => b); };
const var_ = ({ drag = 0, passa = 0, fuori = null, prima = 0 }) => s => {
  if (drag) s = sost(s, "rud2: { Izz: 500 }", `rud2: { Izz: 500, dragK: ${drag} }`);
  if (passa) s = sost(s, "passaPeso: 0.8,", `passaPeso: ${passa},`);
  if (fuori) s = sost(s, "fuori: [8, 20],", `fuori: [${fuori}],`);
  if (prima) s = sost(s, "  if (BOAT.passaPeso && S.hike < 0) S.hike =", `  if (BOAT.passaPeso && A < ${prima} && S.r * (awa >= 0 ? 1 : -1) > 5) S.hike = Math.max(-0.5, S.hike - dt * 2 / BOAT.passaPeso);\n  else if (BOAT.passaPeso && S.hike < 0) S.hike =`);
  return s; };
const casi = { "in prova": {}, "184": { drag: 184 }, "184, passa 0,6": { drag: 184, passa: .6 }, "184, fuori 5-15": { drag: 184, fuori: [5, 15] }, "184, prima 12": { drag: 184, prima: 12 }, "184, prima 12, fuori 5-15": { drag: 184, prima: 12, fuori: [5, 15] } };
function g3(f){ const d = fs.mkdtempSync(path.join(os.tmpdir(), "g3-")), t = path.join(d, "tests", "fisica"), j = path.join(d, "js"); fs.mkdirSync(t, { recursive: true }); fs.mkdirSync(j);
  const m = fs.readFileSync(path.join(R, "js/motore.js"), "utf8"), k = "\n/*TAGLIO*/\n", [a, b] = f(m + k + fs.readFileSync(path.join(R, "js/fiocco.js"), "utf8")).split(k);
  fs.writeFileSync(path.join(j, "motore.js"), a); fs.writeFileSync(path.join(j, "fiocco.js"), b); fs.copyFileSync(path.join(R, "tests/fisica/fiocco_virata.js"), path.join(t, "fiocco_virata.js"));
  const o = execFileSync("node", [path.join(t, "fiocco_virata.js")], { encoding: "utf8" }), mi = [...o.matchAll(/minimo ([\d.]+)/g)].map(x => +x[1]), t9 = [...o.matchAll(/90% dopo ([\d.]+)/g)].map(x => +x[1]);
  return `${o.match(/G3: .*/)[0]} minimo ${Math.min(...mi)}-${Math.max(...mi)} 90% ${Math.min(...t9)}-${Math.max(...t9)} s`; }
const perVento = g => JSON.stringify(g.casi.filter(c => c.sc).reduce((o, c) => (o[c.kn] = (o[c.kn] || 0) + 1, o), {}));
if (require.main === module) for (const [n, o] of Object.entries(casi)){ if (process.argv[2] && !process.argv[2].split(";").includes(n)) continue; const f = var_(o), M = carica(f);
  const C = { ...M, passoBarca: (S, c, E, dt) => { c.collo = c.tiller !== 0 && M.norm180(-S.h) > -30; return M.passoBarca(S, c, E, dt); } };
  console.log("== " + n); for (const [k, m, G] of [["S1", M, V.G1], ["K3", C, V.G1], ["S2", M, V.G2]]){ const g = V.griglia(m, true, G); console.log(`  ${k}: sopravento ${g.sv}, sottovento ${g.so} su ${g.n} ${perVento(g)}, non passa ${g.np}, sbanda sopravento fino a ${(-g.mn).toFixed(0)}`); }
  console.log("  " + g3(f)); const h = [6, 8, 10, 12, 14, 16].map(kn => B.virata(M, kn, .75)); console.log("  H7: " + h.map(z => z ? z.v.toFixed(0) + "%" : "no").join(" ") + ", salto al piu' " + Math.max(...h.filter(Boolean).map(z => z.salto)).toFixed(2)); }
module.exports = { var_, casi };
