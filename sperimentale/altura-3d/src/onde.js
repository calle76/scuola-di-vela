// Le onde: la stessa formula per l'acqua che si vede (scheda video) e per la barca che ci galleggia sopra (processore).
// Spettro di Pierson-Moskowitz (mare formato), diviso in fasce di pari energia; semi fissi, quindi il mare e' sempre lo stesso.
export const G = 9.81;
export const N_ONDE = 16;

export function caso(seme) {
  let a = seme >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/* Il vento soffia verso +x. Altezza significativa e periodo di picco: relazioni di Pierson-Moskowitz (Hs = 0,21 U2/g; wp = 0,877 g/U). */
export function creaOnde(nodi, seme = 220) {
  const U = nodi * 0.5144;
  const hs = 0.21 * U * U / G;
  const wp = 0.877 * G / U;
  const r = caso(seme);
  const amp = Math.sqrt(2 * (hs / 4) ** 2 / N_ONDE);
  const onde = [];
  for (let i = 0; i < N_ONDE; i++) {
    const u = (i + 0.25 + 0.5 * r()) / N_ONDE;
    const w = wp * Math.pow(1.25 / -Math.log(u), 0.25);
    const k = w * w / G;
    /* apertura: le onde lunghe seguono il vento, le corte si sparpagliano (ipotesi nostra) */
    const apertura = 0.6 + 0.7 * (i / N_ONDE);
    const segno = i % 2 ? 1 : -1;
    const dir = segno * apertura * (0.1 + 0.9 * r());
    onde.push({ a: amp, k, w, kx: k * Math.cos(dir), kz: k * Math.sin(dir), dx: Math.cos(dir), dz: Math.sin(dir), f: r() * Math.PI * 2, L: 2 * Math.PI / k });
  }
  return { onde, hs, wp, U };
}

/* fase di ogni onda nell'origine mobile (ox, oz) al tempo t, ridotta a un giro: cosi' lontano dalla partenza non si perde precisione */
export function fasi(mare, ox, oz, t, out) {
  const T = Math.PI * 2;
  for (let i = 0; i < N_ONDE; i++) {
    const o = mare.onde[i];
    out[i] = (((o.kx * ox + o.kz * oz - o.w * t + o.f) % T) + T) % T;
  }
  return out;
}

/* altezza dell'acqua nel punto (x, z): l'onda di Gerstner sposta anche di lato, quindi si cerca il punto di partenza con 4 passi */
export function altezza(mare, F, x, z) {
  let x0 = x, z0 = z;
  for (let p = 0; p < 4; p++) {
    let sx = 0, sz = 0;
    for (let i = 0; i < N_ONDE; i++) {
      const o = mare.onde[i], s = o.a * Math.sin(o.kx * x0 + o.kz * z0 + F[i]);
      sx += o.dx * s; sz += o.dz * s;
    }
    x0 = x + sx; z0 = z + sz;
  }
  let h = 0;
  for (let i = 0; i < N_ONDE; i++) {
    const o = mare.onde[i];
    h += o.a * Math.cos(o.kx * x0 + o.kz * z0 + F[i]);
  }
  return h;
}

/* soglia di schiuma: il valore di compressione dell'acqua sotto cui sta la frazione voluta di mare */
export function sogliaSchiuma(mare, frazione) {
  const r = caso(7), v = [];
  for (let n = 0; n < 6000; n++) {
    let xx = 1, zz = 1, xz = 0;
    for (const o of mare.onde) {
      const c = o.a * o.k * Math.cos(r() * Math.PI * 2);
      xx -= o.dx * o.dx * c; zz -= o.dz * o.dz * c; xz -= o.dx * o.dz * c;
    }
    v.push(xx * zz - xz * xz);
  }
  v.sort((a, b) => a - b);
  return v[Math.floor(frazione * v.length)];
}
