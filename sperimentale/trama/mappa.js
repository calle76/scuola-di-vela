'use strict';
/* Disegna la mappa (mappa.html) dall'elenco degli avvenimenti: niente e' scritto a mano, tranne i titoli. Uso: node mappa.js [primo] [ultimo] (semi per le frequenze, di norma 1001-1300) */
const fs = require('fs'), path = require('path'), { SCHEDE, EFFETTI, CONDIZIONI } = require('./elenco.js'), C = require('./carriere.js');
const RIMEDI = { tace: 1, resta: 1, aspetta: 1, torna: 0.4 }; Object.assign(C.CFG, RIMEDI);
const a = +(process.argv[2] || 1001), b = +(process.argv[3] || 1300), N = {}, alt = new Map(); let persone = 0;
for (const t of Object.keys(C.TAL)) for (let s = a; s <= b; s++) { persone++; const viste = new Set();
  for (const e of C.persona(s, t, 'caso').log) if (e.tipo === 'prop') { const n = N[e.id] = N[e.id] || { chi: 0, volte: 0 }; n.volte++; if (!viste.has(e.id)) { viste.add(e.id); n.chi++; } if (e.chiave) n[e.chiave] = (n[e.chiave] || 0) + 1; (e.detti || []).forEach(x => alt.set(x, (alt.get(x) || 0) + 1)); } }
const QUANDO = { 0: 'subito, o a fine tappa', 1: 'la stagione dopo', 2: 'fra 1 e 6 stagioni', zitto: 'succede, ma non si dice' };
const effetto = (f, v) => f === 'su' ? (v > 0 ? 'più facile salire di barca' : 'più difficile salire di barca') : f === 'posto' ? { resto: 'resti sulla tua barca', su: 'sali di barca', giu: 'scendi di barca', terra: 'niente posto' }[v] : EFFETTI[f][0];
const nodo = (x, tot) => ({ t: x.t.replace('@', 'chi c\'entra'), b: x.b, q: QUANDO[x.q], n: tot ? Math.round(100 * (alt.get(x) || 0) / tot) : 0, se: Array.isArray(x.p) ? x.p.slice(1).reduce((L, y, i, P) => i % 2 ? L : L.concat((P[i + 1] > 0 ? 'più spesso se ' : 'più raro se ') + CONDIZIONI[y][0]), []).join(', ') : x.solo ? 'solo se ' + CONDIZIONI[x.solo][0] : '', fa: x.fa ? effetto(x.fa, x.v) : '', poi: (x.poi || []).flat().map(y => nodo(y, alt.get(x))) });
const ramo = (id, s, k, titolo) => ({ titolo, volte: (N[id] || {})[k] || 0, f: k === 'no' ? s.fattoNo && effetto(...s.fattoNo) : s.fatto && effetto(...s.fatto), tiri: (s[k] || []).map(T => T.map(x => nodo(x, (N[id] || {})[k]))) });
const dati = Object.entries(SCHEDE).map(([id, s]) => ({ id, t: s.t, stato: s.stato, nota: s.nota || '', k: s.k, m: s.m, nasce: s.nasce, quante: s.vita ? 'una volta in tutto' : s.una === 1 ? 'una volta per carriera' : s.una ? `${s.una} volte per carriera` : 'può tornare', vede: Math.round(100 * ((N[id] || {}).chi || 0) / persone), prova: s.prova ? s.prova.t : '',
  rami: s.prova ? [ramo(id, s, 'siOk', 'Sì, e riesce'), ramo(id, s, 'siKo', 'Sì, e non riesce'), ramo(id, s, 'no', 'No')] : [ramo(id, s, 'si', 'Sì'), ramo(id, s, 'no', 'No')] }));
const conta = L => L.reduce((n, x) => n + 1 + conta(x.poi || []), 0), frecce = dati.reduce((n, d) => n + d.rami.reduce((m, r) => m + conta(r.tiri.flat()), 0), 0), attese = Object.values(SCHEDE).reduce((n, s) => n + ['si', 'siOk', 'siKo', 'no'].reduce((m, k) => m + conta((s[k] || []).flat().map(function f(x) { return { poi: (x.poi || []).flat().map(f) }; })), 0), 0);
if (frecce !== attese || dati.length !== Object.keys(SCHEDE).length) throw new Error(`mappa incompleta: ${frecce} frecce su ${attese}`);
const chiudi = s => s.replace(/<\/script/g, '<\\/script'), leggi = f => chiudi(fs.readFileSync(path.join(__dirname, f), 'utf8'));

const html = `<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mappa degli avvenimenti</title>
<meta name="claude:search" content="Mappa interattiva delle scelte in una carriera di vela: una griglia per barca e momento della stagione, e per ogni avvenimento i rami del sì e del no con quanto spesso succedono. Un bottone gioca e racconta tre carriere intere. Aspetto da carta nautica, azzurro mare e magenta.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Overpass:wght@400;600;800&display=swap">
<style>
:root{color-scheme:light dark;--mare:light-dark(#bfe3ee,#0d2a36);--terra:light-dark(#fbfbf2,#12202a);--ink:light-dark(#13242e,#e8f1f2);--rotta:light-dark(#b80f6a,#ff6fb5);--linea:light-dark(#7fb3c4,#3b6475);--giu:light-dark(#8f3d0c,#f0a070);--su:light-dark(#0b5a72,#8fdcf2)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:16px}
body{margin:0;background:var(--mare);color:var(--ink);font:16px/1.5 Overpass,system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(20px,3vw,40px) max(4vw,16px)}.in{max-width:1240px;margin:auto}.terra{background:var(--terra)}
h1{font-size:clamp(32px,5vw,48px);line-height:1.05;margin:0 0 8px;font-weight:800}h2{font-size:26px;line-height:1.15;margin:0 0 6px}h3{font-size:17px;margin:0 0 6px}p{margin:0 0 10px;max-width:70ch}
button,select,input{font:inherit;font-size:16px;color:inherit;background:var(--terra);border:1px solid var(--linea);border-radius:6px;min-height:44px;padding:6px 12px}button{cursor:pointer}button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--rotta);outline-offset:2px}
.riga{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0}.riga button[aria-pressed=true]{background:var(--ink);color:var(--terra)}
.griglia{display:grid;grid-template-columns:90px repeat(4,minmax(0,1fr));gap:2px;background:var(--linea);border:2px solid var(--linea)}.griglia>*{background:var(--terra);padding:8px}.griglia .cap{font-weight:800;background:var(--mare)}
.ev{display:inline-block;text-align:left;margin:0 4px 4px 0;padding:6px 8px;line-height:1.2;font-size:15px}.ev[aria-pressed=true]{background:var(--rotta);color:light-dark(#fff,#12202a);border-color:var(--rotta)}.ev.gioco{font-weight:800}.ev.idea{border-style:dashed}
.rami{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:20px;margin-top:16px}.ramo{border-left:3px solid var(--rotta);padding-left:14px}
.tiro{margin:0 0 14px}.alt{margin:0 0 8px;padding-left:16px;position:relative}.alt::before{content:"";position:absolute;left:-14px;top:13px;width:24px;border-top:3px solid var(--rotta)}.alt .alt::before{border-top-style:dotted}
.barra{height:6px;background:var(--mare);margin:3px 0}.barra i{display:block;height:100%;background:var(--su)}.male .barra i{background:var(--giu)}.alt small{display:block;font-size:14px}.alt b{color:var(--su)}.alt.male>b{color:var(--giu)}
#storia{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:18px}#storia ol{list-style:none;margin:0;padding:0;font-size:15px}#storia li{padding:3px 0 3px 14px;border-left:3px solid var(--linea)}#storia li.eff{border-color:var(--rotta)}#storia li.fine{font-weight:600;border-color:var(--ink)}
@media(max-width:700px){.griglia{grid-template-columns:minmax(0,1fr)}.griglia .vuoto,.griglia .testa{display:none}.griglia [data-q]::before{content:attr(data-q);display:block;font-size:14px;margin-bottom:4px}}
</style></head><body>
<header class="band"><div class="in"><h1>Mappa degli avvenimenti</h1>
<p>Le ${dati.length} scelte della carriera: quando arrivano e cosa ne viene. Le frequenze vengono da ${persone} persone giocate dal computer, tre carriere ciascuna, con risposte a caso. Molte probabilità sono ancora ipotesi.</p>
<div class="riga" id="filtri" role="group" aria-label="Quali avvenimenti"></div>
<div class="griglia" id="griglia"></div></div></header>
<main><section class="band terra" id="dettaglio" aria-live="polite"><div class="in" id="scheda"></div></section>
<section class="band"><div class="in"><h2>Racconta una carriera</h2><p>Lo stesso programma, qui nella pagina: tre carriere di fila, col curriculum che passa. Le regate sono sorteggiate.</p>
<div class="riga"><label>Chi gioca <select id="tipo"><option>scarso</option><option selected>medio</option><option>forte</option></select></label><label>Risponde <select id="modo"><option value="caso">a caso</option><option value="si">sempre sì</option><option value="no">sempre no</option></select></label><button id="altra">Un'altra carriera</button><span id="num"></span></div>
<div id="storia"></div></div></section></main>
<script>/* l'elenco e lo strumento, copiati tali e quali da js/avvenimenti.js e carriere.js */
${leggi('../../js/avvenimenti.js')}
const CAR = (function(module, require, process){ ${leggi('carriere.js')}
return module.exports; })({ exports: {} }, () => AVV, { argv: [] });
Object.assign(CAR.CFG, ${JSON.stringify(RIMEDI)});
</script>
<script>{
const D = ${chiudi(JSON.stringify(dati))};
const $ = i => document.getElementById(i), esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';'), BAR = ['Deriva', 'Fiocco', 'Gennaker'], MOM = { t: 'Prima di una tappa', f: 'Fra le due regate', c: 'Finite le tappe', i: 'Fine stagione, inverno' }, STATI = { tutti: 'Tutti', gioco: 'Nel gioco', decisa: 'Decisi', idea: 'Idee' }, STATO = { gioco: 'Nel gioco (versione di prova)', decisa: 'Deciso, da costruire', idea: 'Idea, da decidere' };
let filtro = 'tutti', scelto = 'nuovo', seme = 7;
function griglia(){ $('filtri').innerHTML = Object.keys(STATI).map(s => '<button data-f="' + s + '" aria-pressed="' + (s === filtro) + '">' + STATI[s] + ' ' + D.filter(d => s === 'tutti' || d.stato === s).length + '</button>').join('');
  $('griglia').innerHTML = '<div class="cap testa"></div>' + Object.values(MOM).map(m => '<div class="cap testa">' + m + '</div>').join('') + BAR.map((n, k) => '<div class="cap">' + n + '</div>' + Object.keys(MOM).map(m => { const L = D.filter(d => d.k.includes(k) && d.m === m && (filtro === 'tutti' || d.stato === filtro)); return '<div data-q="' + MOM[m] + '" class="' + (L.length ? '' : 'vuoto') + '">' + L.map(d => '<button class="ev ' + d.stato + '" data-e="' + d.id + '" aria-pressed="' + (d.id === scelto) + '">' + esc(d.t) + '</button>').join('') + '</div>'; }).join('')).join(''); }
const alt = x => '<div class="alt' + (x.b < 0 ? ' male' : '') + '"><b>' + x.n + ' su 100</b> ' + esc(x.t) + '<div class="barra"><i style="width:' + x.n + '%"></i></div><small>' + [x.q, x.fa, x.se].filter(Boolean).map(esc).join(' · ') + '</small>' + x.poi.map(alt).join('') + '</div>';
function scheda(){ const d = D.find(x => x.id === scelto); $('scheda').innerHTML = '<h2>' + esc(d.t) + '</h2><p>' + esc(STATO[d.stato]) + (d.nota ? ', ' + esc(d.nota) : '') + '. ' + d.k.map(k => BAR[k]).join(', ') + ', ' + MOM[d.m].toLowerCase() + '; ' + esc(d.quante) + '. La incontrano ' + d.vede + ' persone su 100 in tre carriere.</p><p><b>Nasce se:</b> ' + esc(d.nasce) + '.' + (d.prova ? ' <b>Si gioca:</b> ' + esc(d.prova) + '.' : '') + '</p><div class="rami">' + d.rami.map(r => '<div class="ramo"><h3>' + r.titolo + '</h3>' + (r.f ? '<p>Subito: ' + esc(r.f) + '.</p>' : '') + (r.tiri.length ? r.tiri.map(T => '<div class="tiro">' + T.map(alt).join('') + '</div>').join('') : '<p>Nessun seguito.</p>') + '</div>').join('') + '</div>'; }
function storia(){ const st = {}; for (const e of CAR.persona(seme, $('tipo').value, $('modo').value).log) { const k = 'Carriera ' + (e.c + 1) + ', stagione ' + (e.y + 1), q = e.tappa === 9 ? 'Inverno. ' : e.tappa === 8 ? 'Finite le tappe. ' : e.tappa === undefined ? '' : 'Tappa ' + (e.tappa + 1) + '. ', L = st[k] = st[k] || []; const T = id => AVV.SCHEDE[id].t;
    if (e.tipo === 'prop') L.push('<li>' + q + esc(T(e.id)) + (e.chi ? ' (' + esc(e.chi) + ')' : '') + ': ' + (e.si ? 'sì' : 'no') + '</li>'); else if (e.tipo === 'seguito') L.push('<li class="eff">' + q + esc(e.testo) + (e.dopo ? ' <small>(' + esc(T(e.da.id)) + ', ' + (e.dopo === 1 ? 'la stagione prima' : e.dopo + ' stagioni prima') + ')</small>' : '') + '</li>'); else if (e.tipo === 'stagione') L.push('<li class="fine">' + BAR[e.k] + ': ' + e.pos + '° su 24' + (e.fin ? ', ' + e.fin + '° in finale' : '') + '</li>'); }
  $('num').textContent = 'numero ' + seme; $('storia').innerHTML = Object.keys(st).map(k => '<div><h3>' + k + '</h3><ol>' + st[k].join('') + '</ol></div>').join(''); }
$('filtri').onclick = e => { const b = e.target.closest('[data-f]'); if (b) { filtro = b.dataset.f; griglia(); } };
$('griglia').onclick = e => { const b = e.target.closest('[data-e]'); if (b) { scelto = b.dataset.e; griglia(); scheda(); $('dettaglio').scrollIntoView({ block: 'nearest' }); } };
$('altra').onclick = () => { seme++; storia(); }; $('tipo').onchange = $('modo').onchange = storia;
griglia(); scheda(); storia();
}</script></body></html>
`;
fs.writeFileSync(path.join(__dirname, 'mappa.html'), html); console.log(`mappa.html: ${dati.length} avvenimenti, ${frecce} seguiti (nell'elenco ${attese}), ${persone} persone, ${Math.round(html.length / 1024)} KB`);
