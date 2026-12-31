// Controllo dei testi e dei documenti (voce 177 c, 12 dicembre 2026; docs/PROPOSTA-VOCE-177.md). Errori già fatti che diventano controlli:
//  T1 «patente» nei testi che legge il giocatore (si dice «brevetto»; ammessa solo la frase legale «… né la patente nautica»);
//  T2 numeri di versione del gioco (1.3.10, «versione 1.4») nei testi che legge il giocatore (Ale, 16 nov: si dice «dalle regate di Deriva in poi»);
//  T3 marchi di classi, costruttori e federazioni nei testi che legge il giocatore (PROGETTO.md, principio 5);
//  T4 docs/STATO.md più lungo di 7000 byte («una pagina, circa 6 KB», CLAUDE.md: 6 KB più un margine dichiarato del 10% circa);
//  T6 la mappa delle manovre pubblica non e' della versione del gioco.
//  T5 una versione del CHANGELOG.md senza il suo tag vX.Y.Z (dalla 0.18; eccezioni scritte sotto, con il motivo).
// «Testi che legge il giocatore» = le stringhe e i modelli `…` dei file di js/ (letti con il parser di TypeScript: i commenti non contano)
// e il testo di index.html fuori da <script> e <style>. I nomi propri della giuria ufficiale (World Sailing, il regolamento) non sono marchi di classi.
// Uso: node tests/controllo_testi.js   (RADICE=cartella per una copia del gioco, per i mutanti). Esce con 1 se trova qualcosa.
// TypeScript: variabile TS, altrimenti la copia di VS Code (come controllo_nomi.js); su GitHub lo installa controlli.yml.
const fs = require("fs"), path = require("path"), { execSync } = require("child_process");
const TS = process.env.TS || "/usr/share/code/resources/app/extensions/node_modules/typescript";
const ts = require(path.join(TS, "lib", "typescript.js"));
const RADICE = process.env.RADICE ? path.resolve(process.env.RADICE) : path.resolve(__dirname, "..");

// T5: versioni scritte nel CHANGELOG senza un commit proprio (entrate nello stesso commit della versione dopo, che ha il tag)
const SENZA_TAG = { "1.0.4": "stesso commit della 1.0.5 (f769293)", "1.0.18": "stesso commit della 1.0.19 (73a0d86)" };
const MARCHI = /\b(laser|ilca|optimist|finn|rs ?aero|rs ?feva|topper|hobie|zoom ?8|techno ?293|waszp|nacra|melges|j\/70|fiv|federazione italiana vela|uisp|lega navale)\b/i;
const PATENTE = /patente/i, PATENTE_OK = /né la patente nautica/i;
const VERSIONE = /(\bversione\s+\d+\.\d+|(?<![\d.])[0-3]\.\d{1,2}\.\d{1,3}(?![\d.]))/i;

const errori = [];
let stringhe = 0, righeHtml = 0;
// T2 non guarda registratore.js (intestazioni dei file delle regate, lette da chi cura il gioco) né laboratorio.js (#lab, strumento di
// taratura che confronta con le barche delle versioni vecchie); la costante VERSIONE di gioco.js è la versione stessa.
const T2_FUORI = new Set(["js/registratore.js", "js/laboratorio.js"]);
function guarda(testo, dove, f) {
  if (PATENTE.test(testo) && !PATENTE_OK.test(testo)) errori.push(`T1 ${dove}: «patente»: ${testo.slice(0, 90)}`);
  const v = testo.match(VERSIONE); if (v && !T2_FUORI.has(f) && !(f === "js/gioco.js" && testo === VERSIONE_GIOCO)) errori.push(`T2 ${dove}: versione «${v[0]}»: ${testo.slice(0, 90)}`);
  const m = testo.match(MARCHI); if (m) errori.push(`T3 ${dove}: marchio «${m[0]}»: ${testo.slice(0, 90)}`);
}

const html = fs.readFileSync(path.join(RADICE, "index.html"), "utf8");
const files = [...html.matchAll(/<script src="(js\/[^"]+)"><\/script>/g)].map(m => m[1]).filter(f => f !== "js/suoni-dati.js");
if (files.length < 10) { console.log("file js trovati in index.html: " + files.length + " (meno di 10: il controllo non sta guardando il gioco)"); process.exit(2); }
// il registratore scrive la versione nei file delle regate e il menu la mostra: lì è voluta e viene dalla costante VERSIONE, non da un testo
const VERSIONE_GIOCO = (fs.readFileSync(path.join(RADICE, "js/gioco.js"), "utf8").match(/const VERSIONE = "([^"]+)"/) || [])[1];
for (const f of files) {
  const testo = fs.readFileSync(path.join(RADICE, f), "utf8");
  const src = ts.createSourceFile(f, testo, ts.ScriptTarget.ES2020, true);
  (function visita(n) {
    if (ts.isStringLiteral(n) || ts.isNoSubstitutionTemplateLiteral(n) || ts.isTemplateHead(n) || ts.isTemplateMiddle(n) || ts.isTemplateTail(n)) {
      stringhe++;
      const riga = src.getLineAndCharacterOfPosition(n.getStart()).line + 1;
      guarda(n.text, `${f}:${riga}`, f);
    }
    ts.forEachChild(n, visita);
  })(src);
}
const visibile = html.replace(/<script[\s\S]*?<\/script>/g, "").replace(/<style[\s\S]*?<\/style>/g, "").replace(/<!--[\s\S]*?-->/g, "");
visibile.split("\n").forEach((r, i) => { const t = r.replace(/<[^>]+>/g, " ").trim(); if (t) { righeHtml++; guarda(t, `index.html (riga ${i + 1} del testo)`); } });

// T4
const stato = fs.statSync(path.join(RADICE, "docs/STATO.md")).size;
if (stato > 7000) errori.push(`T4 docs/STATO.md: ${stato} byte, più di 7000 (va sostituita «Dove siamo», non allungata)`);

// Avvisi, non errori: si accorcia prima di arrivare al limite (Ale, 31 dicembre 2026)
const daFare = fs.statSync(path.join(RADICE, "docs/DA-FARE.md")).size;
if (stato > 5500) console.log(`AVVISO docs/STATO.md: ${stato} byte, a fine lavoro va riportato sotto 5000 (rosso a 7000)`);
if (daFare > 22000) console.log(`AVVISO docs/DA-FARE.md: ${daFare} byte, a fine lavoro va riportato sotto 20000`);

// T5
const versioni = [...fs.readFileSync(path.join(RADICE, "CHANGELOG.md"), "utf8").matchAll(/^## (\d+\.\d+(?:\.\d+)?)\b/gm)].map(m => m[1]);
const tag = new Set(execSync("git tag", { cwd: path.resolve(__dirname, ".."), encoding: "utf8" }).split("\n").filter(Boolean));
let guardate = 0;
for (const v of versioni) {
  const [a, b] = v.split(".").map(Number); if (a === 0 && b < 18) continue;
  guardate++;
  if (!tag.has("v" + v) && !SENZA_TAG[v]) errori.push(`T5 CHANGELOG ${v}: manca il tag v${v}`);
}

// T6: la mappa delle manovre pubblica (sperimentale/manovre/index.html, GitHub Pages) deve essere della versione del gioco; si rifa' con node sperimentale/manovre/prova.js --accetta
const MAPPA = path.join(RADICE, "sperimentale/manovre/index.html");
if (RADICE === path.resolve(__dirname, "..")) {
  const vm = fs.existsSync(MAPPA) ? (fs.readFileSync(MAPPA, "utf8").match(/"R":\[\{"versione":"([^"]+)"/) || [])[1] : null;
  if (vm !== VERSIONE_GIOCO) errori.push(`T6 sperimentale/manovre/index.html: mappa della ${vm || "?"}, gioco ${VERSIONE_GIOCO}`);
}

console.log(`guardati: ${stringhe} testi in ${files.length} file js, ${righeHtml} righe di testo in index.html, STATO.md ${stato} byte, ${guardate} versioni del CHANGELOG (${tag.size} tag)`);
if (stringhe < 1000 || righeHtml < 20 || guardate < 100 || tag.size < 100) { console.log("troppo poco guardato: il controllo non sta guardando il gioco (o i tag non sono stati scaricati)"); process.exit(2); }
if (errori.length) { console.log(`TROVATI ${errori.length}:`); errori.forEach(e => console.log("  " + e)); process.exit(1); }
console.log("nessun testo vietato, STATO.md nella misura, tutti i tag ci sono");
