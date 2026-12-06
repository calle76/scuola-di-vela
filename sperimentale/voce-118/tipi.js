// Voce 118, prova: controllo dei tipi di TypeScript (checkJs) sui file di js/, nell'ordine di index.html.
// Usa la copia di TypeScript di VS Code (TS=percorso per cambiarla). Il gioco non si tocca.
const fs = require("fs"), path = require("path");
const TS = process.env.TS || "/usr/share/code/resources/app/extensions/node_modules/typescript";
const ts = require(path.join(TS, "lib", "typescript.js"));
const RADICE = process.env.RADICE ? path.resolve(process.env.RADICE) : path.resolve(__dirname, "..", "..");
const html = fs.readFileSync(path.join(RADICE, "index.html"), "utf8");
const files = [...html.matchAll(/<script src="(js\/[^"]+)"><\/script>/g)].map(m => path.join(RADICE, m[1]));
const prog = ts.createProgram(files, {
  allowJs: true, checkJs: true, noEmit: true, target: ts.ScriptTarget.ES2020,
  lib: ["lib.es2020.d.ts", "lib.dom.d.ts"], strict: false, skipLibCheck: true
});
const diag = ts.getPreEmitDiagnostics(prog);
const righe = [], perCod = {}, perFile = {};
for (const d of diag) {
  const msg = ts.flattenDiagnosticMessageText(d.messageText, " ");
  let dove = "?";
  if (d.file) {
    const { line } = d.file.getLineAndCharacterOfPosition(d.start);
    dove = path.relative(RADICE, d.file.fileName) + ":" + (line + 1);
    perFile[path.relative(RADICE, d.file.fileName)] = (perFile[path.relative(RADICE, d.file.fileName)] || 0) + 1;
  }
  perCod["TS" + d.code] = (perCod["TS" + d.code] || 0) + 1;
  righe.push(dove + "\tTS" + d.code + "\t" + msg.slice(0, 220));
}
fs.writeFileSync(path.join(__dirname, "tipi.txt"), righe.join("\n") + "\n");
console.log("TypeScript", ts.version, "- totale:", diag.length);
for (const [k, v] of Object.entries(perCod).sort((a, b) => b[1] - a[1])) console.log("  " + String(v).padStart(5) + "  " + k);
console.log("Per file:");
for (const [k, v] of Object.entries(perFile).sort((a, b) => b[1] - a[1])) console.log("  " + String(v).padStart(5) + "  " + k);
