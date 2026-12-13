// Controllo E1 (passo E, scritto prima): freno di Delft dalla somma delle 30 componenti contro l'integrale sullo spettro JONSWAP intero (0,3-8 volte il picco).
const src = require("fs").readFileSync(require("path").join(__dirname, process.env.MOTORE88 || "motore88e.js"), "utf8");
const { onde88crea, delftRAO } = new Function(src + "\nreturn { onde88crea, delftRAO };")();
const g = 9.81, L = 3.381, rho = 1025, KN = 1.943844; let ok = true;
for (const [kn, v] of [[10, 3.505 / Math.cos(41 * Math.PI / 180)], [15, 3.696 / Math.cos(44 * Math.PI / 180)]]) {
  const fn = v / KN / Math.sqrt(g * L), inc = 135;
  for (const seme of [1, 2, 3]) {
    const W = onde88crea(kn / KN, 180, 5000, seme);
    const somma = W.comps.reduce((p, c) => p + delftRAO(2 * Math.PI / c.k / L, inc, fn) * rho * g * L * c.a * c.a, 0);
    const wp = 2 * Math.PI / W.Tp, S = w => { const sg = w <= wp ? 0.07 : 0.09; return Math.pow(w, -5) * Math.exp(-1.25 * Math.pow(wp / w, 4)) * Math.pow(3.3, Math.exp(-Math.pow(w - wp, 2) / (2 * sg * sg * wp * wp))); };
    let m0 = 0, I = 0; const n = 20000, a = 0.3 * wp, b = 8 * wp, dw = (b - a) / n;
    for (let i = 0; i < n; i++) { const w = a + (i + 0.5) * dw; m0 += S(w) * dw; }
    const k = W.Hs * W.Hs / 16 / m0;
    for (let i = 0; i < n; i++) { const w = a + (i + 0.5) * dw; I += 2 * delftRAO(2 * Math.PI * g / w / w / L, inc, fn) * rho * g * L * S(w) * k * dw; }
    const r = somma / I - 1; if (Math.abs(r) > 0.15) ok = false;
    console.log(`${kn} nodi seme ${seme}: Hs ${W.Hs.toFixed(3)}, Fn ${fn.toFixed(2)}, somma ${somma.toFixed(1)} N, spettro ${I.toFixed(1)} N (${(r * 100).toFixed(1)}%)`);
  }
}
console.log(`${ok ? "ok     " : "NO     "} E1 entro ±15%`);
