// Voce 118, prova: nomi letti dopo un punto (obj.nome) che non sono mai scritti nel gioco
// (chiave di oggetto, assegnazione obj.nome = …, destrutturazione, ["nome"]) e non sono nomi
// del browser o del linguaggio (presi dai file lib di TypeScript). Trova gli errori di battitura
// che TypeScript non vede quando non conosce la forma dell'oggetto. RADICE=copia per i mutanti.
const fs = require("fs"), path = require("path");
const TS = process.env.TS || "/usr/share/code/resources/app/extensions/node_modules/typescript";
const ts = require(path.join(TS, "lib", "typescript.js"));
const RADICE = process.env.RADICE ? path.resolve(process.env.RADICE) : path.resolve(__dirname, "..", "..");
const html = fs.readFileSync(path.join(RADICE, "index.html"), "utf8");
const files = [...html.matchAll(/<script src="(js\/[^"]+)"><\/script>/g)].map(m => m[1]).filter(f => f !== "js/suoni-dati.js");
const noti = new Set();
for (const f of fs.readdirSync(path.join(TS, "lib")).filter(f => /^lib\..*\.d\.ts$/.test(f)))
  for (const m of fs.readFileSync(path.join(TS, "lib", f), "utf8").matchAll(/[A-Za-z_$][\w$]*/g)) noti.add(m[0]);
const scritti = new Set(), letti = [], assegnati = [];
for (const f of files) {
  const src = ts.createSourceFile(f, fs.readFileSync(path.join(RADICE, f), "utf8"), ts.ScriptTarget.ES2020, true);
  const visita = n => {
    if (ts.isPropertyAssignment(n) || ts.isMethodDeclaration(n) || ts.isGetAccessor(n) || ts.isSetAccessor(n) || ts.isPropertyDeclaration(n)) {
      if (n.name && (ts.isIdentifier(n.name) || ts.isStringLiteral(n.name))) scritti.add(n.name.text);
    }
    if (ts.isShorthandPropertyAssignment(n)) scritti.add(n.name.text);
    if (ts.isBindingElement(n)) { if (n.propertyName && ts.isIdentifier(n.propertyName)) scritti.add(n.propertyName.text); else if (ts.isIdentifier(n.name)) scritti.add(n.name.text); }
    if (ts.isElementAccessExpression(n) && ts.isStringLiteral(n.argumentExpression)) scritti.add(n.argumentExpression.text);
    if (ts.isStringLiteral(n) || ts.isNoSubstitutionTemplateLiteral(n)) for (const m of n.text.matchAll(/^[A-Za-z_$][\w$]*$/g)) scritti.add(m[0]); // nomi passati come testo (es. dataset, chiavi calcolate)
    if (ts.isPropertyAccessExpression(n)) {
      const nome = n.name.text, p = n.parent;
      const assegnato = (ts.isBinaryExpression(p) && p.left === n && p.operatorToken.kind >= ts.SyntaxKind.FirstAssignment && p.operatorToken.kind <= ts.SyntaxKind.LastAssignment)
        || ((ts.isPrefixUnaryExpression(p) || ts.isPostfixUnaryExpression(p)) && (p.operator === ts.SyntaxKind.PlusPlusToken || p.operator === ts.SyntaxKind.MinusMinusToken))
        || (ts.isDeleteExpression(p));
      if (assegnato){ scritti.add(nome); const { line } = src.getLineAndCharacterOfPosition(n.name.getStart()); assegnati.push([nome, f + ":" + (line + 1)]); }
      else { const { line } = src.getLineAndCharacterOfPosition(n.name.getStart()); letti.push([nome, f + ":" + (line + 1)]); }
    }
    ts.forEachChild(n, visita);
  };
  visita(src);
}
// anche gli id e le chiavi scritti nell'HTML (dataset: data-xxx) contano come scritti
for (const m of html.matchAll(/data-([a-z-]+)/g)) scritti.add(m[1].replace(/-([a-z])/g, (_, c) => c.toUpperCase()));
const sospetti = {};
for (const [nome, dove] of letti) if (!scritti.has(nome) && !noti.has(nome)) (sospetti[nome] = sospetti[nome] || []).push(dove);
const righe = Object.entries(sospetti).sort().map(([k, v]) => k + "\t" + v.length + "\t" + v.slice(0, 6).join(" "));
fs.writeFileSync(path.join(__dirname, "nomi.txt"), righe.join("\n") + "\n");
console.log("letti:", letti.length, " nomi scritti:", scritti.size, " sospetti:", righe.length);
for (const r of righe) console.log("  " + r);
// rovescio: proprieta' assegnate (obj.nome = ...) che non si leggono mai, in nessun modo (anche come testo)
const tuttiLetti = new Set(letti.map(x => x[0]));
// i collaudi (tests/) leggono molti campi dalla pagina: un nome che compare li' conta come letto
const testiTests = (function leggi(d){ let t = ""; for (const e of fs.readdirSync(d, { withFileTypes: true })) { const q = path.join(d, e.name); if (e.isDirectory()) t += leggi(q); else if (/\.(py|js|sh)$/.test(e.name)) t += fs.readFileSync(q, "utf8"); } return t; })(path.join(path.resolve(__dirname, "..", ".."), "tests"));
for (const m of testiTests.matchAll(/[A-Za-z_$][\w$]*/g)) tuttiLetti.add(m[0]);
const testoTutto = files.map(f => fs.readFileSync(path.join(RADICE, f), "utf8")).join("\n");
const mai = {};
for (const [nome, dove] of assegnati) if (!tuttiLetti.has(nome) && !noti.has(nome)) (mai[nome] = mai[nome] || []).push(dove);
const righe2 = Object.entries(mai).sort().map(([k, v]) => k + "\t" + v.length + "\t" + v.slice(0, 4).join(" "));
fs.writeFileSync(path.join(__dirname, "nomi-mai-letti.txt"), righe2.join("\n") + "\n");
console.log("scritti e mai letti:", righe2.length);
