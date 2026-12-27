// Il tasto «Misura»: tre giri uguali da 60 secondi, poi un testo da copiare. Le soglie sono quelle di PROPOSTA.md, scritte prima di misurare.
export const DURATA = 60, GIRI = 3;

export function conta(tempi, inizio) {
  const d = [], tardi = [];
  for (let i = 1; i < tempi.length; i++) { const x = tempi[i] - tempi[i - 1]; d.push(x); if (tempi[i] - inizio > 5000) tardi.push(x); }
  const o = [...d].sort((a, b) => a - b), q = p => o.length ? o[Math.min(o.length - 1, Math.floor(p * o.length))] : NaN;
  return { n: d.length, mediana: q(0.5), p95: q(0.95), p99: q(0.99), max: q(1), oltre100: tardi.filter(x => x > 100).length, durata: (tempi[tempi.length - 1] - inizio) / 1000 };
}

export function verdetto(giri, avvio, qualita, nascosta) {
  const tutti = f => giri.length === GIRI && giri.every(f);
  const v = [
    ['L1 mediana ≤ 17,5 ms', tutti(g => g.mediana <= 17.5)], ['L2 95 su 100 ≤ 25 ms', tutti(g => g.p95 <= 25)],
    ['L3 nessuno oltre 100 ms dopo 5 s', tutti(g => g.oltre100 === 0)], ['L4 almeno 1800 fotogrammi', tutti(g => g.n >= 1800)],
    ['L5 qualità almeno media', qualita !== 'bassa'], ['L6 avvio ≤ 10 s', avvio <= 10],
  ];
  const passa = !nascosta && v.every(x => x[1]);
  const quasi = !nascosta && tutti(g => g.mediana <= 33.4 && g.p95 <= 50 && g.n >= 1500);
  return { v, esito: nascosta ? 'NON VALIDA: la pagina è stata coperta o messa in secondo piano, rifare' : passa ? 'LISCIO' : quasi ? 'GIOCABILE, NON LISCIO' : 'NON PASSATO' };
}
