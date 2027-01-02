# Il coach nella moviola (1.3.3, docs/PROPOSTA-COACH.md, criteri K1-K9 scritti prima; la misura del clou cambiata prima delle soglie, §Esito).
# Regate del torneo col pilota (__sv.pilota, la guida degli avversari sul giocatore) fino all'arrivo, poi «Rotta ottimale», come collaudo_rotta_assoluta.py.
#   K1 niente cambia sotto: arrivi, penalità e posizioni identici al codice di riferimento (RIF, git archive) nelle stesse regate
#   K2 spazio: barra della moviola col coach dentro la finestra a 1360x650 e 0 px di eccesso, anche nel caso peggiore costruito (tre frasi più lunghe, legenda con V)
#   K3 ogni frase detta ha un numero; al più 3 frasi; i numeri del clou coincidono col ricalcolo del collaudo (K4)
#   K4 il clou: il collaudo ricalcola da solo (in Python, dai dati esportati) la finestra di 60 s in cui i metri di percorso mancanti in più crescono di più,
#      fuori dalle finestre affollate (1.3.13: almeno 20 s affollati su 60, senza i primi 15 s dopo il taglio): stessa finestra e stessi metri (±1 m) del coach, in tutte le regate in cui c'è
#   K5 coperto: (a) tratti costruiti a vento, angolo e quota fissi: secondi persi entro ±25% della stima fatta qui con la tabella polare letta da js/rotta-dati.js;
#      (b) nessun tratto coperto senza una barca entro 10 lunghezze, nelle regate vere
#   K6 cliccando una frase la moviola va a 5 s prima del suo momento, entro 1 s
#   K7 bene quando va bene: con la tua traccia sostituita da quella della rotta ottimale e nessuna barca vicina, nessuna frase di perdita, c'è «quasi perfetta» (costruito)
#   K8 calcolo delle frasi sotto 200 ms; pagina senza #collaudo: riquadro del coach presente e nascosto, 0 errori
#   K9 le frasi identiche prima e dopo la migliore in assoluto (V)
#   K10 (1.3.4) il volto: l'espressione segue la regola di Ale (arrabbiato con una penalità o la partenza anticipata, contento con «quasi perfetta» o se nessuna
#       frase pesa almeno 10 s, serio altrimenti) e l'immagine è caricata davvero (128 px); dalla 1.3.6 arrabbiato anche con una scuffia
#   K11 (1.3.6) la scuffia: con la barca rovesciata per 20 s a metà regata (costruito sulle copie della moviola) il coach la dice, coi secondi (±1), e il volto è arrabbiato;
#       senza scuffia mai (nelle 20 regate vere, controllate)
#   K12 (1.3.14) le frasi nel file della regata: prima di aprire la rotta ottimale l'ultimo pezzo registrato non ha righe «A» (dalla 1.3.46 la registrazione può essere ancora aperta: continua dopo l'arrivo e si chiude all'apertura della rotta); dopo ha «A - volto» col volto mostrato, «A - rotta» e una riga
#       per frase, nello stesso ordine, con lo stesso testo e lo stesso momento (±0,05 s); chiesta una seconda volta la scrittura non raddoppia le righe; la copia in IndexedDB le ha (ultima regata)
#   K0 (1.3.32) regate dove la rotta ottimale non compare: contate e non controllate (prima il collaudo cadeva con un errore di Python); al più max(2, 10% delle regate)
#   K14 (1.3.52, voce 42, osservazione 131; criteri scritti prima di lanciarlo): a) una scuffia costruita (12 s) al centro della finestra del clou o di «altre barche» di quella regata:
#       nessuna finestra tocca più [inizio, fine + 10 s], 0 casi sbagliati e almeno 8 regate col caso (prima della costruzione la finestra conteneva quel tratto: il caso c'è davvero);
#       b) una scuffia costruita prima del via (da -40 a -20 s: qui il conto alla rovescia è di 60 s): nessuna frase di scuffia e le stesse frasi di senza, 0 casi sbagliati e almeno 15 regate; c) una scuffia subito al via resta detta.
#       Dopo il primo giro: gli istanti sono quelli dei fotogrammi costruiti (10 al secondo); con m esatto 5 finestre confinanti sembravano toccare per meno di 0,12 s
#   K13 (1.3.23, voce 57) contento anche col primo posto (almeno un'altra barca, squalificati esclusi) o col nuovo record, se non c'è niente da arrabbiato (costruito);
#       K10 nelle regate vere ricalcola primo posto e record e li conta
# Uso: python tests/collaudo_coach.py [--regate N] [--rif v1.3.2]   (BROWSER=firefox per Firefox)
import asyncio, json, math, os, pathlib, re, subprocess, sys, tempfile
from playwright.async_api import async_playwright
from guida_vecchia import GUIDA_VECCHIA
ROOT = pathlib.Path(__file__).resolve().parent.parent
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
NREG = int(arg("--regate", "20")); RIF = arg("--rif", "v1.4.83")   # 26 dic 2026 (spostato con la 1.4.84, perche' la 1.4.83 ha cambiato la virata lenta dei rivali, voce 222); prima v1.4.80: 26 dic 2026 (1.4.80, voce 219 V13: i rivali della Deriva con le mani del giocatore); prima v1.4.77: 25 dic 2026 (1.4.77, voce 219 V11: colpo del boma e strambata controllata dei rivali nei giri); prima v1.4.76: 24 dic 2026 (1.4.75, voce 219: cambia la vela di tutte e due le barche); prima v1.4.57: 19 dic 2026: dalla v1.4.22 (la 1.4.48 cambia apposta la giuria, dichiarato; 20 regate su 20 identiche fra 1.4.57 e 1.4.58). Prima: 11 dic 2026 (1.4.21-1.4.22, voce 173: la giuria conta dalla virata vera, cambia apposta penalità e arrivi; controprova: V173 spenta = identiche alla v1.4.17). Prima: 8 dic 2026 sera (1.4.17, voce 169 C: rivali all'arrivo del triangolo; cambiano solo i triangoli, giro 48152745169). Prima: 1.4.16, voce 167 B1: il rivale coperto vira o poggia, cambia apposta le regate del torneo; controprova col giro 48094184952 (B1 spenta = identiche alla v1.4.15). Prima: 8 dic 2026 (1.4.15, voce 167 A): carattere della persona e caccia spenta nel torneo; controprova col giro 48034483220 (sperimentale/voce-167/indietro.patch = identiche alla v1.4.13). Prima: 8 dic 2026 (1.4.13, voce 114, partenza a stati): la guida prima del via cambia apposta; controprova col giro 47998664470 e seguenti (interruttore V114S spento = identiche alla v1.4.11). Prima, 1.4.10: la memoria di chi ha la precedenza cambia apposta la guida; controprova col giro 47841304786 (memoria spenta = identiche alla v1.4.4). Prima: 6 dic 2026 (oss. 163, 1.4.4): la 13 senza virata cambiava guida e arrivi. Prima: 4 dic 2026 (1.3.98-1.3.99: giuria rivista e 140 B; K1 regata 2602-0 diversa dalla 1.3.97). 4 dic 2026 (voci 138 e 140 A, 1.3.96-1.3.97): la giuria cambia apposta chi prende la penalità in alcune regate (coach K1: regata 2605-3). 30 nov 2026 (voce 108, 1.3.91): il rivale in colpa si stacca dopo un contatto e cambia apposta guida, contatti e arrivi. 30 nov 2026 (voce 122): i ritocchi evitabili diventano contatti nuovi e cambiano apposta penalita' e arrivi. 29 nov 2026 sera (voce 123): nei mucchi di 3-4 barche le spinte ripetute cambiano apposta qualche regata (Scuola seme 305 in Firefox, coach 2604-1 in Firefox, 1 regata dello storico). 29 nov 2026 (voce 106): i secondi contatti cambiano apposta le penalità. (voce 105): la giuria con la 43.1(a) cambia apposta le penalità (con la 105 spenta la 1.3.84 è identica alla 1.3.82: verificato sul PC); prima v1.3.82; 1.3.10: le regole 15 e 16 cambiano apposta le penalità del torneo (riferimento 1.3.10, prima la 1.3.2); 27 nov 2026 (voce 92): la barca M (1.3.59-1.3.61) cambia apposta gli arrivi, riferimento la 1.3.61
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A); CORSA = A["CORSA"]
LUNGO = "--lungo" in sys.argv   # 1.3.27 (voce 66): le stesse prove sulle regate lunghe del torneo (bolina 560 m, triangolo 460 m); K1 saltato: il riferimento non ha regate lunghe
if LUNGO: CORSA = CORSA.replace("sv.fast(0);", "sv.fast(0); sv.lungo = true;", 1)
fail, casi = [], {}
def chk(parte, ok, testo):
    casi[parte] = casi.get(parte, 0) + 1
    if not ok: fail.append(testo); print("FALLITO " + testo, flush=True)

ESITO = """() => { const R = __sv.R; return R.boats.map(b => [b.fin === null ? null : Math.round(b.fin * 100) / 100, b.pen || 0, b.pp || 0, b.dsq ? 1 : 0, b.leg]); }"""
DATI = """() => { const r = rot.res; if (!r || !r.ott) return { manca: true };   /* 1.3.32: senza rotta ottimale il gioco non calcola il coach (rotta.js: if (ott)); il collaudo lo conta invece di cadere */
  const me = R.boats[0], o = rot.barche[0], fine = me.fin !== null ? me.fin : riv.all[riv.all.length - 1].t;
  const tu = riv.all.filter(f => f.t >= o.taglio.t && f.t <= fine);
  const t0 = performance.now(); const F = coaFrasi(r.ott, r.sp); const ms = performance.now() - t0;
  return { coach: r.coach, ms, uguali: JSON.stringify(F) === JSON.stringify(r.coach), punti: r.ott.punti.map(q => [q.t, q.x, q.y]), lati: r.ott.lati, giri: o.giri.map(g => g.t), leg: o.taglio.leg,
    marks: R.marks.map(m => [m.x, m.y]), fin: [(R.pin.x + R.cb.x) / 2, (R.pin.y + R.cb.y) / 2], aff: COA_AFF, cop: COA_COP, fin60: COA_FIN, min: COA_MIN, affS: COA_AFF_S, affVia: COA_AFF_VIA, taglio: o.taglio.t,
    tu: tu.map(f => [f.t, f.b[0][0], f.b[0][1], f.b[0][4], f.c ? f.c[0] : 0, Math.min(1e9, ...f.b.slice(1).map(b => Math.hypot(b[0] - f.b[0][0], b[1] - f.b[0][1]))), f.b[0][8] ? 1 : 0]),
    tratti: coaCoperto(tu).map(x => [x.t0, x.t1]) }; }"""

REGC = """() => { if (!regPezzi.length) return null; const reg = Math.max(...regPezzi.map(p => p.reg)), pz = regPezzi.filter(p => p.reg === reg).sort((a, b) => b.n - a.n)[0], r = pz.testo.split("\\n");
  return { righe: r.filter(l => l.startsWith("A ")), ultima: r.filter(l => l).pop(), mia: !!regUltima && regUltima.R === R && regUltima.reg === reg, id: pz.id, fine: pz.fine, lung: pz.testo.length, aperta: ses.auto && sesAutoR === R }; }"""
IDB = """(id) => new Promise(ok => { const o = indexedDB.open("scuolaVelaReg", 1); o.onerror = () => ok(null);
  o.onsuccess = () => { const q = o.result.transaction("pezzi", "readonly").objectStore("pezzi").get(id); q.onsuccess = () => { ok(q.result ? q.result.testo.split("\\n").filter(l => l.startsWith("A ")) : null); o.result.close(); }; q.onerror = () => ok(null); }; })"""

K14JS = """() => { const tu = riv.all, r = rot.res, salva = tu.map(f => f.b[0][8]), rimetti = () => tu.forEach((f, i) => { f.b[0][8] = salva[i]; });
  const senza = () => tu.forEach(f => { f.b[0][8] = 0; }), metti = (a, z) => tu.forEach(f => { if (f.t >= a && f.t <= z) f.b[0][8] = 1; }), frasi = () => coaFrasi(r.ott, r.sp), fine = R.boats[0].fin;
  const out = { a: null, b: null, c: null };
  senza(); const F0 = frasi(), w = F0.find(x => x.tipo === "clou" || x.tipo === "affollato");
  if (w){ const m = (w.t0 + w.t1) / 2 - 6, qui = tu.filter(f => f.t >= m && f.t <= m + 12), a = qui[0].t, z = qui[qui.length - 1].t, tocca = x => x.t0 <= z + 10 && x.t1 >= a; metti(a, z); const F = frasi();
    out.a = { prima: tocca(w), dopo: F.filter(x => (x.tipo === "clou" || x.tipo === "affollato") && tocca(x)).length, sc: F.filter(x => x.tipo === "scuffia").length, az: [a, z], rov: coaRovescia(fine).map(o => [o.t0, o.t1]), f: F.filter(x => (x.tipo === "clou" || x.tipo === "affollato") && tocca(x)).map(x => [x.t0, x.t1]) }; senza(); }
  if (tu[0].t < -45){ metti(-40, -20); const F = frasi(); out.b = { scuffia: F.filter(x => x.tipo === "scuffia").length, uguali: JSON.stringify(F) === JSON.stringify(F0) }; senza(); }
  metti(5, 20); const v = coaRovescia(fine === null ? 1e9 : fine); out.c = v.length === 1 && v[0].t0 < 6 && v[0].t1 > 19; rimetti(); return out; }"""

def interp(A, T):   # A: [[t, x, y], ...] ordinati
    lo, hi = 0, len(A) - 1
    if not A or T < A[0][0] or T > A[hi][0]: return None
    while hi - lo > 1:
        m = (lo + hi) // 2
        if A[m][0] <= T: lo = m
        else: hi = m
    a, b = A[lo], A[hi]; f = (T - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0
    return (a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f)

def clou(d):   # ricalcolo indipendente del clou
    M = d["marks"][d["leg"] - 1:] + [d["fin"]]
    dopo = [sum(math.dist(M[n - 1], M[n]) for n in range(k + 1, len(M))) for k in range(len(M))]
    resto = lambda x, y, k: 0 if k >= len(M) else math.dist((x, y), M[k]) + dopo[k]
    lato = lambda t, fine: sum(1 for f in fine if t >= f)
    P = d["punti"]; TU = [[f[0], f[1], f[2]] for f in d["tu"]]
    fine = min(P[-1][0], TU[-1][0]); g = []; s = P[0][0]
    while s <= fine + 1e-9:
        q, f = interp(P, s), interp(TU, s)
        if q and f: g.append((s, resto(f[0], f[1], lato(s, d["giri"])) - resto(q[0], q[1], lato(s, d["lati"]))))
        s += 1
    aff = {math.floor(f[0]) for f in d["tu"] if f[0] >= d["taglio"] + d["affVia"] and (f[4] >= d["cop"] or f[5] < d["aff"])}   # 1.3.13: i primi affVia secondi dopo il taglio non contano
    best = None
    rov, cur = [], None   # 1.3.52: tratti a barca rovesciata (almeno 1 s), ricalcolati qui
    for f in d["tu"]:
        if f[6]:
            if cur is None: cur = [f[0], f[0]]; rov.append(cur)
            cur[1] = f[0]
        else: cur = None
    rov = [o for o in rov if o[1] - o[0] >= 1]
    for i in range(len(g) - d["fin60"]):
        a, b = g[i], g[i + d["fin60"]]
        if any(o[0] <= b[0] and o[1] + 10 >= a[0] for o in rov): continue   # una finestra con una scuffia (fino a 10 s dopo) non conta
        if sum(1 for t in range(math.floor(a[0]), math.floor(b[0]) + 1) if t in aff) >= d["affS"]: continue   # 1.3.13: affollata solo con almeno affS secondi su 60
        if best is None or b[1] - a[1] > best[2]: best = (a[0], b[0], b[1] - a[1])
    return best

POL = json.loads(re.search(r"const ROT_POL = (\{.*?\});", (ROOT / "js" / "rotta-dati.js").read_text()).group(1))
def vpol(twa, tws_ms):   # interpolazione bilineare sulla tabella, fatta qui
    kn = min(max(tws_ms * 1.9438, POL["tws"][0]), POL["tws"][-1]); i = min(len(POL["tws"]) - 2, int(kn - POL["tws"][0])); fi = kn - POL["tws"][i]
    a = min(max(twa, 30), 180); j = min(len(POL["twa"]) - 2, int((a - POL["twa"][0]) / 5)); fj = (a - POL["twa"][j]) / 5
    v = lambda ii, jj: POL["v"][ii][jj]
    return (v(i, j) * (1 - fi) + v(i + 1, j) * fi) * (1 - fj) + (v(i, j + 1) * (1 - fi) + v(i + 1, j + 1) * fi) * fj

async def regate(br, base, n):
    pg = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(base + "#collaudo"); await pg.wait_for_timeout(500)
    await pg.evaluate(GUIDA_VECCHIA); await pg.evaluate("() => { if (__sv.manovre) __sv.manovre(false); }")   # 1.3.56: la guida dei rivali cambia apposta (voce 4B): K1 la confronta col riferimento a 4B spenta
    nk = 4   # dalla 1.3.83 anche il torneo lungo ha 4 regate (prima 3)
    return pg, errs, [(k, s) for s in range(2601, 2601 + (n + nk - 1) // nk) for k in range(nk)][:n]

async def main():
    nome = os.environ.get("BROWSER", "chromium")
    async with async_playwright() as p:
        br = await getattr(p, nome).launch()
        # ---- K1: le stesse regate col codice di riferimento
        rif = []; e0 = []
        with tempfile.TemporaryDirectory() as tmp:
          if not LUNGO:
            subprocess.run(f"git -C $(git -C {ROOT} rev-parse --show-toplevel) archive {RIF} | tar -x -C {tmp}", shell=True, check=True)
            pg, e0, elenco = await regate(br, (pathlib.Path(tmp) / "index.html").as_uri(), NREG)
            for k, s in elenco: await pg.evaluate(CORSA, [k, s, 0]); rif.append(await pg.evaluate(ESITO))
            await pg.close()
        pg, errs, elenco = await regate(br, (ROOT / "index.html").as_uri(), NREG)
        nclou = nfr = nbravo = nmanca = n14a = n14b = 0; umori = {}
        for n, (k, s) in enumerate(elenco):
            if LUNGO and n > 0:   # 21 nov 2026 (indagine GitHub contro PC): una pagina NUOVA per ogni regata lunga, perché nella stessa pagina la regata dipende da quelle fatte prima (stato che resta) e cambia da una macchina all'altra
                await pg.close(); pg, _e, _el = await regate(br, (ROOT / "index.html").as_uri(), NREG); pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.evaluate(CORSA, [k, s, 0]); es = await pg.evaluate(ESITO)
            if not LUNGO: chk("K1", es == rif[n], f"[al bit] K1 regata {s}-{k}: arrivi e penalità diversi dal riferimento {RIF}: {es} contro {rif[n]}")
            g0 = await pg.evaluate(REGC)
            await pg.wait_for_timeout(300)   # 1.3.43: la schermata finale (e il pulsante) la mostra il pannello, aggiornato ogni 0,1 s dai fotogrammi (js/avvio.js); letto subito dopo la corsa, in Chromium mancava in 2-5 regate su 20 (K0), dopo l'attesa 0 su 20
            if not await pg.is_visible("#finRot"): nmanca += 1; print(f"  {s}-{k}: pulsante «Rotta ottimale» non visibile (voce 40): regata non controllata", flush=True); continue   # 1.3.32
            await pg.click("#finRot"); await pg.wait_for_function("() => rot.on", timeout=180000); await pg.wait_for_timeout(120)
            d = await pg.evaluate(DATI)
            if d.get("manca"): nmanca += 1; print(f"  {s}-{k}: rotta ottimale assente (voce 40): regata non controllata", flush=True); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(80); continue   # Escape chiude la moviola come a fine ciclo (senza, la moviola aperta nascondeva «Rotta ottimale» nelle regate dopo)
            C = d["coach"] or []; nfr += len(C)
            g1 = await pg.evaluate(REGC); um = await pg.evaluate("() => document.getElementById('coachVolto').dataset.umore")
            # 1.3.46 (voce 55): dopo l'arrivo la registrazione continua (fino all'arrivo di tutti o 60 s) e si chiude quando si apre la rotta ottimale: prima può essere ancora aperta
            chk("K12", bool(g0) and (g0["aperta"] or (g0["mia"] and g0["fine"] == "ultimo" and not g0["righe"])), f"K12 {s}-{k}: prima della rotta ottimale {g0 and {**g0, 'righe': g0['righe'][:2]}}")
            fr = [l for l in (g1 or {}).get("righe", []) if not l.startswith("A - ")]
            chk("K12", bool(g1) and g1["mia"] and g1["fine"] == "ultimo" and (g0["aperta"] or g1["id"] == g0["id"]) and g1["righe"][:1] == ["A - volto " + um] and g1["righe"][1:2] == ["A - rotta " + " ".join(await pg.evaluate("() => rot.res.testo.split(/\\s+/)"))] and len(fr) == len(C) >= 1
                and all(l.endswith(" " + " ".join(x["txt"].split())) and l.split()[2] == x["tipo"] and abs(float(l.split()[1]) - x["t"]) <= 0.05 for l, x in zip(fr, C)) and g1["ultima"] == g1["righe"][-1],
                f"K12 {s}-{k}: righe del Coach nel file {g1 and g1['righe']}, volto {um}, frasi {[x['txt'] for x in C]}")
            k14 = await pg.evaluate(K14JS); n14a += k14["a"] is not None; n14b += k14["b"] is not None
            chk("K14", k14["a"] is None or (k14["a"]["prima"] and k14["a"]["dopo"] == 0), f"K14a {s}-{k}: {k14}")
            chk("K14", k14["b"] is None or (k14["b"]["scuffia"] == 0 and k14["b"]["uguali"]), f"K14b {s}-{k}: {k14}")
            chk("K14", k14["c"] is None or k14["c"], f"K14c {s}-{k}: la scuffia subito dopo il via non è fra i tratti {k14}")
            print(f"  {s}-{k}: " + " | ".join(f"{x['tipo']} {x['peso']:.0f}" for x in C), flush=True)
            chk("K11", not any(x["tipo"] == "scuffia" for x in C) or await pg.evaluate("() => riv.all.some(f => f.b[0][8])"), f"K11 {s}-{k}: scuffia detta senza scuffia")
            chk("K3", 1 <= len(C) <= 3 and all(re.search(r"\d", x["txt"]) for x in C), f"K3 {s}-{k}: {len(C)} frasi, una senza numero? {[x['txt'] for x in C]}")
            chk("K8", d["ms"] < 200 and d["uguali"], f"K8 {s}-{k}: frasi in {d['ms']:.0f} ms, ricalcolate uguali {d['uguali']}")
            b = clou(d); cl = next((x for x in C if x["tipo"] == "clou"), None)
            if cl or (b and b[2] / 2 >= d["min"] * 3 and len(C) < 3):   # 1.3.13: con tre frasi già dette il clou può restare fuori perché pesa meno (2601-1 e 2603-1: «altre barche», scuffia e penalità davanti); si pretende solo quando c'è posto   # clou detto, o una perdita libera grande che il coach avrebbe dovuto dire (stima prudente: 2 m/s)
                nclou += 1
                ok = cl is not None and b is not None and abs(cl["t0"] - b[0]) < 1e-6 and abs(cl["m"] - round(b[2])) <= 1
                chk("K4", ok, f"K4 {s}-{k}: coach {cl and (cl['t0'], cl['m'])}, ricalcolo {b}")
            for t0, t1 in d["tratti"]:   # K5b
                vicina = min((f[5] for f in d["tu"] if t0 <= f[0] <= t1), default=1e9)
                chk("K5b", vicina < 42, f"K5b {s}-{k}: tratto coperto {t0:.0f}-{t1:.0f} s senza barche entro 10 lunghezze (la più vicina a {vicina:.0f} m)")
            if C:   # K10
                bravo = await pg.evaluate("""() => { const me = R.boats[0]; if (me.fin === null || me.dsq) return false;   // 1.3.23 (voce 57): primo posto o record, ricalcolati qui
                  return (R.boats.length > 1 && !R.boats.some(b => !b.me && b.fin !== null && !b.dsq && b.fin < me.fin)) || !!R.recNuovo; }""")
                atteso = "arrabbiato" if any(x["tipo"] in ("penalita", "scuffia") or x.get("ocs") for x in C) else "contento" if bravo or any(x["tipo"] == "bene" for x in C) or all(x["peso"] < 10 for x in C) else "serio"
                if bravo: nbravo += 1
                await pg.wait_for_function("() => document.getElementById('coachVolto').complete")
                v = await pg.evaluate("() => { const i = document.getElementById('coachVolto'); return { u: i.dataset.umore, w: i.naturalWidth, src: i.getAttribute('src'), vis: !i.hidden }; }")
                chk("K10", v["u"] == atteso and v["w"] == 128 and v["vis"] and v["src"] == f"img/coach-{atteso}.jpg", f"K10 {s}-{k}: volto {v}, atteso {atteso}")
                umori[atteso] = umori.get(atteso, 0) + 1
            if C:   # K6
                await pg.click("#coachFrasi button[data-k='0']"); await pg.wait_for_timeout(80)
                t = await pg.evaluate("() => rivT0() + riv.pos")
                chk("K6", abs(t - (C[0]["t"] - 5)) <= 1 or C[0]["t"] - 5 < await pg.evaluate("() => rivT0()"), f"K6 {s}-{k}: moviola a {t:.1f}, attesa {C[0]['t'] - 5:.1f}")
            if n < 10:   # K9
                await pg.evaluate("() => { rot.res.ass = rotAssoluta(); rot.res.testo = rotTesto(rot.res.ott, rot.res.sp); }")
                dopo = await pg.evaluate("() => JSON.stringify(coaFrasi(rot.res.ott, rot.res.sp))")
                chk("K9", dopo == json.dumps(C, separators=(",", ":"), ensure_ascii=False) or json.loads(dopo) == C, f"K9 {s}-{k}: frasi diverse dopo V")
            m = await pg.evaluate("""() => { const mb = document.getElementById('movBar').getBoundingClientRect(); return { ecc: Math.max(document.documentElement.scrollWidth - innerWidth, document.documentElement.scrollHeight - innerHeight, 0), dentro: mb.top >= 0 && mb.bottom <= innerHeight + 0.5, vis: !document.getElementById('coach').hidden }; }""")
            chk("K2", m["ecc"] == 0 and m["dentro"] and m["vis"] == bool(C), f"K2 {s}-{k}: {m}")
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(80)
            # la seconda scrittura si chiede alla funzione del gioco, non riaprendo la rotta ottimale dal pulsante: riaprendola (16 novembre, prima stesura) nella regata dopo, una volta su due,
            # il riquadro di fine regata non compariva (2603-2 poi 2603-3, Chromium); potrebbe essere lo stesso fatto della voce 40 di DA-FARE, da cercare a parte
            await pg.evaluate("() => regCoach(R, rot.res.coach, 'serio', rot.res.testo)"); g2 = await pg.evaluate(REGC)
            chk("K12", bool(g2) and g2["righe"] == g1["righe"] and g2["lung"] == g1["lung"], f"K12 {s}-{k}: chiesta una seconda volta, la scrittura cambia le righe: {g2 and g2['righe']}")
            if n == len(elenco) - 1:
                await pg.wait_for_timeout(300); db = await pg.evaluate(IDB, g1["id"])
                chk("K12", db == g1["righe"], f"K12 {s}-{k}: copia in IndexedDB {db}")
        chk("K0", nmanca <= max(2, NREG // 10), f"K0: regate senza rotta ottimale {nmanca} su {NREG} (soglia scritta il 20 nov 2026 prima di rimisurare: al più {max(2, NREG // 10)}; la voce 40 di DA-FARE ne contava 3 su 100 nelle regate corte)")
        chk("K4", nclou >= 3, f"K4: regate col clou da controllare {nclou} (servono almeno 3 perché il controllo misuri)")
        print(f"frasi in tutto {nfr}, regate col clou controllato {nclou}, volti {umori}, regate col primo posto o il record {nbravo}", flush=True)
        # ---- K2 caso peggiore, K5a, K7 sull'ultima regata
        await pg.evaluate(CORSA, [3, 2601, 0]); await pg.click("#finRot"); await pg.wait_for_function("() => rot.on", timeout=180000); await pg.wait_for_timeout(120)
        w = await pg.evaluate("""() => { rot.res.ass = rotAssoluta(); rot.res.testo = rotTesto(rot.res.ott, rot.res.sp); document.getElementById('movTit').textContent = rot.res.testo;
            rot.res.coach = [
              { t: 100, peso: 50, txt: "Qui hai perso di più: fra 12:34 e 13:34 la rotta ottimale ha guadagnato 188 m di percorso su di te. Il vento era girato di 14° contro di te e la rotta ottimale ha virato (lezione 11)." },
              { t: 200, peso: 40, txt: "Fra 12:34 e 13:34 eri nel cono d'ombra di Giorgio Pellegrini: circa 18 s persi." },
              { t: 300, peso: 30, txt: "Hai tagliato la linea 14 s dopo il via; allo sparo andavi a 1,2 nodi (lezione 18)." } ]; coaMostra(); rivMostra();
            const mb = document.getElementById('movBar').getBoundingClientRect(); return { ecc: Math.max(document.documentElement.scrollWidth - innerWidth, document.documentElement.scrollHeight - innerHeight, 0), top: mb.top, bottom: mb.bottom, H: innerHeight }; }""")
        chk("K2", w["ecc"] == 0 and w["top"] >= 0 and w["bottom"] <= w["H"] + 0.5, f"K2 caso peggiore: {w}")
        print("K2 caso peggiore:", w, flush=True)
        chk("K14", n14a >= 8 * NREG / 20 and n14b >= 15 * NREG / 20, f"K14 casi: {n14a} regate con la finestra, {n14b} con la scuffia prima del via")
        print(f"K14: {n14a} regate con la scuffia nella finestra, {n14b} con la scuffia prima del via", flush=True)
        await pg.keyboard.press("Escape"); await pg.wait_for_timeout(80)
        for twa, kn, c, D in ((45, 10, 0.3, 40), (90, 12, 0.5, 30), (150, 8, 0.2, 60), (60, 15, 0.45, 50)):
            r = await pg.evaluate("""([twa, kn, c, D]) => { const w = rotVento(R.marks[0].x, R.marks[0].y, rotRaffiche(rot.reg[0].t)), tws = w.tws, fr = [];
                for (let i = 0; i <= D * 10; i++) fr.push({ t: rot.reg[0].t + i / 10, b: [[R.marks[0].x, R.marks[0].y, norm360(w.twd + twa), 0, 1]], c: [c, 1] });
                const o = coaCoperto(fr)[0], vv = fr.map(f => { const x = rotVento(R.marks[0].x, R.marks[0].y, rotRaffiche(f.t)); return [x.tws, Math.abs(norm180(f.b[0][2] - x.twd))]; });
                return { persi: o ? o.persi : null, tws, vv }; }""", [twa, kn, c, D])
            # 27 nov 2026 (voce 92): la stima segue il vento di ogni istante (raffiche e salti), come il Coach; prima usava il vento del primo istante,
            # e con la barca M (velocità che cambia di più col vento a 45°) il caso a 45° usciva dal ±25% (Coach 6,5 s, stima 4,8)
            stima = sum(0.1 * (1 - vpol(a, t * (1 - c)) / vpol(a, t)) for t, a in r["vv"][:-1])
            chk("K5a", r["persi"] is not None and abs(r["persi"] - stima) <= 0.25 * stima, f"K5a twa {twa}, quota {c}, {D} s: coach {r['persi']}, stima {stima:.2f}")
            print(f"K5a twa {twa}° quota {c} per {D} s: coach {r['persi']:.2f} s, stima {stima:.2f} s", flush=True)
        await pg.evaluate(CORSA, [0, 2602, 0]); await pg.click("#finRot"); await pg.wait_for_function("() => rot.on", timeout=180000); await pg.wait_for_timeout(120)
        k7 = await pg.evaluate("""() => { const P = rot.res.ott.punti, me = R.boats[0], o = rot.barche[0], salva = riv.all.map(f => ({ t: f.t, b: f.b, c: f.c })), segni = riv.segni.slice(), ocs = reg.ocs;
            riv.all = riv.all.filter(f => f.t >= o.taglio.t && f.t <= P[P.length - 1].t).map(f => { const q = rotIstante(P, f.t, q => [q.x, q.y]); return { t: f.t, b: [[q[0], q[1], 0, 0, 2], [q[0] + 500, q[1], 0, 0, 2]], c: [0, -1] }; });
            riv.segni = []; reg.ocs = 0; const finVero = me.fin, tgVero = o.taglio; me.fin = P[P.length - 1].t; o.taglio = { ...tgVero, t: 0 }; const giriVeri = o.giri; o.giri = rot.res.ott.lati.slice(0, -1).map(t => ({ t }));   // i giri di boa della traccia costruita sono quelli della rotta ottimale
            const sp = rotSpiega(rot.res.ott); const F = coaFrasi(rot.res.ott, sp);
            riv.all = salva; riv.segni = segni; reg.ocs = ocs; me.fin = finVero; o.taglio = tgVero; o.giri = giriVeri; return F.map(x => x.tipo + ": " + x.txt); }""")
        print("K7:", k7, flush=True)
        k11 = await pg.evaluate("""() => { const tu = riv.all, me = R.boats[0], salva = tu.map(f => f.b[0][8]), t0 = rot.barche[0].taglio.t + 40;
            tu.forEach(f => { if (f.t >= t0 && f.t <= t0 + 20) f.b[0][8] = 1; });
            const F = coaFrasi(rot.res.ott, rot.res.sp); tu.forEach((f, i) => { f.b[0][8] = salva[i]; });
            const x = F.find(y => y.tipo === "scuffia"); return { x, umore: coaUmore(F), tipi: F.map(y => y.tipo) }; }""")
        print("K11:", k11, flush=True)
        k13 = await pg.evaluate("""() => { const me = R.boats[0], salva = R.boats.map(b => [b.fin, b.dsq]), rec = R.recNuovo, C = [{ tipo: "clou", peso: 30 }], P = [{ tipo: "penalita", peso: 20 }], out = {};
            if (me.fin === null) me.fin = 200; R.boats.forEach(b => { if (!b.me){ b.fin = me.fin + 10; b.dsq = false; } }); R.recNuovo = false;
            out.primo = coaUmore(C, coaBravo()); out.primoPen = coaUmore(P, coaBravo());
            R.boats[1].fin = me.fin - 5; out.secondo = coaUmore(C, coaBravo());
            R.recNuovo = true; out.secondoRecord = coaUmore(C, coaBravo());
            R.recNuovo = false; R.boats[1].dsq = true; out.primoSquali = coaUmore(C, coaBravo());
            R.boats.forEach((b, i) => { b.fin = salva[i][0]; b.dsq = salva[i][1]; }); R.recNuovo = rec; return out; }""")
        print("K13:", k13, flush=True)   # 1.3.23 (voce 57): costruito, perché il primo posto nelle regate col pilota capita poco
        chk("K13", k13 == {"primo": "contento", "primoPen": "arrabbiato", "secondo": "serio", "secondoRecord": "contento", "primoSquali": "contento"}, f"K13 volto col primo posto e il record: {k13}")
        chk("K11", k11["x"] is not None and abs(k11["x"]["s"] - 20) <= 1 and k11["umore"] == "arrabbiato" and "lezione 8" in k11["x"]["txt"], f"K11 scuffia costruita: {k11}")
        chk("K7", any(x.startswith("bene") for x in k7) and not any(re.match(r"(clou|affollato|coperto|boa)", x) for x in k7), f"K7 traccia uguale alla rotta ottimale: {k7}")
        await pg.close()
        # ---- K8 pagina senza #collaudo
        pg2 = await br.new_page(viewport={"width": 1360, "height": 650}); e2 = []; pg2.on("pageerror", lambda e: e2.append(str(e)))
        await pg2.goto((ROOT / "index.html").as_uri()); await pg2.wait_for_timeout(400)
        r = await pg2.evaluate("() => ({ c: !!document.getElementById('coach'), nasc: document.getElementById('coach').hidden, sv: typeof window.__sv })")
        chk("K8", r == {"c": True, "nasc": True, "sv": "undefined"} and not e2, f"K8 senza #collaudo: {r}, errori {e2[:2]}")
        await pg2.close()
        chk("K8", not errs and not e0, f"errori della pagina: {(errs + e0)[:3]}")
        await br.close()
    print("casi per parte:", casi)
    if fail: print(f"ESITO: FALLITO ({len(fail)})"); sys.exit(1)
    if any(casi.get(k, 0) == 0 for k in (() if LUNGO else ("K1",)) + ("K2", "K3", "K4", "K5a", "K6", "K7", "K8", "K9", "K10", "K11", "K12", "K13")): print("ESITO: NON VALIDA (una parte senza casi)"); sys.exit(1)
    print("ESITO: OK"); sys.exit(0)
asyncio.run(main())
