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
const BOOM_ISTERESI = 35; /* 1.3.68 (voce 86, docs/PROPOSTA-STRAPOGGIO-86.md): strapoggio fino a 35 gradi di vento apparente oltre la poppa (circa 15 di vento vero) col boma dal suo lato. IPOTESI di Claude: Magnander F120/F124 misura la stessa spinta fino a 190 gradi apparenti; Schutt F109 nelle S arriva a circa 40 gradi apparenti. Prima prova con 20: a 195 gradi veri strambava ancora (scelto dopo, dichiarato); era 5 */ // 1.0.71: gradi da dietro (vento apparente a ±180°) entro i quali il boma tiene il lato che aveva; ipotesi nostra, nessuna fonte (docs/PROPOSTA-BOMA-IN-POPPA.md)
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
const V84 = { a1: 19, w1: 7, riMax: 0.15, orc: [[0, 0, 0.043], [7, 0.862, 0.026], [9, 1.052, 0.023], [12, 1.164, 0.023], [28, 1.347, 0.033]], a0: 1, w: 10, par: 0.105, ki: 1 / (Math.PI * 6.1), b1: 40, b2: 60, k0: 7.0 / 7.92, fg: 0.08, cdn: 1.32,
  gz: [[0, 0], [4.5, 0.083], [9, 0.145], [13.5, 0.19], [18, 0.223], [22.5, 0.247], [25, 0.263], [30, 0.263], [35, 0.252], [40, 0.24], [45, 0.212], [50, 0.185], [55, 0.15], [60, 0.115], [70, 0.046], [76, 0], [90, -0.05]], k08: 32, flMin: 0.6, flTau: 1.5, hT: 3, tw: 0.186, zH: 1.867, app: [0.0049, 0.0026], dw: [100, 140] };
/* 1.3.60: smorzamento della resistenza indotta: 0,1 di Day (fig. 11, barca in movimento) solo sopra 1,5 m/s; da ferma 0,3, con una rampa fra 0,3 e 1,5 m/s.
   TARATURA (R1 e R3 di docs/PROPOSTA-RIPARTENZA.md): con 0,1 anche da ferma la deriva frenava quanto spingeva la vela cazzata e la barca restava a 0,4 nodi. */
/* 1.3.61 (docs/PROPOSTA-BARCA-1-3-61.md): angolo morto, la portanza ORC si spegne col vento apparente fra a1 = 19 e 26 gradi (TARATURA, voce 90: il valore
   piu' severo che lascia Day e Binns entro 1 punto); tetto della resistenza indotta riMax = 0,15 della forza laterale (teoria della deriva, 7-15%). */
/* 1.3.63 (voce 89, docs/PROPOSTA-STARE-FERMI-M.md): a0 da 0 a 1 grado. Il boma libero sta a 2 gradi dal vento apparente (boom = A - 2): con a0 = 0 la vela
   che sbatte portava ancora il 20% e la barca ferma a 45 gradi andava avanti. TARATURA scelta DOPO la prova: la proposta diceva 2, ma con 2 la bolina a 22 nodi
   perdeva il 7,4% di VMG; con 1 la barca ferma va indietro come la 1b (-0,94 contro -0,86 nodi a 45 gradi con 10 nodi) e a 22 nodi perde il 3,6%. Nessuna fonte. */
const rif84 = u => 0.1 + 0.2 * (1 - Math.max(0, Math.min(1, (Math.abs(u) - 0.3) / 1.2)));
function tab84(T, x, c){ if (x <= T[0][0]) return T[0][c]; for (let i = 1; i < T.length; i++) if (x <= T[i][0]) return T[i - 1][c] + (T[i][c] - T[i - 1][c]) * (x - T[i - 1][0]) / (T[i][0] - T[i - 1][0]); return T[T.length - 1][c]; }
const liscio84 = t => { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); };
const svergola84 = fl => V84.tw * (1 - fl) / (1 - V84.flMin);
function forma84(h){ return Math.sign(h) * 9.81 * BOAT.mass * tab84(V84.gz, Math.abs(h), 1); }
/* 1.3.65 (voce 93, docs/PROPOSTA-LASCO-93.md): forma della forza normale di una piastra dopo lo stallo, divisa per quella a 90 gradi, dalle regressioni
   misurate in canale ad acqua (piastra di allungamento 6, Re 20 000-50 000, da 0 a 110 gradi; arXiv 2302.09602, eq. 10 e 11): cresce sempre da 30 a 90 gradi.
   Prima, fra 45 e 65 gradi, la vela della barca dava meno forza (0,92 contro 1,32 a 90): al lasco, lascando un poco una vela troppo cazzata, la barca rallentava. */
function cnPiastra(al){ const a = Math.min(90, al), cl = -0.44 * Math.exp(-0.47 * a) + 1.19 * Math.sin((1.74 * a + 20) * D2R), cd = 1.04 + Math.sin((1.72 * a - 70) * D2R);
  return (cl * Math.cos(a * D2R) + cd * Math.sin(a * D2R)) / 2.0423; }
/* 1.4.75 (voce 219, docs/PROPOSTA-VOCE-219.md §13-14): la vela oltre lo stallo dalle misure in galleria del vento. Prima la portanza non scendeva mai sotto 0,49: col vento da dietro la vela cazzata
   spingeva quasi come quella aperta, e dal traverso alla bolina larga frenava troppo. STALLO: [incidenza, portanza, resistenza] sulla tela del gioco, a meta' fra Magnander (F124) e Masuyama e Tatano (F214, fig. 9, 11 e 16):
   le due gallerie non concordano sulla direzione della forza (circa 9 gradi), la via di mezzo e' una scelta nostra. Oltre 110 gradi la forza resta 1,25, girata di 8,75 gradi rispetto alla perpendicolare alla vela;
   oltre 120 cala con la forma della piastra vista dalla balumina (cnPiastra) e negli ultimi 10 gradi va a zero (IPOTESI). Fra 24 e 30 gradi d'incidenza passaggio liscio dalla vela di prima: in F214 il massimo e' a 26-27 (prima prova da 20: toglieva portanza dove F214 la misura, e a 90-105 gradi dal vento la barca planava piu' tardi) */
const STALLO = [[30,0.98,0.4],[35,0.95,0.47],[40,0.954,0.595],[45,0.954,0.705],[50,0.911,0.801],[55,0.854,0.892],[60,0.789,0.975],[65,0.712,1.055],[70,0.618,1.113],[75,0.514,1.154],[80,0.405,1.189],[85,0.297,1.215],[90,0.192,1.24],[95,0.081,1.246],[100,-0.03,1.255],[105,-0.135,1.243],[110,-0.244,1.229]];
function stallo219(al){ if (al <= 110) return [tab84(STALLO, al, 1), tab84(STALLO, al, 2)]; const cn = 1.25 * Math.min(1, cnPiastra(180 - al) / cnPiastra(60)) * Math.min(1, (180 - al) / 10), d = (al - 8.75) * D2R; return [cn * Math.cos(d), cn * Math.sin(d)]; }
/* 1.4.76 (voce 219 §16, V1): incidenza a cui la scotta automatica tiene la randa: 17 gradi fino a 45 apparenti, 20 da 60, passaggio lineare. A 17 fissi, col vento di fianco e al lasco,
   la randa restava circa 3 gradi troppo aperta. I rivali restano a 17 col loro errore (js/regate.js, sheetFor): in 360 regate per barca coi 20 gradi non arrivavano prima. 20 e' il meglio della Deriva del gioco (F214 mette il massimo a 26-27); nel Fiocco, con l'equipaggio al limite (S.flat sotto 1),
   conviene lascare: i 3 gradi in piu' spariscono fra S.flat 1 e 0,8. 45, 60 e 0,8 sono scelte nostre (sperimentale/voce-219/incidenza_passaggio.txt e incidenza_limite.txt) */
const incRanda = (A, S) => 17 + 3 * Math.min(1, Math.max(0, (A - 45) / 15)) * (S.fiocco && S.flat !== undefined ? Math.min(1, Math.max(0, (S.flat - 0.8) / 0.2)) : 1), bomaAuto = (A, S) => Math.max(BOAT.minBoom, A - incRanda(A, S));
/* 1.5.11 (voce 202, docs/PROPOSTA-VOCE-202.md): la base della randa tenuta dal giocatore (S.base, da 0 lasca a 1 tesa; js/tesabase.js). Senza S.base niente cambia.
   toglie: portanza della randa tolta dalla base tutta tesa (0,4 fra randa piena e piatta per il 56% della superficie nel terzo basso: conto nostro, un massimo); lasca, la randa non diventa piu' piatta di 0,6 + 0,22.
   frena, da: base lasca e barca sbandata oltre da gradi, resistenza in piu' (per radiante, sui 12,7 m²). Il valore e' scelto sulle prove, il piu' piccolo con margine che non fa andare piu' forte della barca di sempre oltre il 3% (sperimentale/voce-202/) */
/* 1.5.16 (docs/PROPOSTA-VOCE-202.md §12-13, Ale e Massimo). Di bolina, fra 9 e 14 nodi di vento apparente (vento), poco a poco: la base tesa non toglie piu' spinta e quella lasca frena (bolina, sulla superficie della randa); finisce fra 70 e 90 gradi dal vento vero (largo).
   In poppa, da 135 a 155 gradi dal vento vero (giu), la base tesa toglie la quota poppa alla forza della randa. Le fonti dicono il verso (F274, F276) e nessun numero: valori nostri, scelti sul banco */
const TESA = { toglie: 0.22, frena: 0.15, da: 3, bolina: 0.03, vento: [9, 14], largo: [70, 90], poppa: 0.14, giu: [135, 155] };
const tesaMin = S => S.base === undefined ? V84.flMin : V84.flMin + TESA.toglie * (1 - S.base), tesaMax = S => S.base === undefined ? 1 : 1 - TESA.toglie * S.base, tesaPiatta = S => S.base === undefined ? 1 : 1 - TESA.toglie * S.base * (1 - S.baseB); /* la randa sta fra questi due valori di piattezza */
function vela84(al, A, lf, fl, tw, gb = 1){ const V = V84, k0 = V.k0, t = liscio84((A - V.b1) / (V.b2 - V.b1)), r = Math.max(0, Math.min(1, (al - V.a0) / V.w)), be = Math.min(28, al + 7);
  const cl1 = (al <= 19 ? tab84(V.orc, be, 1) : CL(al) * 1.347 / 1.35) * r * fl * liscio84((A - (BOAT.a1 || V.a1)) / V.w1);
  const cd1 = (al <= 19 ? tab84(V.orc, be, 2) : 0.033 + 1.15 * (Math.sin(al * D2R) ** 2 - Math.sin(19 * D2R) ** 2)) + V.par + cl1 * cl1 * ((1 + 8 * tw * tw) * V.ki + 0.005);
  const cd0 = CD(al) * k0 + (V.cdn - CD(90) * k0) * liscio84((al - 60) / 30), sb = al < 6 ? (V.fg + (0.2 * k0 - V.fg) * t) * (1 - al / 6) : 0;
  let cl2 = CL(al) * lf * k0 * gb, cd2 = cd0; /* 1.3.65 (voce 93): fra lo stallo e 90 gradi la forza normale non scende sotto cdn per la forma della piastra (cnPiastra) */
  if (al > 20 && al <= 90){ const cn = cl2 * Math.cos(al * D2R) + cd2 * Math.sin(al * D2R), mn = V.cdn * cnPiastra(al); if (cn > 1e-9 && cn < mn){ cl2 *= mn / cn; cd2 *= mn / cn; } }
  const cl = cl1 * (1 - t) + cl2 * t, cd = cd1 * (1 - t) + cd2 * t + sb; if (al <= 24) return [cl, cd];
  const w = liscio84((al - 24) / 6), R = stallo219(al); /* la vela appiattita (fl) porta meno anche in stallo, come prima: di bolina del tutto, col vento largo no */
  return [cl * (1 - w) + R[0] * (fl * (1 - t) + gb * t) * w, cd * (1 - w) + R[1] * w]; }

/* 1.4.86 (voce 222, docs/PROPOSTA-VOCE-222.md §24; dalla 1.4.87 anche nel Fiocco). spinta: quota del colpo di prima (GYBE_KICK), che con 12 nodi valeva 3-4 secondi di tutta la forza della vela. Dopo una strambata a vela aperta, per T secondi e in proporzione a quanto era aperto il boma (S.strT, S.strG: li scrive colpoBoma in js/gioco.js).
   acqua: altezza del boma sull'acqua diviso la sua lunghezza; cent: altezza in metri del peso sopra la deriva. Stime nostre, nessuna misurata */
const STRAMBATA = { spinta: 0.25, T: 5, acqua: 0.25, cent: 0.7 };
// state: {x,y,h,u,r,boomSide,boom}  controls: {sheet 0..1, tiller -1..1 (+ = barra a dritta)}  env: {twd (da), tws m/s}
function step(S, C, E, dt){
  const h = S.h * D2R;
  const fwd = [Math.sin(h), -Math.cos(h)], stbd = [Math.cos(h), Math.sin(h)];
  // vento reale (vettore verso cui soffia)
  const tdir = (E.twd + 180) * D2R, tw = [Math.sin(tdir) * E.tws, -Math.cos(tdir) * E.tws];
  // velocità barca: avanti + scarroccio
  const bv = [fwd[0] * S.u + stbd[0] * S.vl, fwd[1] * S.u + stbd[1] * S.vl];
  const aw = [tw[0] - bv[0], tw[1] - bv[1]];
  const aws = Math.hypot(aw[0], aw[1]);
  const awFrom = norm360(Math.atan2(-aw[0], aw[1]) / D2R); // direzione DA cui arriva
  const awa = norm180(awFrom - S.h);                         // + = vento da dritta
  const A = Math.abs(awa);
  // boma: limitato dalla scotta, il vento lo spinge sottovento
  const sheetMax = BOAT.minBoom + C.sheet * (BOAT.maxBoom - BOAT.minBoom); // anche cazzata a ferro la randa non sta a 0°
  const dopoColpo = S.strT > 0; if (dopoColpo) S.strT -= dt; /* 1.4.86 (voce 222 §24): i secondi dopo una strambata a vela aperta */
  const inAcqua = dopoColpo ? Math.asin(Math.min(1, STRAMBATA.acqua / Math.max(1e-6, Math.tan(Math.min(89, Math.max(0, S.heel)) * D2R)))) / D2R : 90; /* a barca sbandata la punta del boma tocca l'acqua: la vela non si apre oltre e non si scarica */
  const boom = Math.min(sheetMax, dopoColpo ? 90 - (90 - inAcqua) * S.strG : 90, Math.max(0, A - 2));
  const alpha = A - boom;
  const ch = Math.cos((S.heel || 0) * D2R);
  const q = 0.5 * BOAT.rho * BOAT.sailArea * aws * aws * ch; // la vela inclinata prende meno vento
  const lf = Math.max(0, Math.min(1, (A - BOAT.luffA0) / BOAT.luffW)); // vento apparente troppo stretto: la vela si sgonfia (angolo morto)
  if (S.flat === undefined) S.flat = 1; const [cl84, cd84] = vela84(alpha, A, lf, S.flat, S.tw84 || 0, tesaMax(S)); let L = q * cl84, Dg = q * cd84;
  if (S.base !== undefined){ const w = Math.abs(norm180(E.twd - S.h)), ra = (v, [a, b]) => liscio84((v - a) / (b - a)), giu = 1 - TESA.poppa * S.base * ra(w, TESA.giu); S.baseB = ra(aws * 1.943844, TESA.vento) * (1 - ra(w, TESA.largo)); L *= giu; Dg = Dg * giu + q * TESA.bolina * (1 - S.base) * S.baseB; }
  if (C.fiocco){ const J = C.fiocco(S, C, A, aws, ch, lf, L, Dg); L += J.L; Dg += J.D; } /* 1.4.47: il fiocco della barca a due (js/fiocco.js); senza, niente cambia */ // vela che sbatte: più resistenza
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
  const res = (BOAT.hullF ? BOAT.hullF(S.u) : hullDrag(S.u, app84)) * /* 1.4.47: scafo della barca a due (js/fiocco.js) */ (S.u < 0 ? BOAT.backDrag : 1) +
              (pala ? (BOAT.frenoVir ? RUD2.dragK * (S.u * S.u + (S.r * D2R * RUD2.xR) ** 2) * Math.max(0, Math.sin(a2 * D2R) * Math.sin(C.tiller * RUD2.maxRudder * D2R)) : /* 1.4.62 (voce 200, solo la barca a due): la forza della pala tira indietro per il seno dell'angolo della barra; dritti e' uguale a prima; mai in avanti (limite nostro) */
              RUD2.dragK * S.u * S.u * Math.sin(Math.abs(a2) * D2R) ** 2) :
              BOAT.rudderDragK * S.u * Math.abs(S.u) * Math.sin(Math.abs(rud) * D2R) ** 2);
  const heelDrag = 1 + Math.pow(Math.abs(S.heel || 0) / 30, 2) * 0.6;
  // 1.0.11: resistenza indotta, Delft (Day 2017, eq. 15) Ri = Fh² / (π·½ρ·V²·TE²), con u² + 0,4 come nello scarroccio: a bassa velocità la deriva non regge
  // la spinta laterale e la formula pura fermerebbe la barca (docs/archivio/PROPOSTA-BOLINA.md §3). TE costante: in Delft cala sbandando e cambia col Froude.
  const latD = BOAT.frenoVir ? side + BOAT.mass * S.u * S.r * D2R * (awa >= 0 ? 1 : -1) : side; /* 1.4.62 (voce 200, solo la barca a due): la deriva regge anche la forza che piega la rotta, massa per velocita' per rotazione */
  const Ri = BOAT.TE > 0 ? latD * latD * S.u * Math.abs(S.u) / (Math.PI * 0.5 * BOAT.rhoW * BOAT.TE * BOAT.TE * (S.u * S.u + rif84(S.u)) ** 2) : 0;
  const RiC = Math.sign(Ri) * Math.min(Math.abs(Ri), V84.riMax * Math.abs(latD)); /* 1.3.61: tetto della resistenza indotta (docs/PROPOSTA-BARCA-1-3-61.md) */
  /* 1.5.6 (voce 230, solo la barca a due, docs/PROPOSTA-VOCE-230.md): girando la barca scivola di lato e si porta dietro l'acqua attorno a scafo, deriva e pala: nella frenata pesa insieme alla barca (Masuyama e Fukasawa 2011, F266, eq. 3 e 10).
     vLat: velocita' di lato, positiva sottovento, dalla stessa formula della resistenza indotta, anche all'indietro. Dritti e' zero */
  const vLat = BOAT.acquaLat ? latD * Math.abs(S.u) / (Math.PI * 0.5 * BOAT.rhoW * BOAT.TE * BOAT.TE * (S.u * S.u + rif84(S.u))) : 0;
  const frenoAcqua = BOAT.acquaLat ? BOAT.acquaLat * vLat * S.r * D2R * (awa >= 0 ? 1 : -1) : 0;
  S.u += (drive - res * heelDrag - RiC - frenoAcqua) / BOAT.mass * dt;
  // 1.0.8: nessun tetto all'indietro (docs/archivio/PROPOSTA-RETROMARCIA.md): vela che sbatte contro la resistenza della tabella, la stessa della marcia avanti
  // scarroccio: la deriva resiste molto, meno a bassa velocità
  const leewardSign = awa >= 0 ? -1 : 1; // vento da dritta -> scarroccia verso sinistra
  const latTarget = leewardSign * side / (DERIVA2.q * Math.sqrt(S.u * S.u + DERIVA2.u0 * DERIVA2.u0));
  S.vl += (Math.max(-0.8, Math.min(0.8, latTarget)) - S.vl) * Math.min(1, dt * 2);
  // sbandamento: momento sbandante della vela contro timoniere sporto fuori e forma dello scafo
  S.heel = S.heel || 0; S.heelRate = S.heelRate || 0; S.hike = S.hike === undefined ? 0.2 : S.hike;
  if (BOAT.passaPeso){ /* 1.4.54 (voce 200, solo la barca a due): quando il vento passa dall'altra parte cambia il lato sottovento, non la barca: sbandamento e peso cambiano segno (peso negativo: ancora sul bordo vecchio) */
    if (S.latoV && S.latoV !== leewardSign){ S.heel = -S.heel; S.heelRate = -S.heelRate; S.hike = -S.hike; if (S.hikeP !== undefined) S.hikeP = -S.hikeP; }
    S.latoV = leewardSign; }
  const phi = S.heel * D2R;
  const zH84 = V84.zH * (BOAT.quotaRanda || 1); /* 1.4.53: nella barca a due si svergola solo la randa (js/fiocco.js) */
  const mHeel = side * (BOAT.zCE - zH84 * (S.tw84 || 0)) * Math.cos(phi);
  const rmMax = BOAT.sailorMass * 9.81 * BOAT.hikeArm;
  if (S.tw84 === undefined) S.tw84 = 0; /* vela piatta e svergolata col timoniere al limite (Day 2.3-2.4): insieme fino a 0,6 e 0,186, poi svergola ancora fino a 1 */
  const pieno84 = Math.max(1, Math.abs(side) / Math.max(0.3, ch) / S.flat), av84 = rmMax + V84.k08 + forma84(V84.hT), tb84 = svergola84;
  const flGiu = tesaMin(S), f84 = Math.max(flGiu, Math.min(tesaPiatta(S), av84 / (pieno84 * (BOAT.zCE - zH84 * tb84(S.flat)))));
  let t84 = f84 > flGiu + 1e-9 ? tb84(f84) : Math.max(V84.tw, Math.min(1, (BOAT.zCE - av84 / (V84.flMin * pieno84)) / zH84));
  const k84 = Math.min(1, dt / V84.flTau); if (BOAT.riduci) t84 = BOAT.riduci(S, t84, k84, av84, Math.abs(side) / Math.max(0.3, ch) * (BOAT.zCE - zH84 * S.tw84)); /* 1.4.53: la barca a due riduce tutte le vele insieme */ S.flat += (f84 - S.flat) * k84; S.tw84 += (t84 - S.tw84) * k84;
  const hikeTarget = Math.max(0, Math.min(1, BOAT.fuori ? Math.max((mHeel - V84.k08) / rmMax, (S.heel - BOAT.fuori[0]) / (BOAT.fuori[1] - BOAT.fuori[0])) : (mHeel - V84.k08) / rmMax)); // punta a tenere la barca quasi piatta
  const orza = !!BOAT.passaPeso && A < BOAT.passaDa && S.u > BOAT.passaU && S.r * (awa >= 0 ? 1 : -1) > BOAT.passaR;
  if (BOAT.passaPeso) S.passaVia = orza && (!!S.passaVia || S.hike > 0 && A / Math.abs(S.r) <= S.hike * BOAT.passaPeso / 2); /* 1.4.85 (voce 222): l'equipaggio parte in tempo per essere al centro quando passa il vento, non prima, e li' aspetta */
  if (S.passaVia) S.hike = Math.max(Math.min(S.hike, 0), S.hike - dt * 2 / BOAT.passaPeso); /* 1.4.54: orzando, l'equipaggio comincia a passare un attimo prima del vento */
  else if (BOAT.passaPeso && S.hike < 0) S.hike = Math.min(0, S.hike + dt * 2 / BOAT.passaPeso); /* 1.4.54: l'equipaggio passa di la' */
  else S.hike += (hikeTarget - S.hike) * Math.min(1, dt / (BOAT.hikeIn && hikeTarget < S.hike ? BOAT.hikeIn : 0.9)); // il timoniere reagisce con un certo ritardo; hikeIn (1.4.51): rientro piu' svelto, solo la barca a due (js/fiocco.js)
  let peso = S.hike;
  if (S.hikeP !== undefined){ /* 1.5.7 (voce 228, solo il giocatore nella barca a due): strambata senza chiamare, il prodiere (meta' del peso) resta dov'era per S.ritT secondi, poi passa anche lui */
    if (S.ritT > 0) S.ritT -= dt; else S.hikeP += dt * 2 / BOAT.passaPeso;
    if (S.hikeP >= S.hike && !(S.ritT > 0)) S.hikeP = undefined; else peso = (S.hike + Math.min(S.hikeP, S.hike)) / 2; }
  if (S.pesoP !== undefined) peso = (1 - S.pesoQ) * peso - S.pesoQ * S.pesoP * leewardSign; /* 1.5.10 (voce 229, js/prodiere.js): il peso del prodiere lo sposta il giocatore; pesoP da -1 (tutto fuori a sinistra) a 1 (a dritta), pesoQ la sua quota */
  const mRight = rmMax * peso * Math.cos(phi) + forma84(S.heel);
  const mCurva = dopoColpo ? BOAT.mass * S.u * S.r * D2R * (awa >= 0 ? 1 : -1) * STRAMBATA.cent * S.strG * Math.cos(phi) : 0; /* 1.4.86: chi orza di colpo si inclina in fuori (forza centrifuga) */
  const acc = (mHeel + mCurva - mRight) / BOAT.rollI - BOAT.rollDamp / BOAT.rollI * S.heelRate;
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
  S.x += bv[0] * dt; S.y += bv[1] * dt;
  // 1.0.71 (docs/PROPOSTA-BOMA-IN-POPPA.md, osservazione 63): con il vento apparente quasi esattamente da poppa il segno di awa oscilla (onde, assetto) e il boma saltellava da un lato all'altro;
  // ora il lato cambia solo se il vento apparente è passato oltre BOOM_ISTERESI gradi da dietro. Il lato del boma non entra nelle forze (solo disegno, lato della scuffia, lato del peso dell'equipaggio).
  const latoBoma = awa >= 0 ? -1 : 1; // -1: boma a sinistra
  /* 1.3.68 (voce 86): il margine cresce con l'apertura del boma: 5 gradi col boma sotto i 45 (strambata controllata, come prima), fino a BOOM_ISTERESI col boma tutto fuori
     (strapoggio). Chi vuole strambare cazza e il boma passa subito; chi lo tiene aperto puo' scendere oltre la poppa. */
  const ister = 5 + (BOOM_ISTERESI - 5) * Math.max(0, Math.min(1, (sheetMax - 45) / (BOAT.maxBoom - 45)));
  S.boomSide = push ? S.pushSide : (S.boomSide && latoBoma !== S.boomSide && A > 180 - ister) ? S.boomSide : latoBoma;
  S.boom = push ? BOMA2.angle : boom;
  S.pushing = !!push;
  return { heel: S.heel, hike: S.hike, awa, aws, alpha, awFrom, drive, side, twa: norm180(E.twd - S.h), leeway: Math.atan2(S.vl, Math.max(0.3, Math.abs(S.u))) / D2R };
}
