// Controllo del prototipo di carta (PROPOSTA-CARTA.md, P1-P4). Uso: node controllo_carta.js [primo_seme] [ultimo_seme]
'use strict';
const fs = require('fs');
const path = require('path');
const Module = require('module');
const corto = require('./corto.js');
const carta = require('./carta.js');

const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const semi = Array.from({ length: ultimo - primo + 1 }, (_, i) => primo + i);
const cfg = carta.CFG;
const { TIPI, PROFILI } = carta;
let tutto = true;
const esito = (nome, passa, nota) => { tutto = tutto && passa; console.log(`${nome.padEnd(4)} ${passa ? 'PASSA' : 'NO   '} ${nota}`); };

// ---- P1: carriere identiche a corto.js ----
function confronta(mod) {
  let n = 0, uguali = 0;
  for (const s of semi) for (const t of TIPI) for (const p of PROFILI) {
    n++;
    if (JSON.stringify(corto.simula(s, t, p, cfg)) === JSON.stringify(mod.gioca(s, t, p, cfg))) uguali++;
  }
  return { n, uguali };
}
const p1 = confronta(carta);
/* controprova: un mutante di carta.js (peso delle regate singole 0,15 → 0,16) deve dare carriere diverse */
const src = fs.readFileSync(path.join(__dirname, 'carta.js'), 'utf8');
const cambio = '100 - 70 * (posRep - 1) / RIVALI_SINGOLA, 0.15)';
if (!src.includes(cambio)) { console.log('controprova: riga del mutante non trovata'); process.exit(2); }
const m = new Module(path.join(__dirname, 'carta-mutante.js'));
m.paths = module.paths;
m._compile(src.replace(cambio, '100 - 70 * (posRep - 1) / RIVALI_SINGOLA, 0.16)'), m.id);
const p1m = confronta(m.exports);
esito('P1', p1.n > 0 && p1.uguali === p1.n && p1m.uguali < p1m.n,
  `carriere uguali a corto.js ${p1.uguali}/${p1.n}; controprova (mutante) uguali ${p1m.uguali}/${p1m.n}, deve essere meno di ${p1m.n}`);

// ---- P2, P3, P4: si gioca con le regole dei profili e si guarda ogni fermata ----
const TIPI_CAUSA = {
  circolo: /circolo ti iscrive/, barca: /è tua: ti richiamano/, squadra: /Una squadra .* ti cerca/, sponsor: /Uno sponsor ti offre/,
  notato: /hai vinto il titolo .* l'anno scorso|sei fra i più conosciuti/, fortuna: /^Fortuna:/,
  porta: /^Porta:/, albo: /^Albo:/, richiesta: /^Richiesta:/, consiglio: /^Consiglio del Coach:/, salvato: /questa stagione non conta per il posto/, sostituzione: /si ritira a metà stagione/, campione: /Un campione ti vuole a bordo/, coach: /È ora di provare/, assente: /non c'è per la/, ritmo: /Il Coach te la consiglia/, cTrofeo: /non hai ancora vinto un trofeo/, cOsa: /è il momento di osare/, cGrazie: /se vuoi tenerti la squadra/, cMollate: /le squadre se lo ricordano/, dopoCampione: /hai corso col campione/, lasciata: /Lasci a metà la stagione/, aperta: /ti avevano promesso il posto/, portaAperta: /La porta è aperta/, vinto: /Trofeo vinto/,
  sfortuna: /^Sfortuna:/, mollata: /hai mollato la tua barca/, persa: /perdi la barca/, mondo: /^Il mondo:/,
};
const contaCause = Object.fromEntries(Object.keys(TIPI_CAUSA).map((k) => [k, 0]));
let causeLette = 0, causeVuote = 0;
const guarda = (testo) => {
  causeLette++;
  if (!testo || /undefined|NaN|null/.test(testo)) { causeVuote++; return; }
  for (const [k, re] of Object.entries(TIPI_CAUSA)) if (re.test(testo)) contaCause[k]++;
};
const clic = [];
const scelteVere = { bravo: [0, 0], medio: [0, 0], scarso: [0, 0] };
for (const s of semi) for (const t of TIPI) for (const p of PROFILI) {
  const g = carta.carriera(s, t, cfg, p);
  const scegli = carta.sceltaProfilo(s, t, p);
  let r = g.next(), c = 0, vera = false, R = null;
  while (!r.done) {
    const d = r.value;
    c++;
    if (d.cosa === 'stagione') {
      if (d.cause.length !== d.off.length) causeVuote++;
      d.cause.forEach(guarda);
      vera = d.off.length >= 2;
    }
    if (d.cosa === 'sostituzione') { guarda(d.causa); vera = true; }
    if (d.cosa === 'assente') { guarda(d.causa); vera = true; }
    if (d.cosa === 'singola') {
      if (d.cause.length !== d.qui.length) causeVuote++;
      d.cause.forEach(guarda);
      if (d.scontro) vera = true;
    }
    if (d.cosa === 'fineanno') {
      R = d.R;
      if (p === 'caso') clic.push(c);
      c = 0;
      scelteVere[t][1]++; if (vera) scelteVere[t][0]++;
    }
    r = g.next(scegli(d));
  }
  R.diario.forEach((x) => guarda(x.testo));
}
const mancanti = Object.entries(contaCause).filter(([, v]) => v === 0).map(([k]) => k);
esito('P2', causeLette > 0 && causeVuote === 0 && mancanti.length === 0,
  `testi letti ${causeLette}, vuoti o rotti ${causeVuote}; per tipo ${JSON.stringify(contaCause)}${mancanti.length ? '; MAI VISTI: ' + mancanti.join(', ') : ''}`);
const q = (a, f) => [...a].sort((x, y) => x - y)[Math.min(a.length - 1, Math.floor(f * a.length))];
esito('P3', clic.length > 0 && q(clic, 0.5) <= 4 && q(clic, 0.9) <= 7,
  `clic per anno (profilo caso, ${clic.length} anni): mediana ${q(clic, 0.5)}, 90° percentile ${q(clic, 0.9)}, massimo ${Math.max(...clic)}`);
const pv = (t) => scelteVere[t][0] / scelteVere[t][1];
esito('P4', scelteVere.bravo[1] > 0 && pv('bravo') >= 0.5 && pv('medio') >= 0.3,
  `anni con una scelta vera: bravo ${(100 * pv('bravo')).toFixed(1)}%, medio ${(100 * pv('medio')).toFixed(1)}%, scarso ${(100 * pv('scarso')).toFixed(1)}% (informazione) su ${scelteVere.bravo[1]} anni per tipo`);
console.log(tutto ? 'TUTTO PASSA' : 'QUALCOSA NON PASSA');
process.exit(tutto ? 0 : 1);
