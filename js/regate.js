// Scuola di vela, regate.js — Fantasma e regate: avversari, partenza, contatti, classifica, disegno della regata.
// Dalla 1.0.3 il gioco è diviso in file caricati in ordine da index.html (script classici, variabili condivise): vedi docs/archivio/PROPOSTA-DIVISIONE-CODICE.md.
  // ======================================================================
  // FANTASMA E REGATE
  // ======================================================================
  // ---- fantasma ----
  let ghosts;
  const loadGhosts = () => { try { ghosts = JSON.parse(MEMORIA.getItem(GHOST_STORE) || "{}"); } catch(e){ ghosts = {}; } };
  loadGhosts();
  const saveGhosts = () => { if (LAB) return; try { MEMORIA.setItem(GHOST_STORE, JSON.stringify(ghosts)); } catch(e){} };
  if (OLD_M.some(k => progress.best[k] || progress.clean[k] || ghosts[k])){ OLD_M.forEach(k => { delete progress.best[k]; delete progress.clean[k]; delete ghosts[k]; }); saveProgress(); saveGhosts(); wipeNote = true; } // 0.19, nessuna migrazione
  // coordinate "del vento": il vento arriva sempre da -y; così il fantasma vale con qualsiasi direzione del vento
  const toWF = (x, y) => { const th = -env.twd * D2R; return [x * Math.cos(th) - y * Math.sin(th), x * Math.sin(th) + y * Math.cos(th)]; };
  const fromWF = (x, y) => { const th = env.twd * D2R; return [x * Math.cos(th) - y * Math.sin(th), x * Math.sin(th) + y * Math.cos(th)]; };
  const rec = { key: null, samples: [], t: 0, acc: 0 };
  function recStart(key){ rec.key = key; rec.samples = []; rec.acc = 1; }
  function recSample(t, dt){
    if (!rec.key) return;
    rec.acc += dt; if (rec.acc < 0.2) return; rec.acc = 0;
    const [wx, wy] = toWF(S.x, S.y);
    rec.samples.push([+t.toFixed(2), +wx.toFixed(1), +wy.toFixed(1), Math.round(norm360(S.h - env.twd)), Math.round(S.dispBoom), Math.round(S.capsized ? 0 : S.heel)]);
    if (rec.samples.length > 6000) rec.key = null; // oltre 20 minuti non si registra
  }
  function recSave(){ if (rec.key && rec.samples.length > 5){ ghosts[rec.key] = rec.samples; saveGhosts(); } }
  function ghostAt(key, t, g = ghosts[key]){ /* voce 126: g = una rotta data (il fantasma dell'amico nella finale) */
    if (!g || !g.length || t < g[0][0] || t > g[g.length - 1][0] + 3) return null;
    let i = 0; while (i < g.length - 2 && g[i + 1][0] < t) i++;
    const a = g[i], b = g[Math.min(i + 1, g.length - 1)], f = b[0] > a[0] ? clamp((t - a[0]) / (b[0] - a[0]), 0, 1) : 0;
    const L = (p, q) => p + (q - p) * f, La = (p, q) => p + norm180(q - p) * f;
    const [x, y] = fromWF(L(a[1], b[1]), L(a[2], b[2]));
    const boom = L(a[4], b[4]);
    return { x, y, h: norm360(La(a[3], b[3]) + env.twd), heel: L(a[5], b[5]), hike: 0.5, boomSide: sgn(boom), dispBoom: boom, boom: Math.abs(boom), capsized: false };
  }

  // ---- altre barche: disegno e scia ----
  // disegna un'altra barca riusando drawBoat (scambia per un attimo lo stato globale)
  function drawOther(bs, inf, tiller, alpha){
    const s0 = S, i0 = info, t0 = ctl.tiller, g0 = geo;
    S = bs; info = inf; ctl.tiller = tiller;
    ctx.save(); ctx.globalAlpha = alpha;
    try { drawBoat(); } finally { ctx.restore(); S = s0; info = i0; ctl.tiller = t0; geo = g0; }
  }
  function drawWakeOf(wk, u, maxAge = 6, alpha = 0.6){ // di default la scia degli avversari; il giocatore la chiede di 8 s e più marcata (js/disegno.js)
    ctx.lineWidth = 0.12;
    for (const side of [-1, 1]){
      ctx.beginPath(); let started = false;
      for (let i = wk.length - 1; i >= 0; i--){
        const w = wk[i], age = simTime - w.t; if (age > maxAge) break;
        const sp = 0.35 + age * 0.35, x = w.x + w.nx * sp * side, y = w.y + w.ny * sp * side;
        started ? ctx.lineTo(x, y) : ctx.moveTo(x, y); started = true;
      }
      ctx.strokeStyle = colors.foam; ctx.globalAlpha = Math.min(1, Math.abs(u) / 2) * alpha; ctx.stroke(); ctx.globalAlpha = 1;
    }
    if (wk.length && wk[wk.length - 1].k !== undefined) drawSchiuma(wk, maxAge); /* voce 175: solo la scia del giocatore ha la spinta */
  }
  function drawSchiuma(wk, maxAge){ /* voce 175 (docs/PROPOSTA-VOCE-175.md): dove la barca accelerava la scia e' piu' bianca e larga; disegno, non calcolo */
    ctx.lineCap = "round";
    for (let i = wk.length - 1; i > 0; i--){
      const w = wk[i], q = wk[i - 1], age = simTime - w.t; if (age > maxAge) break;
      const k = Math.min(w.k || 0, q.k || 0); if (k < 0.05) continue;
      const f = k * (1 - age / maxAge);
      for (const side of [-1, 1]){
        const sp = 0.35 + age * 0.35, sq = 0.35 + (simTime - q.t) * 0.35;
        ctx.strokeStyle = "rgba(255,255,255," + (0.75 * f).toFixed(3) + ")"; ctx.lineWidth = 0.12 + 0.35 * f;
        ctx.beginPath(); ctx.moveTo(w.x + w.nx * sp * side, w.y + w.ny * sp * side); ctx.lineTo(q.x + q.nx * sq * side, q.y + q.ny * sq * side); ctx.stroke();
      }
    }
  }

  // ---- regate: elenco, posizioni di partenza, avvio, boe da puntare ----
  const RACES = [
    { title: "Regata a bastone", desc: "Tre avversari, vento costante: partenza, bolina, poppa, arrivo.", wind: 0, tws: 10, gusts: 0 },
    { title: "Regata nelle raffiche", desc: "Tre avversari e vento rafficato: chi legge meglio l'acqua vince.", wind: 225, tws: 12, gusts: 1 },
    // 1.0.28 (docs/archivio/PROPOSTA-SALTI-VENTO.md): bolina di 300 m, salti di vento; resta fuori da meriti e carriera
    { title: "Regata nei salti di vento", where: "salti di vento", desc: "Bolina di 300 m e vento che gira: vira sugli scarsi, o va verso la rotazione.", wind: 0, tws: 10, gusts: 0, up: 300, shifts: true, scuola: false, precedenze: true },
    // 1.0.61 (docs/PROPOSTA-LIVELLO-2A.md, fetta 1): livello 2a, due giri al posto dei 15 s per il giocatore; resta fuori da meriti e carriera
    { title: "Regata con i giri di penalità", where: "giri di penalità", desc: "Due giri per un contatto con colpa, uno se tocchi una boa; bandiere sulla giuria.", wind: 0, tws: 10, gusts: 0, giri: true, segnali: true, scuola: false, precedenze: true }
  ];
  // le prime due regate (stessi indici: le altre, con scuola: false, stanno in fondo); carriera e meriti contano solo queste. Fino alla 1.0.78 erano le regate
  // della barca dell'1a; dalla pulizia del codice (docs/PROPOSTA-PULIZIA-CODICE.md) c'è una barca sola, e menu e carriera si rifanno con la scuola
  // precedenze: l'introduzione spiega chi cede (fino alla 1.0.78 la frase c'era nelle regate dell'1b; bastone e raffiche restano senza, perché il riquadro
  // a 1360x650 sforerebbe di 35-88 px: docs/PROPOSTA-PULIZIA-CODICE.md; i testi si rifanno con le lezioni della scuola)
  const RACES_CARRIERA = RACES.filter(rc => rc.scuola !== false);
  let LINE_HALF = 35; const MARK_UP = 140; /* 1.4.64 (voce 210): con piu' di 6 barche la linea si allunga, 70/6 m a barca (startRace) */
  // 1.3.26 (voce 63, docs/PROPOSTA-PERCORSO-LUNGO.md; via di Ale del 20 nov): regate lunghe in Deriva (torneo, stagione, finale), bolina del bastone e lato del triangolo in metri,
  // misurati col pilota per 9-11 minuti (semi 1-10 di scelta, 101-110 di conferma: mediane 10,3 e 10,0 min). Accese per chi gioca; con #collaudo spente, finché i collaudi
  // scritti per le regate corte non sono adattati (__sv.lungo = true le accende: tests/collaudo_percorso_lungo.py, tests/misura_percorso_lungo.py)
  /* 1.4.46, voce 191 P1: col vento leggero la bolina sopra il cancello si accorcia, perche' il primo arrivi entro 21,6 minuti (18 piu' il 20%); il lato piu' lungo che ci sta, scelto sui semi 191301-191400 (giro 50231531134): 6 nodi 360 m (primo mediano 20,3 min), 7 nodi 440 m (21,2), da 8 nodi in su quello di sempre (8 nodi 20,9 min) */
  let V191 = true; const LATI_LEGGERI = { 6: 360, 7: 440 };
  const latoLA2 = tws => (V191 && LATI_LEGGERI[Math.round(tws)]) || LATO_LA2;
  let LUNGO = !(location.hash === "#collaudo" || location.hash === "#collaudo-lab"), LATO_BAS = 620, LATO_TRI = 470, DISIMPEGNO = true, DISIMP_M = 50, CANCELLO = true, LATO_LA2 = 480, CANC_G = 93, CANC_W = 40, CANC_SCELTA = 60, CANC_BASSA = 4; /* voce 176 B (docs/PROPOSTA-VOCE-176.md, tappa B): nelle regate lunghe a bastone il percorso LA2 di F15 (due giri, cancello di poppa). CANC_G: cancello 93 m sopravvento alla linea (F186, 0,05 miglia); CANC_W: largo 40 m, 9,5 lunghezze (F186, F187); LATO_LA2: la bolina sopra il cancello, scelta per regate di circa 15 minuti (Ale, 12 dic); CANC_SCELTA, CANC_BASSA: a 60 m i rivali scelgono la boa piu' sottovento se e' piu' bassa di almeno 4 m, se no la piu' vicina (ipotesi nostre). CANCELLO false: come la 1.4.33 */ /* voce 176 A: boa di disimpegno nelle regate lunghe a bastone, 50 m a sinistra della boa 1 guardando il vento (F186: 50-100 m) */ /* 1.3.66 (voce 92): con la barca M le regate lunghe duravano meno di 9 minuti (bastone 560 m: 8,6-8,9 in collaudo_percorso_lungo, 9,36 sui semi 1-10); scelti 620 e 470 m sui semi 1-10 (10,26 e 9,77 min), confermati sui 101-110 in Chromium e Firefox (10,85 e 9,81). Prima: triangolo da 460 a 440 m il 21 nov: stava nella metà alta dei 9-11 minuti (10,0-11,1, in Firefox fuori fascia); riconfermato sui semi 601-610 */
  let TRI_L = 140; // 1.0.55: lato del triangolo del torneo, in metri: il più piccolo con la mediana del pilota fra 4 e 5,5 minuti (C8: 4,03 sui semi 1-20, 4,16 sui 61-80); __sv.triL serve alla misura
  const FLEET_LOOK = [
    { name: "Rossa", hull: "#E9E4DF", sail: "#F6D5D0", sailor: "#C7362F" },
    { name: "Verde", hull: "#E3EAE4", sail: "#D6EEDC", sailor: "#1F8A4C" },
    { name: "Blu",   hull: "#E1E6EE", sail: "#D5E2F6", sailor: "#2B5DB8" },
    { name: "Viola", hull: "#E6E1EC", sail: "#E4D8F2", sailor: "#6B3FA0" }, // 1.2.38 (PROPOSTA-NAZIONALE, passo 1): solo nelle regate a 6 barche
    { name: "Grigia", hull: "#E4E4E2", sail: "#DEDFDF", sailor: "#555B63" },
    /* 1.4.64 (voce 210): l'allenamento fino a 24 barche; oltre la dodicesima i colori hanno un numero */
    { name: "Arancio", hull: "#E6E6E6", sail: "#EFEFEF", sailor: "#E07A1F" }, { name: "Gialla", hull: "#E6E6E6", sail: "#EFEFEF", sailor: "#B89B00" },
    { name: "Rosa", hull: "#E6E6E6", sail: "#EFEFEF", sailor: "#D6589A" }, { name: "Turchese", hull: "#E6E6E6", sail: "#EFEFEF", sailor: "#1BA3A8" },
    { name: "Marrone", hull: "#E6E6E6", sail: "#EFEFEF", sailor: "#7A4A21" }, { name: "Nera", hull: "#E6E6E6", sail: "#EFEFEF", sailor: "#15181B" },
    ...Array.from({ length: 12 }, (_, k) => ({ name: "Barca " + (k + 13), hull: "#E6E6E6", sail: "#EFEFEF", sailor: "hsl(" + Math.round(k * 133 % 360) + ", 70%, 38%)" }))
  ];
  const AV_N = 3; // avversari di tutte le regate; il torneo a 6 barche (1.2.38) ne ha 5, presi da tor.av
  let R = null, raceIdx = 0;

  function newBoat(x, y, h){
    const twa = norm180(env.twd - h);
    const b = { x, y, h, u: 1.2, vl: 0, r: 0, boomSide: twa >= 0 ? -1 : 1, boom: 30, heel: 0, heelRate: 0, hike: 0.3,
                capsized: false, capT: 0, capSide: 1, dispBoom: 0 };
    return b;
  }
  // Posizioni di partenza casuali dietro la linea. Prima erano fisse, e il giocatore nasceva a 18 m dalla Blu
  // con le prue una contro l'altra: contatto quasi garantito, e la penalità toccava sempre a lui (mure a sinistra).
  // Vincoli: almeno START_GAP fra due barche, e nessuna coppia che si avvicini sotto START_CPA entro 25 secondi.
  const START_GAP = 20, START_CPA = 14;
  const AGGRO_OFF = 15; // metri: sotto questa distanza l'aggressiva smette di stringere (spirito della regola 16)
  const HOLD_S = -1; // in partenza si aspetta e si parte mure a dritta (precedenza): virare da fermi al via non riesce, e puntando un punto dritto controvento la barca zigzagava
  function startSpots(n, cd = opt.countdown){
    // in coordinate del vento una barca mure a sinistra (s = 1) avanza verso +x, una mure a dritta verso -x
    const ok = (a, c) => {
      const rx = c.x - a.x, ry = c.y - a.y;
      if (Math.hypot(rx, ry) < START_GAP) return false;
      const vx = c.s - a.s, vv = vx * vx;
      if (vv < 1e-6) return true;                                   // stesse mure: non si avvicinano
      const t = -(rx * vx) / vv;
      return t <= 0 || t > 25 || Math.hypot(rx + vx * t, ry) >= START_CPA;
    };
    // Dietro la linea, ma più vicini quando la preparazione è corta: risalendo si guadagna circa 1 m al secondo verso
    // la linea, e con un minuto chi nasceva lontano partiva con una ventina di secondi di ritardo contro i cinque di
    // chi nasceva vicino (misurato su 30 partenze). Le barche si piazzano una alla volta: con la banda corta quattro
    // barche a 20 m l'una dall'altra ci stanno appena, e sorteggiare tutto l'insieme in blocco riusciva troppo di rado.
    // 1.2.38: con più di 4 barche la scatola va da un capo all'altro della linea (±35 m) ed è 6 m più profonda: ripiego 0 su 1000 (era 6 su 1000)
    const vicino = cd <= 60, larga = n > 4, yMin = vicino ? 26 : 38, yMax = (vicino ? 54 : 74) + (larga ? 6 : 0), xh = larga ? LINE_HALF : 30;
    const estrai = () => ({ x: -xh + Math.random() * 2 * xh, y: yMin + Math.random() * (yMax - yMin), s: Math.random() < 0.5 ? 1 : -1 });
    for (let giro = 0; giro < 40; giro++){             // se una barca non trova posto si riparte da zero
      const P = [];
      for (let k = 0; k < n; k++){
        let p = null;
        for (let tries = 0; tries < 200 && !p; tries++){ const q = estrai(); if (P.every(o => ok(o, q))) p = q; }
        if (!p) break;
        P.push(p);
      }
      if (P.length === n) return P;
    }
    // ripiego: in fila a zigzag, distanze verificate per quattro barche (consecutive 24,4 m, alterne 40 m); 1.2.38: con più di 4 barche due file a 20 m,
    // passo di 35 m nella stessa fila (consecutive 26,6 m)
    if (n > 4) return Array.from({ length: n }, (_, k) => ({ x: -LINE_HALF + Math.floor(k / 2) * (2 * LINE_HALF / Math.max(1, Math.ceil(n / 2) - 1)) + (k % 2) * 17.5 - 8.75, y: yMin + (k % 2) * 20, s: k % 2 ? 1 : -1 }));
    return Array.from({ length: n }, (_, k) => ({ x: -30 + k * (60 / Math.max(1, n - 1)), y: yMin + (k % 2) * Math.min(14, yMax - yMin), s: k % 2 ? 1 : -1 }));
  }
  // una sola aggressiva, e solo con gli esperti: quale barca (indice nella flotta), o -1; le altre prudenti o normali
  /* 1.4.42 (voce 186, docs/PROPOSTA-ALLENAMENTO-MISTI.md): il livello e' della barca (b.liv) dove c'e' (allenamento coi rivali misti); altrove quello della regata, come prima */
  const espB = b => ((b && b.liv) || (R && R.liv)) === "esperti" ? 1 : 0;
  /* voce 186: nell'allenamento ogni rivale e' esperto o principiante a sorte, meta' e meta' (ipotesi nostra). MISTI: null = a sorte; "esperti" o "principianti" = tutti
     cosi' ma con la strada nuova (solo per la misura M2); false = com'era fino alla 1.4.41, col pulsante */
  let MISTI = null;
  /* 1.4.44 (voce 196, oss. 166): prima quanti esperti (n/2 in giu' o in su, a testa o croce), poi quali (mescolati); col livello forzato nessun numero a caso */
  const livMisti = n => { if (MISTI) return Array(n).fill(MISTI); const e = Math.floor(n / 2) + (n % 2 && Math.random() < 0.5 ? 1 : 0), L = Array.from({ length: n }, (_, k) => k < e ? "esperti" : "principianti");
    for (let i = n - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [L[i], L[j]] = [L[j], L[i]]; } return L; };
  const sorteggiaAggressiva = (liv, n = AV_N) => liv === "esperti" ? Math.floor(Math.random() * n) : -1;
  const carattere = (k, aggro) => k === aggro ? "aggressiva" : (Math.random() < 0.5 ? "prudente" : "normale");
  const CHAR_TEXT = { prudente: "prudente in partenza", normale: "normale", aggressiva: "aggressiva in partenza" }; // 1.2.35: «sta alla larga» prometteva più del codice (solo 1 s di margine in più, riga di goStart)
  const CHAR_SPIEGA = { prudente: "prudente: si lancia verso la linea un secondo più tardi, per non partire in anticipo", normale: "normale, niente di particolare",
    aggressiva: "aggressiva di carattere, ma per ora parte come una normale" }; // 1.2.35: la scheda dei rivali (osservazione di Ale del 14 nov); 1.4.15 (voce 167 A): nel torneo l'aggressiva non punta più nessuno

  /* F2.2 (sperimentale/fiocco-f2/guida_bolina.js: la guida dei rivali sulle due barche a vento fermo). FIOCCO_UP: di bolina l'angolo migliore e' in media 2 gradi piu' largo (6-14 nodi).
     Dalla 1.4.81 si chiedono gli stessi angoli d'attesa della Deriva (la prua vera resta almeno ai.up - 2, qui 2 gradi piu' larga) (prima FIOCCO_FERMA, 35 gradi: il fiocco mollato portava ancora e a 45-55 la barca andava a 1-2 nodi, voce 219 §27-28). FIOCCO_PIANTA: la barca a due riparte
     da piu' stretta, la regola «piantata» comincia 10 gradi prima, quanto la differenza fra i due angoli morti (22 e 12) */
  /* FIOCCO_CEDE: nodi sopra i quali, prima del via, si cede anche mentre si scivola a vele mollate (la barca a due scivola per 20-40 m, la Deriva per 10). FIOCCO_PIANO: nodi
     oltre i quali in avvicinamento si molla la randa. Ipotesi nostre, scelte fra cinque varianti sui semi 1-30: contatti prima del via in 150 regate 63 -> 18 (Deriva 37) */
  let FIOCCO_CEDE = 1.5, FIOCCO_PIANO = 4;
  const FIOCCO_UP = 2, FIOCCO_PIANTA = 10, FIOCCO_ABBRIVO = 40; /* m dalla linea entro cui si simula dove ci si ferma (Deriva 20): arriva piu' veloce e scivola di piu' */
  function aiParams(level){
    const r = () => Math.random();
    return level === "esperti"
      ? { up: 45 + r() * 3, down: 150 + r() * 5, trim: (r() - 0.5) * 4, gain: 18, boardMin: 35, boardMax: 90, react: 5, startM: 0.5 + (r() - 0.5) * 1 }
      : { up: 49 + r() * 5, down: 142 + r() * 8, trim: (r() - 0.5) * 12, gain: 26, boardMin: 25, boardMax: 60, react: 3, startM: 1.5 + (r() - 0.5) * 3 };
  }
  // 1.2.31 (docs/PROPOSTA-TRATTI-RIVALI.md §11-14): nel torneo ogni rivale ha due aree, partenza e bolina, sorteggiate ciascuna da sola:
  // dote (terzo migliore), media o difetto (terzo peggiore), una volta su tre. Le fasce di startM e di up e |trim| sono larghe il doppio di aiParams
  // attorno allo stesso centro (§11). Provate e tolte: le raffiche (§9), la poppa (§10-11), le manovre del timone (§13-14): non si vedevano
  const TRATTI = ["partenza", "bolina"];
  function aiTratti(level, dati){ // dati: i tratti già sorteggiati di un rivale del gruppo fisso (1.2.33)
    const r = () => Math.random(), tr = dati ? dati.slice() : TRATTI.map(() => Math.floor(r() * 3)); // 0 dote, 1 media, 2 difetto
    const u2 = a => 0.5 + ((tr[a] + r()) / 3 - 0.5) * 2; // da -0,5 (il migliore) a 1,5 (il peggiore): la fascia di aiParams va da 0 a 1
    const e = level === "esperti", segno = r() < 0.5 ? -1 : 1;
    return { up: (e ? 45 : 49) + u2(1) * (e ? 3 : 5), down: e ? 150 + r() * 5 : 142 + r() * 8, trim: segno * u2(1) * (e ? 2 : 6),
             gain: e ? 18 : 26, react: e ? 5 : 3, boardMin: e ? 35 : 25, boardMax: e ? 90 : 60, startM: Math.max(0, u2(0)) * (e ? 1 : 3), tr };
  }
  // «parte bene; di bolina va larga» (frasi senza genere: servono anche coi nomi propri, PROPOSTA-RIVALI-E-SPONSOR §12); "" per i tornei salvati prima della 1.2.31
  const TRATTI_RIGA = { partenza: ["Partenza", "parte bene", "nella media", "parte tardi"], bolina: ["Bolina", "stringe bene", "nella media", "va larga"] };
  const trattiRighe = (ai, char) => [`Prima del via: ${CHAR_SPIEGA[char]}`, ...(!ai || !ai.tr ? [] : TRATTI.map((t, i) => `${TRATTI_RIGA[t][0]}: ${TRATTI_RIGA[t][ai.tr[i] + 1]}`))].join("<br>"); // 1.2.35: sempre tutte le righe, così «nella media» dice di cosa
  // 1.2.33 (docs/PROPOSTA-RIVALI-E-SPONSOR.md §12-14): i dieci rivali del circuito zonale, inventati (ricerca nome per nome nel §12), con la riga di storia.
  // La storia dice da dove viene, mai com'è in acqua. Nel torneo se ne sorteggiano tre; i tratti di ciascuno si sorteggiano la prima volta e restano (progress.rivali)
  const RIVALI_ZONALE = [["Marta Ferraresi", "commessa, regata da tre anni"], ["Davide Lunardi", "ex canottiere, alla vela da poco"], ["Irene Moretto", "allena i bambini del suo circolo"],
    ["Tommaso Brunelli", "sedici anni, il più giovane della flotta"], ["Lucia Pavan", "in pensione, ha fatto crociera tutta la vita"], ["Nicola Serafini", "ingegnere, prende appunti dopo ogni regata"],
    ["Sara Fontana", "ha cominciato tardi, a quarant'anni"], ["Pietro Gallo", "pescatore, esce in mare tutte le mattine"], ["Elena Zanin", "studentessa di medicina, regata quando può"],
    ["Matteo Bortolin", "torna a regatare dopo dieci anni di pausa"]];
  // 1.2.39 (docs/PROPOSTA-NAZIONALE.md, passo 2): i dieci del circuito nazionale (§12), più forti: per area 4 doti, 4 medie e 2 difetti. La terza voce (1.4.95) è la storia nella prova, dove la stagione è una sola (Ale, 29 dicembre 2026)
  const RIVALI_NAZIONALE = [["Chiara Benedetti", "ha vinto il circuito zonale due anni fa", "ha vinto il circuito due anni fa"], ["Andrea Tosi", "velaio, le vele se le cuce da sé"], ["Federica Marchi", "viene dalle barche d'altura"],
    ["Luca Ravasi", "lavora in un cantiere di barche"], ["Anna Corradini", "istruttrice di vela d'estate"], ["Stefano Valli", "regata da trent'anni"],
    ["Alice Barbieri", "vent'anni, salita dal circuito zonale l'anno scorso", "vent'anni, nel circuito dall'anno scorso"], ["Giorgio Pellegrini", "si allena con un allenatore tutto l'anno"],
    ["Valentina Sartori", "viene dalla tavola a vela"], ["Riccardo Bassi", "ha fatto il servizio civile in una scuola di vela"]];
  /* 1.4.15 (voce 167 A): quanti aggressivi, prudenti e normali in ogni gruppo di dieci (ipotesi nostra: in media circa un aggressivo per flotta, come prima) */
  const CARATTERI = ["aggressiva", "prudente", "normale"];
  const MIX_CAR_ZONALE = ["aggressiva", "aggressiva", "aggressiva", "prudente", "prudente", "prudente", "normale", "normale", "normale", "normale"];
  const MIX_CAR_NAZIONALE = ["aggressiva", "aggressiva", "prudente", "prudente", "prudente", "prudente", "normale", "normale", "normale", "normale"];
  const MIX_ZONALE = [0, 0, 0, 1, 1, 1, 1, 2, 2, 2], MIX_NAZIONALE = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2]; // per area: doti (0), medie (1), difetti (2)
  const COLORI_BARCA = ["rossa", "verde", "blu", "viola", "grigia", "arancio", "gialla", "rosa", "turchese", "marrone", "nera", ...Array.from({ length: 12 }, (_, k) => "numero " + (k + 13))]; // come FLEET_LOOK
  const storiaDi = nome => { const r = [...RIVALI_ZONALE, ...RIVALI_NAZIONALE].find(r => r[0] === nome.replace(/ 2$/, "")) || []; return (diaSi() && r[2]) || r[1] || ""; };
  // il gruppo nasce tutto insieme e bilanciato (§15): per ogni area 3 doti, 4 medie e 3 difetti mescolati, così la flotta nel complesso è sempre la stessa
  // (sorteggiati uno per uno, la forza della flotta dipendeva da un solo sorteggio per tutta la carriera: arrivo +5 s sui semi 1503-1514)
  function rivaleTr(nome){ nome = nome.replace(/ 2$/, ""); /* 1.4.64: «Nome 2» ha le doti di Nome */
    const g = progress.rivali || (progress.rivali = {}), naz = RIVALI_NAZIONALE.some(r => r[0] === nome), lista = naz ? RIVALI_NAZIONALE : RIVALI_ZONALE; // 1.2.39: ogni gruppo nasce per conto suo
    if (lista.some(([n]) => !g[n] || !Array.isArray(g[n].tr))){
      const mescola = a => { for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
      const col = TRATTI.map(() => mescola((naz ? MIX_NAZIONALE : MIX_ZONALE).slice()));
      lista.forEach(([n], i) => { g[n] = { ...g[n], tr: col.map(c => c[i]) }; }); /* 1.3.37: ...g[n] tiene lo storico (st) */
    }
    if (lista.some(([n]) => !CARATTERI.includes(g[n].car))){ /* 1.4.15 (voce 167 A, docs/PROPOSTA-VOCE-167.md): il carattere della persona, per tutto il gruppo e bilanciato, una volta sola */
      /* il mescolamento ha un generatore suo, col seme dalle doti del gruppo: non consuma Math.random, così venti e numeri di guida restano quelli di prima */
      const m = (naz ? MIX_CAR_NAZIONALE : MIX_CAR_ZONALE).slice(), rnd = stRnd([...JSON.stringify(lista.map(([n]) => g[n].tr))].reduce((a, c) => Math.imul(a, 31) + c.charCodeAt(0) | 0, 7), 4);
      for (let i = m.length - 1; i > 0; i--){ const j = Math.floor(rnd() * (i + 1)); [m[i], m[j]] = [m[j], m[i]]; }
      lista.forEach(([n], i) => { g[n].car = m[i]; });
    }
    return g[nome].tr;
  }
  const rivaleCar = nome => { nome = nome.replace(/ 2$/, ""); rivaleTr(nome); return progress.rivali[nome].car; };
  /* con un amico il carattere esce dal codice con un generatore suo (stRnd(seme, 2)): gli altri sorteggi del codice (tappe, venti, doti) non cambiano */
  function carAmico(S, nome){
    const naz = RIVALI_NAZIONALE.some(r => r[0] === nome), lista = naz ? RIVALI_NAZIONALE : RIVALI_ZONALE, rnd = stRnd(S.seme, naz ? 3 : 2), m = (naz ? MIX_CAR_NAZIONALE : MIX_CAR_ZONALE).slice();
    for (let i = m.length - 1; i > 0; i--){ const j = Math.floor(rnd() * (i + 1)); [m[i], m[j]] = [m[j], m[i]]; }
    return m[lista.findIndex(r => r[0] === nome)];
  }
  const carDi = (nome, S) => S && S.gruppo ? carAmico(S, nome) : rivaleCar(nome);
  const escH = t => String(t).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const mioNome = () => nomeGet().trim() || "Tu"; // 1.2.33 (§13): vuoto vale «Tu»
  const cognome = n => / 2$/.test(n) ? n.split(" ").slice(-2).join(" ") : n.split(" ").slice(-1)[0]; /* 1.4.64: «Ferraresi 2», non «2» */
  const avNome = (T, n) => (T.av[n] && T.av[n].nome) || FLEET_LOOK[n].name; // nei tornei salvati senza nomi restano i colori
  const avNomeBarca = (T, n) => T.av[n] && T.av[n].nome ? T.av[n].nome + " (barca " + COLORI_BARCA[n] + ")" : "la " + FLEET_LOOK[n].name;
  const laN = (b, M) => FLEET_LOOK.some(l => l.name === b.name) ? (M ? "La " : "la ") + b.name : b.name; // «la Rossa», ma «Marta Ferraresi»
  // es (1.2.1, meccanismo B di docs/PROPOSTA-ESERCIZI-REGOLAMENTO-E-PARTENZE.md): la regata è l'esercizio di un passo di lezione. es = { def, lezione, passo, esito }:
  // def.regata (indice in RACES), def.cd (preparazione, s), def.avversari, def.boa (stato di partenza: [dx, dy, gradi dal vento] attorno alla boa, coordinate del vento,
  // regata già partita), def.linea (1.2.2, stato di partenza: [dx, dy, gradi dal vento, velocità m/s] dal centro della linea, dy > 0 dietro; vela tutta lascata), def.obiettivo (riga del pannello), def.brief, def.fatto(R, me) e def.fallito(R, me) (l'obiettivo, separato dallo stato di partenza).
  // Un esercizio non salva niente: niente record, fantasma, piazzamenti, regate fatte né registrazioni automatiche.
  function startRace(i, wind, es){
    rivChiudi(); /* 1.4.20: con la moviola (o la rotta ottimale) ancora aperta la regata nuova partiva bloccata, «reading 't'» */
    mode = "race"; raceIdx = i; showCards("race"); regReset();
    if (i === "a") tor = allen; /* 1.3.51: l'allenamento, una regata del torneo da sola; il torneo salvato (progress.torneo) non si tocca */
    const rc = i === "t" || i === "a" ? torRc() : RACES[i], liv = es ? es.def.avversari || "nessuno" : rc.tor ? tor.liv : opt.aiLevel; // "t": la regata del torneo in corso (torneo dell'1b)
    const fio = !!rc.fiocco; misureBarca(fio ? FIOCCO.barca.length : BOAT.length); /* F2.2: la regata del Fiocco, tutti con la barca a due */
    const cd = es ? (es.def.boa ? 0 : es.def.cd) : rc.ins ? 0 : opt.countdown; /* rc.ins, rc.tp, rc.unGiro, rc.versoG: solo la tappa di prova (js/tappa.js, voce 224); rc.versoG dalla 1.5.2 anche nella stagione di prova (js/posti.js) */
    setWhere(es ? "Esercizio: " + LESSONS[es.lezione].name : stagTp(rc.tp) ? "Stagione" : rc.tp ? "Tappa di prova" : rc.fiocco ? "Fiocco · regata" : rc.all ? "Allenamento" : rc.tor ? "Torneo" : "Regata: " + (rc.where || rc.title)); // 1.0.48: titolo corto nel pannello, perché «Regata: Regata nei salti di vento» andava a capo (check di Ale)
    env.twd = wind === undefined ? rc.wind : wind; env.tws = rc.tws / KN;
    curMarks = [];
    const nAv = rc.tor ? tor.av.length : AV_N, flotta = FLEET_LOOK.slice(0, nAv); // 1.2.38: 5 avversari solo nel torneo a 6 barche
    LINE_HALF = nAv + 1 > 6 ? 35 * (nAv + 1) / 6 : 35; /* 1.4.64 (voce 210): 70/6 m a barca oltre le 6 barche */
    const spots = startSpots(liv === "nessuno" ? 1 : 1 + nAv, cd);
    const up = rc.up || MARK_UP, tri = !!rc.tri; // tri: triangolo equilatero di lato up, due boe (1.0.55)
    if (es && es.def.boa){ const [dx, dy, a] = es.def.boa; spots[0] = { x: dx, y: -up + dy, s: Math.sign(a), a: Math.abs(a) }; } // 1.2.1: si parte vicino alla boa, a regata già partita
    if (es && es.def.linea){ const [dx, dy, a] = es.def.linea; spots[0] = { x: dx, y: dy, s: Math.sign(a), a: Math.abs(a) }; } // 1.2.2: si parte dietro la linea, in un punto dato
    const [px, py] = fromWF(spots[0].x, spots[0].y);
    freshState(px, py, norm360(env.twd + spots[0].s * (spots[0].a || 90)), 0.35);
    if (fio){ S.fiocco = true; S.farfalla = false; S.fiLato = 0; S.fioccoAuto = true; ctl.jib = 0.3; info = passoBarca(S, ctl, local, 0); }
    S.cerchio = es && es.def.cerchio ? { x: px, y: py, r: es.def.cerchio } : null; /* 1.3.58 (voce 27) */
    if (es && es.def.linea){ S.u = es.def.linea[3]; ctl.sheet = 1; info = step(S, ctl, local, 0); } // 1.2.2 (C2): ferma, con la vela tutta lascata che sbatte
    CALI = CALI_FORZA !== null ? CALI_FORZA : !!rc.tor; /* 1.4.2 (voce 137, tappa 1): i cali nell'allenamento; 1.4.7 (par. 17, Ale 6 dic): anche nel torneo, coi rivali che non li evitano; valgono solo nelle regate lunghe (gustZona) */
    setGusts(rc.gusts, !!rc.tor, !!rc.lungo);
    giornataPesca(rc); /* voce 171 */
    if (rc.shifts){ const u = giornata ? 0 : Math.random(); setShifts((giornata ? giornata === "gira" : rc.versoG === undefined ? u < 1 / 3 : !!rc.versoG) ? "pers" : "osc"); } // un salto persistente una regata su tre; 1.5.2: versoG anche nelle regate corte
    /* voce 171 (docs/PROPOSTA-VENTO-VERO.md): nelle regate lunghe la mezza oscillazione va da 60-75 s a 105-145 s (fonti: periodo 3,5-8 minuti; bolina di 620 m); ampiezza com'era */
    if (SALTI_LENTI && rc.shifts && rc.lungo && shiftSt){ const h0 = shiftSt.H, k = (105 + (h0 - 60) / 15 * 40) / h0; shiftSt.H *= k; shiftSt.d *= k; shiftSt.t *= k; shiftDeg = stepShift(shiftSt, 0, Math.random); }
    giornataSalti(); if (rc.versoG && shiftSt) shiftSt.rate = rc.versoG * Math.abs(shiftSt.rate);
    if (es && es.def.salto){ setShifts("pers"); shiftSt.rate = es.def.salto; shiftSt.drift = 0; shiftDeg = stepShift(shiftSt, 0, Math.random); } /* 1.3.45 (voce 79): esercizio della lezione 11, vento persistente che gira a destra a def.salto gradi al secondo */
    const [pinX, pinY] = fromWF(-LINE_HALF, 0), [cbX, cbY] = fromWF(LINE_HALF, 0), [mX, mY] = fromWF(0, -up), [cX, cY] = fromWF(0, 0);
    R = { cd, t: -cd, phase: "pre", es: es || null, liv, /* 1.3.54: il livello vero, per la registrazione */ up, tri, tor: !!rc.tor, all: !!rc.all, fiocco: fio, r1516: !es && (!!rc.tor || rc.scuola === false), prec: {}, /* r1516 (1.3.10): regole 15 e 16, solo nelle regate di Deriva */ ombra: OMBRA && !!rc.tor, punti: !!rc.tor && !rc.giri, rotta: !es && (!!rc.tor || rc.scuola === false), giri: !!rc.giri, segnali: !!rc.segnali, need: 0, done: 0, base: 0, giro: null, giroDir: 0, pin: { x: pinX, y: pinY }, cb: { x: cbX, y: cbY }, mark: { x: mX, y: mY, out: env.twd }, center: { x: cX, y: cY },
          boats: [], contacts: {}, penList: [], signals: new Set(), doneAt: null, v214: !!(rc.all && rc.v214) }; if (rc.all && rc.prot) R.prot = protNuovo(); /* 1.4.89 (voce 223) */
    R.marks = [R.mark]; // le boe nell'ordine del giro, tutte da lasciare a sinistra; il bastone ne ha una
    if (tri){ const [m2x, m2y] = fromWF(-0.866 * up, -0.5 * up); R.marks.push({ x: m2x, y: m2y, out: norm360(env.twd - 90) }); } // a sinistra guardando il vento: i lati al lasco sono a 120° dal vento
    if (!tri && rc.lungo && DISIMPEGNO && !es){ const [ox, oy] = fromWF(-DISIMP_M, -up); R.marks.push({ x: ox, y: oy, out: norm360(env.twd - 45) }); R.dis = true; }
    if (R.dis && CANCELLO && !rc.unGiro){ const g = [-1, 1].map(s => { const [x, y] = fromWF(s * CANC_W / 2, -CANC_G); return { x, y, out: norm360(env.twd + 180), sb: s < 0 }; }), [gx, gy] = fromWF(0, -CANC_G); /* voce 176 B: percorso LA2, partenza - 1 - 1a - cancello - 1 - 1a - arrivo; la boa di sinistra (guardando il vento) si lascia a dritta (2s), quella di destra a sinistra (2p) */
      R.canc = { x: gx, y: gy, out: norm360(env.twd + 180), g }; R.marks.push(R.canc, R.marks[0], R.marks[1]); } /* voce 176 A: si arriva da destra e si scende in poppa, l'esterno della curva e' a nord-ovest */
    campoApri(); /* 1.4.12 (voce 165): raffiche e cali su tutto il campo (js/gioco.js) */
    const me = { me: true, name: "Tu", S, ctl, info: null, wake, leg: 0, ocs: false, pen: 0, fin: null, prevWY: spots[0].y };
    if (rc.tor) me.name = mioNome(); // 1.2.33
    R.boats.push(me);
    if (es && es.def.boa){ R.phase = "race"; me.leg = 1; }
    const slots = (nAv > 5 ? Array.from({ length: nAv }, (_, k) => -0.8 * LINE_HALF + k * 1.6 * LINE_HALF / (nAv - 1)) : nAv > 3 ? [-28, -14, 0, 14, 28].slice(0, nAv) : [-24, 2, 24]).sort(() => Math.random() - 0.5); /* 1.4.64: oltre 6 barche ogni tanti metri uguali fra +-80% della mezza linea, come a 6 */
    const aggro = sorteggiaAggressiva(liv, nAv);
    (liv === "nessuno" ? [] : flotta).forEach((look, k) => {
      const spot = spots[k + 1];
      const [x, y] = fromWF(spot.x, spot.y);
      const bs = newBoat(x, y, norm360(env.twd + spot.s * 90)); if (fio) bs.fiocco = true;
      Object.assign(bs, { hullColor: look.hull, sailColor: look.sail, sailorColor: look.sailor });
      const b = { me: false, name: look.name, sigla: look.name.replace(/ /g, ""), /* 1.4.64: «Barca13», la registrazione separa i campi con gli spazi */ S: bs, ctl: { sheet: 0.4, tiller: 0 }, info: null, wake: [], wakeT: 0, leg: 0, ocs: false, pen: 0, fin: null,
                  prevWY: spot.y, rOff: Math.random() * 6, ai: aiParams(liv), side: 1, boardT: 0, boardMax: 40, startX: slots[k] + (Math.random() - 0.5) * 6,
                  char: carattere(k, aggro) };
      if (rc.tor) Object.assign(b, { ai: { ...tor.av[k].ai }, char: tor.av[k].char, ...(tor.av[k].liv ? { liv: tor.av[k].liv } : {}), /* 1.4.42 (voce 186) */ name: avNome(tor, k), etich: tor.av[k].nome ? cognome(tor.av[k].nome) : look.name }); // nel torneo la flotta resta la stessa per tutta la serie; 1.2.33: col nome, in acqua il cognome
      if (fio) b.ai.up += FIOCCO_UP;
      fioccoRivale(bs, b.ctl, null); b.info = passoBarca(bs, b.ctl, env, 0); bs.dispBoom = bs.boomSide * bs.boom;
      R.boats.push(b);
    });
    if (rc.tor && liv !== "nessuno"){ const m = marcaScelta(tor); R.marca = m + 1; if (m >= 0) R.boats[m + 1].marca = true; } /* 1.3.50: marcatura nell'ultima regata */
    if (es) rec.key = null; else recStart(recK("r" + i) + "b"); // senza chiave il fantasma non si salva (recSave)
    errPulisci(); rivReset(); rotReset(); // 1.2.28: via il vecchio riquadro d'errore; 1.2.22: registrazione del vento per la rotta ottimale (js/rotta.js)
    $("rTitle").textContent = es ? "Esercizio: " + LESSONS[es.lezione].steps[es.passo].title : rc.title;
    R.brief = es ? es.def.brief : introRegata(rc, liv);
    $("rDone").hidden = true; $("rTor").hidden = true; finShow();
    $("rRestart").hidden = rc.tor && !rc.all || !!rc.tp; $("rWind").hidden = (rc.tor && !rc.all) || !!es || !!rc.tp; $("rRet").hidden = !rc.tor || !!rc.all && rc.tp !== "r1" && rc.tp !== "r2"; $("rTor").textContent = $("finTor").textContent = rc.tp ? "Avanti" : "Classifica del torneo"; $("cdSel").parentElement.hidden = !!rc.ins || stagTp(rc.tp); if (rc.ins) rc.tp === "nuo" ? nuoInsegui() : tpInsegui(rc.ins); /* 1.3.51: nell'allenamento si ricomincia e si cambia vento */ $("rLez").hidden = !es; $("aiLevel").parentElement.hidden = rc.tor;
    $("rObj").hidden = !es; $("rObj").textContent = es ? es.def.obiettivo : ""; $("race").classList.toggle("es", !!es);
    setControls([], true, true); setHud(3); $("hint").hidden = !opt.hint;
    showBrief($("rTitle").textContent, R.brief, true);
  }

  // il testo che si legge prima della regata (dopo la creazione delle barche: dice i caratteri degli avversari)
  /* 1.4.63 (voce 209, oss. 187, Ale: «metterei cosa trovo nella regata che sto per fare»): una riga per cosa, solo cio' che c'e' in questa regata. Bandiere, precedenze e partenza
     le spiegano le lezioni, cali e cono d'ombra la lezione 8 e il glossario. Solo le due regate della Scuola, che si corrono prima delle lezioni sulle partenze, dicono anche come si parte */
  function introRegata(rc, liv){
    const L = [], scuola = rc.scuola !== false && !rc.tor, riv = R.boats.filter(b => !b.me), gira = rc.shifts ? "oscilla di una dozzina di gradi ogni " + (rc.lungo && SALTI_LENTI ? "quattro" : "due") + " minuti circa, oppure gira sempre dalla stessa parte" : "";
    const m = rc.tp === "nuo" ? nuoInsRiga() : rc.ins ? tpInsRiga() : rc.tor ? marcaRiga() : ""; if (m) L.push(m.trim());
    L.push("Vento: da " + cardName(env.twd) + ", " + rc.tws + " nodi" + (rc.gusts ? " in media, con raffiche" + (CALI && rc.lungo ? " e cali" : "") : "") + "; " + (giornata ? GIORNATA_T[giornata] : gira || "non gira") + ".");
    L.push("Percorso: " + (rc.tri ? "triangolo, boa 1, boa 2 e arrivo" : R.canc ? "due giri: bolina, disimpegno (" + DISIMP_M + " m più a sinistra), cancello, bolina, disimpegno, arrivo" : R.dis ? "boa di bolina, boa di disimpegno e arrivo" : "boa di bolina" + (R.up !== MARK_UP ? " a " + R.up + " m" : "") + " e arrivo") +
      " sulla linea di partenza. " + (rc.tri || R.canc || R.dis ? "Le boe si lasciano a sinistra" : "La boa si lascia a sinistra") + (R.canc ? "; al cancello passi in mezzo e giri quella che ti conviene" : "") + ".");
    if (scuola) L.push("Partenza: allo zero devi essere dietro la linea, già pronto a cazzare. Se la tagli prima, torna dietro e riparti.");
    if (riv.length || rc.giri) L.push("Penalità: per un contatto con colpa " + (rc.giri ? "due giri, per una boa toccata uno. Se arrivi senza averli fatti sei squalificato" : rc.tor ? penPt() + " in più sul punteggio" : "15 secondi") + ".");
    if (rc.tor && !rc.ins && rc.tp !== "benS" /* 1.5.4: conta solo il posto */) L.push("Punti: 1 al primo, 2 al secondo e così via, " + torDnf() + " a chi non arriva entro metà del tempo della prima, contato dal suo arrivo.");
    L.push(!riv.length ? "Rivali: nessuno. Dalla seconda regata gareggi contro il fantasma del tuo record." : "Rivali: " + riv.length + (rc.tor ? "" : ". " + riv.map(b => b.name + " " + CHAR_TEXT[b.char]).join(", ")) + ".");
    if (riv.length && R.r1516) L.push("Regole: valgono anche la 15, la 16 e la 18 (lezioni 24 e 25)" + (R.ombra ? "; c'è il cono d'ombra delle vele" : "") + ".");
    if (R.fiocco) L.push("Fiocco: lo regola il prodiere. E chiama la strambata, F farfalla in poppa, C a collo.");
    return L.join("\n");
  }

  // obiettivo attuale della barca: lo usano la freccia fuori schermo, il rilevamento del pannello e il tasto vista
  function goal(){
    if (mode === "race") return R && R.boats[0].fin === null && !R.boats[0].dnf ? targetOf(R.boats[0]) : null;
    if (mode === "mission") return S.finished ? null : curMarks[S.markIdx];
    if (mode === "lesson") return S.lessonMark && !S.markReached ? S.lessonMark : null;
    return null; // navigazione libera: nessun obiettivo
  }
  // Cambia b.rp (punto di passaggio alla boa) e la chiamano anche classifica e disegno: i cambi dipendono solo dalla posizione,
  // quindi chiamarla più volte nello stesso istante non cambia la regata (misurato nella 1.0.1: 160 regate, stessi arrivi al bit).
  /* voce 176 B: la boa del lato di b; al cancello quella scelta (rivali) o la piu' vicina. Senza cancello e' R.marks[b.leg - 1] */
  function mkOf(b){ const m = R.marks[b.leg - 1]; if (!m || !m.g) return m;
    return m.g[b.gk !== undefined ? b.gk : Math.hypot(b.S.x - m.g[1].x, b.S.y - m.g[1].y) < Math.hypot(b.S.x - m.g[0].x, b.S.y - m.g[0].y) ? 1 : 0]; }
  function cancScelta(b, gm){ /* voce 176 B: la boa del cancello piu' sottovento nel vento che sente la barca, se lo e' di almeno CANC_BASSA m; se no la piu' vicina */
    const w = windOf(b) * D2R, ux = -Math.sin(w), uy = Math.cos(w), p = gm.g.map(m => (m.x - gm.x) * ux + (m.y - gm.y) * uy);
    if (Math.abs(p[0] - p[1]) >= CANC_BASSA) return p[1] > p[0] ? 1 : 0;
    return Math.hypot(b.S.x - gm.g[1].x, b.S.y - gm.g[1].y) < Math.hypot(b.S.x - gm.g[0].x, b.S.y - gm.g[0].y) ? 1 : 0;
  }
  function targetOf(b){
    if (b.leg === 0 || b.ocs){
      if (b.ocs){ const [x, y] = fromWF(0, 20); return { x, y, kind: "line" }; }
      if (!b.me && R.t >= 0){ // dopo il segnale: un punto oltre la linea, davanti alla barca
        const bx = toWF(b.S.x, b.S.y)[0], [x, y] = fromWF(clamp(bx * 0.6, -LINE_HALF + 8, LINE_HALF - 8), -25); return { x, y, kind: "line" };
      }
      const [x, y] = fromWF(b.me ? 0 : b.startX, 0); return { x, y, kind: "line" };
    }
    if (b.leg <= R.marks.length){
      if (b.me) return { ...R.marks[b.leg - 1], kind: "mark" };
      const gm = R.marks[b.leg - 1];
      if (gm.g){ /* voce 176 B: al cancello si punta il centro; a CANC_SCELTA m si sceglie la boa e la si gira coi tre punti della boa 1 ruotati di 180 gradi (2p) o specchiati (2s) */
        const [wx, wy] = toWF(b.S.x, b.S.y);
        if (b.gk === undefined && Math.hypot(b.S.x - gm.x, b.S.y - gm.y) < CANC_SCELTA) b.gk = cancScelta(b, gm);
        if (b.gk === undefined) return { x: gm.x, y: gm.y, kind: "mark" };
        const m = gm.g[b.gk], [mx, my] = toWF(m.x, m.y), sg = b.gk ? 1 : -1, o = b.rOff;
        const P = [[-sg * (9 + o), 3], [sg * (16 + o), 10 + o * 0.5], [sg * 10, -14]].map(([dx, dy]) => [mx + dx, my + dy]), near = (k, r) => Math.hypot(wx - P[k][0], wy - P[k][1]) < r;
        if (!b.gPass && wy > my && sg * (wx - mx) > 4 && b.rp !== 2) b.rp = 2; /* fuori dal cancello senza esserci passata in mezzo: si torna sopra e si rientra. 13 dic (revisore): solo sotto la linea del cancello; prima scattava anche in P2, sopra, e il bersaglio rimbalzava fra P0 e P2 */
        else if (b.rp === 2 && near(2, 8)) b.rp = 0;
        else if (!b.rp && (near(0, 5) || (b.gPass && wy > my))) b.rp = 1;
        else if (b.rp === 1 && near(1, 6)) b.rp = 2;
        const [x, y] = fromWF(P[b.rp || 0][0], P[b.rp || 0][1]); return { x, y, kind: "mark" };
      }
      // avversari: tre punti di passaggio per lasciare la boa a sinistra (coordinate del vento, boa in (0, -R.up))
      // 0: poco sotto e a destra della boa; 1: oltre la boa, verso sinistra (qui si attraversa la semiretta e la boa è girata);
      // 2: solo se la boa è stata girata male o mancata: si torna sotto e a sinistra, per riprovare dal punto 0 passando sotto la boa
      // alla boa 2 (1.0.55) gli stessi punti ruotati di 90° attorno alla boa: lo «sopra» della boa 1 diventa il lato esterno a sinistra (ipotesi nostra, §8.7 punto 4)
      const [wx, wy] = toWF(b.S.x, b.S.y), o = b.rOff, due = b.leg === 2 || (R.canc && b.leg === 5), [mx, my] = due ? toWF(R.marks[b.leg - 1].x, R.marks[b.leg - 1].y) : [0, -R.up]; /* voce 176 B: col cancello la 1a e' anche il lato 5 */
      const P = due ? [[-3, -9 - o], [-10 - o * 0.5, 16 + o], [14, 10]].map(([dx, dy]) => [mx + dx, my + dy])
                    : [[9 + o, -R.up - 3], [-16 - o, -R.up - 10 - o * 0.5], [-10, -R.up + 14]];
      const near = (k, r) => Math.hypot(wx - P[k][0], wy - P[k][1]) < r;
      // il punto 1 si punta solo da sopra la boa: da più in basso la bolina porterebbe la barca proprio sopra la boa
      const sopra = due ? wx - mx < -2 && wy - my < -3 : wy < -R.up - SOPRA_M && wx > 3, oltre = due ? wy - my > 8 : wx < -8;
      // Deriva (docs/PROPOSTA-AVVERSARI-DERIVA.md, §11): chi può già puntare il punto oltre la boa senza virare, passando sopra la boa, non cerca il punto 0: mancandolo di poco virava indietro e si piantava (regata di Ale, 17:59)
      const dxP = wx - P[1][0], dyP = wy - P[1][1], sulBordo = !due && wx > 3 && dxP > 0 && dyP > 0 && Math.atan2(dxP, dyP) >= PASSO_A * D2R && wy - dyP * wx / dxP < my - PASSO_M;
      // docs/PROPOSTA-DERIVA-SU-MAIN.md §6: da sinistra della boa la retta verso il punto 0 passava sopra la boa, cioè dal lato sbagliato: prima si va al punto 2, sotto e a sinistra
      /* voce 92 (docs/PROPOSTA-VOCE-92-BOA.md): dopo il punto 2 (p2) la regola vale ancora, con margine 0: solo se la retta passa sopra il centro della boa. Spenta del tutto (1.2.27),
         una barca spinta lontano a sinistra cedendo passava sopra la boa nel verso sbagliato e perdeva il giro (collaudo_avversari1b, scenario 5, Firefox). V92 = false: come prima */
      const sopraDaSinistra = !due && !b.rp && (!b.p2 || V92) && wx < -3 && wy + (P[0][1] - wy) * (0 - wx) / (P[0][0] - wx) < my + (b.p2 ? 0 : PASSO_SX);
      // giro diretto (docs/PROPOSTA-BOA-PIANTATA.md §8): mure a dritta, a destra della boa e vicina, se di bolina passa sopra la boa con margine punta subito oltre
      // e tiene la bolina finché non l'ha superata; prima virava verso il punto 0 e, cambiato bersaglio a metà virata, rivirava senza velocità
      const tanB = Math.tan((b.ai.up + 3) * D2R), diretto = M_DIR !== null && !due && !b.rp && wx > 0 && norm180(b.S.h - windOf(b)) < 0 && Math.hypot(wx - mx, wy - my) < R_DIR && wy - wx / tanB < my - M_DIR;
      if (diretto){ b.rp = 1; b.diretto = true; }
      if (b.diretto && (b.rp !== 1 || wx < -3)) b.diretto = false;
      if (b.diretto){ const hh = (windOf(b) - b.ai.up - 3) * D2R; return { x: b.S.x + 30 * Math.sin(hh), y: b.S.y - 30 * Math.cos(hh), kind: "mark" }; } // la bolina col vento del posto
      /* 1.4.74 (voce 218 §9.37), dalla 1.4.76 tutto il Fiocco, dalla 1.4.77 anche la Deriva: alla boa di disimpegno chi e' finito sotto, e di li' risalendo la lascerebbe dalla parte sbagliata, va prima a destra
         finche' con un bordo solo passa sopra la boa; prima puntava subito il punto sopra, controvento, e girava in tondo passando a sinistra */
      const dis = DIS218 && due && R.dis, dx1 = wx - mx, dy1 = wy - my, tD = dis ? Math.tan((b.ai.up + 5) * D2R) : 0; /* 5 gradi: scarroccio e margine, ipotesi nostra */
      if (dis) P[2] = dx1 < 0 && dy1 < 5 ? [mx - 6, my + 12] : [mx + 15 * tD + 3, my + 8]; /* da sinistra e non ancora sotto: prima si scende, se no si passa sopra la boa nel verso sbagliato (revisore); 15 m: 8 sotto piu' 7 sopra la boa, a destra resta lontano dalla boa di bolina (50 m) */
      if (sopraDaSinistra || (dis && !b.rp && dx1 < (dy1 > 0 ? (dy1 + 2) * tD : dy1 > -3 ? 0 : -1e9))) b.rp = 2;
      else if (!b.rp && (near(0, 4) || sopra || sulBordo)) b.rp = 1;
      else if (b.rp === 1 && ((oltre && (b.rnd || 0) <= 0) || near(1, 8))) b.rp = 2; // girata male, o passata sotto la boa: si riprova
      // 1.2.22 (docs/PROPOSTA-BOA-PIANTATA.md §11): anche chi è già oltre senza giro contato (rnd 0: passata a meno di 1,5 m dalla boa, dove roundCheck non conta) riprova; prima girava per il campo
      else if (b.rp === 2 && (dis ? dy1 > 0 && dx1 >= (dy1 + 7) * tD : near(2, 8))){ b.rp = 0; b.p2 = true; } // 1.2.27: p2 = già passato dal punto 2 per questa boa, sopraDaSinistra non lo rimanda più (docs/PROPOSTA-BOA-PIANTATA.md §12)
      const [x, y] = fromWF(P[b.rp || 0][0], P[b.rp || 0][1]); return { x, y, kind: "mark" };
    }
    // 1.4.17 (voce 169 C): sul triangolo l'arrivo si prende dalla boa 2, 120 m di lato (wx negativo): ogni rivale punta alla metà della linea
    // vicina alla boa, sparso col suo posto di partenza (da -31,5 a -3,5 m). Prima puntava a startX * 0,8 come sul bastone: chi era partito
    // dall'altra parte faceva fino al 40% di strada in più quasi parallelo alla linea (D1 di collaudo_triangolo, seme 9).
    if (!b.me){ const [x, y] = fromWF(R.tri ? (b.startX * 0.8 - LINE_HALF) / 2 : b.startX * 0.8, 0); return { x, y, kind: "finish" }; }
    return { ...R.center, kind: "finish" };
  }

  // ---- guida degli avversari ----
  function cambiaBordo(b, ai){ b.side = -b.side; b.boardT = 0; b.boardMax = ai.boardMin + Math.random() * (ai.boardMax - ai.boardMin); b.rinvio = 0; } // scade il tempo del bordo: si vira, e si sorteggia la durata del prossimo
  // 1.3.11 (docs/PROPOSTA-REGOLE-15-16.md, versione B; voce 4): nelle regate di Deriva, prima della virata a tempo il rivale prova la rotta dopo la virata
  // con la stessa previsione con cui cede (passaggio, a velocità costante): con una barca a meno di RINVIO_D m rimanda di 1 s, al più RINVIO_MAX s in tutto.
  // Lo stesso prima di partire (mezzo secondo, mai oltre lo sparo). E i rivali decidono chi cede anche con le regole 15 e 16 (chiCede1516), ma solo dopo lo sparo:
  // prima del via facevano uscire dalla linea più barche (docs/PROPOSTA-COPPIE.md §15, variante x4). RINVIO_MAX 4 s e RINVIO_D = 2 lunghezze: ipotesi nostre.
  // Accesa nella 1.3.56 (via di Ale del 25 nov; §17, senza la regola 18 nella guida: passa tutto tranne M1, -47% e -48% contro -50%). MANOVRE = false: com'era fino alla 1.3.55
  let MANOVRE = true, RINVIO_MAX = 4;
  /* Voce 171 (docs/PROPOSTA-GIORNATE-DI-VENTO.md): ogni regata lunga pesca una giornata di vento, uguale per tutte le barche. Per giornata: ampiezza dei salti (gradi per parte), mezza
     oscillazione (secondi), forza delle raffiche. «oggi» e «gira» lasciano tutto com'era. Ritmi dalle misure (F183-F185), il resto ipotesi nostre. GIORNATE false: come la 1.4.26 */
  let GIORNATE = true, GIORNATA_FORZA = null, giornata = null;
  const GIORNATA_D = { mare: { A: [4, 7], H: [150, 250], raff: 0.7 }, terra: { A: [7, 12], H: [90, 130], raff: 1.2 }, leggero: { A: [10, 15], H: [60, 100], raff: 1, calo: 1.5 }, oggi: null, gira: null };
  function giornataSorte(u){ return u < 0.25 ? "gira" : u < 0.55 ? "mare" : u < 0.85 ? "terra" : "oggi"; } /* 1.5.2: serve anche a js/posti.js */
  function giornataPesca(rc){
    giornata = null; RAFF_X = 1; CALO_VITA = 1; if (!(GIORNATE && rc.shifts && rc.lungo)) return;
    const u = Math.random(), g = rc.giorn || giornataSorte(u); giornata = GIORNATA_FORZA || (g === "mare" && rc.tws <= 8 ? "leggero" : g);
    const D = GIORNATA_D[giornata]; if (D){ RAFF_X = D.raff; CALO_VITA = D.calo || 1; }
  }
  function giornataSalti(){
    const D = giornata && shiftSt && GIORNATA_D[giornata]; if (!D) return;
    const kA = (D.A[0] + Math.random() * (D.A[1] - D.A[0])) / shiftSt.A, kH = (D.H[0] + Math.random() * (D.H[1] - D.H[0])) / shiftSt.H;
    shiftSt.A *= kA; shiftSt.v0 *= kA; shiftSt.v1 *= kA; shiftSt.H *= kH; shiftSt.d *= kH; shiftSt.t *= kH; shiftDeg = stepShift(shiftSt, 0, Math.random);
  }
  const GIORNATA_T = { mare: "viene dal mare, gira poco e piano, con raffiche deboli", terra: "viene da terra, oscilla spesso, con raffiche forti", leggero: "leggero e ballerino, cambia direzione spesso, con cali lunghi",
    oggi: "oscilla di una dozzina di gradi ogni quattro minuti circa", gira: "gira sempre dalla stessa parte" };
  let SALTI_LENTI = true; /* voce 171; false: come fino alla 1.4.25 */
  let LB = BOAT.length, RINVIO_D = 2 * LB; /* LB (F2.2): lunghezza della barca in gara, la cambia misureBarca all'apertura della regata */
  const guarda = () => MANOVRE && R.r1516;
  /* 1.4.2 (voce 137, tappa 1, docs/PROPOSTA-VENTO-SUL-CAMPO.md §13 e §3 bis): di bolina il rivale guarda le chiazze chiare entro VISTA metri (principiante 60, esperto 150;
     ipotesi nostre). Se sulla rotta di adesso c'e' un calo e sull'altra mura no, vira prima del tempo. Guarda solo le zone disegnate, mai il vento in un punto. CALI_RIV false: come prima */
  let CALI_RIV = false;
  const CALI_VISTA = [60, 150];
  function caloSu(s, h, vista){ /* un calo attraversato dalla rotta h entro vista metri */
    const hx = Math.sin(h * D2R), hy = -Math.cos(h * D2R);
    return gusts.some(g => { if (!(g.k < 0) || g.life < 0.5) return false; const dx = g.x - s.x, dy = g.y - s.y, av = dx * hx + dy * hy, lat = Math.abs(dx * hy - dy * hx);
      return av > 0 && av < vista && lat < g.r * 0.7; });
  }
  function caloDavanti(b, twd, ai){
    const v = CALI_VISTA[espB(b)];
    return caloSu(b.S, twd - b.side * ai.up, v) && !caloSu(b.S, twd + b.side * ai.up, v);
  }
  /* voce 178 (1.4.30; §20-§23 di docs/PROPOSTA-VENTO-SUL-CAMPO.md): al primo bordo di bolina il rivale sceglie il lato piu' ventoso, indovinandolo con probabilita'
     LATO_VEDE (principianti, esperti); tiene di piu' il bordo che va verso quel lato (LATO_K volte il bordo piu' lungo) o vira presto. LATO_K, LATO_VEDE: ipotesi nostre */
  let LATO_RIV = true; const LATO_K = 1.5, LATO_VEDE = [0.55, 0.75];
  let LATO2_RIV = true; /* voce 184 (docs/PROPOSTA-VOCE-184.md): la stessa scelta al primo bordo del lato 4 (seconda bolina col cancello); false: come la 1.4.37 */
  function latoScelta(b, ai, twd){
    b.latoFatto = b.leg; const l = Math.random() < LATO_VEDE[espB(b)] ? campo.lato : -campo.lato; /* §22: chi guarda l'acqua lo indovina con questa probabilita' (ipotesi nostra) */
    const h = (twd - b.side * ai.up) * D2R, [x0] = toWF(b.S.x, b.S.y), [x1] = toWF(b.S.x + Math.sin(h), b.S.y - Math.cos(h)), verso = Math.sign(x1 - x0);
    if (verso === l) b.boardMax = Math.max(b.boardMax, b.boardT + ai.boardMax * LATO_K); else b.boardMax = Math.min(b.boardMax, b.boardT + 8);
  }
  function cambiaBordoGuarda(b, ai, twd, ang){ // ang: l'angolo dal vento del bordo nuovo (ai.up di bolina, l'angolo di poppa)
    if (guarda() && (b.rinvio || 0) < RINVIO_MAX && passaggio(b, twd + b.side * ang) < RINVIO_D){ b.boardMax += 1; b.rinvio = (b.rinvio || 0) + 1; return; } // la nuova prua: twd - (-side)·ang
    cambiaBordo(b, ai);
  }
  // ---- marcatura nell'ultima regata del torneo (1.3.50, voce 74, docs/PROPOSTA-MARCATURA.md; F115 Caso 78, F116) ----
  /* Nell'ultima regata del torneo marca il giocatore il rivale a cui il duello con lui decide la classifica: con un'ultima regata finta (il rivale e il giocatore
     primi, gli altri nel loro ordine di classifica), se arrivando subito davanti al giocatore finisce la serie davanti a lui e arrivando subito dietro finisce dietro.
     Se sono più d'uno, quello con meno punti di differenza; a parità il primo nell'ordine delle barche. In acqua: di bolina, sullo stesso lato del percorso, davanti
     (più vicino alla boa) e a meno di MARCA_D, vira sulle mure del giocatore dopo MARCA_REAZ s (F116: virare quando vira lui), se la rotta nuova è libera; chi deve
     cedere cede come sempre (F115: senza rompere altre regole). Niente numeri a caso. MARCA_D (portata del cono d'ombra) e MARCA_REAZ: ipotesi nostre */
  let MARCA = true; /* false: com'era nella 1.3.49, solo per le misure (__sv.marca) */
  let MARCA_D = 10 * BOAT.length; const MARCA_REAZ = 3, MARCA_T = -100;
  function marcaScelta(T){ /* indice in T.av del rivale che marca, -1 se nessuno */
    if (!MARCA || !T || !T.ris.length || T.ris.length !== torN(T) - 1) return -1;
    const cl = torSerie(T.ris), ord = cl.map(x => x.i), tot = i => cl.find(x => x.i === i).tot;
    const davanti = (i, seq) => { const r = seq.map(() => null); seq.forEach((x, k) => { r[x] = { fin: k + 1, pp: 0 }; });
      const s = torSerie([...T.ris, r]); return s.findIndex(x => x.i === i) < s.findIndex(x => x.i === 0); };
    let m = -1, v = Infinity;
    for (let i = 1; i <= T.av.length; i++){
      const altri = ord.filter(x => x !== 0 && x !== i);
      if (davanti(i, [i, 0, ...altri]) && !davanti(i, [0, i, ...altri])){ const d = Math.abs(tot(i) - tot(0)); if (d < v){ m = i - 1; v = d; } }
    }
    return m;
  }
  function marcaOra(b){ /* le mure del giocatore (1 o -1) se il marcatore lo sta marcando adesso, se no null */
    if (!b.marca || R.t < 0 || b.fin !== null || b.dnf || b.ocs || b.leg < 1 || b.leg > R.marks.length || b.S.capsized || (R.giri && b.gDebt > 0)) return null;
    const me = R.boats[0]; if (me.fin !== null || me.dnf || me.leg !== b.leg || me.S.capsized) return null;
    const mk = mkOf(b);
    if (Math.hypot(b.S.x - mk.x, b.S.y - mk.y) >= Math.hypot(me.S.x - mk.x, me.S.y - mk.y) || Math.hypot(me.S.x - b.S.x, me.S.y - b.S.y) > MARCA_D) return null;
    return sgn(norm180(windAt(me.S.x, me.S.y).twd - me.S.h)) || null;
  }
  function marcaRiga(){ /* la riga del testo della regata; "" se nessuno marca */
    if (!R || !R.marca || !tor) return "";
    const m = R.marca - 1, cl = torSerie(tor.ris), dav = cl.findIndex(x => x.i === R.marca) < cl.findIndex(x => x.i === 0);
    return "Ultima regata: " + avNomeBarca(tor, m) + (dav ? " è davanti a te in classifica e potrebbe marcarti: se gli arrivi davanti lo passi." : " è dietro di te in classifica e potrebbe marcarti: se ti arriva davanti ti passa.") +
      " Di bolina può mettersi fra te e la boa e virare quando viri tu: stagli lontano. È lecito, gli serve per la classifica (regola 2, caso 78). ";
  }
  const marcaFrase = () => !R || !R.marca || !tor ? "" : avNome(tor, R.marca - 1) + ", barca " + COLORI_BARCA[R.marca - 1] + ", potrebbe marcarti in quest'ultima regata: se di bolina ti si mette davanti e vira quando viri tu, cerca di stargli lontano.";
  /* 1.4.16 (voce 167 B1, docs/PROPOSTA-VOCE-167.md §4 e §10): chi e' coperto reagisce. Solo dove c'e' il cono (R.ombra: torneo e allenamento), di bolina, dopo il via,
     mai mentre cede a qualcuno. Chi resta nel cono con piu' di COP_SOGLIA di vento tolto per T_COP s (principiante, esperto; il prudente un secondo prima) vira se la rotta
     nuova e' libera; se dopo altri 4 s non ci e' riuscito poggia di POGGIA_COP gradi finche' esce, al piu' 15 s. Nessun numero a caso: la virata non risorteggia il bordo.
     Mai la barca 0 (il pilota dei collaudi usa questa guida: resta il giocatore che non reagisce). Costanti: ipotesi nostre (§4.2). V167B1 false: come la 1.4.15.
     La parte B2 (l'aggressivo copre) e' stata provata e non entra (§10): sperimentale/voce-167/b12.patch */
  let V167B1 = true;
  const COP_SOGLIA = 0.10, T_COP = [8, 4], POGGIA_COP = 8;
  const libera167 = b => R && R.ombra && b !== R.boats[0] && R.t >= 0 && b.fin === null && !b.dnf && !b.ocs && b.leg >= 1 && b.leg <= R.marks.length && !b.S.capsized && !(R.giri && b.gDebt > 0);
  function cambiaBordo167(b){ b.side = -b.side; b.boardT = 0; b.rinvio = 0; }
  function reagisci167(b, dt, twd, ai){ /* B1: 0 = niente, 1 = ha virato, altrimenti i gradi da poggiare */
    if (!V167B1 || !libera167(b) || b.cedeA){ b.cT167 = 0; b.pog167 = null; return 0; }
    const k = b.cop || 0;
    if (k > COP_SOGLIA){ b.cT167 = (b.cT167 || 0) + dt; b.cF167 = 0; } else { b.cF167 = (b.cF167 || 0) + dt; if (b.cF167 > 1){ b.cT167 = 0; b.pog167 = null; } }
    if (b.pog167 !== undefined && b.pog167 !== null){ if (R.t > b.pog167 || k <= COP_SOGLIA){ b.pog167 = null; b.cT167 = 0; return 0; } return POGGIA_COP; }
    const tr = T_COP[espB(b)] - (b.char === "prudente" ? 1 : 0);
    if ((b.cT167 || 0) < tr || b.boardT <= 4) return 0;
    if (passaggio(b, twd + b.side * ai.up) >= RINVIO_D){ cambiaBordo167(b); b.cT167 = 0; return 1; }
    if (b.cT167 >= tr + 4){ b.pog167 = R.t + 15; return POGGIA_COP; }
    return 0;
  }
  /* voce 114, partenza a stati, passo 2 (docs/PROPOSTA-VOCE-114-PARTENZA.md): prima del via ogni rivale e' in uno stato solo (b.ps114): ARRIVO (va alla sua zona
     d'attesa, senza poppa sopra V_ATT, cede come sempre con la memoria della 1.4.10-1.4.11), ATTESA (nella zona, a dritta e piano come la patch v114e della 114 A;
     chi cede frena, se ferma poggia restando a dritta; memoria accesa), da -T_AVV s AVVICINAMENTO (a dritta verso il punto d'attesa vicino alla linea), poi LANCIO
     (la partenza di oggi) e RIENTRO (dopo l'anticipo, come oggi); in AVVICINAMENTO, LANCIO e RIENTRO si cede come oggi, senza memoria. Costanti di v114e (ipotesi nostre,
     due estremi principiante ed esperto); ZONA_ESP: la profondita' della zona degli esperti in lunghezze (variante a: 3-6; variante b: 4-9 come i principianti).
     V114S false: come la 1.4.12 */
  let V114S = true, ZONA_ESP = [4, 9];
  const K114 = { T_AVV: [45, 45], CORSIA: [2, 2], CORSIA_MAX: [4, 4], V_ATT: [3.5, 2.5], T_ISTERESI: [1.5, 3], R_MAN: [1.5, 3], D_GIRA: [1, 1] };
  const k114 = (nome, b) => { const c = espB(b); if (nome === "PROF_MIN") return c ? ZONA_ESP[0] : 4; if (nome === "PROF_MAX") return c ? ZONA_ESP[1] : 9; const [a, z] = K114[nome]; return a + (z - a) * c; };
  function att114(b, w, twd){ /* da v114e: la zona e' un rettangolo davanti al proprio posto; ci si entra dall'angolo dietro a destra (guardando il vento) e si risale piano a dritta;
     nella meta' sinistra o vicino al bordo verso la linea si orza fino a fermarsi. Si rifa' l'entrata solo se spinta oltre 4 lunghezze. Ritorna { dest } o { h, ferma } */
    const s = b.S, L = LB, [bx, by] = toWF(s.x, s.y), nAv = R.boats.length - 1, passo = nAv > 5 ? 1.6 * LINE_HALF / (nAv - 1) : nAv > 3 ? 14 : 24, lat = Math.tan((b.ai.up + 4) * D2R);
    const mezza = Math.min(k114("CORSIA", b) * passo, k114("CORSIA_MAX", b) * L) / 2, y0 = k114("PROF_MIN", b) * L, y1 = k114("PROF_MAX", b) * L;
    const cx = b.waitX + lat * ((y0 + y1) / 2 - 1.5 * L);
    const dentro = bx >= cx - mezza && bx <= cx + mezza && by >= y0 && by <= y1, lontana = bx < cx - mezza - 4 * L || bx > cx + mezza + 4 * L || by < y0 - 4 * L || by > y1 + 4 * L;
    if (dentro && !b.z114){ b.z114 = true; b.z114n = (b.z114n || 0) + 1; }
    if (lontana) b.z114 = false;
    if (!b.z114){ const [x, y] = fromWF(cx + mezza / 2, y1 - 1); return { dest: { x, y } }; }
    const ferma = bx < cx || by < y0 + L || s.u * 1.944 > k114("V_ATT", b);
    return { h: twd + HOLD_S * (ferma ? 35 : 55), ferma };
  }
  function frena114(b, twd, side){ /* da v114e: chi deve cedere nella zona rallenta invece di girare; la prua per rallentare, o null (si gira come sempre) */
    const o = b.cedeA, s = b.S, L = LB; b.poggia114 = false; if (!o){ b.fr114 = null; return null; }
    const d = Math.hypot(o.S.x - s.x, o.S.y - s.y);
    if (d < k114("D_GIRA", b) * L){ b.fr114 = null; return null; }
    const f = b.fr114;
    if (!f || f.o !== o) b.fr114 = { o, fino: R.t + k114("T_ISTERESI", b), d };
    else { if (R.t > f.fino && d > f.d + 0.2){ b.fr114 = null; return null; } f.d = Math.max(f.d, d); }
    b.poggia114 = Math.abs(s.u) * 1.944 < 0.6; if (b.poggia114) return twd + HOLD_S * 80;
    return twd - side * 45;
  }
  const rP114 = (b, s, twd, yW) => { const [qx, qy] = fromWF(b.waitX, yW); return norm180(bearingTo(s, { x: qx, y: qy }) - twd); }; /* voce 114 passo 2: gradi dal vento del punto d'attesa vicino alla linea */
  function aiControl(b, dt){
    if (conTurni()) turni(dt); /* 1.4.64 */
    const s = b.S, w = windAt(s.x, s.y), twd = w.twd, twa = norm180(twd - s.h), side = sgn(twa), A = Math.abs(twa);
    const ai = b.ai;
    let desired, hold = false;
    const tgt = targetOf(b);
    let dest = tgt;
    // 0.21.4: dopo l'arrivo si va nella zona di sosta, fuori dalla linea (25 m oltre l'estremità dal proprio lato, 30 m dietro la linea),
    // e lì si resta quasi fermi con la vela che sbatte, come prima del via: prima l'avversario arrivato girava attorno al punto d'arrivo
    if (b.segue && b.fin === null) dest = nuoMeta(b) || dest; /* 1.4.97: l'uscita in due (js/nuovo.js) */
    if (b.fin !== null){
      const [px, py] = fromWF((b.startX < 0 ? -1 : 1) * (LINE_HALF + 25), 30); dest = { x: px, y: py };
      if (Math.hypot(s.x - px, s.y - py) < 12) hold = true;
    }
    // prima della partenza: blocco a sé, senza la logica di bolina generale
    b.frena214 = false; b.nd214 = null; b.u214 = null; let pre = false; b.att114 = false; b.ferma114 = false; b.mem114 = false; let st = b.fin !== null ? "arrivata" : b.leg === 0 ? "rientro" : "rotta"; /* 1.4.9 (voce 114, tappa 0): lo stato della guida, solo un'etichetta (st114) */
    // 1.0.16 (docs/archivio/PROPOSTA-PARTENZE.md): si aspetta quasi fermi da una a due lunghezze dietro la linea e si parte per essere a piena
    // velocità allo zero (le misure sono nella proposta). Il blocco vale anche dopo lo sparo, finché chi è già partito non ha tagliato;
    // l'avvicinamento resta alla logica generale, che sa fare i bordi.
    // 1.0.28: col vento girato la prua di partenza può portare fuori dall'estremo, e da lì non si rientrava più
    // (regata nei salti, seme 20): dopo il via chi è fuori dagli estremi usa la logica generale, che punta un punto dentro la linea
    // 1.1.1 (docs/PROPOSTA-PARTENZE-1B.md, B2): anche chi taglierebbe la linea fuori dagli estremi tenendo la prua di partenza (scivola di lato di
    // tan(up + 4) metri per metro verso la linea, verso -x) lascia quella prua: vicino alla boa la barca dell'1b ci girava attorno per tutto il minuto
    const [fx, fy] = toWF(s.x, s.y), fuori = R.t >= 0 && (Math.abs(fx) > LINE_HALF - 3 || (b.leg === 0 && fy > 0 && fx - Math.tan((ai.up + 4) * D2R) * fy < -(LINE_HALF - 2)));
    if (b.leg === 0 && !b.ocs && (R.t < 0 || b.goStart) && !fuori){ // chi è oltre la linea torna indietro con la logica generale, che punta la linea: tenendo la prua della partenza se ne andava di bolina e non partiva più
      const [bx, by] = toWF(s.x, s.y);
      const L = LB, lat = Math.tan((ai.up + 4) * D2R); // metri di lato per ogni metro guadagnato verso la linea, in bolina larga
      const lineAim = twd + HOLD_S * (ai.up + 4); // verso la linea in bolina larga
      const yW = 1.5 * L, yF = 6 * L; // il punto d'attesa (metà della fascia) e il punto dove si attende il proprio turno, abbastanza dietro perché la deriva non conti
      if (b.waitX === undefined) // attesa e ritrovo spostati di lato quanto la barca scivolerà (verso -x in coordinate del vento), così il taglio cade fra le boe
        b.waitX = clamp(b.startX + lat * yW, lat * yW - (LINE_HALF - 2), LINE_HALF - 2); // dentro gli estremi sia l'attesa sia il taglio
      const far = -R.t > 45; st = b.goStart ? "partenza" : far ? "attesa" : "avvicinamento"; // l'avvicinamento comincia a 45 s dal via: più presto si aspetterebbe vicino alla linea per minuti, scivolando fuori dagli estremi
      const [px, py] = far ? fromWF(b.waitX + lat * (yF - yW), yF) : fromWF(b.waitX, yW);
      if (!b.goStart && -R.t <= 30){ // quattro volte al secondo simula la propria partenza con step() e parte quando serve
        b.simT = (b.simT || 0) - dt;
        if (b.simT <= 0 && (!conTurni() || turnoVia(b, lineAim, w, -R.t + 2))){ b.simT = 0.25; const T = conTurni() ? b.viaT : startTime(b, lineAim, w, -R.t + 2); /* 1.4.64: oltre 6 barche a turno */ // simula fin poco oltre lo zero: se non arriva in tempo, parte subito
          if (T === null || -R.t <= T - ai.startM - (b.char === "prudente" ? 1 : 0)){
            if (guarda() && R.t < 0 && passaggio(b, lineAim) < RINVIO_D / 2){ /* 1.4.25: 1 lunghezza invece di 2; ferme vicine, si aspettavano a vicenda fino allo sparo (docs/PROPOSTA-PARTENZA-FERME.md) */ b.simT = 0.5; b.rinvioVia = (b.rinvioVia || 0) + 1; } /* rinvioVia (1.3.57): solo per il registratore */ // 1.3.11: una barca sulla rotta di partenza: si aspetta mezzo secondo
            else { b.goStart = true; b.tGo = R.t; } } } // il margine fa arrivare dopo lo zero, mai prima
      }
      b.holdA = holdAngle(by);
      const [rx, ry] = fromWF(b.waitX + lat * (yF - yW), yF); // il punto di ritrovo, dove si torna per riposizionarsi (A)
      if (b.goStart) b.ripos = false;
      else if (b.ripos && Math.hypot(s.x - rx, s.y - ry) < 8) b.ripos = false; // tornata al ritrovo: rifà l'avvicinamento
      if (b.goStart){ pre = true; b.preDesired = lineAim;
        // Deriva, fetta 4: chi taglierebbe la linea oltre lo spillo stringe il vento; se non basta, cambia mure verso il centro. Mandarla alla guida generale la faceva correre via lungo la linea (partenze, seme 5)
        if (R.t > -FUORI_T && R.t < 0 && by > 0){ const margine = -(LINE_HALF - 2); if (bx - lat * by < margine) b.preDesired = bx - Math.tan((ai.up - 2) * D2R) * by >= margine ? twd + HOLD_S * (ai.up - 2) : twd - HOLD_S * (ai.up + 4); }
        if (by < 1 && R.t < -1) hold = true; } // partita: se è in anticipo non supera la linea prima dello zero
      // ancora in avvicinamento, con la logica generale perché sa fare i bordi; si lasca quando lo scivolamento simulato finirebbe
      // dentro la fascia d'attesa, cioè quando è il momento di smettere di spingere per fermarsi lì
      else if (b.ripos) dest = { x: rx, y: ry }; // A: riposizionamento in corso
      else if (V114S && far && !(R.giri && b.gDebt > 0)){ /* con giri da scontare non si aspetta (come hold qui sotto, 1.2.18): quasi ferma giroAI lascia la barca alla guida normale perche' riparta, e l'attesa la teneva ferma (G12 di collaudo_giri_avversari) */ const a = att114(b, w, twd); b.att114 = true; b.mem114 = true; st = b.z114 ? "attesa" : "arrivo"; if (a.dest) dest = a.dest; else { pre = true; b.preDesired = a.h; if (a.ferma) b.ferma114 = true; } } /* voce 114 passo 2: ARRIVO e ATTESA */
      else if (V114S && !(R.giri && b.gDebt > 0) && b.z114 && by > 2.5 * L && glideY(b, w) > 2 * L && rP114(b, s, twd, yW) * HOLD_S > ai.up + 4){ pre = true; b.preDesired = twd + HOLD_S * Math.min(90, rP114(b, s, twd, yW) * HOLD_S); } /* voce 114 passo 2: AVVICINAMENTO dalla zona, a dritta, verso il punto d'attesa vicino alla linea (fra la bolina stretta e il traverso, rifatto a ogni passo: con la prua fissa della bolina larga lo scarroccio portava oltre lo spillo) */
      else if (Math.hypot(s.x - px, s.y - py) > (far ? 8 : 6) && glideY(b, w) > 2 * L) dest = { x: px, y: py };
      else if (X_RIPOS !== null && -R.t > T_RIPOS && by < 3 * L && bx - lat * by < X_RIPOS * (LINE_HALF / 35)){ /* 1.4.64: in proporzione alla linea */ // A: vicino alla linea, scivolata verso l'estremo sinistro, con tempo per rimediare
        b.ripos = true; b.riposN = (b.riposN || 0) + 1; dest = { x: rx, y: ry }; }
      else { pre = true; hold = true; } // in attesa: si frena su tutta la linea e sui prolungamenti, non solo vicino agli estremi
      if (pre) b.boardT = 0; // il timer dei bordi non deve scadere durante l'attesa, altrimenti si vira appena tagliata la linea
    }
    if (st === "rotta"){ const mk = mkOf(b); if (mk && Math.hypot(mk.x - s.x, mk.y - s.y) < 40) st = "boa"; } /* 40 m: il «vicino alla boa» di cedeAvv1b */
    const brg = bearingTo(s, dest);
    const rel = norm180(brg - twd);
    b.boardT += dt;
    const marcava = b.marcaOn; b.marcaOn = false; /* 1.3.50: marcatura */
    if (hold){ desired = twd + (pre ? HOLD_S * b.holdA : 62); } // in attesa: quasi di bolina con la vela che sbatte, la barca resta quasi ferma
    else if (pre){ desired = b.preDesired; }
    else if (Math.abs(rel) < ai.up + (LAY_MARG === null || b.leg < 1 ? 0 : layLee(w.tws, ai.up) + LAY_MARG)){ // solo dopo il via: l'avvicinamento alla linea resta com'era // bolina: bordi alternati (1.2.23: fino alla layline col proprio scarroccio)
      const near = !!b.segue || Math.hypot(dest.x - s.x, dest.y - s.y) < 30; /* 1.4.97: chi segue punta sempre dritto alla tua scia */
      const mt = near || !b.marca ? null : marcaOra(b); /* 1.3.50: le mure del giocatore marcato */
      const rg167 = near || mt !== null ? 0 : reagisci167(b, dt, twd, ai); /* 1.4.16 (voce 167 B1): chi e' coperto si libera */
      if (mt !== null){ b.marcaOn = true; if (!marcava || mt === b.side) b.mDiv = R.t; }
      if (near){ // vicino al bersaglio: il bordo che punta più vicino
        const best = Math.abs(norm180(twd - ai.up - brg)) < Math.abs(norm180(twd + ai.up - brg)) ? 1 : -1;
        if (best !== b.side && b.boardT > 8){ b.side = best; b.boardT = 0; } // isteresi: niente virate a raffica
      } else if (mt !== null){ /* 1.3.50: marca, niente virate a tempo; vira sulle mure del giocatore se la rotta nuova è libera (la stessa prova di cambiaBordoGuarda) */
        if (mt !== b.side && R.t - b.mDiv >= MARCA_REAZ && b.boardT > 8 && passaggio(b, twd + b.side * ai.up) >= RINVIO_D){ b.side = -b.side; b.boardT = 0; b.mDiv = R.t; }
      } else if (rg167 === 1){ /* 1.4.16 (voce 167 B1): ha appena virato per uscire dal cono */
      } else if (LATO_RIV && campo && campo.lato && (b.leg === 1 || (LATO2_RIV && R.canc && b.leg === 4)) && b.latoFatto !== b.leg){ latoScelta(b, ai, twd); /* voce 137, tappa 3; voce 184: anche al primo bordo della seconda bolina col cancello */
      } else if (b.boardT > b.boardMax || (CALI_RIV && b.leg >= 1 && b.boardT > 8 && caloDavanti(b, twd, ai))) cambiaBordoGuarda(b, ai, twd, ai.up); /* 1.4.2 (voce 137): anche per evitare un calo visto davanti */
      desired = twd - b.side * (ai.up + (rg167 > 1 ? rg167 : 0)); /* 1.4.16 (voce 167 B1): poggia per uscire dal cono */
    } else if (Math.abs(rel) > (DOWN_E === null || b.leg < 1 ? ai.down : vmgPoppa(w.tws) - DOWN_E + ai.down - 155)){ // bersaglio in poppa piena: lasco con abbattute (1.2.24: angolo dalla polare)
      if (b.boardT > b.boardMax) cambiaBordoGuarda(b, ai, twd, DOWN_E === null || b.leg < 1 ? ai.down : vmgPoppa(w.tws) - DOWN_E + ai.down - 155);
      desired = twd - b.side * (DOWN_E === null || b.leg < 1 ? ai.down : vmgPoppa(w.tws) - DOWN_E + ai.down - 155); // solo dopo il via: prima della partenza resta com'era
    } else {
      desired = brg; b.side = sgn(norm180(twd - brg)); b.boardT = Math.min(b.boardT, b.boardMax * 0.5);
      if (LAY_MARG !== null && b.leg >= 1 && Math.abs(rel) < 90){ const ns = sgn(norm180(twd - brg)); desired = brg + ns * layLee(w.tws, Math.abs(rel)); // 1.2.23: sopravento dello scarroccio, mai più stretta della bolina
        if (Math.abs(norm180(desired - twd)) < ai.up) desired = twd - ns * ai.up; }
      // bersaglio a proravia del traverso ma sull'altra mura: virare direttamente da un'andatura larga non riesce (manca l'abbrivio).
      // Come un timoniere: prima orza fino alla bolina, poi vira, poi poggia verso il bersaglio.
      const newSide = sgn(norm180(twd - brg));
      if (newSide !== side && Math.abs(rel) < 90) desired = A > ai.up + 12 ? twd - side * ai.up : twd - newSide * ai.up;
    }
    if (marcava && !b.marcaOn) b.boardT = Math.min(b.boardT, b.boardMax * 0.5); /* 1.3.50: finita la marcatura il bordo non scade subito */
    // carattere aggressivo: prima del via punta le barche mure a sinistra che ha vicine, per costringerle a manovrare.
    // Spirito delle regole 14 e 16: sotto AGGRO_OFF smette di stringere, così una manovra per evitarla esiste sempre,
    // e sotto il raggio del blocco qui sotto cerca comunque di non urtare. La colpa resta decisa solo da mure e sopravento.
    /* 1.4.15 (voce 167 A, Ale 8 dic: «l'aggressività non deve aumentare gli scontri»): nel torneo, dove i rivali sono persone, nessuno punta più; resta nelle regate libere */
    if (b.char === "aggressiva" && pre && !hold && side > 0 && !R.tor){
      let prey = null, best = 1e9;
      for (const o of R.boats){
        if (o === b || o.S.capsized || o.fin !== null) continue;
        if (norm180(twd - o.S.h) >= 0) continue;                           // solo chi è mure a sinistra
        const d = Math.hypot(o.S.x - s.x, o.S.y - s.y);
        if (d < AGGRO_OFF || d > 40 || d >= best) continue;
        best = d; prey = o;
      }
      if (prey) desired = bearingTo(s, prey.S);
    }
    // Deriva, fetta 5 (docs/PROPOSTA-AVVERSARI-DERIVA.md): col vento da dietro la prua oscillava attorno ai 180° e ogni oscillazione era una strambata (osservazione 85).
    // Sulle stesse mure si resta entro 172° dal vento, e dopo una strambata per GYBE_MIN s, salvo vicino al bersaglio
    if (A > 120){ const tk = sgn(norm180(twd - s.h)), dd = norm180(twd - desired);
      if (tk){ if (b.tackP && tk !== b.tackP) b.tGybe = R.t; b.tackP = tk; }
      const vicino = Math.hypot(dest.x - s.x, dest.y - s.y) < 30;
      if (tk && !vicino && (sgn(dd) === tk ? Math.abs(dd) > 172 : R.t - (b.tGybe ?? -1e9) < GYBE_MIN || Math.abs(dd) > 172)) desired = twd - tk * 172; }
    // chi deve cedere si scosta (cedeAvv1b, qui sotto). Fino alla 1.0.78 la barca dell'1a aveva qui una regola 10 sua e uno scarto da qualsiasi barca davanti
    if (R.giri && hold && b.gDebt > 0 && !b.ocs) hold = false; // 1.2.18 (docs/PROPOSTA-GIRI-AVVERSARI-GRUPPO.md §12, Ale): con un debito di giri non si aspetta fermi, anche a costo di rovinare la partenza
    const rotta232 = desired; /* voce 232: la rotta prima di scansare; se qui sotto cambia, chi prende abbrivio lascia fare */
    if (VIR218 && !hold && !pre) desired = rinvia218(b, desired, twd, side, ai); /* voce 218 P */
    if (!hold){ const nuova214 = R.v214 && (R.t >= 0 || (via218() && b.leg === 0 && R.t < VIA216 && (st === "arrivo" || st === "attesa")) || (AVV218 && via218() && b.leg === 0 && !pre && st === "avvicinamento" && R.t < FINO218)) && b.fin === null && !b.stacca && b.gCum == null; if (COR218 && !nuova214 && R.t < 0 && via218() && b.d214 !== undefined){ esci214(b); b.t214 = null; }
      const nd = (nuova214 ? cede214 : cedeAvv1b)(b, desired, twd, side, ai), fr = !(via218() && R.t < VIA216) && V114S && st === "attesa" && R.t < 0 && b.leg === 0 && !b.goStart && !b.ocs ? frena114(b, twd, side) : null; desired = fr !== null ? fr : nd; if (fr !== null && !b.poggia114) b.ferma114 = true; } /* voce 114 passo 2: in ATTESA chi cede rallenta */
    if (b.f218){ const h218 = mossa218(b); if (h218 !== null){ desired = h218; b.frena214 = b.f218.m === "frena"; b.nd214 = desired; b.u214 = b.frena214 ? 1 : null; } } /* voce 218: la mossa trovata guardando avanti (js/fantasmi.js) */
    if (R.fiocco && hold && pre && R.t < 0 && s.u * 1.944 > FIOCCO_CEDE) desired = cedeAvv1b(b, desired, twd, side, ai); /* F2.2: a vele mollate ma ancora in moto */
    { const sa = staccaAvv(b); if (sa !== null){ desired = sa; hold = false; st = "stacco"; } } /* 1.3.88 (voce 108): dopo un contatto in colpa, prima ci si allontana */
    b.ndCede = !hold && b.cedeA && R.t >= 0 ? desired : null; /* la rotta su cui sta cedendo: passaggioScafi la usa per prevedere questa barca */
    if (R.giri && !hold){ const sp = giroSpazioAI(b, desired, twd, ai); if (sp !== null) desired = sp; } // 1.2.18: con un debito e il gruppo vicino, si scosta il minimo che basta per avere spazio
    // 1.0.67 (docs/PROPOSTA-GIRI-AVVERSARI.md): chi ha un debito di giri e la via libera segue la sequenza dei giri al posto della rotta; le tre regole qui sotto (angolo morto, abbrivio, piantata) non valgono
    const gm = R.giri ? giroAI(b, dt, twd, ai) : null;
    if (gm !== null){ desired = gm; hold = false; st = "giri"; }
    b.st114 = st; /* 1.4.9 (voce 114, tappa 0, docs/PROPOSTA-VOCE-114.md): non cambia niente in acqua; «cedo» e' a parte, b.cedeA */
    // la prua desiderata non deve mai finire nell'angolo morto (tranne durante una virata voluta)
    const dTwa = norm180(twd - desired);
    const wantsTack = !hold && Math.abs(rel) < ai.up && sgn(dTwa) !== side;
    if (gm === null && !wantsTack && Math.abs(dTwa) < ai.up - 2) desired = twd - (sgn(dTwa) || side) * (ai.up - 2);
    // se per arrivare alla rotta voluta bisogna attraversare il vento e manca velocità: prima poggia e prendi abbrivio
    const turn = norm180(desired - s.h), toWind = norm180(twd - s.h);
    // (vale solo prima di iniziare: a virata in corso la velocità cala per forza, e non va interrotta)
    // 0.21.3: stessa soglia della regola «piantata» qui sotto (era 44° fisso): in partenza, fra 40° e 44°, nessuna delle due agiva e una barca
    // lenta che voleva virare oscillava per minuti attorno a 40° senza partire (collaudo_regate.py, regata nelle raffiche, seme 17)
    const ironsA = (b.leg === 0 && !b.ocs ? 40 : 44) - (R.fiocco ? FIOCCO_PIANTA : 0);
    // 1.1.1 (docs/PROPOSTA-PARTENZE-1B.md, B1): chi comincia a prendere abbrivio continua fino a U_ABBRIVIO. Con la soglia sola (1,1 m/s) la barca dell'1b
    // poggiava, passava 1,1, orzava, rallentava sotto 1,1 e poggiava di nuovo, per minuti a 2,1 nodi: la sua virata riesce da circa 2,9 nodi (1.0.43)
    const vuoleVirare = gm === null && sgn(turn) === sgn(toWind) && Math.abs(toWind) < Math.abs(turn) && Math.abs(toWind) >= ironsA;
    /* voce 222 (oss. 205): con 2-3 nodi di vento U_ABBRIVIO non si raggiunge mai e il rivale restava al traverso per sempre: se la velocita' non cresce piu' vira comunque */
    if (b.viraPiano && (gm !== null || side !== b.viraPiano.lato || R.t - b.viraPiano.t > 15)){ b.viraPiano = null; b.abbT = b.abbMax = 0; } /* passato il vento, giri, o 15 s senza riuscirci: si ricomincia prendendo abbrivio */
    /* voce 232 (docs/PROPOSTA-VOCE-232.md), solo Fiocco: chi ha cominciato a prendere abbrivio non smette se, poggiando, la strada piu' corta diventa quella dall'altra parte. Non vale prima di tagliare la linea (partivano piu' tardi), ne' se cede o scansa (anche con la precedenza), se ha appena girato una boa, si stacca dopo un urto, aspetta o e' passato sull'altra mura */
    const lib232 = !!R.fiocco && b.leg >= 1 && gm === null && !hold && !b.cedeA && !b.f218 && !b.frena214 && st !== "stacco" && Math.abs(norm180(desired - rotta232)) < 1, tiene232 = !!(lib232 && b.abbrivio && !vuoleVirare && side === b.abbLato && b.leg === b.abbLeg && R.t - b.abbDa < V232.tiene && (b.abbT || 0) < ABB_ATTESA);
    if (!vuoleVirare && !tiene232 || s.u >= U_ABBRIVIO) b.abbT = b.abbMax = 0;
    else if (b.abbrivio){ if (s.u > (b.abbMax || 0) + ABB_CRESCE){ b.abbMax = s.u; b.abbT = 0; } else b.abbT = (b.abbT || 0) + dt; }
    if (vuoleVirare && !b.viraPiano && b.abbT >= ABB_ATTESA) b.viraPiano = { lato: side, t: R.t }; /* virata lenta voluta: la soglia della «piantata» scende finche' passa il vento, al piu' 15 s */
    if (b.vira232 && (!lib232 || side !== b.vira232.lato || b.leg !== b.vira232.leg || R.t - b.vira232.t > V232.vira)) b.vira232 = null;
    if (lib232 && b.abbrivio && b.leg === b.abbLeg && s.u >= U_ABBRIVIO) b.vira232 = { lato: side, leg: b.leg, t: R.t }; /* presa la velocita' per virare, si vira: con la boa quasi al traverso la strada corta cambiava da un momento all'altro, e la barca poggiava, rallentava e ricominciava */
    if (b.vira232) desired = twd - (A > ai.up + 12 ? side : -side) * ai.up;
    if (!vuoleVirare && !tiene232 || s.u >= U_ABBRIVIO || b.viraPiano) b.abbrivio = false; else if (!b.abbrivio && s.u < 1.1){ b.abbrivio = true; b.abbDa = R.t; b.abbLato = side; b.abbLeg = b.leg; }
    const abbrivio = !!b.abbrivio;
    if (abbrivio) desired = twd - side * 95;
    // piantata nell'angolo morto: poggia e lascia sbattere la vela finché riparte
    const irons = A < ironsA && s.u < (b.viraPiano ? 0.2 : 0.6); // 44°: tra 40° e 44° una barca ferma restava sospesa senza ripartire; in partenza resta 40° (con 44° poggia troppo presto vicino alla linea), salvo chi torna dietro la linea dopo una partenza anticipata
    if (irons && gm === null) desired = twd - side * 80;
    /* 1.3.76: a contatto con la barca del comitato le gira attorno (giuriaOstacolo). 1.3.77: fra i due versi del bordo e l'allontanarsi dritto prende la direzione piu' vicina alla rotta che vuole
       (prima: alla prua che aveva; seme 15 della Scuola nelle raffiche, Firefox: la Verde finiva in poppa lontano dalla linea e non partiva entro 60 s), mai nell'angolo morto */
    if (b.aggiraT > R.t){ const cand = [b.aggiraN + 90, b.aggiraN - 90, b.aggiraN].filter(h => Math.abs(norm180(twd - h)) >= ai.up), ref = b.leg === 0 && b.aggiraRef != null ? b.aggiraRef : desired; /* prima di partire (o tornando dopo una partenza anticipata) attorno alla giuria si va verso l'interno della linea: la Verde arrivava da fuori della linea, oltre la giuria, e ci sbatteva contro */
      desired = cand.length ? cand.reduce((m, h) => Math.abs(norm180(h - ref)) < Math.abs(norm180(m - ref)) ? h : m) : b.aggiraN; }
    /* 1.4.75 (voce 219): i rivali cazzano solo per strambare. Prima il boma restava sotto i 41 gradi sempre, oltre 158 gradi dal vento, e in poppa piena perdevano il 12-16%.
       Chi vuole passare sull'altro bordo di poppa prima cazza tenendo la rotta, e passa quando il boma e' rientrato (circa mezzo secondo); dalla 1.4.77 anche nei giri di penalita', dove strambavano a vela aperta */
    const dStr = norm180(twd - desired), stramba = A > 158 && s.boomSide === sgn(dStr) && Math.abs(dStr) + A > 180;
    if (stramba && s.boom > 44) desired = twd + s.boomSide * Math.min(A, 172);
    muoviTimone(b.ctl, s, desired, ai, dt);
    let sheet = sheetFor(b.info, ai);
    if ((hold && !abbrivio) || irons) sheet = 1; // 1.1.1 (docs/PROPOSTA-PARTENZE-1B.md, B1): per prendere abbrivio la vela si regola; con la vela che sbatte la barca dell'1b
                                                  // non supera 2 nodi (sotto 1,1 m/s), non vira mai e scivolava al traverso per minuti, lontano dalla linea
    if (V114S && ((b.ferma114 && !b.poggia114) || (b.att114 && s.u * 1.944 > k114("V_ATT", b)))) sheet = 1; /* voce 114 passo 2: in ARRIVO e ATTESA piano, e chi cede frena */
    if (R.fiocco && st === "avvicinamento" && !hold && s.u * 1.944 > FIOCCO_PIANO) sheet = 1; /* F2.2 */
    if (b.stacca && b.stacca.piano || b.segue && nuoFrena(b)) sheet = 1; /* 1.4.97: chi segue resta dietro */
    if (b.frena214 && gm === null && s.u > UMIN214) sheet = 1; /* 1.4.64 (voce 214): frenata, solo con la guida nuova */ /* 1.3.91 (voce 108): dove non puo' girare si stacca rallentando, vela lasca */
    if (stramba || (gm !== null && A > 158)) sheet = Math.min(sheet, stramba && s.boom > 42 ? 0.3 : 0.42); /* abbattuta controllata: boma non oltre 41 gradi al passaggio (sopra i 45 la strambata e' violenta) */
    if (s.heel > 15 && !stramba) sheet = Math.min(1, sheet + 0.02 * (s.heel - 15)); /* 1.4.76 (voce 219 §20): un grado e mezzo di boma per grado di sbandamento oltre 15; prima 15 gradi tutti insieme oltre 22, troppo tardi: in virata e in poggiata con raffica scuffiavano (sperimentale/voce-219/virate_rivali.txt). Numeri scelti sulle prove. 1.4.75: non mentre cazza per strambare: il boma restava a 47 gradi e la strambata sospesa fino a 4 s (revisione) */
    if (mollaUscita(b, twd) && !stramba) sheet = Math.max(sheet, MOLLA_AP * clamp((b.info ? b.info.aws * KN : 0) / 4 - 1, 0, 1)); /* voce 219 V13: molla in uscita di virata */
    muoviScotta(b.ctl, sheet, dt);
  }

  /* 1.3.88 (voce 108, docs/archivio/PROPOSTA-VOCE-122-108.md; F15 regole 14 e 44.2, F74): dopo un contatto in cui ha la colpa il rivale gira la prua di ANG_STACCO gradi
     dalla parte opposta all'altra barca (prua fissata al primo passo, cosi' non continua a girare) e va, finche' gli scafi non sono a D_STACCO m o per T_STACCO s.
     Angolo morto, strambate e giri di penalita' restano alle regole di sempre, che vengono dopo. null = niente da fare */
  function staccaAvv(b){
    const st = b.stacca; if (!st) return null; const o = st.o, s = b.S;
    if (R.t > st.fino || o.fin !== null || o.dnf || b.fin !== null || -polySep(hullWorld(s), hullWorld(o.S), s.x, s.y, o.S.x, o.S.y).pen >= D_STACCO){ b.stacca = null; return null; }
    if (st.h === null){
      const h = norm360(s.h + (norm180(bearingTo(s, o.S) - s.h) >= 0 ? -ANG_STACCO : ANG_STACCO));
      st.piano = false;
      if (R.t < 0 && b.leg === 0 && toWF(s.x + 10 * Math.sin(h * D2R), s.y - 10 * Math.cos(h * D2R))[1] < toWF(s.x, s.y)[1] && toWF(s.x, s.y)[1] < M_LINEA * LB) st.piano = true; /* verso la linea solo se e' lontana almeno M_LINEA lunghezze */
      if (!st.piano) for (const t of R.boats){
        if (t === b || t === o || t.fin !== null || t.dnf || t.S.capsized) continue;
        if (Math.hypot(t.S.x - s.x, t.S.y - s.y) < R_TERZA && Math.abs(norm180(bearingTo(s, t.S) - h)) < 45){ st.piano = true; break; } }
      st.h = h; }
    return st.piano ? null : st.h;
  }
  // 1.0.49 (docs/PROPOSTA-AVVERSARI-1B.md, punto A), solo 1b: chi deve cedere secondo chiCede si scosta, chi ha la precedenza tiene la
  // rotta e scarta solo all'ultimo; mai dentro l'angolo morto. Prima ogni avversario scartava qualsiasi barca davanti entro 14-22 m, anche
  // avendo la precedenza, orzando fin dentro l'angolo morto: 72 piantate su 124 avendo la precedenza (tests/misura_avversari.py, semi 1-20).
  let V98 = true; /* voce 98: false = come fino alla 1.3.77 */
  /* 1.3.84 (voce 105, docs/PROPOSTA-VOCE-105.md): V105A la guida (chi ha la precedenza scansa all'ultimo solo se l'altra non si tiene lontana, regola 14),
     V105B la giuria (regola 43.1(a) sulla 16). false = come fino alla 1.3.83. MARGINE_14: metri fra gli scafi, ipotesi nostra scelta sui semi di guardia */
  let V105A = false, V105B = true, MARGINE_14 = 1; /* V105A spenta: criterio K2 non passato nella conferma (banco, semi 3001-4000: 15 -> 9 contatti con la 16 fra rivali), torna in proposta */
  /* voce 207 (docs/PROPOSTA-VOCE-207.md, oss. 182). V207A, la guida: dopo lo sparo chi cede con le stesse mure non prende una rotta che, contando il tempo per girare, porta gli scafi
     sotto una lunghezza (ipotesi nostra) e non piu' lontani di quanto sarebbero tenendo la prua; prima attraversava la prua dell'altra.
     Girare dalla parte opposta all'altra barca e' sempre permesso: affiancati la poppa si sposta un po' verso l'altra e ogni rotta sembrava peggiore, la barca restava ferma sulla prua (revisione). V207B, la giuria: se l'altra si teneva lontana si
     giudica con le prue vere delle due barche, non con le rotte che i rivali hanno in mente. false = come fino alla 1.4.62 */
  let V207A = true, V207B = true;
  const D_CEDE = 30, T_CEDE = 15, ULTIMO = 1.5; // ipotesi nostre: 30 m come la regola 10 degli avversari dell'1a; 15 s di preavviso
  const PASSO_A = 56; // Deriva, §11: gradi dal vento per arrivare senza virare; ipotesi nostra
  // PASSO_M: metri sopra la boa della rotta «sul bordo» (Deriva, §11); SOPRA_M: metri sopra la boa per contare «sopra» (docs/PROPOSTA-BOA-PIANTATA.md); ipotesi nostre
  let PASSO_M = 3, SOPRA_M = 2;
  let M_DIR = 3, R_DIR = 15; // 1.2.20, giro diretto (docs/PROPOSTA-BOA-PIANTATA.md §8-10): margine sopra la boa di bolina e raggio della zona, in metri; ipotesi nostre, scelte sui semi 861-890 e confermate sui 891-920 (fermate 70 -> 30)
  // 1.2.23 (docs/PROPOSTA-LAYLINE.md, pezzo 4): la layline degli avversari è la loro rotta sul fondo di bolina, ai.up più lo scarroccio della polare
  // (ROT_POL, js/rotta-dati.js) più LAY_MARG gradi; puntando un bersaglio a proravia del traverso la prua sta sopravento dello scarroccio. null = spento (fino alla 1.2.22)
  let LAY_MARG = null;
  // 1.2.24 (docs/PROPOSTA-AVVERSARI-ROTTA.md §2): in poppa l'angolo della VMG migliore della polare (circa 170°), meno DOWN_E, più la differenza personale
  // di oggi (ai.down − 155: esperti da −5 a 0, principianti da −13 a −5). null = come fino alla 1.2.23 (ai.down fisso, 142-155°); solo dopo il via
  let DOWN_E = 0; // 1.2.24: scelto sui semi 1131-1160 e confermato sui 1161-1190 (poppa persi 11,0 -> 6,5 s; PROPOSTA-AVVERSARI-ROTTA.md §6-7)
  function vmgPoppa(tws){ const r = rotRiga(tws); let best = -1, a = 170; ROT_TWA.forEach((t, n) => { if (t < 120) return; const v = r[n][0] * Math.cos((180 - t) * D2R); if (v > best){ best = v; a = t; } }); return a; }
  function layLee(tws, a){ const r = rotRiga(tws), x = Math.max(0, Math.min(r.length - 1.001, (a - 30) / 5)), i = Math.floor(x), f = x - i; return r[i][1] * (1 - f) + r[i + 1][1] * f; } // scarroccio in gradi con la prua a «a» gradi dal vento
  const DIS218 = true; /* 1.4.74: sotto la boa di disimpegno (targetOf). 1.4.76: in tutte le regate del Fiocco, non solo con 24 barche: anche con 6 due rivali su 800 giravano in tondo e non arrivavano (voce 219 §18). 1.4.77: anche la Deriva (§21) */
  let V92 = true; /* voce 92: sopraDaSinistra dopo il punto 2 (targetOf) */
  const PASSO_SX = 3; // metri: da sinistra della boa la retta verso il punto 0 deve passare sotto la boa di tanto (PROPOSTA-DERIVA-SU-MAIN §6; prima usava PASSO_M)
  const ABB_ATTESA = 4, ABB_CRESCE = 0.04; /* voce 222: secondi senza guadagnare 0,04 m/s dopo i quali si vira comunque; ipotesi nostre. Fino alla 1.4.83 0,02: a 3 nodi la Deriva guadagnava un filo alla volta e virava dopo 29 s */
  const V232 = { tiene: 15, vira: 15 }; /* voce 232, rivali del Fiocco con poco vento: secondi per cui, cominciato a prendere abbrivio, non si cambia idea, e per cui poi si insiste a virare; ipotesi nostre (15 come la virata lenta) */
  const U_ABBRIVIO = 1.6; // 1.1.1 (B1): m/s fino ai quali si prende abbrivio prima di virare (circa 3,1 nodi); ipotesi nostra
  const V_AVV = 0.1; // 1.1.1 (docs/PROPOSTA-PARTENZE-1B.md, A): m/s di avvicinamento sotto i quali, con gli scafi a più di una lunghezza, l'altra barca non è un pericolo; ipotesi nostra, scelta sui semi 1-20 (con 0,3: contatti +25%), confermata sui semi 21-40
  /* 1.4.10 (voce 114, docs/PROPOSTA-VOCE-114.md, «Soglie per zona»; F15 regole 14 e 16.1, F181 COLREG 8 e 17): chi ha la precedenza e ha cominciato a scansare
     all'ultimo (b.hp114) non torna alla sua rotta appena l'altra e' oltre ULTIMO lunghezze: continua lo scarto (scelto a ogni passo come prima) finche' la rotta
     che vorrebbe tenere non passa ad almeno 2 lunghezze dall'altra, e comunque per almeno T_MIN_CEDO s; esce sempre se l'altra arriva, scuffia, e' oltre D_CEDE m
     o dopo SCARTO_MAX s. Solo dopo lo sparo e oltre 40 m da boa e linea (lontano98): vicino alla boa rompeva lo scenario 5 di collaudo_avversari1b.
     Prima scansava sotto ULTIMO e tornava sopra: il 59% degli zig-zag della famiglia F2. Semi di conferma: zig-zag F2 145 -> 37, acqua libera -21%, tempo perso
     da chi ha la precedenza +14% (accettato da Ale il 7 dic: la manovra tenuta e' quella delle regole). V114H 0: com'era fino alla 1.4.9. T_MIN_CEDO: ipotesi nostre */
  let V114H = 1;
  const T_MIN_CEDO = [1.5, 3]; /* secondi: principiante, esperto */
  function esceHp(b, desired){
    const c = b.hp114, o = c.o, s = b.S, L = LB;
    if (o.fin !== null || o.dnf || o.S.capsized || R.t - c.da > SCARTO_MAX || Math.hypot(o.S.x - s.x, o.S.y - s.y) > D_CEDE) return true;
    if (R.t - c.da < T_MIN_CEDO[espB(b)]) return false;
    return (R.t >= 0 && tackOf(b) !== tackOf(o) ? passaggioScafi(b, desired, o) : passaggio(b, desired, o)) >= 2 * L;
  }
  /* 1.4.11 (voce 114, proposta M di docs/PROPOSTA-VOCE-114.md; F181 COLREG 8(b) e 8(d)): anche chi deve cedere ricorda la manovra (b.cm: con chi e da quando).
     Finche' la ricorda resta lui a cedere e alla stessa barca (lo scarto si sceglie ogni volta da capo); la dimentica quando l'altra e' passata (si allontanano
     e la rotta voluta passa ad almeno 2 lunghezze), o per i casi di sempre. Solo dopo lo sparo e oltre 40 m da boa e linea.
     R.esM (solo #collaudo): perche' finiscono le manovre ricordate. V114M 0: com'era nella 1.4.10 */
  let V114M = 1;
  function esceCm(b, desired){
    const c = b.cm, o = c.o, s = b.S, L = LB, rx = o.S.x - s.x, ry = o.S.y - s.y;
    const esci = m => { if (TOAST_LOG){ R.esM = R.esM || {}; R.esM[m] = (R.esM[m] || 0) + 1; } return true; };
    if (o.fin !== null || o.dnf || o.S.capsized) return esci("arrivata");
    if (Math.hypot(rx, ry) > D_CEDE) return esci("lontana");
    if (R.t - c.da > SCARTO_MAX) return esci("tempo massimo");
    if (R.t - c.da < T_MIN_CEDO[espB(b)]) return false;
    const wx = Math.sin(o.S.h * D2R) * o.S.u - Math.sin(s.h * D2R) * s.u, wy = -Math.cos(o.S.h * D2R) * o.S.u + Math.cos(s.h * D2R) * s.u;
    if (rx * wx + ry * wy < 0) return false; /* ancora si avvicinano */
    return (R.t >= 0 && tackOf(b) !== tackOf(o) ? passaggioScafi(b, desired, o) : passaggio(b, desired, o)) >= 2 * L ? esci("passata") : false;
  }
  /* 1.4.64, voce 214 (docs/PROPOSTA-VOCE-214.md; nel gioco solo se scelta nel menu' dell'allenamento, R.v214. 1.4.65: la variante «vhsoy» della proposta (isteresi h e s, niente prue che passano la boa dal lato sbagliato o, entro 20 m dalla boa la guida di oggi y; r e z spente, misurate e non scelte); F224, F226, F15 regole 14-18): chi deve evitare sceglie prua e andatura guardando tutte le barche vicine; le regole sono divieti.
     Senza bisogno (nessuna barca entro D_CEDE m con i centri a meno di BIS214 lunghezze entro T_CEDE s, ne' una entro ULTIMO lunghezze che si avvicina) resta la guida di oggi (cedeAvv1b).
     Costanti: ipotesi nostre, scritte nella proposta; FR_TAB e FR_T dal banco sperimentale/voce-214/frenata.js e taglio.js; quella del Fiocco (FR_TAB.fiocco) rifatta con le mani vere dei rivali e le vele nuove: sperimentale/voce-219/frenata_rivali.js (docs/PROPOSTA-VOCE-219.md §29) */
  const BIS214 = 2, P214 = 5, A214 = 90, C214 = 1, N214 = 6, DAV214 = 3, ULT214 = 3, TIENI214 = 2, PESOFR214 = 0.2, FR_T = 5.9, UMIN214 = 1.2, ISH214 = 1, ISS214 = 1, USC214 = 3, USCT214 = 3, LATO214 = 1, GIRA214 = 0, VIC214 = 2, BOA214 = 20, DEVB214 = 45; /* VIC214 (21 dic, dopo la conferma): 1 = lettera z, entro BOA214 m dalla boa da girare scarti al piu' DEVB214 gradi dalla rotta; 2 = lettera y, entro BOA214 m guida di oggi */ /* ISH214, ISS214: isteresi (21 dic, scritta dopo la conferma: lettere h e s della copia); dentro lo stato «devo evitare» si resta finche' (h) il passaggio previsto e' sotto USC214 lunghezze, o (s) per USCT214 s dall'ultimo bisogno; con tutte e due si esce quando lo dicono tutte e due. FR_T: chi lasca tutto perde il 40% della velocita' in 3 s (banco: dal 21 al 52%), u(t) = u0 exp(-t / FR_T), mai sotto UMIN214 */
  function deve214(b, o){ /* chi cede fra b e o come la giuria (anche la 18 dentro la zona), senza scrivere la memoria della regola 16 */
    if (R.giri && (subordinata(b) || subordinata(o))) return chiCede(b, o).cede === b; /* regola 21 sopra la 18, come la giuria (revisore) */
    const z = debito18(b, o); if (z) return z.deve === b;
    if (!guarda()) return chiCede(b, o).cede === b;
    const i = R.boats.indexOf(b), j = R.boats.indexOf(o), p = R.prec && R.prec[Math.min(i, j) + "-" + Math.max(i, j)], pa = p ? p.acc : undefined; /* esonero431a puo' scrivere p.acc (revisore) */
    const m = R.r16, c = m ? Object.assign({}, m) : undefined, r = chiCede1516(b, o, true); R.r16 = c; if (p) p.acc = pa; return r.cede === b;
  }
  function polU214(tws, a){ const r = rotRiga(tws), x = Math.max(0, Math.min(r.length - 1.001, (Math.abs(a) - 30) / 5)), i = Math.floor(x), f = x - i; return r[i][0] * (1 - f) + r[i + 1][0] * f; }
  /* previsione fra gli scafi: b gira verso h a ACCOSTA e va a u; o gira verso la prua che ha pubblicato e va alla sua velocita'. Si ferma sotto «stop» m.
     Ritorna la distanza minima, il primo istante sotto C214 m (tc, o null) e se al momento piu' vicino (dopo l'istante 0) b sta davanti alla prua di o entro DAV214 lunghezze */
  /* m/s persi in 3 s lascando tutto, dal banco sperimentale/voce-214/taglio.txt: venti 6, 10, 14 nodi, angoli dal vento 45-130 ogni 5 gradi. La frenata esiste dove sono almeno FR_MIN (proposta, punto 7) */
  const FR_TAB = {"deriva": [[0.61, 0.67, 0.71, 0.73, 0.75, 0.76, 0.75, 0.72, 0.66, 0.6, 0.55, 0.53, 0.5, 0.47, 0.44, 0.38, 0.26, 0.13], [1.18, 1.27, 1.36, 1.44, 1.5, 1.52, 1.45, 1.32, 1.19, 1.11, 1.07, 1.03, 0.98, 0.92, 0.71, 0.47, 0.26, 0.06], [1.45, 1.54, 1.64, 1.73, 1.84, 1.97, 2.12, 2.25, 2.35, 2.24, 2.13, 2.02, 1.91, 1.63, 1.2, 0.77, 0.37, 0.01]], "fiocco": [[0.53, 0.59, 0.64, 0.68, 0.72, 0.73, 0.72, 0.71, 0.68, 0.64, 0.59, 0.55, 0.52, 0.49, 0.43, 0.36, 0.27, 0.14], [1.04, 1.14, 1.22, 1.29, 1.34, 1.35, 1.32, 1.25, 1.18, 1.11, 1.07, 1.04, 0.95, 0.81, 0.66, 0.45, 0.25, 0.08], [1.55, 1.73, 1.9, 2.13, 2.4, 2.52, 2.5, 2.43, 2.45, 2.27, 2.08, 1.89, 1.63, 1.35, 0.95, 0.6, 0.29, 0.04]]}, FR_MIN = 0.5;
  function frenaUtile(twa, tws){ const T = FR_TAB[R.fiocco ? "fiocco" : "deriva"], a = Math.abs(twa); if (a < 45 || a > 130) return false;
    const kn = Math.max(6, Math.min(14, tws * 1.9438)), i = Math.min(1, Math.floor((kn - 6) / 4)), f = (kn - 6 - 4 * i) / 4, j = Math.min(T[0].length - 2, Math.floor((a - 45) / 5)), g = (a - 45 - 5 * j) / 5;
    const v = k => T[k][j] * (1 - g) + T[k][j + 1] * g; return v(i) * (1 - f) + v(i + 1) * f >= FR_MIN; }
  const uFr = (u0, t) => Math.max(UMIN214, u0 * Math.exp(-t / FR_T));
  function gira214(b, h, sempre){ /* di quanto gira la prua andando verso h senza passare col vento in prua ne' in poppa (le scelte sono sulle stesse mure); lettera r per sim214, sempre per storta214 (21 dic) */
    const s = b.S; if (!(GIRA214 || sempre)) return norm180(h - s.h); const tw = windOf(b), t0 = norm180(tw - s.h), t1 = norm180(tw - h);
    return t0 !== 0 && sgn(t0) === sgn(t1) ? t0 - t1 : norm180(h - s.h); }
  function sim214(b, h, u, o, stop, T, fr){ /* fr: b frena (velocita' che cala da quella di adesso); o frena se ha pubblicato u214 */
    const s = b.S, h2 = LB / 2, dh = gira214(b, h), gv = sgn(dh), tg = Math.abs(dh) / ACCOSTA;
    const ho = o.nd214 != null ? o.nd214 : o.ndCede != null ? o.ndCede : o.S.h, uo = o.S.u, ofr = o.u214 != null, dho = GIRA214 ? gira214(o, ho) : norm180(ho - o.S.h), tgo = Math.abs(dho) / ACCOSTA, gvo = sgn(dho);
    let px = s.x, py = s.y, qx = o.S.x, qy = o.S.y, min = 1e9, tc = null, dav = false;
    for (let t = 0; t <= T + 1e-9; t += PASSO_ACC){
      const hh = t < tg ? s.h + gv * ACCOSTA * t : h, fx = Math.sin(hh * D2R), fy = -Math.cos(hh * D2R), hq = t < tgo ? o.S.h + gvo * ACCOSTA * t : ho, gx = Math.sin(hq * D2R), gy = -Math.cos(hq * D2R);
      const ox = px - qx, oy = py - qy, lim = (tc === null && min < C214 ? C214 : min) + LB + 1e-6, d = ox * ox + oy * oy > lim * lim ? 1e9 : distSeg(px - fx * h2, py - fy * h2, px + fx * h2, py + fy * h2, qx - gx * h2, qy - gy * h2, qx + gx * h2, qy + gy * h2); /* voce 218: fra i centri c'e' piu' del minimo trovato piu' una lunghezza: la distanza fra gli scafi non puo' scendere sotto, il conto si salta (stesso risultato) */
      if (d < C214 && tc === null) tc = t;
      if (d < min){ min = d; const ex = px - (qx + gx * h2), ey = py - (qy + gy * h2); dav = t > 0 && ex * gx + ey * gy > 0 && Math.hypot(ex, ey) < DAV214 * LB; }
      if (min < stop) break;
      const ub = fr ? uFr(s.u, t) : u, uq = ofr ? uFr(uo, t) : uo;
      px += fx * ub * PASSO_ACC; py += fy * ub * PASSO_ACC; qx += gx * uq * PASSO_ACC; qy += gy * uq * PASSO_ACC;
    }
    return { min, tc, dav };
  }
  function bisogno214(b, K){ K = K === undefined ? BIS214 : K;
    const s = b.S, L = LB, vx = Math.sin(s.h * D2R) * s.u, vy = -Math.cos(s.h * D2R) * s.u;
    for (const o of R.boats){
      if (o === b || o.fin !== null || o.dnf || o.S.capsized) continue;
      const rx = o.S.x - s.x, ry = o.S.y - s.y, d = Math.hypot(rx, ry); if (d > D_CEDE) continue;
      const wx = Math.sin(o.S.h * D2R) * o.S.u - vx, wy = -Math.cos(o.S.h * D2R) * o.S.u - vy, w2 = wx * wx + wy * wy, t = w2 > 1e-6 ? Math.max(0, -(rx * wx + ry * wy) / w2) : 0;
      if (t <= T_CEDE && Math.hypot(rx + wx * t, ry + wy * t) < K * L) return true;
      if (K > 0 && d < ULTIMO * L && rx * wx + ry * wy < 0) return true; /* come la condizione «vic» della voce 98 */
    }
    return false;
  }
  function storta214(b, h, u, m){ /* lettera o (21 dic, dopo la conferma): la rotta prevista (accosta a ACCOSTA, poi dritta a u) attraversa entro T_CEDE s la semiretta d'uscita della boa nel verso sbagliato, come la conta roundCheck */
    const s = b.S, dh = gira214(b, h, true), gv = sgn(dh), tg = Math.abs(dh) / ACCOSTA, sg = m.sb ? -1 : 1; let px = s.x, py = s.y, pa = null;
    for (let t = 0; t <= T_CEDE + 1e-9; t += 0.5){
      const hh = t < tg ? s.h + gv * ACCOSTA * t : h;
      if (Math.hypot(px - m.x, py - m.y) >= 1.5){ const a = sg * norm180(bearingTo(m, { x: px, y: py }) - m.out); if (pa !== null && Math.abs(a) <= 90 && Math.abs(pa) <= 90 && pa < 0 && a >= 0) return true; /* roundCheck: da pa >= 0 ad a < 0 e' il giro giusto (+1), il contrario e' il lato sbagliato (revisore, 21 dic: prima era rovesciato) */ pa = a; }
      px += Math.sin(hh * D2R) * u * 0.5; py -= Math.cos(hh * D2R) * u * 0.5;
    }
    return false;
  }
  /* voce 216 (docs/PROPOSTA-VOCE-216.md; F228), «B4+F2d30»: solo dove e' stata misurata e confermata, cioe' Fiocco, 24 barche, «guardano tutte». Due pezzi:
     B4: in arrivo e attesa, fino a VIA216 s dal via, chi cede usa cede214; poi torna la guida di oggi (frena114);
     aiuto DICHIARATO, oltre la fisica: da DOPO216 s dopo il via la frenata che un rivale sta gia' facendo (frena214) rende di piu' (tempo caratteristico TAU216 s).
     Mai quando c'e' di mezzo il giocatore (Ale, 22 dic): niente aiuto a chi lo ha entro D_CEDE m, cioe' nella distanza in cui la guida ne tiene conto. Costanti: ipotesi nostre */
  const VIA216 = -60, DOPO216 = 30, TAU216 = 2, N216 = 24;
  const p216 = () => !!(R.v214 && R.fiocco && R.boats.length === N216);
  const conMe216 = b => R.boats.some(o => o.me && o.fin === null && !o.dnf && Math.hypot(o.S.x - b.S.x, o.S.y - b.S.y) <= D_CEDE);
  function aiuto216(b, dt){ const s = b.S; if (b.me || b.fin !== null || R.t < DOPO216 || !b.frena214 || s.u <= UMIN214 || !p216() || (b.cedeA && b.cedeA.me) || conMe216(b)) return; /* cedeA: la decisione di frenare per il giocatore resta TIENI214 s anche se intanto esce dai D_CEDE m (revisore) */
    const k = Math.exp(-dt / TAU216); s.u *= k; s.vl *= k; R.t216 = (R.t216 || 0) + dt; }
  function esci214(b){ b.d214 = null; b.nd214 = null; b.u214 = null; b.frena214 = false; } /* nd214, u214 e frena214 si azzerano anche a ogni passo, all'inizio di aiControl */
  /* voce 218 S (docs/PROPOSTA-VOCE-218.md §9): in poppa chi deve cedere puo' anche strambare. Le scelte sono sulle stesse mure e oltre 130 gradi non si frena: restava solo orzare, verso l'altra.
     STR218: fra le scelte entra una prua sull'altra mura, giudicata con gli stessi divieti e con chi cede ricalcolato sulle mure nuove. ROT218: chi in poppa vuole gia' strambare e deve cedere
     misura gli scarti dalla sua rotta di poppa, non dalla bolina stretta. Costanti: ipotesi nostre */
  const STR218 = true, ROT218 = true, POPPA218 = 130, MIN218 = 4, BOA218 = 40, DEV218 = 15;
  const DER_P218 = true; /* dalla 1.4.69: i pezzi prima del via (voci 216 B4 e 218 P) anche alla Deriva a 24 barche, senza l'aiuto alla frenata (docs/PROPOSTA-VOCE-218.md §9.31) */
  const via218 = () => p216() || (DER_P218 && der218());
  const DER_S218 = false; /* la strambata anche alla Deriva: bocciata, troppe scuffie (§9.25) */
  const p218 = b => STR218 && (p216() || (DER_S218 && der218())) && R.t >= 0 && b.leg >= 1;
  const der218 = () => !!(R && R.v214 && !R.fiocco && R.boats.length === N216);
  /* voce 218 P: prima del via non si cambia mure addosso a un'altra barca (regole 13 e 15): se la rotta nuova passa a meno di 2 lunghezze da qualcuno si tiene il bordo, al piu' RINV218 s di fila.
     AVV218: la guida cede214 anche in avvicinamento, fino a FINO218 s dal via */
  const VIR218 = true, AVV218 = true, RINV218 = 6, FINO218 = -15;
  /* 1.4.73 (oss. 192, §9.36), solo Fiocco 24 «guardano tutte»: chi e' partito in anticipo, deve cedere e per tornare vuole l'altra mura misura gli scarti dalla sua rotta di ritorno,
     girata sulle mure che ha; prima li misurava dalla bolina stretta e si allontanava dalla linea finche' aveva una barca accanto */
  const OCS218 = true;
  const COR218 = true; /* revisore: la prua tenuta e' quella dell'inizio del rinvio, i 6 s non ripartono finche' non si cambiano mure (o si esce dall'avvicinamento), e fuori da cede214 non resta la sua decisione vecchia */
  function rinvia218(b, desired, twd, side, ai){
    const cambia = sgn(norm180(twd - desired)) !== side;
    if (COR218){ if (side !== b.rvS || R.t - (b.rvU ?? -1e9) > 0.5) b.rv218 = null; b.rvS = side; b.rvU = R.t; }
    if (!VIR218 || !via218() || R.t >= 0 || b.leg !== 0 || b.goStart || b.virando || !side || !cambia || passaggio(b, desired) >= 2 * LB){ if (!COR218 && !cambia) b.rv218 = null; return desired; }
    if (b.rv218 == null){ b.rv218 = R.t; b.rvH = b.S.h; } if (R.t - b.rv218 > RINV218) return desired;
    const a = Math.abs(norm180(twd - (COR218 ? b.rvH : b.S.h))); R.n218r = (R.n218r || 0) + 1; return twd - side * Math.min(172, Math.max(ai.up, a)); }
  const SP15 = true; /* revisore: chi strambando prende la precedenza deve prima dare spazio (regola 15): quella barca conta ancora fra chi va lasciata passare; e niente strambate vicino all'arrivo */
  function relMure218(b, h, vic, rel){ const s = b.S, h0 = s.h, m = new Map(); s.h = h; for (const o of vic){ const d = deve214(b, o) || (SP15 && rel.get(o).deve); m.set(o, { deve: d, ha: !d && deve214(o, b) }); } s.h = h0; return m; }
  function cede214(b, desired, twd, side, ai){
    const s = b.S, L = LB, w = windAt(s.x, s.y);
    if (b.virando){ b.t214 = null; if (b.d214){ esci214(b); b.cedeA = null; b.cedeDa = null; b.rottaU = null; } return cedeAvv1b(b, desired, twd, side, ai); }
    if (VIC214 === 2){ const m = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null; /* lettera y: entro BOA214 m dalla boa da girare decide la guida di oggi, con le sue memorie intatte (revisore, 21 dic: prima il controllo veniva dopo l'azzeramento e dopo la decisione tenuta) */
      if (m && Math.hypot(m.x - s.x, m.y - s.y) < BOA214){ R.n214y = (R.n214y || 0) + 1; b.t214 = null; if (b.d214){ esci214(b); b.cedeA = null; b.cedeDa = null; b.rottaU = null; } return cedeAvv1b(b, desired, twd, side, ai); } }
    const vic = R.boats.filter(o => o !== b && o.fin === null && !o.dnf && !o.S.capsized && Math.hypot(o.S.x - s.x, o.S.y - s.y) <= D_CEDE);
    /* decisione tenuta TIENI214 s, salvo contatto entro 2 s o cambio di mure di b o della barca a cui cedeva */
    const D = b.d214;
    if (D && R.t < D.fino && (tackOf(b) === D.tb || D.str) && b.leg === D.leg && !(D.o && (D.o.fin !== null || D.o.dnf || D.o.S.capsized || tackOf(D.o) !== D.to)) && !vic.some(o => sim214(b, D.h, D.u, o, C214, 2, D.fr).tc !== null)){
      b.frena214 = D.fr; b.nd214 = D.h; b.u214 = D.fr ? 1 : null; R.n214t = (R.n214t || 0) + 1; return D.h; }
    const bis = bisogno214(b); if (bis) b.t214 = R.t;
    const resta = !bis && b.t214 != null && ((ISH214 && bisogno214(b, USC214)) || (ISS214 && R.t - b.t214 < USCT214)); if (resta) R.n214i = (R.n214i || 0) + 1;
    if (!bis && !resta){ b.t214 = null; if (D || b.nd214 != null){ esci214(b); b.cedeA = null; b.cedeDa = null; b.rottaU = null; } return cedeAvv1b(b, desired, twd, side, ai); }
    b.hp114 = null; b.cm = null; b.cedeDa = null; b.rottaU = null;
    /* chi cede a chi: tenuto finche' l'altra resta entro D_CEDE m e nessuna delle due cambia mure */
    /* chi cede a chi: rifatto a ogni decisione nuova (revisore); resta fermo solo «cedo a quella barca» (la decisione di prima), finche' e' entro D_CEDE m, nessuna delle due cambia mure e non si apre un debito della 18 */
    const rel = new Map(), Dp = D && D.o && vic.includes(D.o) && tackOf(D.o) === D.to && tackOf(b) === D.tb && b.leg === D.leg && !!debito18(b, D.o) === D.z18 ? D.o : null;
    for (const o of vic) rel.set(o, { deve: o === Dp ? true : deve214(b, o), ha: o === Dp ? false : deve214(o, b) }); /* ha: o deve tenersi lontana da b (regole 15 e 16 per b) */
    const devoA = vic.filter(o => rel.get(o).deve);
    const lato = side, dd218 = norm180(twd - desired), rotta = sgn(dd218) === side ? desired : (ROT218 && p218(b) && Math.abs(dd218) > POPPA218) || (OCS218 && p216() && b.ocs && Math.abs(dd218) > 90) ? twd - side * Math.min(172, Math.abs(dd218)) : twd - side * ai.up;
    const d0 = new Map(vic.map(o => [o, sim214(b, s.h, s.u, o, -1, 0).min])); /* distanza fra gli scafi adesso */
    const uPol = h => Math.max(UMIN214, polU214(w.tws, norm180(twd - h)));
    /* ostacolo: barca a cui b non deve cedere, con contatto entro ULT214 s o scafo gia' entro ULTIMO lunghezze */
    const ost = (o, r, q = rel) => !q.get(o).deve && (d0.get(o) < ULTIMO * L || (r.tc !== null && r.tc <= ULT214));
    if (!devoA.length){ /* chi ha la precedenza e non deve evitare nessuno tiene la rotta, se tenendola non ha ostacoli */
      const u = uPol(desired); if (!vic.some(o => ost(o, sim214(b, desired, u, o, -1, T_CEDE)))){ if (D || b.nd214 != null) esci214(b); b.cedeA = null; return desired; } }
    /* le scelte: prue ogni P214 gradi entro A214 dalla rotta voluta, sulle stesse mure, coi filtri di oggi */
    const mk = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null, boa = mk && mk.out !== undefined && Math.hypot(mk.x - s.x, mk.y - s.y) < 40 ? { x: mk.x, y: mk.y, ox: Math.sin(mk.out * D2R), oy: -Math.cos(mk.out * D2R) } : null;
    const vB = (() => { const m = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null; return !!m && Math.hypot(m.x - s.x, m.y - s.y) < BOA214; })();
    const C = [], tieni207 = new Map(), mL = b.leg >= 1 && b.leg <= R.marks.length && !R.marks[b.leg - 1].g && R.marks[b.leg - 1].out !== undefined ? R.marks[b.leg - 1] : null;
    for (let k = -A214 / P214; k <= A214 / P214; k++){
      const h = norm360(rotta + k * P214), t2 = norm180(twd - h);
      if (sgn(t2) !== lato || Math.abs(t2) < ai.up - 2 || Math.abs(t2) > 172) continue;
      if (Math.abs(norm180(twd - rotta)) > 100 && Math.abs(t2) < 90) continue; /* chi scende non torna verso la bolina */
      if (s.u < U_ABBRIVIO && Math.abs(t2) < ai.up + 10) continue; /* lenta non orza */
      if (boa){ const px = s.x + Math.sin(h * D2R) * 25, py = s.y - Math.cos(h * D2R) * 25; if (Math.hypot(px - boa.x, py - boa.y) < Math.hypot(s.x - boa.x, s.y - boa.y) - 10 && (px - boa.x) * boa.ox + (py - boa.y) * boa.oy < 0) continue; }
      if (VIC214 === 1 && vB && Math.abs(k * P214) > DEVB214) continue;
      if (LATO214 && mL && storta214(b, h, uPol(h), mL)){ R.n214o = (R.n214o || 0) + 1; continue; }
      let ad = false; /* voce 207: con le stesse mure non si gira addosso a chi si deve lasciar passare */
      for (const o of devoA) if (tackOf(o) === tackOf(b)){ const dn = norm180(h - s.h), relB = norm180(bearingTo(s, o.S) - s.h); if (Math.abs(dn) > 0.5 && (dn > 0) === (relB >= 0)){ const g = sim214(b, h, uPol(h), o, -1, T_CEDE).min; if (g < L){ if (!tieni207.has(o)) tieni207.set(o, sim214(b, s.h, uPol(s.h), o, -1, T_CEDE).min); if (g <= tieni207.get(o)){ ad = true; break; } } } }
      if (ad) continue;
      const up = uPol(h); C.push({ h, fr: false, u: up, dev: Math.abs(k * P214) });
      if (frenaUtile(t2, w.tws) && s.u > UMIN214) C.push({ h, fr: true, u: uFr(s.u, 3), dev: Math.abs(k * P214) }); /* u: la velocita' fra 3 s, solo per il conto veloce */
    }
    let relS = null; /* voce 218 S: la strambata fra le scelte */
    if (p218(b) && Math.abs(dd218) > POPPA218 && Math.abs(norm180(twd - s.h)) > 90 && R.t - (b.tGybe ?? -1e9) >= MIN218 && (mk ? Math.hypot(mk.x - s.x, mk.y - s.y) > BOA218 : !SP15 || Math.abs(toWF(s.x, s.y)[1]) > BOA218) && devoA.some(o => tackOf(o) !== tackOf(b))){
      const h = norm360(twd + side * Math.min(172, Math.abs(dd218))); if (!(LATO214 && mL && storta214(b, h, uPol(h), mL))){ relS = relMure218(b, h, vic, rel); C.push({ h, fr: false, u: uPol(h), dev: sgn(dd218) === side ? DEV218 : 0, str: true }); } }
    if (!C.length){ esci214(b); b.cedeA = null; return cedeAvv1b(b, desired, twd, side, ai); }
    const relDi = c => c.str ? relS : rel, muraDi = c => c.str ? -side : tackOf(b);
    /* conto veloce fra i centri, in linea retta: tf = primo istante sotto LB + C214 m (prima di ogni contatto fra gli scafi); vietata se i centri passano sotto 2 lunghezze da chi va lasciata passare */
    const costo = c => 1 / Math.max(0.05, c.tau) + c.dev / 90 + (c.fr ? PESOFR214 : 0);
    for (const c of C){
      const vx = Math.sin(c.h * D2R) * c.u, vy = -Math.cos(c.h * D2R) * c.u; let tf = T_CEDE, viet = false;
      for (const o of vic){
        const ho = o.nd214 != null ? o.nd214 : o.ndCede != null ? o.ndCede : o.S.h, uo = o.u214 != null ? uFr(o.S.u, 3) : o.S.u, rx = o.S.x - s.x, ry = o.S.y - s.y;
        const wx = Math.sin(ho * D2R) * uo - vx, wy = -Math.cos(ho * D2R) * uo - vy, w2 = wx * wx + wy * wy, t = w2 > 1e-6 ? clamp(-(rx * wx + ry * wy) / w2, 0, T_CEDE) : 0, dm = Math.hypot(rx + wx * t, ry + wy * t), lim = L + C214;
        let tt = null; if (Math.hypot(rx, ry) < lim) tt = 0; else if (dm < lim){ const a = w2, bq = 2 * (rx * wx + ry * wy), cq = rx * rx + ry * ry - lim * lim, dsc = bq * bq - 4 * a * cq; if (dsc >= 0) tt = (-bq - Math.sqrt(dsc)) / (2 * a); }
        const dev = relDi(c).get(o).deve; if (dev && dm < Math.min(2 * L, Math.hypot(rx, ry) - 0.05)) viet = true;
        if (dev && t > 0 && tackOf(o) !== muraDi(c)){ const gx = Math.sin(ho * D2R), gy = -Math.cos(ho * D2R), ex = -(rx + wx * t) - gx * LB / 2, ey = -(ry + wy * t) - gy * LB / 2; if (ex * gx + ey * gy > 0 && Math.hypot(ex, ey) < DAV214 * L) viet = true; } /* b davanti alla prua di o al momento piu' vicino */
        if (tt !== null && (dev || d0.get(o) < ULTIMO * L || tt <= ULT214)) tf = Math.min(tf, tt);
      }
      c.tau = tf; c.vietF = viet; c.cf = costo(c);
    }
    C.sort((a, z) => (a.vietF - z.vietF) || (a.cf - z.cf));
    /* conto fra gli scafi per le N214 migliori */
    const hold = vic.some(o => rel.get(o).ha || (SP15 && relS && relS.get(o).ha)) ? sim214Hold(b, vic, uPol) : { tau: 0, min: new Map() }, E = [];
    let nOk = 0;
    for (const c of C){ if (nOk >= N214 || (E.length >= N214 && c.vietF)) break; /* fino a N214 scelte permesse (revisore); oltre le prime N214, solo quelle permesse dal conto veloce */
      let tau = T_CEDE, viet = false, marg = 1e9; /* marg: lo spazio lasciato a chi va lasciata passare (zero se le si passa davanti), per il ripiego */
      for (const o of vic){
        const r0 = relDi(c).get(o), dz = d0.get(o), r = sim214(b, c.h, c.u, o, -1, T_CEDE, c.fr);
        if (r0.deve){ if (r.tc !== null) tau = Math.min(tau, r.tc); const dv = tackOf(o) !== muraDi(c) && r.dav; marg = Math.min(marg, dv ? 0 : r.min);
          if (r.min < Math.min(2 * L, dz - 0.05) || dv) viet = true; }
        else { if (ost(o, r, relDi(c)) && r.tc !== null) tau = Math.min(tau, r.tc);
          if (r0.ha && hold.tau > ULT214 && r.min < hold.min.get(o) - 0.05) viet = true; } /* regole 16.1 e 15: chi ha la precedenza non stringe chi deve stargli lontano, salvo contatto entro ULT214 s */
      }
      c.tau = tau; c.viet = viet; c.marg = marg; c.ce = costo(c); E.push(c); if (!viet) nOk++;
    }
    const ok = E.filter(c => !c.viet);
    let sc = ok.length ? ok.reduce((m, c) => c.ce < m.ce ? c : m) : E.reduce((m, c) => (c.tau > m.tau + 1e-9 || (Math.abs(c.tau - m.tau) <= 1e-9 && (c.marg > m.marg + 0.05 || (Math.abs(c.marg - m.marg) <= 0.05 && (c.fr > m.fr || (c.fr === m.fr && c.ce < m.ce)))))) ? c : m); /* ripiego: tau piu' lungo, poi piu' spazio a chi va lasciata passare, poi la frenata */
    R.n214 = (R.n214 || 0) + 1; if (!ok.length) R.n214v = (R.n214v || 0) + 1; if (sc.fr) R.n214f = (R.n214f || 0) + 1;
    if (sc.str){ R.n218 = (R.n218 || 0) + 1; if (b.side === side) cambiaBordo(b, ai); }
    const devoS = sc.str ? vic.filter(o => relS.get(o).deve) : devoA, oc = devoS.length ? devoS.reduce((m, o) => d0.get(o) < d0.get(m) ? o : m) : null;
    b.cedeA = oc; b.frena214 = sc.fr; b.nd214 = sc.h; b.u214 = sc.fr ? 1 : null; /* u214: solo un segnale «frena», gli altri la prevedono con uFr */
    b.d214 = { h: sc.h, fr: sc.fr, u: sc.u, fino: R.t + TIENI214, tb: muraDi(sc), str: !!sc.str, o: oc, to: oc ? tackOf(oc) : 0, leg: b.leg, z18: oc ? !!debito18(b, oc) : false };
    return sc.h;
  }
  function sim214Hold(b, vic, uPol){ /* tenendo la prua di adesso: distanza minima con ciascuna barca e primo contatto */
    const min = new Map(); let tau = T_CEDE;
    for (const o of vic){ const r = sim214(b, b.S.h, uPol(b.S.h), o, -1, T_CEDE); min.set(o, r.min); if (r.tc !== null) tau = Math.min(tau, r.tc); }
    return { min, tau };
  }
  function cedeAvv1b(b, desired, twd, side, ai){
    const s = b.S, L = LB, vx = Math.sin(s.h * D2R) * s.u, vy = -Math.cos(s.h * D2R) * s.u;
    if (b.virando) return desired; // a virata in corso la si finisce
    if (b.hp114 && (!V114H || esceHp(b, desired))) b.hp114 = null; /* 1.4.10 (voce 114) */
    if (b.cm && (!V114M || esceCm(b, desired))) b.cm = null; /* 1.4.11 */
    let best = null, bt = 1e9;
    const mk98 = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null, lontano98 = b.leg >= 1 && (!mk98 || Math.hypot(mk98.x - s.x, mk98.y - s.y) >= 40) && Math.abs(toWF(s.x, s.y)[1]) >= 40 || (V114S && b.leg === 0 && R.t < 0 && !!b.mem114); /* voce 114 passo 2: memoria in ARRIVO e ATTESA */ /* 1.3.79: la regola della voce 98 vale lasciata la linea e lontano dalla boa da girare (40 m, la distanza di «vicino alla boa» qui sotto): alla boa tre rivali insieme non giravano piu' entro 60 s (collaudo_avversari1b, scenario 5). 1.3.80: e a 40 m o piu' dalla linea di partenza e arrivo (subito dopo il via cambiava la storia delle regate costruite dai collaudi: collaudo_regola21 K4, seme 405) */
    for (const o of R.boats){ // la barca col contatto più vicino nel tempo: chi passa a meno di due lunghezze entro T_CEDE s
      if (o === b || o.fin !== null || o.dnf || o.S.capsized) continue;
      const rx = o.S.x - s.x, ry = o.S.y - s.y, d = Math.hypot(rx, ry); if (d > D_CEDE) continue;
      const wx = Math.sin(o.S.h * D2R) * o.S.u - vx, wy = -Math.cos(o.S.h * D2R) * o.S.u - vy, w2 = wx * wx + wy * wy;
      const t = w2 > 1e-6 ? Math.max(0, -(rx * wx + ry * wy) / w2) : 0; // fra quanti secondi si è più vicini
      if (b.leg === 0 && d > L && -(rx * wx + ry * wy) / d < V_AVV && !(o === b.cedeA && t > 0)) continue; // 1.1.1: in partenza due barche che non si avvicinano (per esempio parallele alla stessa velocità) non si cedono: prima si cedevano
      /* voce 98 (docs/PROPOSTA-REGOLA-17.md, oss. 154; F15 regola 14): nelle regate di Deriva, dopo lo sparo, lasciata la linea e lontano dalla boa (1.3.79: in partenza la Blu del seme 11 dei salti finiva in poppa e non partiva), con le stesse mure (1.3.80: fra mure diverse chi ha la precedenza tiene la rotta, regola 16; scostandosi faceva nascere contatti, collaudo_giri D2 in Firefox), che non stia scontando o tornando dietro la linea (regola 21: tocca a lei stare lontano; i rivali urtavano il giocatore che girava, collaudo_regola21 K4), una barca a meno di ULTIMO lunghezze che si avvicina conta subito per chi ha la precedenza,
         anche se il momento dei centri piu' vicini e' oltre T_CEDE: due barche quasi parallele si toccano con i centri ancora a 3 m, 15-35 s prima di quel momento */
      const vic = V98 && guarda() && R.t >= 0 && lontano98 && tackOf(b) === tackOf(o) && !(R.giri && subordinata(o)) && d < ULTIMO * L && rx * wx + ry * wy < 0 && chiCede(b, o).cede !== b, tt = vic ? 0 : t; /* solo chi ha la precedenza di base (10-13): chiCede non scrive niente, chiCede1516 si' (R.r16) */
      if (tt >= bt || (!vic && (t > T_CEDE || (Math.hypot(rx + wx * t, ry + wy * t) > 2 * L && !(o === b.cedeA && t > 0))))) continue; // chi sta già cedendo continua finché non si allontanano: altrimenti appena poggiato la previsione dice «passi», 
      bt = tt; best = { o, d, vic };
    }
    if (b.hp114 && !lontano98) b.hp114 = null; /* 1.4.10: vicino a boa e linea niente memoria */
    if (b.cm && !lontano98){ if (TOAST_LOG){ R.esM = R.esM || {}; R.esM.vicino = (R.esM.vicino || 0) + 1; } b.cm = null; }
    if (b.cm){ if (best && best.o !== b.cm.o){ if (TOAST_LOG){ R.esM = R.esM || {}; R.esM.terza = (R.esM.terza || 0) + 1; } b.cm = null; } else best = { o: b.cm.o, d: Math.hypot(b.cm.o.S.x - s.x, b.cm.o.S.y - s.y), vic: false }; } /* 1.4.11: si continua con la stessa barca, salvo una terza piu' vicina nel tempo */
    if (!best && b.hp114) best = { o: b.hp114.o, d: Math.hypot(b.hp114.o.S.x - s.x, b.hp114.o.S.y - s.y), vic: false }; /* 1.4.10: chi ha la precedenza continua lo scarto */
    if (!best){ b.cedeA = null; b.rottaU = null; b.cedeDa = null; return desired; }
    const o = best.o, devo = b.cm ? true : (guarda() && R.t >= 0 ? chiCede1516(b, o, true) : chiCede(b, o)).cede === b; b.cedeA = devo ? o : null; // 1.3.11: in Deriva anche le regole 15 e 16; 1.3.56: solo dopo lo sparo
    // ha la precedenza: tiene la rotta (regole 14 e 16) fino a ULTIMO lunghezze
    if (devo || (b.hp114 && b.hp114.o !== o)) b.hp114 = null;
    if (!devo && best.d > ULTIMO * L && !b.hp114){ b.rottaU = null; return desired; }
    /* 1.3.84 (voce 105, regola 14): anche all'ultimo si tiene la rotta se l'altra si tiene lontana (per esempio sta gia' passando di poppa); uno scarto cominciato si finisce.
       Solo lontano da boa e linea (lontano98, 40 m): vicino alla boa i contatti crescevano (banco F5, semi 12401-13600: 53 -> 75) */
    if (!devo && V105A && guarda() && R.t >= 0 && !best.vic && lontano98 && (b.rottaU === null || b.rottaU === undefined) && distScafi(b, o) >= MARGINE_14) return desired;
    if (b.cedeDa === null || b.cedeDa === undefined){ b.cedeDa = R.t; b.cedeH = s.h; } /* cedeH: la prua di quando è cominciato lo scarto, base fissa degli scarti di chi cede */
    if (R.t - b.cedeDa > SCARTO_MAX && !b.cm){ b.rottaU = null; return desired; } // nessuno scarto dura per sempre: due barche parallele e vicine si tenevano a vicenda su una rotta (misurato: 2 barche mai arrivate)
    if (devo) b.rottaU = null; else if (b.rottaU === null || b.rottaU === undefined) b.rottaU = best.vic ? desired : s.h; /* 1.3.79: con la regola della voce 98 si parte dalla rotta voluta; dalla prua di adesso, gia' poggiata, gli scarti si sommavano (non_partite salti, seme 11: la Blu in poppa piena lontano dalla linea) */ // la rotta di quando è cominciato lo scarto: rifatto da quella di adesso, a ogni istante si sommerebbe
    // Deriva, fette 2 e 3 (docs/PROPOSTA-AVVERSARI-DERIVA.md): si prova lo scarto più piccolo che passa lontano da TUTTE le barche vicine. Chi cede parte dalla rotta che vuole,
    // chi ha la precedenza dalla rotta che ha: mai dentro l'angolo morto né oltre il vento, e quindi niente ritorni di bolina a chi sta scendendo.
    const lato = devo ? side : (sgn(norm180(twd - b.rottaU)) || side);
    const rotta = devo ? (sgn(norm180(twd - desired)) === side ? desired : twd - side * ai.up) : b.rottaU;
    const relB = norm180(bearingTo(s, o.S) - s.h);
    const prima = devo && tackOf(b) !== tackOf(o) ? -lato : (relB >= 0 ? -1 : 1); // la direzione preferita: mure diverse poggia e passa di poppa; se no, via dall'altra barca
    const mk = b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null, boa = mk && mk.out !== undefined && Math.hypot(mk.x - s.x, mk.y - s.y) < 40 ? { x: mk.x, y: mk.y, ox: Math.sin(mk.out * D2R), oy: -Math.cos(mk.out * D2R) } : null;
    let scelta = null, meglio = -1;
    /* 1.3.71 (voce 2, caso 81, docs/PROPOSTA-AVVERSARI-DERIVA.md §13.4-13.9): dopo lo sparo, chi cede a una barca con le mure diverse prova gli scarti anche dalla prua che
       aveva quando lo scarto è cominciato (dal traverso, partendo dalla bolina, poggiava al massimo a 110°) e li giudica con passaggioScafi. Solo fra mure diverse:
       con le stesse mure le coppie dopo il via crescevano (28 -> 47 su 450 regate) */
    const nuova = devo && R.t >= 0 && tackOf(b) !== tackOf(o);
    let tieni = null; const addosso = nd => { const dn = norm180(nd - s.h); if (!V207A || !devo || nuova || R.t < 0 || Math.abs(dn) > 0.5 && (dn > 0) !== (relB >= 0)) return false;
      const g = passaggioScafi(b, nd, o); if (g >= L) return false; if (tieni === null) tieni = passaggioScafi(b, s.h, o); return g <= tieni; };
    for (const base of nuova ? [rotta, b.cedeH] : [rotta]) for (const da of devo ? SCARTI : SCARTI.slice(0, 3)) for (const dir of [prima, -prima]){
      const nd = base + dir * da, t2 = norm180(twd - nd);
      if (sgn(t2) !== lato || Math.abs(t2) < ai.up - 2 || Math.abs(t2) > 172) continue;
      if (Math.abs(norm180(twd - rotta)) > 100 && Math.abs(t2) < 90) continue; // chi scende non torna verso la bolina per cedere (osservazione 80)
      if (s.u < U_ABBRIVIO && Math.abs(t2) < ai.up + 10) continue; // lenta non orza: si pianterebbe (dalla misura: piantate al via)
      if (boa){ const px = s.x + Math.sin(nd * D2R) * 25, py = s.y - Math.cos(nd * D2R) * 25; if (Math.hypot(px - boa.x, py - boa.y) < Math.hypot(s.x - boa.x, s.y - boa.y) - 10 && (px - boa.x) * boa.ox + (py - boa.y) * boa.oy < 0) continue; } // vicino alla boa non si taglia dalla parte interna
      if (addosso(nd)) continue; /* voce 207 */
      const lib = nuova ? passaggioScafi(b, nd) : passaggio(b, nd); /* 1.3.71: due lunghezze libere fra gli scafi, con l'accostata */
      if (lib >= 2 * L){ if (V114H && !devo && !b.hp114 && lontano98) b.hp114 = { o, da: R.t }; if (V114M && devo && lontano98 && !b.cm) b.cm = { o, da: R.t }; return nd; } /* 1.4.10 e 1.4.11: comincia la memoria */
      if (lib > meglio){ meglio = lib; scelta = nd; }
    }
    if (scelta !== null && V114H && !devo && !b.hp114 && lontano98) b.hp114 = { o, da: R.t };
    if (scelta !== null && V114M && devo && lontano98 && !b.cm) b.cm = { o, da: R.t };
    return scelta === null ? (addosso(desired) ? s.h : desired) : scelta;
  }
  const GYBE_MIN = 10, SCARTO_MAX = 25; // secondi, ipotesi nostre
  const FUORI_T = 15; // Deriva, fetta 4: secondi prima del via in cui si guarda dove si taglierà la linea; ipotesi nostra
  // 1.2.19 (docs/PROPOSTA-PARTENZA-ESTREMITA.md, parte A): chi in attesa taglierebbe la linea più a sinistra di X_RIPOS (metri dal centro) con più di T_RIPOS s
  // al via torna al punto di ritrovo e rifà l'avvicinamento: prima scivolava oltre lo spillo (14% delle partenze del torneo, ora 2%). Ipotesi nostre, scelte sui
  // semi 601-640 fra -33/-29/-25 e 30/40/50 s; decise sulle regate del torneo, semi 681-760 (§12). __sv.ripos(null) le spegne per le misure
  let X_RIPOS = -25, T_RIPOS = 40;
  const SCARTI = [15, 28, 45, 60]; // gradi, ipotesi nostre; il 28 è il CEDE_A di prima
  // a che distanza si passa da tutte le barche vicine tenendo la prua nd, entro T_CEDE s, a velocità costante (almeno 1 m/s: chi è quasi fermo riparte)
  function passaggio(b, nd, solo){ /* solo (1.4.10): guarda solo quella barca */
    const s = b.S, u = Math.max(s.u, 1), vx = Math.sin(nd * D2R) * u, vy = -Math.cos(nd * D2R) * u;
    let min = 1e9;
    for (const o of R.boats){
      if (o === b || o.fin !== null || o.dnf || o.S.capsized || (solo && o !== solo)) continue;
      const rx = o.S.x - s.x, ry = o.S.y - s.y; if (Math.hypot(rx, ry) > D_CEDE) continue;
      const wx = Math.sin(o.S.h * D2R) * o.S.u - vx, wy = -Math.cos(o.S.h * D2R) * o.S.u - vy, w2 = wx * wx + wy * wy;
      const t = w2 > 1e-6 ? clamp(-(rx * wx + ry * wy) / w2, 0, T_CEDE) : 0;
      min = Math.min(min, Math.hypot(rx + wx * t, ry + wy * t));
    }
    return min;
  }
  // 1.3.71 (voce 2, caso 81, docs/PROPOSTA-AVVERSARI-DERIVA.md §13.4-13.9): per chi cede. La barca gira dalla prua di adesso verso nd a ACCOSTA °/s (misurato sul
  // motore) e poi va dritta; si guarda la distanza fra gli SCAFI (segmenti lunghi LB), a passi di PASSO_ACC s per T_CEDE s. Con passaggio() la rotta nuova
  // si contava come già presa e si misurava fra i centri: a 2 s dall'incontro orzare e poggiare sembravano uguali (2,6-2,8 m fra i centri) e la barca orzava e urtava
  const ACCOSTA = 25, PASSO_ACC = 0.1; // °/s misurati (25-28 nel caso 81); 0,1 s ipotesi nostra. Orizzonte T_CEDE, come passaggio()
  function distSeg(ax, ay, bx, by, cx, cy, dx, dy){ // distanza fra i segmenti AB e CD (zero se si incrociano)
    const pt = (px, py, qx, qy, rx, ry) => { const ex = rx - qx, ey = ry - qy, e2 = ex * ex + ey * ey, k = e2 > 1e-9 ? clamp(((px - qx) * ex + (py - qy) * ey) / e2, 0, 1) : 0; return Math.hypot(px - qx - ex * k, py - qy - ey * k); };
    const cr = (px, py, qx, qy, rx, ry) => (qx - px) * (ry - py) - (qy - py) * (rx - px);
    if (cr(ax, ay, bx, by, cx, cy) * cr(ax, ay, bx, by, dx, dy) < 0 && cr(cx, cy, dx, dy, ax, ay) * cr(cx, cy, dx, dy, bx, by) < 0) return 0;
    return Math.min(pt(ax, ay, cx, cy, dx, dy), pt(bx, by, cx, cy, dx, dy), pt(cx, cy, ax, ay, bx, by), pt(dx, dy, ax, ay, bx, by));
  }
  function passaggioScafi(b, nd, solo){ /* solo (1.4.10): guarda solo quella barca */
    const s = b.S, u = Math.max(s.u, 1), h2 = LB / 2, dh = norm180(nd - s.h), gv = sgn(dh), tg = Math.abs(dh) / ACCOSTA;
    let min = 1e9;
    for (const o of R.boats){
      if (o === b || o.fin !== null || o.dnf || o.S.capsized || (solo && o !== solo)) continue;
      if (Math.hypot(o.S.x - s.x, o.S.y - s.y) > D_CEDE) continue;
      const uo = o.S.u, ho = o.ndCede != null ? o.ndCede : o.S.h, dho = norm180(ho - o.S.h), tgo = Math.abs(dho) / ACCOSTA, gvo = sgn(dho); /* chi sta cedendo si prevede mentre gira verso la sua rotta */
      let px = s.x, py = s.y, qx = o.S.x, qy = o.S.y;
      for (let t = 0; t <= T_CEDE; t += PASSO_ACC){
        const h = t < tg ? s.h + gv * ACCOSTA * t : nd, fx = Math.sin(h * D2R), fy = -Math.cos(h * D2R), hq = t < tgo ? o.S.h + gvo * ACCOSTA * t : ho, gx = Math.sin(hq * D2R), gy = -Math.cos(hq * D2R);
        min = Math.min(min, distSeg(px - fx * h2, py - fy * h2, px + fx * h2, py + fy * h2, qx - gx * h2, qy - gy * h2, qx + gx * h2, qy + gy * h2));
        px += fx * u * PASSO_ACC; py += fy * u * PASSO_ACC; qx += gx * uo * PASSO_ACC; qy += gy * uo * PASSO_ACC;
      }
    }
    return min;
  }

  /* 1.3.84 (voce 105, docs/PROPOSTA-VOCE-105.md): la distanza minima fra gli SCAFI di b e o entro T_CEDE s, tutte e due dritte con la prua di adesso;
     chi sta cedendo (ndCede) si prevede mentre gira verso la sua rotta, come in passaggioScafi; con «dritta» no (voce 207 B: la giuria guarda le prue vere). Sotto MARGINE_14: «l'altra non si tiene lontana» */
  function distScafi(b, o, dritta){ /* dritta (voce 207 B): tutte e due si prevedono con la prua che hanno, come si vede da fuori. Limite (voce 213, caso ufficiale 92): chi sta gia' poggiando per passare dietro risulta ancora in rotta di collisione */
    const h2 = LB / 2, pr = q => { const h = q.ndCede != null && !dritta ? q.ndCede : q.S.h, dh = norm180(h - q.S.h); return { x: q.S.x, y: q.S.y, h0: q.S.h, h, gv: sgn(dh), tg: Math.abs(dh) / ACCOSTA, u: q.S.u }; };
    const P = pr(b), Q = pr(o); let min = 1e9;
    for (let t = 0; t <= T_CEDE; t += PASSO_ACC){
      const hp = t < P.tg ? P.h0 + P.gv * ACCOSTA * t : P.h, hq = t < Q.tg ? Q.h0 + Q.gv * ACCOSTA * t : Q.h;
      const fx = Math.sin(hp * D2R), fy = -Math.cos(hp * D2R), gx = Math.sin(hq * D2R), gy = -Math.cos(hq * D2R);
      const ox = P.x - Q.x, oy = P.y - Q.y, lim = min + LB + 1e-6; if (!(ox * ox + oy * oy > lim * lim)) /* voce 218: come in sim214, il conto inutile si salta */
      min = Math.min(min, distSeg(P.x - fx * h2, P.y - fy * h2, P.x + fx * h2, P.y + fy * h2, Q.x - gx * h2, Q.y - gy * h2, Q.x + gx * h2, Q.y + gy * h2));
      if (min < MARGINE_14) return min;
      P.x += fx * P.u * PASSO_ACC; P.y += fy * P.u * PASSO_ACC; Q.x += gx * Q.u * PASSO_ACC; Q.y += gy * Q.u * PASSO_ACC;
    }
    return min;
  }

  // la guida dell'avversario, la stessa nella regata e nelle due simulazioni qui sotto (startTime, glideY): se divergessero, la
  // simulazione non sarebbe quella che succederà. Barra verso la prua d (al contrario andando all'indietro):
  function tillerFor(s, d, ai){ return clamp(norm180(s.h - d) / ai.gain + s.r * 0.02, -1, 1) * (s.u < 0 ? -1 : 1); }
  // la barra segue la prua d con la prontezza dell'avversario; una sola legge per la regata e per le due simulazioni
  function muoviTimone(c, s, d, ai, dt){ c.tiller += (tillerFor(s, d, ai) - c.tiller) * Math.min(1, dt * ai.react); }
  /* voce 219 §24 (V13): i rivali muovono la scotta al piu' alla velocita' del giocatore (tasti, js/gioco.js); prima da tutta aperta a meta' in mezzo secondo */
  const MANI_SCOTTA = 0.27;
  /* voce 219 §24 (V13 b; F243-F247): in uscita di virata la scotta si molla quando la prua ha passato il vento e si ricazza quando la barca torna dritta. true = scotta mollata.
     Come nella prova (a) sul giocatore: finche' lo sbandamento, salito oltre MOLLA_SB gradi, non torna sotto; al piu' MOLLA_T s. Ipotesi nostre, scelte sulla mappa delle manovre */
  const MOLLA_AP = 0.25, MOLLA_SB = 15, MOLLA_T = 3;
  function mollaUscita(b, twd){
    if (R.fiocco) return false; /* come muoviScotta: solo la Deriva */
    const s = b.S, q = norm180(twd - s.h), mu = sgn(q), sb = s.heel; /* col segno: appena passata la prua la Deriva sbanda ancora dal lato vecchio (negativo) */
    if (mu && b.mMu && mu !== b.mMu && Math.abs(q) < 90 && s.u > 0){ b.mT = R.t; b.mSu = false; }
    if (mu) b.mMu = mu;
    if (b.mT == null) return false;
    if (sb > MOLLA_SB) b.mSu = true;
    if ((b.mSu && sb < MOLLA_SB) || R.t - b.mT > MOLLA_T){ b.mT = null; return false; }
    return true;
  }
  function muoviScotta(c, a, dt){ const d = (a - c.sheet) * Math.min(1, dt * 3); c.sheet += R.fiocco ? d : clamp(d, -MANI_SCOTTA * dt, MANI_SCOTTA * dt); } /* solo la Deriva: col Fiocco non ha passato la soglia dei contatti fra rivali (338 -> 387 in 640 regate, limite +5%, fascia da -5 a +38%) */
  // scotta regolata sul vento apparente, con l'errore tipico di questo avversario
  function sheetFor(info, ai){
    const boomT = Math.max(BOAT.minBoom, Math.abs(info ? info.awa : 60) - 17 + ai.trim);
    return clamp((boomT - BOAT.minBoom) / (BOAT.maxBoom - BOAT.minBoom), 0, 1);
  }
  /* 1.4.64 (voce 210, docs/PROPOSTA-VOCE-210.md, «Conti a turno»): con piu' di 6 barche i conti prima del via (startTime, glideY) vanno in una fila, al piu' TURNI passi
     simulati ogni 1/60 s di regata, contati in passi e non in millisecondi. Con 6 barche o meno come prima. TURNI: ipotesi nostra */
  /* 1.4.71 (voce 218 §9.34): nella copia di js/fantasmi.js un terzo dei conti, e il tempo per arrivare alla linea resta quello gia' calcolato dalla gara */
  const TURNI = 200, conTurni = () => R.boats.length > 6; /* revisore: TURNI passi ogni 1/60 s di regata, non a fotogramma: su un computer lento il ritardo in secondi di regata resta lo stesso */
  function turni(dt){ if (R.turnoT === R.t) return; R.turnoT = R.t; const q = R.fila || (R.fila = []); for (let n = Math.max(1, Math.round(TURNI * dt * 60 / (AV_PRE && avIn ? 3 : 1))); n > 0 && q.length;){ const r = q[0].g.next(); if (r.done){ const f = q.shift().f; f(r.value); } else n--; } }
  function turnoVia(b, d, w, tMax){ if (AV_PRE && avIn && b.viaT !== undefined) return true; if (b.viaJ === 2){ b.viaJ = 0; return true; } if (!b.viaJ){ b.viaJ = 1; (R.fila || (R.fila = [])).push({ g: startTimeG(b, d, w, tMax), f: v => { b.viaT = v; b.viaJ = 2; } }); } return false; }
  function* startTimeG(b, d, w, tMax){ /* startTime, un passo per volta */
    const s = Object.assign({}, b.S), c = { sheet: b.ctl.sheet, tiller: b.ctl.tiller }, ai = b.ai, dt = 1 / 20;
    let info = b.info;
    for (let t = 0; t < tMax; t += dt){
      yield; if (toWF(s.x, s.y)[1] <= 0) return t;
      muoviTimone(c, s, d, ai, dt);
      muoviScotta(c, sheetFor(info, ai), dt);
      for (let i = 0; i < 3; i++) { fioccoRivale(s, c, info); info = passoBarca(s, c, w, dt / 3); }
    }
    return null;
  }
  function* glideG(b, w){ /* glideY, un passo per volta */
    const s = Object.assign({}, b.S), c = { sheet: b.ctl.sheet, tiller: b.ctl.tiller }, ai = b.ai, dt = 1 / 20; let inf = b.info;
    for (let t = 0; t < 30; t += dt){
      yield; const y = toWF(s.x, s.y)[1];
      if (y <= LB || s.u < 0.05) return y;
      muoviTimone(c, s, w.twd + HOLD_S * holdAngle(y), ai, dt);
      muoviScotta(c, 1, dt);
      for (let i = 0; i < 3; i++){ fioccoRivale(s, c, inf); inf = passoBarca(s, c, w, dt / 3); }
    }
    return toWF(s.x, s.y)[1];
  }
  // prua d'attesa rispetto al vento, a y metri dalla linea: a 55° arretra appena senza scivolare di lato, a 45° arretra di più (misure in docs/archivio/PROPOSTA-PARTENZE.md §2)
  function holdAngle(y){ return y < 0.5 * LB ? 45 : 55; }

  // 1.0.16: secondi per tagliare la linea partendo adesso (cazza e va verso la prua d), con lo stesso step(); null se non ci arriva entro tMax
  function startTime(b, d, w, tMax){
    const s = Object.assign({}, b.S), c = { sheet: b.ctl.sheet, tiller: b.ctl.tiller }, ai = b.ai, dt = 1 / 20;
    let info = b.info;
    for (let t = 0; t < tMax; t += dt){
      if (toWF(s.x, s.y)[1] <= 0) return t;
      muoviTimone(c, s, d, ai, dt);
      muoviScotta(c, sheetFor(info, ai), dt);
      for (let i = 0; i < 3; i++) { fioccoRivale(s, c, info); info = passoBarca(s, c, w, dt / 3); }
    }
    return null;
  }

  // 1.0.16: dove si fermerebbe lascando adesso (distanza dalla linea in coordinate del vento), con lo stesso step(); ricalcolata due volte al secondo
  function glideY(b, w){
    const by0 = toWF(b.S.x, b.S.y)[1];
    if (by0 > (R.fiocco ? FIOCCO_ABBRIVO : 20)) return by0;                                  // più lontana dell'abbrivio (10-11 m): non serve simulare
    if (b.glAt !== undefined && R.t - b.glAt < 0.5) return b.glY;
    if (conTurni()){ if (!b.glJ){ b.glJ = 1; (R.fila || (R.fila = [])).push({ g: glideG(b, w), f: v => { b.glY = v; b.glAt = R.t; b.glJ = 0; } }); } return b.glAt !== undefined && R.t - b.glAt < 2 ? b.glY : by0; } /* 1.4.64: oltre 6 barche a turno */
    b.glAt = R.t;
    const s = Object.assign({}, b.S), c = { sheet: b.ctl.sheet, tiller: b.ctl.tiller }, ai = b.ai, dt = 1 / 20; let inf = b.info;
    for (let t = 0; t < 30; t += dt){
      const y = toWF(s.x, s.y)[1];
      if (y <= LB || s.u < 0.05) return b.glY = y; // si fermerebbe a meno di una lunghezza dalla linea, oppure è già ferma
      muoviTimone(c, s, w.twd + HOLD_S * holdAngle(y), ai, dt); // le stesse prue dell'attesa
      muoviScotta(c, 1, dt);           // vela tutta lascata, come in attesa
      for (let i = 0; i < 3; i++){ fioccoRivale(s, c, inf); inf = passoBarca(s, c, w, dt / 3); }
    }
    return b.glY = toWF(s.x, s.y)[1];
  }

  function stepAI(b, dt){
    const s = b.S; if (b.segue) nuoConta(b, dt); /* 1.4.97 */
    if (s.capsized){
      s.capT += dt; s.u = 0; b.st114 = "scuffiata"; b.mT = null; b.mMu = 0; b.viraPiano = null; b.abbT = b.abbMax = 0; /* V13: raddrizzarsi non e' una virata */
      if (R.giri){ b.gCum = null; b.sconta = false; } // 1.0.67: scuffia durante i giri: il giro in corso si perde, il debito resta
      if (s.capT > RADD2.tAI){ // 1.0.32: raddrizzata lenta, al traverso del vento vero (coi salti, env.twd è il medio)
        s.capsized = false; s.strT = 0; s.capT = 0; s.heel = 0; s.heelRate = 0; if (s.latoV){ s.latoV = 0; s.hike = 0.3; }
        s.h = norm360(windAt(s.x, s.y).twd + s.capSide * RADD2.twa); b.ctl.sheet = 1; s.boomSide = s.capSide > 0 ? 1 : -1; /* 1.4.78: il boma va dal lato nuovo insieme alla prua; se no il passaggio contava come strambata a vela aperta e la barca appena dritta prendeva il colpo del boma (con la V14 riscuffiava 14 volte su 60) */
      }
      return;
    }
    aiControl(b, dt);
    const w = windAt(s.x, s.y);
    if (R.ombra) w.tws *= 1 - ombraSu(b); // 1.2.25: cono d'ombra
    const latoB = s.boomSide; for (let i = 0; i < 3; i++){ fioccoRivale(s, b.ctl, b.info); b.info = passoBarca(s, b.ctl, w, dt / 3); }
    if (s.boomSide !== latoB && Math.abs(norm180(w.twd - s.h)) >= 90 && BOAT.minBoom + b.ctl.sheet * (BOAT.maxBoom - BOAT.minBoom) > 45) colpoBoma(s, b.info.aws, BOAT.minBoom + b.ctl.sheet * (BOAT.maxBoom - BOAT.minBoom), 1.05); /* V11: strambata violenta, come il giocatore (js/gioco.js, detectManeuvers) */
    aiuto216(b, dt); /* voce 216 */
    if (scuffiaOra(s)){ s.capsized = true; s.capAt = simTime; s.capSide = (s.heel > 0 ? 1 : -1) * (s.latoV || s.boomSide); s.heel = 0; s.u = 0; }
    s.dispBoom += (s.boomSide * s.boom - s.dispBoom) * Math.min(1, dt * 6);
    b.wakeT += dt;
    if (b.wakeT > 0.1){ b.wakeT = 0; const h = s.h * D2R; b.wake.push({ x: s.x - Math.sin(h) * (LB / 2), y: s.y + Math.cos(h) * (LB / 2), nx: Math.cos(h), ny: Math.sin(h), t: simTime }); if (b.wake.length > 70) b.wake.shift(); }
  }

  // ---- svolgimento: i lati della regata ----
  function raceLegs(b){
    const s = b.S, [wx, wy] = toWF(s.x, s.y), prev = b.prevWY; b.prevWY = wy;
    const onLine = Math.abs(wx) <= LINE_HALF;
    if (b.ocs) b.fuori = true; // 1.2.30 (scheda dei rivali): ricorda che è stata fuori dalla linea, anche se poi torna
    if (b.fin !== null || b.dnf) return;
    if (b.leg === 0){
      if (R.t >= 0){
        if (b.ocs){ if (wy > 0){ b.ocs = false; if (R.xSet) R.xSet = R.xSet.filter(o => o !== b); if (b.me) toast("Sei tornato dietro la linea: ora riparti"); } }
        else if (prev > 0 && wy <= 0 && onLine){ b.leg = 1; b.tLinea = R.t; if (b.me) toast("Partito! Ora la boa di bolina"); }
        else if (prev > 0 && wy <= 0 && !onLine){ b.ocs = true; if (b.me) regAdd("outLine"); if (b.me) toast("Sei passato fuori dalla linea: torna dietro e passa tra giuria e boa"); }
        else if (wy < -5 && !b.ocs){ b.ocs = true; if (b.me) regAdd("outLine"); } // oltre la linea senza averla tagliata: deve tornare indietro
      }
    } else if (b.leg <= R.marks.length && R.marks[b.leg - 1].g){ /* voce 176 B: il cancello si passa fra le due boe venendo da sopravento (F15, Pass), poi se ne gira una nel suo verso */
      const gm = R.marks[b.leg - 1];
      if (prev < -CANC_G && wy >= -CANC_G && Math.abs(wx) < CANC_W / 2){ b.gPass = true; b.gr = [{}, {}]; }
      else if (b.me && !b.gPass && prev < -CANC_G && wy >= -CANC_G) toast("Sei passato fuori dal cancello: torna sopra e passa fra le due boe"); /* 13 dic (revisore): prima nessun avviso */
      if (b.gPass) for (let i = 0; i < 2; i++){ const m = gm.g[i], r = b.gr[i]; roundCheck(r, s.x, s.y, m);
        if ((m.sb ? -r.rnd : r.rnd) >= 1){ b.gk = i; if (b.me) toast("Cancello passato: ora la boa di bolina, secondo giro");
          b.leg++; b.rnd = 0; b.rndA = undefined; b.rp = 0; b.p2 = false; b.gPass = false; b.gr = null; break; } }
    } else if (b.leg <= R.marks.length){ // 1.0.55: una boa (bastone) o due (triangolo); al cambio di lato il giro riparte da zero, come nelle prove (gioco.js)
      const k = roundCheck(b, s.x, s.y, R.marks[b.leg - 1]), ultima = b.leg === R.marks.length;
      if (k < 0){ b.wrongMarks = (b.wrongMarks || 0) + 1; if (b.me) regAdd("wrongMarks"); }
      if (b.rnd >= 1){
        if (b.leg === 1) b.tBoa1 = R.t; // 1.2.30: quando ha girato la prima boa
        if (b.me) toast(R.canc && b.leg === 2 ? "Boa di disimpegno girata: ora il cancello, passa fra le due boe e girane una" : R.dis ? (ultima ? "Boa di disimpegno girata: ora all'arrivo" : "Boa di bolina girata: ora la boa di disimpegno") : !R.tri ? "Boa girata: ora all'arrivo" : ultima ? "Boa 2 girata: ora all'arrivo" : "Boa 1 girata: ora la boa 2");
        b.leg++; b.rnd = 0; b.rndA = undefined; b.rp = 0; b.p2 = false;
      }
      else if (k < 0 && b.me) roundToast(-1);
      else if (k > 0 && b.me) toast("Hai rimediato: ora girala lasciandola a sinistra");
    } else if (b.leg === R.marks.length + 1){
      if (prev < 0 && wy >= 0 && onLine){ if (b.me) esamiOra(true); if (R.giri){ if (b.me) giriMancanti(b); else giriMancantiAI(b); } b.fin = R.t + b.pen; if (b.me) toast("Arrivato!"); }
    }
  }

  // ---- sagoma degli scafi (1.0.39) ----
  // 1.0.39 (docs/archivio/PROPOSTA-CONTATTO-VERO.md): nell'1b il contatto è fra i contorni degli scafi, non fra cerchi di 2,1 m attorno ai centri.
  // Poligono di 24 punti dagli stessi punti di hullPath (js/disegno.js): prua in (0, -2,1), poppa in y = 2,1; coordinate locali (x di lato, y verso poppa).
  const HULL_PTS = (() => {
    const bez = (p0, p1, p2, p3) => { const o = []; for (let i = 1; i <= 10; i++){ const t = i / 10, u = 1 - t;
      o.push([u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0], u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1]]); } return o; };
    return [[0, -2.1], ...bez([0, -2.1], [0.55, -1.5], [0.72, -0.2], [0.68, 0.7]), [0.56, 2.1], [-0.56, 2.1], [-0.68, 0.7], ...bez([-0.68, 0.7], [-0.72, -0.2], [-0.55, -1.5], [0, -2.1])];
  })();
  const HULL_PTS_F = HULL_PTS.map(p => p.map(v => v * FIOCCO.barca.length / BOAT.length)); /* F2.2: la barca a due, stessa forma in scala (4,7 m), come nel disegno */
  const hullWorld = S => { const h = S.h * D2R, c = Math.cos(h), s = Math.sin(h); const P = S.fiocco ? HULL_PTS_F : HULL_PTS; return P.map(([x, y]) => [S.x + x * c - y * s, S.y + x * s + y * c]); };
  // separazione di due poligoni convessi (assi separatori): { pen, nx, ny } con pen = sovrapposizione minima sugli assi (positiva se si toccano, negativa: la distanza è almeno -pen)
  // e la normale da B ad A orientata dai centri (ax, ay) e (bx, by)
  function polySep(pa, pb, ax, ay, bx, by){
    let best = null;
    for (const poly of [pa, pb]) for (let i = 0; i < poly.length; i++){
      const [x0, y0] = poly[i], [x1, y1] = poly[(i + 1) % poly.length], l = Math.hypot(x1 - x0, y1 - y0), nx = (y1 - y0) / l, ny = -(x1 - x0) / l;
      if (l < 1e-9) continue; // l'ultimo punto del contorno è uguale al primo: lato di lunghezza zero, senza asse
      let a0 = 1e9, a1 = -1e9, b0 = 1e9, b1 = -1e9;
      for (const [x, y] of pa){ const d = x * nx + y * ny; if (d < a0) a0 = d; if (d > a1) a1 = d; }
      for (const [x, y] of pb){ const d = x * nx + y * ny; if (d < b0) b0 = d; if (d > b1) b1 = d; }
      const pen = Math.min(a1, b1) - Math.max(a0, b0);
      if (!best || pen < best.pen) best = { pen, nx, ny };
    }
    if (best.nx * (ax - bx) + best.ny * (ay - by) < 0){ best.nx = -best.nx; best.ny = -best.ny; }
    return best;
  }
  // sovrapposizione dei contorni di due scafi: { pen, nx, ny } con la normale da B ad A, oppure null se non si toccano
  function hullOverlap(A, B){ const m = polySep(hullWorld(A), hullWorld(B), A.x, A.y, B.x, B.y); return m.pen > 0 ? m : null; }
  // ---- cono d'ombra delle vele (1.2.25, docs/PROPOSTA-CONO-D-OMBRA.md; F75) ----
  // Solo nelle regate non didattiche (R.ombra: oggi il torneo). Cambia il vento che una barca riceve, non la barca: step() non si tocca.
  // L'asse parte da chi copre e va sottovento lungo il suo vento apparente, girato di OMB_ASSE gradi verso la sua poppa (F75, bolina).
  // Vento tolto sull'asse (F75, Caponnetto: spinta del coperto un quinto, due quinti e metà a 0,5, 1 e 2 altezze d'albero; la radice è una conversione nostra),
  // poi in linea retta fino a zero a 10 lunghezze (ipotesi nostra); di lato in linea retta fino a zero a una lunghezza (F75, Hooper).
  // OMB_H (altezza d'albero) e OMB_ALFA (incidenza da cui la vela fa ombra piena) sono ipotesi nostre. Più barche: vale la più forte (ipotesi nostra).
  let OMBRA = true; // false solo dalle misure (sv.ombra): il torneo com'era fino alla 1.2.24
  const OMB_H = 5.5, OMB_ASSE = 5, OMB_ALFA = 10; let OMB_FINE = 10 * BOAT.length, OMB_LARGA = BOAT.length;
  const OMB_CURVA = [[0.5 * OMB_H, 0.54], [OMB_H, 0.38], [2 * OMB_H, 0.29], [OMB_FINE, 0]];
  /* F2.2: tutte le distanze in lunghezze di barca seguono la barca in gara; con la Deriva sono i numeri di sempre. L'altezza dell'albero (OMB_H) resta la stessa: ipotesi nostra */
  function misureBarca(L){ LB = L; RINVIO_D = 2 * L; MARCA_D = 10 * L; ZONA18 = 3 * L; OMB_FINE = 10 * L; OMB_LARGA = L; OMB_CURVA[3][0] = OMB_FINE; COA_AFF = 3 * L; }
  function ombraAsse(d){ // quota di vento tolta sull'asse a d metri da chi copre
    if (d <= OMB_CURVA[0][0]) return OMB_CURVA[0][1];
    for (let k = 1; k < OMB_CURVA.length; k++) if (d <= OMB_CURVA[k][0]){ const [d0, v0] = OMB_CURVA[k - 1], [d1, v1] = OMB_CURVA[k]; return v0 + (v1 - v0) * (d - d0) / (d1 - d0); }
    return 0;
  }
  // direzione (gradi, verso cui va) dell'asse del cono di a, e quanto lavora la sua vela (0-1); null se non fa ombra
  function ombraDir(a){
    const inf = a.me ? info : a.info; if (!inf || a.S.capsized) return null;
    const porta = Math.min(1, Math.abs(inf.alpha) / OMB_ALFA); if (porta <= 0) return null;
    const va = norm360(inf.awFrom + 180), aPoppa = norm180(a.S.h + 180 - va);
    return { dir: va + sgn(aPoppa) * Math.min(OMB_ASSE, Math.abs(aPoppa)), porta };
  }
  function ombraDi(a, x, y){ // quota di vento che la barca a toglie nel punto (x, y)
    const o = ombraDir(a); if (!o) return 0;
    const ux = Math.sin(o.dir * D2R), uy = -Math.cos(o.dir * D2R), dx = x - a.S.x, dy = y - a.S.y, lungo = dx * ux + dy * uy;
    if (lungo <= 0 || lungo >= OMB_FINE) return 0;
    const lato = Math.abs(dx * uy - dy * ux); if (lato >= OMB_LARGA) return 0;
    return ombraAsse(lungo) * (1 - lato / OMB_LARGA) * o.porta;
  }
  function ombraSu(b){ // la più forte fra le ombre delle altre barche; lascia in b.cop la quota e in b.copDa chi copre
    let k = 0, da = null;
    for (const a of R.boats){ if (a === b) continue; const q = ombraDi(a, b.S.x, b.S.y); if (q > k){ k = q; da = a; } }
    b.cop = k; b.copDa = da; return k;
  }
  function drawOmbre(){ // aiuto disattivabile: dietro ogni barca il cono, più scuro dove toglie più vento (coordinate del mare)
    if (!R || !R.ombra || !opt.cono) return;
    for (const a of R.boats){
      const o = ombraDir(a); if (!o) continue;
      const ux = Math.sin(o.dir * D2R), uy = -Math.cos(o.dir * D2R), px = -uy * OMB_LARGA, py = ux * OMB_LARGA, x0 = a.S.x, y0 = a.S.y, x1 = x0 + ux * OMB_FINE, y1 = y0 + uy * OMB_FINE;
      const g = ctx.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, "rgba(10,30,50," + (0.26 * o.porta).toFixed(3) + ")"); g.addColorStop(2 * OMB_H / OMB_FINE, "rgba(10,30,50," + (0.14 * o.porta).toFixed(3) + ")"); g.addColorStop(1, "rgba(10,30,50,0)");
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0 + ux * OMB_H * 0.5 + px, y0 + uy * OMB_H * 0.5 + py); ctx.lineTo(x1 + px * 0.4, y1 + py * 0.4); ctx.lineTo(x1 - px * 0.4, y1 - py * 0.4); ctx.lineTo(x0 + ux * OMB_H * 0.5 - px, y0 + uy * OMB_H * 0.5 - py); ctx.closePath(); ctx.fill();
    }
  }

  // ---- chi cede (1.0.40, docs/PROPOSTA-REGOLE-PRECEDENZA-1B.md) ----
  // Una sola funzione per penalità, testo di fine regata e semaforo: valgono 10, 11, 12 e 13 di F15, con le definizioni sui contorni degli scafi
  // (fino alla 1.0.78 la barca dell'1a aveva solo la 10 e le stesse mure col più sopravento in y).
  const windOf = b => windAt(b.S.x, b.S.y).twd;
  const tackOf = b => sgn(norm180(windOf(b) - b.S.h)); // -1 mure a sinistra, +1 mure a dritta
  // X è «dietro» a Y (clear astern) se tutto lo scafo di X sta dietro la linea al traverso dal punto più a poppa dello scafo di Y
  function dietroA(X, Y){
    const h = Y.h * D2R, fx = Math.sin(h), fy = -Math.cos(h), proj = p => p[0] * fx + p[1] * fy;
    return Math.max(...hullWorld(X).map(proj)) < Math.min(...hullWorld(Y).map(proj));
  }
  // la barca A è in virata finché non è di nuovo di bolina (regola 13); aggiornato a ogni passo per tutte le barche
  const VIRATA_MIN = 42, VIRATA_MAX = 10; // gradi dal vento vero e secondi: ipotesi nostre (docs/PROPOSTA-REGOLE-PRECEDENZA-1B.md)
  function aggiornaVirate(){
    for (const b of R.boats){
      const a = norm180(windOf(b) - b.S.h), sg = sgn(a);
      if (b.sgV !== undefined && sg !== b.sgV && Math.abs(a) < 90){ b.virando = true; b.virT = R.t; } // la prua ha passato il vento
      if (b.virando && (Math.abs(a) >= VIRATA_MIN || R.t - b.virT > VIRATA_MAX)) b.virando = false;
      b.sgV = sg;
    }
  }
  // spostamento laterale di B rispetto alla prua di A (positivo a dritta della prua di A); la barca più sopravento è quella con y minore
  const latDi = (A, B) => { const h = A.S.h * D2R; return (B.S.x - A.S.x) * Math.cos(h) + (B.S.y - A.S.y) * Math.sin(h); };
  const piuSopravento = (A, B) => toWF(A.S.x, A.S.y)[1] < toWF(B.S.x, B.S.y)[1] ? A : B;
  // 21.2: sta scontando (solo il giocatore, giriPenalita); 21.1: dopo lo sparo è ancora oltre la linea e deve tornare (b.ocs). 0 se nessuna delle due
  const subordinata = b => b.sconta ? 21.2 : (R.t >= 0 && b.ocs && b.fin === null && !b.dnf) ? 21.1 : 0;
  // ritorna { cede: la barca che deve cedere, regola: 10-13, 21.1 o 21.2 }
  function chiCede(A, B){
    const tA = tackOf(A), tB = tackOf(B);
    if (R.giri){ // 1.0.66 (docs/PROPOSTA-REGOLA-21-2.md): 21.1 chi torna dietro la linea dopo la partenza anticipata e 21.2 chi sconta una penalità lasciano strada a chi non lo fa; fra le due la Sezione A non vale
      const sa = subordinata(A), sb = subordinata(B);
      if ((sa !== 0) !== (sb !== 0)) return { cede: sa ? A : B, regola: sa || sb };
    }
    if (!!A.virando !== !!B.virando) return { cede: A.virando ? A : B, regola: 13 }; /* 1.4.4 (oss. 163): mai virato (indefinito) e virata finita (false) sono lo stesso stato */                 // 13: chi vira cede a chi non vira
    if (A.virando) return { cede: latDi(A, B) < 0 ? B : A, regola: 13 };                           // entrambe in virata: cede quella a sinistra dell'altra, o quella dietro
    if (tA !== tB) return { cede: tA < 0 ? A : B, regola: 10 };
    if (dietroA(A.S, B.S)) return { cede: A, regola: 12 };                                       // 12: stesse mure, non affiancate, cede quella dietro
    if (dietroA(B.S, A.S)) return { cede: B, regola: 12 };
    const lat = latDi(A, B);                                                                         // 11: affiancate, cede la sopravento
    if (lat === 0) return { cede: piuSopravento(A, B), regola: 11 };
    return { cede: lat * tA > 0 ? B : A, regola: 11 };                                             // B sta dal lato delle mure di A: B è sopravento
  }
  // ---- regole 15 e 16 (1.3.10, docs/PROPOSTA-REGOLE-15-16.md, modello di PROPOSTA-REGOLE-PRECEDENZA-1B.md del 23 ottobre; F15 15, 16, 43.1, parafrasate) ----
  // Solo nelle regate di Deriva (R.r1516); la Scuola resta con 10-13. Sopra la precedenza di base (chiCede) e solo per la colpa al contatto e il semaforo
  // (la guida dei rivali le impara con la versione B). Per ogni coppia di barche entro PREC_VICINE m si ricorda quando la precedenza di base è passata
  // dall'una all'altra e per manovra di chi (la barca che in quel passo ha cambiato mure o è entrata o uscita dalla virata; se nessuna delle due, un cambio
  // d'affiancamento: la più veloce; se tutte e due, nessuna). 15: contatto entro T15 s da quel cambio, e precedenza presa con una manovra propria: cede chi
  // l'ha presa. 16: chi ha la precedenza da almeno T15 s e negli ultimi T15 s ha girato la prua di almeno G16 gradi verso l'altra (la direzione in cui la
  // vede si è avvicinata alla prua): cede lei; la 16.2 è un caso di questa. Semplificazione (scelta di Ale del 23 ottobre): dentro la finestra la colpa è
  // di chi ha la precedenza, qualunque cosa abbia fatto l'altra. T15 = 5,2 s misurato (tests/fisica/finestra.js); G16 = 10° (Ale, 16 novembre: 95° percentile
  // delle sole correzioni di rotta, 8,5-9,3°, arrotondato); PREC_VICINE = 40 m e il passo della memoria della prua, 0,25 s: ipotesi nostre.
  const T15 = 5.2, G16 = 10, PREC_VICINE = 40, PREC_PASSO = 0.25;
  const T16_TENUTA = 1; /* 1.3.64 (voce 94): IPOTESI di Claude: piu' lunga del lampeggio (0,03-0,25 s), molto piu' corta di T15 */
  function aggiornaPrecedenze(){
    if (!R.r1516) return;
    for (const b of R.boats){
      const tk = tackOf(b), vir = !!b.virando;
      b.manovra = b.tkP !== undefined && (tk !== b.tkP || vir !== b.virP); b.tkP = tk; b.virP = vir;
      b.storiaH = b.storiaH || [];
      if (!b.storiaH.length || R.t - b.storiaH[b.storiaH.length - 1][0] >= PREC_PASSO){ b.storiaH.push([R.t, b.S.h]); while (b.storiaH.length && R.t - b.storiaH[0][0] > T15 + 1) b.storiaH.shift(); }
      if ((V138 || V140) && (!b.storiaS || !b.storiaS.length || R.t - b.storiaS[b.storiaS.length - 1][0] >= PREC_PASSO)){ /* 1.3.96 (voce 138): anche posizione, velocita' e virata, per l'esonero della 43.1(a) */
        (b.storiaS = b.storiaS || []).push([R.t, b.S.x, b.S.y, b.S.h, b.S.u, vir]); while (R.t - b.storiaS[0][0] > 2 * T15 + 1) b.storiaS.shift(); } /* 1.3.98: due finestre, per la precedenza prima della manovra */
    }
    const bs = R.boats;
    for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++){
      const A = bs[i], B = bs[j], key = i + "-" + j;
      if (A.fin !== null || B.fin !== null || A.dnf || B.dnf || Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y) > PREC_VICINE){ delete R.prec[key]; continue; }
      const base = chiCede(A, B), ha = base.cede === A ? B : A, p = R.prec[key];
      if (!p){ R.prec[key] = { ha, t: -1e9, autore: null, reg: base.regola }; continue; }
      if (p.ha !== ha){ const autore = A.manovra !== B.manovra ? (A.manovra ? A : B) : A.manovra ? null : V99 && p.reg === 11 && base.regola === 11 ? autoreLato(A, B) : (A.S.u >= B.S.u ? A : B);
        R.prec[key] = { ha, t: R.t, autore, reg: base.regola }; }
      else p.reg = base.regola;
      /* 1.3.84 (voce 105, 43.1(a)): ogni PREC_PASSO s, per gli ultimi T15 + 1 s, la prua di chi ha la precedenza e se l'altra si teneva lontana da lei */
      const q = R.prec[key];
      if (V105B && q && q.ha === ha && R.t - (q.m14t ?? -1e9) >= PREC_PASSO){ q.m14t = R.t; (q.m14 = q.m14 || []).push([R.t, ha.S.h, distScafi(ha, base.cede, V207B) >= MARGINE_14]); while (R.t - q.m14[0][0] > T15 + 1) q.m14.shift(); }
    }
  }
  /* 1.3.84 (voce 105, F15 43.1(a)): la 16 non vale se, nel primo campione degli ultimi T15 s (quando chi ha la precedenza aveva la prua h0 con cui si giudica
     la 16), l'altra non si teneva lontana: ha cambiato rotta perche' l'altra non cedeva (regola 14) e la colpa resta a chi doveva cedere. Con l'ultimo campione
     entro G16/2 da h0 si prendeva un istante gia' dentro l'orzata (collaudo_regole_15_16, 16b) */
  /* voce 195 B (docs/PROPOSTA-VOCE-195.md): l'inizio dell'accostata di chi ha la precedenza, cercato all'indietro nella sua storia: il primo istante del tratto
     continuo in cui gira a piu' di W195 gradi/s (ipotesi nostra), al piu' T15 s prima. Conta quanto gira, non il verso: con uno zigzag l'inizio e' quello del
     primo tratto (contatto vero del 29/11, collaudo_giuria_virata V2). Se non sta girando: null. V195B false: come fino alla 1.4.47 */
  let V195B = true; const W195 = 1, SCAD195 = 2 * T15;
  function inizio195(K){
    const q = (K.storiaS || []).concat([[R.t, 0, 0, K.S.h]]); let k = q.length - 1;
    for (; k > 0 && R.t - q[k - 1][0] <= T15 + 1e-9; k--){
      const dt = q[k][0] - q[k - 1][0]; if (dt < 1e-6) continue;
      if (Math.abs(norm180(q[k][3] - q[k - 1][3])) / dt < W195) break;
    }
    return k === q.length - 1 ? null : q[k][0];
  }
  function esonero431a(p){
    if (!V105B || !p || !p.m14) return false;
    if (V195B){ /* il verdetto si decide una volta, all'inizio dell'accostata, e resta finche' l'accostata e' la stessa: stesso inizio, o un inizio scivolato solo
       perche' la ricerca si ferma a T15 s. Se per un istante la barca sembra non girare, continua finche' gli ultimi due campioni girano ad almeno W195/2 gradi/s
       (isteresi, ipotesi nostra: con una sola soglia entrava e usciva di continuo). Dopo SCAD195 s si decide di nuovo: con uno zigzag lungo restava quello vecchio (ipotesi nostra) */
      const c = inizio195(p.ha), A = p.acc;
      if (A){
        const s = p.ha.storiaS || [], n = s.length, w = n >= 2 ? norm180(s[n - 1][3] - s[n - 2][3]) / Math.max(s[n - 1][0] - s[n - 2][0], 1e-6) : 0;
        if (R.t - A.t <= SCAD195 && (c !== null ? Math.abs(c - A.c) < 1e-6 || (c > A.c && c <= R.t - T15 + PREC_PASSO + 1e-6) : Math.abs(w) >= W195 / 2)) return A.e;
        p.acc = null;
      }
      if (c !== null && p.m14.length){
        let m = p.m14[0]; for (const z of p.m14) if (z[0] <= c + 1e-6) m = z;
        p.acc = { c, t: R.t, e: m[0] <= c + PREC_PASSO + 1e-6 && !m[2] }; /* se la memoria della coppia comincia dopo l'inizio dell'accostata non si sa se l'altra si teneva lontana: niente esonero */
        return p.acc.e;
      }
    }
    for (const [t, h, lon] of p.m14) if (R.t - t <= T15 + 1e-9) return !lon;
    return false;
  }
  /* 1.3.82 (voce 99, oss. 155, docs/PROPOSTA-VOCE-99.md): affiancate con le stesse mure, la sopravento diventa l'altra senza manovre: l'autore e' chi ha portato B
     dall'altro lato della prua di A (la prua con cui chiCede guarda i lati). Moto di lato di B: velocita' per il seno della differenza delle prue; rotazione di A: velocita'
     angolare della prua sull'ultimo mezzo secondo della sua storia (scelta nostra) per la distanza di B lungo la prua di A. Prima: sempre la piu' veloce, anche quando
     era l'altra ad attraversarle la prua (contatto del 28/11 14:34, 397,5 s). V99 = false: come fino alla 1.3.81 */
  let V99 = true;
  function autoreLato(A, B){
    const hA = A.S.h * D2R, rx = B.S.x - A.S.x, ry = B.S.y - A.S.y, lungo = Math.abs(rx * Math.sin(hA) - ry * Math.cos(hA));
    const s = A.storiaH || []; let w = 0;
    for (let k = s.length - 1; k >= 0; k--) if (R.t - s[k][0] >= 0.5){ w = norm180(A.S.h - s[k][1]) * D2R / (R.t - s[k][0]); break; }
    return Math.abs(B.S.u * Math.sin((B.S.h - A.S.h) * D2R)) >= Math.abs(w) * lungo ? B : A;
  }
  function prua16(b){ const s = b.storiaH; if (!s || !s.length) return null; for (const [t, h] of s) if (R.t - t <= T15 + 1e-9) return h; return s[s.length - 1][1]; }
  // come chiCede, più le regole 15 e 16 nelle regate di Deriva; .base è la precedenza di base (10-13). guida (1.3.56): le decisioni dei rivali, senza la regola 18 (versione B della voce 49, a parte)
  /* 1.3.96 (voce 138, docs/PROPOSTA-VOCE-138.md §2 e §7; F15 43.1(a), F177 casi 30 e 50): chi prende la colpa (per la 13, la 10, la 11, la 12, la 15 o la 16) ed era
     in manovra negli ultimi T15 s e' esonerata se, nell'istante in cui ha cominciato a girare, aveva la precedenza sull'altra (10, 11 o 12) e l'altra non si
     teneva lontana: con tutte e due dritte, prua e velocita' di allora, gli scafi sarebbero passati entro T15 s a meno di MARGINE_14 m (la misura di distScafi).
     La colpa va all'altra con la regola di allora. Inizio della manovra: andando indietro nella storia, il primo campione da cui la prua gira di almeno
     W138 gradi al secondo (ipotesi nostra, sopra le correzioni di rotta: 10 gradi in 5,2 s sono 2 gradi/s). Se in quell'istante l'altra stava gia' girando
     (W138 nell'ultimo mezzo secondo) non si esonera: la previsione dritta non dice se si teneva lontana (casi 6 e 92). Solo giuria e semaforo, non la guida dei rivali.
     V138 false: come fino alla 1.3.95 */
  let V138 = true, W138 = 4;
  /* 1.3.98 (voce 138, controllo sulle registrazioni di Ale, tests/rigiudica_registrazioni.py): niente esonero se chi manovra aveva preso la precedenza
     da meno di T15 s quando ha cominciato a manovrare (per esempio ha appena virato a pochi metri dall'altra): l'altra era ancora protetta dalla 15
     e non stava violando niente (43.1(a) esonera chi e' costretto dall'infrazione dell'altra). Si guardano i campioni della storia nei T15 s prima
     dell'inizio della manovra (quelli che ci sono): in tutti l'altra doveva cedere a chi manovra (10-12 sulle istantanee).
     V138F false: come nella 1.3.96-1.3.97 */
  let V138F = true;
  function inizioManovra(K){
    const s = K.storiaS; if (!s || s.length < 2) return -1;
    let k = s.length - 1, giro = false;
    for (; k > 0 && R.t - s[k - 1][0] <= T15 + 1e-9; k--){
      const w = Math.abs(norm180(s[k][3] - s[k - 1][3])) / Math.max(s[k][0] - s[k - 1][0], 1e-6);
      if (w >= W138) giro = true; else if (giro) return k;
    }
    return giro ? k : -1;
  }
  function esonero138(K, O, verso){ /* verso (1.4.0, 140 C): se l'altra sta girando VERSO K non si scarta (e' l'infrazione stessa, caso 51) */
    const k = inizioManovra(K); if (k < 0) return null;
    const sk = K.storiaS[k], SO = O.storiaS || [], m = SO.findIndex(q => Math.abs(q[0] - sk[0]) < 1e-6), so = SO[m]; if (!so) return null; let wO = 0; /* 140 C: ritmo di virata di O verso K */
    for (let i = Math.max(1, m - 1); i <= m; i++) if (Math.abs(norm180(SO[i][3] - SO[i - 1][3])) / Math.max(SO[i][0] - SO[i - 1][0], 1e-6) >= W138){
      if (verso){ const brg = norm360(Math.atan2(sk[1] - SO[i][1], -(sk[2] - SO[i][2])) / D2R); if (Math.abs(norm180(brg - SO[i][3])) < Math.abs(norm180(brg - SO[i - 1][3]))){ wO = norm180(SO[i][3] - SO[i - 1][3]) / Math.max(SO[i][0] - SO[i - 1][0], 1e-6); continue; } }
      return null; } /* l'altra stava gia' girando (per passare dietro, casi 6 e 92): la previsione dritta non vale, nessun esonero */
    const fK = { S: { x: sk[1], y: sk[2], h: sk[3], u: sk[4] }, virando: !!sk[5], sconta: K.sconta, ocs: K.ocs, fin: K.fin, dnf: K.dnf };
    const fO = { S: { x: so[1], y: so[2], h: so[3], u: so[4] }, virando: !!so[5], sconta: O.sconta, ocs: O.ocs, fin: O.fin, dnf: O.dnf };
    const allora = chiCede(fK, fO); if (allora.cede !== fO || !(allora.regola >= 10 && allora.regola <= 12)) return null;
    if (V138F){
      const SK = K.storiaS; /* si guardano i campioni che ci sono (all'inizio della regata, o nelle scene corte del banco, meno di T15 s) */
      for (let i = k - 1; i >= 0 && SK[i][0] >= sk[0] - T15 - 1e-9; i--){
        const q = SK[i], o = SO.find(z => Math.abs(z[0] - q[0]) < 1e-6); if (!o) return null;
        const gK = { S: { x: q[1], y: q[2], h: q[3], u: q[4] }, virando: !!q[5], sconta: K.sconta, ocs: K.ocs, fin: K.fin, dnf: K.dnf };
        const gO = { S: { x: o[1], y: o[2], h: o[3], u: o[4] }, virando: !!o[5], sconta: O.sconta, ocs: O.ocs, fin: O.fin, dnf: O.dnf };
        if (chiCede(gK, gO).cede !== gO) return null; /* in quell'istante la precedenza non era di chi manovra: l'aveva presa da meno di T15 s */
      }
    }
    const h2 = LB / 2, a = fK.S, b = fO.S; let min = 1e9;
    const fa = [Math.sin(a.h * D2R), -Math.cos(a.h * D2R)], fb = [Math.sin(b.h * D2R), -Math.cos(b.h * D2R)];
    let bx = b.x, by = b.y, bh = b.h, giro = 0; /* 1.4.0 (140 C): se O girava verso K, O continua a girare col suo ritmo fino a G_MAX gradi in tutto (ipotesi nostra); senza, dritta come prima */
    for (let t = 0; t <= T15 + 1e-9; t += PASSO_ACC){
      const ax = a.x + fa[0] * a.u * t, ay = a.y + fa[1] * a.u * t, fo = [Math.sin(bh * D2R), -Math.cos(bh * D2R)];
      min = Math.min(min, distSeg(ax - fa[0] * h2, ay - fa[1] * h2, ax + fa[0] * h2, ay + fa[1] * h2, bx - fo[0] * h2, by - fo[1] * h2, bx + fo[0] * h2, by + fo[1] * h2));
      bx += fo[0] * b.u * PASSO_ACC; by += fo[1] * b.u * PASSO_ACC;
      if (wO){ const dg = Math.min(Math.abs(wO) * PASSO_ACC, G_MAX - giro); if (dg > 0){ bh += Math.sign(wO) * dg; giro += dg; } }
    }
    return min < MARGINE_14 ? { regola: allora.regola, t0: sk[0], min } : null;
  }
  /* 1.3.97 (voce 140 A, docs/PROPOSTA-VOCE-140.md; F15 16.1 e definizione di «spazio», F177 casi 24, 25, 75, 105): «la prova dello spazio». Quando la colpa
     sarebbe di H per la 16, si rifanno al calcolatore gli ultimi secondi con l'altra barca (K) condotta bene: K segue la sua rotta vera fino a T_REAZ s dopo che
     H ha cominciato a cambiare rotta (primo campione della finestra con la prua a DH140 gradi o piu' da quella di inizio finestra), poi gira via da H a W_MAN
     gradi/s fino a G_MAX gradi, alla sua velocita'; H fa quello che ha fatto (storiaS) e poi dritta per T_DOPO s. Se gli scafi restano a MARGINE_14 m o piu'
     (la misura di distScafi), K aveva spazio per tenersi lontana: la colpa e' sua, con la regola di base. Ipotesi nostre: T_REAZ, W_MAN, G_MAX, DH140, T_DOPO.
     V140 false: come fino alla 1.3.96 */
  let V140B = true;
  let V140 = true, T_REAZ = 1.5, W_MAN = 15, G_MAX = 40; /* 1.3.98: T_REAZ da 1 a 1,5 s (Ale: «un secondo mi sembra poco per un essere umano»; F178, reazione a una sorpresa circa 1,5 s) */ const DH140 = 2, T_DOPO = 1;
  function statoA(s, t){ /* stato di una storia al tempo t, interpolato fra i campioni (dritto oltre l'ultimo) */
    let k = 0; while (k < s.length - 1 && s[k + 1][0] <= t) k++;
    const a = s[k], b = s[k + 1];
    if (!b || t <= a[0]){ const dt = Math.max(0, t - a[0]), f = [Math.sin(a[3] * D2R), -Math.cos(a[3] * D2R)]; return { x: a[1] + f[0] * a[4] * dt, y: a[2] + f[1] * a[4] * dt, h: a[3], u: a[4] }; }
    const q = (t - a[0]) / (b[0] - a[0]); return { x: a[1] + (b[1] - a[1]) * q, y: a[2] + (b[2] - a[2]) * q, h: a[3] + norm180(b[3] - a[3]) * q, u: a[4] + (b[4] - a[4]) * q };
  }
  /* 1.4.21 (voce 173, docs/PROPOSTA-GIURIA-INIZIO-VIRATA.md; F15 16.1, F177 casi 25 e 75): il tempo di reazione di K si conta dalla virata vera di H, non dalla prima
     correzione di DH140 gradi: all'indietro dal contatto, l'ultimo tratto in cui la prua di H gira ad almeno W_VERA gradi/s sempre dalla stessa parte (un campione
     lento in mezzo non lo interrompe). W_VERA: ipotesi nostra. Il tratto vale se gira di almeno G16 in tutto (aggiunto dopo
     aver visto il 9 dic 14:32: uno scarto finale di 5-7 gradi non e' la virata). Nessun tratto cosi': come prima. V173 false: come nella 1.4.20 */
  let V173 = true; const W_VERA = 8;
  function inizioVirata(w, hOra){
    const q = w.concat([[R.t, 0, 0, hOra]]); let k0 = -1, lenti = 0, tot = 0, verso = 0;
    for (let k = q.length - 1; k > 0; k--){
      const dt = q[k][0] - q[k - 1][0], d0 = norm180(q[k][3] - q[k - 1][3]); if (dt < 1e-6) continue;
      if (k0 < 0) verso = sgn(d0); /* il verso e' quello dell'ultima virata, non del cambio netto dall'inizio della finestra: quello salta quando la prua di adesso incrocia quella di allora */
      const dh = verso * d0;
      if (dh / dt >= W_VERA){ k0 = k - 1; lenti = 0; tot += dh; }
      else if (k0 >= 0 && ++lenti > 1){ if (tot >= G16) break; k0 = -1; lenti = 0; tot = 0; }
    }
    return k0 < 0 || tot < G16 ? null : q[k0];
  }
  function provaSpazio(H, K){
    const sH = H.storiaS, sK = K.storiaS; if (!sH || !sK || sH.length < 2 || sK.length < 2) return null;
    const w = sH.filter(q => R.t - q[0] <= T15 + 1e-9); if (!w.length) return null;
    const h0 = w[0][3]; let c0 = w.find(q => Math.abs(norm180(q[3] - h0)) >= DH140); if (!c0) return null;
    if (V173) c0 = inizioVirata(w, H.S.h) || c0;
    const tr = c0[0] + T_REAZ, h2 = LB / 2; let k = statoA(sK, Math.min(tr, R.t)), giro = 0, verso = 0, min = 1e9;
    for (let t = Math.min(tr, R.t); t <= R.t + T_DOPO + 1e-9; t += PASSO_ACC){
      const h = t <= R.t ? statoA(sH, t) : (() => { const e = statoA(sH, R.t), f = [Math.sin(e.h * D2R), -Math.cos(e.h * D2R)], dt = t - R.t; return { x: e.x + f[0] * e.u * dt, y: e.y + f[1] * e.u * dt, h: e.h, u: e.u }; })();
      if (t > tr - 1e-9){
        if (!verso){ const brg = bearingTo(k, h); verso = norm180(brg - k.h) >= 0 ? -1 : 1; } /* H a dritta di K: K gira a sinistra, e viceversa */
        const dg = Math.min(W_MAN * PASSO_ACC, G_MAX - giro); if (dg > 0){ k.h += verso * dg; giro += dg; }
      }
      const fk = [Math.sin(k.h * D2R), -Math.cos(k.h * D2R)], fh = [Math.sin(h.h * D2R), -Math.cos(h.h * D2R)];
      min = Math.min(min, distSeg(k.x - fk[0] * h2, k.y - fk[1] * h2, k.x + fk[0] * h2, k.y + fk[1] * h2, h.x - fh[0] * h2, h.y - fh[1] * h2, h.x + fh[0] * h2, h.y + fh[1] * h2));
      k.x += fk[0] * k.u * PASSO_ACC; k.y += fk[1] * k.u * PASSO_ACC;
    }
    return { spazio: min >= MARGINE_14, min, t0: c0[0] };
  }
  /* 1.4.0 (voce 140 C, docs/PROPOSTA-VOCE-140.md parte C; F177 caso 51, F15 43.1(a)): al contatto fra K (in colpa) e Y, se K ha manovrato perche' una terza
     barca Z non si teneva lontana da lei (lo stesso controllo della 138: esonero138(K, Z)) e K ha girato via da Z, K e' esonerata, Y non ha colpa e la
     penalita' e' di Z, con la regola che Z infrangeva verso K. Fra piu' terze barche possibili la piu' vicina a K. Solo la giuria al contatto.
     Diverso dalla 138 (dichiarato dopo i primi due giri sul caso 51): se Z sta gia' girando verso K all'inizio della manovra di K, non si scarta,
     e nella previsione Z continua a girare col suo ritmo fino a G_MAX gradi (dritta, dava 1,32 m nel caso 51: sopra il margine).
     V140C false: come nella 1.3.99 */
  let V140C = true;
  function esonero140c(A, B, cc){
    if (!V140C || !V138 || !R.r1516 || !(cc.regola >= 10 && cc.regola <= 16)) return null;
    const K = cc.cede; let best = null;
    for (const Z of R.boats){
      if (Z === A || Z === B || Z.fin !== null || Z.dnf || Z.S.capsized) continue;
      const d = Math.hypot(Z.S.x - K.S.x, Z.S.y - K.S.y); if (d > PREC_VICINE || (best && d >= best.d)) continue;
      const e = esonero138(K, Z, true); if (!e) continue;
      const k = inizioManovra(K), h0 = K.storiaS[k][3], bz = bearingTo(K.S, Z.S);
      if (!(Math.abs(norm180(bz - K.S.h)) > Math.abs(norm180(bz - h0)))) continue; /* K ha girato via da Z */
      best = { Z, d, e };
    }
    if (best) R.n140c = (R.n140c || 0) + 1; /* per il banco (C6) */
    return best ? { cede: best.Z, regola: best.e.regola, base: cc, e140c: { k: K, z: best.Z } } : null;
  }
  function chiCede1516(A, B, guida){
    let c = chiCede1516v(A, B, guida);
    if (guida || !R.r1516) return c;
    /* 1.3.99 (voce 140 B, docs/PROPOSTA-VOCE-140.md; F15 43.1(b), F177 caso 93): col debito della 18 aperto, chi ha diritto allo spazio e' esonerata solo
       se naviga dentro lo spazio che le serve per girare la boa. Se negli ultimi T15 s ha girato la prua di almeno G16 verso l'altra e lontano dalla boa,
       e senza la 18 la colpa sarebbe sua per la 15 o la 16 (per la 16: e l'altra non aveva spazio per scansarsi, la prova della parte A), la colpa e' sua.
       Solo giuria e semaforo. V140B false: come nella 1.3.98 */
    if (V140B && c.regola === 18){
      const Dv = c.cede, D = Dv === A ? B : A, mk = boaDi(D), h0 = prua16(D);
      if (mk && h0 !== null && Math.abs(norm180(D.S.h - h0)) >= G16){
        const bO = bearingTo(D.S, Dv.S), bM = bearingTo(D.S, mk);
        const versoAltra = Math.abs(norm180(bO - D.S.h)) < Math.abs(norm180(bO - h0)), viaDallaBoa = Math.abs(norm180(bM - D.S.h)) > Math.abs(norm180(bM - h0));
        if (versoAltra && viaDallaBoa){
          const z = R18, m16 = R.r16 ? Object.assign({}, R.r16) : null; R18 = false; const c2 = chiCede1516v(A, B); R18 = z; if (m16) R.r16 = m16; /* senza la 18, senza toccare la memoria della 16 */
          if (c2.cede === D && (c2.regola === 15 || c2.regola === 16)){
            const e = c2.regola === 16 ? provaSpazio(D, Dv) : null;
            if (!e || !e.spazio) return { cede: D, regola: c2.regola, base: c.base, e140b: true };
          }
        }
      }
    }
    if (V140 && c.regola === 16){ const H = c.cede, K = H === A ? B : A;
      /* 16.2 (F15): l'altra, a mure diverse, sta passando a poppa di H (rotte che si incrociano, K dietro il traverso di H): H non deve cambiare rotta se cosi'
         l'altra dovrebbe subito cambiare la sua, anche se potrebbe farlo; la prova dello spazio non vale (collaudo_regole_15_16, 16a e S2; caso 92) */
      const hH = prua16(H) ?? H.S.h, poppa16_2 = tackOf(H) !== tackOf(K) && Math.abs(norm180(hH - K.S.h)) > 60 && Math.abs(norm180(bearingTo(H.S, K.S) - hH)) > 90; /* con la prua di H prima del cambio */
      const e = poppa16_2 ? null : provaSpazio(H, K); if (e && e.spazio) c = { cede: K, regola: c.base.regola, base: c.base, e140: e }; }
    if (!V138 || !(c.regola >= 10 && c.regola <= 16) || c.regola === 14) return c;
    const K = c.cede, O = K === A ? B : A, e = esonero138(K, O);
    return e ? { cede: O, regola: e.regola, base: c.base || c, e138: e, e140: c.e140 } : c;
  }
  function chiCede1516v(A, B, guida){
    const base = chiCede(A, B);
    if (!R.r1516 || !(base.regola >= 10 && base.regola <= 13)) return base;
    const z = guida ? null : debito18(A, B); if (z) return { cede: z.deve, regola: 18, base, r183: z.r183 }; /* 1.3.49: regola 18 e 43.1(b), sopra le 10-16 */
    const ha = base.cede === A ? B : A, altra = base.cede, i = R.boats.indexOf(A), j = R.boats.indexOf(B), p = R.prec[Math.min(i, j) + "-" + Math.max(i, j)];
    if (p && p.ha === ha && R.t - p.t < T15){ return p.autore === ha ? { cede: ha, regola: 15, base } : base; }
    const h0 = prua16(ha), k16 = Math.min(i, j) + "-" + Math.max(i, j) + ":" + R.boats.indexOf(ha); R.r16 = R.r16 || {}; /* una memoria per ciascuna delle due barche: i rivali la chiedono dal loro punto di vista */
    if (h0 !== null && esonero431a(p)) return base; /* 1.3.84 (voce 105) */
    if (h0 !== null && Math.abs(norm180(ha.S.h - h0)) >= G16){
      const brg = bearingTo(ha.S, altra.S);
      if (Math.abs(norm180(brg - ha.S.h)) < Math.abs(norm180(brg - h0))){ R.r16[k16] = R.t; return { cede: ha, regola: 16, base }; }
    }
    /* 1.3.64 (voce 94): accesa, la 16 resta almeno T16_TENUTA s per la stessa barca con la precedenza; sulla soglia di G16 si accendeva e spegneva a ogni passo
       (semaforo che lampeggia, colpa al contatto che dipende dall'istante: collaudo_semaforo, Firefox, seme 3 esperti) */
    const r16 = R.r16[k16]; if (r16 !== undefined && R.t - r16 >= 0 && R.t - r16 < T16_TENUTA) return { cede: ha, regola: 16, base };
    return base;
  }
  // ---- regola 18, spazio alla boa (1.3.49, versione A, docs/PROPOSTA-REGOLA-18.md; F15 18 e 43.1(b), parafrasate) ----
  // Solo nelle regate di Deriva (R.r1516), dopo lo sparo, e solo per la colpa al contatto e il semaforo: la guida dei rivali non cambia (versione B, a parte).
  // Per ogni coppia di barche dirette alla stessa boa (stesso lato del percorso: fra chi arriva e chi se ne va non vale, 18.1(b)) si decide chi deve lo spazio
  // quando la prima delle due entra nella zona (ZONA18, tre lunghezze), se allora sono entro PREC_VICINE m l'una dall'altra: sovrapposte (nessuna dietro
  // all'altra, dietroA) lo deve la esterna, cioè la più lontana dalla boa; altrimenti lo deve quella fuori dalla zona, o se sono dentro tutte e due quella dietro.
  // Chi arriva vicino dopo, con l'altra già nella zona, lo deve a lei. Il debito finisce quando chi ne ha diritto gira la boa (cambia lato), esce dalla zona
  // (oltre ZONA18 + ZONA18_ESCE m) o passa con la prua nel vento (comincia una virata), o quando una delle due cambia lato o arriva.
  // Mentre una delle due sta virando la decisione aspetta la fine della virata (ipotesi nostra).
  // 18.1(a): con mure opposte e tutte e due di bolina (al massimo BOL_MAX gradi dal vento, anche più strette: chi orza per virare è ancora di bolina) la regola non vale: niente decisione e, se c'è un debito, non conta.
  // 18.3 (semplificata): chi vira da mure a sinistra a mure a dritta dentro la zona deve lo spazio alle barche mure a dritta con cui si decide dopo; la regola vera
  // dice che non ha diritto allo spazio e non deve farle orzare sopra la bolina. 43.1(b): col debito aperto la colpa al contatto è di chi lo deve, anche se per
  // le regole 10-16 doveva cedere l'altra (navigare «nello spazio» non si giudica: basta il debito aperto). Le regole 21.1 e 21.2 restano sopra la 18.
  // Non fatte: 18.1(a)(2), 18.2(d), 18.2(e), 18.4, la regola 19, le boe della partenza e dell'arrivo. ZONA18_ESCE e BOL_MAX: ipotesi nostre.
  let R18 = true; /* false: com'era nella 1.3.48, solo per le misure (__sv.r18) */
  let ZONA18 = 3 * BOAT.length; const ZONA18_ESCE = 1, BOL_MAX = 75;
  const diBolina = b => Math.abs(norm180(windOf(b) - b.S.h)) <= BOL_MAX;
  const mureOpposteBolina = (A, B) => tackOf(A) !== tackOf(B) && diBolina(A) && diBolina(B);
  const boaDi = b => b.fin === null && !b.dnf && b.leg >= 1 && b.leg <= R.marks.length ? mkOf(b) : null; /* voce 176 B: al cancello la boa di ciascuno: fra boe diverse la 18 non vale (18.1(a)) */
  function aggiornaZona18(){
    if (!R18 || !R.r1516 || R.t < 0) return;
    const bs = R.boats, Z = R.zona = R.zona || {}, F = R.zonaFatta = R.zonaFatta || {};
    for (const b of bs){
      const mk = boaDi(b), tk = tackOf(b); b.dBoa = mk ? Math.hypot(b.S.x - mk.x, b.S.y - mk.y) : 1e9;
      if (b.tk18 === -1 && tk === 1 && b.dBoa <= ZONA18) b.v183 = b.leg; /* 18.3: ha virato a mure a dritta dentro la zona della boa di questo lato */
      b.tk18 = tk;
    }
    for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++){
      const A = bs[i], B = bs[j], key = i + "-" + j, p = Z[key];
      if (p){
        const a = p.a, d = p.deve;
        if (!boaDi(a) || !boaDi(d) || a.leg !== p.leg || d.leg !== p.leg || a.dBoa > ZONA18 + ZONA18_ESCE || (a.virT !== undefined && a.virT > p.t)) delete Z[key];
        continue;
      }
      const mk = boaDi(A); if (!mk || mk !== boaDi(B)) continue;
      const leg = A.leg, fk = key + "-" + leg;
      if (F[fk] || Math.min(A.dBoa, B.dBoa) > ZONA18 || Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y) > PREC_VICINE || mureOpposteBolina(A, B) || A.virando || B.virando) continue; /* in virata si decide dopo */
      F[fk] = true;
      let deve;
      const v3A = A.v183 === leg && tackOf(B) === 1 && B.v183 !== leg, v3B = B.v183 === leg && tackOf(A) === 1 && A.v183 !== leg;
      if (v3A !== v3B) deve = v3A ? A : B;
      else if (!dietroA(A.S, B.S) && !dietroA(B.S, A.S)) deve = A.dBoa > B.dBoa ? A : B;      /* sovrapposte: la esterna */
      else if ((A.dBoa <= ZONA18) !== (B.dBoa <= ZONA18)) deve = A.dBoa > ZONA18 ? A : B;       /* una sola nella zona: l'altra */
      else deve = dietroA(A.S, B.S) ? A : B;                                                     /* tutte e due dentro: quella dietro */
      Z[key] = { deve, a: deve === A ? B : A, leg, t: R.t, r183: v3A !== v3B }; R.nZona = (R.nZona || 0) + 1;
    }
  }
  /* il debito di spazio aperto fra A e B, o null (anche quando la 18.1(a) lo sospende) */
  function debito18(A, B){
    if (!R18 || !R.r1516 || !R.zona) return null;
    const i = R.boats.indexOf(A), j = R.boats.indexOf(B), p = R.zona[Math.min(i, j) + "-" + Math.max(i, j)];
    return p && !mureOpposteBolina(A, B) ? p : null;
  }
  // ---- giri di penalità (livello 2a, 1.0.61, docs/PROPOSTA-LIVELLO-2A.md; F15 44.1 e 44.2) ----
  // Solo nelle regate con R.giri e solo per il giocatore. Ogni contatto con colpa dà un debito di due giri (R.need). 1.2.16 (docs/PROPOSTA-GIRI-GIOCATORE.md, osservazione 98): un giro
  // comincia quando la prua ha girato di GIRO_AVANZA gradi in un verso; riparte da capo se torna indietro di oltre GIRO_VERSO gradi dal picco o se per più di GIRO_SOSTA secondi non avanza
  // di GIRO_AVANZA gradi; è fatto a GIRO_GRADI con almeno una virata e una strambata da quando è cominciato. Nessun limite di durata (44.2 dice «prontamente»; fino alla 1.2.15
  // il giro doveva stare in 20 s e un giro lento non contava).
  // Un giro nel verso opposto al precedente fa ricominciare il conto della penalità in corso (R.done = R.base + 1: dalla 1.0.74 i giri delle penalità già scontate
  // restano, R.base; prima tornava a 1 e il debito risaliva, osservazione 72). Scontata la penalità il verso è di nuovo libero (44.2: lo stesso verso vale per ogni penalità). All'arrivo con giri mancanti il giocatore è squalificato (1.2.16, decisione di Ale dell'8 novembre; 60.5); dalla 1.2.18 anche gli avversari (giriMancantiAI).
  const GIRO_GRADI = 360, GIRO_VERSO = 20, GIRO_SOSTA = 8, GIRO_AVANZA = 20, GIRO_INIZIO = 120; // ipotesi nostre: isteresi del verso (disturbo delle onde), secondi senza girare dopo i quali il giro
    // riparte (1.2.16, sopra la sosta di 6-7 s del giro piantato di Ale), gradi da girare in GIRO_SOSTA s perché la prua «avanzi» (20: con 5 la barca a barra al centro, che scivola di 0,5-2°/s, sembrava girare; cambiato dopo la prima misura, Ale 8 nov), ripiego per giro non fatto degli avversari, gradi da cui si sta scontando (regola 21.2, 1.0.66)
  function giroVia(G = R){ const S = G.boats[0].S; G.giro = { h: S.h, v: 0, cum: 0, pk: 0, anc: 0, tA: G.t, tk: S.tacks, gy: S.gybesC + S.gybesV }; }
  const giriCorti = m => (m === 1 ? "un giro" : m + " giri") + " (virata + strambata)"; /* 1.4.91: per la colonna stretta */
  const corta = testo => { R.lastCorta = { per: R.lastRule, testo }; };
  function giriMsg(G = R){ const m = G.need - G.done; G.lastRule = m <= 0 ? "Penalità scontata: i giri sono fatti." : "Penalità: " + (m === 1 ? "ti manca un giro" : "devi fare " + m + " giri") + ", nello stesso verso, ciascuno con una virata e una strambata, senza fermarti."; if (G === R) corta(m <= 0 ? "Penalità scontata." : "Penalità: " + giriCorti(m)); }
  function giriDebito(n, G = R){ G.need += n === undefined ? 2 : n; giroVia(G); giriMsg(G); } // il giro riparte a ogni colpa: i giri contano dopo l'infrazione, non prima
  function giriPenalita(G = R){ // 1.3.2: G è lo stato dei giri, R nelle regate, quello della prova dei giri nelle prove (gioco.js)
    const me = G.boats[0], S = me.S, g = G.giro;
    if (!g || G.need <= G.done || me.fin !== null || me.dnf){ me.sconta = false; return; }
    if (S.capsized){ giroVia(G); me.sconta = false; return; }
    const d = norm180(S.h - g.h); g.h = S.h;
    if (!g.v){ // nessun giro cominciato: si aspetta che la prua giri di GIRO_AVANZA gradi in un verso
      g.cum += d;
      if (Math.abs(g.cum) >= GIRO_AVANZA){ g.v = Math.sign(g.cum); g.cum = g.pk = g.anc = Math.abs(g.cum); g.tA = G.t; }
      else if (G.t - g.tA > GIRO_SOSTA){ giroVia(G); me.sconta = false; } // fermi fra un giro e l'altro: si smette di scontare (21.2) e si riprendono i conti di virate e strambate da adesso
      return;
    }
    g.cum += d * g.v; if (g.cum > g.pk) g.pk = g.cum;
    if (g.cum >= g.anc + GIRO_AVANZA){ g.anc = g.cum; g.tA = G.t; }
    if (g.pk - g.cum > GIRO_VERSO || G.t - g.tA > GIRO_SOSTA){ // tornato indietro o fermo: il giro riparte da capo
      const era = g.pk; giroVia(G); me.sconta = false;
      if (era >= GIRO_INIZIO) toast("Giro interrotto: ricomincia, stesso verso, senza fermarti");
      return;
    }
    if (!me.sconta && g.cum >= GIRO_INIZIO) me.sconta = true;
    if (g.cum < GIRO_GRADI || S.tacks <= g.tk || S.gybesC + S.gybesV <= g.gy) return;
    const v = g.v;
    G.done = G.giroDir && v !== G.giroDir ? G.base + 1 : G.done + 1; G.giroDir = v;
    giroVia(G); giriMsg(G); if (G.done >= G.need) me.sconta = false;
    toast(G.done >= G.need ? "Penalità scontata" : "Giro fatto: ne manca ancora " + (G.need - G.done));
    if (G.done >= G.need){ const k = G.need - G.base; G.penList.push("Tu, penalità scontata: " + k + (k === 1 ? " giro" : " giri") + "."); G.base = G.need; G.giroDir = 0; }
  }
  function giriMancanti(b){ // il giocatore taglia l'arrivo con il debito aperto: squalificato (1.2.16; F15 44.2 e 60.5: nella realtà dopo una protesta, qui sempre)
    const m = R.need - R.done; if (m <= 0) return;
    b.dsq = true; R.done = R.need;
    R.penList.push("Tu, giri di penalità non fatti (" + m + "): squalifica (regole 44.2 e 60.5).");
  }

  // ---- giri di penalità degli avversari (livello 2a, 1.0.67, docs/PROPOSTA-GIRI-AVVERSARI.md; F15 44.1 e 44.2) ----
  // Solo nelle regate con R.giri. Un avversario colpevole di un contatto ha un debito (b.gDebt, due giri). Dopo lo sparo, in regata e con nessuna barca a meno di GIRO_AI_VIA lunghezze
  // (e lontano da boe e linea d'arrivo) gira: la sequenza di prue sta in giroAI. Se una barca arriva a meno di GIRO_AI_STOP lunghezze il giro si sospende e riparte da zero. Mentre gira
  // b.sconta è vero, quindi vale per lui la 21.2 (chiCede). Un giro è fatto con 360° nello stesso verso, una virata e una strambata (come per il giocatore). Fino alla 1.2.17 i giri
  // cominciavano solo dopo lo sparo; dalla 1.2.18 anche prima (giroSpazioAI e GIRO_AI_CERCA qui sotto).
  // 1.2.18 (docs/PROPOSTA-GIRI-AVVERSARI-GRUPPO.md §11-12, osservazione 99, Ale): i giri appena possibile, anche prima del via e anche nell'ultimo mezzo minuto (rovinare la partenza è il prezzo
  // della penalità, F74); con il gruppo vicino la barca si scosta del minimo che basta (giroSpazioAI), al più GIRO_AI_CERCA s per giro; via libera a 3 lunghezze invece di 4
  const GIRO_AI_CERCA = 45, GIRO_AI_SCARTI = [0, 20, 40, 60];
  const GIRO_AI_VIA = 3, GIRO_AI_STOP = 2, GIRO_AI_ERR = 12, GIRO_AI_LONTANO = 25, GIRO_AI_LARGA = 80, GIRO_AI_LENTA = 1.5; // lunghezze, lunghezze, gradi (anticipo sulla prua successiva), metri da boe e arrivo, gradi dal vento e m/s sotto i quali si poggia per prima: ipotesi nostre
  function giroLibero(b, lung){ // nessun'altra barca (ancora in regata, non scuffiata) entro lung lunghezze
    for (const o of R.boats) if (o !== b && o.fin === null && !o.dnf && !o.S.capsized && Math.hypot(o.S.x - b.S.x, o.S.y - b.S.y) < lung * LB) return false;
    return true;
  }
  function giroLontano(b){ // non vicino a una boa del percorso né, sull'ultimo lato, alla linea d'arrivo
    for (const m of R.marks) if (Math.hypot(m.x - b.S.x, m.y - b.S.y) < GIRO_AI_LONTANO) return false;
    if (R.canc) for (const m of R.canc.g) if (Math.hypot(m.x - b.S.x, m.y - b.S.y) < GIRO_AI_LONTANO) return false; /* voce 176 B */
    return !(b.leg === R.marks.length + 1 && Math.abs(toWF(b.S.x, b.S.y)[1]) < GIRO_AI_LONTANO);
  }
  function giroSpazioAI(b, desired, twd, ai){ // la prua per allontanarsi dal gruppo prima dei giri, o null (si tiene la rotta): la deviazione più piccola, poggiando prima, con cui la previsione
    // della guida (passaggio, 15 s in linea retta) passa ad almeno GIRO_AI_VIA lunghezze da tutte; se nessuna basta, quella che passa più lontano. Non se cede (cedeAvv1b viene prima) né vicino a boe e arrivo
    if (!(b.gDebt > 0) || b.fin !== null || b.dnf || b.ocs || b.gCum != null || b.cedeA || (R.t >= 0 && b.leg < 1)) return null;
    if (b.gCercaD !== b.gDebt){ b.gCercaD = b.gDebt; b.gCerca = null; } // un tempo di ricerca per ogni giro da fare
    if (giroLibero(b, GIRO_AI_VIA) || !giroLontano(b)) return null;
    if (b.gCerca == null) b.gCerca = R.t;
    if (R.t - b.gCerca > GIRO_AI_CERCA) return null;
    const L = LB, lato = sgn(norm180(twd - desired)) || b.side || 1;
    let best = null, bl = -1;
    for (const da of GIRO_AI_SCARTI) for (const dir of da ? [-lato, lato] : [1]){ // -lato: poggia
      const nd = desired + dir * da, t2 = norm180(twd - nd);
      if (sgn(t2) !== lato || Math.abs(t2) < ai.up - 2 || Math.abs(t2) > 172) continue;
      const lib = passaggio(b, nd);
      if (lib >= GIRO_AI_VIA * L) return nd;
      if (lib > bl){ bl = lib; best = nd; }
    }
    return best;
  }
  const GIRO_AI_FERMA = 0.3; /* m/s; fino alla 1.4.83 era 0,6, e con 2-3 nodi il giro non finiva mai (voce 222, oss. 207); ipotesi nostra */
  function giroAI(b, dt, twd, ai){ // la prua voluta per i giri, o null se la barca non sta girando
    const s = b.S;
    if (!(b.gDebt > 0) || b.fin !== null || b.dnf || (R.t >= 0 && b.leg < 1) || b.ocs){ if (b.gCum != null){ b.gCum = null; b.sconta = false; } return null; }
    if (b.gCum == null){ // non sta girando: comincia solo se la via è libera
      if (!giroLibero(b, GIRO_AI_VIA) || !giroLontano(b)) return null;
      const sd = sgn(norm180(twd - s.h)) || b.side; // 1.0.68: il verso lo sceglie la barca all'inizio e resta lo stesso per tutta la penalità (44.2 non dice quale): da un'andatura larga o con poca velocità poggia per prima (strambata, poi virata: prende velocità), altrimenti orza per prima (virata, poi strambata)
      b.gV = b.gV || (Math.abs(norm180(twd - s.h)) >= GIRO_AI_LARGA || s.u < GIRO_AI_LENTA ? -sd : sd);
      b.gCum = 0; b.gH = s.h; b.gTk = 0; b.gGy = 0; b.gS = sgn(norm180(twd - s.h)); b.sconta = true;
    } else if (!giroLibero(b, GIRO_AI_STOP)){ b.gCum = null; b.sconta = false; return null; }
    b.gCum += norm180(s.h - b.gH) * b.gV; b.gH = s.h;
    if (s.u < GIRO_AI_FERMA) return null; // 1.0.68: quasi ferma il timone non governa: la guida normale la fa ripartire, poi il giro riprende (visto in collaudo: 26 s fermi a 44° dal vento)
    const sg = sgn(norm180(twd - s.h)); // gli avversari non hanno i contatori di virate e strambate del giocatore: si contano qui, dal cambio di mura (con il vento davanti: virata, dietro: strambata)
    if (sg !== 0 && b.gS !== 0 && sg !== b.gS){ if (Math.abs(norm180(twd - s.h)) < 90) b.gTk++; else b.gGy++; }
    if (sg !== 0) b.gS = sg;
    if (b.gCum >= 360 && b.gTk > 0 && b.gGy > 0){ // un giro fatto
      b.gDebt--; b.gFatti = (b.gFatti || 0) + 1; b.gCum = 0; b.gTk = 0; b.gGy = 0;
      if (b.gDebt <= 0){ b.gCum = null; b.sconta = false; b.gV = 0; b.boardT = 0; R.penList.push(laN(b, true) + ", penalità scontata: i giri sono fatti."); return null; }
    }
    // la sequenza, nel senso del giro: prua a 'U' dal vento, dall'altra parte del vento 'U', 'D' (poppa larga), dall'altra parte 'D' passando dalla poppa; q = angolo dal vento visto nel verso del giro
    const q = norm180(twd - s.h) * b.gV, U = ai.up, D = ai.down, x = q > D + GIRO_AI_ERR ? q - 360 : q;
    const t = x > U + GIRO_AI_ERR ? U : x > -U + GIRO_AI_ERR ? -U : x > -D + GIRO_AI_ERR ? -D : D - 360;
    return twd - b.gV * t;
  }
  function giriMancantiAI(b){ // un avversario taglia l'arrivo con il debito aperto: squalificato, come il giocatore (1.2.18, scelta A di Ale; fino alla 1.2.17 +15 s per giro)
    const m = b.gDebt; if (!(m > 0)) return;
    b.dsq = true; b.gDebt = 0; b.gCum = null; b.sconta = false;
    R.penList.push(laN(b, true) + ", giri di penalità non fatti (" + m + "): squalifica (regole 44.2 e 60.5).");
  }

  // ---- boa toccata (livello 2a, 1.0.62, docs/PROPOSTA-LIVELLO-2A.md fetta 2; F15 31 e 44.1) ----
  // Nelle regate con R.giri e solo per il giocatore: toccare una boa che conta ora costa UN giro (giriDebito(1)). Dalla 1.0.63 le boe sono anche ostacoli fermi (boeUrto).
  // Contano la linea (spillo e comitato) fino al via e sull'ultimo lato, la boa del lato in corso e, dal secondo lato, quella da cui il lato parte. Un tocco vale una volta
  // finché lo scafo non si allontana di BOA_LIBERA m dal bordo.
  const BOA_R = 0.9, BOA_LIBERA = 3; // m: raggio della boa come disegnata, distanza dal bordo per poter rifare un tocco; ipotesi nostre
  function distScafoPunto(S, px, py){ // distanza dal contorno dello scafo (convesso) a un punto; 0 se il punto è dentro
    const P = hullWorld(S); let dentro = true, best = 1e9;
    for (let i = 0; i < P.length; i++){
      const [x0, y0] = P[i], [x1, y1] = P[(i + 1) % P.length], ex = x1 - x0, ey = y1 - y0, l2 = ex * ex + ey * ey;
      if (ex * (py - y0) - ey * (px - x0) < 0) dentro = false;
      const t = l2 > 1e-12 ? Math.max(0, Math.min(1, ((px - x0) * ex + (py - y0) * ey) / l2)) : 0;
      best = Math.min(best, Math.hypot(px - x0 - t * ex, py - y0 - t * ey));
    }
    return dentro ? 0 : best;
  }
  /* voce 176 B: la boa k del percorso con la chiave della sua prima volta (col cancello la 1 e la 1a tornano); il cancello conta con le sue due boe */
  function boaConta(out, k){ const m = R.marks[k]; if (m.g) out.push(["g0", m.g[0], BOA_R], ["g1", m.g[1], BOA_R]); else out.push(["m" + R.marks.indexOf(m), m, BOA_R]); }
  function boeFisiche(){ const out = []; R.marks.forEach((m, k) => { if (R.marks.indexOf(m) === k) boaConta(out, k); }); return out; }
  function boeCheConta(me){
    const L = me.leg, out = [], linea = () => { out.push(["pin", R.pin, BOA_R]); out.push(["cb", R.cb, 0]); };
    if (L === 0) linea();
    else if (L <= R.marks.length) boaConta(out, L - 1);
    else linea();
    if (L >= 2 && L <= R.marks.length + 1) boaConta(out, L - 2);
    return out;
  }
  // 1.0.63 (fetta 2b): per il giocatore ogni oggetto del percorso (spillo, comitato, boe) è anche un ostacolo fermo: lo scafo che lo tocca viene spinto fuori
  // (a ogni passo, fino a 0,05 m oltre) e al primo passo del tocco perde il 40% della velocità, come nei contatti fra barche. La penalità spetta solo alle boe che contano ora
  // (boeCheConta). Gli avversari non si respingono. Spillo e boe sono cerchi; 1.0.64: la barca del comitato è il suo scafo, lo stesso poligono con cui è disegnata
  // (drawRace), perché con un cerchio di 2 m a prua e a poppa lo scafo disegnato si attraversava.
  const CB_PTS = [[0, -4], [1.6, -1.5], [1.5, 4], [-1.5, 4], [-1.6, -1.5]]; // gli stessi punti di drawRace, in metri attorno a R.cb, con la prua verso il vento
  const cbWorld = () => { const h = env.twd * D2R, c = Math.cos(h), s = Math.sin(h); return CB_PTS.map(([x, y]) => [R.cb.x + x * c - y * s, R.cb.y + x * s + y * c]); };
  // com'è messo lo scafo S rispetto all'oggetto: d = distanza dal bordo (0 se si toccano), tocca, urta (penetra), e la direzione per uscirne
  function statoOggetto(S, key, mk, r){
    if (key === "cb"){ const m = polySep(hullWorld(S), cbWorld(), S.x, S.y, R.cb.x, R.cb.y); return { d: m.pen > 0 ? 0 : -m.pen, tocca: m.pen > 0, urta: m.pen > 0, push: m.pen + 0.05, nx: m.nx, ny: m.ny }; }
    const d = distScafoPunto(S, mk.x, mk.y); let nx = S.x - mk.x, ny = S.y - mk.y; const l = Math.hypot(nx, ny);
    if (l < 1e-6){ const h = S.h * D2R; nx = -Math.sin(h); ny = Math.cos(h); } else { nx /= l; ny /= l; }
    return { d, tocca: d <= r, urta: d < r, push: Math.max(0.05, r + 0.05 - d), nx, ny };
  }
  function boeUrto(me, mk, r, key){
    const S = me.S; let st = statoOggetto(S, key, mk, r); if (!st.urta) return;
    R.boaUrto = R.boaUrto || {};
    if (!R.boaUrto[key]){ R.boaUrto[key] = true; S.u *= 0.6; }
    for (let k = 0; k < 12 && st.urta; k++){ S.x += st.nx * st.push; S.y += st.ny * st.push; st = statoOggetto(S, key, mk, r); }
  }
  /* 1.3.76 (segnalazione di Lucio, sperimentale/giuria/LEGGIMI.md): la barca del comitato e' un ostacolo fermo per tutte le barche in tutte le regate. Prima respingeva
     solo il giocatore e solo nella regata dei giri (1.0.63): i rivali (e nel torneo anche il giocatore) la attraversavano (34 regate del torneo su 450). Come boeUrto:
     spinta fuori e -40% di velocita' al primo tocco, nessuna penalita' (nella regata dei giri il giocatore resta con boeToccate e la sua penalita'). Chi e' guidato
     da aiControl (i rivali e il pilota dei collaudi) a contatto segue il bordo della barca per AGGIRA_T s: puntava dritto contro e restava incastrato (fino a 115 s) */
  const AGGIRA_T = 3; /* secondi; ipotesi nostra */
  function giuriaOstacolo(){
    if (!R.cb) return;
    for (const b of R.boats){
      if (b.fin !== null || b.dnf || b.S.capsized) continue;
      if (Math.hypot(b.S.x - R.cb.x, b.S.y - R.cb.y) > 8){ b.urtoCb = false; continue; }
      let st = statoOggetto(b.S, "cb", R.cb, 0);
      if (b.urtoCb && st.d > 0.3) b.urtoCb = false;
      if (!st.urta) continue;
      b.aggiraN = Math.atan2(st.nx, -st.ny) / D2R; b.aggiraT = R.t + AGGIRA_T; b.aggiraRef = bearingTo(R.cb, R.pin); /* la direzione per uscirne: il verso del bordo lo sceglie aiControl */
      if (b.me && R.giri) continue; /* la spinge boeToccate */
      if (!b.urtoCb){ b.urtoCb = true; b.S.u *= 0.6; }
      for (let k = 0; k < 12 && st.urta; k++){ b.S.x += st.nx * st.push; b.S.y += st.ny * st.push; st = statoOggetto(b.S, "cb", R.cb, 0); }
    }
  }
  function boeToccate(){
    const me = R.boats[0];
    if (me.fin !== null || me.dnf) return;
    R.boaTocc = R.boaTocc || {}; R.boaUrto = R.boaUrto || {};
    const contano = new Set(boeCheConta(me).map(e => e[0]));
    const tutte = [["pin", R.pin, BOA_R], ["cb", R.cb, 0], ...boeFisiche()]; // r = 0 per il comitato: ha la sua forma
    for (const [key, mk, r] of tutte){
      if (Math.hypot(me.S.x - mk.x, me.S.y - mk.y) > r + 8){ delete R.boaUrto[key]; delete R.boaTocc[key]; continue; } // lontano: nessun controllo, e il tocco si può rifare
      const st = statoOggetto(me.S, key, mk, r);
      if (R.boaUrto[key] && st.d > r + 0.3) delete R.boaUrto[key];
      if (R.boaTocc[key]){ if (st.d > r + BOA_LIBERA) delete R.boaTocc[key]; }
      else if (st.tocca && contano.has(key)){
        R.boaTocc[key] = R.t; R.nBoa = (R.nBoa || 0) + 1; giriDebito(1);
        const nome = key === "pin" ? "la boa dello spillo" : key === "cb" ? "la barca del comitato" : "la boa";
        R.rqMotivo = "toccata " + nome;
        R.penList.push("Tu, hai toccato " + nome + ": un giro di penalità (regola 31).");
        R.lastRule = "Hai toccato " + nome + " (regola 31): un giro di penalità, con una virata e una strambata. " + (R.need - R.done === 1 ? "Ti manca un giro." : "Ti mancano " + (R.need - R.done) + " giri."); corta("Boa toccata: " + giriCorti(R.need - R.done));
        toast("Hai toccato " + nome + "! Un giro di penalità");
        rivMark("Boa toccata a " + rivTempo(R.t) + ". " + R.penList[R.penList.length - 1], true);
      }
      boeUrto(me, mk, r, key);
    }
  }

  // ---- contatori degli errori dei rivali (1.4.1, voce 114 A passo 2, docs/PROPOSTA-VOCE-114A.md §3.2; docs/PROPOSTA-RIVALI-CHE-IMPARANO.md §3) ----
  /* Ogni rivale conta i propri errori, senza effetto in acqua (non usano numeri casuali e non cambiano la guida): contatti con colpa sua prima dello sparo
     (cPre), dopo lo sparo entro la zona della boa che sta girando (cBoa) o lontano (cDopo), partenze anticipate allo sparo (ocs), zig-zag prima e dopo lo
     sparo (zzPre, zz). Zig-zag come tests/leggi_regate.py: tre cambi di «cede a X» (si accende o si spegne) in ZZ_T s, con la prua girata di almeno ZZ_G gradi
     fra un cambio e il successivo; la prua e il «cede» si guardano negli istanti delle righe del file (ogni 0,1 s). Nel torneo entrano nel risultato (torRiga, e) e
     nello storico (stoAgg); serviranno alla voce 82 */
  const ZZ_T = 10, ZZ_G = 10;
  const errDi = b => b.err || (b.err = { cPre: 0, cDopo: 0, cBoa: 0, ocs: 0, zzPre: 0, zz: 0 });
  function errContatto(g){
    if (!g || g.me) return;
    const e = errDi(g), mk = R.t >= 0 ? boaDi(g) : null;
    if (R.t < 0) e.cPre++; else if (mk && Math.hypot(g.S.x - mk.x, g.S.y - mk.y) < ZONA18) e.cBoa++; else e.cDopo++;
  }
  function errZigzag(){
    for (const b of R.boats){
      if (b.me || Math.round((R.t + R.cd) * 60) % 6 !== 2) continue; /* gli istanti delle righe del registratore: ogni 6 passi, sfasati di 2 (t = …,03 nei file) */ const H = b.zzH || (b.zzH = []); H.push([R.t, Math.round(b.S.h)]); /* la prua al grado, come nel file */ while (R.t - H[0][0] > ZZ_T + 0.5) H.shift();
      const c = b.cedeA ? R.boats.indexOf(b.cedeA) : -1, p = b.zzC === undefined ? -1 : b.zzC; b.zzC = c;
      if (c === p) continue;
      for (const x of [p, c]){
        if (x < 0) continue;
        const L = (b.zzL || (b.zzL = {}))[x] || (b.zzL[x] = []); L.push(R.t); if (L.length < 3) continue;
        const [t1, t2, t3] = L.slice(-3), giro = (a, z) => { const hs = H.filter(q => q[0] >= a - 1e-9 && q[0] <= z + 1e-9); return hs.length ? Math.max(...hs.map(q => Math.abs(norm180(q[1] - hs[0][1])))) : 0; };
        if (t3 - t1 <= ZZ_T && giro(t1, t2) >= ZZ_G && giro(t2, t3) >= ZZ_G){ errDi(b)[t1 < 0 ? "zzPre" : "zz"]++; /* prima o dopo lo sparo secondo il primo cambio, come il lettore */ L.length = 0; }
        else L.splice(0, L.length - 2);
      }
    }
  }
  /* 1.4.9 (voce 114, tappa 0, docs/PROPOSTA-VOCE-114.md §5): lo «zig-zag di rotta», contato solo dalla prua della barca, non dalla guida (il metro vecchio guarda
     «cede a X», che la tappa 1 cambia). Prua srotolata; un punto di svolta e' confermato quando la prua torna indietro di ZR_G gradi dal suo estremo. Zig-zag: tre
     accostate di verso alterno, ognuna di almeno ZR_G gradi, la terza arrivata a ZR_G gradi entro ZR_T s dall'inizio della prima, con le stesse mure all'inizio e
     alla fine, fuori dai giri di penalita' e con un'altra barca entro ZR_D m. Solo rivali, solo con #collaudo (R.zzR: [t, indice]); nessun effetto in acqua */
  const ZR_G = 10, ZR_T = 10, ZR_D = 30;
  function zzRotta(){
    for (const b of R.boats){
      if (b.me || b.fin !== null || b.dnf) continue;
      const s = b.S, z = b.zr || (b.zr = { u: s.h, p: s.h, ext: s.h, et: R.t, em: tackOf(b), dir: 0, tp: [] });
      z.u += norm180(s.h - z.p); z.p = s.h;
      if (b.S.capsized || b.st114 === "giri"){ z.dir = 0; z.ext = z.u; z.et = R.t; z.em = tackOf(b); z.tp = []; continue; }
      const svolta = () => { z.tp.push({ t: z.et, m: z.em }); if (z.tp.length > 3) z.tp.shift(); z.ext = z.u; z.et = R.t; z.em = tackOf(b); };
      if (z.dir === 0){ if (Math.abs(z.u - z.ext) >= ZR_G){ z.dir = sgn(z.u - z.ext); svolta(); } else continue; }
      else if ((z.u - z.ext) * z.dir > 0){ z.ext = z.u; z.et = R.t; z.em = tackOf(b); continue; }
      else if ((z.ext - z.u) * z.dir >= ZR_G){ z.dir = -z.dir; svolta(); }
      else continue;
      if (z.tp.length < 3) continue;
      const p0 = z.tp[0];
      if (R.t - p0.t > ZR_T || p0.m !== tackOf(b)) continue;
      if (!R.boats.some(o => o !== b && o.fin === null && !o.dnf && Math.hypot(o.S.x - s.x, o.S.y - s.y) < ZR_D)) continue;
      (R.zzR = R.zzR || []).push([+R.t.toFixed(2), R.boats.indexOf(b)]); z.tp = [z.tp[2]];
    }
  }
  // ---- semaforo e contatti ----
  // semaforo di precedenza sullo scafo del giocatore (facoltativo, solo 1b): R.sem = "rosso" (devi lasciare strada), "verde" (hai la precedenza) o null.
  // Compare con un'altra barca (non finita né scuffiata) entro SEM_ON m che si avvicina; resta SEM_TENUTA s dopo l'ultimo avvicinamento, fino a SEM_OFF m.
  const SEM_ON = 8, SEM_OFF = 10, SEM_TENUTA = 2; // ipotesi nostre
  function semaforo(){
    const me = R.boats[0]; let best = null, bd = 1e9;
    for (const o of R.boats){
      if (o === me || o.fin !== null || o.dnf || o.S.capsized) continue;
      const d = Math.hypot(o.S.x - me.S.x, o.S.y - me.S.y);
      if (o.dSemT === undefined || R.t - o.dSemT >= 0.5){ // distanza confrontata ogni mezzo secondo: si avvicina di almeno 0,1 m
        if (o.dSem !== undefined && d < o.dSem - 0.1 && d < SEM_ON) R.semUntil = R.t + SEM_TENUTA;
        o.dSem = d; o.dSemT = R.t; }
      if (d < bd){ bd = d; best = o; }
    }
    R.semNome = best ? best.name : null; // per i collaudi: con quale barca è calcolato il colore
    R.semB = best; /* 1.3.46 (voce 55): la barca del semaforo, per il registratore */
    R.sem = best && !me.S.capsized && me.fin === null && !me.dnf && R.t <= (R.semUntil || -1) && bd < SEM_OFF ? semColore(me, best) : null;
    if (R.prot && protAperta()) R.sem = null; /* 1.4.89 (voce 223): mentre si decide, il semaforo non suggerisce */
  }
  // 1.3.10: il colore segue chi prenderebbe la penalità (chiCede1516): rosso = tua e la precedenza è dell'altra; giallo = tua anche se la precedenza è tua
  // (regole 15 e 16); verde = dell'altra (anche quando le 10-13 ti farebbero cedere, ma l'altra ha appena preso la precedenza con una sua manovra: regola 15)
  function semColore(me, o){ const c = chiCede1516(me, o); return c.cede !== me ? "verde" : (c.base || c).cede === me ? "rosso" : "giallo"; }
  // il motivo della penalità: «tu eri… dovevi» al giocatore (0.21.2), terza persona per l'avversario; nell'1b con il numero della regola
  function motivoContatto(cc, guilty){
    const v = (tu, lui) => guilty.me ? tu : lui;
    return ({ 10: v("eri", "era") + " mure a sinistra e " + v("dovevi", "doveva") + " lasciare strada a chi era mure a dritta",
              11: v("eri", "era") + " sopravento con le stesse mure e " + v("dovevi", "doveva") + " stare lontano",
              12: v("eri", "era") + " dietro, con le stesse mure e senza essere affiancat" + v("o", "a") + ": " + v("dovevi", "doveva") + " lasciare strada a chi stava davanti",
              13: v("eri", "era") + " in virata: " + v("dovevi", "doveva") + " lasciare strada finché non " + v("eri", "era") + " di nuovo di bolina",
              15: v("avevi", "aveva") + " appena preso la precedenza con una " + v("tua", "sua") + " manovra e non " + v("le hai", "le ha") + " dato il tempo di scansarsi",
              16: v("avevi", "aveva") + " la precedenza ma " + v("hai", "ha") + " cambiato rotta verso l'altra barca, senza lasciarle spazio",
              18: cc.r183 ? v("hai", "ha") + " virato dentro la zona della boa e " + v("dovevi", "doveva") + " lasciare spazio a chi era già mure a dritta"
                          : v("dovevi", "doveva") + " lasciare spazio alla boa all'altra barca, che ne aveva diritto (era all'interno, o era entrata prima nella zona)",
              21.1: v("stavi", "stava") + " tornando dietro la linea dopo una partenza anticipata e " + v("dovevi", "doveva") + " lasciare strada a chi non lo faceva",
              21.2: v("stavi", "stava") + " scontando una penalità e " + v("dovevi", "doveva") + " lasciare strada a chi non la scontava" })[cc.regola] + " (regola " + cc.regola + ")" +
      /* 1.3.97 (voci 138 e 140 A): il perche' del verdetto quando la giuria ha guardato gli ultimi secondi (F15 16.1 e 43.1(a), parafrasate) */
      (cc.e140 ? ": l'altra barca ha cambiato rotta, ma " + v("ti", "le") + " lasciava lo spazio per scansar" + v("ti", "si") + " reagendo subito (regola 16.1)" : "") +
      (cc.e140c ? ": " + (cc.e140c.k.me ? "ti ha costretto a manovrare e a toccare l'altra barca: tu sei esonerato" : v("hai", "ha") + " costretto " + laN(cc.e140c.k) + " a manovrare e a toccare l'altra barca, che quindi è esonerata") + " (regola 43.1(a))" : "") +
      (cc.e140b ? ": " + v("avevi", "aveva") + " diritto allo spazio alla boa, ma " + v("hai", "ha") + " girato verso l'altra barca e lontano dalla boa, fuori da quello spazio (regola 43.1(b))" : "") +
      (cc.e138 ? ": l'altra barca ha manovrato perché " + v("non ti tenevi", "non si teneva") + " lontan" + v("o", "a") + ", ed è esonerata (regola 43.1(a))" : "");
  }
  /* 1.3.85 (voce 106, docs/PROPOSTA-VOCE-106.md): un contatto finisce anche quando gli scafi si separano di D_STACCO m (prima solo con i centri oltre 8 m): un tocco
     dopo e' un contatto nuovo. 2 m: provati 0,5, 1 e 2 m, scelto il piu' grande che passa (ipotesi nostra, sperimentale/voce-106/LEGGIMI.md); con un tempo
     (T_NUOVO, provato) contavano due volte le barche rimaste incollate prima del via. V106 false = come fino alla 1.3.84 */
  let V106 = true, D_STACCO = 2;
  /* 1.3.88 (voci 122 e 108, docs/archivio/PROPOSTA-VOCE-122-108.md; F148 Appeal 65, F149). B (V122): dopo un contatto, un tocco fra le stesse barche e' un contatto nuovo
     anche senza i 2 m di D_STACCO se gli scafi si erano staccati di almeno D_MIN m e dal contatto sono passati T_ALLONTANA s: chi era in colpa poteva
     allontanarsi, il tocco si poteva evitare. 4 s: 9 contatti su 10 dopo il via si staccano entro 3,5 s (archivio della voce 106). A (V108): il rivale in
     colpa si stacca (staccaAvv). Ipotesi nostre, tutte. false = come fino alla 1.3.87 */
  /* 1.3.91 (voce 108, sperimentale/voce-108-bis/LEGGIMI.md, variante «margine 1»; via di Ale del 30 nov): la A si accende. Prima del via il rivale in colpa non gira verso la linea
     se e' a meno di M_LINEA lunghezze, e mai (prima o dopo il via) verso una terza barca a meno di R_TERZA m entro 45 gradi dalla prua nuova: li' rallenta. Ipotesi nostre;
     prezzo misurato: partenze fuori linea +12,7% (Ale: meglio uscire verso la linea che scontrarsi) */
  let R_TERZA = 10, M_LINEA = 1;
  let V122 = true, V108 = true, D_MIN = 0.5, T_ALLONTANA = 4, T_STACCO = 10, ANG_STACCO = 30;
  /* 1.3.87 (voce 123, sperimentale/voce-123/LEGGIMI.md): nei mucchi di 3-4 barche la spinta che separa una coppia puo' spingerne un'altra dentro
     la terza. Il giro sulle coppie si ripete finche' non spinge piu' nessuno, al massimo GIRI_SPINTA volte (ipotesi nostra); un tocco
     trovato nel giro dopo e' un contatto nuovo come lo sarebbe stato al passo dopo. Con un solo contatto il secondo giro non sposta niente. */
  const GIRI_SPINTA = 6;
  /* 1.3.97 (voce 140 A; Ale, 4 dic: «la giuria esamina almeno 2 s, poi il verdetto col perché»): i contatti col giocatore si decidono e si penalizzano subito
     (la colpa e' gia' quella della prova dello spazio: invarianti, giri e classifica non cambiano), ma il verdetto (messaggio, riga della regola, motivo nel
     riquadro) compare dopo T_GIURIA s; fino ad allora il riquadro dice che la giuria esamina. All'arrivo del giocatore si chiudono tutti. V140E false: come prima */
  let V140E = true; const T_GIURIA = 2.5;
  function esamiOra(tutti){ if (!R.esami || !R.esami.length) return; const ora = R.esami.filter(e => tutti || R.t >= e.t); R.esami = R.esami.filter(e => !ora.includes(e)); for (const e of ora) e.f(); }
  function contacts(){
    esamiOra(false);
    for (let g = 0; g < GIRI_SPINTA; g++){ if (!contattiGiro(g)) break; if (TOAST_LOG) R.giriSpinta = Math.max(R.giriSpinta || 0, g + 1); } /* R.giriSpinta: per le misure, solo #collaudo */
  }
  /* 1.3.98 (Ale, 4 dic: «rimetterei i suoni a tutti gli scontri», ora che il verdetto arriva dopo): un suono a ogni tocco fra due scafi, anche dentro
     lo stesso contatto. Tocco nuovo = scafi che si toccano dopo almeno T_SEP_SUONO s senza toccarsi (ipotesi nostra: sotto, lo strisciare di due scafi
     spinti fuori a ogni passo farebbe un suono a ogni fotogramma). Solo un contatore (R.nTocchi) che legge suoni.js: la simulazione non cambia */
  const T_SEP_SUONO = 0.5;
  function toccoSuono(key){ const T = R.toccoT || (R.toccoT = {}); if (!(R.t - (T[key] ?? -1e9) <= T_SEP_SUONO)) R.nTocchi = (R.nTocchi || 0) + 1; T[key] = R.t; R.toccoUlt = key; } /* 1.4.35 (voce 181): l'ultima coppia, per il lato del suono */
  function contInfo(key){ const I = R.contInfo || (R.contInfo = {}); return I[key] || (I[key] = { t: R.t, sep: 0 }); } /* voce 122: quando e' nato il contatto e quanto si sono staccati */
  function nuovoIncidente(key, A, B, d){ /* voce 122: il tocco di adesso e' un incidente nuovo? Allora il contatto vecchio si chiude e il giro lo conta come nuovo */
    if (!V122 || !R.contacts[key] || d > LB + 0.2) return false; const ci = contInfo(key);
    if (ci.sep < D_MIN || R.t - ci.t < T_ALLONTANA || !hullOverlap(A.S, B.S)) return false;
    delete R.contacts[key]; return true;
  }
  function contattiGiro(g){
    const bs = R.boats; let spinte = 0;
    for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++){
      const A = bs[i], B = bs[j], key = i + "-" + j;
      if (A.fin !== null || B.fin !== null || A.dnf || B.dnf || A.S.capsized || B.S.capsized) continue;
      const d = Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y);
      nuovoIncidente(key, A, B, d); /* 1.3.88 (voce 122): un tocco evitabile chiude il contatto vecchio e qui sotto ne nasce uno nuovo */
      if (R.contacts[key]){
        if (d > 8) delete R.contacts[key];
        else {
          if (d <= LB + 0.2){ // 1.0.41: gli scafi non si compenetrano; finché si toccano si spingono fuori ad ogni passo (la penalità resta una sola)
            const m = hullOverlap(A.S, B.S); if (m){ spinte++; toccoSuono(key); const p = m.pen / 2 + 0.02; A.S.x += m.nx * p; A.S.y += m.ny * p; B.S.x -= m.nx * p; B.S.y -= m.ny * p; if (TOAST_LOG && R.tocchi) R.tocchi.push([R.t, i, j]); } }
          /* 1.3.85 (voce 106): scafi separati di D_STACCO m: il contatto e' finito, il tocco dopo e' un contatto nuovo anche se le barche sono rimaste vicine */
          if (V106 && d <= 8){ const gap = -polySep(hullWorld(A.S), hullWorld(B.S), A.S.x, A.S.y, B.S.x, B.S.y).pen;
            if (gap >= D_STACCO) delete R.contacts[key];
            else if (V122){ const ci = contInfo(key); if (gap > ci.sep) ci.sep = gap; } } /* 1.3.88 (voce 122): il distacco piu' grande dal contatto */
        }
        continue; } // stesso contatto finché non si separano
      if (d > LB + 0.2) continue; const mtv = hullOverlap(A.S, B.S); if (!mtv) continue; toccoSuono(key); // scafo contro scafo (1.0.39); LB + 0,2 m (4,4 con la Deriva) = due mezze lunghezze, oltre non si toccano
      R.contacts[key] = simTime; (R.contInfo || (R.contInfo = {}))[key] = { t: R.t, sep: 0 }; if (TOAST_LOG && R.tocchi) R.tocchi.push([R.t, i, j]); if (TOAST_LOG) (R.contGiro = R.contGiro || {})[key] = g; /* voce 123: in quale giro di spinta e' nato (0 = dal moto, piu' di 0 = dalla spinta di un'altra coppia), solo #collaudo */ /* R.tocchi: per il banco (voce 106, solo #collaudo) */
      if (TOAST_LOG) (R.contLog = R.contLog || []).push({ t: R.t, i, j, vir: [A, B].map(x => x.virT === undefined ? 1e9 : R.t - x.virT), go: [A, B].map(x => x.tGo === undefined ? 1e9 : R.t - x.tGo), s114: [A, B].map(x => x.me ? null : x.st114 || null), c114: [A, B].map((x, k) => x.cedeA ? (x.cedeA === (k ? A : B) ? 2 : 1) : 0) }); // 1.3.11: per le misure (solo #collaudo)
      // mure di ciascuna col vento nel suo punto
      let cc = chiCede1516(A, B); { const c3 = esonero140c(A, B, cc); if (c3) cc = c3; } const guilty = cc.cede; errContatto(guilty); // 1.3.10: con le regole 15 e 16 nelle regate di Deriva; 1.4.0: o la terza barca che ha costretto (140 C)
      (R.contColpa = R.contColpa || {})[key] = { g: guilty, r: cc.regola, e140c: !!cc.e140c }; /* 1.3.46 (voce 55): chi ha la colpa del contatto, per il registratore */
      if (R.contLog){ const z = R18; R18 = false; let c0 = chiCede1516(A, B); { const n = R.n140c, c3 = esonero140c(A, B, c0); R.n140c = n; if (c3) c0 = c3; } R18 = z; /* 1.3.49: per collaudo_regola18 (solo #collaudo): colpa con e senza la regola 18, distanza dalla boa; 1.4.4 (oss. 163): anche la 140 C, come la colpa vera */
        Object.assign(R.contLog[R.contLog.length - 1], { g: R.boats.indexOf(guilty), r: cc.regola, g0: R.boats.indexOf(c0.cede), r0: c0.regola, dm: Math.min(...[A, B].map(x => { const mk = boaDi(x); return mk ? Math.hypot(x.S.x - mk.x, x.S.y - mk.y) : 1e9; })) }); }
      const why = motivoContatto(cc, guilty);
      const prot = !!R.prot && (A.me || B.me); if (prot) R.contColpa[key].prot = true; /* 1.4.89 (voce 223): la penalita' aspetta la protesta */
      if (prot); else if (R.punti) guilty.pp = (guilty.pp || 0) + 1; else if (R.giri){ if (guilty.me) giriDebito(); else guilty.gDebt = (guilty.gDebt || 0) + 2; } else guilty.pen += 15; // torneo: penalità sul punteggio (F15 44.3), non sul tempo; regata dei giri (1.0.61): il giocatore deve due giri
      const esame = V140E && (A.me || B.me); /* 1.3.97 (voce 140 A): col giocatore il verdetto si mostra dopo T_GIURIA s; la penalita' conta subito */
      for (const o of [A, B]){ o.S.u *= 0.6; }
      const dx = mtv.nx, dy = mtv.ny, push = mtv.pen / 2 + 0.15; // si separano di 0,3 m fra gli scafi
      A.S.x += dx * push; A.S.y += dy * push; B.S.x -= dx * push; B.S.y -= dy * push; spinte++;
      // 1.0.49 (docs/PROPOSTA-AVVERSARI-1B.md, punto C): ogni penalità col motivo, per l'elenco a fine regata, e un messaggio quando si toccano due avversari
      const altra = cc.e140c ? cc.e140c.k : guilty === A ? B : A; /* 140 C: la terza barca si stacca da quella che ha costretto */
      if (V108 && !guilty.me) guilty.stacca = { o: altra, fino: R.t + T_STACCO, h: null }; /* 1.3.88 (voce 108): il rivale in colpa si allontana (staccaAvv) */
      if (prot){ regAdd("contacts"); rivMark("Contatto a " + rivTempo(R.t) + " fra " + (A.me ? "te" : laN(A)) + " e " + (B.me ? "te" : laN(B)) + ".", true); protContatto(A, B, cc, guilty, why); continue; }
      R.penList.push((guilty.me ? "Tu" : laN(guilty, true)) + (cc.e140c ? ", contatto fra " + (A.me ? "te" : laN(A)) + " e " + (B.me ? "te" : laN(B)) : ", contatto con " + (altra.me ? "te" : laN(altra))) + ": " + why + ".");
      rivMark("Contatto a " + rivTempo(R.t) + ". " + R.penList[R.penList.length - 1], true);
      if (!A.me && !B.me && !guilty.me) toast("Contatto fra " + A.name + " e " + B.name + ": penalità " + (FLEET_LOOK.some(l => l.name === guilty.name) ? "alla " : "a ") + guilty.name); // 1.2.38: «alla Pietro Gallo» dalla 1.2.33
      if (!A.me && !B.me && guilty.me){ regAdd("contactsPen"); R.rqMotivo = "contatto fra " + laN(A) + " e " + laN(B); /* 140 C: il giocatore e' la terza barca che ha costretto */
        const pz = R.punti ? "+" + penPt() : R.giri ? "due giri" : "+15 s"; toast("Contatto fra " + A.name + " e " + B.name + ": penalità a te, " + pz);
        R.lastRule = "Contatto fra " + A.name + " e " + B.name + ": tu " + why + (R.punti ? ". Penalità di " + penPt() + " sul punteggio della regata." : R.giri ? ". Penalità: due giri nello stesso verso." : ". Penalità di 15 secondi."); contattoCorto(guilty, "Contatto fra altre due"); }
      if (A.me || B.me){
        regAdd("contacts"); if (guilty.me) regAdd("contactsPen");
        const other = A.me ? B : A;
        other.toccate = (other.toccate || "") + (guilty.me ? "t" : "s"); // 1.2.30: t = colpa tua, s = colpa sua (del rivale)
        const verdetto = () => {
          if (guilty.me) R.rqMotivo = "contatto con " + laN(other); // 1.2.35: con i nomi diceva «con la Lucia Pavan»
          const pz = R.punti ? "+" + penPt() : R.giri ? "due giri" : "+15 s";
          toast(esame ? "Verdetto: " + (guilty.me ? "penalità a te, " + pz : "penalità a " + guilty.name) : guilty.me ? "Contatto! Penalità " + pz : "Contatto: penalità a " + guilty.name); /* 1.4.0: other.name era il colpevole solo con due barche */
          R.lastRule = (guilty.me ? "Contatto con " + other.name + ": tu " : "Contatto: " + guilty.name + " ") + why + (R.punti ? ". Penalità di " + penPt() + " sul punteggio della regata." : R.giri && guilty.me ? ". Penalità: due giri nello stesso verso, ciascuno con una virata e una strambata." : R.giri ? ". Penalità alla " + guilty.name + ": due giri." : ". Penalità di 15 secondi."); contattoCorto(guilty); };
        if (esame){ toast("Contatto con " + other.name + ": la giuria esamina…"); R.lastRule = "Contatto con " + other.name + ": la giuria rivede gli ultimi secondi."; corta("Contatto: la giuria esamina"); R.esameFino = R.t + T_GIURIA; (R.esami = R.esami || []).push({ t: R.t + T_GIURIA, f: verdetto }); }
        else verdetto();
      }
    }
    return spinte;
  }

  // ---- invarianti (1.3.86, voce 116, docs/PROPOSTA-VOCE-116.md): regole che valgono sempre, controllate a ogni passo, solo con #collaudo ----
  /* Leggono e basta: non cambiano lo stato e non pescano numeri a caso, quindi le regate col seme restano identiche. R.inv: le regole rotte
     { t, regola, barca, valore }, al massimo INV_MAX righe per regata; R.invConti: quante volte e' stata controllata ogni regola (I1v: le coppie
     a meno di 4,4 m, le sole in cui gli scafi possono toccarsi). I2 legge le tre penalita' di contacts() (punti, giri, secondi): se la giuria
     ne aggiunge una, va aggiornata qui. Si guardano solo le barche in gara (non arrivate, non ritirate, non scuffiate), come in contacts(). */
  const INV_PEN = 0.05, INV_VMAX = 8, INV_MAX = 50, INV_REGOLE = [10, 11, 12, 13, 15, 16, 18, 21.1, 21.2]; /* ipotesi nostre: 5 cm, 8 m/s (circa 15,5 nodi) */
  const invInGara = b => b.fin === null && !b.dnf && !b.S.capsized;
  function invRotta(regola, b, valore){ const L = R.inv || (R.inv = []); if (L.length < INV_MAX) L.push({ t: +R.t.toFixed(3), regola, barca: b ? b.name : null, valore }); }
  function invConta(regola){ const c = R.invConti || (R.invConti = { I1: 0, I1v: 0, I2: 0, I3: 0, I4: 0, I5: 0, I6: 0 }); c[regola]++; }
  function invPenalita(b){ return (b.pp || 0) + (b.gDebt || 0) / 2 + (b.pen || 0) / 15 + (b.me && R.giri ? (R.need || 0) / 2 : 0); } /* in «contatti»: 1 punto, 2 giri o 15 s */
  function invPrima(){ return { k: Object.assign({}, R.contacts || {}), p: R.boats.map(invPenalita) }; } /* 1.3.88: anche il valore, un contatto puo' rinascere sulla stessa coppia (voce 122) */
  function invContatti(pr){ /* I2: dopo contacts(), ogni contatto nuovo ha un solo colpevole, della coppia, con una regola dell'elenco, e la sua penalita' cresce di uno */
    const atteso = R.boats.map(() => 0);
    for (const key of Object.keys(R.contacts || {})){
      if (key in pr.k && pr.k[key] === R.contacts[key]) continue;
      invConta("I2"); const [i, j] = key.split("-").map(Number), c = R.contColpa && R.contColpa[key];
      if (c && c.prot) continue; /* 1.4.89 (voce 223): la penalita' la decide la protesta, non il contatto */
      if (!c || (c.g !== R.boats[i] && c.g !== R.boats[j] && !c.e140c)){ invRotta("I2", R.boats[i], "colpevole fuori dalla coppia " + key); continue; } /* 1.4.0 (voce 140 C): fuori dalla coppia solo la terza barca che ha costretto */
      if (!INV_REGOLE.includes(c.r)) invRotta("I2", c.g, "regola " + c.r);
      atteso[R.boats.indexOf(c.g)]++;
    }
    R.boats.forEach((b, i) => { const d = invPenalita(b) - pr.p[i]; if (Math.abs(d - atteso[i]) > 1e-9) invRotta("I2", b, "penalita' +" + d + ", attesa +" + atteso[i]); });
  }
  function invarianti(prevT){
    invConta("I5"); if (!(R.t > prevT)) invRotta("I5", null, prevT + " -> " + R.t);
    const bs = R.boats, nm = R.marks.length, prec = R.invPrec || (R.invPrec = bs.map(b => ({ leg: b.leg, fin: b.fin })));
    bs.forEach((b, i) => {
      const S = b.S, p = prec[i];
      invConta("I4"); /* I4 anche per chi e' arrivato: lato e arrivo non devono cambiare piu' */
      if (b.leg < p.leg || b.leg > p.leg + 1 || b.leg > nm + 1) invRotta("I4", b, "lato " + p.leg + " -> " + b.leg + " (boe " + nm + ")");
      if (p.fin !== null && b.fin !== p.fin) invRotta("I4", b, "arrivo " + p.fin + " -> " + b.fin);
      p.leg = b.leg; p.fin = b.fin;
      invConta("I6"); for (const k of ["pen", "pp", "gDebt"]) if ((b[k] || 0) < 0) invRotta("I6", b, k + " = " + b[k]);
      if (!invInGara(b)) return;
      invConta("I3");
      for (const k of ["x", "y", "h", "u"]) if (!Number.isFinite(S[k])) invRotta("I3", b, k + " = " + S[k]);
      for (const k of ["vl", "heel"]) if (S[k] !== undefined && !Number.isFinite(S[k])) invRotta("I3", b, k + " = " + S[k]);
      const v = Math.hypot(S.u, S.vl || 0); if (v > INV_VMAX) invRotta("I3", b, "velocita' " + v.toFixed(2) + " m/s");
    });
    if ((R.need || 0) < 0 || (R.done || 0) < 0) invRotta("I6", bs[0], "giri dovuti " + R.need + ", fatti " + R.done);
    for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++){ /* I1: dopo la spinta di contacts() gli scafi non restano uno dentro l'altro */
      const A = bs[i], B = bs[j]; if (!invInGara(A) || !invInGara(B)) continue;
      invConta("I1"); if (Math.hypot(A.S.x - B.S.x, A.S.y - B.S.y) > LB + 0.2) continue;
      invConta("I1v"); const m = hullOverlap(A.S, B.S); if (m && m.pen > INV_PEN) invRotta("I1", A, "dentro " + B.name + " di " + m.pen.toFixed(3) + " m");
    }
  }

  // ---- bandiere della partenza (livello 2a, 1.0.65, docs/PROPOSTA-SEGNALI-PARTENZA.md, fetta 3; F15 26 e 29.1) ----
  // Solo nelle regate con R.segnali. Sequenza del regolamento con 5 minuti (classe a -300, P a -240, P giù a -60, classe giù al via); con 3 minuti la sequenza breve
  // (classe a -180, P a -120); con 1 minuto solo la classe (ipotesi nostre per 3 e 1). Dopo il via la linea è d'arrivo (blu). La X (richiamo individuale) sale allo sparo se una barca
  // è oltre la linea e resta finché quelle barche non sono tornate, al massimo X_MAX s.
  const X_MAX = 240; // s dallo sparo (F15 29.1)
  function bandiereAl(t, cd){ // classe, P e blu a un dato istante di regata (la X dipende dalle barche: bandiereR)
    const b = { classe: false, P: false, X: false, blu: false };
    if (t >= 0) b.blu = true;
    else { b.classe = t >= -cd; b.P = cd >= 180 && t >= -(cd - 60) && t < -60; }
    return b;
  }
  function bandiereR(){
    const b = bandiereAl(R.t, R.cd);
    b.X = R.t >= 0 && R.t < X_MAX && !!R.xSet && R.xSet.some(o => o.ocs && o.fin === null && !o.dnf);
    return b;
  }
  const BANDIERA_BLU = "#1F4FA3";
  function drawBandiera(tipo, cx, cy, w, h){ // 1.0.70: una bandiera (classe, P, X o blu) centrata in (cx, cy); la usano la barca giuria e il riquadro; spessore e colore del bordo li sceglie chi chiama
    ctx.fillStyle = tipo === "P" || tipo === "blu" ? BANDIERA_BLU : "#FFFFFF"; ctx.fillRect(cx - w / 2, cy - h / 2, w, h); ctx.strokeRect(cx - w / 2, cy - h / 2, w, h);
    ctx.fillStyle = BANDIERA_BLU;
    if (tipo === "classe"){ ctx.beginPath(); ctx.moveTo(cx, cy - h * 0.35); ctx.lineTo(cx + w * 0.25, cy + h * 0.35); ctx.lineTo(cx - w * 0.25, cy + h * 0.35); ctx.closePath(); ctx.fill(); }
    else if (tipo === "P"){ ctx.fillStyle = "#FFFFFF"; ctx.fillRect(cx - w * 0.25, cy - h * 0.25, w * 0.5, h * 0.5); }
    else if (tipo === "X"){ ctx.fillRect(cx - w * 0.07, cy - h / 2, w * 0.14, h); ctx.fillRect(cx - w / 2, cy - h * 0.09, w, h * 0.18); }
  }
  function drawBandiere(ppm){ // dentro il translate e il rotate della barca giuria; ogni bandiera nel suo posto (due file da due), con misura minima in pixel
    const f = bandiereR(), k = Math.min(1.1, Math.max(1, 12 / (1.5 * ppm))), w = 1.5 * k, h = 1.0 * k, yA = -0.7, yB = 0.6;
    ctx.lineWidth = 0.07; ctx.strokeStyle = "#33414A";
    if (f.classe) drawBandiera("classe", -0.8, yA, w, h);
    if (f.P) drawBandiera("P", 0.8, yA, w, h);
    if (f.X) drawBandiera("X", -0.8, yB, w, h);
    if (f.blu) drawBandiera("blu", 0.8, yB, w, h);
  }
  const bandiereTesto = f => ["classe", "P", "X", "blu"].filter(k => f[k]).join("+") || "nessuna";

  // ---- riquadro delle bandiere e delle penalità (livello 2a, 1.0.70, docs/PROPOSTA-RIQUADRO-BANDIERE.md) ----
  // Solo nelle regate con R.segnali. Due pezzi in alto ai lati del mare, dove prima c'erano la spia della registrazione (a sinistra) e il vento con la bussola (a destra); orologio e messaggio stanno al centro:
  // a sinistra le bandiere esposte in grande con una riga che dice cosa significano; a destra la X, le penalità e l'avviso «sei oltre la linea» (questo solo con i Suggerimenti
  // accesi; il test è quello che decide la X allo sparo: centro della barca oltre la linea). Le bandiere si vedono per RQ_PERM s dopo ogni cambio (la X finché c'è); a destra solo se c'è qualcosa da dire.
  const RQ_PERM = 10, RQ_SCONTATA = 6, RQ_LAMPO = 1.5, RQ_X = 16, RQ_BW = 44, RQ_BH = 30; // secondi e pixel: ipotesi nostre
  const RQ_NOMI = { classe: "Classe", P: "P", X: "X", blu: "Blu" }, rqMis = new Map();
  // 1.2.16 (docs/PROPOSTA-OROLOGIO-GIRI.md, Ale 8 novembre): con un debito di giri, un anello rosso che si riempie di verde mentre si fa il giro (nel verso del giro,
  // dall'alto), con al centro i giri fatti su quelli della penalità aperta («0/2», «1/2»). Misure in pixel: ipotesi nostre
  const RQ_OROLOGIO = "@orologio", RQ_OR_D = 64, RQ_OR_S = 10, RQ_OR_ROSSO = "#D9443C", RQ_OR_VERDE = "#7FD6A8";
  function rqOrologio(){ // { frazione del giro in corso 0-1, verso +1 orario / -1 antiorario / 0, testo «fatti/totale» }
    const g = R.giro, fatti = R.done - R.base, tot = R.need - R.base;
    return { frac: g && g.v ? Math.max(0, Math.min(1, g.cum / GIRO_GRADI)) : 0, verso: g && g.v ? g.v : 0, testo: fatti + "/" + tot };
  }
  const RQ_YS = 10, RQ_YD = 10; // altezza dei due pezzi (la bussola e il vento stanno in basso a destra)
  function rqAggiorna(){ // a ogni passo: quando cambia l'insieme delle bandiere, e quando un debito di giri si chiude
    const k = bandiereTesto(bandiereR()); if (k !== R.rqKey){ R.rqKey = k; R.rqT = R.t; }
    const deb = R.need > R.done; if (R.rqDeb && !deb) R.rqScont = R.t; R.rqDeb = deb;
  }
  function rqDati(){ // { flag, senso (riga di significato o null), righe: [[testo, colore, peso, px]], lampo }; flag vuoto = niente pezzo di sinistra, righe vuote = niente pezzo di destra; null se non si vede nulla
    const me = R.boats[0], f = R.segnali ? bandiereR() : {}, flag = ["classe", "P", "X", "blu"].filter(k => f[k]), righe = []; /* senza R.segnali (torneo coi giri) solo la parte delle penalità */
    const recente = R.rqT != null && R.t - R.rqT < RQ_PERM, deb = R.need > R.done, scont = R.rqScont != null && R.t - R.rqScont < RQ_SCONTATA;
    const oltre = R.segnali && opt.hint && R.t < 0 && me.fin === null && toWF(me.S.x, me.S.y)[1] <= 0;
    if (R.prot) righe.push(...protRighe()); /* 1.4.89 (voce 223) */
    if (f.X) righe.push([me.ocs ? "X: torna dietro la linea" : "X: richiamo per altre barche", "#FFD447", 700, 14]);
    if (deb && R.esameFino > R.t) righe.push(["La giuria esamina il contatto…", "#FFFFFF", 700, 14]); /* 1.3.97 (voce 140 A) */
    else if (deb){
      const m = R.need - R.done;
      const fatti = R.done - R.base;   // 1.0.74: solo i giri della penalità aperta (prima anche quelli delle penalità già scontate, osservazione 72)
      righe.push(["Penalità: " + m + (m === 1 ? " giro" : " giri") + " da fare" + (fatti ? " · fatti " + fatti : ""), "#FFFFFF", 700, 14]);
      if (R.rqMotivo) righe.push(["Per: " + R.rqMotivo, "rgba(255,255,255,.75)", 600, 12]);
      righe.push([RQ_OROLOGIO, "", 0, 0]); // 1.2.16 (docs/PROPOSTA-OROLOGIO-GIRI.md, Ale): l'orologio del giro, disegnato da drawRiquadro con rqOrologio()
      if (me.sconta) righe.push(["Stai scontando: lascia strada", "rgba(255,255,255,.75)", 600, 12]);
    } else if (scont) righe.push(["Penalità scontata", "#7FD6A8", 700, 14]);
    if (oltre) righe.push(["Oltre la linea: torna dietro", "#FFD447", 700, 14]);
    const vediF = flag.length && (recente || f.X);
    if (!vediF && !righe.length) return null;
    const senso = vediF ? (f.blu ? "Partito: la linea ora è d'arrivo" : f.P ? "Preparatorio: bandiera P alzata" : R.t >= -60 ? (R.cd >= 180 ? "Un minuto: la P è ammainata" : "Un minuto: resta la bandiera di classe") : "Avviso: bandiera di classe alzata") : null;
    return { flag: vediF ? flag : [], senso, righe, lampo: R.rqT != null && R.t - R.rqT < RQ_LAMPO, orologio: deb ? rqOrologio() : null };
  }
  function rqLarg(t, px, peso){ // la larghezza di un testo si misura una volta sola (e di nuovo quando i caratteri sono pronti)
    const k = (fontsOk ? "1" : "0") + peso + "|" + px + "|" + t; let w = rqMis.get(k);
    if (w === undefined){ ctx.font = font(peso, px); w = ctx.measureText(t).width; rqMis.set(k, w); }
    return w;
  }
  function rqSfondo(x, y, w, h, lampo){
    ctx.fillStyle = "rgba(10,24,36,.78)"; ctx.fillRect(x, y, w, h);
    ctx.lineWidth = lampo ? 3 : 1; ctx.strokeStyle = lampo ? "#FFD447" : "rgba(255,255,255,.4)"; ctx.strokeRect(x, y, w, h);
  }
  function rqDisegnaOrologio(o, cx, cy){
    const r = (RQ_OR_D - RQ_OR_S) / 2, a0 = -Math.PI / 2; R.rqOr = [cx, cy, r]; // centro e raggio, per il collaudo che legge i pixel
    ctx.save(); ctx.lineWidth = RQ_OR_S; ctx.lineCap = "butt";
    ctx.strokeStyle = RQ_OR_ROSSO; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 2 * Math.PI); ctx.stroke();
    if (o.frac > 0){ ctx.strokeStyle = RQ_OR_VERDE; ctx.beginPath(); ctx.arc(cx, cy, r, a0, a0 + o.verso * o.frac * 2 * Math.PI, o.verso < 0); ctx.stroke(); }
    ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.font = font(700, 18); ctx.fillStyle = "#FFFFFF"; ctx.fillText(o.testo, cx, cy + 1);
    ctx.restore();
  }
  function drawRiquadro(){
    R.rqRect = null; R.rqRect2 = null; R.rqOr = null; if (!R.segnali && !R.giri) return; /* 1.3.23 (voce 61): nel torneo coi giri le bandiere non ci sono, ma le penalità e l'orologio sì */
    const d = rqDati(); if (!d) return;
    const gap = 10, pad = 10; ctx.save(); ctx.textBaseline = "middle"; ctx.textAlign = "left";
    const nf = d.flag.length;
    if (nf){ // sinistra: le bandiere con il nome sotto e la riga di significato
      const fw = nf * RQ_BW + (nf - 1) * gap, w = Math.max(fw, rqLarg(d.senso, 13, 600)) + 2 * pad, h = 2 * pad + RQ_BH + 18 + 21;
      const y0 = RQ_YS; rqSfondo(RQ_X, y0, w, h, d.lampo);
      ctx.lineWidth = 1; ctx.strokeStyle = "#33414A";
      d.flag.forEach((k, i) => drawBandiera(k, RQ_X + pad + i * (RQ_BW + gap) + RQ_BW / 2, y0 + pad + RQ_BH / 2, RQ_BW, RQ_BH));
      ctx.font = font(600, 12); ctx.fillStyle = "rgba(255,255,255,.85)"; ctx.textAlign = "center";
      d.flag.forEach((k, i) => ctx.fillText(RQ_NOMI[k], RQ_X + pad + i * (RQ_BW + gap) + RQ_BW / 2, y0 + pad + RQ_BH + 9));
      ctx.textAlign = "left"; ctx.font = font(600, 13); ctx.fillStyle = "rgba(255,255,255,.9)"; ctx.fillText(d.senso, RQ_X + pad, y0 + pad + RQ_BH + 18 + 10);
      R.rqRect = [RQ_X, y0, w, h];
    }
    if (d.righe.length){ // destra: X, penalità, avviso
      const hOr = RQ_OR_D + 12; // altezza dell'orologio, con un po' d'aria sopra e sotto
      let w = 0, h = 2 * pad; for (const [t, , peso, px] of d.righe){ if (t === RQ_OROLOGIO){ w = Math.max(w, RQ_OR_D); h += hOr; } else { w = Math.max(w, rqLarg(t, px, peso)); h += px + 8; } }
      w += 2 * pad; const x = W - 16 - w, y0 = RQ_YD; rqSfondo(x, y0, w, h, false);
      let y = y0 + pad; for (const [t, col, peso, px] of d.righe){
        if (t === RQ_OROLOGIO){ if (d.orologio) rqDisegnaOrologio(d.orologio, x + w / 2, y + hOr / 2); y += hOr; continue; }
        ctx.font = font(peso, px); ctx.fillStyle = col; ctx.fillText(t, x + pad, y + (px + 8) / 2); y += px + 8; }
      R.rqRect2 = [x, y0, w, h];
    }
    ctx.restore();
  }

  // ---- svolgimento: updateRace, arrivo del giocatore e record ----
  function updateRace(dt){
    if (!R) return;
    const prevT = R.t; R.t += dt;
    if (R.segnali || R.giri) rqAggiorna();
    crAggiorna(dt); /* 1.3.28: il Coach in regata (js/rotta.js), solo se acceso e nelle regate di Deriva */
    // segnali di partenza (versione accorciata a un minuto)
    const sig = (at, text) => { if (prevT < at && R.t >= at && !R.signals.has(at)){ R.signals.add(at); toast(text); } };
    if (R.segnali){ // 1.0.65: i messaggi seguono le bandiere (le soglie con <=, perché il primo passo parte esattamente dal tempo dell'avviso)
      const sigB = (at, text) => { if (prevT <= at && R.t >= at && !R.signals.has(at)){ R.signals.add(at); toast(text); } };
      if (!R.cd); // 1.2.1: esercizio che parte a regata già cominciata (def.boa): nessun segnale
      else if (R.cd >= 180){
        sigB(-R.cd, "Avviso: alzata la bandiera di classe, partenza tra " + Math.round(R.cd / 60) + " minuti");
        sigB(-(R.cd - 60), "Preparatorio: alzata la bandiera P");
        sigB(-60, "Un minuto: ammainata la P");
      } else sigB(-R.cd, "Un minuto: resta la bandiera di classe, partenza tra un minuto");
    } else {
    sig(-R.cd, "Segnale di avviso: partenza tra " + Math.round(R.cd / 60) + (R.cd >= 120 ? " minuti" : " minuto"));
    if (R.cd > 60) sig(-60, "Un minuto");
    }
    sig(-30, "30 secondi");
    sig(-10, "10 secondi");
    if (prevT < 0 && R.t >= 0){
      R.phase = "race";
      for (const b of R.boats){ const wy = toWF(b.S.x, b.S.y)[1]; if (wy <= 0){ b.ocs = true; if (!b.me) errDi(b).ocs++; } } /* 1.4.1: contatore delle partenze anticipate */
      if (R.boats[0].ocs) regAdd("ocs");
      if (R.segnali) R.xSet = R.boats.filter(b => b.ocs); // richiamo individuale: la X sale per queste barche
      // 0.21.5: richiamo individuale anche per gli avversari (regola 29.1 del regolamento di regata: chi è oltre la linea allo sparo
      // deve tornare dietro e ripartire, e il ritorno è la penalità). Prima il messaggio parlava solo del giocatore
      const ant = R.boats.filter(b => !b.me && b.ocs).map(b => b.name), chi = ant.length > 1 ? ant.slice(0, -1).join(", ") + " e " + ant[ant.length - 1] : ant[0];
      if (R.boats[0].ocs) toast("Partenza anticipata! Torna dietro la linea" + (ant.length ? " (anche " + chi + ")" : ""), ant.length ? 4.5 : 2.6);
      else toast(ant.length ? "Partenza! Richiamo individuale: " + chi + (ant.length > 1 ? " devono" : " deve") + " tornare dietro la linea" : "Partenza!", ant.length ? 4.5 : 2.6);
    }
    for (const b of R.boats){ if (!b.me) stepAI(b, dt); raceLegs(b); }
    rotCapture(dt);
    aggiornaVirate(); aggiornaPrecedenze(); aggiornaZona18(); errZigzag(); if (TOAST_LOG) zzRotta(); /* 1.3.10; 1.3.49 la regola 18; 1.4.1 i contatori degli zig-zag; 1.4.9 lo zig-zag di rotta (voce 114) */
    const invP = TOAST_LOG ? invPrima() : null; /* 1.3.86 (voce 116): invarianti, solo con #collaudo */
    contacts();
    if (invP) invContatti(invP);
    giuriaOstacolo(); /* 1.3.76 */
    if (R.giri){ boeToccate(); giriPenalita(); }
    semaforo();
    if (R.t >= 0 && Math.floor(R.t * 2) !== Math.floor(prevT * 2)) for (const b of R.boats){ // strada fatta ogni 0,5 s, per i distacchi
      const p = b.fin === null ? strada(b) : null; if (p !== null) (b.hist = b.hist || []).push([R.t, p]); }
    recSample(R.t, dt);
    const me = R.boats[0];
    if (R.prot) protAggiorna();
    if (R.tor) torFinestra();
    if (R.prot && (me.fin !== null || me.dnf)) protArrivo(); /* prima del risultato: la squalifica della giuria */
    rivCapture(R.t, dt); /* 1.4.24: dopo la finestra d'arrivo; prima, a chi restava fuori dalla finestra mancava il momento decisivo */
    if (R.tor && (me.fin !== null || me.dnf) && R.phase !== "done" && !protAspetta()){ R.phase = "done"; R.doneAt = R.t; R.all ? (stagTp(tor.tp) ? stagArrivo() : tor.tp ? tpArrivo() : allArrivo()) : torArrivo(); }
    if (me.fin !== null && R.phase !== "done" && !protAspetta()) salvaArrivo(me);
    if (R.es) esControlla(me);
    if (R.pend && (R.boats.every(b => b.fin !== null) || R.t >= me.fin)) salvaPiazzamento(me);
    if (TOAST_LOG) invarianti(prevT); /* 1.3.86 (voce 116) */
    avanti218(dt); /* voce 218 (js/fantasmi.js) */
  }
  function salvaArrivo(me){ // il giocatore ha tagliato l'arrivo: record, regata fatta, risultato a schermo
    R.phase = "done"; R.doneAt = R.t;
    if (R.es) return; // esercizio: niente si salva; se l'obiettivo non c'è, lo dice esControlla
    if (me.dsq){ // 1.2.16: squalificato per i giri non fatti: la regata è fatta, ma niente record, fantasma, «senza errori» né piazzamento
      progress.done["r" + raceIdx] = true; saveProgress();
      $("rDone").hidden = false; $("rDoneText").textContent = "Squalificato: non hai fatto i giri di penalità (regole 44.2 e 60.5). Il tempo non vale per il record.";
      return;
    }
    const key = "r" + raceIdx, bk = recK(key), prev = progress.best[bk], tot = Math.round(me.fin);
    if (!prev || tot < prev){ progress.best[bk] = tot; recSave(); }
    R.recNuovo = !!prev && tot < prev; /* 1.3.23: il Coach sorride col nuovo record (voce 57) */
    progress.done[key] = true; if (regTotal() === 0) progress.clean[bk] = true; saveProgress();
    raceResults(prev, tot);
    // 0.21: piazzamento per livello degli avversari (solo con avversari); «pulita» si legge adesso, all'arrivo
    if (opt.aiLevel !== "nessuno") R.pend = { key: bk + ":" + opt.aiLevel, pulita: regTotal() === 0 };
  }
  // il piazzamento si salva quando è definitivo: chi taglia la linea da qui in poi ha fin = R.t + pen >= il mio.
  // Se il giocatore lascia la regata prima (menu, nuova regata, ricomincia), il dato si perde.
  function salvaPiazzamento(me){
    const v = { pos: ranking().indexOf(me) + 1, n: R.boats.length, pulita: R.pend.pulita };
    const pts = r => 5 - r.pos + (r.pulita ? 1 : 0); // 4/3/2/1 più 1 senza errori; ponytail: vale per 4 barche, da rivedere se la flotta cambia
    progress.race = progress.race || {};
    const old = progress.race[R.pend.key];
    if (!old || pts(v) > pts(old)){ progress.race[R.pend.key] = v; saveProgress(); }
    R.pend = null;
  }
  // ---- esercizi delle lezioni (1.2.1, meccanismo B) ----
  // L'obiettivo si legge a ogni passo: raggiunto, dopo ES_RITORNO s si torna al passo della lezione, che risulta fatto; mancato, un messaggio e si ricomincia
  // (Ricomincia) o si torna alla lezione. L'arrivo senza obiettivo è un obiettivo mancato.
  const ES_RITORNO = 2; // s: il tempo per leggere «Obiettivo raggiunto» prima di tornare alla lezione; ipotesi nostra
  function esControlla(me){
    const es = R.es;
    if (es.esito === "ok"){ if (R.t - es.okT >= ES_RITORNO) tornaLezione(es, true); return; }
    if (es.esito) return;
    const f = es.def.fallito(R, me, es) || (me.fin !== null || me.dnf ? "Sei arrivato, ma l'obiettivo dell'esercizio non c'è." : "");
    if (f){ es.esito = "no"; toast(f + " Premi Ricomincia, oppure Torna alla lezione.", 6); return; }
    if (es.def.fatto(R, me, es)){ es.esito = "ok"; es.okT = R.t; toast((es.def.misura ? es.def.misura(es) + " " : "") + "Obiettivo raggiunto: si torna alla lezione.", ES_RITORNO + 1); } // 1.2.2: def.misura, il risultato (C1, C2)
  }
  function apriEsercizio(li, si){ const def = LESSONS[li].steps[si].esercizio; startRace(def.regata, undefined, { def, lezione: li, passo: si, esito: null }); }
  $("rLez").onclick = () => { if (R && R.es) tornaLezione(R.es, false); };

  // ---- distacchi e classifica ----
  // 1.0.33: distacchi in secondi (docs/archivio/PROPOSTA-DISTACCHI.md). Strada fatta in metri, nella direzione del vento medio (lo spostamento
  // di lato non conta, come nel tracciamento delle regate vere): di bolina i metri saliti dalla linea (al più R.up), in poppa R.up più
  // i metri scesi dalla boa; null prima della partenza (o richiamata). Prima della conferma era la distanza in linea d'aria da boa e
  // centro della linea: chi tagliava l'arrivo a 15 m dal centro sembrava indietro. Ogni barca se la ricorda ogni 0,5 s; il distacco è
  // da quanti secondi la barca davanti aveva la strada che ho fatto io: un tempo vero, senza le penalità.
  function strada(b){
    if (R.canc) return stradaLA2(b); /* voce 176 B */
    if (b.fin !== null) return (R.tri ? 3 : 2) * R.up + (R.dis ? DISIMP_M : 0);
    if (b.leg === 0 || b.ocs) return null;
    if (R.tri) return stradaTri(b);
    const wy = toWF(b.S.x, b.S.y)[1];
    if (R.dis) return b.leg === 1 ? Math.min(R.up, -wy) : b.leg === 2 ? R.up + clamp(-toWF(b.S.x, b.S.y)[0], 0, DISIMP_M) : DISIMP_M + 2 * R.up + Math.min(0, wy); /* voce 176 A: il lato al disimpegno conta i metri verso sinistra */
    return b.leg === 1 ? Math.min(R.up, -wy) : 2 * R.up + Math.min(0, wy);
  }
  // sul triangolo (1.0.55) la strada si misura lungo il lato, da 0 a L: la direzione del vento ne vedrebbe la metà sui lati al lasco (§8.7 punto 5).
  // L'ultimo lato no: la linea d'arrivo è orizzontale e il lato la taglia a 30°, quindi la proiezione sul lato arrivava a L fino a 8 s prima del traguardo
  // (D1 sul triangolo: 5 regate su 13 entro 3 s); lì conta la strada che manca alla linea in direzione del vento, portata a L (la linea vale esattamente L)
  function stradaTri(b){
    const [wx, wy] = toWF(b.S.x, b.S.y), L = R.up, c = 0.866, lato = [[0, 0, 0, -1], [0, -L, -c, 0.5]][b.leg - 1];
    if (b.leg === 3) return 2 * L + clamp(L + 2 * wy, 0, L);
    return (b.leg - 1) * L + clamp((wx - lato[0]) * lato[2] + (wy - lato[1]) * lato[3], 0, L);
  }
  /* voce 176 B: strada sul percorso LA2, lato per lato nella direzione del vento (o verso sinistra al disimpegno), come sul bastone */
  function stradaLA2(b){
    const U = R.up, D = DISIMP_M, B = U - CANC_G, T = [U, D, B, B, D, U], c = [0];
    for (const t of T) c.push(c[c.length - 1] + t);
    if (b.fin !== null) return c[6];
    if (b.leg === 0 || b.ocs) return null;
    const [wx, wy] = toWF(b.S.x, b.S.y), L = b.leg;
    const q = L === 1 ? Math.min(U, -wy) : L === 2 || L === 5 ? clamp(-wx, 0, D) : L === 3 ? clamp(wy + U, 0, B) : L === 4 ? clamp(-CANC_G - wy, 0, B) : clamp(wy + U, 0, U); /* lato 6: 13 dic (revisore), girando il disimpegno la strada non scende piu' */
    return c[L - 1] + q;
  }
  function quando(b, p){ // primo istante in cui la barca b ha avuto la strada p (interpolato), null se mai
    const h = b.hist || [];
    for (let i = 0; i < h.length; i++) if (h[i][1] >= p){
      if (!i) return h[0][0];
      const [t0, p0] = h[i - 1], [t1, p1] = h[i]; return t0 + (t1 - t0) * (p - p0) / (p1 - p0 || 1);
    }
    /* voce 176 B (13 dic): la memoria si aggiorna ogni 0,5 s; chi ha gia' la strada p ma non ancora nella memoria ci e' arrivato adesso.
       Prima restava null: con tre barche ferme alla stessa strada (al cancello) la classifica usciva in un ordine incoerente col distacco (2 casi su 928 496) */
    if (V183 && R.t >= 0 && b.fin === null){ const s = strada(b); if (s !== null && s >= p) return R.t; }
    return null;
  }
  function distacco(b){ // secondi della barca b da me: positivi se è davanti, negativi se è dietro; null se non si sa
    const me = R.boats[0];
    if (b.me || R.t < 0 || b.dnf || me.dnf) return null;
    if (me.fin !== null) return b.fin !== null ? me.fin - b.fin : null; // dopo il mio arrivo: i tempi d'arrivo, con le penalità
    const pm = strada(me), pb = strada(b);
    if (pm === null || pb === null) return null;
    if (V183 && pb === pm){ const tb = quando(b, pb), tm = quando(me, pm); return tb === null || tm === null ? null : tm - tb; } /* 1.4.33 (voce 183): a pari strada (all'altezza di una boa la strada si ferma) conta chi ci e' arrivato prima; prima il distacco cresceva di 1 s al secondo */
    const t = pb >= pm ? quando(b, pm) : quando(me, pb);
    return t === null ? null : (pb >= pm ? 1 : -1) * (R.t - t);
  }
  /* 1.4.33 (voce 183, Ale 12 dic: «confusione chi e' davanti e quanti secondi»): chi naviga e' in classifica secondo la strada fatta, la stessa del distacco;
     prima era la distanza in linea d'aria dal prossimo bersaglio e in bolina i due conti erano in disaccordo nel 7% delle letture (docs/PROPOSTA-VOCE-183.md).
     Senza strada (prima del via, partenza anticipata) resta la distanza. V183 false: come la 1.4.32 */
  let V183 = true;
  function ranking(){
    const score = b => { if (b.dsq) return -2e6; if (b.fin !== null) return 1e7 - b.fin; if (b.dnf) return -2e6; if (b.ocs) return -1e6;
      const s = V183 ? strada(b) : null; return s !== null ? 1e6 + s : b.leg * 1e4 - Math.hypot(b.S.x - targetOf(b).x, b.S.y - targetOf(b).y); };
    const pari = (a, b) => { if (!V183 || a.fin !== null || b.fin !== null) return 0; const s = strada(a); if (s === null || s !== strada(b)) return 0;
      const ta = quando(a, s), tb = quando(b, s); return ta === null || tb === null ? 0 : ta - tb; }; /* a pari strada, avanti chi ci e' arrivato prima (come il distacco) */
    return [...R.boats].sort((a, b) => score(b) - score(a) || pari(a, b));
  }
  function raceResults(prev, tot){
    const rank = ranking(), pos = rank.indexOf(R.boats[0]) + 1;
    $("rDone").hidden = false;
    $("rDoneText").textContent = pos + "° su " + rank.length + " in " + fmtTime(tot) +
      (R.boats[0].pen ? " (penalità comprese: " + R.boats[0].pen + " s)" : "") + arrivoDistacchi() + "." + (!prev ? "" : tot < prev ? " Nuovo record!" : " Record: " + fmtTime(prev) + ".") +
      (regTotal() === 0 ? (reg.contacts ? " " + regText() + ". ★ senza errori." : " Nessun errore: ★ senza errori.") : " " + regText() + ".");
  }
  function arrivoDistacchi(){ // 1.0.33: «, a 4 s dalla Rossa (prima)»; tempi d'arrivo con le penalità, come la classifica
    const me = R.boats[0], prima = R.boats.filter(b => !b.me && b.fin !== null && b.fin <= me.fin).sort((a, b) => a.fin - b.fin);
    if (!prima.length) return "";
    const dav = prima[prima.length - 1], s = b => Math.round(me.fin - b.fin) + " s dalla " + b.name;
    return ", a " + s(dav) + (prima.length === 1 ? " (prima)" : ", a " + s(prima[0]) + " (prima)");
  }
  function legName(b){
    if (b.dsq) return b.dsqProt ? "squalificata dalla giuria" : "squalificata: giri non fatti";
    if (b.fin !== null) return "arrivata · " + fmtTime(Math.round(b.fin));
    if (b.dnf) return b.me && b.ret ? "ritirata" : "non arrivata";
    if (b.S.capsized) return "scuffiata!";
    if (b.ocs) return "partenza anticipata";
    if (b.leg >= 1 && b.leg <= R.marks.length && b.rnd < 0) return "boa girata dal lato sbagliato";
    return (R.tri ? ["prima della partenza", "di bolina", "verso la boa 2", "verso l'arrivo"] : R.canc ? ["prima della partenza", "di bolina", "verso la boa di disimpegno", "verso il cancello", "di bolina, secondo giro", "verso la boa di disimpegno", "verso l'arrivo"] : R.dis ? ["prima della partenza", "di bolina", "verso la boa di disimpegno", "verso l'arrivo"] : ["prima della partenza", "di bolina", "verso l'arrivo"])[b.leg];
  }
  function racePanel(){
    if (!R) return;
    const rank = ranking();
    const gap = b => { const s = distacco(b); if (s === null) return ""; const r = Math.round(s); return " · " + (r > 0 ? r + " s avanti" : r < 0 ? -r + " s dietro" : "alla pari"); }; // 1.0.33; 1.0.54: in parole invece del segno (check di Ale)
    $("standings").innerHTML = rank.map((b, i) => `<li class="${b.me ? "me" : ""}"><b>${escH(b.name)}</b> <span>${legName(b)}${b.pen ? " · " + b.pen / 15 + " penalità (+" + b.pen + " s)" : ""}${b.pp ? " · " + b.pp + " penalità" + penLista(b, i, " (", " pt)") : ""}${gap(b)}</span></li>`).join("");
    stringi($("standings")); clsCorta(rank);
    $("rRule").hidden = !R.lastRule; $("rRule").textContent = R.lastRule || "";
    finShow();
  }
  /* 1.4.91 (voce 198, Ale 27 dic): la classifica della colonna stretta: i primi tre, poi io coi tre davanti e i tre dietro, al massimo 10 righe; solo cognomi (l'iniziale se due rivali hanno lo stesso) e distacchi.
     La classifica intera (#standings) e la frase intera (#rRule) restano compilate: le usano la schermata finale, il registratore e i collaudi */
  const CLS_CIMA = 3, CLS_VICINI = 3;
  const clsNome = n => /^\d+$/.test(cognome(n)) ? n : cognome(n); /* come sul mare; «numero 17» resta intero */
  const clsRighe = (n, k) => { const r = []; for (let i = 0; i < n; i++) if (i < CLS_CIMA || Math.abs(i - k) <= CLS_VICINI) r.push(i); return r; };
  function clsStato(b){
    if (b.dsq) return "squalif."; if (b.fin !== null) return fmtTime(Math.round(b.fin)); if (b.dnf) return b.me && b.ret ? "ritirata" : "non arriv.";
    if (b.S.capsized) return "scuffiata"; if (b.ocs) return "anticipo"; if (b.leg >= 1 && b.leg <= R.marks.length && b.rnd < 0) return "boa sbagl.";
    const s = distacco(b); if (s === null) return ""; const r = Math.round(s); return r > 0 ? r + " s avanti" : r < 0 ? -r + " s dietro" : "alla pari";
  }
  function clsCorta(rank){
    const cg = rank.map(b => b.me ? "Tu" : clsNome(b.name)); let pr = -1;
    $("cls").innerHTML = clsRighe(rank.length, rank.findIndex(b => b.me)).map(i => { const b = rank[i], salto = i > pr + 1; pr = i;
      const nome = !b.me && cg.filter(x => x === cg[i]).length > 1 ? b.name[0] + ". " + cg[i] : cg[i], p = (b.pp ? penLista(b, i, "", "p") : "") + (b.pen ? "+" + b.pen + "s" : "");
      return `<li class="${b.me ? "me" : ""}${salto ? " salto" : ""}" title="${escH(b.name)}"><i>${i + 1}</i><b>${escH(nome)}${p ? ` <em>${p}</em>` : ""}</b><span>${clsStato(b)}</span></li>`; }).join("");
    const c = R.lastCorta && R.lastCorta.per === R.lastRule ? R.lastCorta.testo : R.lastRule || ""; $("rCorta").hidden = !c; $("rCorta").textContent = c;
  }
  /* dei contatti si dice solo chi ha colpa: il perche' arriva a fine regata (penList) */
  function contattoCorto(g, cosa = "Contatto"){ const c = clsNome(g.name); corta(cosa + ": colpa " + (g.me ? "tua" : (FLEET_LOOK.some(l => l.name === g.name) ? "della " : "di ") + c) + (g.me && R.giri ? ", " + giriCorti(2) : "")); }
  // 1.2.41: una riga che non sta in una riga (nome intero del rivale, arrivo, penalità e distacco) scende di uno, due o (1.3.58) tre gradini di carattere invece di andare a capo (scelta di Ale, 15 nov 2026; collaudo_distacchi_testo D3)
  function stringi(ol){
    if (ol.hidden || !ol.offsetParent) return;
    ol.style.minHeight = ol.offsetHeight + "px"; ol.style.width = getComputedStyle(ol).width; /* 1.4.93: mentre si misura la lista tiene la sua misura; prima il riquadro finale si allargava e si accorciava, e in Firefox tornava indietro da solo */
    ol.style.whiteSpace = "nowrap"; const rg = document.createRange();   // larghezza del testo con un Range: in Firefox scrollWidth del <li> non vede il testo che esce
    for (const li of ol.children) for (const c of ["", "s1", "s2", "s3"]){ li.className = li.className.replace(/ ?s[123]\b/g, "") + (c ? " " + c : ""); rg.selectNodeContents(li); if (rg.getBoundingClientRect().width <= li.clientWidth) break; }
    ol.style.whiteSpace = ol.style.minHeight = ol.style.width = "";
  }
  // ---- schermata finale (1.0.36, docs/archivio/PROPOSTA-SCHERMATA-FINALE.md) ----
  // A regata finita il riepilogo e la classifica passano dal pannello a un riquadro sopra il mare: il pannello non sfora più.
  // I riquadri #rDone e #standings restano compilati (i collaudi li leggono), solo nascosti dalla classe .fin.
  /* 1.3.94 (voce 128, pezzo 4): la riga del momento decisivo; la chiamano finShow e rivDeciso (js/moviola.js), che calcola il segno dopo l'arrivo del giocatore */
  function finDecAggiorna(){ const dg = rivCount() ? rivDecSegno() : null; $("finDecRow").hidden = !dg; $("finDecTxt").textContent = dg ? (dg.breve || dg.label) + "." : ""; /* 1.4.5 (voce 162): la frase breve */ }
  function finShow(){
    const on = R.phase === "done" && !$("rDone").hidden;
    document.querySelector(".panel").classList.toggle("fin", on);
    if (!on) return void ($("finOv").hidden = true);
    $("finList").style.minHeight = $("finList").offsetHeight + "px"; /* 1.4.93: rifacendola la lista è per un attimo più corta, e chi era in fondo veniva riportato indietro. Lo toglie stringi */
    $("finText").textContent = $("rDoneText").textContent; $("finList").innerHTML = $("standings").innerHTML;
    $("finPen").hidden = !R.penList.length; $("finPen").innerHTML = R.penList.length ? "<b>Penalità</b><br>" + R.penList.join("<br>") : ""; // 1.0.49: tutte le penalità col motivo (richiesta di Ale)
    $("finTor").hidden = $("rTor").hidden; $("finRev").hidden = !rivCount(); finDecAggiorna(); /* 1.3.94 (voce 128, pezzo 4) */ $("finRot").hidden = !rivCount() || !R.rotta || !rot.barche[0] || !rot.barche[0].taglio || R.boats[0].fin === null; $("finRestart").hidden = $("finWind").hidden = $("rRestart").hidden;
    if ($("finOv").hidden){ $("finOv").hidden = false; $("finMezzo").scrollTop = $("finOv").scrollTop = 0; /* 1.4.93: si apre dall'alto, e il fuoco sul pulsante non la sposta */ releaseKeys(); setTimeout(() => (!$("finRestart").hidden ? $("finRestart") : $("finTor")).focus({ preventScroll: true }), 0); }
    stringi($("finList")); // 1.2.41: anche la classifica della schermata finale
  }
  $("finOv").addEventListener("keydown", e => { /* 1.4.93: PagSu, PagGiù, Inizio e Fine scorrono la classifica anche col fuoco sui pulsanti (le frecce restano alla barca) */
    const m = $("finMezzo"), d = { PageUp: -0.9, PageDown: 0.9, Home: -1e3, End: 1e3 }[e.key]; if (!d || m.scrollHeight <= m.clientHeight) return;
    e.preventDefault(); m.scrollTop += d * m.clientHeight; });
  $("finOv").addEventListener("wheel", e => { const m = $("finMezzo"); if (!m.contains(e.target)) m.scrollTop += e.deltaY; }, { passive: true }); /* la rotella anche sopra il risultato e i pulsanti */
  $("rWind").onclick = () => startRace(raceIdx, otherWind()); // 1.0.75: «Cambia vento» di nuovo nelle regate (Ale, 1 nov 2026), mai nel torneo (rc.tor)
  $("finRestart").onclick = () => $("rRestart").click(); $("finWind").onclick = () => $("rWind").click(); $("finTor").onclick = () => $("rTor").click();

  // ---- torneo dell'1b (1.0.34, tappa T1 di docs/PROPOSTA-TORNEI-1B.md) ----
  // Serie di 4 regate (1 e 3 a bastone, 2 e 4 a triangolo dalla 1.0.55) con la barca dell'1b contro gli stessi tre avversari, con lo stesso carattere. Punteggio di F15,
  // appendice A: punti bassi (A4), chi non arriva o si ritira prende iscritti + 1 (A5.2), uno scarto (A2.1) dopo la quarta regata,
  // parità con A8; un contatto con colpa è una penalità sul punteggio (44.3(c)), non 15 s. Finestra d'arrivo (appendice S, 12.3):
  // chi non arriva entro TOR_FIN volte il tempo della prima non arriva. Il torneo si salva in progress.torneo dopo ogni regata;
  // la regata lasciata a metà (pagina chiusa, menu) vale come ritiro (1.0.50). Le altre regate restano con i 15 s.
  // 1.2.21 (docs/PROPOSTA-TORNEO-AMPLIATO.md, decisioni di Ale del 9 novembre 2026): il torneo non è didattico, quindi il vento è sempre quello vero, raffiche
  // e salti insieme (forza sorteggiata fra 10 e 12 nodi, salto oscillante o persistente come in startRace); le regate si distinguono per il formato:
  // 1 e 2 con la penalità sul punteggio (R.punti), 3 e 4 con i giri di penalità (R.giri, come la regata dei giri); squalifica per giri non fatti = punti di chi non arriva.
  const TOR_N = 4, TOR_FIN = 0.5; // TOR_FIN: ipotesi nostra, la finestra la scrivono le istruzioni di regata. TOR_N: regate dei tornei corti, e da quante regate c'è lo scarto
  // 1.3.26 (voce 63, Ale 20 nov: «tre regate per tappa o per torneo»): un torneo lungo (T.lungo) ha TOR_N_LUNGO regate. 1.3.83 (voce 103, tappa a, docs/PROPOSTA-CARRIERA-TAPPA-A.md;
  // CARRIERA.md §2, Ale 28 nov): 4 regate con lo scarto anche nei tornei lunghi (prima 3, senza scarto). Ogni torneo si ricorda come è nato: uno cominciato prima finisce con le sue regate
  /* voce 179 (docs/PROPOSTA-VOCE-179.md, Ale 12 dic): nei tornei lunghi esattamente una regata, sorteggiata, a 6, 7 o 8 nodi; i due numeri a caso si pescano alla fine
     di torNuovo, dopo rivali e caratteri, perche' il resto del torneo resti quello di prima. LEGGERA false: come la 1.4.28 */
  let LEGGERA = true;
  const TOR_N_LUNGO = 4, torN = T => (T && T.n) || TOR_N;
  const TOR_GIRI = k => k >= 2; // regate coi giri di penalità: la 3 e la 4
  let tor = null; // il torneo in corso: lo stesso oggetto di progress.torneo
  const torTri = (k, T) => T && T.regate[k] && T.regate[k].tri !== undefined ? T.regate[k].tri : k % 2 === 1; /* .tri solo nell'allenamento (1.3.51) */ // percorsi misti (1.0.55, DECISIONI 27 ottobre 2026): dipende solo dal numero della regata, nessun numero a caso in più
  const torGiri = (T, k) => T.regate[k].giri ?? TOR_GIRI(k); // .giri solo dalle misure (tests/misura_torneo_ampliato.py)
  const torFormato = (T, k) => (torTri(k, T) ? "triangolo" : "bastone") + ", " + (torGiri(T, k) ? "giri di penalità" : "penalità sul punteggio") + ", " + T.regate[k].tws + " nodi";
  const torNome = k => "regata " + (k + 1) + " di " + torN(tor) + " (" + torFormato(tor, k) + ")";
  const fmtPt = v => String(Math.round(v * 10) / 10).replace(".", ",");
  function torScegli(n = AV_N){ const pool = RIVALI_ZONALE.map(r => r[0]); if (n > 10) pool.push(...RIVALI_NAZIONALE.map(r => r[0])); const due = RIVALI_ZONALE.map(r => r[0] + " 2"); /* 1.4.64: oltre 10 rivali anche i nazionali, oltre 20 i zonali una seconda volta («Nome 2») */
    if (n > 20) return FLEET_LOOK.slice(0, n).map((_, k) => { const L = k < 20 ? pool : due; return L.splice(Math.floor(Math.random() * L.length), 1)[0]; });
    return FLEET_LOOK.slice(0, n).map(() => pool.splice(Math.floor(Math.random() * pool.length), 1)[0]); } // nomi diversi
  function torNuovo(S, nAv = AV_N, livS){ // livS (1.3.51): il livello scelto nell'allenamento; S: la stagione (1.2.36): la tappa in corso dà livello, rivali della tua batteria e forza del vento; nAv: 5 nel torneo a 6 barche (1.2.38)
    const tp = S ? stTappa(S) : null, M = Math.random;
    if (tp && S.codice) Math.random = stRnd(S.seme, 200 + S.tappe.indexOf(tp)); // 1.2.37: con un amico venti, carattere e numeri di guida escono dal codice
    try {
      const liv = S ? S.liv : livS ? livS : opt.aiLevel === "nessuno" ? "principianti" : opt.aiLevel, aggro = sorteggiaAggressiva(liv === "misti" && MISTI ? MISTI : liv, tp ? tp.bat[0].length - 1 : nAv); // 1.2.39: al nazionale 5
      const T = { ver: VERSIONE, liv: liv === "misti" && MISTI ? MISTI : liv, n: S && S.corta ? IVN_REG /* 1.4.92: stagione di prova */ : LUNGO ? TOR_N_LUNGO : TOR_N, lungo: LUNGO, regate: [0, 1, 2, 3].slice(0, S && S.corta ? IVN_REG : LUNGO ? TOR_N_LUNGO : TOR_N).map(() => ({ wind: Math.floor(Math.random() * 8) * 45, tws: tp ? tp.tws : Math.random() < 0.5 ? 10 : 12 })), // 1.2.21: forza del vento sorteggiata
               av: (L => { const M = liv === "misti" ? livMisti(L.length) : null; return L.map((nome, k) => { const lv = M ? M[k] : null; return { nome, ai: aiTratti(lv || liv, S && S.gruppo ? S.gruppo[nome] : rivaleTr(nome)), char: (carattere(k, aggro), carDi(nome, S)), ...(lv ? { liv: lv } : {}) }; }); })(tp ? tp.bat[0].slice(1) : torScegli(nAv)), ris: [] }; /* 1.4.42 (voce 186): con "misti" il livello e' di ogni rivale */ /* 1.4.15 (voce 167 A): il carattere è della persona; il sorteggio di prima si fa ancora, perché i numeri a caso dopo restino gli stessi */
      if (tp) T.st = S.tappe.indexOf(tp);
      if (LEGGERA && T.lungo){ let k = Math.floor(Math.random() * T.n); const n = 6 + Math.floor(Math.random() * 3); if (S && S.corta) k = ivnLeggera(S, T.st); /* 1.4.93: una su quattro, non una per tappa */ if (k >= 0) T.regate[k].tws = n; } /* voce 179 */
      return nuoAv(T, S); /* 1.4.97 */
    } finally { Math.random = M; }
  }
  // ---- la finale (1.3.7, tappa 3, docs/PROPOSTA-FINALE.md; via di Ale del 15 novembre 2026) ----
  // Un solo torneo di 4 regate a 6 barche (quello della 1.2.38), tutti in acqua: tu e i 5 rivali meglio piazzati del nazionale finito (progress.finaleRivali,
  // scritto alla fine del nazionale); nel gioco libero, senza un nazionale finito, i 5 nazionali con più doti. In carriera serve il diritto (progress.finale:
  // primi FIN_POSTI del nazionale), che si consuma correndola, ritirandosi o cominciando un'altra stagione. Resta il miglior posto (progress.finaleFatta). Posto inventato.
  // 1.3.83 (voce 103, tappa a, docs/PROPOSTA-CARRIERA-TAPPA-A.md; CARRIERA.md §2): in carriera la finale è dei primi 6 (prima 3) e si corre subito: progress.finaleSp = le offerte
  // degli sponsor aspettano la finale (spFineStagione dopo torFine o il ritiro, che vale 6°); la stagione dopo non parte prima. Fuori dai primi 6 la finale la corrono i rivali
  // «a numeri»: un'estrazione sola come le batterie che non corri (stEstrai, ST_B), semplificazione dichiarata. I salvataggi col diritto di prima non hanno finaleSp: restano come erano
  const FIN_POSTO = "Baia delle Sette Vele", FIN_POSTI = 6;
  const finAperta = () => modo !== "carriera" || !!progress.finale;
  const finAttesa = () => modo === "carriera" && !!progress.finaleSp; /* 1.3.83: la finale da correre prima delle offerte */
  function finChiudiSp(){ /* 1.3.83: finale finita o lasciata: arrivano le offerte della stagione finita */
    if (!progress.finaleSp) return;
    delete progress.finaleSp; const S = progress.stagione;
    if (S && S.fine) spFineStagione(S, false);
  }
  function finRivali(){
    const salvati = progress.finaleRivali;
    if (salvati && salvati.length === 5) return salvati.slice();
    return RIVALI_NAZIONALE.map(r => r[0]).map((id, k) => ({ id, f: stForza(id), k })).sort((a, b) => b.f - a.f || a.k - b.k).slice(0, 5).map(x => x.id);
  }
  /* 1.3.54 (voce 82, tappa 2, docs/PROPOSTA-RIVALI-CHE-CRESCONO.md; via di Ale del 24 novembre 2026): l'albo d'oro. progress.albo: una riga per finale corsa fino in fondo, { v, pos }:
     v = chi ha vinto ("*" sei tu), pos = il tuo posto. Solo testo: la guida non cambia. 1.3.83: in carriera entrano anche la finale lasciata (pos 6, vincitore a numeri fra gli altri 5)
     e quella senza di te (pos null, a numeri) */
  const ALB_N = 5; /* quante finali si leggono nel riquadro */
  const alb = () => Array.isArray(progress.albo) ? progress.albo : [];
  function albAgg(T, pos){ const i = torSerie(torRisV(T))[0].i; progress.albo = [...alb(), { v: i ? (T.av[i - 1] ? T.av[i - 1].nome : T.amico.nome) : "*", pos }]; } /* voce 126: puo' vincere l'amico */
  function finNumeri(ids, pos){ /* 1.3.83: la finale corsa «a numeri» fra ids; torna il vincitore e lo mette nell'albo */
    const v = stEstrai(ids, progress.stagione)[0]; progress.albo = [...alb(), { v, pos }]; return v;
  }
  const albCampione = () => alb().length ? alb()[alb().length - 1].v : null;
  function albTesto(){ /* "" se non hai mai finito una finale */
    const a = alb(), f = progress.finaleFatta, chi = v => v === "*" ? "tu" : escH(v), c = albCampione();
    return (f ? "Il tuo miglior posto: " + f.pos + "°. " : "") + (c ? "Campione in carica: " + (c === "*" ? "sei tu" : escH(c)) + ". Albo d'oro" + (a.length > ALB_N ? " (ultime " + ALB_N + " finali)" : "") + ": " +
      a.map((x, k) => (k + 1) + "ª " + chi(x.v)).slice(-ALB_N).join(", ") + "." : "");
  }  // ---- bacheca (voce 128, docs/PROPOSTA-VOCE-128.md, pezzo 1; via di Ale del 30 novembre 2026): coppe, coppa challenge, coppa degli amici, premi dai fatti ----
  /* progress.bacheca = { coppe: { tipo: [ori, argenti, bronzi] }, premi: { id: n }, amici: { codice: { nome, tu, lui } }, ultima: data }. La coppa challenge della finale sono
     le finali dell'albo d'oro (progress.albo), tutte. Nomi inventati (principio 5), si cambiano qui. Premi solo dai tornei (le righe del torneo hanno linea, boa, contatti, penalita') */
  const BAC_COPPE = { torneo: "Trofeo del circolo", tappa: "Coppa di tappa", zon: "Coppa del circuito zonale", naz: "Coppa del circuito nazionale", mig: "Coppa dei migliori" /* 1.4.98 */, inv: "Coppa della regata a inviti" /* 1.5.4 */, fin: "Coppa della " + FIN_POSTO };
  const bacNome = k => diaSi() && k === "naz" ? "Coppa del circuito" : diaSi() && k === "zon" ? "Coppa del vecchio circuito" : BAC_COPPE[k]; /* 1.4.95: nella prova la stagione è una sola; le coppe dello zonale possono arrivare dalla carriera pubblica */
  const BAC_PREMI = { partenza: ["Partenza perfetta", "sulla linea entro 1 s dal via"], fair: ["Fair play", "un torneo senza contatti per colpa tua"], rimonta: ["Rimonta", "ultimo alla prima boa, poi sul podio"], pulito: ["Senza penalità", "un torneo senza punti di penalità né giri"] };
  const BAC_LINEA = 1; /* secondi dal via per la partenza perfetta: ipotesi nostra */
  const bac = () => progress.bacheca || (progress.bacheca = { coppe: {}, premi: {}, amici: {} });
  /* 1.4.19 (voce 172, docs/PROPOSTA-PREMI-PERCHE.md): per ognuno dei quattro premi, se c'e' e perche', dalle STESSE righe (ris) che decidono i premi: bacPremi ne prende solo gli id,
     nell'ordine di prima (partenza, fair, rimonta, pulito). Condizioni identiche a quelle della 1.4.18. */
  function bacDettaglio(T, ris = T.ris){
    const rg = k => "regata " + (k + 1), lista = ks => ks.map(k => k + 1).join(", ");
    let mi = null; ris.forEach((r, k) => { const o = r[0]; if (o.l !== undefined && !o.x && (mi === null || o.l < mi.l)) mi = { l: o.l, k }; });
    const okP = mi !== null && mi.l <= BAC_LINEA;
    const colpe = []; ris.forEach((r, k) => { if (r.slice(1).some(o => (o.c || "").includes("t"))) colpe.push(k); });
    const rim = r => { const b = r.filter(o => o.b !== undefined); if (r[0].b === undefined || b.length < r.length || r[0].fin === null || r[0].dsq) return null;
      return { ultimo: b.every(o => o === r[0] || o.b < r[0].b), p: torPunti(r)[0] }; };
    const rims = ris.map(rim); const okR = rims.some(x => x && x.ultimo && x.p <= 3);
    const kR = rims.findIndex(x => x && x.ultimo && x.p <= 3), kU = rims.findIndex(x => x && x.ultimo);
    const pen = []; ris.forEach((r, k) => { const o = r[0]; if (o.pp || o.g || o.dsq) pen.push(k); });
    const nP = ris.length;
    return [
      { id: "partenza", ok: okP, motivo: mi === null ? "nessuna regata con la linea tagliata in orario" : okP ? "sulla linea a " + mi.l.toFixed(1) + " s dal via (" + rg(mi.k) + ")" : "la migliore a " + mi.l.toFixed(1) + " s dal via (" + rg(mi.k) + "), serve " + BAC_LINEA + " s o meno" },
      { id: "fair", ok: colpe.length === 0, motivo: colpe.length ? "contatto con colpa tua alle regate " + lista(colpe) : "nessun contatto con colpa tua in " + nP + " regate" },
      { id: "rimonta", ok: okR, motivo: okR ? "ultimo alla prima boa, poi " + rims[kR].p + "° (" + rg(kR) + ")" : kU >= 0 ? "ultimo alla prima boa ma poi " + rims[kU].p + "° (" + rg(kU) + "), serve il podio" : rims.some(x => x) ? "mai ultimo alla prima boa" : "nessuna regata con la prima boa registrata e l'arrivo" },
      { id: "pulito", ok: pen.length === 0, motivo: pen.length ? "penalità alle regate " + lista(pen) + " (" + pen.map(k => { const o = ris[k][0]; return o.dsq ? "squalifica" : o.pp ? (o.fin === null ? "non arrivato" : ptTesto(penVera(o.pp, torPosArrivo(ris[k], 0), ris[k].length + 1))) : o.g + " giri"; }).join(", ") + ")" : "0 punti e 0 giri in " + nP + " regate" }];
  }
  const bacPerche = (T, ris = T.ris) => bacDettaglio(T, ris).map(d => BAC_PREMI[d.id][0] + ": " + (d.ok ? "sì" : "no") + ", " + d.motivo);
  function bacPremi(T, ris = T.ris){ /* gli id dei premi vinti in questo torneo, dai fatti delle righe (ris: le righe che valgono) */
    return bacDettaglio(T, ris).filter(d => d.ok).map(d => d.id);
  }
  function bacCoppa(tipo, pos){ if (pos < 1 || pos > 3) return null; const c = bac().coppe[tipo] || (bac().coppe[tipo] = [0, 0, 0]); c[pos - 1]++; return ["oro", "argento", "bronzo"][pos - 1] + ": " + bacNome(tipo); }
  function bacTorneo(T, pos){ /* a torneo chiuso: coppa (torneo libero o finale) e premi; torna le righe «nuovo in bacheca» */
    const nuovi = [], B = bac();
    const c = T.finale ? bacCoppa("fin", pos) : T.st === undefined ? bacCoppa("torneo", pos) : null; if (c) nuovi.push(c);
    bacPremi(T, torRisV(T)).forEach(id => { B.premi[id] = (B.premi[id] || 0) + 1; nuovi.push("premio " + BAC_PREMI[id][0]); });
    if (T.amico){ const s = torSerie(torRisV(T)), tu = s.findIndex(x => x.i === 0) + 1, lui = s.findIndex(x => x.i === T.av.length + 1) + 1; B.amici[T.amico.codice] = { nome: T.amico.nome, tu, lui }; }
    if (nuovi.length) B.ultima = oggi();
    return nuovi;
  }
  let bacNuove = []; /* le coppe entrate con l'ultima bacStagione */
  function bacStagione(S){ /* tappa appena chiusa e circuito finito, una volta sola ciascuno; con l'amico solo quando la classifica non aspetta file. 1.4.93: torna le righe «nuovo in bacheca» (prima le coppe entravano senza dirlo) */
    const B = bac(), cl = stClassifica(S), naz = stNaz(S), nuovi = [];
    if (!S.codice) S.tappe.forEach(t => { if (stFatta(t) && !t.bac && !t.rit){ t.bac = true; nuovi.push(bacCoppa("tappa", stOrdine(S, t).indexOf("*") + 1)); } });
    if (S.fine && !S.fine.bac && !cl.some(x => x.manca)){ S.fine.bac = true; nuovi.push(bacCoppa(naz ? "naz" : "zon", cl.findIndex(x => x.id === "*") + 1));
      if (S.codice) B.amici[S.codice] = { nome: (S.amico && S.amico.nome) || "Il tuo amico", tu: cl.findIndex(x => x.id === "*") + 1, lui: cl.findIndex(x => x.id === "@") + 1 }; }
    bacNuove = nuovi.filter(x => x); if (bacNuove.length) B.ultima = oggi(); return bacNuove;
  }
  function bacMostra(indietro){
    const B = bac(), med = c => c ? ["oro", "argento", "bronzo"].map((m, i) => c[i] ? c[i] + " " + m : "").filter(x => x).join(", ") : "";
    const coppe = Object.keys(BAC_COPPE).filter(k => k !== "fin" && B.coppe[k]).map(k => `<li><b>${bacNome(k)}</b>: ${med(B.coppe[k])}</li>`).join("");
    const a = alb(), det = a.length ? a[a.length - 1].v : null, nome = v => v === "*" ? "tu" : escH(v);
    let tolta = ""; for (let i = a.length - 1; i > 0; i--) if (a[i - 1].v === "*" && a[i].v !== "*"){ tolta = ` Te l'ha tolta ${escH(a[i].v)}.`; break; }
    const fin = a.length ? `<li><b>${BAC_COPPE.fin}</b>, coppa challenge${B.coppe.fin ? " (" + med(B.coppe.fin) + ")" : ""}: la tiene ${det === "*" ? "<b>tu</b>" : nome(det)}.${det === "*" ? "" : tolta} Incisi${a.length > 10 ? " (le ultime 10 di " + a.length + ")" : ""}: ${a.map((x, k) => (k + 1) + "ª " + nome(x.v)).slice(-10).join(", ")}.</li>` : "";
    const am = {}; Object.values(B.amici || {}).forEach(x => { const q = am[x.nome] || (am[x.nome] = [0, 0]); if (x.tu < x.lui) q[0]++; else q[1]++; });
    const amici = Object.entries(am).sort((x, y) => (y[1][0] + y[1][1]) - (x[1][0] + x[1][1])).slice(0, 3).map(([n, q]) => `<li><b>Coppa degli amici</b> con ${escH(n)}: ${q[0]} a te, ${q[1]} a ${escH(n)}.</li>`).join("");
    const premi = Object.keys(BAC_PREMI).map(id => `<li><b>${BAC_PREMI[id][0]}</b> (${BAC_PREMI[id][1]}): ${B.premi[id] ? B.premi[id] + (B.premi[id] > 1 ? " volte" : " volta") : "non ancora"}</li>`).join("");
    const vuota = !coppe && !fin && !amici;
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">La bacheca</h2><span>${B.ultima ? "ultima novità: " + B.ultima : ""}</span></div>
      <p class="st-p"><b>Coppe</b> (oro, argento e bronzo dei tornei, delle tappe, dei circuiti e della finale)</p><ul class="st-frasi">${vuota ? "<li>Ancora nessuna: si vincono finendo sul podio di un torneo, di una tappa, di un circuito o della finale.</li>" : coppe + fin + amici}</ul>
      <p class="st-p"><b>Premi</b> (si vincono anche senza arrivare primi)</p><ul class="st-frasi">${premi}</ul>
      <p class="tor-leg">Coppe e premi sono un'invenzione del gioco: nomi inventati, nessun titolo vero.</p>
      <div class="row"><button class="primary" id="bacIndietro">Indietro</button></div>`;
    $("bacIndietro").onclick = indietro;
  }

  function torNuovoFinale(){
    { const Sa = finAmicoS(); if (Sa) return torNuovoFinaleAmico(Sa); } /* voce 126: tutti e due fra i primi 6 del nazionale con un amico */
    const T = torNuovo(null, 5), liv = (progress.stagione && stNaz(progress.stagione) && progress.stagione.liv) || T.liv, aggro = sorteggiaAggressiva(liv, 5);
    T.liv = liv; T.finale = true; T.av = finRivali().map((nome, k) => ({ nome, ai: aiTratti(liv, rivaleTr(nome)), char: (carattere(k, aggro), rivaleCar(nome)) })); /* 1.4.15 (voce 167 A) */
    return nuoAv(T, progress.stagione); /* 1.4.97 */
  }
  /* voce 126, parte 2 (docs/PROPOSTA-VOCE-126.md; via di Ale del 30 novembre 2026): la finale con l'amico. Se nel nazionale con un amico siete tutti e due fra i primi 6,
     la finale è tu, l'amico e i 4 rivali meglio piazzati; rivali, venti e caratteri escono dal codice. A turno uno corre per primo (A le regate 1 e 3, B la 2 e la 4) e la sua
     rotta va nel file; l'altro corre con il suo fantasma (trasparente: niente contatti, regole né vento sporco; i rivali non lo vedono) e vale la sua regata: i rivali e la
     finestra d'arrivo sono i suoi, il fantasma arriva al tempo dell'amico. Ognuno ha il suo vento (Ale). Righe del torneo: [tu, i 4 rivali]; la riga dell'amico sta in a.lui.
     a = T.amico: io, primo[k], lui[k] (la sua riga), tr[k] (la sua rotta, quando è primo lui), mieTr[k] (la tua, quando sei primo tu), lim[k] (finestra della regata che vale), uff[k] (la tua regata da primo ha già la riga che vale) */
  const FA_TIPO = "scuola-di-vela-finale";
  function finAmicoS(){ /* la stagione, se la finale si corre con l'amico; null altrimenti */
    const S = progress.stagione; if (!S || !stNaz(S) || !S.codice || !S.fine || !S.amico || S.amico.tappe.some(o => !o)) return null;
    const cl = stClassifica(S), p = id => cl.findIndex(x => x.id === id) + 1;
    return p("*") <= FIN_POSTI && p("@") <= FIN_POSTI ? S : null;
  }
  function torNuovoFinaleAmico(S, rivali){ /* rivali: i 4 della finale; senza, i meglio piazzati del nazionale */
    const M = Math.random; Math.random = stRnd(S.seme, 300);
    try {
      const riv = rivali || stClassifica(S).filter(x => x.id !== "*" && x.id !== "@").slice(0, 4).map(x => x.id), T = torNuovo(null, 4, S.liv), aggro = sorteggiaAggressiva(S.liv, 4);
      T.finale = true; T.av = riv.map((nome, k) => ({ nome, ai: aiTratti(S.liv, S.gruppo[nome]), char: (carattere(k, aggro), carAmico(S, nome)) })); /* 1.4.15 (voce 167 A) */
      T.amico = { codice: S.codice, io: S.io, nome: S.amico.nome, primo: T.regate.map((g, k) => k % 2 ? "B" : "A"), lui: [], tr: [], mieTr: [], lim: [], uff: [] };
      return T;
    } finally { Math.random = M; }
  }
  function finSoloCodice(cod){ /* «Codice per la finale» (gioco libero, Ale 30 nov: per provarla subito): doti dal codice come nel nazionale con un amico, i 4 nazionali con più doti */
    const N = stNuovaNazAmico(cod), riv = RIVALI_NAZIONALE.map(r => r[0]).map((id, k) => ({ id, f: stForza(id, N), k })).sort((a, b) => b.f - a.f || a.k - b.k).slice(0, 4).map(x => x.id);
    return torNuovoFinaleAmico(Object.assign(N, { codice: stCodice(cod.seme, cod.liv, "fin"), amico: { nome: "L'amico" } }), riv);
  }
  const finPrimo = (T, k) => T.amico.primo[k] === T.amico.io;
  const finAttende = T => !!T.amico && T.ris.some((r, k) => finPrimo(T, k) && !T.amico.uff[k]); /* una tua regata da primo aspetta la riga dell'amico */
  const finPuoi = (T, k) => finPrimo(T, k) || !!T.amico.tr[k]; /* da secondo serve la sua rotta */
  function torRisV(T){ /* le righe che valgono: [tu, i rivali, l'amico]; la finestra d'arrivo è quella della regata che vale */
    const a = T.amico; if (!a) return T.ris;
    const fin = (x, lim) => x && x.fin !== null && lim != null && x.fin > lim ? Object.assign({}, x, { fin: null }) : x;
    return T.ris.map((r, k) => { const l = a.lui[k], primo = finPrimo(T, k);
      return [primo ? fin(r[0], a.lim[k]) : r[0], ...r.slice(1), l ? (primo ? l : fin(l, a.lim[k])) : { fin: null, pp: 0, attesa: true }]; });
  }
  function finAmicoGhost(){ /* lo stato del fantasma dell'amico in questa regata, o null */
    if (mode !== "race" || !R || !R.tor || R.all || !tor || !tor.amico) return null;
    const k = tor.ris.length, a = tor.amico; return !finPrimo(tor, k) && a.tr[k] ? ghostAt(null, R.t, a.tr[k]) : null;
  }
  function finAmicoDavanti(t){ /* 1 se il fantasma è arrivato prima di te */
    if (!R || !R.tor || !tor || !tor.amico) return 0;
    const k = tor.ris.length, l = tor.amico.lui[k]; return !finPrimo(tor, k) && l && l.fin !== null && l.fin < t ? 1 : 0;
  }
  function finFile(T){ const a = T.amico;
    return JSON.stringify({ tipo: FA_TIPO, ver: VERSIONE, forma: 1, codice: a.codice, ruolo: a.io, nome: nomeGet().trim().slice(0, 20),
      regate: T.ris.map((r, k) => finPrimo(T, k) ? { io: r[0], tr: a.mieTr[k] || null } : { io: r[0], riv: r.slice(1), lim: a.lim[k] ?? null }) });
  }
  function finCarica(T, testo){ /* "" se il file è entrato, altrimenti il motivo del rifiuto (la finale non cambia) */
    let f; try { f = JSON.parse(testo); } catch(e){ return "Il file non si legge: non è un file della finale."; }
    const a = T.amico, altro = a.io === "A" ? "B" : "A";
    if (!f || f.tipo !== FA_TIPO) return "Il file non è un file della finale con un amico.";
    if (f.forma !== 1) return "Il file è di un'altra versione del gioco: la finale con un amico è cambiata.";
    if (f.codice !== a.codice) return "Il file è di un'altra stagione (codice " + escH(f.codice) + ").";
    if (f.ruolo !== altro) return "Questo è il tuo file, non quello dell'amico.";
    const n = T.av.length, riga = x => x && typeof x === "object" && (x.fin === null || typeof x.fin === "number");
    if (!Array.isArray(f.regate) || f.regate.length > torN(T) || f.regate.some((x, k) => !x || !riga(x.io) || (a.primo[k] === altro ? x.tr !== null && !Array.isArray(x.tr) : !Array.isArray(x.riv) || x.riv.length !== n || !x.riv.every(riga))))
      return "Il file è rovinato.";
    f.regate.forEach((x, k) => { a.lui[k] = x.io;
      if (a.primo[k] === altro){ if (x.tr) a.tr[k] = x.tr; }
      else if (k < T.ris.length){ T.ris[k] = [T.ris[k][0], ...x.riv]; a.lim[k] = x.lim; a.uff[k] = true; } });
    if (f.nome) a.nome = String(f.nome).slice(0, 20);
    progress.finAmicoFile = finFile(T);
    if (T.ris.length === torN(T) && !T.fine && !finAttende(T)) torFine();
    saveProgress(); return "";
  }
  function finSalva(testo, a){ const el = document.createElement("a"), u = URL.createObjectURL(new Blob([testo], { type: "application/json" }));
    el.href = u; el.download = "finale-" + a.codice + "-" + a.io + ".json"; document.body.appendChild(el); el.click(); el.remove(); setTimeout(() => URL.revokeObjectURL(u), 1000); }
  function torRc(){
    if (tor.tp) return stagTp(tor.tp) ? stagRc(tor) : tpRc(tor);
    const k = tor.ris.length, g = tor.regate[k], po = k === 1 ? posDi(tor) : null; /* po: il vento della regata 2 deciso prima (js/posti.js) */
    return { fiocco: !!tor.fio, title: tor.all ? (tor.fio ? "Fiocco: " : "Allenamento: ") + torFormato(tor, k) : "Torneo, regata " + (k + 1) + " di " + torN(tor), all: !!tor.all, wind: g.wind, tws: g.tws, gusts: 1, shifts: true, tor: true, giri: torGiri(tor, k), precedenze: true, segnali: true, tri: torTri(k, tor), giorn: po ? po.g : g.giorn, versoG: po ? (po.g === "gira" ? po.v : 0) : undefined, up: torTri(k, tor) ? (tor.lungo ? LATO_TRI : TRI_L) : tor.lungo ? (CANCELLO && DISIMPEGNO ? CANC_G + latoLA2(g.tws) : LATO_BAS) : undefined, lungo: !!tor.lungo, v214: !!g.v214, prot: !!g.prot }; /* 1.4.64: la guida nuova, se scelta nell'allenamento */
  }
  // punti di una regata, nell'ordine delle barche: r = [{ fin, pp }], fin = tempo d'arrivo o null (non arrivata o ritirata), pp = penalità
  function torPunti(r){
    const dnf = r.length + 1, pen = Math.round(2 * dnf) / 10; // A5.2; 44.3(c): 20% dei punti di chi non arriva, al decimo
    // ponytail: due arrivi allo stesso tempo hanno lo stesso posto (A7 farebbe la media): con i decimi di secondo non capita
    return r.map(b => b.fin === null ? dnf : Math.min(dnf, 1 + r.filter(o => o.fin !== null && o.fin < b.fin).length + b.pp * pen));
  }
  /* 1.3.95: punti di chi non arriva nel torneo T (l'amico della finale conta come una barca in più) e valore della penalità sul punteggio,
     come in torPunti: con quattro barche 1 punto, con sei 1,4 (i testi dicevano sempre «1 punto») */
  function torDnf(T = tor){ return T ? T.av.length + 2 + (T.amico ? 1 : 0) : R.boats.length + 1; }
  /* 1.4.93: i punti che pp penalità aggiungono davvero, come in torPunti: chi arriva al posto dato non supera mai i punti di chi non arriva (dnf); senza posto, in gara, il valore pieno.
     In classifica e a fine regata si scriveva il numero delle penalità (b.pp) come se fossero punti: vero solo con quattro barche */
  const penVera = (pp, posto = -Infinity, dnf = torDnf()) => Math.min(pp * Math.round(2 * dnf) / 10, dnf - posto);
  const ptTesto = v => fmtPt(v) + (v === 1 ? " punto" : " punti");
  function penPt(T = tor){ return ptTesto(penVera(1, undefined, torDnf(T))); }
  const penLista = (b, i, a, z) => b.dsq || b.dnf ? "" : a + "+" + fmtPt(penVera(b.pp, b.fin === null ? undefined : i + 1 + finAmicoDavanti(b.fin))) + z; /* i = riga in classifica; a chi non arriva la penalità non aggiunge niente */
  function penFrase(posto){ const v = penVera(R.boats[0].pp, posto); return " Penalità sul punteggio: +" + ptTesto(v) + (v < penVera(R.boats[0].pp) ? " (il totale non supera i " + torDnf() + " punti di chi non arriva)" : "") + "."; }
  // classifica della serie: [{ i, p, sc, tot }] dalla prima all'ultima; i = barca, p = punti per regata, sc = regata scartata (-1 se nessuna)
  function torSerie(ris){
    const P = ris.map(torPunti);
    const cl = (ris[0] || []).map((x, i) => {
      const p = P.map(r => r[i]), sc = p.length >= TOR_N ? p.indexOf(Math.max(...p)) : -1; // a parità di peggiore si scarta la più vecchia
      return { i, p, sc, tot: p.reduce((a, v, k) => k === sc ? a : a + v, 0) };
    });
    const tenuti = x => x.p.filter((v, k) => k !== x.sc).sort((u, v) => u - v);
    return cl.sort((a, b) => {
      if (Math.abs(a.tot - b.tot) > 1e-9) return a.tot - b.tot;
      const ta = tenuti(a), tb = tenuti(b);
      for (let k = 0; k < ta.length; k++) if (ta[k] !== tb[k]) return ta[k] - tb[k];  // A8.1, senza gli scarti
      for (let k = a.p.length - 1; k >= 0; k--) if (a.p[k] !== b.p[k]) return a.p[k] - b.p[k]; // A8.2, dall'ultima regata, scarti compresi
      return 0;
    });
  }
  function torFinestra(){
    const f = R.boats.filter(b => b.fin !== null).map(b => b.fin);
    if (!f.length) return;
    R.torLim = Math.min(...f) * (1 + TOR_FIN);
    if (R.t < R.torLim) return;
    for (const b of R.boats) if (b.fin === null && !b.dnf){ b.dnf = true; if (b.me) toast("Finestra d'arrivo chiusa: non sei arrivato"); }
  }
  function torArrivo(){ // il giocatore ha finito la sua regata: arrivato, ritirato o fuori dalla finestra
    const me = R.boats[0], posto = 1 + R.boats.filter(b => b.fin !== null && !b.dsq && b.fin < me.fin).length + finAmicoDavanti(me.fin), pen = me.pp ? penFrase(posto) : R.need ? " Giri di penalità fatti: " + R.need + "." : "";
    $("rDone").hidden = false; $("rTor").hidden = false; $("rRet").hidden = true; $("hint").hidden = true; // finita la regata il suggerimento non serve: fa posto al risultato
    $("rDoneText").textContent = me.dsq ? "Squalificato: non hai fatto i giri di penalità (regole 44.2 e 60.5): " + (R.boats.length + 1 + (tor && tor.amico && R.tor ? 1 : 0)) + " punti." : (me.fin !== null ? "Arrivato " + posto + "° in " + fmtTime(Math.round(me.fin)) + "." + pen
      : (me.ret ? "Ti sei ritirato" : "Non sei arrivato entro la finestra d'arrivo") + ": " + (R.boats.length + 1 + (tor && tor.amico && R.tor ? 1 : 0)) + " punti."); // gli errori sono già nella riga sopra
  }
  // chiude la regata del torneo: le barche che navigano ancora arrivano (simulazione accelerata, senza il giocatore) o restano
  // fuori dalla finestra; poi il risultato entra nel torneo e si salva
  function torChiudi(){
    rivChiudi(); /* 1.4.20: la moviola aperta tiene le barche dove le mostra; la regata si finisce dalle posizioni vere */
    if (!R || !R.tor || R.all || R.torOk || !tor) return;
    const dt = 1 / 60;
    for (let k = 0; k < 60 * 1800 && R.boats.some(b => b.fin === null && !b.dnf); k++){ updateGusts(dt); updateRace(dt); simTime += dt; }
    R.torOk = true;
    if (tor.amico){ const a = tor.amico, k = tor.ris.length, me = R.boats[0], fine = me.fin !== null ? me.fin + 2 : Infinity; /* voce 126: chi corre primo tiene la sua rotta, chi corre secondo la finestra d'arrivo */
      if (a.primo[k] === a.io) a.mieTr[k] = rec.samples.filter(x => x[0] <= fine); else a.lim[k] = R.torLim ?? null; }
    delete tor.provv; torRegistra(R.boats.map(b => torRiga(b)), R, usuColpi());
  }
  /* il risultato di una barca. 1.2.30 (scheda dei rivali): l e b = secondi alla linea e alla boa 1, x = fuori linea, c = contatti col giocatore; dsq: squalificata per i giri non fatti (fin null: punti di chi non arriva); g: giri di penalità del giocatore */
  const torRiga = (b, fin = b.fin !== null && !b.dsq && b.fin <= R.torLim ? Math.round(b.fin * 10) / 10 : null) => Object.assign({ fin, pp: b.pp || 0 },
      b.dsq ? { dsq: true } : {}, b.me && R.need ? { g: R.need } : {},
      b.tLinea !== undefined ? { l: Math.round(b.tLinea * 100) / 100 } : {}, b.tBoa1 !== undefined ? { b: Math.round(b.tBoa1 * 100) / 100 } : {},
      b.fuori ? { x: true } : {}, b.toccate ? { c: b.toccate } : {}, !b.me && b.err && Object.values(b.err).some(v => v) ? { e: Object.assign({}, b.err) } : {}); /* e (1.4.1): i contatori degli errori del rivale */
  function torRegistra(r, G, colpi){ /* il risultato entra nel torneo, una volta per regata; G: la regata in acqua, se c'è (non dopo una chiusura di colpo); colpi: gli errori per l'usura (usura.js) */
    tor.ris.push(r);
    stoAgg(tor, tor.ris.length - 1); /* 1.3.37: lo storico dei rivali */
    diaScrivi(tor, tor.ris.length - 1, G); /* 1.4.90: il diario (diario.js), solo nella prova; prima di torFine */
    usuAgg(tor, colpi); /* 1.5.0: la barca che si consuma (usura.js), solo nella prova */
    if (tor.amico) progress.finAmicoFile = finFile(tor); /* voce 126: il file per l'amico resta anche a finale chiusa */
    if (tor.ris.length === torN(tor) && !finAttende(tor)) torFine(); /* voce 126: la finale con l'amico si chiude quando tutte le regate valgono */
    saveProgress();
  }
  /* 1.3.53 (voci 41 e 6, docs/PROPOSTA-RITIRO-PROVVISORIO.md): il ritiro salvato prima di simulare il resto della regata, che dura secondi: se il browser interrompe la simulazione
     (pagina chiusa di colpo) vale questo. Si scrive anche in beforeunload (avvio.js): in Firefox quello che si scrive in pagehide si legge solo a simulazione finita. Se il giocatore annulla la chiusura,
     torChiudi lo cancella. Chi naviga ancora è messo in fila nell'ordine della classifica di quel momento (semplificazione dichiarata) */
  function torProvv(){
    if (!torAperta()) return;
    let t = Math.max(0, R.t, ...R.boats.map(b => b.fin ?? 0));
    const fila = new Map(ranking().filter(b => !b.me && b.fin === null && !b.dnf && !b.dsq).map(b => [b, Math.round(++t * 10) / 10]));
    tor.provv = { k: tor.ris.length, r: R.boats.map(b => fila.has(b) ? torRiga(b, fila.get(b)) : torRiga(b)) }; if (usuDi()) tor.provv.u = usuColpi(); /* 1.5.0 */
    saveProgress();
  }
  /* alla riapertura: la regata interrotta prende il risultato provvisorio, una volta sola; torna true se l'ha messo */
  function torRecupera(){
    const p = tor && tor.provv; if (!p) return false;
    delete tor.provv;
    const si = p.k === tor.ris.length; if (si) torRegistra(p.r, null, p.u); else saveProgress();
    return si;
  }
  const torAperta = () => !!(R && R.tor && !R.all && tor && !R.torOk); /* una regata del torneo non ancora registrata, anche se il giocatore ha finito */
  // 1.0.50: lasciare la regata a metà (menu, pagina chiusa) è un ritiro, dal clic su «Corri la regata»; chi ha già finito resta com'è
  const torInCorso = () => !!(R && R.tor && !R.all && tor && !R.torOk && R.phase !== "done");
  function torEsci(){
    if (!torAperta()) return;
    const me = R.boats[0];
    if (me.fin === null && !me.dnf) me.dnf = me.ret = true;
    torProvv();
    torChiudi();
    if (tor.fine){ progress.torneoFine = tor; saveProgress(); } /* 1.4.93: uscendo dal menu o chiudendo la pagina la classifica finale e le coppe non si vedevano mai: la finestra resta salvata e si apre la prossima volta da «Torneo» */
  }
  const torEsciOk = () => !torInCorso() || confirm("Uscire dalla regata? Conta come ritirata: prendi " + (R.boats.length + 1 + (tor && tor.amico && R.tor ? 1 : 0)) + " punti, come chi non arriva.");
  function torFine(){ // dopo la quarta regata: piazzamento finale, meriti di Competizione dell'1b (solo carriera), torneo chiuso
    const pos = torSerie(torRisV(tor)).findIndex(x => x.i === 0) + 1, mer = modo === "carriera" ? ([6, 4, 3, 2][pos - 1] || 0) + (tor.ris.every(r => !r[0].pp && !r[0].g && !r[0].dsq) ? 1 : 0) : 0;
    const old = progress.torneoFatto || { pos: 9, mer: 0 };
    progress.torneoFatto = { pos: Math.min(pos, old.pos), mer: Math.max(mer, old.mer) }; // il migliore di sempre, piazzamento e meriti
    tor.fine = { pos, mer, nuovi: tor.all ? [] : bacTorneo(tor, pos), perche: tor.all ? [] : bacPerche(tor, torRisV(tor)) }; delete progress.torneo; /* voce 128: la bacheca */
    if (tor.finale){ albAgg(tor, pos); ivnFinale(tor, pos); }
    if (tor.finale){ const f = progress.finaleFatta; progress.finaleFatta = { pos: f ? Math.min(f.pos, pos) : pos }; if (modo === "carriera"){ delete progress.finale; finChiudiSp(); } } // 1.3.7: la finale; 1.3.83: poi gli sponsor
    if (tor.st !== undefined && progress.stagione && !progress.stagione.fine) stChiudiTappa(tor);
  }
  function torApri(){ // dal menu
    let nota = "";
    /* 1.3.14 (Ale, 16 novembre 2026: «ogni volta che arriva una nuova versione si azzera tutto, non riusciamo a finire un torneo»): fino alla 1.3.13 il torneo cominciato con un'altra versione
       veniva chiuso qui senza punti. Ora resta: le regate fatte tengono i punti, quelle che mancano si corrono con la versione nuova. progress.torneo.ver resta la versione d'inizio.
       Una versione che cambia la forma di progress.torneo deve convertirlo qui */
    tor = progress.torneo || progress.torneoFine || null; torBozza = null;
    if (torRecupera()) nota = "La regata " + tor.ris.length + " è stata chiusa di colpo: " + (tor.ris[tor.ris.length - 1][0].fin === null ? "conta come ritiro." : "vale il tuo arrivo.");
    const S = progress.stagione;
    if (!tor && S && !S.fine) torBozza = torNuovo(S); // 1.2.36: la prossima tappa della stagione
    else if (!tor && finAttesa()) torBozza = torNuovoFinale(); /* 1.3.83: finita la stagione nazionale fra i primi 6, si apre la finale */
    if (!tor && !migDa() && (ivnChiusa(S) || ivnUltima(S))){ stMostra(nota, !!S.fine); releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal(); return; } /* 1.4.92: l'inverno, o il Coach prima dell'ultima tappa */
    torMostra(nota);
  }
  function torTabella(T, nomi){ // la classifica della serie finora, come tabella
    const ris = torRisV(T), k = ris.length, cl = torSerie(ris); /* voce 126: nella finale con l'amico anche la sua riga */
    return `<table class="tor"><thead><tr><th></th><th>Barca</th>${T.ris.map((r, j) => `<th>R${j + 1}</th>`).join("")}<th>Totale</th></tr></thead><tbody>${cl.map((x, n) =>
        `<tr class="${x.i ? "" : "me"}"><td>${n + 1}°</td><td>${nomi[x.i]}</td>${x.p.map((v, j) => { const o = ris[j][x.i], c = o.attesa ? "–" : (o.dsq ? "Sq" : fmtPt(v)) + (o.pp ? "*" : "") + (o.fin === null && !o.dsq ? "°" : "");
          return `<td>${j === x.sc ? "(" + c + ")" : c}</td>`; }).join("")}<td><b>${fmtPt(x.tot)}</b></td></tr>`).join("")}</tbody></table>
        <p class="tor-leg">* penalità sul punteggio · ° non arrivata o ritirata · Sq squalificata, giri non fatti (${ris[0].length + 1} punti)${T.amico ? " · – in attesa del file dell'amico (per ora conta come non arrivato)" : ""} · ${torN(T) >= TOR_N ? "fra parentesi lo scarto" + (k < TOR_N ? ", che conta dopo la quarta regata" : "") : "con " + (torN(T) === 2 ? "due" : "tre") + " regate niente scarto"}</p>`;
  }
  // ---- allenamento (1.3.51, voce 36, docs/PROPOSTA-ALLENAMENTO.md): una regata sola, fatta come una del torneo ----
  /* Un torneo di una regata che non entra in progress.torneo: stesso vento, cono, regole e rivali; si scelgono percorso, penalità, barche e livello. Salva solo il record del tempo per
     percorso e barche (4 chiavi ra.…) e progress.done.ra: niente storico dei rivali, meriti, stagione o punti di Deriva. Dalla 1.4.70 le scelte si salvano (js/avvio.js), tranne i rivali scelti per nome.
     1.3.55 (voce 83): allSel.chi = i nomi scelti dal giocatore; i posti che restano vanno ai sorteggiati (allen.sorte) */
  let allen = null, allFio = false; /* allFio (F2.2): il riquadro aperto dal livello Fiocco, tutti con la barca a due; record a parte («rf.…»), niente progress.done.ra */
  const allSel = { tri: false, giri: false, sei: false, esp: false, chi: [], vento: "caso", giorn: "caso", n: null, guida: "oggi", prot: "no" }; /* n (1.4.64): barche in acqua scelte nel menu' («4»-«24»); null = come prima, 4 o 6 da «sei» */
  /* 1.4.40 (Ale, 14 dic 2026): nell'allenamento si scelgono la forza del vento e la giornata. «a caso» = come prima, nessun numero a caso in piu'; il vento leggero
     pesca 6-8 nodi solo quando lo si sceglie. Con una scelta diversa da «a caso» il tempo non vale per il record. Col vento leggero la giornata «mare» diventa «leggero» (giornataPesca) */
  /* 1.4.64 (Ale, 21 dic 2026: «la possibilità di fare regate di allenamento sia deriva che fiocco con più barche di 6, intanto vediamo com'è»): barche in acqua fino a 24
     (col Fiocco da 6) e la guida dei rivali della voce 214 come scelta, «guardano tutte», che non vale per il record (la sua conferma non è passata: docs/PROPOSTA-VOCE-214.md) */
  const allNb = () => allSel.n ? +allSel.n : allSel.sei || allFio ? 6 : 4, allNav = () => (allFio ? Math.max(6, allNb()) : allNb()) - 1;
  const ALL_SCELTE2 = [["n", "Barche in acqua", [["4", "4"], ["6", "6"], ["8", "8"], ["12", "12"], ["16", "16"], ["24", "24"]]], ["guida", "Guida dei rivali", [["oggi", "di oggi"], ["tutte", "guardano tutte (prova)"]]], ["prot", "Protesta", [["no", "spenta"], ["si", "accesa (prova)"]]], ["vento", "Vento", [["caso", "a caso"], ["leggero", "leggero"], ["10", "10 nodi"], ["12", "12 nodi"]]], ["giorn", "Giornata", [["caso", "a caso"], ["oggi", "oscilla"], ["gira", "gira"], ["mare", "mare"], ["terra", "terra"]]]];
  const ALL_PROT = "Dopo un contatto decidi tu: P per protestare, G per accettare la penalità. Chi ha torto e non l'accetta è squalificato dalla giuria all'arrivo. Un rivale costretto a scansarsi può protestare contro di te. Semplificazioni: niente udienza, chi ha ragione contro di te protesta sempre, e un rivale che ha torto accetta subito."; /* 1.4.89 (voce 223) */
  const ALL_NO_N = "Il Fiocco ha almeno 6 barche in acqua";
  const ALL_NO = "Col vento leggero la giornata di mare non c'è: il vento leggero ha la sua giornata, che cambia direzione spesso";
  const allNo = (k, v) => (k === "n" && v === "4" && allFio) || (k === "giorn" && v === "mare" && allSel.vento === "leggero") || (k === "vento" && v === "leggero" && allSel.giorn === "mare"); /* 1.4.41 (Ale, 14 dic): le combinazioni che non esistono non si scelgono */
  const allScelto = () => allSel.vento !== "caso" || allSel.giorn !== "caso" || allSel.guida !== "oggi" || allSel.prot === "si";
  const ALL_SCELTE_TUTTE = [["tri", "Percorso", "bastone", "triangolo"], ["giri", "Penalità", "sul punteggio", "giri"], ["sei", "Barche in acqua", "4", "6"], ["esp", "Rivali", "principianti", "esperti"]];
  const allScelte = () => (MISTI === false ? ALL_SCELTE_TUTTE : ALL_SCELTE_TUTTE.slice(0, 3)).filter(r => r[0] !== "sei"); /* 1.4.64: le barche sono una riga di ALL_SCELTE2 */ /* col Fiocco sempre sei barche (Ale, 20 dic 2026) */ /* 1.4.42 (voce 186): il livello non si sceglie più */
  const allKey = (tri, nBarche, fio) => (fio ? "rf." : "ra.") + (tri ? "t" : "b") + nBarche;
  const allRecord = () => [false, true].flatMap(t => [4, 6, 8, 12, 16, 24].map(n => [t, n])).filter(([t, n]) => progress.best[allKey(t, n)]).length;
  function allNuovo(){ // nuovi rivali e nuovo vento; percorso e penalità si cambiano senza risorteggiare
    const T = torNuovo(null, allNav(), MISTI === false ? (allSel.esp ? "esperti" : "principianti") : "misti"); /* 1.4.42 (voce 186, Ale: «non una opzione, che sia così e basta») */
    T.all = true; T.fio = allFio; T.n = 1; T.regate = [T.regate[0]]; T.tws0 = T.regate[0].tws; T.sorte = T.av; return allScelti(T);
  }
  function allScelti(T){ // mette in acqua i rivali scelti, senza toccare il vento: chi c'era già resta com'è (1.4.15: il carattere è della persona); senza scelte nessun numero a caso
    const n = T.sorte.length, v = [...T.av, ...T.sorte];
    allSel.chi = allSel.chi.slice(0, n); // da 6 a 4 barche restano i primi tre
    const nomi = [...allSel.chi, ...T.sorte.map(a => a.nome).filter(x => !allSel.chi.includes(x))].slice(0, n);
    const lib = T.sorte.map(a => a.liv); nomi.forEach(nome => { const c = v.find(a => a.nome === nome), i = c ? lib.indexOf(c.liv) : -1; if (i >= 0) lib.splice(i, 1); }); /* 1.4.44 (voce 196): i livelli lasciati liberi da chi esce, per chi entra scelto a mano */
    T.av = nomi.map((nome, k) =>
      { const c = v.find(a => a.nome === nome), lv = c ? c.liv : T.liv === "misti" ? (lib.length ? lib.shift() : livMisti(1)[0]) : MISTI && T.liv === MISTI && T.av.some(a => a.liv) ? MISTI : null;
        return { nome, ai: c ? c.ai : aiTratti(lv || T.liv, rivaleTr(nome)), char: rivaleCar(nome), ...(lv ? { liv: lv } : {}) }; }); /* 1.4.15 (voce 167 A): il carattere è della persona, non del posto; 1.4.42: il livello del rivale resta suo finché resta in acqua */
    return T;
  }
  function allApri(fio){ allFio = fio === true; allen = allNuovo(); allMostra(); }
  function allMostra(){
    if (allSel.vento === "leggero" && !allen.twsL) allen.twsL = 6 + Math.floor(Math.random() * 3);
    if (allSel.vento === "caso" && allSel.giorn === "mare" && allen.tws0 <= 8 && !allen.twsM) allen.twsM = Math.random() < 0.5 ? 10 : 12; /* 1.4.41 (Ale): «mare» col vento leggero non esiste, il sorteggio lo evita */
    Object.assign(allen.regate[0], { tri: allSel.tri, giri: allSel.giri, tws: allSel.vento === "caso" ? (allSel.giorn === "mare" && allen.tws0 <= 8 ? allen.twsM : allen.tws0) : allSel.vento === "leggero" ? allen.twsL : +allSel.vento, giorn: allSel.giorn === "caso" ? undefined : allSel.giorn, scelto: allScelto(), v214: allSel.guida === "tutte", prot: allSel.prot === "si" });
    const best = progress.best[allKey(allSel.tri, allen.av.length + 1, allen.fio)], chiudi = () => $("torDlg").close();
    const righe = allScelte().map(([k, nome, a, b]) => `<div class="all-riga"><span>${nome}</span><div class="seg">${[a, b].map((t, j) => `<button data-all="${k}" data-v="${j}" aria-pressed="${allSel[k] === !!j}">${t}</button>`).join("")}</div></div>`).join("")
      + ALL_SCELTE2.map(([k, nome, L]) => `<div class="all-riga"${k === "prot" ? ` title="${ALL_PROT}"` : ""}><span>${nome}</span><div class="seg">${L.map(([v, t]) => `<button data-all2="${k}" data-v="${v}" aria-pressed="${(k === "n" ? String(allNav() + 1) : allSel[k]) === v}"${allNo(k, v) ? ` disabled title="${k === "n" ? ALL_NO_N : ALL_NO}"` : ""}>${t}</button>`).join("")}</div></div>`).join("");
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">${allen.fio ? "Regata del Fiocco" : "Allenamento"}</h2><span></span></div>
      <p>${allen.fio ? "Tutti con la barca a due. " : ""}${allen.fio ? "Una regata sola." : "Una regata sola, come quelle del torneo: stesso vento, stesse regole."} Non entra in nessuna classifica.</p>${righe}
      <p>Vento di ${allen.regate[0].tws} nodi${allSel.vento === "caso" ? ", sorteggiato" : ""}. Avversari${allSel.chi.length ? " (" + (allSel.chi.length === allen.av.length ? "scelti da te" : allSel.chi.length === 1 ? "il primo scelto da te" : "i primi " + allSel.chi.length + " scelti da te") + ")" : ""}: ${allen.av.length > 5 ? allen.av.length + (allen.av.some(a => a.liv) ? ", " + allen.av.filter(a => a.liv === "esperti").length + " esperti e " + allen.av.filter(a => a.liv !== "esperti").length + " principianti" : "") + " (nomi e barche in «I rivali»)" /* 1.4.64: oltre 6 barche l'elenco non ci sta */ : allen.av.map((a, i) => avNomeBarca(allen, i) + (a.liv ? " (" + (a.liv === "esperti" ? "esperto" : "principiante") + ")" : "")).join(", ")}.${allen.av.some(a => a.liv) ? " Esperti e principianti escono a sorte, come in una flotta vera." : ""}${allen.fio && allen.av.length + 1 === N216 && allSel.guida === "tutte" ? " Semplificazione: a più di 30 metri da te, un rivale che frena per evitare un altro rallenta più in fretta di una barca vera." : "" /* voce 216: aiuto dichiarato */}</p>
      <p class="tor-leg" id="allRec">${best ? "Il tuo record con questo percorso e queste barche: " + fmtTime(best) + "." : "Nessun record ancora con questo percorso e queste barche."} Un tempo con penalità sul punteggio${allScelto() ? ", o con vento, giornata o guida dei rivali scelti o la protesta accesa," : ""} non vale per il record.</p>
      <div class="row"><button class="primary" id="allGo">Corri la regata</button><button id="allScegli">Scegli i rivali</button><button id="torRivali">I rivali</button><button id="allMenu">Chiudi</button></div>`;
    $("torBody").querySelectorAll("[data-all]").forEach(b => b.onclick = () => { const k = b.dataset.all, v = b.dataset.v === "1"; if (allSel[k] === v) return;
      allSel[k] = v; if (k === "sei" || k === "esp") allen = allNuovo(); allMostra(); $("torBody").querySelector(`[data-all="${k}"][data-v="${+v}"]`).focus(); });
    $("torBody").querySelectorAll("[data-all2]").forEach(b => b.onclick = () => { const k = b.getAttribute("data-all2"), v = b.dataset.v; if ((k === "n" ? String(allNav() + 1) : allSel[k]) === v) return; /* 1.4.64: il pulsante gia' premuto non risorteggia */
      allSel[k] = v; if (k === "n"){ allSel.sei = +v >= 6; allen = allNuovo(); } allMostra(); $("torBody").querySelector(`[data-all2="${k}"][data-v="${v}"]`).focus(); }); /* 1.4.64: con un altro numero di barche nuovi rivali, come prima fra 4 e 6 */
    $("allScegli").onclick = () => allScegliMostra();
    $("torRivali").onclick = () => torSchedeMostra(allen, "");
    $("allMenu").onclick = chiudi;
    $("allGo").onclick = () => { chiudi(); openItem(["r", "a"]); };
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
  function allScegliMostra(fuoco){ // 1.3.55: l'elenco dei 20; fuoco: il nome appena toccato
    const n = allen.sorte.length, pieno = allSel.chi.length === n;
    const gruppo = (tit, lista) => `<div><h3>${tit}</h3>${lista.map(([nome]) => { const j = allSel.chi.indexOf(nome);
      return `<button data-chi="${nome}" title="${storiaDi(nome)}" aria-pressed="${j >= 0}"${pieno && j < 0 ? " disabled" : ""}>${nome}${j >= 0 ? " (" + COLORI_BARCA[j] + ")" : ""}</button>`; }).join("")}</div>`;
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Scegli i rivali</h2><span id="allConta">${allSel.chi.length} di ${n}</span></div>
      <p class="tor-leg">Tocca i nomi, fino a ${n === 5 ? "cinque" : n === 3 ? "tre" : Math.min(n, 20)}. I posti che lasci liberi si sorteggiano. ${diaSi() ? "I rivali del secondo gruppo" : "I nazionali"} sono in media più forti; ${MISTI === false ? "principianti o esperti vale per tutti" : "esperto o principiante esce a sorte per ognuno"}.</p>
      <div class="all-chi">${gruppo(diaSi() ? "Primo gruppo" : "Zonale", RIVALI_ZONALE)}${gruppo(diaSi() ? "Secondo gruppo" : "Nazionale", RIVALI_NAZIONALE)}</div>
      <div class="row"><button class="primary" id="allFatto">Fatto</button><button id="allSorte"${allSel.chi.length ? "" : " disabled"}>Tutti a sorte</button></div>`;
    $("torBody").querySelectorAll("[data-chi]").forEach(b => b.onclick = () => { const c = b.dataset.chi;
      allSel.chi = allSel.chi.includes(c) ? allSel.chi.filter(x => x !== c) : [...allSel.chi, c]; allScelti(allen); allScegliMostra(c); });
    $("allFatto").onclick = () => { allMostra(); $("allScegli").focus(); };
    $("allSorte").onclick = () => { allSel.chi = []; allScelti(allen); allScegliMostra(); };
    (fuoco ? $("torBody").querySelector(`[data-chi="${fuoco}"]`) : $("allFatto")).focus();
  }
  function allArrivo(){ // il giocatore ha finito: risultato come nel torneo, e il record del tempo
    const me = R.boats[0], n = R.boats.length, bk = allKey(R.tri, n, R.fiocco), prev = progress.best[bk], tot = me.fin !== null ? Math.round(me.fin) : 0;
    const p = torPunti(R.boats.map(b => ({ fin: b.fin !== null && !b.dsq ? b.fin : null, pp: b.pp || 0 })))[0], pt = R.fiocco ? "" : " In un torneo: " + fmtPt(p) + (p === 1 ? " punto." : " punti.");
    const posto = 1 + R.boats.filter(b => !b.me && b.fin !== null && !b.dsq && b.fin < me.fin).length, scelto = !!(tor && tor.regate[0] && tor.regate[0].scelto), vale = me.fin !== null && !me.dsq && !me.pp && !scelto, nuovo = vale && (!prev || tot < prev);
    if (nuovo) progress.best[bk] = tot;
    R.recNuovo = nuovo && !!prev; if (!R.fiocco) progress.done.ra = true; saveProgress();
    $("rDone").hidden = false; $("hint").hidden = true;
    $("rDoneText").textContent = me.dsq ? (me.dsqProt ? "Squalificato dalla giuria: avevi torto e non hai accettato la penalità (regola 60.5)." : "Squalificato: non hai fatto i giri di penalità (regole 44.2 e 60.5).") + pt + " Il tempo non vale per il record."
      : me.fin === null ? "Non sei arrivato entro la finestra d'arrivo." + pt
      : posto + "° su " + n + " in " + fmtTime(tot) + "." + (me.pp ? penFrase(posto) : R.need ? " Giri di penalità fatti: " + R.need + "." : "") + pt
        + (me.pp ? " Con una penalità sul punteggio il tempo non vale per il record." : scelto ? " Con vento, giornata o guida dei rivali scelti o la protesta accesa il tempo non vale per il record." : nuovo && prev ? " Nuovo record!" : prev ? " Record: " + fmtTime(prev) + "." : "");
  }

  // ---- schede dei rivali (1.2.30, docs/PROPOSTA-SCHEDA-RIVALI.md): solo fatti dei risultati del torneo, memoria solo mostrata ----
  // Dati per regata dentro tor.ris (l, b, x, c); un torneo salvato senza questi campi si apre con le caselle vuote. Niente numeri casuali, la guida non cambia.
  const torPosArrivo = (r, i) => r[i].fin === null || r[i].dsq ? 0 : 1 + r.filter(x => x.fin !== null && !x.dsq && x.fin < r[i].fin).length;
  const torDavanti = (a, m) => a === undefined ? null : m === undefined ? true : a < m; // il rivale prima del giocatore? null = dato non registrato
  function torFatti(T, i){
    return T.ris.map(r => ({ pos: torPosArrivo(r, i), fuori: !!r[i].x, part: r[i].x ? null : torDavanti(r[i].l, r[0].l), boa: torDavanti(r[i].b, r[0].b), c: r[i].c || "" }));
  }
  const torRegate = n => n === 1 ? "1 regata" : n + " regate";
  /* 1.3.37 (voce 74, passo 1, docs/PROPOSTA-STORICO-RIVALI.md): lo storico dei rivali con nome, dentro progress.rivali[nome].st, solo mostrato. Si aggiorna una volta per regata
     (torChiudi, protetto da R.torOk); legge il risultato appena entrato in tor.ris, non usa numeri casuali e non cambia la guida: la regata è identica */
  const STO_CAMPI = ["n", "dav", "die", "pDav", "pDie", "fuori", "cont", "cS", "cT", "eCPre", "eCDopo", "eCBoa", "eOcs", "eZzPre", "eZz"]; /* e… (1.4.1, voce 114 A): i contatori degli errori, 0 nei salvataggi di prima */
  function stoAgg(T, k){
    const r = T.ris[k]; if (!r) return;
    T.av.forEach((a, n) => { if (!a.nome || !r[n + 1]) return;
      const g = progress.rivali || (progress.rivali = {}), e = g[a.nome] || (g[a.nome] = {}), st = e.st || (e.st = {}), x = r[n + 1], rp = torPosArrivo(r, n + 1), mp = torPosArrivo(r, 0);
      for (const c of STO_CAMPI) st[c] = st[c] || 0;
      st.n++;
      if (rp && (!mp || rp < mp)) st.dav++; else if (mp && (!rp || rp > mp)) st.die++;
      if (x.x) st.fuori++; else { const d = torDavanti(x.l, r[0].l); if (d === true) st.pDav++; else if (d === false) st.pDie++; }
      if (x.c){ st.cont++; if (x.c.includes("s")) st.cS++; if (x.c.includes("t")) st.cT++; }
      if (x.e){ st.eCPre += x.e.cPre || 0; st.eCDopo += x.e.cDopo || 0; st.eCBoa += x.e.cBoa || 0; st.eOcs += x.e.ocs || 0; st.eZzPre += x.e.zzPre || 0; st.eZz += x.e.zz || 0; } });
  }
  /* la frase della scheda; "" se non c'è nulla (rivale senza nome, nessuna regata). Conta solo le regate corse da questa versione in poi (dalla 1.3.37) */
  function stoRiga(nome){
    const st = nome && progress.rivali && progress.rivali[nome] && progress.rivali[nome].st; if (!st || !st.n) return "";
    const cont = st.cont ? `contatti con te in ${torRegate(st.cont)} (colpa sua in ${st.cS}, colpa tua in ${st.cT})` : "nessun contatto con te";
    return `Storico, ${torRegate(st.n)} insieme: all'arrivo davanti a te ${st.dav} ${st.dav === 1 ? "volta" : "volte"}, dietro di te ${st.die}; ${cont}${st.fuori ? `; fuori linea alla partenza ${st.fuori} ${st.fuori === 1 ? "volta" : "volte"}` : ""}.`;
  }
  /* 1.3.38 (voce 74, passo 2 a, via di Ale del 22 novembre 2026): la frase del Coach prima del via. Il rivale in acqua con più regate in cui ti ha toccato con colpa sua (st.cS),
     se sono almeno STO_SOGLIA (di Ale); a parità il primo nell'ordine delle barche. "" se nessuno. Solo testo: la guida non cambia, niente numeri a caso */
  const STO_SOGLIA = 2, STO_T = -150;
  function stoFrase(T){
    let m = -1, v = 0;
    T.av.forEach((a, n) => { const st = a.nome && progress.rivali && progress.rivali[a.nome] && progress.rivali[a.nome].st, c = st ? st.cS || 0 : 0;
      if (c >= STO_SOGLIA && c > v){ m = n; v = c; } });
    return m < 0 ? "" : `${T.av[m].nome}, barca ${COLORI_BARCA[m]}: in ${v} regate ti ha toccato con colpa sua. Tieni d'occhio la sua barca.`;
  }

  function torFrase(nome, v, si, no){ // v: elenco true/false/null; con una sola regata «una volta», da 2 «in X regate su Y» (soglia nostra, ipotesi)
    const d = v.filter(x => x !== null), n = d.filter(x => x).length;
    if (!d.length) return "";
    if (d.length === 1) return `<li>${nome}: ${d[0] ? si : no} una volta</li>`;
    return `<li>${nome}: ${si} in ${torRegate(n)} su ${d.length}</li>`;
  }
  function torSchedeMostra(T, nota){
    const k = T.ris.length;
    const cella = (v, si, no) => v === null ? "–" : v ? si : no;
    const schede = T.av.map((a0, n) => { const l = FLEET_LOOK[n];
      const i = n + 1, f = torFatti(T, i), a = T.av[n];
      const riga = (tit, g) => `<tr><td>${tit}</td>${f.map(x => `<td>${g(x)}</td>`).join("")}</tr>`;
      const S = progress.stagione, cl = T.st !== undefined && S && S.tappe.some(stFatta) ? stClassifica(S) : null, pc = cl ? cl.findIndex(x => x.id === a.nome) : -1; // 1.2.36
      const sto = stoRiga(a.nome), nome = avNome(T, n), storia = a.nome ? storiaDi(a.nome) + " · barca " + COLORI_BARCA[n] + (pc >= 0 ? " · nel circuito " + (pc + 1) + "° con " + cl[pc].tot + " punti" : "") + (a.nome === albCampione() ? " · campione in carica della finale" : "") : "";
      const tab = `<table class="tor"><thead><tr><th>${a.nome ? cognome(a.nome) : l.name}</th>${f.map((x, j) => `<th>R${j + 1}</th>`).join("")}</tr></thead><tbody>
        ${riga("Arrivo", x => x.pos ? x.pos + "°" : "non arr.")}${riga("Partenza", x => x.fuori ? "fuori linea" : cella(x.part, "davanti", "dietro"))}
        ${riga("Boa 1", x => cella(x.boa, "davanti", "dietro"))}${riga("Contatto", x => x.c ? (x.c.includes("t") ? "colpa tua" : "") + (x.c.includes("t") && x.c.includes("s") ? " e " : "") + (x.c.includes("s") ? "colpa sua" : "") : "–")}</tbody></table>`;
      const fuori = f.filter(x => x.fuori).length, tocc = f.filter(x => x.c).length, colpaSua = f.filter(x => x.c.includes("s")).length, colpaTua = f.filter(x => x.c.includes("t")).length;
      const frasi = torFrase("Partenza", f.map(x => x.fuori ? null : x.part), "davanti a te", "dietro di te") + (fuori ? `<li>Partenza: fuori linea in ${torRegate(fuori)} su ${f.length}</li>` : "")
        + torFrase("Boa 1", f.map(x => x.boa), "davanti a te", "dietro di te")
        + `<li>Contatti con te: ${tocc ? `${torRegate(tocc)} su ${f.length} (colpa sua in ${colpaSua}, colpa tua in ${colpaTua})` : "nessuno"}</li>`;
      return `<div class="tor-sch"${n === torSchedaN ? "" : " hidden"}><h3>${nome}</h3>${storia ? `<p class="tor-storia">${storia}</p>` : ""}${sto ? `<p class="tor-storia">${sto}</p>` : ""}<p class="tor-tratti">${trattiRighe(a.ai, a.char)}</p>${k ? tab + `<ul>${frasi}</ul>` : "<p>Ancora nessuna regata insieme.</p>"}</div>`;
    }).join("");
    // una scheda per volta (13 nov: le tre insieme non stanno nei 650 px di altezza), coi pulsanti dei tre colori
    const linguette = T.av.map((l, n) => `<button class="tor-ling${n === torSchedaN ? " primary" : ""}" data-n="${n}">${T.av.length > AV_N && T.av[n].nome ? cognome(T.av[n].nome) : avNome(T, n)}</button>`).join(""); // 1.2.38: con 5 rivali solo il cognome, se no i pulsanti vanno su due righe
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">I rivali</h2><span>${k ? "dopo la regata " + k + " di " + torN(tor) : "prima della prima regata"}</span></div>
      <p class="tor-leg">Solo fatti visti in queste regate, non giudizi: davanti o dietro sono rispetto a te. – vuol dire dato non registrato. Carattere, partenza e bolina sono quelli veri, dichiarati prima del torneo.</p>
      <div class="row tor-lings">${linguette}</div>${schede}<div class="row"><button class="primary" id="torIndietro">Indietro</button></div>`;
    $("torBody").querySelectorAll(".tor-ling").forEach(b => b.onclick = () => { torSchedaN = +b.dataset.n; torSchedeMostra(T, nota); });
    $("torIndietro").onclick = () => T.all ? allMostra() : torMostra(nota);
  }
  let torSchedaN = 0; // la scheda aperta (0 Rossa, 1 Verde, 2 Blu); resta quella finché la pagina è aperta
  let torBozza = null; // 1.2.35: il torneo proposto prima di cominciare resta lo stesso andando e tornando da «I rivali»; torApri ne fa sempre uno nuovo
  function torPercheMostra(T, nota){ /* 1.4.20: i motivi dei quattro premi (1.4.19) in una schermata a parte: nella classifica finale non stavano nei 650 px */
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Premi del torneo</h2></div>
      <p class="st-p" id="bacPerche">${T.fine.perche.join("<br>")}</p><div class="row"><button class="primary" id="torIndietro">Indietro</button></div>`;
    $("torIndietro").onclick = () => torMostra(nota);
  }
  function torMostra(nota){
    if (!tor && migDa()){ migMostra(nota); return; } /* 1.4.98: prima della finale; 1.5.2: dopo la terza tappa */
    const T = tor || torBozza || (torBozza = torNuovo()), k = T.ris.length, inGioco = mode === "race"; if (T.fine && progress.torneoFine){ delete progress.torneoFine; saveProgress(); if (!inGioco) showMenu(); } /* 1.4.93: vista; il menu sotto non deve dire ancora «guarda la classifica» */
    posDecidi(T); /* 1.5.2: chi ha il posto di questa tappa */
    if (nuoChiede(T)){ nuoMostra(T, nota); return; } /* 1.4.97 */
    sfDecidi(T); if (contoChiede(T)){ contoMostra(T, nota); return; } /* 1.5.1 */
    if (lisAperta(T)){ lisMostra(T, nota); return; } /* 1.5.4 */
    if (posAperto(T)){ posMostra(T, nota); return; } /* 1.5.2 */
    const fa = T.amico, nomi = [escH(mioNome()), ...T.av.map((l, i) => avNome(T, i)), ...(fa ? [escH(fa.nome) + " (fantasma)"] : [])], car = T.av.map((a, i) => avNomeBarca(T, i)).join(", ");
    const chiPrimo = j => fa.primo[j] === fa.io ? "tu" : escH(fa.nome), aspetta = fa && !T.fine && (k < torN(T) ? !finPuoi(T, k) : finAttende(T)); /* voce 126 */
    const testaAm = fa ? `<p><b>La finale del circuito, ${FIN_POSTO}, con ${escH(fa.nome)}</b> e i 4 rivali meglio piazzati. L'amico è un fantasma: si vede e basta, niente contatti né precedenze. Corre per primo: ${T.regate.map((g, j) => "R" + (j + 1) + " " + chiPrimo(j)).join(", ")}; vale la regata di chi corre per secondo. Ognuno ha il suo vento.</p>` : "";
    const notaFin = fa && T.fine && !finPrimo(T, torN(T) - 1) ? `<p class="manca">Ora manda il file a ${escH(fa.nome)} con «Salva per l'amico»: la sua finale si chiude col tuo file.</p>` : ""; /* voce 126 (Ale): chi corre per secondo l'ultima regata vede la fine per primo */
    const notaAm = aspetta ? `<p class="manca">${k < torN(T) ? "La regata " + (k + 1) + " la corre prima " + escH(fa.nome) + ": carica il suo file." : "Manca il file di " + escH(fa.nome) + " con la sua regata 4: classifica provvisoria."}${k ? " Il tuo file mandalo prima: «Salva per l'amico»." : ""}</p>` : "";
    const btnAm = fa ? `<button id="finSalva">Salva per l'amico</button><button id="finCarica">Carica il file dell'amico</button><input type="file" id="finFileIn" accept=".json,application/json" hidden>` : "";
    const tab = k ? torTabella(T, nomi) : "";
    const S = progress.stagione, inSt = T.st !== undefined && S, tp = inSt ? S.tappe[T.st] : null; // 1.2.36: il torneo è una tappa della stagione
    const fine = T.fine ? `<p class="score">${T.fine.pos}° su ${nomi.length}</p>${T.finale ? `<p><b>${T.fine.pos === 1 ? "Hai vinto la finale del circuito." : "Finale del circuito: " + T.fine.pos + "° posto."}</b>${spAttivo() && progress.sponsor && progress.sponsor.offerte.length ? " Le offerte degli sponsor sono arrivate: «Lo sponsor»." : ""}</p><p class="tor-leg" id="finAlbo">${albTesto()}</p>` : ""}${fa ? "" : `<p>${modo === "carriera" ? "Meriti di Competizione del torneo: " + T.fine.mer + "." : "Nel gioco libero il torneo non dà meriti."}`}${tp && stFatta(tp) ? ` Nella tappa sei ${stOrdine(S, tp).indexOf("*") + 1}° su ${stOrdine(S, tp).length} della flotta del circuito: la classifica è in «Il circuito».` : ""}${tp && S.fine && !stNaz(S) && S.fine.pos <= 3 && spAttivo() ? " <b>Stagione finita fra i primi 3: diritto al nazionale.</b>" /* 1.4.94: prima lo diceva «Deriva superata» */ : ""}${fa ? "" : "</p>"}` : ""; /* 1.3.93: nella finale con l'amico (sempre gioco libero) niente frase sui meriti, fa posto a «Nuovo in bacheca» */
    const testaSt = inSt && !k ? `<p><b>Stagione, tappa ${T.st + 1} di ${ST_N}: ${tp.posto}.</b> Corri nella batteria ${ST_BAT[(tp.col || [0])[0]]}; ${stNaz(S) ? (S.codice ? "l'altra è quella dell'amico e corre" : "l'altra corre") : "le altre " + (S.codice ? "sono quella dell'amico e una" : "due") + " corrono"} lo stesso giorno e conta${stNaz(S) ? "" : "no"} per la classifica del circuito${stCircNome(S)}.</p>${ivnObiettivo(S) ? `<p><b>${ivnObiettivo(S)}</b></p>` : ""}${lisSopra(T)}` : "";
    const testaFin = T.finale && !k ? `<p><b>La finale del circuito, ${FIN_POSTO}.</b> ${progress.finaleRivali && progress.finaleRivali.length === 5 ? "I primi sei del " + (diaSi() ? "circuito" : "nazionale") + ", tu compreso" : "Tu e i cinque rivali " + (diaSi() ? "" : "nazionali ") + "con più doti"}: un solo torneo, tutti in acqua.${finAttesa() ? (spAttivo() ? " Le offerte degli sponsor arrivano dopo la finale; ritirarsi vale il 6° posto." : " Ritirarsi vale il 6° posto.") : modo === "carriera" ? " Il diritto vale una volta: ritirarsi la chiude." : ""}</p>${albTesto() ? `<p class="tor-leg" id="finAlbo">${albTesto()}</p>` : ""}` : ""; // 1.3.7; 1.3.54: l'albo
    const testa = !k ? testaSt + (fa ? testaAm : testaFin) + `<p>${torN(T) === 2 ? "Due" : torN(T) === 3 ? "Tre" : "Quattro"} regate contro gli stessi ${T.av.length === 5 ? "cinque" : "tre"} avversari${nuoDi() && T.av.some(a => a.nome === NUO && a.liv && a.liv !== T.liv) ? "" : ` (${T.liv})`}: ${car}. Chi sono e come vanno: pulsante «I rivali». ${T.finale && diaSi() || inSt && lisRighe(T).length ? "" /* 1.5.4: anche con la frase di una storia; 1.5.3: con certi rivali e l'albo d'oro la finale usciva di 8-10 px in Firefox */ : "Il vento è quello di un campo di regata vero, con raffiche e salti insieme. "}${T.regate.map((g, j) => (j + 1) + ") " + torFormato(T, j)).join("; ")}.</p>
      ${torN(T) === 2 ? `<p>Punti: 1 al primo, 2 al secondo e così via, ${nomi.length + 1} a chi non arriva o si ritira; niente scarto, vince chi ne ha meno. Un contatto con colpa vale ${penPt(T)} in più. Se esci a regata iniziata, quella regata vale come ritirata.</p>` /* 1.5.1: nella tappa corta, con l'obiettivo e la riga di Lunardi, mancavano 16 px */ : `<p>Punti come nel regolamento di regata: 1 al primo, 2 al secondo e così via, ${nomi.length + 1} a chi non arriva o si ritira; ${torN(T) >= TOR_N ? "dopo la quarta regata la peggiore si scarta" : "con tre regate niente scarto"}. Vince chi ha meno punti. Nelle regate 1 e 2 un contatto con colpa vale ${penPt(T)} in più; ${torN(T) >= TOR_N ? "nelle 3 e 4" : "nella 3"} costa due giri, e chi arriva senza averli fatti è squalificato. ${T.finale && diaSi() ? "Se" : "Il torneo si salva dopo ogni regata: se"} esci o chiudi la pagina a regata iniziata, quella regata vale come ritirata.</p>`}`
      : T.fine || k >= torN(T) ? "" : `<p>Prossima: ${torNome(k)}.</p>${posRiga(T)}`; /* voce 126: finale con l'amico, tutte corse ma non ancora chiusa */
    const sei = !tor && !inSt && !T.finale && modo === "libero" ? ` <span class="tor-sei">Barche in acqua: <button id="torN4" class="btn${T.av.length === AV_N ? " primary" : ""}">4</button> <button id="torN6" class="btn${T.av.length > AV_N ? " primary" : ""}">6, di prova</button></span>` : ""; // 1.2.38 (PROPOSTA-NAZIONALE, passo 1)
    const nomeIn = !k && !T.fine && !fa && !(inSt && lisRighe(T).length) /* 1.5.4: con la frase di una storia fa posto; il nome si scrive nelle altre tappe */ ? `<p class="tor-nome"><label for="torNomeIn">Il tuo nome in classifica (facoltativo):</label> <input id="torNomeIn" type="text" maxlength="20" autocomplete="off" placeholder="Tu" value="${escH(nomeGet())}">${sei}</p>` : ""; // 1.2.33 (§13-14)
    const stBtn = (inSt || T.finale && finAttesa() ? `<button id="stCirc">Il circuito</button>` : !tor && !(S && !S.fine) && !T.finale ? `<button id="stCirc">Stagione (${ST_N} tappe)</button>` : "")
      + (!tor && !inSt && !T.finale && !T.fine && finAperta() || T.fine && inSt && finAttesa() ? `<button id="finApri">${inSt && migDa() ? "Avanti" : finAttesa() ? "Corri la finale" : "La finale"}</button>` : "") // 1.3.7; 1.3.83: subito dopo l'ultima tappa
      + (T.fine && inSt && !S.fine && migDa() ? `<button id="migVai">Avanti</button>` : "") /* 1.5.2 */
      + (T.finale && T.fine && spAttivo() ? `<button id="finSp">Lo sponsor</button>` : "")
      + (T.fine && (inSt || T.finale) && ivnChiusa(S) ? `<button id="invApri">${migDa() ? "Avanti" : "L'inverno"}</button>` : ""); /* 1.4.92 */ /* 1.3.83: le offerte arrivate dopo la finale */
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">${inSt ? "Tappa " + (T.st + 1) + " di " + ST_N : T.finale ? "La finale" : "Torneo"}</h2><span>${fa ? "codice " + escH(fa.codice) + (T.fine || k ? " · " : "") : ""}${T.fine ? "finito" + (T.fine.perche && T.fine.perche.length ? ` · <button id="torPerche" style="all:unset;cursor:pointer;text-decoration:underline">Premi: perché?</button>` : "") : k ? "dopo la regata " + k + " di " + torN(T) : ""}</span></div>
      ${nota ? `<p class="manca">${nota}</p>` : ""}${fine}${lisFine(T)}${T.fine && T.fine.nuovi && T.fine.nuovi.length ? `<p class="st-p" id="bacNuovi"><b>Nuovo in bacheca:</b> ${T.fine.nuovi.join("; ")}.</p>` : ""}${notaFin}${notaAm}${testa}${nomeIn}${tab}
      <div class="row">${T.fine ? `<button class="primary" id="torMenu">Torna al menu</button><button id="torRivali">I rivali</button>${stBtn}${btnAm}${fa ? "" : `<button id="torBac">Bacheca</button>`}`
        : `${aspetta ? btnAm : `<button class="primary" id="torGo">${k ? "Corri la regata " + (k + 1) : inSt ? "Inizia la tappa" : "Inizia il torneo"}</button>${btnAm}`}${tor || T.finale && finAttesa() ? `<button id="torRit">Ritirati dal${inSt ? "la tappa" : " torneo"}</button>` : ""}<button id="torRivali">I rivali</button>${stBtn}${!tor && !fa ? `<button id="torBac">Bacheca</button>` : ""}${T.finale && !tor && !fa && modo === "libero" ? `<button id="finAmico">Con un amico</button>` : ""}<button id="torMenu">${inGioco ? "Menu" : "Chiudi"}</button>`}</div>`;
    const chiudi = () => $("torDlg").close();
    $("torMenu").onclick = () => { if (inGioco && !torEsciOk()) return; chiudi(); if (T.fine) tor = null; if (inGioco || T.fine) showMenu(); };
    if ($("torRivali")) $("torRivali").onclick = () => torSchedeMostra(T, nota);
    if ($("torPerche")) $("torPerche").onclick = () => torPercheMostra(T, nota); /* 1.4.20 */
    if ($("torBac")) $("torBac").onclick = () => bacMostra(() => torMostra(nota)); /* voce 128 */
    if ($("finSalva")) $("finSalva").onclick = () => finSalva(finFile(T), fa); /* voce 126 */
    if ($("finCarica")){ const inp = $("finFileIn"); $("finCarica").onclick = () => inp.click();
      inp.onchange = () => { const f = inp.files[0]; if (!f) return; const r = new FileReader();
        r.onload = () => { const e = finCarica(T, String(r.result)); if (!e && !tor){ tor = progress.torneo = T; torBozza = null; saveProgress(); } torMostra(e || "File dell'amico caricato."); }; r.readAsText(f); }; }
    if ($("stCirc")) $("stCirc").onclick = () => stMostra(nota, !inSt && !(T.finale && finAttesa())); /* 1.3.83: dalla finale, la stagione appena finita */
    if ($("finApri")) $("finApri").onclick = () => { if (T.fine) tor = null; torBozza = torNuovoFinale(); torMostra(nota); }; // 1.3.7
    if ($("migVai")) $("migVai").onclick = () => { tor = null; torApri(); }; /* 1.5.2 */
    if ($("invApri")) $("invApri").onclick = () => { tor = null; torBozza = null; stMostra("", true); }; /* 1.4.92 */
    if ($("finSp")) $("finSp").onclick = () => spMostra(() => torMostra(nota)); /* 1.3.83 */
    if ($("finAmico")) $("finAmico").onclick = () => stAmicoMostra(nota, "", () => torMostra(nota)); /* 1.3.93 (Ale): dalla finale del gioco libero, «Codice per la finale» */
    if ($("torNomeIn")) $("torNomeIn").oninput = e => nomeSet(e.target.value);
    if ($("torN4")) $("torN4").onclick = () => { if (T.av.length !== AV_N){ torBozza = torNuovo(null, AV_N); torMostra(nota); } };
    if ($("torN6")) $("torN6").onclick = () => { if (T.av.length !== 5){ torBozza = torNuovo(null, 5); torMostra(nota); } };
    if ($("torGo")) $("torGo").onclick = () => { nuoVista(T); if (!tor){ tor = progress.torneo = T; saveProgress(); } torBozza = null; chiudi(); openItem(["r", "t"]); };
    if ($("torRit")) $("torRit").onclick = () => { if (!confirm(inSt ? "Ritirarti dalla tappa? Nel circuito sei ultimo di questa tappa." : T.finale && finAttesa() ? "Ritirarti dalla finale? Sei 6° e la finale la vince uno degli altri cinque" + (spAttivo() ? "; poi arrivano le offerte degli sponsor." : ".") : T.finale && modo === "carriera" ? "Ritirarti dalla finale? Il diritto si chiude." : "Ritirarti dal torneo? Il torneo non conta: niente punti e niente piazzamento.")) return;
      diaLascia(T); /* 1.4.90: il diario */
      if (T.finale && finAttesa()){ finNumeri(T.av.map(a => a.nome), FIN_POSTI); finChiudiSp(); } /* 1.3.83: lasciata vale 6° */
      if (T.finale && modo === "carriera") delete progress.finale; // 1.3.7
      delete progress.torneo; tor = null; bacNuove = []; if (inSt) stChiudiTappa(null); const det = inSt ? lisDetta(S, T.st) : ""; /* 1.5.4 */ saveProgress(); chiudi(); showMenu();
      if (bacNuove.length || det){ const v = [det, bacNuove.length ? "Nuovo in bacheca: " + bacNuove.join("; ") + "." : ""].filter(x => x).join(" "); torApri(); stMostra("", false, v); } }; /* 1.4.93: ritirandosi dall'ultima tappa si può essere lo stesso sul podio del circuito */
    releaseKeys(); $("torDlg").showModal();
  }
  $("rTor").onclick = () => { if (tor && tor.tp){ const n = stagTp(tor.tp); showMenu(); n ? torApri() : tpApri(); return; } rivChiudi(); torChiudi(); torMostra(); };
  $("rRet").onclick = () => { const me = R && R.boats[0];
    if (!me || !R.tor || R.phase === "done" || !confirm("Ritirarti da questa regata? Prendi " + (R.boats.length + 1 + (tor && tor.amico && R.tor ? 1 : 0)) + " punti, come chi non arriva.")) return;
    me.dnf = me.ret = true; };

  // ---- stagione del circuito zonale (1.2.36, docs/PROPOSTA-STAGIONE-ZONALE.md) e nazionale (1.2.39, docs/PROPOSTA-NAZIONALE.md) ----
  // 4 tappe; ogni tappa è un torneo con i 3 rivali della tua batteria. Le altre batterie corrono «a numeri»: ordine estratto uno per volta col peso
  // e^(ST_B·forza) (Plackett-Luce), forza = dote +1, media 0, difetto −1 in partenza e in bolina; tu 0. I 4 posti usciti per la tua batteria si riempiono
  // nell'ordine vero del torneo. ST_B tarato sui semi 1-10 (fermata 2), confermato sui semi 11-20. Punti = posto nella tappa, nessuno scarto.
  // Batterie sorteggiate all'inizio, nella tua prima chi non hai ancora incontrato. Solo classifica e racconto: la guida dei rivali non cambia.
  // 1.2.37, con un amico (Lucio dodicesimo): tutto esce da un codice (sorteggio fisso, stRnd), anche il gruppo dei rivali (S.gruppo). "*" sei tu, "@" l'amico;
  // nel codice e nei file chi crea è "A" e chi entra "B". Si salva solo l'ordine vero della propria batteria (t.mio) e quello dell'amico (S.amico.tappe):
  // l'ordine della tappa si ricalcola ogni volta (stOrdine), con lo stesso sorteggio nelle due pagine.
  const ST_N = 4, ST_B = 0.2, ST_POSTI = ["Lago delle Ginestre", "Golfo dei Gabbiani", "Baia del Faro", "Isola dei Pini"], ST_BAT = ["gialla", "bianca", "arancione"]; // posti inventati
  const ST_ALFA = "0123456789ABCDEFGHJKMNPQRSTVWXYZ", ST_TIPO = "scuola-di-vela-stagione";
  /* 1.3.16 (docs/PROPOSTA-STAGIONE-FILE.md): la forma della stagione con un amico, scritta nei file al posto della versione del gioco (i file senza forma valgono 1).
     Chi cambia il modo in cui un codice diventa tappe, venti, batterie e rivali (stNuova con cod, RIVALI_ZONALE, TRATTI, ST_POSTI, stRnd) deve alzarla: i file vecchi
     saranno rifiutati invece di dare classifiche diverse nelle due pagine. Dalla 1.2.37 alla 1.3.16 la forma non è cambiata. */
  const ST_FORMA = 1;
  // 1.2.39 (docs/PROPOSTA-NAZIONALE.md, passo 2): il circuito nazionale, S.circ = "naz" (senza circ è lo zonale, anche nelle stagioni salvate prima).
  // 12 regatanti: tu, i 10 nazionali e il primo degli altri dell'ultimo zonale finito (progress.zonalePrimo); due batterie da 6, la tua corre il torneo a 6 barche.
  // Con un amico solo lo zonale. In carriera il nazionale si apre col diritto (progress.nazionale); i primi 3 del nazionale hanno il diritto alla finale, solo scritto.
  const ST_POSTI_NAZ = ["Lago dei Tre Venti", "Golfo delle Meduse", "Capo delle Rondini", "Porto dei Velai"]; // inventati
  const stNaz = S => !!S && S.circ === "naz";
  const stCircNome = S => S.corta || diaSi() ? "" : stNaz(S) ? " nazionale" : " zonale"; /* 1.4.95: con lo spazio davanti; nella prova niente, neanche per una stagione cominciata prima: la stagione è una sola */
  const stNazAperto = () => modo !== "carriera" || diaSi() /* 1.4.92: nella prova si corre il nazionale, senza sponsor */ || !!(progress.sponsor && progress.sponsor.c && progress.sponsor.c.circ === "naz"); // N9: nel gioco libero sempre (principio 2); 1.3.9: in carriera con un contratto nazionale (prima: col diritto)
  const stZonAperto = () => modo !== "carriera" || !diaSi() && !(progress.sponsor && progress.sponsor.c && progress.sponsor.c.circ === "naz"); // 1.3.9: lo sponsor decide il circuito
  function stDodicesimo(){ // il primo degli altri dell'ultimo zonale finito; se non c'è, il rivale zonale con più doti (a parità, il primo di un sorteggio)
    const S = progress.stagione;
    if (diaSi() && progress.diario && progress.diario.dod) return progress.diario.dod; /* 1.4.92: l'anno dopo gli iscritti sono gli stessi; 1.4.97: anche dopo uno zonale finito */
    if (S && S.fine && !stNaz(S)){ const x = stClassifica(S).find(x => x.id !== "*" && x.id !== "@"); if (x) return x.id; }
    if (progress.zonalePrimo) return progress.zonalePrimo;
    const m = RIVALI_ZONALE.map(r => r[0]);
    for (let i = m.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [m[i], m[j]] = [m[j], m[i]]; }
    return m.reduce((a, b) => stForza(b) > stForza(a) ? b : a);
  }
  const stFatta = t => !!(t.ord || t.mio);
  const stTappa = S => S.tappe.find(t => !stFatta(t)); // la prossima tappa da correre
  const stForza = (id, S) => id === "*" || id === "@" ? 0 : (S && S.gruppo ? S.gruppo[id] : rivaleTr(id)).reduce((a, v) => a + 1 - v, 0);
  function stRnd(seme, k){ let s = (seme ^ Math.imul(k, 0x9E3779B9)) | 0; // lo stesso generatore dei collaudi (mulberry32)
    return () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function stEstrai(ids, S, rnd = Math.random){
    const w = ids.map(id => Math.exp(ST_B * stForza(id, S))), idx = ids.map((_, i) => i), o = [];
    while (idx.length){ let r = rnd() * idx.reduce((a, i) => a + w[i], 0), k = 0; for (; k < idx.length - 1; k++){ r -= w[idx[k]]; if (r < 0) break; } o.push(ids[idx.splice(k, 1)[0]]); }
    return o;
  }
  const stRiempi = (o, bat, vero) => o.map((id, p) => bat.includes(id) ? p : -1).filter(p => p >= 0).forEach((p, j) => { o[p] = vero[j]; });
  const stCodice = (seme, liv, circ) => Array.from({ length: 6 }, (_, i) => ST_ALFA[(seme >>> (25 - 5 * i)) & 31]).join("") + "-" + (liv === "esperti" ? "E" : "P") + (circ === "naz" ? "N" : circ === "fin" ? "F" : ""); /* voce 126: N = nazionale con un amico, F = solo la finale con un amico (gioco libero) */
  function stLeggiCodice(txt){ // { seme, liv } oppure null; voce 126: col nazionale anche circ: "naz"
    const m = String(txt || "").toUpperCase().replace(/[\s_]/g, "").replace(/O/g, "0").replace(/[IL]/g, "1").match(/^([0-9A-Z]{6})-?([EP])([NF]?)$/);
    if (!m || [...m[1]].some(c => !ST_ALFA.includes(c))) return null;
    return Object.assign({ seme: [...m[1]].reduce((a, c) => a * 32 + ST_ALFA.indexOf(c), 0), liv: m[2] === "E" ? "esperti" : "principianti" }, m[3] ? { circ: m[3] === "N" ? "naz" : "fin" } : {});
  }
  function stNuova(cod, circ){ // cod: { seme, liv, io: "A" | "B" } per la stagione con un amico (1.2.37); circ: "naz" per il nazionale (1.2.39, solo senza cod)
    if (!cod && circ === "naz"){
      const liv = opt.aiLevel === "nessuno" ? "principianti" : opt.aiLevel, visti = {};
      const mescola = a => { for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
      RIVALI_NAZIONALE.forEach(([n]) => rivaleTr(n));
      const nomi = [...RIVALI_NAZIONALE.map(r => r[0]), stDodicesimo()];
      const tappe = ST_POSTI_NAZ.map(posto => {
        const m = mescola(nomi.slice()).sort((a, b) => (visti[a] || 0) - (visti[b] || 0)), mia = m.slice(0, 5);
        mia.forEach(n => { visti[n] = (visti[n] || 0) + 1; });
        return { posto, tws: Math.random() < 0.5 ? 10 : 12, bat: [["*", ...mia], m.slice(5)] };
      });
      return { ver: VERSIONE, circ: "naz", liv, tappe };
    }
    if (!cod){
      const liv = opt.aiLevel === "nessuno" ? "principianti" : opt.aiLevel, visti = {};
      const mescola = a => { for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
      RIVALI_ZONALE.forEach(([n]) => rivaleTr(n)); // il gruppo dei rivali c'è prima delle batterie
      const tappe = ST_POSTI.map(posto => {
        const m = mescola(RIVALI_ZONALE.map(r => r[0])).sort((a, b) => (visti[a] || 0) - (visti[b] || 0)), mia = m.slice(0, 3), resto = m.slice(3);
        mia.forEach(n => { visti[n] = (visti[n] || 0) + 1; });
        return { posto, tws: Math.random() < 0.5 ? 10 : 12, bat: [["*", ...mia], resto.slice(0, 4), resto.slice(4)] };
      });
      return { ver: VERSIONE, liv, tappe, ritiri: true }; // ritiri: dalla 1.3.5 le tappe lasciate sono segnate (t.rit); dalla 1.4.94 il gioco non lo legge più
    }
    if (cod.circ === "naz") return stNuovaNazAmico(cod);
    const rnd = stRnd(cod.seme, 1), nomi = RIVALI_ZONALE.map(r => r[0]), vA = {}, vB = {};
    const mescola = a => { for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const col = TRATTI.map(() => mescola([0, 0, 0, 1, 1, 1, 1, 2, 2, 2])), gruppo = {};
    nomi.forEach((n, i) => { gruppo[n] = col.map(c => c[i]); });
    const altro = cod.io === "A" ? "B" : "A", loc = id => id === cod.io ? "*" : id === altro ? "@" : id;
    const tappe = ST_POSTI.map(posto => {
      const m = mescola(nomi.slice()).sort((a, b) => (vA[a] || 0) - (vA[b] || 0)), a = m.slice(0, 3), r = m.slice(3).sort((x, y) => (vB[x] || 0) - (vB[y] || 0)), b = r.slice(0, 3);
      a.forEach(n => { vA[n] = (vA[n] || 0) + 1; }); b.forEach(n => { vB[n] = (vB[n] || 0) + 1; });
      const can = [["A", ...a], ["B", ...b], r.slice(3)], mio = cod.io === "A" ? 0 : 1;
      return { posto, tws: rnd() < 0.5 ? 10 : 12, bat: [can[mio], can[1 - mio], can[2]].map(x => x.map(loc)), col: mio ? [1, 0, 2] : [0, 1, 2] };
    });
    return { ver: VERSIONE, ritiri: true, liv: cod.liv, codice: stCodice(cod.seme, cod.liv), seme: cod.seme, io: cod.io, gruppo, canon: ["A", "B", ...nomi].map(loc), tappe };
  }
  /* voce 126 (docs/PROPOSTA-VOCE-126.md, parte 1): il nazionale con un amico, come lo zonale col codice (stesso generatore, stesse doti dal codice): 12 regatanti,
     tu, l'amico e i 10 nazionali, due batterie da 6 (tu con 5, l'amico con gli altri 5), batterie nuove a ogni tappa. Solo nel gioco libero */
  function stNuovaNazAmico(cod){
    const rnd = stRnd(cod.seme, 1), nomi = RIVALI_NAZIONALE.map(r => r[0]), vA = {};
    const mescola = a => { for (let i = a.length - 1; i > 0; i--){ const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const col = TRATTI.map(() => mescola(MIX_NAZIONALE.slice())), gruppo = {};
    nomi.forEach((n, i) => { gruppo[n] = col.map(c => c[i]); });
    const altro = cod.io === "A" ? "B" : "A", loc = id => id === cod.io ? "*" : id === altro ? "@" : id;
    const tappe = ST_POSTI_NAZ.map(posto => {
      const m = mescola(nomi.slice()).sort((a, b) => (vA[a] || 0) - (vA[b] || 0)), a = m.slice(0, 5), b = m.slice(5);
      a.forEach(n => { vA[n] = (vA[n] || 0) + 1; });
      const can = [["A", ...a], ["B", ...b]], mio = cod.io === "A" ? 0 : 1;
      return { posto, tws: rnd() < 0.5 ? 10 : 12, bat: [can[mio], can[1 - mio]].map(x => x.map(loc)), col: mio ? [1, 0] : [0, 1] };
    });
    return { ver: VERSIONE, circ: "naz", ritiri: true, liv: cod.liv, codice: stCodice(cod.seme, cod.liv, "naz"), seme: cod.seme, io: cod.io, gruppo, canon: ["A", "B", ...nomi].map(loc), tappe };
  }
  function stOrdine(S, t){ // l'ordine di arrivo della tappa (null se non l'hai ancora corsa); con l'amico senza file: lui «in attesa», fuori dall'ordine
    if (t.ord || !t.mio) return t.ord || null;
    const j = S.tappe.indexOf(t), am = S.amico && S.amico.tappe[j], o = stEstrai(S.canon.filter(id => am || id !== "@"), S, stRnd(S.seme, 100 + j));
    stRiempi(o, t.bat[0], t.mio); if (am) stRiempi(o, t.bat[1], am);
    return o;
  }
  function stChiudiTappa(T){ // T: il torneo finito della tappa; null se ti sei ritirato (ultimo della tappa; con l'amico ultimo della batteria)
    const S = progress.stagione, tp = S && stTappa(S);
    if (!tp) return;
    if (S.codice){
      tp.mio = T ? (() => { const nomi = ["*", ...T.av.map(a => a.nome)]; return torSerie(T.ris).map(x => nomi[x.i]); })() : [...tp.bat[0].slice(1), "*"];
    } else {
      let o = stEstrai(tp.bat.flat());
      if (T){ const nomi = ["*", ...T.av.map(a => a.nome)]; stRiempi(o, tp.bat[0], torSerie(T.ris).map(x => nomi[x.i])); }
      else o = [...o.filter(id => id !== "*"), "*"];
      tp.ord = o;
    }
    if (!T) tp.rit = true; // 1.3.5: la tappa lasciata; le stagioni salvate prima non lo dicono
    else if (!stNaz(S)){ const io = stOrdine(S, tp).indexOf("*") + 1; if (io > 0) progress.derivaTappa = Math.min(progress.derivaTappa || 99, io); } // il miglior posto in una tappa dello zonale
    if (T){ tp.cont = {};
      T.av.forEach((a, n) => { const c = T.ris.map(r => r[n + 1].c || ""), k = c.filter(x => x).length;
        if (k) tp.cont[a.nome] = { n: k, s: c.filter(x => x.includes("s")).length, t: c.filter(x => x.includes("t")).length }; }); }
    sfTappa(S, S.tappe.indexOf(tp)); /* 1.5.1 */ lisTappa(S, S.tappe.indexOf(tp), T); /* 1.5.4 */
    if (S.tappe.filter(stFatta).length === ST_N - 1) migChiudi(S, stClassifica(S)); /* 1.5.2 */
    if (!stTappa(S)){
      const cl = stClassifica(S), pos = cl.findIndex(x => x.id === "*") + 1, naz = stNaz(S), chiave = naz ? "nazionaleFatto" : "stagioneFatta", old = progress[chiave];
      S.fine = { pos }; migChiudi(S, cl); /* 1.4.98 */
      progress[chiave] = { pos: old ? Math.min(old.pos, pos) : pos };
      if (naz){ if (pos <= FIN_POSTI) progress.finale = true; progress.finaleRivali = cl.filter(x => x.id !== "*" && x.id !== "@").slice(0, 5).map(x => x.id); /* voce 126: l'amico non e' un rivale */ // diritto alla finale (dalla 1.3.7 si corre) e i 5 rivali meglio piazzati
        if (modo === "carriera"){ if (pos <= FIN_POSTI) progress.finaleSp = true; else S.fine.finV = finNumeri(cl.slice(0, FIN_POSTI).map(x => x.id), null); } } /* 1.3.83: in carriera la finale subito, o a numeri senza di te */
      else { if (pos <= 3) progress.nazionale = true; // diritto al nazionale (1.2.39: in carriera lo apre)
        const x = cl.find(x => x.id !== "*" && x.id !== "@"); if (x) progress.zonalePrimo = x.id; } // il dodicesimo del nazionale
      if (!(naz && progress.finaleSp)) spFineStagione(S, false); // 1.3.9: lo sponsor; 1.3.83: dopo la finale (finChiudiSp)
    }
    const nb = bacStagione(S); if (T && T.fine) T.fine.nuovi = [...nb, ...(T.fine.nuovi || [])]; /* voce 128; 1.4.93: le coppe dette nella finestra di fine tappa, prima dei premi */
    saveProgress();
  }
  // [{ id, p, tot, manca }] dal primo; p: posto per tappa (null = in attesa). Prima chi ha tutte le tappe; parità: più piazzamenti migliori, poi l'ultima tappa (A8 di F15)
  function stClassifica(S){
    const ord = S.tappe.filter(stFatta).map(t => stOrdine(S, t)), migliori = x => x.p.slice().sort((u, v) => u - v);
    return S.tappe[0].bat.flat().map(id => { const p = ord.map(o => o.includes(id) ? o.indexOf(id) + 1 : null);
      return { id, p, tot: p.reduce((a, v) => a + (v || 0), 0), manca: p.includes(null) }; }).sort((a, b) => {
      if (a.manca !== b.manca) return a.manca ? 1 : -1;
      if (a.tot !== b.tot) return a.tot - b.tot;
      const ma = migliori(a), mb = migliori(b);
      for (let k = 0; k < ma.length; k++) if (ma[k] !== mb[k]) return ma[k] - mb[k];
      for (let k = a.p.length - 1; k >= 0; k--) if (a.p[k] !== b.p[k]) return a.p[k] - b.p[k];
      return 0;
    });
  }
  const stNome = (id, S) => id === "*" ? escH(mioNome()) : id === "@" ? escH((S && S.amico && S.amico.nome) || "Il tuo amico") : id;
  // al massimo tre frasi, su fatti contati (fermata 2): bestia nera, contatti, lotta per il primo posto, in forma, sempre davanti
  function stFrasi(S){
    const ord = S.tappe.filter(stFatta).map(t => stOrdine(S, t)), n = ord.length, cl = stClassifica(S), riv = cl.map(x => x.id).filter(id => id !== "*"), out = [], N = id => stNome(id, S);
    const davanti = (a, b) => ord.filter(o => o.includes(a) && o.includes(b) && o.indexOf(a) < o.indexOf(b)).length;
    if (n >= 2){ const x = riv.find(id => davanti(id, "*") === n); if (x) out.push(`La tua bestia nera: ${N(x)}, davanti a te in ${n} tappe su ${n}.`); }
    const tocchi = riv.map(id => [id, S.tappe.filter(stFatta).reduce((a, t) => { const q = (t.cont || {})[id]; return q ? { n: a.n + q.n, s: a.s + q.s, t: a.t + q.t } : a; }, { n: 0, s: 0, t: 0 })])
      .filter(([, c]) => c.n >= 2).sort((a, b) => b[1].n - a[1].n);
    if (tocchi.length){ const [x, c] = tocchi[0]; out.push(`Con ${N(x)} ti sei toccato in ${c.n} regate: colpa sua in ${c.s}, tua in ${c.t}.`); }
    if (n >= 2 && !cl[1].manca && cl[1].tot - cl[0].tot <= 2){
      const d = cl[1].tot - cl[0].tot, dd = d ? d + (d > 1 ? " punti" : " punto") + " fra " : "pari punti, ";
      const io = cl[0].id === "*" || cl[1].id === "*", altro = cl[0].id === "*" ? cl[1].id : cl[0].id;
      out.push(io ? `Tu e ${N(altro)} vi giocate il primo posto del circuito: ${d ? dd + "voi" : "pari punti"}.` : `${N(cl[0].id)} e ${N(cl[1].id)} si giocano il primo posto del circuito: ${d ? dd + "loro" : "pari punti"}.`);
    }
    if (n >= 3){ const x = riv.find(id => ord.slice(-3).every(o => o.includes(id) && o.indexOf(id) < 3)); if (x) out.push(`${N(x)} è in forma: tre podi di fila.`); }
    if (n >= 2){ const x = riv.find(id => davanti("*", id) === n); if (x) out.push(`Sei sempre arrivato davanti a ${N(x)}: ${n} tappe su ${n}.`); }
    return out.slice(0, 3);
  }
  const stVincitori = (S, tp) => { const o = stOrdine(S, tp), col = tp.col || [0, 1, 2];
    return tp.bat.map((b, i) => `batteria ${ST_BAT[col[i]]}${i ? i === 1 && S.codice ? " (dell'amico)" : "" : " (la tua)"}: ${i === 1 && S.codice && !o.includes("@") ? "in attesa" : stNome(o.find(id => b.includes(id)), S)}`).join(" · "); };
  // il file per l'amico (1.2.37): nel file "A" e "B" al posto di "*" e "@", così vale uguale nelle due pagine
  function stFile(S){
    const can = id => id === "*" ? S.io : id;
    return JSON.stringify({ tipo: ST_TIPO, ver: VERSIONE, forma: ST_FORMA, codice: S.codice, ruolo: S.io, nome: nomeGet().trim().slice(0, 20), tappe: S.tappe.map(t => t.mio ? t.mio.map(can) : null),
      rit: S.tappe.map((t, j) => t.rit ? j : -1).filter(j => j >= 0) }); /* 1.3.16: forma e tappe lasciate (per riprendere la stagione dal proprio file) */
  }
  function stCarica(S, testo){ // "" se il file è entrato, altrimenti il motivo per cui è rifiutato (la stagione non cambia)
    let f; try { f = JSON.parse(testo); } catch(e){ return "Il file non si legge: non è un risultato della stagione."; }
    if (!f || f.tipo !== ST_TIPO) return "Il file non è un risultato della stagione.";
    if ((f.forma ?? 1) !== ST_FORMA) return stFormaMsg(f); /* 1.3.16: prima si rifiutava ogni file di un'altra versione del gioco */
    if (f.codice !== S.codice) return "Il file è di un'altra stagione (codice " + escH(f.codice) + ").";
    const altro = S.io === "A" ? "B" : "A";
    if (f.ruolo !== altro) return "Questo è il tuo risultato, non quello dell'amico.";
    if (!Array.isArray(f.tappe) || f.tappe.length !== ST_N) return "Il file è rovinato.";
    const tappe = f.tappe.map((o, j) => { if (o === null) return null; const bat = S.tappe[j].bat[1].map(id => id === "@" ? altro : id);
      return Array.isArray(o) && o.length === bat.length && bat.every(id => o.includes(id)) ? o.map(id => id === altro ? "@" : id) : undefined; });
    if (tappe.includes(undefined)) return "File rovinato: un arrivo non torna con la batteria dell'amico.";
    S.amico = { nome: String(f.nome || "").slice(0, 20) || "Il tuo amico", tappe };
    bacStagione(S); /* voce 128: il circuito con l'amico entra in bacheca quando la classifica e' completa */
    saveProgress(); return "";
  }
  const stFormaMsg = f => "Il file è della versione " + escH(f.ver || "?") + ": da allora la stagione con un amico è cambiata e il file non vale più. Ricominciate con un codice nuovo.";
  function stRiprendi(testo){ /* 1.3.16: la stagione rifatta dal proprio file (codice e ruolo), con i propri arrivi; { S, n } oppure il motivo del rifiuto */
    let f; try { f = JSON.parse(testo); } catch(e){ return "Il file non si legge: non è un risultato della stagione."; }
    if (!f || f.tipo !== ST_TIPO) return "Il file non è un risultato della stagione.";
    if ((f.forma ?? 1) !== ST_FORMA) return stFormaMsg(f);
    const c = stLeggiCodice(f.codice);
    if (!c || stCodice(c.seme, c.liv, c.circ) !== f.codice || (f.ruolo !== "A" && f.ruolo !== "B") || !Array.isArray(f.tappe) || f.tappe.length !== ST_N) return "Il file è rovinato.";
    const n = f.tappe.findIndex(o => o === null), k = n < 0 ? ST_N : n;
    if (f.tappe.slice(k).some(o => o !== null)) return "Il file è rovinato.";
    if (!k) return "Nel file non c'è ancora nessuna tappa corsa: per ricominciare basta il codice " + escH(f.codice) + ".";
    if (k === ST_N) return "Nel file la stagione è finita: non c'è niente da riprendere.";
    if (c.circ === "fin") return "È un file della finale: si carica dalla finestra della finale.";
    if (c.circ === "naz" && modo === "carriera") return "È un file del nazionale: il nazionale con un amico si corre nel gioco libero.";
    const S = stNuova(Object.assign(c, { io: f.ruolo })), altro = f.ruolo === "A" ? "B" : "A";
    for (let j = 0; j < k; j++){ const o = f.tappe[j], bat = S.tappe[j].bat[0].map(id => id === "*" ? f.ruolo : id);
      if (!Array.isArray(o) || o.length !== bat.length || !bat.every(id => o.includes(id))) return "File rovinato: un arrivo non torna con la tua batteria.";
      S.tappe[j].mio = o.map(id => id === f.ruolo ? "*" : id === altro ? "@" : id); }
    if (Array.isArray(f.rit)) f.rit.forEach(j => { if (S.tappe[j] && S.tappe[j].mio) S.tappe[j].rit = true; });
    else S.ritiri = false; /* il file non dice le tappe lasciate */
    return { S, n: k, vecchio: !Array.isArray(f.rit) };
  }
  let stBozza = null; // la stagione proposta prima di cominciarla: resta la stessa finché la finestra è aperta
  let stCircScelto = "zon"; // 1.2.39: il circuito scelto per la stagione nuova
  let stBozzaModo = null; // la modalità (libero o carriera) in cui è nata stBozza
  function stMostra(nota, nuova, msg){ // nuova: dal pulsante «Stagione»: si propone una stagione nuova (quella finita resta salvata finché non se ne comincia un'altra)
    if (nuova && migDa()){ migMostra(nota); return; } /* 1.4.98: prima dell'inverno */
    if (nuova && stBozza && (stBozzaModo !== modo || stNaz(stBozza) && !stNazAperto())) stBozza = null; // 1.2.39: la proposta vale nella modalità in cui è nata (rivali e diritti sono separati)
    if (nuova && spAttivo()){ spMigra(); const cc = progress.sponsor && progress.sponsor.c; if (cc && stCircScelto !== cc.circ){ stCircScelto = cc.circ; stBozza = null; } } // 1.3.9: il circuito dello sponsor
    const S = nuova ? stBozza || (stBozzaModo = modo, stBozza = diaSi() ? ivnStagione() : stNuova(null, stCircScelto === "naz" && stNazAperto() ? "naz" : "zon")) : progress.stagione, am = !!S.codice, naz = stNaz(S);
    const fatte = S.tappe.filter(stFatta), k = fatte.length, n = S.tappe[0].bat.flat().length;
    const cl = k ? stClassifica(S) : [], pos = cl.findIndex(x => x.id === "*") + 1;
    const elenco = `<p>${S.tappe.map((t, j) => `${j + 1}) ${t.posto}, ${t.tws} nodi${LEGGERA && (!S.corta || ivnLeggera(S, j) >= 0) ? " (una regata 6-8)" : ""}: ${stFatta(t) ? `${stOrdine(S, t).indexOf("*") + 1}°` : "con " + t.bat[0].slice(1).join(", ")}`).join("<br>")}</p>`;
    const spiega = !nuova || k || S.corta && ivnAperto() /* 1.4.92: con la scelta da fare solo il riquadro del Coach, per i 650 px */ ? "" : am ? /* k con nuova: stagione ripresa dal file (1.3.16), la spiegazione non sta nei 650 px */ `<p>${naz ? "Nazionale" : "Stagione"} con un amico, livello ${S.liv}. ${S.io === "A" ? "Manda all'amico il codice <b>" + S.codice + "</b>: scrivendolo in «Ho un codice» avrà le stesse tappe, gli stessi venti e gli stessi rivali." : "Codice " + S.codice + "."} Siete in 12${naz ? " (voi due e i dieci nazionali)" : ""}: tu e l'amico correte ognuno nella sua batteria, quando volete; dopo ogni tappa vi mandate il file del risultato e la classifica del circuito vi mette insieme. Punti: 1 al primo, 12 all'ultimo.${naz ? " I primi 6 corrono la finale; se ci siete tutti e due, la correte insieme." : ""}</p>`
      : S.corta ? `<p>Quattro tappe da due regate, in 12, niente sponsor. Corri nella tua batteria da 6; l'ordine dell'altra è sorteggiato. Punti: 1 al primo, 12 all'ultimo, nessuno scarto. I primi 6 corrono la finale, quattro regate.</p>`
      : naz ? `<p>Quattro tappe, in 12: tu, dieci rivali nazionali, più forti di quelli dello zonale, e ${stNome(S.tappe[0].bat.flat().find(id => !RIVALI_NAZIONALE.some(r => r[0] === id) && id !== "*"), S)}, che viene dal tuo zonale. A ogni tappa due batterie da 6: tu corri nella tua un torneo di 4 regate contro 5 rivali; l'altra corre lo stesso giorno, ma il suo arrivo è sorteggiato (appena pesato dalle doti dei rivali): vero è solo l'ordine fra te e i tuoi 5 rivali. Punti: 1 al primo, 12 all'ultimo. I primi 6 corrono la finale${modo === "carriera" ? ", subito dopo l'ultima tappa" : ""}.</p>`
      : `<p>Quattro tappe. A ogni tappa la flotta del circuito, tu e 10 rivali, si divide in tre batterie: tu corri nella tua un torneo di 4 regate contro 3 rivali; le altre due corrono lo stesso giorno, ma il loro arrivo è sorteggiato (appena pesato dalle doti dei rivali): vero è solo l'ordine fra te e i tuoi 3 rivali. Il posto nella tappa vale i punti: 1 al primo, 11 all'ultimo. Dopo 4 tappe vince chi ne ha meno; i primi 3 hanno diritto al nazionale.</p>`;
    const tab = k ? `<table class="tor st"><thead><tr><th></th><th>Regatante</th>${S.corta ? "<th>Circolo</th>" : ""}${fatte.map((t, j) => `<th>T${j + 1}</th>`).join("")}<th>Totale</th></tr></thead><tbody>${cl.map((x, i) =>
      `<tr class="${x.id === "*" ? "me" : ""}"><td>${x.manca ? "" : i + 1 + "°"}</td><td>${stNome(x.id, S)}</td>${S.corta ? `<td>${TP_CIR[nuoCir(x.id)]}</td>` : ""}${x.p.map(v => `<td>${v === null ? "–" : v}</td>`).join("")}<td><b>${x.tot}</b></td></tr>`).join("")}</tbody></table>
      ${msg ? `<p class="manca st-p">${msg}</p>` : `<p class="tor-leg">Tappa ${k}, ${stVincitori(S, fatte[k - 1])}${cl.some(x => x.manca) ? " · – in attesa del file dell'amico" : ""}</p>`}` : ""; // il messaggio del file al posto dei vincitori: le 12 righe stanno nei 650 px
    const riq = nuova ? ivnInverno() : migDa() ? "" /* 1.5.2: prima i migliori */ : ivnUltima(S), ob = nuova || riq ? "" : ivnObiettivo(S); /* 1.4.92: il riquadro del Coach, al posto delle frasi */
    const frasi = k && !nuova && !riq ? stFrasi(S) : [];
    const fine = S.fine ? `<p class="st-p"><b>Stagione finita: ${pos}° su ${n}.</b> ${naz ? (pos <= FIN_POSTI ? (migDa() ? "Fra i primi 6: prima la regata dei migliori, poi la finale" : finAttesa() ? "Fra i primi 6: ora la finale, «Corri la finale»" + (spAttivo() ? "; le offerte degli sponsor arrivano dopo." : ".") : "Fra i primi 6: diritto alla finale. Si corre dal riquadro del torneo, «La finale».")
        : (S.fine.finV ? "La finale l'hanno corsa i primi 6: ha vinto " + stNome(S.fine.finV, S) + ". " : "") + "Per la finale bisogna finire fra i primi 6.")
      : diaSi() ? "" : pos <= 3 ? "Fra i primi 3: diritto al nazionale." + (spAttivo() ? " In carriera il nazionale si corre con uno sponsor nazionale: «Lo sponsor»." : "") : "Per il diritto al nazionale bisogna finire fra i primi 3."}</p>` : "";
    const spOff = modo === "carriera" && finAttesa() || nuova && ivnAperto() || spAttivo() && (progress.sponsor && progress.sponsor.offerte.length > 0); // 1.3.9: con offerte da scegliere la stagione non parte; 1.3.83: neanche prima della finale
    const scelta = nuova && !am && !S.corta ? `<div class="row st-circ"><span>Circuito:</span><button id="stZon"${naz ? "" : ' class="primary"'}${stZonAperto() ? "" : " disabled"}>Zonale</button><button id="stNaz"${naz ? ' class="primary"' : ""}${stNazAperto() ? "" : " disabled"}>Nazionale</button>${spOff ? (finAttesa() ? "<span>prima la finale</span>" : "<span>prima scegli lo sponsor</span>") : stNazAperto() ? (stZonAperto() ? "" : "<span>il tuo sponsor è nazionale</span>") : modo === "carriera" ? "<span>si apre con uno sponsor nazionale</span>" : "<span>si apre finendo fra i primi 3 di uno zonale</span>"}</div>` : ""; // 1.2.39
    const btnAm = am && !nuova ? `<button id="stSalva">Salva il mio risultato</button><button id="stCarica">Carica quello dell'amico</button><input type="file" id="stFileIn" accept=".json,application/json" hidden>${naz && S.fine && progress.finAmicoFile && progress.finAmicoFile.includes('"codice":"' + S.codice + '"') ? `<button id="stFinFile">File della finale</button>` : ""}` : ""; /* voce 126: il file della finale anche a finale chiusa */
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Il circuito${stCircNome(S)}</h2><span>${am && !nuova ? "codice " + S.codice + " · " : ""}${S.fine ? "stagione finita" : k ? "dopo la tappa " + k + " di " + ST_N : "stagione da cominciare"}</span></div>
      ${msg && !k ? `<p class="manca">${msg}</p>` : ""}${fine}${riq}${scelta}${spiega}${k ? tab : elenco}${frasi.length ? `<ul class="st-frasi">${frasi.map(f => `<li>${f}</li>`).join("")}</ul>` : ""}${k && !S.fine ? `<p class="tor-leg">Prossima: ${migDa() ? "la regata dei migliori." /* 1.5.2 */ : elenco.replace(/<\/?p>/g, "").split("<br>")[k]}</p>` : ""}${ob ? `<p class="tor-leg"><b>${ob}</b></p>` : ""}${nuova && ivnAperto() ? `<p class="tor-leg">Prima rispondi al Coach, poi si comincia.</p>` : ""}
      <div class="row">${nuova ? `<button class="primary" id="stInizia"${spOff ? " disabled" : ""}>Inizia la stagione</button>${am || naz && modo === "carriera" || spOff || !stZonAperto() ? "" : `<button id="stAmico">Con un amico</button>`}` : ""}<button${nuova ? "" : ` class="primary"`} id="stIndietro">${riq && !nuova ? "Vai alla tappa " + ST_N : nuova && ivnChiusa(progress.stagione) ? "Torna al menu" : "Indietro"}</button>${S.fine && naz && finAttesa() ? `<button id="stFinale">${migDa() ? "Avanti" : "Corri la finale"}</button>` : ""}${spAttivo() && !am ? `<button id="stSponsor">Lo sponsor</button>` : ""}${btnAm}${!nuova && !S.fine ? `<button id="stLascia">Lascia la stagione</button>` : ""}</div>`;
    ivnClic(() => stMostra(nota, nuova, msg)); /* 1.4.92 */
    $("stIndietro").onclick = () => { if (nuova && am) stBozza = null;
      if (nuova && ivnChiusa(progress.stagione)){ $("torDlg").close(); showMenu(); return; } /* 1.4.92: dall'inverno al menu */
      if (riq && tor && tor.fine){ tor = null; torBozza = torNuovo(S); } /* 1.4.92: dalla tappa 3 finita alla 4 */
      torMostra(nota); };
    if ($("stSponsor")) $("stSponsor").onclick = () => spMostra(() => stMostra(nota, nuova, msg)); // 1.3.9
    if ($("stFinale")) $("stFinale").onclick = () => { if (tor && tor.fine) tor = null; if (!tor) torBozza = torNuovoFinale(); torMostra(nota); }; /* 1.3.83 */
    if ($("stInizia")) $("stInizia").onclick = () => { if ((naz && !stNazAperto()) || (!naz && !stZonAperto()) || spOff) return; if (modo === "carriera") delete progress.finale; /* 1.3.7: il diritto vale per la finale subito dopo quel nazionale */ progress.stagione = S; stBozza = null; delete progress.torneo; tor = null; saveProgress(); torBozza = torNuovo(S); torMostra(nota); };
    if ($("stAmico")) $("stAmico").onclick = () => stAmicoMostra(nota);
    if ($("stZon")) $("stZon").onclick = () => { if (naz && stZonAperto()){ stCircScelto = "zon"; stBozza = null; stMostra(nota, true); } };
    if ($("stNaz")) $("stNaz").onclick = () => { if (!naz && stNazAperto()){ stCircScelto = "naz"; stBozza = null; stMostra(nota, true); } };
    if ($("stLascia")) $("stLascia").onclick = () => { if (!confirm("Lasciare la stagione? La classifica del circuito si perde; il torneo della tappa in corso non conta." + (spAttivo() && progress.sponsor && progress.sponsor.c ? " Per lo sponsor gli obiettivi di questa stagione sono mancati." : ""))) return;
      spFineStagione(S, true); // 1.3.9
      delete progress.stagione; delete progress.torneo; tor = null; torBozza = null; saveProgress(); torMostra(nota); };
    if ($("stFinFile")) $("stFinFile").onclick = () => { const f = JSON.parse(progress.finAmicoFile); finSalva(progress.finAmicoFile, { codice: f.codice, io: f.ruolo }); };
    if ($("stSalva")) $("stSalva").onclick = () => { const a = document.createElement("a"), u = URL.createObjectURL(new Blob([stFile(S)], { type: "application/json" }));
      a.href = u; a.download = "stagione-" + S.codice + "-" + S.io + ".json"; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 1000); };
    if ($("stCarica")) { const inp = $("stFileIn"); $("stCarica").onclick = () => inp.click();
      inp.onchange = () => { const f = inp.files[0]; if (!f) return; const r = new FileReader();
        r.onload = () => { const e = stCarica(S, String(r.result)); stMostra(nota, false, e || "Risultato dell'amico caricato." + (bacNuove.length ? " Nuovo in bacheca: " + bacNuove.join("; ") + "." : "")); }; r.readAsText(f); }; }
  }
  // ---- sponsor a contratto (1.3.9, tappa 4, docs/PROPOSTA-SPONSOR.md; via di Ale del 15 novembre 2026; solo carriera) ----
  // Gradini 1-4 (1-2 zonale, 3-4 nazionale); un contratto: sponsor, gradino, circuito, durata 1 o 2 stagioni, 1-2 obiettivi verificabili sui dati della stagione
  // (posto finale entro N, un podio di tappa, nessuna tappa lasciata, davanti a un rivale nominato). Con 2 stagioni gli obiettivi sono più facili (il primo
  // soltanto, e il posto SP_FACILE più in basso). Fine contratto: tutti gli obiettivi in ogni stagione → rinnovo e gradino sopra; in parte → stesso gradino; nessuno →
  // gradino sotto (mai sotto l'1). Sempre almeno 2 offerte, almeno una zonale. Prima stagione senza sponsor: primi 3 → gradini 2 e 3, altrimenti 1 e 2.
  // Primi 3 del nazionale: l'offerta del Fiocco, solo scritta (il livello non c'è). In carriera il nazionale si corre solo con un contratto nazionale; i
  // salvataggi col diritto già preso partono con un'offerta del gradino 3. Giudizio leggero dopo ogni tappa (Ale, 15 nov sera): una riga per obiettivo, coi numeri;
  // niente «fiducia» che sale e scende. Nomi inventati, cercati uno per uno il 15 novembre (PROPOSTA-SPONSOR.md, Esito). Numeri: ipotesi nostre.
  const SP_NOMI = [null, ["Ferramenta del Molo Nuovo", "Oleificio Capo Sereno"], ["Corderia del Faro Vecchio", "Cartiera di Valle Ventosa"],
    ["Cantiere Due Delfini", "Trasporti Maestrale Blu"], ["Cantiere Tre Gabbiani", "Vetreria Isola Chiara"]];
  const SP_FACILE = 1; // posti in più con un contratto di 2 stagioni. Prima stesura 2: «entro il 10° del nazionale» raggiunto l'83% delle volte, sopra l'80% di S3 (15 nov notte)
  const SP_GRADINO = [null, "zonale piccolo", "zonale", "nazionale", "nazionale grande"], SP_CIRC = [null, "zon", "zon", "naz", "naz"];
  const spAttivo = () => modo === "carriera" && !diaSi(); /* 1.4.92: niente sponsor nella carriera di prova */
  const spDati = () => progress.sponsor || (progress.sponsor = { c: null, offerte: [], storia: [] });
  function spObiettivi(g, durata, rnd = Math.random){
    const davanti = () => ({ t: "davanti", r: RIVALI_ZONALE[Math.floor(rnd() * RIVALI_ZONALE.length)][0] });
    const O = g === 1 ? [{ t: "ritiri" }, { t: "podio" }] : g === 2 ? [{ t: "posto", n: 5 }, davanti()] : g === 3 ? [{ t: "posto", n: 8 }, { t: "ritiri" }] : [{ t: "posto", n: 5 }, { t: "podio" }];
    if (durata === 2) return [O[0].t === "posto" ? { t: "posto", n: O[0].n + SP_FACILE } : O[0]];
    return O;
  }
  /* 1.3.75 (Ale, 27 nov): il rivale da battere corre per lo sponsor concorrente, l'altro dello stesso gradino (spConcorrente): così l'obiettivo ha un motivo */
  const spConcorrente = (g, nome) => SP_NOMI[g].find(n => n !== nome) || null;
  const spConObiettivi = (o) => ({ ...o, ob: o.ob.map(x => x.t === "davanti" ? { ...x, sp: spConcorrente(o.g, o.nome) } : x) });
  const spOfferta = (g, durata, k = 0, rinnovo = false) => spConObiettivi({ g, circ: SP_CIRC[g], nome: SP_NOMI[g][k], durata, ob: spObiettivi(g, durata), rinnovo });
  function spOfferteDa(gradini, rinnovoDi){ // gradini in ordine; sempre almeno 2 offerte e almeno una zonale
    const o = gradini.map(g => g === rinnovoDi?.g ? spRinnovo(rinnovoDi) : spOfferta(g, 1));
    if (o.length < 2) o.push(spOfferta(o[0].g, 2, 1));
    if (!o.some(x => x.circ === "zon")) o.push(spOfferta(2, 2, 1));
    return o;
  }
  /* 1.3.75 (Ale, 27 nov): al rinnovo lo stesso sponsor chiede di migliorare il posto della stagione prima (un obiettivo «posto» con migl = il posto di allora,
     n = migl - 1, o 1 se si era primi) al posto dell'obiettivo di posto del gradino; gli altri restano. Senza il posto di prima (salvataggi vecchi) come prima */
  function spRinnovo(c){
    const o = spConObiettivi({ ...spOfferta(c.g, c.durata), nome: c.nome, rinnovo: true }), p = c.posPrima;
    if (!(p >= 1)) return o;
    const migl = { t: "posto", n: Math.max(1, p - 1), migl: p };
    return { ...o, ob: c.durata === 2 ? [migl] : [migl, ...o.ob.filter(x => x.t !== "posto")] };
  }
  const spTesto = (x, lungo) => x.t === "posto" ? (x.migl ? (x.migl === 1 ? "restare primo come la stagione scorsa" : `migliorare il ${x.migl}° posto della stagione scorsa`) : `entro il ${x.n}° posto`)
    : x.t === "podio" ? "un podio di tappa" : x.t === "ritiri" ? "nessuna tappa lasciata" : `davanti a ${x.r}` + (lungo && x.sp ? ` (corre per ${x.sp}, concorrente)` : "");
  function spStato(x, S){ // { ok: true / false / null (ancora aperto), riga }
    const fatte = S.tappe.filter(stFatta), k = fatte.length, fine = !!S.fine, cl = k ? stClassifica(S) : [], io = cl.find(y => y.id === "*"), pos = cl.indexOf(io) + 1;
    if (x.t === "posto"){ if (!k) return { ok: null, riga: `Posto: obiettivo entro il ${x.n}°.` };
      return { ok: fine ? pos <= x.n : null, riga: `Sei ${pos}° dopo ${k === 1 ? "la prima tappa" : k + " tappe"}; l'obiettivo è entro il ${x.n}°: ${pos <= x.n ? (fine ? "raggiunto" : "in linea") : (fine ? "mancato" : "servono più punti")}.` }; }
    if (x.t === "podio"){ const j = fatte.findIndex(t => { const p = stOrdine(S, t).indexOf("*") + 1; return p > 0 && p <= 3; });
      return j >= 0 ? { ok: true, riga: `Podio di tappa: fatto, alla tappa ${S.tappe.indexOf(fatte[j]) + 1}.` }
        : { ok: fine ? false : null, riga: fine ? "Podio di tappa: mancato." : `Podio di tappa: ancora da fare, ${ST_N - k === 1 ? "resta una tappa" : "restano " + (ST_N - k) + " tappe"}.` }; }
    if (x.t === "ritiri"){ const r = S.tappe.some(t => t.rit);
      return { ok: r ? false : fine ? true : null, riga: r ? "Hai lasciato una tappa: obiettivo mancato." : fine ? "Nessuna tappa lasciata: raggiunto." : "Nessuna tappa lasciata, finora." }; }
    const lui = cl.find(y => y.id === x.r);
    if (!k || !lui) return { ok: null, riga: `Davanti a ${x.r}: si vede dalla prima tappa.` };
    const dav = cl.indexOf(io) < cl.indexOf(lui);
    return { ok: fine ? dav : null, riga: `${dav ? "Sei davanti a" : "Sei dietro a"} ${x.r} (${io.tot} punti contro ${lui.tot})${fine ? (dav ? ": raggiunto" : ": mancato") : ""}.` };
  }
  function spFineStagione(S, lasciata){ // dalla chiusura dell'ultima tappa (o «Lascia la stagione»): esito del contratto e offerte
    if (!spAttivo()) return;
    const D = spDati(), naz = stNaz(S), pos = S.fine ? S.fine.pos : null;
    D.fiocco = D.fiocco || (naz && pos !== null && pos <= 3) || false; // l'offerta del Fiocco: solo scritta
    if (D.c && D.c.circ === (naz ? "naz" : "zon")){
      D.c.esiti.push(D.c.ob.map(x => lasciata ? false : spStato(x, S).ok === true));
      if (D.c.esiti.length >= D.c.durata){ const c = D.c, tutti = c.esiti.every(e => e.every(v => v)), qualcuno = c.esiti.some(e => e.some(v => v));
        D.storia.push({ nome: c.nome, g: c.g, durata: c.durata, esiti: c.esiti, esito: tutti ? "tutti" : qualcuno ? "parte" : "nessuno" });
        D.offerte = spOfferteDa(tutti ? [c.g, Math.min(4, c.g + 1)].filter((g, i, a) => a.indexOf(g) === i) : qualcuno ? [c.g] : [Math.max(1, c.g - 1)], tutti ? { ...c, posPrima: pos } : null);
        if (!naz && pos !== null && pos <= 3 && !D.offerte.some(o => o.circ === "naz")) D.offerte.push(spOfferta(3, 1)); /* 1.3.23: fra i primi 3 dello zonale c'è sempre un'offerta nazionale (serve dalla prima stagione, con lo sponsor dall'entrata in Deriva) */
        D.c = null; }
    } else if (!D.c && !naz && !lasciata) D.offerte = spOfferteDa(pos <= 3 || progress.nazionale ? [2, 3] : [1, 2]); /* 1.3.12: anche col diritto preso prima della 1.3.9 */
  }
  function spMigra(){ // un salvataggio col diritto al nazionale e senza sponsor: un'offerta del gradino 3 (e una zonale)
    const D = progress.sponsor; /* 1.3.12: uno sponsor vuoto (creato aprendo «Lo sponsor» o finendo una stagione cominciata prima della 1.3.9) non ferma l'offerta */
    if (!spAttivo() || (D && (D.c || D.offerte.length || D.storia.length)) || !progress.nazionale || (progress.stagione && !progress.stagione.fine)) return;
    spDati().offerte = spOfferteDa([3]); saveProgress();
  }
  function spMostra(indietro){
    const D = spDati(), S = progress.stagione, c = D.c, quale = S && c && stNaz(S) === (c.circ === "naz") && (!S.fine || c.esiti.length || finAttesa()) ? S : null; /* 1.4.95: un contratto firmato a stagione finita non si giudica su quella; con la finale da correre l'esito non è ancora scritto, ma la stagione è sua */
    const righe = c ? c.ob.map(x => `<li>${quale ? spStato(x, quale).riga : "Obiettivo: " + spTesto(x) + "."}</li>`).join("") : "";
    const contratto = c ? `<p><b>${c.nome}</b>, sponsor ${SP_GRADINO[c.g]}: circuito ${c.circ === "naz" ? "nazionale" : "zonale"}, ${c.durata === 1 ? "una stagione" : "due stagioni"}${c.durata > 1 ? (quale && S.fine ? ` (finita la ${c.esiti.length + (finAttesa() ? 1 : 0)}ª)` : ` (questa è la ${c.esiti.length + 1}ª)`) : ""}. Obiettivi: ${c.ob.map(x => spTesto(x, true)).join("; ")}.</p><ul class="st-frasi">${righe}</ul>` : "";
    const ultimo = D.storia.length ? D.storia[D.storia.length - 1] : null;
    const prima = ultimo ? `<p>Contratto finito con ${ultimo.nome}: obiettivi ${ultimo.esito === "tutti" ? "tutti raggiunti" : ultimo.esito === "parte" ? "raggiunti in parte" : "mancati"}.</p>` : "";
    const off = D.offerte.length ? `<p><b>Offerte</b> (ne scegli una; il circuito della stagione dopo lo decide lo sponsor):</p>` + D.offerte.map((o, i) =>
      `<p class="sp-off">${o.nome}${o.rinnovo ? " (rinnovo)" : ""} · ${o.circ === "naz" ? "nazionale" : "zonale"} · ${o.durata === 1 ? "1 stagione" : "2 stagioni"} · ${o.ob.map(x => spTesto(x, true)).join("; ")} <button id="spOk${i}">Accetta</button></p>`).join("") : "";
    const fiocco = D.fiocco ? `<p>Il ${SP_NOMI[4][0]} ti offre la barca col fiocco: il livello del Fiocco non c'è ancora.</p>` : "";
    const vuoto = finAttesa() && !D.offerte.length ? `<p>Le offerte arrivano dopo la finale.</p>` : !c && !D.offerte.length ? `<p>Nessuno sponsor ancora: le prime offerte arrivano alla fine della prima stagione zonale.</p>` : ""; /* 1.3.83 */
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Lo sponsor</h2><span>${c ? "contratto in corso" : D.offerte.length ? "offerte da scegliere" : ""}</span></div>
      ${contratto}${prima}${off}${fiocco}${vuoto}<p class="tor-leg">Sponsor e contratti sono un'invenzione del gioco: nomi inventati, nessun marchio vero.</p>
      <div class="row"><button class="primary" id="spIndietro">Indietro</button></div>`;
    $("spIndietro").onclick = indietro;
    D.offerte.forEach((o, i) => { $("spOk" + i).onclick = () => { D.c = { ...o, esiti: [] }; D.offerte = []; stBozza = null; stCircScelto = o.circ; saveProgress(); spMostra(indietro); }; });
    releaseKeys(); if (!$("torDlg").open) $("torDlg").showModal();
  }
  function stAmicoMostra(nota, msg, indietro){ /* indietro: dove porta «Indietro» (1.3.93: la finale); senza, la stagione */ // 1.2.37: creare una stagione con un codice, o entrare in quella di un amico
    $("torBody").innerHTML = `<div class="qz-top"><h2 id="torTitle">Stagione con un amico</h2><span></span></div>${msg ? `<p class="manca">${msg}</p>` : ""}
      <p>La stessa stagione per due: stesse tappe, stessi venti, stessi rivali. Ognuno corre nella sua batteria quando vuole; dopo ogni tappa vi scambiate un file piccolo (messaggio o posta) e la classifica del circuito vi mette insieme. In acqua non vi incontrate${modo === "carriera" ? "" : "; nel nazionale, se arrivate tutti e due fra i primi 6, la finale la correte insieme"}.</p>
      <div class="row"><button class="primary" id="stCrea">Crea un codice da mandare</button>${modo === "carriera" ? "" : `<button id="stCreaN">Codice per il nazionale</button><button id="stCreaF">Codice per la finale</button>`}<button id="stRiprendi">Riprendi dal mio file</button><input type="file" id="stRipIn" accept=".json,application/json" hidden></div>
      <p class="tor-nome"><label for="stCodIn">Ho un codice:</label> <input id="stCodIn" type="text" maxlength="10" autocomplete="off" placeholder="7K2M9Q-E"> <button id="stEntra">Entra</button></p>
      <div class="row"><button id="stIndietro">Indietro</button></div>`;
    const crea = circ => () => { stBozzaModo = modo; stBozza = stNuova(Object.assign({ seme: Math.floor(Math.random() * 1073741824), liv: opt.aiLevel === "esperti" ? "esperti" : "principianti", io: "A" }, circ ? { circ } : {})); stMostra(nota, true); };
    $("stCrea").onclick = crea(null); if ($("stCreaN")) $("stCreaN").onclick = crea("naz");
    const finale = c => { tor = null; torBozza = finSoloCodice(c); torMostra(""); }; /* il codice da mandare è in alto a destra */
    if ($("stCreaF")) $("stCreaF").onclick = () => finale({ seme: Math.floor(Math.random() * 1073741824), liv: opt.aiLevel === "esperti" ? "esperti" : "principianti", io: "A" }); /* voce 126: il nazionale con un amico, solo nel gioco libero */
    $("stEntra").onclick = () => { const c = stLeggiCodice($("stCodIn").value);
      if (!c) return stAmicoMostra(nota, "Il codice non si legge: sono 6 lettere o cifre, un trattino e una E o una P, più una N per il nazionale o una F per la finale (per esempio 7K2M9Q-E).", indietro);
      if (c.circ && modo === "carriera") return stAmicoMostra(nota, "È un codice " + (c.circ === "naz" ? "del nazionale" : "della finale") + ": con un amico si corrono nel gioco libero.", indietro);
      if (c.circ === "fin") return finale(Object.assign(c, { io: "B" }));
      stBozzaModo = modo; stBozza = stNuova(Object.assign(c, { io: "B" })); stMostra(nota, true); };
    $("stIndietro").onclick = () => { stBozza = null; if (indietro) indietro(); else stMostra(nota, true); };
    $("stRiprendi").onclick = () => $("stRipIn").click(); /* 1.3.16: dopo aver perso i dati del browser */
    $("stRipIn").onchange = e => { const fl = e.target.files[0]; if (!fl) return; const r = new FileReader();
      r.onload = () => { const x = stRiprendi(String(r.result)); if (typeof x === "string") return stAmicoMostra(nota, x, indietro);
        stBozzaModo = modo; stBozza = x.S;
        stMostra(nota, true, "Ripresa dal tuo file: " + x.n + (x.n > 1 ? " tappe" : " tappa") + ". Comincia la stagione e carica il file dell'amico; la tappa lasciata a metà si rifà, i contatti con i rivali non tornano."
          + (x.vecchio ? " Il file non dice quali tappe hai lasciato." : "")); };
      r.readAsText(fl); };
  }
  // ---- disegno della regata ----
  function drawRaceWorld(v){
    if (!R) return;
    // linea di partenza (tratteggio) e, dopo il via, d'arrivo (scacchi)
    if (R.t < 0){
      ctx.strokeStyle = "rgba(255,255,255,.55)"; ctx.lineWidth = 0.18; ctx.setLineDash([1.2, 1.2]);
      ctx.beginPath(); ctx.moveTo(R.pin.x, R.pin.y); ctx.lineTo(R.cb.x, R.cb.y); ctx.stroke(); ctx.setLineDash([]);
    } else drawChecker(R.pin, R.cb, v.ppm, 1);
    // boa di partenza (arancione) e barca giuria
    ctx.fillStyle = "#F28C1B"; ctx.beginPath(); ctx.arc(R.pin.x, R.pin.y, Math.max(0.8, 3 / v.ppm), 0, Math.PI * 2); ctx.fill();
    ctx.save(); ctx.translate(R.cb.x, R.cb.y); ctx.rotate(env.twd * D2R);
    ctx.fillStyle = "#DADFE2"; ctx.strokeStyle = "#5E6A72"; ctx.lineWidth = 0.08;
    ctx.beginPath(); ctx.moveTo(0, -4); ctx.lineTo(1.6, -1.5); ctx.lineTo(1.5, 4); ctx.lineTo(-1.5, 4); ctx.lineTo(-1.6, -1.5); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = "#9AA7B0"; ctx.fillRect(-1, -0.5, 2, 2.4);
    if (R.segnali) drawBandiere(v.ppm);
    else { ctx.fillStyle = R.t < 0 ? "#F2C14E" : "#2B5DB8"; ctx.fillRect(0.2, -3.2, 1.2, 0.8); }
    ctx.restore();
    // boa di bolina; sul triangolo due boe, e quella da girare ora ha un anello
    const next = R.tri || R.dis ? R.boats[0].leg : 0, prossima = R.canc ? R.marks[next - 1] : null; /* voce 176 B: col cancello le boe si disegnano una volta, con l'anello sulla prossima */
    (R.canc ? boeFisiche().map(e => e[1]) : R.marks).forEach((mk, k) => {
      ctx.fillStyle = "#F2D43C"; ctx.beginPath(); ctx.arc(mk.x, mk.y, Math.max(0.9, 3 / v.ppm), 0, Math.PI * 2); ctx.fill();
      if (R.canc ? mk === prossima || (prossima && prossima.g && prossima.g.includes(mk)) : next === k + 1){ ctx.strokeStyle = "rgba(255,255,255,.9)"; ctx.lineWidth = 0.2; ctx.beginPath(); ctx.arc(mk.x, mk.y, Math.max(1.8, 6 / v.ppm), 0, Math.PI * 2); ctx.stroke(); }
      drawRoundArrow(mk, 7, "rgba(255,226,122,.9)");
      if (R.r1516 && opt.zona){ ctx.strokeStyle = "rgba(255,255,255,.35)"; ctx.lineWidth = Math.max(0.12, 1.2 / v.ppm); ctx.setLineDash([0.8, 0.8]); /* 1.3.49: la zona della regola 18, tre lunghezze */
        ctx.beginPath(); ctx.arc(mk.x, mk.y, ZONA18, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]); }
    });
    drawOmbre(); // 1.2.25: coni d'ombra, sotto le barche
    // avversari
    for (const b of R.boats){ if (b.me) continue; drawWakeOf(b.wake, b.S.u); drawOther(b.S, b.info, b.ctl.tiller, 1); }
  }
  function drawOrologio(me, rank){ // il riquadro in alto: conto alla rovescia o tempo di gara, posizione, avvisi di partenza (dentro il save/restore del chiamante)
    const pos = rank.indexOf(me) + 1;
    ctx.textBaseline = "middle";
    let big, small = "";
    if (R.t < 0){
      big = "Partenza tra " + fmtClock(Math.ceil(-R.t));
      const [wx, wy] = toWF(S.x, S.y), dLine = Math.max(0, wy);
      const h = (S.h - env.twd) * D2R, vUp = S.u * Math.cos(h); // velocità verso la linea (verso il vento)
      const tLine = vUp > 0.2 && dLine / vUp < 60 ? Math.round(dLine / vUp) : null; // 1.0.16: sopra 60 s il numero non serve (con la barca quasi ferma veniva enorme)
      small = "Alla linea: " + Math.round(dLine) + " m" + (tLine !== null ? " · " + tLine + " s alla velocità attuale" : "") + (Math.abs(wx) > LINE_HALF ? " (fuori dagli estremi)" : "");
    }
    else { big = fmtClock(me.fin !== null ? me.fin : R.t); small = pos + "° su " + rank.length; }
    ctx.textAlign = "center"; ctx.font = font(700, 26);
    const w = Math.max(ctx.measureText(big).width, 90) + 30;
    ctx.font = font(600, 15); const w2 = small ? ctx.measureText(small).width + 30 : 0; ctx.font = font(700, 26);
    const bw = Math.max(w, w2);
    ctx.fillStyle = me.ocs ? "rgba(160,40,30,.85)" : "rgba(10,24,36,.7)"; ctx.fillRect(W / 2 - bw / 2, 10, bw, small ? 58 : 40);
    ctx.fillStyle = "#fff"; ctx.fillText(big, W / 2, 30);
    if (small){ ctx.font = font(600, 15); ctx.fillText(small, W / 2, 55); }
    if (R.t > -10 && R.t < 0){ ctx.font = font(700, 64); ctx.fillStyle = "rgba(255,255,255,.85)"; ctx.fillText(String(Math.ceil(-R.t)), W / 2, H * 0.3); }
    if (me.ocs){ ctx.font = font(700, 16); ctx.fillStyle = "#FFD447"; ctx.fillText(R.t < 3 ? "Partenza anticipata: torna dietro la linea" : "Non sei partito: torna dietro la linea e tagliala tra giuria e boa", W / 2, 88); }
  }
  // ---- scritte sopra le barche (1.2.34, PROPOSTA-ETICHETTE-BARCHE.md) ----
  // Sopra la barca (58 px) se lì non copre lo scafo di un'altra barca, altrimenti sotto; se nessuno dei due posti è libero, trasparente.
  // Un cambio di posto resta almeno ETICH_FERMA secondi di regata, per non far saltare la scritta su e giù.
  // Da lontano (scelta A di Ale): distanza e lettere in proporzione alla vista, k = pixel per metro / quelli della vista normale (al massimo 1);
  // distanza dal centro della barca ETICH_GAP·k, mai meno di mezza barca + ETICH_SPAZIO; lettere 13·k, mai sotto ETICH_LETT_MIN px.
  const ETICH_ALFA = 0.4, ETICH_FERMA = 1, ETICH_GAP = 40, ETICH_SPAZIO = 3, ETICH_LETT_MIN = 10;
  function rettTocca(x, y, w, h, P){
    const dentro = (px, py) => px >= x && px <= x + w && py >= y && py <= y + h;
    if (P.some(([px, py]) => dentro(px, py))) return true;
    const inPoli = (qx, qy) => { let c = false; for (let a = 0, b = P.length - 1; a < P.length; b = a++){ const [xa, ya] = P[a], [xb, yb] = P[b]; if ((ya > qy) !== (yb > qy) && qx < (xb - xa) * (qy - ya) / (yb - ya) + xa) c = !c; } return c; };
    if (inPoli(x, y) || inPoli(x + w, y) || inPoli(x, y + h) || inPoli(x + w, y + h)) return true;
    for (let a = 0, b = P.length - 1; a < P.length; b = a++){ // un lato dello scafo che attraversa il rettangolo (Liang-Barsky)
      const [x0, y0] = P[b], dx = P[a][0] - x0, dy = P[a][1] - y0; let t0 = 0, t1 = 1, ok = true;
      for (const [pp, qq] of [[-dx, x0 - x], [dx, x + w - x0], [-dy, y0 - y], [dy, y + h - y0]]){
        if (pp === 0){ if (qq < 0){ ok = false; break; } } else { const r = qq / pp; if (pp < 0){ if (r > t1){ ok = false; break; } if (r > t0) t0 = r; } else { if (r < t0){ ok = false; break; } if (r < t1) t1 = r; } } }
      if (ok) return true; }
    return false;
  }
  function etichPosto(b, i, sx, sy, w, h, g, scafi){
    const yS = sy - g - h, yG = sy + g, copre = y => scafi.some((P, j) => j !== i && rettTocca(sx - w / 2, y, w, h, P));
    const q = b.etq || (b.etq = { su: true, t: -1e9 }), libSu = !copre(yS), libGiu = !copre(yG), puo = R.t - q.t >= ETICH_FERMA || R.t < q.t;
    if (puo && q.su && !libSu && libGiu){ q.su = false; q.t = R.t; }
    else if (puo && !q.su && (libSu || !libGiu)){ q.su = true; q.t = R.t; } // torna sopra appena è libero, o se anche sotto è coperto
    return { y: q.su ? yS : yG, piena: q.su ? libSu : libGiu };
  }
  function drawRaceScreen(v){
    if (!R) return;
    ctx.save(); ctx.font = font(700, 13); ctx.textAlign = "center"; ctx.textBaseline = "middle";
    const scafi = R.boats.map(b => hullWorld(b.S).map(([x, y]) => toScreen(v, x, y)));
    const k = Math.min(1, v.ppm / (Math.min(W, H) / 48)), lett = Math.max(ETICH_LETT_MIN, 13 * k), h = lett + 5;
    ctx.font = font(700, lett);
    R.boats.forEach((b, i) => { if (b.me) return; const [sx, sy] = toScreen(v, b.S.x, b.S.y), et = b.etich || b.name, w = ctx.measureText(et).width + 10; // 1.2.33: nel torneo il cognome
      const mezza = Math.max(...scafi[i].map(([x, y]) => Math.hypot(x - sx, y - sy))), g = Math.max(ETICH_GAP * k, mezza + ETICH_SPAZIO);
      const p = etichPosto(b, i, sx, sy, w, h, g, scafi); ctx.globalAlpha = p.piena ? 1 : ETICH_ALFA;
      ctx.fillStyle = "rgba(10,24,36,.6)"; ctx.fillRect(sx - w / 2, p.y, w, h); ctx.fillStyle = b.S.sailorColor; ctx.fillText(et, sx, p.y + h / 2); ctx.globalAlpha = 1; });
    ctx.font = font(700, 13);
    { // 1.2.41: la scritta della boa va dalla parte opposta al centro del campo (linea e boe), così non copre la boa né le tracce che la girano (Ale, 15 nov 2026)
      const tb = ctx.textBaseline, C = [R.pin, R.cb, ...(R.canc ? boeFisiche().map(e => e[1]) : R.marks)].map(q => toScreen(v, q.x, q.y)), cx = C.reduce((a, q) => a + q[0], 0) / C.length, cy = C.reduce((a, q) => a + q[1], 0) / C.length;
      const lasc = l => rot.on && riv.on ? "" : " · lasciala a " + l; /* 1.4.60: nella rotta ottimale solo il nome, la scritta lunga usciva dalla mappa */
      (R.canc ? boeFisiche().map(e => e[1]) : R.marks).forEach((mk, k) => { const [gx, gy] = toScreen(v, mk.x, mk.y), d = Math.hypot(gx - cx, gy - cy) || 1, ux = (gx - cx) / d, uy = (gy - cy) / d;
        ctx.fillStyle = "#fff"; ctx.textAlign = ux > 0.35 ? "left" : ux < -0.35 ? "right" : "center"; ctx.textBaseline = uy > 0.35 ? "top" : uy < -0.35 ? "bottom" : "middle";
        ctx.fillText((R.tri ? "Boa " + (k + 1) : R.canc && k >= 2 ? "Cancello" : k ? "Boa di disimpegno" : "Boa di bolina") + lasc(R.canc && k >= 2 && mk.sb ? "destra" : "sinistra"), gx + ux * 16, gy + uy * 16); });
      ctx.textBaseline = tb; }
    if (!(rot.on && riv.on)) drawOrologio(R.boats[0], ranking()); // 1.2.41: nella rotta ottimale niente orologio sopra la mappa (Ale, 15 nov 2026)
    ctx.restore();
    const g = goal(); // dopo l'arrivo niente freccia
    if (g) offscreenArrow(v, g);
    linePill(v, R.pin, R.cb, R.t < 0 ? "Linea di partenza" : "Arrivo", g && g.kind !== "mark" ? g : null, 0, 4);
    drawRiquadro(); // 1.2.17: per ultimo, sopra la scritta della linea e la freccia (la scritta «Arrivo» copriva l'orologio dei giri)
    crDisegna(); // 1.3.28: il Coach in regata, sotto il riquadro delle bandiere
  }
  // ---- aiuti a schermo e fantasma (valgono in tutte le modalità) ----
  // freccia curva sulla prua: da che parte sta girando davvero la barca
  function drawTurnHint(){
    if (S.capsized || Math.abs(S.r) < 2.5) return;
    const st = curStep(); if (st && (st.pause || !st.hud)) return;
    const d = S.r > 0 ? 1 : -1, k = Math.min(1, Math.abs(S.r) / 20);
    ctx.save(); ctx.translate(S.x, S.y); ctx.rotate(S.h * D2R);
    ctx.strokeStyle = "rgba(255,212,71,.9)"; ctx.fillStyle = "rgba(255,212,71,.9)"; ctx.lineWidth = 0.18; ctx.lineCap = "round";
    const ex = d * (1.2 + 1.2 * k), ey = -3.2 - 0.6 * k;
    ctx.beginPath(); ctx.moveTo(0, -2.5); ctx.quadraticCurveTo(0, -3.6, ex, ey); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(ex + d * 0.45, ey); ctx.lineTo(ex - d * 0.15, ey - 0.4); ctx.lineTo(ex - d * 0.15, ey + 0.4); ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  // scritta in basso: cosa fa la barra in questo momento
  function drawHelmLegend(){
    const st = curStep();
    if (S.capsized || S.prod || (st && (st.pause || !st.tiller)) || Math.abs(ctl.tiller) < 0.12) return;
    const tl = ctl.tiller < 0 ? "a sinistra" : "a dritta";
    const turn = S.u < -0.05 ? (ctl.tiller < 0 ? "sinistra" : "dritta") : (ctl.tiller < 0 ? "dritta" : "sinistra");
    const txt = "Barra " + tl + " → la prua gira a " + turn + (S.u < -0.05 ? " (stai andando all'indietro)" : "");
    ctx.save(); ctx.font = font(600, 15); ctx.textAlign = "center"; ctx.textBaseline = "middle";
    const w = ctx.measureText(txt).width + 24, y = H - 70;
    ctx.fillStyle = "rgba(10,24,36,.7)"; ctx.fillRect(W / 2 - w / 2, y - 14, w, 28);
    ctx.fillStyle = "#FFD447"; ctx.fillText(txt, W / 2, y); ctx.restore();
  }
  function drawGhost(){
    const fa = finAmicoGhost(); if (fa){ drawOther(fa, { alpha: 17, awa: -fa.boomSide * 40 }, 0, 0.55); } /* voce 126: il fantasma dell'amico si vede sempre, anche senza il fantasma dei record */
    if (!opt.ghost) return;
    let g = null;
    if (mode === "mission") g = ghostAt(recK("m" + missionIdx), S.time);
    if (mode === "race" && R && !R.es) g = ghostAt(recK("r" + raceIdx) + "b", R.t);
    if (!g) return;
    drawOther(g, { alpha: 17, awa: -g.boomSide * 40 }, 0, 0.35);
  }

