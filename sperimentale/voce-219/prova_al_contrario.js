// Voce 219 §12, passo 4: ogni errore messo apposta sulla vela di riferimento deve far fallire almeno un controllo che senza errore passa. Uso: node prova_al_contrario.js
const { banco } = require("./banco_forze_vele.js"), { ERRORI, SUL_GIOCO } = require("./vele_motore.js");
const base = Object.fromEntries(banco("riferimento").esiti.map(e => [e.id, e.ok])); const baseG = Object.fromEntries(banco("gioco").esiti.map(e => [e.id, e.ok])); let persi = 0, n = 0;
console.log("La vela di riferimento passa: " + Object.keys(base).filter(k => base[k]).join(" ") + "\nnon passa: " + Object.keys(base).filter(k => !base[k]).join(" "));
for (const k in ERRORI){ n++; const r = banco(k).esiti.filter(e => !e.ok && (SUL_GIOCO.includes(k) ? baseG : base)[e.id]).map(e => e.id); if (!r.length) persi++; console.log((r.length ? "trovato  " : "PERSO    ") + k + ": " + r.join(" ")); }
console.log(`${n - persi} errori trovati su ${n}`); process.exit(persi ? 1 : 0);
