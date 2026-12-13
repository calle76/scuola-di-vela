# Voce 88, passo F (banco): scrive motore88f.js = motore88e.js (passo E) + docs/PROPOSTA-ONDE-PASSO-F.md.
# Interruttore ONDE_F (variabile d'ambiente): vuoto = passo E al bit (F1); "a" = velocita' dell'acqua nell'onda (F-a);
# "ab" = F-a + onde a cresta corta, ventaglio CEM II-1-166/167/168 (F-b); "ab10" = F-b con s_max = 10 (Goda e Suzuki, solo sensibilita').
# Uso: python3 sperimentale/onde-88/fa_motore88f.py
import pathlib
q = pathlib.Path(__file__).parent; s = (q / "motore88e.js").read_text()
s = s.split("\n", 1)[1]  # via la riga «SCRITTO DA»
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)

# 1. interruttori e direzioni delle componenti (flusso di numeri a caso a parte: con F spento le fasi restano quelle del passo E)
rep("function onde88crea(tws, twd, fetch, seme){",
"""/* Passo F (PROPOSTA-ONDE-PASSO-F.md): T = immersione (F138, B/T 12,9) per la riduzione con la profondita' della velocita' dell'acqua. */
const V88F = (() => { const m = typeof process !== 'undefined' && process.env && process.env.ONDE_F ? process.env.ONDE_F : '', tt = typeof process !== 'undefined' && process.env && process.env.ONDE_T; return { on: m !== '', vent: m.includes('b'), s10: m.includes('10'), sup: m.includes('s'), T: tt ? +tt : 0.086 }; })();
/* sonde (13 dic, dopo F0 rosso): ONDE_T = immersione diversa; 's' in ONDE_F = velocita' presa alla superficie che sale e scende (1 + k eta, primo ordine) */
function onde88crea(tws, twd, fetch, seme){""")
rep("  return { dir: norm360(twd + 180), Hs: Hs * sc88, Tp, comps, t: 0 };",
"""  const dir88 = norm360(twd + 180);
  if (V88F.on){ /* F-b: ventaglio cos^(2s)(theta/2) (CEM EM 1110-2-1100 II-1-166, Longuet-Higgins 1962), s = smax (f/fp)^5 sotto il picco e (f/fp)^-2,5 sopra (II-1-167, Mitsuyasu 1975),
       smax = 11,5 (2 pi fp U / g)^-2,5 (II-1-168) con U = vento del gioco e fp = 1/Tp dello spettro (IPOTESI: il manuale vuole il vento a 10 m); "ab10": smax = 10 (Goda e Suzuki, II-1-95). */
    let r2 = ((seme >>> 0) * 2654435761 ^ 0x5bd1e995) >>> 0 || 1; const rnd2 = () => { r2 = r2 + 0x6D2B79F5 | 0; let t = Math.imul(r2 ^ r2 >>> 15, 1 | r2); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const smax = V88F.s10 ? 10 : 11.5 * Math.pow(2 * Math.PI / Tp * tws / g, -2.5);
    for (const c of comps){ c.d = dir88; if (!V88F.vent) continue;
      const ff = Math.sqrt(c.k * g) / wp, sp = smax * (ff <= 1 ? Math.pow(ff, 5) : Math.pow(ff, -2.5)), M = 2001, cdf = [0];
      for (let j = 1; j < M; j++){ const th = -Math.PI + 2 * Math.PI * j / (M - 1); cdf.push(cdf[j - 1] + Math.pow(Math.cos(th / 2), 2 * sp)); }
      const u = rnd2() * cdf[M - 1]; let j = 1; while (j < M - 1 && cdf[j] < u) j++;
      c.d = norm360(dir88 + (-180 + 360 * j / (M - 1))); c.s = sp; }
    return { dir: dir88, Hs: Hs * sc88, Tp, comps, t: 0, smax }; }
  return { dir: dir88, Hs: Hs * sc88, Tp, comps, t: 0 };""")

# 2. spinta, spinta di traverso e freno di Delft componente per componente, ognuna con la sua direzione; velocita' dell'acqua
rep("function step(S, C, E, dt){",
"""/* Passo F: come onde88, ma ogni componente con la sua direzione (c.d); restituisce anche la spinta di traverso (prima scartata). */
function onde88f(S, W){
  const h = S.h * D2R, fw = [Math.sin(h), -Math.cos(h)], sb = [Math.cos(h), Math.sin(h)], vol = BOAT.mass / BOAT.rhoW, fn = Math.abs(S.u) / Math.sqrt(9.81 * V88.LWL);
  let Ff = 0, Fl = 0, eta = 0, Rw = 0;
  for (const c of W.comps){ const d = c.d * D2R, e = [Math.sin(d), -Math.cos(d)], ct = fw[0] * e[0] + fw[1] * e[1], cl = sb[0] * e[0] + sb[1] * e[1];
    const ph = c.k * (S.x * e[0] + S.y * e[1] - c.c * W.t) + c.ph, z = c.k * V88.LWL * Math.abs(ct) / 2, sinc = z > 1e-6 ? Math.sin(z) / z : 1;
    const f = BOAT.rhoW * 9.81 * vol * c.a * c.k * sinc * Math.sin(ph); Ff += f * ct; Fl += f * cl; eta += c.a * Math.cos(ph);
    const inc = Math.acos(Math.max(-1, Math.min(1, ct))) / D2R;
    if (inc > 90) Rw += delftRAO(2 * Math.PI / c.k / V88.LWL, inc, fn) * BOAT.rhoW * 9.81 * V88.LWL * c.a * c.a; }
  return [Ff, Rw * Math.sign(S.u), eta, Fl];
}
/* Passo F-a: velocita' orizzontale dell'acqua (teoria lineare, CEM II-1-22 in acqua profonda: a omega e^(kz) cos(fase)), presa a meta' immersione
   e mediata sullo scafo con lo stesso sinc della spinta (IPOTESI). S.u e S.vl diventano velocita' rispetto all'acqua: quando l'acqua sotto la barca
   cambia, la velocita' sul fondo resta continua e quella rispetto all'acqua salta della differenza. Restituisce la velocita' dell'acqua [x, y]. */
function acqua88(S, W){
  const h = S.h * D2R, fw = [Math.sin(h), -Math.cos(h)], sb = [Math.cos(h), Math.sin(h)]; let wx = 0, wy = 0;
  let et = 0; if (V88F.sup) for (const c of W.comps){ const d = c.d * D2R, e = [Math.sin(d), -Math.cos(d)], ct = fw[0] * e[0] + fw[1] * e[1], z = c.k * V88.LWL * Math.abs(ct) / 2;
    et += c.a * (z > 1e-6 ? Math.sin(z) / z : 1) * Math.cos(c.k * (S.x * e[0] + S.y * e[1] - c.c * W.t) + c.ph); }
  for (const c of W.comps){ const d = c.d * D2R, e = [Math.sin(d), -Math.cos(d)], ct = fw[0] * e[0] + fw[1] * e[1];
    const ph = c.k * (S.x * e[0] + S.y * e[1] - c.c * W.t) + c.ph, z = c.k * V88.LWL * Math.abs(ct) / 2, sinc = z > 1e-6 ? Math.sin(z) / z : 1;
    const v = c.a * c.k * c.c * Math.exp(-c.k * V88F.T / 2) * sinc * Math.cos(ph) * (1 + c.k * et); wx += v * e[0]; wy += v * e[1]; }
  if (S.wv88){ const dx = wx - S.wv88[0], dy = wy - S.wv88[1]; S.u -= dx * fw[0] + dy * fw[1]; S.vl -= dx * sb[0] + dy * sb[1]; }
  S.wv88 = [wx, wy]; return S.wv88;
}

function step(S, C, E, dt){""")

# 3. nel passo: velocita' rispetto all'acqua per le forze dell'acqua, velocita' sul fondo per il vento apparente e la posizione
rep("""  const bv = [fwd[0] * S.u + stbd[0] * S.vl, fwd[1] * S.u + stbd[1] * S.vl];
  const aw = [tw[0] - bv[0], tw[1] - bv[1]];""",
"""  const wv88 = E.onde && V88F.on ? acqua88(S, E.onde) : null;
  const bv = [fwd[0] * S.u + stbd[0] * S.vl, fwd[1] * S.u + stbd[1] * S.vl];
  const bg = wv88 ? [bv[0] + wv88[0], bv[1] + wv88[1]] : bv; if (wv88) S.vg = bg;
  const aw = [tw[0] - bg[0], tw[1] - bg[1]];""")
rep("  const o88 = E.onde ? onde88(S, E.onde) : null;", "  const o88 = E.onde ? (V88F.on ? onde88f(S, E.onde) : onde88(S, E.onde)) : null;")
rep("  S.vl += (Math.max(-0.8, Math.min(0.8, latTarget)) - S.vl) * Math.min(1, dt * 2);",
    "  S.vl += (Math.max(-0.8, Math.min(0.8, latTarget)) - S.vl) * Math.min(1, dt * 2);\n  if (o88 && o88.length > 3) S.vl += o88[3] / BOAT.mass * dt;")
rep("  S.x += bv[0] * dt; S.y += bv[1] * dt;", "  S.x += bg[0] * dt; S.y += bg[1] * dt;")
(q / "motore88f.js").write_text("// Voce 88, banco: SCRITTO DA fa_motore88f.py, non modificare a mano.\n" + s)
