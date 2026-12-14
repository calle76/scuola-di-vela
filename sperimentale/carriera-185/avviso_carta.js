// A1 di PROPOSTA-SINGOLE.md (decisioni del 14 dic): l'avviso «la promessa potrebbe non valere» c'è se e solo se, a fine anno, l'affidabilità è sotto la soglia.
// Si guardano le porte e le fortune scelte (profilo «caso», 3 talenti); le mollate venute dopo l'invito nello stesso anno si contano a parte. Uso: node avviso_carta.js primo ultimo
'use strict';
const carta = require('./carta.js');
const primo = +(process.argv[2] || 1), ultimo = +(process.argv[3] || 200);
const cfg = carta.CFG;
let conAvviso = 0, senza = 0, mancante = 0, troppo = 0, dopo = 0;
for (let seme = primo; seme <= ultimo; seme++) for (const t of carta.TIPI) {
  const g = carta.carriera(seme, t, cfg, 'caso');
  const scegli = carta.sceltaProfilo(seme, t, 'caso');
  const attese = []; /* {anno, avviso, mollatePrima} */
  let r = g.next();
  while (!r.done) {
    const d = r.value;
    const risposta = scegli(d);
    if (d.cosa === 'singola' && risposta && (risposta.tipo === 'porta' || risposta.tipo === 'fortuna')) {
      const i = d.qui.indexOf(risposta);
      const prima = d.diario.filter((x) => x.anno === d.anno && /hai mollato la tua barca|Lasci a metà la stagione/.test(x.testo) /* 14 dic: anche lasciare a metà per una sostituzione è una mollata */).length;
      attese.push({ anno: d.anno, avviso: /\*\*Attenzione:\*\*/.test(d.cause[i]), prima });
    }
    if (d.cosa === 'fineanno') {
      const fin = d.diario.filter((x) => x.anno === d.anno && /hai mollato la tua barca|Lasci a metà la stagione/.test(x.testo) /* 14 dic: anche lasciare a metà per una sostituzione è una mollata */).length;
      for (const a of attese.filter((x) => x.anno === d.anno)) {
        const incerta = d.numeri.affid < cfg.soglia_affid;
        if (a.avviso) conAvviso++; else senza++;
        if (incerta && !a.avviso) { if (fin > a.prima + (0)) dopo++; else mancante++; }
        if (!incerta && a.avviso) troppo++;
      }
    }
    r = g.next(risposta);
  }
}
const passa = mancante === 0 && troppo === 0 && conAvviso > 0 && senza > 0;
console.log(`A1  ${passa ? 'PASSA' : 'NO   '} porte e fortune scelte: con avviso ${conAvviso}, senza ${senza}; avviso mancante ${mancante}, di troppo ${troppo}; informazione: mancante perché la mollata è venuta dopo l'invito ${dopo}`);
