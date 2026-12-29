'use strict';
/* Finche' il gioco non legge l'elenco (passo 2): le probabilita' delle schede sono ancora quelle del gioco? Uso: node controllo.js [cartella del gioco] */
const fs = require('fs'), path = require('path'), { SCHEDE: S } = require('./avvenimenti.js'), G = process.argv[2] || path.join(__dirname, '../..');
const src = ['tappa', 'nuovo'].map(f => fs.readFileSync(path.join(G, 'js', f + '.js'), 'utf8')).join('\n');
const v = n => { const m = src.match(new RegExp('\\b' + n + ' = ([0-9.]+)')); if (!m) throw new Error('nel gioco non trovo piu\' ' + n); return +m[1]; };
const N = S.nuovo, F = S.sfida, sa = (k) => F[k][1][0], no = N.siOk[0];
const L = [
  ['nuovo, ti ha seguito: va forte nel tuo circolo', no[0].p, v('NUO_OK') * (1 - v('NUO_MOLO_SI'))], ['nuovo, ti ha seguito: lo prende il Molo', no[1].p, v('NUO_OK') * v('NUO_MOLO_SI')],
  ['nuovo, ti ha perso', N.siKo[0][0].p, v('NUO_MOLO')], ['nuovo, no', N.no[0][0].p, v('NUO_MOLO')],
  ['sfida vinta: il circolo lo sa', sa('siOk').p, v('TP_SA') + v('TP_SA_VINTA')], ['sfida persa: il circolo lo sa', sa('siKo').p, v('TP_SA')],
  ['sfida, manda un altro', sa('siOk').poi[0][0].p[0], v('TP_ALTRO')], ['sfida, manda un altro, fra i primi 10', sa('siOk').poi[0][0].p[0] + sa('siOk').poi[0][0].p[2], v('TP_ALTRO_DIECI')],
  ['sfida vinta: offerta', F.siOk[0][0].p[0], v('TP_OFF')], ['sfida vinta: offerta, fra i primi 10', F.siOk[0][0].p[2], v('TP_OFF_DIECI')], ['sfida persa: offerta', F.siKo[0][0].p, v('TP_OFF_PERSA')], ['sfida vinta: offerta, vittoria netta', F.siOk[0][0].p[4], v('TP_OFF_NETTA')],
  ['campo, media fra le medaglie', S.campo.si[0][0].p, src.match(/TP_LATO_OK = \[([^\]]+)\]/)[1].split(',').reduce((a, b) => a + +b, 0) / 4],
];
let male = 0; for (const [t, a, b] of L) { const ok = Math.abs(a - b) < 0.001; if (!ok) male++; console.log(`${ok ? 'OK  ' : 'DIVERSO'} ${t}: elenco ${(+a).toFixed(2)}, gioco ${b.toFixed(2)}`); }
console.log(`${L.length} confronti, diversi ${male}`); process.exit(male ? 1 : 0);
