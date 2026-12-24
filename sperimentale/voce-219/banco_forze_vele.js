// Voce 219 §12, passo 1: le forze delle vele senza barca, tutte le regolazioni, contro le fonti. Motore vero, barca ferma e dritta (un passo di durata zero). Uso: node banco_forze_vele.js [variante]
const { carica } = require("./vele_motore.js"), R = Math.PI / 180, RHO = 1.225;
// F124, barca dritta, media dei tre vang: [apparente, spinta a 60 70 80 90, lato sottovento (segno cambiato) a 60 70 80 90]
const F124 = { 150: [[1.221, 1.333, 1.384, 1.381], [.610, .371, .143, -.101]], 160: [[1.263, 1.374, 1.411, 1.429], [.617, .401, .144, -.084]], 170: [[1.274, 1.353, 1.409, 1.428], [.635, .392, .152, -.094]], 180: [[1.285, 1.366, 1.413, 1.412], [.607, .384, .162, -.084]] };
const F214 = [[.65, .97], [.70, .96], [.79, .92], [.945, .82], [1.10, .67], [1.17, .47], [1.20, .37], [1.23, .27], [1.24, .16], [1.26, 0]]; // fig. 9: resistenza, portanza
const F212 = { G: [20, 30, 40, 50, 60, 70, 80, 90, 100], X: [.19, .405, .625, .85, 1.055, 1.24, 1.32, 1.32, 1.27], Y: [1.25, 1.47, 1.51, 1.49, 1.425, 1.28, 1.05, .8, .62] };
function banco(variante = "gioco"){
  const M = carica(variante), B0 = M.BOAT.minBoom, B1 = M.BOAT.maxBoom, f = M.FIOCCO, esiti = [], righe = {};
  const forza = (A, boma, fio, jib = 0, farf = false) => { const S = { x: 0, y: 0, h: -A, u: 0, vl: 0, r: 0, heel: 0, fiocco: fio, farfalla: farf };
    const i = M.passoBarca(S, { sheet: (Math.min(boma, B1) - B0) / (B1 - B0), jib: (jib - f.jMin) / (f.jMax - f.jMin), tiller: 0 }, { twd: 0, tws: 10 }, 0), q = .5 * RHO * 100 * (fio ? 12.7 : 7.06);
    return { x: i.drive / q, y: i.side / q, b: S.boom, al: A - S.boom }; };
  const ld = (A, F) => [F.x * Math.sin(A * R) + F.y * Math.cos(A * R), -F.x * Math.cos(A * R) + F.y * Math.sin(A * R)];
  const esito = (id, ok, n, testo) => esiti.push({ id, ok: n > 0 && ok, n, testo });
  const scarto = (F, b) => { let d = Math.atan2(F.y, F.x) / R - (90 - b); return ((d + 180) % 360 + 360) % 360 - 180; };
  // F1
  let c = []; for (let A = 40; A <= 180; A += 5) for (let b = B0; b <= B1; b += 2){ const F = forza(A, b); if (F.al >= 40 && F.al <= 90) c.push([Math.abs(scarto(F, F.b)), A, Math.round(F.b), F.al]); }
  c.sort((a, b) => b[0] - a[0]); esito("F1", c[0][0] <= 10, c.length, `scarto massimo ${c[0][0].toFixed(1)}° (apparente ${c[0][1]}°, boma ${c[0][2]}°); oltre 10° ${c.filter(x => x[0] > 10).length} casi su ${c.length}`);
  righe.F1 = [40, 50, 60, 70, 80, 90].map(al => { const v = c.filter(x => Math.abs(x[3] - al) < 1.5).map(x => x[0]); return `${al}°: ${(v.reduce((a, b) => a + b, 0) / v.length).toFixed(1)}`; }).join("  ");
  // F2, F3
  let px = 0, py = 0, pr = 0, n = 0; righe.F2 = [];
  for (const A in F124){ const G = [60, 70, 80].map(b => forza(+A, b)), [X, Y] = F124[A];
    G.forEach((g, i) => { n++; px = Math.max(px, Math.abs(g.x / X[i] - 1)); py = Math.max(py, Math.abs(g.y - Y[i])); if (i < 2) pr = Math.max(pr, Math.abs(g.x / G[2].x - X[i] / X[2]));
      righe.F2.push(`${A}° boma ${60 + 10 * i}: spinta ${g.x.toFixed(2)} (misura ${X[i].toFixed(2)}), lato ${g.y.toFixed(2)} (${Y[i].toFixed(2)}), spinta su quella a 80° ${(100 * g.x / G[2].x).toFixed(0)}% (${(100 * X[i] / X[2]).toFixed(0)}%)`); }); }
  esito("F2", px <= .10 && py <= .15, n, `spinta: scarto massimo ${(100 * px).toFixed(0)}%; lato: ${py.toFixed(2)}`); esito("F3", pr <= .05, n, `scarto massimo ${(100 * pr).toFixed(0)} punti`);
  // F4: curva portanza-resistenza a 100 e 170 apparenti
  const cur = []; for (let al = 30; al <= 91; al += .5){ const F = al <= 85 ? forza(100, 100 - al) : forza(170, 170 - al), [L, D] = ld(al <= 85 ? 100 : 170, F); cur.push([D, L, al, Math.hypot(L, D)]); }
  const n90 = cur.find(x => x[2] === 90)[3], sc = k => F214.map(([D, L]) => { const p = cur.find((x, i) => i && x[0] / k >= D); return p ? Math.abs(p[1] / k - L) : null; }).filter(x => x !== null), s1 = sc(1), s2 = sc(n90 / 1.26);
  esito("F4", s1.length >= 8 && Math.max(...s1) <= .15, s1.length, `scarto massimo ${Math.max(...s1).toFixed(2)}`);
  /* AGGIUNTO DOPO la prima misura: F214 divide per la sua tela, non per 7,06 m2, e la forza a 90 gradi e' piu' bassa del 12% di F124: F4 com'era scritto non lo passa nemmeno la vela misurata. Qui si confronta la forma, a pari forza a 90 gradi */
  esito("F4b", s2.length >= 6 && Math.max(...s2) <= .15, s2.length, `a pari forza a 90°: scarto massimo ${Math.max(...s2).toFixed(2)}`);
  righe.F4 = [40, 50, 60, 70, 80, 90].map(al => { const x = cur.find(z => z[2] === al); return `${al}°: portanza ${x[1].toFixed(2)} resistenza ${x[0].toFixed(2)}`; }).join("; ");
  // F5
  let a = -9, m = 0, aA = 0; for (let A = 5; A <= 87; A++){ m++; const x = forza(A, 85).x; if (x > a){ a = x; aA = A; } } /* oltre 87 gradi il boma arriva al fermo: la vela non sbatte piu' e la seconda meta' di F5 non ha casi (revisore) */
  esito("F5", a <= .02, m, `spinta massima col boma libero ${a.toFixed(3)} a ${aA}°; oltre 90°: NESSUN CASO, non misurato`);
  // F6 F7 F8 e J4
  const giro = (nome, F, lib, A0 = 20) => { let salto = [0], ris = [0], k = 0; const ott = {};
    for (let A = A0; A <= 180; A++){ const T = []; for (let x = lib[0]; x <= Math.min(lib[1], A - 2); x++) T.push(F(A, x)); if (T.length < 3) continue;
      T.forEach((t, i) => { k++; if (i){ const d = Math.hypot(t.x - T[i - 1].x, t.y - T[i - 1].y); if (d > salto[0]) salto = [d, A, lib[0] + i]; } if (A > A0 && lib[0] + i <= A - 3){ const p = F(A - 1, lib[0] + i), d = Math.hypot(t.x - p.x, t.y - p.y); if (d > salto[0]) salto = [d, A, lib[0] + i]; } });
      const im = T.reduce((q, t, i) => t.x > T[q].x ? i : q, 0); ott[A] = lib[0] + im; let mn = T[im].x; for (let i = im + 1; i < T.length; i++){ if (T[i].x - mn > ris[0]) ris = [T[i].x - mn, A, lib[0] + i]; mn = Math.min(mn, T[i].x); } mn = T[im].x; for (let i = im - 1; i >= 0; i--){ if (T[i].x - mn > ris[0]) ris = [T[i].x - mn, A, lib[0] + i]; mn = Math.min(mn, T[i].x); } }
    return { salto, ris, k, ott }; };
  const g = giro("randa", (A, x) => forza(A, x), [B0, B1]), dove = v => v[1] ? ` (apparente ${v[1]}°, vela a ${v[2]}°)` : "";
  esito("F6", g.salto[0] <= .15, g.k, `salto massimo ${g.salto[0].toFixed(3)} in 1°${dove(g.salto)}`); esito("F7", g.ris[0] <= .03, g.k, `risalita massima ${g.ris[0].toFixed(3)}${dove(g.ris)}`);
  /* AGGIUNTI DOPO: F6b senza la zona dell'angolo morto (sotto 30 gradi), dove la vela si spegne apposta in 7 gradi (taratura 1.3.61); F7b con la soglia della vela misurata, che ha due gobbe vere attorno a 108 gradi */
  const g2 = giro("randa", (A, x) => forza(A, x), [B0, B1], 30); esito("F6b", g2.salto[0] <= .15, g2.k, `da 30° in su: ${g2.salto[0].toFixed(3)}${dove(g2.salto)}`); esito("F7b", g.ris[0] <= .10, g.k, `risalita entro 0,10`);
  const mez = []; for (let A = 105; A <= 145; A += 5) mez.push(g.ott[A]); esito("F8b", mez.every(x => x >= 55), mez.length, `AGGIUNTO, buco delle mie attese: boma migliore 105-145°: ${mez.join(" ")}`);
  const bol = [], pop = []; for (let A = 40; A <= 100; A += 5) bol.push(A - g.ott[A]); for (let A = 150; A <= 180; A += 5) pop.push(g.ott[A]);
  esito("F8", bol.every(x => x >= 15 && x <= 30) && pop.every(x => x >= 80), bol.length + pop.length, `incidenza migliore 40-100°: da ${Math.min(...bol)} a ${Math.max(...bol)}°; boma migliore 150-180°: da ${Math.min(...pop)} a ${Math.max(...pop)}°`); righe.F8 = [40, 60, 80, 100, 110, 120, 130, 140, 150, 160, 180].map(A => `${A}°: ${g.ott[A]}`).join("  ");
  // F9
  const f1 = forza(30, 9), f2 = forza(60, 35), e9 = [f1.x / .38, f1.y / 1.55, f2.x / .97, f2.y / 1.07]; esito("F9", e9.every(x => Math.abs(x - 1) <= .2), 4, `gioco su misura: ${e9.map(x => (100 * x).toFixed(0) + "%").join(", ")} (30° spinta, lato; 60° spinta, lato)`);
  // fiocco da solo
  M.BOAT.luffA0 = f.barca.luffA0; const jf = (A, ang) => { const j = M.forzaFiocco({ boomSide: -1 }, { jib: (ang - f.jMin) / (f.jMax - f.jMin) }, A, 10, 1, Math.max(0, Math.min(1, (A - f.barca.luffA0) / M.BOAT.luffW))), q = .5 * RHO * 100 * f.area; return { x: (j.L * Math.sin(A * R) - j.D * Math.cos(A * R)) / q, y: (j.L * Math.cos(A * R) + j.D * Math.sin(A * R)) / q }; };
  c = []; for (let A = 50; A <= 145; A += 5) for (let x = 8; x <= 80; x += 2) if (A - x >= 40 && A - x <= 90) c.push([Math.abs(scarto(jf(A, x), x)), A, x]); c.sort((p, q) => q[0] - p[0]); esito("J1", c[0][0] <= 10, c.length, `scarto massimo ${c[0][0].toFixed(1)}°`);
  const due = (A, farf) => { let best = null; for (let b = B0; b <= Math.min(B1, A - 2); b += 2) for (let x = 8; x <= (farf ? 8 : Math.min(80, A - 2)); x += 3){ const F = forza(A, b, true, x, farf); if (!best || F.x > best.x) best = { ...F, j: x }; } return best; };
  let dx = 0, dy = 0; righe.J2 = F212.G.map((A, i) => { const F = due(A); dx = Math.max(dx, Math.abs(F.x - F212.X[i])); dy = Math.max(dy, Math.abs(F.y - F212.Y[i])); return `${A}°: ${F.x.toFixed(2)}/${F.y.toFixed(2)} (${F212.X[i]}/${F212.Y[i]})`; }).join("  ");
  esito("J2", dx <= .1 && dy <= .15, F212.G.length, `scarto massimo: spinta ${dx.toFixed(2)}, lato ${dy.toFixed(2)}`);
  const sl = due(160).x, fa = due(160, true).x; esito("J3", Math.abs(sl / 1.03 - 1) <= .12 && Math.abs(fa / 1.22 - 1) <= .12 && fa / sl >= 1.05 && fa / sl <= 1.35, 2, `stesso lato ${sl.toFixed(2)} (1,03), farfalla ${fa.toFixed(2)} (1,22), rapporto ${(fa / sl).toFixed(2)}`);
  const gj = giro("fiocco", jf, [8, 80]); esito("J4", gj.salto[0] <= .15 && gj.ris[0] <= .03, gj.k, `salto ${gj.salto[0].toFixed(3)}${dove(gj.salto)}; risalita ${gj.ris[0].toFixed(3)}${dove(gj.ris)}`);
  return { esiti, righe }; }
module.exports = { banco };
if (require.main === module){ const v = process.argv[2] || "gioco", r = banco(v); console.log("Variante: " + v); for (const e of r.esiti) console.log(`${e.id}  ${e.ok ? "passa    " : "NON PASSA"} (${e.n}) ${e.testo}`); for (const k in r.righe) console.log(k + ": " + (Array.isArray(r.righe[k]) ? "\n  " + r.righe[k].join("\n  ") : r.righe[k])); }
