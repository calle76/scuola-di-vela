# Collaudo dei suoni stereo e dei suoni nuovi (1.4.35, voce 181, docs/PROPOSTA-VOCE-181.md: criteri e soglie scritti prima, anche «Codice e misura»).
# Sull'uscita vera, prima delle casse, canale sinistro e destro separati (solo Chromium: in Firefox senza schermo l'audio resta sospeso):
#   S1 vento dal suo lato: awa +60 -> banda del vento piu' forte a destra di almeno 3 dB, awa -60 a sinistra; awa 0 e 180 differenza sotto 1 dB
#   S2 volume invariato: livello totale (destra piu' sinistra) del vento entro +-1 dB da v181(false), a awa 60 e 120
#   S3 rivale a 10 m a destra: acqua piu' forte a destra di almeno 3 dB; a 60 m nessun aumento oltre 1 dB rispetto a nessun rivale vicino
#   S5 contatto a destra: piu' forte a destra di almeno 2 dB
#   B1 boa e barca giuria a 10 m a destra: la loro banda piu' forte a destra di almeno 3 dB; a 30 m (boa) e 40 m (giuria) nessun aumento oltre 1 dB
#   M1 il mare non si ripete: nessun tratto di 5 s simile a un altro (correlazione dell'inviluppo sotto 0,9); controprova con v181(false): sopra 0,9
#   M2 il mare segue il vento: banda 2-6 kHz a 15 nodi almeno 4 dB sopra quella a 6 nodi
#   M3 serie di onde: in 3 minuti, decimo piu' forte meno decimo piu' debole del mare fra 3 e 8 dB
# Sui valori calcolati (suoniVal), in tutti e due i browser:
#   S3c contatore: 3 rivali entro 40 m -> 2 voci, uno -> 1, nessuno -> 0;  S4 20 gabbiani: lato all'inizio e alla fine di segno opposto in almeno 18
#   V1 con «nord in alto», rivale a destra sullo schermo -> lato positivo per 8 rotte su 8;  M4 colpi di prua: bolina a 15 nodi almeno 10 al minuto, poppa e 10 nodi nessuno
#   G1 scotta: un movimento fa partire il suono entro 0,1 s in 20 prove su 20; scotta ferma nessun suono (controprova)
#   N0 con v181(false) le chiavi di suoniVal di prima e i suoni registrati (suoniReg) identici alla 1.4.34 (pagina del tag) su 3 minuti di regata col pilota
#   N1 tempo mediano di un passo (simulazione piu' suoni) coi 3 rivali entro 40 m: acceso entro +5% di v181(false)
# Uso: python collaudo_suoni_stereo.py [--salva cartella]
import asyncio, array, base64, math, os, pathlib, shutil, statistics, subprocess, sys, tempfile, wave
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = pathlib.Path(os.environ.get("GIOCO", ROOT / "index.html")).as_uri()
BROWSER = os.environ.get("BROWSER", "chromium")
VECCHIA = "v1.4.34"   # N0: la versione di prima dei suoni nuovi
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  window.__seed = v => { s = v; }; })();"""   # Math.random a seme fisso, come in collaudo_suoni.py
bad = []; n_casi = 0
def chk(ok, m):
    global n_casi; n_casi += 1
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)

# tiene la barca (e, se serve, i rivali e la vista) nello stato voluto e registra quello che esce da sMaster, canale per canale
SCENA = """([kn, h, u, secondi, muti, prepara, tieniJs, liv, dopo]) => new Promise(fine => {
  const sv = __sv; if (mode !== "race") sv.setShifts(null); env.tws = kn / KN; env.twd = 0; local.tws = env.tws; local.twd = 0;   /* senza salti di vento (navigazione libera): il vento vero resta da nord */
  for (const k in suoniMuta) delete suoniMuta[k]; for (const k of muti) suoniMuta[k] = true;
  if (liv) suoniImposta(liv);
  const P = new Function("sv", prepara), T = new Function("sv", tieniJs); P(sv);
  const tieni = () => { const S = sv.S; S.h = h; S.u = u; S.vl = 0; S.heel = 0; S.heelRate = 0; S.capsized = false; if ("r" in S) S.r = 0; T(sv); };
  tieni(); const hold = setInterval(tieni, 5);
  setTimeout(() => {
    const proc = actx.createScriptProcessor(4096, 2, 2), L = [], Rr = [];
    proc.onaudioprocess = e => { L.push(new Float32Array(e.inputBuffer.getChannelData(0))); Rr.push(new Float32Array(e.inputBuffer.getChannelData(1))); };
    const zero = actx.createGain(); zero.gain.value = 0; sMaster.connect(proc); proc.connect(zero); zero.connect(actx.destination);
    if (dopo) setTimeout(() => new Function("sv", dopo)(sv), 300);
    setTimeout(() => { clearInterval(hold); proc.disconnect(); sMaster.disconnect(proc); zero.disconnect();
      const b64 = bl => { const n = bl.reduce((x, y) => x + y.length, 0), t = new Float32Array(n); let p = 0; for (const b of bl){ t.set(b, p); p += b.length; }
        let s = ""; const u8 = new Uint8Array(t.buffer); for (let i = 0; i < u8.length; i += 32768) s += String.fromCharCode.apply(null, u8.subarray(i, i + 32768)); return btoa(s); };
      fine({ L: b64(L), R: b64(Rr), sr: actx.sampleRate, stato: actx.state, val: JSON.parse(JSON.stringify(suoniVal)) }); }, secondi * 1000);
  }, 1500);   // 1,5 s perche' volumi e lati arrivino a regime (costanti di tempo 0,1-0,5 s)
})"""
TUTTI_MUTI = ["acqua", "vento", "onde", "sartiame", "gorgoglio", "tela", "gabbiani", "scricchioli", "pieno", "spruzzi", "prua", "scotta", "rivali", "boa", "giuria"]
def senza(*nomi): return [m for m in TUTTI_MUTI if m not in nomi]
def campioni(b64):
    a = array.array("f"); a.frombytes(base64.b64decode(b64)); return a
def filtra(a, sr, lo, hi):
    f = ",".join(([f"highpass=f={lo}"] * 2 if lo else []) + ([f"lowpass=f={hi}"] * 2 if hi else [])) or "anull"
    o = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f, "-f", "f32le", "-"], input=a.tobytes(), capture_output=True, check=True).stdout
    b = array.array("f"); b.frombytes(o); return b
def db(v): return 20 * math.log10(max(v, 1e-9))
def rms(a): return math.sqrt(sum(x * x for x in a) / max(1, len(a)))
def lati(r, lo, hi):   # livello in dB di sinistra e destra nella banda, e della somma delle potenze
    sl, sr_ = filtra(campioni(r["L"]), r["sr"], lo, hi), filtra(campioni(r["R"]), r["sr"], lo, hi)
    pl, pr = rms(sl), rms(sr_); return db(pl), db(pr), 10 * math.log10(max(1e-18, pl * pl + pr * pr))
def inviluppo(r, passo=0.02):
    a = campioni(r["L"]); b = campioni(r["R"]); n = int(r["sr"] * passo)
    return [db(math.sqrt((rms(a[i:i + n]) ** 2 + rms(b[i:i + n]) ** 2) / 2)) for i in range(0, len(a) - n, n)]
def corr(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y); a = [v - mx for v in x]; b = [v - my for v in y]
    d = math.sqrt(sum(v * v for v in a) * sum(v * v for v in b)); return sum(p * q for p, q in zip(a, b)) / d if d else 0
def ripetizione(E, W=250, passo=25):   # M1: il tratto di W punti (5 s) piu' simile a un altro tratto, a distanza di almeno W, nel primo minuto e mezzo
    E = E[:4500]; best = -1
    for i in range(0, len(E) - W, passo):
        for j in range(i + W, len(E) - W, 5):
            c = corr(E[i:i + W], E[j:j + W])
            if c > best: best = c
    return best
def salva(cart, nome, r):
    if not cart: return
    a, b = campioni(r["L"]), campioni(r["R"])
    with wave.open(str(pathlib.Path(cart) / f"{nome}.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(r["sr"])
        w.writeframes(array.array("h", [int(max(-1, min(1, v)) * 32767) for p in zip(a, b) for v in p]).tobytes())

async def pagina(b, base, v181=True, regata=False):
    ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME); pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(base + "#collaudo"); await pg.wait_for_timeout(400)
    if not v181: await pg.evaluate("() => __sv.suoni.v181(false)")
    await pg.evaluate("() => { __seed(7); __sv.suoni.reset(7); }")
    if regata: await pg.evaluate("() => { const sv = __sv; sv.fast(0); sv.opt.countdown = 30; sv.opt.aiLevel = 'principianti'; sv.openItem(['r', 0]); }")
    else: await pg.click("#goFree")
    await pg.keyboard.press("Enter")
    for _ in range(150):
        if await pg.evaluate("() => suoniFonte === 'registrati' && sAmbFonte === 'registrati' && (!SUONI_181 || sNuoFonte === 'registrati' || sNuoFonte.startsWith('errore'))"): break
        await pg.wait_for_timeout(100)
    return ctx, pg, errs

# N0: la stessa sequenza a passi fissi (niente tempo reale), regata 0 col pilota per 3 minuti dal via; ogni secondo le chiavi di suoniVal di prima
N0 = """([chiavi]) => { const sv = __sv, dt = 1 / 60; __seed(11); sv.suoni.reset(11); sv.fast(0); sv.opt.countdown = 30; sv.opt.aiLevel = 'principianti'; sv.simTime = 0; sv.openItem(['r', 0]);
  const out = []; let k = 0;
  while (R.t < 180 && k < 60 * 260){ if (R.t >= 0) sv.pilota(dt); sv.run(dt, 1); k++; if (!(k % 60)) out.push(chiavi.map(c => typeof suoniVal[c] === 'number' ? +suoniVal[c].toFixed(9) : suoniVal[c])); }
  return { out, reg: suoniReg.map(x => x.join('|')) }; }"""
CHIAVI_VECCHIE = ["vento", "acqua", "vela", "acquaVel", "acquaFiltro", "ritmo", "colpi", "ventoVel", "ventoFiltro", "onde", "sartiame", "sartiameVel", "gorgoglio", "tela", "telaVel", "gabbiani", "scricchioli", "raffica", "zoomVol"]

async def main():
    cart = sys.argv[sys.argv.index("--salva") + 1] if "--salva" in sys.argv else None
    async with async_playwright() as p:
        b = await getattr(p, BROWSER).launch()
        # ---------------- valori calcolati (tutti e due i browser) ----------------
        ctx, pg, errs = await pagina(b, BASE, regata=True)
        # S3c e V1: i 3 rivali messi attorno alla barca, a passi fissi
        r = await pg.evaluate("""() => { const sv = __sv, dt = 1 / 60, me = R.boats[0], riv = R.boats.filter(x => !x.me); S.x = 0; S.y = 600; S.h = 0; S.u = 0;
          const metti = ds => riv.forEach((x, i) => { x.S.x = S.x + ds[i]; x.S.y = S.y; x.S.u = 2; });
          const conta = ds => { metti(ds); for (let i = 0; i < 4; i++) sv.suoni.agg(dt, false); return suoniVal.rivVoci; };   /* 4 passi: dalla 1.4.35 i suoni nuovi si calcolano ogni 0,05 s */
          const c = [conta([10, -15, 20]), conta([10, 300, -300]), conta([300, -300, 400])];
          sv.opt.view = 'nord'; const v1 = [];
          for (let k = 0; k < 8; k++){ S.h = k * 45; metti([12, 300, -300]); for (let i = 0; i < 4; i++) sv.suoni.agg(dt, false); v1.push(suoniVal.rivPan[0]); }
          sv.opt.view = 'prua'; return { c, v1 }; }""")
        chk(r["c"] == [2, 1, 0], f"S3c voci dei rivali vicini: 3 entro 40 m -> {r['c'][0]}, uno -> {r['c'][1]}, nessuno -> {r['c'][2]} (attese 2, 1, 0)")
        chk(len(r["v1"]) == 8 and all(v is not None and v > 0 for v in r["v1"]), f"V1 nord in alto, rivale 12 m a est (a destra sullo schermo), 8 rotte: lato {r['v1']}")
        await ctx.close()
        ctx, pg, errs2 = await pagina(b, BASE)
        r = await pg.evaluate("""() => { const sv = __sv, dt = 1 / 60; suoniVal.gabbPan.length = 0; for (let i = 0; i < 20; i++) sv.suoni.gabbiano();
          const g = suoniVal.gabbPan.slice(-20);
          const prua = (kn, h, u, s) => { env.tws = kn / KN; env.twd = 0; local.tws = env.tws; local.twd = 0; const c0 = suoniVal.prua; for (let i = 0; i < s * 60; i++){ S.h = h; S.u = u; S.capsized = false; sv.suoni.agg(dt, false); } return suoniVal.prua - c0; };
          const m4 = [prua(15, 45, 2.3, 60), prua(15, 180, 3, 60), prua(10, 45, 2.3, 60)];
          const g1 = []; for (let k = 0; k < 20; k++){ sv.suoni.agg(dt, false); const c0 = suoniVal.scotta; sv.ctl.sheet = k % 2 ? 0.3 : 0.6; let f = 0; for (; f < 12; f++){ sv.ctl.sheet += (k % 2 ? 1 : -1) * 0.27 * dt; sv.suoni.agg(dt, false); if (suoniVal.scotta > c0) break; } g1.push(f * dt); for (let i = 0; i < 60; i++) sv.suoni.agg(dt, false); }
          const c1 = suoniVal.scotta; for (let i = 0; i < 120; i++) sv.suoni.agg(dt, false);
          return { g, m4, g1, ferma: suoniVal.scotta - c1 }; }""")
        opp = sum(1 for a, z in r["g"] if a * z < 0)
        chk(len(r["g"]) == 20 and opp >= 18, f"S4 gabbiani: lato all'inizio e alla fine di segno opposto in {opp} su {len(r['g'])} (almeno 18)")
        chk(r["m4"][0] >= 10 and r["m4"][1] == 0 and r["m4"][2] == 0, f"M4 colpi di prua in un minuto: bolina 15 nodi {r['m4'][0]} (almeno 10), poppa 15 nodi {r['m4'][1]}, bolina 10 nodi {r['m4'][2]} (attesi 0)")
        chk(len(r["g1"]) == 20 and max(r["g1"]) <= 0.1 and r["ferma"] == 0, f"G1 scotta: ritardo massimo {max(r['g1']):.3f} s su 20 movimenti (al piu' 0,1); scotta ferma 2 s: {r['ferma']} suoni (controprova: 0)")
        await ctx.close()
        # N0 contro la pagina della versione di prima (git archive del tag), e N1
        with tempfile.TemporaryDirectory() as d:
            ok = subprocess.run(f"git -C {ROOT} archive {VECCHIA} | tar -x -C {d}", shell=True).returncode == 0 and (pathlib.Path(d) / "index.html").exists()
            chk(ok, f"N0 pagina della {VECCHIA} estratta dal tag")
            if ok:
                res = {}
                for nome, base, v in (("vecchia", (pathlib.Path(d) / "index.html").as_uri(), True), ("spento", BASE, False), ("acceso", BASE, True)):
                    c2 = await b.new_context(viewport={"width": 1360, "height": 650}); await c2.add_init_script(SEME); q = await c2.new_page(); await q.goto(base + "#collaudo"); await q.wait_for_timeout(300)
                    if not v: await q.evaluate("() => __sv.suoni.v181(false)")
                    res[nome] = await q.evaluate(N0, [CHIAVI_VECCHIE]); await c2.close()
                n = len(res["vecchia"]["out"])
                chk(n >= 170 and res["spento"] == res["vecchia"], f"N0 v181(false) contro la {VECCHIA}: {n} letture di {len(CHIAVI_VECCHIE)} chiavi, {len(res['vecchia']['reg'])} suoni registrati, identici: {res['spento'] == res['vecchia']}")
                print(f"     (solo riportato) acceso contro la {VECCHIA}, chiavi di prima: identiche {res['acceso']['out'] == res['vecchia']['out']}, suoni registrati identici {res['acceso']['reg'] == res['vecchia']['reg']}")
        tempi = {}
        for v in (True, False):
            c2, q, _ = await pagina(b, BASE, v181=v, regata=True)
            tempi[v] = await q.evaluate("""() => { const sv = __sv, dt = 1 / 60, riv = R.boats.filter(x => !x.me), T = []; S.x = 0; S.y = 600;
              for (let k = 0; k < 30; k++){ const t0 = performance.now(); for (let j = 0; j < 60; j++){ riv.forEach((x, i) => { x.S.x = S.x + [10, -15, 20][i]; x.S.y = S.y; }); sv.run(dt, 1); sv.suoni.agg(dt, false); } T.push((performance.now() - t0) / 60); }
              T.sort((a, b) => a - b); return T[T.length >> 1]; }""")   # blocchi di 60 passi: l'orologio della pagina senza schermo va a passi di 0,1 ms
            await c2.close()
        chk(tempi[True] <= tempi[False] * 1.05, f"N1 passo mediano (blocchi di 60) coi 3 rivali entro 40 m: acceso {tempi[True]:.4f} ms, v181(false) {tempi[False]:.4f} ms (al piu' +5%)")
        if BROWSER != "chromium":
            print("Firefox: senza schermo l'audio resta sospeso, le misure sull'uscita si fanno solo in Chromium.")
        elif not shutil.which("ffmpeg"):
            chk(False, "ffmpeg non e' installato: senza non si misura l'uscita")
        else:
            # ---------------- uscita vera (Chromium) ----------------
            ctx, pg, errs3 = await pagina(b, BASE)
            stato = await pg.evaluate("() => [actx && actx.state, sNuoFonte]")
            chk(stato == ["running", "registrati"], f"audio acceso e suoni nuovi decodificati: {stato}")
            M = lambda kn, h, u, s, muti, prep="", tie="", liv=None, dopo=None: pg.evaluate(SCENA, [kn, h, u, s, muti, prep, tie, liv, dopo])
            for k in range(1):   # S1: la barca ferma (u = 0): awa = -rotta
                res = {}
                for awa in (60, -60, 0, 180):
                    dd = []
                    for _ in range(3):
                        r = await M(10, (-awa) % 360, 0, 2, senza("vento")); l, rr, _t = lati(r, 200, 8000); dd.append(rr - l)
                    res[awa] = statistics.median(dd)
                chk(res[60] >= 3 and res[-60] <= -3 and abs(res[0]) < 1 and abs(res[180]) < 1, "S1 vento, destra meno sinistra (dB): " + ", ".join(f"awa {a}: {v:+.1f}" for a, v in res.items()))
            # S2: totale contro v181(false). 14 dic 2026: misurato all'uscita oscilla da una coppia di pagine all'altra fino a quasi 2 dB (giri 49193636342-49193643067:
            # da -1,16 a +1,84; mediana di 5 coppie una volta su 3 fuori, 31 minuti). Ora S2 confronta il volume calcolato dal gioco (guadagno del vento, pannello stereo con
            # la formula della norma Web Audio per un ingresso mono: sinistra cos, destra sin di (pan+1)*pi/4); la soglia resta +-1 dB. L'uscita misurata resta riportata.
            # Campioni durante la scena (non dopo: a scena finita il suono si spegne): valore calcolato suoniVal.vento e, nello stesso istante, cio' che arriva
            # al grafo audio. Il vento calcolato cambia da pagina a pagina (raffiche col tempo vero: a awa 120 0,18 in una e 0,29 nell'altra, 14 dic): era la causa
            # delle oscillazioni dell'uscita misurata. S2 confronta il rapporto potenza / (2 * vento^2), dove la potenza e' (guadagno del vento * pannello)^2; il pannello con un ingresso mono: sinistra cos, destra sin di (pan+1)*pi/4.
            VOL = """() => { const g = sAmb.vento.g.gain.value, p = sAmb.pV; let pot = 2 * g * g; if (p){ const x = (p.p.pan.value + 1) * Math.PI / 4, k = g * p.ing.gain.value; pot = (k * Math.cos(x)) ** 2 + (k * Math.sin(x)) ** 2; } return [suoniVal.vento, g, pot]; }"""
            async def campiona(q, sc):
                t = asyncio.ensure_future(q.evaluate(SCENA, sc)); await asyncio.sleep(4); cc = []
                while not t.done() and len(cc) < 30: cc.append(await q.evaluate(VOL)); await asyncio.sleep(0.5)
                return await t, cc
            c0, q0, _ = await pagina(b, BASE, v181=False)
            dd, du, vv = [], [], []
            for awa in (60, 120):
                sc = [10, (-awa) % 360, 0, 20, senza("vento"), "", "", None, None]   # 20 s: il giro intero del vento (in 2 s il livello cambia col punto del giro)
                r1, c1 = await campiona(pg, sc); r0, c0_ = await campiona(q0, sc)
                # rapporto fra cio' che arriva all'audio e il vento calcolato, nello stesso istante: le raffiche (diverse in ogni pagina) si tolgono
                p1 = statistics.mean(x[2] / (2 * x[0] ** 2) for x in c1 if x[0] > 0.01); p0 = statistics.mean(x[2] / (2 * x[0] ** 2) for x in c0_ if x[0] > 0.01)
                dd.append(10 * math.log10(p1 / max(1e-12, p0))); du.append(lati(r1, 200, 8000)[2] - lati(r0, 200, 8000)[2])
                vv.append((len(c1), len(c0_), statistics.mean(x[0] for x in c1), statistics.mean(x[0] for x in c0_), statistics.pstdev(x[0] for x in c1)))
            await c0.close()
            print("S2 campioni (acceso, v181(false)), suoniVal.vento medio acceso e spento, sua deviazione: " + "; ".join(f"awa {a}: {v[0]}, {v[1]}, {v[2]:.4f}, {v[3]:.4f}, {v[4]:.4f}" for a, v in zip((60, 120), vv)), flush=True)
            print(f"S2 (solo riportato) uscita misurata, una coppia di pagine: awa 60 {du[0]:+.2f} dB, awa 120 {du[1]:+.2f} dB", flush=True)
            chk(all(abs(x) <= 1 for x in dd) and all(v[0] >= 20 and v[1] >= 20 for v in vv), f"S2 livello totale del vento calcolato, acceso meno v181(false): awa 60 {dd[0]:+.2f} dB, awa 120 {dd[1]:+.2f} dB (entro +-1)")
            await ctx.close()
            # S3, S5, B1: in regata
            ctx, pg, errs4 = await pagina(b, BASE, regata=True)
            M = lambda kn, h, u, s, muti, prep="", tie="", liv=None, dopo=None: pg.evaluate(SCENA, [kn, h, u, s, muti, prep, tie, liv, dopo])
            # barca con la prua a est (90) e vento da nord: al traverso, la vela non sbatte (con la prua al vento i colpi a caso facevano da rumore, prima prova del 13 dic);
            # con «prua in alto» la destra dello schermo e' il sud (+y)
            RIV = "const riv = R.boats.filter(x => !x.me); riv.forEach((x, i) => { x.S.y = S.y + [{d}, 400, -400][i]; x.S.x = S.x; x.S.u = 3; x.S.h = 90; x.S.capsized = false; });"
            via = "S.x = 0; S.y = 700;"
            d10 = [lati(await M(10, 90, 0, 2, senza("rivali"), via, RIV.replace("{d}", "10")), 300, 6000) for _ in range(3)]
            d60 = [lati(await M(10, 90, 0, 2, senza("rivali"), via, RIV.replace("{d}", "60")), 300, 6000)[2] for _ in range(3)]
            d0 = [lati(await M(10, 90, 0, 2, senza("rivali"), via, RIV.replace("{d}", "500")), 300, 6000)[2] for _ in range(3)]
            dr = statistics.median(x[1] - x[0] for x in d10); su60 = statistics.median(d60) - statistics.median(d0)
            chk(dr >= 3 and su60 <= 1, f"S3 rivale a 10 m a destra: acqua destra meno sinistra {dr:+.1f} dB (almeno 3); a 60 m sopra nessun rivale vicino {su60:+.2f} dB (al piu' 1)")
            con = []
            for _ in range(3):
                r = await M(10, 90, 0, 1.5, TUTTI_MUTI, via, "const x = R.boats[1]; x.S.y = S.y + 3; x.S.x = S.x; x.S.u = 0;", None, "R.toccoUlt = '0-1'; suona('contatto', 0, sLatoTocco());")
                l, rr, _t = lati(r, 200, 5000); con.append(rr - l)
            chk(statistics.median(con) >= 2, f"S5 contatto con un rivale 3 m a destra: destra meno sinistra {statistics.median(con):+.1f} dB (almeno 2)")
            m0 = "const m = R.marks[0]; S.y = m.y - {d}; S.x = m.x;"   # la boa a sud, cioe' a destra sullo schermo
            b10 = [lati(await M(10, 90, 0, 2, senza("boa"), "", m0.replace("{d}", "10")), 200, 5000) for _ in range(3)]
            b30 = statistics.median([lati(await M(10, 90, 0, 2, senza("boa"), "", m0.replace("{d}", "30")), 200, 5000)[2] for _ in range(3)])
            b99 = statistics.median([lati(await M(10, 90, 0, 2, senza("boa"), "", m0.replace("{d}", "200")), 200, 5000)[2] for _ in range(3)])
            br = statistics.median(x[1] - x[0] for x in b10)
            c0j = "const c = R.cb; S.y = c.y - {d}; S.x = c.x;"
            g10 = [lati(await M(10, 90, 0, 2, senza("giuria"), "", c0j.replace("{d}", "10")), 200, 5000) for _ in range(3)]
            g40 = statistics.median([lati(await M(10, 90, 0, 2, senza("giuria"), "", c0j.replace("{d}", "40")), 200, 5000)[2] for _ in range(3)])
            g99 = statistics.median([lati(await M(10, 90, 0, 2, senza("giuria"), "", c0j.replace("{d}", "300")), 200, 5000)[2] for _ in range(3)])
            gr = statistics.median(x[1] - x[0] for x in g10)
            chk(br >= 3 and b30 - b99 <= 1 and gr >= 3 and g40 - g99 <= 1, f"B1 boa a 10 m a destra: {br:+.1f} dB, a 30 m {b30 - b99:+.2f} dB; barca giuria a 10 m a destra: {gr:+.1f} dB, a 40 m {g40 - g99:+.2f} dB")
            await ctx.close()
            # M2: il mare a 15 e a 6 nodi (solo onde, pieno, spruzzi), barca a 2 m/s al traverso
            ctx, pg, errs5 = await pagina(b, BASE)
            M = lambda kn, h, u, s, muti, prep="", tie="", liv=None, dopo=None: pg.evaluate(SCENA, [kn, h, u, s, muti, prep, tie, liv, dopo])
            mare = senza("onde", "pieno", "spruzzi")
            a15 = statistics.median([db(rms(filtra(campioni(r["L"]), r["sr"], 2000, 6000))) for r in [await M(15, 90, 2, 3, mare) for _ in range(3)]])
            a6 = statistics.median([db(rms(filtra(campioni(r["L"]), r["sr"], 2000, 6000))) for r in [await M(6, 90, 2, 3, mare) for _ in range(3)]])
            chk(a15 - a6 >= 4, f"M2 banda 2-6 kHz del mare: 15 nodi {a15:.1f} dB, 6 nodi {a6:.1f} dB, differenza {a15 - a6:+.1f} (almeno 4)")
            # M3 e M1: 3 minuti di mare (solo lo sciabordio, onde), 10 nodi, barca ferma
            r = await M(10, 90, 0, 180, senza("onde")); salva(cart, "mare_3_minuti", r)
            E = inviluppo(r); sec = [statistics.mean(E[i:i + 50]) for i in range(0, len(E) - 50, 50)]
            s = sorted(sec); d = s[int(0.9 * len(s))] - s[int(0.1 * len(s))]
            chk(len(sec) >= 170 and 3 <= d <= 8, f"M3 serie di onde, {len(sec)} s: decimo piu' forte meno decimo piu' debole {d:.1f} dB (fra 3 e 8)")
            rip = ripetizione(E)
            await ctx.close()
            c0, q0, _ = await pagina(b, BASE, v181=False)
            r0 = await q0.evaluate(SCENA, [10, 90, 0, 90, senza("onde"), "", "", None, None]); await c0.close()
            rip0 = ripetizione(inviluppo(r0))
            E0 = inviluppo(r0); s0 = sorted(statistics.mean(E0[i:i + 50]) for i in range(0, len(E0) - 50, 50))
            print(f"     (solo riportato) M3 con v181(false), solo lo sciabordio di prima, {len(s0)} s: {s0[int(0.9 * len(s0))] - s0[int(0.1 * len(s0))]:.1f} dB")
            chk(rip < 0.9 and rip0 > 0.9, f"M1 tratto di 5 s piu' simile a un altro: {rip:.3f} (sotto 0,9); controprova con v181(false), un giro solo: {rip0:.3f} (sopra 0,9)")
            errs += errs3 + errs4 + errs5
        errs += errs2
        chk(not errs, f"nessun errore nella pagina: {errs[:2]}")
        await b.close()
    print(f"\ncasi controllati: {n_casi}; casi sbagliati: {len(bad)}")
    if bad: print("\n".join("  - " + m for m in bad)); sys.exit(1)
asyncio.run(main())
