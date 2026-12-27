// Controlli veloci senza browser: conteggio dei fotogrammi, verdetto, onde. Uso: node prova_conti.mjs
import { conta, verdetto } from './src/misura.js';
import { creaOnde, fasi, altezza, N_ONDE } from './src/onde.js';
let rossi = 0; const ok = (n, c, d = '') => { console.log(c ? 'ok   ' : 'ROSSO', n, d); if (!c) rossi++; };
const serie = (ms, extra = {}) => { const t = [0]; let i = 0; while (t[t.length - 1] < 60000) t.push(t[t.length - 1] + (extra[i++] ?? ms)); return conta(t, 0); };
const tre = g => [g, g, g], es = (g, q = 'media', a = 2, n = false) => verdetto(tre(g), a, q, n).esito;
ok('60 al secondo: liscio', es(serie(16.67)) === 'LISCIO'); ok('30 al secondo: non liscio', es(serie(33.3)) === 'GIOCABILE, NON LISCIO');
ok('20 al secondo: non passato', es(serie(50)) === 'NON PASSATO'); ok('un blocco da 150 ms a meta: non liscio', es(serie(16.67, { 1000: 150 })) !== 'LISCIO');
ok('lo stesso blocco nei primi 5 s: ammesso', es(serie(16.67, { 10: 150 })) === 'LISCIO'); ok('qualita bassa: non liscio', es(serie(16.67), 'bassa') !== 'LISCIO');
ok('avvio 12 s: non liscio', es(serie(16.67), 'media', 12) !== 'LISCIO'); ok('pagina nascosta: non valida', es(serie(16.67), 'media', 2, true).startsWith('NON VALIDA'));
ok('nessun giro: mai liscio', verdetto([], 2, 'media', false).esito === 'NON PASSATO');
const m = creaOnde(12), F = new Float64Array(N_ONDE); let s = 0, s2 = 0, n = 0, peggio = 0;
for (let i = 0; i < 20000; i++) { const x = (i * 7.31) % 900, z = (i * 13.7) % 1100; fasi(m, 0, 0, i * 0.05, F); const h = altezza(m, F, x, z); s += h; s2 += h * h; n++; }
const hs = 4 * Math.sqrt(s2 / n - (s / n) ** 2); ok('altezza significativa vicina a quella voluta (10%)', Math.abs(hs / m.hs - 1) < 0.1, `${hs.toFixed(3)} m, voluta ${m.hs.toFixed(3)}, ${n} punti`);
const A = new Float64Array(N_ONDE); for (let i = 0; i < 500; i++) { const x = i * 1.3, z = i * 0.7; fasi(m, 0, 0, 50, F); fasi(m, 4000, -3000, 50, A); peggio = Math.max(peggio, Math.abs(altezza(m, F, x, z) - altezza(m, A, x - 4000, z + 3000))); }
ok('origine mobile: stesso mare', peggio < 1e-6, peggio.toExponential(1));
process.exit(rossi ? 1 : 0);
