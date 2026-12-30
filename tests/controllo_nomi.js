// Controllo dei nomi sbagliati nei file di js/ (voce 118, 6 dicembre 2026; prova in sperimentale/voce-118/).
// Tre controlli, tutti con il solo TypeScript (nessuna modifica al gioco, nessun file scritto):
//  A. nomi di variabili o funzioni che non esistono (TypeScript: «Cannot find name»), sui file uniti come li carica index.html;
//  B. proprietà lette (obj.nome) che non sono scritte da nessuna parte nel gioco (chiave di oggetto, obj.nome = …,
//     destrutturazione, ["nome"], nome dentro un testo) e non sono nomi del browser o del linguaggio (file lib di TypeScript);
//  C. proprietà assegnate (obj.nome = …) che non si leggono mai, né nel gioco né nei collaudi (tests/): l'errore di battitura dal lato della scrittura.
// Perché non ESLint né il controllo dei tipi intero: la prova della voce 118 ha dato 269 segnalazioni di TypeScript, nessun errore vero, e un
// mutante (R.mraks) non visto, perché TypeScript non conosce la forma degli oggetti del gioco; B e C trovano i 6 mutanti di proprietà su 6, A i 3 di nomi.
// Limite noto: un errore che coincide con un altro nome già usato nel gioco non si vede (mutante Math.mx: «mx» esiste altrove).
// TypeScript: variabile TS (cartella del pacchetto), altrimenti la copia di VS Code; su GitHub lo installa controlli.yml.
// Uso: node tests/controllo_nomi.js   (RADICE=cartella per una copia del gioco, per i mutanti). Esce con 1 se trova nomi nuovi.
const fs = require("fs"), path = require("path");
const TS = process.env.TS || "/usr/share/code/resources/app/extensions/node_modules/typescript";
const ts = require(path.join(TS, "lib", "typescript.js"));
const QUI = path.resolve(__dirname, "..");
const RADICE = process.env.RADICE ? path.resolve(process.env.RADICE) : QUI;
// nomi già guardati e giusti (6 dic 2026): forti (sta in suoni-dati.js, escluso da B), rq (attributo data-rq scritto dentro un testo HTML),
// nascosta e tocchi (li impostano solo i collaudi; il gioco li legge come facoltativi), webkitAudioContext (browser vecchi)
const NOTI_OK_B = new Set(["forti", "rq", "nascosta", "tocchi", "webkitAudioContext"]);
const NOTI_OK_C = new Set(["__sv", "m218"]); // m218 (js/fantasmi.js): lo legge sperimentale/voce-218/misura_218.py, che qui non si guarda
const ELENCO = "js/avvenimenti.js"; // 1.4.99: l'elenco degli avvenimenti; metà delle proprietà di x le scrive o le legge lo strumento (sperimentale/trama/carriere.js), che qui non si guarda: per B e C le righe di quel file non si segnalano (limite: i nomi scritti lì valgono come scritti anche per gli altri file). I nomi inesistenti (A) sì

const html = fs.readFileSync(path.join(RADICE, "index.html"), "utf8");
const tutti = [...html.matchAll(/<script src="(js\/[^"]+)"><\/script>/g)].map(m => m[1]);
if (tutti.length < 10) { console.log("file js trovati in index.html: " + tutti.length + " (meno di 10: il controllo non sta guardando il gioco)"); process.exit(2); }
const files = tutti.filter(f => f !== "js/suoni-dati.js"); // solo dati base64, per B e C

// D. (30 dicembre 2026) la stessa funzione definita in due file: l'ultima caricata prende il posto dell'altra senza nessun errore (stoFrase, 1.5.4 in prova)
const def = new Map(); tutti.forEach(f => { for (const m of fs.readFileSync(path.join(RADICE, f), "utf8").matchAll(/^  (?:async )?function (\w+)/gm)) def.set(m[1], [...(def.get(m[1]) || []), f]); });
const errD = [...def].filter(x => x[1].length > 1).map(x => x[0] + ": " + x[1].join(", ")); if (def.size < 300) errD.push("funzioni trovate solo " + def.size + ": il controllo non sta guardando il gioco");

// A. nomi inesistenti
const prog = ts.createProgram(tutti.map(f => path.join(RADICE, f)), { allowJs: true, checkJs: true, noEmit: true, target: ts.ScriptTarget.ES2020, lib: ["lib.es2020.d.ts", "lib.dom.d.ts"], skipLibCheck: true });
const errA = ts.getPreEmitDiagnostics(prog).filter(d => d.code === 2304 || d.code === 2552).map(d => {
  const { line } = d.file.getLineAndCharacterOfPosition(d.start);
  return path.relative(RADICE, d.file.fileName) + ":" + (line + 1) + "  " + ts.flattenDiagnosticMessageText(d.messageText, " ");
});

// B e C. proprietà
const noti = new Set();
for (const f of fs.readdirSync(path.join(TS, "lib")).filter(f => /^lib\..*\.d\.ts$/.test(f)))
  for (const m of fs.readFileSync(path.join(TS, "lib", f), "utf8").matchAll(/[A-Za-z_$][\w$]*/g)) noti.add(m[0]);
const scritti = new Set(), letti = [], assegnati = [];
for (const f of files) {
  const src = ts.createSourceFile(f, fs.readFileSync(path.join(RADICE, f), "utf8"), ts.ScriptTarget.ES2020, true);
  const riga = n => f + ":" + (src.getLineAndCharacterOfPosition(n.getStart()).line + 1);
  const visita = n => {
    if ((ts.isPropertyAssignment(n) || ts.isMethodDeclaration(n) || ts.isGetAccessor(n) || ts.isSetAccessor(n) || ts.isPropertyDeclaration(n))
        && n.name && (ts.isIdentifier(n.name) || ts.isStringLiteral(n.name))) scritti.add(n.name.text);
    if (ts.isShorthandPropertyAssignment(n)) scritti.add(n.name.text);
    if (ts.isBindingElement(n)) { if (n.propertyName && ts.isIdentifier(n.propertyName)) scritti.add(n.propertyName.text); else if (ts.isIdentifier(n.name)) scritti.add(n.name.text); }
    if (ts.isElementAccessExpression(n) && ts.isStringLiteral(n.argumentExpression)) scritti.add(n.argumentExpression.text);
    if ((ts.isStringLiteral(n) || ts.isNoSubstitutionTemplateLiteral(n)) && /^[A-Za-z_$][\w$]*$/.test(n.text)) scritti.add(n.text);
    if (ts.isPropertyAccessExpression(n)) {
      const nome = n.name.text, p = n.parent, K = ts.SyntaxKind;
      const assegnato = (ts.isBinaryExpression(p) && p.left === n && p.operatorToken.kind >= K.FirstAssignment && p.operatorToken.kind <= K.LastAssignment)
        || ((ts.isPrefixUnaryExpression(p) || ts.isPostfixUnaryExpression(p)) && (p.operator === K.PlusPlusToken || p.operator === K.MinusMinusToken))
        || ts.isDeleteExpression(p);
      if (assegnato) { scritti.add(nome); assegnati.push([nome, riga(n.name)]); } else letti.push([nome, riga(n.name)]);
    }
    ts.forEachChild(n, visita);
  };
  visita(src);
}
for (const m of html.matchAll(/data-([a-z-]+)/g)) scritti.add(m[1].replace(/-([a-z])/g, (_, c) => c.toUpperCase()));
const raggruppa = coppie => { const o = {}; for (const [k, d] of coppie) (o[k] = o[k] || []).push(d); return Object.entries(o).sort().map(([k, v]) => k + "  (" + v.length + ")  " + v.slice(0, 4).join(" ")); };
const errB = raggruppa(letti.filter(([k]) => !scritti.has(k) && !noti.has(k) && !NOTI_OK_B.has(k)).filter(([, d]) => !d.startsWith(ELENCO)));
const lettiTutti = new Set(letti.map(x => x[0]));
const testiTests = (function leggi(d) { let t = ""; for (const e of fs.readdirSync(d, { withFileTypes: true })) { const q = path.join(d, e.name);
  if (e.isDirectory()) t += leggi(q); else if (/\.(py|js|sh)$/.test(e.name)) t += fs.readFileSync(q, "utf8"); } return t; })(path.join(QUI, "tests"));
for (const m of testiTests.matchAll(/[A-Za-z_$][\w$]*/g)) lettiTutti.add(m[0]);
const errC = raggruppa(assegnati.filter(([k]) => !lettiTutti.has(k) && !noti.has(k) && !NOTI_OK_C.has(k)).filter(([, d]) => !d.startsWith(ELENCO)));

// il metro deve aver misurato davvero: se le letture sono poche, il controllo non sta guardando il gioco
console.log("TypeScript " + ts.version + "; file: " + tutti.length + "; letture di proprietà: " + letti.length + "; assegnazioni: " + assegnati.length + "; nomi scritti: " + scritti.size);
if (letti.length < 5000 || assegnati.length < 500) { console.log("ESITO: FALLITO (troppe poche letture: il controllo non sta guardando il gioco)"); process.exit(2); }
const parte = (t, l) => { console.log(t + ": " + l.length); for (const r of l) console.log("  " + r); };
parte("A. nomi di variabili o funzioni inesistenti", errA);
parte("B. proprietà lette e mai scritte", errB);
parte("C. proprietà scritte e mai lette (gioco e collaudi)", errC);
parte("D. funzioni definite in due file (su " + def.size + ")", errD);
const n = errA.length + errB.length + errC.length + errD.length;
console.log("ESITO: " + (n ? "FALLITO" : "OK")); process.exit(n ? 1 : 0);
