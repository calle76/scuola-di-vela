// Voce 88, banco: SCRITTO DA fa_motore88f.py, non modificare a mano.
// Scuola di vela, motore.js — Motore fisico: BOAT, CL, CD, step(). Puro: non tocca la pagina (lo leggono anche i collaudi della fisica, tests/fisica/motore.js).
// Dalla 1.0.3 il gioco è diviso in file caricati in ordine da index.html (script classici, variabili condivise): vedi docs/archivio/PROPOSTA-DIVISIONE-CODICE.md.
// Motore fisico di una deriva singola da circa 4,2 m. Unità SI, angoli in gradi dove indicato.
const D2R = Math.PI / 180;
const norm180 = a => ((a + 180) % 360 + 360) % 360 - 180;
const norm360 = a => ((a % 360) + 360) % 360;

const BOAT = {
  mass: 160,          // kg, barca + timoniere (1.3.59, voce 84: Day 2017 §4, 79,5 kg pesati + 80 kg; era 135)
  length: 4.2,        // m, lunghezza fuori tutto (1.0.16: la fascia d'attesa degli avversari si misura in lunghezze di barca)
  sailArea: 7.92,     // m², 1.3.59: la tela intera (F119 + formula ORC); era 7,0
  rho: 1.225,
  hullScale: 0.93,    // 1.0.6: moltiplica l'area di resistenza dello scafo misurata in vasca (HULL_DA); 1.3.59: 0,93 = la vasca SSPA (F121 tab. 2), TARATURA della voce 84 (GIRO6.md)
  appDA: 0.0049,      // m², attrito di deriva e timone come area di resistenza (Day 2017, fig. 11, bolina)
  rhoW: 1025,         // kg/m³, acqua di mare
  rudderDragK: 45,
  maxBoom: 85,
  minBoom: 9,         // 1.0.11: era 14; con α = 20° la vela porta del tutto da 29° di vento apparente (docs/archivio/PROPOSTA-BOLINA.md)
  luffA0: 22,         // gradi di vento apparente sotto cui l'inferitura comincia a sgonfiarsi (1.0.11: era 27)
  luffW: 7,           // ampiezza della transizione: sopra luffA0+luffW la vela porta del tutto
  turnLen: 1.05,       // m, lunghezza efficace per la virata
  yawK: 4,            // 1/s, quanto in fretta la rotazione segue la barra (1.0.4: era nella formula)
  maxRudder: 30,
  zCE: 2.8,           // m, altezza del centro velico (1.3.59: Flay 2,4-2,6, F121 3,0; era 2,0)
  sailorMass: 80,     // kg (1.3.59, Day; era 75)
  hikeArm: 0.90,      // m, braccio massimo del timoniere sporto fuori (1.3.59: Taylor 0,87-0,93; era 1,0)
  formK: 400,         // Nm, stabilità di forma dello scafo
  rollI: 260,         // kg·m², inerzia di rollio
  rollDamp: 520,      // smorzamento
  capsizeAt: 60,      // gradi
  ironsA: 36,         // barca ferma nel vento: sotto questi gradi di vento apparente
  ironsU: 0.5,        //   e sotto questa velocità (m/s) la prua poggia da sola
  ironsYaw: 6,        //   fino a questi gradi al secondo
  backDrag: 1.5,      // 1.0.13: all'indietro lo scafo frena di più (specchio di poppa e pala al contrario); ipotesi, nessuna fonte; 1 = la vasca come in avanti
  sailCL2: 0.08,      // 1.0.11: peso di CL² nella resistenza della vela (era 0,12): CD 0,34 di bolina, galleria del vento più timoniere (Day 2017, §2.1 e §2.5)
  TE: 0.80            // m, 1.0.11: profondità efficace di scafo e deriva per la resistenza indotta (ipotesi: dà il 14% di Day 2017 §3.4 con 10 nodi); 0 = senza
};

// ==== LA BARCA DELL'1B (1.0.24-1.0.46; dalla pulizia del codice è l'unica) ====
// Fino alla 1.0.78 il gioco aveva due barche: l'1a (senza S.lv) e l'1b (S.lv === 2). La pulizia (docs/PROPOSTA-PULIZIA-CODICE.md) ha tenuto solo l'1b;
// l'1a resta, congelata, in tests/fisica/motore1a_sorgente.js per i confronti. Qui: RUD2 (timone), RADD2 (raddrizzata), BOMA2 (spingi il boma), DERIVA2 (scarroccio),
// SALTI2 con newShift/stepShift (salti di vento), poi in step() il ramo `pala` (con la barca orziera sbandando, 1.0.46) e `push`.

// 1.0.24: timone dell'1b (docs/archivio/PROPOSTA-STALLO-TIMONE.md). Vale per la barca che va avanti ad almeno uMin;
// sotto e all'indietro il timone resta quello di prima (barra fino a 30°, rotazione che insegue la barra, prua che poggia da sola nel vento).
// La pala sente l'angolo effettivo (barra meno l'acqua che le arriva di traverso perché la barca gira), stalla oltre stallA
// (la forza resta quella dello stallo, la resistenza continua a crescere: Masuyama e Ogihara 2020, F4) e la rotazione nasce dalla
// forza della pala contro lo smorzamento dello scafo: dr/dt = −yawG·u·(u·F + yawRho·r), a regime curvatura = δ / (xR + yawRho).
// 1.0.31 (docs/archivio/PROPOSTA-VIRATE-AVVERSARI.md): la pala sente anche l'acqua che le arriva di lato perché la poppa ruota, V² = u² + (r·xR)²
// al posto di u², e l'acqua frena lo scafo che ruota (−hullKq/Izz·r·|r|, anche a barca lenta). Prima la prua girava 20-45° oltre la bolina.
const RUD2 = {
  maxRudder: 45,      // gradi: nelle virate misurate del 470 la barra arriva a 45° (F4, fig. 5 e 6)
  xR: 1.9,            // m, distanza della pala dal centro di rotazione (stima: poppa di una barca da 4,2 m)
  yawRho: 0,          // m, smorzamento dello scafo come lunghezza: 0 = la rotazione la frena solo la pala (tarato, docs/archivio/PROPOSTA-STALLO-TIMONE.md §8)
  yawG: 1.5,          // 1/m², quanto in fretta la pala fa girare la barca (ipotesi, tarata con 10 e 14 nodi; 1.0.31: era 0,6, ritarata con lo smorzamento dello scafo)
  hullKq: 400,        // N·m·s², acqua contro il solo scafo che ruota: 1.0.31 600 (stima della revisione in chat; BOMA2.Kq 1230 comprende anche la pala); 1.0.43 400, scelto con i venti 10 e 14 (docs/archivio/PROPOSTA-VIRATA-1B.md)
  Izz: 200,           // kg·m², 1.0.31: inerzia d'imbardata con l'acqua trascinata da pala e deriva (stima, fissata prima di misurare; sensibilità 130-300)
  stallA: 22,         // gradi di angolo effettivo: F4 15° (modellino 1:5), F35 30° (calcolo a grandezza vera); fissato prima di misurare
  dragK: 117,         // N·s²/m²: resistenza della pala, usa l'angolo effettivo. F4: 12 kgf a 15° e 6 nodi con la pala del 470 (0,169 m², era 184); 1.0.44: scalata alla pala di una deriva singola da 4,2 m, 0,107 m² (regole di classe, docs/archivio/PROPOSTA-PALA-DERIVA-1B.md)
  uMin: 0.5           // m/s: sotto, il timone di prima (come ironsU: niente sovrapposizione con la prua che poggia da sola)
};
const RUD2_SICURA = 35 / 45; // 1.0.25: la sola freccia porta la barra fino a 35° (quasi senza stallo), Maiusc + freccia fino a 45°; regola del gioco, nessuna fonte
// 1.0.32: raddrizzata dell'1b (docs/archivio/PROPOSTA-RADDRIZZATA.md): più lunga e con la barca al traverso, vela tutta lascata che sbatte,
// come negli schemi di un video di allenamento (raddrizzare con la schiena al vento, 15-20 s in tutto). Fino alla 1.0.78 l'1a: 3 s e 60°.
const RADD2 = { t: 10, tAI: 15, twa: 90 }; // secondi dal tasto A (giocatore), secondi dalla scuffia (avversari), gradi dal vento
const BOOM_ISTERESI = 5; // 1.0.71: gradi da dietro (vento apparente a ±180°) entro i quali il boma tiene il lato che aveva; ipotesi nostra, nessuna fonte (docs/PROPOSTA-BOMA-IN-POPPA.md)
// 1.0.26: «spingi il boma» dell'1b (docs/archivio/PROPOSTA-SPINGI-BOMA.md). Con C.push il boma resta a BOMA2.angle dalla parte
// dove si trovava quando si è cominciato a spingere; la vela è una piastra investita dal vento (forza normale CN = CL cos α + CD sin α)
// applicata al centro velico lungo il boma, quindi spinge indietro, di lato e fa girare la prua verso il boma. Costanti: stime senza fonte.
const BOMA2 = {
  angle: 80,          // gradi del boma spinto: le fonti dicono «circa 90°», «tutto fuori»; maxBoom è 85°
  xMast: 0.8,         // m, albero a prua del centro della barca (stima, deriva da 4,2 m)
  dCE: 0.9,           // m, centro velico lungo il boma dall'albero (stima: circa un terzo del boma)
  Kq: 1230            // N·m·s², acqua contro lo scafo che ruota: ½·ρ·1,2·(carena, pala, deriva per il cubo della distanza) (stima)
};
// 1.0.28: salti di vento dell'1b (docs/archivio/PROPOSTA-SALTI-VENTO.md §7). Puro: lo stato st lo tiene chi chiama, rnd() dà numeri fra 0 e 1.
// «osc»: oscillazione attorno al vento medio con ampiezza e periodo propri di ogni regata (fasce amp e half), ogni mezza oscillazione
// diversa di ±jit; «pers»: rotazione sempre dalla stessa parte (persRate gradi al secondo, fino a persMax) più una piccola oscillazione.
// Fasce: ipotesi dentro gli ordini di grandezza delle fonti, con il periodo accorciato per la bolina del gioco (dichiarato).
const SALTI2 = { amp: [12, 15], half: [60, 75], jit: 0.1, persRate: [10 / 200, 20 / 200], persMax: 25, persAmp: [3, 5] };
function newShift(kind, rnd){
  const a = kind === "pers" ? SALTI2.persAmp : SALTI2.amp, s0 = rnd() < 0.5 ? -1 : 1;
  const st = { kind, A: a[0] + rnd() * (a[1] - a[0]), H: SALTI2.half[0] + rnd() * (SALTI2.half[1] - SALTI2.half[0]), drift: 0, rate: 0 };
  st.v0 = s0 * st.A; st.v1 = -s0 * st.A; st.d = st.H; st.t = rnd() * st.d; // una sinusoide presa in un punto qualunque
  if (kind === "pers") st.rate = (rnd() < 0.5 ? -1 : 1) * (SALTI2.persRate[0] + rnd() * (SALTI2.persRate[1] - SALTI2.persRate[0]));
  return st;
}
function stepShift(st, dt, rnd, ruota = true){ // avanza di dt secondi; restituisce di quanti gradi il vento è girato rispetto al medio (+ = in senso orario); ruota = false: la rotazione persistente aspetta
  st.t += dt;
  if (st.t >= st.d){
    st.t -= st.d; st.v0 = st.v1; const j = () => 1 + (rnd() * 2 - 1) * SALTI2.jit;
    st.v1 = -Math.sign(st.v1 || 1) * st.A * j(); st.d = st.H * j();
  }
  if (st.kind === "pers" && ruota) st.drift = Math.max(-SALTI2.persMax, Math.min(SALTI2.persMax, st.drift + st.rate * dt));
  return st.drift + st.v0 + (st.v1 - st.v0) * (1 - Math.cos(Math.PI * Math.min(1, st.t / st.d))) / 2;
}
// 1.0.45: scarroccio dell'1b (docs/archivio/PROPOSTA-SCARROCCIO-1B.md): deriva e pala come ali, Day 2017 eq. 11-12 (F17) con le misure delle regole di
// classe (F37), barca dritta, scia della deriva sulla pala a zero: side = ½ρ·K·u·vl, K = 1,70 m² (deriva 1,176, pala 0,527 con l'acqua al 90%).
// Al posto di u si usa √(u² + u0²): u0 è ricavato perché da ferma la barca scarrocci come l'1a (q·u0 = 0,4·foilK + 60 = 268 con foilK = 520 dell'1a; ipotesi).
const DERIVA2 = { q: 873, u0: 0.307 }; // q = ½·ρ·K (N·s/m²), u0 in m/s
function rud2Alpha(S, tiller){ // angolo effettivo della pala (gradi), stesso segno della barra
  return tiller * RUD2.maxRudder + Math.atan2(S.r * D2R * RUD2.xR, S.u) / D2R;
}

// 1.0.6: resistenza dello scafo dritto da una tabella misurata in vasca, al posto di k1·u + k2·u² + k4·u⁴ (docs/archivio/PROPOSTA-VELOCITA.md).
// Area di resistenza (resistenza / ½ρv², m²) di uno scafo da 4,2 m di circa 160 kg, senza deriva né timone, letta a occhio da
// A. H. Day, «Performance prediction for sailing dinghies», Ocean Engineering 136, 2017, fig. 2 (= Day e Nixon 2014, fig. 4, curva 80 kg).
// Sotto i 2 nodi e sopra i 9 l'area resta quella dell'estremo: lì non ci sono misure.
const HULL_DA = [[2, 0.0125], [2.5, 0.01262], [3, 0.0132], [3.5, 0.01443], [4, 0.01567], [4.5, 0.01775], [5, 0.0207], [5.5, 0.0229],
  [6, 0.02405], [6.5, 0.02455], [7, 0.02432], [7.5, 0.02325], [8, 0.02205], [8.5, 0.02122], [9, 0.0206]]; // [nodi, m²]
function hullDrag(u, app = BOAT.appDA){ // N, con il segno di u (all'indietro si usa la stessa tabella)
  const kn = Math.abs(u) * 1.943844, T = HULL_DA;
  let a = T[kn <= T[0][0] ? 0 : T.length - 1][1];
  for (let i = 1; i < T.length; i++) if (kn > T[i - 1][0] && kn <= T[i][0]){ a = T[i - 1][1] + (T[i][1] - T[i - 1][1]) * (kn - T[i - 1][0]) / (T[i][0] - T[i - 1][0]); break; }
  return (a * BOAT.hullScale + app) * 0.5 * BOAT.rhoW * u * Math.abs(u);
}

function CL(a){ // a: angolo di incidenza (gradi, >=0)
  if (a <= 0) return 0;
  if (a < 20) return 1.35 * a / 20;
  return Math.max(0.55, 1.35 - (a - 20) * 0.022);
}
function CD(a){ const s = Math.sin(Math.max(0, a) * D2R), cl = CL(a); return 0.06 + 1.15 * s * s + BOAT.sailCL2 * cl * cl; }

// ---- LA BARCA DELLA VOCE 84 (1.3.59, candidato M: docs/PROPOSTA-BARCA-MOTORE.md, sperimentale/barca-84/GIRO6.md) ----
/* V84: vela di bolina da tabella ORC (Day 2017 tab. 1 e fig. 12), letta all'incidenza + 7 gradi (TARATURA su Day e F121, sesto giro);
   raddrizzata dello scafo F121 fig. 31 fino a 22,5 gradi, oltre con la forma del 470 (F4 fig. 4); vela piatta e svergolata col timoniere al limite (Day 2.3-2.4),
   che si appiattisce in flTau = 1,5 s (IPOTESI; fisica del velista, decisione di Ale del 26 nov: nessun interruttore); vela che fileggia da 0 gradi
   di incidenza (Newman e Low 1984) a w = 10 (IPOTESI); resistenza della vela che sbatte fg 0,08 (F109); poppa: forza della vela da Magnander (F120, F124);
   deriva alzata nelle portanti: attrito 0,0049 -> 0,0026 fra 100 e 140 gradi (qualitativo); smorzamento della resistenza indotta 0,1 (Day fig. 11). */
const V84 = { orc: [[0, 0, 0.043], [7, 0.862, 0.026], [9, 1.052, 0.023], [12, 1.164, 0.023], [28, 1.347, 0.033]], a0: 0, w: 10, par: 0.105, ki: 1 / (Math.PI * 6.1), b1: 40, b2: 60, k0: 7.0 / 7.92, fg: 0.08, cdn: 1.32,
  gz: [[0, 0], [4.5, 0.083], [9, 0.145], [13.5, 0.19], [18, 0.223], [22.5, 0.247], [25, 0.263], [30, 0.263], [35, 0.252], [40, 0.24], [45, 0.212], [50, 0.185], [55, 0.15], [60, 0.115], [70, 0.046], [76, 0], [90, -0.05]], k08: 32, flMin: 0.6, flTau: 1.5, hT: 3, tw: 0.186, zH: 1.867, app: [0.0049, 0.0026], dw: [100, 140] };
function tab84(T, x, c){ if (x <= T[0][0]) return T[0][c]; for (let i = 1; i < T.length; i++) if (x <= T[i][0]) return T[i - 1][c] + (T[i][c] - T[i - 1][c]) * (x - T[i - 1][0]) / (T[i][0] - T[i - 1][0]); return T[T.length - 1][c]; }
const liscio84 = t => { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); };
const svergola84 = fl => V84.tw * (1 - fl) / (1 - V84.flMin);
function forma84(h){ return Math.sign(h) * 9.81 * BOAT.mass * tab84(V84.gz, Math.abs(h), 1); }
function vela84(al, A, lf, fl, tw){ const V = V84, k0 = V.k0, t = liscio84((A - V.b1) / (V.b2 - V.b1)), r = Math.max(0, Math.min(1, (al - V.a0) / V.w)), be = Math.min(28, al + 7);
  const cl1 = (al <= 19 ? tab84(V.orc, be, 1) : CL(al) * 1.347 / 1.35) * r * fl;
  const cd1 = (al <= 19 ? tab84(V.orc, be, 2) : 0.033 + 1.15 * (Math.sin(al * D2R) ** 2 - Math.sin(19 * D2R) ** 2)) + V.par + cl1 * cl1 * ((1 + 8 * tw * tw) * V.ki + 0.005);
  const cd0 = CD(al) * k0 + (V.cdn - CD(90) * k0) * liscio84((al - 60) / 30), sb = al < 6 ? (V.fg + (0.2 * k0 - V.fg) * t) * (1 - al / 6) : 0;
  return [cl1 * (1 - t) + CL(al) * lf * k0 * t, cd1 * (1 - t) + cd0 * t + sb]; }

// state: {x,y,h,u,r,boomSide,boom}  controls: {sheet 0..1, tiller -1..1 (+ = barra a dritta)}  env: {twd (da), tws m/s}
/* V88 (banco): onde da vento, SPM 1984 (F142) con fetch dato; 5 componenti di uguale ampiezza, periodi 0,7-1,5 Tp, fasi dal seme (IPOTESI);
   acqua profonda (IPOTESI: un lago o una baia piu' profondi di meta' onda); vanno dove va il vento medio. */
const V88 = { LWL: 3.381, BWL: 1.105, caw: 1.5, f45: 0.55, uCaw: 2, rp: [0.7, 0.9, 1.1, 1.3, 1.5] };
/* Passo F (PROPOSTA-ONDE-PASSO-F.md): T = immersione (F138, B/T 12,9) per la riduzione con la profondita' della velocita' dell'acqua. */
const V88F = (() => { const m = typeof process !== 'undefined' && process.env && process.env.ONDE_F ? process.env.ONDE_F : '', tt = typeof process !== 'undefined' && process.env && process.env.ONDE_T; return { on: m !== '', vent: m.includes('b'), s10: m.includes('10'), sup: m.includes('s'), T: tt ? +tt : 0.086 }; })();
/* sonde (13 dic, dopo F0 rosso): ONDE_T = immersione diversa; 's' in ONDE_F = velocita' presa alla superficie che sale e scende (1 + k eta, primo ordine) */
function onde88crea(tws, twd, fetch, seme){
  const g = 9.81, UA = 0.71 * Math.pow(tws, 1.23), x = g * fetch / (UA * UA);
  const Hs = Math.min(0.0016 * Math.sqrt(x), 0.243) * UA * UA / g, Tp = Math.min(0.286 * Math.cbrt(x), 8.13) * UA / g;
  /* 13 dic, variante D2 (ONDE_SOGLIA=1): sotto 11 nodi Hs scalata da 0 a 5 nodi a 1 a 11 nodi (IPOTESI tarata a occhio su F198 Bautzen e F143 ORC: col vento debole
     le onde misurate nei bacini piccoli sono molto piu' basse di SPM/JONSWAP). */
  const kn88 = tws / 0.5144, sc88 = Math.min(1, Math.max(0, (kn88 - 5) / 6));
  let r = (seme >>> 0) || 1; const rnd = () => { r = r + 0x6D2B79F5 | 0; let t = Math.imul(r ^ r >>> 15, 1 | r); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  /* 13 dic, passo E: 30 componenti con le ampiezze di uno spettro JONSWAP (gamma 3,3), frequenze fra 0,75 e 3 volte il picco, una a caso in ciascuna
     fascia uguale, fasi a caso; energia totale Hs^2/16 (revisione del 13 dic: con 5 onde eterne uguali la barca si agganciava a una). */
  const N = 30, wp = 2 * Math.PI / Tp, w1 = 0.75 * wp, dw = (3 - 0.75) * wp / N, S = w => { const sg = w <= wp ? 0.07 : 0.09; return Math.pow(w, -5) * Math.exp(-1.25 * Math.pow(wp / w, 4)) * Math.pow(3.3, Math.exp(-Math.pow(w - wp, 2) / (2 * sg * sg * wp * wp))); };
  const ws = []; for (let i = 0; i < N; i++) ws.push(w1 + (i + rnd()) * dw);
  const en = ws.map(w => S(w) * dw), tot = en.reduce((p, q) => p + q, 0), H2 = Hs * sc88 * Hs * sc88 / 16;
  const comps = ws.map((w, i) => { const k = w * w / g; return { a: Math.sqrt(2 * en[i] / tot * H2), k, c: w / k, ph: rnd() * 2 * Math.PI }; });
  const dir88 = norm360(twd + 180);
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
  return { dir: dir88, Hs: Hs * sc88, Tp, comps, t: 0 };
}
/* forza dell'onda lungo la prua (Harris, Thomas, Renilson 1999, F141: Froude-Krylov, peso x pendenza, ridotta da sinc(kL/2)) e resistenza in piu'
   con le onde da prua (F138 Caw per l'ILCA 6, x 0,55 a 45 gradi dalle onde, F143; col coseno fino al traverso e sotto 2 m/s: IPOTESI). Sbandamento,
   imbardata, beccheggio, velocita' orbitale dell'acqua: fuori (PROPOSTA-ONDE.md). Restituisce [spinta in avanti, resistenza in piu', elevazione]. */
const DELFT = {"fn": [0.2, 0.25, 0.3, 0.35, 0.4, 0.45], "hd": [100, 120, 140, 160, 180], "wl": [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0], "r": [[[0.02584, 0.01453, 0.00411, 0.00073, 0.0005, 0.00116, 0.00077, 0.00056, 0.00076, 0.00089, 0.00052, 0.00073, 0.00077, 0.00103, 0.00108, 0.00108, 0.00108, 0.00108, 0.00088, 0.00063, 0.00048, 0.00053, 0.00051, 0.00059, 0.00056, 0.00034, 0.00023, 0.00023, 0, 0, 0, 0, 0, 0, 0, 0], [0.09735, 0.10907, 0.10143, 0.07085, 0.03859, 0.01963, 0.01097, 0.00691, 0.00528, 0.00435, 0.0035, 0.00273, 0.00234, 0.00194, 0.00173, 0.00143, 0.00153, 0.00168, 0.00088, 0.00078, 0.00072, 0.00093, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00112], [0.171, 0.16786, 0.17206, 0.16973, 0.14778, 0.10885, 0.07193, 0.0467, 0.03222, 0.0241, 0.01814, 0.01457, 0.01149, 0.00896, 0.00718, 0.00561, 0.00463, 0.00397, 0.00317, 0.00274, 0.00228, 0.00187, 0.00179, 0.00179, 0.00161, 0.00091, 0.00076, 0.00083, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108], [0.25526, 0.2273, 0.21445, 0.21069, 0.20394, 0.18075, 0.14165, 0.10158, 0.07209, 0.05249, 0.04014, 0.0316, 0.02528, 0.0202, 0.01621, 0.0129, 0.01061, 0.00863, 0.00683, 0.00556, 0.00484, 0.00381, 0.00335, 0.00292, 0.00256, 0.0021, 0.00169, 0.00183, 0.00193, 0.00155, 0.00079, 0.00077, 0.001, 0.00108, 0.00108, 0.00108], [0.29678, 0.25611, 0.22581, 0.2118, 0.20645, 0.19413, 0.16576, 0.12864, 0.09688, 0.07365, 0.05797, 0.04625, 0.0377, 0.03086, 0.0251, 0.02057, 0.01693, 0.01387, 0.01151, 0.00957, 0.00754, 0.00668, 0.00534, 0.00464, 0.00399, 0.00327, 0.00277, 0.00249, 0.00192, 0.00183, 0.00177, 0.00189, 0.00104, 0.00072, 0.00098, 0.00108]], [[0.03174, 0.01953, 0.00557, 0.00058, 0, 0.00024, 0.00063, 0.00046, 0.00065, 0.00018, 0.00054, 0.00071, 0.00103, 0.00108, 0.00088, 0.00088, 0.00088, 0.0008, 0.00074, 0.00064, 0.00061, 0.00061, 0.00065, 0.00065, 0.00068, 0.00077, 0.00077, 0.00078, 0.00082, 0.0007, 0.00066, 0.0006, 0.00055, 0.00026, 0.00033, 0.00023], [0.09339, 0.10996, 0.11631, 0.09796, 0.06418, 0.03278, 0.01513, 0.00683, 0.00473, 0.00381, 0.00316, 0.00267, 0.00209, 0.00169, 0.00146, 0.00126, 0.00139, 0.00119, 0.00074, 0.00076, 0.0007, 0.00098, 0.00105, 0.00105, 0.00105, 0.00105, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.0011], [0.16057, 0.15548, 0.1634, 0.17666, 0.17524, 0.14867, 0.10501, 0.06545, 0.04061, 0.02734, 0.02056, 0.0163, 0.01299, 0.01008, 0.00815, 0.00659, 0.00509, 0.00428, 0.00347, 0.00272, 0.00247, 0.00199, 0.00164, 0.00161, 0.00149, 0.0016, 0.00103, 0.00077, 0.00098, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108], [0.2333, 0.21106, 0.19323, 0.19697, 0.20718, 0.20663, 0.18403, 0.14159, 0.09884, 0.06667, 0.04781, 0.03605, 0.02836, 0.02326, 0.0184, 0.01508, 0.0122, 0.00995, 0.00818, 0.00644, 0.00526, 0.00461, 0.00374, 0.00315, 0.00268, 0.00241, 0.00193, 0.00162, 0.00184, 0.00153, 0.00157, 0.0008, 0.00076, 0.001, 0.00108, 0.00108], [0.27007, 0.23524, 0.20263, 0.192, 0.20022, 0.20978, 0.20387, 0.17524, 0.1348, 0.0986, 0.07299, 0.0565, 0.04514, 0.03714, 0.03042, 0.0252, 0.02063, 0.01692, 0.01384, 0.01159, 0.00975, 0.0079, 0.00664, 0.0055, 0.00448, 0.00384, 0.00326, 0.003, 0.00229, 0.0023, 0.00185, 0.0017, 0.0019, 0.00105, 0.00073, 0.00094]], [[0.03721, 0.02576, 0.00793, 7e-05, 0, 0, 7e-05, 0.00013, 0.00018, 0.00036, 0.0007, 0.00082, 0.0008, 0.00063, 0.00055, 0.00056, 0.00056, 0.00054, 0.00054, 0.00078, 0.00078, 0.00078, 0.00081, 0.00081, 0.00081, 0.00081, 0.00081, 0.00078, 0.00078, 0.00087, 0.00079, 0.00079, 0.00079, 0.00079, 0.00075, 0.00076], [0.08943, 0.11086, 0.13118, 0.12506, 0.08976, 0.04594, 0.0193, 0.00675, 0.00418, 0.00327, 0.00282, 0.00261, 0.00184, 0.00145, 0.0012, 0.00109, 0.00125, 0.00069, 0.0006, 0.00074, 0.00067, 0.00103, 0.00101, 0.00101, 0.00101, 0.00101, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108], [0.15229, 0.14808, 0.15124, 0.17198, 0.18914, 0.18363, 0.14898, 0.09683, 0.05676, 0.03299, 0.02236, 0.01659, 0.01343, 0.01054, 0.00885, 0.00687, 0.00567, 0.00443, 0.00339, 0.00287, 0.00242, 0.0021, 0.00168, 0.00155, 0.00171, 0.00135, 0.0011, 0.00079, 0.00075, 0.00098, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108], [0.21696, 0.19848, 0.18258, 0.1804, 0.19749, 0.2144, 0.21547, 0.18923, 0.143, 0.0957, 0.06209, 0.04222, 0.03109, 0.02489, 0.02, 0.0167, 0.01342, 0.0111, 0.00895, 0.0071, 0.00604, 0.00509, 0.00398, 0.00326, 0.0026, 0.00269, 0.00212, 0.00194, 0.00164, 0.00163, 0.00135, 0.0014, 0.00082, 0.00082, 0.00085, 0.00108], [0.24961, 0.21986, 0.17548, 0.17548, 0.18589, 0.20914, 0.22637, 0.22107, 0.18878, 0.1417, 0.10049, 0.07121, 0.05344, 0.04294, 0.03555, 0.02935, 0.02453, 0.02009, 0.01685, 0.01364, 0.01134, 0.00981, 0.00795, 0.00679, 0.00545, 0.00448, 0.0039, 0.00319, 0.00324, 0.00227, 0.00244, 0.00159, 0.00168, 0.00166, 0.00134, 0.00075]], [[0.0433, 0.03365, 0.01175, 0, 0, 0, 0, 0, 0, 0.0002, 0.0004, 0.00047, 0.00043, 0.00038, 0.00047, 0.00052, 0.00052, 0.00061, 0.00059, 0.00071, 0.00074, 0.00075, 0.0008, 0.00077, 0.00081, 0.00081, 0.00081, 0.00079, 0.00074, 0.00078, 0.00074, 0.00074, 0.00074, 0.00074, 0.00072, 0.00073], [0.08592, 0.10626, 0.13513, 0.14566, 0.12255, 0.07326, 0.03114, 0.00798, 0.00266, 0.00184, 0.00221, 0.00184, 0.00139, 0.00113, 0.00131, 0.00115, 0.00071, 0.00066, 0.00052, 0.00074, 0.0007, 0.00107, 0.00107, 0.00107, 0.00107, 0.00132, 0.00132, 0.00132, 0.00145, 0.00142, 0.00138, 0.00136, 0.00136, 0.00136, 0.00136, 0.00136], [0.14602, 0.14135, 0.14277, 0.16099, 0.18913, 0.20464, 0.19134, 0.14274, 0.08785, 0.04635, 0.0257, 0.01666, 0.01317, 0.01093, 0.00875, 0.00736, 0.00588, 0.00478, 0.00374, 0.00329, 0.00252, 0.00218, 0.00152, 0.00156, 0.00156, 0.00132, 0.00118, 0.00105, 0.00072, 0.00083, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108, 0.00108], [0.2036, 0.18865, 0.17319, 0.16893, 0.18109, 0.20692, 0.22778, 0.22426, 0.1943, 0.14216, 0.09105, 0.05473, 0.03468, 0.02501, 0.02033, 0.01692, 0.01416, 0.01163, 0.00971, 0.00826, 0.00668, 0.00536, 0.00426, 0.00376, 0.00313, 0.00237, 0.00247, 0.00182, 0.00178, 0.00139, 0.0015, 0.00123, 0.00108, 0.00084, 0.00087, 0.00085], [0.23328, 0.20751, 0.18168, 0.16615, 0.1685, 0.19574, 0.22946, 0.24806, 0.24097, 0.20305, 0.14916, 0.10057, 0.06725, 0.04906, 0.03863, 0.03228, 0.02741, 0.02296, 0.0193, 0.01617, 0.01353, 0.01136, 0.00944, 0.00767, 0.00631, 0.00537, 0.0047, 0.00396, 0.00341, 0.00293, 0.00208, 0.00222, 0.00171, 0.00181, 0.00161, 0.0016]], [[0.04939, 0.04154, 0.01557, 0, 0, 0, 0, 0, 0, 4e-05, 9e-05, 0.00012, 5e-05, 0.00013, 0.00039, 0.00047, 0.00048, 0.00069, 0.00065, 0.00063, 0.00069, 0.00071, 0.00079, 0.00074, 0.00081, 0.00081, 0.00081, 0.00081, 0.00069, 0.00069, 0.00069, 0.00069, 0.00069, 0.00069, 0.00069, 0.00069], [0.08301, 0.10146, 0.13344, 0.15773, 0.1502, 0.10755, 0.05123, 0.01135, 0.00029, 0, 0.00072, 0.00114, 0.0012, 0.00101, 0.00069, 0.00087, 0.00034, 0.0004, 0.00037, 0.00066, 0.00072, 0.00078, 0.00082, 0.00064, 0.00089, 0.00099, 0.00099, 0.00099, 0.00134, 0.00134, 0.00143, 0.00139, 0.00147, 0.00144, 0.00144, 0.00144], [0.14144, 0.13641, 0.13528, 0.14873, 0.17908, 0.20988, 0.21908, 0.18778, 0.1337, 0.07419, 0.03628, 0.01778, 0.01148, 0.00952, 0.00825, 0.00701, 0.00572, 0.0049, 0.00384, 0.00298, 0.00239, 0.0022, 0.00177, 0.00141, 0.00134, 0.0014, 0.00119, 0.00096, 0.00082, 0.00075, 0.00076, 0.00108, 0.00108, 0.00108, 0.001, 0.00091], [0.19308, 0.18077, 0.1658, 0.15932, 0.16704, 0.19044, 0.22196, 0.23777, 0.23194, 0.19594, 0.13964, 0.08401, 0.04655, 0.02727, 0.01914, 0.01562, 0.01373, 0.01175, 0.00991, 0.00827, 0.00687, 0.0057, 0.00471, 0.00381, 0.00319, 0.00257, 0.00213, 0.00185, 0.00172, 0.00155, 0.00139, 0.00124, 0.0011, 0.00088, 0.001, 0.00093], [0.21989, 0.19772, 0.17381, 0.15769, 0.15746, 0.17666, 0.21665, 0.25132, 0.26993, 0.25807, 0.21428, 0.1526, 0.09784, 0.06212, 0.04295, 0.03358, 0.02854, 0.02446, 0.02095, 0.01791, 0.01515, 0.01278, 0.01064, 0.00894, 0.00745, 0.00627, 0.00528, 0.00458, 0.00385, 0.00324, 0.00296, 0.00217, 0.00219, 0.00172, 0.00174, 0.00159]], [[0.05516, 0.05068, 0.02157, 0, 0, 0, 0, 0, 0, 0, 0, 9e-05, 5e-05, 0.00033, 0.00043, 0.00043, 0.00052, 0.00052, 0.00072, 0.00069, 0.00067, 0.00073, 0.00075, 0.00083, 0.00076, 0.00074, 0.00074, 0.0006, 0.00069, 0.00069, 0.00069, 0.00069, 0.00069, 0.00069, 0.00069, 0.00069], [0.08015, 0.09654, 0.12825, 0.16283, 0.173, 0.14352, 0.08236, 0.02124, 0, 0, 0, 0, 0.00062, 0.00062, 0.00062, 0.00041, 0.00023, 0.00043, 0.00026, 0.0006, 0.0005, 0.00046, 0.00049, 0.00047, 0.0005, 0.00084, 0.00089, 0.00106, 0.00106, 0.00106, 0.00106, 0.00128, 0.00136, 0.00136, 0.00149, 0.00144], [0.13723, 0.13193, 0.12856, 0.1389, 0.16421, 0.2025, 0.23037, 0.21707, 0.18041, 0.11623, 0.05845, 0.02347, 0.00901, 0.00572, 0.00578, 0.00533, 0.00536, 0.00437, 0.0037, 0.00297, 0.00226, 0.00206, 0.00176, 0.00119, 0.00135, 0.00118, 0.00121, 0.00084, 0.00071, 0.00087, 0.00081, 0.00056, 0.00037, 0.00048, 0.00048, 0.00055], [0.18517, 0.17444, 0.15946, 0.15147, 0.15547, 0.17248, 0.20496, 0.23246, 0.2479, 0.23593, 0.19579, 0.13278, 0.07413, 0.03589, 0.01798, 0.01206, 0.01046, 0.01006, 0.00889, 0.00789, 0.00653, 0.00565, 0.00468, 0.00393, 0.00307, 0.0026, 0.0021, 0.00175, 0.0014, 0.00146, 0.00118, 0.00105, 0.00105, 0.00087, 0.00086, 0.001], [0.20936, 0.19018, 0.16709, 0.15058, 0.14802, 0.16221, 0.19574, 0.23691, 0.27486, 0.28928, 0.27287, 0.22151, 0.15216, 0.09223, 0.05463, 0.03537, 0.02773, 0.02404, 0.02148, 0.01872, 0.01616, 0.01395, 0.01173, 0.00982, 0.00805, 0.007, 0.00612, 0.00514, 0.00424, 0.00383, 0.00316, 0.00286, 0.00211, 0.00216, 0.00189, 0.00159]]], "buchi": [[0.25, 120], [0.35, 100]], "V": 0.156, "T": 0.1086};
function delftRAO(wl, inc, fn){ const T = DELFT, lerp = (xs, x) => { if (x <= xs[0]) return [0, 0, 0]; if (x >= xs[xs.length - 1]) return [xs.length - 1, xs.length - 1, 0]; let i = 0; while (x > xs[i + 1]) i++; return [i, i + 1, (x - xs[i]) / (xs[i + 1] - xs[i])]; };
  const f = fn < 0.2 ? fn / 0.2 : 1, h = Math.max(100, Math.min(180, inc)), g = inc < 100 ? (inc - 90) / 10 : 1;
  const [a0, a1, ta] = lerp(T.fn, Math.min(0.45, Math.max(0.2, fn))), [b0, b1, tb] = lerp(T.hd, h), [c0, c1, tc] = lerp(T.wl, wl);
  const v = (i, j) => T.r[i][j][c0] * (1 - tc) + T.r[i][j][c1] * tc, w = i => v(i, b0) * (1 - tb) + v(i, b1) * tb;
  return (w(a0) * (1 - ta) + w(a1) * ta) * f * g; }
function onde88(S, W){
  const h = S.h * D2R, d = W.dir * D2R, ct = Math.sin(h) * Math.sin(d) + Math.cos(h) * Math.cos(d), sp = S.x * Math.sin(d) - S.y * Math.cos(d);
  const vol = BOAT.mass / BOAT.rhoW, Le = V88.LWL * Math.abs(ct); let F = 0, eta = 0;
  for (const c of W.comps){ const ph = c.k * (sp - c.c * W.t) + c.ph, z = c.k * Le / 2, sinc = z > 1e-6 ? Math.sin(z) / z : 1;
    F += BOAT.rhoW * 9.81 * vol * c.a * c.k * sinc * Math.sin(ph); eta += c.a * Math.cos(ph); }
  const fr = Math.max(0, V88.f45 * (-ct) / Math.cos(45 * D2R));
  /* 13 dic, variante D: resistenza in piu' dal metodo di Delft (F196) per lo scafo ILCA, componente per componente: Raw = somma RAO(lambda/L, angolo, Fn) * rho g L a^2;
     angolo d'incidenza = acos(ct), ct coseno fra prua e verso delle onde (180 = onde di prua; 13 dic: nel primo lancio acos(-ct), segno sbagliato, freno in poppa); sotto 100 gradi cala a zero a 90 (IPOTESI, come il coseno di prima); Fn fra 0,20 e 0,45, sotto 0,20 scalata con Fn/0,20 (IPOTESI). */
  const inc = Math.acos(Math.max(-1, Math.min(1, ct))) / D2R, fn = Math.abs(S.u) / Math.sqrt(9.81 * V88.LWL); let Rw = 0;
  if (inc > 90) for (const c of W.comps) Rw += delftRAO(2 * Math.PI / c.k / V88.LWL, inc, fn) * BOAT.rhoW * 9.81 * V88.LWL * c.a * c.a;
  Rw *= Math.sign(S.u);
  return [F * ct, Rw, eta];
}

/* Passo F: come onde88, ma ogni componente con la sua direzione (c.d); restituisce anche la spinta di traverso (prima scartata). */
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

function step(S, C, E, dt){
  const h = S.h * D2R;
  const fwd = [Math.sin(h), -Math.cos(h)], stbd = [Math.cos(h), Math.sin(h)];
  // vento reale (vettore verso cui soffia)
  const tdir = (E.twd + 180) * D2R, tw = [Math.sin(tdir) * E.tws, -Math.cos(tdir) * E.tws];
  // velocità barca: avanti + scarroccio
  const wv88 = E.onde && V88F.on ? acqua88(S, E.onde) : null;
  const bv = [fwd[0] * S.u + stbd[0] * S.vl, fwd[1] * S.u + stbd[1] * S.vl];
  const bg = wv88 ? [bv[0] + wv88[0], bv[1] + wv88[1]] : bv; if (wv88) S.vg = bg;
  const aw = [tw[0] - bg[0], tw[1] - bg[1]];
  const aws = Math.hypot(aw[0], aw[1]);
  const awFrom = norm360(Math.atan2(-aw[0], aw[1]) / D2R); // direzione DA cui arriva
  const awa = norm180(awFrom - S.h);                         // + = vento da dritta
  const A = Math.abs(awa);
  // boma: limitato dalla scotta, il vento lo spinge sottovento
  const sheetMax = BOAT.minBoom + C.sheet * (BOAT.maxBoom - BOAT.minBoom); // anche cazzata a ferro la randa non sta a 0°
  const boom = Math.min(sheetMax, Math.max(0, A - 2));
  const alpha = A - boom;
  const ch = Math.cos((S.heel || 0) * D2R);
  const q = 0.5 * BOAT.rho * BOAT.sailArea * aws * aws * ch; // la vela inclinata prende meno vento
  const lf = Math.max(0, Math.min(1, (A - BOAT.luffA0) / BOAT.luffW)); // vento apparente troppo stretto: la vela si sgonfia (angolo morto)
  if (S.flat === undefined) S.flat = 1; const [cl84, cd84] = vela84(alpha, A, lf, S.flat, S.tw84 || 0); const L = q * cl84, Dg = q * cd84; // vela che sbatte: più resistenza
  let push = null; // boma spinto (1b): forza e momento della vela a collo, nel riferimento della barca (x avanti, y a dritta)
  if (C.push){
    if (!S.pushSide) S.pushSide = S.boomSide;
    const p = S.pushSide, b = BOMA2.angle * D2R, f = [-Math.cos(awa * D2R), -Math.sin(awa * D2R)]; // f: dove va l'aria
    let n = [p * Math.sin(b), Math.cos(b)]; // normale alla vela, girata dalla parte verso cui la spinge il vento
    const fn = f[0] * n[0] + f[1] * n[1]; if (fn < 0) n = [-n[0], -n[1]];
    const al = Math.asin(Math.min(1, Math.abs(fn))) / D2R, CN = V84.k0 * (CL(al) * Math.cos(al * D2R) + CD(al) * Math.sin(al * D2R));
    const Fx = q * CN * n[0], Fy = q * CN * n[1], xc = BOMA2.xMast - BOMA2.dCE * Math.cos(b), yc = p * BOMA2.dCE * Math.sin(b);
    push = { Fx, Fy, M: xc * Fy - yc * Fx }; // M > 0: la prua va a dritta
  } else if (S.pushSide) S.pushSide = 0;
  const drive = push ? push.Fx : L * Math.sin(A * D2R) - Dg * Math.cos(A * D2R);
  const side = push ? push.Fy * (awa >= 0 ? -1 : 1) : L * Math.cos(A * D2R) + Dg * Math.sin(A * D2R); // spinge sottovento (col boma spinto può essere negativa)
  const pala = S.u >= RUD2.uMin && !push, a2 = pala ? rud2Alpha(S, C.tiller) : 0; // pala: il timone che stalla (sopra uMin e senza boma spinto)
  const rud = pala ? 0 : C.tiller * BOAT.maxRudder; // con la pala la barra conta solo attraverso a2
  const app84 = V84.app[0] + (V84.app[1] - V84.app[0]) * Math.max(0, Math.min(1, (Math.abs(norm180(E.twd - S.h)) - V84.dw[0]) / (V84.dw[1] - V84.dw[0])));
  const res = hullDrag(S.u, app84) * (S.u < 0 ? BOAT.backDrag : 1) +
              (pala ? RUD2.dragK * S.u * S.u * Math.sin(Math.abs(a2) * D2R) ** 2 :
              BOAT.rudderDragK * S.u * Math.abs(S.u) * Math.sin(Math.abs(rud) * D2R) ** 2);
  const heelDrag = 1 + Math.pow(Math.abs(S.heel || 0) / 30, 2) * 0.6;
  // 1.0.11: resistenza indotta, Delft (Day 2017, eq. 15) Ri = Fh² / (π·½ρ·V²·TE²), con u² + 0,4 come nello scarroccio: a bassa velocità la deriva non regge
  // la spinta laterale e la formula pura fermerebbe la barca (docs/archivio/PROPOSTA-BOLINA.md §3). TE costante: in Delft cala sbandando e cambia col Froude.
  const Ri = BOAT.TE > 0 ? side * side * S.u * Math.abs(S.u) / (Math.PI * 0.5 * BOAT.rhoW * BOAT.TE * BOAT.TE * (S.u * S.u + 0.1) ** 2) : 0;
  const o88 = E.onde ? (V88F.on ? onde88f(S, E.onde) : onde88(S, E.onde)) : null; if (o88){ S.fOnda = o88[0]; S.rOnda = o88[1]; S.eta = o88[2]; }
  S.u += (drive - res * heelDrag - Ri + (o88 ? o88[0] - o88[1] : 0)) / BOAT.mass * dt;
  // 1.0.8: nessun tetto all'indietro (docs/archivio/PROPOSTA-RETROMARCIA.md): vela che sbatte contro la resistenza della tabella, la stessa della marcia avanti
  // scarroccio: la deriva resiste molto, meno a bassa velocità
  const leewardSign = awa >= 0 ? -1 : 1; // vento da dritta -> scarroccia verso sinistra
  const latTarget = leewardSign * side / (DERIVA2.q * Math.sqrt(S.u * S.u + DERIVA2.u0 * DERIVA2.u0));
  S.vl += (Math.max(-0.8, Math.min(0.8, latTarget)) - S.vl) * Math.min(1, dt * 2);
  if (o88 && o88.length > 3) S.vl += o88[3] / BOAT.mass * dt;
  // sbandamento: momento sbandante della vela contro timoniere sporto fuori e forma dello scafo
  S.heel = S.heel || 0; S.heelRate = S.heelRate || 0; S.hike = S.hike === undefined ? 0.2 : S.hike;
  const phi = S.heel * D2R;
  const mHeel = side * (BOAT.zCE - V84.zH * (S.tw84 || 0)) * Math.cos(phi);
  const rmMax = BOAT.sailorMass * 9.81 * BOAT.hikeArm;
  if (S.tw84 === undefined) S.tw84 = 0; /* vela piatta e svergolata col timoniere al limite (Day 2.3-2.4): insieme fino a 0,6 e 0,186, poi svergola ancora fino a 1 */
  const pieno84 = Math.max(1, Math.abs(side) / Math.max(0.3, ch) / S.flat), av84 = rmMax + V84.k08 + forma84(V84.hT), tb84 = svergola84;
  const f84 = Math.max(V84.flMin, Math.min(1, av84 / (pieno84 * (BOAT.zCE - V84.zH * tb84(S.flat)))));
  const t84 = f84 > V84.flMin + 1e-9 ? tb84(f84) : Math.max(V84.tw, Math.min(1, (BOAT.zCE - av84 / (V84.flMin * pieno84)) / V84.zH));
  const k84 = Math.min(1, dt / V84.flTau); S.flat += (f84 - S.flat) * k84; S.tw84 += (t84 - S.tw84) * k84;
  const hikeTarget = Math.max(0, Math.min(1, (mHeel - V84.k08) / rmMax)); // punta a tenere la barca quasi piatta
  S.hike += (hikeTarget - S.hike) * Math.min(1, dt / 0.9); // il timoniere reagisce con un certo ritardo
  const mRight = rmMax * S.hike * Math.cos(phi) + forma84(S.heel);
  const acc = (mHeel - mRight) / BOAT.rollI - BOAT.rollDamp / BOAT.rollI * S.heelRate;
  S.heelRate += acc * dt;
  S.heel += S.heelRate / D2R * dt;
  if (pala){ // la forza della pala (che stalla oltre stallA) contro lo smorzamento dello scafo
    const F = Math.max(-RUD2.stallA, Math.min(RUD2.stallA, a2)) * D2R;
    const V2 = S.u * S.u + (S.r * D2R * RUD2.xR) ** 2;
    S.r += -RUD2.yawG * (V2 * F + S.u * RUD2.yawRho * S.r * D2R) * dt / D2R;
    // 1.0.46: barca orziera sbandando (docs/archivio/PROPOSTA-ORZIERA-1B.md): F4 eq. 6, la spinta applicata al centro velico spostato sottovento
    // di zCE·sin(sbandamento) fa girare verso il vento; nullo a barca dritta, sbandata sopravento poggia. Lo scafo che orza da solo è fuori (F4 non dà numeri).
    S.r += (awa >= 0 ? 1 : -1) * drive * BOAT.zCE * Math.sin(phi) / RUD2.Izz * dt / D2R;
    S.r /= 1 + RUD2.hullKq / RUD2.Izz * Math.abs(S.r * D2R) * dt; // forma che non inverte mai il verso della rotazione
    S.stall = Math.abs(a2) > RUD2.stallA;
  } else {
  S.stall = false;
  // virata: la barra a dritta porta la pala a sinistra -> la prua gira a sinistra
  let rTarget = -(S.u / BOAT.turnLen) * Math.sin(rud * D2R) / D2R; // gradi/s
  // barca ferma nel vento: la prua poggia da sola
  if (A < BOAT.ironsA && Math.abs(S.u) < BOAT.ironsU) rTarget += (awa >= 0 ? -1 : 1) * BOAT.ironsYaw * (1 - Math.abs(S.u) / BOAT.ironsU);
  if (push) rTarget += Math.sign(push.M) * Math.sqrt(Math.abs(push.M) / BOMA2.Kq) / D2R; // boma spinto: la vela fa girare la barca
  S.r += (rTarget - S.r) * Math.min(1, dt * BOAT.yawK);
  }
  S.h = norm360(S.h + S.r * dt);
  S.x += bg[0] * dt; S.y += bg[1] * dt;
  // 1.0.71 (docs/PROPOSTA-BOMA-IN-POPPA.md, osservazione 63): con il vento apparente quasi esattamente da poppa il segno di awa oscilla (onde, assetto) e il boma saltellava da un lato all'altro;
  // ora il lato cambia solo se il vento apparente è passato oltre BOOM_ISTERESI gradi da dietro. Il lato del boma non entra nelle forze (solo disegno, lato della scuffia, lato del peso dell'equipaggio).
  const latoBoma = awa >= 0 ? -1 : 1; // -1: boma a sinistra
  S.boomSide = push ? S.pushSide : (S.boomSide && latoBoma !== S.boomSide && A > 180 - BOOM_ISTERESI) ? S.boomSide : latoBoma;
  S.boom = push ? BOMA2.angle : boom;
  S.pushing = !!push;
  return { heel: S.heel, hike: S.hike, awa, aws, alpha, awFrom, drive, side, twa: norm180(E.twd - S.h), leeway: Math.atan2(S.vl, Math.max(0.3, Math.abs(S.u))) / D2R };
}
